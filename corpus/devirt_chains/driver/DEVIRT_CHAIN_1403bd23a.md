# Devirtualized pseudocode — chain driver_1403bd23a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bd23a` |
| seed | `0x1e973448986a18b8` |
| insns_emulated | `2153` |
| expected_insns | `2092` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140426e1f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1910 |
| raw mem_writes | 2099 |
| stmts after lifting | 4009 |
| constant-only writes before fold | 2594 |
| constant-only writes after fold  | 2594 |
| byte-stores coalesced | 216 |
| stmts killed by DCE | 1922 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3201 - v3178)
    t2 = (v3203 - v2912)
    t3 = (v3211 - v3141)
    t4 = (v3219 + v3166)
    t5 = -(v3235)
    t6 = (v3274 + v3235)
    t7 = (v5953 ^ v5949)
    t8 = (v5955 * v5949)
    t9 = (v5966 >> 0x3c)
   t10 = (v5975 >> 0x20)
   t11 = (v5977 >> (zext<64>(extract<7:0>(v5968)) & 0x3f))
   t12 = (v5984 ^ v5962)
   t13 = (v6000 ^ v5998)
   t14 = (v6002 * v5998)
   t15 = (v6013 >> 0x3c)
   t16 = (v6022 >> 0x20)
   t17 = (v6024 >> (zext<64>(extract<7:0>(v6015)) & 0x3f))
   t18 = (v5991 * v5949)
   t19 = (v6031 ^ v6009)
   t20 = (v6042 * v5998)
   t21 = (v6038 ^ v6049)
   t22 = (v6062 ^ v6060)
   t23 = (v6064 * v6060)
   t24 = (v6075 >> 0x3c)
   t25 = (v6084 >> 0x20)
   t26 = (v6086 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
   t27 = (v6100 ^ v6053)
   t28 = (v6093 ^ v6071)
   t29 = (v6109 * v6060)
   t30 = (v6116 ^ v6049)
   t31 = (v6127 ^ v6120)
   t32 = (v6129 | v6102)
   t33 = (v6145 ^ v6143)
   t34 = (v6147 * v6143)
   t35 = (v6158 >> 0x3c)
   t36 = (v6167 >> 0x20)
   t37 = (v6169 >> (zext<64>(extract<7:0>(v6160)) & 0x3f))
   t38 = (v6176 ^ v6154)
   t39 = (v6183 * v6143)
   t40 = (v6190 ^ v6049)
   t41 = (v6201 ^ v6194)
   t42 = (v6203 | v6136)
   t43 = concat(0x0, ((v6252 == 1) ? 0x1 : 0x0))
   t44 = (v5951 ^ v6258)
   t45 = (v6260 * v6258)
   t46 = (v6271 >> 0x3c)
   t47 = (v6280 >> 0x20)
   t48 = (v6282 >> (zext<64>(extract<7:0>(v6273)) & 0x3f))
   t49 = (v6289 ^ v6267)
   t50 = (v6303 * v6258)
   t51 = (v6310 ^ v6049)
   t52 = (v6314 - v4988)
   t53 = (v6332 - v5219)
   t54 = (v6348 - v5687)
   t55 = (v6380 + v6372)
   t56 = (v6497 - v6488)
   t57 = (v6576 - v6592)
   t58 = (v6668 + v6596)
   t59 = (v6684 & v6680)
   t60 = (v6686 + v6686)
   t61 = (v6680 + v6495)
   t62 = (v6701 - v6693)
   t63 = (v6721 & v6719)
   t64 = (v6709 & v6719)
   t65 = (v6737 >> 0x22)
   t66 = (v6682 >> 0x21)
   t67 = zext<?>(v6753)
   t68 = (v6711 & v6719)
   t69 = concat(0x0, (((~(v6777) & ~(v6781)) == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v6802)
   t71 = zext<?>(v6846)
   t72 = zext<?>(v6866)
   t73 = zext<?>(v6875)
   t74 = (v6876 << 0x22)
   t75 = (v6884 | v6761)
   t76 = (v6898 - v6891)
   t77 = (v6935 + v6891)
   t78 = (v6958 - v6960)
   t79 = (v6962 + v6980)
   t80 = (v6972 - v7001)
   t81 = (v7005 + v6980)
   t82 = (v6982 - v7001)
   t83 = (v7032 - v7021)
   t84 = (v7001 + v3096)
   t85 = (v7052 + v7021)
   t86 = (v7060 + v7048)
   t87 = (v7192 - v7185)
   t88 = (v7202 + v7185)
   t89 = (v7377 - v7393)
   t90 = (v7413 + v7397)
   t91 = (v7568 + v6314)
   t92 = (v7600 - v7560)
   t93 = (v7624 + v7616)
   t94 = zext<?>(v7986)
   t95 = zext<?>(v8047)
   t96 = zext<?>(v8138)
   t97 = zext<?>(v8199)
   t98 = zext<?>(v8230)
   t99 = zext<?>(v8261)
  t100 = zext<?>(v8442)
  t101 = zext<?>(v8533)
  t102 = zext<?>(v8594)
  t103 = zext<?>(v8685)
  t104 = (v9218 - v9195)
  t105 = (v9220 - v8929)
  t106 = (v9228 - v9158)
  t107 = (v9236 + v9183)
  t108 = (v11970 ^ v11966)
  t109 = (v11972 * v11966)
  t110 = (v11983 >> 0x3c)
  t111 = (v11992 >> 0x20)
  t112 = (v11994 >> (zext<64>(extract<7:0>(v11985)) & 0x3f))
  t113 = (v12001 ^ v11979)
  t114 = (v12017 ^ v12015)
  t115 = (v12019 * v12015)
  t116 = (v12030 >> 0x3c)
  t117 = (v12039 >> 0x20)
  t118 = (v12041 >> (zext<64>(extract<7:0>(v12032)) & 0x3f))
  t119 = (v12008 * v11966)
  t120 = (v12048 ^ v12026)
  t121 = (v12059 * v12015)
  t122 = (v12055 ^ v12066)
  t123 = (v12079 ^ v12077)
  t124 = (v12081 * v12077)
  t125 = (v12092 >> 0x3c)
  t126 = (v12101 >> 0x20)
  t127 = (v12103 >> (zext<64>(extract<7:0>(v12094)) & 0x3f))
  t128 = (v12117 ^ v12070)
  t129 = (v12110 ^ v12088)
  t130 = (v12126 * v12077)
  t131 = (v12133 ^ v12066)
  t132 = (v12144 ^ v12137)
  t133 = (v12146 | v12119)
  t134 = (v12162 ^ v12160)
  t135 = (v12164 * v12160)
  t136 = (v12175 >> 0x3c)
  t137 = (v12184 >> 0x20)
  t138 = (v12186 >> (zext<64>(extract<7:0>(v12177)) & 0x3f))
  t139 = (v12193 ^ v12171)
  t140 = (v12200 * v12160)
  t141 = (v12207 ^ v12066)
  t142 = (v12218 ^ v12211)
  t143 = (v12220 | v12153)
  t144 = concat(0x0, ((v12269 == 1) ? 0x1 : 0x0))
  t145 = (v11968 ^ v12275)
  t146 = (v12277 * v12275)
  t147 = (v12288 >> 0x3c)
  t148 = (v12297 >> 0x20)
  t149 = (v12299 >> (zext<64>(extract<7:0>(v12290)) & 0x3f))
  t150 = (v12306 ^ v12284)
  t151 = (v12320 * v12275)
  t152 = (v12327 ^ v12066)
  t153 = (v12331 - v11005)
  t154 = (v12349 - v11236)
  t155 = (v12397 + v12389)
  t156 = (v12514 - v12505)
  t157 = (v12593 - v12609)
  t158 = (v12685 + v12613)
  t159 = (v12701 & v12697)
  t160 = (v12703 + v12703)
  t161 = (v12697 + v12512)
  t162 = (v12718 - v12710)
  t163 = (v12738 & v12736)
  t164 = (v12726 & v12736)
  t165 = (v12754 >> 0x22)
  t166 = (v12699 >> 0x21)
  t167 = zext<?>(v12770)
  t168 = (v12728 & v12736)
  t169 = concat(0x0, (((~(v12794) & ~(v12798)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v12819)
  t171 = zext<?>(v12863)
  t172 = zext<?>(v12883)
  t173 = zext<?>(v12892)
  t174 = (v12893 << 0x22)
  t175 = (v12901 | v12778)
  t176 = (v12915 - v12908)
  t177 = (v12952 + v12908)
  t178 = (v12975 - v12977)
  t179 = (v12979 + v12997)
  t180 = (v12989 - v13018)
  t181 = (v13022 + v12997)
  t182 = (v12999 - v13018)
  t183 = (v13049 - v13038)
  t184 = (v13018 + v9113)
  t185 = (v13069 + v13038)
  t186 = (v13209 - v13202)
  t187 = (v13219 + v13202)
  t188 = (v13341 - v13343)
  t189 = (v13394 - v13410)
  t190 = (v13430 + v13414)
  t191 = (v13585 + v12331)
  t192 = (v13641 + v13633)
  t193 = extract<63:56>(v2048)
  t194 = extract<55:48>(v2048)
  t195 = extract<47:40>(v2048)
  t196 = extract<39:32>(v2048)
  t197 = extract<31:24>(v2048)
  t198 = extract<23:16>(v2048)
  t199 = extract<15:8>(v2048)
  t200 = extract<63:56>(v2050)
  t201 = extract<55:48>(v2050)
  t202 = extract<47:40>(v2050)
  t203 = extract<39:32>(v2050)
  t204 = extract<31:24>(v2050)
  t205 = extract<23:16>(v2050)
  t206 = extract<15:8>(v2050)
  t207 = extract<63:56>(v2054)
  t208 = extract<55:48>(v2054)
  t209 = extract<47:40>(v2054)
  t210 = extract<39:32>(v2054)
  t211 = extract<31:24>(v2054)
  t212 = extract<23:16>(v2054)
  t213 = extract<15:8>(v2054)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2056)
  t222 = extract<55:48>(v2056)
  t223 = extract<47:40>(v2056)
  t224 = extract<39:32>(v2056)
  t225 = extract<31:24>(v2056)
  t226 = extract<23:16>(v2056)
  t227 = extract<15:8>(v2056)
  t228 = extract<63:56>(v2051)
  t229 = extract<55:48>(v2051)
  t230 = extract<47:40>(v2051)
  t231 = extract<39:32>(v2051)
  t232 = extract<31:24>(v2051)
  t233 = extract<23:16>(v2051)
  t234 = extract<15:8>(v2051)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2055)
  t243 = extract<55:48>(v2055)
  t244 = extract<47:40>(v2055)
  t245 = extract<39:32>(v2055)
  t246 = extract<31:24>(v2055)
  t247 = extract<23:16>(v2055)
  t248 = extract<15:8>(v2055)
  t249 = extract<63:56>(v2057)
  t250 = extract<55:48>(v2057)
  t251 = extract<47:40>(v2057)
  t252 = extract<39:32>(v2057)
  t253 = extract<31:24>(v2057)
  t254 = extract<23:16>(v2057)
  t255 = extract<15:8>(v2057)
  t256 = extract<63:56>(v2403)
  t257 = extract<55:48>(v2403)
  t258 = extract<47:40>(v2403)
  t259 = extract<39:32>(v2403)
  t260 = extract<31:24>(v2403)
  t261 = extract<23:16>(v2403)
  t262 = extract<15:8>(v2403)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2049)
  t271 = extract<55:48>(v2049)
  t272 = extract<47:40>(v2049)
  t273 = extract<39:32>(v2049)
  t274 = extract<31:24>(v2049)
  t275 = extract<23:16>(v2049)
  t276 = extract<15:8>(v2049)
  t277 = extract<63:56>(v2818)
  t278 = extract<55:48>(v2818)
  t279 = extract<47:40>(v2818)
  t280 = extract<39:32>(v2818)
  t281 = extract<31:24>(v2818)
  t282 = extract<23:16>(v2818)
  t283 = extract<15:8>(v2818)
  t284 = extract<63:56>(v2831)
  t285 = extract<55:48>(v2831)
  t286 = extract<47:40>(v2831)
  t287 = extract<39:32>(v2831)
  t288 = extract<31:24>(v2831)
  t289 = extract<23:16>(v2831)
  t290 = extract<15:8>(v2831)
  t291 = extract<63:56>(v2945)
  t292 = extract<55:48>(v2945)
  t293 = extract<47:40>(v2945)
  t294 = extract<39:32>(v2945)
  t295 = extract<31:24>(v2945)
  t296 = extract<23:16>(v2945)
  t297 = extract<15:8>(v2945)
  t298 = extract<63:56>(v2971)
  t299 = extract<55:48>(v2971)
  t300 = extract<47:40>(v2971)
  t301 = extract<39:32>(v2971)
  t302 = extract<31:24>(v2971)
  t303 = extract<23:16>(v2971)
  t304 = extract<15:8>(v2971)
  t305 = extract<63:56>(v2844)
  t306 = extract<55:48>(v2844)
  t307 = extract<47:40>(v2844)
  t308 = extract<39:32>(v2844)
  t309 = extract<31:24>(v2844)
  t310 = extract<23:16>(v2844)
  t311 = extract<15:8>(v2844)
  t312 = extract<63:56>(v6314)
  t313 = extract<55:48>(v6314)
  t314 = extract<47:40>(v6314)
  t315 = extract<39:32>(v6314)
  t316 = extract<31:24>(v6314)
  t317 = extract<23:16>(v6314)
  t318 = extract<15:8>(v6314)
  t319 = (extract<31:0>(v6746) & 0x22e6da74)
  t320 = (v6761 - v6730)
  t321 = (extract<31:0>(v6783) | v6753)
  t322 = (v6730 - v6723)
  t323 = (extract<31:0>(v6739) + zext<?>(v6812))
  t324 = extract<63:56>(v6672)
  t325 = extract<55:48>(v6672)
  t326 = extract<47:40>(v6672)
  t327 = extract<39:32>(v6672)
  t328 = extract<31:24>(v6672)
  t329 = extract<23:16>(v6672)
  t330 = extract<15:8>(v6672)
  t331 = (v6846 - v6802)
  t332 = (v6866 + 0x31736d3a)
  t333 = extract<63:56>(v6939)
  t334 = extract<55:48>(v6939)
  t335 = extract<47:40>(v6939)
  t336 = extract<39:32>(v6939)
  t337 = extract<31:24>(v6939)
  t338 = extract<23:16>(v6939)
  t339 = extract<15:8>(v6939)
  t340 = extract<63:56>(v7068)
  t341 = extract<55:48>(v7068)
  t342 = extract<47:40>(v7068)
  t343 = extract<39:32>(v7068)
  t344 = extract<31:24>(v7068)
  t345 = extract<23:16>(v7068)
  t346 = extract<15:8>(v7068)
  t347 = extract<63:56>(v7206)
  t348 = extract<55:48>(v7206)
  t349 = extract<47:40>(v7206)
  t350 = extract<39:32>(v7206)
  t351 = extract<31:24>(v7206)
  t352 = extract<23:16>(v7206)
  t353 = extract<15:8>(v7206)
  t354 = extract<63:56>(v7417)
  t355 = extract<55:48>(v7417)
  t356 = extract<47:40>(v7417)
  t357 = extract<39:32>(v7417)
  t358 = extract<31:24>(v7417)
  t359 = extract<23:16>(v7417)
  t360 = extract<15:8>(v7417)
  t361 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v7426, v7427, v7428, v7429, v7430, v7431, v7432, v7433)
  t362 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t363 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t364 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t365 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v7302, v7303, v7304, v7305, v7306, v7307, v7308, v7309)
  t366 = concat(v7215, v7216, v7217, v7218, v7219, v7220, v7221, v7222, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t367 = concat(v7077, v7078, v7079, v7080, v7081, v7082, v7083, v7084, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t368 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t369 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v6948, v6949, v6950, v6951, v6952, v6953, v6954, v6955)
  t370 = concat(v6856, v6857, v6858, v6859, v6860, v6861, v6862, v6863, v6836, v6837, v6838, v6839, v6840, v6841, v6842, v6843)
  t371 = extract<63:56>(v7896)
  t372 = extract<55:48>(v7896)
  t373 = extract<47:40>(v7896)
  t374 = extract<39:32>(v7896)
  t375 = extract<31:24>(v7896)
  t376 = extract<23:16>(v7896)
  t377 = extract<15:8>(v7896)
  t378 = extract<63:56>(v8835)
  t379 = extract<55:48>(v8835)
  t380 = extract<47:40>(v8835)
  t381 = extract<39:32>(v8835)
  t382 = extract<31:24>(v8835)
  t383 = extract<23:16>(v8835)
  t384 = extract<15:8>(v8835)
  t385 = extract<63:56>(v8848)
  t386 = extract<55:48>(v8848)
  t387 = extract<47:40>(v8848)
  t388 = extract<39:32>(v8848)
  t389 = extract<31:24>(v8848)
  t390 = extract<23:16>(v8848)
  t391 = extract<15:8>(v8848)
  t392 = extract<63:56>(v8962)
  t393 = extract<55:48>(v8962)
  t394 = extract<47:40>(v8962)
  t395 = extract<39:32>(v8962)
  t396 = extract<31:24>(v8962)
  t397 = extract<23:16>(v8962)
  t398 = extract<15:8>(v8962)
  t399 = extract<63:56>(v8988)
  t400 = extract<55:48>(v8988)
  t401 = extract<47:40>(v8988)
  t402 = extract<39:32>(v8988)
  t403 = extract<31:24>(v8988)
  t404 = extract<23:16>(v8988)
  t405 = extract<15:8>(v8988)
  t406 = extract<63:56>(v8861)
  t407 = extract<55:48>(v8861)
  t408 = extract<47:40>(v8861)
  t409 = extract<39:32>(v8861)
  t410 = extract<31:24>(v8861)
  t411 = extract<23:16>(v8861)
  t412 = extract<15:8>(v8861)
  t413 = extract<63:56>(v12331)
  t414 = extract<55:48>(v12331)
  t415 = extract<47:40>(v12331)
  t416 = extract<39:32>(v12331)
  t417 = extract<31:24>(v12331)
  t418 = extract<23:16>(v12331)
  t419 = extract<15:8>(v12331)
  t420 = (extract<31:0>(v12763) & 0x22e6da74)
  t421 = (v12778 - v12747)
  t422 = (extract<31:0>(v12800) | v12770)
  t423 = (v12747 - v12740)
  t424 = (extract<31:0>(v12756) + zext<?>(v12829))
  t425 = extract<63:56>(v12689)
  t426 = extract<55:48>(v12689)
  t427 = extract<47:40>(v12689)
  t428 = extract<39:32>(v12689)
  t429 = extract<31:24>(v12689)
  t430 = extract<23:16>(v12689)
  t431 = extract<15:8>(v12689)
  t432 = (v12863 - v12819)
  t433 = (v12883 + 0x31736d3a)
  t434 = extract<63:56>(v12956)
  t435 = extract<55:48>(v12956)
  t436 = extract<47:40>(v12956)
  t437 = extract<39:32>(v12956)
  t438 = extract<31:24>(v12956)
  t439 = extract<23:16>(v12956)
  t440 = extract<15:8>(v12956)
  t441 = extract<63:56>(v13085)
  t442 = extract<55:48>(v13085)
  t443 = extract<47:40>(v13085)
  t444 = extract<39:32>(v13085)
  t445 = extract<31:24>(v13085)
  t446 = extract<23:16>(v13085)
  t447 = extract<15:8>(v13085)
  t448 = extract<63:56>(v13223)
  t449 = extract<55:48>(v13223)
  t450 = extract<47:40>(v13223)
  t451 = extract<39:32>(v13223)
  t452 = extract<31:24>(v13223)
  t453 = extract<23:16>(v13223)
  t454 = extract<15:8>(v13223)
  t455 = extract<63:56>(v13434)
  t456 = extract<55:48>(v13434)
  t457 = extract<47:40>(v13434)
  t458 = extract<39:32>(v13434)
  t459 = extract<31:24>(v13434)
  t460 = extract<23:16>(v13434)
  t461 = extract<15:8>(v13434)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421aebc0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cb7f44: mov rbp, rsp
    rbp = v2783;

    // 0x141cb7f4e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141cb7f56: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141cb7f5f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141cb7f68: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x141cb7f70: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141cb7f97: mov r11, rcx
    r11 = v2874;

    // 0x141cb7f9a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141cb7fa9: mov rcx, rsi
    rcx = v2880;

    // 0x141cb7faf: mov r8, rcx
    r8 = v2884;

    // 0x141cb7fc2: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141cb7fca: imul r9, r11
    r9 = v2904;

    // 0x141cb7fd8: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141cb7fe7: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141cb7ff3: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141cb8002: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x141cb804d: mov rdx, rcx
    rdx = v2884;

    // 0x141cb8063: mov rax, r11
    rax = v2876;

    // 0x141cb806a: imul rdx, r11
    rdx = v3069;

    // 0x141cb807b: mov rdi, r10
    rdi = v3059;

    // 0x141cb80a0: mov r8, rsi
    r8 = v3148;

    // 0x141cb80b3: mov r9, r8
    r9 = v3168;

    // 0x141cb80b6: imul r9, rax
    r9 = v3176;

    // 0x141cb80cc: mov r10, r13
    r10 = v2844;

    // 0x141cb80cf: sub r10, r9
    r10 = t1;

    // 0x141cb80d2: sub r10, rbx
    r10 = t2;

    // 0x141cb80d5: sub r10, rdx
    r10 = t3;

    // 0x141cb80d8: add r10, r11
    r10 = t4;

    // 0x141cb80db: imul r10, rax
    r10 = v3227;

    // 0x141cb80fc: sub r8, r10
    r8 = t5;

    // 0x141cb80ff: add rdx, r10
    rdx = t6;

    // 0x141cb810a: add rdx, r8
    rdx = v3290;

    // 0x141cb812a: imul r9, rax
    r9 = v3340;

    // 0x141cb8150: mov r8, rsi
    r8 = v3148;

    // 0x141cb8163: mov r10, qword ptr [rbp - 8]
    r10 = v2876;

    // 0x141cb8167: imul r9, r10
    r9 = v3405;

    // 0x141cb817b: mov rdx, qword ptr [r8 + rdx]
    rdx = v3032;

    // 0x141cb81b4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2878;

    // 0x141cb81b8: mov r9, rdi
    r9 = v3497;

    // 0x141cb81c5: mov rsi, r8
    rsi = v3480;

    // 0x141cb81c8: imul rsi, r10
    rsi = v3528;

    // 0x141cb81cc: mov rdx, r10
    rdx = v3413;

    // 0x141cb81eb: imul r10, rax
    r10 = v3554;

    // 0x141cb81f9: add r12, r8
    r12 = v3598;

    // 0x141cb8206: mov r8, r14
    r8 = v2846;

    // 0x141cb8229: imul r9, rdx
    r9 = v3648;

    // 0x141cb8260: imul rsi, rdx
    rsi = v3719;

    // 0x141cb8273: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2958;

    // 0x141cb8277: mov rbx, rdi
    rbx = v3768;

    // 0x141cb827d: mov r13, rdi
    r13 = v3768;

    // 0x141cb828e: mov rcx, r14
    rcx = v3795;

    // 0x141cb829c: mov r11, r15
    r11 = v3808;

    // 0x141cb82aa: add r11, r10
    r11 = v3821;

    // 0x141cb82ad: mov rdx, r11
    rdx = v3825;

    // 0x141cb82b0: add r11, rcx
    r11 = v3801;

    // 0x141cb82cb: add rax, rax
    rax = v3861;

    // 0x141cb82d8: add r11, r9
    r11 = v3876;

    // 0x141cb82db: mov rsi, r11
    rsi = v3878;

    // 0x141cb82de: sub r11, rax
    r11 = v3878;

    // 0x141cb8320: mov r14, rcx
    r14 = v3852;

    // 0x141cb8376: mov rax, r14
    rax = v4102;

    // 0x141cb8396: mov r13, qword ptr [rbp - 8]
    r13 = v2876;

    // 0x141cb839a: imul rcx, r13
    rcx = v4140;

    // 0x141cb83b2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3437;

    // 0x141cb83b6: mov r9, rsi
    r9 = v4185;

    // 0x141cb83c0: mov rcx, r9
    rcx = v4196;

    // 0x141cb83c7: mov rdi, r9
    rdi = v4196;

    // 0x141cb83db: mov r10, rsi
    r10 = v4185;

    // 0x141cb83de: mov r11, rsi
    r11 = v4185;

    // 0x141cb83e8: mov rcx, r10
    rcx = v4238;

    // 0x141cb83ef: mov rsi, r10
    rsi = v4238;

    // 0x141cb8411: mov r9, r11
    r9 = v4229;

    // 0x141cb841b: mov rcx, r9
    rcx = v4300;

    // 0x141cb8422: mov rax, r9
    rax = v4300;

    // 0x141cb8440: mov r9, r11
    r9 = v4229;

    // 0x141cb844a: mov rcx, r9
    rcx = v4358;

    // 0x141cb8451: mov r10, r9
    r10 = v4358;

    // 0x141cb84a8: mov r9, r11
    r9 = v4229;

    // 0x141cb84b2: mov rcx, r9
    rcx = v4478;

    // 0x141cb84b9: mov r10, r9
    r10 = v4478;

    // 0x141cb84e4: mov r14, rcx
    r14 = v4539;

    // 0x141cb84f5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2958;

    // 0x141cb84f9: mov r10, rdi
    r10 = v4561;

    // 0x141cb84fc: xor r10, r9
    r10 = v4559;

    // 0x141cb8503: mov rcx, r10
    rcx = v4572;

    // 0x141cb850a: mov rsi, r10
    rsi = v4572;

    // 0x141cb851e: mov r11, rdi
    r11 = v4561;

    // 0x141cb8521: mov r15, rdi
    r15 = v4561;

    // 0x141cb8524: xor r11, rdx
    r11 = v4601;

    // 0x141cb852b: mov rcx, r11
    rcx = v4614;

    // 0x141cb8532: mov rbx, r11
    rbx = v4614;

    // 0x141cb8564: mov r9, rdi
    r9 = v4561;

    // 0x141cb8567: xor r9, rdx
    r9 = v4681;

    // 0x141cb856e: mov rcx, r9
    rcx = v4692;

    // 0x141cb8575: mov r11, r9
    r11 = v4692;

    // 0x141cb859a: mov r8, qword ptr [rbp - 0x28]
    r8 = v2846;

    // 0x141cb85a1: mov rdi, r13
    rdi = v4158;

    // 0x141cb85b4: sub r9, rax
    r9 = v4776;

    // 0x141cb85b7: imul r9, rdx
    r9 = v4778;

    // 0x141cb85cb: mov r11, r15
    r11 = v4605;

    // 0x141cb85ce: xor r11, r10
    r11 = v4799;

    // 0x141cb85d5: mov rcx, r11
    rcx = v4810;

    // 0x141cb85dc: mov rbx, r11
    rbx = v4810;

    // 0x141cb860e: mov rbx, rdx
    rbx = v4880;

    // 0x141cb861f: mov rdi, r15
    rdi = v4605;

    // 0x141cb8622: xor rdi, rdx
    rdi = v4900;

    // 0x141cb8629: mov rcx, rdi
    rcx = v4911;

    // 0x141cb8630: mov r10, rdi
    r10 = v4911;

    // 0x141cb8644: add r9, rax
    r9 = v4786;

    // 0x141cb865b: add r13, r9
    r13 = v4958;

    // 0x141cb8668: mov rdi, r15
    rdi = v4605;

    // 0x141cb866b: xor rdi, rsi
    rdi = v4996;

    // 0x141cb8672: mov rcx, rdi
    rcx = v5007;

    // 0x141cb8679: mov rax, rdi
    rax = v5007;

    // 0x141cb868d: mov r9, r15
    r9 = v4605;

    // 0x141cb8690: xor r9, rdx
    r9 = v5036;

    // 0x141cb8697: mov rcx, r9
    rcx = v5047;

    // 0x141cb869e: mov r10, r9
    r10 = v5047;

    // 0x141cb86d0: mov rdi, r15
    rdi = v4605;

    // 0x141cb86d3: xor rdi, rdx
    rdi = v5114;

    // 0x141cb86da: mov rcx, rdi
    rcx = v5125;

    // 0x141cb86e1: mov r9, rdi
    r9 = v5125;

    // 0x141cb8705: mov r8, qword ptr [rbp - 0x20]
    r8 = v3688;

    // 0x141cb8720: imul rdi, rdx
    rdi = v5194;

    // 0x141cb8724: mov r14, rdi
    r14 = v5215;

    // 0x141cb8737: mov rsi, r15
    rsi = v4605;

    // 0x141cb873a: xor rsi, rdx
    rsi = v5230;

    // 0x141cb8741: mov rcx, rsi
    rcx = v5241;

    // 0x141cb8748: mov rdi, rsi
    rdi = v5241;

    // 0x141cb8787: mov rbx, rdx
    rbx = v5315;

    // 0x141cb8798: mov rsi, r15
    rsi = v4605;

    // 0x141cb879b: xor rsi, rdx
    rsi = v5335;

    // 0x141cb87a2: mov rcx, rsi
    rcx = v5346;

    // 0x141cb87a9: mov rdi, rsi
    rdi = v5346;

    // 0x141cb87da: mov rax, r9
    rax = v5307;

    // 0x141cb87dd: xor rax, rsi
    rax = v5419;

    // 0x141cb87e4: mov rcx, rax
    rcx = v5430;

    // 0x141cb87eb: mov rdx, rax
    rdx = v5430;

    // 0x141cb8802: mov r8, r9
    r8 = v5307;

    // 0x141cb8805: mov r15, r9
    r15 = v5307;

    // 0x141cb8808: xor r8, rdi
    r8 = v5466;

    // 0x141cb880f: mov rcx, r8
    rcx = v5479;

    // 0x141cb8816: mov rax, r8
    rax = v5479;

    // 0x141cb8838: mov rdi, r9
    rdi = v5307;

    // 0x141cb883b: xor rdi, rsi
    rdi = v5530;

    // 0x141cb8842: mov rcx, rdi
    rcx = v5541;

    // 0x141cb8849: mov r8, rdi
    r8 = v5541;

    // 0x141cb887b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2846;

    // 0x141cb8881: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3199;

    // 0x141cb8888: mov r8, r14
    r8 = v5219;

    // 0x141cb8892: lea rdi, [r14 + r10]
    rdi = v5219;

    // 0x141cb8896: mov r11, r10
    r11 = v5606;

    // 0x141cb88bf: imul r14, rdi
    r14 = v5666;

    // 0x141cb88dd: mov rdi, r9
    rdi = v5307;

    // 0x141cb88e0: xor rdi, rsi
    rdi = v5707;

    // 0x141cb88e7: mov rcx, rdi
    rcx = v5729;

    // 0x141cb88ee: mov rbx, rdi
    rbx = v5729;

    // 0x141cb88f5: shr rbx, cl
    rbx = v5744;

    // 0x141cb891d: mov r9, rsi
    r9 = v5792;

    // 0x141cb892e: mov rsi, r15
    rsi = v5470;

    // 0x141cb8931: xor rsi, rdx
    rsi = v5812;

    // 0x141cb8938: mov rcx, rsi
    rcx = v5823;

    // 0x141cb893f: mov rdi, rsi
    rdi = v5823;

    // 0x141cb895a: mov rax, rdi
    rax = v5863;

    // 0x141cb8963: sub rax, r11
    rax = v5891;

    // 0x141cb897a: lea r15, [r14 + r11]
    r15 = v5687;

    // 0x141cb8998: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2831;

    // 0x141cb899c: mov rax, rsi
    rax = v5951;

    // 0x141cb899f: xor rax, rdi
    rax = t7;

    // 0x141cb89a2: imul rax, rdi
    rax = t8;

    // 0x141cb89a6: mov rcx, rax
    rcx = v5962;

    // 0x141cb89a9: shr rcx, 0x3c
    rcx = t9;

    // 0x141cb89ad: mov r10, rax
    r10 = v5962;

    // 0x141cb89b0: shr r10, 0x20
    r10 = t10;

    // 0x141cb89b4: shr r10, cl
    r10 = t11;

    // 0x141cb89b7: xor r10, rax
    r10 = t12;

    // 0x141cb89c4: mov rax, rsi
    rax = v5951;

    // 0x141cb89c7: xor rax, r12
    rax = t13;

    // 0x141cb89ca: imul rax, r12
    rax = t14;

    // 0x141cb89ce: mov rcx, rax
    rcx = v6009;

    // 0x141cb89d1: shr rcx, 0x3c
    rcx = t15;

    // 0x141cb89d5: mov rdx, rax
    rdx = v6009;

    // 0x141cb89d8: shr rdx, 0x20
    rdx = t16;

    // 0x141cb89dc: shr rdx, cl
    rdx = t17;

    // 0x141cb89df: imul r10, rdi
    r10 = t18;

    // 0x141cb89e3: xor rdx, rax
    rdx = t19;

    // 0x141cb89e6: imul rdx, r12
    rdx = t20;

    // 0x141cb89ea: xor r10, rdx
    r10 = t21;

    // 0x141cb89f7: mov rdi, rsi
    rdi = v5951;

    // 0x141cb89fa: xor rdi, rax
    rdi = t22;

    // 0x141cb89fd: imul rdi, rax
    rdi = t23;

    // 0x141cb8a01: mov rcx, rdi
    rcx = v6071;

    // 0x141cb8a04: shr rcx, 0x3c
    rcx = t24;

    // 0x141cb8a08: mov r12, rdi
    r12 = v6071;

    // 0x141cb8a0b: shr r12, 0x20
    r12 = t25;

    // 0x141cb8a0f: shr r12, cl
    r12 = t26;

    // 0x141cb8a1c: xor rcx, r10
    rcx = t27;

    // 0x141cb8a1f: xor r12, rdi
    r12 = t28;

    // 0x141cb8a22: imul r12, rax
    r12 = t29;

    // 0x141cb8a26: xor r12, rdx
    r12 = t30;

    // 0x141cb8a33: xor rdi, r12
    rdi = t31;

    // 0x141cb8a36: or rdi, rcx
    rdi = t32;

    // 0x141cb8a43: mov r10, rsi
    r10 = v5951;

    // 0x141cb8a46: xor r10, rax
    r10 = t33;

    // 0x141cb8a49: imul r10, rax
    r10 = t34;

    // 0x141cb8a4d: mov rcx, r10
    rcx = v6154;

    // 0x141cb8a50: shr rcx, 0x3c
    rcx = t35;

    // 0x141cb8a54: mov r12, r10
    r12 = v6154;

    // 0x141cb8a57: shr r12, 0x20
    r12 = t36;

    // 0x141cb8a5b: shr r12, cl
    r12 = t37;

    // 0x141cb8a5e: xor r12, r10
    r12 = t38;

    // 0x141cb8a61: imul r12, rax
    r12 = t39;

    // 0x141cb8a65: xor r12, rdx
    r12 = t40;

    // 0x141cb8a72: xor rax, r12
    rax = t41;

    // 0x141cb8a75: mov r10, qword ptr [rbp - 0x40]
    r10 = v3256;

    // 0x141cb8a7c: mov r12, qword ptr [rbp - 0x28]
    r12 = v2846;

    // 0x141cb8a90: or rax, rdi
    rax = t42;

    // 0x141cb8a93: sete cl
    rcx = t43;

    // 0x141cb8a96: mov rbx, rcx
    rbx = v6254;

    // 0x141cb8aa3: xor rsi, r8
    rsi = t44;

    // 0x141cb8aa6: imul rsi, r8
    rsi = t45;

    // 0x141cb8aaa: mov rcx, rsi
    rcx = v6267;

    // 0x141cb8aad: shr rcx, 0x3c
    rcx = t46;

    // 0x141cb8ab1: mov rdi, rsi
    rdi = v6267;

    // 0x141cb8ab4: shr rdi, 0x20
    rdi = t47;

    // 0x141cb8ab8: shr rdi, cl
    rdi = t48;

    // 0x141cb8abe: xor rdi, rsi
    rdi = t49;

    // 0x141cb8ac1: imul rdi, r8
    rdi = t50;

    // 0x141cb8ac5: xor rdi, rdx
    rdi = t51;

    // 0x141cb8acc: sub rdi, r13
    rdi = t52;

    // 0x141cb8acf: sub rdi, qword ptr [rbp - 0x90]
    rdi = t53;

    // 0x141cb8ad6: sub rdi, qword ptr [rbp - 0x88]
    rdi = v6340;

    // 0x141cb8add: sub rdi, r14
    rdi = t54;

    // 0x141cb8ae0: sub rdi, r11
    rdi = v6356;

    // 0x141cb8ae3: sub rdi, r9
    rdi = v6364;

    // 0x141cb8af0: add rcx, rdi
    rcx = t55;

    // 0x141cb8b01: add r13, r9
    r13 = v6406;

    // 0x141cb8b0f: add r13, rcx
    r13 = v6414;

    // 0x141cb8b12: mov r11, r13
    r11 = v6437;

    // 0x141cb8b15: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4880;

    // 0x141cb8b19: or rdx, qword ptr [rbp - 0x38]
    rdx = v4758;

    // 0x141cb8b21: mov rsi, r12
    rsi = v6214;

    // 0x141cb8b2c: mov r10, qword ptr [rbp - 0x58]
    r10 = v3437;

    // 0x141cb8b33: mov r15, qword ptr [rbp - 0x48]
    r15 = v2818;

    // 0x141cb8b37: mov r8, r15
    r8 = v6495;

    // 0x141cb8b3a: sub r8, r10
    r8 = t56;

    // 0x141cb8b3d: mov rax, qword ptr [rbp - 0x70]
    rax = v4539;

    // 0x141cb8b59: sub rcx, rax
    rcx = v6530;

    // 0x141cb8b69: mov rcx, qword ptr [rbp - 8]
    rcx = v5202;

    // 0x141cb8b6d: or rcx, qword ptr [rbp - 0x30]
    rcx = v6556;

    // 0x141cb8b75: sub r8, rax
    r8 = v6499;

    // 0x141cb8b78: add rax, r10
    rax = v6488;

    // 0x141cb8b7b: imul rsi, rdx
    rsi = v6548;

    // 0x141cb8b82: sub r8, rsi
    r8 = t57;

    // 0x141cb8b85: mov rsi, rbx
    rsi = v6296;

    // 0x141cb8b88: or rsi, qword ptr [rbp - 0x18]
    rsi = v6223;

    // 0x141cb8b90: or rsi, qword ptr [rbp - 0x20]
    rsi = v5674;

    // 0x141cb8b94: mov r9, rsi
    r9 = v6632;

    // 0x141cb8b97: or r9, rcx
    r9 = v6639;

    // 0x141cb8b9a: mov rcx, r9
    rcx = v6641;

    // 0x141cb8b9d: or rcx, qword ptr [rbp - 0x68]
    rcx = v6648;

    // 0x141cb8ba5: imul r8, rcx
    r8 = v6604;

    // 0x141cb8ba9: add r8, rax
    r8 = t58;

    // 0x141cb8bb6: mov rdx, r15
    rdx = v6495;

    // 0x141cb8bb9: mov rax, r15
    rax = v6495;

    // 0x141cb8bbc: and rax, rcx
    rax = t59;

    // 0x141cb8bbf: add rax, rax
    rax = t60;

    // 0x141cb8bc2: add rcx, r15
    rcx = t61;

    // 0x141cb8bc5: mov rdi, rcx
    rdi = v6701;

    // 0x141cb8bc8: sub rcx, rax
    rcx = t62;

    // 0x141cb8bd5: mov r14, r15
    r14 = v6495;

    // 0x141cb8bd8: and r14, rbx
    r14 = t63;

    // 0x141cb8bdb: and rdi, rbx
    rdi = t64;

    // 0x141cb8bde: mov rax, r15
    rax = v6495;

    // 0x141cb8be1: shr rax, 0x22
    rax = t65;

    // 0x141cb8be5: shr rdx, 0x21
    rdx = t66;

    // 0x141cb8be9: and edx, 0x22e6da74
    rdx = t67;

    // 0x141cb8bef: and rcx, rbx
    rcx = t68;

    // 0x141cb8bf8: seta r12b
    r12 = t69;

    // 0x141cb8c06: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3747;

    // 0x141cb8c0d: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4164;

    // 0x141cb8c18: or r12d, edx
    r12 = t70;

    // 0x141cb8c34: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2673;

    // 0x141cb8c3e: adc eax, 0
    rax = t71;

    // 0x141cb8c45: sub eax, r12d
    rax = t72;

    // 0x141cb8c48: add eax, 0x31736d3a
    rax = t73;

    // 0x141cb8c4d: shl rax, 0x22
    rax = t74;

    // 0x141cb8c51: or rax, rcx
    rax = t75;

    // 0x141cb8c54: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2831;

    // 0x141cb8c58: sub rcx, rax
    rcx = t76;

    // 0x141cb8c5b: mov r14, qword ptr [rbp - 0x10]
    r14 = v6449;

    // 0x141cb8c62: mov r12, qword ptr [rbp - 0x70]
    r12 = v4539;

    // 0x141cb8c66: or r9, r12
    r9 = v6910;

    // 0x141cb8c69: mov r11, qword ptr [rbp - 0x68]
    r11 = v5792;

    // 0x141cb8c6d: or r9, r11
    r9 = v6919;

    // 0x141cb8c70: imul rcx, r9
    rcx = v6900;

    // 0x141cb8c74: add rcx, rax
    rcx = t77;

    // 0x141cb8c7b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2844;

    // 0x141cb8c82: mov rax, qword ptr [rbp - 0xe0]
    rax = v3059;

    // 0x141cb8c89: sub rcx, rax
    rcx = t78;

    // 0x141cb8c8c: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2984;

    // 0x141cb8ca0: add rcx, rdx
    rcx = t79;

    // 0x141cb8ca3: mov rax, r14
    rax = v6908;

    // 0x141cb8ca6: mov r13, r14
    r13 = v6908;

    // 0x141cb8ca9: or rax, r12
    rax = v6990;

    // 0x141cb8cac: imul rax, rcx
    rax = v6982;

    // 0x141cb8cb0: sub r8, rax
    r8 = t80;

    // 0x141cb8cb3: add r8, rdx
    r8 = t81;

    // 0x141cb8cb6: imul r8, qword ptr [rbp - 8]
    r8 = v7013;

    // 0x141cb8cbb: or rsi, r11
    rsi = v6632;

    // 0x141cb8cbe: sub rcx, rax
    rcx = t82;

    // 0x141cb8cc1: sub rcx, r8
    rcx = t83;

    // 0x141cb8cc4: imul rcx, rsi
    rcx = v7040;

    // 0x141cb8cc8: add rax, qword ptr [rbp - 0xe8]
    rax = t84;

    // 0x141cb8ccf: add rax, r8
    rax = t85;

    // 0x141cb8cd2: add rax, rcx
    rax = t86;

    // 0x141cb8cdc: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3437;

    // 0x141cb8ce0: mov rax, rdx
    rax = v7087;

    // 0x141cb8d0e: mov rax, rdx
    rax = v7087;

    // 0x141cb8d24: mov rax, qword ptr [rbp - 0x100]
    rax = v2945;

    // 0x141cb8d2b: sub rax, r14
    rax = t87;

    // 0x141cb8d2e: imul rax, r9
    rax = v7194;

    // 0x141cb8d32: add rax, r14
    rax = t88;

    // 0x141cb8d3c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2958;

    // 0x141cb8d43: mov rax, r12
    rax = v6917;

    // 0x141cb8d4a: add r10, rax
    r10 = v6488;

    // 0x141cb8d4d: sub rcx, rax
    rcx = v7227;

    // 0x141cb8d50: mov rax, qword ptr [rbp - 0xc8]
    rax = v4102;

    // 0x141cb8d5a: imul rax, r13
    rax = v7259;

    // 0x141cb8d64: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6650;

    // 0x141cb8d68: imul rcx, rbx
    rcx = v7279;

    // 0x141cb8d76: mov rax, r12
    rax = v6917;

    // 0x141cb8d8b: mov r8, qword ptr [rbp - 0x108]
    r8 = v2971;

    // 0x141cb8d92: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5307;

    // 0x141cb8d99: sub r8, r9
    r8 = v7324;

    // 0x141cb8daa: mov r10, qword ptr [rbp - 0x28]
    r10 = v2846;

    // 0x141cb8db1: sub rdx, r9
    rdx = v7344;

    // 0x141cb8db4: sub rdx, rax
    rdx = v7351;

    // 0x141cb8dc4: sub r8, rax
    r8 = v7328;

    // 0x141cb8dc7: add rax, r9
    rax = v7326;

    // 0x141cb8dca: imul rsi, r13
    rsi = v7369;

    // 0x141cb8dce: add rax, rsi
    rax = v7393;

    // 0x141cb8dd1: sub r8, rsi
    r8 = t89;

    // 0x141cb8dd4: imul r8, rbx
    r8 = v7405;

    // 0x141cb8dd8: add r8, rax
    r8 = t90;

    // 0x141cb8dec: add rax, r9
    rax = v7436;

    // 0x141cb8def: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5674;

    // 0x141cb8df3: or rbx, r11
    rbx = v7446;

    // 0x141cb8df6: imul rax, rbx
    rax = v7438;

    // 0x141cb8e24: mov r12, qword ptr [rbp - 0x38]
    r12 = v6614;

    // 0x141cb8e2c: add rdx, rsi
    rdx = v7498;

    // 0x141cb8e43: mov r9, qword ptr [rbp - 0x80]
    r9 = v2805;

    // 0x141cb8e4a: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4423;

    // 0x141cb8e61: imul rdx, rbx
    rdx = v7552;

    // 0x141cb8e65: mov r14, qword ptr [rbp - 0x60]
    r14 = v2912;

    // 0x141cb8e69: mov rax, r14
    rax = v7564;

    // 0x141cb8e6f: mov rsi, rax
    rsi = v7568;

    // 0x141cb8e87: add rax, qword ptr [rbp - 0x40]
    rax = t91;

    // 0x141cb8e8b: sub rax, rdx
    rax = t92;

    // 0x141cb8e8e: sub rax, r8
    rax = v7608;

    // 0x141cb8e9b: add rsi, rax
    rsi = t93;

    // 0x141cb8ea6: mov rax, r10
    rax = v7540;

    // 0x141cb8eaf: add rax, r8
    rax = v7648;

    // 0x141cb8eb2: mov rdx, rax
    rdx = v7656;

    // 0x141cb8ec2: add rax, rsi
    rax = v7668;

    // 0x141cb8ee1: mov rsi, r9
    rsi = v7530;

    // 0x141cb8ef4: add rdx, rax
    rdx = v7721;

    // 0x141cb8f08: add rax, rcx
    rax = v7748;

    // 0x141cb8f0b: imul rax, r13
    rax = v7750;

    // 0x141cb8f1f: imul rdx, qword ptr [rbp - 8]
    rdx = v7772;

    // 0x141cb8f34: imul rsi, rbx
    rsi = v7794;

    // 0x141cb8f4c: add rdi, r14
    rdi = v7564;

    // 0x141cb8f58: add rdi, r8
    rdi = v7852;

    // 0x141cb8f6c: mov r12, r15
    r12 = v6833;

    // 0x141cb8f76: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7676;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7729;

    // 0x14038d65a: mov rsp, r12
    rsp = v7886;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t94;
    zmm0 = t95;
    zmm0 = t96;
    zmm0 = t97;
    zmm0 = t98;
    zmm0 = t99;
    zmm0 = t100;
    zmm0 = t101;
    zmm0 = t102;
    zmm0 = t103;

    // 0x14038d691: mov r12, rsp
    r12 = v8708;

    // 0x141cb7f44: mov rbp, rsp
    rbp = v8800;

    // 0x141cb7f4e: mov rax, qword ptr [r12]
    rax = v8740;

    // 0x141cb7f56: mov rax, qword ptr [r12 + 8]
    rax = v6672;

    // 0x141cb7f5f: mov rax, qword ptr [r12 + 0x30]
    rax = v6939;

    // 0x141cb7f68: mov r13, qword ptr [r12 + 0x88]
    r13 = v7068;

    // 0x141cb7f70: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v8761;

    // 0x141cb7f97: mov r11, rcx
    r11 = v8891;

    // 0x141cb7fa9: mov rcx, rsi
    rcx = v8897;

    // 0x141cb7faf: mov r8, rcx
    r8 = v8901;

    // 0x141cb7fca: imul r9, r11
    r9 = v8921;

    // 0x141cb7fd8: mov r8, qword ptr [r12 + 0xe8]
    r8 = v7206;

    // 0x141cb7ff3: mov r8, qword ptr [r12 + 0x170]
    r8 = v7417;

    // 0x141cb804d: mov rdx, rcx
    rdx = v8901;

    // 0x141cb8063: mov rax, r11
    rax = v8893;

    // 0x141cb806a: imul rdx, r11
    rdx = v9086;

    // 0x141cb807b: mov rdi, r10
    rdi = v9076;

    // 0x141cb80a0: mov r8, rsi
    r8 = v9165;

    // 0x141cb80b3: mov r9, r8
    r9 = v9185;

    // 0x141cb80b6: imul r9, rax
    r9 = v9193;

    // 0x141cb80cc: mov r10, r13
    r10 = v8861;

    // 0x141cb80cf: sub r10, r9
    r10 = t104;

    // 0x141cb80d2: sub r10, rbx
    r10 = t105;

    // 0x141cb80d5: sub r10, rdx
    r10 = t106;

    // 0x141cb80d8: add r10, r11
    r10 = t107;

    // 0x141cb80fc: sub r8, r10
    r8 = v9275;

    // 0x141cb80ff: add rdx, r10
    rdx = v9291;

    // 0x141cb810a: add rdx, r8
    rdx = v9307;

    // 0x141cb8132: add r9, r15
    r9 = v9113;

    // 0x141cb8150: mov r8, rsi
    r8 = v9165;

    // 0x141cb8163: mov r10, qword ptr [rbp - 8]
    r10 = v8893;

    // 0x141cb8167: imul r9, r10
    r9 = v9422;

    // 0x141cb817b: mov rdx, qword ptr [r8 + rdx]
    rdx = v9380;

    // 0x141cb81b4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8895;

    // 0x141cb81b8: mov r9, rdi
    r9 = v9514;

    // 0x141cb81c5: mov rsi, r8
    rsi = v9497;

    // 0x141cb81c8: imul rsi, r10
    rsi = v9545;

    // 0x141cb81cc: mov rdx, r10
    rdx = v9430;

    // 0x141cb81ef: sub r8, r10
    r8 = v9579;

    // 0x141cb81f2: add r12, r10
    r12 = v9595;

    // 0x141cb81f9: add r12, r8
    r12 = v9615;

    // 0x141cb8206: mov r8, r14
    r8 = v8863;

    // 0x141cb8229: imul r9, rdx
    r9 = v9665;

    // 0x141cb8260: imul rsi, rdx
    rsi = v9736;

    // 0x141cb8273: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8975;

    // 0x141cb8277: mov rbx, rdi
    rbx = v9785;

    // 0x141cb827d: mov r13, rdi
    r13 = v9785;

    // 0x141cb828e: mov rcx, r14
    rcx = v9812;

    // 0x141cb829c: mov r11, r15
    r11 = v9825;

    // 0x141cb82aa: add r11, r10
    r11 = v9838;

    // 0x141cb82ad: mov rdx, r11
    rdx = v9842;

    // 0x141cb82b0: add r11, rcx
    r11 = v9818;

    // 0x141cb82cb: add rax, rax
    rax = v9878;

    // 0x141cb82d8: add r11, r9
    r11 = v9893;

    // 0x141cb82db: mov rsi, r11
    rsi = v9895;

    // 0x141cb82de: sub r11, rax
    r11 = v9895;

    // 0x141cb8320: mov r14, rcx
    r14 = v9869;

    // 0x141cb8376: mov rax, r14
    rax = v10119;

    // 0x141cb8396: mov r13, qword ptr [rbp - 8]
    r13 = v8893;

    // 0x141cb839a: imul rcx, r13
    rcx = v10157;

    // 0x141cb83b2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9454;

    // 0x141cb83b6: mov r9, rsi
    r9 = v10202;

    // 0x141cb83c0: mov rcx, r9
    rcx = v10213;

    // 0x141cb83c7: mov rdi, r9
    rdi = v10213;

    // 0x141cb83db: mov r10, rsi
    r10 = v10202;

    // 0x141cb83de: mov r11, rsi
    r11 = v10202;

    // 0x141cb83e8: mov rcx, r10
    rcx = v10255;

    // 0x141cb83ef: mov rsi, r10
    rsi = v10255;

    // 0x141cb8411: mov r9, r11
    r9 = v10246;

    // 0x141cb841b: mov rcx, r9
    rcx = v10317;

    // 0x141cb8422: mov rax, r9
    rax = v10317;

    // 0x141cb8440: mov r9, r11
    r9 = v10246;

    // 0x141cb844a: mov rcx, r9
    rcx = v10375;

    // 0x141cb8451: mov r10, r9
    r10 = v10375;

    // 0x141cb84a8: mov r9, r11
    r9 = v10246;

    // 0x141cb84b2: mov rcx, r9
    rcx = v10495;

    // 0x141cb84b9: mov r10, r9
    r10 = v10495;

    // 0x141cb84e4: mov r14, rcx
    r14 = v10556;

    // 0x141cb84f5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8975;

    // 0x141cb84f9: mov r10, rdi
    r10 = v10578;

    // 0x141cb84fc: xor r10, r9
    r10 = v10576;

    // 0x141cb8503: mov rcx, r10
    rcx = v10589;

    // 0x141cb850a: mov rsi, r10
    rsi = v10589;

    // 0x141cb851e: mov r11, rdi
    r11 = v10578;

    // 0x141cb8521: mov r15, rdi
    r15 = v10578;

    // 0x141cb8524: xor r11, rdx
    r11 = v10618;

    // 0x141cb852b: mov rcx, r11
    rcx = v10631;

    // 0x141cb8532: mov rbx, r11
    rbx = v10631;

    // 0x141cb8564: mov r9, rdi
    r9 = v10578;

    // 0x141cb8567: xor r9, rdx
    r9 = v10698;

    // 0x141cb856e: mov rcx, r9
    rcx = v10709;

    // 0x141cb8575: mov r11, r9
    r11 = v10709;

    // 0x141cb859a: mov r8, qword ptr [rbp - 0x28]
    r8 = v8863;

    // 0x141cb85a1: mov rdi, r13
    rdi = v10175;

    // 0x141cb85b4: sub r9, rax
    r9 = v10793;

    // 0x141cb85b7: imul r9, rdx
    r9 = v10795;

    // 0x141cb85cb: mov r11, r15
    r11 = v10622;

    // 0x141cb85ce: xor r11, r10
    r11 = v10816;

    // 0x141cb85d5: mov rcx, r11
    rcx = v10827;

    // 0x141cb85dc: mov rbx, r11
    rbx = v10827;

    // 0x141cb860e: mov rbx, rdx
    rbx = v10897;

    // 0x141cb861f: mov rdi, r15
    rdi = v10622;

    // 0x141cb8622: xor rdi, rdx
    rdi = v10917;

    // 0x141cb8629: mov rcx, rdi
    rcx = v10928;

    // 0x141cb8630: mov r10, rdi
    r10 = v10928;

    // 0x141cb8644: add r9, rax
    r9 = v10803;

    // 0x141cb865b: add r13, r9
    r13 = v10975;

    // 0x141cb8668: mov rdi, r15
    rdi = v10622;

    // 0x141cb866b: xor rdi, rsi
    rdi = v11013;

    // 0x141cb8672: mov rcx, rdi
    rcx = v11024;

    // 0x141cb8679: mov rax, rdi
    rax = v11024;

    // 0x141cb868d: mov r9, r15
    r9 = v10622;

    // 0x141cb8690: xor r9, rdx
    r9 = v11053;

    // 0x141cb8697: mov rcx, r9
    rcx = v11064;

    // 0x141cb869e: mov r10, r9
    r10 = v11064;

    // 0x141cb86d0: mov rdi, r15
    rdi = v10622;

    // 0x141cb86d3: xor rdi, rdx
    rdi = v11131;

    // 0x141cb86da: mov rcx, rdi
    rcx = v11142;

    // 0x141cb86e1: mov r9, rdi
    r9 = v11142;

    // 0x141cb8705: mov r8, qword ptr [rbp - 0x20]
    r8 = v9705;

    // 0x141cb8720: imul rdi, rdx
    rdi = v11211;

    // 0x141cb8724: mov r14, rdi
    r14 = v11232;

    // 0x141cb8737: mov rsi, r15
    rsi = v10622;

    // 0x141cb873a: xor rsi, rdx
    rsi = v11247;

    // 0x141cb8741: mov rcx, rsi
    rcx = v11258;

    // 0x141cb8748: mov rdi, rsi
    rdi = v11258;

    // 0x141cb8776: mov r9, qword ptr [rcx + r12]
    r9 = v9380;

    // 0x141cb8787: mov rbx, rdx
    rbx = v11332;

    // 0x141cb8798: mov rsi, r15
    rsi = v10622;

    // 0x141cb879b: xor rsi, rdx
    rsi = v11352;

    // 0x141cb87a2: mov rcx, rsi
    rcx = v11363;

    // 0x141cb87a9: mov rdi, rsi
    rdi = v11363;

    // 0x141cb87da: mov rax, r9
    rax = v11324;

    // 0x141cb87e4: mov rcx, rax
    rcx = v11447;

    // 0x141cb87eb: mov rdx, rax
    rdx = v11447;

    // 0x141cb8802: mov r8, r9
    r8 = v11324;

    // 0x141cb8805: mov r15, r9
    r15 = v11324;

    // 0x141cb880f: mov rcx, r8
    rcx = v11496;

    // 0x141cb8816: mov rax, r8
    rax = v11496;

    // 0x141cb8838: mov rdi, r9
    rdi = v11324;

    // 0x141cb8842: mov rcx, rdi
    rcx = v11558;

    // 0x141cb8849: mov r8, rdi
    r8 = v11558;

    // 0x141cb887b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8863;

    // 0x141cb8881: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9216;

    // 0x141cb8888: mov r8, r14
    r8 = v11236;

    // 0x141cb8892: lea rdi, [r14 + r10]
    rdi = v11236;

    // 0x141cb8896: mov r11, r10
    r11 = v11623;

    // 0x141cb88dd: mov rdi, r9
    rdi = v11324;

    // 0x141cb88e7: mov rcx, rdi
    rcx = v11746;

    // 0x141cb88ee: mov rbx, rdi
    rbx = v11746;

    // 0x141cb891d: mov r9, rsi
    r9 = v11809;

    // 0x141cb892e: mov rsi, r15
    rsi = v11487;

    // 0x141cb8938: mov rcx, rsi
    rcx = v11840;

    // 0x141cb893f: mov rdi, rsi
    rdi = v11840;

    // 0x141cb895a: mov rax, rdi
    rax = v11880;

    // 0x141cb8963: sub rax, r11
    rax = v11908;

    // 0x141cb8966: sub rax, r14
    rax = v11916;

    // 0x141cb897e: add r10, r15
    r10 = v11679;

    // 0x141cb8998: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8848;

    // 0x141cb899c: mov rax, rsi
    rax = v11968;

    // 0x141cb899f: xor rax, rdi
    rax = t108;

    // 0x141cb89a2: imul rax, rdi
    rax = t109;

    // 0x141cb89a6: mov rcx, rax
    rcx = v11979;

    // 0x141cb89a9: shr rcx, 0x3c
    rcx = t110;

    // 0x141cb89ad: mov r10, rax
    r10 = v11979;

    // 0x141cb89b0: shr r10, 0x20
    r10 = t111;

    // 0x141cb89b4: shr r10, cl
    r10 = t112;

    // 0x141cb89b7: xor r10, rax
    r10 = t113;

    // 0x141cb89c4: mov rax, rsi
    rax = v11968;

    // 0x141cb89c7: xor rax, r12
    rax = t114;

    // 0x141cb89ca: imul rax, r12
    rax = t115;

    // 0x141cb89ce: mov rcx, rax
    rcx = v12026;

    // 0x141cb89d1: shr rcx, 0x3c
    rcx = t116;

    // 0x141cb89d5: mov rdx, rax
    rdx = v12026;

    // 0x141cb89d8: shr rdx, 0x20
    rdx = t117;

    // 0x141cb89dc: shr rdx, cl
    rdx = t118;

    // 0x141cb89df: imul r10, rdi
    r10 = t119;

    // 0x141cb89e3: xor rdx, rax
    rdx = t120;

    // 0x141cb89e6: imul rdx, r12
    rdx = t121;

    // 0x141cb89ea: xor r10, rdx
    r10 = t122;

    // 0x141cb89f7: mov rdi, rsi
    rdi = v11968;

    // 0x141cb89fa: xor rdi, rax
    rdi = t123;

    // 0x141cb89fd: imul rdi, rax
    rdi = t124;

    // 0x141cb8a01: mov rcx, rdi
    rcx = v12088;

    // 0x141cb8a04: shr rcx, 0x3c
    rcx = t125;

    // 0x141cb8a08: mov r12, rdi
    r12 = v12088;

    // 0x141cb8a0b: shr r12, 0x20
    r12 = t126;

    // 0x141cb8a0f: shr r12, cl
    r12 = t127;

    // 0x141cb8a1c: xor rcx, r10
    rcx = t128;

    // 0x141cb8a1f: xor r12, rdi
    r12 = t129;

    // 0x141cb8a22: imul r12, rax
    r12 = t130;

    // 0x141cb8a26: xor r12, rdx
    r12 = t131;

    // 0x141cb8a33: xor rdi, r12
    rdi = t132;

    // 0x141cb8a36: or rdi, rcx
    rdi = t133;

    // 0x141cb8a43: mov r10, rsi
    r10 = v11968;

    // 0x141cb8a46: xor r10, rax
    r10 = t134;

    // 0x141cb8a49: imul r10, rax
    r10 = t135;

    // 0x141cb8a4d: mov rcx, r10
    rcx = v12171;

    // 0x141cb8a50: shr rcx, 0x3c
    rcx = t136;

    // 0x141cb8a54: mov r12, r10
    r12 = v12171;

    // 0x141cb8a57: shr r12, 0x20
    r12 = t137;

    // 0x141cb8a5b: shr r12, cl
    r12 = t138;

    // 0x141cb8a5e: xor r12, r10
    r12 = t139;

    // 0x141cb8a61: imul r12, rax
    r12 = t140;

    // 0x141cb8a65: xor r12, rdx
    r12 = t141;

    // 0x141cb8a72: xor rax, r12
    rax = t142;

    // 0x141cb8a75: mov r10, qword ptr [rbp - 0x40]
    r10 = v9273;

    // 0x141cb8a7c: mov r12, qword ptr [rbp - 0x28]
    r12 = v8863;

    // 0x141cb8a90: or rax, rdi
    rax = t143;

    // 0x141cb8a93: sete cl
    rcx = t144;

    // 0x141cb8a96: mov rbx, rcx
    rbx = v12271;

    // 0x141cb8aa3: xor rsi, r8
    rsi = t145;

    // 0x141cb8aa6: imul rsi, r8
    rsi = t146;

    // 0x141cb8aaa: mov rcx, rsi
    rcx = v12284;

    // 0x141cb8aad: shr rcx, 0x3c
    rcx = t147;

    // 0x141cb8ab1: mov rdi, rsi
    rdi = v12284;

    // 0x141cb8ab4: shr rdi, 0x20
    rdi = t148;

    // 0x141cb8ab8: shr rdi, cl
    rdi = t149;

    // 0x141cb8abe: xor rdi, rsi
    rdi = t150;

    // 0x141cb8ac1: imul rdi, r8
    rdi = t151;

    // 0x141cb8ac5: xor rdi, rdx
    rdi = t152;

    // 0x141cb8acc: sub rdi, r13
    rdi = t153;

    // 0x141cb8acf: sub rdi, qword ptr [rbp - 0x90]
    rdi = t154;

    // 0x141cb8ad6: sub rdi, qword ptr [rbp - 0x88]
    rdi = v12357;

    // 0x141cb8add: sub rdi, r14
    rdi = v12365;

    // 0x141cb8ae0: sub rdi, r11
    rdi = v12373;

    // 0x141cb8ae3: sub rdi, r9
    rdi = v12381;

    // 0x141cb8af0: add rcx, rdi
    rcx = t155;

    // 0x141cb8afe: add r13, r15
    r13 = v12415;

    // 0x141cb8b01: add r13, r9
    r13 = v12423;

    // 0x141cb8b0f: add r13, rcx
    r13 = v12431;

    // 0x141cb8b12: mov r11, r13
    r11 = v12454;

    // 0x141cb8b15: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10897;

    // 0x141cb8b19: or rdx, qword ptr [rbp - 0x38]
    rdx = v10775;

    // 0x141cb8b21: mov rsi, r12
    rsi = v12231;

    // 0x141cb8b2c: mov r10, qword ptr [rbp - 0x58]
    r10 = v9454;

    // 0x141cb8b33: mov r15, qword ptr [rbp - 0x48]
    r15 = v8835;

    // 0x141cb8b37: mov r8, r15
    r8 = v12512;

    // 0x141cb8b3a: sub r8, r10
    r8 = t156;

    // 0x141cb8b3d: mov rax, qword ptr [rbp - 0x70]
    rax = v10556;

    // 0x141cb8b59: sub rcx, rax
    rcx = v12547;

    // 0x141cb8b69: mov rcx, qword ptr [rbp - 8]
    rcx = v11219;

    // 0x141cb8b6d: or rcx, qword ptr [rbp - 0x30]
    rcx = v12573;

    // 0x141cb8b75: sub r8, rax
    r8 = v12516;

    // 0x141cb8b78: add rax, r10
    rax = v12505;

    // 0x141cb8b7b: imul rsi, rdx
    rsi = v12565;

    // 0x141cb8b82: sub r8, rsi
    r8 = t157;

    // 0x141cb8b85: mov rsi, rbx
    rsi = v12313;

    // 0x141cb8b88: or rsi, qword ptr [rbp - 0x18]
    rsi = v12240;

    // 0x141cb8b90: or rsi, qword ptr [rbp - 0x20]
    rsi = v11691;

    // 0x141cb8b94: mov r9, rsi
    r9 = v12649;

    // 0x141cb8b97: or r9, rcx
    r9 = v12575;

    // 0x141cb8b9a: mov rcx, r9
    rcx = v12658;

    // 0x141cb8b9d: or rcx, qword ptr [rbp - 0x68]
    rcx = v12665;

    // 0x141cb8ba5: imul r8, rcx
    r8 = v12621;

    // 0x141cb8ba9: add r8, rax
    r8 = t158;

    // 0x141cb8bb6: mov rdx, r15
    rdx = v12512;

    // 0x141cb8bb9: mov rax, r15
    rax = v12512;

    // 0x141cb8bbc: and rax, rcx
    rax = t159;

    // 0x141cb8bbf: add rax, rax
    rax = t160;

    // 0x141cb8bc2: add rcx, r15
    rcx = t161;

    // 0x141cb8bc5: mov rdi, rcx
    rdi = v12718;

    // 0x141cb8bc8: sub rcx, rax
    rcx = t162;

    // 0x141cb8bd5: mov r14, r15
    r14 = v12512;

    // 0x141cb8bd8: and r14, rbx
    r14 = t163;

    // 0x141cb8bdb: and rdi, rbx
    rdi = t164;

    // 0x141cb8bde: mov rax, r15
    rax = v12512;

    // 0x141cb8be1: shr rax, 0x22
    rax = t165;

    // 0x141cb8be5: shr rdx, 0x21
    rdx = t166;

    // 0x141cb8be9: and edx, 0x22e6da74
    rdx = t167;

    // 0x141cb8bef: and rcx, rbx
    rcx = t168;

    // 0x141cb8bf8: seta r12b
    r12 = t169;

    // 0x141cb8c06: mov r13, qword ptr [rbp - 0xc0]
    r13 = v9764;

    // 0x141cb8c0d: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v10181;

    // 0x141cb8c18: or r12d, edx
    r12 = t170;

    // 0x141cb8c34: mov r15, qword ptr [rbp - 0xd8]
    r15 = v8717;

    // 0x141cb8c3e: adc eax, 0
    rax = t171;

    // 0x141cb8c45: sub eax, r12d
    rax = t172;

    // 0x141cb8c48: add eax, 0x31736d3a
    rax = t173;

    // 0x141cb8c4d: shl rax, 0x22
    rax = t174;

    // 0x141cb8c51: or rax, rcx
    rax = t175;

    // 0x141cb8c54: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8848;

    // 0x141cb8c58: sub rcx, rax
    rcx = t176;

    // 0x141cb8c5b: mov r14, qword ptr [rbp - 0x10]
    r14 = v12466;

    // 0x141cb8c62: mov r12, qword ptr [rbp - 0x70]
    r12 = v10556;

    // 0x141cb8c66: or r9, r12
    r9 = v12927;

    // 0x141cb8c69: mov r11, qword ptr [rbp - 0x68]
    r11 = v11809;

    // 0x141cb8c6d: or r9, r11
    r9 = v12936;

    // 0x141cb8c70: imul rcx, r9
    rcx = v12917;

    // 0x141cb8c74: add rcx, rax
    rcx = t177;

    // 0x141cb8c7b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8861;

    // 0x141cb8c82: mov rax, qword ptr [rbp - 0xe0]
    rax = v9076;

    // 0x141cb8c89: sub rcx, rax
    rcx = t178;

    // 0x141cb8c8c: mov r8, qword ptr [rbp - 0xf8]
    r8 = v9001;

    // 0x141cb8ca0: add rcx, rdx
    rcx = t179;

    // 0x141cb8ca3: mov rax, r14
    rax = v12925;

    // 0x141cb8ca6: mov r13, r14
    r13 = v12925;

    // 0x141cb8ca9: or rax, r12
    rax = v13007;

    // 0x141cb8cac: imul rax, rcx
    rax = v12999;

    // 0x141cb8cb0: sub r8, rax
    r8 = t180;

    // 0x141cb8cb3: add r8, rdx
    r8 = t181;

    // 0x141cb8cb6: imul r8, qword ptr [rbp - 8]
    r8 = v13030;

    // 0x141cb8cbb: or rsi, r11
    rsi = v12943;

    // 0x141cb8cbe: sub rcx, rax
    rcx = t182;

    // 0x141cb8cc1: sub rcx, r8
    rcx = t183;

    // 0x141cb8cc8: add rax, qword ptr [rbp - 0xe8]
    rax = t184;

    // 0x141cb8ccf: add rax, r8
    rax = t185;

    // 0x141cb8cd2: add rax, rcx
    rax = v13077;

    // 0x141cb8cdc: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9454;

    // 0x141cb8ce0: mov rax, rdx
    rax = v13104;

    // 0x141cb8d0e: mov rax, rdx
    rax = v13104;

    // 0x141cb8d24: mov rax, qword ptr [rbp - 0x100]
    rax = v8962;

    // 0x141cb8d2b: sub rax, r14
    rax = t186;

    // 0x141cb8d2e: imul rax, r9
    rax = v13211;

    // 0x141cb8d32: add rax, r14
    rax = t187;

    // 0x141cb8d3c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8975;

    // 0x141cb8d43: mov rax, r12
    rax = v12934;

    // 0x141cb8d4a: add r10, rax
    r10 = v12505;

    // 0x141cb8d4d: sub rcx, rax
    rcx = v13244;

    // 0x141cb8d50: mov rax, qword ptr [rbp - 0xc8]
    rax = v10119;

    // 0x141cb8d5a: imul rax, r13
    rax = v13276;

    // 0x141cb8d64: mov rbx, qword ptr [rbp - 0x30]
    rbx = v12667;

    // 0x141cb8d68: imul rcx, rbx
    rcx = v13296;

    // 0x141cb8d76: mov rax, r12
    rax = v12934;

    // 0x141cb8d8b: mov r8, qword ptr [rbp - 0x108]
    r8 = v8988;

    // 0x141cb8d92: mov r9, qword ptr [rbp - 0xa8]
    r9 = v11324;

    // 0x141cb8d99: sub r8, r9
    r8 = t188;

    // 0x141cb8daa: mov r10, qword ptr [rbp - 0x28]
    r10 = v8863;

    // 0x141cb8db4: sub rdx, rax
    rdx = v13368;

    // 0x141cb8dc4: sub r8, rax
    r8 = v13345;

    // 0x141cb8dc7: add rax, r9
    rax = v13343;

    // 0x141cb8dca: imul rsi, r13
    rsi = v13386;

    // 0x141cb8dd1: sub r8, rsi
    r8 = t189;

    // 0x141cb8dd4: imul r8, rbx
    r8 = v13422;

    // 0x141cb8dd8: add r8, rax
    r8 = t190;

    // 0x141cb8def: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11691;

    // 0x141cb8df3: or rbx, r11
    rbx = v12943;

    // 0x141cb8e07: sub rdx, rax
    rdx = v13478;

    // 0x141cb8e21: add rdx, rax
    rdx = v13503;

    // 0x141cb8e24: mov r12, qword ptr [rbp - 0x38]
    r12 = v12631;

    // 0x141cb8e2c: add rdx, rsi
    rdx = v13505;

    // 0x141cb8e43: mov r9, qword ptr [rbp - 0x80]
    r9 = v8822;

    // 0x141cb8e4a: mov r10, qword ptr [rbp - 0xd0]
    r10 = v10440;

    // 0x141cb8e65: mov r14, qword ptr [rbp - 0x60]
    r14 = v8929;

    // 0x141cb8e69: mov rax, r14
    rax = v13581;

    // 0x141cb8e6f: mov rsi, rax
    rsi = v13585;

    // 0x141cb8e72: sub rsi, rdx
    rsi = v13593;

    // 0x141cb8e87: add rax, qword ptr [rbp - 0x40]
    rax = t191;

    // 0x141cb8e8b: sub rax, rdx
    rax = v13617;

    // 0x141cb8e8e: sub rax, r8
    rax = v13625;

    // 0x141cb8e9b: add rsi, rax
    rsi = t192;

    // 0x141cb8ea6: mov rax, r10
    rax = v13557;

    // 0x141cb8eac: add rax, rdx
    rax = v13657;

    // 0x141cb8eaf: add rax, r8
    rax = v13665;

    // 0x141cb8eb2: mov rdx, rax
    rdx = v13673;

    // 0x141cb8ec2: add rax, rsi
    rax = v13685;

    // 0x141cb8ee1: mov rsi, r9
    rsi = v13547;

    // 0x141cb8ef4: add rdx, rax
    rdx = v13738;

    // 0x141cb8f08: add rax, rcx
    rax = v13765;

    // 0x141cb8f0b: imul rax, r13
    rax = v13767;

    // 0x141cb8f1f: imul rdx, qword ptr [rbp - 8]
    rdx = v13789;

    // 0x141cb8f38: sub rcx, rsi
    rcx = v13801;

    // 0x141cb8f4c: add rdi, r14
    rdi = v13581;

    // 0x141cb8f55: add rdi, rsi
    rdi = v13861;

    // 0x141cb8f58: add rdi, r8
    rdi = v13869;

    // 0x141cb8f6c: mov r12, r15
    r12 = v12850;

    // 0x141cb8f76: pop rbp
    rbp = v7896;

    // 0x140426e0f: mov rsp, r12
    rsp = v13903;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12689;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12956;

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
    rsi = v13085;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13223;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13310;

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
    rdx = v13434;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140426e1f: ret
    rsp = 0x7fff001ff060;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t193;
    *(uint8_t*)0x7fff001fee4e = t194;
    *(uint8_t*)0x7fff001fee4d = t195;
    *(uint8_t*)0x7fff001fee4c = t196;
    *(uint8_t*)0x7fff001fee4b = t197;
    *(uint8_t*)0x7fff001fee4a = t198;
    *(uint8_t*)0x7fff001fee49 = t199;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t200;
    *(uint8_t*)0x7fff001fee76 = t201;
    *(uint8_t*)0x7fff001fee75 = t202;
    *(uint8_t*)0x7fff001fee74 = t203;
    *(uint8_t*)0x7fff001fee73 = t204;
    *(uint8_t*)0x7fff001fee72 = t205;
    *(uint8_t*)0x7fff001fee71 = t206;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t207;
    *(uint8_t*)0x7fff001fee96 = t208;
    *(uint8_t*)0x7fff001fee95 = t209;
    *(uint8_t*)0x7fff001fee94 = t210;
    *(uint8_t*)0x7fff001fee93 = t211;
    *(uint8_t*)0x7fff001fee92 = t212;
    *(uint8_t*)0x7fff001fee91 = t213;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t214;
    *(uint8_t*)0x7fff001feece = t215;
    *(uint8_t*)0x7fff001feecd = t216;
    *(uint8_t*)0x7fff001feecc = t217;
    *(uint8_t*)0x7fff001feecb = t218;
    *(uint8_t*)0x7fff001feeca = t219;
    *(uint8_t*)0x7fff001feec9 = t220;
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
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t228;
    *(uint8_t*)0x7fff001fef2e = t229;
    *(uint8_t*)0x7fff001fef2d = t230;
    *(uint8_t*)0x7fff001fef2c = t231;
    *(uint8_t*)0x7fff001fef2b = t232;
    *(uint8_t*)0x7fff001fef2a = t233;
    *(uint8_t*)0x7fff001fef29 = t234;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t235;
    *(uint8_t*)0x7fff001fef3e = t236;
    *(uint8_t*)0x7fff001fef3d = t237;
    *(uint8_t*)0x7fff001fef3c = t238;
    *(uint8_t*)0x7fff001fef3b = t239;
    *(uint8_t*)0x7fff001fef3a = t240;
    *(uint8_t*)0x7fff001fef39 = t241;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t242;
    *(uint8_t*)0x7fff001fef46 = t243;
    *(uint8_t*)0x7fff001fef45 = t244;
    *(uint8_t*)0x7fff001fef44 = t245;
    *(uint8_t*)0x7fff001fef43 = t246;
    *(uint8_t*)0x7fff001fef42 = t247;
    *(uint8_t*)0x7fff001fef41 = t248;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t256;
    *(uint8_t*)0x7fff001fef96 = t257;
    *(uint8_t*)0x7fff001fef95 = t258;
    *(uint8_t*)0x7fff001fef94 = t259;
    *(uint8_t*)0x7fff001fef93 = t260;
    *(uint8_t*)0x7fff001fef92 = t261;
    *(uint8_t*)0x7fff001fef91 = t262;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t263;
    *(uint8_t*)0x7fff001fef9e = t264;
    *(uint8_t*)0x7fff001fef9d = t265;
    *(uint8_t*)0x7fff001fef9c = t266;
    *(uint8_t*)0x7fff001fef9b = t267;
    *(uint8_t*)0x7fff001fef9a = t268;
    *(uint8_t*)0x7fff001fef99 = t269;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t270;
    *(uint8_t*)0x7fff001fefb6 = t271;
    *(uint8_t*)0x7fff001fefb5 = t272;
    *(uint8_t*)0x7fff001fefb4 = t273;
    *(uint8_t*)0x7fff001fefb3 = t274;
    *(uint8_t*)0x7fff001fefb2 = t275;
    *(uint8_t*)0x7fff001fefb1 = t276;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403bd251: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421aebd1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421aebdf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1421aebf4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141cb7f43: push rbp
    *(uint8_t*)0x7fff001fee37 = t249;
    *(uint8_t*)0x7fff001fee36 = t250;
    *(uint8_t*)0x7fff001fee35 = t251;
    *(uint8_t*)0x7fff001fee34 = t252;
    *(uint8_t*)0x7fff001fee33 = t253;
    *(uint8_t*)0x7fff001fee32 = t254;
    *(uint8_t*)0x7fff001fee31 = t255;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cb7f52: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x141cb7f5b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t277;
    *(uint8_t*)0x7fff001fedee = t278;
    *(uint8_t*)0x7fff001feded = t279;
    *(uint8_t*)0x7fff001fedec = t280;
    *(uint8_t*)0x7fff001fedeb = t281;
    *(uint8_t*)0x7fff001fedea = t282;
    *(uint8_t*)0x7fff001fede9 = t283;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x141cb7f64: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t284;
    *(uint8_t*)0x7fff001fedbe = t285;
    *(uint8_t*)0x7fff001fedbd = t286;
    *(uint8_t*)0x7fff001fedbc = t287;
    *(uint8_t*)0x7fff001fedbb = t288;
    *(uint8_t*)0x7fff001fedba = t289;
    *(uint8_t*)0x7fff001fedb9 = t290;
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x141cb7f91: cmp r14, rax
    *(bytes<0>*)<sym> = 0x532f310bb4fb6afe;

    // 0x141cb7fd1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2878;

    // 0x141cb7fe0: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t291;
    *(uint8_t*)0x7fff001fed36 = t292;
    *(uint8_t*)0x7fff001fed35 = t293;
    *(uint8_t*)0x7fff001fed34 = t294;
    *(uint8_t*)0x7fff001fed33 = t295;
    *(uint8_t*)0x7fff001fed32 = t296;
    *(uint8_t*)0x7fff001fed31 = t297;
    *(uint64_t*)0x7fff001fed30 = v2945;

    // 0x141cb7fef: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2958;

    // 0x141cb7ffb: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t298;
    *(uint8_t*)0x7fff001fed2e = t299;
    *(uint8_t*)0x7fff001fed2d = t300;
    *(uint8_t*)0x7fff001fed2c = t301;
    *(uint8_t*)0x7fff001fed2b = t302;
    *(uint8_t*)0x7fff001fed2a = t303;
    *(uint8_t*)0x7fff001fed29 = t304;
    *(uint64_t*)0x7fff001fed28 = v2971;

    // 0x141cb800a: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x28;
    *(uint8_t*)0x7fff001fed3e = 0x51;
    *(uint8_t*)0x7fff001fed3d = 0x72;
    *(uint8_t*)0x7fff001fed3c = 0x76;
    *(uint8_t*)0x7fff001fed3b = 0xae;
    *(uint8_t*)0x7fff001fed3a = 0x46;
    *(uint8_t*)0x7fff001fed39 = 0xb7;
    *(uint64_t*)0x7fff001fed38 = v2984;

    // 0x141cb801b: mov qword ptr [r8 + rdx], r13
    *(uint8_t*)0x7fff001fed27 = t305;
    *(uint8_t*)0x7fff001fed26 = t306;
    *(uint8_t*)0x7fff001fed25 = t307;
    *(uint8_t*)0x7fff001fed24 = t308;
    *(uint8_t*)0x7fff001fed23 = t309;
    *(uint8_t*)0x7fff001fed22 = t310;
    *(uint8_t*)0x7fff001fed21 = t311;
    *(uint64_t*)0x7fff001fed20 = v2844;

    // 0x141cb801f: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t305;
    *(uint8_t*)0x7fff001fed46 = t306;
    *(uint8_t*)0x7fff001fed45 = t307;
    *(uint8_t*)0x7fff001fed44 = t308;
    *(uint8_t*)0x7fff001fed43 = t309;
    *(uint8_t*)0x7fff001fed42 = t310;
    *(uint8_t*)0x7fff001fed41 = t311;
    *(uint64_t*)0x7fff001fed40 = v2844;

    // 0x141cb8066: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2876;

    // 0x141cb807e: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x7a;
    *(uint8_t*)0x7fff001fed56 = 0x57;
    *(uint8_t*)0x7fff001fed55 = 0x82;
    *(uint8_t*)0x7fff001fed54 = 0xf6;
    *(uint8_t*)0x7fff001fed53 = 0xcd;
    *(uint8_t*)0x7fff001fed52 = 0x9d;
    *(uint8_t*)0x7fff001fed51 = 0xd;
    *(uint64_t*)0x7fff001fed50 = v3059;

    // 0x141cb8085: mov qword ptr [rdx + r15], r8
    *(uint64_t*)0x7fff001fed20 = v3032;

    // 0x141cb8089: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x93;
    *(uint8_t*)0x7fff001fed4e = 0x23;
    *(uint8_t*)0x7fff001fed4d = 0x4c;
    *(uint8_t*)0x7fff001fed4c = 0x8c;
    *(uint8_t*)0x7fff001fed4b = 0xb6;
    *(uint8_t*)0x7fff001fed4a = 0x5a;
    *(uint8_t*)0x7fff001fed49 = 0x21;
    *(uint64_t*)0x7fff001fed48 = v3096;

    // 0x141cb80c6: cmp r14, r10
    *(bytes<0>*)<sym> = 0x2c5d0ac5f98993b2;

    // 0x141cb80ec: cmp r14, r11
    *(bytes<0>*)<sym> = 0xe78b83b3fa7ab8c8;

    // 0x141cb8106: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3256;

    // 0x141cb812e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3199;

    // 0x141cb813f: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3363;

    // 0x141cb817f: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3437;

    // 0x141cb8183: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141cb81be: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v2912;

    // 0x141cb8239: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x392bdf4f4fead08c;

    // 0x141cb823c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x141cb8243: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3688;

    // 0x141cb8267: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3747;

    // 0x141cb832a: cmp r10, rdx
    *(bytes<0>*)<sym> = v3821;

    // 0x141cb8331: cmp rcx, rdx
    *(bytes<0>*)<sym> = v3852;

    // 0x141cb834e: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cb8357: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cb836b: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x3b;
    *(uint8_t*)0x7fff001fed6e = 0xf1;
    *(uint8_t*)0x7fff001fed6d = 0xe0;
    *(uint8_t*)0x7fff001fed6c = 0xa5;
    *(uint8_t*)0x7fff001fed6b = 0x1d;
    *(uint8_t*)0x7fff001fed6a = 0x6d;
    *(uint8_t*)0x7fff001fed69 = 0x27;
    *(uint64_t*)0x7fff001fed68 = v4102;

    // 0x141cb83a1: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4164;

    // 0x141cb8482: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xc5;
    *(uint8_t*)0x7fff001fed66 = 0x16;
    *(uint8_t*)0x7fff001fed65 = 0xf;
    *(uint8_t*)0x7fff001fed64 = 0x2f;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0x70;
    *(uint8_t*)0x7fff001fed61 = 0x7d;
    *(uint64_t*)0x7fff001fed60 = v4423;

    // 0x141cb84d7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x589a3ff04bab852d;

    // 0x141cb84e7: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4539;

    // 0x141cb85a6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4758;

    // 0x141cb85fd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x92d97632e8903c8c;

    // 0x141cb8611: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4880;

    // 0x141cb871c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5202;

    // 0x141cb8769: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x115edeb88bf06ffb;

    // 0x141cb878a: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5315;

    // 0x141cb888b: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v5219;

    // 0x141cb8899: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v5606;

    // 0x141cb88a0: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v5636;

    // 0x141cb88bb: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5674;

    // 0x141cb88d6: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v5307;

    // 0x141cb890c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6eba7ef8f380bc08;

    // 0x141cb8920: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5792;

    // 0x141cb8953: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v5863;

    // 0x141cb8a86: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6223;

    // 0x141cb8ac8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t312;
    *(uint8_t*)0x7fff001fedf6 = t313;
    *(uint8_t*)0x7fff001fedf5 = t314;
    *(uint8_t*)0x7fff001fedf4 = t315;
    *(uint8_t*)0x7fff001fedf3 = t316;
    *(uint8_t*)0x7fff001fedf2 = t317;
    *(uint8_t*)0x7fff001fedf1 = t318;
    *(uint64_t*)0x7fff001fedf0 = v6314;

    // 0x141cb8b08: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v6296;

    // 0x141cb8b1d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6449;

    // 0x141cb8b71: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6558;

    // 0x141cb8b8c: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6614;

    // 0x141cb8ba1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6650;

    // 0x141cb8be9: and edx, 0x22e6da74
    *(bytes<0>*)<sym> = t319;

    // 0x141cb8bf5: cmp rcx, rdi
    *(bytes<0>*)<sym> = t320;

    // 0x141cb8c14: mov qword ptr [r15 + r13], rbx
    *(uint8_t*)0x7fff001fed27 = 0x3b;
    *(uint8_t*)0x7fff001fed26 = 0xf1;
    *(uint8_t*)0x7fff001fed25 = 0xe0;
    *(uint8_t*)0x7fff001fed24 = 0xa5;
    *(uint8_t*)0x7fff001fed23 = 0x1d;
    *(uint8_t*)0x7fff001fed22 = 0x6d;
    *(uint8_t*)0x7fff001fed21 = 0x27;
    *(uint64_t*)0x7fff001fed20 = v6789;

    // 0x141cb8c18: or r12d, edx
    *(bytes<0>*)<sym> = t321;

    // 0x141cb8c1b: cmp rdi, r14
    *(bytes<0>*)<sym> = t322;

    // 0x141cb8c30: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6820;

    // 0x141cb8c3b: mov qword ptr [r15], rdx
    *(uint64_t*)0x7fff001fee40 = v6820;

    // 0x141cb8c3e: adc eax, 0
    *(bytes<0>*)<sym> = t323;

    // 0x141cb8c41: mov qword ptr [r15 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t324;
    *(uint8_t*)0x7fff001fee4e = t325;
    *(uint8_t*)0x7fff001fee4d = t326;
    *(uint8_t*)0x7fff001fee4c = t327;
    *(uint8_t*)0x7fff001fee4b = t328;
    *(uint8_t*)0x7fff001fee4a = t329;
    *(uint8_t*)0x7fff001fee49 = t330;
    *(uint64_t*)0x7fff001fee48 = v6672;

    // 0x141cb8c45: sub eax, r12d
    *(bytes<0>*)<sym> = t331;

    // 0x141cb8c48: add eax, 0x31736d3a
    *(bytes<0>*)<sym> = t332;

    // 0x141cb8c77: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t333;
    *(uint8_t*)0x7fff001fee76 = t334;
    *(uint8_t*)0x7fff001fee75 = t335;
    *(uint8_t*)0x7fff001fee74 = t336;
    *(uint8_t*)0x7fff001fee73 = t337;
    *(uint8_t*)0x7fff001fee72 = t338;
    *(uint8_t*)0x7fff001fee71 = t339;
    *(uint64_t*)0x7fff001fee70 = v6939;

    // 0x141cb8cd5: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t340;
    *(uint8_t*)0x7fff001feece = t341;
    *(uint8_t*)0x7fff001feecd = t342;
    *(uint8_t*)0x7fff001feecc = t343;
    *(uint8_t*)0x7fff001feecb = t344;
    *(uint8_t*)0x7fff001feeca = t345;
    *(uint8_t*)0x7fff001feec9 = t346;
    *(uint64_t*)0x7fff001feec8 = v7068;

    // 0x141cb8d04: cmp r8, rbx
    *(bytes<0>*)<sym> = 0xffffffffd4ab6876;

    // 0x141cb8d14: cmp r8, rax
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141cb8d35: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t347;
    *(uint8_t*)0x7fff001fef2e = t348;
    *(uint8_t*)0x7fff001fef2d = t349;
    *(uint8_t*)0x7fff001fef2c = t350;
    *(uint8_t*)0x7fff001fef2b = t351;
    *(uint8_t*)0x7fff001fef2a = t352;
    *(uint8_t*)0x7fff001fef29 = t353;
    *(uint64_t*)0x7fff001fef28 = v7206;

    // 0x141cb8d6f: mov qword ptr [r15 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7293;

    // 0x141cb8ddb: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t354;
    *(uint8_t*)0x7fff001fefb6 = t355;
    *(uint8_t*)0x7fff001fefb5 = t356;
    *(uint8_t*)0x7fff001fefb4 = t357;
    *(uint8_t*)0x7fff001fefb3 = t358;
    *(uint8_t*)0x7fff001fefb2 = t359;
    *(uint8_t*)0x7fff001fefb1 = t360;
    *(uint64_t*)0x7fff001fefb0 = v7417;

    // 0x141cb8e2f: mov qword ptr [r15 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7502;

    // 0x141cb8ec5: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7676;

    // 0x141cb8ef7: mov qword ptr [r15 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7729;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v7900;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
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
    *(bytes<0>*)<sym> = t361;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v7426;
    *(uint8_t*)0x7fff001ff00e = v7427;
    *(uint8_t*)0x7fff001ff00d = v7428;
    *(uint8_t*)0x7fff001ff00c = v7429;
    *(uint8_t*)0x7fff001ff00b = v7430;
    *(uint8_t*)0x7fff001ff00a = v7431;
    *(uint8_t*)0x7fff001ff009 = v7432;
    *(uint128_t*)0x7fff001ff008 = v7986;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t362;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v8047;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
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
    *(bytes<0>*)<sym> = t363;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v8138;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t364;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v8199;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t365;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v7302;
    *(uint8_t*)0x7fff001fef8e = v7303;
    *(uint8_t*)0x7fff001fef8d = v7304;
    *(uint8_t*)0x7fff001fef8c = v7305;
    *(uint8_t*)0x7fff001fef8b = v7306;
    *(uint8_t*)0x7fff001fef8a = v7307;
    *(uint8_t*)0x7fff001fef89 = v7308;
    *(uint128_t*)0x7fff001fef88 = v8230;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t366;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v7215;
    *(uint8_t*)0x7fff001fef86 = v7216;
    *(uint8_t*)0x7fff001fef85 = v7217;
    *(uint8_t*)0x7fff001fef84 = v7218;
    *(uint8_t*)0x7fff001fef83 = v7219;
    *(uint8_t*)0x7fff001fef82 = v7220;
    *(uint8_t*)0x7fff001fef81 = v7221;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v8261;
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
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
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
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t367;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v7077;
    *(uint8_t*)0x7fff001fef26 = v7078;
    *(uint8_t*)0x7fff001fef25 = v7079;
    *(uint8_t*)0x7fff001fef24 = v7080;
    *(uint8_t*)0x7fff001fef23 = v7081;
    *(uint8_t*)0x7fff001fef22 = v7082;
    *(uint8_t*)0x7fff001fef21 = v7083;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v8442;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t368;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v8533;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t369;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v6948;
    *(uint8_t*)0x7fff001feece = v6949;
    *(uint8_t*)0x7fff001feecd = v6950;
    *(uint8_t*)0x7fff001feecc = v6951;
    *(uint8_t*)0x7fff001feecb = v6952;
    *(uint8_t*)0x7fff001feeca = v6953;
    *(uint8_t*)0x7fff001feec9 = v6954;
    *(uint128_t*)0x7fff001feec8 = v8594;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t370;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v6856;
    *(uint8_t*)0x7fff001feea6 = v6857;
    *(uint8_t*)0x7fff001feea5 = v6858;
    *(uint8_t*)0x7fff001feea4 = v6859;
    *(uint8_t*)0x7fff001feea3 = v6860;
    *(uint8_t*)0x7fff001feea2 = v6861;
    *(uint8_t*)0x7fff001feea1 = v6862;
    *(uint8_t*)0x7fff001fee9f = v6836;
    *(uint8_t*)0x7fff001fee9e = v6837;
    *(uint8_t*)0x7fff001fee9d = v6838;
    *(uint8_t*)0x7fff001fee9c = v6839;
    *(uint8_t*)0x7fff001fee9b = v6840;
    *(uint8_t*)0x7fff001fee9a = v6841;
    *(uint8_t*)0x7fff001fee99 = v6842;
    *(uint128_t*)0x7fff001fee98 = v8685;

    // 0x1413106d5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee98 = v8740;

    // 0x1413106e6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff038 = v8761;

    // 0x141cb7f43: push rbp
    *(uint8_t*)0x7fff001fee87 = t371;
    *(uint8_t*)0x7fff001fee86 = t372;
    *(uint8_t*)0x7fff001fee85 = t373;
    *(uint8_t*)0x7fff001fee84 = t374;
    *(uint8_t*)0x7fff001fee83 = t375;
    *(uint8_t*)0x7fff001fee82 = t376;
    *(uint8_t*)0x7fff001fee81 = t377;
    *(uint64_t*)0x7fff001fee80 = v7896;

    // 0x141cb7f52: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee07 = 0x1a;
    *(uint8_t*)0x7fff001fee06 = 0x6b;
    *(uint8_t*)0x7fff001fee05 = 0x97;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xf;
    *(uint8_t*)0x7fff001fee02 = 0x80;
    *(uint8_t*)0x7fff001fee01 = 0x81;
    *(uint64_t*)0x7fff001fee00 = v8822;

    // 0x141cb7f5b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee3f = t378;
    *(uint8_t*)0x7fff001fee3e = t379;
    *(uint8_t*)0x7fff001fee3d = t380;
    *(uint8_t*)0x7fff001fee3c = t381;
    *(uint8_t*)0x7fff001fee3b = t382;
    *(uint8_t*)0x7fff001fee3a = t383;
    *(uint8_t*)0x7fff001fee39 = t384;
    *(uint64_t*)0x7fff001fee38 = v8835;

    // 0x141cb7f64: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee0f = t385;
    *(uint8_t*)0x7fff001fee0e = t386;
    *(uint8_t*)0x7fff001fee0d = t387;
    *(uint8_t*)0x7fff001fee0c = t388;
    *(uint8_t*)0x7fff001fee0b = t389;
    *(uint8_t*)0x7fff001fee0a = t390;
    *(uint8_t*)0x7fff001fee09 = t391;
    *(uint64_t*)0x7fff001fee08 = v8848;

    // 0x141cb7f91: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1ee530d43ce2fcaa;

    // 0x141cb7fd1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee70 = v8895;

    // 0x141cb7fe0: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed87 = t392;
    *(uint8_t*)0x7fff001fed86 = t393;
    *(uint8_t*)0x7fff001fed85 = t394;
    *(uint8_t*)0x7fff001fed84 = t395;
    *(uint8_t*)0x7fff001fed83 = t396;
    *(uint8_t*)0x7fff001fed82 = t397;
    *(uint8_t*)0x7fff001fed81 = t398;
    *(uint64_t*)0x7fff001fed80 = v8962;

    // 0x141cb7fef: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v8975;

    // 0x141cb7ffb: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed7f = t399;
    *(uint8_t*)0x7fff001fed7e = t400;
    *(uint8_t*)0x7fff001fed7d = t401;
    *(uint8_t*)0x7fff001fed7c = t402;
    *(uint8_t*)0x7fff001fed7b = t403;
    *(uint8_t*)0x7fff001fed7a = t404;
    *(uint8_t*)0x7fff001fed79 = t405;
    *(uint64_t*)0x7fff001fed78 = v8988;

    // 0x141cb800a: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9001;

    // 0x141cb801b: mov qword ptr [r8 + rdx], r13
    *(uint8_t*)0x7fff001fed77 = t406;
    *(uint8_t*)0x7fff001fed76 = t407;
    *(uint8_t*)0x7fff001fed75 = t408;
    *(uint8_t*)0x7fff001fed74 = t409;
    *(uint8_t*)0x7fff001fed73 = t410;
    *(uint8_t*)0x7fff001fed72 = t411;
    *(uint8_t*)0x7fff001fed71 = t412;
    *(uint64_t*)0x7fff001fed70 = v8861;

    // 0x141cb801f: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed97 = t406;
    *(uint8_t*)0x7fff001fed96 = t407;
    *(uint8_t*)0x7fff001fed95 = t408;
    *(uint8_t*)0x7fff001fed94 = t409;
    *(uint8_t*)0x7fff001fed93 = t410;
    *(uint8_t*)0x7fff001fed92 = t411;
    *(uint8_t*)0x7fff001fed91 = t412;
    *(uint64_t*)0x7fff001fed90 = v8861;

    // 0x141cb8066: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee78 = v8893;

    // 0x141cb807e: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001feda7 = 0xaf;
    *(uint8_t*)0x7fff001feda6 = 0xad;
    *(uint8_t*)0x7fff001feda5 = 0x83;
    *(uint8_t*)0x7fff001feda4 = 0xd;
    *(uint8_t*)0x7fff001feda3 = 0x55;
    *(uint8_t*)0x7fff001feda2 = 0x65;
    *(uint8_t*)0x7fff001feda1 = 0x7f;
    *(uint64_t*)0x7fff001feda0 = v9076;

    // 0x141cb8085: mov qword ptr [rdx + r15], r8
    *(uint64_t*)0x7fff001fed70 = v9049;

    // 0x141cb8089: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed9f = 0xc8;
    *(uint8_t*)0x7fff001fed9e = 0x79;
    *(uint8_t*)0x7fff001fed9d = 0x4c;
    *(uint8_t*)0x7fff001fed9c = 0xa3;
    *(uint8_t*)0x7fff001fed9b = 0x3e;
    *(uint8_t*)0x7fff001fed9a = 0x22;
    *(uint8_t*)0x7fff001fed99 = 0x94;
    *(uint64_t*)0x7fff001fed98 = v9113;

    // 0x141cb80c6: cmp r14, r10
    *(bytes<0>*)<sym> = 0xf8130a8e8171255e;

    // 0x141cb80ec: cmp r14, r11
    *(bytes<0>*)<sym> = 0xb341837c82624a74;

    // 0x141cb8106: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fee40 = v9273;

    // 0x141cb812e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee68 = v9216;

    // 0x141cb813f: mov qword ptr [r8 + rdx], r9
    *(uint64_t*)0x7fff001fed70 = v9380;

    // 0x141cb817f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fee2f = 0xc8;
    *(uint8_t*)0x7fff001fee2e = 0x79;
    *(uint8_t*)0x7fff001fee2d = 0x4c;
    *(uint8_t*)0x7fff001fee2c = 0xa3;
    *(uint8_t*)0x7fff001fee2b = 0x3e;
    *(uint8_t*)0x7fff001fee2a = 0x22;
    *(uint8_t*)0x7fff001fee29 = 0x94;
    *(uint64_t*)0x7fff001fee28 = v9454;

    // 0x141cb8183: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v8717;

    // 0x141cb81be: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x3d;
    *(uint64_t*)0x7fff001fee20 = v8929;

    // 0x141cb8239: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x4e1df17d7d26238;

    // 0x141cb823c: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee5f = 0x78;
    *(uint8_t*)0x7fff001fee5e = 0xdd;
    *(uint8_t*)0x7fff001fee5d = 0xa;
    *(uint8_t*)0x7fff001fee5c = 0xe1;
    *(uint8_t*)0x7fff001fee5b = 0x71;
    *(uint8_t*)0x7fff001fee5a = 0x11;
    *(uint8_t*)0x7fff001fee59 = 0x37;
    *(uint64_t*)0x7fff001fee58 = v8863;

    // 0x141cb8243: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee60 = v9705;

    // 0x141cb8267: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fedc7 = 0x19;
    *(uint8_t*)0x7fff001fedc6 = 0xe6;
    *(uint8_t*)0x7fff001fedc5 = 0x90;
    *(uint8_t*)0x7fff001fedc4 = 0x23;
    *(uint8_t*)0x7fff001fedc3 = 0xca;
    *(uint8_t*)0x7fff001fedc2 = 0x3d;
    *(uint8_t*)0x7fff001fedc1 = 0x70;
    *(uint64_t*)0x7fff001fedc0 = v9764;

    // 0x141cb832a: cmp r10, rdx
    *(bytes<0>*)<sym> = v9838;

    // 0x141cb8331: cmp rcx, rdx
    *(bytes<0>*)<sym> = v9869;

    // 0x141cb834e: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cb8357: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cb836b: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fedbf = 0x3b;
    *(uint8_t*)0x7fff001fedbe = 0xf1;
    *(uint8_t*)0x7fff001fedbd = 0xe0;
    *(uint8_t*)0x7fff001fedbc = 0xa5;
    *(uint8_t*)0x7fff001fedbb = 0x1d;
    *(uint8_t*)0x7fff001fedba = 0x6d;
    *(uint8_t*)0x7fff001fedb9 = 0x27;
    *(uint64_t*)0x7fff001fedb8 = v10119;

    // 0x141cb83a1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fedcf = 0x3b;
    *(uint8_t*)0x7fff001fedce = 0xf1;
    *(uint8_t*)0x7fff001fedcd = 0xe0;
    *(uint8_t*)0x7fff001fedcc = 0xa5;
    *(uint8_t*)0x7fff001fedcb = 0x1d;
    *(uint8_t*)0x7fff001fedca = 0x6d;
    *(uint8_t*)0x7fff001fedc9 = 0x27;
    *(uint64_t*)0x7fff001fedc8 = v10181;

    // 0x141cb8482: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xaf;
    *(uint8_t*)0x7fff001fedb6 = 0x67;
    *(uint8_t*)0x7fff001fedb5 = 0x69;
    *(uint8_t*)0x7fff001fedb4 = 0x88;
    *(uint8_t*)0x7fff001fedb3 = 0x27;
    *(uint8_t*)0x7fff001fedb2 = 0xc7;
    *(uint8_t*)0x7fff001fedb1 = 0x67;
    *(uint64_t*)0x7fff001fedb0 = v10440;

    // 0x141cb84d7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xed1abcd9c25c37ec;

    // 0x141cb84e7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10556;

    // 0x141cb85a6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fee48 = v10775;

    // 0x141cb85fd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x92d97632e8903c8c;

    // 0x141cb8611: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee70 = v10897;

    // 0x141cb871c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee78 = v11219;

    // 0x141cb8769: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x115edeb88bf06ffb;

    // 0x141cb878a: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee50 = v11332;

    // 0x141cb888b: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001fedf7 = 0xb;
    *(uint8_t*)0x7fff001fedf6 = 0xad;
    *(uint8_t*)0x7fff001fedf5 = 0xff;
    *(uint8_t*)0x7fff001fedf4 = 0xe9;
    *(uint8_t*)0x7fff001fedf3 = 0x75;
    *(uint8_t*)0x7fff001fedf2 = 0x53;
    *(uint8_t*)0x7fff001fedf1 = 0xfa;
    *(uint64_t*)0x7fff001fedf0 = v11236;

    // 0x141cb8899: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11623;

    // 0x141cb88a0: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fedef = 0xb;
    *(uint8_t*)0x7fff001fedee = 0xad;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xe9;
    *(uint8_t*)0x7fff001fedeb = 0x75;
    *(uint8_t*)0x7fff001fedea = 0x53;
    *(uint8_t*)0x7fff001fede9 = 0xfa;
    *(uint64_t*)0x7fff001fede8 = v11653;

    // 0x141cb88bb: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v11691;

    // 0x141cb88d6: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001feddf = 0xc8;
    *(uint8_t*)0x7fff001fedde = 0x79;
    *(uint8_t*)0x7fff001feddd = 0x4c;
    *(uint8_t*)0x7fff001feddc = 0xa3;
    *(uint8_t*)0x7fff001feddb = 0x3e;
    *(uint8_t*)0x7fff001fedda = 0x22;
    *(uint8_t*)0x7fff001fedd9 = 0x94;
    *(uint64_t*)0x7fff001fedd8 = v11324;

    // 0x141cb890c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1e52e5f2eadcfbd3;

    // 0x141cb8920: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11809;

    // 0x141cb8953: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x2a;
    *(uint8_t*)0x7fff001fedd6 = 0xa5;
    *(uint8_t*)0x7fff001fedd5 = 0xf4;
    *(uint8_t*)0x7fff001fedd4 = 0x4e;
    *(uint8_t*)0x7fff001fedd3 = 0x3f;
    *(uint8_t*)0x7fff001fedd2 = 0x4a;
    *(uint8_t*)0x7fff001fedd1 = 0x5f;
    *(uint64_t*)0x7fff001fedd0 = v11880;

    // 0x141cb8a86: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v12240;

    // 0x141cb8ac8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fee47 = t413;
    *(uint8_t*)0x7fff001fee46 = t414;
    *(uint8_t*)0x7fff001fee45 = t415;
    *(uint8_t*)0x7fff001fee44 = t416;
    *(uint8_t*)0x7fff001fee43 = t417;
    *(uint8_t*)0x7fff001fee42 = t418;
    *(uint8_t*)0x7fff001fee41 = t419;
    *(uint64_t*)0x7fff001fee40 = v12331;

    // 0x141cb8b08: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12313;

    // 0x141cb8b1d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v12466;

    // 0x141cb8b71: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v12575;

    // 0x141cb8b8c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12631;

    // 0x141cb8ba1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v12667;

    // 0x141cb8be9: and edx, 0x22e6da74
    *(bytes<0>*)<sym> = t420;

    // 0x141cb8bf5: cmp rcx, rdi
    *(bytes<0>*)<sym> = t421;

    // 0x141cb8c14: mov qword ptr [r15 + r13], rbx
    *(uint8_t*)0x7fff001fed77 = 0x3b;
    *(uint8_t*)0x7fff001fed76 = 0xf1;
    *(uint8_t*)0x7fff001fed75 = 0xe0;
    *(uint8_t*)0x7fff001fed74 = 0xa5;
    *(uint8_t*)0x7fff001fed73 = 0x1d;
    *(uint8_t*)0x7fff001fed72 = 0x6d;
    *(uint8_t*)0x7fff001fed71 = 0x27;
    *(uint64_t*)0x7fff001fed70 = v12806;

    // 0x141cb8c18: or r12d, edx
    *(bytes<0>*)<sym> = t422;

    // 0x141cb8c1b: cmp rdi, r14
    *(bytes<0>*)<sym> = t423;

    // 0x141cb8c30: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fee3f = 0x2a;
    *(uint8_t*)0x7fff001fee3e = 0x45;
    *(uint8_t*)0x7fff001fee3d = 0x34;
    *(uint8_t*)0x7fff001fee3c = 0x32;
    *(uint8_t*)0x7fff001fee3b = 0xd;
    *(uint8_t*)0x7fff001fee3a = 0xbe;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = v12837;

    // 0x141cb8c3b: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee9f = 0x2a;
    *(uint8_t*)0x7fff001fee9e = 0x45;
    *(uint8_t*)0x7fff001fee9d = 0x34;
    *(uint8_t*)0x7fff001fee9c = 0x32;
    *(uint8_t*)0x7fff001fee9b = 0xd;
    *(uint8_t*)0x7fff001fee9a = 0xbe;
    *(uint8_t*)0x7fff001fee99 = 0x12;
    *(uint64_t*)0x7fff001fee98 = v12837;

    // 0x141cb8c3e: adc eax, 0
    *(bytes<0>*)<sym> = t424;

    // 0x141cb8c41: mov qword ptr [r15 + 8], r8
    *(uint8_t*)0x7fff001feea7 = t425;
    *(uint8_t*)0x7fff001feea6 = t426;
    *(uint8_t*)0x7fff001feea5 = t427;
    *(uint8_t*)0x7fff001feea4 = t428;
    *(uint8_t*)0x7fff001feea3 = t429;
    *(uint8_t*)0x7fff001feea2 = t430;
    *(uint8_t*)0x7fff001feea1 = t431;
    *(uint64_t*)0x7fff001feea0 = v12689;

    // 0x141cb8c45: sub eax, r12d
    *(bytes<0>*)<sym> = t432;

    // 0x141cb8c48: add eax, 0x31736d3a
    *(bytes<0>*)<sym> = t433;

    // 0x141cb8c77: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001feecf = t434;
    *(uint8_t*)0x7fff001feece = t435;
    *(uint8_t*)0x7fff001feecd = t436;
    *(uint8_t*)0x7fff001feecc = t437;
    *(uint8_t*)0x7fff001feecb = t438;
    *(uint8_t*)0x7fff001feeca = t439;
    *(uint8_t*)0x7fff001feec9 = t440;
    *(uint64_t*)0x7fff001feec8 = v12956;

    // 0x141cb8cd5: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001fef27 = t441;
    *(uint8_t*)0x7fff001fef26 = t442;
    *(uint8_t*)0x7fff001fef25 = t443;
    *(uint8_t*)0x7fff001fef24 = t444;
    *(uint8_t*)0x7fff001fef23 = t445;
    *(uint8_t*)0x7fff001fef22 = t446;
    *(uint8_t*)0x7fff001fef21 = t447;
    *(uint64_t*)0x7fff001fef20 = v13085;

    // 0x141cb8d04: cmp r8, rbx
    *(bytes<0>*)<sym> = 0xffffffff3e229424;

    // 0x141cb8d14: cmp r8, rax
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141cb8d35: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef87 = t448;
    *(uint8_t*)0x7fff001fef86 = t449;
    *(uint8_t*)0x7fff001fef85 = t450;
    *(uint8_t*)0x7fff001fef84 = t451;
    *(uint8_t*)0x7fff001fef83 = t452;
    *(uint8_t*)0x7fff001fef82 = t453;
    *(uint8_t*)0x7fff001fef81 = t454;
    *(uint64_t*)0x7fff001fef80 = v13223;

    // 0x141cb8d6f: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v13310;

    // 0x141cb8ddb: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001ff00f = t455;
    *(uint8_t*)0x7fff001ff00e = t456;
    *(uint8_t*)0x7fff001ff00d = t457;
    *(uint8_t*)0x7fff001ff00c = t458;
    *(uint8_t*)0x7fff001ff00b = t459;
    *(uint8_t*)0x7fff001ff00a = t460;
    *(uint8_t*)0x7fff001ff009 = t461;
    *(uint64_t*)0x7fff001ff008 = v13434;

    // 0x141cb8e2f: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001ff037 = 0x28;
    *(uint8_t*)0x7fff001ff036 = 0x51;
    *(uint8_t*)0x7fff001ff035 = 0x72;
    *(uint8_t*)0x7fff001ff034 = 0x76;
    *(uint8_t*)0x7fff001ff033 = 0xae;
    *(uint8_t*)0x7fff001ff032 = 0x46;
    *(uint8_t*)0x7fff001ff031 = 0xb7;
    *(uint64_t*)0x7fff001ff030 = v13519;

    // 0x141cb8ec5: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff03f = 0x60;
    *(uint8_t*)0x7fff001ff03e = 0x9a;
    *(uint8_t*)0x7fff001ff03d = 0xe9;
    *(uint8_t*)0x7fff001ff03c = 0x94;
    *(uint8_t*)0x7fff001ff03b = 0xb0;
    *(uint8_t*)0x7fff001ff03a = 0x8c;
    *(uint8_t*)0x7fff001ff039 = 0x3a;
    *(uint64_t*)0x7fff001ff038 = v13693;

    // 0x141cb8ef7: mov qword ptr [r15 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x1;
    *(uint8_t*)0x7fff001ff043 = 0x40;
    *(uint8_t*)0x7fff001ff042 = 0x3f;
    *(uint8_t*)0x7fff001ff041 = 0x96;
    *(uint64_t*)0x7fff001ff040 = v13746;

    // 0x140426e12: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x42;
    *(uint8_t*)0x7fff001fee91 = 0x6e;
    *(uint64_t*)0x7fff001fee90 = 0x140426e17;
```
