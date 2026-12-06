# Devirtualized pseudocode — chain driver_1404446e5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404446e5` |
| seed | `0xbf76e26a94efae12` |
| insns_emulated | `3731` |
| expected_insns | `1042` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf12e26c416e89e88` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1004 |
| raw mem_writes | 6511 |
| stmts after lifting | 2399 |
| constant-only writes before fold | 1220 |
| constant-only writes after fold  | 1220 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 671 |
| CSE duplicate RHS avoided | 80 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xf03c161f920774c7
   rdx = 0xf12e26c416e88a38
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xf12e26c416e89e8a
```

## CSE common sub-expressions

```
    t1 = (v3337 - v3037)
    t2 = (v3363 + v3355)
    t3 = zext<?>(v3677)
    t4 = concat(v3388, v3389, v3390, v3391, v3630, v3631, v3632, v3633)
    t5 = (v4799 ^ v4795)
    t6 = (v4801 * v4795)
    t7 = (v4812 >> 0x3c)
    t8 = (v4838 >> 0x18)
    t9 = zext<?>(v4849)
   t10 = (v4842 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t11 = (v4852 ^ v4808)
   t12 = (v4868 ^ v4866)
   t13 = (v4870 * v4866)
   t14 = (v4881 >> 0x3c)
   t15 = (v4890 >> 0x18)
   t16 = zext<?>(v4901)
   t17 = (v4894 >> (zext<64>(extract<7:0>(v4883)) & 0x3f))
   t18 = (v4859 * v4795)
   t19 = (v4904 ^ v4877)
   t20 = (v4915 * v4866)
   t21 = (v4922 ^ v4911)
   t22 = (v4935 ^ v4933)
   t23 = (v4937 * v4933)
   t24 = (v4948 >> 0x3c)
   t25 = (v4957 >> 0x18)
   t26 = zext<?>(v4968)
   t27 = (v4961 >> (zext<64>(extract<7:0>(v4950)) & 0x3f))
   t28 = (v4978 ^ v4926)
   t29 = (v4971 ^ v4944)
   t30 = (v5000 * v4933)
   t31 = (v5007 ^ v4911)
   t32 = (v5018 ^ v5011)
   t33 = (v5093 | v5020)
   t34 = concat(0xa0b587da45d25c, ((v5100 == 1) ? 0x1 : 0x0))
   t35 = (v5106 ^ v5104)
   t36 = (v5108 * v5104)
   t37 = (v5119 >> 0x3c)
   t38 = (v5128 >> 0x18)
   t39 = zext<?>(v5139)
   t40 = (v5132 >> (zext<64>(extract<7:0>(v5121)) & 0x3f))
   t41 = (v5142 ^ v5115)
   t42 = (v5149 * v5104)
   t43 = concat(0x0, (0x1 & ((v5100 == 1) ? 0x1 : 0x0)))
   t44 = (v5156 ^ v4911)
   t45 = (v5176 ^ v5169)
   t46 = concat(0x0, ((v5183 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5201)
   t48 = zext<?>(v5204)
   t49 = (v5227 ^ v5225)
   t50 = (v5229 * v5225)
   t51 = (v5240 >> 0x3c)
   t52 = (v5249 >> 0x18)
   t53 = zext<?>(v5260)
   t54 = (v5253 >> (zext<64>(extract<7:0>(v5242)) & 0x3f))
   t55 = (v5263 ^ v5236)
   t56 = (v5270 * v5225)
   t57 = (v5277 ^ v4911)
   t58 = (v5307 - v5299)
   t59 = (v5328 + v5309)
   t60 = (v5330 * v5212)
   t61 = (v5338 + v5299)
   t62 = (v5580 - v5350)
   t63 = (v5814 - v5350)
   t64 = (v5829 - v5607)
   t65 = (v5845 + v5837)
   t66 = (v5859 ^ v5855)
   t67 = (v5861 * v5855)
   t68 = (v5872 >> 0x3c)
   t69 = (v5909 >> 0x34)
   t70 = zext<?>(v5920)
   t71 = (v5913 >> (zext<64>(extract<7:0>(v5874)) & 0x3f))
   t72 = (v5923 ^ v5868)
   t73 = (v5939 ^ v5937)
   t74 = (v5941 * v5937)
   t75 = (v5952 >> 0x3c)
   t76 = (v5961 >> 0x34)
   t77 = zext<?>(v5972)
   t78 = (v5965 >> (zext<64>(extract<7:0>(v5954)) & 0x3f))
   t79 = (v5930 * v5855)
   t80 = (v5975 ^ v5948)
   t81 = (v5986 * v5937)
   t82 = (v5993 ^ v5982)
   t83 = (v6006 ^ v6004)
   t84 = (v6010 * v6004)
   t85 = (v6021 >> 0x3c)
   t86 = (v6030 >> 0x34)
   t87 = zext<?>(v6041)
   t88 = (v6034 >> (zext<64>(extract<7:0>(v6023)) & 0x3f))
   t89 = (v6051 ^ v5997)
   t90 = (v6044 ^ v6017)
   t91 = (v6060 * v6004)
   t92 = (v6067 ^ v5982)
   t93 = (v6078 ^ v6071)
   t94 = (v6104 + v5816)
   t95 = (v6114 - v6106)
   t96 = (v6080 | v6053)
   t97 = concat(extract<63:8>(v6071), ((v6135 == 1) ? 0x1 : 0x0))
   t98 = (v6141 ^ v6139)
   t99 = (v6143 * v6139)
  t100 = (v6154 >> 0x3c)
  t101 = (v6163 >> 0x34)
  t102 = zext<?>(v6174)
  t103 = (v6167 >> (zext<64>(extract<7:0>(v6156)) & 0x3f))
  t104 = (v6177 ^ v6150)
  t105 = (v6201 * v6139)
  t106 = concat(extract<63:8>(v6071), 0x0)
  t107 = (v6208 ^ v5982)
  t108 = concat(0x0, ((v6234 == 1) ? 0x1 : 0x0))
  t109 = (v6255 ^ v6251)
  t110 = (v6257 * v6251)
  t111 = (v6268 >> 0x3c)
  t112 = (v6277 >> 0x34)
  t113 = zext<?>(v6288)
  t114 = (v6281 >> (zext<64>(extract<7:0>(v6270)) & 0x3f))
  t115 = (v6291 ^ v6264)
  t116 = (v6298 * v6251)
  t117 = (v6305 ^ v5982)
  t118 = (v6309 - v5350)
  t119 = (v6327 - v5603)
  t120 = (v6359 + v6351)
  t121 = (v6106 + v2792)
  t122 = (v6429 - v6421)
  t123 = (v6431 + v6439)
  t124 = (v6449 | v5205)
  t125 = (v6491 * v6441)
  t126 = (v6506 - v6504)
  t127 = (v6504 - v6421)
  t128 = (v6539 - v6493)
  t129 = (v6547 + v6439)
  t130 = (v6441 - v6493)
  t131 = (v6493 + v6421)
  t132 = (v6563 - v6603)
  t133 = (v6571 + v6603)
  t134 = (v6623 + v6615)
  t135 = (v6647 - v6645)
  t136 = (v6682 - v6680)
  t137 = zext<?>(v6715)
  t138 = (v6720 - v6718)
  t139 = (v6744 | v6451)
  t140 = (v6722 * v6760)
  t141 = (v6767 + v6718)
  t142 = extract<63:0>(v3677)
  t143 = extract<63:0>(v6715)
  t144 = (v6793 - zext<?>(v6787))
  t145 = (v6860 - v6858)
  t146 = (v6862 - v6849)
  t147 = (v6880 + v6878)
  t148 = (v6882 * v6760)
  t149 = (v6904 + v6890)
  t150 = (v6955 | v4980)
  t151 = concat(extract<63:8>(v6890), 0xde)
  t152 = concat(extract<63:8>(v6718), 0x0)
  t153 = (v6957 | v5020)
  t154 = (0x1e53b + (v7007 + v6402))
  t155 = concat(0x0, ((v7005 == 0) ? 0x1 : 0x0))
  t156 = (v7137 * v6451)
  t157 = concat(0x0, (((v7005 == 0) ? 0x1 : 0x0) & 0xde))
  t158 = -(v7139)
  t159 = (v7165 + v7157)
  t160 = concat(0x0, (0x1 | (((v7005 == 0) ? 0x1 : 0x0) & 0xde)))
  t161 = zext<?>(v7191)
  t162 = (v7192 * v7196)
  t163 = (v6966 - v7198)
  t164 = (v7198 + v6974)
  t165 = (v7291 - v7289)
  t166 = concat(extract<63:8>(v7305), 0xde)
  t167 = (v7414 - v6779)
  t168 = (v7449 - v7447)
  t169 = (v7493 - v7486)
  t170 = (v7495 + v7503)
  t171 = (v7513 * v7505)
  t172 = (v7486 + v7515)
  t173 = -(v7519)
  t174 = (v7533 + v7503)
  t175 = (v7505 - v7527)
  t176 = (v7553 - v7549)
  t177 = (v7549 + v7519)
  t178 = (v7577 + v7569)
  t179 = (v7610 + v5281)
  t180 = (v7612 * v5205)
  t181 = (v7624 - v7620)
  t182 = (v7634 + v7626)
  t183 = -(v7620)
  t184 = (v7658 - v7656)
  t185 = (v7674 + v7666)
  t186 = (v7620 + v7656)
  t187 = (v7700 + v7692)
  t188 = (v7763 + v6309)
  t189 = (v7157 - v7177)
  t190 = (v7007 + v7822)
  t191 = (v7850 + v7842)
  t192 = (v7864 + v7139)
  t193 = (v7872 + v7177)
  t194 = (v7904 + v7896)
  t195 = (v7906 + v7009)
  t196 = (v8062 * v8060)
  t197 = (v8068 >> 0x20)
  t198 = (v8077 >> 0x3c)
  t199 = (v8070 >> (zext<64>(extract<7:0>(v8079)) & 0x3f))
  t200 = (v8086 ^ v8064)
  t201 = (v8093 * v8060)
  t202 = (v8100 ^ v8004)
  t203 = concat(extract<63:8>(v7998), 0x0)
  t204 = (v8115 * v8104)
  t205 = (v8121 ^ v8004)
  t206 = (v8123 ^ v8117)
  t207 = (v8137 * v8104)
  t208 = (v8143 - v8139)
  t209 = extract<63:56>(v2048)
  t210 = extract<55:48>(v2048)
  t211 = extract<47:40>(v2048)
  t212 = extract<39:32>(v2048)
  t213 = extract<31:24>(v2048)
  t214 = extract<23:16>(v2048)
  t215 = extract<15:8>(v2048)
  t216 = extract<63:56>(v2050)
  t217 = extract<55:48>(v2050)
  t218 = extract<47:40>(v2050)
  t219 = extract<39:32>(v2050)
  t220 = extract<31:24>(v2050)
  t221 = extract<23:16>(v2050)
  t222 = extract<15:8>(v2050)
  t223 = extract<63:56>(v2054)
  t224 = extract<55:48>(v2054)
  t225 = extract<47:40>(v2054)
  t226 = extract<39:32>(v2054)
  t227 = extract<31:24>(v2054)
  t228 = extract<23:16>(v2054)
  t229 = extract<15:8>(v2054)
  t230 = extract<63:56>(v2058)
  t231 = extract<55:48>(v2058)
  t232 = extract<47:40>(v2058)
  t233 = extract<39:32>(v2058)
  t234 = extract<31:24>(v2058)
  t235 = extract<23:16>(v2058)
  t236 = extract<15:8>(v2058)
  t237 = extract<63:56>(v2056)
  t238 = extract<55:48>(v2056)
  t239 = extract<47:40>(v2056)
  t240 = extract<39:32>(v2056)
  t241 = extract<31:24>(v2056)
  t242 = extract<23:16>(v2056)
  t243 = extract<15:8>(v2056)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2053)
  t252 = extract<55:48>(v2053)
  t253 = extract<47:40>(v2053)
  t254 = extract<39:32>(v2053)
  t255 = extract<31:24>(v2053)
  t256 = extract<23:16>(v2053)
  t257 = extract<15:8>(v2053)
  t258 = extract<63:56>(v2055)
  t259 = extract<55:48>(v2055)
  t260 = extract<47:40>(v2055)
  t261 = extract<39:32>(v2055)
  t262 = extract<31:24>(v2055)
  t263 = extract<23:16>(v2055)
  t264 = extract<15:8>(v2055)
  t265 = extract<63:56>(v2057)
  t266 = extract<55:48>(v2057)
  t267 = extract<47:40>(v2057)
  t268 = extract<39:32>(v2057)
  t269 = extract<31:24>(v2057)
  t270 = extract<23:16>(v2057)
  t271 = extract<15:8>(v2057)
  t272 = extract<63:56>(v2403)
  t273 = extract<55:48>(v2403)
  t274 = extract<47:40>(v2403)
  t275 = extract<39:32>(v2403)
  t276 = extract<31:24>(v2403)
  t277 = extract<23:16>(v2403)
  t278 = extract<15:8>(v2403)
  t279 = extract<63:56>(v2059)
  t280 = extract<55:48>(v2059)
  t281 = extract<47:40>(v2059)
  t282 = extract<39:32>(v2059)
  t283 = extract<31:24>(v2059)
  t284 = extract<23:16>(v2059)
  t285 = extract<15:8>(v2059)
  t286 = extract<63:56>(v2049)
  t287 = extract<55:48>(v2049)
  t288 = extract<47:40>(v2049)
  t289 = extract<39:32>(v2049)
  t290 = extract<31:24>(v2049)
  t291 = extract<23:16>(v2049)
  t292 = extract<15:8>(v2049)
  t293 = extract<63:56>(v2805)
  t294 = extract<55:48>(v2805)
  t295 = extract<47:40>(v2805)
  t296 = extract<39:32>(v2805)
  t297 = extract<31:24>(v2805)
  t298 = extract<23:16>(v2805)
  t299 = extract<15:8>(v2805)
  t300 = extract<63:56>(v2818)
  t301 = extract<55:48>(v2818)
  t302 = extract<47:40>(v2818)
  t303 = extract<39:32>(v2818)
  t304 = extract<31:24>(v2818)
  t305 = extract<23:16>(v2818)
  t306 = extract<15:8>(v2818)
  t307 = extract<63:56>(v2946)
  t308 = extract<55:48>(v2946)
  t309 = extract<47:40>(v2946)
  t310 = extract<39:32>(v2946)
  t311 = extract<31:24>(v2946)
  t312 = extract<23:16>(v2946)
  t313 = extract<15:8>(v2946)
  t314 = extract<63:56>(v2959)
  t315 = extract<55:48>(v2959)
  t316 = extract<47:40>(v2959)
  t317 = extract<39:32>(v2959)
  t318 = extract<31:24>(v2959)
  t319 = extract<23:16>(v2959)
  t320 = extract<15:8>(v2959)
  t321 = extract<63:56>(v3011)
  t322 = extract<55:48>(v3011)
  t323 = extract<47:40>(v3011)
  t324 = extract<39:32>(v3011)
  t325 = extract<31:24>(v3011)
  t326 = extract<23:16>(v3011)
  t327 = extract<15:8>(v3011)
  t328 = extract<63:56>(v3039)
  t329 = extract<55:48>(v3039)
  t330 = extract<47:40>(v3039)
  t331 = extract<39:32>(v3039)
  t332 = extract<31:24>(v3039)
  t333 = extract<23:16>(v3039)
  t334 = extract<15:8>(v3039)
  t335 = extract<63:56>(v3052)
  t336 = extract<55:48>(v3052)
  t337 = extract<47:40>(v3052)
  t338 = extract<39:32>(v3052)
  t339 = extract<31:24>(v3052)
  t340 = extract<23:16>(v3052)
  t341 = extract<15:8>(v3052)
  t342 = extract<63:56>(v3065)
  t343 = extract<55:48>(v3065)
  t344 = extract<47:40>(v3065)
  t345 = extract<39:32>(v3065)
  t346 = extract<31:24>(v3065)
  t347 = extract<23:16>(v3065)
  t348 = extract<15:8>(v3065)
  t349 = extract<63:56>(v3078)
  t350 = extract<55:48>(v3078)
  t351 = extract<47:40>(v3078)
  t352 = extract<39:32>(v3078)
  t353 = extract<31:24>(v3078)
  t354 = extract<23:16>(v3078)
  t355 = extract<15:8>(v3078)
  t356 = extract<31:24>(v3037)
  t357 = extract<23:16>(v3037)
  t358 = extract<15:8>(v3037)
  t359 = extract<31:0>(v3037)
  t360 = extract<63:56>(v3037)
  t361 = extract<55:48>(v3037)
  t362 = extract<47:40>(v3037)
  t363 = extract<39:32>(v3037)
  t364 = extract<63:56>(v3377)
  t365 = extract<55:48>(v3377)
  t366 = extract<47:40>(v3377)
  t367 = extract<39:32>(v3377)
  t368 = extract<31:24>(v3377)
  t369 = extract<23:16>(v3377)
  t370 = extract<15:8>(v3377)
  t371 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v3388, v3389, v3390, v3391, v3630, v3631, v3632, v3633)
  t372 = extract<31:0>(v4814)
  t373 = extract<31:0>(v4883)
  t374 = extract<31:0>(v4950)
  t375 = extract<63:56>(v4980)
  t376 = extract<55:48>(v4980)
  t377 = extract<47:40>(v4980)
  t378 = extract<39:32>(v4980)
  t379 = extract<31:24>(v4980)
  t380 = extract<23:16>(v4980)
  t381 = extract<15:8>(v4980)
  t382 = extract<63:56>(v5020)
  t383 = extract<55:48>(v5020)
  t384 = extract<47:40>(v5020)
  t385 = extract<39:32>(v5020)
  t386 = extract<31:24>(v5020)
  t387 = extract<23:16>(v5020)
  t388 = extract<15:8>(v5020)
  t389 = extract<31:0>(v5121)
  t390 = extract<63:56>(v5178)
  t391 = extract<55:48>(v5178)
  t392 = extract<47:40>(v5178)
  t393 = extract<39:32>(v5178)
  t394 = extract<31:24>(v5178)
  t395 = extract<23:16>(v5178)
  t396 = extract<15:8>(v5178)
  t397 = (0x1 & ((v5100 == 1) ? 0x1 : 0x0))
  t398 = zext<?>(v5200)
  t399 = (extract<31:0>(v5198) & v5201)
  t400 = extract<63:56>(v5205)
  t401 = extract<55:48>(v5205)
  t402 = extract<47:40>(v5205)
  t403 = extract<39:32>(v5205)
  t404 = extract<31:24>(v5204)
  t405 = extract<23:16>(v5204)
  t406 = extract<15:8>(v5204)
  t407 = extract<31:0>(v5242)
  t408 = extract<63:56>(v5281)
  t409 = extract<55:48>(v5281)
  t410 = extract<47:40>(v5281)
  t411 = extract<39:32>(v5281)
  t412 = extract<31:24>(v5281)
  t413 = extract<23:16>(v5281)
  t414 = extract<15:8>(v5281)
  t415 = extract<63:56>(v5603)
  t416 = extract<55:48>(v5603)
  t417 = extract<47:40>(v5603)
  t418 = extract<39:32>(v5603)
  t419 = extract<31:24>(v5603)
  t420 = extract<23:16>(v5603)
  t421 = extract<15:8>(v5603)
  t422 = extract<63:56>(v5350)
  t423 = extract<55:48>(v5350)
  t424 = extract<47:40>(v5350)
  t425 = extract<39:32>(v5350)
  t426 = extract<31:24>(v5350)
  t427 = extract<23:16>(v5350)
  t428 = extract<15:8>(v5350)
  t429 = extract<31:0>(v5874)
  t430 = extract<31:0>(v5954)
  t431 = extract<31:0>(v6023)
  t432 = extract<31:0>(v6156)
  t433 = (v6219 - v6226)
  t434 = extract<31:0>(v6270)
  t435 = extract<63:56>(v6309)
  t436 = extract<55:48>(v6309)
  t437 = extract<47:40>(v6309)
  t438 = extract<39:32>(v6309)
  t439 = extract<31:24>(v6309)
  t440 = extract<23:16>(v6309)
  t441 = extract<15:8>(v6309)
  t442 = extract<63:56>(v6451)
  t443 = extract<55:48>(v6451)
  t444 = extract<47:40>(v6451)
  t445 = extract<39:32>(v6451)
  t446 = extract<31:24>(v6451)
  t447 = extract<23:16>(v6451)
  t448 = extract<15:8>(v6451)
  t449 = extract<63:56>(v6473)
  t450 = extract<55:48>(v6473)
  t451 = extract<47:40>(v6473)
  t452 = extract<39:32>(v6473)
  t453 = extract<31:24>(v6473)
  t454 = extract<23:16>(v6473)
  t455 = extract<15:8>(v6473)
  t456 = extract<63:56>(v6520)
  t457 = extract<55:48>(v6520)
  t458 = extract<47:40>(v6520)
  t459 = extract<39:32>(v6520)
  t460 = extract<31:24>(v6520)
  t461 = extract<23:16>(v6520)
  t462 = extract<15:8>(v6520)
  t463 = extract<63:56>(v6696)
  t464 = extract<55:48>(v6696)
  t465 = extract<47:40>(v6696)
  t466 = extract<39:32>(v6696)
  t467 = extract<31:24>(v6696)
  t468 = extract<23:16>(v6696)
  t469 = extract<15:8>(v6696)
  t470 = concat(extract<31:0>((v3677 >> 0x60)), extract<31:0>((v3677 >> 0x40)), extract<31:0>((v3677 >> 0x60)), extract<31:0>((v3677 >> 0x40)))
  t471 = extract<63:56>(v7009)
  t472 = extract<55:48>(v7009)
  t473 = extract<47:40>(v7009)
  t474 = extract<39:32>(v7009)
  t475 = extract<31:24>(v7009)
  t476 = extract<23:16>(v7009)
  t477 = extract<15:8>(v7009)
  t478 = extract<63:56>(v6637)
  t479 = extract<55:48>(v6637)
  t480 = extract<47:40>(v6637)
  t481 = extract<39:32>(v6637)
  t482 = extract<31:24>(v6637)
  t483 = extract<23:16>(v6637)
  t484 = extract<15:8>(v6637)
  t485 = extract<63:56>(v6771)
  t486 = extract<55:48>(v6771)
  t487 = extract<47:40>(v6771)
  t488 = extract<39:32>(v6771)
  t489 = extract<31:24>(v6771)
  t490 = extract<23:16>(v6771)
  t491 = extract<15:8>(v6771)
  t492 = extract<63:56>(v7070)
  t493 = extract<55:48>(v7070)
  t494 = extract<47:40>(v7070)
  t495 = extract<39:32>(v7070)
  t496 = extract<31:24>(v7070)
  t497 = extract<23:16>(v7070)
  t498 = extract<15:8>(v7070)
  t499 = extract<63:56>(v7083)
  t500 = extract<55:48>(v7083)
  t501 = extract<47:40>(v7083)
  t502 = extract<39:32>(v7083)
  t503 = extract<31:24>(v7083)
  t504 = extract<23:16>(v7083)
  t505 = extract<15:8>(v7083)
  t506 = extract<63:56>(v6912)
  t507 = extract<55:48>(v6912)
  t508 = extract<47:40>(v6912)
  t509 = extract<39:32>(v6912)
  t510 = extract<31:24>(v6912)
  t511 = extract<23:16>(v6912)
  t512 = extract<15:8>(v6912)
  t513 = (0x1 | (((v7005 == 0) ? 0x1 : 0x0) & 0xde))
  t514 = zext<?>(v7190)
  t515 = extract<63:56>(v7270)
  t516 = extract<55:48>(v7270)
  t517 = extract<47:40>(v7270)
  t518 = extract<39:32>(v7270)
  t519 = extract<31:24>(v7270)
  t520 = extract<23:16>(v7270)
  t521 = extract<15:8>(v7270)
  t522 = extract<63:56>(v7305)
  t523 = extract<55:48>(v7305)
  t524 = extract<47:40>(v7305)
  t525 = extract<39:32>(v7305)
  t526 = extract<31:24>(v7305)
  t527 = extract<23:16>(v7305)
  t528 = extract<15:8>(v7305)
  t529 = extract<63:56>(v7428)
  t530 = extract<55:48>(v7428)
  t531 = extract<47:40>(v7428)
  t532 = extract<39:32>(v7428)
  t533 = extract<31:24>(v7428)
  t534 = extract<23:16>(v7428)
  t535 = extract<15:8>(v7428)
  t536 = extract<63:56>(v7463)
  t537 = extract<55:48>(v7463)
  t538 = extract<47:40>(v7463)
  t539 = extract<39:32>(v7463)
  t540 = extract<31:24>(v7463)
  t541 = extract<23:16>(v7463)
  t542 = extract<15:8>(v7463)
  t543 = extract<63:56>(v7591)
  t544 = extract<55:48>(v7591)
  t545 = extract<47:40>(v7591)
  t546 = extract<39:32>(v7591)
  t547 = extract<31:24>(v7591)
  t548 = extract<23:16>(v7591)
  t549 = extract<15:8>(v7591)
  t550 = extract<63:56>(v7714)
  t551 = extract<55:48>(v7714)
  t552 = extract<47:40>(v7714)
  t553 = extract<39:32>(v7714)
  t554 = extract<31:24>(v7714)
  t555 = extract<23:16>(v7714)
  t556 = extract<15:8>(v7714)
  t557 = extract<63:56>(v7968)
  t558 = extract<55:48>(v7968)
  t559 = extract<47:40>(v7968)
  t560 = extract<39:32>(v7968)
  t561 = extract<31:24>(v7968)
  t562 = extract<23:16>(v7968)
  t563 = extract<15:8>(v7968)
  t564 = extract<63:56>(v7998)
  t565 = extract<55:48>(v7998)
  t566 = extract<47:40>(v7998)
  t567 = extract<39:32>(v7998)
  t568 = extract<31:24>(v7998)
  t569 = extract<23:16>(v7998)
  t570 = extract<15:8>(v7998)
  t571 = extract<7:0>(v8139)
  t572 = (0x2 * extract<7:0>(v8139))
  t573 = (0x3 * extract<7:0>(v8139))
  t574 = (0x4 * extract<7:0>(v8139))
  t575 = (0x5 * extract<7:0>(v8139))
  t576 = (0x6 * extract<7:0>(v8139))
  t577 = (0x7 * extract<7:0>(v8139))
  t578 = (0x8 * extract<7:0>(v8139))
  t579 = (0x9 * extract<7:0>(v8139))
  t580 = (0xa * extract<7:0>(v8139))
  t581 = (0xb * extract<7:0>(v8139))
  t582 = (0xc * extract<7:0>(v8139))
  t583 = (0xd * extract<7:0>(v8139))
  t584 = (0xe * extract<7:0>(v8139))
  t585 = (0xf * extract<7:0>(v8139))
  t586 = (0x10 * extract<7:0>(v8139))
  t587 = (0x11 * extract<7:0>(v8139))
  t588 = (0x12 * extract<7:0>(v8139))
  t589 = (0x13 * extract<7:0>(v8139))
  t590 = (0x14 * extract<7:0>(v8139))
  t591 = (0x15 * extract<7:0>(v8139))
  t592 = (0x16 * extract<7:0>(v8139))
  t593 = (0x17 * extract<7:0>(v8139))
  t594 = (0x18 * extract<7:0>(v8139))
  t595 = (0x19 * extract<7:0>(v8139))
  t596 = (0x1a * extract<7:0>(v8139))
  t597 = (0x1b * extract<7:0>(v8139))
  t598 = (0x1c * extract<7:0>(v8139))
  t599 = (0x1d * extract<7:0>(v8139))
  t600 = (0x1e * extract<7:0>(v8139))
  t601 = (0x1f * extract<7:0>(v8139))
  t602 = (0x20 * extract<7:0>(v8139))
  t603 = (0x21 * extract<7:0>(v8139))
  t604 = (0x22 * extract<7:0>(v8139))
  t605 = (0x23 * extract<7:0>(v8139))
  t606 = (0x24 * extract<7:0>(v8139))
  t607 = (0x25 * extract<7:0>(v8139))
  t608 = (0x26 * extract<7:0>(v8139))
  t609 = (0x27 * extract<7:0>(v8139))
  t610 = (0x28 * extract<7:0>(v8139))
  t611 = (0x29 * extract<7:0>(v8139))
  t612 = (0x2a * extract<7:0>(v8139))
  t613 = (0x2b * extract<7:0>(v8139))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a64b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14197f761: mov rbp, rsp
    rbp = v2770;

    // 0x14197f76b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14197f776: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14197f782: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14197f78e: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14197f796: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14197f7d0: mov rbx, r8
    rbx = v2875;

    // 0x14197f7da: mov rax, r13
    rax = v2879;

    // 0x14197f7e0: mov rdi, rax
    rdi = v2883;

    // 0x14197f7ff: imul r8, rbx
    r8 = v2903;

    // 0x14197f806: mov r11, r9
    r11 = v2831;

    // 0x14197f80c: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x14197f815: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14197f824: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14197f851: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14197f860: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14197f86c: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x14197f874: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x14197f883: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x14197f892: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14197f8a1: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14197f8cb: mov rdi, rax
    rdi = v2883;

    // 0x14197f8de: imul r8, rbx
    r8 = v3121;

    // 0x14197f903: mov rdx, rax
    rdx = v2883;

    // 0x14197f916: imul r8, rbx
    r8 = v3183;

    // 0x14197f92d: mov r9, rax
    r9 = v2883;

    // 0x14197f940: imul r8, rbx
    r8 = v3232;

    // 0x14197f98e: add rdx, r9
    rdx = v3315;

    // 0x14197f9a5: sub rdi, r10
    rdi = t1;

    // 0x14197f9b2: add r8, rdi
    r8 = t2;

    // 0x14197f9b9: add r8, r10
    r8 = v3037;

    // 0x14197f9d7: mov rdi, rax
    rdi = v2883;

    // 0x14197f9ea: imul r8, rbx
    r8 = v3419;

    // 0x14197fa1d: mov rdi, rax
    rdi = v2883;

    // 0x14197fa30: imul r8, rbx
    r8 = v3494;

    // 0x14197fa67: mov rdi, rax
    rdi = v2883;

    // 0x14197fa7a: imul r8, rbx
    r8 = v3580;

    // 0x14197fa7e: mov r14, rbx
    r14 = v2877;

    // 0x14197fab0: mov rdx, r11
    rdx = v2936;

    // 0x14197faca: movdqu xmm0, xmmword ptr [r8 + r13]
    zmm0 = t3;

    // 0x14197fb9f: mov rdi, qword ptr [rdi + r13]
    rdi = t4;

    // 0x14197fbae: mov rdi, qword ptr [r8 + r13]
    rdi = t4;

    // 0x14197fbbd: mov rdi, qword ptr [r9 + r13]
    rdi = t4;

    // 0x14197fbcc: mov rdi, qword ptr [r10 + r13]
    rdi = t4;

    // 0x14197fbd8: mov rdi, qword ptr [r11 + r13]
    rdi = t4;

    // 0x14197fbe4: mov rdi, qword ptr [r15 + r13]
    rdi = t4;

    // 0x14197fbf3: mov r11, rcx
    r11 = v3261;

    // 0x14197fbf6: mov rcx, qword ptr [rdx + r13]
    rcx = t4;

    // 0x14197fc0b: mov rdi, rax
    rdi = v2883;

    // 0x14197fc22: imul rcx, r14
    rcx = v4011;

    // 0x14197fc6b: imul rdi, r8
    rdi = v4094;

    // 0x14197fc6f: mov rbx, r8
    rbx = v4065;

    // 0x14197fc96: mov r8, qword ptr [rbp - 0x18]
    r8 = v2936;

    // 0x14197fca8: add rcx, r9
    rcx = v4164;

    // 0x14197fcd6: mov rax, rcx
    rax = v4218;

    // 0x14197fcd9: imul rax, r14
    rax = v4226;

    // 0x14197fd06: imul rdi, rbx
    rdi = v4259;

    // 0x14197fd14: add r10, rcx
    r10 = v4303;

    // 0x14197fd2f: sub rdi, r13
    rdi = v4343;

    // 0x14197fd43: mov r8, qword ptr [rbp - 0x38]
    r8 = v3024;

    // 0x14197fd47: mov r11, r8
    r11 = v4372;

    // 0x14197fd4a: xor r11, r10
    r11 = v4370;

    // 0x14197fd51: mov rdx, r11
    rdx = v4383;

    // 0x14197fd5c: mov r9, r11
    r9 = v4383;

    // 0x14197fd87: mov r10, r8
    r10 = v4372;

    // 0x14197fd8a: xor r10, rdi
    r10 = v4446;

    // 0x14197fd91: mov rdx, r10
    rdx = v4457;

    // 0x14197fd98: mov r11, r10
    r11 = v4457;

    // 0x14197fdc6: mov r11, r8
    r11 = v4372;

    // 0x14197fdc9: xor r11, r10
    r11 = v4518;

    // 0x14197fdd0: mov rdx, r11
    rdx = v4529;

    // 0x14197fdd7: mov rbx, r11
    rbx = v4529;

    // 0x14197fe05: mov rbx, r8
    rbx = v4372;

    // 0x14197fe08: xor rbx, r10
    rbx = v4589;

    // 0x14197fe0f: mov rdx, rbx
    rdx = v4600;

    // 0x14197fe16: mov r15, rbx
    r15 = v4600;

    // 0x14197fe3a: imul r14, qword ptr [rbp - 0x10]
    r14 = v4427;

    // 0x14197fe3f: add r14, r13
    r14 = v4660;

    // 0x14197fe5d: mov rbx, r8
    rbx = v4372;

    // 0x14197fe60: xor rbx, r11
    rbx = v4699;

    // 0x14197fe67: mov rdx, rbx
    rdx = v4710;

    // 0x14197fe6e: mov r15, rbx
    r15 = v4710;

    // 0x14197fe9d: mov r8, rax
    r8 = v4775;

    // 0x14197feae: mov r13, qword ptr [rbp - 0x90]
    r13 = v3065;

    // 0x14197feb5: mov r11, r13
    r11 = v4797;

    // 0x14197feb8: xor r11, r10
    r11 = t5;

    // 0x14197febb: imul r11, r10
    r11 = t6;

    // 0x14197febf: mov rdx, r11
    rdx = v4808;

    // 0x14197fec2: shr rdx, 0x3c
    rdx = t7;

    // 0x14197fecc: mov r9, r11
    r9 = v4808;

    // 0x14197fed1: shr r9, cl
    r9 = t8;

    // 0x14197fed4: mov ecx, edx
    rcx = t9;

    // 0x14197fed6: shr r9, cl
    r9 = t10;

    // 0x14197fed9: xor r9, r11
    r9 = t11;

    // 0x14197fee6: mov r15, r13
    r15 = v4797;

    // 0x14197fee9: xor r15, rbx
    r15 = t12;

    // 0x14197feec: imul r15, rbx
    r15 = t13;

    // 0x14197fef0: mov rdx, r15
    rdx = v4877;

    // 0x14197fef3: shr rdx, 0x3c
    rdx = t14;

    // 0x14197fef7: mov r11, r15
    r11 = v4877;

    // 0x14197fefc: shr r11, cl
    r11 = t15;

    // 0x14197feff: mov ecx, edx
    rcx = t16;

    // 0x14197ff01: shr r11, cl
    r11 = t17;

    // 0x14197ff04: imul r9, r10
    r9 = t18;

    // 0x14197ff08: xor r11, r15
    r11 = t19;

    // 0x14197ff0b: imul r11, rbx
    r11 = t20;

    // 0x14197ff0f: xor r11, r9
    r11 = t21;

    // 0x14197ff1c: mov rbx, r13
    rbx = v4797;

    // 0x14197ff1f: xor rbx, r10
    rbx = t22;

    // 0x14197ff22: imul rbx, r10
    rbx = t23;

    // 0x14197ff26: mov rdx, rbx
    rdx = v4944;

    // 0x14197ff29: shr rdx, 0x3c
    rdx = t24;

    // 0x14197ff2d: mov r15, rbx
    r15 = v4944;

    // 0x14197ff32: shr r15, cl
    r15 = t25;

    // 0x14197ff35: mov ecx, edx
    rcx = t26;

    // 0x14197ff37: shr r15, cl
    r15 = t27;

    // 0x14197ff44: xor rcx, r11
    rcx = t28;

    // 0x14197ff47: mov r11, rcx
    r11 = v4980;

    // 0x14197ff51: xor r15, rbx
    r15 = t29;

    // 0x14197ff54: imul r15, r10
    r15 = t30;

    // 0x14197ff58: xor r15, r9
    r15 = t31;

    // 0x14197ff65: xor rdx, r15
    rdx = t32;

    // 0x14197ff73: mov r8, rsi
    r8 = v2833;

    // 0x14197ff82: mov r14, qword ptr [rbp - 0x30]
    r14 = v3592;

    // 0x14197ff97: sub r10, rdi
    r10 = v5079;

    // 0x14197ff9a: imul r10, rcx
    r10 = v5081;

    // 0x14197ff9e: mov rcx, r11
    rcx = v4987;

    // 0x14197ffa1: or rcx, rdx
    rcx = t33;

    // 0x14197ffa4: sete sil
    rsi = t34;

    // 0x14197ffb2: mov rdx, r13
    rdx = v4797;

    // 0x14197ffb5: xor rdx, r11
    rdx = t35;

    // 0x14197ffb8: imul rdx, r11
    rdx = t36;

    // 0x14197ffbc: mov rbx, rdx
    rbx = v5115;

    // 0x14197ffbf: shr rbx, 0x3c
    rbx = t37;

    // 0x14197ffc3: mov r15, rdx
    r15 = v5115;

    // 0x14197ffc8: shr r15, cl
    r15 = t38;

    // 0x14197ffcb: mov ecx, ebx
    rcx = t39;

    // 0x14197ffcd: shr r15, cl
    r15 = t40;

    // 0x14197ffd0: xor r15, rdx
    r15 = t41;

    // 0x14197ffd3: imul r15, r11
    r15 = t42;

    // 0x14197ffd7: mov r11, r14
    r11 = v5059;

    // 0x14197ffda: and r11b, sil
    r11 = t43;

    // 0x14197ffdd: xor r15, r9
    r15 = t44;

    // 0x14197ffea: xor rcx, r15
    rcx = t45;

    // 0x14197fff9: sete dl
    rdx = t46;

    // 0x14197fffc: movzx ecx, r11b
    rcx = t47;

    // 0x141980000: and edx, ecx
    rdx = t48;

    // 0x141980002: mov rbx, rdx
    rbx = v5205;

    // 0x141980013: mov r11, r13
    r11 = v4797;

    // 0x141980016: xor r11, rsi
    r11 = t49;

    // 0x141980019: imul r11, rsi
    r11 = t50;

    // 0x14198001d: mov rdx, r11
    rdx = v5236;

    // 0x141980020: shr rdx, 0x3c
    rdx = t51;

    // 0x141980024: mov r14, r11
    r14 = v5236;

    // 0x141980029: shr r14, cl
    r14 = t52;

    // 0x14198002c: mov ecx, edx
    rcx = t53;

    // 0x14198002e: shr r14, cl
    r14 = t54;

    // 0x141980031: xor r14, r11
    r14 = t55;

    // 0x141980034: imul r14, rsi
    r14 = t56;

    // 0x141980038: xor r14, r9
    r14 = t57;

    // 0x141980042: add r10, rdi
    r10 = v5089;

    // 0x141980045: mov rax, r14
    rax = v5281;

    // 0x141980048: sub rax, r10
    rax = t58;

    // 0x14198005c: add rcx, rax
    rcx = t59;

    // 0x14198005f: imul rcx, rbx
    rcx = t60;

    // 0x141980063: add rcx, r10
    rcx = t61;

    // 0x141980066: mov r15, rcx
    r15 = v5342;

    // 0x141980073: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3024;

    // 0x141980077: mov r10, rdi
    r10 = v5354;

    // 0x14198007a: xor r10, r9
    r10 = v5352;

    // 0x141980081: mov rdx, r10
    rdx = v5365;

    // 0x14198008f: mov rsi, r10
    rsi = v5365;

    // 0x1419800ad: mov r10, rdi
    r10 = v5354;

    // 0x1419800b0: xor r10, r9
    r10 = v5425;

    // 0x1419800b7: mov rdx, r10
    rdx = v5436;

    // 0x1419800be: mov r11, r10
    r11 = v5436;

    // 0x1419800ec: mov r11, rdi
    r11 = v5354;

    // 0x1419800ef: xor r11, r10
    r11 = v5496;

    // 0x1419800f6: mov rdx, r11
    rdx = v5507;

    // 0x1419800fd: mov rbx, r11
    rbx = v5507;

    // 0x141980124: mov rbx, r8
    rbx = v5042;

    // 0x141980127: mov r8, qword ptr [rbp - 0x10]
    r8 = v4065;

    // 0x141980138: sub r10, r15
    r10 = t62;

    // 0x141980145: imul r10, rdx
    r10 = v5582;

    // 0x141980149: mov r13, r10
    r13 = v5603;

    // 0x141980161: mov r11, rdi
    r11 = v5354;

    // 0x141980164: xor r11, r10
    r11 = v5629;

    // 0x14198016b: mov rdx, r11
    rdx = v5640;

    // 0x141980172: mov r14, r11
    r14 = v5640;

    // 0x14198019e: mov r11, rdx
    r11 = v5715;

    // 0x1419801ab: mov r10, rdi
    r10 = v5354;

    // 0x1419801ae: xor r10, r8
    r10 = v5719;

    // 0x1419801b5: mov rdx, r10
    rdx = v5730;

    // 0x1419801bc: mov rdi, r10
    rdi = v5730;

    // 0x1419801d0: mov r12, r11
    r12 = v5765;

    // 0x1419801e8: mov rax, rdi
    rax = v5796;

    // 0x1419801eb: mov r14, r15
    r14 = v5350;

    // 0x1419801f5: sub rax, r15
    rax = t63;

    // 0x1419801f8: sub rax, r13
    rax = t64;

    // 0x141980205: add r15, rax
    r15 = t65;

    // 0x141980212: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3941;

    // 0x141980216: mov r8, rdi
    r8 = v5857;

    // 0x141980219: xor r8, rsi
    r8 = t66;

    // 0x14198021c: imul r8, rsi
    r8 = t67;

    // 0x141980220: mov rdx, r8
    rdx = v5868;

    // 0x141980223: shr rdx, 0x3c
    rdx = t68;

    // 0x141980227: mov rax, rbx
    rax = v5569;

    // 0x141980234: mov r9, r8
    r9 = v5868;

    // 0x141980239: shr r9, cl
    r9 = t69;

    // 0x14198023c: mov ecx, edx
    rcx = t70;

    // 0x14198023e: shr r9, cl
    r9 = t71;

    // 0x141980241: xor r9, r8
    r9 = t72;

    // 0x14198024e: mov r11, rdi
    r11 = v5857;

    // 0x141980251: xor r11, r10
    r11 = t73;

    // 0x141980254: imul r11, r10
    r11 = t74;

    // 0x141980258: mov rdx, r11
    rdx = v5948;

    // 0x14198025b: shr rdx, 0x3c
    rdx = t75;

    // 0x14198025f: mov r8, r11
    r8 = v5948;

    // 0x141980264: shr r8, cl
    r8 = t76;

    // 0x141980267: mov ecx, edx
    rcx = t77;

    // 0x141980269: shr r8, cl
    r8 = t78;

    // 0x14198026c: imul r9, rsi
    r9 = t79;

    // 0x141980270: xor r8, r11
    r8 = t80;

    // 0x141980273: imul r8, r10
    r8 = t81;

    // 0x141980277: xor r8, r9
    r8 = t82;

    // 0x141980284: mov r10, rdi
    r10 = v5857;

    // 0x141980287: mov r13, rdi
    r13 = v5857;

    // 0x14198028a: xor r10, rsi
    r10 = t83;

    // 0x14198028d: imul r10, rsi
    r10 = t84;

    // 0x141980291: mov rdx, r10
    rdx = v6017;

    // 0x141980294: shr rdx, 0x3c
    rdx = t85;

    // 0x141980298: mov r11, r10
    r11 = v6017;

    // 0x14198029d: shr r11, cl
    r11 = t86;

    // 0x1419802a0: mov ecx, edx
    rcx = t87;

    // 0x1419802a2: shr r11, cl
    r11 = t88;

    // 0x1419802af: xor rcx, r8
    rcx = t89;

    // 0x1419802b2: xor r11, r10
    r11 = t90;

    // 0x1419802b5: imul r11, rsi
    r11 = t91;

    // 0x1419802b9: xor r11, r9
    r11 = t92;

    // 0x1419802c6: xor rdx, r11
    rdx = t93;

    // 0x1419802d0: mov rax, qword ptr [rbp - 0x28]
    rax = v3975;

    // 0x1419802d7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5603;

    // 0x1419802db: lea r12, [rsi + r15]
    r12 = v6102;

    // 0x1419802df: add r12, r14
    r12 = t94;

    // 0x1419802ec: sub r10, r12
    r10 = t95;

    // 0x1419802f7: or rdx, rcx
    rdx = t96;

    // 0x1419802fa: sete r11b
    r11 = t97;

    // 0x141980308: mov r14, r13
    r14 = v6008;

    // 0x14198030b: xor r14, rdi
    r14 = t98;

    // 0x14198030e: imul r14, rdi
    r14 = t99;

    // 0x141980312: mov rsi, r14
    rsi = v6150;

    // 0x141980315: shr rsi, 0x3c
    rsi = t100;

    // 0x141980319: mov rdx, r14
    rdx = v6150;

    // 0x14198031e: shr rdx, cl
    rdx = t101;

    // 0x141980321: mov ecx, esi
    rcx = t102;

    // 0x141980323: shr rdx, cl
    rdx = t103;

    // 0x141980330: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4315;

    // 0x141980334: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4664;

    // 0x14198033f: xor rdx, r14
    rdx = t104;

    // 0x141980342: imul rdx, rdi
    rdx = t105;

    // 0x141980346: and r11b, al
    r11 = t106;

    // 0x141980349: xor rdx, r9
    rdx = t107;

    // 0x14198035e: sete al
    rax = t108;

    // 0x141980367: mov r14, rax
    r14 = v6242;

    // 0x141980374: mov r13, qword ptr [rbp - 0x40]
    r13 = v3941;

    // 0x141980378: mov r11, r13
    r11 = v6253;

    // 0x14198037b: xor r11, rdi
    r11 = t109;

    // 0x14198037e: imul r11, rdi
    r11 = t110;

    // 0x141980382: mov rdx, r11
    rdx = v6264;

    // 0x141980385: shr rdx, 0x3c
    rdx = t111;

    // 0x141980389: mov rax, r11
    rax = v6264;

    // 0x14198038e: shr rax, cl
    rax = t112;

    // 0x141980391: mov ecx, edx
    rcx = t113;

    // 0x141980393: shr rax, cl
    rax = t114;

    // 0x141980396: xor rax, r11
    rax = t115;

    // 0x141980399: imul rax, rdi
    rax = t116;

    // 0x14198039d: xor rax, r9
    rax = t117;

    // 0x1419803a4: sub rax, qword ptr [rbp - 0xa8]
    rax = t118;

    // 0x1419803ab: sub rax, qword ptr [rbp - 0x20]
    rax = t119;

    // 0x1419803af: sub rax, r15
    rax = v6335;

    // 0x1419803b2: sub rax, r10
    rax = v6343;

    // 0x1419803bf: add rcx, rax
    rcx = t120;

    // 0x1419803c2: add r12, qword ptr [rbp - 0xa0]
    r12 = t121;

    // 0x1419803c9: add r12, r10
    r12 = v6369;

    // 0x1419803cc: mov rbx, r14
    rbx = v6249;

    // 0x1419803d7: add r12, rcx
    r12 = v6377;

    // 0x1419803e4: mov r15, qword ptr [rbp - 0x78]
    r15 = v5569;

    // 0x1419803ef: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2805;

    // 0x1419803f6: sub rcx, rax
    rcx = t122;

    // 0x141980403: add rcx, rdi
    rcx = t123;

    // 0x141980406: mov r10, qword ptr [rbp - 0x58]
    r10 = v5061;

    // 0x14198040a: or r10, qword ptr [rbp - 0x30]
    r10 = t124;

    // 0x14198040e: mov rsi, r10
    rsi = v6451;

    // 0x141980415: mov r11, qword ptr [rbp - 0x60]
    r11 = v4775;

    // 0x141980419: or rsi, r11
    rsi = v6458;

    // 0x141980420: mov rdx, rsi
    rdx = v6473;

    // 0x141980423: imul rdx, rcx
    rdx = t125;

    // 0x141980427: or rbx, r8
    rbx = v6124;

    // 0x14198042a: mov r9, qword ptr [rbp - 0x50]
    r9 = v2946;

    // 0x14198042e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3977;

    // 0x141980432: sub rsi, r9
    rsi = t126;

    // 0x141980439: add rsi, r9
    rsi = v6504;

    // 0x141980440: sub r9, rax
    r9 = t127;

    // 0x141980443: sub r9, rdx
    r9 = t128;

    // 0x141980446: add r9, rdi
    r9 = t129;

    // 0x141980449: sub rcx, rdx
    rcx = t130;

    // 0x14198044c: add rdx, rax
    rdx = t131;

    // 0x14198044f: mov r14, qword ptr [rbp - 0x80]
    r14 = v5765;

    // 0x141980453: mov rax, r14
    rax = v6579;

    // 0x141980456: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5590;

    // 0x14198045d: or rax, rdi
    rax = v6583;

    // 0x141980464: imul r9, rax
    r9 = v6555;

    // 0x141980468: sub rcx, r9
    rcx = t132;

    // 0x14198046b: add rdx, r9
    rdx = t133;

    // 0x141980478: add rsi, rdx
    rsi = t134;

    // 0x14198047f: add rsi, rcx
    rsi = v6625;

    // 0x141980482: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2911;

    // 0x141980489: mov rax, r13
    rax = v6253;

    // 0x14198048c: sub rax, rcx
    rax = t135;

    // 0x141980493: add rax, rcx
    rax = v6645;

    // 0x14198049a: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2959;

    // 0x1419804a1: mov rax, qword ptr [rbp - 0x70]
    rax = v3924;

    // 0x1419804a5: sub rax, rcx
    rax = t136;

    // 0x1419804ac: add rax, rcx
    rax = v6680;

    // 0x1419804b3: pshufd xmm1, xmm0, 0xee
    zmm1 = t137;

    // 0x1419804b8: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3052;

    // 0x1419804bf: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2818;

    // 0x1419804c6: sub rcx, r13
    rcx = t138;

    // 0x1419804c9: or r8, rdi
    r8 = v6583;

    // 0x1419804cc: or r8, r11
    r8 = v6730;

    // 0x1419804cf: or r8, r14
    r8 = v6737;

    // 0x1419804d2: or r8, r10
    r8 = t139;

    // 0x1419804d5: mov rax, qword ptr [rbp - 0x10]
    rax = v6249;

    // 0x1419804d9: or r8, rax
    r8 = v6751;

    // 0x1419804dc: imul rcx, r8
    rcx = t140;

    // 0x1419804e0: add rcx, r13
    rcx = t141;

    // 0x1419804e3: mov r10, r13
    r10 = v6718;

    // 0x1419804e6: movq rdx, xmm0
    rdx = t142;

    // 0x1419804eb: mov r9, qword ptr [rbp - 0x110]
    r9 = v2998;

    // 0x1419804f2: sub rdx, r9
    rdx = v6781;

    // 0x1419804f5: movq r11, xmm1
    r11 = t143;

    // 0x1419804fa: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2985;

    // 0x141980501: sbb r11, rdi
    r11 = t144;

    // 0x141980504: mov r14, r15
    r14 = v6412;

    // 0x141980507: mov r15, qword ptr [rbp - 0x28]
    r15 = v3975;

    // 0x141980519: add rdx, r9
    rdx = v6783;

    // 0x14198052c: mov rax, r14
    rax = v6805;

    // 0x14198052f: mov r14, qword ptr [rbp - 0x18]
    r14 = v2936;

    // 0x141980533: mov r9, qword ptr [rbp - 0x120]
    r9 = v3011;

    // 0x14198053a: sub r9, r14
    r9 = t145;

    // 0x14198053d: sub r9, rdi
    r9 = t146;

    // 0x141980540: mov r15, r9
    r15 = v6870;

    // 0x14198054d: add r9, r15
    r9 = t147;

    // 0x141980550: imul r9, r8
    r9 = t148;

    // 0x141980564: add r14, r9
    r14 = t149;

    // 0x141980571: mov r8, qword ptr [rbp - 0x38]
    r8 = v3024;

    // 0x141980580: or rdi, r8
    rdi = v6946;

    // 0x141980583: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5178;

    // 0x14198058a: or r15, qword ptr [rbp - 0xc8]
    r15 = t150;

    // 0x14198059f: mov rax, rdi
    rax = v6948;

    // 0x1419805b4: mov r9b, byte ptr [rbp - 1]
    r9 = t151;

    // 0x1419805b8: mov r13b, byte ptr [rbp - 3]
    r13 = t152;

    // 0x1419805bc: or r9b, r13b
    r9 = t151;

    // 0x1419805bf: or r15, qword ptr [rbp - 0xd0]
    r15 = t153;

    // 0x1419805d0: lea rax, [r15 + r12 + 0x1e53b]
    rax = t154;

    // 0x1419805dc: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x1419805f1: mov rax, qword ptr [rbp - 0x40]
    rax = v6661;

    // 0x1419805fa: mov rax, qword ptr [rbp - 0x68]
    rax = v6520;

    // 0x141980603: mov rax, qword ptr [rbp - 0x70]
    rax = v6696;

    // 0x141980627: setne dl
    rdx = t155;

    // 0x141980639: lea r14, [rcx + r15]
    r14 = v7007;

    // 0x14198063d: imul r14, qword ptr [rbp - 0x58]
    r14 = t156;

    // 0x141980642: or dl, r13b
    rdx = t155;

    // 0x141980645: and dl, r9b
    rdx = t157;

    // 0x141980648: sub rcx, r14
    rcx = t158;

    // 0x141980655: add r9, rcx
    r9 = t159;

    // 0x141980658: mov rax, qword ptr [rbp - 0x88]
    rax = v5590;

    // 0x14198065f: imul r9, rax
    r9 = v7167;

    // 0x141980666: or r11b, dl
    r11 = t160;

    // 0x141980669: movzx edx, r11b
    rdx = t161;

    // 0x14198066d: mov rax, qword ptr [rbp - 0x38]
    rax = v3024;

    // 0x141980671: lea r11, [r8 + rax]
    r11 = v6966;

    // 0x141980675: imul rdx, r11
    rdx = t162;

    // 0x14198067d: sub r8, rdx
    r8 = t163;

    // 0x141980680: add rdi, r8
    rdi = v7206;

    // 0x141980691: add r11, r8
    r11 = v7206;

    // 0x141980694: add rdx, qword ptr [rbp - 0x28]
    rdx = t164;

    // 0x141980698: mov r13, qword ptr [rbp - 0x80]
    r13 = v5765;

    // 0x1419806a0: sub r11, rdi
    r11 = v7228;

    // 0x1419806a3: add rdx, rdi
    rdx = v7236;

    // 0x1419806aa: add rdx, r11
    rdx = v7258;

    // 0x1419806b5: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3037;

    // 0x1419806bc: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3958;

    // 0x1419806c3: sub rdi, rdx
    rdi = t165;

    // 0x1419806ca: add rdi, rdx
    rdi = v7289;

    // 0x1419806d5: mov dil, byte ptr [rbp - 1]
    rdi = t166;

    // 0x1419806d9: or dil, byte ptr [rbp - 2]
    rdi = t166;

    // 0x1419806df: mov r8, qword ptr [rbp - 0x158]
    r8 = v3039;

    // 0x1419806e6: sub r8, rdx
    r8 = v7335;

    // 0x1419806f0: or rdi, r13
    rdi = v7244;

    // 0x1419806f7: mov rax, qword ptr [rbp - 0x138]
    rax = v3890;

    // 0x1419806fe: sub rax, rdx
    rax = v7365;

    // 0x141980701: add rdx, rdi
    rdx = v7361;

    // 0x141980704: sub rax, rdi
    rax = v7367;

    // 0x14198070b: add rax, rdx
    rax = v7375;

    // 0x141980716: mov rax, qword ptr [rbp - 0x140]
    rax = v3873;

    // 0x14198071d: sub rax, r10
    rax = t167;

    // 0x141980724: add rax, r10
    rax = v6779;

    // 0x14198072f: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3065;

    // 0x141980736: mov rax, qword ptr [rbp - 0x148]
    rax = v3907;

    // 0x14198073d: sub rax, rdx
    rax = t168;

    // 0x141980744: add rax, rdx
    rax = v7447;

    // 0x141980759: mov r10, qword ptr [rbp - 0x78]
    r10 = v5569;

    // 0x141980760: mov r11, qword ptr [rbp - 0x160]
    r11 = v3078;

    // 0x141980767: sub r11, rdx
    r11 = t169;

    // 0x141980774: add r11, rdi
    r11 = t170;

    // 0x141980777: mov rax, qword ptr [rbp - 0x20]
    rax = v6473;

    // 0x14198077b: imul rax, r11
    rax = t171;

    // 0x14198077f: add rdx, rax
    rdx = t172;

    // 0x141980782: mov rsi, rax
    rsi = v7515;

    // 0x141980785: mov rax, qword ptr [rbp - 0xe8]
    rax = v4197;

    // 0x14198078c: mov r8, rax
    r8 = v7529;

    // 0x14198078f: sub r8, rdx
    r8 = t173;

    // 0x141980792: add r8, rdi
    r8 = t174;

    // 0x141980795: imul r8, qword ptr [rbp - 0x50]
    r8 = v7541;

    // 0x14198079a: sub r11, rsi
    r11 = t175;

    // 0x14198079d: sub r11, r8
    r11 = t176;

    // 0x1419807a0: add r8, rdx
    r8 = t177;

    // 0x1419807ad: add rdx, r8
    rdx = t178;

    // 0x1419807b4: add rdx, r11
    rdx = v7579;

    // 0x1419807c9: add rdx, qword ptr [rbp - 0xe0]
    rdx = t179;

    // 0x1419807d0: imul rdx, qword ptr [rbp - 0x30]
    rdx = t180;

    // 0x1419807d5: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5796;

    // 0x1419807dc: sub r8, rdx
    r8 = t181;

    // 0x1419807e9: add rdi, r8
    rdi = t182;

    // 0x1419807f0: sub rax, rdx
    rax = t183;

    // 0x1419807f3: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2792;

    // 0x1419807fa: sub rax, rdi
    rax = v7648;

    // 0x1419807fd: sub rax, r11
    rax = t184;

    // 0x14198080a: add r8, rax
    r8 = t185;

    // 0x14198080d: add rdx, r11
    rdx = t186;

    // 0x141980810: add rdx, rdi
    rdx = v7684;

    // 0x14198081d: add rdi, rdx
    rdi = t187;

    // 0x141980824: add rdi, r8
    rdi = v7702;

    // 0x14198085b: add rdx, qword ptr [rbp - 0x48]
    rdx = t188;

    // 0x141980864: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2972;

    // 0x14198087b: add rsi, rdx
    rsi = v7789;

    // 0x141980895: sub rcx, r9
    rcx = t189;

    // 0x141980898: add r15, rcx
    r15 = t190;

    // 0x14198089f: sub rcx, r15
    rcx = v7822;

    // 0x1419808ac: add rsi, rcx
    rsi = t191;

    // 0x1419808b3: add rdx, rdi
    rdx = v7777;

    // 0x1419808b6: add rdx, r14
    rdx = t192;

    // 0x1419808b9: add rdx, r9
    rdx = t193;

    // 0x1419808bc: add rdx, r15
    rdx = v7880;

    // 0x1419808bf: add rdx, rsi
    rdx = v7888;

    // 0x1419808cc: add rax, rdx
    rax = t194;

    // 0x1419808cf: add rax, qword ptr [rbp - 0x18]
    rax = t195;

    // 0x1419808da: pop rbp
    rbp = v2057;

    // 0x14046866a: mov rsp, r12
    rsp = v7022;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6637;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6771;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7057;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7070;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7083;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6912;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7270;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7305;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7395;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7428;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7463;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7591;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023664: mov rax, rcx
    rax = v7948;

    // 0x140023667: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140023671: mov r9, rdx
    r9 = v8004;

    // 0x140023674: imul r9, r8
    r9 = t196;

    // 0x140023678: mov r10, r9
    r10 = v8064;

    // 0x14002367b: shr r10, 0x20
    r10 = t197;

    // 0x14002367f: mov rcx, r9
    rcx = v8064;

    // 0x140023682: shr rcx, 0x3c
    rcx = t198;

    // 0x140023686: shr r10, cl
    r10 = t199;

    // 0x140023689: xor r10, r9
    r10 = t200;

    // 0x14002368c: imul r10, r8
    r10 = t201;

    // 0x140023690: xor r10, rdx
    r10 = t202;

    // 0x140023693: mov bl, byte ptr [rax + 8]
    rbx = t203;

    // 0x140023696: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400236a9: imul rax, r10
    rax = t204;

    // 0x1400236b7: xor rcx, rdx
    rcx = t205;

    // 0x1400236ba: xor rcx, rax
    rcx = t206;

    // 0x1400236c7: imul rax, r10
    rax = t207;

    // 0x1400236d2: sub rdx, rax
    rdx = t208;

    // 0x1400236d5: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t209;
    *(uint8_t*)0x7fff001fee4e = t210;
    *(uint8_t*)0x7fff001fee4d = t211;
    *(uint8_t*)0x7fff001fee4c = t212;
    *(uint8_t*)0x7fff001fee4b = t213;
    *(uint8_t*)0x7fff001fee4a = t214;
    *(uint8_t*)0x7fff001fee49 = t215;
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
    *(uint8_t*)0x7fff001fee77 = t216;
    *(uint8_t*)0x7fff001fee76 = t217;
    *(uint8_t*)0x7fff001fee75 = t218;
    *(uint8_t*)0x7fff001fee74 = t219;
    *(uint8_t*)0x7fff001fee73 = t220;
    *(uint8_t*)0x7fff001fee72 = t221;
    *(uint8_t*)0x7fff001fee71 = t222;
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
    *(uint8_t*)0x7fff001fee97 = t223;
    *(uint8_t*)0x7fff001fee96 = t224;
    *(uint8_t*)0x7fff001fee95 = t225;
    *(uint8_t*)0x7fff001fee94 = t226;
    *(uint8_t*)0x7fff001fee93 = t227;
    *(uint8_t*)0x7fff001fee92 = t228;
    *(uint8_t*)0x7fff001fee91 = t229;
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
    *(uint8_t*)0x7fff001feecf = t230;
    *(uint8_t*)0x7fff001feece = t231;
    *(uint8_t*)0x7fff001feecd = t232;
    *(uint8_t*)0x7fff001feecc = t233;
    *(uint8_t*)0x7fff001feecb = t234;
    *(uint8_t*)0x7fff001feeca = t235;
    *(uint8_t*)0x7fff001feec9 = t236;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t237;
    *(uint8_t*)0x7fff001fee26 = t238;
    *(uint8_t*)0x7fff001fee25 = t239;
    *(uint8_t*)0x7fff001fee24 = t240;
    *(uint8_t*)0x7fff001fee23 = t241;
    *(uint8_t*)0x7fff001fee22 = t242;
    *(uint8_t*)0x7fff001fee21 = t243;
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
    *(uint8_t*)0x7fff001fef2f = t244;
    *(uint8_t*)0x7fff001fef2e = t245;
    *(uint8_t*)0x7fff001fef2d = t246;
    *(uint8_t*)0x7fff001fef2c = t247;
    *(uint8_t*)0x7fff001fef2b = t248;
    *(uint8_t*)0x7fff001fef2a = t249;
    *(uint8_t*)0x7fff001fef29 = t250;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t251;
    *(uint8_t*)0x7fff001fef3e = t252;
    *(uint8_t*)0x7fff001fef3d = t253;
    *(uint8_t*)0x7fff001fef3c = t254;
    *(uint8_t*)0x7fff001fef3b = t255;
    *(uint8_t*)0x7fff001fef3a = t256;
    *(uint8_t*)0x7fff001fef39 = t257;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t258;
    *(uint8_t*)0x7fff001fef46 = t259;
    *(uint8_t*)0x7fff001fef45 = t260;
    *(uint8_t*)0x7fff001fef44 = t261;
    *(uint8_t*)0x7fff001fef43 = t262;
    *(uint8_t*)0x7fff001fef42 = t263;
    *(uint8_t*)0x7fff001fef41 = t264;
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
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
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
    *(uint8_t*)0x7fff001fef97 = t272;
    *(uint8_t*)0x7fff001fef96 = t273;
    *(uint8_t*)0x7fff001fef95 = t274;
    *(uint8_t*)0x7fff001fef94 = t275;
    *(uint8_t*)0x7fff001fef93 = t276;
    *(uint8_t*)0x7fff001fef92 = t277;
    *(uint8_t*)0x7fff001fef91 = t278;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t279;
    *(uint8_t*)0x7fff001fef9e = t280;
    *(uint8_t*)0x7fff001fef9d = t281;
    *(uint8_t*)0x7fff001fef9c = t282;
    *(uint8_t*)0x7fff001fef9b = t283;
    *(uint8_t*)0x7fff001fef9a = t284;
    *(uint8_t*)0x7fff001fef99 = t285;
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
    *(uint8_t*)0x7fff001fefb7 = t286;
    *(uint8_t*)0x7fff001fefb6 = t287;
    *(uint8_t*)0x7fff001fefb5 = t288;
    *(uint8_t*)0x7fff001fefb4 = t289;
    *(uint8_t*)0x7fff001fefb3 = t290;
    *(uint8_t*)0x7fff001fefb2 = t291;
    *(uint8_t*)0x7fff001fefb1 = t292;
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

    // 0x1404446fc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a64c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a64d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14197f760: push rbp
    *(uint8_t*)0x7fff001fee37 = t265;
    *(uint8_t*)0x7fff001fee36 = t266;
    *(uint8_t*)0x7fff001fee35 = t267;
    *(uint8_t*)0x7fff001fee34 = t268;
    *(uint8_t*)0x7fff001fee33 = t269;
    *(uint8_t*)0x7fff001fee32 = t270;
    *(uint8_t*)0x7fff001fee31 = t271;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14197f76f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xc6;
    *(uint8_t*)0x7fff001fed96 = 0xb0;
    *(uint8_t*)0x7fff001fed95 = 0x34;
    *(uint8_t*)0x7fff001fed94 = 0x20;
    *(uint8_t*)0x7fff001fed93 = 0x31;
    *(uint8_t*)0x7fff001fed92 = 0x72;
    *(uint8_t*)0x7fff001fed91 = 0xde;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x14197f77b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t293;
    *(uint8_t*)0x7fff001fed46 = t294;
    *(uint8_t*)0x7fff001fed45 = t295;
    *(uint8_t*)0x7fff001fed44 = t296;
    *(uint8_t*)0x7fff001fed43 = t297;
    *(uint8_t*)0x7fff001fed42 = t298;
    *(uint8_t*)0x7fff001fed41 = t299;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x14197f787: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t300;
    *(uint8_t*)0x7fff001fed06 = t301;
    *(uint8_t*)0x7fff001fed05 = t302;
    *(uint8_t*)0x7fff001fed04 = t303;
    *(uint8_t*)0x7fff001fed03 = t304;
    *(uint8_t*)0x7fff001fed02 = t305;
    *(uint8_t*)0x7fff001fed01 = t306;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x14197f7b5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3bb0ab9d91290a45;

    // 0x14197f7b8: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14197f7c9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3bb0ab9d91290a46;

    // 0x14197f7f8: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v2911;

    // 0x14197f811: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t307;
    *(uint8_t*)0x7fff001fede6 = t308;
    *(uint8_t*)0x7fff001fede5 = t309;
    *(uint8_t*)0x7fff001fede4 = t310;
    *(uint8_t*)0x7fff001fede3 = t311;
    *(uint8_t*)0x7fff001fede2 = t312;
    *(uint8_t*)0x7fff001fede1 = t313;
    *(uint64_t*)0x7fff001fede0 = v2946;

    // 0x14197f81d: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t314;
    *(uint8_t*)0x7fff001fed36 = t315;
    *(uint8_t*)0x7fff001fed35 = t316;
    *(uint8_t*)0x7fff001fed34 = t317;
    *(uint8_t*)0x7fff001fed33 = t318;
    *(uint8_t*)0x7fff001fed32 = t319;
    *(uint8_t*)0x7fff001fed31 = t320;
    *(uint64_t*)0x7fff001fed30 = v2959;

    // 0x14197f82c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2972;

    // 0x14197f83b: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2985;

    // 0x14197f84a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2998;

    // 0x14197f859: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t321;
    *(uint8_t*)0x7fff001fed16 = t322;
    *(uint8_t*)0x7fff001fed15 = t323;
    *(uint8_t*)0x7fff001fed14 = t324;
    *(uint8_t*)0x7fff001fed13 = t325;
    *(uint8_t*)0x7fff001fed12 = t326;
    *(uint8_t*)0x7fff001fed11 = t327;
    *(uint64_t*)0x7fff001fed10 = v3011;

    // 0x14197f868: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3024;

    // 0x14197f87c: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t328;
    *(uint8_t*)0x7fff001fecde = t329;
    *(uint8_t*)0x7fff001fecdd = t330;
    *(uint8_t*)0x7fff001fecdc = t331;
    *(uint8_t*)0x7fff001fecdb = t332;
    *(uint8_t*)0x7fff001fecda = t333;
    *(uint8_t*)0x7fff001fecd9 = t334;
    *(uint64_t*)0x7fff001fecd8 = v3039;

    // 0x14197f88b: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t335;
    *(uint8_t*)0x7fff001fed3e = t336;
    *(uint8_t*)0x7fff001fed3d = t337;
    *(uint8_t*)0x7fff001fed3c = t338;
    *(uint8_t*)0x7fff001fed3b = t339;
    *(uint8_t*)0x7fff001fed3a = t340;
    *(uint8_t*)0x7fff001fed39 = t341;
    *(uint64_t*)0x7fff001fed38 = v3052;

    // 0x14197f89a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t342;
    *(uint8_t*)0x7fff001feda6 = t343;
    *(uint8_t*)0x7fff001feda5 = t344;
    *(uint8_t*)0x7fff001feda4 = t345;
    *(uint8_t*)0x7fff001feda3 = t346;
    *(uint8_t*)0x7fff001feda2 = t347;
    *(uint8_t*)0x7fff001feda1 = t348;
    *(uint64_t*)0x7fff001feda0 = v3065;

    // 0x14197f8a9: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t349;
    *(uint8_t*)0x7fff001fecd6 = t350;
    *(uint8_t*)0x7fff001fecd5 = t351;
    *(uint8_t*)0x7fff001fecd4 = t352;
    *(uint8_t*)0x7fff001fecd3 = t353;
    *(uint8_t*)0x7fff001fecd2 = t354;
    *(uint8_t*)0x7fff001fecd1 = t355;
    *(uint64_t*)0x7fff001fecd0 = v3078;

    // 0x14197f8ba: mov dword ptr [rdi + rdx], r10d
    *(uint8_t*)0x7fff001fecc3 = t356;
    *(uint8_t*)0x7fff001fecc2 = t357;
    *(uint8_t*)0x7fff001fecc1 = t358;
    *(uint32_t*)0x7fff001fecc0 = t359;

    // 0x14197f8f2: mov qword ptr [rdi + rdx], r10
    *(uint8_t*)0x7fff001fecc7 = t360;
    *(uint8_t*)0x7fff001fecc6 = t361;
    *(uint8_t*)0x7fff001fecc5 = t362;
    *(uint8_t*)0x7fff001fecc4 = t363;
    *(uint8_t*)0x7fff001fecc3 = t356;
    *(uint8_t*)0x7fff001fecc2 = t357;
    *(uint8_t*)0x7fff001fecc1 = t358;
    *(uint64_t*)0x7fff001fecc0 = v3037;

    // 0x14197f950: cmp rsi, r9
    *(bytes<0>*)<sym> = 0xd575d74fb0fad0ac;

    // 0x14197f960: mov dword ptr [r9 + rdi], r10d
    *(uint8_t*)0x7fff001fecc3 = t356;
    *(uint8_t*)0x7fff001fecc2 = t357;
    *(uint8_t*)0x7fff001fecc1 = t358;
    *(uint32_t*)0x7fff001fecc0 = t359;

    // 0x14197f99e: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t360;
    *(uint8_t*)0x7fff001fece6 = t361;
    *(uint8_t*)0x7fff001fece5 = t362;
    *(uint8_t*)0x7fff001fece4 = t363;
    *(uint8_t*)0x7fff001fece3 = t356;
    *(uint8_t*)0x7fff001fece2 = t357;
    *(uint8_t*)0x7fff001fece1 = t358;
    *(uint64_t*)0x7fff001fece0 = v3037;

    // 0x14197f9c6: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fecc7 = t364;
    *(uint8_t*)0x7fff001fecc6 = t365;
    *(uint8_t*)0x7fff001fecc5 = t366;
    *(uint8_t*)0x7fff001fecc4 = t367;
    *(uint8_t*)0x7fff001fecc3 = t368;
    *(uint8_t*)0x7fff001fecc2 = t369;
    *(uint8_t*)0x7fff001fecc1 = t370;
    *(uint64_t*)0x7fff001fecc0 = v3377;

    // 0x14197fa37: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2936;

    // 0x14197fa9f: mov dword ptr [r8 + rdx], edi
    *(uint8_t*)0x7fff001fecc3 = 0x22;
    *(uint8_t*)0x7fff001fecc2 = 0x60;
    *(uint8_t*)0x7fff001fecc1 = 0x83;
    *(uint32_t*)0x7fff001fecc0 = 0x226083e7;

    // 0x14197faca: movdqu xmm0, xmmword ptr [r8 + r13]
    *(bytes<0>*)<sym> = t371;

    // 0x14197fba3: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = v3388;
    *(uint8_t*)0x7fff001fecf6 = v3389;
    *(uint8_t*)0x7fff001fecf5 = v3390;
    *(uint8_t*)0x7fff001fecf4 = v3391;
    *(uint8_t*)0x7fff001fecf3 = v3630;
    *(uint8_t*)0x7fff001fecf2 = v3631;
    *(uint8_t*)0x7fff001fecf1 = v3632;
    *(uint64_t*)0x7fff001fecf0 = v3873;

    // 0x14197fbb2: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = v3388;
    *(uint8_t*)0x7fff001fecfe = v3389;
    *(uint8_t*)0x7fff001fecfd = v3390;
    *(uint8_t*)0x7fff001fecfc = v3391;
    *(uint8_t*)0x7fff001fecfb = v3630;
    *(uint8_t*)0x7fff001fecfa = v3631;
    *(uint8_t*)0x7fff001fecf9 = v3632;
    *(uint64_t*)0x7fff001fecf8 = v3890;

    // 0x14197fbc1: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = v3388;
    *(uint8_t*)0x7fff001fecee = v3389;
    *(uint8_t*)0x7fff001feced = v3390;
    *(uint8_t*)0x7fff001fecec = v3391;
    *(uint8_t*)0x7fff001feceb = v3630;
    *(uint8_t*)0x7fff001fecea = v3631;
    *(uint8_t*)0x7fff001fece9 = v3632;
    *(uint64_t*)0x7fff001fece8 = v3907;

    // 0x14197fbd0: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = v3388;
    *(uint8_t*)0x7fff001fedc6 = v3389;
    *(uint8_t*)0x7fff001fedc5 = v3390;
    *(uint8_t*)0x7fff001fedc4 = v3391;
    *(uint8_t*)0x7fff001fedc3 = v3630;
    *(uint8_t*)0x7fff001fedc2 = v3631;
    *(uint8_t*)0x7fff001fedc1 = v3632;
    *(uint64_t*)0x7fff001fedc0 = v3924;

    // 0x14197fbdc: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = v3388;
    *(uint8_t*)0x7fff001fedf6 = v3389;
    *(uint8_t*)0x7fff001fedf5 = v3390;
    *(uint8_t*)0x7fff001fedf4 = v3391;
    *(uint8_t*)0x7fff001fedf3 = v3630;
    *(uint8_t*)0x7fff001fedf2 = v3631;
    *(uint8_t*)0x7fff001fedf1 = v3632;
    *(uint64_t*)0x7fff001fedf0 = v3941;

    // 0x14197fbe8: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = v3388;
    *(uint8_t*)0x7fff001fed0e = v3389;
    *(uint8_t*)0x7fff001fed0d = v3390;
    *(uint8_t*)0x7fff001fed0c = v3391;
    *(uint8_t*)0x7fff001fed0b = v3630;
    *(uint8_t*)0x7fff001fed0a = v3631;
    *(uint8_t*)0x7fff001fed09 = v3632;
    *(uint64_t*)0x7fff001fed08 = v3958;

    // 0x14197fbfa: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = v3388;
    *(uint8_t*)0x7fff001fedce = v3389;
    *(uint8_t*)0x7fff001fedcd = v3390;
    *(uint8_t*)0x7fff001fedcc = v3391;
    *(uint8_t*)0x7fff001fedcb = v3630;
    *(uint8_t*)0x7fff001fedca = v3631;
    *(uint8_t*)0x7fff001fedc9 = v3632;
    *(uint64_t*)0x7fff001fedc8 = v3977;

    // 0x14197fc1e: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3592;

    // 0x14197fc30: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x183467f129bba81b;

    // 0x14197fc33: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14197fc44: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x183467f129bba81c;

    // 0x14197fc72: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4065;

    // 0x14197fca4: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3975;

    // 0x14197fd17: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4315;

    // 0x14197fd32: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4197;

    // 0x14197fe42: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x2;
    *(uint8_t*)0x7fff001fed81 = 0x36;
    *(uint64_t*)0x7fff001fed80 = v4664;

    // 0x14197fe8f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xca752e299bdad7f1;

    // 0x14197fea0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4775;

    // 0x14197fed4: mov ecx, edx
    *(bytes<0>*)<sym> = t372;

    // 0x14197feff: mov ecx, edx
    *(bytes<0>*)<sym> = t373;

    // 0x14197ff35: mov ecx, edx
    *(bytes<0>*)<sym> = t374;

    // 0x14197ff4a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t375;
    *(uint8_t*)0x7fff001fed6e = t376;
    *(uint8_t*)0x7fff001fed6d = t377;
    *(uint8_t*)0x7fff001fed6c = t378;
    *(uint8_t*)0x7fff001fed6b = t379;
    *(uint8_t*)0x7fff001fed6a = t380;
    *(uint8_t*)0x7fff001fed69 = t381;
    *(uint64_t*)0x7fff001fed68 = v4980;

    // 0x14197ff68: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t382;
    *(uint8_t*)0x7fff001fed66 = t383;
    *(uint8_t*)0x7fff001fed65 = t384;
    *(uint8_t*)0x7fff001fed64 = t385;
    *(uint8_t*)0x7fff001fed63 = t386;
    *(uint8_t*)0x7fff001fed62 = t387;
    *(uint8_t*)0x7fff001fed61 = t388;
    *(uint64_t*)0x7fff001fed60 = v5020;

    // 0x14197ff7c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xde;

    // 0x14197ff89: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5061;

    // 0x14197ffcb: mov ecx, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x14197ffed: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t390;
    *(uint8_t*)0x7fff001fed76 = t391;
    *(uint8_t*)0x7fff001fed75 = t392;
    *(uint8_t*)0x7fff001fed74 = t393;
    *(uint8_t*)0x7fff001fed73 = t394;
    *(uint8_t*)0x7fff001fed72 = t395;
    *(uint8_t*)0x7fff001fed71 = t396;
    *(uint64_t*)0x7fff001fed70 = v5178;

    // 0x14197fffc: movzx ecx, r11b
    *(bytes<0>*)<sym> = t397;
    *(bytes<0>*)<sym> = t398;

    // 0x141980000: and edx, ecx
    *(bytes<0>*)<sym> = t399;

    // 0x141980005: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t400;
    *(uint8_t*)0x7fff001fee06 = t401;
    *(uint8_t*)0x7fff001fee05 = t402;
    *(uint8_t*)0x7fff001fee04 = t403;
    *(uint8_t*)0x7fff001fee03 = t404;
    *(uint8_t*)0x7fff001fee02 = t405;
    *(uint8_t*)0x7fff001fee01 = t406;
    *(uint64_t*)0x7fff001fee00 = v5205;

    // 0x14198002c: mov ecx, edx
    *(bytes<0>*)<sym> = t407;

    // 0x14198003b: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t408;
    *(uint8_t*)0x7fff001fed56 = t409;
    *(uint8_t*)0x7fff001fed55 = t410;
    *(uint8_t*)0x7fff001fed54 = t411;
    *(uint8_t*)0x7fff001fed53 = t412;
    *(uint8_t*)0x7fff001fed52 = t413;
    *(uint8_t*)0x7fff001fed51 = t414;
    *(uint64_t*)0x7fff001fed50 = v5281;

    // 0x14198004b: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x14198013e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5590;

    // 0x14198014c: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t415;
    *(uint8_t*)0x7fff001fee16 = t416;
    *(uint8_t*)0x7fff001fee15 = t417;
    *(uint8_t*)0x7fff001fee14 = t418;
    *(uint8_t*)0x7fff001fee13 = t419;
    *(uint8_t*)0x7fff001fee12 = t420;
    *(uint8_t*)0x7fff001fee11 = t421;
    *(uint64_t*)0x7fff001fee10 = v5603;

    // 0x141980198: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd14a8d4aaca33163;

    // 0x1419801d3: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5765;

    // 0x1419801e1: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x55;
    *(uint8_t*)0x7fff001fed5e = 0x85;
    *(uint8_t*)0x7fff001fed5d = 0xf4;
    *(uint8_t*)0x7fff001fed5c = 0xf8;
    *(uint8_t*)0x7fff001fed5b = 0x65;
    *(uint8_t*)0x7fff001fed5a = 0x5d;
    *(uint8_t*)0x7fff001fed59 = 0xcb;
    *(uint64_t*)0x7fff001fed58 = v5796;

    // 0x1419801ee: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t422;
    *(uint8_t*)0x7fff001fed8e = t423;
    *(uint8_t*)0x7fff001fed8d = t424;
    *(uint8_t*)0x7fff001fed8c = t425;
    *(uint8_t*)0x7fff001fed8b = t426;
    *(uint8_t*)0x7fff001fed8a = t427;
    *(uint8_t*)0x7fff001fed89 = t428;
    *(uint64_t*)0x7fff001fed88 = v5350;

    // 0x14198022a: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0xa0;
    *(uint8_t*)0x7fff001fedbe = 0xb5;
    *(uint8_t*)0x7fff001fedbd = 0x87;
    *(uint8_t*)0x7fff001fedbc = 0xda;
    *(uint8_t*)0x7fff001fedbb = 0x45;
    *(uint8_t*)0x7fff001fedba = 0xd2;
    *(uint8_t*)0x7fff001fedb9 = 0x5c;
    *(uint64_t*)0x7fff001fedb8 = v5569;

    // 0x14198023c: mov ecx, edx
    *(bytes<0>*)<sym> = t429;

    // 0x141980267: mov ecx, edx
    *(bytes<0>*)<sym> = t430;

    // 0x1419802a0: mov ecx, edx
    *(bytes<0>*)<sym> = t431;

    // 0x141980321: mov ecx, esi
    *(bytes<0>*)<sym> = t432;

    // 0x14198033b: mov qword ptr [rcx + rsi], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x36;
    *(uint64_t*)0x7fff001ff008 = v6188;

    // 0x141980356: cmp rdx, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x141980391: mov ecx, edx
    *(bytes<0>*)<sym> = t434;

    // 0x1419803a0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t435;
    *(uint8_t*)0x7fff001fedee = t436;
    *(uint8_t*)0x7fff001feded = t437;
    *(uint8_t*)0x7fff001fedec = t438;
    *(uint8_t*)0x7fff001fedeb = t439;
    *(uint8_t*)0x7fff001fedea = t440;
    *(uint8_t*)0x7fff001fede9 = t441;
    *(uint64_t*)0x7fff001fede8 = v6309;

    // 0x1419803cf: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6249;

    // 0x141980411: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t442;
    *(uint8_t*)0x7fff001fedde = t443;
    *(uint8_t*)0x7fff001feddd = t444;
    *(uint8_t*)0x7fff001feddc = t445;
    *(uint8_t*)0x7fff001feddb = t446;
    *(uint8_t*)0x7fff001fedda = t447;
    *(uint8_t*)0x7fff001fedd9 = t448;
    *(uint64_t*)0x7fff001fedd8 = v6451;

    // 0x14198041c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t449;
    *(uint8_t*)0x7fff001fee16 = t450;
    *(uint8_t*)0x7fff001fee15 = t451;
    *(uint8_t*)0x7fff001fee14 = t452;
    *(uint8_t*)0x7fff001fee13 = t453;
    *(uint8_t*)0x7fff001fee12 = t454;
    *(uint8_t*)0x7fff001fee11 = t455;
    *(uint64_t*)0x7fff001fee10 = v6473;

    // 0x14198043c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t456;
    *(uint8_t*)0x7fff001fedce = t457;
    *(uint8_t*)0x7fff001fedcd = t458;
    *(uint8_t*)0x7fff001fedcc = t459;
    *(uint8_t*)0x7fff001fedcb = t460;
    *(uint8_t*)0x7fff001fedca = t461;
    *(uint8_t*)0x7fff001fedc9 = t462;
    *(uint64_t*)0x7fff001fedc8 = v6520;

    // 0x141980460: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6585;

    // 0x141980496: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v6661;

    // 0x1419804af: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t463;
    *(uint8_t*)0x7fff001fedc6 = t464;
    *(uint8_t*)0x7fff001fedc5 = t465;
    *(uint8_t*)0x7fff001fedc4 = t466;
    *(uint8_t*)0x7fff001fedc3 = t467;
    *(uint8_t*)0x7fff001fedc2 = t468;
    *(uint8_t*)0x7fff001fedc1 = t469;
    *(uint64_t*)0x7fff001fedc0 = v6696;

    // 0x1419804b3: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t470;

    // 0x1419805b0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xbb;
    *(uint8_t*)0x7fff001fee0e = 0x5;
    *(uint8_t*)0x7fff001fee0d = 0xac;
    *(uint8_t*)0x7fff001fee0c = 0x6e;
    *(uint8_t*)0x7fff001fee0b = 0xab;
    *(uint8_t*)0x7fff001fee0a = 0xde;
    *(uint8_t*)0x7fff001fee09 = 0xda;
    *(uint64_t*)0x7fff001fee08 = v6974;

    // 0x1419805d8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t471;
    *(uint8_t*)0x7fff001fee1e = t472;
    *(uint8_t*)0x7fff001fee1d = t473;
    *(uint8_t*)0x7fff001fee1c = t474;
    *(uint8_t*)0x7fff001fee1b = t475;
    *(uint8_t*)0x7fff001fee1a = t476;
    *(uint8_t*)0x7fff001fee19 = t477;
    *(uint64_t*)0x7fff001fee18 = v7009;

    // 0x1419805e3: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t471;
    *(uint8_t*)0x7fff001fee46 = t472;
    *(uint8_t*)0x7fff001fee45 = t473;
    *(uint8_t*)0x7fff001fee44 = t474;
    *(uint8_t*)0x7fff001fee43 = t475;
    *(uint8_t*)0x7fff001fee42 = t476;
    *(uint8_t*)0x7fff001fee41 = t477;
    *(uint64_t*)0x7fff001fee40 = v7009;

    // 0x1419805e7: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t478;
    *(uint8_t*)0x7fff001fee4e = t479;
    *(uint8_t*)0x7fff001fee4d = t480;
    *(uint8_t*)0x7fff001fee4c = t481;
    *(uint8_t*)0x7fff001fee4b = t482;
    *(uint8_t*)0x7fff001fee4a = t483;
    *(uint8_t*)0x7fff001fee49 = t484;
    *(uint64_t*)0x7fff001fee48 = v6637;

    // 0x1419805ec: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t485;
    *(uint8_t*)0x7fff001fee76 = t486;
    *(uint8_t*)0x7fff001fee75 = t487;
    *(uint8_t*)0x7fff001fee74 = t488;
    *(uint8_t*)0x7fff001fee73 = t489;
    *(uint8_t*)0x7fff001fee72 = t490;
    *(uint8_t*)0x7fff001fee71 = t491;
    *(uint64_t*)0x7fff001fee70 = v6771;

    // 0x1419805f5: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7057;

    // 0x1419805fe: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t492;
    *(uint8_t*)0x7fff001fee96 = t493;
    *(uint8_t*)0x7fff001fee95 = t494;
    *(uint8_t*)0x7fff001fee94 = t495;
    *(uint8_t*)0x7fff001fee93 = t496;
    *(uint8_t*)0x7fff001fee92 = t497;
    *(uint8_t*)0x7fff001fee91 = t498;
    *(uint64_t*)0x7fff001fee90 = v7070;

    // 0x141980607: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t499;
    *(uint8_t*)0x7fff001feece = t500;
    *(uint8_t*)0x7fff001feecd = t501;
    *(uint8_t*)0x7fff001feecc = t502;
    *(uint8_t*)0x7fff001feecb = t503;
    *(uint8_t*)0x7fff001feeca = t504;
    *(uint8_t*)0x7fff001feec9 = t505;
    *(uint64_t*)0x7fff001feec8 = v7083;

    // 0x14198060f: mov qword ptr [r12 + 0xd8], rdx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v6831;

    // 0x141980617: mov qword ptr [r12 + 0xe0], r11
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v6839;

    // 0x14198061f: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t506;
    *(uint8_t*)0x7fff001fef2e = t507;
    *(uint8_t*)0x7fff001fef2d = t508;
    *(uint8_t*)0x7fff001fef2c = t509;
    *(uint8_t*)0x7fff001fef2b = t510;
    *(uint8_t*)0x7fff001fef2a = t511;
    *(uint8_t*)0x7fff001fef29 = t512;
    *(uint64_t*)0x7fff001fef28 = v6912;

    // 0x141980669: movzx edx, r11b
    *(bytes<0>*)<sym> = t513;
    *(bytes<0>*)<sym> = t514;

    // 0x1419806ad: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t515;
    *(uint8_t*)0x7fff001fef36 = t516;
    *(uint8_t*)0x7fff001fef35 = t517;
    *(uint8_t*)0x7fff001fef34 = t518;
    *(uint8_t*)0x7fff001fef33 = t519;
    *(uint8_t*)0x7fff001fef32 = t520;
    *(uint8_t*)0x7fff001fef31 = t521;
    *(uint64_t*)0x7fff001fef30 = v7270;

    // 0x1419806cd: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t522;
    *(uint8_t*)0x7fff001fef3e = t523;
    *(uint8_t*)0x7fff001fef3d = t524;
    *(uint8_t*)0x7fff001fef3c = t525;
    *(uint8_t*)0x7fff001fef3b = t526;
    *(uint8_t*)0x7fff001fef3a = t527;
    *(uint8_t*)0x7fff001fef39 = t528;
    *(uint64_t*)0x7fff001fef38 = v7305;

    // 0x14198070e: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7395;

    // 0x141980727: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t529;
    *(uint8_t*)0x7fff001fef96 = t530;
    *(uint8_t*)0x7fff001fef95 = t531;
    *(uint8_t*)0x7fff001fef94 = t532;
    *(uint8_t*)0x7fff001fef93 = t533;
    *(uint8_t*)0x7fff001fef92 = t534;
    *(uint8_t*)0x7fff001fef91 = t535;
    *(uint64_t*)0x7fff001fef90 = v7428;

    // 0x141980747: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t536;
    *(uint8_t*)0x7fff001fef9e = t537;
    *(uint8_t*)0x7fff001fef9d = t538;
    *(uint8_t*)0x7fff001fef9c = t539;
    *(uint8_t*)0x7fff001fef9b = t540;
    *(uint8_t*)0x7fff001fef9a = t541;
    *(uint8_t*)0x7fff001fef99 = t542;
    *(uint64_t*)0x7fff001fef98 = v7463;

    // 0x1419807b7: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t543;
    *(uint8_t*)0x7fff001fefb6 = t544;
    *(uint8_t*)0x7fff001fefb5 = t545;
    *(uint8_t*)0x7fff001fefb4 = t546;
    *(uint8_t*)0x7fff001fefb3 = t547;
    *(uint8_t*)0x7fff001fefb2 = t548;
    *(uint8_t*)0x7fff001fefb1 = t549;
    *(uint64_t*)0x7fff001fefb0 = v7591;

    // 0x141980827: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t550;
    *(uint8_t*)0x7fff001fefde = t551;
    *(uint8_t*)0x7fff001fefdd = t552;
    *(uint8_t*)0x7fff001fefdc = t553;
    *(uint8_t*)0x7fff001fefdb = t554;
    *(uint8_t*)0x7fff001fefda = t555;
    *(uint8_t*)0x7fff001fefd9 = t556;
    *(uint64_t*)0x7fff001fefd8 = v7714;

    // 0x141980849: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0xd0;
    *(uint8_t*)0x7fff001fefe6 = 0x43;
    *(uint8_t*)0x7fff001fefe5 = 0x62;
    *(uint8_t*)0x7fff001fefe4 = 0x75;
    *(uint8_t*)0x7fff001fefe3 = 0xbb;
    *(uint8_t*)0x7fff001fefe2 = 0x15;
    *(uint8_t*)0x7fff001fefe1 = 0xea;
    *(uint64_t*)0x7fff001fefe0 = v7744;

    // 0x14198087e: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v7797;

    // 0x14046866d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x86;
    *(uint64_t*)0x7fff001fee38 = 0x140468672;

    // 0x14046867a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x86;
    *(uint64_t*)0x7fff001feff8 = 0x14046867e;

    // 0x14002365e: push rsi
    *(uint8_t*)0x7fff001feff7 = t557;
    *(uint8_t*)0x7fff001feff6 = t558;
    *(uint8_t*)0x7fff001feff5 = t559;
    *(uint8_t*)0x7fff001feff4 = t560;
    *(uint8_t*)0x7fff001feff3 = t561;
    *(uint8_t*)0x7fff001feff2 = t562;
    *(uint8_t*)0x7fff001feff1 = t563;
    *(uint64_t*)0x7fff001feff0 = v7968;

    // 0x14002365f: push rbx
    *(uint8_t*)0x7fff001fefef = t564;
    *(uint8_t*)0x7fff001fefee = t565;
    *(uint8_t*)0x7fff001fefed = t566;
    *(uint8_t*)0x7fff001fefec = t567;
    *(uint8_t*)0x7fff001fefeb = t568;
    *(uint8_t*)0x7fff001fefea = t569;
    *(uint8_t*)0x7fff001fefe9 = t570;
    *(uint64_t*)0x7fff001fefe8 = v7998;

    // 0x1400236d5: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x36;
    *(uint64_t*)0x7fff001fefb8 = 0x1400236d7;

    // 0xf12e26c416e88a38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0xf12e26c416e88a3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xf12e26c416e88a3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xf12e26c416e88a3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xf12e26c416e88a40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xf12e26c416e88a42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xf12e26c416e88a44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xf12e26c416e88a46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xf12e26c416e88a48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xf12e26c416e88a4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xf12e26c416e88a4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xf12e26c416e88a4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xf12e26c416e88a50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xf12e26c416e88a52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xf12e26c416e88a54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xf12e26c416e88a56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0xf12e26c416e88a58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xf12e26c416e88a5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xf12e26c416e88a5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xf12e26c416e88a5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xf12e26c416e88a60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xf12e26c416e88a62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xf12e26c416e88a64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xf12e26c416e88a66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xf12e26c416e88a68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xf12e26c416e88a6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xf12e26c416e88a6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xf12e26c416e88a6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xf12e26c416e88a70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xf12e26c416e88a72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xf12e26c416e88a74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xf12e26c416e88a76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xf12e26c416e88a78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xf12e26c416e88a7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xf12e26c416e88a7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xf12e26c416e88a7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xf12e26c416e88a80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xf12e26c416e88a82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xf12e26c416e88a84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xf12e26c416e88a86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xf12e26c416e88a88: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xf12e26c416e88a8a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0xf12e26c416e88a8c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;
```
