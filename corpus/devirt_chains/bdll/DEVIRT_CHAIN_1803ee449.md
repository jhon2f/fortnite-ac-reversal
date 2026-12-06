# Devirtualized pseudocode — chain bdll_1803ee449

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ee449` |
| seed | `0x5a5516bd2057ed51` |
| insns_emulated | `4000` |
| expected_insns | `4175` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18040f82c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3456 |
| raw mem_writes | 3479 |
| stmts after lifting | 6935 |
| constant-only writes before fold | 5288 |
| constant-only writes after fold  | 5288 |
| byte-stores coalesced | 369 |
| stmts killed by DCE | 4029 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x1
   rsp = 0x7fff001feb40
   rip = 0x18040f82f
```

## CSE common sub-expressions

```
    t1 = (v5580 ^ v5576)
    t2 = (v5582 * v5576)
    t3 = (v5593 >> 0x3c)
    t4 = (v5602 >> 0x20)
    t5 = (v5604 >> (zext<64>(extract<7:0>(v5595)) & 0x3f))
    t6 = (v5611 ^ v5589)
    t7 = (v5628 * v5576)
    t8 = (v5641 ^ v5639)
    t9 = (v5643 * v5639)
   t10 = (v5654 >> 0x3c)
   t11 = (v5663 >> 0x20)
   t12 = (v5665 >> (zext<64>(extract<7:0>(v5656)) & 0x3f))
   t13 = (v5672 ^ v5650)
   t14 = (v5679 * v5639)
   t15 = (v5686 ^ v5635)
   t16 = (v5697 ^ v5690)
   t17 = (v5708 ^ v5706)
   t18 = (v5710 * v5706)
   t19 = (v5721 >> 0x3c)
   t20 = (v5730 >> 0x20)
   t21 = (v5732 >> (zext<64>(extract<7:0>(v5723)) & 0x3f))
   t22 = (v5739 ^ v5717)
   t23 = (v5746 * v5706)
   t24 = (v5753 ^ v5635)
   t25 = (v5764 ^ v5757)
   t26 = (v5766 | v5699)
   t27 = concat(0xeef4f6, ((v5830 == 1) ? 0x1 : 0x0))
   t28 = (v5836 ^ v5834)
   t29 = (v5838 * v5834)
   t30 = (v5849 >> 0x3c)
   t31 = (v5858 >> 0x20)
   t32 = (v5860 >> (zext<64>(extract<7:0>(v5851)) & 0x3f))
   t33 = (v5867 ^ v5845)
   t34 = (v5881 * v5834)
   t35 = (v5888 ^ v5635)
   t36 = concat(0x0, ((v5914 == 1) ? 0x1 : 0x0))
   t37 = (v5929 ^ v5927)
   t38 = (v5933 * v5927)
   t39 = (v5944 >> 0x3c)
   t40 = (v5953 >> 0x20)
   t41 = (v5955 >> (zext<64>(extract<7:0>(v5946)) & 0x3f))
   t42 = (v5962 ^ v5940)
   t43 = (v5969 * v5927)
   t44 = (v5976 ^ v5635)
   t45 = (v5987 - v5173)
   t46 = (v6021 + v6013)
   t47 = concat(extract<63:8>(v5940), 0x50)
   t48 = zext<?>(v6110)
   t49 = concat(extract<63:8>(v6111), 0x50)
   t50 = (v6186 + v5980)
   t51 = (v6237 + v6229)
   t52 = (v6284 * v6288)
   t53 = (v6305 * v6282)
   t54 = (v6327 * v6282)
   t55 = (v6329 + v6301)
   t56 = (v6282 * v6341)
   t57 = (v6343 + v6301)
   t58 = (v6375 * v5931)
   t59 = (v6377 - v6368)
   t60 = (v6383 + v6391)
   t61 = (v6368 + v6403)
   t62 = (v6409 - v6416)
   t63 = (v6437 + v6429)
   t64 = (v6451 - v6368)
   t65 = (v6459 - v6403)
   t66 = (v6467 + v6391)
   t67 = zext<?>(v6499)
   t68 = concat(extract<63:8>(v6500), 0x51)
   t69 = (v6851 * v6853)
   t70 = (v6855 + v6312)
   t71 = (v6894 - v6896)
   t72 = (v6922 + v6896)
   t73 = (v6961 + v6953)
   t74 = zext<?>(v7377)
   t75 = zext<?>(v7498)
   t76 = zext<?>(v7529)
   t77 = zext<?>(v7620)
   t78 = zext<?>(v7711)
   t79 = zext<?>(v7742)
   t80 = zext<?>(v7773)
   t81 = zext<?>(v7834)
   t82 = zext<?>(v7865)
   t83 = zext<?>(v7986)
   t84 = (v20735 ^ v20731)
   t85 = (v20737 * v20731)
   t86 = (v20748 >> 0x3c)
   t87 = (v20757 >> 0x20)
   t88 = (v20759 >> (zext<64>(extract<7:0>(v20750)) & 0x3f))
   t89 = (v20766 ^ v20744)
   t90 = (v20783 * v20731)
   t91 = (v20796 ^ v20794)
   t92 = (v20798 * v20794)
   t93 = (v20809 >> 0x3c)
   t94 = (v20818 >> 0x20)
   t95 = (v20820 >> (zext<64>(extract<7:0>(v20811)) & 0x3f))
   t96 = (v20827 ^ v20805)
   t97 = (v20834 * v20794)
   t98 = (v20841 ^ v20790)
   t99 = (v20854 ^ v20852)
  t100 = (v20856 * v20852)
  t101 = (v20867 >> 0x3c)
  t102 = (v20876 >> 0x20)
  t103 = (v20878 >> (zext<64>(extract<7:0>(v20869)) & 0x3f))
  t104 = (v20892 ^ v20845)
  t105 = (v20885 ^ v20863)
  t106 = (v20901 * v20852)
  t107 = (v20908 ^ v20790)
  t108 = (v20919 ^ v20912)
  t109 = (v20921 | v20894)
  t110 = concat(0x61053, ((v20961 == 1) ? 0x1 : 0x0))
  t111 = (v20967 ^ v20965)
  t112 = (v20969 * v20965)
  t113 = (v20980 >> 0x3c)
  t114 = (v20989 >> 0x20)
  t115 = (v20991 >> (zext<64>(extract<7:0>(v20982)) & 0x3f))
  t116 = concat(0x61053, (((v20961 == 1) ? 0x1 : 0x0) & 0x1))
  t117 = (v20998 ^ v20976)
  t118 = (v21012 * v20965)
  t119 = (v21019 ^ v20790)
  t120 = concat(0x0, ((v21045 == 1) ? 0x1 : 0x0))
  t121 = (v21053 ^ v21051)
  t122 = (v21055 * v21051)
  t123 = (v21066 >> 0x3c)
  t124 = (v21075 >> 0x20)
  t125 = (v21077 >> (zext<64>(extract<7:0>(v21068)) & 0x3f))
  t126 = zext<?>(v21092)
  t127 = zext<?>(v21095)
  t128 = (v21084 ^ v21062)
  t129 = (v21114 * v21051)
  t130 = (v21121 ^ v20790)
  t131 = (v21132 - v20222)
  t132 = (v21156 - v20952)
  t133 = (v21172 + v21164)
  t134 = (v21174 * v21096)
  t135 = (v21216 + v21224)
  t136 = (v21875 | v21096)
  t137 = (v21918 - v21859)
  t138 = (v21920 * v21911)
  t139 = (v21928 + v21859)
  t140 = (v21962 - v21955)
  t141 = (v21972 + v21964)
  t142 = (v22154 * v21898)
  t143 = (v22172 + v22180)
  t144 = (v22252 - v22244)
  t145 = (v22254 + v22262)
  t146 = (v22532 * v21898)
  t147 = (v22550 + v22558)
  t148 = (v23253 - v23172)
  t149 = (v23780 * v23774)
  t150 = (v23786 | v20939)
  t151 = (v23782 - v23289)
  t152 = (v23807 - v23803)
  t153 = (v23839 - v23831)
  t154 = (v23861 * v23884)
  t155 = (v23902 + v23853)
  t156 = -(v23927)
  t157 = (v23929 * v23869)
  t158 = (v23937 + v23927)
  t159 = (v24005 * v23964)
  t160 = (v24012 + v23962)
  t161 = extract<63:56>(v2059)
  t162 = extract<55:48>(v2059)
  t163 = extract<47:40>(v2059)
  t164 = extract<39:32>(v2059)
  t165 = extract<31:24>(v2059)
  t166 = extract<23:16>(v2059)
  t167 = extract<15:8>(v2059)
  t168 = extract<63:56>(v2050)
  t169 = extract<55:48>(v2050)
  t170 = extract<47:40>(v2050)
  t171 = extract<39:32>(v2050)
  t172 = extract<31:24>(v2050)
  t173 = extract<23:16>(v2050)
  t174 = extract<15:8>(v2050)
  t175 = extract<63:56>(v2056)
  t176 = extract<55:48>(v2056)
  t177 = extract<47:40>(v2056)
  t178 = extract<39:32>(v2056)
  t179 = extract<31:24>(v2056)
  t180 = extract<23:16>(v2056)
  t181 = extract<15:8>(v2056)
  t182 = extract<63:56>(v2048)
  t183 = extract<55:48>(v2048)
  t184 = extract<47:40>(v2048)
  t185 = extract<39:32>(v2048)
  t186 = extract<31:24>(v2048)
  t187 = extract<23:16>(v2048)
  t188 = extract<15:8>(v2048)
  t189 = extract<63:56>(v2049)
  t190 = extract<55:48>(v2049)
  t191 = extract<47:40>(v2049)
  t192 = extract<39:32>(v2049)
  t193 = extract<31:24>(v2049)
  t194 = extract<23:16>(v2049)
  t195 = extract<15:8>(v2049)
  t196 = extract<63:56>(v2055)
  t197 = extract<55:48>(v2055)
  t198 = extract<47:40>(v2055)
  t199 = extract<39:32>(v2055)
  t200 = extract<31:24>(v2055)
  t201 = extract<23:16>(v2055)
  t202 = extract<15:8>(v2055)
  t203 = extract<63:56>(v2054)
  t204 = extract<55:48>(v2054)
  t205 = extract<47:40>(v2054)
  t206 = extract<39:32>(v2054)
  t207 = extract<31:24>(v2054)
  t208 = extract<23:16>(v2054)
  t209 = extract<15:8>(v2054)
  t210 = extract<63:56>(v2051)
  t211 = extract<55:48>(v2051)
  t212 = extract<47:40>(v2051)
  t213 = extract<39:32>(v2051)
  t214 = extract<31:24>(v2051)
  t215 = extract<23:16>(v2051)
  t216 = extract<15:8>(v2051)
  t217 = extract<63:56>(v2247)
  t218 = extract<55:48>(v2247)
  t219 = extract<47:40>(v2247)
  t220 = extract<39:32>(v2247)
  t221 = extract<31:24>(v2247)
  t222 = extract<23:16>(v2247)
  t223 = extract<15:8>(v2247)
  t224 = extract<63:56>(v2058)
  t225 = extract<55:48>(v2058)
  t226 = extract<47:40>(v2058)
  t227 = extract<39:32>(v2058)
  t228 = extract<31:24>(v2058)
  t229 = extract<23:16>(v2058)
  t230 = extract<15:8>(v2058)
  t231 = extract<63:56>(v2053)
  t232 = extract<55:48>(v2053)
  t233 = extract<47:40>(v2053)
  t234 = extract<39:32>(v2053)
  t235 = extract<31:24>(v2053)
  t236 = extract<23:16>(v2053)
  t237 = extract<15:8>(v2053)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = extract<63:56>(v3340)
  t246 = extract<55:48>(v3340)
  t247 = extract<47:40>(v3340)
  t248 = extract<39:32>(v3340)
  t249 = extract<31:24>(v3340)
  t250 = extract<23:16>(v3340)
  t251 = extract<15:8>(v3340)
  t252 = extract<63:56>(v3353)
  t253 = extract<55:48>(v3353)
  t254 = extract<47:40>(v3353)
  t255 = extract<39:32>(v3353)
  t256 = extract<31:24>(v3353)
  t257 = extract<23:16>(v3353)
  t258 = extract<15:8>(v3353)
  t259 = extract<63:56>(v3366)
  t260 = extract<55:48>(v3366)
  t261 = extract<47:40>(v3366)
  t262 = extract<39:32>(v3366)
  t263 = extract<31:24>(v3366)
  t264 = extract<23:16>(v3366)
  t265 = extract<15:8>(v3366)
  t266 = extract<63:56>(v3379)
  t267 = extract<55:48>(v3379)
  t268 = extract<47:40>(v3379)
  t269 = extract<39:32>(v3379)
  t270 = extract<31:24>(v3379)
  t271 = extract<23:16>(v3379)
  t272 = extract<15:8>(v3379)
  t273 = extract<63:56>(v3405)
  t274 = extract<55:48>(v3405)
  t275 = extract<47:40>(v3405)
  t276 = extract<39:32>(v3405)
  t277 = extract<31:24>(v3405)
  t278 = extract<23:16>(v3405)
  t279 = extract<15:8>(v3405)
  t280 = (v5892 - v5899)
  t281 = extract<31:0>(v6108)
  t282 = extract<63:56>(v6284)
  t283 = extract<55:48>(v6284)
  t284 = extract<47:40>(v6284)
  t285 = extract<39:32>(v6284)
  t286 = extract<31:24>(v6284)
  t287 = extract<23:16>(v6284)
  t288 = extract<15:8>(v6284)
  t289 = extract<63:56>(v6312)
  t290 = extract<55:48>(v6312)
  t291 = extract<47:40>(v6312)
  t292 = extract<39:32>(v6312)
  t293 = extract<31:24>(v6312)
  t294 = extract<23:16>(v6312)
  t295 = extract<15:8>(v6312)
  t296 = extract<63:56>(v6347)
  t297 = extract<55:48>(v6347)
  t298 = extract<47:40>(v6347)
  t299 = extract<39:32>(v6347)
  t300 = extract<31:24>(v6347)
  t301 = extract<23:16>(v6347)
  t302 = extract<15:8>(v6347)
  t303 = extract<63:56>(v6416)
  t304 = extract<55:48>(v6416)
  t305 = extract<47:40>(v6416)
  t306 = extract<39:32>(v6416)
  t307 = extract<31:24>(v6416)
  t308 = extract<23:16>(v6416)
  t309 = extract<15:8>(v6416)
  t310 = extract<63:56>(v6875)
  t311 = extract<55:48>(v6875)
  t312 = extract<47:40>(v6875)
  t313 = extract<39:32>(v6875)
  t314 = extract<31:24>(v6875)
  t315 = extract<23:16>(v6875)
  t316 = extract<15:8>(v6875)
  t317 = extract<63:56>(v6926)
  t318 = extract<55:48>(v6926)
  t319 = extract<47:40>(v6926)
  t320 = extract<39:32>(v6926)
  t321 = extract<31:24>(v6926)
  t322 = extract<23:16>(v6926)
  t323 = extract<15:8>(v6926)
  t324 = extract<63:56>(v6971)
  t325 = extract<55:48>(v6971)
  t326 = extract<47:40>(v6971)
  t327 = extract<39:32>(v6971)
  t328 = extract<31:24>(v6971)
  t329 = extract<23:16>(v6971)
  t330 = extract<15:8>(v6971)
  t331 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v7087, v7088, v7089, v7090, v7091, v7092, v7093, v7094)
  t332 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t333 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t334 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t335 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t336 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t337 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t338 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v6980, v6981, v6982, v6983, v6984, v6985, v6986, v6987)
  t339 = concat(v6935, v6936, v6937, v6938, v6939, v6940, v6941, v6942, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t340 = concat(v6884, v6885, v6886, v6887, v6888, v6889, v6890, v6891, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t341 = extract<63:56>(v7287)
  t342 = extract<55:48>(v7287)
  t343 = extract<47:40>(v7287)
  t344 = extract<39:32>(v7287)
  t345 = extract<31:24>(v7287)
  t346 = extract<23:16>(v7287)
  t347 = extract<15:8>(v7287)
  t348 = extract<63:56>(v8445)
  t349 = extract<55:48>(v8445)
  t350 = extract<47:40>(v8445)
  t351 = extract<39:32>(v8445)
  t352 = extract<31:24>(v8445)
  t353 = extract<23:16>(v8445)
  t354 = extract<15:8>(v8445)
  t355 = extract<63:56>(v8470)
  t356 = extract<55:48>(v8470)
  t357 = extract<47:40>(v8470)
  t358 = extract<39:32>(v8470)
  t359 = extract<31:24>(v8470)
  t360 = extract<23:16>(v8470)
  t361 = extract<15:8>(v8470)
  t362 = extract<63:56>(v8483)
  t363 = extract<55:48>(v8483)
  t364 = extract<47:40>(v8483)
  t365 = extract<39:32>(v8483)
  t366 = extract<31:24>(v8483)
  t367 = extract<23:16>(v8483)
  t368 = extract<15:8>(v8483)
  t369 = extract<63:56>(v8496)
  t370 = extract<55:48>(v8496)
  t371 = extract<47:40>(v8496)
  t372 = extract<39:32>(v8496)
  t373 = extract<31:24>(v8496)
  t374 = extract<23:16>(v8496)
  t375 = extract<15:8>(v8496)
  t376 = extract<63:56>(v8509)
  t377 = extract<55:48>(v8509)
  t378 = extract<47:40>(v8509)
  t379 = extract<39:32>(v8509)
  t380 = extract<31:24>(v8509)
  t381 = extract<23:16>(v8509)
  t382 = extract<15:8>(v8509)
  t383 = extract<63:56>(v8535)
  t384 = extract<55:48>(v8535)
  t385 = extract<47:40>(v8535)
  t386 = extract<39:32>(v8535)
  t387 = extract<31:24>(v8535)
  t388 = extract<23:16>(v8535)
  t389 = extract<15:8>(v8535)
  t390 = (v21023 - v21030)
  t391 = (((v20961 == 1) ? 0x1 : 0x0) & 0x1)
  t392 = zext<?>(v21091)
  t393 = (extract<31:0>(v21049) & v21092)
  t394 = extract<63:56>(v21096)
  t395 = extract<55:48>(v21096)
  t396 = extract<47:40>(v21096)
  t397 = extract<39:32>(v21096)
  t398 = extract<31:24>(v21095)
  t399 = extract<23:16>(v21095)
  t400 = extract<15:8>(v21095)
  t401 = extract<63:56>(v21228)
  t402 = extract<55:48>(v21228)
  t403 = extract<47:40>(v21228)
  t404 = extract<39:32>(v21228)
  t405 = extract<31:24>(v21228)
  t406 = extract<23:16>(v21228)
  t407 = extract<15:8>(v21228)
  t408 = extract<63:56>(v21932)
  t409 = extract<55:48>(v21932)
  t410 = extract<47:40>(v21932)
  t411 = extract<39:32>(v21932)
  t412 = extract<31:24>(v21932)
  t413 = extract<23:16>(v21932)
  t414 = extract<15:8>(v21932)
  t415 = extract<63:56>(v21898)
  t416 = extract<55:48>(v21898)
  t417 = extract<47:40>(v21898)
  t418 = extract<39:32>(v21898)
  t419 = extract<31:24>(v21898)
  t420 = extract<23:16>(v21898)
  t421 = extract<15:8>(v21898)
  t422 = extract<63:56>(v22195)
  t423 = extract<55:48>(v22195)
  t424 = extract<47:40>(v22195)
  t425 = extract<39:32>(v22195)
  t426 = extract<31:24>(v22195)
  t427 = extract<23:16>(v22195)
  t428 = extract<15:8>(v22195)
  t429 = extract<63:56>(v22562)
  t430 = extract<55:48>(v22562)
  t431 = extract<47:40>(v22562)
  t432 = extract<39:32>(v22562)
  t433 = extract<31:24>(v22562)
  t434 = extract<23:16>(v22562)
  t435 = extract<15:8>(v22562)
  t436 = extract<63:56>(v23255)
  t437 = extract<55:48>(v23255)
  t438 = extract<47:40>(v23255)
  t439 = extract<39:32>(v23255)
  t440 = extract<31:24>(v23255)
  t441 = extract<23:16>(v23255)
  t442 = extract<15:8>(v23255)
  t443 = extract<63:56>(v23788)
  t444 = extract<55:48>(v23788)
  t445 = extract<47:40>(v23788)
  t446 = extract<39:32>(v23788)
  t447 = extract<31:24>(v23788)
  t448 = extract<23:16>(v23788)
  t449 = extract<15:8>(v23788)
  t450 = extract<63:56>(v23884)
  t451 = extract<55:48>(v23884)
  t452 = extract<47:40>(v23884)
  t453 = extract<39:32>(v23884)
  t454 = extract<31:24>(v23884)
  t455 = extract<23:16>(v23884)
  t456 = extract<15:8>(v23884)
  t457 = extract<63:56>(v23906)
  t458 = extract<55:48>(v23906)
  t459 = extract<47:40>(v23906)
  t460 = extract<39:32>(v23906)
  t461 = extract<31:24>(v23906)
  t462 = extract<23:16>(v23906)
  t463 = extract<15:8>(v23906)
  t464 = extract<63:56>(v23941)
  t465 = extract<55:48>(v23941)
  t466 = extract<47:40>(v23941)
  t467 = extract<39:32>(v23941)
  t468 = extract<31:24>(v23941)
  t469 = extract<23:16>(v23941)
  t470 = extract<15:8>(v23941)
  t471 = extract<63:56>(v24016)
  t472 = extract<55:48>(v24016)
  t473 = extract<47:40>(v24016)
  t474 = extract<39:32>(v24016)
  t475 = extract<31:24>(v24016)
  t476 = extract<23:16>(v24016)
  t477 = extract<15:8>(v24016)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180850d32: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18100d6a1: mov rbp, rsp
    rbp = v2770;

    // 0x18100d6ab: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18100d6b0: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18100d6e9: mov r10, rsi
    r10 = v2836;

    // 0x18100d6f3: mov rsi, rax
    rsi = v2840;

    // 0x18100d6f6: mov r14, rax
    r14 = v2840;

    // 0x18100d707: mov rax, rsi
    rax = v2846;

    // 0x18100d71a: mov rdi, rsi
    rdi = v2888;

    // 0x18100d71d: imul rdi, r10
    rdi = v2896;

    // 0x18100d721: mov r15, r10
    r15 = v2838;

    // 0x18100d74b: mov r10, rcx
    r10 = v2946;

    // 0x18100d793: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18100d79b: sub rsi, rcx
    rsi = v3019;

    // 0x18100d7a2: mov r13, r10
    r13 = v3017;

    // 0x18100d7a9: add r9, rcx
    r9 = v3035;

    // 0x18100d7ac: add r9, rsi
    r9 = v3070;

    // 0x18100d7bc: mov rdx, rax
    rdx = v3043;

    // 0x18100d7cd: mov rdi, rax
    rdi = v3123;

    // 0x18100d7d4: or rsi, rdi
    rsi = v3090;

    // 0x18100d7d7: mov rdi, rdx
    rdi = v3097;

    // 0x18100d7fd: or r11, rbx
    r11 = v3189;

    // 0x18100d800: mov rdi, r14
    rdi = v2844;

    // 0x18100d806: mov rbx, rdi
    rbx = v3212;

    // 0x18100d809: imul rbx, r15
    rbx = v3220;

    // 0x18100d819: mov rsi, rdx
    rsi = v3097;

    // 0x18100d839: or r10, rsi
    r10 = v3237;

    // 0x18100d83c: mov rcx, rdx
    rcx = v3097;

    // 0x18100d846: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18100d84e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18100d85a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18100d863: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18100d86f: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18100d87b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18100d887: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18100d8c7: or rax, rcx
    rax = v3445;

    // 0x18100d8d7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2946;

    // 0x18100d8df: add r10, rax
    r10 = v3476;

    // 0x18100d8e2: sub rdi, rax
    rdi = v3486;

    // 0x18100d993: mov rax, qword ptr [rbp - 0x18]
    rax = v2846;

    // 0x18100d9a7: mov rax, r9
    rax = v3818;

    // 0x18100d9aa: mov r12, qword ptr [rbp - 0x28]
    r12 = v2838;

    // 0x18100d9ae: imul rax, r12
    rax = v3826;

    // 0x18100d9e3: mov r14, rsi
    r14 = v3494;

    // 0x18100d9e6: sub r9, rdx
    r9 = v3869;

    // 0x18100d9e9: add rdi, rdx
    rdi = v3885;

    // 0x18100d9ec: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3017;

    // 0x18100d9f4: add rdi, r9
    rdi = v3907;

    // 0x18100da0f: mov r13, r8
    r13 = v2794;

    // 0x18100da32: imul rdx, r12
    rdx = v3963;

    // 0x18100da61: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3392;

    // 0x18100da68: mov rax, r8
    rax = v4018;

    // 0x18100da6e: sub rax, rcx
    rax = v4028;

    // 0x18100da81: add rdx, rcx
    rdx = v4054;

    // 0x18100da88: add rdx, rdi
    rdx = v4062;

    // 0x18100da98: mov rcx, r10
    rcx = v3931;

    // 0x18100dac5: add rcx, rdi
    rcx = v4132;

    // 0x18100dae3: mov rcx, r8
    rcx = v4018;

    // 0x18100dafd: add rdi, rdx
    rdi = v4190;

    // 0x18100db24: add r9, rcx
    r9 = v4237;

    // 0x18100db31: mov rdx, r10
    rdx = v3931;

    // 0x18100db34: mov r8, r10
    r8 = v3931;

    // 0x18100db37: xor r8, rax
    r8 = v4253;

    // 0x18100db3e: mov rcx, r8
    rcx = v4266;

    // 0x18100db45: mov rsi, r8
    rsi = v4266;

    // 0x18100db59: mov r11, rdx
    r11 = v4255;

    // 0x18100db5c: mov rbx, rdx
    rbx = v4255;

    // 0x18100db5f: xor r11, r10
    r11 = v4295;

    // 0x18100db66: mov rcx, r11
    rcx = v4308;

    // 0x18100db6d: mov rdx, r11
    rdx = v4308;

    // 0x18100db9f: mov rsi, rbx
    rsi = v4299;

    // 0x18100dba2: xor rsi, rax
    rsi = v4376;

    // 0x18100dba9: mov rcx, rsi
    rcx = v4387;

    // 0x18100dbb0: mov r8, rsi
    r8 = v4387;

    // 0x18100dbdb: mov r8, rbx
    r8 = v4299;

    // 0x18100dbe5: xor r8, rsi
    r8 = v4443;

    // 0x18100dbec: mov rcx, r8
    rcx = v4465;

    // 0x18100dbf3: mov r11, r8
    r11 = v4465;

    // 0x18100dc27: mov r8, rbx
    r8 = v4299;

    // 0x18100dc2a: xor r8, rax
    r8 = v4537;

    // 0x18100dc31: mov rcx, r8
    rcx = v4548;

    // 0x18100dc38: mov r11, r8
    r11 = v4548;

    // 0x18100dc8a: mov rdi, r8
    rdi = v4629;

    // 0x18100dc8d: xor rdi, rax
    rdi = v4640;

    // 0x18100dc94: mov rcx, rdi
    rcx = v4651;

    // 0x18100dc9b: mov rsi, rdi
    rsi = v4651;

    // 0x18100dcba: mov rdi, r8
    rdi = v4629;

    // 0x18100dcbd: mov r9, r8
    r9 = v4629;

    // 0x18100dcc0: xor rdi, rax
    rdi = v4695;

    // 0x18100dcc7: mov rcx, rdi
    rcx = v4708;

    // 0x18100dcce: mov r8, rdi
    r8 = v4708;

    // 0x18100dcef: mov r11, rax
    r11 = v4757;

    // 0x18100dd00: mov rdi, r9
    rdi = v4699;

    // 0x18100dd03: mov r10, r9
    r10 = v4699;

    // 0x18100dd06: xor rdi, rax
    rdi = v4777;

    // 0x18100dd0d: mov rcx, rdi
    rcx = v4790;

    // 0x18100dd14: mov r8, rdi
    r8 = v4790;

    // 0x18100dd45: mov rbx, r12
    rbx = v3828;

    // 0x18100dd58: sub rdi, rdx
    rdi = v4892;

    // 0x18100dd5b: imul rdi, rcx
    rdi = v4894;

    // 0x18100dd5f: mov rax, r11
    rax = v4764;

    // 0x18100dd72: mov r9, r10
    r9 = v4781;

    // 0x18100dd75: mov r11, r10
    r11 = v4781;

    // 0x18100dd7f: xor r9, r8
    r9 = v4917;

    // 0x18100dd86: mov rcx, r9
    rcx = v4941;

    // 0x18100dd8d: mov r10, r9
    r10 = v4941;

    // 0x18100ddbd: mov r10, rcx
    r10 = v5010;

    // 0x18100ddce: mov r8, r11
    r8 = v4921;

    // 0x18100ddd1: xor r8, rax
    r8 = v5030;

    // 0x18100ddd8: mov rcx, r8
    rcx = v5041;

    // 0x18100dddf: mov r11, r8
    r11 = v5041;

    // 0x18100ddfa: add rdi, rdx
    rdi = v4902;

    // 0x18100ddfd: mov rax, r11
    rax = v5081;

    // 0x18100de1e: mov r10, qword ptr [rbp - 0x98]
    r10 = v3097;

    // 0x18100de25: mov r8, r10
    r8 = v5133;

    // 0x18100de28: xor r8, rax
    r8 = v5131;

    // 0x18100de2f: mov rcx, r8
    rcx = v5144;

    // 0x18100de36: mov rdx, r8
    rdx = v5144;

    // 0x18100de40: add r9, rdi
    r9 = v5099;

    // 0x18100de54: mov rdi, r10
    rdi = v5133;

    // 0x18100de57: xor rdi, rax
    rdi = v5192;

    // 0x18100de5e: mov rcx, rdi
    rcx = v5203;

    // 0x18100de65: mov r8, rdi
    r8 = v5203;

    // 0x18100deba: mov r15, r10
    r15 = v5133;

    // 0x18100debd: xor r10, r8
    r10 = v5316;

    // 0x18100dec4: mov rcx, r10
    rcx = v5327;

    // 0x18100decb: mov r11, r10
    r11 = v5327;

    // 0x18100defe: mov r10, r15
    r10 = v5318;

    // 0x18100df01: xor r10, r8
    r10 = v5400;

    // 0x18100df08: mov rcx, r10
    rcx = v5411;

    // 0x18100df0f: mov r11, r10
    r11 = v5411;

    // 0x18100df41: mov r11, r15
    r11 = v5318;

    // 0x18100df44: xor r11, r10
    r11 = v5477;

    // 0x18100df4b: mov rcx, r11
    rcx = v5488;

    // 0x18100df52: mov r8, r11
    r8 = v5488;

    // 0x18100df73: sub r8, rdi
    r8 = v5560;

    // 0x18100df80: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3379;

    // 0x18100df84: mov r10, rsi
    r10 = v5578;

    // 0x18100df87: xor r10, rdx
    r10 = t1;

    // 0x18100df8a: imul r10, rdx
    r10 = t2;

    // 0x18100df8e: mov rcx, r10
    rcx = v5589;

    // 0x18100df91: shr rcx, 0x3c
    rcx = t3;

    // 0x18100df95: mov rax, r10
    rax = v5589;

    // 0x18100df98: shr rax, 0x20
    rax = t4;

    // 0x18100df9c: shr rax, cl
    rax = t5;

    // 0x18100dfac: xor rax, r10
    rax = t6;

    // 0x18100dfaf: imul rax, rdx
    rax = t7;

    // 0x18100dfbd: mov r8, rsi
    r8 = v5578;

    // 0x18100dfc0: xor r8, rdx
    r8 = t8;

    // 0x18100dfc3: imul r8, rdx
    r8 = t9;

    // 0x18100dfc7: mov rcx, r8
    rcx = v5650;

    // 0x18100dfca: shr rcx, 0x3c
    rcx = t10;

    // 0x18100dfce: mov r10, r8
    r10 = v5650;

    // 0x18100dfd1: shr r10, 0x20
    r10 = t11;

    // 0x18100dfd5: shr r10, cl
    r10 = t12;

    // 0x18100dfd8: xor r10, r8
    r10 = t13;

    // 0x18100dfdb: imul r10, rdx
    r10 = t14;

    // 0x18100dfdf: xor r10, rax
    r10 = t15;

    // 0x18100dfec: xor r8, r10
    r8 = t16;

    // 0x18100dff9: mov r10, rsi
    r10 = v5578;

    // 0x18100dffc: xor r10, rdx
    r10 = t17;

    // 0x18100dfff: imul r10, rdx
    r10 = t18;

    // 0x18100e003: mov rcx, r10
    rcx = v5717;

    // 0x18100e006: shr rcx, 0x3c
    rcx = t19;

    // 0x18100e00a: mov r11, r10
    r11 = v5717;

    // 0x18100e00d: shr r11, 0x20
    r11 = t20;

    // 0x18100e011: shr r11, cl
    r11 = t21;

    // 0x18100e014: xor r11, r10
    r11 = t22;

    // 0x18100e017: imul r11, rdx
    r11 = t23;

    // 0x18100e01b: xor r11, rax
    r11 = t24;

    // 0x18100e028: xor rcx, r11
    rcx = t25;

    // 0x18100e032: mov r13, qword ptr [rbp - 0x10]
    r13 = v3017;

    // 0x18100e03d: add rdx, r9
    rdx = v5173;

    // 0x18100e059: or rcx, r8
    rcx = t26;

    // 0x18100e05c: sete bl
    rbx = t27;

    // 0x18100e069: mov r11, rsi
    r11 = v5578;

    // 0x18100e06c: xor r11, r8
    r11 = t28;

    // 0x18100e06f: imul r11, r8
    r11 = t29;

    // 0x18100e073: mov rcx, r11
    rcx = v5845;

    // 0x18100e076: shr rcx, 0x3c
    rcx = t30;

    // 0x18100e07a: mov r14, r11
    r14 = v5845;

    // 0x18100e07d: shr r14, 0x20
    r14 = t31;

    // 0x18100e081: shr r14, cl
    r14 = t32;

    // 0x18100e087: xor r14, r11
    r14 = t33;

    // 0x18100e08a: imul r14, r8
    r14 = t34;

    // 0x18100e08e: xor r14, rax
    r14 = t35;

    // 0x18100e0a1: sete r8b
    r8 = t36;

    // 0x18100e0b5: mov rbx, rsi
    rbx = v5578;

    // 0x18100e0b8: mov r14, rsi
    r14 = v5578;

    // 0x18100e0bb: xor rbx, r11
    rbx = t37;

    // 0x18100e0be: imul rbx, r11
    rbx = t38;

    // 0x18100e0c2: mov rcx, rbx
    rcx = v5940;

    // 0x18100e0c5: shr rcx, 0x3c
    rcx = t39;

    // 0x18100e0c9: mov r13, rbx
    r13 = v5940;

    // 0x18100e0cc: shr r13, 0x20
    r13 = t40;

    // 0x18100e0d0: shr r13, cl
    r13 = t41;

    // 0x18100e0d3: xor r13, rbx
    r13 = t42;

    // 0x18100e0d6: imul r13, r11
    r13 = t43;

    // 0x18100e0da: xor r13, rax
    r13 = t44;

    // 0x18100e0dd: mov rax, r13
    rax = v5980;

    // 0x18100e0e0: sub rax, r9
    rax = t45;

    // 0x18100e0e3: sub rax, rdi
    rax = v5989;

    // 0x18100e0e6: sub rax, r15
    rax = v5997;

    // 0x18100e0e9: sub rax, r10
    rax = v6005;

    // 0x18100e0f6: add rcx, rax
    rcx = t46;

    // 0x18100e0f9: mov rax, qword ptr [rbp - 0x70]
    rax = v3327;

    // 0x18100e100: add rdx, r10
    rdx = v6033;

    // 0x18100e114: add rsi, rcx
    rsi = v6051;

    // 0x18100e11f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4614;

    // 0x18100e12a: mov bl, byte ptr [rbp - 0x50]
    rbx = t47;

    // 0x18100e12d: mov edx, ebx
    rdx = t48;

    // 0x18100e12f: or dl, byte ptr [rbp - 1]
    rdx = t49;

    // 0x18100e147: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3935;

    // 0x18100e180: add rax, r13
    rax = t50;

    // 0x18100e183: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5808;

    // 0x18100e192: sub rax, rdx
    rax = v6204;

    // 0x18100e19f: add rdx, rax
    rdx = t51;

    // 0x18100e1ad: or r8, rcx
    r8 = v6212;

    // 0x18100e1b0: mov r12, qword ptr [rbp - 0x60]
    r12 = v4874;

    // 0x18100e1b4: or r12, qword ptr [rbp - 0x28]
    r12 = v6269;

    // 0x18100e1b8: mov rax, r12
    rax = v6271;

    // 0x18100e1bb: mov r9, r12
    r9 = v6271;

    // 0x18100e1be: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3353;

    // 0x18100e1c2: imul rax, rdx
    rax = v6282;

    // 0x18100e1d4: imul rax, rcx
    rax = t52;

    // 0x18100e1db: imul rcx, rdx
    rcx = t53;

    // 0x18100e1ed: imul r11, rdx
    r11 = t54;

    // 0x18100e1f1: add r11, rax
    r11 = t55;

    // 0x18100e1fe: imul rdx, rcx
    rdx = t56;

    // 0x18100e202: add rdx, rax
    rdx = t57;

    // 0x18100e220: mov r13, r14
    r13 = v5931;

    // 0x18100e223: imul rdx, r14
    rdx = t58;

    // 0x18100e227: sub r13, rcx
    r13 = t59;

    // 0x18100e234: add r13, rax
    r13 = t60;

    // 0x18100e237: mov rdi, r12
    rdi = v6271;

    // 0x18100e23a: imul rdi, r13
    rdi = v6393;

    // 0x18100e24b: lea rsi, [rcx + rdi]
    rsi = t61;

    // 0x18100e253: sub r10, rsi
    r10 = t62;

    // 0x18100e260: add rsi, r10
    rsi = t63;

    // 0x18100e268: sub rdx, rsi
    rdx = v6379;

    // 0x18100e26b: sub rdx, rcx
    rdx = t64;

    // 0x18100e26e: sub rdx, rdi
    rdx = t65;

    // 0x18100e271: add rdx, rax
    rdx = t66;

    // 0x18100e274: sub r13, rsi
    r13 = v6393;

    // 0x18100e27a: mov eax, ebx
    rax = t67;

    // 0x18100e27c: or al, byte ptr [rbp - 0x80]
    rax = t68;

    // 0x18100e28f: imul rax, r12
    rax = v6518;

    // 0x18100e2a8: imul r12, r9
    r12 = v6537;

    // 0x18100e2ac: mov rdi, r9
    rdi = v6280;

    // 0x18100e2af: mov r15, qword ptr [rbp - 0x78]
    r15 = v3418;

    // 0x18100e2e5: add r9, rdi
    r9 = v6570;

    // 0x18100e2f6: add r15, rdi
    r15 = v6570;

    // 0x18100e30a: sub rbx, qword ptr [rbp - 0xa0]
    rbx = v6626;

    // 0x18100e31e: mov rax, qword ptr [rbp - 0x18]
    rax = v5273;

    // 0x18100e322: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5524;

    // 0x18100e326: or rax, rbx
    rax = v6653;

    // 0x18100e33e: sub r12, rdi
    r12 = v6545;

    // 0x18100e352: mov r10, qword ptr [rbp - 0x20]
    r10 = v6347;

    // 0x18100e356: sub r10, r11
    r10 = v6709;

    // 0x18100e361: or rbx, r8
    rbx = v6262;

    // 0x18100e368: sub r13, rdx
    r13 = v6491;

    // 0x18100e373: sub r15, r9
    r15 = v6616;

    // 0x18100e382: or r8, rax
    r8 = v6655;

    // 0x18100e391: or r8, rax
    r8 = v6804;

    // 0x18100e39c: add r8, qword ptr [rbp - 0x30]
    r8 = v4614;

    // 0x18100e3a0: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x18100e3a7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6063;

    // 0x18100e3b4: mov r8, qword ptr [rbp - 0x60]
    r8 = v6284;

    // 0x18100e3c2: imul r8, rbx
    r8 = t69;

    // 0x18100e3c6: add r8, qword ptr [rbp - 0x38]
    r8 = t70;

    // 0x18100e3ca: add r8, r11
    r8 = v6859;

    // 0x18100e3cd: add r10, r8
    r10 = v6867;

    // 0x18100e3d5: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3366;

    // 0x18100e3dc: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3405;

    // 0x18100e3e3: sub r8, r11
    r8 = t71;

    // 0x18100e3e9: mov r10, qword ptr [rbp - 0x20]
    r10 = v6727;

    // 0x18100e3ed: or rcx, r10
    rcx = v6906;

    // 0x18100e3f0: imul rcx, r8
    rcx = v6898;

    // 0x18100e3f4: add rcx, r11
    rcx = t72;

    // 0x18100e3fc: add rsi, qword ptr [rbp - 0x68]
    rsi = v6416;

    // 0x18100e400: add rsi, rdx
    rsi = v6945;

    // 0x18100e40d: add rcx, rsi
    rcx = t73;

    // 0x18100e410: add rcx, r13
    rcx = v6963;

    // 0x18100e41b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3935;

    // 0x18100e428: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3097;

    // 0x18100e42f: mov rdx, rsi
    rdx = v7007;

    // 0x18100e43c: or rcx, rdx
    rcx = v7018;

    // 0x18100e43f: or rax, qword ptr [rbp - 0x18]
    rax = v5273;

    // 0x18100e443: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4299;

    // 0x18100e451: mov rdx, rsi
    rdx = v7007;

    // 0x18100e457: add rcx, rax
    rcx = v7020;

    // 0x18100e45a: sub rdx, rax
    rdx = v7050;

    // 0x18100e461: add rdx, rcx
    rdx = v7058;

    // 0x18100e46c: mov rax, qword ptr [rbp - 0xb0]
    rax = v6553;

    // 0x18100e481: add rax, qword ptr [rbp - 0x50]
    rax = v6581;

    // 0x18100e485: add rax, r9
    rax = v6757;

    // 0x18100e488: add r15, rax
    r15 = v7113;

    // 0x18100e493: add r14, qword ptr [rbp - 0xa0]
    r14 = v4781;

    // 0x18100e4a2: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6214;

    // 0x18100e4a9: add rcx, qword ptr [rbp - 0xc8]
    rcx = v6139;

    // 0x18100e4bd: add rax, qword ptr [rbp - 0xc0]
    rax = v7171;

    // 0x18100e4e2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6167;

    // 0x18100e4e6: add rcx, rax
    rcx = v7212;

    // 0x18100e4f1: mov rax, qword ptr [rbp - 0x80]
    rax = v6520;

    // 0x18100e4fc: add rax, qword ptr [rbp - 0x78]
    rax = v7235;

    // 0x18100e500: add rax, rdi
    rax = v7243;

    // 0x18100e503: mov rcx, rax
    rcx = v7251;

    // 0x18100e51e: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7179;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7214;

    // 0x180390c4e: mov rsp, r12
    rsp = v6825;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t74;
    zmm0 = t75;
    zmm0 = t76;
    zmm0 = t77;
    zmm0 = t78;
    zmm0 = t79;
    zmm0 = t80;
    zmm0 = t81;
    zmm0 = t82;
    zmm0 = t83;
    zmm0 = 0x2e89edc2ff548198;

    // 0x180390c85: mov r12, rsp
    r12 = v8099;

    // 0x18040ca41: mov rbp, rsp
    rbp = v8191;

    // 0x18040ca44: sub rsp, 0x350
    rsp = 0x7fff001feb40;

    // 0x18040ca4b: mov rax, qword ptr [r12]
    rax = v8131;

    // 0x18040ca56: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v8152;

    // 0x18040ca7d: mov rsi, rdx
    rsi = v8254;

    // 0x18040caa8: imul rcx, rsi
    rcx = v8299;

    // 0x18040cabf: mov r8, rsi
    r8 = v8328;

    // 0x18040cae3: mov rdx, rsi
    rdx = v8347;

    // 0x18040cb14: mov rax, qword ptr [r12 + 0x38]
    rax = v6875;

    // 0x18040cb20: imul rsi, r8
    rsi = v8397;

    // 0x18040cb27: mov rax, qword ptr [r12 + 0x78]
    rax = v6926;

    // 0x18040cb33: mov rax, qword ptr [r12 + 0x80]
    rax = v6971;

    // 0x18040cb42: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18040cb51: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18040cb6f: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18040cb9c: mov r12, qword ptr [rsi + rcx]
    r12 = v6520;

    // 0x18040cbaa: mov rsi, r12
    rsi = v8574;

    // 0x18040cbb4: mov rcx, rsi
    rcx = v8587;

    // 0x18040cbbb: mov rax, rsi
    rax = v8587;

    // 0x18040cbcf: mov r8, r12
    r8 = v8574;

    // 0x18040cbd9: mov rcx, r8
    rcx = v8627;

    // 0x18040cbe0: mov r9, r8
    r9 = v8627;

    // 0x18040cc12: mov rdx, r12
    rdx = v8574;

    // 0x18040cc1c: mov rcx, rdx
    rcx = v8705;

    // 0x18040cc23: mov rsi, rdx
    rsi = v8705;

    // 0x18040cc37: mov r10, r9
    r10 = v8674;

    // 0x18040cc82: mov r8, r12
    r8 = v8574;

    // 0x18040cc8c: mov rcx, r8
    rcx = v8831;

    // 0x18040cc93: mov r9, r8
    r9 = v8831;

    // 0x18040cce9: mov r11, r12
    r11 = v8574;

    // 0x18040ccf3: mov rcx, r11
    rcx = v8939;

    // 0x18040ccfa: mov r8, r11
    r8 = v8939;

    // 0x18040cd22: mov r10, r12
    r10 = v8574;

    // 0x18040cd2c: mov rcx, r10
    rcx = v9000;

    // 0x18040cd33: mov rdx, r10
    rdx = v9000;

    // 0x18040cd51: mov r10, r12
    r10 = v8574;

    // 0x18040cd5b: mov rcx, r10
    rcx = v9058;

    // 0x18040cd62: mov r11, r10
    r11 = v9058;

    // 0x18040cdb7: mov r10, r12
    r10 = v8574;

    // 0x18040cdc1: mov rcx, r10
    rcx = v9175;

    // 0x18040cdc8: mov r11, r10
    r11 = v9175;

    // 0x18040cdcf: shr r11, cl
    r11 = v9190;

    // 0x18040cdf7: mov r10, rcx
    r10 = v9236;

    // 0x18040ce04: add r8, rdi
    r8 = v9249;

    // 0x18040ce07: add r14, r9
    r14 = v8776;

    // 0x18040ce1a: sub rax, r9
    rax = v9285;

    // 0x18040ce1d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8254;

    // 0x18040ce21: imul r8, rdi
    r8 = v9275;

    // 0x18040ce2b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8328;

    // 0x18040ce2f: imul rax, rbx
    rax = v9307;

    // 0x18040ce4a: mov rcx, r9
    rcx = v9346;

    // 0x18040ce5d: mov r11, r10
    r11 = v9247;

    // 0x18040ce6e: add rax, rdx
    rax = v9374;

    // 0x18040ce93: add rcx, rsi
    rcx = v9386;

    // 0x18040cea6: sub rdx, rsi
    rdx = v9435;

    // 0x18040cea9: mov r14, rdi
    r14 = v9301;

    // 0x18040ceac: imul rax, rdi
    rax = v9425;

    // 0x18040ceb6: imul rdx, rbx
    rdx = v9457;

    // 0x18040ceba: mov rdi, rbx
    rdi = v9323;

    // 0x18040ced4: mov rbx, r9
    rbx = v9346;

    // 0x18040ced7: mov rcx, r9
    rcx = v9346;

    // 0x18040cef8: add rdx, rsi
    rdx = v9533;

    // 0x18040cf1c: add rcx, r9
    rcx = v9545;

    // 0x18040cf28: sub rsi, r9
    rsi = v9598;

    // 0x18040cf2b: imul rdx, r14
    rdx = v9590;

    // 0x18040cf35: imul rsi, rdi
    rsi = v9618;

    // 0x18040cf4d: mov rcx, rbx
    rcx = v9507;

    // 0x18040cf6e: add rdx, rsi
    rdx = v9690;

    // 0x18040cf93: add rcx, r9
    rcx = v9702;

    // 0x18040cf9f: sub rsi, r9
    rsi = v9749;

    // 0x18040cfa2: imul rdx, r14
    rdx = v9741;

    // 0x18040cfac: imul rsi, rdi
    rsi = v9769;

    // 0x18040cfc4: mov rcx, rbx
    rcx = v9507;

    // 0x18040cfe5: add rdx, rsi
    rdx = v9841;

    // 0x18040d00a: add rcx, r9
    rcx = v9853;

    // 0x18040d016: sub rsi, r9
    rsi = v9900;

    // 0x18040d019: imul rdx, r14
    rdx = v9892;

    // 0x18040d023: imul rsi, rdi
    rsi = v9920;

    // 0x18040d03b: mov rcx, rbx
    rcx = v9507;

    // 0x18040d05c: add rdx, rsi
    rdx = v9992;

    // 0x18040d081: add rcx, r9
    rcx = v10004;

    // 0x18040d08d: sub rsi, r9
    rsi = v10051;

    // 0x18040d090: imul rdx, r14
    rdx = v10043;

    // 0x18040d09a: imul rsi, rdi
    rsi = v10071;

    // 0x18040d0a5: mov rax, rbx
    rax = v9507;

    // 0x18040d0ab: mov rcx, r15
    rcx = v8902;

    // 0x18040d0b6: mov rbx, r11
    rbx = v9368;

    // 0x18040d0b9: sub rax, rcx
    rax = v10126;

    // 0x18040d0bc: mov rsi, r10
    rsi = v9433;

    // 0x18040d0c2: sub rsi, rcx
    rsi = v10142;

    // 0x18040d0c5: add rcx, r12
    rcx = v8574;

    // 0x18040d0cc: add rcx, rax
    rcx = v10158;

    // 0x18040d0d6: sub rsi, rax
    rsi = v10150;

    // 0x18040d0d9: mov r10, rsi
    r10 = v10189;

    // 0x18040d113: imul rsi, r14
    rsi = v10227;

    // 0x18040d121: imul r10, rdi
    r10 = v10197;

    // 0x18040d12c: mov r10, rdi
    r10 = v9477;

    // 0x18040d134: mov r14, r12
    r14 = v8574;

    // 0x18040d143: mov r11, r12
    r11 = v8574;

    // 0x18040d184: mov r8, r12
    r8 = v8574;

    // 0x18040d1c7: mov rsi, rcx
    rsi = v10475;

    // 0x18040d1dc: add rax, rsi
    rax = v10466;

    // 0x18040d1ea: sub rcx, rsi
    rcx = v10529;

    // 0x18040d1ed: sub r9, rsi
    r9 = v10502;

    // 0x18040d1f0: mov r12, qword ptr [rbp - 0x70]
    r12 = v8254;

    // 0x18040d1f8: add rax, rcx
    rax = v10510;

    // 0x18040d202: sub r9, rcx
    r9 = v10541;

    // 0x18040d205: imul r9, r10
    r9 = v10574;

    // 0x18040d27d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9479;

    // 0x18040d2a8: mov rsi, rcx
    rsi = v10782;

    // 0x18040d2b9: add rax, rsi
    rax = v10773;

    // 0x18040d2c0: sub rcx, rsi
    rcx = v10814;

    // 0x18040d2c3: sub r9, rsi
    r9 = v10798;

    // 0x18040d2ca: add rax, rcx
    rax = v10806;

    // 0x18040d2d4: sub r9, rcx
    r9 = v10826;

    // 0x18040d2d7: mov r12, rdi
    r12 = v10753;

    // 0x18040d2dd: mov r8, qword ptr [rbp - 0x148]
    r8 = v10365;

    // 0x18040d2f2: mov rsi, r8
    rsi = v10869;

    // 0x18040d2fa: mov r8, rcx
    r8 = v10889;

    // 0x18040d306: mov rbx, rax
    rbx = v10915;

    // 0x18040d30d: mov rax, rsi
    rax = v10891;

    // 0x18040d323: mov rdx, rax
    rdx = v10935;

    // 0x18040d342: imul r9, r10
    r9 = v10857;

    // 0x18040d35a: mov r15, rcx
    r15 = v10889;

    // 0x18040d492: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9638;

    // 0x18040d4b6: mov r8, qword ptr [rbp - 0x70]
    r8 = v8254;

    // 0x18040d4c5: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8574;

    // 0x18040d4df: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10309;

    // 0x18040d4e5: mov rsi, rdx
    rsi = v11588;

    // 0x18040d521: mov rdx, rcx
    rdx = v11668;

    // 0x18040d533: add rax, rdx
    rax = v11659;

    // 0x18040d53e: sub rcx, rdx
    rcx = v11700;

    // 0x18040d541: sub rsi, rdx
    rsi = v11684;

    // 0x18040d548: add rax, rcx
    rax = v11692;

    // 0x18040d552: sub rsi, rcx
    rsi = v11712;

    // 0x18040d555: mov rcx, r9
    rcx = v11556;

    // 0x18040d5a7: imul rsi, qword ptr [rbp - 0x30]
    rsi = v11743;

    // 0x18040d5ed: mov rsi, rdi
    rsi = v11489;

    // 0x18040d651: mov rax, qword ptr [rbp - 0xa0]
    rax = v8574;

    // 0x18040d6c0: mov rbx, qword ptr [rbp - 0x60]
    rbx = v11489;

    // 0x18040d6ce: mov rsi, rcx
    rsi = v12289;

    // 0x18040d6e5: mov r8, r11
    r8 = v12320;

    // 0x18040d74b: mov r9, rcx
    r9 = v12485;

    // 0x18040d74e: mov rax, rbx
    rax = v12285;

    // 0x18040d837: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11489;

    // 0x18040d88c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12320;

    // 0x18040d8a4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9789;

    // 0x18040d8ba: mov r8, qword ptr [rbp - 0x28]
    r8 = v9940;

    // 0x18040d8d0: mov r9, qword ptr [rbp - 0x70]
    r9 = v8254;

    // 0x18040d8df: mov rax, qword ptr [rbp - 0xa0]
    rax = v8574;

    // 0x18040d8f8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10309;

    // 0x18040d8fe: mov rsi, rdx
    rsi = v13076;

    // 0x18040d93a: mov rdx, rcx
    rdx = v13156;

    // 0x18040d94c: add rax, rdx
    rax = v13147;

    // 0x18040d957: sub rcx, rdx
    rcx = v13188;

    // 0x18040d95a: sub rsi, rdx
    rsi = v13172;

    // 0x18040d961: add rax, rcx
    rax = v13180;

    // 0x18040d96b: sub rsi, rcx
    rsi = v13200;

    // 0x18040d96e: mov rax, rsi
    rax = v13231;

    // 0x18040d988: mov rbx, rcx
    rbx = v13272;

    // 0x18040d995: mov r11, rcx
    r11 = v13294;

    // 0x18040d9b2: mov r13, rdi
    r13 = v13332;

    // 0x18040d9bf: imul rax, qword ptr [rbp - 0x30]
    rax = v13239;

    // 0x18040d9ea: mov rax, r9
    rax = v13258;

    // 0x18040db1e: mov r9, qword ptr [rbp - 0x70]
    r9 = v8254;

    // 0x18040db2d: mov r12, qword ptr [rbp - 0xa0]
    r12 = v8574;

    // 0x18040db43: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10309;

    // 0x18040db5b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10414;

    // 0x18040db70: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10091;

    // 0x18040db98: mov rdx, rcx
    rdx = v14007;

    // 0x18040dbaa: add rax, rdx
    rax = v13998;

    // 0x18040dbb5: sub rcx, rdx
    rcx = v14039;

    // 0x18040dbb8: sub rsi, rdx
    rsi = v14023;

    // 0x18040dbbf: add rax, rcx
    rax = v14031;

    // 0x18040dbc9: sub rsi, rcx
    rsi = v14051;

    // 0x18040dbcc: mov r13, qword ptr [rbp - 0x160]
    r13 = v8226;

    // 0x18040dbe0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8415;

    // 0x18040dbf4: mov r10, rdi
    r10 = v13978;

    // 0x18040dc03: mov r11, rdi
    r11 = v14154;

    // 0x18040dc13: mov r9, rax
    r9 = v14177;

    // 0x18040dc1b: mov rdx, rax
    rdx = v14188;

    // 0x18040dc2e: mov rdi, rcx
    rdi = v14118;

    // 0x18040dc4c: mov r15, r9
    r15 = v14184;

    // 0x18040dc51: imul rsi, qword ptr [rbp - 0x30]
    rsi = v14082;

    // 0x18040dcdd: mov rdx, qword ptr [rbp - 0x168]
    rdx = v8343;

    // 0x18040dd1f: mov r11, r8
    r11 = v14564;

    // 0x18040dd2e: mov r9, rsi
    r9 = v14587;

    // 0x18040ddf5: mov r14, qword ptr [rbp - 0x70]
    r14 = v8254;

    // 0x18040de13: mov r10, qword ptr [rbp - 0x58]
    r10 = v10309;

    // 0x18040de2e: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v10414;

    // 0x18040de59: mov rsi, r11
    rsi = v15008;

    // 0x18040de5f: mov r9, qword ptr [rbp - 0x78]
    r9 = v8902;

    // 0x18040de67: add rsi, rcx
    rsi = v15001;

    // 0x18040de6a: mov r8, rsi
    r8 = v15026;

    // 0x18040de79: mov rcx, r10
    rcx = v15053;

    // 0x18040de9d: mov rax, r11
    rax = v15008;

    // 0x18040dea3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10130;

    // 0x18040deb1: add rcx, rax
    rcx = v15141;

    // 0x18040dec2: add r8, rcx
    r8 = v15034;

    // 0x18040decc: sub rax, rcx
    rax = v15167;

    // 0x18040df0d: imul rsi, r14
    rsi = v15241;

    // 0x18040df1b: mov r8, rdx
    r8 = v14479;

    // 0x18040df1e: mov rsi, r11
    rsi = v15008;

    // 0x18040df31: mov rcx, rsi
    rcx = v15286;

    // 0x18040df34: mov rdx, rsi
    rdx = v15286;

    // 0x18040df5c: add rcx, rsi
    rcx = v15340;

    // 0x18040df81: add r10, rdi
    r10 = v15352;

    // 0x18040df91: sub rsi, rdi
    rsi = v15399;

    // 0x18040df94: imul rcx, r14
    rcx = v15391;

    // 0x18040dfa1: imul rsi, qword ptr [rbp - 0x30]
    rsi = v15419;

    // 0x18040dfb0: mov rcx, qword ptr [rbp - 0x148]
    rcx = v10365;

    // 0x18040dfb7: mov r8, qword ptr [rbp - 0x60]
    r8 = v11489;

    // 0x18040dfbf: mov r9, qword ptr [rbp - 0xd0]
    r9 = v10865;

    // 0x18040dfca: mov r14, qword ptr [rbp - 0x68]
    r14 = v14141;

    // 0x18040dfce: mov rdx, qword ptr [rbp - 0x158]
    rdx = v12981;

    // 0x18040e029: mov r11, qword ptr [rbp - 0x138]
    r11 = v12967;

    // 0x18040e033: mov rdx, qword ptr [rbp - 0x130]
    rdx = v11839;

    // 0x18040e040: mov r12, qword ptr [rbp - 0x80]
    r12 = v14118;

    // 0x18040e076: mov r9, rdx
    r9 = v15641;

    // 0x18040e0b8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13272;

    // 0x18040e0c3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10937;

    // 0x18040e0d3: mov rdx, r15
    rdx = v14266;

    // 0x18040e0d8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v15194;

    // 0x18040e0df: imul rcx, qword ptr [rbp - 0x30]
    rcx = v15987;

    // 0x18040e102: mov rdi, qword ptr [rbp - 0x178]
    rdi = v15576;

    // 0x18040e115: mov r15, qword ptr [rbp - 0x50]
    r15 = v15673;

    // 0x18040e123: mov r15, qword ptr [rbp - 0x88]
    r15 = v15732;

    // 0x18040e16c: mov rax, qword ptr [rbp - 0x100]
    rax = v12289;

    // 0x18040e195: mov rax, qword ptr [rbp - 0x18]
    rax = v13294;

    // 0x18040e1a1: mov rax, r13
    rax = v16015;

    // 0x18040e1b1: mov rcx, rax
    rcx = v16290;

    // 0x18040e1cf: mov rdx, rdi
    rdx = v16033;

    // 0x18040e1d9: mov r12, qword ptr [rbp - 0x20]
    r12 = v15950;

    // 0x18040e1f4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v16051;

    // 0x18040e212: mov rax, qword ptr [rbp - 0xb0]
    rax = v12041;

    // 0x18040e222: mov r10, rdx
    r10 = v16364;

    // 0x18040e253: mov rsi, qword ptr [rbp - 0x88]
    rsi = v16083;

    // 0x18040e2b9: mov r9, qword ptr [rbp - 0x48]
    r9 = v16113;

    // 0x18040e2d2: mov r13, r9
    r13 = v16709;

    // 0x18040e2df: mov rdi, qword ptr [rbp - 0x210]
    rdi = v16243;

    // 0x18040e2f8: mov r9, qword ptr [rbp - 0x208]
    r9 = v16417;

    // 0x18040e336: mov r15, qword ptr [rbp - 0x218]
    r15 = v14188;

    // 0x18040e34e: mov r8, qword ptr [rbp - 0x18]
    r8 = v16264;

    // 0x18040e38a: mov r13, qword ptr [rbp - 0x48]
    r13 = v16895;

    // 0x18040e39c: mov rcx, r8
    rcx = v16937;

    // 0x18040e3d9: mov r15, rcx
    r15 = v17177;

    // 0x18040e3dc: mov rcx, qword ptr [rbp - 0x130]
    rcx = v16159;

    // 0x18040e43b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v15908;

    // 0x18040e469: mov rdx, qword ptr [rbp - 0x68]
    rdx = v14141;

    // 0x18040e46d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v11489;

    // 0x18040e474: mov rcx, qword ptr [rbp - 0x170]
    rcx = v10889;

    // 0x18040e47d: mov r14, qword ptr [rbp - 0x220]
    r14 = v13258;

    // 0x18040e497: mov r8, qword ptr [rbp - 0x158]
    r8 = v12981;

    // 0x18040e4b7: mov r11, qword ptr [rbp - 0x148]
    r11 = v10365;

    // 0x18040e4d7: mov rcx, qword ptr [rbp - 0x138]
    rcx = v12967;

    // 0x18040e4fe: mov rcx, qword ptr [rbp - 0x180]
    rcx = v12493;

    // 0x18040e505: mov r11, r14
    r11 = v17482;

    // 0x18040e52c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v14521;

    // 0x18040e576: mov rdx, r15
    rdx = v17431;

    // 0x18040e5a6: mov rbx, qword ptr [rbp - 0x20]
    rbx = v17598;

    // 0x18040e5e9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13332;

    // 0x18040e5f3: mov rax, qword ptr [rbp - 0x100]
    rax = v12289;

    // 0x18040e5fa: mov r9, qword ptr [rbp - 0x90]
    r9 = v14210;

    // 0x18040e610: mov r10, rdx
    r10 = v18135;

    // 0x18040e63c: mov rax, qword ptr [rbp - 0xf0]
    rax = v14587;

    // 0x18040e69e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v17959;

    // 0x18040e6fb: mov r8, qword ptr [rbp - 0x150]
    r8 = v17989;

    // 0x18040e70c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v12289;

    // 0x18040e719: mov rcx, qword ptr [rbp - 0x90]
    rcx = v14210;

    // 0x18040e780: mov rdi, qword ptr [rbp - 0x128]
    rdi = v18019;

    // 0x18040e792: mov rcx, qword ptr [rbp - 0x28]
    rcx = v18135;

    // 0x18040e7ba: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v18380;

    // 0x18040e81b: mov rcx, rbx
    rcx = v18802;

    // 0x18040e897: mov rdx, qword ptr [rbp - 0x10]
    rdx = v18063;

    // 0x18040e8f1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v17849;

    // 0x18040e914: mov rsi, rdx
    rsi = v19317;

    // 0x18040e91d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v17879;

    // 0x18040e921: mov rdi, qword ptr [rbp - 0x58]
    rdi = v17370;

    // 0x18040e94c: mov r13, qword ptr [rbp - 0x160]
    r13 = v8226;

    // 0x18040e970: mov rsi, qword ptr [rbp - 0x228]
    rsi = v15286;

    // 0x18040e97e: mov rdi, rsi
    rdi = v19453;

    // 0x18040e98e: mov r14, qword ptr [rbp - 0xa8]
    r14 = v10130;

    // 0x18040e9a3: add rdi, rsi
    rdi = v19479;

    // 0x18040e9a6: mov r10, qword ptr [rbp - 0x78]
    r10 = v8902;

    // 0x18040e9ae: add r8, rcx
    r8 = v19423;

    // 0x18040e9be: sub rdx, rcx
    rdx = v19519;

    // 0x18040e9c1: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8254;

    // 0x18040e9c5: imul rdi, rbx
    rdi = v19511;

    // 0x18040e9d6: imul rdx, qword ptr [rbp - 0x30]
    rdx = v19541;

    // 0x18040e9e5: mov r12, qword ptr [rbp - 0x158]
    r12 = v12981;

    // 0x18040e9ec: mov rdi, r12
    rdi = v19571;

    // 0x18040e9f6: mov rcx, rdi
    rcx = v19582;

    // 0x18040e9fd: mov rax, rdi
    rax = v19582;

    // 0x18040ea1f: mov rsi, r12
    rsi = v19571;

    // 0x18040ea29: mov rcx, rsi
    rcx = v19652;

    // 0x18040ea30: mov rdi, rsi
    rdi = v19652;

    // 0x18040ea5b: mov r8, r12
    r8 = v19571;

    // 0x18040ea65: mov rcx, r8
    rcx = v19720;

    // 0x18040ea6c: mov rsi, r8
    rsi = v19720;

    // 0x18040ea8a: mov r8, r12
    r8 = v19571;

    // 0x18040ea94: mov rcx, r8
    rcx = v19778;

    // 0x18040ea9b: mov r9, r8
    r9 = v19778;

    // 0x18040eb14: mov r9, r12
    r9 = v19571;

    // 0x18040eb1e: mov rcx, r9
    rcx = v19945;

    // 0x18040eb25: mov r8, r9
    r8 = v19945;

    // 0x18040eb57: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8574;

    // 0x18040eb5e: mov rdi, r9
    rdi = v20013;

    // 0x18040eb68: mov rcx, rdi
    rcx = v20024;

    // 0x18040eb6f: mov r8, rdi
    r8 = v20024;

    // 0x18040eb92: sub r8, rdx
    r8 = v20082;

    // 0x18040eba6: add rax, rdx
    rax = v20089;

    // 0x18040ebb3: mov rsi, r9
    rsi = v20013;

    // 0x18040ebbd: mov rcx, rsi
    rcx = v20134;

    // 0x18040ebc4: mov rdi, rsi
    rdi = v20134;

    // 0x18040ebf9: sub rdx, rax
    rdx = v20212;

    // 0x18040ebfc: imul rdx, rcx
    rdx = v20214;

    // 0x18040ec00: sub rdi, rax
    rdi = v20174;

    // 0x18040ec10: mov r11, qword ptr [rbp - 0x1e0]
    r11 = v8522;

    // 0x18040ec17: mov r10, r11
    r10 = v20244;

    // 0x18040ec21: mov rcx, r10
    rcx = v20255;

    // 0x18040ec28: mov rsi, r10
    rsi = v20255;

    // 0x18040ec50: mov r9, r11
    r9 = v20244;

    // 0x18040ec5a: mov rcx, r9
    rcx = v20316;

    // 0x18040ec61: mov r10, r9
    r10 = v20316;

    // 0x18040ec68: shr r10, cl
    r10 = v20331;

    // 0x18040ec72: mov rcx, r14
    rcx = v19473;

    // 0x18040eca2: mov r10, r11
    r10 = v20244;

    // 0x18040eca5: mov r14, r11
    r14 = v20244;

    // 0x18040ecaf: mov rcx, r10
    rcx = v20419;

    // 0x18040ecb6: mov r11, r10
    r11 = v20419;

    // 0x18040ece8: mov r10, r14
    r10 = v20410;

    // 0x18040eceb: mov r12, r14
    r12 = v20410;

    // 0x18040ecf5: mov rcx, r10
    rcx = v20505;

    // 0x18040ecfc: mov r11, r10
    r11 = v20505;

    // 0x18040ed06: mov rcx, qword ptr [rbp - 0x280]
    rcx = v10170;

    // 0x18040ed0d: mov r14, qword ptr [rbp - 0x278]
    r14 = v10249;

    // 0x18040ed14: mov r15, qword ptr [rbp - 0x270]
    r15 = v10268;

    // 0x18040ed42: mov r10, rcx
    r10 = v20590;

    // 0x18040ed53: mov r9, r12
    r9 = v20496;

    // 0x18040ed5d: mov rcx, r9
    rcx = v20621;

    // 0x18040ed64: mov r11, r9
    r11 = v20621;

    // 0x18040ed7f: mov rcx, r11
    rcx = v20661;

    // 0x18040ed82: sub rcx, rax
    rcx = v20679;

    // 0x18040ed88: sub rcx, r8
    rcx = v20689;

    // 0x18040ed9c: lea r15, [rdx + r8]
    r15 = v20222;

    // 0x18040eda0: lea r9, [r15 + rax]
    r9 = v20719;

    // 0x18040eda4: add r9, r11
    r9 = v20721;

    // 0x18040edb1: mov r12, qword ptr [rbp - 0x320]
    r12 = v8535;

    // 0x18040edb8: mov rbx, r12
    rbx = v20733;

    // 0x18040edbb: xor rbx, r10
    rbx = t84;

    // 0x18040edbe: imul rbx, r10
    rbx = t85;

    // 0x18040edc2: mov rcx, rbx
    rcx = v20744;

    // 0x18040edc5: shr rcx, 0x3c
    rcx = t86;

    // 0x18040edc9: mov rdi, rbx
    rdi = v20744;

    // 0x18040edcc: shr rdi, 0x20
    rdi = t87;

    // 0x18040edd0: shr rdi, cl
    rdi = t88;

    // 0x18040ede0: xor rdi, rbx
    rdi = t89;

    // 0x18040ede3: imul rdi, r10
    rdi = t90;

    // 0x18040edf1: mov rbx, r12
    rbx = v20733;

    // 0x18040edf4: xor rbx, r10
    rbx = t91;

    // 0x18040edf7: imul rbx, r10
    rbx = t92;

    // 0x18040edfb: mov rcx, rbx
    rcx = v20805;

    // 0x18040edfe: shr rcx, 0x3c
    rcx = t93;

    // 0x18040ee02: mov r9, rbx
    r9 = v20805;

    // 0x18040ee05: shr r9, 0x20
    r9 = t94;

    // 0x18040ee09: shr r9, cl
    r9 = t95;

    // 0x18040ee0c: xor r9, rbx
    r9 = t96;

    // 0x18040ee0f: imul r9, r10
    r9 = t97;

    // 0x18040ee13: xor r9, rdi
    r9 = t98;

    // 0x18040ee20: mov rbx, r12
    rbx = v20733;

    // 0x18040ee23: xor rbx, r10
    rbx = t99;

    // 0x18040ee26: imul rbx, r10
    rbx = t100;

    // 0x18040ee2a: mov rcx, rbx
    rcx = v20863;

    // 0x18040ee2d: shr rcx, 0x3c
    rcx = t101;

    // 0x18040ee31: mov r14, rbx
    r14 = v20863;

    // 0x18040ee34: shr r14, 0x20
    r14 = t102;

    // 0x18040ee38: shr r14, cl
    r14 = t103;

    // 0x18040ee45: xor rcx, r9
    rcx = t104;

    // 0x18040ee48: xor r14, rbx
    r14 = t105;

    // 0x18040ee4b: imul r14, r10
    r14 = t106;

    // 0x18040ee4f: xor r14, rdi
    r14 = t107;

    // 0x18040ee5c: xor r9, r14
    r9 = t108;

    // 0x18040ee62: mov r13, qword ptr [rbp - 0x30]
    r13 = v8328;

    // 0x18040ee71: imul rsi, r10
    rsi = v20775;

    // 0x18040ee75: or r9, rcx
    r9 = t109;

    // 0x18040ee78: sete bl
    rbx = t110;

    // 0x18040ee85: mov r10, r12
    r10 = v20733;

    // 0x18040ee88: xor r10, r9
    r10 = t111;

    // 0x18040ee8b: imul r10, r9
    r10 = t112;

    // 0x18040ee8f: mov rcx, r10
    rcx = v20976;

    // 0x18040ee92: shr rcx, 0x3c
    rcx = t113;

    // 0x18040ee96: mov r14, r10
    r14 = v20976;

    // 0x18040ee99: shr r14, 0x20
    r14 = t114;

    // 0x18040ee9d: shr r14, cl
    r14 = t115;

    // 0x18040eea0: and bl, r13b
    rbx = t116;

    // 0x18040eea3: xor r14, r10
    r14 = t117;

    // 0x18040eea6: imul r14, r9
    r14 = t118;

    // 0x18040eeaa: xor r14, rdi
    r14 = t119;

    // 0x18040eebd: sete r9b
    r9 = t120;

    // 0x18040eec1: mov r13, r9
    r13 = v21047;

    // 0x18040eece: mov r14, r12
    r14 = v20733;

    // 0x18040eed1: xor r14, r9
    r14 = t121;

    // 0x18040eed4: imul r14, r9
    r14 = t122;

    // 0x18040eed8: mov rcx, r14
    rcx = v21062;

    // 0x18040eedb: shr rcx, 0x3c
    rcx = t123;

    // 0x18040eedf: mov r10, r14
    r10 = v21062;

    // 0x18040eee2: shr r10, 0x20
    r10 = t124;

    // 0x18040eee6: shr r10, cl
    r10 = t125;

    // 0x18040eee9: movzx ecx, bl
    rcx = t126;

    // 0x18040eeec: and r13d, ecx
    r13 = t127;

    // 0x18040eef3: xor r10, r14
    r10 = t128;

    // 0x18040eef6: imul r10, r9
    r10 = t129;

    // 0x18040eefa: xor r10, rdi
    r10 = t130;

    // 0x18040eefd: sub r10, rax
    r10 = v21125;

    // 0x18040ef00: sub r10, rdx
    r10 = t131;

    // 0x18040ef03: sub r10, r8
    r10 = v21140;

    // 0x18040ef06: sub r10, r11
    r10 = v21148;

    // 0x18040ef09: sub r10, rsi
    r10 = t132;

    // 0x18040ef16: add rcx, r10
    rcx = t133;

    // 0x18040ef19: add rax, qword ptr [rbp - 0x200]
    rax = v8213;

    // 0x18040ef23: add rax, r11
    rax = v21190;

    // 0x18040ef36: imul rcx, r13
    rcx = t134;

    // 0x18040ef3a: add rdx, rcx
    rdx = t135;

    // 0x18040ef44: mov r12, qword ptr [rbp - 0x60]
    r12 = v11489;

    // 0x18040efd3: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v10610;

    // 0x18040efda: mov rdx, qword ptr [rbp - 0x2d8]
    rdx = v10653;

    // 0x18040f04a: mov r11, qword ptr [rbp - 0x300]
    r11 = v10555;

    // 0x18040f051: mov rbx, qword ptr [rbp - 0x2f8]
    rbx = v10582;

    // 0x18040f08e: mov r9, qword ptr [rbp - 0x2b0]
    r9 = v11256;

    // 0x18040f095: mov r10, qword ptr [rbp - 0x290]
    r10 = v11541;

    // 0x18040f0a8: mov r10, qword ptr [rbp - 0x2e8]
    r10 = v10838;

    // 0x18040f0af: mov r11, qword ptr [rbp - 0x2c8]
    r11 = v11021;

    // 0x18040f0e3: or rax, rsi
    rax = v21852;

    // 0x18040f0e6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v20939;

    // 0x18040f0f1: or rdx, qword ptr [rbp - 0x70]
    rdx = v21868;

    // 0x18040f0f5: or rdx, qword ptr [rbp - 0x30]
    rdx = t136;

    // 0x18040f0f9: or rdx, qword ptr [rbp - 0xa8]
    rdx = v21882;

    // 0x18040f100: mov rcx, rdx
    rcx = v21889;

    // 0x18040f103: mov r13, rdx
    r13 = v21889;

    // 0x18040f106: mov r15, qword ptr [rbp - 0x78]
    r15 = v8902;

    // 0x18040f10a: or rcx, r15
    rcx = v21896;

    // 0x18040f10d: mov r14, qword ptr [rbp - 0x18]
    r14 = v20053;

    // 0x18040f111: or rcx, r14
    rcx = v21902;

    // 0x18040f114: mov rdx, qword ptr [rbp - 0x188]
    rdx = v8445;

    // 0x18040f11b: sub rdx, rax
    rdx = t137;

    // 0x18040f11e: imul rdx, rcx
    rdx = t138;

    // 0x18040f122: add rdx, rax
    rdx = t139;

    // 0x18040f136: mov r12, qword ptr [rbp - 0x160]
    r12 = v8226;

    // 0x18040f140: mov rcx, qword ptr [rbp - 0x330]
    rcx = v8470;

    // 0x18040f147: sub rcx, rdx
    rcx = t140;

    // 0x18040f154: add rax, rcx
    rax = t141;

    // 0x18040f161: mov r11, qword ptr [rbp - 0xa0]
    r11 = v8574;

    // 0x18040f168: mov r9, r11
    r9 = v21984;

    // 0x18040f172: mov rcx, r9
    rcx = v21995;

    // 0x18040f179: mov r8, r9
    r8 = v21995;

    // 0x18040f194: mov rcx, r11
    rcx = v22033;

    // 0x18040f19b: mov rsi, r11
    rsi = v22033;

    // 0x18040f1a2: shr rsi, cl
    rsi = v22048;

    // 0x18040f1b6: mov rcx, r14
    rcx = v21909;

    // 0x18040f1b9: mov r10, r14
    r10 = v21909;

    // 0x18040f1d0: sub rdi, rcx
    rdi = v22108;

    // 0x18040f1e0: sub rax, rcx
    rax = v21974;

    // 0x18040f1e3: add rcx, rdx
    rcx = v21955;

    // 0x18040f1ea: sub rax, r8
    rax = v22134;

    // 0x18040f1ed: add rcx, r8
    rcx = v22142;

    // 0x18040f1fd: imul rax, r13
    rax = t142;

    // 0x18040f208: add rdx, rax
    rdx = t143;

    // 0x18040f236: mov r9, qword ptr [rbp - 0x168]
    r9 = v8343;

    // 0x18040f240: mov r14, qword ptr [rbp - 0x338]
    r14 = v8483;

    // 0x18040f247: sub r14, rax
    r14 = t144;

    // 0x18040f254: add r14, rcx
    r14 = t145;

    // 0x18040f257: mov rcx, r10
    rcx = v22093;

    // 0x18040f26f: mov r8, r9
    r8 = v22242;

    // 0x18040f272: mov r12, r9
    r12 = v22242;

    // 0x18040f279: mov r11, rdi
    r11 = v22234;

    // 0x18040f29e: mov r11, r12
    r11 = v22300;

    // 0x18040f2f1: sub rsi, rcx
    rsi = v22488;

    // 0x18040f2f7: sub r14, rcx
    r14 = v22264;

    // 0x18040f2fa: add rcx, rax
    rcx = v22244;

    // 0x18040f301: sub r14, r9
    r14 = v22512;

    // 0x18040f304: add rcx, r9
    rcx = v22520;

    // 0x18040f314: imul r14, r13
    r14 = t146;

    // 0x18040f318: add rax, r14
    rax = t147;

    // 0x18040f322: mov r9, qword ptr [rbp - 0x68]
    r9 = v14141;

    // 0x18040f33d: mov rcx, qword ptr [rbp - 0x230]
    rcx = v14154;

    // 0x18040f378: mov rsi, qword ptr [rbp - 0x80]
    rsi = v14118;

    // 0x18040f44a: mov rcx, qword ptr [rbp - 0x2d0]
    rcx = v12533;

    // 0x18040f451: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v13023;

    // 0x18040f489: or r14, r9
    r14 = v23165;

    // 0x18040f491: mov rdx, qword ptr [rbp - 0x238]
    rdx = v14564;

    // 0x18040f4a2: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v14521;

    // 0x18040f4b1: mov r11, rcx
    r11 = v23213;

    // 0x18040f4bb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8902;

    // 0x18040f4bf: or rcx, qword ptr [rbp - 0x18]
    rcx = v20053;

    // 0x18040f4c7: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v8496;

    // 0x18040f4ce: sub r9, r14
    r9 = t148;

    // 0x18040f4dd: add r14, r9
    r14 = v23172;

    // 0x18040f515: mov r13, qword ptr [rbp - 0x10]
    r13 = v22688;

    // 0x18040f52e: mov r10, qword ptr [rbp - 0x318]
    r10 = v11724;

    // 0x18040f535: mov r11, qword ptr [rbp - 0x310]
    r11 = v11858;

    // 0x18040f59f: mov rcx, qword ptr [rbp - 0x288]
    rcx = v13623;

    // 0x18040f5a6: mov rdi, qword ptr [rbp - 0x268]
    rdi = v13887;

    // 0x18040f5b7: mov rdi, qword ptr [rbp - 0x2c0]
    rdi = v13212;

    // 0x18040f5be: mov r9, qword ptr [rbp - 0x2a8]
    r9 = v13371;

    // 0x18040f5cb: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v23213;

    // 0x18040f610: or rax, r11
    rax = v23760;

    // 0x18040f621: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v8496;

    // 0x18040f628: imul rdx, rcx
    rdx = t149;

    // 0x18040f62c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v21096;

    // 0x18040f630: or rcx, qword ptr [rbp - 0x28]
    rcx = t150;

    // 0x18040f637: imul rax, qword ptr [rbp - 0x98]
    rax = v23795;

    // 0x18040f63f: sub rdx, r14
    rdx = t151;

    // 0x18040f645: sub rdx, rax
    rdx = t152;

    // 0x18040f648: add rax, qword ptr [rbp - 0x68]
    rax = v23803;

    // 0x18040f64c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v23255;

    // 0x18040f650: sub rsi, rax
    rsi = t153;

    // 0x18040f65b: add r14, rdx
    r14 = v23815;

    // 0x18040f65e: sub rsi, rdx
    rsi = v23841;

    // 0x18040f661: mov rdx, rcx
    rdx = v23788;

    // 0x18040f668: mov rax, rcx
    rax = v23788;

    // 0x18040f66b: or rax, qword ptr [rbp - 0x70]
    rax = v23882;

    // 0x18040f673: imul rsi, rax
    rsi = t154;

    // 0x18040f677: add rsi, r14
    rsi = t155;

    // 0x18040f67e: mov rax, qword ptr [rbp - 0x190]
    rax = v8561;

    // 0x18040f685: mov rcx, qword ptr [rbp - 0x350]
    rcx = v8509;

    // 0x18040f68c: sub rax, rcx
    rax = t156;

    // 0x18040f68f: imul rax, rdx
    rax = t157;

    // 0x18040f693: add rax, rcx
    rax = t158;

    // 0x18040f69d: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v8522;

    // 0x18040f6a4: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8574;

    // 0x18040f6ae: mov rax, qword ptr [rbp - 0x340]
    rax = v8880;

    // 0x18040f6bc: mov rax, qword ptr [rbp - 0x250]
    rax = v14676;

    // 0x18040f6c3: mov rcx, qword ptr [rbp - 0x240]
    rcx = v14894;

    // 0x18040f6df: or rax, qword ptr [rbp - 0x90]
    rax = v21898;

    // 0x18040f6e6: imul rax, rdx
    rax = t159;

    // 0x18040f6ea: add rax, rsi
    rax = t160;

    // 0x18040f6f4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v10865;

    // 0x18040f707: mov r10, qword ptr [rbp - 0x148]
    r10 = v10365;

    // 0x18040f713: mov r9, qword ptr [rbp - 0x170]
    r9 = v10889;

    // 0x18040f71d: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v10905;

    // 0x18040f75b: mov rbx, rdx
    rbx = v24150;

    // 0x18040f765: mov rsi, r10
    rsi = v24055;

    // 0x18040f76d: mov rcx, r9
    rcx = v24068;

    // 0x18040f779: seta dl
    rdx = 0x0;

    // 0x18040f77c: mov rax, qword ptr [rbp - 0x140]
    rax = v10871;

    // 0x18040f78c: seta r10b
    r10 = 0x0;

    // 0x18040f7a1: mov r15, rsi
    r15 = v24172;

    // 0x18040f7b9: sub ecx, eax
    rcx = 0x0;

    // 0x18040f7c0: setb sil
    rsi = 0x0;

    // 0x18040f7c7: and edi, 2
    rdi = 0x0;

    // 0x18040f7cf: seta bl
    rbx = 0x0;

    // 0x18040f7d6: inc r13d
    r13 = 0x1;

    // 0x18040f7e9: or r11, r8
    r11 = 0xa121742;

    // 0x18040f7f4: and r8d, eax
    r8 = 0x1;

    // 0x18040f7f7: and r9d, eax
    r9 = 0x1;

    // 0x18040f7ff: seta al
    rax = 0x0;

    // 0x18040f802: mov r15, qword ptr [rbp - 0x2b8]
    r15 = v14063;

    // 0x18040f809: mov r12, qword ptr [rbp - 0x298]
    r12 = v14276;

    // 0x18040f810: mov r14d, dword ptr [rbp - 4]
    r14 = 0x4c0726c7;

    // 0x18040f81e: add r15d, dword ptr [rbp - 0xd0]
    r15 = 0x1a;

    // 0x18040f82c: or r12d, eax
    r12 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t161;
    *(uint8_t*)0x7fff001fee4e = t162;
    *(uint8_t*)0x7fff001fee4d = t163;
    *(uint8_t*)0x7fff001fee4c = t164;
    *(uint8_t*)0x7fff001fee4b = t165;
    *(uint8_t*)0x7fff001fee4a = t166;
    *(uint8_t*)0x7fff001fee49 = t167;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t168;
    *(uint8_t*)0x7fff001fee7e = t169;
    *(uint8_t*)0x7fff001fee7d = t170;
    *(uint8_t*)0x7fff001fee7c = t171;
    *(uint8_t*)0x7fff001fee7b = t172;
    *(uint8_t*)0x7fff001fee7a = t173;
    *(uint8_t*)0x7fff001fee79 = t174;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t175;
    *(uint8_t*)0x7fff001fee26 = t176;
    *(uint8_t*)0x7fff001fee25 = t177;
    *(uint8_t*)0x7fff001fee24 = t178;
    *(uint8_t*)0x7fff001fee23 = t179;
    *(uint8_t*)0x7fff001fee22 = t180;
    *(uint8_t*)0x7fff001fee21 = t181;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t182;
    *(uint8_t*)0x7fff001feebe = t183;
    *(uint8_t*)0x7fff001feebd = t184;
    *(uint8_t*)0x7fff001feebc = t185;
    *(uint8_t*)0x7fff001feebb = t186;
    *(uint8_t*)0x7fff001feeba = t187;
    *(uint8_t*)0x7fff001feeb9 = t188;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t189;
    *(uint8_t*)0x7fff001feec6 = t190;
    *(uint8_t*)0x7fff001feec5 = t191;
    *(uint8_t*)0x7fff001feec4 = t192;
    *(uint8_t*)0x7fff001feec3 = t193;
    *(uint8_t*)0x7fff001feec2 = t194;
    *(uint8_t*)0x7fff001feec1 = t195;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t196;
    *(uint8_t*)0x7fff001feee6 = t197;
    *(uint8_t*)0x7fff001feee5 = t198;
    *(uint8_t*)0x7fff001feee4 = t199;
    *(uint8_t*)0x7fff001feee3 = t200;
    *(uint8_t*)0x7fff001feee2 = t201;
    *(uint8_t*)0x7fff001feee1 = t202;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t203;
    *(uint8_t*)0x7fff001feefe = t204;
    *(uint8_t*)0x7fff001feefd = t205;
    *(uint8_t*)0x7fff001feefc = t206;
    *(uint8_t*)0x7fff001feefb = t207;
    *(uint8_t*)0x7fff001feefa = t208;
    *(uint8_t*)0x7fff001feef9 = t209;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t210;
    *(uint8_t*)0x7fff001fef0e = t211;
    *(uint8_t*)0x7fff001fef0d = t212;
    *(uint8_t*)0x7fff001fef0c = t213;
    *(uint8_t*)0x7fff001fef0b = t214;
    *(uint8_t*)0x7fff001fef0a = t215;
    *(uint8_t*)0x7fff001fef09 = t216;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t217;
    *(uint8_t*)0x7fff001fef36 = t218;
    *(uint8_t*)0x7fff001fef35 = t219;
    *(uint8_t*)0x7fff001fef34 = t220;
    *(uint8_t*)0x7fff001fef33 = t221;
    *(uint8_t*)0x7fff001fef32 = t222;
    *(uint8_t*)0x7fff001fef31 = t223;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t224;
    *(uint8_t*)0x7fff001fef66 = t225;
    *(uint8_t*)0x7fff001fef65 = t226;
    *(uint8_t*)0x7fff001fef64 = t227;
    *(uint8_t*)0x7fff001fef63 = t228;
    *(uint8_t*)0x7fff001fef62 = t229;
    *(uint8_t*)0x7fff001fef61 = t230;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t231;
    *(uint8_t*)0x7fff001fef7e = t232;
    *(uint8_t*)0x7fff001fef7d = t233;
    *(uint8_t*)0x7fff001fef7c = t234;
    *(uint8_t*)0x7fff001fef7b = t235;
    *(uint8_t*)0x7fff001fef7a = t236;
    *(uint8_t*)0x7fff001fef79 = t237;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t238;
    *(uint8_t*)0x7fff001fefbe = t239;
    *(uint8_t*)0x7fff001fefbd = t240;
    *(uint8_t*)0x7fff001fefbc = t241;
    *(uint8_t*)0x7fff001fefbb = t242;
    *(uint8_t*)0x7fff001fefba = t243;
    *(uint8_t*)0x7fff001fefb9 = t244;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ee460: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180850d43: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180850d54: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18100d6a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18100d6cf: cmp r8, rax
    *(bytes<0>*)<sym> = 0xcb8066108420dd5;

    // 0x18100d6e2: cmp r8, rax
    *(bytes<0>*)<sym> = 0xcb8066108420dd6;

    // 0x18100d6fc: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2846;

    // 0x18100d700: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x18100d724: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2838;

    // 0x18100d732: cmp r8, rax
    *(bytes<0>*)<sym> = 0xde437c0a8271725b;

    // 0x18100d745: cmp r8, rax
    *(bytes<0>*)<sym> = 0xde437c0a8271725c;

    // 0x18100d74e: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2946;

    // 0x18100d783: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc796988f172bc4ce;

    // 0x18100d7a5: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3017;

    // 0x18100d7c5: cmp esi, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18100d7e0: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18100d81c: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3097;

    // 0x18100d82d: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18100d843: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18100d84a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3327;

    // 0x18100d853: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t245;
    *(uint8_t*)0x7fff001fed8e = t246;
    *(uint8_t*)0x7fff001fed8d = t247;
    *(uint8_t*)0x7fff001fed8c = t248;
    *(uint8_t*)0x7fff001fed8b = t249;
    *(uint8_t*)0x7fff001fed8a = t250;
    *(uint8_t*)0x7fff001fed89 = t251;
    *(uint64_t*)0x7fff001fed88 = v3340;

    // 0x18100d85f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t252;
    *(uint8_t*)0x7fff001fee16 = t253;
    *(uint8_t*)0x7fff001fee15 = t254;
    *(uint8_t*)0x7fff001fee14 = t255;
    *(uint8_t*)0x7fff001fee13 = t256;
    *(uint8_t*)0x7fff001fee12 = t257;
    *(uint8_t*)0x7fff001fee11 = t258;
    *(uint64_t*)0x7fff001fee10 = v3353;

    // 0x18100d868: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t259;
    *(uint8_t*)0x7fff001fed46 = t260;
    *(uint8_t*)0x7fff001fed45 = t261;
    *(uint8_t*)0x7fff001fed44 = t262;
    *(uint8_t*)0x7fff001fed43 = t263;
    *(uint8_t*)0x7fff001fed42 = t264;
    *(uint8_t*)0x7fff001fed41 = t265;
    *(uint64_t*)0x7fff001fed40 = v3366;

    // 0x18100d877: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t266;
    *(uint8_t*)0x7fff001fedce = t267;
    *(uint8_t*)0x7fff001fedcd = t268;
    *(uint8_t*)0x7fff001fedcc = t269;
    *(uint8_t*)0x7fff001fedcb = t270;
    *(uint8_t*)0x7fff001fedca = t271;
    *(uint8_t*)0x7fff001fedc9 = t272;
    *(uint64_t*)0x7fff001fedc8 = v3379;

    // 0x18100d883: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3392;

    // 0x18100d88f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t273;
    *(uint8_t*)0x7fff001fed4e = t274;
    *(uint8_t*)0x7fff001fed4d = t275;
    *(uint8_t*)0x7fff001fed4c = t276;
    *(uint8_t*)0x7fff001fed4b = t277;
    *(uint8_t*)0x7fff001fed4a = t278;
    *(uint8_t*)0x7fff001fed49 = t279;
    *(uint64_t*)0x7fff001fed48 = v3405;

    // 0x18100d89e: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3418;

    // 0x18100d904: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x18100d92b: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18100d933: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18100d960: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18100d967: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18100dad2: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v4136;

    // 0x18100dbde: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v4299;

    // 0x18100dc58: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5a1baa02e8fac2d6;

    // 0x18100dc69: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4614;

    // 0x18100dcf2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4757;

    // 0x18100dd35: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4839;

    // 0x18100dd4a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4874;

    // 0x18100dd78: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v4781;

    // 0x18100ddc0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5010;

    // 0x18100ddf3: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v5081;

    // 0x18100de79: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v3935;

    // 0x18100de93: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5273;

    // 0x18100deaa: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x70314cc277c9a064;

    // 0x18100deee: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1c82d6b7f821e90b;

    // 0x18100df30: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc84f26e3249fd84d;

    // 0x18100df62: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v5524;

    // 0x18100e051: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5808;

    // 0x18100e09e: cmp r14, rcx
    *(bytes<0>*)<sym> = t280;

    // 0x18100e117: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6063;

    // 0x18100e123: sub qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t245;
    *(uint8_t*)0x7fff001fed8e = t246;
    *(uint8_t*)0x7fff001fed8d = t247;
    *(uint8_t*)0x7fff001fed8c = t248;
    *(uint8_t*)0x7fff001fed8b = t249;
    *(uint8_t*)0x7fff001fed8a = t250;
    *(uint8_t*)0x7fff001fed89 = t251;
    *(uint64_t*)0x7fff001fed88 = v3340;

    // 0x18100e12d: mov edx, ebx
    *(bytes<0>*)<sym> = t281;

    // 0x18100e151: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6139;

    // 0x18100e16c: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6167;

    // 0x18100e18b: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v6214;

    // 0x18100e1a6: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6247;

    // 0x18100e1d0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t282;
    *(uint8_t*)0x7fff001fedd6 = t283;
    *(uint8_t*)0x7fff001fedd5 = t284;
    *(uint8_t*)0x7fff001fedd4 = t285;
    *(uint8_t*)0x7fff001fedd3 = t286;
    *(uint8_t*)0x7fff001fedd2 = t287;
    *(uint8_t*)0x7fff001fedd1 = t288;
    *(uint64_t*)0x7fff001fedd0 = v6284;

    // 0x18100e1df: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t289;
    *(uint8_t*)0x7fff001fedfe = t290;
    *(uint8_t*)0x7fff001fedfd = t291;
    *(uint8_t*)0x7fff001fedfc = t292;
    *(uint8_t*)0x7fff001fedfb = t293;
    *(uint8_t*)0x7fff001fedfa = t294;
    *(uint8_t*)0x7fff001fedf9 = t295;
    *(uint64_t*)0x7fff001fedf8 = v6312;

    // 0x18100e205: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t296;
    *(uint8_t*)0x7fff001fee16 = t297;
    *(uint8_t*)0x7fff001fee15 = t298;
    *(uint8_t*)0x7fff001fee14 = t299;
    *(uint8_t*)0x7fff001fee13 = t300;
    *(uint8_t*)0x7fff001fee12 = t301;
    *(uint8_t*)0x7fff001fee11 = t302;
    *(uint64_t*)0x7fff001fee10 = v6347;

    // 0x18100e24f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t303;
    *(uint8_t*)0x7fff001fedce = t304;
    *(uint8_t*)0x7fff001fedcd = t305;
    *(uint8_t*)0x7fff001fedcc = t306;
    *(uint8_t*)0x7fff001fedcb = t307;
    *(uint8_t*)0x7fff001fedca = t308;
    *(uint8_t*)0x7fff001fedc9 = t309;
    *(uint64_t*)0x7fff001fedc8 = v6416;

    // 0x18100e27a: mov eax, ebx
    *(bytes<0>*)<sym> = t281;

    // 0x18100e293: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6520;

    // 0x18100e2c1: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v6553;

    // 0x18100e2d3: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6581;

    // 0x18100e33a: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6672;

    // 0x18100e364: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v6727;

    // 0x18100e3ab: mov qword ptr [r12], rbx
    *(uint64_t*)0x7fff001fee40 = v6827;

    // 0x18100e3af: mov qword ptr [r12 + 8], r8
    *(uint64_t*)0x7fff001fee48 = v6817;

    // 0x18100e3d0: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t310;
    *(uint8_t*)0x7fff001fee7e = t311;
    *(uint8_t*)0x7fff001fee7d = t312;
    *(uint8_t*)0x7fff001fee7c = t313;
    *(uint8_t*)0x7fff001fee7b = t314;
    *(uint8_t*)0x7fff001fee7a = t315;
    *(uint8_t*)0x7fff001fee79 = t316;
    *(uint64_t*)0x7fff001fee78 = v6875;

    // 0x18100e3f7: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t317;
    *(uint8_t*)0x7fff001feebe = t318;
    *(uint8_t*)0x7fff001feebd = t319;
    *(uint8_t*)0x7fff001feebc = t320;
    *(uint8_t*)0x7fff001feebb = t321;
    *(uint8_t*)0x7fff001feeba = t322;
    *(uint8_t*)0x7fff001feeb9 = t323;
    *(uint64_t*)0x7fff001feeb8 = v6926;

    // 0x18100e413: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t324;
    *(uint8_t*)0x7fff001feec6 = t325;
    *(uint8_t*)0x7fff001feec5 = t326;
    *(uint8_t*)0x7fff001feec4 = t327;
    *(uint8_t*)0x7fff001feec3 = t328;
    *(uint8_t*)0x7fff001feec2 = t329;
    *(uint8_t*)0x7fff001feec1 = t330;
    *(uint64_t*)0x7fff001feec0 = v6971;

    // 0x18100e464: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v7078;

    // 0x18100e48b: mov qword ptr [r12 + 0x190], r15
    *(uint64_t*)0x7fff001fefd0 = v7121;

    // 0x18100e49a: mov qword ptr [r12 + 0x198], r14
    *(uint64_t*)0x7fff001fefd8 = v7140;

    // 0x18100e4c4: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7179;

    // 0x18100e4e9: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7214;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v7291;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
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
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t331;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2633;
    *(uint8_t*)0x7fff001ff026 = v2634;
    *(uint8_t*)0x7fff001ff025 = v2635;
    *(uint8_t*)0x7fff001ff024 = v2636;
    *(uint8_t*)0x7fff001ff023 = v2637;
    *(uint8_t*)0x7fff001ff022 = v2638;
    *(uint8_t*)0x7fff001ff021 = v2639;
    *(uint8_t*)0x7fff001ff020 = v2640;
    *(uint8_t*)0x7fff001ff01f = v7087;
    *(uint8_t*)0x7fff001ff01e = v7088;
    *(uint8_t*)0x7fff001ff01d = v7089;
    *(uint8_t*)0x7fff001ff01c = v7090;
    *(uint8_t*)0x7fff001ff01b = v7091;
    *(uint8_t*)0x7fff001ff01a = v7092;
    *(uint8_t*)0x7fff001ff019 = v7093;
    *(uint128_t*)0x7fff001ff018 = v7377;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t332;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2554;
    *(uint8_t*)0x7fff001fefe6 = v2555;
    *(uint8_t*)0x7fff001fefe5 = v2556;
    *(uint8_t*)0x7fff001fefe4 = v2557;
    *(uint8_t*)0x7fff001fefe3 = v2558;
    *(uint8_t*)0x7fff001fefe2 = v2559;
    *(uint8_t*)0x7fff001fefe1 = v2560;
    *(uint8_t*)0x7fff001fefdf = v2535;
    *(uint8_t*)0x7fff001fefde = v2536;
    *(uint8_t*)0x7fff001fefdd = v2537;
    *(uint8_t*)0x7fff001fefdc = v2538;
    *(uint8_t*)0x7fff001fefdb = v2539;
    *(uint8_t*)0x7fff001fefda = v2540;
    *(uint8_t*)0x7fff001fefd9 = v2541;
    *(uint128_t*)0x7fff001fefd8 = v7498;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t333;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2543;
    *(uint8_t*)0x7fff001fefd6 = v2544;
    *(uint8_t*)0x7fff001fefd5 = v2545;
    *(uint8_t*)0x7fff001fefd4 = v2546;
    *(uint8_t*)0x7fff001fefd3 = v2547;
    *(uint8_t*)0x7fff001fefd2 = v2548;
    *(uint8_t*)0x7fff001fefd1 = v2549;
    *(uint8_t*)0x7fff001fefcf = v2524;
    *(uint8_t*)0x7fff001fefce = v2525;
    *(uint8_t*)0x7fff001fefcd = v2526;
    *(uint8_t*)0x7fff001fefcc = v2527;
    *(uint8_t*)0x7fff001fefcb = v2528;
    *(uint8_t*)0x7fff001fefca = v2529;
    *(uint8_t*)0x7fff001fefc9 = v2530;
    *(uint128_t*)0x7fff001fefc8 = v7529;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t334;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2475;
    *(uint8_t*)0x7fff001fefa6 = v2476;
    *(uint8_t*)0x7fff001fefa5 = v2477;
    *(uint8_t*)0x7fff001fefa4 = v2478;
    *(uint8_t*)0x7fff001fefa3 = v2479;
    *(uint8_t*)0x7fff001fefa2 = v2480;
    *(uint8_t*)0x7fff001fefa1 = v2481;
    *(uint8_t*)0x7fff001fef9f = v2464;
    *(uint8_t*)0x7fff001fef9e = v2465;
    *(uint8_t*)0x7fff001fef9d = v2466;
    *(uint8_t*)0x7fff001fef9c = v2467;
    *(uint8_t*)0x7fff001fef9b = v2468;
    *(uint8_t*)0x7fff001fef9a = v2469;
    *(uint8_t*)0x7fff001fef99 = v2470;
    *(uint128_t*)0x7fff001fef98 = v7620;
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
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t335;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2415;
    *(uint8_t*)0x7fff001fef76 = v2416;
    *(uint8_t*)0x7fff001fef75 = v2417;
    *(uint8_t*)0x7fff001fef74 = v2418;
    *(uint8_t*)0x7fff001fef73 = v2419;
    *(uint8_t*)0x7fff001fef72 = v2420;
    *(uint8_t*)0x7fff001fef71 = v2421;
    *(uint8_t*)0x7fff001fef70 = v2422;
    *(uint8_t*)0x7fff001fef6f = v2401;
    *(uint8_t*)0x7fff001fef6e = v2402;
    *(uint8_t*)0x7fff001fef6d = v2403;
    *(uint8_t*)0x7fff001fef6c = v2404;
    *(uint8_t*)0x7fff001fef6b = v2405;
    *(uint8_t*)0x7fff001fef6a = v2406;
    *(uint8_t*)0x7fff001fef69 = v2407;
    *(uint128_t*)0x7fff001fef68 = v7711;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t336;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2376;
    *(uint8_t*)0x7fff001fef66 = v2377;
    *(uint8_t*)0x7fff001fef65 = v2378;
    *(uint8_t*)0x7fff001fef64 = v2379;
    *(uint8_t*)0x7fff001fef63 = v2380;
    *(uint8_t*)0x7fff001fef62 = v2381;
    *(uint8_t*)0x7fff001fef61 = v2382;
    *(uint8_t*)0x7fff001fef5f = v2357;
    *(uint8_t*)0x7fff001fef5e = v2358;
    *(uint8_t*)0x7fff001fef5d = v2359;
    *(uint8_t*)0x7fff001fef5c = v2360;
    *(uint8_t*)0x7fff001fef5b = v2361;
    *(uint8_t*)0x7fff001fef5a = v2362;
    *(uint8_t*)0x7fff001fef59 = v2363;
    *(uint128_t*)0x7fff001fef58 = v7742;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t337;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2365;
    *(uint8_t*)0x7fff001fef56 = v2366;
    *(uint8_t*)0x7fff001fef55 = v2367;
    *(uint8_t*)0x7fff001fef54 = v2368;
    *(uint8_t*)0x7fff001fef53 = v2369;
    *(uint8_t*)0x7fff001fef52 = v2370;
    *(uint8_t*)0x7fff001fef51 = v2371;
    *(uint8_t*)0x7fff001fef4f = v2346;
    *(uint8_t*)0x7fff001fef4e = v2347;
    *(uint8_t*)0x7fff001fef4d = v2348;
    *(uint8_t*)0x7fff001fef4c = v2349;
    *(uint8_t*)0x7fff001fef4b = v2350;
    *(uint8_t*)0x7fff001fef4a = v2351;
    *(uint8_t*)0x7fff001fef49 = v2352;
    *(uint128_t*)0x7fff001fef48 = v7773;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t338;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2316;
    *(uint8_t*)0x7fff001fef36 = v2317;
    *(uint8_t*)0x7fff001fef35 = v2318;
    *(uint8_t*)0x7fff001fef34 = v2319;
    *(uint8_t*)0x7fff001fef33 = v2320;
    *(uint8_t*)0x7fff001fef32 = v2321;
    *(uint8_t*)0x7fff001fef31 = v2322;
    *(uint8_t*)0x7fff001fef2f = v6980;
    *(uint8_t*)0x7fff001fef2e = v6981;
    *(uint8_t*)0x7fff001fef2d = v6982;
    *(uint8_t*)0x7fff001fef2c = v6983;
    *(uint8_t*)0x7fff001fef2b = v6984;
    *(uint8_t*)0x7fff001fef2a = v6985;
    *(uint8_t*)0x7fff001fef29 = v6986;
    *(uint128_t*)0x7fff001fef28 = v7834;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t339;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v6935;
    *(uint8_t*)0x7fff001fef26 = v6936;
    *(uint8_t*)0x7fff001fef25 = v6937;
    *(uint8_t*)0x7fff001fef24 = v6938;
    *(uint8_t*)0x7fff001fef23 = v6939;
    *(uint8_t*)0x7fff001fef22 = v6940;
    *(uint8_t*)0x7fff001fef21 = v6941;
    *(uint8_t*)0x7fff001fef1f = v2275;
    *(uint8_t*)0x7fff001fef1e = v2276;
    *(uint8_t*)0x7fff001fef1d = v2277;
    *(uint8_t*)0x7fff001fef1c = v2278;
    *(uint8_t*)0x7fff001fef1b = v2279;
    *(uint8_t*)0x7fff001fef1a = v2280;
    *(uint8_t*)0x7fff001fef19 = v2281;
    *(uint128_t*)0x7fff001fef18 = v7865;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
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
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x7f;
    *(uint8_t*)0x7fff001feefa = 0xff;
    *(uint8_t*)0x7fff001feef9 = 0xb6;
    *(uint128_t*)0x7fff001feef8 = 0x17fffb669;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t340;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v6884;
    *(uint8_t*)0x7fff001feee6 = v6885;
    *(uint8_t*)0x7fff001feee5 = v6886;
    *(uint8_t*)0x7fff001feee4 = v6887;
    *(uint8_t*)0x7fff001feee3 = v6888;
    *(uint8_t*)0x7fff001feee2 = v6889;
    *(uint8_t*)0x7fff001feee1 = v6890;
    *(uint8_t*)0x7fff001feedf = v2146;
    *(uint8_t*)0x7fff001feede = v2147;
    *(uint8_t*)0x7fff001feedd = v2148;
    *(uint8_t*)0x7fff001feedc = v2149;
    *(uint8_t*)0x7fff001feedb = v2150;
    *(uint8_t*)0x7fff001feeda = v2151;
    *(uint8_t*)0x7fff001feed9 = v2152;
    *(uint128_t*)0x7fff001feed8 = v7986;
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
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x2;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x2e89edc2ff548198;

    // 0x18123d832: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feeaf = 0xb;
    *(uint8_t*)0x7fff001feeae = 0x32;
    *(uint8_t*)0x7fff001feead = 0x8;
    *(uint8_t*)0x7fff001feeac = 0x55;
    *(uint8_t*)0x7fff001feeab = 0xdf;
    *(uint8_t*)0x7fff001feeaa = 0x92;
    *(uint8_t*)0x7fff001feea9 = 0x98;
    *(uint64_t*)0x7fff001feea8 = v8131;

    // 0x18123d843: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff04f = 0xf5;
    *(uint8_t*)0x7fff001ff04e = 0xb4;
    *(uint8_t*)0x7fff001ff04d = 0x5a;
    *(uint8_t*)0x7fff001ff04c = 0x62;
    *(uint8_t*)0x7fff001ff04b = 0x6;
    *(uint8_t*)0x7fff001ff04a = 0x10;
    *(uint8_t*)0x7fff001ff049 = 0x53;
    *(uint64_t*)0x7fff001ff048 = v8152;

    // 0x18040ca40: push rbp
    *(uint8_t*)0x7fff001fee97 = t341;
    *(uint8_t*)0x7fff001fee96 = t342;
    *(uint8_t*)0x7fff001fee95 = t343;
    *(uint8_t*)0x7fff001fee94 = t344;
    *(uint8_t*)0x7fff001fee93 = t345;
    *(uint8_t*)0x7fff001fee92 = t346;
    *(uint8_t*)0x7fff001fee91 = t347;
    *(uint64_t*)0x7fff001fee90 = v7287;

    // 0x18040ca4f: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec97 = 0xb;
    *(uint8_t*)0x7fff001fec96 = 0x32;
    *(uint8_t*)0x7fff001fec95 = 0x8;
    *(uint8_t*)0x7fff001fec94 = 0x55;
    *(uint8_t*)0x7fff001fec93 = 0xdf;
    *(uint8_t*)0x7fff001fec92 = 0x92;
    *(uint8_t*)0x7fff001fec91 = 0x98;
    *(uint64_t*)0x7fff001fec90 = v8213;

    // 0x18040ca77: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4875a65d50f1cd60;

    // 0x18040ca80: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fee20 = v8254;

    // 0x18040ca91: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fedc8 = v8271;

    // 0x18040cab8: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x174c2005f6923128;

    // 0x18040cac2: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee60 = v8328;

    // 0x18040cad5: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xfd;
    *(uint8_t*)0x7fff001fecbb = 0x80;
    *(uint8_t*)0x7fff001fecba = 0x20;
    *(uint8_t*)0x7fff001fecb9 = 0x37;
    *(uint64_t*)0x7fff001fecb8 = v8347;

    // 0x18040cadc: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v8343;

    // 0x18040cb09: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fee10 = v8415;

    // 0x18040cb0d: mov qword ptr [rbp - 0x328], r12
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x7f;
    *(uint8_t*)0x7fff001feb6c = 0xff;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x1f;
    *(uint8_t*)0x7fff001feb69 = 0xee;
    *(uint64_t*)0x7fff001feb68 = v8108;

    // 0x18040cb19: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fed0f = t348;
    *(uint8_t*)0x7fff001fed0e = t349;
    *(uint8_t*)0x7fff001fed0d = t350;
    *(uint8_t*)0x7fff001fed0c = t351;
    *(uint8_t*)0x7fff001fed0b = t352;
    *(uint8_t*)0x7fff001fed0a = t353;
    *(uint8_t*)0x7fff001fed09 = t354;
    *(uint64_t*)0x7fff001fed08 = v8445;

    // 0x18040cb2c: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb67 = t355;
    *(uint8_t*)0x7fff001feb66 = t356;
    *(uint8_t*)0x7fff001feb65 = t357;
    *(uint8_t*)0x7fff001feb64 = t358;
    *(uint8_t*)0x7fff001feb63 = t359;
    *(uint8_t*)0x7fff001feb62 = t360;
    *(uint8_t*)0x7fff001feb61 = t361;
    *(uint64_t*)0x7fff001feb60 = v8470;

    // 0x18040cb3b: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feb5f = t362;
    *(uint8_t*)0x7fff001feb5e = t363;
    *(uint8_t*)0x7fff001feb5d = t364;
    *(uint8_t*)0x7fff001feb5c = t365;
    *(uint8_t*)0x7fff001feb5b = t366;
    *(uint8_t*)0x7fff001feb5a = t367;
    *(uint8_t*)0x7fff001feb59 = t368;
    *(uint64_t*)0x7fff001feb58 = v8483;

    // 0x18040cb4a: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001feca7 = t369;
    *(uint8_t*)0x7fff001feca6 = t370;
    *(uint8_t*)0x7fff001feca5 = t371;
    *(uint8_t*)0x7fff001feca4 = t372;
    *(uint8_t*)0x7fff001feca3 = t373;
    *(uint8_t*)0x7fff001feca2 = t374;
    *(uint8_t*)0x7fff001feca1 = t375;
    *(uint64_t*)0x7fff001feca0 = v8496;

    // 0x18040cb59: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feb47 = t376;
    *(uint8_t*)0x7fff001feb46 = t377;
    *(uint8_t*)0x7fff001feb45 = t378;
    *(uint8_t*)0x7fff001feb44 = t379;
    *(uint8_t*)0x7fff001feb43 = t380;
    *(uint8_t*)0x7fff001feb42 = t381;
    *(uint8_t*)0x7fff001feb41 = t382;
    *(uint64_t*)0x7fff001feb40 = v8509;

    // 0x18040cb68: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8522;

    // 0x18040cb77: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb77 = t383;
    *(uint8_t*)0x7fff001feb76 = t384;
    *(uint8_t*)0x7fff001feb75 = t385;
    *(uint8_t*)0x7fff001feb74 = t386;
    *(uint8_t*)0x7fff001feb73 = t387;
    *(uint8_t*)0x7fff001feb72 = t388;
    *(uint8_t*)0x7fff001feb71 = t389;
    *(uint64_t*)0x7fff001feb70 = v8535;

    // 0x18040cb86: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8548;

    // 0x18040cb95: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001fed00 = v8561;

    // 0x18040cc3a: mov qword ptr [rbp - 0x308], r9
    *(uint8_t*)0x7fff001feb8f = 0x63;
    *(uint8_t*)0x7fff001feb8e = 0x39;
    *(uint8_t*)0x7fff001feb8d = 0x96;
    *(uint8_t*)0x7fff001feb8c = 0x42;
    *(uint8_t*)0x7fff001feb8b = 0x22;
    *(uint8_t*)0x7fff001feb8a = 0x11;
    *(uint8_t*)0x7fff001feb89 = 0x2f;
    *(uint64_t*)0x7fff001feb88 = v8674;

    // 0x18040cc6d: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feb4f = 0xae;
    *(uint8_t*)0x7fff001feb4e = 0xdf;
    *(uint8_t*)0x7fff001feb4d = 0xff;
    *(uint8_t*)0x7fff001feb4c = 0xff;
    *(uint8_t*)0x7fff001feb4b = 0xf9;
    *(uint8_t*)0x7fff001feb4a = 0xfd;
    *(uint8_t*)0x7fff001feb49 = 0xef;
    *(uint64_t*)0x7fff001feb48 = v8800;

    // 0x18040ccb4: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feb57 = 0xdf;
    *(uint8_t*)0x7fff001feb56 = 0xe0;
    *(uint8_t*)0x7fff001feb55 = 0xc6;
    *(uint8_t*)0x7fff001feb54 = 0xb1;
    *(uint8_t*)0x7fff001feb53 = 0xd0;
    *(uint8_t*)0x7fff001feb52 = 0x36;
    *(uint8_t*)0x7fff001feb51 = 0xa;
    *(uint64_t*)0x7fff001feb50 = v8880;

    // 0x18040cd83: mov qword ptr [rbp - 0x2f0], rdx
    *(uint8_t*)0x7fff001feba7 = 0x91;
    *(uint8_t*)0x7fff001feba6 = 0x23;
    *(uint8_t*)0x7fff001feba5 = 0xbb;
    *(uint8_t*)0x7fff001feba4 = 0x17;
    *(uint8_t*)0x7fff001feba3 = 0x97;
    *(uint8_t*)0x7fff001feba2 = 0x39;
    *(uint8_t*)0x7fff001feba1 = 0xa2;
    *(uint64_t*)0x7fff001feba0 = v9036;

    // 0x18040cde6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeaa978f7256472d;

    // 0x18040cec0: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fedc0 = v9479;

    // 0x18040cf3c: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fee30 = v9638;

    // 0x18040cfb3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee78 = v9789;

    // 0x18040d02a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee68 = v9940;

    // 0x18040d0a1: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fee28 = v10091;

    // 0x18040d0cf: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001fec17 = 0xc6;
    *(uint8_t*)0x7fff001fec16 = 0x96;
    *(uint8_t*)0x7fff001fec15 = 0x4a;
    *(uint8_t*)0x7fff001fec14 = 0x37;
    *(uint8_t*)0x7fff001fec13 = 0xd1;
    *(uint8_t*)0x7fff001fec12 = 0x37;
    *(uint8_t*)0x7fff001fec11 = 0x73;
    *(uint64_t*)0x7fff001fec10 = v10170;

    // 0x18040d11a: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001fec1f = 0x75;
    *(uint8_t*)0x7fff001fec1e = 0x38;
    *(uint8_t*)0x7fff001fec1d = 0x98;
    *(uint8_t*)0x7fff001fec1c = 0x61;
    *(uint8_t*)0x7fff001fec1b = 0xb9;
    *(uint8_t*)0x7fff001fec1a = 0xd7;
    *(uint8_t*)0x7fff001fec19 = 0x76;
    *(uint64_t*)0x7fff001fec18 = v10249;

    // 0x18040d125: mov qword ptr [rbp - 0x270], r10
    *(uint8_t*)0x7fff001fec27 = 0x39;
    *(uint8_t*)0x7fff001fec26 = 0x6a;
    *(uint8_t*)0x7fff001fec25 = 0x35;
    *(uint8_t*)0x7fff001fec24 = 0xc7;
    *(uint8_t*)0x7fff001fec23 = 0x2e;
    *(uint8_t*)0x7fff001fec22 = 0xe8;
    *(uint8_t*)0x7fff001fec21 = 0x7a;
    *(uint64_t*)0x7fff001fec20 = v10268;

    // 0x18040d155: cmp eax, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x18040d15d: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fee38 = v10309;

    // 0x18040d172: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fed48 = v10365;

    // 0x18040d187: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fedf0 = v8574;

    // 0x18040d192: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d1ca: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fee18 = v8902;

    // 0x18040d1df: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fede8 = v10130;

    // 0x18040d1fb: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb97 = 0xc6;
    *(uint8_t*)0x7fff001feb96 = 0x96;
    *(uint8_t*)0x7fff001feb95 = 0x4a;
    *(uint8_t*)0x7fff001feb94 = 0x37;
    *(uint8_t*)0x7fff001feb93 = 0xd1;
    *(uint8_t*)0x7fff001feb92 = 0x37;
    *(uint8_t*)0x7fff001feb91 = 0x73;
    *(uint64_t*)0x7fff001feb90 = v10555;

    // 0x18040d209: mov qword ptr [rbp - 0x2f8], r9
    *(uint8_t*)0x7fff001feb9f = 0x39;
    *(uint8_t*)0x7fff001feb9e = 0x6a;
    *(uint8_t*)0x7fff001feb9d = 0x35;
    *(uint8_t*)0x7fff001feb9c = 0xc7;
    *(uint8_t*)0x7fff001feb9b = 0x2e;
    *(uint8_t*)0x7fff001feb9a = 0xe8;
    *(uint8_t*)0x7fff001feb99 = 0x79;
    *(uint64_t*)0x7fff001feb98 = v10582;

    // 0x18040d210: mov qword ptr [rbp - 0x160], r13
    *(uint64_t*)0x7fff001fed30 = v8226;

    // 0x18040d21f: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0xe3;
    *(uint8_t*)0x7fff001febb2 = 0xc0;
    *(uint8_t*)0x7fff001febb1 = 0xaa;
    *(uint64_t*)0x7fff001febb0 = v10610;

    // 0x18040d23b: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x17;
    *(uint8_t*)0x7fff001febba = 0xed;
    *(uint8_t*)0x7fff001febb9 = 0x9e;
    *(uint64_t*)0x7fff001febb8 = v10653;

    // 0x18040d24f: cmp eax, edi
    *(bytes<0>*)<sym> = 0xc;

    // 0x18040d263: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d265: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fedd0 = v10414;

    // 0x18040d2cd: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001febaf = 0xc6;
    *(uint8_t*)0x7fff001febae = 0x96;
    *(uint8_t*)0x7fff001febad = 0x4a;
    *(uint8_t*)0x7fff001febac = 0x37;
    *(uint8_t*)0x7fff001febab = 0xd1;
    *(uint8_t*)0x7fff001febaa = 0x37;
    *(uint8_t*)0x7fff001feba9 = 0x73;
    *(uint64_t*)0x7fff001feba8 = v10838;

    // 0x18040d2e7: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fed50 = v10871;

    // 0x18040d309: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fee48 = v10915;

    // 0x18040d313: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee70 = v10937;

    // 0x18040d346: mov qword ptr [rbp - 0x2c8], r9
    *(uint8_t*)0x7fff001febcf = 0x39;
    *(uint8_t*)0x7fff001febce = 0x6a;
    *(uint8_t*)0x7fff001febcd = 0x35;
    *(uint8_t*)0x7fff001febcc = 0xc7;
    *(uint8_t*)0x7fff001febcb = 0x2e;
    *(uint8_t*)0x7fff001febca = 0xe8;
    *(uint8_t*)0x7fff001febc9 = 0x79;
    *(uint64_t*)0x7fff001febc8 = v11021;

    // 0x18040d35d: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fed20 = v10889;

    // 0x18040d375: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fedc0 = v10865;

    // 0x18040d37f: mov dword ptr [rbp - 0x1b8], ebx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x3;
    *(uint8_t*)0x7fff001fecd9 = 0x73;
    *(uint8_t*)0x7fff001fecd8 = 0xa9;
    *(uint32_t*)0x7fff001fecd8 = 0x373a9;

    // 0x18040d3a9: cmp esi, eax
    *(bytes<0>*)<sym> = 0xffff73a9;

    // 0x18040d3af: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x6e752;

    // 0x18040d3cb: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d3d2: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d3e6: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x2;
    *(uint8_t*)0x7fff001febe1 = 0x17;
    *(uint64_t*)0x7fff001febe0 = v11256;

    // 0x18040d414: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v10905;

    // 0x18040d42e: mov dword ptr [rbp - 0x1bc], r10d
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x68;
    *(uint8_t*)0x7fff001fecd4 = 0x9b;
    *(uint32_t*)0x7fff001fecd4 = 0x689b;

    // 0x18040d43c: mov dword ptr [rbp - 0x1b4], r15d
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x68;
    *(uint8_t*)0x7fff001fecdc = 0x9b;
    *(uint32_t*)0x7fff001fecdc = 0x689b;

    // 0x18040d446: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x2e752;

    // 0x18040d44e: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xffff73a9;

    // 0x18040d479: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d47f: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x203d;

    // 0x18040d4be: mov qword ptr [rbp - 0x290], r15
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x87;
    *(uint8_t*)0x7fff001fec02 = 0xde;
    *(uint8_t*)0x7fff001fec01 = 0x8;
    *(uint64_t*)0x7fff001fec00 = v11541;

    // 0x18040d4d9: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x13773a9;

    // 0x18040d4f1: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x2c946fa;

    // 0x18040d54b: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb7f = 0xc6;
    *(uint8_t*)0x7fff001feb7e = 0x96;
    *(uint8_t*)0x7fff001feb7d = 0x4a;
    *(uint8_t*)0x7fff001feb7c = 0x37;
    *(uint8_t*)0x7fff001feb7b = 0xd1;
    *(uint8_t*)0x7fff001feb7a = 0x37;
    *(uint8_t*)0x7fff001feb79 = 0x73;
    *(uint64_t*)0x7fff001feb78 = v11724;

    // 0x18040d5a0: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed60 = v11839;

    // 0x18040d5ac: mov qword ptr [rbp - 0x310], rsi
    *(uint8_t*)0x7fff001feb87 = 0x39;
    *(uint8_t*)0x7fff001feb86 = 0x6a;
    *(uint8_t*)0x7fff001feb85 = 0x35;
    *(uint8_t*)0x7fff001feb84 = 0xc7;
    *(uint8_t*)0x7fff001feb83 = 0x2e;
    *(uint8_t*)0x7fff001feb82 = 0xe8;
    *(uint8_t*)0x7fff001feb81 = 0x79;
    *(uint64_t*)0x7fff001feb80 = v11858;

    // 0x18040d5f0: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fee30 = v11489;

    // 0x18040d5f6: mov dword ptr [rbp - 0x1d0], eax
    *(uint8_t*)0x7fff001fecc3 = 0x80;
    *(uint8_t*)0x7fff001fecc2 = 0x60;
    *(uint8_t*)0x7fff001fecc1 = 0x82;
    *(uint8_t*)0x7fff001fecc0 = 0x10;
    *(uint32_t*)0x7fff001fecc0 = 0x80608210;

    // 0x18040d626: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12041;

    // 0x18040d62d: cmp r13d, edx
    *(bytes<0>*)<sym> = 0xfff8c14e;

    // 0x18040d65f: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001feda0 = v12123;

    // 0x18040d66e: cmp dword ptr [rbp - 0x108], r9d
    *(bytes<0>*)<sym> = 0xfda5c000;

    // 0x18040d68a: mov dword ptr [rbp - 0x1cc], r8d
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x78;
    *(uint8_t*)0x7fff001fecc5 = 0xc1;
    *(uint8_t*)0x7fff001fecc4 = 0x4e;
    *(uint32_t*)0x7fff001fecc4 = 0x78c14e;

    // 0x18040d691: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0xfd4f4000;

    // 0x18040d69a: mov dword ptr [rbp - 0x1c8], r14d
    *(uint8_t*)0x7fff001feccb = 0x3;
    *(uint8_t*)0x7fff001fecca = 0xd9;
    *(uint8_t*)0x7fff001fecc9 = 0xe8;
    *(uint8_t*)0x7fff001fecc8 = 0xbb;
    *(uint32_t*)0x7fff001fecc8 = 0x3d9e8bb;

    // 0x18040d6d1: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed90 = v12289;

    // 0x18040d6e2: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0xfbba;

    // 0x18040d6e8: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001fee00 = v12320;

    // 0x18040d6f2: cmp r13d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xfff88210;

    // 0x18040d70a: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xffffb2e7;

    // 0x18040d731: mov dword ptr [rbp - 0x138], ecx
    *(uint32_t*)0x7fff001fed58 = 0xbd85cc;

    // 0x18040d767: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x1b;
    *(uint8_t*)0x7fff001febc2 = 0x3c;
    *(uint8_t*)0x7fff001febc1 = 0x7d;
    *(uint64_t*)0x7fff001febc0 = v12533;

    // 0x18040d776: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12493;

    // 0x18040d78a: mov dword ptr [rbp - 0x1ac], eax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x4e;
    *(uint8_t*)0x7fff001fece4 = 0xd2;
    *(uint32_t*)0x7fff001fece4 = 0x4ed2;

    // 0x18040d7b7: mov dword ptr [rbp - 0x158], ecx
    *(uint32_t*)0x7fff001fed38 = 0x24824;

    // 0x18040d7c0: cmp edx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0x4ed2;

    // 0x18040d804: cmp dword ptr [rbp - 0x10], r13d
    *(bytes<0>*)<sym> = 0x3468000;

    // 0x18040d813: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x29cc000;

    // 0x18040d823: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fece3 = 0x19;
    *(uint8_t*)0x7fff001fece2 = 0x67;
    *(uint8_t*)0x7fff001fece1 = 0xf3;
    *(uint8_t*)0x7fff001fece0 = 0xb3;
    *(uint32_t*)0x7fff001fece0 = 0x1967f3b3;

    // 0x18040d831: mov dword ptr [rbp - 0x108], esi
    *(uint32_t*)0x7fff001fed88 = 0x32cfe766;

    // 0x18040d853: cmp dword ptr [rbp - 8], r14d
    *(bytes<0>*)<sym> = 0x8500;

    // 0x18040d87f: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x21052;

    // 0x18040d88a: cmp esi, edx
    *(bytes<0>*)<sym> = 0xffff3d7b;

    // 0x18040d8d8: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x80;
    *(uint8_t*)0x7fff001febf2 = 0x87;
    *(uint8_t*)0x7fff001febf1 = 0xba;
    *(uint64_t*)0x7fff001febf0 = v13023;

    // 0x18040d8f2: cmp eax, 0x14
    *(bytes<0>*)<sym> = 0x13773a9;

    // 0x18040d90a: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x2c946fa;

    // 0x18040d964: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001febd7 = 0xc6;
    *(uint8_t*)0x7fff001febd6 = 0x96;
    *(uint8_t*)0x7fff001febd5 = 0x4a;
    *(uint8_t*)0x7fff001febd4 = 0x37;
    *(uint8_t*)0x7fff001febd3 = 0xd1;
    *(uint8_t*)0x7fff001febd2 = 0x37;
    *(uint8_t*)0x7fff001febd1 = 0x73;
    *(uint64_t*)0x7fff001febd0 = v13212;

    // 0x18040d98b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee80 = v13272;

    // 0x18040d998: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee78 = v13294;

    // 0x18040d9a2: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed98 = 0x344d;

    // 0x18040d9b5: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee68 = v13332;

    // 0x18040d9c4: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001febef = 0x39;
    *(uint8_t*)0x7fff001febee = 0x6a;
    *(uint8_t*)0x7fff001febed = 0x35;
    *(uint8_t*)0x7fff001febec = 0xc7;
    *(uint8_t*)0x7fff001febeb = 0x2e;
    *(uint8_t*)0x7fff001febea = 0xe8;
    *(uint8_t*)0x7fff001febe9 = 0x79;
    *(uint64_t*)0x7fff001febe8 = v13371;

    // 0x18040d9e0: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fed58 = v12967;

    // 0x18040d9ed: mov qword ptr [rbp - 0x220], r9
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0xa2;
    *(uint8_t*)0x7fff001fec72 = 0x6e;
    *(uint8_t*)0x7fff001fec71 = 0xe7;
    *(uint64_t*)0x7fff001fec70 = v13258;

    // 0x18040d9fc: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0xd1;
    *(uint8_t*)0x7fff001fed3a = 0x37;
    *(uint8_t*)0x7fff001fed39 = 0x73;
    *(uint64_t*)0x7fff001fed38 = v12981;

    // 0x18040da2d: cmp edi, edx
    *(bytes<0>*)<sym> = 0xffff73a9;

    // 0x18040da3a: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x6e752;

    // 0x18040da59: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040da60: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040da70: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x6;
    *(uint8_t*)0x7fff001fec09 = 0xa0;
    *(uint64_t*)0x7fff001fec08 = v13623;

    // 0x18040daad: mov dword ptr [rbp - 0x1a8], r11d
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x68;
    *(uint8_t*)0x7fff001fece8 = 0x9b;
    *(uint32_t*)0x7fff001fece8 = 0x689b;

    // 0x18040dac3: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x2e752;

    // 0x18040daca: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0xffff73a9;

    // 0x18040daf5: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040dafc: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x2e17d;

    // 0x18040db26: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0xee;
    *(uint8_t*)0x7fff001fec2a = 0x68;
    *(uint8_t*)0x7fff001fec29 = 0x41;
    *(uint64_t*)0x7fff001fec28 = v13887;

    // 0x18040db40: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x18;

    // 0x18040db55: cmp edx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040dbc2: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001febdf = 0xc6;
    *(uint8_t*)0x7fff001febde = 0x96;
    *(uint8_t*)0x7fff001febdd = 0x4a;
    *(uint8_t*)0x7fff001febdc = 0x37;
    *(uint8_t*)0x7fff001febdb = 0xd1;
    *(uint8_t*)0x7fff001febda = 0x37;
    *(uint8_t*)0x7fff001febd9 = 0x73;
    *(uint64_t*)0x7fff001febd8 = v14063;

    // 0x18040dbfb: mov dword ptr [rbp - 0x1c0], edx
    *(uint8_t*)0x7fff001fecd3 = 0xbf;
    *(uint8_t*)0x7fff001fecd2 = 0xb8;
    *(uint8_t*)0x7fff001fecd1 = 0x3b;
    *(uint8_t*)0x7fff001fecd0 = 0x1;
    *(uint32_t*)0x7fff001fecd0 = 0xbfb83b01;

    // 0x18040dc06: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x3f;
    *(uint8_t*)0x7fff001fec62 = 0xb7;
    *(uint8_t*)0x7fff001fec61 = 0xb4;
    *(uint64_t*)0x7fff001fec60 = v14154;

    // 0x18040dc1e: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x1d;
    *(uint64_t*)0x7fff001fec78 = v14188;

    // 0x18040dc31: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fee10 = v14118;

    // 0x18040dc38: mov dword ptr [rbp - 0x19c], eax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x3b;
    *(uint8_t*)0x7fff001fecf4 = 0xa0;
    *(uint32_t*)0x7fff001fecf4 = 0x3ba0;

    // 0x18040dc41: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001fee00 = v14210;

    // 0x18040dc56: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001febff = 0x39;
    *(uint8_t*)0x7fff001febfe = 0x6a;
    *(uint8_t*)0x7fff001febfd = 0x35;
    *(uint8_t*)0x7fff001febfc = 0xc7;
    *(uint8_t*)0x7fff001febfb = 0x2e;
    *(uint8_t*)0x7fff001febfa = 0xe8;
    *(uint8_t*)0x7fff001febf9 = 0x79;
    *(uint64_t*)0x7fff001febf8 = v14276;

    // 0x18040dc77: mov dword ptr [rbp - 0x1a0], edx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x3;
    *(uint8_t*)0x7fff001fecf1 = 0x73;
    *(uint8_t*)0x7fff001fecf0 = 0xa9;
    *(uint32_t*)0x7fff001fecf0 = 0x373a9;

    // 0x18040dca0: cmp esi, eax
    *(bytes<0>*)<sym> = 0xffff73a9;

    // 0x18040dca6: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfff88610;

    // 0x18040dcc1: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x5f63e;

    // 0x18040dcc7: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffffb4f1;

    // 0x18040dd0f: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fee28 = v14141;

    // 0x18040dd16: mov dword ptr [rbp - 0x1c4], ebx
    *(uint8_t*)0x7fff001feccf = 0xef;
    *(uint8_t*)0x7fff001fecce = 0x5c;
    *(uint8_t*)0x7fff001feccd = 0xea;
    *(uint8_t*)0x7fff001feccc = 0x2a;
    *(uint32_t*)0x7fff001feccc = 0xef5cea2a;

    // 0x18040dd22: mov qword ptr [rbp - 0x238], r8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0xcf;
    *(uint8_t*)0x7fff001fec5a = 0x12;
    *(uint8_t*)0x7fff001fec59 = 0x5;
    *(uint64_t*)0x7fff001fec58 = v14564;

    // 0x18040dd31: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001feda0 = v14587;

    // 0x18040dd44: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fedc8 = v14521;

    // 0x18040dd4f: mov dword ptr [rbp - 0x1a4], r8d
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0xf;
    *(uint8_t*)0x7fff001fecec = 0x12;
    *(uint32_t*)0x7fff001fecec = 0xf12;

    // 0x18040dd67: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x36;
    *(uint8_t*)0x7fff001fec42 = 0x76;
    *(uint8_t*)0x7fff001fec41 = 0xfb;
    *(uint64_t*)0x7fff001fec40 = v14676;

    // 0x18040dda2: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffff73a9;

    // 0x18040dda9: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xfffee502;

    // 0x18040ddc7: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xfffffdb0;

    // 0x18040ddce: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x123ef;

    // 0x18040ddfd: mov qword ptr [rbp - 0x240], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x90;
    *(uint8_t*)0x7fff001fec52 = 0xa8;
    *(uint8_t*)0x7fff001fec51 = 0x2b;
    *(uint64_t*)0x7fff001fec50 = v14894;

    // 0x18040de10: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18040de28: cmp esi, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040de6f: cmp eax, 0x1c
    *(bytes<0>*)<sym> = 0x13773a9;

    // 0x18040de85: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x2c946fa;

    // 0x18040dec5: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001fec3f = 0xc6;
    *(uint8_t*)0x7fff001fec3e = 0x96;
    *(uint8_t*)0x7fff001fec3d = 0x4a;
    *(uint8_t*)0x7fff001fec3c = 0x37;
    *(uint8_t*)0x7fff001fec3b = 0xd1;
    *(uint8_t*)0x7fff001fec3a = 0x37;
    *(uint8_t*)0x7fff001fec39 = 0x73;
    *(uint64_t*)0x7fff001fec38 = v15175;

    // 0x18040decf: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fedd0 = v15194;

    // 0x18040df14: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001fec4f = 0x20;
    *(uint8_t*)0x7fff001fec4e = 0x33;
    *(uint8_t*)0x7fff001fec4d = 0x18;
    *(uint8_t*)0x7fff001fec4c = 0x82;
    *(uint8_t*)0x7fff001fec4b = 0x8b;
    *(uint8_t*)0x7fff001fec4a = 0xa6;
    *(uint8_t*)0x7fff001fec49 = 0x5c;
    *(uint64_t*)0x7fff001fec48 = v15263;

    // 0x18040df37: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x7f;
    *(uint8_t*)0x7fff001fec6c = 0xfd;
    *(uint8_t*)0x7fff001fec6b = 0x80;
    *(uint8_t*)0x7fff001fec6a = 0x20;
    *(uint8_t*)0x7fff001fec69 = 0x37;
    *(uint64_t*)0x7fff001fec68 = v15286;

    // 0x18040dfa9: mov qword ptr [rbp - 0x260], r10
    *(uint8_t*)0x7fff001fec37 = 0xe3;
    *(uint8_t*)0x7fff001fec36 = 0xe;
    *(uint8_t*)0x7fff001fec35 = 0x24;
    *(uint8_t*)0x7fff001fec34 = 0x29;
    *(uint8_t*)0x7fff001fec33 = 0xda;
    *(uint8_t*)0x7fff001fec32 = 0x17;
    *(uint8_t*)0x7fff001fec31 = 0xbc;
    *(uint64_t*)0x7fff001fec30 = v15447;

    // 0x18040e009: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v15576;

    // 0x18040e04f: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fee40 = v15673;

    // 0x18040e063: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001fee08 = v15732;

    // 0x18040e0b4: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fee38 = v15908;

    // 0x18040e0bf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee80 = v15929;

    // 0x18040e0cd: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee70 = v15950;

    // 0x18040e0e4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x39;
    *(uint8_t*)0x7fff001fedd6 = 0x6a;
    *(uint8_t*)0x7fff001fedd5 = 0x35;
    *(uint8_t*)0x7fff001fedd4 = 0xc7;
    *(uint8_t*)0x7fff001fedd3 = 0x2e;
    *(uint8_t*)0x7fff001fedd2 = 0xe8;
    *(uint8_t*)0x7fff001fedd1 = 0x79;
    *(uint64_t*)0x7fff001fedd0 = v15989;

    // 0x18040e11c: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v16051;

    // 0x18040e12d: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16083;

    // 0x18040e13a: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fee48 = v16113;

    // 0x18040e140: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x1;
    *(uint8_t*)0x7fff001fed85 = 0x88;
    *(uint8_t*)0x7fff001fed84 = 0xa6;
    *(uint32_t*)0x7fff001fed84 = 0x188a6;

    // 0x18040e149: mov dword ptr [rbp - 0x198], r14d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0xc1;
    *(uint8_t*)0x7fff001fecf8 = 0x4e;
    *(uint32_t*)0x7fff001fecf8 = 0xc14e;

    // 0x18040e153: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed60 = v16159;

    // 0x18040e15d: mov dword ptr [rbp - 0x178], r8d
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x6;
    *(uint32_t*)0x7fff001fed18 = 0x616;

    // 0x18040e166: mov dword ptr [rbp - 0x110], ebx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x4;
    *(uint8_t*)0x7fff001fed81 = 0xd;
    *(uint32_t*)0x7fff001fed80 = 0x40d53;

    // 0x18040e17e: cmp dword ptr [rbp - 0x38], esi
    *(bytes<0>*)<sym> = 0x8c57;

    // 0x18040e18e: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x4e;
    *(uint64_t*)0x7fff001fec80 = v16243;

    // 0x18040e19b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee78 = v16264;

    // 0x18040e1a4: cmp eax, r12d
    *(bytes<0>*)<sym> = 0xfff88c57;

    // 0x18040e1af: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfff918ae;

    // 0x18040e1bc: cmp dword ptr [rbp - 0x128], r11d
    *(bytes<0>*)<sym> = 0x8c57;

    // 0x18040e1cc: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e1f8: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfff88c57;

    // 0x18040e1fd: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v16417;

    // 0x18040e206: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xfff918ae;

    // 0x18040e20c: mov dword ptr [rbp - 0x128], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x18040e25a: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x8c57;

    // 0x18040e260: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x18040e268: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e286: mov dword ptr [rbp - 0x194], edx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x18040e2c3: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xffff3eb2;

    // 0x18040e2cf: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0xfff918ae;

    // 0x18040e322: cmp dword ptr [rbp - 0x130], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e332: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint64_t*)0x7fff001fee48 = v16895;

    // 0x18040e3e9: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xc758;

    // 0x18040e430: cmp esi, edx
    *(bytes<0>*)<sym> = 0x18290;

    // 0x18040e446: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fee38 = v17370;

    // 0x18040e459: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xc28;

    // 0x18040e45f: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x4073d;

    // 0x18040e494: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee80 = 0xa26ee752;

    // 0x18040e4b1: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001feda8 = 0xd13773a9;

    // 0x18040e4d3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee70 = v17598;

    // 0x18040e564: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x1c;
    *(uint8_t*)0x7fff001fed62 = 0xeb;
    *(uint8_t*)0x7fff001fed61 = 0x14;
    *(uint64_t*)0x7fff001fed60 = v17849;

    // 0x18040e57c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee78 = v17879;

    // 0x18040e583: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0xfd;
    *(uint8_t*)0x7fff001fed5a = 0x1c;
    *(uint8_t*)0x7fff001fed59 = 0x1;
    *(uint64_t*)0x7fff001fed58 = v17897;

    // 0x18040e5ac: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee70 = v17959;

    // 0x18040e5b6: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x3;
    *(uint8_t*)0x7fff001fed41 = 0x73;
    *(uint64_t*)0x7fff001fed40 = v17989;

    // 0x18040e5bd: and dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x2;
    *(uint8_t*)0x7fff001fee09 = 0xe7;
    *(uint32_t*)0x7fff001fee08 = 0x2e752;

    // 0x18040e5c6: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v18019;

    // 0x18040e5cf: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1;
    *(uint8_t*)0x7fff001fee59 = 0xc5;
    *(uint32_t*)0x7fff001fee58 = 0x1c553;

    // 0x18040e5d2: and dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x4e;
    *(uint32_t*)0x7fff001fee40 = 0x4ed2;

    // 0x18040e5d7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee80 = v18063;

    // 0x18040e5de: mov dword ptr [rbp - 0x3c], r9d
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x1;
    *(uint8_t*)0x7fff001fee55 = 0x38;
    *(uint8_t*)0x7fff001fee54 = 0x53;
    *(uint32_t*)0x7fff001fee54 = 0x13853;

    // 0x18040e5e5: mov dword ptr [rbp - 8], r11d
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x3;
    *(uint8_t*)0x7fff001fee89 = 0x64;
    *(uint8_t*)0x7fff001fee88 = 0xaa;
    *(uint32_t*)0x7fff001fee88 = 0x364aa;

    // 0x18040e613: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee68 = v18135;

    // 0x18040e61a: cmp dword ptr [rbp - 0x1a0], r15d
    *(bytes<0>*)<sym> = 0x8c57;

    // 0x18040e636: mov dword ptr [rbp - 0x98], esi
    *(uint32_t*)0x7fff001fedf8 = 0xd134;

    // 0x18040e645: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001feda0 = v18210;

    // 0x18040e64e: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffc8c57;

    // 0x18040e655: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xfffd18ae;

    // 0x18040e661: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x8c57;

    // 0x18040e66a: mov dword ptr [rbp - 0x180], edx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x1;

    // 0x18040e672: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e6a2: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xfffc8c57;

    // 0x18040e6a7: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v18380;

    // 0x18040e6b0: cmp esi, r10d
    *(bytes<0>*)<sym> = 0xfffd18ae;

    // 0x18040e6b6: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18040e6ec: cmp dword ptr [rbp - 0x1b8], ebx
    *(bytes<0>*)<sym> = 0x8c57;

    // 0x18040e6f6: mov dword ptr [rbp - 0x34], edi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x1;
    *(uint32_t*)0x7fff001fee5c = 0x1;

    // 0x18040e702: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e709: mov dword ptr [rbp - 0x48], edi
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint32_t*)0x7fff001fee48 = 0x0;

    // 0x18040e745: mov dword ptr [rbp - 0x114], r13d
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x18040e765: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee70 = 0x0;

    // 0x18040e76e: cmp dword ptr [rbp - 0x1ac], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e778: mov dword ptr [rbp - 0x100], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18040e787: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xfffd18ae;

    // 0x18040e78c: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18040e7a2: mov dword ptr [rbp - 0x11c], edx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x18040e7ad: mov dword ptr [rbp - 0x118], r10d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18040e7ea: cmp dword ptr [rbp - 0x10], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e7f1: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee68 = 0x0;

    // 0x18040e89f: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x17681;

    // 0x18040e8ae: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x8d00;

    // 0x18040e912: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x50a6;

    // 0x18040e91b: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x22c57;

    // 0x18040ea0a: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001fee3f = 0xe6;
    *(uint8_t*)0x7fff001fee3e = 0xc5;
    *(uint8_t*)0x7fff001fee3d = 0x48;
    *(uint8_t*)0x7fff001fee3c = 0x33;
    *(uint8_t*)0x7fff001fee3b = 0xb9;
    *(uint8_t*)0x7fff001fee3a = 0xb;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = v19611;

    // 0x18040eacd: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0xd2;
    *(uint8_t*)0x7fff001fee72 = 0x27;
    *(uint8_t*)0x7fff001fee71 = 0x12;
    *(uint64_t*)0x7fff001fee70 = v19843;

    // 0x18040eadb: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0xa2;
    *(uint8_t*)0x7fff001fedda = 0x77;
    *(uint8_t*)0x7fff001fedd9 = 0x14;
    *(uint64_t*)0x7fff001fedd8 = v19860;

    // 0x18040eafa: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x7c;
    *(uint8_t*)0x7fff001fed8a = 0xba;
    *(uint8_t*)0x7fff001fed89 = 0x8a;
    *(uint64_t*)0x7fff001fed88 = v19903;

    // 0x18040eb46: cmp r8, rax
    *(bytes<0>*)<sym> = 0x41a60d61700eedeb;

    // 0x18040eb7c: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint64_t*)0x7fff001fee78 = v20053;

    // 0x18040ebdc: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed97 = 0x16;
    *(uint8_t*)0x7fff001fed96 = 0xd8;
    *(uint8_t*)0x7fff001fed95 = 0xc;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x93;
    *(uint8_t*)0x7fff001fed92 = 0x74;
    *(uint8_t*)0x7fff001fed91 = 0x7a;
    *(uint64_t*)0x7fff001fed90 = v20174;

    // 0x18040ebe8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v20194;

    // 0x18040ec77: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v20358;

    // 0x18040ec91: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x57bf87dc01ada46e;

    // 0x18040ecd8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x448f798d556a8044;

    // 0x18040ed1b: mov qword ptr [r15 + rcx], r14
    *(uint8_t*)0x7fff001fedb7 = 0x75;
    *(uint8_t*)0x7fff001fedb6 = 0x38;
    *(uint8_t*)0x7fff001fedb5 = 0x98;
    *(uint8_t*)0x7fff001fedb4 = 0x61;
    *(uint64_t*)0x7fff001fedb0 = v20536;

    // 0x18040ed33: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe275fe9739fd303a;

    // 0x18040ed45: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v20590;

    // 0x18040ed78: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed9f = 0x79;
    *(uint8_t*)0x7fff001fed9e = 0xcc;
    *(uint8_t*)0x7fff001fed9d = 0x44;
    *(uint8_t*)0x7fff001fed9c = 0x26;
    *(uint8_t*)0x7fff001fed9b = 0xfb;
    *(uint8_t*)0x7fff001fed9a = 0x77;
    *(uint8_t*)0x7fff001fed99 = 0x18;
    *(uint64_t*)0x7fff001fed98 = v20661;

    // 0x18040ee6d: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee68 = v20939;

    // 0x18040eeba: cmp r14, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x18040eee9: movzx ecx, bl
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x18040eeec: and r13d, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x18040eeef: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee67 = t394;
    *(uint8_t*)0x7fff001fee66 = t395;
    *(uint8_t*)0x7fff001fee65 = t396;
    *(uint8_t*)0x7fff001fee64 = t397;
    *(uint8_t*)0x7fff001fee63 = t398;
    *(uint8_t*)0x7fff001fee62 = t399;
    *(uint8_t*)0x7fff001fee61 = t400;
    *(uint64_t*)0x7fff001fee60 = v21096;

    // 0x18040ef3d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001feda7 = t401;
    *(uint8_t*)0x7fff001feda6 = t402;
    *(uint8_t*)0x7fff001feda5 = t403;
    *(uint8_t*)0x7fff001feda4 = t404;
    *(uint8_t*)0x7fff001feda3 = t405;
    *(uint8_t*)0x7fff001feda2 = t406;
    *(uint8_t*)0x7fff001feda1 = t407;
    *(uint64_t*)0x7fff001feda0 = v21228;

    // 0x18040efb3: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xfb873eb2;

    // 0x18040efc7: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0xfd4fb2e7;

    // 0x18040efd1: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xff9f7df0;

    // 0x18040efe8: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fee30 = 0xf7af96b2;

    // 0x18040effa: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x5e8fbba;

    // 0x18040f02a: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xffffffe3;

    // 0x18040f044: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xffffffd0;

    // 0x18040f073: test edi, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x18040f07e: cmp r15d, 0x12
    *(bytes<0>*)<sym> = 0x8;

    // 0x18040f08b: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0xfffffffb;

    // 0x18040f125: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fed0f = t408;
    *(uint8_t*)0x7fff001fed0e = t409;
    *(uint8_t*)0x7fff001fed0d = t410;
    *(uint8_t*)0x7fff001fed0c = t411;
    *(uint8_t*)0x7fff001fed0b = t412;
    *(uint8_t*)0x7fff001fed0a = t413;
    *(uint8_t*)0x7fff001fed09 = t414;
    *(uint64_t*)0x7fff001fed08 = v21932;

    // 0x18040f201: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001fee07 = t415;
    *(uint8_t*)0x7fff001fee06 = t416;
    *(uint8_t*)0x7fff001fee05 = t417;
    *(uint8_t*)0x7fff001fee04 = t418;
    *(uint8_t*)0x7fff001fee03 = t419;
    *(uint8_t*)0x7fff001fee02 = t420;
    *(uint8_t*)0x7fff001fee01 = t421;
    *(uint64_t*)0x7fff001fee00 = v21898;

    // 0x18040f20b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fee37 = t422;
    *(uint8_t*)0x7fff001fee36 = t423;
    *(uint8_t*)0x7fff001fee35 = t424;
    *(uint8_t*)0x7fff001fee34 = t425;
    *(uint8_t*)0x7fff001fee33 = t426;
    *(uint8_t*)0x7fff001fee32 = t427;
    *(uint8_t*)0x7fff001fee31 = t428;
    *(uint64_t*)0x7fff001fee30 = v22195;

    // 0x18040f288: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x4997;

    // 0x18040f2b2: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xffffffd0;

    // 0x18040f2bc: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x30;

    // 0x18040f31b: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fed37 = t429;
    *(uint8_t*)0x7fff001fed36 = t430;
    *(uint8_t*)0x7fff001fed35 = t431;
    *(uint8_t*)0x7fff001fed34 = t432;
    *(uint8_t*)0x7fff001fed33 = t433;
    *(uint8_t*)0x7fff001fed32 = t434;
    *(uint8_t*)0x7fff001fed31 = t435;
    *(uint64_t*)0x7fff001fed30 = v22562;

    // 0x18040f386: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xf97f38a8;

    // 0x18040f393: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fee28 = v22731;

    // 0x18040f3a0: cmp eax, edi
    *(bytes<0>*)<sym> = 0xffff79f0;

    // 0x18040f3a9: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fee10 = v22780;

    // 0x18040f3b1: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v22688;

    // 0x18040f3bc: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xffb7b4f1;

    // 0x18040f3ce: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xfebdf63e;

    // 0x18040f3fc: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0xffffffe3;

    // 0x18040f405: test r15d, r15d
    *(bytes<0>*)<sym> = 0x1d;

    // 0x18040f414: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0xffffffd0;

    // 0x18040f41d: cmp dword ptr [rbp - 0x80], 0
    *(bytes<0>*)<sym> = 0x30;

    // 0x18040f42d: cmp r13d, 0x10
    *(bytes<0>*)<sym> = 0x8;

    // 0x18040f43a: test ebx, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18040f448: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18040f4b4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v23213;

    // 0x18040f4c3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23235;

    // 0x18040f4d1: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fee17 = t436;
    *(uint8_t*)0x7fff001fee16 = t437;
    *(uint8_t*)0x7fff001fee15 = t438;
    *(uint8_t*)0x7fff001fee14 = t439;
    *(uint8_t*)0x7fff001fee13 = t440;
    *(uint8_t*)0x7fff001fee12 = t441;
    *(uint8_t*)0x7fff001fee11 = t442;
    *(uint64_t*)0x7fff001fee10 = v23255;

    // 0x18040f4d9: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fee28 = v23274;

    // 0x18040f50b: cmp dword ptr [rbp - 4], ecx
    *(bytes<0>*)<sym> = 0xf9da897f;

    // 0x18040f528: cmp edx, r10d
    *(bytes<0>*)<sym> = 0xffb51afe;

    // 0x18040f54a: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfb1523ef;

    // 0x18040f55d: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x1dffdb0;

    // 0x18040f584: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x18040f59c: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x18040f5e8: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xffffffdf;

    // 0x18040f5f3: cmp r8d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = 0x11;

    // 0x18040f664: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee67 = t443;
    *(uint8_t*)0x7fff001fee66 = t444;
    *(uint8_t*)0x7fff001fee65 = t445;
    *(uint8_t*)0x7fff001fee64 = t446;
    *(uint8_t*)0x7fff001fee63 = t447;
    *(uint8_t*)0x7fff001fee62 = t448;
    *(uint8_t*)0x7fff001fee61 = t449;
    *(uint64_t*)0x7fff001fee60 = v23788;

    // 0x18040f66f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee2f = t450;
    *(uint8_t*)0x7fff001fee2e = t451;
    *(uint8_t*)0x7fff001fee2d = t452;
    *(uint8_t*)0x7fff001fee2c = t453;
    *(uint8_t*)0x7fff001fee2b = t454;
    *(uint8_t*)0x7fff001fee2a = t455;
    *(uint8_t*)0x7fff001fee29 = t456;
    *(uint64_t*)0x7fff001fee28 = v23884;

    // 0x18040f67a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fee17 = t457;
    *(uint8_t*)0x7fff001fee16 = t458;
    *(uint8_t*)0x7fff001fee15 = t459;
    *(uint8_t*)0x7fff001fee14 = t460;
    *(uint8_t*)0x7fff001fee13 = t461;
    *(uint8_t*)0x7fff001fee12 = t462;
    *(uint8_t*)0x7fff001fee11 = t463;
    *(uint64_t*)0x7fff001fee10 = v23906;

    // 0x18040f696: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001fed07 = t464;
    *(uint8_t*)0x7fff001fed06 = t465;
    *(uint8_t*)0x7fff001fed05 = t466;
    *(uint8_t*)0x7fff001fed04 = t467;
    *(uint8_t*)0x7fff001fed03 = t468;
    *(uint8_t*)0x7fff001fed02 = t469;
    *(uint8_t*)0x7fff001fed01 = t470;
    *(uint64_t*)0x7fff001fed00 = v23941;

    // 0x18040f6d1: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee8f = 0x4c;
    *(uint8_t*)0x7fff001fee8e = 0x7;
    *(uint8_t*)0x7fff001fee8d = 0x26;
    *(uint8_t*)0x7fff001fee8c = 0xc7;
    *(uint32_t*)0x7fff001fee8c = 0x4c0726c7;

    // 0x18040f6ed: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fedf7 = t471;
    *(uint8_t*)0x7fff001fedf6 = t472;
    *(uint8_t*)0x7fff001fedf5 = t473;
    *(uint8_t*)0x7fff001fedf4 = t474;
    *(uint8_t*)0x7fff001fedf3 = t475;
    *(uint8_t*)0x7fff001fedf2 = t476;
    *(uint8_t*)0x7fff001fedf1 = t477;
    *(uint64_t*)0x7fff001fedf0 = v24016;

    // 0x18040f704: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee7b = 0x1;
    *(uint8_t*)0x7fff001fee7a = 0x37;
    *(uint8_t*)0x7fff001fee79 = 0x73;
    *(uint32_t*)0x7fff001fee78 = 0x13773a9;

    // 0x18040f72b: mov dword ptr [rbp - 0xc8], edi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18040f75e: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v24150;

    // 0x18040f770: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x2;
    *(uint8_t*)0x7fff001fed22 = 0x6e;
    *(uint8_t*)0x7fff001fed21 = 0xe7;
    *(uint64_t*)0x7fff001fed20 = v24068;

    // 0x18040f777: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfec88c57;

    // 0x18040f789: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xfd9118ae;

    // 0x18040f793: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v24235;

    // 0x18040f79d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v24254;

    // 0x18040f7a4: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v24172;

    // 0x18040f7b3: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x34;

    // 0x18040f7bd: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f7cc: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f7fc: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0xffffffe6;

    // 0x18040f814: mov dword ptr [r12 + r15], r14d
    *(uint8_t*)0x7fff001fedb3 = 0x4c;
    *(uint8_t*)0x7fff001fedb2 = 0x7;
    *(uint8_t*)0x7fff001fedb1 = 0x26;
    *(uint32_t*)0x7fff001fedb0 = 0x4c0726c7;
```
