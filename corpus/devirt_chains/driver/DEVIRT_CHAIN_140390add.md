# Devirtualized pseudocode — chain driver_140390add

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140390add` |
| seed | `0xbdf17b2aab1cbe25` |
| insns_emulated | `2293` |
| expected_insns | `2232` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14044919b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1994 |
| raw mem_writes | 2523 |
| stmts after lifting | 4517 |
| constant-only writes before fold | 2951 |
| constant-only writes after fold  | 2951 |
| byte-stores coalesced | 252 |
| stmts killed by DCE | 1624 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff350
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2051), 0x0)
    t2 = zext<?>(v3302)
    t3 = concat(extract<63:8>(v3303), 0x0)
    t4 = (v4817 ^ v4813)
    t5 = (v4819 * v4813)
    t6 = (v4830 >> 0x3c)
    t7 = (v4839 >> 0x20)
    t8 = (v4841 >> (zext<64>(extract<7:0>(v4832)) & 0x3f))
    t9 = (v4848 ^ v4826)
   t10 = (v4867 * v4813)
   t11 = (v4880 ^ v4878)
   t12 = (v4884 * v4878)
   t13 = (v4895 >> 0x3c)
   t14 = (v4904 >> 0x20)
   t15 = (v4906 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
   t16 = (v4913 ^ v4891)
   t17 = (v4920 * v4878)
   t18 = (v4874 ^ v4927)
   t19 = concat(0x7d984b6ad2bef6, ((v4997 == 1) ? 0x1 : 0x0))
   t20 = (v5007 ^ v5005)
   t21 = (v5009 * v5005)
   t22 = (v5020 >> 0x3c)
   t23 = (v5029 >> 0x20)
   t24 = (v5031 >> (zext<64>(extract<7:0>(v5022)) & 0x3f))
   t25 = (v5038 ^ v5016)
   t26 = (v5045 * v5005)
   t27 = (v5052 ^ v4927)
   t28 = concat(0x0, ((v5078 == 1) ? 0x1 : 0x0))
   t29 = (v5097 ^ v5095)
   t30 = (v5101 * v5095)
   t31 = (v5112 >> 0x3c)
   t32 = (v5121 >> 0x20)
   t33 = (v5123 >> (zext<64>(extract<7:0>(v5114)) & 0x3f))
   t34 = (v5130 ^ v5108)
   t35 = (v5137 * v5095)
   t36 = zext<?>(v5148)
   t37 = concat(extract<63:8>(v5149), (((v4997 == 1) ? 0x1 : 0x0) & ((v5078 == 1) ? 0x1 : 0x0)))
   t38 = concat(extract<63:8>(v5149), 0x0)
   t39 = (v5144 ^ v4927)
   t40 = concat(0x0, ((v5187 == 1) ? 0x1 : 0x0))
   t41 = (v5200 ^ v5198)
   t42 = (v5202 * v5198)
   t43 = (v5213 >> 0x3c)
   t44 = (v5222 >> 0x20)
   t45 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
   t46 = (v5231 ^ v5209)
   t47 = (v5238 * v5198)
   t48 = (v5245 ^ v4927)
   t49 = (v5249 - v4859)
   t50 = (v5285 + v5264)
   t51 = zext<?>(v6176)
   t52 = concat(extract<63:8>(v6177), (((v5187 == 1) ? 0x1 : 0x0) & ((v4997 == 1) ? 0x1 : 0x0)))
   t53 = concat(extract<63:8>(v6177), 0x0)
   t54 = zext<?>(v7077)
   t55 = zext<?>(v7288)
   t56 = zext<?>(v7349)
   t57 = zext<?>(v7680)
   t58 = zext<?>(v7771)
   t59 = (v8501 ^ v8499)
   t60 = (v8503 * v8499)
   t61 = (v8514 >> 0x3c)
   t62 = (v8523 >> 0x20)
   t63 = (v8525 >> (zext<64>(extract<7:0>(v8516)) & 0x3f))
   t64 = (v8532 ^ v8510)
   t65 = (v8557 * v8499)
   t66 = (v8570 ^ v8568)
   t67 = (v8572 * v8568)
   t68 = (v8583 >> 0x3c)
   t69 = (v8592 >> 0x20)
   t70 = (v8594 >> (zext<64>(extract<7:0>(v8585)) & 0x3f))
   t71 = (v8601 ^ v8579)
   t72 = (v8608 * v8568)
   t73 = (v8615 ^ v8564)
   t74 = (v8657 ^ v8650)
   t75 = concat(0x7fff001fee, ((v8664 == 1) ? 0x1 : 0x0))
   t76 = (v8681 ^ v8679)
   t77 = (v8694 * v8679)
   t78 = (v8705 >> 0x3c)
   t79 = (v8714 >> 0x20)
   t80 = (v8716 >> (zext<64>(extract<7:0>(v8707)) & 0x3f))
   t81 = (v8723 ^ v8701)
   t82 = (v8730 * v8679)
   t83 = (v8737 ^ v8564)
   t84 = (v8759 ^ v8741)
   t85 = concat(0x3499511d7639cf, ((v8766 == 1) ? 0x1 : 0x0))
   t86 = (v8787 ^ v8785)
   t87 = (v8789 * v8785)
   t88 = (v8800 >> 0x3c)
   t89 = (v8809 >> 0x20)
   t90 = (v8811 >> (zext<64>(extract<7:0>(v8802)) & 0x3f))
   t91 = (v8818 ^ v8796)
   t92 = (v8825 * v8785)
   t93 = (v8832 ^ v8564)
   t94 = (v8843 ^ v8836)
   t95 = concat(0x7fff001ff1, ((v8850 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v9165)
   t97 = concat(extract<63:8>(v9166), (((v8766 == 1) ? 0x1 : 0x0) & ((v8664 == 1) ? 0x1 : 0x0)))
   t98 = concat(extract<63:8>(v9166), ((((v8766 == 1) ? 0x1 : 0x0) & ((v8664 == 1) ? 0x1 : 0x0)) & ((v8850 == 1) ? 0x1 : 0x0)))
   t99 = zext<?>(v9183)
  t100 = zext<?>(v9186)
  t101 = (v9738 | v9720)
  t102 = (v9758 | v9740)
  t103 = (v9772 * v9765)
  t104 = (v9778 + v9774)
  t105 = concat(0x7fff001fee, (((v8664 == 1) ? 0x1 : 0x0) & ((v8850 == 1) ? 0x1 : 0x0)))
  t106 = concat(0x7fff001fee, ((((v8664 == 1) ? 0x1 : 0x0) & ((v8850 == 1) ? 0x1 : 0x0)) & ((v8766 == 1) ? 0x1 : 0x0)))
  t107 = zext<?>(v9884)
  t108 = zext<?>(v9889)
  t109 = (v9897 | v9890)
  t110 = (v9904 | v9911)
  t111 = (v9927 * v9920)
  t112 = (v9920 * v9933)
  t113 = extract<127:64>((zext<?>(v9920) * 0xeb08bc47834d1bac))
  t114 = (v9936 + v9929)
  t115 = (v9780 * v2051)
  t116 = (v9935 + v10041)
  t117 = ((v10062 + v9940) + zext<?>(v10045))
  t118 = (v10113 * v10100)
  t119 = (v10130 >> 0x28)
  t120 = (v10115 + 0x20)
  t121 = (v10139 & v10147)
  t122 = zext<?>(v10164)
  t123 = (v10165 << 0x28)
  t124 = (v10296 | v10149)
  t125 = (v10353 - v10303)
  t126 = (v11714 ^ v11712)
  t127 = (v11716 * v11712)
  t128 = (v11727 >> 0x3c)
  t129 = (v11736 >> 0x20)
  t130 = (v11738 >> (zext<64>(extract<7:0>(v11729)) & 0x3f))
  t131 = (v11745 ^ v11723)
  t132 = (v11770 * v11712)
  t133 = (v11777 ^ v8564)
  t134 = (v11781 - v11818)
  t135 = (v11834 + v11826)
  t136 = (v11836 * v9187)
  t137 = (v11844 + v11818)
  t138 = (v11914 - v11848)
  t139 = (v11907 - v11848)
  t140 = (v11928 - v11924)
  t141 = (v11984 + v11936)
  t142 = (v12018 + v11848)
  t143 = (v12005 - v11848)
  t144 = (v12028 - v11924)
  t145 = (v12052 - v12020)
  t146 = (v12044 - v12064)
  t147 = (v12076 + v12068)
  t148 = (v12020 + v10173)
  t149 = (v12086 + v12064)
  t150 = (v12102 + v12094)
  t151 = (v12369 - v12357)
  t152 = (v12387 * v12389)
  t153 = (v12379 - v12391)
  t154 = (v12403 + v12395)
  t155 = (v12361 + v12391)
  t156 = (v12421 - v12391)
  t157 = (v12413 + v12433)
  t158 = (v12423 - v12433)
  t159 = (v12491 + v12437)
  t160 = (v12523 - v12516)
  t161 = (v12533 + v12525)
  t162 = (v12592 + v12600)
  t163 = (v12737 | v12744)
  t164 = (v12746 * v12706)
  t165 = (v12759 + v12753)
  t166 = (v12794 | v12798)
  t167 = (v12895 | v8659)
  t168 = (v12897 | v8845)
  t169 = concat(0x0, ((v12944 == 0) ? 0x1 : 0x0))
  t170 = concat(0x0, (((v12944 == 0) ? 0x1 : 0x0) & 0xda))
  t171 = zext<?>(v12963)
  t172 = (v12964 | v12865)
  t173 = (v12975 * v12966)
  t174 = (v13105 * v12796)
  t175 = (v13081 + v13109)
  t176 = (v13097 - v13109)
  t177 = (v13089 - v13109)
  t178 = (v13113 + v13139)
  t179 = (v13129 - v13139)
  t180 = (v13159 + v13143)
  t181 = (v13173 | v12744)
  t182 = (v13232 * v13234)
  t183 = (v13223 | v13107)
  t184 = (v13240 * v13234)
  t185 = (v13253 * v13251)
  t186 = (v13255 + v13236)
  t187 = (v13247 * v13230)
  t188 = (v13292 * v13234)
  t189 = (v13234 * v13251)
  t190 = (v13294 + v13267)
  t191 = (v13284 + v13302)
  t192 = (v13267 - v13318)
  t193 = (v13322 + v13298)
  t194 = (v13338 - v13318)
  t195 = (v13318 + v13259)
  t196 = (v13374 + v13382)
  t197 = (v13467 | v12744)
  t198 = (v13517 * v13469)
  t199 = (v13525 + v13509)
  t200 = (v13612 * v13529)
  t201 = (v13620 + v13604)
  t202 = (v13747 * v13529)
  t203 = (v13755 + v13739)
  t204 = (v12979 + v13652)
  t205 = (v14243 + v14204)
  t206 = (v14245 - v14239)
  t207 = (v14253 * v14261)
  t208 = (v14275 - v14263)
  t209 = (v14293 + v14283)
  t210 = (v14204 + v10100)
  t211 = (v14303 - v14239)
  t212 = (v14311 + v14291)
  t213 = (v14319 - v14291)
  t214 = (v14327 + v14345)
  t215 = (v14335 - v14345)
  t216 = (v14365 + v14349)
  t217 = (v14453 * v14261)
  t218 = (v14443 - v14461)
  t219 = (v14473 + v14465)
  t220 = (v14465 - v14483)
  t221 = (v14495 + v14487)
  t222 = (v14517 + v14509)
  t223 = (v14539 + v14461)
  t224 = (v14547 + v14483)
  t225 = (v14563 + v14527)
  t226 = (v14579 + v14571)
  t227 = (v14581 + v12118)
  t228 = extract<63:56>(v2048)
  t229 = extract<55:48>(v2048)
  t230 = extract<47:40>(v2048)
  t231 = extract<39:32>(v2048)
  t232 = extract<31:24>(v2048)
  t233 = extract<23:16>(v2048)
  t234 = extract<15:8>(v2048)
  t235 = extract<63:56>(v2050)
  t236 = extract<55:48>(v2050)
  t237 = extract<47:40>(v2050)
  t238 = extract<39:32>(v2050)
  t239 = extract<31:24>(v2050)
  t240 = extract<23:16>(v2050)
  t241 = extract<15:8>(v2050)
  t242 = extract<63:56>(v2054)
  t243 = extract<55:48>(v2054)
  t244 = extract<47:40>(v2054)
  t245 = extract<39:32>(v2054)
  t246 = extract<31:24>(v2054)
  t247 = extract<23:16>(v2054)
  t248 = extract<15:8>(v2054)
  t249 = extract<63:56>(v2058)
  t250 = extract<55:48>(v2058)
  t251 = extract<47:40>(v2058)
  t252 = extract<39:32>(v2058)
  t253 = extract<31:24>(v2058)
  t254 = extract<23:16>(v2058)
  t255 = extract<15:8>(v2058)
  t256 = extract<63:56>(v2056)
  t257 = extract<55:48>(v2056)
  t258 = extract<47:40>(v2056)
  t259 = extract<39:32>(v2056)
  t260 = extract<31:24>(v2056)
  t261 = extract<23:16>(v2056)
  t262 = extract<15:8>(v2056)
  t263 = extract<63:56>(v2051)
  t264 = extract<55:48>(v2051)
  t265 = extract<47:40>(v2051)
  t266 = extract<39:32>(v2051)
  t267 = extract<31:24>(v2051)
  t268 = extract<23:16>(v2051)
  t269 = extract<15:8>(v2051)
  t270 = extract<63:56>(v2053)
  t271 = extract<55:48>(v2053)
  t272 = extract<47:40>(v2053)
  t273 = extract<39:32>(v2053)
  t274 = extract<31:24>(v2053)
  t275 = extract<23:16>(v2053)
  t276 = extract<15:8>(v2053)
  t277 = extract<63:56>(v2055)
  t278 = extract<55:48>(v2055)
  t279 = extract<47:40>(v2055)
  t280 = extract<39:32>(v2055)
  t281 = extract<31:24>(v2055)
  t282 = extract<23:16>(v2055)
  t283 = extract<15:8>(v2055)
  t284 = extract<63:56>(v2057)
  t285 = extract<55:48>(v2057)
  t286 = extract<47:40>(v2057)
  t287 = extract<39:32>(v2057)
  t288 = extract<31:24>(v2057)
  t289 = extract<23:16>(v2057)
  t290 = extract<15:8>(v2057)
  t291 = extract<63:56>(v2403)
  t292 = extract<55:48>(v2403)
  t293 = extract<47:40>(v2403)
  t294 = extract<39:32>(v2403)
  t295 = extract<31:24>(v2403)
  t296 = extract<23:16>(v2403)
  t297 = extract<15:8>(v2403)
  t298 = extract<63:56>(v2059)
  t299 = extract<55:48>(v2059)
  t300 = extract<47:40>(v2059)
  t301 = extract<39:32>(v2059)
  t302 = extract<31:24>(v2059)
  t303 = extract<23:16>(v2059)
  t304 = extract<15:8>(v2059)
  t305 = extract<63:56>(v2049)
  t306 = extract<55:48>(v2049)
  t307 = extract<47:40>(v2049)
  t308 = extract<39:32>(v2049)
  t309 = extract<31:24>(v2049)
  t310 = extract<23:16>(v2049)
  t311 = extract<15:8>(v2049)
  t312 = extract<63:56>(v3094)
  t313 = extract<55:48>(v3094)
  t314 = extract<47:40>(v3094)
  t315 = extract<39:32>(v3094)
  t316 = extract<31:24>(v3094)
  t317 = extract<23:16>(v3094)
  t318 = extract<15:8>(v3094)
  t319 = extract<63:56>(v3109)
  t320 = extract<55:48>(v3109)
  t321 = extract<47:40>(v3109)
  t322 = extract<39:32>(v3109)
  t323 = extract<31:24>(v3109)
  t324 = extract<23:16>(v3109)
  t325 = extract<15:8>(v3109)
  t326 = extract<63:56>(v3122)
  t327 = extract<55:48>(v3122)
  t328 = extract<47:40>(v3122)
  t329 = extract<39:32>(v3122)
  t330 = extract<31:24>(v3122)
  t331 = extract<23:16>(v3122)
  t332 = extract<15:8>(v3122)
  t333 = extract<63:56>(v3200)
  t334 = extract<55:48>(v3200)
  t335 = extract<47:40>(v3200)
  t336 = extract<39:32>(v3200)
  t337 = extract<31:24>(v3200)
  t338 = extract<23:16>(v3200)
  t339 = extract<15:8>(v3200)
  t340 = extract<63:56>(v3213)
  t341 = extract<55:48>(v3213)
  t342 = extract<47:40>(v3213)
  t343 = extract<39:32>(v3213)
  t344 = extract<31:24>(v3213)
  t345 = extract<23:16>(v3213)
  t346 = extract<15:8>(v3213)
  t347 = extract<63:56>(v3226)
  t348 = extract<55:48>(v3226)
  t349 = extract<47:40>(v3226)
  t350 = extract<39:32>(v3226)
  t351 = extract<31:24>(v3226)
  t352 = extract<23:16>(v3226)
  t353 = extract<15:8>(v3226)
  t354 = extract<63:56>(v3239)
  t355 = extract<55:48>(v3239)
  t356 = extract<47:40>(v3239)
  t357 = extract<39:32>(v3239)
  t358 = extract<31:24>(v3239)
  t359 = extract<23:16>(v3239)
  t360 = extract<15:8>(v3239)
  t361 = extract<31:0>(v2806)
  t362 = (v4982 - v4989)
  t363 = ((v4997 == 1) ? 0x1 : 0x0)
  t364 = (v5056 - v5063)
  t365 = extract<31:0>(v4999)
  t366 = (v5165 - v5172)
  t367 = ((v5187 == 1) ? 0x1 : 0x0)
  t368 = extract<31:0>(v5189)
  t369 = extract<63:56>(v5961)
  t370 = extract<55:48>(v5961)
  t371 = extract<47:40>(v5961)
  t372 = extract<39:32>(v5961)
  t373 = extract<31:24>(v5961)
  t374 = extract<23:16>(v5961)
  t375 = extract<15:8>(v5961)
  t376 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t377 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t378 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v6429, v6430, v6431, v6432, v6433, v6434, v6435, v6436)
  t379 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t380 = concat(v5970, v5971, v5972, v5973, v5974, v5975, v5976, v5977, v5872, v5873, v5874, v5875, v5876, v5877, v5878, v5879)
  t381 = extract<63:56>(v6987)
  t382 = extract<55:48>(v6987)
  t383 = extract<47:40>(v6987)
  t384 = extract<39:32>(v6987)
  t385 = extract<31:24>(v6987)
  t386 = extract<23:16>(v6987)
  t387 = extract<15:8>(v6987)
  t388 = extract<63:56>(v8659)
  t389 = extract<55:48>(v8659)
  t390 = extract<47:40>(v8659)
  t391 = extract<39:32>(v8659)
  t392 = extract<31:24>(v8659)
  t393 = extract<23:16>(v8659)
  t394 = extract<15:8>(v8659)
  t395 = extract<63:56>(v8497)
  t396 = extract<55:48>(v8497)
  t397 = extract<47:40>(v8497)
  t398 = extract<39:32>(v8497)
  t399 = extract<31:24>(v8497)
  t400 = extract<23:16>(v8497)
  t401 = extract<15:8>(v8497)
  t402 = extract<63:56>(v8564)
  t403 = extract<55:48>(v8564)
  t404 = extract<47:40>(v8564)
  t405 = extract<39:32>(v8564)
  t406 = extract<31:24>(v8564)
  t407 = extract<23:16>(v8564)
  t408 = extract<15:8>(v8564)
  t409 = extract<63:56>(v8761)
  t410 = extract<55:48>(v8761)
  t411 = extract<47:40>(v8761)
  t412 = extract<39:32>(v8761)
  t413 = extract<31:24>(v8761)
  t414 = extract<23:16>(v8761)
  t415 = extract<15:8>(v8761)
  t416 = extract<63:56>(v8845)
  t417 = extract<55:48>(v8845)
  t418 = extract<47:40>(v8845)
  t419 = extract<39:32>(v8845)
  t420 = extract<31:24>(v8845)
  t421 = extract<23:16>(v8845)
  t422 = extract<15:8>(v8845)
  t423 = extract<31:0>(v8779)
  t424 = ((((v8766 == 1) ? 0x1 : 0x0) & ((v8664 == 1) ? 0x1 : 0x0)) & ((v8850 == 1) ? 0x1 : 0x0))
  t425 = zext<?>(v9182)
  t426 = (v9183 & 0x1)
  t427 = extract<63:56>(v9187)
  t428 = extract<55:48>(v9187)
  t429 = extract<47:40>(v9187)
  t430 = extract<39:32>(v9187)
  t431 = extract<31:24>(v9186)
  t432 = extract<23:16>(v9186)
  t433 = extract<15:8>(v9186)
  t434 = extract<63:56>(v9626)
  t435 = extract<55:48>(v9626)
  t436 = extract<47:40>(v9626)
  t437 = extract<39:32>(v9626)
  t438 = ((((v8664 == 1) ? 0x1 : 0x0) & ((v8850 == 1) ? 0x1 : 0x0)) & ((v8766 == 1) ? 0x1 : 0x0))
  t439 = zext<?>(v9883)
  t440 = (v9884 & 0x1)
  t441 = extract<63:56>(v10007)
  t442 = extract<55:48>(v10007)
  t443 = extract<47:40>(v10007)
  t444 = extract<39:32>(v10007)
  t445 = extract<31:24>(v10007)
  t446 = extract<23:16>(v10007)
  t447 = extract<15:8>(v10007)
  t448 = extract<63:56>(v10026)
  t449 = extract<55:48>(v10026)
  t450 = extract<47:40>(v10026)
  t451 = extract<39:32>(v10026)
  t452 = extract<31:24>(v10026)
  t453 = extract<23:16>(v10026)
  t454 = extract<15:8>(v10026)
  t455 = extract<63:56>(v10043)
  t456 = extract<55:48>(v10043)
  t457 = extract<47:40>(v10043)
  t458 = extract<39:32>(v10043)
  t459 = extract<31:24>(v10043)
  t460 = extract<23:16>(v10043)
  t461 = extract<15:8>(v10043)
  t462 = extract<63:56>(v10064)
  t463 = extract<55:48>(v10064)
  t464 = extract<47:40>(v10064)
  t465 = extract<39:32>(v10064)
  t466 = extract<31:24>(v10064)
  t467 = extract<23:16>(v10064)
  t468 = extract<15:8>(v10064)
  t469 = extract<63:56>(v10100)
  t470 = extract<55:48>(v10100)
  t471 = extract<47:40>(v10100)
  t472 = extract<39:32>(v10100)
  t473 = extract<31:24>(v10100)
  t474 = extract<23:16>(v10100)
  t475 = extract<15:8>(v10100)
  t476 = extract<63:56>(v10115)
  t477 = extract<55:48>(v10115)
  t478 = extract<47:40>(v10115)
  t479 = extract<39:32>(v10115)
  t480 = extract<31:24>(v10115)
  t481 = extract<23:16>(v10115)
  t482 = extract<15:8>(v10115)
  t483 = (v10149 - 0x20)
  t484 = (extract<31:0>(v10132) + zext<?>(v10158))
  t485 = extract<63:56>(v10227)
  t486 = extract<55:48>(v10227)
  t487 = extract<47:40>(v10227)
  t488 = extract<39:32>(v10227)
  t489 = extract<31:24>(v10227)
  t490 = extract<23:16>(v10227)
  t491 = extract<15:8>(v10227)
  t492 = extract<63:56>(v12118)
  t493 = extract<55:48>(v12118)
  t494 = extract<47:40>(v12118)
  t495 = extract<39:32>(v12118)
  t496 = extract<31:24>(v12118)
  t497 = extract<23:16>(v12118)
  t498 = extract<15:8>(v12118)
  t499 = extract<63:56>(v12495)
  t500 = extract<55:48>(v12495)
  t501 = extract<47:40>(v12495)
  t502 = extract<39:32>(v12495)
  t503 = extract<31:24>(v12495)
  t504 = extract<23:16>(v12495)
  t505 = extract<15:8>(v12495)
  t506 = extract<63:56>(v12604)
  t507 = extract<55:48>(v12604)
  t508 = extract<47:40>(v12604)
  t509 = extract<39:32>(v12604)
  t510 = extract<31:24>(v12604)
  t511 = extract<23:16>(v12604)
  t512 = extract<15:8>(v12604)
  t513 = extract<63:56>(v12767)
  t514 = extract<55:48>(v12767)
  t515 = extract<47:40>(v12767)
  t516 = extract<39:32>(v12767)
  t517 = extract<31:24>(v12767)
  t518 = extract<23:16>(v12767)
  t519 = extract<15:8>(v12767)
  t520 = (((v12944 == 0) ? 0x1 : 0x0) & 0xda)
  t521 = zext<?>(v12962)
  t522 = extract<63:56>(v12979)
  t523 = extract<55:48>(v12979)
  t524 = extract<47:40>(v12979)
  t525 = extract<39:32>(v12979)
  t526 = extract<31:24>(v12979)
  t527 = extract<23:16>(v12979)
  t528 = extract<15:8>(v12979)
  t529 = extract<63:56>((v12979 + v13652))
  t530 = extract<55:48>((v12979 + v13652))
  t531 = extract<47:40>((v12979 + v13652))
  t532 = extract<39:32>((v12979 + v13652))
  t533 = extract<31:24>((v12979 + v13652))
  t534 = extract<23:16>((v12979 + v13652))
  t535 = extract<15:8>((v12979 + v13652))
  t536 = extract<63:56>(v13942)
  t537 = extract<55:48>(v13942)
  t538 = extract<47:40>(v13942)
  t539 = extract<39:32>(v13942)
  t540 = extract<31:24>(v13942)
  t541 = extract<23:16>(v13942)
  t542 = extract<15:8>(v13942)
  t543 = extract<63:56>(v13955)
  t544 = extract<55:48>(v13955)
  t545 = extract<47:40>(v13955)
  t546 = extract<39:32>(v13955)
  t547 = extract<31:24>(v13955)
  t548 = extract<23:16>(v13955)
  t549 = extract<15:8>(v13955)
  t550 = extract<63:56>(v13968)
  t551 = extract<55:48>(v13968)
  t552 = extract<47:40>(v13968)
  t553 = extract<39:32>(v13968)
  t554 = extract<31:24>(v13968)
  t555 = extract<23:16>(v13968)
  t556 = extract<15:8>(v13968)
  t557 = extract<63:56>(v13994)
  t558 = extract<55:48>(v13994)
  t559 = extract<47:40>(v13994)
  t560 = extract<39:32>(v13994)
  t561 = extract<31:24>(v13994)
  t562 = extract<23:16>(v13994)
  t563 = extract<15:8>(v13994)
  t564 = extract<63:56>(v14020)
  t565 = extract<55:48>(v14020)
  t566 = extract<47:40>(v14020)
  t567 = extract<39:32>(v14020)
  t568 = extract<31:24>(v14020)
  t569 = extract<23:16>(v14020)
  t570 = extract<15:8>(v14020)
  t571 = extract<63:56>(v14033)
  t572 = extract<55:48>(v14033)
  t573 = extract<47:40>(v14033)
  t574 = extract<39:32>(v14033)
  t575 = extract<31:24>(v14033)
  t576 = extract<23:16>(v14033)
  t577 = extract<15:8>(v14033)
  t578 = extract<63:56>(v13163)
  t579 = extract<55:48>(v13163)
  t580 = extract<47:40>(v13163)
  t581 = extract<39:32>(v13163)
  t582 = extract<31:24>(v13163)
  t583 = extract<23:16>(v13163)
  t584 = extract<15:8>(v13163)
  t585 = extract<63:56>(v13386)
  t586 = extract<55:48>(v13386)
  t587 = extract<47:40>(v13386)
  t588 = extract<39:32>(v13386)
  t589 = extract<31:24>(v13386)
  t590 = extract<23:16>(v13386)
  t591 = extract<15:8>(v13386)
  t592 = extract<63:56>(v13531)
  t593 = extract<55:48>(v13531)
  t594 = extract<47:40>(v13531)
  t595 = extract<39:32>(v13531)
  t596 = extract<31:24>(v13531)
  t597 = extract<23:16>(v13531)
  t598 = extract<15:8>(v13531)
  t599 = extract<63:56>(v13624)
  t600 = extract<55:48>(v13624)
  t601 = extract<47:40>(v13624)
  t602 = extract<39:32>(v13624)
  t603 = extract<31:24>(v13624)
  t604 = extract<23:16>(v13624)
  t605 = extract<15:8>(v13624)
  t606 = extract<63:56>(v13759)
  t607 = extract<55:48>(v13759)
  t608 = extract<47:40>(v13759)
  t609 = extract<39:32>(v13759)
  t610 = extract<31:24>(v13759)
  t611 = extract<23:16>(v13759)
  t612 = extract<15:8>(v13759)
  t613 = extract<63:56>(v14369)
  t614 = extract<55:48>(v14369)
  t615 = extract<47:40>(v14369)
  t616 = extract<39:32>(v14369)
  t617 = extract<31:24>(v14369)
  t618 = extract<23:16>(v14369)
  t619 = extract<15:8>(v14369)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142831fb7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142362547: mov rbp, rsp
    rbp = v2770;

    // 0x142362551: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142362559: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14236256e: setb r9b
    r9 = t1;

    // 0x14236258a: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1423625a6: mov rsi, rax
    rsi = v2792;

    // 0x1423625bc: imul rdi, r13
    rdi = v2864;

    // 0x1423625d4: mov r11, r8
    r11 = v2893;

    // 0x1423625fb: mov r15, r11
    r15 = v2895;

    // 0x1423625fe: add rdx, rdi
    rdx = v2872;

    // 0x142362614: mov rbx, rdi
    rbx = v2963;

    // 0x14236263b: mov r11, r10
    r11 = v2831;

    // 0x142362662: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14236266e: mov r10, r15
    r10 = v2936;

    // 0x142362671: add rdi, r8
    rdi = v3058;

    // 0x142362686: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x142362697: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1423626a3: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1423626ee: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1423626fa: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x142362706: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x142362715: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x142362724: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x142362744: mov rdx, rcx
    rdx = v2842;

    // 0x14236274a: mov rsi, rdx
    rsi = v3274;

    // 0x14236275d: mov ebx, r9d
    rbx = t2;

    // 0x142362760: or bl, r10b
    rbx = t3;

    // 0x142362763: mov r9, r10
    r9 = v3062;

    // 0x142362774: add rdi, r8
    rdi = v3331;

    // 0x142362794: mov r8, rdx
    r8 = v3274;

    // 0x1423627ae: add rdi, r10
    rdi = v3384;

    // 0x1423627ce: mov r8, rdx
    r8 = v3274;

    // 0x1423627e8: add rdi, r10
    rdi = v3437;

    // 0x14236280d: mov r8, rdx
    r8 = v3274;

    // 0x142362827: add rdi, r10
    rdi = v3501;

    // 0x14236284c: mov r8, rdx
    r8 = v3274;

    // 0x142362866: add rdi, r10
    rdi = v3565;

    // 0x14236288b: mov r8, rdx
    r8 = v3274;

    // 0x1423628a5: add rdi, r10
    rdi = v3629;

    // 0x1423628ca: mov r8, rdx
    r8 = v3274;

    // 0x1423628e4: add rdi, r10
    rdi = v3693;

    // 0x142362909: mov r8, rdx
    r8 = v3274;

    // 0x142362923: add rdi, r10
    rdi = v3757;

    // 0x14236295f: add rdi, r8
    rdi = v3819;

    // 0x1423629a7: imul rsi, r13
    rsi = v3894;

    // 0x1423629c5: add rsi, rax
    rsi = v3932;

    // 0x1423629e0: mov rsi, rcx
    rsi = v3954;

    // 0x1423629e3: mov r10, rcx
    r10 = v3954;

    // 0x1423629e6: xor rsi, rax
    rsi = v3956;

    // 0x1423629ed: mov rcx, rsi
    rcx = v3969;

    // 0x1423629f4: mov r9, rsi
    r9 = v3969;

    // 0x142362a08: mov r8, r10
    r8 = v3960;

    // 0x142362a0b: xor r8, rdi
    r8 = v3998;

    // 0x142362a12: mov rcx, r8
    rcx = v4009;

    // 0x142362a19: mov rdx, r8
    rdx = v4009;

    // 0x142362a3b: mov rdi, r10
    rdi = v3960;

    // 0x142362a3e: xor rdi, rsi
    rdi = v4060;

    // 0x142362a45: mov rcx, rdi
    rcx = v4071;

    // 0x142362a4c: mov rax, rdi
    rax = v4071;

    // 0x142362a6a: mov rdi, r10
    rdi = v3960;

    // 0x142362a71: xor rdi, rsi
    rdi = v4118;

    // 0x142362a78: mov rcx, rdi
    rcx = v4140;

    // 0x142362a7f: mov r8, rdi
    r8 = v4140;

    // 0x142362ad7: mov r8, r10
    r8 = v3960;

    // 0x142362ada: xor r8, rdi
    r8 = v4249;

    // 0x142362ae1: mov rcx, r8
    rcx = v4260;

    // 0x142362ae8: mov r10, r8
    r10 = v4260;

    // 0x142362b13: mov rbx, rcx
    rbx = v4321;

    // 0x142362b24: mov rdi, r15
    rdi = v3107;

    // 0x142362b2e: mov rcx, rdi
    rcx = v4352;

    // 0x142362b35: mov rsi, rdi
    rsi = v4352;

    // 0x142362b3c: shr rsi, cl
    rsi = v4367;

    // 0x142362b49: mov r10, r15
    r10 = v3107;

    // 0x142362b53: mov rcx, r10
    rcx = v4392;

    // 0x142362b5a: mov r11, r10
    r11 = v4392;

    // 0x142362b93: sub rdx, rax
    rdx = v4480;

    // 0x142362b96: imul rdx, rcx
    rdx = v4482;

    // 0x142362bb8: mov r10, r15
    r10 = v3107;

    // 0x142362bc2: mov rcx, r10
    rcx = v4525;

    // 0x142362bc9: mov r11, r10
    r11 = v4525;

    // 0x142362bf8: mov r11, r15
    r11 = v3107;

    // 0x142362c09: mov rcx, r11
    rcx = v4607;

    // 0x142362c10: mov rbx, r11
    rbx = v4607;

    // 0x142362c46: mov r9, rcx
    r9 = v4685;

    // 0x142362c57: mov r8, r15
    r8 = v3107;

    // 0x142362c61: mov rcx, r8
    rcx = v4716;

    // 0x142362c68: mov r10, r8
    r10 = v4716;

    // 0x142362c83: add rdx, rax
    rdx = v4490;

    // 0x142362c86: mov rax, r10
    rax = v4756;

    // 0x142362ca7: mov r8, qword ptr [rbp - 0x48]
    r8 = v3200;

    // 0x142362cab: mov rdi, r8
    rdi = v4815;

    // 0x142362cae: xor rdi, rax
    rdi = t4;

    // 0x142362cb1: imul rdi, rax
    rdi = t5;

    // 0x142362cb5: mov rcx, rdi
    rcx = v4826;

    // 0x142362cb8: shr rcx, 0x3c
    rcx = t6;

    // 0x142362cbc: mov rsi, rdi
    rsi = v4826;

    // 0x142362cbf: shr rsi, 0x20
    rsi = t7;

    // 0x142362cc3: shr rsi, cl
    rsi = t8;

    // 0x142362cca: add r13, rdx
    r13 = v4774;

    // 0x142362ccd: xor rsi, rdi
    rsi = t9;

    // 0x142362cd0: imul rsi, rax
    rsi = t10;

    // 0x142362cde: mov rdi, r8
    rdi = v4815;

    // 0x142362ce1: mov r9, r8
    r9 = v4815;

    // 0x142362ce4: xor rdi, rdx
    rdi = t11;

    // 0x142362ce7: imul rdi, rdx
    rdi = t12;

    // 0x142362ceb: mov rcx, rdi
    rcx = v4891;

    // 0x142362cee: shr rcx, 0x3c
    rcx = t13;

    // 0x142362cf2: mov rax, rdi
    rax = v4891;

    // 0x142362cf5: shr rax, 0x20
    rax = t14;

    // 0x142362cf9: shr rax, cl
    rax = t15;

    // 0x142362cfc: xor rax, rdi
    rax = t16;

    // 0x142362cff: imul rax, rdx
    rax = t17;

    // 0x142362d0a: mov r8, qword ptr [rbp - 0x38]
    r8 = v3062;

    // 0x142362d2c: mov r14, rdx
    r14 = v4976;

    // 0x142362d2f: xor rsi, rax
    rsi = t18;

    // 0x142362d3f: sete bl
    rbx = t19;

    // 0x142362d4f: mov rsi, r9
    rsi = v4882;

    // 0x142362d52: xor rsi, rdx
    rsi = t20;

    // 0x142362d55: imul rsi, rdx
    rsi = t21;

    // 0x142362d59: mov rcx, rsi
    rcx = v5016;

    // 0x142362d5c: shr rcx, 0x3c
    rcx = t22;

    // 0x142362d60: mov rdi, rsi
    rdi = v5016;

    // 0x142362d63: shr rdi, 0x20
    rdi = t23;

    // 0x142362d67: shr rdi, cl
    rdi = t24;

    // 0x142362d6a: xor rdi, rsi
    rdi = t25;

    // 0x142362d6d: imul rdi, rdx
    rdi = t26;

    // 0x142362d71: xor rdi, rax
    rdi = t27;

    // 0x142362d83: sete dl
    rdx = t28;

    // 0x142362d86: mov r11, rdx
    r11 = v5080;

    // 0x142362d9a: mov rsi, r9
    rsi = v4882;

    // 0x142362d9d: mov r10, r9
    r10 = v4882;

    // 0x142362da0: xor rsi, rdx
    rsi = t29;

    // 0x142362da3: imul rsi, rdx
    rsi = t30;

    // 0x142362da7: mov rcx, rsi
    rcx = v5108;

    // 0x142362daa: shr rcx, 0x3c
    rcx = t31;

    // 0x142362dae: mov rdi, rsi
    rdi = v5108;

    // 0x142362db1: shr rdi, 0x20
    rdi = t32;

    // 0x142362db5: shr rdi, cl
    rdi = t33;

    // 0x142362db8: xor rdi, rsi
    rdi = t34;

    // 0x142362dbb: imul rdi, rdx
    rdi = t35;

    // 0x142362dbf: mov r9d, ebx
    r9 = t36;

    // 0x142362dc2: and r9b, r11b
    r9 = t37;

    // 0x142362dc5: and r9b, r8b
    r9 = t38;

    // 0x142362dc8: xor rdi, rax
    rdi = t39;

    // 0x142362dda: sete dl
    rdx = t40;

    // 0x142362dea: mov rdi, r10
    rdi = v5099;

    // 0x142362ded: xor rdi, rsi
    rdi = t41;

    // 0x142362df0: imul rdi, rsi
    rdi = t42;

    // 0x142362df4: mov rcx, rdi
    rcx = v5209;

    // 0x142362df7: shr rcx, 0x3c
    rcx = t43;

    // 0x142362dfb: mov r8, rdi
    r8 = v5209;

    // 0x142362dfe: shr r8, 0x20
    r8 = t44;

    // 0x142362e02: shr r8, cl
    r8 = t45;

    // 0x142362e05: xor r8, rdi
    r8 = t46;

    // 0x142362e08: imul r8, rsi
    r8 = t47;

    // 0x142362e0c: xor r8, rax
    r8 = t48;

    // 0x142362e0f: sub r8, r13
    r8 = t49;

    // 0x142362e12: sub r8, r14
    r8 = v5256;

    // 0x142362e15: mov r10, r14
    r10 = v4980;

    // 0x142362e26: add r12, r8
    r12 = t50;

    // 0x142362e33: mov r11, qword ptr [rbp - 0x68]
    r11 = v3187;

    // 0x142362e37: mov rdi, r11
    rdi = v5297;

    // 0x142362e3a: xor rdi, rax
    rdi = v5295;

    // 0x142362e41: mov rcx, rdi
    rcx = v5308;

    // 0x142362e48: mov rsi, rdi
    rsi = v5308;

    // 0x142362e5f: mov r8, r11
    r8 = v5297;

    // 0x142362e62: xor r8, rdi
    r8 = v5344;

    // 0x142362e69: mov rcx, r8
    rcx = v5355;

    // 0x142362e70: mov rbx, r8
    rbx = v5355;

    // 0x142362e94: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2963;

    // 0x142362ea1: add r10, r12
    r10 = v5419;

    // 0x142362ea4: add r10, r13
    r10 = v4859;

    // 0x142362ee8: mov rdi, r11
    rdi = v5297;

    // 0x142362eeb: mov r8, r11
    r8 = v5297;

    // 0x142362eee: xor r8, rax
    r8 = v5508;

    // 0x142362ef5: mov rcx, r8
    rcx = v5521;

    // 0x142362efc: mov rbx, r8
    rbx = v5521;

    // 0x142362f03: shr rbx, cl
    rbx = v5536;

    // 0x142362f30: mov rax, rdi
    rax = v5510;

    // 0x142362f33: mov r8, rdi
    r8 = v5510;

    // 0x142362f36: xor rax, r11
    rax = v5598;

    // 0x142362f3d: mov rcx, rax
    rcx = v5611;

    // 0x142362f44: mov rbx, rax
    rbx = v5611;

    // 0x142362f7c: xor r8, rbx
    r8 = v5691;

    // 0x142362f83: mov rcx, r8
    rcx = v5700;

    // 0x142362f8a: mov rax, r8
    rax = v5700;

    // 0x142362fa1: sub rax, qword ptr [rbp - 0x18]
    rax = v5747;

    // 0x142362fa5: sub rax, r12
    rax = v5755;

    // 0x142362fa8: sub rax, r9
    rax = v5763;

    // 0x142362fbc: add r10, r9
    r10 = v5789;

    // 0x142362fd7: mov rsi, rdx
    rsi = v5817;

    // 0x142362fda: add rax, rcx
    rax = v5807;

    // 0x142362fe1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5401;

    // 0x142362fe5: or rdx, qword ptr [rbp - 0x90]
    rdx = v4963;

    // 0x142362ff0: mov r13, qword ptr [rbp - 0x80]
    r13 = v2673;

    // 0x142362ff8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3094;

    // 0x142362fff: mov r9, qword ptr [rbp - 0x50]
    r9 = v3960;

    // 0x142363003: sub rcx, r9
    rcx = v5882;

    // 0x142363006: mov rax, rdx
    rax = v5851;

    // 0x142363009: or rax, qword ptr [rbp - 0x40]
    rax = v5468;

    // 0x14236300d: mov r12, qword ptr [rbp - 0x30]
    r12 = v4462;

    // 0x142363011: or r12, qword ptr [rbp - 0x60]
    r12 = v5903;

    // 0x142363019: or r12, rsi
    r12 = v5905;

    // 0x14236301c: mov rdi, rsi
    rdi = v5828;

    // 0x142363026: or r12, rax
    r12 = v5923;

    // 0x142363029: or r12, qword ptr [rbp - 0x58]
    r12 = v5943;

    // 0x14236302d: imul rcx, r12
    rcx = v5886;

    // 0x142363031: add rcx, r9
    rcx = v5957;

    // 0x14236305d: or r9, rdi
    r9 = v5930;

    // 0x142363060: or r9, rax
    r9 = v5896;

    // 0x142363063: mov rax, qword ptr [rbp - 0xa0]
    rax = v3107;

    // 0x14236306a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3711;

    // 0x142363071: sub rax, rdx
    rax = v6045;

    // 0x142363078: add rax, rdx
    rax = v6047;

    // 0x14236307f: mov rax, qword ptr [rbp - 0xe8]
    rax = v3109;

    // 0x142363086: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3837;

    // 0x14236308d: sub rax, rdx
    rax = v6080;

    // 0x142363094: add rax, rdx
    rax = v6082;

    // 0x14236309b: mov rax, qword ptr [rbp - 0xf8]
    rax = v3122;

    // 0x1423630a2: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3647;

    // 0x1423630a9: sub rax, rdx
    rax = v6115;

    // 0x1423630b0: add rax, rdx
    rax = v6117;

    // 0x1423630bd: mov r15, qword ptr [rbp - 0x100]
    r15 = v3148;

    // 0x1423630c4: sub r15, rbx
    r15 = v6143;

    // 0x1423630cc: mov r10, qword ptr [rbp - 0x108]
    r10 = v3135;

    // 0x1423630d3: sbb r10, rdi
    r10 = v6155;

    // 0x1423630dd: mov eax, dword ptr [rbp - 0xc]
    rax = t51;

    // 0x1423630e0: and al, byte ptr [rbp - 5]
    rax = t52;

    // 0x1423630e3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3062;

    // 0x1423630e7: and al, dl
    rax = t53;

    // 0x1423630ec: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5080;

    // 0x142363105: mov r11, qword ptr [rbp - 0x78]
    r11 = v5585;

    // 0x14236310c: or r11, rcx
    r11 = v6199;

    // 0x14236312d: or rsi, rax
    rsi = v6281;

    // 0x142363130: or rsi, r11
    rsi = v6240;

    // 0x142363133: mov rax, rsi
    rax = v6297;

    // 0x142363139: mov r14, rax
    r14 = v6306;

    // 0x14236313c: mov rax, r10
    rax = v6157;

    // 0x142363143: add rdx, rax
    rdx = v6315;

    // 0x142363146: add r14, rbx
    r14 = v6141;

    // 0x14236315d: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3174;

    // 0x142363164: sub rdx, rdi
    rdx = v6358;

    // 0x14236316c: mov rax, qword ptr [rbp - 0x130]
    rax = v3161;

    // 0x142363173: sbb rax, r8
    rax = v6370;

    // 0x14236317a: mov rcx, rax
    rcx = v6380;

    // 0x14236317d: mov rax, rsi
    rax = v6297;

    // 0x142363183: add rdx, rcx
    rdx = v6384;

    // 0x142363186: add rax, rdi
    rax = v6356;

    // 0x1423631a1: mov rax, qword ptr [rbp - 0x68]
    rax = v3187;

    // 0x1423631a5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3960;

    // 0x1423631a9: sub rax, rcx
    rax = v6450;

    // 0x1423631b0: add rax, rcx
    rax = v6452;

    // 0x1423631ba: mov rax, qword ptr [rbp - 0x48]
    rax = v3200;

    // 0x1423631be: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3775;

    // 0x1423631c5: sub rax, rdx
    rax = v6485;

    // 0x1423631cc: add rax, rdx
    rax = v6487;

    // 0x1423631d6: mov rax, qword ptr [rbp - 0x138]
    rax = v3213;

    // 0x1423631dd: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3519;

    // 0x1423631e4: sub rax, rdx
    rax = v6520;

    // 0x1423631eb: add rax, rdx
    rax = v6522;

    // 0x1423631f5: mov rax, qword ptr [rbp - 0x140]
    rax = v3226;

    // 0x1423631fc: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3455;

    // 0x142363203: sub rax, rdx
    rax = v6555;

    // 0x14236320a: add rax, rdx
    rax = v6557;

    // 0x142363214: mov rax, qword ptr [rbp - 0x148]
    rax = v3239;

    // 0x14236321b: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3583;

    // 0x142363222: sub rax, rdx
    rax = v6590;

    // 0x142363229: add rax, rdx
    rax = v6592;

    // 0x142363244: mov r9, qword ptr [rbp - 0x58]
    r9 = v4321;

    // 0x14236324c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3045;

    // 0x142363253: sub rcx, rax
    rcx = v6643;

    // 0x142363256: mov rdx, rcx
    rdx = v6651;

    // 0x142363266: mov r10, qword ptr [rbp - 0x30]
    r10 = v5905;

    // 0x14236326a: imul rcx, r10
    rcx = v6663;

    // 0x14236326e: add rcx, rax
    rcx = v6673;

    // 0x14236328e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5468;

    // 0x142363296: add rdx, rax
    rdx = v6715;

    // 0x1423632d8: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2831;

    // 0x1423632df: mov rdx, rsi
    rdx = v6641;

    // 0x1423632f2: add rcx, rax
    rcx = v6796;

    // 0x1423632fc: mov rsi, r9
    rsi = v6635;

    // 0x1423632ff: mov rax, r9
    rax = v6635;

    // 0x14236331a: add rcx, rsi
    rcx = v6833;

    // 0x14236331d: imul rcx, r10
    rcx = v6835;

    // 0x142363331: mov r9, rsi
    r9 = v6847;

    // 0x142363347: sub r9, rdx
    r9 = v6865;

    // 0x142363351: sub r9, rsi
    r9 = v6877;

    // 0x142363369: add rax, r8
    rax = v6782;

    // 0x14236336f: add rax, rdx
    rax = v6927;

    // 0x142363372: add rax, rsi
    rax = v6935;

    // 0x142363375: add rax, rdi
    rax = v6943;

    // 0x142363389: mov r12, r13
    r12 = v5869;

    // 0x142363393: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6749;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v6804;

    // 0x14038d65a: mov rsp, r12
    rsp = v6977;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t54;
    zmm0 = t55;
    zmm0 = t56;
    zmm0 = t57;
    zmm0 = t58;

    // 0x14038d691: mov r12, rsp
    r12 = v7794;

    // 0x140c58266: mov rbp, rsp
    rbp = v7886;

    // 0x140c58278: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v7847;

    // 0x140c582dc: imul rcx, rsi
    rcx = v8012;

    // 0x140c582e0: mov rdi, rsi
    rdi = v7968;

    // 0x140c582ff: mov r15, rcx
    r15 = v8070;

    // 0x140c5833f: mov rdx, rcx
    rdx = v8119;

    // 0x140c58342: mov r8, rcx
    r8 = v8119;

    // 0x140c58345: xor rdx, rax
    rdx = v8123;

    // 0x140c5834c: mov rcx, rdx
    rcx = v8136;

    // 0x140c58353: mov rsi, rdx
    rsi = v8136;

    // 0x140c58360: mov r11, rsi
    r11 = v8165;

    // 0x140c5836d: mov rsi, r8
    rsi = v8127;

    // 0x140c58370: mov r10, r8
    r10 = v8127;

    // 0x140c58373: xor rsi, rdx
    rsi = v8174;

    // 0x140c5837a: mov rcx, rsi
    rcx = v8187;

    // 0x140c58381: mov r8, rsi
    r8 = v8187;

    // 0x140c58399: mov rbx, r11
    rbx = v8216;

    // 0x140c583bc: mov r8, r10
    r8 = v8178;

    // 0x140c583bf: mov r11, r10
    r11 = v8178;

    // 0x140c583c6: xor r8, rax
    r8 = v8269;

    // 0x140c583cd: mov rcx, r8
    rcx = v8293;

    // 0x140c583d4: mov r10, r8
    r10 = v8293;

    // 0x140c58414: mov r8, r11
    r8 = v8273;

    // 0x140c58417: xor r8, rdx
    r8 = v8396;

    // 0x140c5841e: mov rcx, r8
    rcx = v8407;

    // 0x140c58425: mov r10, r8
    r10 = v8407;

    // 0x140c58458: mov r10, rdx
    r10 = v8491;

    // 0x140c5845b: mov r9, r12
    r9 = v7803;

    // 0x140c5845e: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x140c5846d: mov r8, r11
    r8 = v8497;

    // 0x140c58470: xor r8, rdx
    r8 = t59;

    // 0x140c58473: imul r8, rdx
    r8 = t60;

    // 0x140c58477: mov rcx, r8
    rcx = v8510;

    // 0x140c5847a: shr rcx, 0x3c
    rcx = t61;

    // 0x140c5847e: mov rsi, r8
    rsi = v8510;

    // 0x140c58481: shr rsi, 0x20
    rsi = t62;

    // 0x140c58485: shr rsi, cl
    rsi = t63;

    // 0x140c58492: xor rsi, r8
    rsi = t64;

    // 0x140c58495: imul rsi, rdx
    rsi = t65;

    // 0x140c584a3: mov rdx, r11
    rdx = v8497;

    // 0x140c584a6: xor rdx, rax
    rdx = t66;

    // 0x140c584a9: imul rdx, rax
    rdx = t67;

    // 0x140c584ad: mov rcx, rdx
    rcx = v8579;

    // 0x140c584b0: shr rcx, 0x3c
    rcx = t68;

    // 0x140c584b4: mov r8, rdx
    r8 = v8579;

    // 0x140c584b7: shr r8, 0x20
    r8 = t69;

    // 0x140c584bb: shr r8, cl
    r8 = t70;

    // 0x140c584be: xor r8, rdx
    r8 = t71;

    // 0x140c584c1: imul r8, rax
    r8 = t72;

    // 0x140c584d8: xor r8, rsi
    r8 = t73;

    // 0x140c584e5: xor rax, r8
    rax = t74;

    // 0x140c584ef: sete r13b
    r13 = t75;

    // 0x140c584fd: mov rdx, r11
    rdx = v8497;

    // 0x140c58504: xor rdx, rax
    rdx = t76;

    // 0x140c58507: imul rdx, rax
    rdx = t77;

    // 0x140c5850b: mov rcx, rdx
    rcx = v8701;

    // 0x140c5850e: shr rcx, 0x3c
    rcx = t78;

    // 0x140c58512: mov r8, rdx
    r8 = v8701;

    // 0x140c58515: shr r8, 0x20
    r8 = t79;

    // 0x140c58519: shr r8, cl
    r8 = t80;

    // 0x140c5851c: xor r8, rdx
    r8 = t81;

    // 0x140c5851f: imul r8, rax
    r8 = t82;

    // 0x140c58523: xor r8, rsi
    r8 = t83;

    // 0x140c58534: xor rax, r8
    rax = t84;

    // 0x140c5853e: sete bl
    rbx = t85;

    // 0x140c5854e: mov rdx, r11
    rdx = v8497;

    // 0x140c58551: xor rdx, rax
    rdx = t86;

    // 0x140c58554: imul rdx, rax
    rdx = t87;

    // 0x140c58558: mov rcx, rdx
    rcx = v8796;

    // 0x140c5855b: shr rcx, 0x3c
    rcx = t88;

    // 0x140c5855f: mov r8, rdx
    r8 = v8796;

    // 0x140c58562: shr r8, 0x20
    r8 = t89;

    // 0x140c58566: shr r8, cl
    r8 = t90;

    // 0x140c58569: xor r8, rdx
    r8 = t91;

    // 0x140c5856c: imul r8, rax
    r8 = t92;

    // 0x140c58570: xor r8, rsi
    r8 = t93;

    // 0x140c5857d: xor rax, r8
    rax = t94;

    // 0x140c58587: sete r12b
    r12 = t95;

    // 0x140c585a4: mov r8, rax
    r8 = v8869;

    // 0x140c585a7: mov r11, rax
    r11 = v8869;

    // 0x140c585aa: xor r8, rdx
    r8 = v8882;

    // 0x140c585b1: mov rcx, r8
    rcx = v8895;

    // 0x140c585b8: mov rax, r8
    rax = v8895;

    // 0x140c585cf: mov r10, r11
    r10 = v8886;

    // 0x140c585d2: xor r10, r8
    r10 = v8931;

    // 0x140c585d9: mov rcx, r10
    rcx = v8942;

    // 0x140c585e0: mov rsi, r10
    rsi = v8942;

    // 0x140c58602: mov r8, r11
    r8 = v8886;

    // 0x140c58609: xor r8, rdx
    r8 = v8993;

    // 0x140c58610: mov rcx, r8
    rcx = v9015;

    // 0x140c58617: mov r10, r8
    r10 = v9015;

    // 0x140c58659: mov r8, r11
    r8 = v8886;

    // 0x140c5865c: xor r8, rax
    r8 = v9098;

    // 0x140c58663: mov rcx, r8
    rcx = v9109;

    // 0x140c5866a: mov r10, r8
    r10 = v9109;

    // 0x140c5868b: mov eax, ebx
    rax = t96;

    // 0x140c5868d: and al, r13b
    rax = t97;

    // 0x140c58690: and al, r12b
    rax = t98;

    // 0x140c58693: movzx eax, al
    rax = t99;

    // 0x140c58696: and eax, edi
    rax = t100;

    // 0x140c58698: mov rdi, rax
    rdi = v9187;

    // 0x140c586c9: mov r10, rcx
    r10 = v9254;

    // 0x140c586cc: mov r11, rcx
    r11 = v9254;

    // 0x140c586cf: xor r10, r8
    r10 = v9256;

    // 0x140c586d6: mov rcx, r10
    rcx = v9269;

    // 0x140c586dd: mov rdx, r10
    rdx = v9269;

    // 0x140c586f8: mov r10, r11
    r10 = v9260;

    // 0x140c586fb: xor r10, r8
    r10 = v9309;

    // 0x140c58702: mov rcx, r10
    rcx = v9320;

    // 0x140c58709: mov r9, r10
    r9 = v9320;

    // 0x140c58720: mov r12, qword ptr [rbp - 8]
    r12 = v8091;

    // 0x140c58745: mov r10, r11
    r10 = v9260;

    // 0x140c58748: mov r15, r11
    r15 = v9260;

    // 0x140c58752: xor r10, r8
    r10 = v9397;

    // 0x140c58759: mov rcx, r10
    rcx = v9421;

    // 0x140c58760: mov r11, r10
    r11 = v9421;

    // 0x140c58799: mov r11, r15
    r11 = v9401;

    // 0x140c5879c: xor r11, r8
    r11 = v9498;

    // 0x140c587a3: mov rcx, r11
    rcx = v9509;

    // 0x140c587aa: mov r15, r11
    r15 = v9509;

    // 0x140c587e6: mov r8, rax
    r8 = v9360;

    // 0x140c587e9: mov r9, rax
    r9 = v9360;

    // 0x140c587f3: or r8, rdi
    r8 = v9194;

    // 0x140c58812: mov rsi, rax
    rsi = v9644;

    // 0x140c5881c: mov rax, rsi
    rax = v9672;

    // 0x140c5881f: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8632;

    // 0x140c58826: or rax, rdi
    rax = v9690;

    // 0x140c58829: mov r15, rax
    r15 = v9694;

    // 0x140c58833: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8256;

    // 0x140c58837: mov r11, rsi
    r11 = v9714;

    // 0x140c5883a: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8367;

    // 0x140c58848: mov rax, r8
    rax = v9626;

    // 0x140c5884b: or rax, r11
    rax = t101;

    // 0x140c5884e: mov r11, qword ptr [rbp - 0x100]
    r11 = v8478;

    // 0x140c58855: mov r8, r11
    r8 = v9747;

    // 0x140c5885b: or r8, rdx
    r8 = v9751;

    // 0x140c5885e: or r8, rax
    r8 = t102;

    // 0x140c5886b: imul rax, r8
    rax = t103;

    // 0x140c58879: add r8, rax
    r8 = t104;

    // 0x140c58888: mov rax, rsi
    rax = v9714;

    // 0x140c58892: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7910;

    // 0x140c5889b: mov r15, r12
    r15 = v9369;

    // 0x140c588a0: mov r11, rsi
    r11 = v9829;

    // 0x140c588a3: mov r14, qword ptr [rbp - 0x18]
    r14 = v8072;

    // 0x140c588ad: or rax, rdx
    rax = v9855;

    // 0x140c588b0: and r13b, byte ptr [rbp - 0x60]
    r13 = t105;

    // 0x140c588b4: and r13b, byte ptr [rbp - 0x78]
    r13 = t106;

    // 0x140c588b8: movzx edx, r13b
    rdx = t107;

    // 0x140c588bc: mov r12, qword ptr [rbp - 0xa0]
    r12 = v8024;

    // 0x140c588c3: and edx, r12d
    rdx = t108;

    // 0x140c588c6: or rax, r9
    rax = v9862;

    // 0x140c588c9: or rax, rdx
    rax = t109;

    // 0x140c588cf: or rax, rcx
    rax = t110;

    // 0x140c588d2: or rax, r10
    rax = v9913;

    // 0x140c588df: imul rcx, rax
    rcx = t111;

    // 0x140c588ed: mul rdx
    rax = t112;
    rdx = t113;

    // 0x140c588f0: add rdx, rcx
    rdx = t114;

    // 0x140c588f3: mov rsi, qword ptr [rbp - 0x118]
    rsi = v8495;

    // 0x140c58905: mov r10, qword ptr [rbp - 0x98]
    r10 = v8539;

    // 0x140c58925: sub rdi, rcx
    rdi = v9982;

    // 0x140c5892f: mov rcx, qword ptr [rsi + 8]
    rcx = v5961;

    // 0x140c58933: add rcx, rdi
    rcx = v10005;

    // 0x140c5893a: imul r8, qword ptr [rsi + 0xe8]
    r8 = t115;

    // 0x140c58953: add rax, rcx
    rax = t116;

    // 0x140c58967: adc rcx, rdx
    rcx = t117;

    // 0x140c58983: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x140c5899b: imul rcx, rax
    rcx = t118;

    // 0x140c589a6: mov rax, rcx
    rax = v10115;

    // 0x140c589a9: shr rax, 0x28
    rax = t119;

    // 0x140c589ad: add rcx, 0x20
    rcx = t120;

    // 0x140c589bb: and rcx, rdx
    rcx = t121;

    // 0x140c589c2: adc eax, 0
    rax = t122;

    // 0x140c589c5: mov rdx, qword ptr [rsi]
    rdx = v7826;

    // 0x140c589fa: mov rdx, qword ptr [rsi + 0x100]
    rdx = v2055;

    // 0x140c58a3c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8034;

    // 0x140c58a48: shl rax, 0x28
    rax = t123;

    // 0x140c58a4c: or rax, rcx
    rax = t124;

    // 0x140c58a68: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7938;

    // 0x140c58a6c: or rcx, r14
    rcx = v9846;

    // 0x140c58a6f: mov r9, r14
    r9 = v9846;

    // 0x140c58a79: mov rdx, rsi
    rdx = v10351;

    // 0x140c58a7c: sub rdx, rax
    rdx = t125;

    // 0x140c58a7f: imul rdx, rcx
    rdx = v10355;

    // 0x140c58a97: mov rdx, rsi
    rdx = v10351;

    // 0x140c58aa0: mov rsi, rdx
    rsi = v10399;

    // 0x140c58ab0: imul rdx, rcx
    rdx = v10411;

    // 0x140c58b54: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7908;

    // 0x140c58b5b: mov rax, rdx
    rax = v10684;

    // 0x140c58b8f: imul r14, r12
    r14 = v10728;

    // 0x140c58bb3: imul rcx, r9
    rcx = v10767;

    // 0x140c58bb7: mov rax, qword ptr [rbp - 0x10]
    rax = v7983;

    // 0x140c58bc1: mov rdi, rax
    rdi = v10789;

    // 0x140c58bd1: imul rax, r15
    rax = v10801;

    // 0x140c58c0c: imul rcx, r12
    rcx = v10876;

    // 0x140c58c1c: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v8104;

    // 0x140c58c23: mov rdi, rcx
    rdi = v10901;

    // 0x140c58c29: mov rsi, rcx
    rsi = v10901;

    // 0x140c58c2c: mov rbx, rcx
    rbx = v10901;

    // 0x140c58c3d: mov rdx, rcx
    rdx = v10930;

    // 0x140c58c4b: mov rax, r9
    rax = v10943;

    // 0x140c58c5d: add rax, r8
    rax = v10956;

    // 0x140c58c60: mov r10, rax
    r10 = v10971;

    // 0x140c58c63: add rax, rdx
    rax = v10936;

    // 0x140c58c73: mov rdx, rax
    rdx = v10981;

    // 0x140c58cc4: mov r8, rdx
    r8 = v11000;

    // 0x140c58ccb: mov rax, rbx
    rax = v10914;

    // 0x140c58d98: mov rdx, qword ptr [rbp - 0x120]
    rdx = v10641;

    // 0x140c58db9: mov r11, qword ptr [rbp - 0xa8]
    r11 = v10431;

    // 0x140c58dfa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10839;

    // 0x140c58e09: mov rax, rdx
    rax = v11568;

    // 0x140c58e0f: mov rdx, rcx
    rdx = v11596;

    // 0x140c58e1f: imul rcx, qword ptr [rbp - 0x18]
    rcx = v11618;

    // 0x140c58e3e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8178;

    // 0x140c58e42: xor rdi, rsi
    rdi = v11648;

    // 0x140c58e49: mov rcx, rdi
    rcx = v11659;

    // 0x140c58e50: mov r8, rdi
    r8 = v11659;

    // 0x140c58e79: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8497;

    // 0x140c58e7d: xor rsi, rax
    rsi = t126;

    // 0x140c58e80: imul rsi, rax
    rsi = t127;

    // 0x140c58e84: mov rcx, rsi
    rcx = v11723;

    // 0x140c58e87: shr rcx, 0x3c
    rcx = t128;

    // 0x140c58e8b: mov rdi, rsi
    rdi = v11723;

    // 0x140c58e8e: shr rdi, 0x20
    rdi = t129;

    // 0x140c58e92: shr rdi, cl
    rdi = t130;

    // 0x140c58e9d: xor rdi, rsi
    rdi = t131;

    // 0x140c58ea0: imul rdi, rax
    rdi = t132;

    // 0x140c58ea4: xor rdi, qword ptr [rbp - 0x40]
    rdi = t133;

    // 0x140c58ec7: sub rcx, rax
    rcx = v11802;

    // 0x140c58eca: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8632;

    // 0x140c58ed1: imul rcx, rdx
    rcx = v11804;

    // 0x140c58ed5: add rcx, rax
    rcx = v11814;

    // 0x140c58ed8: sub rdi, rcx
    rdi = t134;

    // 0x140c58ee5: add rax, rdi
    rax = t135;

    // 0x140c58ee8: imul rax, qword ptr [rbp - 0xd0]
    rax = t136;

    // 0x140c58ef0: add rax, rcx
    rax = t137;

    // 0x140c58efd: mov r8, qword ptr [rbp - 0x50]
    r8 = v8886;

    // 0x140c58f01: xor r8, rsi
    r8 = v11856;

    // 0x140c58f08: mov rcx, r8
    rcx = v11867;

    // 0x140c58f0f: mov rdi, r8
    rdi = v11867;

    // 0x140c58f16: shr rdi, cl
    rdi = v11882;

    // 0x140c58f31: sub rsi, rax
    rsi = t138;

    // 0x140c58f34: imul rsi, qword ptr [rbp - 0x90]
    rsi = v11916;

    // 0x140c58f3c: sub rdi, rax
    rdi = t139;

    // 0x140c58f3f: sub rdi, rsi
    rdi = t140;

    // 0x140c58f4c: mov r10, qword ptr [rbp - 0x110]
    r10 = v9260;

    // 0x140c58f53: xor r10, r9
    r10 = v11944;

    // 0x140c58f5a: mov rcx, r10
    rcx = v11955;

    // 0x140c58f61: mov r8, r10
    r8 = v11955;

    // 0x140c58f75: add rcx, rdi
    rcx = t141;

    // 0x140c58f86: mov r12, qword ptr [rbp - 0xc8]
    r12 = v9360;

    // 0x140c58f91: lea rdi, [rsi + rcx]
    rdi = v11924;

    // 0x140c58f95: add rdi, rax
    rdi = t142;

    // 0x140c58f98: sub r8, rax
    r8 = t143;

    // 0x140c58f9b: sub r8, rsi
    r8 = t144;

    // 0x140c58f9e: sub r8, rcx
    r8 = v12036;

    // 0x140c58fab: sub rax, rdi
    rax = t145;

    // 0x140c58fae: mov r11, qword ptr [rbp - 0x140]
    r11 = v9657;

    // 0x140c58fb5: imul rax, r11
    rax = v12054;

    // 0x140c58fb9: sub r8, rax
    r8 = t146;

    // 0x140c58fc6: add rcx, r8
    rcx = t147;

    // 0x140c58fc9: add rdi, qword ptr [rbp - 0x78]
    rdi = t148;

    // 0x140c58fcd: add rdi, rax
    rdi = t149;

    // 0x140c58fda: add rax, rdi
    rax = t150;

    // 0x140c58fdd: mov r15, qword ptr [rbp - 0x130]
    r15 = v9593;

    // 0x140c58fe8: add rax, rcx
    rax = v12104;

    // 0x140c58ff9: mov r13, qword ptr [rbp - 0xe8]
    r13 = v10214;

    // 0x140c59000: mov rax, r13
    rax = v12139;

    // 0x140c59006: add rax, rax
    rax = v12143;

    // 0x140c59009: add rsi, r13
    rsi = v12137;

    // 0x140c5900c: mov r8, rsi
    r8 = v12158;

    // 0x140c5900f: sub rsi, rax
    rsi = v12158;

    // 0x140c59012: mov r9, r13
    r9 = v12139;

    // 0x140c59028: mov r14, qword ptr [rbp - 0x80]
    r14 = v7910;

    // 0x140c59043: add rcx, qword ptr [rbp - 0x60]
    rcx = v9950;

    // 0x140c59047: mov r10, r13
    r10 = v12139;

    // 0x140c5904a: mov rdi, r13
    rdi = v12139;

    // 0x140c5907c: mov r8, qword ptr [rbp - 0x128]
    r8 = v9986;

    // 0x140c59083: add rdi, r8
    rdi = v12314;

    // 0x140c59097: add rsi, r8
    rsi = v12341;

    // 0x140c5909a: imul rdi, rdx
    rdi = v12324;

    // 0x140c5909e: add rcx, rdi
    rcx = v12357;

    // 0x140c590a1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10007;

    // 0x140c590a5: sub rdx, rdi
    rdx = t151;

    // 0x140c590ab: mov rdi, rdx
    rdi = v12371;

    // 0x140c590ae: mov r10, qword ptr [rbp - 0xd0]
    r10 = v9187;

    // 0x140c590b5: imul rdi, r10
    rdi = t152;

    // 0x140c590b9: sub rsi, rdi
    rsi = t153;

    // 0x140c590c6: add r8, rsi
    r8 = t154;

    // 0x140c590c9: add rcx, rdi
    rcx = t155;

    // 0x140c590cc: mov rsi, rdx
    rsi = v12371;

    // 0x140c590cf: sub rsi, rdi
    rsi = t156;

    // 0x140c590d2: mov rbx, qword ptr [rbp - 0x90]
    rbx = v9644;

    // 0x140c590d9: imul r8, rbx
    r8 = v12405;

    // 0x140c590dd: add rcx, r8
    rcx = t157;

    // 0x140c590e0: sub rsi, r8
    rsi = t158;

    // 0x140c590e3: mov rdx, r15
    rdx = v12112;

    // 0x140c590e6: or rdx, r11
    rdx = v12062;

    // 0x140c590ed: or rdx, r12
    rdx = v12455;

    // 0x140c590f4: imul rsi, rdx
    rsi = v12445;

    // 0x140c590f8: add rsi, rcx
    rsi = t159;

    // 0x140c5910c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8497;

    // 0x140c59110: sub rcx, rsi
    rcx = t160;

    // 0x140c5911d: add rdi, rcx
    rdi = t161;

    // 0x140c59128: mov r8, r15
    r8 = v12112;

    // 0x140c5912b: mov r13, r15
    r13 = v12112;

    // 0x140c5912e: or r8, r12
    r8 = v12012;

    // 0x140c59131: mov r15, r12
    r15 = v12012;

    // 0x140c59134: mov rdx, qword ptr [rbp - 0x138]
    rdx = v10327;

    // 0x140c5913b: or rdx, rcx
    rdx = v12547;

    // 0x140c5913e: or rdx, r11
    rdx = v12062;

    // 0x140c59141: or rdx, r8
    rdx = v12576;

    // 0x140c59151: imul rdi, rdx
    rdi = v12535;

    // 0x140c59155: add r8, rdi
    r8 = t162;

    // 0x140c59169: mov r8, qword ptr [rbp - 0x50]
    r8 = v8886;

    // 0x140c5917d: imul rdi, rdx
    rdi = v12644;

    // 0x140c591a2: mov rdx, qword ptr [rbp - 0x150]
    rdx = v10186;

    // 0x140c591b9: mov r8, qword ptr [rbp - 0x20]
    r8 = v7938;

    // 0x140c591bd: or rcx, r8
    rcx = v12714;

    // 0x140c591c0: or rcx, r11
    rcx = v12062;

    // 0x140c591c6: or rcx, r13
    rcx = v12730;

    // 0x140c591c9: mov r12, qword ptr [rbp - 0x158]
    r12 = v9626;

    // 0x140c591d0: or rcx, r12
    rcx = t163;

    // 0x140c591d3: imul rcx, rdi
    rcx = t164;

    // 0x140c591e4: add rdx, rcx
    rdx = t165;

    // 0x140c591f8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10199;

    // 0x140c59203: mov rsi, r10
    rsi = v12389;

    // 0x140c59206: mov r11, r10
    r11 = v12389;

    // 0x140c59209: mov r10, qword ptr [rbp - 0x88]
    r10 = v8632;

    // 0x140c59210: or rsi, r10
    rsi = t166;

    // 0x140c59225: add rdi, rcx
    rdi = v12790;

    // 0x140c59244: add rdx, rcx
    rdx = v12827;

    // 0x140c59247: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9672;

    // 0x140c5924b: or rcx, r13
    rcx = v12845;

    // 0x140c59252: or rcx, r15
    rcx = v12847;

    // 0x140c59259: add rdx, rdi
    rdx = v12817;

    // 0x140c59263: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v8761;

    // 0x140c5926a: or r9, qword ptr [rbp - 0xc0]
    r9 = t167;

    // 0x140c5927e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v7908;

    // 0x140c59290: mov rsi, r8
    rsi = v12714;

    // 0x140c59296: or r9, qword ptr [rbp - 0x1a8]
    r9 = t168;

    // 0x140c5929d: setne bl
    rbx = t169;

    // 0x140c592a0: or bl, sil
    rbx = t169;

    // 0x140c592a3: and bl, al
    rbx = t170;

    // 0x140c592a5: movzx eax, bl
    rax = t171;

    // 0x140c592a8: or rax, rcx
    rax = t172;

    // 0x140c592b9: imul rcx, rax
    rcx = t173;

    // 0x140c592c1: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8539;

    // 0x140c592c8: mov rcx, rdi
    rcx = v12994;

    // 0x140c592cb: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8104;

    // 0x140c592e4: add rax, qword ptr [rbp - 0x70]
    rax = v8178;

    // 0x140c59300: mov rcx, rdx
    rcx = v12998;

    // 0x140c5930e: add rcx, rsi
    rcx = v13020;

    // 0x140c59311: add r14, rsi
    r14 = v13020;

    // 0x140c59314: mov rdx, qword ptr [rbp - 8]
    rdx = v11465;

    // 0x140c59318: add rdx, rcx
    rdx = v13059;

    // 0x140c5931b: add rcx, qword ptr [rbp - 0xa8]
    rcx = v11568;

    // 0x140c59322: imul rdx, r10
    rdx = v13061;

    // 0x140c59326: add rax, rdx
    rax = v13077;

    // 0x140c5932f: mov rdx, r14
    rdx = v13089;

    // 0x140c59332: mov rsi, r11
    rsi = v12796;

    // 0x140c59335: imul rdx, r11
    rdx = t174;

    // 0x140c59339: add rax, rdx
    rax = t175;

    // 0x140c5933c: sub rcx, rdx
    rcx = t176;

    // 0x140c5933f: sub r14, rdx
    r14 = t177;

    // 0x140c59342: mov r11, qword ptr [rbp - 0x90]
    r11 = v9644;

    // 0x140c59349: imul rcx, r11
    rcx = v13121;

    // 0x140c5934d: add rax, rcx
    rax = t178;

    // 0x140c59350: sub r14, rcx
    r14 = t179;

    // 0x140c59353: imul r14, qword ptr [rbp - 0x40]
    r14 = v13151;

    // 0x140c59358: add r14, rax
    r14 = t180;

    // 0x140c5935b: mov rax, qword ptr [rbp - 0xd8]
    rax = v9694;

    // 0x140c59362: or rax, r13
    rax = v13171;

    // 0x140c59365: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10214;

    // 0x140c5936c: sub rcx, qword ptr [rbp - 0x68]
    rcx = v13180;

    // 0x140c59370: or rax, r12
    rax = t181;

    // 0x140c5937e: mov r8, qword ptr [rbp - 0x100]
    r8 = v8478;

    // 0x140c59385: or r8, r10
    r8 = v13212;

    // 0x140c59388: mov r9, r10
    r9 = v12798;

    // 0x140c593a0: mov rbx, qword ptr [rbp - 0x160]
    rbx = v10227;

    // 0x140c593a7: imul rdx, rbx
    rdx = t182;

    // 0x140c593ab: or r8, rsi
    r8 = t183;

    // 0x140c593ae: imul r8, rbx
    r8 = t184;

    // 0x140c593bc: mov rax, r8
    rax = v13247;

    // 0x140c593bf: imul rax, rsi
    rax = t185;

    // 0x140c593c3: add rax, rdx
    rax = t186;

    // 0x140c593c6: imul r8, rcx
    r8 = t187;

    // 0x140c593d4: mov r13, qword ptr [rbp - 0x80]
    r13 = v7910;

    // 0x140c593ec: imul rcx, rbx
    rcx = t188;

    // 0x140c593f0: imul rbx, rsi
    rbx = t189;

    // 0x140c593f4: add rcx, r8
    rcx = t190;

    // 0x140c593f7: add r15, rcx
    r15 = t191;

    // 0x140c593fa: imul r15, r11
    r15 = v13310;

    // 0x140c593fe: sub r8, r15
    r8 = t192;

    // 0x140c59401: add r8, rbx
    r8 = t193;

    // 0x140c59404: add rcx, qword ptr [rbp - 0x110]
    rcx = v13302;

    // 0x140c5940b: sub rcx, r15
    rcx = t194;

    // 0x140c5940e: add r15, rax
    r15 = t195;

    // 0x140c59419: sub rcx, r8
    rcx = v13346;

    // 0x140c5941c: add r15, r8
    r15 = v13354;

    // 0x140c5941f: imul rcx, qword ptr [rbp - 0x48]
    rcx = v13366;

    // 0x140c59424: add r15, rcx
    r15 = t196;

    // 0x140c59431: mov rsi, qword ptr [rbp - 0x168]
    rsi = v10240;

    // 0x140c5943c: mov rdx, rdi
    rdx = v12994;

    // 0x140c5943f: mov r10, rdi
    r10 = v12994;

    // 0x140c59454: add rax, rcx
    rax = v13398;

    // 0x140c59461: mov rcx, rsi
    rcx = v13396;

    // 0x140c59464: mov rdi, rsi
    rdi = v13396;

    // 0x140c59478: add rsi, rcx
    rsi = v13436;

    // 0x140c59496: mov r8, qword ptr [rbp - 0x38]
    r8 = v12847;

    // 0x140c5949a: or r8, r12
    r8 = t197;

    // 0x140c594a4: add rdx, rcx
    rdx = v13459;

    // 0x140c594a7: add r11, rcx
    r11 = v13453;

    // 0x140c594aa: mov rsi, r9
    rsi = v13221;

    // 0x140c594ad: imul rdx, r9
    rdx = v13487;

    // 0x140c594b1: add rax, rdx
    rax = v13505;

    // 0x140c594b7: imul r11, r8
    r11 = t198;

    // 0x140c594bb: mov rdi, r8
    rdi = v13469;

    // 0x140c594be: add r11, rax
    r11 = t199;

    // 0x140c594cb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9965;

    // 0x140c594e4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9950;

    // 0x140c594e8: add rax, rdx
    rax = v13553;

    // 0x140c594f8: mov r9, r13
    r9 = v13273;

    // 0x140c594fb: sub rcx, rdx
    rcx = v13565;

    // 0x140c5950b: add rdx, r8
    rdx = v13584;

    // 0x140c5950e: imul rdx, rsi
    rdx = v13592;

    // 0x140c59512: add rax, rdx
    rax = v13600;

    // 0x140c59518: imul r8, rdi
    r8 = t200;

    // 0x140c5951c: add r8, rax
    r8 = t201;

    // 0x140c5951f: mov rcx, r10
    rcx = v13404;

    // 0x140c59522: mov rdx, qword ptr [rbp - 0x178]
    rdx = v10253;

    // 0x140c59549: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v12915;

    // 0x140c59561: add rax, rdx
    rax = v13634;

    // 0x140c59564: mov rcx, r13
    rcx = v13673;

    // 0x140c59567: sub rcx, rdx
    rcx = v13689;

    // 0x140c5957e: add rcx, rbx
    rcx = v13719;

    // 0x140c59581: imul rcx, rsi
    rcx = v13727;

    // 0x140c59585: add rax, rcx
    rax = v13735;

    // 0x140c5958b: imul rbx, rdi
    rbx = t202;

    // 0x140c5958f: add rbx, rax
    rbx = t203;

    // 0x140c59592: mov rcx, qword ptr [rbp - 0x190]
    rcx = v10064;

    // 0x140c59599: mov rdx, qword ptr [rbp - 0x180]
    rdx = v10266;

    // 0x140c595a4: mov rax, qword ptr [rbp - 0x188]
    rax = v10043;

    // 0x140c595b2: mov r9, rdx
    r9 = v13778;

    // 0x140c595b5: add r9, rcx
    r9 = v13771;

    // 0x140c595b8: add r9, qword ptr [rbp - 0x198]
    r9 = v10085;

    // 0x140c595c9: mov r10, qword ptr [rbp - 0x68]
    r10 = v10283;

    // 0x140c595cd: mov rax, r10
    rax = v13813;

    // 0x140c595d3: add rax, rax
    rax = v13817;

    // 0x140c595d6: add r12, r10
    r12 = v13811;

    // 0x140c595d9: mov rdx, r12
    rdx = v13832;

    // 0x140c595dc: sub r12, rax
    r12 = v13832;

    // 0x140c595e9: mov rsi, r10
    rsi = v13813;

    // 0x140c595f5: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v13197;

    // 0x140c595fc: add rdi, r10
    rdi = v13813;

    // 0x140c595ff: mov rax, r10
    rax = v13813;

    // 0x140c5961f: mov rdx, qword ptr [rbp - 0x118]
    rdx = v8495;

    // 0x140c59626: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12118;

    // 0x140c5962d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v12495;

    // 0x140c59635: mov rsi, qword ptr [rbp - 0x58]
    rsi = v12604;

    // 0x140c5963d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12666;

    // 0x140c59645: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v12767;

    // 0x140c59650: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v12876;

    // 0x140c5965e: mov rsi, qword ptr [rbp - 0x20]
    rsi = t204;

    // 0x140c59669: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v10026;

    // 0x140c596a8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v13777;

    // 0x140c596b3: mov r11, rdx
    r11 = v13940;

    // 0x140c596c7: mov rsi, rax
    rsi = v14169;

    // 0x140c596ca: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8539;

    // 0x140c596f1: add rdx, rax
    rdx = v14169;

    // 0x140c5970c: mov r10, qword ptr [rbp - 0x88]
    r10 = v8632;

    // 0x140c59713: imul r13, r10
    r13 = v14229;

    // 0x140c59717: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v10115;

    // 0x140c5971e: add rsi, rcx
    rsi = t205;

    // 0x140c59721: sub rsi, r13
    rsi = t206;

    // 0x140c59724: mov r9, qword ptr [rbp - 0xd0]
    r9 = v9187;

    // 0x140c5972b: imul rsi, r9
    rsi = t207;

    // 0x140c59735: sub rax, rsi
    rax = t208;

    // 0x140c59738: mov r8, rsi
    r8 = v14263;

    // 0x140c59745: add rsi, rax
    rsi = t209;

    // 0x140c59748: add rcx, qword ptr [rbp - 0x1c0]
    rcx = t210;

    // 0x140c59752: sub rcx, r13
    rcx = t211;

    // 0x140c59755: add rdx, r8
    rdx = t212;

    // 0x140c59758: sub rcx, r8
    rcx = t213;

    // 0x140c5975b: mov r8, qword ptr [rbp - 0x90]
    r8 = v9644;

    // 0x140c59762: imul rsi, r8
    rsi = v14295;

    // 0x140c59766: add rdx, rsi
    rdx = t214;

    // 0x140c59769: sub rcx, rsi
    rcx = t215;

    // 0x140c5976c: imul rcx, qword ptr [rbp - 0x40]
    rcx = v14357;

    // 0x140c59771: add rcx, rdx
    rcx = t216;

    // 0x140c597ba: add rcx, rdx
    rcx = v14429;

    // 0x140c597bd: imul rcx, r10
    rcx = v14431;

    // 0x140c597d1: imul rsi, r9
    rsi = t217;

    // 0x140c597d5: sub rdx, rsi
    rdx = t218;

    // 0x140c597e2: add rdi, rdx
    rdi = t219;

    // 0x140c597e5: imul rdi, r8
    rdi = v14475;

    // 0x140c597e9: sub rdx, rdi
    rdx = t220;

    // 0x140c597f6: add r8, rdx
    r8 = t221;

    // 0x140c59801: sub rdx, r8
    rdx = v14487;

    // 0x140c5980e: add r9, rdx
    r9 = t222;

    // 0x140c59811: imul r9, qword ptr [rbp - 0x48]
    r9 = v14519;

    // 0x140c59816: add rax, qword ptr [rbp - 0x28]
    rax = v10212;

    // 0x140c5981d: add rax, rsi
    rax = t223;

    // 0x140c59820: add rax, rdi
    rax = t224;

    // 0x140c59823: add rax, r8
    rax = v14555;

    // 0x140c59826: add rax, r9
    rax = t225;

    // 0x140c59833: add rcx, rax
    rcx = t226;

    // 0x140c59836: add rcx, qword ptr [rbp - 0x18]
    rcx = t227;

    // 0x140c5983a: mov r12, r11
    r12 = v14136;

    // 0x140c59844: pop rbp
    rbp = v6987;

    // 0x14044918b: mov rsp, r12
    rsp = v14597;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13955;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13968;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13981;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13994;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14007;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14033;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13163;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13877;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13386;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13531;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13624;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13759;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14369;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044919b: ret
    rsp = 0x7fff001ff350;

    // 0x140390ae5: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xa;
    *(uint64_t*)0x7fff001fee38 = 0x140390aea;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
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
    *(uint8_t*)0x7fff001fee77 = t235;
    *(uint8_t*)0x7fff001fee76 = t236;
    *(uint8_t*)0x7fff001fee75 = t237;
    *(uint8_t*)0x7fff001fee74 = t238;
    *(uint8_t*)0x7fff001fee73 = t239;
    *(uint8_t*)0x7fff001fee72 = t240;
    *(uint8_t*)0x7fff001fee71 = t241;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t242;
    *(uint8_t*)0x7fff001fee96 = t243;
    *(uint8_t*)0x7fff001fee95 = t244;
    *(uint8_t*)0x7fff001fee94 = t245;
    *(uint8_t*)0x7fff001fee93 = t246;
    *(uint8_t*)0x7fff001fee92 = t247;
    *(uint8_t*)0x7fff001fee91 = t248;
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
    *(uint8_t*)0x7fff001feecf = t249;
    *(uint8_t*)0x7fff001feece = t250;
    *(uint8_t*)0x7fff001feecd = t251;
    *(uint8_t*)0x7fff001feecc = t252;
    *(uint8_t*)0x7fff001feecb = t253;
    *(uint8_t*)0x7fff001feeca = t254;
    *(uint8_t*)0x7fff001feec9 = t255;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t256;
    *(uint8_t*)0x7fff001fee26 = t257;
    *(uint8_t*)0x7fff001fee25 = t258;
    *(uint8_t*)0x7fff001fee24 = t259;
    *(uint8_t*)0x7fff001fee23 = t260;
    *(uint8_t*)0x7fff001fee22 = t261;
    *(uint8_t*)0x7fff001fee21 = t262;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t263;
    *(uint8_t*)0x7fff001fef2e = t264;
    *(uint8_t*)0x7fff001fef2d = t265;
    *(uint8_t*)0x7fff001fef2c = t266;
    *(uint8_t*)0x7fff001fef2b = t267;
    *(uint8_t*)0x7fff001fef2a = t268;
    *(uint8_t*)0x7fff001fef29 = t269;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t270;
    *(uint8_t*)0x7fff001fef3e = t271;
    *(uint8_t*)0x7fff001fef3d = t272;
    *(uint8_t*)0x7fff001fef3c = t273;
    *(uint8_t*)0x7fff001fef3b = t274;
    *(uint8_t*)0x7fff001fef3a = t275;
    *(uint8_t*)0x7fff001fef39 = t276;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t277;
    *(uint8_t*)0x7fff001fef46 = t278;
    *(uint8_t*)0x7fff001fef45 = t279;
    *(uint8_t*)0x7fff001fef44 = t280;
    *(uint8_t*)0x7fff001fef43 = t281;
    *(uint8_t*)0x7fff001fef42 = t282;
    *(uint8_t*)0x7fff001fef41 = t283;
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
    *(uint8_t*)0x7fff001fef67 = t284;
    *(uint8_t*)0x7fff001fef66 = t285;
    *(uint8_t*)0x7fff001fef65 = t286;
    *(uint8_t*)0x7fff001fef64 = t287;
    *(uint8_t*)0x7fff001fef63 = t288;
    *(uint8_t*)0x7fff001fef62 = t289;
    *(uint8_t*)0x7fff001fef61 = t290;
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
    *(uint8_t*)0x7fff001fef97 = t291;
    *(uint8_t*)0x7fff001fef96 = t292;
    *(uint8_t*)0x7fff001fef95 = t293;
    *(uint8_t*)0x7fff001fef94 = t294;
    *(uint8_t*)0x7fff001fef93 = t295;
    *(uint8_t*)0x7fff001fef92 = t296;
    *(uint8_t*)0x7fff001fef91 = t297;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t298;
    *(uint8_t*)0x7fff001fef9e = t299;
    *(uint8_t*)0x7fff001fef9d = t300;
    *(uint8_t*)0x7fff001fef9c = t301;
    *(uint8_t*)0x7fff001fef9b = t302;
    *(uint8_t*)0x7fff001fef9a = t303;
    *(uint8_t*)0x7fff001fef99 = t304;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t305;
    *(uint8_t*)0x7fff001fefb6 = t306;
    *(uint8_t*)0x7fff001fefb5 = t307;
    *(uint8_t*)0x7fff001fefb4 = t308;
    *(uint8_t*)0x7fff001fefb3 = t309;
    *(uint8_t*)0x7fff001fefb2 = t310;
    *(uint8_t*)0x7fff001fefb1 = t311;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140390af4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142831fc8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142831fd9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142362546: push rbp
    *(uint8_t*)0x7fff001fee37 = t284;
    *(uint8_t*)0x7fff001fee36 = t285;
    *(uint8_t*)0x7fff001fee35 = t286;
    *(uint8_t*)0x7fff001fee34 = t287;
    *(uint8_t*)0x7fff001fee33 = t288;
    *(uint8_t*)0x7fff001fee32 = t289;
    *(uint8_t*)0x7fff001fee31 = t290;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14236256b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x22474ee0fff37fcd;

    // 0x142362572: mov byte ptr [rbp - 7], r9b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x142362583: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x22474ee0fff37fce;

    // 0x1423625cd: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xda3c390048ee5920;

    // 0x14236260d: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x8f87ecad03de4e64;

    // 0x142362617: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2963;

    // 0x14236263e: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v2831;

    // 0x142362666: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xb0;
    *(uint8_t*)0x7fff001fedc6 = 0x86;
    *(uint8_t*)0x7fff001fedc5 = 0xc1;
    *(uint8_t*)0x7fff001fedc4 = 0x90;
    *(uint8_t*)0x7fff001fedc3 = 0x16;
    *(uint8_t*)0x7fff001fedc2 = 0xc6;
    *(uint8_t*)0x7fff001fedc1 = 0xbe;
    *(uint64_t*)0x7fff001fedc0 = v3045;

    // 0x14236268b: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t312;
    *(uint8_t*)0x7fff001fed5e = t313;
    *(uint8_t*)0x7fff001fed5d = t314;
    *(uint8_t*)0x7fff001fed5c = t315;
    *(uint8_t*)0x7fff001fed5b = t316;
    *(uint8_t*)0x7fff001fed5a = t317;
    *(uint8_t*)0x7fff001fed59 = t318;
    *(uint64_t*)0x7fff001fed58 = v3094;

    // 0x14236269c: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t319;
    *(uint8_t*)0x7fff001fed4e = t320;
    *(uint8_t*)0x7fff001fed4d = t321;
    *(uint8_t*)0x7fff001fed4c = t322;
    *(uint8_t*)0x7fff001fed4b = t323;
    *(uint8_t*)0x7fff001fed4a = t324;
    *(uint8_t*)0x7fff001fed49 = t325;
    *(uint64_t*)0x7fff001fed48 = v3109;

    // 0x1423626ab: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t326;
    *(uint8_t*)0x7fff001fed3e = t327;
    *(uint8_t*)0x7fff001fed3d = t328;
    *(uint8_t*)0x7fff001fed3c = t329;
    *(uint8_t*)0x7fff001fed3b = t330;
    *(uint8_t*)0x7fff001fed3a = t331;
    *(uint8_t*)0x7fff001fed39 = t332;
    *(uint64_t*)0x7fff001fed38 = v3122;

    // 0x1423626ba: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3135;

    // 0x1423626c9: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3148;

    // 0x1423626d8: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3161;

    // 0x1423626e7: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3174;

    // 0x1423626f6: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3187;

    // 0x142362702: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t333;
    *(uint8_t*)0x7fff001fedee = t334;
    *(uint8_t*)0x7fff001feded = t335;
    *(uint8_t*)0x7fff001fedec = t336;
    *(uint8_t*)0x7fff001fedeb = t337;
    *(uint8_t*)0x7fff001fedea = t338;
    *(uint8_t*)0x7fff001fede9 = t339;
    *(uint64_t*)0x7fff001fede8 = v3200;

    // 0x14236270e: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t340;
    *(uint8_t*)0x7fff001fecfe = t341;
    *(uint8_t*)0x7fff001fecfd = t342;
    *(uint8_t*)0x7fff001fecfc = t343;
    *(uint8_t*)0x7fff001fecfb = t344;
    *(uint8_t*)0x7fff001fecfa = t345;
    *(uint8_t*)0x7fff001fecf9 = t346;
    *(uint64_t*)0x7fff001fecf8 = v3213;

    // 0x14236271d: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t347;
    *(uint8_t*)0x7fff001fecf6 = t348;
    *(uint8_t*)0x7fff001fecf5 = t349;
    *(uint8_t*)0x7fff001fecf4 = t350;
    *(uint8_t*)0x7fff001fecf3 = t351;
    *(uint8_t*)0x7fff001fecf2 = t352;
    *(uint8_t*)0x7fff001fecf1 = t353;
    *(uint64_t*)0x7fff001fecf0 = v3226;

    // 0x14236272c: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t354;
    *(uint8_t*)0x7fff001fecee = t355;
    *(uint8_t*)0x7fff001feced = t356;
    *(uint8_t*)0x7fff001fecec = t357;
    *(uint8_t*)0x7fff001feceb = t358;
    *(uint8_t*)0x7fff001fecea = t359;
    *(uint8_t*)0x7fff001fece9 = t360;
    *(uint64_t*)0x7fff001fece8 = v3239;

    // 0x142362733: mov qword ptr [rdx + rsi], rdi
    *(uint64_t*)0x7fff001ff088 = v3064;

    // 0x14236275d: mov ebx, r9d
    *(bytes<0>*)<sym> = t361;

    // 0x142362766: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3062;

    // 0x1423627f9: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3455;

    // 0x142362838: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3519;

    // 0x142362877: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3583;

    // 0x1423628b6: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3647;

    // 0x1423628f5: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3711;

    // 0x142362934: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3775;

    // 0x142362970: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3837;

    // 0x142362a6d: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3960;

    // 0x142362ab0: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xb;
    *(uint8_t*)0x7fff001fed76 = 0xd7;
    *(uint8_t*)0x7fff001fed75 = 0x75;
    *(uint8_t*)0x7fff001fed74 = 0x96;
    *(uint8_t*)0x7fff001fed73 = 0xe0;
    *(uint8_t*)0x7fff001fed72 = 0xe0;
    *(uint8_t*)0x7fff001fed71 = 0x30;
    *(uint64_t*)0x7fff001fed70 = v4205;

    // 0x142362b06: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2280e649c1540b4a;

    // 0x142362b16: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4321;

    // 0x142362b85: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4462;

    // 0x142362baa: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x142362bea: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x142362bfb: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3107;

    // 0x142362c31: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142362c49: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4685;

    // 0x142362c7c: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0xbb;
    *(uint8_t*)0x7fff001fed8e = 0x1a;
    *(uint8_t*)0x7fff001fed8d = 0xa5;
    *(uint8_t*)0x7fff001fed8c = 0x7a;
    *(uint8_t*)0x7fff001fed8b = 0x72;
    *(uint8_t*)0x7fff001fed8a = 0x6c;
    *(uint8_t*)0x7fff001fed89 = 0x22;
    *(uint64_t*)0x7fff001fed88 = v4756;

    // 0x142362c8c: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x142362d03: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x3d;
    *(uint8_t*)0x7fff001fee16 = 0xf2;
    *(uint8_t*)0x7fff001fee15 = 0xca;
    *(uint8_t*)0x7fff001fee14 = 0x6;
    *(uint8_t*)0x7fff001fee13 = 0x6b;
    *(uint8_t*)0x7fff001fee12 = 0x3e;
    *(uint8_t*)0x7fff001fee11 = 0xb9;
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x142362d21: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4963;

    // 0x142362d3c: cmp rsi, rcx
    *(bytes<0>*)<sym> = t362;

    // 0x142362d42: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t363;
    *(uint8_t*)0x7fff001fee2b = t363;

    // 0x142362d80: cmp rdi, rcx
    *(bytes<0>*)<sym> = t364;

    // 0x142362d89: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5080;

    // 0x142362dbf: mov r9d, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x142362dd7: cmp rdi, rcx
    *(bytes<0>*)<sym> = t366;

    // 0x142362ddd: mov dword ptr [rbp - 0xc], edx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint32_t*)0x7fff001fee24 = t368;

    // 0x142362e18: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4980;

    // 0x142362e8c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5401;

    // 0x142362ebe: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5468;

    // 0x142362ed3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x198096a6309c64d2;

    // 0x142362eda: mov byte ptr [rbp - 4], r15b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142362f1c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf81ac0f9f7e6a923;

    // 0x142362f22: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5585;

    // 0x142362f6b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2860615f63052731;

    // 0x142362fdd: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xb1;
    *(uint8_t*)0x7fff001fee1e = 0xa9;
    *(uint8_t*)0x7fff001fee1d = 0xbe;
    *(uint8_t*)0x7fff001fee1c = 0x75;
    *(uint8_t*)0x7fff001fee1b = 0x2f;
    *(uint8_t*)0x7fff001fee1a = 0xdd;
    *(uint8_t*)0x7fff001fee19 = 0x21;
    *(uint64_t*)0x7fff001fee18 = v5830;

    // 0x142362fec: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5851;

    // 0x142362ff4: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = 0xb1;
    *(uint8_t*)0x7fff001fee46 = 0xa9;
    *(uint8_t*)0x7fff001fee45 = 0xbe;
    *(uint8_t*)0x7fff001fee44 = 0x75;
    *(uint8_t*)0x7fff001fee43 = 0x2f;
    *(uint8_t*)0x7fff001fee42 = 0xdd;
    *(uint8_t*)0x7fff001fee41 = 0x21;
    *(uint64_t*)0x7fff001fee40 = v5830;

    // 0x142363015: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5905;

    // 0x14236301f: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5828;

    // 0x142363034: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
    *(uint64_t*)0x7fff001fee48 = v5961;

    // 0x142363054: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x2c;

    // 0x14236307b: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v6061;

    // 0x142363097: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v6096;

    // 0x1423630d6: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6131;

    // 0x1423630dd: mov eax, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t368;

    // 0x14236314c: mov qword ptr [r13 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v6335;

    // 0x14236318c: mov qword ptr [r13 + 0xb0], r14
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v6327;

    // 0x142363193: mov qword ptr [r13 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v6409;

    // 0x14236319a: mov qword ptr [r13 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v6401;

    // 0x1423631b3: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6466;

    // 0x1423631cf: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6501;

    // 0x1423631ee: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v6536;

    // 0x14236320d: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v6571;

    // 0x14236322c: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v6606;

    // 0x142363299: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6719;

    // 0x1423632bb: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6749;

    // 0x1423632f5: mov qword ptr [r13 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6804;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v6991;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint128_t*)0x7fff001ff318 = 0x0;
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint8_t*)0x7fff001ff310 = 0x0;
    *(uint8_t*)0x7fff001ff30f = 0x0;
    *(uint8_t*)0x7fff001ff30e = 0x0;
    *(uint8_t*)0x7fff001ff30d = 0x0;
    *(uint8_t*)0x7fff001ff30c = 0x0;
    *(uint8_t*)0x7fff001ff30b = 0x0;
    *(uint8_t*)0x7fff001ff30a = 0x0;
    *(uint8_t*)0x7fff001ff309 = 0x0;
    *(uint128_t*)0x7fff001ff308 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t376;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff307 = v2644;
    *(uint8_t*)0x7fff001ff306 = v2645;
    *(uint8_t*)0x7fff001ff305 = v2646;
    *(uint8_t*)0x7fff001ff304 = v2647;
    *(uint8_t*)0x7fff001ff303 = v2648;
    *(uint8_t*)0x7fff001ff302 = v2649;
    *(uint8_t*)0x7fff001ff301 = v2650;
    *(uint8_t*)0x7fff001ff300 = v2651;
    *(uint8_t*)0x7fff001ff2ff = v2625;
    *(uint8_t*)0x7fff001ff2fe = v2626;
    *(uint8_t*)0x7fff001ff2fd = v2627;
    *(uint8_t*)0x7fff001ff2fc = v2628;
    *(uint8_t*)0x7fff001ff2fb = v2629;
    *(uint8_t*)0x7fff001ff2fa = v2630;
    *(uint8_t*)0x7fff001ff2f9 = v2631;
    *(uint128_t*)0x7fff001ff2f8 = v7077;
    *(uint128_t*)0x7fff001ff2e8 = 0x0;
    *(uint128_t*)0x7fff001ff2d8 = 0x0;
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint8_t*)0x7fff001ff2d0 = 0x0;
    *(uint8_t*)0x7fff001ff2cf = 0x0;
    *(uint8_t*)0x7fff001ff2ce = 0x0;
    *(uint8_t*)0x7fff001ff2cd = 0x0;
    *(uint8_t*)0x7fff001ff2cc = 0x0;
    *(uint8_t*)0x7fff001ff2cb = 0x0;
    *(uint8_t*)0x7fff001ff2ca = 0x0;
    *(uint8_t*)0x7fff001ff2c9 = 0x0;
    *(uint128_t*)0x7fff001ff2c8 = 0x0;
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint8_t*)0x7fff001ff2c0 = 0x0;
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint128_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t377;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff297 = v2494;
    *(uint8_t*)0x7fff001ff296 = v2495;
    *(uint8_t*)0x7fff001ff295 = v2496;
    *(uint8_t*)0x7fff001ff294 = v2497;
    *(uint8_t*)0x7fff001ff293 = v2498;
    *(uint8_t*)0x7fff001ff292 = v2499;
    *(uint8_t*)0x7fff001ff291 = v2500;
    *(uint8_t*)0x7fff001ff290 = v2501;
    *(uint8_t*)0x7fff001ff28f = v2483;
    *(uint8_t*)0x7fff001ff28e = v2484;
    *(uint8_t*)0x7fff001ff28d = v2485;
    *(uint8_t*)0x7fff001ff28c = v2486;
    *(uint8_t*)0x7fff001ff28b = v2487;
    *(uint8_t*)0x7fff001ff28a = v2488;
    *(uint8_t*)0x7fff001ff289 = v2489;
    *(uint128_t*)0x7fff001ff288 = v7288;
    *(uint128_t*)0x7fff001ff278 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t378;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff277 = v2450;
    *(uint8_t*)0x7fff001ff276 = v2451;
    *(uint8_t*)0x7fff001ff275 = v2452;
    *(uint8_t*)0x7fff001ff274 = v2453;
    *(uint8_t*)0x7fff001ff273 = v2454;
    *(uint8_t*)0x7fff001ff272 = v2455;
    *(uint8_t*)0x7fff001ff271 = v2456;
    *(uint8_t*)0x7fff001ff26f = v6429;
    *(uint8_t*)0x7fff001ff26e = v6430;
    *(uint8_t*)0x7fff001ff26d = v6431;
    *(uint8_t*)0x7fff001ff26c = v6432;
    *(uint8_t*)0x7fff001ff26b = v6433;
    *(uint8_t*)0x7fff001ff26a = v6434;
    *(uint8_t*)0x7fff001ff269 = v6435;
    *(uint128_t*)0x7fff001ff268 = v7349;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint8_t*)0x7fff001ff260 = 0x0;
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint128_t*)0x7fff001ff258 = 0x0;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint8_t*)0x7fff001ff250 = 0x0;
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x1;
    *(uint8_t*)0x7fff001ff24b = 0x40;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x3d;
    *(uint128_t*)0x7fff001ff248 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint8_t*)0x7fff001ff240 = 0x0;
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint128_t*)0x7fff001ff238 = 0x0;
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint128_t*)0x7fff001ff228 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint128_t*)0x7fff001ff218 = 0x2;
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint128_t*)0x7fff001ff208 = 0x0;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint8_t*)0x7fff001ff200 = 0x0;
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint128_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint8_t*)0x7fff001ff1f0 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint128_t*)0x7fff001ff1c8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t379;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1c7 = v2143;
    *(uint8_t*)0x7fff001ff1c6 = v2144;
    *(uint8_t*)0x7fff001ff1c5 = v2145;
    *(uint8_t*)0x7fff001ff1c4 = v2146;
    *(uint8_t*)0x7fff001ff1c3 = v2147;
    *(uint8_t*)0x7fff001ff1c2 = v2148;
    *(uint8_t*)0x7fff001ff1c1 = v2149;
    *(uint8_t*)0x7fff001ff1c0 = v2150;
    *(uint8_t*)0x7fff001ff1bf = v2124;
    *(uint8_t*)0x7fff001ff1be = v2125;
    *(uint8_t*)0x7fff001ff1bd = v2126;
    *(uint8_t*)0x7fff001ff1bc = v2127;
    *(uint8_t*)0x7fff001ff1bb = v2128;
    *(uint8_t*)0x7fff001ff1ba = v2129;
    *(uint8_t*)0x7fff001ff1b9 = v2130;
    *(uint128_t*)0x7fff001ff1b8 = v7680;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t380;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff197 = v5970;
    *(uint8_t*)0x7fff001ff196 = v5971;
    *(uint8_t*)0x7fff001ff195 = v5972;
    *(uint8_t*)0x7fff001ff194 = v5973;
    *(uint8_t*)0x7fff001ff193 = v5974;
    *(uint8_t*)0x7fff001ff192 = v5975;
    *(uint8_t*)0x7fff001ff191 = v5976;
    *(uint8_t*)0x7fff001ff18f = v5872;
    *(uint8_t*)0x7fff001ff18e = v5873;
    *(uint8_t*)0x7fff001ff18d = v5874;
    *(uint8_t*)0x7fff001ff18c = v5875;
    *(uint8_t*)0x7fff001ff18b = v5876;
    *(uint8_t*)0x7fff001ff18a = v5877;
    *(uint8_t*)0x7fff001ff189 = v5878;
    *(uint128_t*)0x7fff001ff188 = v7771;

    // 0x140eb9306: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff188 = v7826;

    // 0x140eb9317: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff32f = 0xf6;
    *(uint8_t*)0x7fff001ff32e = 0xc3;
    *(uint8_t*)0x7fff001ff32d = 0x63;
    *(uint8_t*)0x7fff001ff32c = 0xc;
    *(uint8_t*)0x7fff001ff32b = 0x66;
    *(uint8_t*)0x7fff001ff32a = 0xde;
    *(uint8_t*)0x7fff001ff329 = 0xd7;
    *(uint64_t*)0x7fff001ff328 = v7847;

    // 0x140c58265: push rbp
    *(uint8_t*)0x7fff001ff177 = t381;
    *(uint8_t*)0x7fff001ff176 = t382;
    *(uint8_t*)0x7fff001ff175 = t383;
    *(uint8_t*)0x7fff001ff174 = t384;
    *(uint8_t*)0x7fff001ff173 = t385;
    *(uint8_t*)0x7fff001ff172 = t386;
    *(uint8_t*)0x7fff001ff171 = t387;
    *(uint64_t*)0x7fff001ff170 = v6987;

    // 0x140c58299: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5f554adb61f582d9;

    // 0x140c582a0: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001ff150 = v7938;

    // 0x140c582b0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5f554adb61f582da;

    // 0x140c582be: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x7f;
    *(uint8_t*)0x7fff001ff084 = 0xff;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x1f;
    *(uint8_t*)0x7fff001ff081 = 0xf0;
    *(uint64_t*)0x7fff001ff080 = v7908;

    // 0x140c582c8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001ff160 = v7983;

    // 0x140c582e9: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001ff108 = v8034;

    // 0x140c582f9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x43202dbe22a49874;

    // 0x140c5830e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x14b005b797ee16c0;

    // 0x140c58314: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001ff168 = v8091;

    // 0x140c58320: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v8104;

    // 0x140c583ae: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001ff140 = v8256;

    // 0x140c583c2: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001ff100 = v8178;

    // 0x140c583e8: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001ff128 = v8238;

    // 0x140c583fe: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001ff148 = v8367;

    // 0x140c58447: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf68076dd6b7704bd;

    // 0x140c5844e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v8478;

    // 0x140c5848b: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v8539;

    // 0x140c584c8: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001ff0d0 = v8024;

    // 0x140c584d1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v8632;

    // 0x140c584e8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001ff0b7 = t388;
    *(uint8_t*)0x7fff001ff0b6 = t389;
    *(uint8_t*)0x7fff001ff0b5 = t390;
    *(uint8_t*)0x7fff001ff0b4 = t391;
    *(uint8_t*)0x7fff001ff0b3 = t392;
    *(uint8_t*)0x7fff001ff0b2 = t393;
    *(uint8_t*)0x7fff001ff0b1 = t394;
    *(uint64_t*)0x7fff001ff0b0 = v8659;

    // 0x140c58500: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001ff11f = t395;
    *(uint8_t*)0x7fff001ff11e = t396;
    *(uint8_t*)0x7fff001ff11d = t397;
    *(uint8_t*)0x7fff001ff11c = t398;
    *(uint8_t*)0x7fff001ff11b = t399;
    *(uint8_t*)0x7fff001ff11a = t400;
    *(uint8_t*)0x7fff001ff119 = t401;
    *(uint64_t*)0x7fff001ff118 = v8497;

    // 0x140c58526: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001ff137 = t402;
    *(uint8_t*)0x7fff001ff136 = t403;
    *(uint8_t*)0x7fff001ff135 = t404;
    *(uint8_t*)0x7fff001ff134 = t405;
    *(uint8_t*)0x7fff001ff133 = t406;
    *(uint8_t*)0x7fff001ff132 = t407;
    *(uint8_t*)0x7fff001ff131 = t408;
    *(uint64_t*)0x7fff001ff130 = v8564;

    // 0x140c58537: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fefc7 = t409;
    *(uint8_t*)0x7fff001fefc6 = t410;
    *(uint8_t*)0x7fff001fefc5 = t411;
    *(uint8_t*)0x7fff001fefc4 = t412;
    *(uint8_t*)0x7fff001fefc3 = t413;
    *(uint8_t*)0x7fff001fefc2 = t414;
    *(uint8_t*)0x7fff001fefc1 = t415;
    *(uint64_t*)0x7fff001fefc0 = v8761;

    // 0x140c58580: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fefcf = t416;
    *(uint8_t*)0x7fff001fefce = t417;
    *(uint8_t*)0x7fff001fefcd = t418;
    *(uint8_t*)0x7fff001fefcc = t419;
    *(uint8_t*)0x7fff001fefcb = t420;
    *(uint8_t*)0x7fff001fefca = t421;
    *(uint8_t*)0x7fff001fefc9 = t422;
    *(uint64_t*)0x7fff001fefc8 = v8845;

    // 0x140c58593: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x7f;
    *(uint8_t*)0x7fff001ff05c = 0xff;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x1f;
    *(uint8_t*)0x7fff001ff059 = 0xf1;
    *(uint64_t*)0x7fff001ff058 = v8495;

    // 0x140c58605: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001ff120 = v8886;

    // 0x140c58638: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001ff0b8 = v8982;

    // 0x140c5868b: mov eax, ebx
    *(bytes<0>*)<sym> = t423;

    // 0x140c58693: movzx eax, al
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x140c58696: and eax, edi
    *(bytes<0>*)<sym> = t426;

    // 0x140c5869b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001ff0a7 = t427;
    *(uint8_t*)0x7fff001ff0a6 = t428;
    *(uint8_t*)0x7fff001ff0a5 = t429;
    *(uint8_t*)0x7fff001ff0a4 = t430;
    *(uint8_t*)0x7fff001ff0a3 = t431;
    *(uint8_t*)0x7fff001ff0a2 = t432;
    *(uint8_t*)0x7fff001ff0a1 = t433;
    *(uint64_t*)0x7fff001ff0a0 = v9187;

    // 0x140c586a2: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001ff158 = v8072;

    // 0x140c586a9: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001ff0f7 = 0xf6;
    *(uint8_t*)0x7fff001ff0f6 = 0xc3;
    *(uint8_t*)0x7fff001ff0f5 = 0x63;
    *(uint8_t*)0x7fff001ff0f4 = 0xc;
    *(uint8_t*)0x7fff001ff0f3 = 0x66;
    *(uint8_t*)0x7fff001ff0f2 = 0xde;
    *(uint8_t*)0x7fff001ff0f1 = 0xd7;
    *(uint64_t*)0x7fff001ff0f0 = v7910;

    // 0x140c58734: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xe25558651d6c2655;

    // 0x140c5874b: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v9260;

    // 0x140c58771: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001ff02f = 0x80;
    *(uint8_t*)0x7fff001ff02e = 0x8c;
    *(uint8_t*)0x7fff001ff02d = 0x4c;
    *(uint8_t*)0x7fff001ff02c = 0x77;
    *(uint8_t*)0x7fff001ff02b = 0x4b;
    *(uint8_t*)0x7fff001ff02a = 0xa1;
    *(uint8_t*)0x7fff001ff029 = 0x8b;
    *(uint64_t*)0x7fff001ff028 = v9356;

    // 0x140c58788: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7c5c77a5bbe39a3;

    // 0x140c587d3: cmp r15, r11
    *(bytes<0>*)<sym> = 0x418910ab1830030a;

    // 0x140c587df: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v9593;

    // 0x140c587ec: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v9360;

    // 0x140c587f6: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001ff01f = t434;
    *(uint8_t*)0x7fff001ff01e = t435;
    *(uint8_t*)0x7fff001ff01d = t436;
    *(uint8_t*)0x7fff001ff01c = t437;
    *(uint8_t*)0x7fff001ff01b = t431;
    *(uint8_t*)0x7fff001ff01a = t432;
    *(uint8_t*)0x7fff001ff019 = t433;
    *(uint64_t*)0x7fff001ff018 = v9626;

    // 0x140c58801: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint64_t*)0x7fff001ff0e0 = v9644;

    // 0x140c5880b: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v9657;

    // 0x140c58818: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001ff138 = v9672;

    // 0x140c5882c: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001ff098 = v9694;

    // 0x140c58841: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v9720;

    // 0x140c588b8: movzx edx, r13b
    *(bytes<0>*)<sym> = t438;
    *(bytes<0>*)<sym> = t439;

    // 0x140c588c3: and edx, r12d
    *(bytes<0>*)<sym> = t440;

    // 0x140c58901: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v9950;

    // 0x140c58910: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v9965;

    // 0x140c58928: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v9986;

    // 0x140c58936: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001ff147 = t441;
    *(uint8_t*)0x7fff001ff146 = t442;
    *(uint8_t*)0x7fff001ff145 = t443;
    *(uint8_t*)0x7fff001ff144 = t444;
    *(uint8_t*)0x7fff001ff143 = t445;
    *(uint8_t*)0x7fff001ff142 = t446;
    *(uint8_t*)0x7fff001ff141 = t447;
    *(uint64_t*)0x7fff001ff140 = v10007;

    // 0x140c58942: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fefd7 = t448;
    *(uint8_t*)0x7fff001fefd6 = t449;
    *(uint8_t*)0x7fff001fefd5 = t450;
    *(uint8_t*)0x7fff001fefd4 = t451;
    *(uint8_t*)0x7fff001fefd3 = t452;
    *(uint8_t*)0x7fff001fefd2 = t453;
    *(uint8_t*)0x7fff001fefd1 = t454;
    *(uint64_t*)0x7fff001fefd0 = v10026;

    // 0x140c58956: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fefef = t455;
    *(uint8_t*)0x7fff001fefee = t456;
    *(uint8_t*)0x7fff001fefed = t457;
    *(uint8_t*)0x7fff001fefec = t458;
    *(uint8_t*)0x7fff001fefeb = t459;
    *(uint8_t*)0x7fff001fefea = t460;
    *(uint8_t*)0x7fff001fefe9 = t461;
    *(uint64_t*)0x7fff001fefe8 = v10043;

    // 0x140c5896a: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001fefe7 = t462;
    *(uint8_t*)0x7fff001fefe6 = t463;
    *(uint8_t*)0x7fff001fefe5 = t464;
    *(uint8_t*)0x7fff001fefe4 = t465;
    *(uint8_t*)0x7fff001fefe3 = t466;
    *(uint8_t*)0x7fff001fefe2 = t467;
    *(uint8_t*)0x7fff001fefe1 = t468;
    *(uint64_t*)0x7fff001fefe0 = v10064;

    // 0x140c5897c: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v10085;

    // 0x140c5898a: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fefb7 = t469;
    *(uint8_t*)0x7fff001fefb6 = t470;
    *(uint8_t*)0x7fff001fefb5 = t471;
    *(uint8_t*)0x7fff001fefb4 = t472;
    *(uint8_t*)0x7fff001fefb3 = t473;
    *(uint8_t*)0x7fff001fefb2 = t474;
    *(uint8_t*)0x7fff001fefb1 = t475;
    *(uint64_t*)0x7fff001fefb0 = v10100;

    // 0x140c5899f: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fefbf = t476;
    *(uint8_t*)0x7fff001fefbe = t477;
    *(uint8_t*)0x7fff001fefbd = t478;
    *(uint8_t*)0x7fff001fefbc = t479;
    *(uint8_t*)0x7fff001fefbb = t480;
    *(uint8_t*)0x7fff001fefba = t481;
    *(uint8_t*)0x7fff001fefb9 = t482;
    *(uint64_t*)0x7fff001fefb8 = v10115;

    // 0x140c589be: cmp rcx, 0x20
    *(bytes<0>*)<sym> = t483;

    // 0x140c589c2: adc eax, 0
    *(bytes<0>*)<sym> = t484;

    // 0x140c589c8: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001ff0ff = 0xb5;
    *(uint8_t*)0x7fff001ff0fe = 0x66;
    *(uint8_t*)0x7fff001ff0fd = 0x27;
    *(uint8_t*)0x7fff001ff0fc = 0x4;
    *(uint8_t*)0x7fff001ff0fb = 0x4b;
    *(uint8_t*)0x7fff001ff0fa = 0x49;
    *(uint8_t*)0x7fff001ff0f9 = 0xe;
    *(uint64_t*)0x7fff001ff0f8 = v10173;

    // 0x140c589d0: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v10186;

    // 0x140c589de: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001ff0c0 = v10199;

    // 0x140c589f3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint64_t*)0x7fff001ff088 = v10214;

    // 0x140c58a01: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001ff017 = t485;
    *(uint8_t*)0x7fff001ff016 = t486;
    *(uint8_t*)0x7fff001ff015 = t487;
    *(uint8_t*)0x7fff001ff014 = t488;
    *(uint8_t*)0x7fff001ff013 = t489;
    *(uint8_t*)0x7fff001ff012 = t490;
    *(uint8_t*)0x7fff001ff011 = t491;
    *(uint64_t*)0x7fff001ff010 = v10227;

    // 0x140c58a0f: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v10240;

    // 0x140c58a1d: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = v10253;

    // 0x140c58a2b: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v10266;

    // 0x140c58a44: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint64_t*)0x7fff001ff108 = v10283;

    // 0x140c58a5b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x43202dbe22a49873;

    // 0x140c58a61: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v10327;

    // 0x140c58a93: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x1;
    *(uint8_t*)0x7fff001ff14b = 0x40;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x3d;
    *(uint64_t*)0x7fff001ff148 = v10212;

    // 0x140c58aba: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001ff0c8 = v10431;

    // 0x140c58af4: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58afa: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58b38: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x2;
    *(uint8_t*)0x7fff001ff051 = 0xaa;
    *(uint64_t*)0x7fff001ff050 = v10641;

    // 0x140c58b43: cmp esi, eax
    *(bytes<0>*)<sym> = 0x91fb;

    // 0x140c58beb: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001ff160 = v10839;

    // 0x140c58c10: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001ff0d7 = 0xbe;
    *(uint8_t*)0x7fff001ff0d6 = 0xcf;
    *(uint8_t*)0x7fff001ff0d5 = 0xd0;
    *(uint8_t*)0x7fff001ff0d4 = 0xe0;
    *(uint8_t*)0x7fff001ff0d3 = 0xa8;
    *(uint8_t*)0x7fff001ff0d2 = 0x40;
    *(uint8_t*)0x7fff001ff0d1 = 0x30;
    *(uint64_t*)0x7fff001ff0d0 = v10884;

    // 0x140c58c59: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001ff168 = v10956;

    // 0x140c58cac: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58cb6: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58cbd: mov dword ptr [rbp - 0xdc], r8d
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint32_t*)0x7fff001ff094 = 0x0;

    // 0x140c58cef: cmp qword ptr [rbp - 8], r10
    *(bytes<0>*)<sym> = v10956;

    // 0x140c58d14: cmp rdx, r10
    *(bytes<0>*)<sym> = v11000;

    // 0x140c58d7a: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58d84: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58d96: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58da7: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x36;
    *(uint8_t*)0x7fff001ff16a = 0x3a;
    *(uint8_t*)0x7fff001ff169 = 0xaa;
    *(uint64_t*)0x7fff001ff168 = v11465;

    // 0x140c58dc0: mov dword ptr [r10 + r11], edx
    *(uint32_t*)0x7fff001fefa8 = 0x363aaaf2;

    // 0x140c58dc6: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58df3: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001ff0cf = 0xf;
    *(uint8_t*)0x7fff001ff0ce = 0xf5;
    *(uint8_t*)0x7fff001ff0cd = 0x48;
    *(uint8_t*)0x7fff001ff0cc = 0x43;
    *(uint8_t*)0x7fff001ff0cb = 0x89;
    *(uint8_t*)0x7fff001ff0ca = 0x9;
    *(uint8_t*)0x7fff001ff0c9 = 0x9f;
    *(uint64_t*)0x7fff001ff0c8 = v11568;

    // 0x140c58e64: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001fefaf = 0xf;
    *(uint8_t*)0x7fff001fefae = 0xf5;
    *(uint8_t*)0x7fff001fefad = 0x48;
    *(uint8_t*)0x7fff001fefac = 0x43;
    *(uint8_t*)0x7fff001fefab = 0x89;
    *(uint8_t*)0x7fff001fefaa = 0x9;
    *(uint8_t*)0x7fff001fefa9 = 0x9f;
    *(uint64_t*)0x7fff001fefa8 = v11640;

    // 0x140c58e99: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001ff167 = 0x53;
    *(uint8_t*)0x7fff001ff166 = 0xa8;
    *(uint8_t*)0x7fff001ff165 = 0x78;
    *(uint8_t*)0x7fff001ff164 = 0x93;
    *(uint8_t*)0x7fff001ff163 = 0xd6;
    *(uint8_t*)0x7fff001ff162 = 0xdd;
    *(uint8_t*)0x7fff001ff161 = 0xf5;
    *(uint64_t*)0x7fff001ff160 = v11752;

    // 0x140c58feb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001ff15f = t492;
    *(uint8_t*)0x7fff001ff15e = t493;
    *(uint8_t*)0x7fff001ff15d = t494;
    *(uint8_t*)0x7fff001ff15c = t495;
    *(uint8_t*)0x7fff001ff15b = t496;
    *(uint8_t*)0x7fff001ff15a = t497;
    *(uint8_t*)0x7fff001ff159 = t498;
    *(uint64_t*)0x7fff001ff158 = v12118;

    // 0x140c5905e: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c59067: cmp r8, r9
    *(bytes<0>*)<sym> = v12187;

    // 0x140c590e9: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint64_t*)0x7fff001ff128 = v12455;

    // 0x140c590f0: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint64_t*)0x7fff001ff130 = v12473;

    // 0x140c590fb: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001ff147 = t499;
    *(uint8_t*)0x7fff001ff146 = t500;
    *(uint8_t*)0x7fff001ff145 = t501;
    *(uint8_t*)0x7fff001ff144 = t502;
    *(uint8_t*)0x7fff001ff143 = t503;
    *(uint8_t*)0x7fff001ff142 = t504;
    *(uint8_t*)0x7fff001ff141 = t505;
    *(uint64_t*)0x7fff001ff140 = v12495;

    // 0x140c59158: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001ff11f = t506;
    *(uint8_t*)0x7fff001ff11e = t507;
    *(uint8_t*)0x7fff001ff11d = t508;
    *(uint8_t*)0x7fff001ff11c = t509;
    *(uint8_t*)0x7fff001ff11b = t510;
    *(uint8_t*)0x7fff001ff11a = t511;
    *(uint8_t*)0x7fff001ff119 = t512;
    *(uint64_t*)0x7fff001ff118 = v12604;

    // 0x140c59191: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v12666;

    // 0x140c591e7: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001ff0bf = t513;
    *(uint8_t*)0x7fff001ff0be = t514;
    *(uint8_t*)0x7fff001ff0bd = t515;
    *(uint8_t*)0x7fff001ff0bc = t516;
    *(uint8_t*)0x7fff001ff0bb = t517;
    *(uint8_t*)0x7fff001ff0ba = t518;
    *(uint8_t*)0x7fff001ff0b9 = t519;
    *(uint64_t*)0x7fff001ff0b8 = v12767;

    // 0x140c5924e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001ff138 = v12847;

    // 0x140c5925c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint64_t*)0x7fff001ff0c0 = v12876;

    // 0x140c59289: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001ff0b7 = 0xf;
    *(uint8_t*)0x7fff001ff0b6 = 0xde;
    *(uint8_t*)0x7fff001ff0b5 = 0x3b;
    *(uint8_t*)0x7fff001ff0b4 = 0xbf;
    *(uint8_t*)0x7fff001ff0b3 = 0x9e;
    *(uint8_t*)0x7fff001ff0b2 = 0x2c;
    *(uint8_t*)0x7fff001ff0b1 = 0x90;
    *(uint64_t*)0x7fff001ff0b0 = v12915;

    // 0x140c592a5: movzx eax, bl
    *(bytes<0>*)<sym> = t520;
    *(bytes<0>*)<sym> = t521;

    // 0x140c592bd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001ff157 = t522;
    *(uint8_t*)0x7fff001ff156 = t523;
    *(uint8_t*)0x7fff001ff155 = t524;
    *(uint8_t*)0x7fff001ff154 = t525;
    *(uint8_t*)0x7fff001ff153 = t526;
    *(uint8_t*)0x7fff001ff152 = t527;
    *(uint8_t*)0x7fff001ff151 = t528;
    *(uint64_t*)0x7fff001ff150 = v12979;

    // 0x140c59377: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint64_t*)0x7fff001ff098 = v13197;

    // 0x140c59550: add qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001ff157 = t529;
    *(uint8_t*)0x7fff001ff156 = t530;
    *(uint8_t*)0x7fff001ff155 = t531;
    *(uint8_t*)0x7fff001ff154 = t532;
    *(uint8_t*)0x7fff001ff153 = t533;
    *(uint8_t*)0x7fff001ff152 = t534;
    *(uint8_t*)0x7fff001ff151 = t535;
    *(uint64_t*)0x7fff001ff150 = t204;

    // 0x140c59577: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001ff13f = 0x86;
    *(uint8_t*)0x7fff001ff13e = 0xf2;
    *(uint8_t*)0x7fff001ff13d = 0x8d;
    *(uint8_t*)0x7fff001ff13c = 0xa;
    *(uint8_t*)0x7fff001ff13b = 0xd8;
    *(uint8_t*)0x7fff001ff13a = 0xfe;
    *(uint8_t*)0x7fff001ff139 = 0xe5;
    *(uint64_t*)0x7fff001ff138 = v13701;

    // 0x140c595ae: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint64_t*)0x7fff001ff100 = v13777;

    // 0x140c59613: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c5961c: cmp rdx, rsi
    *(bytes<0>*)<sym> = v13861;

    // 0x140c5962a: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001ff18f = t536;
    *(uint8_t*)0x7fff001ff18e = t537;
    *(uint8_t*)0x7fff001ff18d = t538;
    *(uint8_t*)0x7fff001ff18c = t539;
    *(uint8_t*)0x7fff001ff18b = t540;
    *(uint8_t*)0x7fff001ff18a = t541;
    *(uint8_t*)0x7fff001ff189 = t542;
    *(uint64_t*)0x7fff001ff188 = v13942;

    // 0x140c59631: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001ff197 = t543;
    *(uint8_t*)0x7fff001ff196 = t544;
    *(uint8_t*)0x7fff001ff195 = t545;
    *(uint8_t*)0x7fff001ff194 = t546;
    *(uint8_t*)0x7fff001ff193 = t547;
    *(uint8_t*)0x7fff001ff192 = t548;
    *(uint8_t*)0x7fff001ff191 = t549;
    *(uint64_t*)0x7fff001ff190 = v13955;

    // 0x140c59639: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001ff1bf = t550;
    *(uint8_t*)0x7fff001ff1be = t551;
    *(uint8_t*)0x7fff001ff1bd = t552;
    *(uint8_t*)0x7fff001ff1bc = t553;
    *(uint8_t*)0x7fff001ff1bb = t554;
    *(uint8_t*)0x7fff001ff1ba = t555;
    *(uint8_t*)0x7fff001ff1b9 = t556;
    *(uint64_t*)0x7fff001ff1b8 = v13968;

    // 0x140c59641: mov qword ptr [rdx + 0x48], rsi
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint64_t*)0x7fff001ff1d0 = v13981;

    // 0x140c5964c: mov qword ptr [rdx + 0x50], rsi
    *(uint8_t*)0x7fff001ff1df = t557;
    *(uint8_t*)0x7fff001ff1de = t558;
    *(uint8_t*)0x7fff001ff1dd = t559;
    *(uint8_t*)0x7fff001ff1dc = t560;
    *(uint8_t*)0x7fff001ff1db = t561;
    *(uint8_t*)0x7fff001ff1da = t562;
    *(uint8_t*)0x7fff001ff1d9 = t563;
    *(uint64_t*)0x7fff001ff1d8 = v13994;

    // 0x140c59657: mov qword ptr [rdx + 0x88], rsi
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint64_t*)0x7fff001ff210 = v14007;

    // 0x140c59662: mov qword ptr [rdx + 0xa8], rsi
    *(uint8_t*)0x7fff001ff237 = t564;
    *(uint8_t*)0x7fff001ff236 = t565;
    *(uint8_t*)0x7fff001ff235 = t566;
    *(uint8_t*)0x7fff001ff234 = t567;
    *(uint8_t*)0x7fff001ff233 = t568;
    *(uint8_t*)0x7fff001ff232 = t569;
    *(uint8_t*)0x7fff001ff231 = t570;
    *(uint64_t*)0x7fff001ff230 = v14020;

    // 0x140c59670: mov qword ptr [rdx + 0xe8], rsi
    *(uint8_t*)0x7fff001ff277 = t571;
    *(uint8_t*)0x7fff001ff276 = t572;
    *(uint8_t*)0x7fff001ff275 = t573;
    *(uint8_t*)0x7fff001ff274 = t574;
    *(uint8_t*)0x7fff001ff273 = t575;
    *(uint8_t*)0x7fff001ff272 = t576;
    *(uint8_t*)0x7fff001ff271 = t577;
    *(uint64_t*)0x7fff001ff270 = v14033;

    // 0x140c59677: mov qword ptr [rdx + 0xf0], r14
    *(uint8_t*)0x7fff001ff27f = t578;
    *(uint8_t*)0x7fff001ff27e = t579;
    *(uint8_t*)0x7fff001ff27d = t580;
    *(uint8_t*)0x7fff001ff27c = t581;
    *(uint8_t*)0x7fff001ff27b = t582;
    *(uint8_t*)0x7fff001ff27a = t583;
    *(uint8_t*)0x7fff001ff279 = t584;
    *(uint64_t*)0x7fff001ff278 = v13163;

    // 0x140c5967e: mov qword ptr [rdx + 0xf8], rdi
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint64_t*)0x7fff001ff280 = v13877;

    // 0x140c59685: mov qword ptr [rdx + 0x100], r15
    *(uint8_t*)0x7fff001ff28f = t585;
    *(uint8_t*)0x7fff001ff28e = t586;
    *(uint8_t*)0x7fff001ff28d = t587;
    *(uint8_t*)0x7fff001ff28c = t588;
    *(uint8_t*)0x7fff001ff28b = t589;
    *(uint8_t*)0x7fff001ff28a = t590;
    *(uint8_t*)0x7fff001ff289 = t591;
    *(uint64_t*)0x7fff001ff288 = v13386;

    // 0x140c5968c: mov qword ptr [rdx + 0x120], r11
    *(uint8_t*)0x7fff001ff2af = t592;
    *(uint8_t*)0x7fff001ff2ae = t593;
    *(uint8_t*)0x7fff001ff2ad = t594;
    *(uint8_t*)0x7fff001ff2ac = t595;
    *(uint8_t*)0x7fff001ff2ab = t596;
    *(uint8_t*)0x7fff001ff2aa = t597;
    *(uint8_t*)0x7fff001ff2a9 = t598;
    *(uint64_t*)0x7fff001ff2a8 = v13531;

    // 0x140c59693: mov qword ptr [rdx + 0x150], r8
    *(uint8_t*)0x7fff001ff2df = t599;
    *(uint8_t*)0x7fff001ff2de = t600;
    *(uint8_t*)0x7fff001ff2dd = t601;
    *(uint8_t*)0x7fff001ff2dc = t602;
    *(uint8_t*)0x7fff001ff2db = t603;
    *(uint8_t*)0x7fff001ff2da = t604;
    *(uint8_t*)0x7fff001ff2d9 = t605;
    *(uint64_t*)0x7fff001ff2d8 = v13624;

    // 0x140c5969a: mov qword ptr [rdx + 0x158], rbx
    *(uint8_t*)0x7fff001ff2e7 = t606;
    *(uint8_t*)0x7fff001ff2e6 = t607;
    *(uint8_t*)0x7fff001ff2e5 = t608;
    *(uint8_t*)0x7fff001ff2e4 = t609;
    *(uint8_t*)0x7fff001ff2e3 = t610;
    *(uint8_t*)0x7fff001ff2e2 = t611;
    *(uint8_t*)0x7fff001ff2e1 = t612;
    *(uint64_t*)0x7fff001ff2e0 = v13759;

    // 0x140c596a1: mov qword ptr [rdx + 0x168], r9
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint64_t*)0x7fff001ff2f0 = v13803;

    // 0x140c596ac: mov qword ptr [rdx + 0x160], rsi
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint64_t*)0x7fff001ff2e8 = v14123;

    // 0x140c59774: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001ff2ff = t613;
    *(uint8_t*)0x7fff001ff2fe = t614;
    *(uint8_t*)0x7fff001ff2fd = t615;
    *(uint8_t*)0x7fff001ff2fc = t616;
    *(uint8_t*)0x7fff001ff2fb = t617;
    *(uint8_t*)0x7fff001ff2fa = t618;
    *(uint8_t*)0x7fff001ff2f9 = t619;
    *(uint64_t*)0x7fff001ff2f8 = v14369;

    // 0x140c5978d: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001ff327 = 0xf1;
    *(uint8_t*)0x7fff001ff326 = 0x3a;
    *(uint8_t*)0x7fff001ff325 = 0x4d;
    *(uint8_t*)0x7fff001ff324 = 0xd2;
    *(uint8_t*)0x7fff001ff323 = 0x2a;
    *(uint8_t*)0x7fff001ff322 = 0xb8;
    *(uint8_t*)0x7fff001ff321 = 0xad;
    *(uint64_t*)0x7fff001ff320 = v14398;

    // 0x14044918e: call 0x14038d18e
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x1;
    *(uint8_t*)0x7fff001ff183 = 0x40;
    *(uint8_t*)0x7fff001ff182 = 0x44;
    *(uint8_t*)0x7fff001ff181 = 0x91;
    *(uint64_t*)0x7fff001ff180 = 0x140449193;
```
