# Devirtualized pseudocode — chain driver_14041c928

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041c928` |
| seed | `0xe324af7a07d1097b` |
| insns_emulated | `2466` |
| expected_insns | `2405` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14048a62f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2188 |
| raw mem_writes | 2486 |
| stmts after lifting | 4674 |
| constant-only writes before fold | 3071 |
| constant-only writes after fold  | 3071 |
| byte-stores coalesced | 260 |
| stmts killed by DCE | 2436 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v5636)
    t2 = zext<?>(v5639)
    t3 = (v5640 + v5640)
    t4 = (v5655 + v5634)
    t5 = (v5657 - v5647)
    t6 = (v5665 & v5675)
    t7 = (v5684 >> 0x21)
    t8 = (v5693 >> 0x20)
    t9 = zext<?>(v5702)
   t10 = (v5710 >> 0x3)
   t11 = zext<?>(v5727)
   t12 = (v5667 & v5675)
   t13 = zext<?>(v5751)
   t14 = zext<?>(v5760)
   t15 = (v5761 << 0x21)
   t16 = (v5769 | v5736)
   t17 = (v5783 - v5776)
   t18 = (v5793 + v5776)
   t19 = (v5634 - v5776)
   t20 = (v6054 - v5776)
   t21 = (v5776 + v6050)
   t22 = (v6056 - v6050)
   t23 = (v5969 - v6050)
   t24 = -(v6325)
   t25 = zext<?>(v9589)
   t26 = zext<?>(v9592)
   t27 = (v9593 + v9593)
   t28 = (v9608 + v9587)
   t29 = (v9610 - v9600)
   t30 = (v9618 & v9628)
   t31 = (v9637 >> 0x21)
   t32 = (v9646 >> 0x20)
   t33 = zext<?>(v9655)
   t34 = (v9663 >> 0x3)
   t35 = zext<?>(v9680)
   t36 = (v9620 & v9628)
   t37 = zext<?>(v9704)
   t38 = zext<?>(v9713)
   t39 = (v9714 << 0x21)
   t40 = (v9722 | v9689)
   t41 = (v9736 - v9729)
   t42 = (v9746 + v9729)
   t43 = (v9587 - v9729)
   t44 = (v10007 - v9729)
   t45 = (v9729 + v10003)
   t46 = (v10009 - v10003)
   t47 = (v9922 - v10003)
   t48 = (v10017 + v10041)
   t49 = (v10033 - v10041)
   t50 = (v10070 + v10045)
   t51 = (v10266 - v10268)
   t52 = (v10282 - v10278)
   t53 = (v10298 + v10278)
   t54 = (v10302 + v10268)
   t55 = zext<?>(v10774)
   t56 = zext<?>(v10835)
   t57 = zext<?>(v10926)
   t58 = zext<?>(v10987)
   t59 = zext<?>(v11018)
   t60 = zext<?>(v11049)
   t61 = zext<?>(v11230)
   t62 = zext<?>(v11321)
   t63 = zext<?>(v11382)
   t64 = zext<?>(v11473)
   t65 = (v14325 - v14318)
   t66 = (v14367 + v14318)
   t67 = zext<?>(v14441)
   t68 = zext<?>(v14444)
   t69 = (v14445 + v14445)
   t70 = (v14460 + v14439)
   t71 = (v14462 - v14452)
   t72 = (v14470 & v14480)
   t73 = (v14489 >> 0x21)
   t74 = (v14498 >> 0x20)
   t75 = zext<?>(v14507)
   t76 = (v14515 >> 0x3)
   t77 = zext<?>(v14532)
   t78 = (v14472 & v14480)
   t79 = zext<?>(v14556)
   t80 = zext<?>(v14565)
   t81 = (v14566 << 0x21)
   t82 = (v14574 | v14541)
   t83 = (v14588 - v14581)
   t84 = (v14598 + v14581)
   t85 = (v14439 - v14581)
   t86 = -(v14581)
   t87 = (v14581 + v14855)
   t88 = (v14861 - v14855)
   t89 = (v14774 - v14855)
   t90 = (v14869 + v14893)
   t91 = (v14885 - v14893)
   t92 = (v15004 - v14997)
   t93 = (v15016 + v14997)
   t94 = (v15118 - v15120)
   t95 = (v15134 - v15130)
   t96 = (v15154 + v15120)
   t97 = (v15181 - v15183)
   t98 = (v15193 + v15183)
   t99 = extract<63:56>(v2048)
  t100 = extract<55:48>(v2048)
  t101 = extract<47:40>(v2048)
  t102 = extract<39:32>(v2048)
  t103 = extract<31:24>(v2048)
  t104 = extract<23:16>(v2048)
  t105 = extract<15:8>(v2048)
  t106 = extract<63:56>(v2050)
  t107 = extract<55:48>(v2050)
  t108 = extract<47:40>(v2050)
  t109 = extract<39:32>(v2050)
  t110 = extract<31:24>(v2050)
  t111 = extract<23:16>(v2050)
  t112 = extract<15:8>(v2050)
  t113 = extract<63:56>(v2054)
  t114 = extract<55:48>(v2054)
  t115 = extract<47:40>(v2054)
  t116 = extract<39:32>(v2054)
  t117 = extract<31:24>(v2054)
  t118 = extract<23:16>(v2054)
  t119 = extract<15:8>(v2054)
  t120 = extract<63:56>(v2058)
  t121 = extract<55:48>(v2058)
  t122 = extract<47:40>(v2058)
  t123 = extract<39:32>(v2058)
  t124 = extract<31:24>(v2058)
  t125 = extract<23:16>(v2058)
  t126 = extract<15:8>(v2058)
  t127 = extract<63:56>(v2056)
  t128 = extract<55:48>(v2056)
  t129 = extract<47:40>(v2056)
  t130 = extract<39:32>(v2056)
  t131 = extract<31:24>(v2056)
  t132 = extract<23:16>(v2056)
  t133 = extract<15:8>(v2056)
  t134 = extract<63:56>(v2051)
  t135 = extract<55:48>(v2051)
  t136 = extract<47:40>(v2051)
  t137 = extract<39:32>(v2051)
  t138 = extract<31:24>(v2051)
  t139 = extract<23:16>(v2051)
  t140 = extract<15:8>(v2051)
  t141 = extract<63:56>(v2053)
  t142 = extract<55:48>(v2053)
  t143 = extract<47:40>(v2053)
  t144 = extract<39:32>(v2053)
  t145 = extract<31:24>(v2053)
  t146 = extract<23:16>(v2053)
  t147 = extract<15:8>(v2053)
  t148 = extract<63:56>(v2055)
  t149 = extract<55:48>(v2055)
  t150 = extract<47:40>(v2055)
  t151 = extract<39:32>(v2055)
  t152 = extract<31:24>(v2055)
  t153 = extract<23:16>(v2055)
  t154 = extract<15:8>(v2055)
  t155 = extract<63:56>(v2057)
  t156 = extract<55:48>(v2057)
  t157 = extract<47:40>(v2057)
  t158 = extract<39:32>(v2057)
  t159 = extract<31:24>(v2057)
  t160 = extract<23:16>(v2057)
  t161 = extract<15:8>(v2057)
  t162 = extract<63:56>(v2403)
  t163 = extract<55:48>(v2403)
  t164 = extract<47:40>(v2403)
  t165 = extract<39:32>(v2403)
  t166 = extract<31:24>(v2403)
  t167 = extract<23:16>(v2403)
  t168 = extract<15:8>(v2403)
  t169 = extract<63:56>(v2059)
  t170 = extract<55:48>(v2059)
  t171 = extract<47:40>(v2059)
  t172 = extract<39:32>(v2059)
  t173 = extract<31:24>(v2059)
  t174 = extract<23:16>(v2059)
  t175 = extract<15:8>(v2059)
  t176 = extract<63:56>(v2049)
  t177 = extract<55:48>(v2049)
  t178 = extract<47:40>(v2049)
  t179 = extract<39:32>(v2049)
  t180 = extract<31:24>(v2049)
  t181 = extract<23:16>(v2049)
  t182 = extract<15:8>(v2049)
  t183 = extract<63:56>(v3309)
  t184 = extract<55:48>(v3309)
  t185 = extract<47:40>(v3309)
  t186 = extract<39:32>(v3309)
  t187 = extract<31:24>(v3309)
  t188 = extract<23:16>(v3309)
  t189 = extract<15:8>(v3309)
  t190 = extract<63:56>(v3322)
  t191 = extract<55:48>(v3322)
  t192 = extract<47:40>(v3322)
  t193 = extract<39:32>(v3322)
  t194 = extract<31:24>(v3322)
  t195 = extract<23:16>(v3322)
  t196 = extract<15:8>(v3322)
  t197 = extract<63:56>(v3335)
  t198 = extract<55:48>(v3335)
  t199 = extract<47:40>(v3335)
  t200 = extract<39:32>(v3335)
  t201 = extract<31:24>(v3335)
  t202 = extract<23:16>(v3335)
  t203 = extract<15:8>(v3335)
  t204 = extract<63:56>(v3350)
  t205 = extract<55:48>(v3350)
  t206 = extract<47:40>(v3350)
  t207 = extract<39:32>(v3350)
  t208 = extract<31:24>(v3350)
  t209 = extract<23:16>(v3350)
  t210 = extract<15:8>(v3350)
  t211 = extract<63:56>(v3363)
  t212 = extract<55:48>(v3363)
  t213 = extract<47:40>(v3363)
  t214 = extract<39:32>(v3363)
  t215 = extract<31:24>(v3363)
  t216 = extract<23:16>(v3363)
  t217 = extract<15:8>(v3363)
  t218 = extract<63:56>(v3376)
  t219 = extract<55:48>(v3376)
  t220 = extract<47:40>(v3376)
  t221 = extract<39:32>(v3376)
  t222 = extract<31:24>(v3376)
  t223 = extract<23:16>(v3376)
  t224 = extract<15:8>(v3376)
  t225 = extract<63:56>(v5579)
  t226 = extract<55:48>(v5579)
  t227 = extract<47:40>(v5579)
  t228 = extract<39:32>(v5579)
  t229 = extract<31:24>(v5579)
  t230 = extract<23:16>(v5579)
  t231 = extract<15:8>(v5579)
  t232 = extract<31:0>(v5634)
  t233 = (v5636 & 0xcc9078e8)
  t234 = (extract<31:0>(v5695) & 0x308bf3ad)
  t235 = (extract<31:0>(v5712) - 0x39920f1d)
  t236 = (extract<31:0>(v5686) + zext<?>(v5721))
  t237 = (v5677 - v5736)
  t238 = (v5727 - (v5702 + zext<?>(v5745)))
  t239 = (v5751 + 0x5845f9d6)
  t240 = extract<63:56>(v5839)
  t241 = extract<55:48>(v5839)
  t242 = extract<47:40>(v5839)
  t243 = extract<39:32>(v5839)
  t244 = extract<31:24>(v5839)
  t245 = extract<23:16>(v5839)
  t246 = extract<15:8>(v5839)
  t247 = extract<63:56>(v6121)
  t248 = extract<55:48>(v6121)
  t249 = extract<47:40>(v6121)
  t250 = extract<39:32>(v6121)
  t251 = extract<31:24>(v6121)
  t252 = extract<23:16>(v6121)
  t253 = extract<15:8>(v6121)
  t254 = extract<63:56>(v6215)
  t255 = extract<55:48>(v6215)
  t256 = extract<47:40>(v6215)
  t257 = extract<39:32>(v6215)
  t258 = extract<31:24>(v6215)
  t259 = extract<23:16>(v6215)
  t260 = extract<15:8>(v6215)
  t261 = extract<63:56>(v6357)
  t262 = extract<55:48>(v6357)
  t263 = extract<47:40>(v6357)
  t264 = extract<39:32>(v6357)
  t265 = extract<31:24>(v6357)
  t266 = extract<23:16>(v6357)
  t267 = extract<15:8>(v6357)
  t268 = extract<63:56>(v6392)
  t269 = extract<55:48>(v6392)
  t270 = extract<47:40>(v6392)
  t271 = extract<39:32>(v6392)
  t272 = extract<31:24>(v6392)
  t273 = extract<23:16>(v6392)
  t274 = extract<15:8>(v6392)
  t275 = extract<63:56>(v6731)
  t276 = extract<55:48>(v6731)
  t277 = extract<47:40>(v6731)
  t278 = extract<39:32>(v6731)
  t279 = extract<31:24>(v6731)
  t280 = extract<23:16>(v6731)
  t281 = extract<15:8>(v6731)
  t282 = extract<63:56>(v7262)
  t283 = extract<55:48>(v7262)
  t284 = extract<47:40>(v7262)
  t285 = extract<39:32>(v7262)
  t286 = extract<31:24>(v7262)
  t287 = extract<23:16>(v7262)
  t288 = extract<15:8>(v7262)
  t289 = extract<63:56>(v7275)
  t290 = extract<55:48>(v7275)
  t291 = extract<47:40>(v7275)
  t292 = extract<39:32>(v7275)
  t293 = extract<31:24>(v7275)
  t294 = extract<23:16>(v7275)
  t295 = extract<15:8>(v7275)
  t296 = extract<63:56>(v7288)
  t297 = extract<55:48>(v7288)
  t298 = extract<47:40>(v7288)
  t299 = extract<39:32>(v7288)
  t300 = extract<31:24>(v7288)
  t301 = extract<23:16>(v7288)
  t302 = extract<15:8>(v7288)
  t303 = extract<63:56>(v7303)
  t304 = extract<55:48>(v7303)
  t305 = extract<47:40>(v7303)
  t306 = extract<39:32>(v7303)
  t307 = extract<31:24>(v7303)
  t308 = extract<23:16>(v7303)
  t309 = extract<15:8>(v7303)
  t310 = extract<63:56>(v7316)
  t311 = extract<55:48>(v7316)
  t312 = extract<47:40>(v7316)
  t313 = extract<39:32>(v7316)
  t314 = extract<31:24>(v7316)
  t315 = extract<23:16>(v7316)
  t316 = extract<15:8>(v7316)
  t317 = extract<63:56>(v7329)
  t318 = extract<55:48>(v7329)
  t319 = extract<47:40>(v7329)
  t320 = extract<39:32>(v7329)
  t321 = extract<31:24>(v7329)
  t322 = extract<23:16>(v7329)
  t323 = extract<15:8>(v7329)
  t324 = extract<63:56>(v9532)
  t325 = extract<55:48>(v9532)
  t326 = extract<47:40>(v9532)
  t327 = extract<39:32>(v9532)
  t328 = extract<31:24>(v9532)
  t329 = extract<23:16>(v9532)
  t330 = extract<15:8>(v9532)
  t331 = extract<31:0>(v9587)
  t332 = (v9589 & 0xcc9078e8)
  t333 = (extract<31:0>(v9648) & 0x308bf3ad)
  t334 = (extract<31:0>(v9665) - 0x39920f1d)
  t335 = (extract<31:0>(v9639) + zext<?>(v9674))
  t336 = (v9630 - v9689)
  t337 = (v9680 - (v9655 + zext<?>(v9698)))
  t338 = (v9704 + 0x5845f9d6)
  t339 = extract<63:56>(v9792)
  t340 = extract<55:48>(v9792)
  t341 = extract<47:40>(v9792)
  t342 = extract<39:32>(v9792)
  t343 = extract<31:24>(v9792)
  t344 = extract<23:16>(v9792)
  t345 = extract<15:8>(v9792)
  t346 = extract<63:56>(v10074)
  t347 = extract<55:48>(v10074)
  t348 = extract<47:40>(v10074)
  t349 = extract<39:32>(v10074)
  t350 = extract<31:24>(v10074)
  t351 = extract<23:16>(v10074)
  t352 = extract<15:8>(v10074)
  t353 = extract<63:56>(v10168)
  t354 = extract<55:48>(v10168)
  t355 = extract<47:40>(v10168)
  t356 = extract<39:32>(v10168)
  t357 = extract<31:24>(v10168)
  t358 = extract<23:16>(v10168)
  t359 = extract<15:8>(v10168)
  t360 = extract<63:56>(v10310)
  t361 = extract<55:48>(v10310)
  t362 = extract<47:40>(v10310)
  t363 = extract<39:32>(v10310)
  t364 = extract<31:24>(v10310)
  t365 = extract<23:16>(v10310)
  t366 = extract<15:8>(v10310)
  t367 = extract<63:56>(v10345)
  t368 = extract<55:48>(v10345)
  t369 = extract<47:40>(v10345)
  t370 = extract<39:32>(v10345)
  t371 = extract<31:24>(v10345)
  t372 = extract<23:16>(v10345)
  t373 = extract<15:8>(v10345)
  t374 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v10354, v10355, v10356, v10357, v10358, v10359, v10360, v10361)
  t375 = concat(v10319, v10320, v10321, v10322, v10323, v10324, v10325, v10326, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t376 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t377 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t378 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v10256, v10257, v10258, v10259, v10260, v10261, v10262, v10263)
  t379 = concat(v10177, v10178, v10179, v10180, v10181, v10182, v10183, v10184, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t380 = concat(v10083, v10084, v10085, v10086, v10087, v10088, v10089, v10090, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t381 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t382 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v9801, v9802, v9803, v9804, v9805, v9806, v9807, v9808)
  t383 = concat(v9577, v9578, v9579, v9580, v9581, v9582, v9583, v9584, v9566, v9567, v9568, v9569, v9570, v9571, v9572, v9573)
  t384 = extract<63:56>(v10684)
  t385 = extract<55:48>(v10684)
  t386 = extract<47:40>(v10684)
  t387 = extract<39:32>(v10684)
  t388 = extract<31:24>(v10684)
  t389 = extract<23:16>(v10684)
  t390 = extract<15:8>(v10684)
  t391 = extract<63:56>(v12114)
  t392 = extract<55:48>(v12114)
  t393 = extract<47:40>(v12114)
  t394 = extract<39:32>(v12114)
  t395 = extract<31:24>(v12114)
  t396 = extract<23:16>(v12114)
  t397 = extract<15:8>(v12114)
  t398 = extract<63:56>(v12127)
  t399 = extract<55:48>(v12127)
  t400 = extract<47:40>(v12127)
  t401 = extract<39:32>(v12127)
  t402 = extract<31:24>(v12127)
  t403 = extract<23:16>(v12127)
  t404 = extract<15:8>(v12127)
  t405 = extract<63:56>(v12140)
  t406 = extract<55:48>(v12140)
  t407 = extract<47:40>(v12140)
  t408 = extract<39:32>(v12140)
  t409 = extract<31:24>(v12140)
  t410 = extract<23:16>(v12140)
  t411 = extract<15:8>(v12140)
  t412 = extract<63:56>(v12155)
  t413 = extract<55:48>(v12155)
  t414 = extract<47:40>(v12155)
  t415 = extract<39:32>(v12155)
  t416 = extract<31:24>(v12155)
  t417 = extract<23:16>(v12155)
  t418 = extract<15:8>(v12155)
  t419 = extract<63:56>(v12168)
  t420 = extract<55:48>(v12168)
  t421 = extract<47:40>(v12168)
  t422 = extract<39:32>(v12168)
  t423 = extract<31:24>(v12168)
  t424 = extract<23:16>(v12168)
  t425 = extract<15:8>(v12168)
  t426 = extract<63:56>(v12181)
  t427 = extract<55:48>(v12181)
  t428 = extract<47:40>(v12181)
  t429 = extract<39:32>(v12181)
  t430 = extract<31:24>(v12181)
  t431 = extract<23:16>(v12181)
  t432 = extract<15:8>(v12181)
  t433 = extract<63:56>(v14384)
  t434 = extract<55:48>(v14384)
  t435 = extract<47:40>(v14384)
  t436 = extract<39:32>(v14384)
  t437 = extract<31:24>(v14384)
  t438 = extract<23:16>(v14384)
  t439 = extract<15:8>(v14384)
  t440 = extract<31:0>(v14439)
  t441 = (v14441 & 0xcc9078e8)
  t442 = (extract<31:0>(v14500) & 0x308bf3ad)
  t443 = (extract<31:0>(v14517) - 0x39920f1d)
  t444 = (extract<31:0>(v14491) + zext<?>(v14526))
  t445 = (v14482 - v14541)
  t446 = (v14532 - (v14507 + zext<?>(v14550)))
  t447 = (v14556 + 0x5845f9d6)
  t448 = extract<63:56>(v14644)
  t449 = extract<55:48>(v14644)
  t450 = extract<47:40>(v14644)
  t451 = extract<39:32>(v14644)
  t452 = extract<31:24>(v14644)
  t453 = extract<23:16>(v14644)
  t454 = extract<15:8>(v14644)
  t455 = extract<63:56>(v14926)
  t456 = extract<55:48>(v14926)
  t457 = extract<47:40>(v14926)
  t458 = extract<39:32>(v14926)
  t459 = extract<31:24>(v14926)
  t460 = extract<23:16>(v14926)
  t461 = extract<15:8>(v14926)
  t462 = extract<63:56>(v15020)
  t463 = extract<55:48>(v15020)
  t464 = extract<47:40>(v15020)
  t465 = extract<39:32>(v15020)
  t466 = extract<31:24>(v15020)
  t467 = extract<23:16>(v15020)
  t468 = extract<15:8>(v15020)
  t469 = extract<63:56>(v15162)
  t470 = extract<55:48>(v15162)
  t471 = extract<47:40>(v15162)
  t472 = extract<39:32>(v15162)
  t473 = extract<31:24>(v15162)
  t474 = extract<23:16>(v15162)
  t475 = extract<15:8>(v15162)
  t476 = extract<63:56>(v15197)
  t477 = extract<55:48>(v15197)
  t478 = extract<47:40>(v15197)
  t479 = extract<39:32>(v15197)
  t480 = extract<31:24>(v15197)
  t481 = extract<23:16>(v15197)
  t482 = extract<15:8>(v15197)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c1f061: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f82d41: mov rbp, rsp
    rbp = v2783;

    // 0x140f82d4b: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140f82d53: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140f82d5f: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x140f82d81: mov r8, rax
    r8 = v2831;

    // 0x140f82d84: mov r10, rax
    r10 = v2831;

    // 0x140f82d87: xor r8, rsi
    r8 = v2833;

    // 0x140f82d8e: mov rcx, r8
    rcx = v2846;

    // 0x140f82d95: mov rax, r12
    rax = v2673;

    // 0x140f82d98: mov r9, r8
    r9 = v2846;

    // 0x140f82dba: mov r8, r10
    r8 = v2837;

    // 0x140f82dbd: mov rbx, r10
    rbx = v2837;

    // 0x140f82dc0: xor r8, rsi
    r8 = v2890;

    // 0x140f82dc7: mov rcx, r8
    rcx = v2903;

    // 0x140f82dce: mov r10, r8
    r10 = v2903;

    // 0x140f82df9: mov r8, rbx
    r8 = v2894;

    // 0x140f82dfc: mov r14, rbx
    r14 = v2894;

    // 0x140f82e03: xor r8, rsi
    r8 = v2959;

    // 0x140f82e0a: mov rcx, r8
    rcx = v2983;

    // 0x140f82e11: mov rbx, r8
    rbx = v2983;

    // 0x140f82e1b: mov rcx, r12
    rcx = v2877;

    // 0x140f82e21: mov r10, rcx
    r10 = v3014;

    // 0x140f82e52: or rcx, r11
    rcx = v2952;

    // 0x140f82e63: mov rbx, r14
    rbx = v2963;

    // 0x140f82e66: xor rbx, r11
    rbx = v3099;

    // 0x140f82e6d: mov rcx, rbx
    rcx = v3110;

    // 0x140f82e74: mov r14, rbx
    r14 = v3110;

    // 0x140f82ea7: imul rbx, rcx
    rbx = v3167;

    // 0x140f82ebe: mov rcx, rsi
    rcx = v3212;

    // 0x140f82ec8: mov rsi, r11
    rsi = v3216;

    // 0x140f82ee2: mov rsi, rcx
    rsi = v3214;

    // 0x140f82ee5: add rdi, r8
    rdi = v3263;

    // 0x140f82eef: mov r8, qword ptr [rax]
    r8 = v2710;

    // 0x140f82ef6: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140f82efe: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140f82f09: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x140f82f17: mov r15, qword ptr [rax + 0xc0]
    r15 = v2390;

    // 0x140f82f1e: mov r8, qword ptr [rax + 0xe8]
    r8 = v2051;

    // 0x140f82f2c: mov r8, qword ptr [rax + 0x158]
    r8 = v2059;

    // 0x140f82f3a: mov r8, qword ptr [rax + 0x170]
    r8 = v2049;

    // 0x140f82f48: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x140f82f74: mov r10, r13
    r10 = v2820;

    // 0x140f82f8e: mov r8, rdx
    r8 = v2805;

    // 0x140f82fe3: mov r14, rdx
    r14 = v2805;

    // 0x140f82ff3: mov rax, r15
    rax = v3348;

    // 0x140f8300e: mov r12, qword ptr [rbp - 0x70]
    r12 = v3173;

    // 0x140f83012: imul r15, r12
    r15 = v3589;

    // 0x140f8301f: mov rbx, rsi
    rbx = v3275;

    // 0x140f83029: mov rsi, rax
    rsi = v3558;

    // 0x140f83042: sub r13, r8
    r13 = v3662;

    // 0x140f83052: mov rcx, rdx
    rcx = v3551;

    // 0x140f8305b: add rcx, r8
    rcx = v3698;

    // 0x140f8305e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3436;

    // 0x140f83066: add rcx, rax
    rcx = v3706;

    // 0x140f83087: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3560;

    // 0x140f8309e: mov r13, r10
    r13 = v3426;

    // 0x140f830a4: imul rcx, r12
    rcx = v3760;

    // 0x140f830b9: sub r11, rax
    r11 = v3830;

    // 0x140f830cc: mov r11, rsi
    r11 = v3635;

    // 0x140f830d9: add r8, rax
    r8 = v3877;

    // 0x140f830e0: add r8, r14
    r8 = v3885;

    // 0x140f830e3: mov rax, qword ptr [rbp - 0x18]
    rax = v3014;

    // 0x140f830ee: imul rax, r12
    rax = v3907;

    // 0x140f830fc: add r9, rdi
    r9 = v3935;

    // 0x140f8311e: mov r10, qword ptr [rbp - 0x28]
    r10 = v2894;

    // 0x140f83122: xor r10, rdi
    r10 = v3986;

    // 0x140f83129: mov rcx, r10
    rcx = v3997;

    // 0x140f83130: mov rsi, r10
    rsi = v3997;

    // 0x140f8315f: mov r9, qword ptr [rbp - 0x68]
    r9 = v2807;

    // 0x140f83163: mov r10, r9
    r10 = v4068;

    // 0x140f83166: xor r10, rax
    r10 = v4066;

    // 0x140f8316d: mov rcx, r10
    rcx = v4079;

    // 0x140f83174: mov rdi, r10
    rdi = v4079;

    // 0x140f83197: mov r11, r9
    r11 = v4068;

    // 0x140f8319a: xor r11, r10
    r11 = v4137;

    // 0x140f831a1: mov rcx, r11
    rcx = v4148;

    // 0x140f831a8: mov rax, r11
    rax = v4148;

    // 0x140f831d3: mov r10, r9
    r10 = v4068;

    // 0x140f831d6: xor r10, rdi
    r10 = v4204;

    // 0x140f831dd: mov rcx, r10
    rcx = v4215;

    // 0x140f831e4: mov r14, r10
    r14 = v4215;

    // 0x140f83212: imul rdi, r12
    rdi = v4273;

    // 0x140f8322a: mov r14, r9
    r14 = v4068;

    // 0x140f8322d: xor r14, r11
    r14 = v4301;

    // 0x140f83234: mov rcx, r14
    rcx = v4312;

    // 0x140f8323b: mov r15, r14
    r15 = v4312;

    // 0x140f83242: shr r15, cl
    r15 = v4327;

    // 0x140f83267: mov rdx, rcx
    rdx = v4373;

    // 0x140f83278: mov r11, r9
    r11 = v4068;

    // 0x140f8327b: xor r11, r10
    r11 = v4393;

    // 0x140f83282: mov rcx, r11
    rcx = v4404;

    // 0x140f83289: mov r9, r11
    r9 = v4404;

    // 0x140f832a1: mov rcx, r9
    rcx = v4444;

    // 0x140f832b8: add rax, rdi
    rax = v4281;

    // 0x140f832c5: mov r9, qword ptr [rbp - 0x78]
    r9 = v3389;

    // 0x140f832c9: mov r11, r9
    r11 = v4496;

    // 0x140f832d3: mov rcx, r11
    rcx = v4507;

    // 0x140f832da: mov r10, r11
    r10 = v4507;

    // 0x140f832ee: mov r15, r9
    r15 = v4496;

    // 0x140f832f8: mov rcx, r15
    rcx = v4547;

    // 0x140f832ff: mov r12, r15
    r12 = v4547;

    // 0x140f83306: shr r12, cl
    r12 = v4562;

    // 0x140f83331: mov rsi, r9
    rsi = v4496;

    // 0x140f83334: mov r14, r9
    r14 = v4496;

    // 0x140f8333e: mov rcx, r14
    rcx = v4627;

    // 0x140f83345: mov r15, r14
    r15 = v4627;

    // 0x140f83369: mov r9, qword ptr [rbp - 0x20]
    r9 = v3621;

    // 0x140f83398: mov r15, rsi
    r15 = v4616;

    // 0x140f8339b: mov rdi, rsi
    rdi = v4616;

    // 0x140f833a5: mov rcx, r15
    rcx = v4741;

    // 0x140f833ac: mov r12, r15
    r12 = v4741;

    // 0x140f833bd: mov rsi, r9
    rsi = v4685;

    // 0x140f833dd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3720;

    // 0x140f833f3: mov rbx, rdx
    rbx = v4819;

    // 0x140f8340b: mov rcx, rdi
    rcx = v4848;

    // 0x140f83412: mov r11, rdi
    r11 = v4848;

    // 0x140f83429: sub r11, r13
    r11 = v4895;

    // 0x140f83448: add rcx, rax
    rcx = v4486;

    // 0x140f83462: mov r15, r9
    r15 = v4811;

    // 0x140f83465: xor r15, r11
    r15 = v4956;

    // 0x140f8346c: mov rcx, r15
    rcx = v4967;

    // 0x140f83473: mov r10, r15
    r10 = v4967;

    // 0x140f8348a: mov rdi, r9
    rdi = v4811;

    // 0x140f8348d: xor rdi, r12
    rdi = v5003;

    // 0x140f83494: mov rcx, rdi
    rcx = v5014;

    // 0x140f8349b: mov r15, rdi
    r15 = v5014;

    // 0x140f834bd: mov r11, r9
    r11 = v4811;

    // 0x140f834c0: mov r14, r9
    r14 = v4811;

    // 0x140f834c3: xor r11, rdi
    r11 = v5065;

    // 0x140f834ca: mov rcx, r11
    rcx = v5078;

    // 0x140f834d1: mov r12, r11
    r12 = v5078;

    // 0x140f834ff: mov r9, qword ptr [rbp - 0x60]
    r9 = v3426;

    // 0x140f83506: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3436;

    // 0x140f8353c: mov r11, r14
    r11 = v5069;

    // 0x140f8353f: mov r15, r14
    r15 = v5069;

    // 0x140f83542: xor r11, rdi
    r11 = v5197;

    // 0x140f83549: mov rcx, r11
    rcx = v5210;

    // 0x140f83550: mov r12, r11
    r12 = v5210;

    // 0x140f83564: mov r9, qword ptr [rbp - 0x38]
    r9 = v3947;

    // 0x140f83568: mov r14, qword ptr [rbp - 0x30]
    r14 = v4036;

    // 0x140f835aa: mov r11, r15
    r11 = v5201;

    // 0x140f835ad: xor r11, r8
    r11 = v5304;

    // 0x140f835b4: mov rcx, r11
    rcx = v5326;

    // 0x140f835bb: mov r9, r11
    r9 = v5326;

    // 0x140f835d3: mov rcx, r9
    rcx = v5366;

    // 0x140f835d9: sub rcx, r13
    rcx = v5386;

    // 0x140f835dc: sub rcx, rsi
    rcx = v5394;

    // 0x140f835df: sub rcx, rdx
    rcx = v5402;

    // 0x140f835f3: add rax, qword ptr [rbp - 0x88]
    rax = v5428;

    // 0x140f835fa: add rax, rdx
    rax = v5436;

    // 0x140f83605: add rax, rsi
    rax = v5444;

    // 0x140f83608: mov r11, qword ptr [rbp - 8]
    r11 = v4819;

    // 0x140f8360c: or r11, qword ptr [rbp - 0x90]
    r11 = v4687;

    // 0x140f83617: mov r9, qword ptr [rbp - 0x60]
    r9 = v3426;

    // 0x140f83626: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3309;

    // 0x140f8362a: sub rcx, r15
    rcx = v5520;

    // 0x140f8362d: or r11, qword ptr [rbp - 0x18]
    r11 = v4373;

    // 0x140f83631: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5156;

    // 0x140f83635: mov r12, qword ptr [rbp - 0x70]
    r12 = v3173;

    // 0x140f83639: or rsi, r12
    rsi = v5539;

    // 0x140f8363c: or rsi, r11
    rsi = v5541;

    // 0x140f8363f: or rsi, rdi
    rsi = v5548;

    // 0x140f83642: imul rcx, rsi
    rcx = v5522;

    // 0x140f83646: mov rdi, rsi
    rdi = v5555;

    // 0x140f8364d: add rcx, r15
    rcx = v5562;

    // 0x140f83669: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2859;

    // 0x140f83677: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3335;

    // 0x140f8367e: mov ecx, r15d
    rcx = t1;

    // 0x140f83681: and ecx, 0xcc9078e8
    rcx = t2;

    // 0x140f83687: add rcx, rcx
    rcx = t3;

    // 0x140f83694: add rax, r15
    rax = t4;

    // 0x140f83697: mov rdx, rax
    rdx = v5657;

    // 0x140f8369a: sub rax, rcx
    rax = t5;

    // 0x140f836a7: and rdx, r10
    rdx = t6;

    // 0x140f836aa: mov r13, r15
    r13 = v5634;

    // 0x140f836ad: shr r13, 0x21
    r13 = t7;

    // 0x140f836b1: mov rcx, r15
    rcx = v5634;

    // 0x140f836b4: shr rcx, 0x20
    rcx = t8;

    // 0x140f836b8: and ecx, 0x308bf3ad
    rcx = t9;

    // 0x140f836be: mov rsi, rdx
    rsi = v5677;

    // 0x140f836c1: shr rsi, 3
    rsi = t10;

    // 0x140f836cb: adc r13d, 0
    r13 = t11;

    // 0x140f836cf: and rax, r10
    rax = t12;

    // 0x140f836d5: sbb r13d, ecx
    r13 = t13;

    // 0x140f836d8: add r13d, 0x5845f9d6
    r13 = t14;

    // 0x140f836df: shl r13, 0x21
    r13 = t15;

    // 0x140f836e3: or r13, rax
    r13 = t16;

    // 0x140f836e6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3322;

    // 0x140f836ed: sub r8, r13
    r8 = t17;

    // 0x140f836f0: imul r8, rdi
    r8 = v5785;

    // 0x140f836fe: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2894;

    // 0x140f83702: mov rsi, rdi
    rsi = v5799;

    // 0x140f83705: xor rsi, rdx
    rsi = v5797;

    // 0x140f8370c: mov rcx, rsi
    rcx = v5810;

    // 0x140f83713: mov rax, rsi
    rax = v5810;

    // 0x140f8371d: add r8, r13
    r8 = t18;

    // 0x140f83735: mov rsi, rdi
    rsi = v5799;

    // 0x140f83738: xor rsi, rdx
    rsi = v5869;

    // 0x140f8373f: mov rcx, rsi
    rcx = v5880;

    // 0x140f83742: mov rdi, rsi
    rdi = v5880;

    // 0x140f83792: sub r15, r13
    r15 = t19;

    // 0x140f83795: imul rcx, r12
    rcx = v5961;

    // 0x140f837aa: mov rax, qword ptr [rbp - 0x68]
    rax = v2807;

    // 0x140f837ae: add rdx, rax
    rdx = v5983;

    // 0x140f837b8: or r11, r12
    r11 = v5539;

    // 0x140f837bb: imul rbx, r12
    rbx = v5587;

    // 0x140f837c9: imul rdi, r12
    rdi = v6035;

    // 0x140f837cd: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4373;

    // 0x140f837d1: or r12, rsi
    r12 = v5539;

    // 0x140f837d4: imul r12, r15
    r12 = v5969;

    // 0x140f837d8: mov rax, qword ptr [rbp - 0x78]
    rax = v3389;

    // 0x140f837dc: sub rax, r13
    rax = t20;

    // 0x140f837df: add r13, r12
    r13 = t21;

    // 0x140f837e2: sub rax, r12
    rax = t22;

    // 0x140f837e5: sub r15, r12
    r15 = t23;

    // 0x140f837ed: add r13, rax
    r13 = v6064;

    // 0x140f837f0: sub r15, rax
    r15 = v6080;

    // 0x140f837f3: mov r9, qword ptr [rbp - 0x20]
    r9 = v5156;

    // 0x140f837f7: or r9, qword ptr [rbp - 0x10]
    r9 = v5297;

    // 0x140f837ff: add r15, r13
    r15 = v6092;

    // 0x140f83809: mov rax, qword ptr [rbp - 0x98]
    rax = v5201;

    // 0x140f83810: mov r12, rax
    r12 = v6140;

    // 0x140f83830: or r10, r12
    r10 = v6178;

    // 0x140f83833: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3350;

    // 0x140f8383a: sub r15, r10
    r15 = v6199;

    // 0x140f8383d: mov r12, qword ptr [rbp - 0x30]
    r12 = v5555;

    // 0x140f83841: imul r15, r12
    r15 = v6201;

    // 0x140f83845: add r15, r10
    r15 = v6211;

    // 0x140f8385e: add r10, qword ptr [rbp - 0x28]
    r10 = v5983;

    // 0x140f83868: sub r10, rdx
    r10 = v6248;

    // 0x140f8386b: add rcx, rdx
    rcx = v6256;

    // 0x140f8387f: add rdx, r10
    rdx = v6290;

    // 0x140f83889: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3363;

    // 0x140f83890: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3404;

    // 0x140f83897: sub rcx, rdx
    rcx = v6313;

    // 0x140f8389a: imul r11, rcx
    r11 = v6317;

    // 0x140f8389e: sub rax, rdx
    rax = v6140;

    // 0x140f838a1: sub rax, r11
    rax = t24;

    // 0x140f838a8: add rax, r11
    rax = v6325;

    // 0x140f838ab: add rax, rdx
    rax = v6349;

    // 0x140f838b5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3376;

    // 0x140f838bc: mov rax, qword ptr [rbp - 0x40]
    rax = v5182;

    // 0x140f838c0: sub rcx, rax
    rcx = v6376;

    // 0x140f838c3: imul rcx, r12
    rcx = v6380;

    // 0x140f838c7: add rcx, rax
    rcx = v6388;

    // 0x140f838db: mov r8, qword ptr [rbp - 0x80]
    r8 = v3296;

    // 0x140f838e6: mov r10, rsi
    r10 = v6041;

    // 0x140f838ed: sub rax, rcx
    rax = v6378;

    // 0x140f838fa: add rdx, rax
    rdx = v6445;

    // 0x140f83907: add rsi, rcx
    rsi = v6455;

    // 0x140f8390e: add rsi, rdx
    rsi = v6457;

    // 0x140f83926: mov rsi, r8
    rsi = v6413;

    // 0x140f83929: mov rax, qword ptr [rbp - 0x58]
    rax = v4108;

    // 0x140f83951: add rcx, rdx
    rcx = v6529;

    // 0x140f8396e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3635;

    // 0x140f83985: add rdx, rcx
    rdx = v6586;

    // 0x140f839a0: sub rdi, rcx
    rdi = v6037;

    // 0x140f839b5: sub rdi, rdx
    rdi = v6627;

    // 0x140f839cc: add rbx, rcx
    rbx = v6671;

    // 0x140f839cf: add rbx, rdx
    rbx = v6679;

    // 0x140f839d2: add rbx, rsi
    rbx = v6687;

    // 0x140f839e6: mov r12, r14
    r12 = v5610;

    // 0x140f839f0: pop rbp
    rbp = v2057;

    // 0x140f82d41: mov rbp, rsp
    rbp = v6736;

    // 0x140f82d4b: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140f82d53: mov rax, qword ptr [r12 + 0xf0]
    rax = v6294;

    // 0x140f82d5f: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v6541;

    // 0x140f82d81: mov r8, rax
    r8 = v6784;

    // 0x140f82d84: mov r10, rax
    r10 = v6784;

    // 0x140f82d87: xor r8, rsi
    r8 = v6786;

    // 0x140f82d8e: mov rcx, r8
    rcx = v6799;

    // 0x140f82d95: mov rax, r12
    rax = v6721;

    // 0x140f82d98: mov r9, r8
    r9 = v6799;

    // 0x140f82dba: mov r8, r10
    r8 = v6790;

    // 0x140f82dbd: mov rbx, r10
    rbx = v6790;

    // 0x140f82dc0: xor r8, rsi
    r8 = v6843;

    // 0x140f82dc7: mov rcx, r8
    rcx = v6856;

    // 0x140f82dce: mov r10, r8
    r10 = v6856;

    // 0x140f82df9: mov r8, rbx
    r8 = v6847;

    // 0x140f82dfc: mov r14, rbx
    r14 = v6847;

    // 0x140f82e03: xor r8, rsi
    r8 = v6912;

    // 0x140f82e0a: mov rcx, r8
    rcx = v6936;

    // 0x140f82e11: mov rbx, r8
    rbx = v6936;

    // 0x140f82e1b: mov rcx, r12
    rcx = v6830;

    // 0x140f82e21: mov r10, rcx
    r10 = v6967;

    // 0x140f82e52: or rcx, r11
    rcx = v6905;

    // 0x140f82e63: mov rbx, r14
    rbx = v6916;

    // 0x140f82e66: xor rbx, r11
    rbx = v7052;

    // 0x140f82e6d: mov rcx, rbx
    rcx = v7063;

    // 0x140f82e74: mov r14, rbx
    r14 = v7063;

    // 0x140f82ea7: imul rbx, rcx
    rbx = v7120;

    // 0x140f82ebe: mov rcx, rsi
    rcx = v7165;

    // 0x140f82ec8: mov rsi, r11
    rsi = v7169;

    // 0x140f82ede: imul r8, rcx
    r8 = v7200;

    // 0x140f82ee2: mov rsi, rcx
    rsi = v7167;

    // 0x140f82eef: mov r8, qword ptr [rax]
    r8 = v5591;

    // 0x140f82ef6: mov rcx, qword ptr [rax + 8]
    rcx = v5579;

    // 0x140f82efe: mov rcx, qword ptr [rax + 0x30]
    rcx = v5839;

    // 0x140f82f09: mov rcx, qword ptr [rax + 0x88]
    rcx = v6121;

    // 0x140f82f17: mov r15, qword ptr [rax + 0xc0]
    r15 = v2390;

    // 0x140f82f1e: mov r8, qword ptr [rax + 0xe8]
    r8 = v6215;

    // 0x140f82f2c: mov r8, qword ptr [rax + 0x158]
    r8 = v6357;

    // 0x140f82f3a: mov r8, qword ptr [rax + 0x170]
    r8 = v6392;

    // 0x140f82f48: mov rax, qword ptr [rax + 0x198]
    rax = v6469;

    // 0x140f82f5d: mov rax, qword ptr [r8 + rdi]
    rax = v3497;

    // 0x140f82f74: mov r10, r13
    r10 = v6773;

    // 0x140f82f8e: mov r8, rdx
    r8 = v6758;

    // 0x140f82fbe: imul rdi, rax
    rdi = v7431;

    // 0x140f82fe3: mov r14, rdx
    r14 = v6758;

    // 0x140f82ff3: mov rax, r15
    rax = v7301;

    // 0x140f8300e: mov r12, qword ptr [rbp - 0x70]
    r12 = v7126;

    // 0x140f83012: imul r15, r12
    r15 = v7542;

    // 0x140f8301f: mov rbx, rsi
    rbx = v7228;

    // 0x140f83022: imul r8, rsi
    r8 = v7566;

    // 0x140f83029: mov rsi, rax
    rsi = v7511;

    // 0x140f83052: mov rcx, rdx
    rcx = v7504;

    // 0x140f8305e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7389;

    // 0x140f83062: imul rax, rdx
    rax = v7633;

    // 0x140f83087: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7513;

    // 0x140f8309e: mov r13, r10
    r13 = v7379;

    // 0x140f830a4: imul rcx, r12
    rcx = v7713;

    // 0x140f830af: imul rax, rbx
    rax = v7752;

    // 0x140f830cc: mov r11, rsi
    r11 = v7588;

    // 0x140f830dc: imul r14, rdx
    r14 = v7801;

    // 0x140f830e3: mov rax, qword ptr [rbp - 0x18]
    rax = v6967;

    // 0x140f830ee: imul rax, r12
    rax = v7860;

    // 0x140f830f8: imul rdi, rbx
    rdi = v7880;

    // 0x140f8311e: mov r10, qword ptr [rbp - 0x28]
    r10 = v6847;

    // 0x140f83122: xor r10, rdi
    r10 = v7939;

    // 0x140f83129: mov rcx, r10
    rcx = v7950;

    // 0x140f83130: mov rsi, r10
    rsi = v7950;

    // 0x140f8315f: mov r9, qword ptr [rbp - 0x68]
    r9 = v6760;

    // 0x140f83163: mov r10, r9
    r10 = v8021;

    // 0x140f83166: xor r10, rax
    r10 = v8019;

    // 0x140f8316d: mov rcx, r10
    rcx = v8032;

    // 0x140f83174: mov rdi, r10
    rdi = v8032;

    // 0x140f83197: mov r11, r9
    r11 = v8021;

    // 0x140f8319a: xor r11, r10
    r11 = v8090;

    // 0x140f831a1: mov rcx, r11
    rcx = v8101;

    // 0x140f831a8: mov rax, r11
    rax = v8101;

    // 0x140f831d3: mov r10, r9
    r10 = v8021;

    // 0x140f831d6: xor r10, rdi
    r10 = v8157;

    // 0x140f831dd: mov rcx, r10
    rcx = v8168;

    // 0x140f831e4: mov r14, r10
    r14 = v8168;

    // 0x140f83212: imul rdi, r12
    rdi = v8226;

    // 0x140f8322a: mov r14, r9
    r14 = v8021;

    // 0x140f8322d: xor r14, r11
    r14 = v8254;

    // 0x140f83234: mov rcx, r14
    rcx = v8265;

    // 0x140f8323b: mov r15, r14
    r15 = v8265;

    // 0x140f83242: shr r15, cl
    r15 = v8280;

    // 0x140f83267: mov rdx, rcx
    rdx = v8326;

    // 0x140f83278: mov r11, r9
    r11 = v8021;

    // 0x140f8327b: xor r11, r10
    r11 = v8346;

    // 0x140f83282: mov rcx, r11
    rcx = v8357;

    // 0x140f83289: mov r9, r11
    r9 = v8357;

    // 0x140f832a1: mov rcx, r9
    rcx = v8397;

    // 0x140f832b8: add rax, rdi
    rax = v8234;

    // 0x140f832c5: mov r9, qword ptr [rbp - 0x78]
    r9 = v7342;

    // 0x140f832c9: mov r11, r9
    r11 = v8449;

    // 0x140f832d3: mov rcx, r11
    rcx = v8460;

    // 0x140f832da: mov r10, r11
    r10 = v8460;

    // 0x140f832ee: mov r15, r9
    r15 = v8449;

    // 0x140f832f8: mov rcx, r15
    rcx = v8500;

    // 0x140f832ff: mov r12, r15
    r12 = v8500;

    // 0x140f83331: mov rsi, r9
    rsi = v8449;

    // 0x140f83334: mov r14, r9
    r14 = v8449;

    // 0x140f8333e: mov rcx, r14
    rcx = v8580;

    // 0x140f83345: mov r15, r14
    r15 = v8580;

    // 0x140f83369: mov r9, qword ptr [rbp - 0x20]
    r9 = v7574;

    // 0x140f83384: imul r13, rdx
    r13 = v8660;

    // 0x140f83398: mov r15, rsi
    r15 = v8569;

    // 0x140f8339b: mov rdi, rsi
    rdi = v8569;

    // 0x140f833a5: mov rcx, r15
    rcx = v8694;

    // 0x140f833ac: mov r12, r15
    r12 = v8694;

    // 0x140f833bd: mov rsi, r9
    rsi = v8638;

    // 0x140f833dd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7673;

    // 0x140f833f3: mov rbx, rdx
    rbx = v8772;

    // 0x140f8340b: mov rcx, rdi
    rcx = v8801;

    // 0x140f83412: mov r11, rdi
    r11 = v8801;

    // 0x140f8343d: lea rcx, [rsi + r13]
    rcx = v8668;

    // 0x140f83462: mov r15, r9
    r15 = v8764;

    // 0x140f83465: xor r15, r11
    r15 = v8909;

    // 0x140f8346c: mov rcx, r15
    rcx = v8920;

    // 0x140f83473: mov r10, r15
    r10 = v8920;

    // 0x140f8348a: mov rdi, r9
    rdi = v8764;

    // 0x140f8348d: xor rdi, r12
    rdi = v8956;

    // 0x140f83494: mov rcx, rdi
    rcx = v8967;

    // 0x140f8349b: mov r15, rdi
    r15 = v8967;

    // 0x140f834bd: mov r11, r9
    r11 = v8764;

    // 0x140f834c0: mov r14, r9
    r14 = v8764;

    // 0x140f834c3: xor r11, rdi
    r11 = v9018;

    // 0x140f834ca: mov rcx, r11
    rcx = v9031;

    // 0x140f834d1: mov r12, r11
    r12 = v9031;

    // 0x140f834ff: mov r9, qword ptr [rbp - 0x60]
    r9 = v7379;

    // 0x140f83506: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7389;

    // 0x140f83515: imul rdx, r9
    rdx = v8901;

    // 0x140f8353c: mov r11, r14
    r11 = v9022;

    // 0x140f8353f: mov r15, r14
    r15 = v9022;

    // 0x140f83542: xor r11, rdi
    r11 = v9150;

    // 0x140f83549: mov rcx, r11
    rcx = v9163;

    // 0x140f83550: mov r12, r11
    r12 = v9163;

    // 0x140f83564: mov r9, qword ptr [rbp - 0x38]
    r9 = v7900;

    // 0x140f83568: mov r14, qword ptr [rbp - 0x30]
    r14 = v7989;

    // 0x140f835aa: mov r11, r15
    r11 = v9154;

    // 0x140f835ad: xor r11, r8
    r11 = v9257;

    // 0x140f835b4: mov rcx, r11
    rcx = v9279;

    // 0x140f835bb: mov r9, r11
    r9 = v9279;

    // 0x140f835d3: mov rcx, r9
    rcx = v9319;

    // 0x140f835dc: sub rcx, rsi
    rcx = v9347;

    // 0x140f83605: add rax, rsi
    rax = v9397;

    // 0x140f83608: mov r11, qword ptr [rbp - 8]
    r11 = v8772;

    // 0x140f8360c: or r11, qword ptr [rbp - 0x90]
    r11 = v8640;

    // 0x140f83617: mov r9, qword ptr [rbp - 0x60]
    r9 = v7379;

    // 0x140f83626: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7262;

    // 0x140f8362a: sub rcx, r15
    rcx = v9473;

    // 0x140f8362d: or r11, qword ptr [rbp - 0x18]
    r11 = v9430;

    // 0x140f83631: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9109;

    // 0x140f83635: mov r12, qword ptr [rbp - 0x70]
    r12 = v7126;

    // 0x140f83639: or rsi, r12
    rsi = v9490;

    // 0x140f8363c: or rsi, r11
    rsi = v9494;

    // 0x140f8363f: or rsi, rdi
    rsi = v9501;

    // 0x140f83642: imul rcx, rsi
    rcx = v9475;

    // 0x140f83646: mov rdi, rsi
    rdi = v9508;

    // 0x140f8364d: add rcx, r15
    rcx = v9515;

    // 0x140f83669: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6812;

    // 0x140f83677: mov r15, qword ptr [rbp - 0xa8]
    r15 = v7288;

    // 0x140f8367e: mov ecx, r15d
    rcx = t25;

    // 0x140f83681: and ecx, 0xcc9078e8
    rcx = t26;

    // 0x140f83687: add rcx, rcx
    rcx = t27;

    // 0x140f83694: add rax, r15
    rax = t28;

    // 0x140f83697: mov rdx, rax
    rdx = v9610;

    // 0x140f8369a: sub rax, rcx
    rax = t29;

    // 0x140f836a7: and rdx, r10
    rdx = t30;

    // 0x140f836aa: mov r13, r15
    r13 = v9587;

    // 0x140f836ad: shr r13, 0x21
    r13 = t31;

    // 0x140f836b1: mov rcx, r15
    rcx = v9587;

    // 0x140f836b4: shr rcx, 0x20
    rcx = t32;

    // 0x140f836b8: and ecx, 0x308bf3ad
    rcx = t33;

    // 0x140f836be: mov rsi, rdx
    rsi = v9630;

    // 0x140f836c1: shr rsi, 3
    rsi = t34;

    // 0x140f836cb: adc r13d, 0
    r13 = t35;

    // 0x140f836cf: and rax, r10
    rax = t36;

    // 0x140f836d5: sbb r13d, ecx
    r13 = t37;

    // 0x140f836d8: add r13d, 0x5845f9d6
    r13 = t38;

    // 0x140f836df: shl r13, 0x21
    r13 = t39;

    // 0x140f836e3: or r13, rax
    r13 = t40;

    // 0x140f836e6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7275;

    // 0x140f836ed: sub r8, r13
    r8 = t41;

    // 0x140f836f0: imul r8, rdi
    r8 = v9738;

    // 0x140f836fe: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6847;

    // 0x140f83702: mov rsi, rdi
    rsi = v9752;

    // 0x140f83705: xor rsi, rdx
    rsi = v9750;

    // 0x140f8370c: mov rcx, rsi
    rcx = v9763;

    // 0x140f83713: mov rax, rsi
    rax = v9763;

    // 0x140f8371d: add r8, r13
    r8 = t42;

    // 0x140f83735: mov rsi, rdi
    rsi = v9752;

    // 0x140f83738: xor rsi, rdx
    rsi = v9822;

    // 0x140f8373f: mov rcx, rsi
    rcx = v9833;

    // 0x140f83742: mov rdi, rsi
    rdi = v9833;

    // 0x140f83792: sub r15, r13
    r15 = t43;

    // 0x140f83795: imul rcx, r12
    rcx = v9914;

    // 0x140f837aa: mov rax, qword ptr [rbp - 0x68]
    rax = v6760;

    // 0x140f837ae: add rdx, rax
    rdx = v9936;

    // 0x140f837bb: imul rbx, r12
    rbx = v9540;

    // 0x140f837c9: imul rdi, r12
    rdi = v9988;

    // 0x140f837cd: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8326;

    // 0x140f837d1: or r12, rsi
    r12 = v9492;

    // 0x140f837d4: imul r12, r15
    r12 = v9922;

    // 0x140f837d8: mov rax, qword ptr [rbp - 0x78]
    rax = v7342;

    // 0x140f837dc: sub rax, r13
    rax = t44;

    // 0x140f837df: add r13, r12
    r13 = t45;

    // 0x140f837e2: sub rax, r12
    rax = t46;

    // 0x140f837e5: sub r15, r12
    r15 = t47;

    // 0x140f837e8: imul rax, qword ptr [rbp - 8]
    rax = v10025;

    // 0x140f837ed: add r13, rax
    r13 = t48;

    // 0x140f837f0: sub r15, rax
    r15 = t49;

    // 0x140f837f3: mov r9, qword ptr [rbp - 0x20]
    r9 = v9109;

    // 0x140f837f7: or r9, qword ptr [rbp - 0x10]
    r9 = v10061;

    // 0x140f837fb: imul r15, r9
    r15 = v10053;

    // 0x140f837ff: add r15, r13
    r15 = t50;

    // 0x140f83809: mov rax, qword ptr [rbp - 0x98]
    rax = v9154;

    // 0x140f83810: mov r12, rax
    r12 = v10093;

    // 0x140f83830: or r10, r12
    r10 = v10131;

    // 0x140f83833: mov r15, qword ptr [rbp - 0xc0]
    r15 = v7303;

    // 0x140f8383a: sub r15, r10
    r15 = v10152;

    // 0x140f8383d: mov r12, qword ptr [rbp - 0x30]
    r12 = v9508;

    // 0x140f83841: imul r15, r12
    r15 = v10154;

    // 0x140f83845: add r15, r10
    r15 = v10164;

    // 0x140f8385e: add r10, qword ptr [rbp - 0x28]
    r10 = v9936;

    // 0x140f83868: sub r10, rdx
    r10 = v10201;

    // 0x140f8386b: add rcx, rdx
    rcx = v10209;

    // 0x140f8387f: add rdx, r10
    rdx = v10243;

    // 0x140f83889: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7316;

    // 0x140f83890: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7357;

    // 0x140f83897: sub rcx, rdx
    rcx = t51;

    // 0x140f8389a: imul r11, rcx
    r11 = v10270;

    // 0x140f838a1: sub rax, r11
    rax = t52;

    // 0x140f838a4: imul rax, r9
    rax = v10290;

    // 0x140f838a8: add rax, r11
    rax = t53;

    // 0x140f838ab: add rax, rdx
    rax = t54;

    // 0x140f838b5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7329;

    // 0x140f838bc: mov rax, qword ptr [rbp - 0x40]
    rax = v9135;

    // 0x140f838c0: sub rcx, rax
    rcx = v10329;

    // 0x140f838c3: imul rcx, r12
    rcx = v10333;

    // 0x140f838c7: add rcx, rax
    rcx = v10341;

    // 0x140f838db: mov r8, qword ptr [rbp - 0x80]
    r8 = v7249;

    // 0x140f838e6: mov r10, rsi
    r10 = v9994;

    // 0x140f838ed: sub rax, rcx
    rax = v10331;

    // 0x140f838fa: add rdx, rax
    rdx = v10398;

    // 0x140f83907: add rsi, rcx
    rsi = v10408;

    // 0x140f8390a: imul rdx, r9
    rdx = v10400;

    // 0x140f83926: mov rsi, r8
    rsi = v10366;

    // 0x140f83929: mov rax, qword ptr [rbp - 0x58]
    rax = v8061;

    // 0x140f8394d: imul rdx, r9
    rdx = v10472;

    // 0x140f8396e: mov rax, qword ptr [rbp - 0xb8]
    rax = v7588;

    // 0x140f83985: add rdx, rcx
    rdx = v10539;

    // 0x140f839a0: sub rdi, rcx
    rdi = v9990;

    // 0x140f839b0: imul rdx, qword ptr [rbp - 8]
    rdx = v10590;

    // 0x140f839c5: imul rsi, r9
    rsi = v10612;

    // 0x140f839cc: add rbx, rcx
    rbx = v10624;

    // 0x140f839e6: mov r12, r14
    r12 = v9563;

    // 0x140f839f0: pop rbp
    rbp = v6731;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10494;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v10547;

    // 0x14038d65a: mov rsp, r12
    rsp = v10674;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t55;
    zmm0 = t56;
    zmm0 = t57;
    zmm0 = t58;
    zmm0 = t59;
    zmm0 = t60;
    zmm0 = t61;
    zmm0 = t62;
    zmm0 = t63;
    zmm0 = t64;

    // 0x14038d691: mov r12, rsp
    r12 = v11496;

    // 0x140f82d41: mov rbp, rsp
    rbp = v11588;

    // 0x140f82d5f: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v11549;

    // 0x140f82d81: mov r8, rax
    r8 = v11636;

    // 0x140f82d84: mov r10, rax
    r10 = v11636;

    // 0x140f82d87: xor r8, rsi
    r8 = v11638;

    // 0x140f82d8e: mov rcx, r8
    rcx = v11651;

    // 0x140f82d95: mov rax, r12
    rax = v11505;

    // 0x140f82d98: mov r9, r8
    r9 = v11651;

    // 0x140f82dba: mov r8, r10
    r8 = v11642;

    // 0x140f82dbd: mov rbx, r10
    rbx = v11642;

    // 0x140f82dc0: xor r8, rsi
    r8 = v11695;

    // 0x140f82dc7: mov rcx, r8
    rcx = v11708;

    // 0x140f82dce: mov r10, r8
    r10 = v11708;

    // 0x140f82df9: mov r8, rbx
    r8 = v11699;

    // 0x140f82dfc: mov r14, rbx
    r14 = v11699;

    // 0x140f82e03: xor r8, rsi
    r8 = v11764;

    // 0x140f82e0a: mov rcx, r8
    rcx = v11788;

    // 0x140f82e11: mov rbx, r8
    rbx = v11788;

    // 0x140f82e1b: mov rcx, r12
    rcx = v11682;

    // 0x140f82e21: mov r10, rcx
    r10 = v11819;

    // 0x140f82e52: or rcx, r11
    rcx = v11757;

    // 0x140f82e63: mov rbx, r14
    rbx = v11768;

    // 0x140f82e66: xor rbx, r11
    rbx = v11904;

    // 0x140f82e6d: mov rcx, rbx
    rcx = v11915;

    // 0x140f82e74: mov r14, rbx
    r14 = v11915;

    // 0x140f82ea7: imul rbx, rcx
    rbx = v11972;

    // 0x140f82ebe: mov rcx, rsi
    rcx = v12017;

    // 0x140f82ec8: mov rsi, r11
    rsi = v12021;

    // 0x140f82ede: imul r8, rcx
    r8 = v12052;

    // 0x140f82ee2: mov rsi, rcx
    rsi = v12019;

    // 0x140f82eef: mov r8, qword ptr [rax]
    r8 = v11528;

    // 0x140f82ef6: mov rcx, qword ptr [rax + 8]
    rcx = v9532;

    // 0x140f82efe: mov rcx, qword ptr [rax + 0x30]
    rcx = v9792;

    // 0x140f82f09: mov rcx, qword ptr [rax + 0x88]
    rcx = v10074;

    // 0x140f82f1e: mov r8, qword ptr [rax + 0xe8]
    r8 = v10168;

    // 0x140f82f2c: mov r8, qword ptr [rax + 0x158]
    r8 = v10310;

    // 0x140f82f3a: mov r8, qword ptr [rax + 0x170]
    r8 = v10345;

    // 0x140f82f5d: mov rax, qword ptr [r8 + rdi]
    rax = v7342;

    // 0x140f82f74: mov r10, r13
    r10 = v11625;

    // 0x140f82f8e: mov r8, rdx
    r8 = v11610;

    // 0x140f82fe3: mov r14, rdx
    r14 = v11610;

    // 0x140f82ff3: mov rax, r15
    rax = v12153;

    // 0x140f8300e: mov r12, qword ptr [rbp - 0x70]
    r12 = v11978;

    // 0x140f83012: imul r15, r12
    r15 = v12394;

    // 0x140f8301f: mov rbx, rsi
    rbx = v12080;

    // 0x140f83022: imul r8, rsi
    r8 = v12418;

    // 0x140f83029: mov rsi, rax
    rsi = v12363;

    // 0x140f83052: mov rcx, rdx
    rcx = v12356;

    // 0x140f8305e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12241;

    // 0x140f83066: add rcx, rax
    rcx = v12511;

    // 0x140f83087: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12365;

    // 0x140f8309e: mov r13, r10
    r13 = v12231;

    // 0x140f830a4: imul rcx, r12
    rcx = v12565;

    // 0x140f830af: imul rax, rbx
    rax = v12604;

    // 0x140f830cc: mov r11, rsi
    r11 = v12440;

    // 0x140f830e0: add r8, r14
    r8 = v12690;

    // 0x140f830e3: mov rax, qword ptr [rbp - 0x18]
    rax = v11819;

    // 0x140f830ee: imul rax, r12
    rax = v12712;

    // 0x140f830f8: imul rdi, rbx
    rdi = v12732;

    // 0x140f8311e: mov r10, qword ptr [rbp - 0x28]
    r10 = v11699;

    // 0x140f83122: xor r10, rdi
    r10 = v12791;

    // 0x140f83129: mov rcx, r10
    rcx = v12802;

    // 0x140f83130: mov rsi, r10
    rsi = v12802;

    // 0x140f8315f: mov r9, qword ptr [rbp - 0x68]
    r9 = v11612;

    // 0x140f83163: mov r10, r9
    r10 = v12873;

    // 0x140f83166: xor r10, rax
    r10 = v12871;

    // 0x140f8316d: mov rcx, r10
    rcx = v12884;

    // 0x140f83174: mov rdi, r10
    rdi = v12884;

    // 0x140f83197: mov r11, r9
    r11 = v12873;

    // 0x140f8319a: xor r11, r10
    r11 = v12942;

    // 0x140f831a1: mov rcx, r11
    rcx = v12953;

    // 0x140f831a8: mov rax, r11
    rax = v12953;

    // 0x140f831d3: mov r10, r9
    r10 = v12873;

    // 0x140f831d6: xor r10, rdi
    r10 = v13009;

    // 0x140f831dd: mov rcx, r10
    rcx = v13020;

    // 0x140f831e4: mov r14, r10
    r14 = v13020;

    // 0x140f83212: imul rdi, r12
    rdi = v13078;

    // 0x140f8322a: mov r14, r9
    r14 = v12873;

    // 0x140f8322d: xor r14, r11
    r14 = v13106;

    // 0x140f83234: mov rcx, r14
    rcx = v13117;

    // 0x140f8323b: mov r15, r14
    r15 = v13117;

    // 0x140f83242: shr r15, cl
    r15 = v13132;

    // 0x140f83267: mov rdx, rcx
    rdx = v13178;

    // 0x140f83278: mov r11, r9
    r11 = v12873;

    // 0x140f8327b: xor r11, r10
    r11 = v13198;

    // 0x140f83282: mov rcx, r11
    rcx = v13209;

    // 0x140f83289: mov r9, r11
    r9 = v13209;

    // 0x140f832a1: mov rcx, r9
    rcx = v13249;

    // 0x140f832b8: add rax, rdi
    rax = v13086;

    // 0x140f832c5: mov r9, qword ptr [rbp - 0x78]
    r9 = v12194;

    // 0x140f832c9: mov r11, r9
    r11 = v13301;

    // 0x140f832cc: xor r11, rdi
    r11 = v13299;

    // 0x140f832d3: mov rcx, r11
    rcx = v13312;

    // 0x140f832da: mov r10, r11
    r10 = v13312;

    // 0x140f832ee: mov r15, r9
    r15 = v13301;

    // 0x140f832f1: xor r15, r14
    r15 = v13341;

    // 0x140f832f8: mov rcx, r15
    rcx = v13352;

    // 0x140f832ff: mov r12, r15
    r12 = v13352;

    // 0x140f83331: mov rsi, r9
    rsi = v13301;

    // 0x140f83334: mov r14, r9
    r14 = v13301;

    // 0x140f83337: xor r14, r11
    r14 = v13419;

    // 0x140f8333e: mov rcx, r14
    rcx = v13432;

    // 0x140f83345: mov r15, r14
    r15 = v13432;

    // 0x140f83369: mov r9, qword ptr [rbp - 0x20]
    r9 = v12426;

    // 0x140f83384: imul r13, rdx
    r13 = v13512;

    // 0x140f83398: mov r15, rsi
    r15 = v13421;

    // 0x140f8339b: mov rdi, rsi
    rdi = v13421;

    // 0x140f8339e: xor r15, r11
    r15 = v13533;

    // 0x140f833a5: mov rcx, r15
    rcx = v13546;

    // 0x140f833ac: mov r12, r15
    r12 = v13546;

    // 0x140f833bd: mov rsi, r9
    rsi = v13490;

    // 0x140f833dd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12525;

    // 0x140f833e1: mov r9, qword ptr [rcx + rdx]
    r9 = v12302;

    // 0x140f833f3: mov rbx, rdx
    rbx = v13624;

    // 0x140f83404: xor rdi, rdx
    rdi = v13644;

    // 0x140f8340b: mov rcx, rdi
    rcx = v13653;

    // 0x140f83412: mov r11, rdi
    r11 = v13653;

    // 0x140f8343d: lea rcx, [rsi + r13]
    rcx = v13520;

    // 0x140f83462: mov r15, r9
    r15 = v13616;

    // 0x140f8346c: mov rcx, r15
    rcx = v13772;

    // 0x140f83473: mov r10, r15
    r10 = v13772;

    // 0x140f8347a: shr r10, cl
    r10 = v13787;

    // 0x140f8348a: mov rdi, r9
    rdi = v13616;

    // 0x140f83494: mov rcx, rdi
    rcx = v13819;

    // 0x140f8349b: mov r15, rdi
    r15 = v13819;

    // 0x140f834bd: mov r11, r9
    r11 = v13616;

    // 0x140f834c0: mov r14, r9
    r14 = v13616;

    // 0x140f834ca: mov rcx, r11
    rcx = v13883;

    // 0x140f834d1: mov r12, r11
    r12 = v13883;

    // 0x140f834ff: mov r9, qword ptr [rbp - 0x60]
    r9 = v12231;

    // 0x140f83506: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12241;

    // 0x140f83526: mov rcx, qword ptr [rcx + r8]
    rcx = v12302;

    // 0x140f8353c: mov r11, r14
    r11 = v13874;

    // 0x140f8353f: mov r15, r14
    r15 = v13874;

    // 0x140f83549: mov rcx, r11
    rcx = v14015;

    // 0x140f83550: mov r12, r11
    r12 = v14015;

    // 0x140f83564: mov r9, qword ptr [rbp - 0x38]
    r9 = v12752;

    // 0x140f83568: mov r14, qword ptr [rbp - 0x30]
    r14 = v12841;

    // 0x140f835aa: mov r11, r15
    r11 = v14006;

    // 0x140f835b4: mov rcx, r11
    rcx = v14131;

    // 0x140f835bb: mov r9, r11
    r9 = v14131;

    // 0x140f835d3: mov rcx, r9
    rcx = v14171;

    // 0x140f835dc: sub rcx, rsi
    rcx = v14199;

    // 0x140f835df: sub rcx, rdx
    rcx = v14207;

    // 0x140f835fa: add rax, rdx
    rax = v14241;

    // 0x140f83605: add rax, rsi
    rax = v14249;

    // 0x140f83608: mov r11, qword ptr [rbp - 8]
    r11 = v13624;

    // 0x140f8360c: or r11, qword ptr [rbp - 0x90]
    r11 = v13492;

    // 0x140f83617: mov r9, qword ptr [rbp - 0x60]
    r9 = v12231;

    // 0x140f83626: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12114;

    // 0x140f8362a: sub rcx, r15
    rcx = t65;

    // 0x140f8362d: or r11, qword ptr [rbp - 0x18]
    r11 = v14282;

    // 0x140f83631: mov rsi, qword ptr [rbp - 0x20]
    rsi = v13961;

    // 0x140f83635: mov r12, qword ptr [rbp - 0x70]
    r12 = v11978;

    // 0x140f83639: or rsi, r12
    rsi = v14344;

    // 0x140f8363c: or rsi, r11
    rsi = v14346;

    // 0x140f8363f: or rsi, rdi
    rsi = v14353;

    // 0x140f83642: imul rcx, rsi
    rcx = v14327;

    // 0x140f83646: mov rdi, rsi
    rdi = v14360;

    // 0x140f8364d: add rcx, r15
    rcx = t66;

    // 0x140f83669: mov r14, qword ptr [rbp - 0xa0]
    r14 = v11664;

    // 0x140f83677: mov r15, qword ptr [rbp - 0xa8]
    r15 = v12140;

    // 0x140f8367e: mov ecx, r15d
    rcx = t67;

    // 0x140f83681: and ecx, 0xcc9078e8
    rcx = t68;

    // 0x140f83687: add rcx, rcx
    rcx = t69;

    // 0x140f83694: add rax, r15
    rax = t70;

    // 0x140f83697: mov rdx, rax
    rdx = v14462;

    // 0x140f8369a: sub rax, rcx
    rax = t71;

    // 0x140f836a7: and rdx, r10
    rdx = t72;

    // 0x140f836aa: mov r13, r15
    r13 = v14439;

    // 0x140f836ad: shr r13, 0x21
    r13 = t73;

    // 0x140f836b1: mov rcx, r15
    rcx = v14439;

    // 0x140f836b4: shr rcx, 0x20
    rcx = t74;

    // 0x140f836b8: and ecx, 0x308bf3ad
    rcx = t75;

    // 0x140f836be: mov rsi, rdx
    rsi = v14482;

    // 0x140f836c1: shr rsi, 3
    rsi = t76;

    // 0x140f836cb: adc r13d, 0
    r13 = t77;

    // 0x140f836cf: and rax, r10
    rax = t78;

    // 0x140f836d5: sbb r13d, ecx
    r13 = t79;

    // 0x140f836d8: add r13d, 0x5845f9d6
    r13 = t80;

    // 0x140f836df: shl r13, 0x21
    r13 = t81;

    // 0x140f836e3: or r13, rax
    r13 = t82;

    // 0x140f836e6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v12127;

    // 0x140f836ed: sub r8, r13
    r8 = t83;

    // 0x140f836f0: imul r8, rdi
    r8 = v14590;

    // 0x140f836fe: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11699;

    // 0x140f83702: mov rsi, rdi
    rsi = v14604;

    // 0x140f83705: xor rsi, rdx
    rsi = v14602;

    // 0x140f8370c: mov rcx, rsi
    rcx = v14615;

    // 0x140f83713: mov rax, rsi
    rax = v14615;

    // 0x140f8371d: add r8, r13
    r8 = t84;

    // 0x140f83735: mov rsi, rdi
    rsi = v14604;

    // 0x140f83738: xor rsi, rdx
    rsi = v14674;

    // 0x140f8373f: mov rcx, rsi
    rcx = v14685;

    // 0x140f83742: mov rdi, rsi
    rdi = v14685;

    // 0x140f83792: sub r15, r13
    r15 = t85;

    // 0x140f83795: imul rcx, r12
    rcx = v14766;

    // 0x140f837aa: mov rax, qword ptr [rbp - 0x68]
    rax = v11612;

    // 0x140f837ae: add rdx, rax
    rdx = v14788;

    // 0x140f837bb: imul rbx, r12
    rbx = v14392;

    // 0x140f837c9: imul rdi, r12
    rdi = v14840;

    // 0x140f837cd: mov rsi, qword ptr [rbp - 0x18]
    rsi = v13178;

    // 0x140f837d1: or r12, rsi
    r12 = v14344;

    // 0x140f837d4: imul r12, r15
    r12 = v14774;

    // 0x140f837d8: mov rax, qword ptr [rbp - 0x78]
    rax = v12194;

    // 0x140f837dc: sub rax, r13
    rax = t86;

    // 0x140f837df: add r13, r12
    r13 = t87;

    // 0x140f837e2: sub rax, r12
    rax = t88;

    // 0x140f837e5: sub r15, r12
    r15 = t89;

    // 0x140f837e8: imul rax, qword ptr [rbp - 8]
    rax = v14877;

    // 0x140f837ed: add r13, rax
    r13 = t90;

    // 0x140f837f0: sub r15, rax
    r15 = t91;

    // 0x140f837f3: mov r9, qword ptr [rbp - 0x20]
    r9 = v13961;

    // 0x140f837f7: or r9, qword ptr [rbp - 0x10]
    r9 = v14102;

    // 0x140f837ff: add r15, r13
    r15 = v14897;

    // 0x140f83809: mov rax, qword ptr [rbp - 0x98]
    rax = v14006;

    // 0x140f83810: mov r12, rax
    r12 = v14945;

    // 0x140f83833: mov r15, qword ptr [rbp - 0xc0]
    r15 = v12155;

    // 0x140f8383a: sub r15, r10
    r15 = t92;

    // 0x140f8383d: mov r12, qword ptr [rbp - 0x30]
    r12 = v14360;

    // 0x140f83841: imul r15, r12
    r15 = v15006;

    // 0x140f83845: add r15, r10
    r15 = t93;

    // 0x140f8385e: add r10, qword ptr [rbp - 0x28]
    r10 = v14788;

    // 0x140f83868: sub r10, rdx
    r10 = v15053;

    // 0x140f8386b: add rcx, rdx
    rcx = v15061;

    // 0x140f8387f: add rdx, r10
    rdx = v15095;

    // 0x140f83889: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v12168;

    // 0x140f83890: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v12209;

    // 0x140f83897: sub rcx, rdx
    rcx = t94;

    // 0x140f8389a: imul r11, rcx
    r11 = v15122;

    // 0x140f838a1: sub rax, r11
    rax = t95;

    // 0x140f838a8: add rax, r11
    rax = v15130;

    // 0x140f838ab: add rax, rdx
    rax = t96;

    // 0x140f838b5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v12181;

    // 0x140f838bc: mov rax, qword ptr [rbp - 0x40]
    rax = v13987;

    // 0x140f838c0: sub rcx, rax
    rcx = t97;

    // 0x140f838c3: imul rcx, r12
    rcx = v15185;

    // 0x140f838c7: add rcx, rax
    rcx = t98;

    // 0x140f838db: mov r8, qword ptr [rbp - 0x80]
    r8 = v12101;

    // 0x140f838e6: mov r10, rsi
    r10 = v14846;

    // 0x140f838ed: sub rax, rcx
    rax = v15183;

    // 0x140f83907: add rsi, rcx
    rsi = v15260;

    // 0x140f8390e: add rsi, rdx
    rsi = v15262;

    // 0x140f83926: mov rsi, r8
    rsi = v15218;

    // 0x140f83929: mov rax, qword ptr [rbp - 0x58]
    rax = v12913;

    // 0x140f83951: add rcx, rdx
    rcx = v15334;

    // 0x140f8396e: mov rax, qword ptr [rbp - 0xb8]
    rax = v12440;

    // 0x140f83985: add rdx, rcx
    rdx = v15391;

    // 0x140f839a0: sub rdi, rcx
    rdi = v14842;

    // 0x140f839b0: imul rdx, qword ptr [rbp - 8]
    rdx = v15442;

    // 0x140f839cc: add rbx, rcx
    rbx = v15476;

    // 0x140f839d2: add rbx, rsi
    rbx = v15492;

    // 0x140f839e6: mov r12, r14
    r12 = v14415;

    // 0x140f839f0: pop rbp
    rbp = v10684;

    // 0x14048a61f: mov rsp, r12
    rsp = v15526;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14384;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14644;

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
    rsi = v14926;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15020;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15099;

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
    rdi = v15162;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15197;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048a62f: ret
    rsp = 0x7fff001ff080;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t99;
    *(uint8_t*)0x7fff001fee4e = t100;
    *(uint8_t*)0x7fff001fee4d = t101;
    *(uint8_t*)0x7fff001fee4c = t102;
    *(uint8_t*)0x7fff001fee4b = t103;
    *(uint8_t*)0x7fff001fee4a = t104;
    *(uint8_t*)0x7fff001fee49 = t105;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t106;
    *(uint8_t*)0x7fff001fee76 = t107;
    *(uint8_t*)0x7fff001fee75 = t108;
    *(uint8_t*)0x7fff001fee74 = t109;
    *(uint8_t*)0x7fff001fee73 = t110;
    *(uint8_t*)0x7fff001fee72 = t111;
    *(uint8_t*)0x7fff001fee71 = t112;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t113;
    *(uint8_t*)0x7fff001fee96 = t114;
    *(uint8_t*)0x7fff001fee95 = t115;
    *(uint8_t*)0x7fff001fee94 = t116;
    *(uint8_t*)0x7fff001fee93 = t117;
    *(uint8_t*)0x7fff001fee92 = t118;
    *(uint8_t*)0x7fff001fee91 = t119;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t120;
    *(uint8_t*)0x7fff001feece = t121;
    *(uint8_t*)0x7fff001feecd = t122;
    *(uint8_t*)0x7fff001feecc = t123;
    *(uint8_t*)0x7fff001feecb = t124;
    *(uint8_t*)0x7fff001feeca = t125;
    *(uint8_t*)0x7fff001feec9 = t126;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t127;
    *(uint8_t*)0x7fff001fee26 = t128;
    *(uint8_t*)0x7fff001fee25 = t129;
    *(uint8_t*)0x7fff001fee24 = t130;
    *(uint8_t*)0x7fff001fee23 = t131;
    *(uint8_t*)0x7fff001fee22 = t132;
    *(uint8_t*)0x7fff001fee21 = t133;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t134;
    *(uint8_t*)0x7fff001fef2e = t135;
    *(uint8_t*)0x7fff001fef2d = t136;
    *(uint8_t*)0x7fff001fef2c = t137;
    *(uint8_t*)0x7fff001fef2b = t138;
    *(uint8_t*)0x7fff001fef2a = t139;
    *(uint8_t*)0x7fff001fef29 = t140;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t141;
    *(uint8_t*)0x7fff001fef3e = t142;
    *(uint8_t*)0x7fff001fef3d = t143;
    *(uint8_t*)0x7fff001fef3c = t144;
    *(uint8_t*)0x7fff001fef3b = t145;
    *(uint8_t*)0x7fff001fef3a = t146;
    *(uint8_t*)0x7fff001fef39 = t147;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t148;
    *(uint8_t*)0x7fff001fef46 = t149;
    *(uint8_t*)0x7fff001fef45 = t150;
    *(uint8_t*)0x7fff001fef44 = t151;
    *(uint8_t*)0x7fff001fef43 = t152;
    *(uint8_t*)0x7fff001fef42 = t153;
    *(uint8_t*)0x7fff001fef41 = t154;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t155;
    *(uint8_t*)0x7fff001fef66 = t156;
    *(uint8_t*)0x7fff001fef65 = t157;
    *(uint8_t*)0x7fff001fef64 = t158;
    *(uint8_t*)0x7fff001fef63 = t159;
    *(uint8_t*)0x7fff001fef62 = t160;
    *(uint8_t*)0x7fff001fef61 = t161;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t162;
    *(uint8_t*)0x7fff001fef96 = t163;
    *(uint8_t*)0x7fff001fef95 = t164;
    *(uint8_t*)0x7fff001fef94 = t165;
    *(uint8_t*)0x7fff001fef93 = t166;
    *(uint8_t*)0x7fff001fef92 = t167;
    *(uint8_t*)0x7fff001fef91 = t168;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t169;
    *(uint8_t*)0x7fff001fef9e = t170;
    *(uint8_t*)0x7fff001fef9d = t171;
    *(uint8_t*)0x7fff001fef9c = t172;
    *(uint8_t*)0x7fff001fef9b = t173;
    *(uint8_t*)0x7fff001fef9a = t174;
    *(uint8_t*)0x7fff001fef99 = t175;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t176;
    *(uint8_t*)0x7fff001fefb6 = t177;
    *(uint8_t*)0x7fff001fefb5 = t178;
    *(uint8_t*)0x7fff001fefb4 = t179;
    *(uint8_t*)0x7fff001fefb3 = t180;
    *(uint8_t*)0x7fff001fefb2 = t181;
    *(uint8_t*)0x7fff001fefb1 = t182;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14041c93f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c1f072: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c1f080: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141c1f095: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140f82d40: push rbp
    *(uint8_t*)0x7fff001fee37 = t155;
    *(uint8_t*)0x7fff001fee36 = t156;
    *(uint8_t*)0x7fff001fee35 = t157;
    *(uint8_t*)0x7fff001fee34 = t158;
    *(uint8_t*)0x7fff001fee33 = t159;
    *(uint8_t*)0x7fff001fee32 = t160;
    *(uint8_t*)0x7fff001fee31 = t161;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f82d5b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x140f82dff: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2894;

    // 0x140f82e24: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3014;

    // 0x140f82e3f: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2886;

    // 0x140f82e92: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f82ea3: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3173;

    // 0x140f82eb7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf92a7c9d2d4b5776;

    // 0x140f82ece: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3220;

    // 0x140f82ee8: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2859;

    // 0x140f82ef2: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3296;

    // 0x140f82efa: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t183;
    *(uint8_t*)0x7fff001fede6 = t184;
    *(uint8_t*)0x7fff001fede5 = t185;
    *(uint8_t*)0x7fff001fede4 = t186;
    *(uint8_t*)0x7fff001fede3 = t187;
    *(uint8_t*)0x7fff001fede2 = t188;
    *(uint8_t*)0x7fff001fede1 = t189;
    *(uint64_t*)0x7fff001fede0 = v3309;

    // 0x140f82f02: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t190;
    *(uint8_t*)0x7fff001fed86 = t191;
    *(uint8_t*)0x7fff001fed85 = t192;
    *(uint8_t*)0x7fff001fed84 = t193;
    *(uint8_t*)0x7fff001fed83 = t194;
    *(uint8_t*)0x7fff001fed82 = t195;
    *(uint8_t*)0x7fff001fed81 = t196;
    *(uint64_t*)0x7fff001fed80 = v3322;

    // 0x140f82f10: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t197;
    *(uint8_t*)0x7fff001fed8e = t198;
    *(uint8_t*)0x7fff001fed8d = t199;
    *(uint8_t*)0x7fff001fed8c = t200;
    *(uint8_t*)0x7fff001fed8b = t201;
    *(uint8_t*)0x7fff001fed8a = t202;
    *(uint8_t*)0x7fff001fed89 = t203;
    *(uint64_t*)0x7fff001fed88 = v3335;

    // 0x140f82f25: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t204;
    *(uint8_t*)0x7fff001fed76 = t205;
    *(uint8_t*)0x7fff001fed75 = t206;
    *(uint8_t*)0x7fff001fed74 = t207;
    *(uint8_t*)0x7fff001fed73 = t208;
    *(uint8_t*)0x7fff001fed72 = t209;
    *(uint8_t*)0x7fff001fed71 = t210;
    *(uint64_t*)0x7fff001fed70 = v3350;

    // 0x140f82f33: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t211;
    *(uint8_t*)0x7fff001fed66 = t212;
    *(uint8_t*)0x7fff001fed65 = t213;
    *(uint8_t*)0x7fff001fed64 = t214;
    *(uint8_t*)0x7fff001fed63 = t215;
    *(uint8_t*)0x7fff001fed62 = t216;
    *(uint8_t*)0x7fff001fed61 = t217;
    *(uint64_t*)0x7fff001fed60 = v3363;

    // 0x140f82f41: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t218;
    *(uint8_t*)0x7fff001fed5e = t219;
    *(uint8_t*)0x7fff001fed5d = t220;
    *(uint8_t*)0x7fff001fed5c = t221;
    *(uint8_t*)0x7fff001fed5b = t222;
    *(uint8_t*)0x7fff001fed5a = t223;
    *(uint8_t*)0x7fff001fed59 = t224;
    *(uint64_t*)0x7fff001fed58 = v3376;

    // 0x140f82f4f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3389;

    // 0x140f82f61: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3404;

    // 0x140f82f77: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xb0b9428677e33cf0;

    // 0x140f82f7d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3436;

    // 0x140f82fc2: mov qword ptr [rdi + r11], rbx
    *(uint64_t*)0x7fff001fed48 = v3497;

    // 0x140f82ff9: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v3560;

    // 0x140f83069: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3720;

    // 0x140f830ab: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3621;

    // 0x140f830cf: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3635;

    // 0x140f830ff: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3947;

    // 0x140f83110: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3426;

    // 0x140f8314a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4036;

    // 0x140f83182: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4108;

    // 0x140f83259: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4ec479bd67280cd9;

    // 0x140f8326a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4373;

    // 0x140f8329d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4444;

    // 0x140f83370: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4687;

    // 0x140f833d0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb90906f843a574d3;

    // 0x140f833f6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4819;

    // 0x140f83441: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4925;

    // 0x140f83511: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v5156;

    // 0x140f8352a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5182;

    // 0x140f8356c: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v5243;

    // 0x140f83587: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc69d51170a7bef04;

    // 0x140f835a3: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v5201;

    // 0x140f835cf: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5366;

    // 0x140f835fd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5297;

    // 0x140f83613: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v5477;

    // 0x140f83649: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5555;

    // 0x140f83665: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5591;

    // 0x140f83670: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fee40 = v5591;

    // 0x140f83673: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t225;
    *(uint8_t*)0x7fff001fee4e = t226;
    *(uint8_t*)0x7fff001fee4d = t227;
    *(uint8_t*)0x7fff001fee4c = t228;
    *(uint8_t*)0x7fff001fee4b = t229;
    *(uint8_t*)0x7fff001fee4a = t230;
    *(uint8_t*)0x7fff001fee49 = t231;
    *(uint64_t*)0x7fff001fee48 = v5579;

    // 0x140f8367e: mov ecx, r15d
    *(bytes<0>*)<sym> = t232;

    // 0x140f83681: and ecx, 0xcc9078e8
    *(bytes<0>*)<sym> = t233;

    // 0x140f836b8: and ecx, 0x308bf3ad
    *(bytes<0>*)<sym> = t234;

    // 0x140f836c5: cmp esi, 0x39920f1d
    *(bytes<0>*)<sym> = t235;

    // 0x140f836cb: adc r13d, 0
    *(bytes<0>*)<sym> = t236;

    // 0x140f836d2: cmp rdx, rax
    *(bytes<0>*)<sym> = t237;

    // 0x140f836d5: sbb r13d, ecx
    *(bytes<0>*)<sym> = t238;

    // 0x140f836d8: add r13d, 0x5845f9d6
    *(bytes<0>*)<sym> = t239;

    // 0x140f83720: mov qword ptr [r14 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t240;
    *(uint8_t*)0x7fff001fee76 = t241;
    *(uint8_t*)0x7fff001fee75 = t242;
    *(uint8_t*)0x7fff001fee74 = t243;
    *(uint8_t*)0x7fff001fee73 = t244;
    *(uint8_t*)0x7fff001fee72 = t245;
    *(uint8_t*)0x7fff001fee71 = t246;
    *(uint64_t*)0x7fff001fee70 = v5839;

    // 0x140f837a6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5983;

    // 0x140f83802: mov qword ptr [r14 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t247;
    *(uint8_t*)0x7fff001feece = t248;
    *(uint8_t*)0x7fff001feecd = t249;
    *(uint8_t*)0x7fff001feecc = t250;
    *(uint8_t*)0x7fff001feecb = t251;
    *(uint8_t*)0x7fff001feeca = t252;
    *(uint8_t*)0x7fff001feec9 = t253;
    *(uint64_t*)0x7fff001feec8 = v6121;

    // 0x140f83848: mov qword ptr [r14 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t254;
    *(uint8_t*)0x7fff001fef2e = t255;
    *(uint8_t*)0x7fff001fef2d = t256;
    *(uint8_t*)0x7fff001fef2c = t257;
    *(uint8_t*)0x7fff001fef2b = t258;
    *(uint8_t*)0x7fff001fef2a = t259;
    *(uint8_t*)0x7fff001fef29 = t260;
    *(uint64_t*)0x7fff001fef28 = v6215;

    // 0x140f83882: mov qword ptr [r14 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v6294;

    // 0x140f838ae: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t261;
    *(uint8_t*)0x7fff001fef9e = t262;
    *(uint8_t*)0x7fff001fef9d = t263;
    *(uint8_t*)0x7fff001fef9c = t264;
    *(uint8_t*)0x7fff001fef9b = t265;
    *(uint8_t*)0x7fff001fef9a = t266;
    *(uint8_t*)0x7fff001fef99 = t267;
    *(uint64_t*)0x7fff001fef98 = v6357;

    // 0x140f838ca: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t268;
    *(uint8_t*)0x7fff001fefb6 = t269;
    *(uint8_t*)0x7fff001fefb5 = t270;
    *(uint8_t*)0x7fff001fefb4 = t271;
    *(uint8_t*)0x7fff001fefb3 = t272;
    *(uint8_t*)0x7fff001fefb2 = t273;
    *(uint8_t*)0x7fff001fefb1 = t274;
    *(uint64_t*)0x7fff001fefb0 = v6392;

    // 0x140f83911: mov qword ptr [r14 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6469;

    // 0x140f83954: mov qword ptr [r14 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6541;

    // 0x140f83988: mov qword ptr [r14 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v6594;

    // 0x140f82d40: push rbp
    *(uint8_t*)0x7fff001fee37 = t275;
    *(uint8_t*)0x7fff001fee36 = t276;
    *(uint8_t*)0x7fff001fee35 = t277;
    *(uint8_t*)0x7fff001fee34 = t278;
    *(uint8_t*)0x7fff001fee33 = t279;
    *(uint8_t*)0x7fff001fee32 = t280;
    *(uint8_t*)0x7fff001fee31 = t281;
    *(uint64_t*)0x7fff001fee30 = v6731;

    // 0x140f82d5b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6760;

    // 0x140f82dff: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v6847;

    // 0x140f82e24: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6967;

    // 0x140f82e3f: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v6839;

    // 0x140f82e92: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f82ea3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7126;

    // 0x140f82eb7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x58b5b07b398741ce;

    // 0x140f82ece: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v7173;

    // 0x140f82ee8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v6812;

    // 0x140f82ef2: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x33;
    *(uint8_t*)0x7fff001fedb6 = 0xe9;
    *(uint8_t*)0x7fff001fedb5 = 0xe4;
    *(uint8_t*)0x7fff001fedb4 = 0x13;
    *(uint8_t*)0x7fff001fedb3 = 0xe7;
    *(uint8_t*)0x7fff001fedb2 = 0xa0;
    *(uint8_t*)0x7fff001fedb1 = 0xc;
    *(uint64_t*)0x7fff001fedb0 = v7249;

    // 0x140f82efa: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t282;
    *(uint8_t*)0x7fff001fede6 = t283;
    *(uint8_t*)0x7fff001fede5 = t284;
    *(uint8_t*)0x7fff001fede4 = t285;
    *(uint8_t*)0x7fff001fede3 = t286;
    *(uint8_t*)0x7fff001fede2 = t287;
    *(uint8_t*)0x7fff001fede1 = t288;
    *(uint64_t*)0x7fff001fede0 = v7262;

    // 0x140f82f02: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t289;
    *(uint8_t*)0x7fff001fed86 = t290;
    *(uint8_t*)0x7fff001fed85 = t291;
    *(uint8_t*)0x7fff001fed84 = t292;
    *(uint8_t*)0x7fff001fed83 = t293;
    *(uint8_t*)0x7fff001fed82 = t294;
    *(uint8_t*)0x7fff001fed81 = t295;
    *(uint64_t*)0x7fff001fed80 = v7275;

    // 0x140f82f10: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t296;
    *(uint8_t*)0x7fff001fed8e = t297;
    *(uint8_t*)0x7fff001fed8d = t298;
    *(uint8_t*)0x7fff001fed8c = t299;
    *(uint8_t*)0x7fff001fed8b = t300;
    *(uint8_t*)0x7fff001fed8a = t301;
    *(uint8_t*)0x7fff001fed89 = t302;
    *(uint64_t*)0x7fff001fed88 = v7288;

    // 0x140f82f25: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t303;
    *(uint8_t*)0x7fff001fed76 = t304;
    *(uint8_t*)0x7fff001fed75 = t305;
    *(uint8_t*)0x7fff001fed74 = t306;
    *(uint8_t*)0x7fff001fed73 = t307;
    *(uint8_t*)0x7fff001fed72 = t308;
    *(uint8_t*)0x7fff001fed71 = t309;
    *(uint64_t*)0x7fff001fed70 = v7303;

    // 0x140f82f33: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t310;
    *(uint8_t*)0x7fff001fed66 = t311;
    *(uint8_t*)0x7fff001fed65 = t312;
    *(uint8_t*)0x7fff001fed64 = t313;
    *(uint8_t*)0x7fff001fed63 = t314;
    *(uint8_t*)0x7fff001fed62 = t315;
    *(uint8_t*)0x7fff001fed61 = t316;
    *(uint64_t*)0x7fff001fed60 = v7316;

    // 0x140f82f41: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t317;
    *(uint8_t*)0x7fff001fed5e = t318;
    *(uint8_t*)0x7fff001fed5d = t319;
    *(uint8_t*)0x7fff001fed5c = t320;
    *(uint8_t*)0x7fff001fed5b = t321;
    *(uint8_t*)0x7fff001fed5a = t322;
    *(uint8_t*)0x7fff001fed59 = t323;
    *(uint64_t*)0x7fff001fed58 = v7329;

    // 0x140f82f4f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7342;

    // 0x140f82f61: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x9f;
    *(uint8_t*)0x7fff001fed6e = 0x8e;
    *(uint8_t*)0x7fff001fed6d = 0xd4;
    *(uint8_t*)0x7fff001fed6c = 0x9e;
    *(uint8_t*)0x7fff001fed6b = 0xb;
    *(uint8_t*)0x7fff001fed6a = 0xbc;
    *(uint8_t*)0x7fff001fed69 = 0xe;
    *(uint64_t*)0x7fff001fed68 = v7357;

    // 0x140f82f77: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x10447664841f2748;

    // 0x140f82f7d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7389;

    // 0x140f82fc2: mov qword ptr [rdi + r11], rbx
    *(uint64_t*)0x7fff001ff060 = v7450;

    // 0x140f82ff9: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v7513;

    // 0x140f83069: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7673;

    // 0x140f830ab: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7574;

    // 0x140f830cf: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v7588;

    // 0x140f830ff: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v7900;

    // 0x140f83110: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v7379;

    // 0x140f8314a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7989;

    // 0x140f83182: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v8061;

    // 0x140f83259: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4ec479bd67280cd9;

    // 0x140f8326a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8326;

    // 0x140f8329d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v8397;

    // 0x140f83370: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8640;

    // 0x140f833d0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe84d25976bac9337;

    // 0x140f833f6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v8772;

    // 0x140f83441: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x87;
    *(uint8_t*)0x7fff001fedae = 0xd5;
    *(uint8_t*)0x7fff001fedad = 0x36;
    *(uint8_t*)0x7fff001fedac = 0x41;
    *(uint8_t*)0x7fff001fedab = 0x65;
    *(uint8_t*)0x7fff001fedaa = 0xa5;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint64_t*)0x7fff001feda8 = v8878;

    // 0x140f83511: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v9109;

    // 0x140f8352a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9135;

    // 0x140f8356c: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001fed4f = 0xa0;
    *(uint8_t*)0x7fff001fed4e = 0x73;
    *(uint8_t*)0x7fff001fed4d = 0x34;
    *(uint8_t*)0x7fff001fed4c = 0xa3;
    *(uint8_t*)0x7fff001fed4b = 0x3c;
    *(uint8_t*)0x7fff001fed4a = 0x59;
    *(uint8_t*)0x7fff001fed49 = 0x14;
    *(uint64_t*)0x7fff001fed48 = v9196;

    // 0x140f83587: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc69d51170a7bef04;

    // 0x140f835a3: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9154;

    // 0x140f835cf: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v9319;

    // 0x140f835fd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v9250;

    // 0x140f83613: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v9430;

    // 0x140f83649: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v9508;

    // 0x140f83665: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9544;

    // 0x140f83670: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fee40 = v9544;

    // 0x140f83673: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t324;
    *(uint8_t*)0x7fff001fee4e = t325;
    *(uint8_t*)0x7fff001fee4d = t326;
    *(uint8_t*)0x7fff001fee4c = t327;
    *(uint8_t*)0x7fff001fee4b = t328;
    *(uint8_t*)0x7fff001fee4a = t329;
    *(uint8_t*)0x7fff001fee49 = t330;
    *(uint64_t*)0x7fff001fee48 = v9532;

    // 0x140f8367e: mov ecx, r15d
    *(bytes<0>*)<sym> = t331;

    // 0x140f83681: and ecx, 0xcc9078e8
    *(bytes<0>*)<sym> = t332;

    // 0x140f836b8: and ecx, 0x308bf3ad
    *(bytes<0>*)<sym> = t333;

    // 0x140f836c5: cmp esi, 0x39920f1d
    *(bytes<0>*)<sym> = t334;

    // 0x140f836cb: adc r13d, 0
    *(bytes<0>*)<sym> = t335;

    // 0x140f836d2: cmp rdx, rax
    *(bytes<0>*)<sym> = t336;

    // 0x140f836d5: sbb r13d, ecx
    *(bytes<0>*)<sym> = t337;

    // 0x140f836d8: add r13d, 0x5845f9d6
    *(bytes<0>*)<sym> = t338;

    // 0x140f83720: mov qword ptr [r14 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t339;
    *(uint8_t*)0x7fff001fee76 = t340;
    *(uint8_t*)0x7fff001fee75 = t341;
    *(uint8_t*)0x7fff001fee74 = t342;
    *(uint8_t*)0x7fff001fee73 = t343;
    *(uint8_t*)0x7fff001fee72 = t344;
    *(uint8_t*)0x7fff001fee71 = t345;
    *(uint64_t*)0x7fff001fee70 = v9792;

    // 0x140f837a6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9936;

    // 0x140f83802: mov qword ptr [r14 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t346;
    *(uint8_t*)0x7fff001feece = t347;
    *(uint8_t*)0x7fff001feecd = t348;
    *(uint8_t*)0x7fff001feecc = t349;
    *(uint8_t*)0x7fff001feecb = t350;
    *(uint8_t*)0x7fff001feeca = t351;
    *(uint8_t*)0x7fff001feec9 = t352;
    *(uint64_t*)0x7fff001feec8 = v10074;

    // 0x140f83848: mov qword ptr [r14 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t353;
    *(uint8_t*)0x7fff001fef2e = t354;
    *(uint8_t*)0x7fff001fef2d = t355;
    *(uint8_t*)0x7fff001fef2c = t356;
    *(uint8_t*)0x7fff001fef2b = t357;
    *(uint8_t*)0x7fff001fef2a = t358;
    *(uint8_t*)0x7fff001fef29 = t359;
    *(uint64_t*)0x7fff001fef28 = v10168;

    // 0x140f83882: mov qword ptr [r14 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v10247;

    // 0x140f838ae: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
    *(uint64_t*)0x7fff001fef98 = v10310;

    // 0x140f838ca: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
    *(uint64_t*)0x7fff001fefb0 = v10345;

    // 0x140f83911: mov qword ptr [r14 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v10422;

    // 0x140f83954: mov qword ptr [r14 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10494;

    // 0x140f83988: mov qword ptr [r14 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10547;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v10688;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t374;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v10354;
    *(uint8_t*)0x7fff001ff02e = v10355;
    *(uint8_t*)0x7fff001ff02d = v10356;
    *(uint8_t*)0x7fff001ff02c = v10357;
    *(uint8_t*)0x7fff001ff02b = v10358;
    *(uint8_t*)0x7fff001ff02a = v10359;
    *(uint8_t*)0x7fff001ff029 = v10360;
    *(uint128_t*)0x7fff001ff028 = v10774;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t375;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v10319;
    *(uint8_t*)0x7fff001ff016 = v10320;
    *(uint8_t*)0x7fff001ff015 = v10321;
    *(uint8_t*)0x7fff001ff014 = v10322;
    *(uint8_t*)0x7fff001ff013 = v10323;
    *(uint8_t*)0x7fff001ff012 = v10324;
    *(uint8_t*)0x7fff001ff011 = v10325;
    *(uint8_t*)0x7fff001ff00f = v2584;
    *(uint8_t*)0x7fff001ff00e = v2585;
    *(uint8_t*)0x7fff001ff00d = v2586;
    *(uint8_t*)0x7fff001ff00c = v2587;
    *(uint8_t*)0x7fff001ff00b = v2588;
    *(uint8_t*)0x7fff001ff00a = v2589;
    *(uint8_t*)0x7fff001ff009 = v2590;
    *(uint128_t*)0x7fff001ff008 = v10835;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t376;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v10926;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t377;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v2483;
    *(uint8_t*)0x7fff001fefbe = v2484;
    *(uint8_t*)0x7fff001fefbd = v2485;
    *(uint8_t*)0x7fff001fefbc = v2486;
    *(uint8_t*)0x7fff001fefbb = v2487;
    *(uint8_t*)0x7fff001fefba = v2488;
    *(uint8_t*)0x7fff001fefb9 = v2489;
    *(uint128_t*)0x7fff001fefb8 = v10987;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t378;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v10256;
    *(uint8_t*)0x7fff001fefae = v10257;
    *(uint8_t*)0x7fff001fefad = v10258;
    *(uint8_t*)0x7fff001fefac = v10259;
    *(uint8_t*)0x7fff001fefab = v10260;
    *(uint8_t*)0x7fff001fefaa = v10261;
    *(uint8_t*)0x7fff001fefa9 = v10262;
    *(uint128_t*)0x7fff001fefa8 = v11018;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t379;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v10177;
    *(uint8_t*)0x7fff001fefa6 = v10178;
    *(uint8_t*)0x7fff001fefa5 = v10179;
    *(uint8_t*)0x7fff001fefa4 = v10180;
    *(uint8_t*)0x7fff001fefa3 = v10181;
    *(uint8_t*)0x7fff001fefa2 = v10182;
    *(uint8_t*)0x7fff001fefa1 = v10183;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v11049;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t380;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v10083;
    *(uint8_t*)0x7fff001fef46 = v10084;
    *(uint8_t*)0x7fff001fef45 = v10085;
    *(uint8_t*)0x7fff001fef44 = v10086;
    *(uint8_t*)0x7fff001fef43 = v10087;
    *(uint8_t*)0x7fff001fef42 = v10088;
    *(uint8_t*)0x7fff001fef41 = v10089;
    *(uint8_t*)0x7fff001fef3f = v2214;
    *(uint8_t*)0x7fff001fef3e = v2215;
    *(uint8_t*)0x7fff001fef3d = v2216;
    *(uint8_t*)0x7fff001fef3c = v2217;
    *(uint8_t*)0x7fff001fef3b = v2218;
    *(uint8_t*)0x7fff001fef3a = v2219;
    *(uint8_t*)0x7fff001fef39 = v2220;
    *(uint128_t*)0x7fff001fef38 = v11230;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t381;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2184;
    *(uint8_t*)0x7fff001fef16 = v2185;
    *(uint8_t*)0x7fff001fef15 = v2186;
    *(uint8_t*)0x7fff001fef14 = v2187;
    *(uint8_t*)0x7fff001fef13 = v2188;
    *(uint8_t*)0x7fff001fef12 = v2189;
    *(uint8_t*)0x7fff001fef11 = v2190;
    *(uint8_t*)0x7fff001fef10 = v2191;
    *(uint8_t*)0x7fff001fef0f = v2165;
    *(uint8_t*)0x7fff001fef0e = v2166;
    *(uint8_t*)0x7fff001fef0d = v2167;
    *(uint8_t*)0x7fff001fef0c = v2168;
    *(uint8_t*)0x7fff001fef0b = v2169;
    *(uint8_t*)0x7fff001fef0a = v2170;
    *(uint8_t*)0x7fff001fef09 = v2171;
    *(uint128_t*)0x7fff001fef08 = v11321;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x60;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x4;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t382;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v9801;
    *(uint8_t*)0x7fff001feeee = v9802;
    *(uint8_t*)0x7fff001feeed = v9803;
    *(uint8_t*)0x7fff001feeec = v9804;
    *(uint8_t*)0x7fff001feeeb = v9805;
    *(uint8_t*)0x7fff001feeea = v9806;
    *(uint8_t*)0x7fff001feee9 = v9807;
    *(uint128_t*)0x7fff001feee8 = v11382;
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
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t383;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v9577;
    *(uint8_t*)0x7fff001feec6 = v9578;
    *(uint8_t*)0x7fff001feec5 = v9579;
    *(uint8_t*)0x7fff001feec4 = v9580;
    *(uint8_t*)0x7fff001feec3 = v9581;
    *(uint8_t*)0x7fff001feec2 = v9582;
    *(uint8_t*)0x7fff001feec1 = v9583;
    *(uint8_t*)0x7fff001feebf = v9566;
    *(uint8_t*)0x7fff001feebe = v9567;
    *(uint8_t*)0x7fff001feebd = v9568;
    *(uint8_t*)0x7fff001feebc = v9569;
    *(uint8_t*)0x7fff001feebb = v9570;
    *(uint8_t*)0x7fff001feeba = v9571;
    *(uint8_t*)0x7fff001feeb9 = v9572;
    *(uint128_t*)0x7fff001feeb8 = v11473;

    // 0x141b6faae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feeb8 = v11528;

    // 0x141b6fabf: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff058 = v11549;

    // 0x140f82d40: push rbp
    *(uint8_t*)0x7fff001feea7 = t384;
    *(uint8_t*)0x7fff001feea6 = t385;
    *(uint8_t*)0x7fff001feea5 = t386;
    *(uint8_t*)0x7fff001feea4 = t387;
    *(uint8_t*)0x7fff001feea3 = t388;
    *(uint8_t*)0x7fff001feea2 = t389;
    *(uint8_t*)0x7fff001feea1 = t390;
    *(uint64_t*)0x7fff001feea0 = v10684;

    // 0x140f82d5b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v11612;

    // 0x140f82dff: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee78 = v11699;

    // 0x140f82e24: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee88 = v11819;

    // 0x140f82e3f: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee98 = v11691;

    // 0x140f82e92: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f82ea3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v11978;

    // 0x140f82eb7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x20428faeabc1459c;

    // 0x140f82ece: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fee48 = v12025;

    // 0x140f82ee8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v11664;

    // 0x140f82ef2: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fee27 = 0x33;
    *(uint8_t*)0x7fff001fee26 = 0xe9;
    *(uint8_t*)0x7fff001fee25 = 0xe4;
    *(uint8_t*)0x7fff001fee24 = 0x13;
    *(uint8_t*)0x7fff001fee23 = 0xe7;
    *(uint8_t*)0x7fff001fee22 = 0xa0;
    *(uint8_t*)0x7fff001fee21 = 0xc;
    *(uint64_t*)0x7fff001fee20 = v12101;

    // 0x140f82efa: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee57 = t391;
    *(uint8_t*)0x7fff001fee56 = t392;
    *(uint8_t*)0x7fff001fee55 = t393;
    *(uint8_t*)0x7fff001fee54 = t394;
    *(uint8_t*)0x7fff001fee53 = t395;
    *(uint8_t*)0x7fff001fee52 = t396;
    *(uint8_t*)0x7fff001fee51 = t397;
    *(uint64_t*)0x7fff001fee50 = v12114;

    // 0x140f82f02: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fedf7 = t398;
    *(uint8_t*)0x7fff001fedf6 = t399;
    *(uint8_t*)0x7fff001fedf5 = t400;
    *(uint8_t*)0x7fff001fedf4 = t401;
    *(uint8_t*)0x7fff001fedf3 = t402;
    *(uint8_t*)0x7fff001fedf2 = t403;
    *(uint8_t*)0x7fff001fedf1 = t404;
    *(uint64_t*)0x7fff001fedf0 = v12127;

    // 0x140f82f10: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fedff = t405;
    *(uint8_t*)0x7fff001fedfe = t406;
    *(uint8_t*)0x7fff001fedfd = t407;
    *(uint8_t*)0x7fff001fedfc = t408;
    *(uint8_t*)0x7fff001fedfb = t409;
    *(uint8_t*)0x7fff001fedfa = t410;
    *(uint8_t*)0x7fff001fedf9 = t411;
    *(uint64_t*)0x7fff001fedf8 = v12140;

    // 0x140f82f25: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fede7 = t412;
    *(uint8_t*)0x7fff001fede6 = t413;
    *(uint8_t*)0x7fff001fede5 = t414;
    *(uint8_t*)0x7fff001fede4 = t415;
    *(uint8_t*)0x7fff001fede3 = t416;
    *(uint8_t*)0x7fff001fede2 = t417;
    *(uint8_t*)0x7fff001fede1 = t418;
    *(uint64_t*)0x7fff001fede0 = v12155;

    // 0x140f82f33: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fedd7 = t419;
    *(uint8_t*)0x7fff001fedd6 = t420;
    *(uint8_t*)0x7fff001fedd5 = t421;
    *(uint8_t*)0x7fff001fedd4 = t422;
    *(uint8_t*)0x7fff001fedd3 = t423;
    *(uint8_t*)0x7fff001fedd2 = t424;
    *(uint8_t*)0x7fff001fedd1 = t425;
    *(uint64_t*)0x7fff001fedd0 = v12168;

    // 0x140f82f41: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fedcf = t426;
    *(uint8_t*)0x7fff001fedce = t427;
    *(uint8_t*)0x7fff001fedcd = t428;
    *(uint8_t*)0x7fff001fedcc = t429;
    *(uint8_t*)0x7fff001fedcb = t430;
    *(uint8_t*)0x7fff001fedca = t431;
    *(uint8_t*)0x7fff001fedc9 = t432;
    *(uint64_t*)0x7fff001fedc8 = v12181;

    // 0x140f82f4f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12194;

    // 0x140f82f61: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001feddf = 0x40;
    *(uint8_t*)0x7fff001fedde = 0x81;
    *(uint8_t*)0x7fff001feddd = 0x93;
    *(uint8_t*)0x7fff001feddc = 0xe3;
    *(uint8_t*)0x7fff001feddb = 0x4d;
    *(uint8_t*)0x7fff001fedda = 0x67;
    *(uint8_t*)0x7fff001fedd9 = 0x1;
    *(uint64_t*)0x7fff001fedd8 = v12209;

    // 0x140f82f77: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xd7d15597f6592b16;

    // 0x140f82f7d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee90 = v12241;

    // 0x140f82fc2: mov qword ptr [rdi + r11], rbx
    *(uint64_t*)0x7fff001fedb8 = v12302;

    // 0x140f82ff9: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fee58 = v12365;

    // 0x140f83069: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fee60 = v12525;

    // 0x140f830ab: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee80 = v12426;

    // 0x140f830cf: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v12440;

    // 0x140f830ff: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fee68 = v12752;

    // 0x140f83110: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fee47 = 0x84;
    *(uint8_t*)0x7fff001fee46 = 0x26;
    *(uint8_t*)0x7fff001fee45 = 0xa5;
    *(uint8_t*)0x7fff001fee44 = 0xaf;
    *(uint8_t*)0x7fff001fee43 = 0xe8;
    *(uint8_t*)0x7fff001fee42 = 0x2b;
    *(uint8_t*)0x7fff001fee41 = 0x14;
    *(uint64_t*)0x7fff001fee40 = v12231;

    // 0x140f8314a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee70 = v12841;

    // 0x140f83182: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001fee4f = 0xf9;
    *(uint8_t*)0x7fff001fee4e = 0xc3;
    *(uint8_t*)0x7fff001fee4d = 0x53;
    *(uint8_t*)0x7fff001fee4c = 0xfb;
    *(uint8_t*)0x7fff001fee4b = 0xd8;
    *(uint8_t*)0x7fff001fee4a = 0x51;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v12913;

    // 0x140f83259: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4ec479bd67280cd9;

    // 0x140f8326a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v13178;

    // 0x140f8329d: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fee5f = 0x4c;
    *(uint8_t*)0x7fff001fee5e = 0x20;
    *(uint8_t*)0x7fff001fee5d = 0x1f;
    *(uint8_t*)0x7fff001fee5c = 0x98;
    *(uint8_t*)0x7fff001fee5b = 0x9d;
    *(uint8_t*)0x7fff001fee5a = 0x20;
    *(uint8_t*)0x7fff001fee59 = 0x67;
    *(uint64_t*)0x7fff001fee58 = v13249;

    // 0x140f83370: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13492;

    // 0x140f833d0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x33251aafceb4524b;

    // 0x140f833f6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee98 = v13624;

    // 0x140f83441: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fee1f = 0x87;
    *(uint8_t*)0x7fff001fee1e = 0xd5;
    *(uint8_t*)0x7fff001fee1d = 0x36;
    *(uint8_t*)0x7fff001fee1c = 0x41;
    *(uint8_t*)0x7fff001fee1b = 0x65;
    *(uint8_t*)0x7fff001fee1a = 0xa5;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v13730;

    // 0x140f83511: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v13961;

    // 0x140f8352a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee67 = 0xe8;
    *(uint8_t*)0x7fff001fee66 = 0xb6;
    *(uint8_t*)0x7fff001fee65 = 0xe1;
    *(uint8_t*)0x7fff001fee64 = 0xad;
    *(uint8_t*)0x7fff001fee63 = 0x8b;
    *(uint8_t*)0x7fff001fee62 = 0x45;
    *(uint8_t*)0x7fff001fee61 = 0xfb;
    *(uint64_t*)0x7fff001fee60 = v13987;

    // 0x140f8356c: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001fedbf = 0xd8;
    *(uint8_t*)0x7fff001fedbe = 0xd7;
    *(uint8_t*)0x7fff001fedbd = 0xd0;
    *(uint8_t*)0x7fff001fedbc = 0xf1;
    *(uint8_t*)0x7fff001fedbb = 0xc1;
    *(uint8_t*)0x7fff001fedba = 0xb3;
    *(uint8_t*)0x7fff001fedb9 = 0x10;
    *(uint64_t*)0x7fff001fedb8 = v14048;

    // 0x140f83587: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x860540a727f50fa6;

    // 0x140f835a3: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fee0f = 0xe8;
    *(uint8_t*)0x7fff001fee0e = 0xb6;
    *(uint8_t*)0x7fff001fee0d = 0xe1;
    *(uint8_t*)0x7fff001fee0c = 0xad;
    *(uint8_t*)0x7fff001fee0b = 0x8b;
    *(uint8_t*)0x7fff001fee0a = 0x45;
    *(uint8_t*)0x7fff001fee09 = 0xfb;
    *(uint64_t*)0x7fff001fee08 = v14006;

    // 0x140f835cf: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fee6f = 0x63;
    *(uint8_t*)0x7fff001fee6e = 0x34;
    *(uint8_t*)0x7fff001fee6d = 0xe6;
    *(uint8_t*)0x7fff001fee6c = 0x3b;
    *(uint8_t*)0x7fff001fee6b = 0x5a;
    *(uint8_t*)0x7fff001fee6a = 0x82;
    *(uint8_t*)0x7fff001fee69 = 0xc3;
    *(uint64_t*)0x7fff001fee68 = v14171;

    // 0x140f835fd: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v14102;

    // 0x140f83613: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v14282;

    // 0x140f83649: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v14360;

    // 0x140f83665: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fee57 = 0xbb;
    *(uint8_t*)0x7fff001fee56 = 0xbf;
    *(uint8_t*)0x7fff001fee55 = 0x1a;
    *(uint8_t*)0x7fff001fee54 = 0x55;
    *(uint8_t*)0x7fff001fee53 = 0x4d;
    *(uint8_t*)0x7fff001fee52 = 0x46;
    *(uint8_t*)0x7fff001fee51 = 0xc;
    *(uint64_t*)0x7fff001fee50 = v14396;

    // 0x140f83670: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001feebf = 0xbb;
    *(uint8_t*)0x7fff001feebe = 0xbf;
    *(uint8_t*)0x7fff001feebd = 0x1a;
    *(uint8_t*)0x7fff001feebc = 0x55;
    *(uint8_t*)0x7fff001feebb = 0x4d;
    *(uint8_t*)0x7fff001feeba = 0x46;
    *(uint8_t*)0x7fff001feeb9 = 0xc;
    *(uint64_t*)0x7fff001feeb8 = v14396;

    // 0x140f83673: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001feec7 = t433;
    *(uint8_t*)0x7fff001feec6 = t434;
    *(uint8_t*)0x7fff001feec5 = t435;
    *(uint8_t*)0x7fff001feec4 = t436;
    *(uint8_t*)0x7fff001feec3 = t437;
    *(uint8_t*)0x7fff001feec2 = t438;
    *(uint8_t*)0x7fff001feec1 = t439;
    *(uint64_t*)0x7fff001feec0 = v14384;

    // 0x140f8367e: mov ecx, r15d
    *(bytes<0>*)<sym> = t440;

    // 0x140f83681: and ecx, 0xcc9078e8
    *(bytes<0>*)<sym> = t441;

    // 0x140f836b8: and ecx, 0x308bf3ad
    *(bytes<0>*)<sym> = t442;

    // 0x140f836c5: cmp esi, 0x39920f1d
    *(bytes<0>*)<sym> = t443;

    // 0x140f836cb: adc r13d, 0
    *(bytes<0>*)<sym> = t444;

    // 0x140f836d2: cmp rdx, rax
    *(bytes<0>*)<sym> = t445;

    // 0x140f836d5: sbb r13d, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x140f836d8: add r13d, 0x5845f9d6
    *(bytes<0>*)<sym> = t447;

    // 0x140f83720: mov qword ptr [r14 + 0x30], r8
    *(uint8_t*)0x7fff001feeef = t448;
    *(uint8_t*)0x7fff001feeee = t449;
    *(uint8_t*)0x7fff001feeed = t450;
    *(uint8_t*)0x7fff001feeec = t451;
    *(uint8_t*)0x7fff001feeeb = t452;
    *(uint8_t*)0x7fff001feeea = t453;
    *(uint8_t*)0x7fff001feee9 = t454;
    *(uint64_t*)0x7fff001feee8 = v14644;

    // 0x140f837a6: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee7f = 0xa6;
    *(uint8_t*)0x7fff001fee7e = 0x5c;
    *(uint8_t*)0x7fff001fee7d = 0x1b;
    *(uint8_t*)0x7fff001fee7c = 0x21;
    *(uint8_t*)0x7fff001fee7b = 0xb2;
    *(uint8_t*)0x7fff001fee7a = 0xdd;
    *(uint8_t*)0x7fff001fee79 = 0x79;
    *(uint64_t*)0x7fff001fee78 = v14788;

    // 0x140f83802: mov qword ptr [r14 + 0x88], r15
    *(uint8_t*)0x7fff001fef47 = t455;
    *(uint8_t*)0x7fff001fef46 = t456;
    *(uint8_t*)0x7fff001fef45 = t457;
    *(uint8_t*)0x7fff001fef44 = t458;
    *(uint8_t*)0x7fff001fef43 = t459;
    *(uint8_t*)0x7fff001fef42 = t460;
    *(uint8_t*)0x7fff001fef41 = t461;
    *(uint64_t*)0x7fff001fef40 = v14926;

    // 0x140f83848: mov qword ptr [r14 + 0xe8], r15
    *(uint8_t*)0x7fff001fefa7 = t462;
    *(uint8_t*)0x7fff001fefa6 = t463;
    *(uint8_t*)0x7fff001fefa5 = t464;
    *(uint8_t*)0x7fff001fefa4 = t465;
    *(uint8_t*)0x7fff001fefa3 = t466;
    *(uint8_t*)0x7fff001fefa2 = t467;
    *(uint8_t*)0x7fff001fefa1 = t468;
    *(uint64_t*)0x7fff001fefa0 = v15020;

    // 0x140f83882: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v15099;

    // 0x140f838ae: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001ff017 = t469;
    *(uint8_t*)0x7fff001ff016 = t470;
    *(uint8_t*)0x7fff001ff015 = t471;
    *(uint8_t*)0x7fff001ff014 = t472;
    *(uint8_t*)0x7fff001ff013 = t473;
    *(uint8_t*)0x7fff001ff012 = t474;
    *(uint8_t*)0x7fff001ff011 = t475;
    *(uint64_t*)0x7fff001ff010 = v15162;

    // 0x140f838ca: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001ff02f = t476;
    *(uint8_t*)0x7fff001ff02e = t477;
    *(uint8_t*)0x7fff001ff02d = t478;
    *(uint8_t*)0x7fff001ff02c = t479;
    *(uint8_t*)0x7fff001ff02b = t480;
    *(uint8_t*)0x7fff001ff02a = t481;
    *(uint8_t*)0x7fff001ff029 = t482;
    *(uint64_t*)0x7fff001ff028 = v15197;

    // 0x140f83911: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001ff057 = 0x40;
    *(uint8_t*)0x7fff001ff056 = 0x81;
    *(uint8_t*)0x7fff001ff055 = 0x93;
    *(uint8_t*)0x7fff001ff054 = 0xe3;
    *(uint8_t*)0x7fff001ff053 = 0x4d;
    *(uint8_t*)0x7fff001ff052 = 0x67;
    *(uint8_t*)0x7fff001ff051 = 0x1;
    *(uint64_t*)0x7fff001ff050 = v15274;

    // 0x140f83954: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff05f = 0xbc;
    *(uint8_t*)0x7fff001ff05e = 0x99;
    *(uint8_t*)0x7fff001ff05d = 0xc6;
    *(uint8_t*)0x7fff001ff05c = 0x7c;
    *(uint8_t*)0x7fff001ff05b = 0x75;
    *(uint8_t*)0x7fff001ff05a = 0xf1;
    *(uint8_t*)0x7fff001ff059 = 0x10;
    *(uint64_t*)0x7fff001ff058 = v15346;

    // 0x140f83988: mov qword ptr [r14 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x1;
    *(uint8_t*)0x7fff001ff063 = 0x40;
    *(uint8_t*)0x7fff001ff062 = 0x43;
    *(uint8_t*)0x7fff001ff061 = 0x31;
    *(uint64_t*)0x7fff001ff060 = v15399;

    // 0x14048a622: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x48;
    *(uint8_t*)0x7fff001feeb1 = 0xa6;
    *(uint64_t*)0x7fff001feeb0 = 0x14048a627;
```
