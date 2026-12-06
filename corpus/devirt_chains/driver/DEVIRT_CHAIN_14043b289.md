# Devirtualized pseudocode — chain driver_14043b289

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043b289` |
| seed | `0x8b91980f6368e766` |
| insns_emulated | `3769` |
| expected_insns | `1123` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb9146189b3632017` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1047 |
| raw mem_writes | 6449 |
| stmts after lifting | 2412 |
| constant-only writes before fold | 1282 |
| constant-only writes after fold  | 1282 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 711 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0xb9146189b3630be7
   rcx = 0x14032d534
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb9146189b3632019
```

## CSE common sub-expressions

```
    t1 = (v4610 ^ v4606)
    t2 = (v4612 * v4606)
    t3 = (v4623 >> 0x3c)
    t4 = (v4632 >> 0x20)
    t5 = (v4634 >> (zext<64>(extract<7:0>(v4625)) & 0x3f))
    t6 = (v4650 ^ v4648)
    t7 = (v4654 * v4648)
    t8 = (v4665 >> 0x3c)
    t9 = (v4674 >> 0x20)
   t10 = (v4676 >> (zext<64>(extract<7:0>(v4667)) & 0x3f))
   t11 = (v4641 ^ v4619)
   t12 = (v4690 * v4606)
   t13 = (v4683 ^ v4661)
   t14 = (v4701 * v4648)
   t15 = (v4714 ^ v4712)
   t16 = (v4716 * v4712)
   t17 = (v4727 >> 0x3c)
   t18 = (v4736 >> 0x20)
   t19 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
   t20 = (v4745 ^ v4723)
   t21 = (v4752 * v4712)
   t22 = (v4759 ^ v4708)
   t23 = (v4772 ^ v4770)
   t24 = (v4774 * v4770)
   t25 = (v4785 >> 0x3c)
   t26 = (v4794 >> 0x20)
   t27 = (v4796 >> (zext<64>(extract<7:0>(v4787)) & 0x3f))
   t28 = (v4810 ^ v4763)
   t29 = (v4803 ^ v4781)
   t30 = (v4819 * v4770)
   t31 = (v4826 ^ v4708)
   t32 = (v4837 ^ v4830)
   t33 = (v4697 ^ v4708)
   t34 = (v4939 + v4921)
   t35 = (v4839 | v4812)
   t36 = concat(0x0, ((v4961 == 1) ? 0x1 : 0x0))
   t37 = (v4967 ^ v4965)
   t38 = (v4969 * v4965)
   t39 = (v4980 >> 0x3c)
   t40 = (v4989 >> 0x20)
   t41 = (v4991 >> (zext<64>(extract<7:0>(v4982)) & 0x3f))
   t42 = (v4998 ^ v4976)
   t43 = (v5005 * v4965)
   t44 = (v5012 ^ v4708)
   t45 = concat(0x0, ((v5031 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5037)
   t47 = (v5062 ^ v5058)
   t48 = (v5064 * v5058)
   t49 = (v5075 >> 0x3c)
   t50 = (v5084 >> 0x20)
   t51 = (v5086 >> (zext<64>(extract<7:0>(v5077)) & 0x3f))
   t52 = (v5102 ^ v5100)
   t53 = (v5104 * v5100)
   t54 = (v5115 >> 0x3c)
   t55 = (v5124 >> 0x20)
   t56 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
   t57 = (v5093 ^ v5071)
   t58 = (v5140 * v5058)
   t59 = (v5133 ^ v5111)
   t60 = (v5151 * v5100)
   t61 = (v5158 ^ v5147)
   t62 = (v5169 ^ v5162)
   t63 = (v5180 ^ v5178)
   t64 = (v5182 * v5178)
   t65 = (v5193 >> 0x3c)
   t66 = (v5202 >> 0x20)
   t67 = (v5204 >> (zext<64>(extract<7:0>(v5195)) & 0x3f))
   t68 = (v5211 ^ v5189)
   t69 = (v5218 * v5178)
   t70 = (v5225 ^ v5147)
   t71 = (v5236 ^ v5229)
   t72 = (v5247 ^ v5245)
   t73 = (v5249 * v5245)
   t74 = (v5260 >> 0x3c)
   t75 = (v5269 >> 0x20)
   t76 = (v5271 >> (zext<64>(extract<7:0>(v5262)) & 0x3f))
   t77 = (v5238 | v5171)
   t78 = (v5278 ^ v5256)
   t79 = (v5292 * v5245)
   t80 = (v5299 ^ v5147)
   t81 = (v5310 ^ v5303)
   t82 = (v4941 * v5045)
   t83 = (v5347 - v5319)
   t84 = (v5312 | v5285)
   t85 = concat(0x0, ((v5373 == 1) ? 0x1 : 0x0))
   t86 = (v5381 ^ v5379)
   t87 = (v5383 * v5379)
   t88 = (v5394 >> 0x3c)
   t89 = (v5403 >> 0x20)
   t90 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
   t91 = zext<?>(v5436)
   t92 = (v5412 ^ v5390)
   t93 = (v5455 * v5379)
   t94 = (v5462 ^ v5147)
   t95 = (v5357 + v5319)
   t96 = (v5466 - v5473)
   t97 = (v5489 + v5481)
   t98 = (v5491 * v5437)
   t99 = (v5499 + v5473)
  t100 = (v5711 - v5511)
  t101 = (v5936 - v5511)
  t102 = (v5967 + v5959)
  t103 = (v5981 ^ v5977)
  t104 = (v5983 * v5977)
  t105 = (v5994 >> 0x3c)
  t106 = (v6003 >> 0x20)
  t107 = (v6005 >> (zext<64>(extract<7:0>(v5996)) & 0x3f))
  t108 = (v6012 ^ v5990)
  t109 = (v6028 ^ v6026)
  t110 = (v6030 * v6026)
  t111 = (v6041 >> 0x3c)
  t112 = (v6050 >> 0x20)
  t113 = (v6052 >> (zext<64>(extract<7:0>(v6043)) & 0x3f))
  t114 = (v6019 * v5977)
  t115 = (v6059 ^ v6037)
  t116 = (v6070 * v6026)
  t117 = (v6066 ^ v6077)
  t118 = (v6090 ^ v6088)
  t119 = (v6092 * v6088)
  t120 = (v6103 >> 0x3c)
  t121 = (v6112 >> 0x20)
  t122 = (v6114 >> (zext<64>(extract<7:0>(v6105)) & 0x3f))
  t123 = (v6128 ^ v6081)
  t124 = (v6121 ^ v6099)
  t125 = (v6137 * v6088)
  t126 = (v6144 ^ v6077)
  t127 = (v6155 ^ v6148)
  t128 = (v6189 - v6181)
  t129 = (v6157 | v6130)
  t130 = concat(0x72c610, ((v6221 == 1) ? 0x1 : 0x0))
  t131 = (v6263 ^ v6259)
  t132 = (v6265 * v6259)
  t133 = (v6276 >> 0x3c)
  t134 = (v6285 >> 0x20)
  t135 = (v6287 >> (zext<64>(extract<7:0>(v6278)) & 0x3f))
  t136 = (v6294 ^ v6272)
  t137 = (v6323 * v6259)
  t138 = (v6330 ^ v6077)
  t139 = concat(0x0, ((v6349 == 1) ? 0x1 : 0x0))
  t140 = (v6261 ^ v6377)
  t141 = (v6379 * v6377)
  t142 = (v6390 >> 0x3c)
  t143 = (v6399 >> 0x20)
  t144 = (v6401 >> (zext<64>(extract<7:0>(v6392)) & 0x3f))
  t145 = (v6408 ^ v6386)
  t146 = (v6415 * v6377)
  t147 = (v6422 ^ v6077)
  t148 = (v6426 - v5511)
  t149 = (v6465 + v6457)
  t150 = (v6181 + v2792)
  t151 = (v6491 + v6483)
  t152 = (v6524 & v6526)
  t153 = (v6528 + v6528)
  t154 = (v6526 + v6543)
  t155 = (v6545 - v6535)
  t156 = (v6547 & v6557)
  t157 = (v6566 >> 0x29)
  t158 = (v6526 >> 0x28)
  t159 = zext<?>(v6582)
  t160 = zext<?>(v6598)
  t161 = (v6549 & v6557)
  t162 = zext<?>(v6622)
  t163 = zext<?>(v6631)
  t164 = (v6632 << 0x29)
  t165 = (v6640 | v6607)
  t166 = (v6654 | v5329)
  t167 = (v6693 - v6647)
  t168 = (v6703 * v6695)
  t169 = (v6647 + v6705)
  t170 = (v6728 - v6720)
  t171 = (v6685 + v6730)
  t172 = (v6738 * v6656)
  t173 = (v6720 + v6746)
  t174 = (v6746 + v6705)
  t175 = (v6695 - v7233)
  t176 = (v7229 - v6750)
  t177 = (v7263 * v2805)
  t178 = (v7265 - v6750)
  t179 = (v7292 - v6750)
  t180 = (v7444 - v7446)
  t181 = (v7472 + v7446)
  t182 = (v7497 - v7495)
  t183 = (v7536 | v7511)
  t184 = (v7499 * v7543)
  t185 = (v7561 + v7495)
  t186 = (v7588 | v7590)
  t187 = (v7288 + v7590)
  t188 = (v7599 - v7592)
  t189 = (v7613 & v7611)
  t190 = (v7601 & v7611)
  t191 = (v7590 >> 0x21)
  t192 = zext<?>(v7645)
  t193 = zext<?>(v7661)
  t194 = (v7603 & v7611)
  t195 = zext<?>(v7685)
  t196 = (v7686 << 0x21)
  t197 = (v7694 | v7670)
  t198 = (v7708 - v7701)
  t199 = (v7718 + v7701)
  t200 = (v7779 | v7520)
  t201 = (v7801 * v7520)
  t202 = (v7807 * v7799)
  t203 = (v7799 * v7759)
  t204 = (v7769 - v7813)
  t205 = (v7825 + v7817)
  t206 = (v7827 * v7777)
  t207 = (v7759 - v7813)
  t208 = (v7854 - v7837)
  t209 = (v7887 - v7880)
  t210 = (v7889 + v7897)
  t211 = (v7909 * v7899)
  t212 = (v7880 + v7916)
  t213 = (v7928 - v7920)
  t214 = (v7930 + v7897)
  t215 = (v7899 - v7916)
  t216 = (v7954 + v7809)
  t217 = (v7956 * v7852)
  t218 = (v7809 - v7964)
  t219 = (v7987 + v7979)
  t220 = (v8022 + v8014)
  t221 = (v8046 + v8038)
  t222 = (v8070 + v8062)
  t223 = (v7813 + v3719)
  t224 = (v8134 - v8142)
  t225 = (v8120 + v8142)
  t226 = (v8225 - v8223)
  t227 = (v8227 * v7543)
  t228 = (v8235 + v8223)
  t229 = (v8258 * v8260)
  t230 = (v8260 - v8266)
  t231 = (v8276 * v8268)
  t232 = (v8262 - v8266)
  t233 = (v8266 + v8278)
  t234 = (v8282 - v8278)
  t235 = (v8268 - v8278)
  t236 = (v8372 + v8364)
  t237 = (v8403 + v8401)
  t238 = (v8413 - v8405)
  t239 = (v8435 - v8427)
  t240 = (v8445 + v8427)
  t241 = (v7803 + v2941)
  t242 = (v8521 + v7964)
  t243 = (v8569 + v8561)
  t244 = (v8571 + v6505)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2054)
  t260 = extract<55:48>(v2054)
  t261 = extract<47:40>(v2054)
  t262 = extract<39:32>(v2054)
  t263 = extract<31:24>(v2054)
  t264 = extract<23:16>(v2054)
  t265 = extract<15:8>(v2054)
  t266 = extract<63:56>(v2058)
  t267 = extract<55:48>(v2058)
  t268 = extract<47:40>(v2058)
  t269 = extract<39:32>(v2058)
  t270 = extract<31:24>(v2058)
  t271 = extract<23:16>(v2058)
  t272 = extract<15:8>(v2058)
  t273 = extract<63:56>(v2056)
  t274 = extract<55:48>(v2056)
  t275 = extract<47:40>(v2056)
  t276 = extract<39:32>(v2056)
  t277 = extract<31:24>(v2056)
  t278 = extract<23:16>(v2056)
  t279 = extract<15:8>(v2056)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2053)
  t288 = extract<55:48>(v2053)
  t289 = extract<47:40>(v2053)
  t290 = extract<39:32>(v2053)
  t291 = extract<31:24>(v2053)
  t292 = extract<23:16>(v2053)
  t293 = extract<15:8>(v2053)
  t294 = extract<63:56>(v2055)
  t295 = extract<55:48>(v2055)
  t296 = extract<47:40>(v2055)
  t297 = extract<39:32>(v2055)
  t298 = extract<31:24>(v2055)
  t299 = extract<23:16>(v2055)
  t300 = extract<15:8>(v2055)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2403)
  t309 = extract<55:48>(v2403)
  t310 = extract<47:40>(v2403)
  t311 = extract<39:32>(v2403)
  t312 = extract<31:24>(v2403)
  t313 = extract<23:16>(v2403)
  t314 = extract<15:8>(v2403)
  t315 = extract<63:56>(v2059)
  t316 = extract<55:48>(v2059)
  t317 = extract<47:40>(v2059)
  t318 = extract<39:32>(v2059)
  t319 = extract<31:24>(v2059)
  t320 = extract<23:16>(v2059)
  t321 = extract<15:8>(v2059)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v2805)
  t330 = extract<55:48>(v2805)
  t331 = extract<47:40>(v2805)
  t332 = extract<39:32>(v2805)
  t333 = extract<31:24>(v2805)
  t334 = extract<23:16>(v2805)
  t335 = extract<15:8>(v2805)
  t336 = extract<63:56>(v2818)
  t337 = extract<55:48>(v2818)
  t338 = extract<47:40>(v2818)
  t339 = extract<39:32>(v2818)
  t340 = extract<31:24>(v2818)
  t341 = extract<23:16>(v2818)
  t342 = extract<15:8>(v2818)
  t343 = extract<63:56>(v2906)
  t344 = extract<55:48>(v2906)
  t345 = extract<47:40>(v2906)
  t346 = extract<39:32>(v2906)
  t347 = extract<31:24>(v2906)
  t348 = extract<23:16>(v2906)
  t349 = extract<15:8>(v2906)
  t350 = extract<63:56>(v2954)
  t351 = extract<55:48>(v2954)
  t352 = extract<47:40>(v2954)
  t353 = extract<39:32>(v2954)
  t354 = extract<31:24>(v2954)
  t355 = extract<23:16>(v2954)
  t356 = extract<15:8>(v2954)
  t357 = extract<63:56>(v2982)
  t358 = extract<55:48>(v2982)
  t359 = extract<47:40>(v2982)
  t360 = extract<39:32>(v2982)
  t361 = extract<31:24>(v2982)
  t362 = extract<23:16>(v2982)
  t363 = extract<15:8>(v2982)
  t364 = extract<63:56>(v2995)
  t365 = extract<55:48>(v2995)
  t366 = extract<47:40>(v2995)
  t367 = extract<39:32>(v2995)
  t368 = extract<31:24>(v2995)
  t369 = extract<23:16>(v2995)
  t370 = extract<15:8>(v2995)
  t371 = extract<63:56>(v3008)
  t372 = extract<55:48>(v3008)
  t373 = extract<47:40>(v3008)
  t374 = extract<39:32>(v3008)
  t375 = extract<31:24>(v3008)
  t376 = extract<23:16>(v3008)
  t377 = extract<15:8>(v3008)
  t378 = extract<63:56>(v3021)
  t379 = extract<55:48>(v3021)
  t380 = extract<47:40>(v3021)
  t381 = extract<39:32>(v3021)
  t382 = extract<31:24>(v3021)
  t383 = extract<23:16>(v3021)
  t384 = extract<15:8>(v3021)
  t385 = extract<63:56>(v3034)
  t386 = extract<55:48>(v3034)
  t387 = extract<47:40>(v3034)
  t388 = extract<39:32>(v3034)
  t389 = extract<31:24>(v3034)
  t390 = extract<23:16>(v3034)
  t391 = extract<15:8>(v3034)
  t392 = extract<63:56>(v2980)
  t393 = extract<55:48>(v2980)
  t394 = extract<47:40>(v2980)
  t395 = extract<39:32>(v2980)
  t396 = extract<31:24>(v2980)
  t397 = extract<23:16>(v2980)
  t398 = extract<15:8>(v2980)
  t399 = extract<63:56>(v2939)
  t400 = extract<55:48>(v2939)
  t401 = extract<47:40>(v2939)
  t402 = extract<39:32>(v2939)
  t403 = extract<31:24>(v2939)
  t404 = extract<23:16>(v2939)
  t405 = extract<15:8>(v2939)
  t406 = extract<63:56>(v3483)
  t407 = extract<55:48>(v3483)
  t408 = extract<47:40>(v3483)
  t409 = extract<39:32>(v3483)
  t410 = extract<31:24>(v3483)
  t411 = extract<23:16>(v3483)
  t412 = extract<15:8>(v3483)
  t413 = extract<63:56>(v4921)
  t414 = extract<55:48>(v4921)
  t415 = extract<47:40>(v4921)
  t416 = extract<39:32>(v4921)
  t417 = extract<31:24>(v4921)
  t418 = extract<23:16>(v4921)
  t419 = extract<15:8>(v4921)
  t420 = (v5016 - v5023)
  t421 = (extract<31:0>(v5035) & extract<31:0>(v4963))
  t422 = extract<63:56>(v5038)
  t423 = extract<55:48>(v5038)
  t424 = extract<47:40>(v5038)
  t425 = extract<39:32>(v5038)
  t426 = extract<31:24>(v5037)
  t427 = extract<23:16>(v5037)
  t428 = extract<15:8>(v5037)
  t429 = (extract<31:0>(v5377) & 0x1)
  t430 = extract<63:56>(v5437)
  t431 = extract<55:48>(v5437)
  t432 = extract<47:40>(v5437)
  t433 = extract<39:32>(v5437)
  t434 = extract<31:24>(v5436)
  t435 = extract<23:16>(v5436)
  t436 = extract<15:8>(v5436)
  t437 = extract<63:56>(v5511)
  t438 = extract<55:48>(v5511)
  t439 = extract<47:40>(v5511)
  t440 = extract<39:32>(v5511)
  t441 = extract<31:24>(v5511)
  t442 = extract<23:16>(v5511)
  t443 = extract<15:8>(v5511)
  t444 = (v6334 - v6341)
  t445 = extract<63:56>(v6505)
  t446 = extract<55:48>(v6505)
  t447 = extract<47:40>(v6505)
  t448 = extract<39:32>(v6505)
  t449 = extract<31:24>(v6505)
  t450 = extract<23:16>(v6505)
  t451 = extract<15:8>(v6505)
  t452 = (extract<31:0>(v6575) & 0x152759)
  t453 = (v6559 - v6543)
  t454 = (extract<31:0>(v6568) + zext<?>(v6592))
  t455 = (v6559 - v6607)
  t456 = (v6598 - (v6582 + zext<?>(v6616)))
  t457 = (v6622 + 0xa93ac)
  t458 = extract<63:56>(v6656)
  t459 = extract<55:48>(v6656)
  t460 = extract<47:40>(v6656)
  t461 = extract<39:32>(v6656)
  t462 = extract<31:24>(v6656)
  t463 = extract<23:16>(v6656)
  t464 = extract<15:8>(v6656)
  t465 = extract<63:56>(v6705)
  t466 = extract<55:48>(v6705)
  t467 = extract<47:40>(v6705)
  t468 = extract<39:32>(v6705)
  t469 = extract<31:24>(v6705)
  t470 = extract<23:16>(v6705)
  t471 = extract<15:8>(v6705)
  t472 = extract<63:56>(v7409)
  t473 = extract<55:48>(v7409)
  t474 = extract<47:40>(v7409)
  t475 = extract<39:32>(v7409)
  t476 = extract<31:24>(v7409)
  t477 = extract<23:16>(v7409)
  t478 = extract<15:8>(v7409)
  t479 = extract<63:56>(v7399)
  t480 = extract<55:48>(v7399)
  t481 = extract<47:40>(v7399)
  t482 = extract<39:32>(v7399)
  t483 = extract<31:24>(v7399)
  t484 = extract<23:16>(v7399)
  t485 = extract<15:8>(v7399)
  t486 = extract<63:56>(v7476)
  t487 = extract<55:48>(v7476)
  t488 = extract<47:40>(v7476)
  t489 = extract<39:32>(v7476)
  t490 = extract<31:24>(v7476)
  t491 = extract<23:16>(v7476)
  t492 = extract<15:8>(v7476)
  t493 = extract<63:56>(v7543)
  t494 = extract<55:48>(v7543)
  t495 = extract<47:40>(v7543)
  t496 = extract<39:32>(v7543)
  t497 = extract<31:24>(v7543)
  t498 = extract<23:16>(v7543)
  t499 = extract<15:8>(v7543)
  t500 = extract<63:56>(v7565)
  t501 = extract<55:48>(v7565)
  t502 = extract<47:40>(v7565)
  t503 = extract<39:32>(v7565)
  t504 = extract<31:24>(v7565)
  t505 = extract<23:16>(v7565)
  t506 = extract<15:8>(v7565)
  t507 = (0x29cbb635 | extract<31:0>(v7629))
  t508 = (v7622 - v7615)
  t509 = ((0x29cbb635 + extract<31:0>(v7629)) + zext<?>(v7655))
  t510 = (v7622 - v7670)
  t511 = (v7661 - (v7645 + zext<?>(v7679)))
  t512 = extract<63:56>(v7722)
  t513 = extract<55:48>(v7722)
  t514 = extract<47:40>(v7722)
  t515 = extract<39:32>(v7722)
  t516 = extract<31:24>(v7722)
  t517 = extract<23:16>(v7722)
  t518 = extract<15:8>(v7722)
  t519 = extract<63:56>(v7781)
  t520 = extract<55:48>(v7781)
  t521 = extract<47:40>(v7781)
  t522 = extract<39:32>(v7781)
  t523 = extract<31:24>(v7781)
  t524 = extract<23:16>(v7781)
  t525 = extract<15:8>(v7781)
  t526 = extract<63:56>(v7837)
  t527 = extract<55:48>(v7837)
  t528 = extract<47:40>(v7837)
  t529 = extract<39:32>(v7837)
  t530 = extract<31:24>(v7837)
  t531 = extract<23:16>(v7837)
  t532 = extract<15:8>(v7837)
  t533 = extract<63:56>(v7964)
  t534 = extract<55:48>(v7964)
  t535 = extract<47:40>(v7964)
  t536 = extract<39:32>(v7964)
  t537 = extract<31:24>(v7964)
  t538 = extract<23:16>(v7964)
  t539 = extract<15:8>(v7964)
  t540 = extract<63:56>(v8202)
  t541 = extract<55:48>(v8202)
  t542 = extract<47:40>(v8202)
  t543 = extract<39:32>(v8202)
  t544 = extract<31:24>(v8202)
  t545 = extract<23:16>(v8202)
  t546 = extract<15:8>(v8202)
  t547 = extract<63:56>(v8239)
  t548 = extract<55:48>(v8239)
  t549 = extract<47:40>(v8239)
  t550 = extract<39:32>(v8239)
  t551 = extract<31:24>(v8239)
  t552 = extract<23:16>(v8239)
  t553 = extract<15:8>(v8239)
  t554 = extract<63:56>(v8345)
  t555 = extract<55:48>(v8345)
  t556 = extract<47:40>(v8345)
  t557 = extract<39:32>(v8345)
  t558 = extract<31:24>(v8345)
  t559 = extract<23:16>(v8345)
  t560 = extract<15:8>(v8345)
  t561 = extract<63:56>(v8382)
  t562 = extract<55:48>(v8382)
  t563 = extract<47:40>(v8382)
  t564 = extract<39:32>(v8382)
  t565 = extract<31:24>(v8382)
  t566 = extract<23:16>(v8382)
  t567 = extract<15:8>(v8382)
  t568 = extract<63:56>(v8459)
  t569 = extract<55:48>(v8459)
  t570 = extract<47:40>(v8459)
  t571 = extract<39:32>(v8459)
  t572 = extract<31:24>(v8459)
  t573 = extract<23:16>(v8459)
  t574 = extract<15:8>(v8459)
  t575 = extract<7:0>(v8647)
  t576 = (0x2 * extract<7:0>(v8647))
  t577 = (0x3 * extract<7:0>(v8647))
  t578 = (0x4 * extract<7:0>(v8647))
  t579 = (0x5 * extract<7:0>(v8647))
  t580 = (0x6 * extract<7:0>(v8647))
  t581 = (0x7 * extract<7:0>(v8647))
  t582 = (0x8 * extract<7:0>(v8647))
  t583 = (0x9 * extract<7:0>(v8647))
  t584 = (0xa * extract<7:0>(v8647))
  t585 = (0xb * extract<7:0>(v8647))
  t586 = (0xc * extract<7:0>(v8647))
  t587 = (0xd * extract<7:0>(v8647))
  t588 = (0xe * extract<7:0>(v8647))
  t589 = (0xf * extract<7:0>(v8647))
  t590 = (0x10 * extract<7:0>(v8647))
  t591 = (0x11 * extract<7:0>(v8647))
  t592 = (0x12 * extract<7:0>(v8647))
  t593 = (0x13 * extract<7:0>(v8647))
  t594 = (0x14 * extract<7:0>(v8647))
  t595 = (0x15 * extract<7:0>(v8647))
  t596 = (0x16 * extract<7:0>(v8647))
  t597 = (0x17 * extract<7:0>(v8647))
  t598 = (0x18 * extract<7:0>(v8647))
  t599 = (0x19 * extract<7:0>(v8647))
  t600 = (0x1a * extract<7:0>(v8647))
  t601 = (0x1b * extract<7:0>(v8647))
  t602 = (0x1c * extract<7:0>(v8647))
  t603 = (0x1d * extract<7:0>(v8647))
  t604 = (0x1e * extract<7:0>(v8647))
  t605 = (0x1f * extract<7:0>(v8647))
  t606 = (0x20 * extract<7:0>(v8647))
  t607 = (0x21 * extract<7:0>(v8647))
  t608 = (0x22 * extract<7:0>(v8647))
  t609 = (0x23 * extract<7:0>(v8647))
  t610 = (0x24 * extract<7:0>(v8647))
  t611 = (0x25 * extract<7:0>(v8647))
  t612 = (0x26 * extract<7:0>(v8647))
  t613 = (0x27 * extract<7:0>(v8647))
  t614 = (0x28 * extract<7:0>(v8647))
  t615 = (0x29 * extract<7:0>(v8647))
  t616 = (0x2a * extract<7:0>(v8647))
  t617 = (0x2b * extract<7:0>(v8647))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413e7d90: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b7424d: mov rbp, rsp
    rbp = v2770;

    // 0x141b74257: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b74262: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b7426e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b74286: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141b7428e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141b742c1: mov rax, rcx
    rax = v2878;

    // 0x141b742d4: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141b742dd: imul rdx, r8
    rdx = v2898;

    // 0x141b742e7: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x141b742ef: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141b742fb: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141b7430a: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141b74316: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141b7431e: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x141b7432d: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x141b7433c: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x141b74348: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x141b74357: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x141b74381: mov r9, rcx
    r9 = v2878;

    // 0x141b74394: imul r10, r8
    r10 = v3081;

    // 0x141b743b9: mov r9, rcx
    r9 = v2878;

    // 0x141b743cc: imul r10, r8
    r10 = v3143;

    // 0x141b743f1: mov rdi, rcx
    rdi = v2878;

    // 0x141b74404: imul r9, r8
    r9 = v3205;

    // 0x141b74429: mov rdi, rcx
    rdi = v2878;

    // 0x141b7443c: imul r9, r8
    r9 = v3267;

    // 0x141b74461: mov rsi, rcx
    rsi = v2878;

    // 0x141b74474: imul rdi, r8
    rdi = v3329;

    // 0x141b74499: mov rsi, rcx
    rsi = v2878;

    // 0x141b744ac: imul rdi, r8
    rdi = v3391;

    // 0x141b744d1: mov rsi, rcx
    rsi = v2878;

    // 0x141b744e4: imul rdi, r8
    rdi = v3453;

    // 0x141b744f8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3008;

    // 0x141b74532: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2941;

    // 0x141b74549: imul rdx, r8
    rdx = v3557;

    // 0x141b74561: mov r9, r15
    r9 = v2846;

    // 0x141b745b9: imul rdx, r8
    rdx = v3694;

    // 0x141b745d5: imul rax, r8
    rax = v3626;

    // 0x141b74611: add rdi, rdx
    rdi = v3817;

    // 0x141b74618: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2967;

    // 0x141b74641: add r10, rax
    r10 = v3891;

    // 0x141b7464b: add rsi, r10
    rsi = v3895;

    // 0x141b7468c: mov r15, rsi
    r15 = v3914;

    // 0x141b74693: mov r14, rsi
    r14 = v3914;

    // 0x141b746d6: mov rcx, rsi
    rcx = v3914;

    // 0x141b74740: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2941;

    // 0x141b74764: imul rcx, r8
    rcx = v4318;

    // 0x141b74793: mov rax, qword ptr [rbp - 0x88]
    rax = v3719;

    // 0x141b7479a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3507;

    // 0x141b7479e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3702;

    // 0x141b747b3: mov rcx, rdi
    rcx = v4298;

    // 0x141b747d0: mov r12, rdx
    r12 = v4440;

    // 0x141b747d3: mov rax, qword ptr [rbp - 0xc0]
    rax = v2844;

    // 0x141b7480f: sub rdx, r8
    rdx = v4496;

    // 0x141b74812: mov r13, r8
    r13 = v4504;

    // 0x141b74843: mov r8, rax
    r8 = v4558;

    // 0x141b74871: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2954;

    // 0x141b74878: mov rdx, rdi
    rdx = v4608;

    // 0x141b7487b: xor rdx, rax
    rdx = t1;

    // 0x141b7487e: imul rdx, rax
    rdx = t2;

    // 0x141b74882: mov rcx, rdx
    rcx = v4619;

    // 0x141b74885: shr rcx, 0x3c
    rcx = t3;

    // 0x141b74889: mov r11, rdx
    r11 = v4619;

    // 0x141b7488c: shr r11, 0x20
    r11 = t4;

    // 0x141b74890: shr r11, cl
    r11 = t5;

    // 0x141b7489d: mov r10, rdi
    r10 = v4608;

    // 0x141b748a0: mov rbx, rdi
    rbx = v4608;

    // 0x141b748a3: xor r10, r9
    r10 = t6;

    // 0x141b748a6: imul r10, r9
    r10 = t7;

    // 0x141b748aa: mov rcx, r10
    rcx = v4661;

    // 0x141b748ad: shr rcx, 0x3c
    rcx = t8;

    // 0x141b748b1: mov rdi, r10
    rdi = v4661;

    // 0x141b748b4: shr rdi, 0x20
    rdi = t9;

    // 0x141b748b8: shr rdi, cl
    rdi = t10;

    // 0x141b748bb: xor r11, rdx
    r11 = t11;

    // 0x141b748be: imul r11, rax
    r11 = t12;

    // 0x141b748c2: xor rdi, r10
    rdi = t13;

    // 0x141b748c5: imul rdi, r9
    rdi = t14;

    // 0x141b748d3: mov r9, rbx
    r9 = v4652;

    // 0x141b748d6: xor r9, rdx
    r9 = t15;

    // 0x141b748d9: imul r9, rdx
    r9 = t16;

    // 0x141b748dd: mov rcx, r9
    rcx = v4723;

    // 0x141b748e0: shr rcx, 0x3c
    rcx = t17;

    // 0x141b748e4: mov rax, r9
    rax = v4723;

    // 0x141b748e7: shr rax, 0x20
    rax = t18;

    // 0x141b748eb: shr rax, cl
    rax = t19;

    // 0x141b748ee: xor rax, r9
    rax = t20;

    // 0x141b748f1: imul rax, rdx
    rax = t21;

    // 0x141b748f5: xor rax, rdi
    rax = t22;

    // 0x141b74902: mov r9, rbx
    r9 = v4652;

    // 0x141b74905: xor r9, rdx
    r9 = t23;

    // 0x141b74908: imul r9, rdx
    r9 = t24;

    // 0x141b7490c: mov rcx, r9
    rcx = v4781;

    // 0x141b7490f: shr rcx, 0x3c
    rcx = t25;

    // 0x141b74913: mov r10, r9
    r10 = v4781;

    // 0x141b74916: shr r10, 0x20
    r10 = t26;

    // 0x141b7491a: shr r10, cl
    r10 = t27;

    // 0x141b74927: xor rcx, rax
    rcx = t28;

    // 0x141b7492a: xor r10, r9
    r10 = t29;

    // 0x141b7492d: imul r10, rdx
    r10 = t30;

    // 0x141b74931: xor r10, rdi
    r10 = t31;

    // 0x141b7493e: xor r9, r10
    r9 = t32;

    // 0x141b74950: add r13, r15
    r13 = v4420;

    // 0x141b7496d: xor r11, rdi
    r11 = t33;

    // 0x141b74981: add r14, r11
    r14 = t34;

    // 0x141b74986: or r9, rcx
    r9 = t35;

    // 0x141b74989: sete al
    rax = t36;

    // 0x141b74996: mov r10, rbx
    r10 = v4652;

    // 0x141b74999: xor r10, r9
    r10 = t37;

    // 0x141b7499c: imul r10, r9
    r10 = t38;

    // 0x141b749a0: mov rcx, r10
    rcx = v4976;

    // 0x141b749a3: shr rcx, 0x3c
    rcx = t39;

    // 0x141b749a7: mov r11, r10
    r11 = v4976;

    // 0x141b749aa: shr r11, 0x20
    r11 = t40;

    // 0x141b749ae: shr r11, cl
    r11 = t41;

    // 0x141b749b1: xor r11, r10
    r11 = t42;

    // 0x141b749b4: imul r11, r9
    r11 = t43;

    // 0x141b749b8: xor r11, rdi
    r11 = t44;

    // 0x141b749cd: sete cl
    rcx = t45;

    // 0x141b749d0: and ecx, eax
    rcx = t46;

    // 0x141b749d2: mov rsi, rcx
    rsi = v5038;

    // 0x141b749e3: mov r8, qword ptr [rbp - 0x60]
    r8 = v2906;

    // 0x141b749e7: mov rdi, r8
    rdi = v5060;

    // 0x141b749ea: xor rdi, rdx
    rdi = t47;

    // 0x141b749ed: imul rdi, rdx
    rdi = t48;

    // 0x141b749f1: mov rcx, rdi
    rcx = v5071;

    // 0x141b749f4: shr rcx, 0x3c
    rcx = t49;

    // 0x141b749f8: mov r10, rdi
    r10 = v5071;

    // 0x141b749fb: shr r10, 0x20
    r10 = t50;

    // 0x141b749ff: shr r10, cl
    r10 = t51;

    // 0x141b74a0c: mov r11, r8
    r11 = v5060;

    // 0x141b74a0f: xor r11, r9
    r11 = t52;

    // 0x141b74a12: imul r11, r9
    r11 = t53;

    // 0x141b74a16: mov rcx, r11
    rcx = v5111;

    // 0x141b74a19: shr rcx, 0x3c
    rcx = t54;

    // 0x141b74a1d: mov rbx, r11
    rbx = v5111;

    // 0x141b74a20: shr rbx, 0x20
    rbx = t55;

    // 0x141b74a24: shr rbx, cl
    rbx = t56;

    // 0x141b74a27: xor r10, rdi
    r10 = t57;

    // 0x141b74a2a: imul r10, rdx
    r10 = t58;

    // 0x141b74a2e: xor rbx, r11
    rbx = t59;

    // 0x141b74a31: imul rbx, r9
    rbx = t60;

    // 0x141b74a35: xor rbx, r10
    rbx = t61;

    // 0x141b74a42: xor rdx, rbx
    rdx = t62;

    // 0x141b74a4f: mov r9, r8
    r9 = v5060;

    // 0x141b74a52: xor r9, rdi
    r9 = t63;

    // 0x141b74a55: imul r9, rdi
    r9 = t64;

    // 0x141b74a59: mov rcx, r9
    rcx = v5189;

    // 0x141b74a5c: shr rcx, 0x3c
    rcx = t65;

    // 0x141b74a60: mov rbx, r9
    rbx = v5189;

    // 0x141b74a63: shr rbx, 0x20
    rbx = t66;

    // 0x141b74a67: shr rbx, cl
    rbx = t67;

    // 0x141b74a6a: xor rbx, r9
    rbx = t68;

    // 0x141b74a6d: imul rbx, rdi
    rbx = t69;

    // 0x141b74a71: xor rbx, r10
    rbx = t70;

    // 0x141b74a7e: xor r11, rbx
    r11 = t71;

    // 0x141b74a8b: mov r9, r8
    r9 = v5060;

    // 0x141b74a8e: xor r9, rdi
    r9 = t72;

    // 0x141b74a91: imul r9, rdi
    r9 = t73;

    // 0x141b74a95: mov rcx, r9
    rcx = v5256;

    // 0x141b74a98: shr rcx, 0x3c
    rcx = t74;

    // 0x141b74a9c: mov rbx, r9
    rbx = v5256;

    // 0x141b74a9f: shr rbx, 0x20
    rbx = t75;

    // 0x141b74aa3: shr rbx, cl
    rbx = t76;

    // 0x141b74aa6: or r11, rdx
    r11 = t77;

    // 0x141b74aa9: xor rbx, r9
    rbx = t78;

    // 0x141b74aac: imul rbx, rdi
    rbx = t79;

    // 0x141b74ab0: xor rbx, r10
    rbx = t80;

    // 0x141b74abd: xor rax, rbx
    rax = t81;

    // 0x141b74ac0: imul r14, rsi
    r14 = t82;

    // 0x141b74ac4: mov r13, qword ptr [rbp - 0x20]
    r13 = v3598;

    // 0x141b74acb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2874;

    // 0x141b74ae2: sub rdi, r14
    rdi = t83;

    // 0x141b74ae5: imul rdi, rcx
    rdi = v5349;

    // 0x141b74aeb: or rax, r11
    rax = t84;

    // 0x141b74aee: sete cl
    rcx = t85;

    // 0x141b74af1: mov rbx, rcx
    rbx = v5375;

    // 0x141b74afe: mov r9, r8
    r9 = v5060;

    // 0x141b74b01: xor r9, rax
    r9 = t86;

    // 0x141b74b04: imul r9, rax
    r9 = t87;

    // 0x141b74b08: mov rcx, r9
    rcx = v5390;

    // 0x141b74b0b: shr rcx, 0x3c
    rcx = t88;

    // 0x141b74b0f: mov r11, r9
    r11 = v5390;

    // 0x141b74b12: shr r11, 0x20
    r11 = t89;

    // 0x141b74b16: shr r11, cl
    r11 = t90;

    // 0x141b74b23: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3577;

    // 0x141b74b27: mov r8, qword ptr [rbp - 0x88]
    r8 = v3719;

    // 0x141b74b32: and ebx, esi
    rbx = t91;

    // 0x141b74b38: xor r11, r9
    r11 = t92;

    // 0x141b74b3b: imul r11, rax
    r11 = t93;

    // 0x141b74b3f: xor r11, r10
    r11 = t94;

    // 0x141b74b42: add rdi, r14
    rdi = t95;

    // 0x141b74b45: sub r11, rdi
    r11 = t96;

    // 0x141b74b52: add rax, r11
    rax = t97;

    // 0x141b74b55: imul rax, rbx
    rax = t98;

    // 0x141b74b59: add rax, rdi
    rax = t99;

    // 0x141b74b5c: mov r14, rax
    r14 = v5503;

    // 0x141b74b69: mov r11, qword ptr [rbp - 0x28]
    r11 = v2967;

    // 0x141b74b6d: mov rdi, r11
    rdi = v5515;

    // 0x141b74b70: xor rdi, rax
    rdi = v5513;

    // 0x141b74b77: mov rcx, rdi
    rcx = v5526;

    // 0x141b74b7e: mov r8, rdi
    r8 = v5526;

    // 0x141b74b95: mov r10, r11
    r10 = v5515;

    // 0x141b74b98: xor r10, r9
    r10 = v5562;

    // 0x141b74b9f: mov rcx, r10
    rcx = v5573;

    // 0x141b74ba6: mov rdi, r10
    rdi = v5573;

    // 0x141b74bc8: mov r9, r11
    r9 = v5515;

    // 0x141b74bcb: xor r9, rax
    r9 = v5624;

    // 0x141b74bd2: mov rcx, r9
    rcx = v5635;

    // 0x141b74bd9: mov r10, r9
    r10 = v5635;

    // 0x141b74c0a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3770;

    // 0x141b74c1b: sub rdi, r14
    rdi = t100;

    // 0x141b74c3a: mov rbx, r11
    rbx = v5515;

    // 0x141b74c3d: mov r10, r11
    r10 = v5515;

    // 0x141b74c40: xor r10, r9
    r10 = v5747;

    // 0x141b74c47: mov rcx, r10
    rcx = v5760;

    // 0x141b74c4e: mov r11, r10
    r11 = v5760;

    // 0x141b74c62: mov r15, qword ptr [rbp - 0x68]
    r15 = v3829;

    // 0x141b74c66: mov r12, qword ptr [rbp - 0x48]
    r12 = v4340;

    // 0x141b74c95: mov rdx, rcx
    rdx = v5847;

    // 0x141b74ca6: mov rsi, rbx
    rsi = v5749;

    // 0x141b74ca9: xor rsi, rax
    rsi = v5867;

    // 0x141b74cb0: mov rcx, rsi
    rcx = v5878;

    // 0x141b74cb7: mov r9, rsi
    r9 = v5878;

    // 0x141b74cd2: mov rax, r9
    rax = v5918;

    // 0x141b74cd5: mov r15, r14
    r15 = v5511;

    // 0x141b74cdf: sub rax, r14
    rax = t101;

    // 0x141b74ce2: sub rax, rdi
    rax = v5951;

    // 0x141b74cef: add r8, rax
    r8 = t102;

    // 0x141b74cfc: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3034;

    // 0x141b74d03: mov rax, r14
    rax = v5979;

    // 0x141b74d06: xor rax, r9
    rax = t103;

    // 0x141b74d09: imul rax, r9
    rax = t104;

    // 0x141b74d0d: mov rcx, rax
    rcx = v5990;

    // 0x141b74d10: shr rcx, 0x3c
    rcx = t105;

    // 0x141b74d14: mov rsi, rax
    rsi = v5990;

    // 0x141b74d17: shr rsi, 0x20
    rsi = t106;

    // 0x141b74d1b: shr rsi, cl
    rsi = t107;

    // 0x141b74d1e: xor rsi, rax
    rsi = t108;

    // 0x141b74d2b: mov r11, r14
    r11 = v5979;

    // 0x141b74d2e: xor r11, r10
    r11 = t109;

    // 0x141b74d31: imul r11, r10
    r11 = t110;

    // 0x141b74d35: mov rcx, r11
    rcx = v6037;

    // 0x141b74d38: shr rcx, 0x3c
    rcx = t111;

    // 0x141b74d3c: mov rax, r11
    rax = v6037;

    // 0x141b74d3f: shr rax, 0x20
    rax = t112;

    // 0x141b74d43: shr rax, cl
    rax = t113;

    // 0x141b74d46: imul rsi, r9
    rsi = t114;

    // 0x141b74d4a: xor rax, r11
    rax = t115;

    // 0x141b74d4d: imul rax, r10
    rax = t116;

    // 0x141b74d51: xor rsi, rax
    rsi = t117;

    // 0x141b74d5e: mov r10, r14
    r10 = v5979;

    // 0x141b74d61: xor r10, r9
    r10 = t118;

    // 0x141b74d64: imul r10, r9
    r10 = t119;

    // 0x141b74d68: mov rcx, r10
    rcx = v6099;

    // 0x141b74d6b: shr rcx, 0x3c
    rcx = t120;

    // 0x141b74d6f: mov r11, r10
    r11 = v6099;

    // 0x141b74d72: shr r11, 0x20
    r11 = t121;

    // 0x141b74d76: shr r11, cl
    r11 = t122;

    // 0x141b74d83: xor rcx, rsi
    rcx = t123;

    // 0x141b74d86: xor r11, r10
    r11 = t124;

    // 0x141b74d89: imul r11, r9
    r11 = t125;

    // 0x141b74d8d: xor r11, rax
    r11 = t126;

    // 0x141b74d9a: xor rsi, r11
    rsi = t127;

    // 0x141b74da4: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4390;

    // 0x141b74db2: add r9, r15
    r9 = v5938;

    // 0x141b74dbf: sub r10, r9
    r10 = t128;

    // 0x141b74dcd: or rsi, rcx
    rsi = t129;

    // 0x141b74dd7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4857;

    // 0x141b74ddb: mov rcx, qword ptr [rcx + r15]
    rcx = v5423;

    // 0x141b74de3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4891;

    // 0x141b74dea: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4872;

    // 0x141b74df1: mov rcx, qword ptr [rcx + rdx]
    rcx = v5423;

    // 0x141b74df9: sete bl
    rbx = t130;

    // 0x141b74e06: mov rdx, r14
    rdx = v5979;

    // 0x141b74e09: mov r11, r14
    r11 = v5979;

    // 0x141b74e0c: xor r11, rsi
    r11 = t131;

    // 0x141b74e0f: imul r11, rsi
    r11 = t132;

    // 0x141b74e13: mov rcx, r11
    rcx = v6272;

    // 0x141b74e16: shr rcx, 0x3c
    rcx = t133;

    // 0x141b74e1a: mov r14, r11
    r14 = v6272;

    // 0x141b74e1d: shr r14, 0x20
    r14 = t134;

    // 0x141b74e21: shr r14, cl
    r14 = t135;

    // 0x141b74e24: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4587;

    // 0x141b74e28: mov r13, qword ptr [rbp - 0x80]
    r13 = v4906;

    // 0x141b74e34: xor r14, r11
    r14 = t136;

    // 0x141b74e37: imul r14, rsi
    r14 = t137;

    // 0x141b74e3b: xor r14, rax
    r14 = t138;

    // 0x141b74e50: sete sil
    rsi = t139;

    // 0x141b74e59: mov r14, rsi
    r14 = v6357;

    // 0x141b74e6a: xor rdx, rsi
    rdx = t140;

    // 0x141b74e6d: imul rdx, rsi
    rdx = t141;

    // 0x141b74e71: mov rcx, rdx
    rcx = v6386;

    // 0x141b74e74: shr rcx, 0x3c
    rcx = t142;

    // 0x141b74e78: mov rbx, rdx
    rbx = v6386;

    // 0x141b74e7b: shr rbx, 0x20
    rbx = t143;

    // 0x141b74e7f: shr rbx, cl
    rbx = t144;

    // 0x141b74e82: xor rbx, rdx
    rbx = t145;

    // 0x141b74e85: imul rbx, rsi
    rbx = t146;

    // 0x141b74e89: xor rbx, rax
    rbx = t147;

    // 0x141b74e8c: sub rbx, qword ptr [rbp - 0xd0]
    rbx = t148;

    // 0x141b74e93: sub rbx, rdi
    rbx = v6433;

    // 0x141b74e96: sub rbx, r8
    rbx = v6441;

    // 0x141b74e99: sub rbx, r10
    rbx = v6449;

    // 0x141b74ea6: add rax, rbx
    rax = t149;

    // 0x141b74ea9: add r9, qword ptr [rbp - 0xc8]
    r9 = t150;

    // 0x141b74eb0: add r9, r10
    r9 = v6475;

    // 0x141b74ebd: add rcx, r9
    rcx = t151;

    // 0x141b74ec4: add rcx, rax
    rcx = v6493;

    // 0x141b74ed5: mov r8, qword ptr [rbp - 0x90]
    r8 = v2818;

    // 0x141b74edc: and rcx, r8
    rcx = t152;

    // 0x141b74edf: add rcx, rcx
    rcx = t153;

    // 0x141b74eec: lea rax, [r8 + rsi]
    rax = t154;

    // 0x141b74ef0: mov rdi, rax
    rdi = v6545;

    // 0x141b74ef3: sub rax, rcx
    rax = t155;

    // 0x141b74f00: and rdi, rcx
    rdi = t156;

    // 0x141b74f03: mov rdx, r8
    rdx = v6526;

    // 0x141b74f06: shr rdx, 0x29
    rdx = t157;

    // 0x141b74f0a: shr r8, 0x28
    r8 = t158;

    // 0x141b74f0e: and r8d, 0x152759
    r8 = t159;

    // 0x141b74f18: adc edx, 0
    rdx = t160;

    // 0x141b74f1b: and rax, rcx
    rax = t161;

    // 0x141b74f21: sbb edx, r8d
    rdx = t162;

    // 0x141b74f24: add edx, 0xa93ac
    rdx = t163;

    // 0x141b74f2a: shl rdx, 0x29
    rdx = t164;

    // 0x141b74f2e: or rdx, rax
    rdx = t165;

    // 0x141b74f31: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5437;

    // 0x141b74f35: or rcx, qword ptr [rbp - 0xd8]
    rcx = t166;

    // 0x141b74f5b: mov r8, qword ptr [rbp - 0x98]
    r8 = v2805;

    // 0x141b74f62: sub r8, rdx
    r8 = t167;

    // 0x141b74f65: mov rax, qword ptr [rbp - 0x50]
    rax = v5038;

    // 0x141b74f69: imul rax, r8
    rax = t168;

    // 0x141b74f71: add rdx, rax
    rdx = t169;

    // 0x141b74f74: mov rax, qword ptr [rbp - 0x70]
    rax = v2941;

    // 0x141b74f78: sub rax, rdx
    rax = t170;

    // 0x141b74f7b: add r15, rax
    r15 = t171;

    // 0x141b74f7e: imul r15, rcx
    r15 = t172;

    // 0x141b74f82: add rdx, r15
    rdx = t173;

    // 0x141b74f8a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6244;

    // 0x141b74fb3: mov r14, rdi
    r14 = v6760;

    // 0x141b74fc0: mov rax, rdi
    rax = v6760;

    // 0x141b74fc3: mov r10, rdi
    r10 = v6760;

    // 0x141b74ffa: mov rbx, r10
    rbx = v6842;

    // 0x141b75065: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6244;

    // 0x141b7509f: btr r14, 0x3f
    r14 = v7090;

    // 0x141b750a4: or r14, rax
    r14 = v7218;

    // 0x141b750b5: add r15, qword ptr [rbp - 0x80]
    r15 = t174;

    // 0x141b750b9: sub r8, r15
    r8 = t175;

    // 0x141b750bc: sub rax, rdx
    rax = t176;

    // 0x141b750bf: mov r9, qword ptr [rbp - 0x58]
    r9 = v5721;

    // 0x141b750d1: imul rsi, qword ptr [rbp - 0x98]
    rsi = t177;

    // 0x141b750d9: mov r10, qword ptr [rbp - 0x20]
    r10 = v3598;

    // 0x141b750e6: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6227;

    // 0x141b750ea: mov rdi, rbx
    rdi = v7288;

    // 0x141b750f0: sub rsi, rdx
    rsi = t178;

    // 0x141b750f3: sub rdi, rdx
    rdi = t179;

    // 0x141b750f6: lea rcx, [rdx + rax]
    rcx = v6750;

    // 0x141b750fa: sub rsi, rax
    rsi = v7299;

    // 0x141b750fd: sub rdi, rax
    rdi = v7307;

    // 0x141b75100: sub r8, rax
    r8 = v7241;

    // 0x141b75103: mov r11, qword ptr [rbp - 0x48]
    r11 = v5847;

    // 0x141b7510b: add rcx, rsi
    rcx = v7315;

    // 0x141b7510e: sub rdi, rsi
    rdi = v7325;

    // 0x141b75111: sub r8, rsi
    r8 = v7333;

    // 0x141b75114: mov r14, qword ptr [rbp - 0x40]
    r14 = v6199;

    // 0x141b7511c: add rcx, rdi
    rcx = v7347;

    // 0x141b7511f: sub r8, rdi
    r8 = v7363;

    // 0x141b75122: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6357;

    // 0x141b7512a: add r8, rcx
    r8 = v7377;

    // 0x141b7512d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2673;

    // 0x141b75134: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6505;

    // 0x141b75147: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2818;

    // 0x141b7514e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2831;

    // 0x141b75155: sub rcx, rdx
    rcx = t180;

    // 0x141b7515e: or rax, rsi
    rax = v7458;

    // 0x141b75161: imul rcx, rax
    rcx = v7448;

    // 0x141b75165: add rcx, rdx
    rcx = t181;

    // 0x141b7516c: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3034;

    // 0x141b75173: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2906;

    // 0x141b75177: sub rcx, r12
    rcx = t182;

    // 0x141b7517a: mov r13, qword ptr [rbp - 0x18]
    r13 = v6656;

    // 0x141b7517e: mov r15, r13
    r15 = v7507;

    // 0x141b75181: or r15, r9
    r15 = v7509;

    // 0x141b75184: mov rdx, r14
    rdx = v7371;

    // 0x141b75187: mov r14, qword ptr [rbp - 0x50]
    r14 = v5038;

    // 0x141b7518b: or rdx, r14
    rdx = v7520;

    // 0x141b7518e: or rdx, r11
    rdx = v7522;

    // 0x141b75191: or rdx, rsi
    rdx = v7529;

    // 0x141b75194: or rdx, r15
    rdx = t183;

    // 0x141b7519b: imul rcx, rdx
    rcx = t184;

    // 0x141b7519f: add rcx, r12
    rcx = t185;

    // 0x141b751a6: mov r10, rdi
    r10 = v7407;

    // 0x141b751a9: mov rdx, rbx
    rdx = v7288;

    // 0x141b751ac: mov rcx, rbx
    rcx = v7288;

    // 0x141b751af: mov r11, qword ptr [rbp - 0x120]
    r11 = v2982;

    // 0x141b751b6: or rcx, r11
    rcx = t186;

    // 0x141b751b9: lea rsi, [rbx + r11]
    rsi = t187;

    // 0x141b751bd: mov rdi, rsi
    rdi = v7599;

    // 0x141b751c0: sub rsi, rcx
    rsi = t188;

    // 0x141b751cd: mov r8, r11
    r8 = v7590;

    // 0x141b751d0: and r8, rcx
    r8 = t189;

    // 0x141b751d3: and rdi, rcx
    rdi = t190;

    // 0x141b751d6: shr r11, 0x21
    r11 = t191;

    // 0x141b751e1: or r9d, r11d
    r9 = t192;

    // 0x141b751e7: adc edx, r11d
    rdx = t193;

    // 0x141b751ea: and rsi, rcx
    rsi = t194;

    // 0x141b751f0: sbb edx, r9d
    rdx = t195;

    // 0x141b751f3: shl rdx, 0x21
    rdx = t196;

    // 0x141b751f7: or rdx, rsi
    rdx = t197;

    // 0x141b751fa: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2954;

    // 0x141b75201: sub rcx, rdx
    rcx = t198;

    // 0x141b75204: imul rcx, rax
    rcx = v7710;

    // 0x141b75208: add rcx, rdx
    rcx = t199;

    // 0x141b7521c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2967;

    // 0x141b75238: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3645;

    // 0x141b75246: mov rdx, r13
    rdx = v7507;

    // 0x141b75249: mov rax, r13
    rax = v7507;

    // 0x141b7524c: or rax, r14
    rax = t200;

    // 0x141b75253: mov rax, r14
    rax = v7520;

    // 0x141b75260: imul r13, r14
    r13 = t201;

    // 0x141b7526e: imul r14, rax
    r14 = t202;

    // 0x141b75272: imul rax, rsi
    rax = t203;

    // 0x141b75276: sub rcx, rax
    rcx = t204;

    // 0x141b75279: mov r8, qword ptr [rbp - 0x30]
    r8 = v4280;

    // 0x141b7527d: add r8, rcx
    r8 = t205;

    // 0x141b75280: mov rdi, rcx
    rdi = v7817;

    // 0x141b75283: imul r8, rdx
    r8 = t206;

    // 0x141b7528b: mov r11, rdx
    r11 = v7777;

    // 0x141b7528e: sub rsi, rax
    rsi = t207;

    // 0x141b75291: sub rsi, r8
    rsi = t208;

    // 0x141b75294: add r9, rdi
    r9 = v7835;

    // 0x141b752a5: mov r8, r12
    r8 = v7495;

    // 0x141b752a8: sub r8, r10
    r8 = t209;

    // 0x141b752b5: add r8, rdi
    r8 = t210;

    // 0x141b752b8: mov r12, qword ptr [rbp - 0x48]
    r12 = v5847;

    // 0x141b752bc: or r15, r12
    r15 = v7511;

    // 0x141b752bf: imul r15, r8
    r15 = t211;

    // 0x141b752c3: add r10, r15
    r10 = t212;

    // 0x141b752c6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6244;

    // 0x141b752ca: sub rdx, r10
    rdx = t213;

    // 0x141b752cd: add rdx, rdi
    rdx = t214;

    // 0x141b752d0: sub r8, r15
    r8 = t215;

    // 0x141b752dd: add rcx, r14
    rcx = t216;

    // 0x141b752e0: imul rcx, r11
    rcx = t217;

    // 0x141b752e8: sub r14, rcx
    r14 = t218;

    // 0x141b752f5: add rcx, r14
    rcx = t219;

    // 0x141b752f8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5721;

    // 0x141b75304: sub r14, rcx
    r14 = v7979;

    // 0x141b75311: add r11, r14
    r11 = t220;

    // 0x141b75318: mov rdi, r12
    rdi = v7907;

    // 0x141b7531b: sub r14, r11
    r14 = v8014;

    // 0x141b75328: add r15, r14
    r15 = t221;

    // 0x141b7532b: mov r12, qword ptr [rbp - 0x40]
    r12 = v6199;

    // 0x141b75333: sub r14, r15
    r14 = v8038;

    // 0x141b75340: add rcx, r14
    rcx = t222;

    // 0x141b75347: sub r8, rdx
    r8 = v7946;

    // 0x141b7534a: mov r14, qword ptr [rbp - 0x38]
    r14 = v6357;

    // 0x141b7535a: or r14, r12
    r14 = v8056;

    // 0x141b7535d: add rax, qword ptr [rbp - 0x88]
    rax = t223;

    // 0x141b75364: mov r12, rsi
    r12 = v7862;

    // 0x141b7536b: sub r9, r12
    r9 = v7870;

    // 0x141b7536e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7837;

    // 0x141b75372: sub r9, rcx
    r9 = t224;

    // 0x141b75375: add rax, rcx
    rax = t225;

    // 0x141b75378: sub rsi, r12
    rsi = v7862;

    // 0x141b7537b: add rax, r12
    rax = v8152;

    // 0x141b7537e: mov r12, rdi
    r12 = v8036;

    // 0x141b75385: sub rsi, r9
    rsi = v8160;

    // 0x141b75388: add rax, r9
    rax = v8168;

    // 0x141b7538f: add rax, rsi
    rax = v8190;

    // 0x141b75392: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2673;

    // 0x141b753a0: mov rax, qword ptr [rbp - 0x98]
    rax = v2805;

    // 0x141b753a7: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2995;

    // 0x141b753ae: sub rsi, rax
    rsi = t226;

    // 0x141b753b1: imul rsi, qword ptr [rbp - 0x60]
    rsi = t227;

    // 0x141b753b6: add rsi, rax
    rsi = t228;

    // 0x141b753ca: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3021;

    // 0x141b753d1: imul rax, rsi
    rax = t229;

    // 0x141b753d5: mov r9, qword ptr [rbp - 0x90]
    r9 = v2818;

    // 0x141b753dc: sub rsi, r9
    rsi = t230;

    // 0x141b753df: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7781;

    // 0x141b753e3: imul rcx, rsi
    rcx = t231;

    // 0x141b753e7: sub rax, r9
    rax = t232;

    // 0x141b753ea: add r9, rcx
    r9 = t233;

    // 0x141b753ed: sub rax, rcx
    rax = t234;

    // 0x141b753f0: sub rsi, rcx
    rsi = t235;

    // 0x141b753f7: add r9, rax
    r9 = v8290;

    // 0x141b753fa: sub rsi, rax
    rsi = v8306;

    // 0x141b753fd: or r14, r12
    r14 = v8176;

    // 0x141b75404: add rsi, r9
    rsi = v8318;

    // 0x141b7540e: add rdx, r10
    rdx = v7920;

    // 0x141b7541b: add rax, rdx
    rax = t236;

    // 0x141b7541e: add rax, r8
    rax = v8374;

    // 0x141b75428: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2792;

    // 0x141b7542f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4921;

    // 0x141b75436: add rcx, r9
    rcx = t237;

    // 0x141b75443: sub rax, rcx
    rax = t238;

    // 0x141b7544a: add rax, rcx
    rax = v8405;

    // 0x141b75457: sub rcx, rax
    rcx = t239;

    // 0x141b75464: add rsi, rax
    rsi = t240;

    // 0x141b7546b: add rsi, rcx
    rsi = v8447;

    // 0x141b75497: add rcx, rax
    rcx = v8494;

    // 0x141b754a1: add r13, qword ptr [rbp - 0x70]
    r13 = t241;

    // 0x141b754a5: add r13, qword ptr [rbp - 0x20]
    r13 = t242;

    // 0x141b754a9: add r13, qword ptr [rbp - 0x10]
    r13 = v8529;

    // 0x141b754ad: add r13, r11
    r13 = v8537;

    // 0x141b754b0: add r13, r15
    r13 = v8545;

    // 0x141b754b3: add r13, qword ptr [rbp - 0x18]
    r13 = v8553;

    // 0x141b754c1: add rax, r13
    rax = t243;

    // 0x141b754c4: add rax, qword ptr [rbp - 0x68]
    rax = t244;

    // 0x141b754c8: mov r12, rdi
    r12 = v8210;

    // 0x141b754d2: pop rbp
    rbp = v2057;

    // 0x1404942f1: mov rsp, r12
    rsp = v8587;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7399;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7476;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7565;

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
    r9 = v7722;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8202;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8239;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8345;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8382;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140494301: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee77 = t252;
    *(uint8_t*)0x7fff001fee76 = t253;
    *(uint8_t*)0x7fff001fee75 = t254;
    *(uint8_t*)0x7fff001fee74 = t255;
    *(uint8_t*)0x7fff001fee73 = t256;
    *(uint8_t*)0x7fff001fee72 = t257;
    *(uint8_t*)0x7fff001fee71 = t258;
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
    *(uint8_t*)0x7fff001fee97 = t259;
    *(uint8_t*)0x7fff001fee96 = t260;
    *(uint8_t*)0x7fff001fee95 = t261;
    *(uint8_t*)0x7fff001fee94 = t262;
    *(uint8_t*)0x7fff001fee93 = t263;
    *(uint8_t*)0x7fff001fee92 = t264;
    *(uint8_t*)0x7fff001fee91 = t265;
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
    *(uint8_t*)0x7fff001feecf = t266;
    *(uint8_t*)0x7fff001feece = t267;
    *(uint8_t*)0x7fff001feecd = t268;
    *(uint8_t*)0x7fff001feecc = t269;
    *(uint8_t*)0x7fff001feecb = t270;
    *(uint8_t*)0x7fff001feeca = t271;
    *(uint8_t*)0x7fff001feec9 = t272;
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
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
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
    *(uint8_t*)0x7fff001fef2f = t280;
    *(uint8_t*)0x7fff001fef2e = t281;
    *(uint8_t*)0x7fff001fef2d = t282;
    *(uint8_t*)0x7fff001fef2c = t283;
    *(uint8_t*)0x7fff001fef2b = t284;
    *(uint8_t*)0x7fff001fef2a = t285;
    *(uint8_t*)0x7fff001fef29 = t286;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t287;
    *(uint8_t*)0x7fff001fef3e = t288;
    *(uint8_t*)0x7fff001fef3d = t289;
    *(uint8_t*)0x7fff001fef3c = t290;
    *(uint8_t*)0x7fff001fef3b = t291;
    *(uint8_t*)0x7fff001fef3a = t292;
    *(uint8_t*)0x7fff001fef39 = t293;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t294;
    *(uint8_t*)0x7fff001fef46 = t295;
    *(uint8_t*)0x7fff001fef45 = t296;
    *(uint8_t*)0x7fff001fef44 = t297;
    *(uint8_t*)0x7fff001fef43 = t298;
    *(uint8_t*)0x7fff001fef42 = t299;
    *(uint8_t*)0x7fff001fef41 = t300;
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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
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
    *(uint8_t*)0x7fff001fef97 = t308;
    *(uint8_t*)0x7fff001fef96 = t309;
    *(uint8_t*)0x7fff001fef95 = t310;
    *(uint8_t*)0x7fff001fef94 = t311;
    *(uint8_t*)0x7fff001fef93 = t312;
    *(uint8_t*)0x7fff001fef92 = t313;
    *(uint8_t*)0x7fff001fef91 = t314;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t315;
    *(uint8_t*)0x7fff001fef9e = t316;
    *(uint8_t*)0x7fff001fef9d = t317;
    *(uint8_t*)0x7fff001fef9c = t318;
    *(uint8_t*)0x7fff001fef9b = t319;
    *(uint8_t*)0x7fff001fef9a = t320;
    *(uint8_t*)0x7fff001fef99 = t321;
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
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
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

    // 0x14043b2a0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413e7da1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413e7db2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b7424c: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b7425b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xd8;
    *(uint8_t*)0x7fff001fed6e = 0x83;
    *(uint8_t*)0x7fff001fed6d = 0x27;
    *(uint8_t*)0x7fff001fed6c = 0xae;
    *(uint8_t*)0x7fff001fed6b = 0x98;
    *(uint8_t*)0x7fff001fed6a = 0xbb;
    *(uint8_t*)0x7fff001fed69 = 0x6c;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141b74267: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t329;
    *(uint8_t*)0x7fff001fed9e = t330;
    *(uint8_t*)0x7fff001fed9d = t331;
    *(uint8_t*)0x7fff001fed9c = t332;
    *(uint8_t*)0x7fff001fed9b = t333;
    *(uint8_t*)0x7fff001fed9a = t334;
    *(uint8_t*)0x7fff001fed99 = t335;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x141b74273: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t336;
    *(uint8_t*)0x7fff001feda6 = t337;
    *(uint8_t*)0x7fff001feda5 = t338;
    *(uint8_t*)0x7fff001feda4 = t339;
    *(uint8_t*)0x7fff001feda3 = t340;
    *(uint8_t*)0x7fff001feda2 = t341;
    *(uint8_t*)0x7fff001feda1 = t342;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x141b7427f: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v2831;

    // 0x141b742b0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x771fbe4d05a5b34e;

    // 0x141b742d9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t343;
    *(uint8_t*)0x7fff001fedd6 = t344;
    *(uint8_t*)0x7fff001fedd5 = t345;
    *(uint8_t*)0x7fff001fedd4 = t346;
    *(uint8_t*)0x7fff001fedd3 = t347;
    *(uint8_t*)0x7fff001fedd2 = t348;
    *(uint8_t*)0x7fff001fedd1 = t349;
    *(uint64_t*)0x7fff001fedd0 = v2906;

    // 0x141b742f7: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2941;

    // 0x141b74303: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t350;
    *(uint8_t*)0x7fff001fed8e = t351;
    *(uint8_t*)0x7fff001fed8d = t352;
    *(uint8_t*)0x7fff001fed8c = t353;
    *(uint8_t*)0x7fff001fed8b = t354;
    *(uint8_t*)0x7fff001fed8a = t355;
    *(uint8_t*)0x7fff001fed89 = t356;
    *(uint64_t*)0x7fff001fed88 = v2954;

    // 0x141b74312: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2967;

    // 0x141b74326: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t357;
    *(uint8_t*)0x7fff001fed16 = t358;
    *(uint8_t*)0x7fff001fed15 = t359;
    *(uint8_t*)0x7fff001fed14 = t360;
    *(uint8_t*)0x7fff001fed13 = t361;
    *(uint8_t*)0x7fff001fed12 = t362;
    *(uint8_t*)0x7fff001fed11 = t363;
    *(uint64_t*)0x7fff001fed10 = v2982;

    // 0x141b74335: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t364;
    *(uint8_t*)0x7fff001fed0e = t365;
    *(uint8_t*)0x7fff001fed0d = t366;
    *(uint8_t*)0x7fff001fed0c = t367;
    *(uint8_t*)0x7fff001fed0b = t368;
    *(uint8_t*)0x7fff001fed0a = t369;
    *(uint8_t*)0x7fff001fed09 = t370;
    *(uint64_t*)0x7fff001fed08 = v2995;

    // 0x141b74344: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t371;
    *(uint8_t*)0x7fff001fee06 = t372;
    *(uint8_t*)0x7fff001fee05 = t373;
    *(uint8_t*)0x7fff001fee04 = t374;
    *(uint8_t*)0x7fff001fee03 = t375;
    *(uint8_t*)0x7fff001fee02 = t376;
    *(uint8_t*)0x7fff001fee01 = t377;
    *(uint64_t*)0x7fff001fee00 = v3008;

    // 0x141b74350: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t378;
    *(uint8_t*)0x7fff001fed06 = t379;
    *(uint8_t*)0x7fff001fed05 = t380;
    *(uint8_t*)0x7fff001fed04 = t381;
    *(uint8_t*)0x7fff001fed03 = t382;
    *(uint8_t*)0x7fff001fed02 = t383;
    *(uint8_t*)0x7fff001fed01 = t384;
    *(uint64_t*)0x7fff001fed00 = v3021;

    // 0x141b7435f: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t385;
    *(uint8_t*)0x7fff001fed86 = t386;
    *(uint8_t*)0x7fff001fed85 = t387;
    *(uint8_t*)0x7fff001fed84 = t388;
    *(uint8_t*)0x7fff001fed83 = t389;
    *(uint8_t*)0x7fff001fed82 = t390;
    *(uint8_t*)0x7fff001fed81 = t391;
    *(uint64_t*)0x7fff001fed80 = v3034;

    // 0x141b74370: mov qword ptr [r9 + rdi], r10
    *(uint8_t*)0x7fff001fed97 = t357;
    *(uint8_t*)0x7fff001fed96 = t358;
    *(uint8_t*)0x7fff001fed95 = t359;
    *(uint8_t*)0x7fff001fed94 = t360;
    *(uint8_t*)0x7fff001fed93 = t361;
    *(uint8_t*)0x7fff001fed92 = t362;
    *(uint8_t*)0x7fff001fed91 = t363;
    *(uint64_t*)0x7fff001fed90 = v2982;

    // 0x141b743a8: mov qword ptr [r9 + rdi], rax
    *(uint8_t*)0x7fff001fed97 = t343;
    *(uint8_t*)0x7fff001fed96 = t344;
    *(uint8_t*)0x7fff001fed95 = t345;
    *(uint8_t*)0x7fff001fed94 = t346;
    *(uint8_t*)0x7fff001fed93 = t347;
    *(uint8_t*)0x7fff001fed92 = t348;
    *(uint8_t*)0x7fff001fed91 = t349;
    *(uint64_t*)0x7fff001fed90 = v2906;

    // 0x141b743e0: mov qword ptr [r9 + rdi], rdx
    *(uint8_t*)0x7fff001fed97 = t392;
    *(uint8_t*)0x7fff001fed96 = t393;
    *(uint8_t*)0x7fff001fed95 = t394;
    *(uint8_t*)0x7fff001fed94 = t395;
    *(uint8_t*)0x7fff001fed93 = t396;
    *(uint8_t*)0x7fff001fed92 = t397;
    *(uint8_t*)0x7fff001fed91 = t398;
    *(uint64_t*)0x7fff001fed90 = v2980;

    // 0x141b74418: mov qword ptr [rdi + rax], rsi
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x141b74450: mov qword ptr [rdi + rax], r11
    *(uint8_t*)0x7fff001fed97 = t399;
    *(uint8_t*)0x7fff001fed96 = t400;
    *(uint8_t*)0x7fff001fed95 = t401;
    *(uint8_t*)0x7fff001fed94 = t402;
    *(uint8_t*)0x7fff001fed93 = t403;
    *(uint8_t*)0x7fff001fed92 = t404;
    *(uint8_t*)0x7fff001fed91 = t405;
    *(uint64_t*)0x7fff001fed90 = v2939;

    // 0x141b74488: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001fed97 = t378;
    *(uint8_t*)0x7fff001fed96 = t379;
    *(uint8_t*)0x7fff001fed95 = t380;
    *(uint8_t*)0x7fff001fed94 = t381;
    *(uint8_t*)0x7fff001fed93 = t382;
    *(uint8_t*)0x7fff001fed92 = t383;
    *(uint8_t*)0x7fff001fed91 = t384;
    *(uint64_t*)0x7fff001fed90 = v3021;

    // 0x141b744c0: mov qword ptr [rsi + rax], r14
    *(uint8_t*)0x7fff001fed97 = t364;
    *(uint8_t*)0x7fff001fed96 = t365;
    *(uint8_t*)0x7fff001fed95 = t366;
    *(uint8_t*)0x7fff001fed94 = t367;
    *(uint8_t*)0x7fff001fed93 = t368;
    *(uint8_t*)0x7fff001fed92 = t369;
    *(uint8_t*)0x7fff001fed91 = t370;
    *(uint64_t*)0x7fff001fed90 = v2995;

    // 0x141b744fc: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fed97 = t406;
    *(uint8_t*)0x7fff001fed96 = t407;
    *(uint8_t*)0x7fff001fed95 = t408;
    *(uint8_t*)0x7fff001fed94 = t409;
    *(uint8_t*)0x7fff001fed93 = t410;
    *(uint8_t*)0x7fff001fed92 = t411;
    *(uint8_t*)0x7fff001fed91 = t412;
    *(uint64_t*)0x7fff001fed90 = v3483;

    // 0x141b7451a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3507;

    // 0x141b74553: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3577;

    // 0x141b7459e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xac;
    *(uint8_t*)0x7fff001fed26 = 0x69;
    *(uint8_t*)0x7fff001fed25 = 0x13;
    *(uint8_t*)0x7fff001fed24 = 0x93;
    *(uint8_t*)0x7fff001fed23 = 0xb3;
    *(uint8_t*)0x7fff001fed22 = 0x81;
    *(uint8_t*)0x7fff001fed21 = 0x19;
    *(uint64_t*)0x7fff001fed20 = v3645;

    // 0x141b745a5: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2844;

    // 0x141b745af: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x4f;
    *(uint8_t*)0x7fff001fed2e = 0xf5;
    *(uint8_t*)0x7fff001fed2d = 0x28;
    *(uint8_t*)0x7fff001fed2c = 0xe5;
    *(uint8_t*)0x7fff001fed2b = 0xcf;
    *(uint8_t*)0x7fff001fed2a = 0x26;
    *(uint8_t*)0x7fff001fed29 = 0x2a;
    *(uint64_t*)0x7fff001fed28 = v3675;

    // 0x141b745bd: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3702;

    // 0x141b745ce: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x53;
    *(uint8_t*)0x7fff001fedae = 0x97;
    *(uint8_t*)0x7fff001fedad = 0x6c;
    *(uint8_t*)0x7fff001fedac = 0x6b;
    *(uint8_t*)0x7fff001fedab = 0x4c;
    *(uint8_t*)0x7fff001fedaa = 0x9e;
    *(uint8_t*)0x7fff001feda9 = 0xd6;
    *(uint64_t*)0x7fff001feda8 = v3719;

    // 0x141b745d9: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2874;

    // 0x141b745e9: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfbcba467f36742ea;

    // 0x141b745f0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3770;

    // 0x141b74614: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3829;

    // 0x141b74669: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x141b746a4: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b746ae: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b746e9: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b746f9: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b74710: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b7473c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4280;

    // 0x141b7476b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4340;

    // 0x141b74779: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc4561c6042e5157b;

    // 0x141b7477c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141b7478c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc4561c6042e5157c;

    // 0x141b747a2: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fed90 = v4394;

    // 0x141b7482c: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3598;

    // 0x141b74863: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4587;

    // 0x141b74941: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4390;

    // 0x141b7494c: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v4857;

    // 0x141b74953: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xed;
    *(uint64_t*)0x7fff001fed48 = v4872;

    // 0x141b7495e: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4891;

    // 0x141b74969: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4906;

    // 0x141b74970: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t413;
    *(uint8_t*)0x7fff001fed36 = t414;
    *(uint8_t*)0x7fff001fed35 = t415;
    *(uint8_t*)0x7fff001fed34 = t416;
    *(uint8_t*)0x7fff001fed33 = t417;
    *(uint8_t*)0x7fff001fed32 = t418;
    *(uint8_t*)0x7fff001fed31 = t419;
    *(uint64_t*)0x7fff001fed30 = v4921;

    // 0x141b749c5: cmp r11, rcx
    *(bytes<0>*)<sym> = t420;

    // 0x141b749d0: and ecx, eax
    *(bytes<0>*)<sym> = t421;

    // 0x141b749d5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t422;
    *(uint8_t*)0x7fff001fede6 = t423;
    *(uint8_t*)0x7fff001fede5 = t424;
    *(uint8_t*)0x7fff001fede4 = t425;
    *(uint8_t*)0x7fff001fede3 = t426;
    *(uint8_t*)0x7fff001fede2 = t427;
    *(uint8_t*)0x7fff001fede1 = t428;
    *(uint64_t*)0x7fff001fede0 = v5038;

    // 0x141b74ad1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5329;

    // 0x141b74b2e: mov qword ptr [rcx + rdx], r8
    *(uint64_t*)0x7fff001fed90 = v5423;

    // 0x141b74b32: and ebx, esi
    *(bytes<0>*)<sym> = t429;

    // 0x141b74b34: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t430;
    *(uint8_t*)0x7fff001fee1e = t431;
    *(uint8_t*)0x7fff001fee1d = t432;
    *(uint8_t*)0x7fff001fee1c = t433;
    *(uint8_t*)0x7fff001fee1b = t434;
    *(uint8_t*)0x7fff001fee1a = t435;
    *(uint8_t*)0x7fff001fee19 = t436;
    *(uint64_t*)0x7fff001fee18 = v5437;

    // 0x141b74c22: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5721;

    // 0x141b74c6a: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0xb9;
    *(uint8_t*)0x7fff001ff00e = 0x14;
    *(uint8_t*)0x7fff001ff00d = 0x61;
    *(uint8_t*)0x7fff001ff00c = 0x89;
    *(uint8_t*)0x7fff001ff00b = 0xb3;
    *(uint8_t*)0x7fff001ff00a = 0x63;
    *(uint8_t*)0x7fff001ff009 = 0xb;
    *(uint64_t*)0x7fff001ff008 = v5793;

    // 0x141b74c85: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbc6aa92e35198dce;

    // 0x141b74c98: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5847;

    // 0x141b74ccb: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x32;
    *(uint8_t*)0x7fff001fed3e = 0x53;
    *(uint8_t*)0x7fff001fed3d = 0xab;
    *(uint8_t*)0x7fff001fed3c = 0xa4;
    *(uint8_t*)0x7fff001fed3b = 0x47;
    *(uint8_t*)0x7fff001fed3a = 0xa8;
    *(uint8_t*)0x7fff001fed39 = 0x43;
    *(uint64_t*)0x7fff001fed38 = v5918;

    // 0x141b74cd8: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t437;
    *(uint8_t*)0x7fff001fed66 = t438;
    *(uint8_t*)0x7fff001fed65 = t439;
    *(uint8_t*)0x7fff001fed64 = t440;
    *(uint8_t*)0x7fff001fed63 = t441;
    *(uint8_t*)0x7fff001fed62 = t442;
    *(uint8_t*)0x7fff001fed61 = t443;
    *(uint64_t*)0x7fff001fed60 = v5511;

    // 0x141b74dc5: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6199;

    // 0x141b74ddf: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x53;
    *(uint8_t*)0x7fff001fedbe = 0x97;
    *(uint8_t*)0x7fff001fedbd = 0x6c;
    *(uint8_t*)0x7fff001fedbc = 0x6b;
    *(uint8_t*)0x7fff001fedbb = 0x4c;
    *(uint8_t*)0x7fff001fedba = 0x9e;
    *(uint8_t*)0x7fff001fedb9 = 0xd6;
    *(uint64_t*)0x7fff001fedb8 = v6227;

    // 0x141b74df5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6244;

    // 0x141b74e2c: mov qword ptr [r13 + r15], rcx
    *(uint8_t*)0x7fff001fed97 = 0x45;
    *(uint8_t*)0x7fff001fed96 = 0x78;
    *(uint8_t*)0x7fff001fed95 = 0x1b;
    *(uint8_t*)0x7fff001fed94 = 0x59;
    *(uint8_t*)0x7fff001fed93 = 0x8;
    *(uint8_t*)0x7fff001fed92 = 0x4;
    *(uint8_t*)0x7fff001fed91 = 0xef;
    *(uint64_t*)0x7fff001fed90 = v6301;

    // 0x141b74e48: cmp r14, rcx
    *(bytes<0>*)<sym> = t444;

    // 0x141b74e5c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6357;

    // 0x141b74ec7: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t445;
    *(uint8_t*)0x7fff001fedce = t446;
    *(uint8_t*)0x7fff001fedcd = t447;
    *(uint8_t*)0x7fff001fedcc = t448;
    *(uint8_t*)0x7fff001fedcb = t449;
    *(uint8_t*)0x7fff001fedca = t450;
    *(uint8_t*)0x7fff001fedc9 = t451;
    *(uint64_t*)0x7fff001fedc8 = v6505;

    // 0x141b74f0e: and r8d, 0x152759
    *(bytes<0>*)<sym> = t452;

    // 0x141b74f15: cmp rdi, rsi
    *(bytes<0>*)<sym> = t453;

    // 0x141b74f18: adc edx, 0
    *(bytes<0>*)<sym> = t454;

    // 0x141b74f1e: cmp rdi, rax
    *(bytes<0>*)<sym> = t455;

    // 0x141b74f21: sbb edx, r8d
    *(bytes<0>*)<sym> = t456;

    // 0x141b74f24: add edx, 0xa93ac
    *(bytes<0>*)<sym> = t457;

    // 0x141b74f3c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t458;
    *(uint8_t*)0x7fff001fee1e = t459;
    *(uint8_t*)0x7fff001fee1d = t460;
    *(uint8_t*)0x7fff001fee1c = t461;
    *(uint8_t*)0x7fff001fee1b = t462;
    *(uint8_t*)0x7fff001fee1a = t463;
    *(uint8_t*)0x7fff001fee19 = t464;
    *(uint64_t*)0x7fff001fee18 = v6656;

    // 0x141b74f6d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t465;
    *(uint8_t*)0x7fff001fedb6 = t466;
    *(uint8_t*)0x7fff001fedb5 = t467;
    *(uint8_t*)0x7fff001fedb4 = t468;
    *(uint8_t*)0x7fff001fedb3 = t469;
    *(uint8_t*)0x7fff001fedb2 = t470;
    *(uint8_t*)0x7fff001fedb1 = t471;
    *(uint64_t*)0x7fff001fedb0 = v6705;

    // 0x141b74fd2: cmp r9d, esi
    *(bytes<0>*)<sym> = 0xfff2df00;

    // 0x141b74fd9: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xfff699c1;

    // 0x141b7501c: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x194b3f;

    // 0x141b7502b: cmp edi, r14d
    *(bytes<0>*)<sym> = 0xfff94b3f;

    // 0x141b75034: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0xf5e73;

    // 0x141b7506d: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0xfffac512;

    // 0x141b75077: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xfff7be6c;

    // 0x141b75088: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x17be6c;

    // 0x141b75138: mov qword ptr [rdi], rcx
    *(uint8_t*)0x7fff001fee47 = t472;
    *(uint8_t*)0x7fff001fee46 = t473;
    *(uint8_t*)0x7fff001fee45 = t474;
    *(uint8_t*)0x7fff001fee44 = t475;
    *(uint8_t*)0x7fff001fee43 = t476;
    *(uint8_t*)0x7fff001fee42 = t477;
    *(uint8_t*)0x7fff001fee41 = t478;
    *(uint64_t*)0x7fff001fee40 = v7409;

    // 0x141b7513b: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t479;
    *(uint8_t*)0x7fff001fee4e = t480;
    *(uint8_t*)0x7fff001fee4d = t481;
    *(uint8_t*)0x7fff001fee4c = t482;
    *(uint8_t*)0x7fff001fee4b = t483;
    *(uint8_t*)0x7fff001fee4a = t484;
    *(uint8_t*)0x7fff001fee49 = t485;
    *(uint64_t*)0x7fff001fee48 = v7399;

    // 0x141b75168: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t486;
    *(uint8_t*)0x7fff001fee76 = t487;
    *(uint8_t*)0x7fff001fee75 = t488;
    *(uint8_t*)0x7fff001fee74 = t489;
    *(uint8_t*)0x7fff001fee73 = t490;
    *(uint8_t*)0x7fff001fee72 = t491;
    *(uint8_t*)0x7fff001fee71 = t492;
    *(uint64_t*)0x7fff001fee70 = v7476;

    // 0x141b75197: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t493;
    *(uint8_t*)0x7fff001fedd6 = t494;
    *(uint8_t*)0x7fff001fedd5 = t495;
    *(uint8_t*)0x7fff001fedd4 = t496;
    *(uint8_t*)0x7fff001fedd3 = t497;
    *(uint8_t*)0x7fff001fedd2 = t498;
    *(uint8_t*)0x7fff001fedd1 = t499;
    *(uint64_t*)0x7fff001fedd0 = v7543;

    // 0x141b751a2: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t500;
    *(uint8_t*)0x7fff001fee96 = t501;
    *(uint8_t*)0x7fff001fee95 = t502;
    *(uint8_t*)0x7fff001fee94 = t503;
    *(uint8_t*)0x7fff001fee93 = t504;
    *(uint8_t*)0x7fff001fee92 = t505;
    *(uint8_t*)0x7fff001fee91 = t506;
    *(uint64_t*)0x7fff001fee90 = v7565;

    // 0x141b751e1: or r9d, r11d
    *(bytes<0>*)<sym> = t507;

    // 0x141b751e4: cmp rdi, r8
    *(bytes<0>*)<sym> = t508;

    // 0x141b751e7: adc edx, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x141b751ed: cmp rdi, rsi
    *(bytes<0>*)<sym> = t510;

    // 0x141b751f0: sbb edx, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x141b7520b: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t512;
    *(uint8_t*)0x7fff001fef2e = t513;
    *(uint8_t*)0x7fff001fef2d = t514;
    *(uint8_t*)0x7fff001fef2c = t515;
    *(uint8_t*)0x7fff001fef2b = t516;
    *(uint8_t*)0x7fff001fef2a = t517;
    *(uint8_t*)0x7fff001fef29 = t518;
    *(uint64_t*)0x7fff001fef28 = v7722;

    // 0x141b7524f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t519;
    *(uint8_t*)0x7fff001fee0e = t520;
    *(uint8_t*)0x7fff001fee0d = t521;
    *(uint8_t*)0x7fff001fee0c = t522;
    *(uint8_t*)0x7fff001fee0b = t523;
    *(uint8_t*)0x7fff001fee0a = t524;
    *(uint8_t*)0x7fff001fee09 = t525;
    *(uint64_t*)0x7fff001fee08 = v7781;

    // 0x141b75287: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t526;
    *(uint8_t*)0x7fff001fee06 = t527;
    *(uint8_t*)0x7fff001fee05 = t528;
    *(uint8_t*)0x7fff001fee04 = t529;
    *(uint8_t*)0x7fff001fee03 = t530;
    *(uint8_t*)0x7fff001fee02 = t531;
    *(uint8_t*)0x7fff001fee01 = t532;
    *(uint64_t*)0x7fff001fee00 = v7837;

    // 0x141b752e4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t533;
    *(uint8_t*)0x7fff001fee16 = t534;
    *(uint8_t*)0x7fff001fee15 = t535;
    *(uint8_t*)0x7fff001fee14 = t536;
    *(uint8_t*)0x7fff001fee13 = t537;
    *(uint8_t*)0x7fff001fee12 = t538;
    *(uint8_t*)0x7fff001fee11 = t539;
    *(uint64_t*)0x7fff001fee10 = v7964;

    // 0x141b75300: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7999;

    // 0x141b75356: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8098;

    // 0x141b75399: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t540;
    *(uint8_t*)0x7fff001fef36 = t541;
    *(uint8_t*)0x7fff001fef35 = t542;
    *(uint8_t*)0x7fff001fef34 = t543;
    *(uint8_t*)0x7fff001fef33 = t544;
    *(uint8_t*)0x7fff001fef32 = t545;
    *(uint8_t*)0x7fff001fef31 = t546;
    *(uint64_t*)0x7fff001fef30 = v8202;

    // 0x141b753b9: mov qword ptr [rdi + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t547;
    *(uint8_t*)0x7fff001fef66 = t548;
    *(uint8_t*)0x7fff001fef65 = t549;
    *(uint8_t*)0x7fff001fef64 = t550;
    *(uint8_t*)0x7fff001fef63 = t551;
    *(uint8_t*)0x7fff001fef62 = t552;
    *(uint8_t*)0x7fff001fef61 = t553;
    *(uint64_t*)0x7fff001fef60 = v8239;

    // 0x141b75407: mov qword ptr [rdi + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t554;
    *(uint8_t*)0x7fff001fef9e = t555;
    *(uint8_t*)0x7fff001fef9d = t556;
    *(uint8_t*)0x7fff001fef9c = t557;
    *(uint8_t*)0x7fff001fef9b = t558;
    *(uint8_t*)0x7fff001fef9a = t559;
    *(uint8_t*)0x7fff001fef99 = t560;
    *(uint64_t*)0x7fff001fef98 = v8345;

    // 0x141b75421: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t561;
    *(uint8_t*)0x7fff001fefb6 = t562;
    *(uint8_t*)0x7fff001fefb5 = t563;
    *(uint8_t*)0x7fff001fefb4 = t564;
    *(uint8_t*)0x7fff001fefb3 = t565;
    *(uint8_t*)0x7fff001fefb2 = t566;
    *(uint8_t*)0x7fff001fefb1 = t567;
    *(uint64_t*)0x7fff001fefb0 = v8382;

    // 0x141b7546e: mov qword ptr [rdi + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t568;
    *(uint8_t*)0x7fff001fefde = t569;
    *(uint8_t*)0x7fff001fefdd = t570;
    *(uint8_t*)0x7fff001fefdc = t571;
    *(uint8_t*)0x7fff001fefdb = t572;
    *(uint8_t*)0x7fff001fefda = t573;
    *(uint8_t*)0x7fff001fefd9 = t574;
    *(uint64_t*)0x7fff001fefd8 = v8459;

    // 0x141b7549a: mov qword ptr [rdi + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x78;
    *(uint8_t*)0x7fff001fefe6 = 0x55;
    *(uint8_t*)0x7fff001fefe5 = 0xb9;
    *(uint8_t*)0x7fff001fefe4 = 0xa0;
    *(uint8_t*)0x7fff001fefe3 = 0xa7;
    *(uint8_t*)0x7fff001fefe2 = 0x48;
    *(uint8_t*)0x7fff001fefe1 = 0x47;
    *(uint64_t*)0x7fff001fefe0 = v8502;

    // 0x1404942f4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x1404942f9;

    // 0x140494301: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x43;
    *(uint64_t*)0x7fff001feff8 = 0x140494305;

    // 0xb9146189b3630be7: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t575;
    *(uint8_t*)0xb9146189b3630be7 = t575;

    // 0xb9146189b3630be9: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t576;
    *(uint8_t*)0xb9146189b3630be7 = t576;

    // 0xb9146189b3630beb: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t577;
    *(uint8_t*)0xb9146189b3630be7 = t577;

    // 0xb9146189b3630bed: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t578;
    *(uint8_t*)0xb9146189b3630be7 = t578;

    // 0xb9146189b3630bef: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t579;
    *(uint8_t*)0xb9146189b3630be7 = t579;

    // 0xb9146189b3630bf1: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t580;
    *(uint8_t*)0xb9146189b3630be7 = t580;

    // 0xb9146189b3630bf3: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t581;
    *(uint8_t*)0xb9146189b3630be7 = t581;

    // 0xb9146189b3630bf5: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t582;
    *(uint8_t*)0xb9146189b3630be7 = t582;

    // 0xb9146189b3630bf7: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t583;
    *(uint8_t*)0xb9146189b3630be7 = t583;

    // 0xb9146189b3630bf9: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t584;
    *(uint8_t*)0xb9146189b3630be7 = t584;

    // 0xb9146189b3630bfb: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t585;
    *(uint8_t*)0xb9146189b3630be7 = t585;

    // 0xb9146189b3630bfd: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t586;
    *(uint8_t*)0xb9146189b3630be7 = t586;

    // 0xb9146189b3630bff: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t587;
    *(uint8_t*)0xb9146189b3630be7 = t587;

    // 0xb9146189b3630c01: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t588;
    *(uint8_t*)0xb9146189b3630be7 = t588;

    // 0xb9146189b3630c03: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t589;
    *(uint8_t*)0xb9146189b3630be7 = t589;

    // 0xb9146189b3630c05: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t590;
    *(uint8_t*)0xb9146189b3630be7 = t590;

    // 0xb9146189b3630c07: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t591;
    *(uint8_t*)0xb9146189b3630be7 = t591;

    // 0xb9146189b3630c09: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t592;
    *(uint8_t*)0xb9146189b3630be7 = t592;

    // 0xb9146189b3630c0b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t593;
    *(uint8_t*)0xb9146189b3630be7 = t593;

    // 0xb9146189b3630c0d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t594;
    *(uint8_t*)0xb9146189b3630be7 = t594;

    // 0xb9146189b3630c0f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t595;
    *(uint8_t*)0xb9146189b3630be7 = t595;

    // 0xb9146189b3630c11: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t596;
    *(uint8_t*)0xb9146189b3630be7 = t596;

    // 0xb9146189b3630c13: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t597;
    *(uint8_t*)0xb9146189b3630be7 = t597;

    // 0xb9146189b3630c15: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t598;
    *(uint8_t*)0xb9146189b3630be7 = t598;

    // 0xb9146189b3630c17: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t599;
    *(uint8_t*)0xb9146189b3630be7 = t599;

    // 0xb9146189b3630c19: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t600;
    *(uint8_t*)0xb9146189b3630be7 = t600;

    // 0xb9146189b3630c1b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t601;
    *(uint8_t*)0xb9146189b3630be7 = t601;

    // 0xb9146189b3630c1d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t602;
    *(uint8_t*)0xb9146189b3630be7 = t602;

    // 0xb9146189b3630c1f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t603;
    *(uint8_t*)0xb9146189b3630be7 = t603;

    // 0xb9146189b3630c21: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t604;
    *(uint8_t*)0xb9146189b3630be7 = t604;

    // 0xb9146189b3630c23: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t605;
    *(uint8_t*)0xb9146189b3630be7 = t605;

    // 0xb9146189b3630c25: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t606;
    *(uint8_t*)0xb9146189b3630be7 = t606;

    // 0xb9146189b3630c27: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t607;
    *(uint8_t*)0xb9146189b3630be7 = t607;

    // 0xb9146189b3630c29: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t608;
    *(uint8_t*)0xb9146189b3630be7 = t608;

    // 0xb9146189b3630c2b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t609;
    *(uint8_t*)0xb9146189b3630be7 = t609;

    // 0xb9146189b3630c2d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t610;
    *(uint8_t*)0xb9146189b3630be7 = t610;

    // 0xb9146189b3630c2f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t611;
    *(uint8_t*)0xb9146189b3630be7 = t611;

    // 0xb9146189b3630c31: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t612;
    *(uint8_t*)0xb9146189b3630be7 = t612;

    // 0xb9146189b3630c33: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t613;
    *(uint8_t*)0xb9146189b3630be7 = t613;

    // 0xb9146189b3630c35: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t614;
    *(uint8_t*)0xb9146189b3630be7 = t614;

    // 0xb9146189b3630c37: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t615;
    *(uint8_t*)0xb9146189b3630be7 = t615;

    // 0xb9146189b3630c39: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t616;
    *(uint8_t*)0xb9146189b3630be7 = t616;

    // 0xb9146189b3630c3b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t617;
    *(uint8_t*)0xb9146189b3630be7 = t617;
```
