# Devirtualized pseudocode — chain driver_14041b5b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041b5b8` |
| seed | `0x7a1144795985ee83` |
| insns_emulated | `4000` |
| expected_insns | `1380` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1321 |
| raw mem_writes | 6553 |
| stmts after lifting | 2912 |
| constant-only writes before fold | 1725 |
| constant-only writes after fold  | 1725 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 982 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259c6
```

## CSE common sub-expressions

```
    t1 = (v5383 ^ v5379)
    t2 = (v5385 * v5379)
    t3 = (v5396 >> 0x3c)
    t4 = (v5405 >> 0x20)
    t5 = (v5407 >> (zext<64>(extract<7:0>(v5398)) & 0x3f))
    t6 = (v5414 ^ v5392)
    t7 = (v5440 * v5379)
    t8 = (v5453 ^ v5451)
    t9 = (v5455 * v5451)
   t10 = (v5466 >> 0x3c)
   t11 = (v5475 >> 0x20)
   t12 = (v5477 >> (zext<64>(extract<7:0>(v5468)) & 0x3f))
   t13 = (v5484 ^ v5462)
   t14 = (v5491 * v5451)
   t15 = (v5498 ^ v5447)
   t16 = (v5509 ^ v5502)
   t17 = (v5520 ^ v5518)
   t18 = (v5522 * v5518)
   t19 = (v5533 >> 0x3c)
   t20 = (v5542 >> 0x20)
   t21 = (v5544 >> (zext<64>(extract<7:0>(v5535)) & 0x3f))
   t22 = (v5551 ^ v5529)
   t23 = (v5558 * v5518)
   t24 = (v5565 ^ v5447)
   t25 = (v5576 ^ v5569)
   t26 = (v5578 | v5511)
   t27 = concat(0x0, ((v5597 == 1) ? 0x1 : 0x0))
   t28 = (v5603 ^ v5601)
   t29 = (v5605 * v5601)
   t30 = (v5616 >> 0x3c)
   t31 = (v5625 >> 0x20)
   t32 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
   t33 = (v5634 ^ v5612)
   t34 = (v5641 * v5601)
   t35 = (v5648 ^ v5447)
   t36 = concat(0x0, ((v5667 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v5679)
   t38 = (v5689 * v5680)
   t39 = (v5719 * v5691)
   t40 = (v5721 - v5687)
   t41 = (v5765 ^ v5763)
   t42 = (v5767 * v5763)
   t43 = (v5778 >> 0x3c)
   t44 = (v5787 >> 0x20)
   t45 = (v5789 >> (zext<64>(extract<7:0>(v5780)) & 0x3f))
   t46 = (v5796 ^ v5774)
   t47 = (v5810 * v5763)
   t48 = (v5854 ^ v5447)
   t49 = (v6023 + v5858)
   t50 = (v6025 * v5706)
   t51 = (v6059 - v6033)
   t52 = (v6069 + v6033)
   t53 = (v6258 - v6250)
   t54 = (v6268 + v6260)
   t55 = (v6312 - v6291)
   t56 = (v6368 - v6291)
   t57 = (v6764 - v6291)
   t58 = (v6832 + v6782)
   t59 = (v6853 - v6291)
   t60 = (v6916 + v6908)
   t61 = (v6291 + v3072)
   t62 = (v6958 + v6950)
   t63 = (v7011 * v7013)
   t64 = (v7019 * v7015)
   t65 = (v7025 * v7015)
   t66 = (v7021 + v7013)
   t67 = (v7027 - v7013)
   t68 = (v7031 + v7081)
   t69 = (v7115 * v7117)
   t70 = (v7065 + v7117)
   t71 = (v7123 - v7081)
   t72 = (v7119 + v7065)
   t73 = (v7137 - v7081)
   t74 = (v7185 & v7187)
   t75 = (v7189 + v7189)
   t76 = (v7187 + v7183)
   t77 = (v7204 - v7196)
   t78 = (v7216 >> 0x24)
   t79 = zext<?>(v7236)
   t80 = (v7206 & v7256)
   t81 = (v7279 >> 0x25)
   t82 = zext<?>(v7296)
   t83 = (v7208 & v7256)
   t84 = zext<?>(v7320)
   t85 = (v7321 << 0x25)
   t86 = (v7329 + v7305)
   t87 = (v7336 + v7065)
   t88 = (v7344 - v7081)
   t89 = (v7409 * v7411)
   t90 = (v7411 - v7417)
   t91 = (v7413 - v7417)
   t92 = (v7572 * v7574)
   t93 = (v7739 * v7741)
   t94 = (v7747 * v7743)
   t95 = (v7755 * v7743)
   t96 = zext<?>(v7778)
   t97 = zext<?>(v7786)
   t98 = (v7753 + v7741)
   t99 = zext<?>(v7848)
  t100 = (v7865 >> 0x1a)
  t101 = zext<?>(v7892)
  t102 = zext<?>(v7895)
  t103 = concat(0x0, (((~(v7912) & ~(v7916)) == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, (((~(v7929) & ~(v7933)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v7937)
  t106 = zext<?>(v7948)
  t107 = zext<?>(v7957)
  t108 = (v7958 << 0x1a)
  t109 = zext<?>(v7984)
  t110 = zext<?>(v7992)
  t111 = (v7776 >> 0x34)
  t112 = zext<?>(v8016)
  t113 = concat(0x0, (((~(v8033) & ~(v8037)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v8058)
  t115 = concat(0x0, ((v8079 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v8083)
  t117 = zext<?>(v8091)
  t118 = concat(0x0, (((~(v8108) & ~(v8112)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v8116)
  t120 = zext<?>(v8125)
  t121 = concat(0x0, ((v8146 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v8150)
  t123 = zext<?>(v8158)
  t124 = zext<?>(v8166)
  t125 = zext<?>(v8175)
  t126 = zext<?>(v8184)
  t127 = zext<?>(v8193)
  t128 = (v7975 & v8202)
  t129 = (v8213 - v3152)
  t130 = (v8215 + v8204)
  t131 = (v8194 << 0x34)
  t132 = (v8223 + v8231)
  t133 = (v8252 + v8248)
  t134 = (v8262 - v8248)
  t135 = (v8322 * v5680)
  t136 = (v8328 * v8324)
  t137 = (v8334 * v8324)
  t138 = (v8330 + v8320)
  t139 = (v8336 - v8320)
  t140 = (v8340 + v8374)
  t141 = (v8366 - v8374)
  t142 = (v9017 * v9019)
  t143 = (v9019 - v9009)
  t144 = (v9025 + v9033)
  t145 = (v9021 + v8729)
  t146 = (v9057 - v9005)
  t147 = (v9412 * v5691)
  t148 = (v9414 + v9418)
  t149 = (v9428 * v9418)
  t150 = (v9420 + v9440)
  t151 = (v9452 - v9440)
  t152 = (v9430 + v9454)
  t153 = (v9518 - v9510)
  t154 = (v9585 - v9583)
  t155 = (v9595 + v9587)
  t156 = (v9619 - v9611)
  t157 = (v9635 - v9611)
  t158 = (v9661 - v9645)
  t159 = (v9685 + v9683)
  t160 = (v9645 + v3072)
  t161 = (v9715 + v9707)
  t162 = (v9744 * v9746)
  t163 = (v9752 * v9746)
  t164 = (v9758 + v9754)
  t165 = (v9754 - v9768)
  t166 = (v9780 + v9772)
  t167 = (v9794 + v9802)
  t168 = (v9818 + v9810)
  t169 = (v9802 + v9832)
  t170 = (v9860 + v9852)
  t171 = (v9748 + v3150)
  t172 = (v9874 + v9768)
  t173 = (v9922 + v9211)
  t174 = (v9938 + v9930)
  t175 = (v10114 * v10112)
  t176 = (v10120 >> 0x20)
  t177 = (v10129 >> 0x3c)
  t178 = (v10122 >> (zext<64>(extract<7:0>(v10131)) & 0x3f))
  t179 = (v10138 ^ v10116)
  t180 = (v10147 * v10112)
  t181 = (v10154 ^ v10108)
  t182 = (v10110 << 0x30)
  t183 = (v10165 | v10004)
  t184 = (v10179 * v10158)
  t185 = -(v10181)
  t186 = (v10197 * v10158)
  t187 = (v10203 ^ v10108)
  t188 = (v10205 ^ v10199)
  t189 = (v10219 * v10158)
  t190 = (v10225 - v10221)
  t191 = extract<63:56>(v2048)
  t192 = extract<55:48>(v2048)
  t193 = extract<47:40>(v2048)
  t194 = extract<39:32>(v2048)
  t195 = extract<31:24>(v2048)
  t196 = extract<23:16>(v2048)
  t197 = extract<15:8>(v2048)
  t198 = extract<63:56>(v2050)
  t199 = extract<55:48>(v2050)
  t200 = extract<47:40>(v2050)
  t201 = extract<39:32>(v2050)
  t202 = extract<31:24>(v2050)
  t203 = extract<23:16>(v2050)
  t204 = extract<15:8>(v2050)
  t205 = extract<63:56>(v2054)
  t206 = extract<55:48>(v2054)
  t207 = extract<47:40>(v2054)
  t208 = extract<39:32>(v2054)
  t209 = extract<31:24>(v2054)
  t210 = extract<23:16>(v2054)
  t211 = extract<15:8>(v2054)
  t212 = extract<63:56>(v2058)
  t213 = extract<55:48>(v2058)
  t214 = extract<47:40>(v2058)
  t215 = extract<39:32>(v2058)
  t216 = extract<31:24>(v2058)
  t217 = extract<23:16>(v2058)
  t218 = extract<15:8>(v2058)
  t219 = extract<63:56>(v2056)
  t220 = extract<55:48>(v2056)
  t221 = extract<47:40>(v2056)
  t222 = extract<39:32>(v2056)
  t223 = extract<31:24>(v2056)
  t224 = extract<23:16>(v2056)
  t225 = extract<15:8>(v2056)
  t226 = extract<63:56>(v2051)
  t227 = extract<55:48>(v2051)
  t228 = extract<47:40>(v2051)
  t229 = extract<39:32>(v2051)
  t230 = extract<31:24>(v2051)
  t231 = extract<23:16>(v2051)
  t232 = extract<15:8>(v2051)
  t233 = extract<63:56>(v2053)
  t234 = extract<55:48>(v2053)
  t235 = extract<47:40>(v2053)
  t236 = extract<39:32>(v2053)
  t237 = extract<31:24>(v2053)
  t238 = extract<23:16>(v2053)
  t239 = extract<15:8>(v2053)
  t240 = extract<63:56>(v2055)
  t241 = extract<55:48>(v2055)
  t242 = extract<47:40>(v2055)
  t243 = extract<39:32>(v2055)
  t244 = extract<31:24>(v2055)
  t245 = extract<23:16>(v2055)
  t246 = extract<15:8>(v2055)
  t247 = extract<63:56>(v2057)
  t248 = extract<55:48>(v2057)
  t249 = extract<47:40>(v2057)
  t250 = extract<39:32>(v2057)
  t251 = extract<31:24>(v2057)
  t252 = extract<23:16>(v2057)
  t253 = extract<15:8>(v2057)
  t254 = extract<63:56>(v2403)
  t255 = extract<55:48>(v2403)
  t256 = extract<47:40>(v2403)
  t257 = extract<39:32>(v2403)
  t258 = extract<31:24>(v2403)
  t259 = extract<23:16>(v2403)
  t260 = extract<15:8>(v2403)
  t261 = extract<63:56>(v2059)
  t262 = extract<55:48>(v2059)
  t263 = extract<47:40>(v2059)
  t264 = extract<39:32>(v2059)
  t265 = extract<31:24>(v2059)
  t266 = extract<23:16>(v2059)
  t267 = extract<15:8>(v2059)
  t268 = extract<63:56>(v2049)
  t269 = extract<55:48>(v2049)
  t270 = extract<47:40>(v2049)
  t271 = extract<39:32>(v2049)
  t272 = extract<31:24>(v2049)
  t273 = extract<23:16>(v2049)
  t274 = extract<15:8>(v2049)
  t275 = extract<63:56>(v3085)
  t276 = extract<55:48>(v3085)
  t277 = extract<47:40>(v3085)
  t278 = extract<39:32>(v3085)
  t279 = extract<31:24>(v3085)
  t280 = extract<23:16>(v3085)
  t281 = extract<15:8>(v3085)
  t282 = extract<63:56>(v3098)
  t283 = extract<55:48>(v3098)
  t284 = extract<47:40>(v3098)
  t285 = extract<39:32>(v3098)
  t286 = extract<31:24>(v3098)
  t287 = extract<23:16>(v3098)
  t288 = extract<15:8>(v3098)
  t289 = extract<63:56>(v3124)
  t290 = extract<55:48>(v3124)
  t291 = extract<47:40>(v3124)
  t292 = extract<39:32>(v3124)
  t293 = extract<31:24>(v3124)
  t294 = extract<23:16>(v3124)
  t295 = extract<15:8>(v3124)
  t296 = extract<63:56>(v3137)
  t297 = extract<55:48>(v3137)
  t298 = extract<47:40>(v3137)
  t299 = extract<39:32>(v3137)
  t300 = extract<31:24>(v3137)
  t301 = extract<23:16>(v3137)
  t302 = extract<15:8>(v3137)
  t303 = extract<63:56>(v3152)
  t304 = extract<55:48>(v3152)
  t305 = extract<47:40>(v3152)
  t306 = extract<39:32>(v3152)
  t307 = extract<31:24>(v3152)
  t308 = extract<23:16>(v3152)
  t309 = extract<15:8>(v3152)
  t310 = extract<63:56>(v3165)
  t311 = extract<55:48>(v3165)
  t312 = extract<47:40>(v3165)
  t313 = extract<39:32>(v3165)
  t314 = extract<31:24>(v3165)
  t315 = extract<23:16>(v3165)
  t316 = extract<15:8>(v3165)
  t317 = extract<63:56>(v3178)
  t318 = extract<55:48>(v3178)
  t319 = extract<47:40>(v3178)
  t320 = extract<39:32>(v3178)
  t321 = extract<31:24>(v3178)
  t322 = extract<23:16>(v3178)
  t323 = extract<15:8>(v3178)
  t324 = extract<63:56>(v3191)
  t325 = extract<55:48>(v3191)
  t326 = extract<47:40>(v3191)
  t327 = extract<39:32>(v3191)
  t328 = extract<31:24>(v3191)
  t329 = extract<23:16>(v3191)
  t330 = extract<15:8>(v3191)
  t331 = extract<63:56>(v3204)
  t332 = extract<55:48>(v3204)
  t333 = extract<47:40>(v3204)
  t334 = extract<39:32>(v3204)
  t335 = extract<31:24>(v3204)
  t336 = extract<23:16>(v3204)
  t337 = extract<15:8>(v3204)
  t338 = extract<63:56>(v3217)
  t339 = extract<55:48>(v3217)
  t340 = extract<47:40>(v3217)
  t341 = extract<39:32>(v3217)
  t342 = extract<31:24>(v3217)
  t343 = extract<23:16>(v3217)
  t344 = extract<15:8>(v3217)
  t345 = extract<63:56>(v3256)
  t346 = extract<55:48>(v3256)
  t347 = extract<47:40>(v3256)
  t348 = extract<39:32>(v3256)
  t349 = extract<31:24>(v3256)
  t350 = extract<23:16>(v3256)
  t351 = extract<15:8>(v3256)
  t352 = (v5652 - v5659)
  t353 = (extract<31:0>(v5677) & extract<31:0>(v5599))
  t354 = extract<63:56>(v5691)
  t355 = extract<55:48>(v5691)
  t356 = extract<47:40>(v5691)
  t357 = extract<39:32>(v5691)
  t358 = extract<31:24>(v5691)
  t359 = extract<23:16>(v5691)
  t360 = extract<15:8>(v5691)
  t361 = extract<63:56>(v5680)
  t362 = extract<55:48>(v5680)
  t363 = extract<47:40>(v5680)
  t364 = extract<39:32>(v5680)
  t365 = extract<31:24>(v5679)
  t366 = extract<23:16>(v5679)
  t367 = extract<15:8>(v5679)
  t368 = extract<63:56>(v5721)
  t369 = extract<55:48>(v5721)
  t370 = extract<47:40>(v5721)
  t371 = extract<39:32>(v5721)
  t372 = extract<31:24>(v5721)
  t373 = extract<23:16>(v5721)
  t374 = extract<15:8>(v5721)
  t375 = extract<63:56>(v5744)
  t376 = extract<55:48>(v5744)
  t377 = extract<47:40>(v5744)
  t378 = extract<39:32>(v5744)
  t379 = extract<31:24>(v5744)
  t380 = extract<23:16>(v5744)
  t381 = extract<15:8>(v5744)
  t382 = extract<63:56>(v5858)
  t383 = extract<55:48>(v5858)
  t384 = extract<47:40>(v5858)
  t385 = extract<39:32>(v5858)
  t386 = extract<31:24>(v5858)
  t387 = extract<23:16>(v5858)
  t388 = extract<15:8>(v5858)
  t389 = extract<63:56>(v6992)
  t390 = extract<55:48>(v6992)
  t391 = extract<47:40>(v6992)
  t392 = extract<39:32>(v6992)
  t393 = extract<31:24>(v6992)
  t394 = extract<23:16>(v6992)
  t395 = extract<15:8>(v6992)
  t396 = (extract<31:0>(v7218) & 0x600)
  t397 = (v7265 - v7258)
  t398 = ((extract<31:0>(v7281) + 0x300) + zext<?>(v7290))
  t399 = (v7265 - v7305)
  t400 = (v7296 - (v7236 + zext<?>(v7314)))
  t401 = extract<63:56>(v7390)
  t402 = extract<55:48>(v7390)
  t403 = extract<47:40>(v7390)
  t404 = extract<39:32>(v7390)
  t405 = extract<31:24>(v7390)
  t406 = extract<23:16>(v7390)
  t407 = extract<15:8>(v7390)
  t408 = extract<63:56>(v7553)
  t409 = extract<55:48>(v7553)
  t410 = extract<47:40>(v7553)
  t411 = extract<39:32>(v7553)
  t412 = extract<31:24>(v7553)
  t413 = extract<23:16>(v7553)
  t414 = extract<15:8>(v7553)
  t415 = extract<63:56>(v7757)
  t416 = extract<55:48>(v7757)
  t417 = extract<47:40>(v7757)
  t418 = extract<39:32>(v7757)
  t419 = extract<31:24>(v7757)
  t420 = extract<23:16>(v7757)
  t421 = extract<15:8>(v7757)
  t422 = extract<31:0>(v7776)
  t423 = extract<63:56>(v7818)
  t424 = extract<55:48>(v7818)
  t425 = extract<47:40>(v7818)
  t426 = extract<39:32>(v7818)
  t427 = extract<31:24>(v7818)
  t428 = extract<23:16>(v7818)
  t429 = extract<15:8>(v7818)
  t430 = (v7786 & 0x3ffffff)
  t431 = extract<31:0>(v7867)
  t432 = -(v7848)
  t433 = (v7892 + extract<31:0>(v7918))
  t434 = (v7937 - v7895)
  t435 = (v7948 - extract<31:0>(v7935))
  t436 = (v7937 & 0x3ffffff)
  t437 = (v7957 & 0x3ffffff)
  t438 = extract<31:0>(v8007)
  t439 = -(v7984)
  t440 = (extract<31:0>(v7867) + extract<31:0>(v7918))
  t441 = (v8058 & 0x3ffffff)
  t442 = (extract<31:0>(v8081) & extract<31:0>(v7918))
  t443 = (v8083 | extract<31:0>(v8039))
  t444 = (v7992 - v7984)
  t445 = (v7895 + extract<31:0>(v7935))
  t446 = -(v8116)
  t447 = (v8125 & 0x3ffffff)
  t448 = (extract<31:0>(v8148) & extract<31:0>(v7935))
  t449 = (v8150 | extract<31:0>(v8114))
  t450 = (v8158 + v8016)
  t451 = (v8175 + v8091)
  t452 = (v8184 - v8166)
  t453 = extract<63:56>(v8301)
  t454 = extract<55:48>(v8301)
  t455 = extract<47:40>(v8301)
  t456 = extract<39:32>(v8301)
  t457 = extract<31:24>(v8301)
  t458 = extract<23:16>(v8301)
  t459 = extract<15:8>(v8301)
  t460 = extract<63:56>(v9211)
  t461 = extract<55:48>(v9211)
  t462 = extract<47:40>(v9211)
  t463 = extract<39:32>(v9211)
  t464 = extract<31:24>(v9211)
  t465 = extract<23:16>(v9211)
  t466 = extract<15:8>(v9211)
  t467 = extract<63:56>(v9224)
  t468 = extract<55:48>(v9224)
  t469 = extract<47:40>(v9224)
  t470 = extract<39:32>(v9224)
  t471 = extract<31:24>(v9224)
  t472 = extract<23:16>(v9224)
  t473 = extract<15:8>(v9224)
  t474 = extract<63:56>(v9237)
  t475 = extract<55:48>(v9237)
  t476 = extract<47:40>(v9237)
  t477 = extract<39:32>(v9237)
  t478 = extract<31:24>(v9237)
  t479 = extract<23:16>(v9237)
  t480 = extract<15:8>(v9237)
  t481 = extract<63:56>(v9276)
  t482 = extract<55:48>(v9276)
  t483 = extract<47:40>(v9276)
  t484 = extract<39:32>(v9276)
  t485 = extract<31:24>(v9276)
  t486 = extract<23:16>(v9276)
  t487 = extract<15:8>(v9276)
  t488 = extract<63:56>(v8398)
  t489 = extract<55:48>(v8398)
  t490 = extract<47:40>(v8398)
  t491 = extract<39:32>(v8398)
  t492 = extract<31:24>(v8398)
  t493 = extract<23:16>(v8398)
  t494 = extract<15:8>(v8398)
  t495 = extract<63:56>(v8431)
  t496 = extract<55:48>(v8431)
  t497 = extract<47:40>(v8431)
  t498 = extract<39:32>(v8431)
  t499 = extract<31:24>(v8431)
  t500 = extract<23:16>(v8431)
  t501 = extract<15:8>(v8431)
  t502 = extract<63:56>(v8451)
  t503 = extract<55:48>(v8451)
  t504 = extract<47:40>(v8451)
  t505 = extract<39:32>(v8451)
  t506 = extract<31:24>(v8451)
  t507 = extract<23:16>(v8451)
  t508 = extract<15:8>(v8451)
  t509 = extract<63:56>(v9564)
  t510 = extract<55:48>(v9564)
  t511 = extract<47:40>(v9564)
  t512 = extract<39:32>(v9564)
  t513 = extract<31:24>(v9564)
  t514 = extract<23:16>(v9564)
  t515 = extract<15:8>(v9564)
  t516 = extract<63:56>(v9725)
  t517 = extract<55:48>(v9725)
  t518 = extract<47:40>(v9725)
  t519 = extract<39:32>(v9725)
  t520 = extract<31:24>(v9725)
  t521 = extract<23:16>(v9725)
  t522 = extract<15:8>(v9725)
  t523 = extract<63:56>(v10026)
  t524 = extract<55:48>(v10026)
  t525 = extract<47:40>(v10026)
  t526 = extract<39:32>(v10026)
  t527 = extract<31:24>(v10026)
  t528 = extract<23:16>(v10026)
  t529 = extract<15:8>(v10026)
  t530 = extract<7:0>(v10172)
  t531 = (0x2 * extract<7:0>(v10172))
  t532 = (0x3 * extract<7:0>(v10172))
  t533 = (0x4 * extract<7:0>(v10172))
  t534 = (0x5 * extract<7:0>(v10172))
  t535 = (0x6 * extract<7:0>(v10172))
  t536 = (0x7 * extract<7:0>(v10172))
  t537 = (0x8 * extract<7:0>(v10172))
  t538 = (0x9 * extract<7:0>(v10172))
  t539 = (0xa * extract<7:0>(v10172))
  t540 = (0xb * extract<7:0>(v10172))
  t541 = (0xc * extract<7:0>(v10172))
  t542 = (0xd * extract<7:0>(v10172))
  t543 = (0xe * extract<7:0>(v10172))
  t544 = (0xf * extract<7:0>(v10172))
  t545 = (0x10 * extract<7:0>(v10172))
  t546 = (0x11 * extract<7:0>(v10172))
  t547 = (0x12 * extract<7:0>(v10172))
  t548 = (0x13 * extract<7:0>(v10172))
  t549 = (0x14 * extract<7:0>(v10172))
  t550 = (0x15 * extract<7:0>(v10172))
  t551 = (0x16 * extract<7:0>(v10172))
  t552 = (0x17 * extract<7:0>(v10172))
  t553 = (0x18 * extract<7:0>(v10172))
  t554 = (0x19 * extract<7:0>(v10172))
  t555 = (0x1a * extract<7:0>(v10172))
  t556 = (0x1b * extract<7:0>(v10172))
  t557 = (0x1c * extract<7:0>(v10172))
  t558 = (0x1d * extract<7:0>(v10172))
  t559 = (0x1e * extract<7:0>(v10172))
  t560 = (0x1f * extract<7:0>(v10172))
  t561 = (0x20 * extract<7:0>(v10172))
  t562 = (0x21 * extract<7:0>(v10172))
  t563 = (0x22 * extract<7:0>(v10172))
  t564 = (0x23 * extract<7:0>(v10172))
  t565 = (0x24 * extract<7:0>(v10172))
  t566 = (0x25 * extract<7:0>(v10172))
  t567 = (0x26 * extract<7:0>(v10172))
  t568 = (0x27 * extract<7:0>(v10172))
  t569 = (0x28 * extract<7:0>(v10172))
  t570 = (0x29 * extract<7:0>(v10172))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14152276b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14159b865: mov rbp, rsp
    rbp = v2770;

    // 0x14159b86f: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14159b877: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14159b883: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14159b89b: mov rdx, rax
    rdx = v2818;

    // 0x14159b8a5: mov rax, rsi
    rax = v2827;

    // 0x14159b8a8: mov r10, rsi
    r10 = v2827;

    // 0x14159b8c6: mov r13, rdx
    r13 = v2825;

    // 0x14159b8f8: mov rbx, r11
    rbx = v2923;

    // 0x14159b945: sub rdi, rax
    rdi = v3019;

    // 0x14159b94b: add rcx, rax
    rcx = v3035;

    // 0x14159b94e: mov rax, r11
    rax = v2985;

    // 0x14159b951: or rax, rbx
    rax = v2925;

    // 0x14159b958: add rcx, rdi
    rcx = v3043;

    // 0x14159b95b: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14159b966: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14159b96f: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14159b981: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14159b98a: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14159b996: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14159b99e: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14159b9ad: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x14159b9bc: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14159b9cb: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x14159b9da: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x14159b9e9: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14159ba13: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14159ba41: mov r11, rbx
    r11 = v3271;

    // 0x14159ba44: mov r15, rbx
    r15 = v3271;

    // 0x14159ba62: or rcx, r11
    rcx = v3286;

    // 0x14159ba68: mov r11, r15
    r11 = v3295;

    // 0x14159ba8b: or rcx, rdi
    rcx = v3399;

    // 0x14159ba8e: mov rdi, r10
    rdi = v2831;

    // 0x14159ba98: mov r11, rsi
    r11 = v2998;

    // 0x14159ba9e: add rcx, rdi
    rcx = v3406;

    // 0x14159baa1: sub r11, rdi
    r11 = v3429;

    // 0x14159bab7: mov r11, rbx
    r11 = v3457;

    // 0x14159baba: mov r8, rbx
    r8 = v3457;

    // 0x14159badb: or rcx, r11
    rcx = v3470;

    // 0x14159bae1: mov r11, r8
    r11 = v3479;

    // 0x14159bafa: or rcx, rdi
    rcx = v3581;

    // 0x14159bafd: mov rdi, r10
    rdi = v2831;

    // 0x14159bb07: mov r11, rsi
    r11 = v2998;

    // 0x14159bb0d: add rcx, rdi
    rcx = v3588;

    // 0x14159bb10: sub r11, rdi
    r11 = v3611;

    // 0x14159bb2f: mov rcx, r10
    rcx = v2831;

    // 0x14159bb54: sub r11, rbx
    r11 = v3706;

    // 0x14159bb65: add rdi, rbx
    rdi = v3726;

    // 0x14159bb68: add rdi, r11
    rdi = v3745;

    // 0x14159bb8d: mov r14, qword ptr [rbp - 0x10]
    r14 = v2792;

    // 0x14159bb91: mov rax, r14
    rax = v3785;

    // 0x14159bba7: mov r8, qword ptr [rbp - 0x88]
    r8 = v2923;

    // 0x14159bc14: mov rbx, r8
    rbx = v3815;

    // 0x14159bcf7: mov rcx, rdx
    rcx = v3150;

    // 0x14159bd11: add r8, r11
    r8 = v4223;

    // 0x14159bd14: mov r11, r14
    r11 = v3785;

    // 0x14159bd3f: mov r10, rsi
    r10 = v2998;

    // 0x14159bd4c: mov r15, rdx
    r15 = v4284;

    // 0x14159bd56: mov rcx, r15
    rcx = v4299;

    // 0x14159bd5d: mov rdi, r15
    rdi = v4299;

    // 0x14159bd78: mov rax, rdx
    rax = v4284;

    // 0x14159bd82: mov rcx, rax
    rcx = v4350;

    // 0x14159bd89: mov r13, rax
    r13 = v4350;

    // 0x14159bd9a: mov rcx, rdi
    rcx = v4386;

    // 0x14159bda4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2955;

    // 0x14159bda8: imul r8, rdi
    r8 = v4235;

    // 0x14159bdbd: mov r10, rax
    r10 = v4430;

    // 0x14159bdc3: mov r8, rcx
    r8 = v4390;

    // 0x14159bdeb: mov rax, rdx
    rax = v4284;

    // 0x14159bdf9: mov rcx, rdx
    rcx = v4499;

    // 0x14159be00: mov r15, rdx
    r15 = v4499;

    // 0x14159be44: mov rcx, rax
    rcx = v4594;

    // 0x14159be4b: mov r15, rax
    r15 = v4594;

    // 0x14159be86: mov r8, rcx
    r8 = v4671;

    // 0x14159be8d: add r14, r10
    r14 = v4438;

    // 0x14159be9a: mov rsi, r9
    rsi = v2807;

    // 0x14159bea0: mov r10, qword ptr [rbp - 0x28]
    r10 = v2833;

    // 0x14159bea4: mov rax, r10
    rax = v4714;

    // 0x14159bed9: add rax, rdx
    rax = v4755;

    // 0x14159bef9: imul rax, rdi
    rax = v4767;

    // 0x14159befd: mov rcx, r10
    rcx = v4714;

    // 0x14159bf06: mov rdi, rcx
    rdi = v4816;

    // 0x14159bf1a: add rcx, rdx
    rcx = v4828;

    // 0x14159bf28: add r9, rcx
    r9 = v4856;

    // 0x14159bf32: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2794;

    // 0x14159bf36: mov rax, rcx
    rax = v4887;

    // 0x14159bf66: add rcx, rdx
    rcx = v4900;

    // 0x14159bf9b: mov r9, rcx
    r9 = v4919;

    // 0x14159bfa8: mov r15, rcx
    r15 = v4919;

    // 0x14159bfe0: mov r11, rcx
    r11 = v4919;

    // 0x14159c04a: mov rdx, rcx
    rdx = v5271;

    // 0x14159c067: mov rax, qword ptr [rbp - 0xe0]
    rax = v3150;

    // 0x14159c071: mov r8, rdx
    r8 = v5278;

    // 0x14159c08b: mov r12, rsi
    r12 = v4705;

    // 0x14159c091: mov r13, qword ptr [rbp - 0x18]
    r13 = v2955;

    // 0x14159c095: imul rcx, r13
    rcx = v5322;

    // 0x14159c0bb: mov r15, qword ptr [rbp - 0x20]
    r15 = v3124;

    // 0x14159c0bf: mov r9, r15
    r9 = v5381;

    // 0x14159c0c2: xor r9, rdx
    r9 = t1;

    // 0x14159c0c5: imul r9, rdx
    r9 = t2;

    // 0x14159c0c9: mov rcx, r9
    rcx = v5392;

    // 0x14159c0cc: shr rcx, 0x3c
    rcx = t3;

    // 0x14159c0d0: mov r8, r9
    r8 = v5392;

    // 0x14159c0d3: shr r8, 0x20
    r8 = t4;

    // 0x14159c0d7: shr r8, cl
    r8 = t5;

    // 0x14159c0da: add rsi, rax
    rsi = v5373;

    // 0x14159c0e4: xor r8, r9
    r8 = t6;

    // 0x14159c0e7: imul r8, rdx
    r8 = t7;

    // 0x14159c0f5: mov rdx, r15
    rdx = v5381;

    // 0x14159c0f8: xor rdx, rax
    rdx = t8;

    // 0x14159c0fb: imul rdx, rax
    rdx = t9;

    // 0x14159c0ff: mov rcx, rdx
    rcx = v5462;

    // 0x14159c102: shr rcx, 0x3c
    rcx = t10;

    // 0x14159c106: mov r9, rdx
    r9 = v5462;

    // 0x14159c109: shr r9, 0x20
    r9 = t11;

    // 0x14159c10d: shr r9, cl
    r9 = t12;

    // 0x14159c110: xor r9, rdx
    r9 = t13;

    // 0x14159c113: imul r9, rax
    r9 = t14;

    // 0x14159c117: xor r9, r8
    r9 = t15;

    // 0x14159c124: xor rdx, r9
    rdx = t16;

    // 0x14159c131: mov r9, r15
    r9 = v5381;

    // 0x14159c134: xor r9, rax
    r9 = t17;

    // 0x14159c137: imul r9, rax
    r9 = t18;

    // 0x14159c13b: mov rcx, r9
    rcx = v5529;

    // 0x14159c13e: shr rcx, 0x3c
    rcx = t19;

    // 0x14159c142: mov r10, r9
    r10 = v5529;

    // 0x14159c145: shr r10, 0x20
    r10 = t20;

    // 0x14159c149: shr r10, cl
    r10 = t21;

    // 0x14159c14c: xor r10, r9
    r10 = t22;

    // 0x14159c14f: imul r10, rax
    r10 = t23;

    // 0x14159c153: xor r10, r8
    r10 = t24;

    // 0x14159c160: xor rcx, r10
    rcx = t25;

    // 0x14159c165: or rcx, rdx
    rcx = t26;

    // 0x14159c168: sete al
    rax = t27;

    // 0x14159c175: mov r9, r15
    r9 = v5381;

    // 0x14159c178: xor r9, rdx
    r9 = t28;

    // 0x14159c17b: imul r9, rdx
    r9 = t29;

    // 0x14159c17f: mov rcx, r9
    rcx = v5612;

    // 0x14159c182: shr rcx, 0x3c
    rcx = t30;

    // 0x14159c186: mov r10, r9
    r10 = v5612;

    // 0x14159c189: shr r10, 0x20
    r10 = t31;

    // 0x14159c18d: shr r10, cl
    r10 = t32;

    // 0x14159c190: xor r10, r9
    r10 = t33;

    // 0x14159c193: imul r10, rdx
    r10 = t34;

    // 0x14159c197: xor r10, r8
    r10 = t35;

    // 0x14159c1ae: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4405;

    // 0x14159c1bb: sete dl
    rdx = t36;

    // 0x14159c1be: and edx, eax
    rdx = t37;

    // 0x14159c1c0: mov rax, qword ptr [rbp - 0xb8]
    rax = v3256;

    // 0x14159c1c7: mov rsi, rax
    rsi = v5687;

    // 0x14159c1ca: imul rsi, rdx
    rsi = t38;

    // 0x14159c1d5: mov r11, rdx
    r11 = v5680;

    // 0x14159c1e6: imul rdx, rsi
    rdx = t39;

    // 0x14159c1f1: sub rdx, rax
    rdx = t40;

    // 0x14159c1f4: add rdx, qword ptr [r14 + rcx]
    rdx = v5736;

    // 0x14159c209: mov rax, r15
    rax = v5381;

    // 0x14159c20c: xor rax, rsi
    rax = t41;

    // 0x14159c20f: imul rax, rsi
    rax = t42;

    // 0x14159c213: mov rcx, rax
    rcx = v5774;

    // 0x14159c216: shr rcx, 0x3c
    rcx = t43;

    // 0x14159c21a: mov rdx, rax
    rdx = v5774;

    // 0x14159c21d: shr rdx, 0x20
    rdx = t44;

    // 0x14159c221: shr rdx, cl
    rdx = t45;

    // 0x14159c224: xor rdx, rax
    rdx = t46;

    // 0x14159c227: mov rbx, rdx
    rbx = v5803;

    // 0x14159c234: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3457;

    // 0x14159c23b: mov r9, r10
    r9 = v5814;

    // 0x14159c23e: xor r9, rdx
    r9 = v5812;

    // 0x14159c245: mov rcx, r9
    rcx = v5825;

    // 0x14159c24c: mov rax, r9
    rax = v5825;

    // 0x14159c256: imul rbx, rsi
    rbx = t47;

    // 0x14159c25a: xor rbx, r8
    rbx = t48;

    // 0x14159c275: mov r8, r10
    r8 = v5814;

    // 0x14159c278: xor r8, rdx
    r8 = v5887;

    // 0x14159c27f: mov rcx, r8
    rcx = v5898;

    // 0x14159c286: mov rsi, r8
    rsi = v5898;

    // 0x14159c2a4: mov r8, r10
    r8 = v5814;

    // 0x14159c2a7: mov rdi, r10
    rdi = v5814;

    // 0x14159c2aa: xor r8, rdx
    r8 = v5945;

    // 0x14159c2b1: mov rcx, r8
    rcx = v5958;

    // 0x14159c2b8: mov r9, r8
    r9 = v5958;

    // 0x14159c2bf: shr r9, cl
    r9 = v5973;

    // 0x14159c2f0: add r9, rbx
    r9 = t49;

    // 0x14159c2f3: imul r9, r11
    r9 = t50;

    // 0x14159c2fa: mov rbx, r13
    rbx = v5349;

    // 0x14159c30d: sub r8, r9
    r8 = t51;

    // 0x14159c310: imul r8, rdx
    r8 = v6061;

    // 0x14159c324: xor r10, rdx
    r10 = v6082;

    // 0x14159c32b: mov rcx, r10
    rcx = v6091;

    // 0x14159c332: mov r11, r10
    r11 = v6091;

    // 0x14159c339: shr r11, cl
    r11 = v6106;

    // 0x14159c362: mov r10, rcx
    r10 = v6161;

    // 0x14159c373: mov rdx, rdi
    rdx = v5949;

    // 0x14159c376: xor rdx, rax
    rdx = v6181;

    // 0x14159c37d: mov rcx, rdx
    rcx = v6192;

    // 0x14159c384: mov r11, rdx
    r11 = v6192;

    // 0x14159c39f: add r8, r9
    r8 = t52;

    // 0x14159c3a2: mov rax, r11
    rax = v6232;

    // 0x14159c3a5: sub rax, r8
    rax = t53;

    // 0x14159c3b2: add rsi, rax
    rsi = t54;

    // 0x14159c3b5: mov rax, qword ptr [rbp - 8]
    rax = v2874;

    // 0x14159c3bf: add rsi, r8
    rsi = v6250;

    // 0x14159c3d3: sub rdx, rsi
    rdx = t55;

    // 0x14159c3e4: mov r15, qword ptr [rbp - 0x30]
    r15 = v2794;

    // 0x14159c3e8: mov r10, r15
    r10 = v6328;

    // 0x14159c3eb: xor r10, rax
    r10 = v6326;

    // 0x14159c3f2: mov rcx, r10
    rcx = v6339;

    // 0x14159c3f9: mov r9, r10
    r9 = v6339;

    // 0x14159c40d: sub r8, rsi
    r8 = t56;

    // 0x14159c410: sub r8, rdx
    r8 = v6370;

    // 0x14159c424: mov r11, r15
    r11 = v6328;

    // 0x14159c427: xor r11, rax
    r11 = v6397;

    // 0x14159c42e: mov rcx, r11
    rcx = v6408;

    // 0x14159c435: mov r10, r11
    r10 = v6408;

    // 0x14159c453: mov rbx, r15
    rbx = v6328;

    // 0x14159c456: xor rbx, r11
    rbx = v6455;

    // 0x14159c45d: mov rcx, rbx
    rcx = v6466;

    // 0x14159c464: mov rax, rbx
    rax = v6466;

    // 0x14159c47b: mov rdi, rcx
    rdi = v6497;

    // 0x14159c499: mov r11, r15
    r11 = v6328;

    // 0x14159c49c: xor r11, r10
    r11 = v6535;

    // 0x14159c4a3: mov rcx, r11
    rcx = v6546;

    // 0x14159c4aa: mov rbx, r11
    rbx = v6546;

    // 0x14159c4e6: mov r14, qword ptr [rbp - 0x88]
    r14 = v2923;

    // 0x14159c506: mov rax, rcx
    rax = v6577;

    // 0x14159c51e: xor r15, rax
    r15 = v6697;

    // 0x14159c525: mov rcx, r15
    rcx = v6706;

    // 0x14159c52c: mov r11, r15
    r11 = v6706;

    // 0x14159c547: mov r9, r11
    r9 = v6746;

    // 0x14159c54a: sub r9, rsi
    r9 = t57;

    // 0x14159c54d: sub r9, rdx
    r9 = v6766;

    // 0x14159c550: sub r9, r8
    r9 = v6774;

    // 0x14159c55d: mov rax, qword ptr [rbp - 0x48]
    rax = v4284;

    // 0x14159c568: mov rcx, rax
    rcx = v6801;

    // 0x14159c56f: mov r11, rax
    r11 = v6801;

    // 0x14159c572: mov rdi, rax
    rdi = v6801;

    // 0x14159c586: add rax, r9
    rax = t58;

    // 0x14159c594: mov r15, rbx
    r15 = v6695;

    // 0x14159c5a2: sub r11, rsi
    r11 = t59;

    // 0x14159c5a5: sub r11, rdx
    r11 = v6884;

    // 0x14159c5a8: sub r11, r8
    r11 = v6892;

    // 0x14159c5ab: sub r11, rax
    r11 = v6900;

    // 0x14159c5b8: add rcx, r11
    rcx = t60;

    // 0x14159c5bb: add rsi, qword ptr [rbp - 0xf0]
    rsi = t61;

    // 0x14159c5c2: add rsi, rdx
    rsi = v6926;

    // 0x14159c5c5: add rsi, r8
    rsi = v6934;

    // 0x14159c5c8: add rsi, rax
    rsi = v6942;

    // 0x14159c5d5: add rdx, rsi
    rdx = t62;

    // 0x14159c5d8: mov rax, qword ptr [rbp - 0x50]
    rax = v4671;

    // 0x14159c5e7: add rdx, rcx
    rdx = v6960;

    // 0x14159c5ee: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5680;

    // 0x14159c5f2: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3217;

    // 0x14159c5f6: imul rcx, rdi
    rcx = t63;

    // 0x14159c604: imul rax, rcx
    rax = t64;

    // 0x14159c612: imul rdx, rcx
    rdx = t65;

    // 0x14159c616: add rax, rdi
    rax = t66;

    // 0x14159c622: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3763;

    // 0x14159c62c: sub rdx, rdi
    rdx = t67;

    // 0x14159c62f: add rsi, rdx
    rsi = v7065;

    // 0x14159c632: imul rsi, qword ptr [rbp - 0x38]
    rsi = v7073;

    // 0x14159c637: add rax, rsi
    rax = t68;

    // 0x14159c63a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6161;

    // 0x14159c63e: or rcx, qword ptr [rbp - 8]
    rcx = v6299;

    // 0x14159c642: mov r9, rcx
    r9 = v7095;

    // 0x14159c653: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3085;

    // 0x14159c657: imul rcx, rdi
    rcx = t69;

    // 0x14159c65b: lea r8, [rdx + rdi]
    r8 = t70;

    // 0x14159c65f: sub r8, rsi
    r8 = t71;

    // 0x14159c666: add rcx, rdx
    rcx = t72;

    // 0x14159c669: sub rcx, rsi
    rcx = t73;

    // 0x14159c66c: sub rcx, r9
    rcx = v7145;

    // 0x14159c677: add rax, rdi
    rax = v7085;

    // 0x14159c67a: sub r8, rdi
    r8 = v7125;

    // 0x14159c67d: mov r13, qword ptr [rbp - 0x70]
    r13 = v3137;

    // 0x14159c681: mov r11, r13
    r11 = v7183;

    // 0x14159c684: mov r12, qword ptr [rbp - 0x78]
    r12 = v3111;

    // 0x14159c688: and r11, r12
    r11 = t74;

    // 0x14159c68b: add r11, r11
    r11 = t75;

    // 0x14159c68e: lea r10, [r12 + r13]
    r10 = t76;

    // 0x14159c692: mov rdi, r10
    rdi = v7204;

    // 0x14159c695: sub r10, r11
    r10 = t77;

    // 0x14159c698: mov r11, r13
    r11 = v7183;

    // 0x14159c69b: shr r11, 0x24
    r11 = t78;

    // 0x14159c69f: mov rbx, r12
    rbx = v7187;

    // 0x14159c6a2: mov r14, r12
    r14 = v7187;

    // 0x14159c6a9: and r11d, r12d
    r11 = t79;

    // 0x14159c6b0: add rax, r8
    rax = v7167;

    // 0x14159c6c0: and rdi, r12
    rdi = t80;

    // 0x14159c6c7: mov r15, r13
    r15 = v7183;

    // 0x14159c6ca: shr r15, 0x25
    r15 = t81;

    // 0x14159c6d1: adc r15d, r14d
    r15 = t82;

    // 0x14159c6d4: and r10, r12
    r10 = t83;

    // 0x14159c6da: sbb r15d, r11d
    r15 = t84;

    // 0x14159c6dd: shl r15, 0x25
    r15 = t85;

    // 0x14159c6e1: add r15, r10
    r15 = t86;

    // 0x14159c6e4: add r15, rdx
    r15 = t87;

    // 0x14159c6e7: sub r15, rsi
    r15 = t88;

    // 0x14159c6ea: sub r15, r9
    r15 = v7352;

    // 0x14159c6ed: sub r15, rcx
    r15 = v7360;

    // 0x14159c6f0: sub r15, r8
    r15 = v7368;

    // 0x14159c6f3: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6970;

    // 0x14159c6fb: add r15, rax
    r15 = v7248;

    // 0x14159c70c: mov r9, qword ptr [rbp - 0x40]
    r9 = v3098;

    // 0x14159c710: imul rax, r9
    rax = t89;

    // 0x14159c714: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3165;

    // 0x14159c71b: sub r9, rdx
    r9 = t90;

    // 0x14159c71e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2985;

    // 0x14159c725: or rdi, qword ptr [rbp - 8]
    rdi = v6299;

    // 0x14159c729: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5339;

    // 0x14159c738: mov r10, rdi
    r10 = v7429;

    // 0x14159c73b: or r10, rcx
    r10 = v7442;

    // 0x14159c73e: mov r14, rcx
    r14 = v7442;

    // 0x14159c741: mov r8, qword ptr [rbp - 0x28]
    r8 = v6161;

    // 0x14159c745: or r10, r8
    r10 = v7460;

    // 0x14159c748: mov rcx, r10
    rcx = v7462;

    // 0x14159c756: sub rax, rdx
    rax = t91;

    // 0x14159c759: sub rax, rcx
    rax = v7486;

    // 0x14159c75c: sub r9, rcx
    r9 = v7419;

    // 0x14159c75f: add rcx, rdx
    rcx = v7417;

    // 0x14159c762: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6655;

    // 0x14159c76a: add rcx, rax
    rcx = v7510;

    // 0x14159c76d: sub r9, rax
    r9 = v7502;

    // 0x14159c770: or rsi, qword ptr [rbp - 0x48]
    rsi = v6862;

    // 0x14159c778: mov r11, rsi
    r11 = v7540;

    // 0x14159c77b: add r9, rcx
    r9 = v7524;

    // 0x14159c78c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3124;

    // 0x14159c790: imul rax, rsi
    rax = t92;

    // 0x14159c794: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3271;

    // 0x14159c798: sub rsi, rdx
    rsi = v7574;

    // 0x14159c79b: mov rcx, r10
    rcx = v7462;

    // 0x14159c7a2: sub rax, rdx
    rax = v7576;

    // 0x14159c7a5: add rdx, rcx
    rdx = v7592;

    // 0x14159c7a8: sub rax, rcx
    rax = v7596;

    // 0x14159c7ab: sub rsi, rcx
    rsi = v7582;

    // 0x14159c7b2: add rdx, rax
    rdx = v7628;

    // 0x14159c7b5: sub rsi, rax
    rsi = v7620;

    // 0x14159c7c0: add rsi, rdx
    rsi = v7632;

    // 0x14159c7c7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3639;

    // 0x14159c7ce: sub r13, rsi
    r13 = v7183;

    // 0x14159c7d1: or r14, r11
    r14 = v7551;

    // 0x14159c7d8: mov rax, rdi
    rax = v7429;

    // 0x14159c7db: or rax, rbx
    rax = v7518;

    // 0x14159c7de: or rax, r14
    rax = v7692;

    // 0x14159c7e1: or rax, r8
    rax = v7460;

    // 0x14159c7e8: mov r8, rax
    r8 = v7733;

    // 0x14159c7eb: mov rax, qword ptr [rbp - 0x10]
    rax = v5680;

    // 0x14159c7ef: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3152;

    // 0x14159c7f6: imul rax, rcx
    rax = t93;

    // 0x14159c804: imul rdx, rax
    rdx = t94;

    // 0x14159c808: mov rbx, rdx
    rbx = v7749;

    // 0x14159c815: imul rdx, rax
    rdx = t95;

    // 0x14159c81d: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3763;

    // 0x14159c827: mov r10, qword ptr [rbp - 0x168]
    r10 = v3191;

    // 0x14159c82e: or eax, r10d
    rax = t96;

    // 0x14159c831: lea r11d, [r9 + r10]
    r11 = t97;

    // 0x14159c835: mov edx, r11d
    rdx = t97;

    // 0x14159c83b: add r8, rsi
    r8 = v7682;

    // 0x14159c845: add rbx, rcx
    rbx = t98;

    // 0x14159c859: and edx, eax
    rdx = t99;

    // 0x14159c863: mov rcx, r10
    rcx = v7776;

    // 0x14159c866: shr rcx, 0x1a
    rcx = t100;

    // 0x14159c86a: mov rax, r9
    rax = v7772;

    // 0x14159c875: lea edi, [rax + rcx]
    rdi = t101;

    // 0x14159c878: or eax, ecx
    rax = t102;

    // 0x14159c87f: seta r13b
    r13 = t103;

    // 0x14159c889: seta r14b
    r14 = t104;

    // 0x14159c88d: add edi, r13d
    rdi = t105;

    // 0x14159c890: mov esi, edi
    rsi = t105;

    // 0x14159c892: sub edi, eax
    rdi = t106;

    // 0x14159c894: sub edi, r14d
    rdi = t107;

    // 0x14159c897: mov r8d, edi
    r8 = t107;

    // 0x14159c89a: shl rdi, 0x1a
    rdi = t108;

    // 0x14159c89e: or r11, rdi
    r11 = v7968;

    // 0x14159c8a6: and esi, edx
    rsi = t109;

    // 0x14159c8a8: and r8d, edx
    r8 = t110;

    // 0x14159c8af: shr r10, 0x34
    r10 = t111;

    // 0x14159c8b6: or edi, r10d
    rdi = t112;

    // 0x14159c8bd: seta dl
    rdx = t113;

    // 0x14159c8ca: mov r12, qword ptr [rbp - 0x138]
    r12 = v4868;

    // 0x14159c8d1: mov r15, qword ptr [rbp - 0x120]
    r15 = v5421;

    // 0x14159c8dc: add ecx, r13d
    rcx = t114;

    // 0x14159c8e7: sete bl
    rbx = t115;

    // 0x14159c8ea: and ebx, r13d
    rbx = t116;

    // 0x14159c8ed: or ebx, edx
    rbx = t117;

    // 0x14159c8f4: seta cl
    rcx = t118;

    // 0x14159c8f7: add eax, r14d
    rax = t119;

    // 0x14159c8fa: neg eax
    rax = t120;

    // 0x14159c903: sete dl
    rdx = t121;

    // 0x14159c906: and edx, r14d
    rdx = t122;

    // 0x14159c909: or edx, ecx
    rdx = t123;

    // 0x14159c90b: add edx, edi
    rdx = t124;

    // 0x14159c90d: add r9d, r10d
    r9 = t125;

    // 0x14159c910: add r9d, ebx
    r9 = t126;

    // 0x14159c913: sub r9d, edx
    r9 = t127;

    // 0x14159c920: and r11, rax
    r11 = t128;

    // 0x14159c923: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7757;

    // 0x14159c927: mov rax, rdi
    rax = v8211;

    // 0x14159c92a: sub rax, qword ptr [rbp - 0xd8]
    rax = t129;

    // 0x14159c931: add rax, r11
    rax = t130;

    // 0x14159c934: shl r9, 0x34
    r9 = t131;

    // 0x14159c938: add rax, r9
    rax = t132;

    // 0x14159c93b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6041;

    // 0x14159c93f: imul rax, rsi
    rax = v8238;

    // 0x14159c943: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7818;

    // 0x14159c94a: add rdx, rax
    rdx = t133;

    // 0x14159c94d: mov rcx, rdi
    rcx = v8211;

    // 0x14159c950: sub rcx, rax
    rcx = t134;

    // 0x14159c953: mov rax, qword ptr [rbp - 8]
    rax = v6299;

    // 0x14159c957: mov r10, qword ptr [rbp - 0x18]
    r10 = v6655;

    // 0x14159c95b: or rax, r10
    rax = v8274;

    // 0x14159c95e: or rax, qword ptr [rbp - 0x40]
    rax = v7551;

    // 0x14159c962: or rax, qword ptr [rbp - 0x28]
    rax = v6161;

    // 0x14159c96a: add rcx, rdx
    rcx = v8254;

    // 0x14159c971: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5278;

    // 0x14159c978: mov rcx, rdi
    rcx = v8320;

    // 0x14159c97b: imul rcx, qword ptr [rbp - 0x10]
    rcx = t135;

    // 0x14159c98a: imul rdx, rcx
    rdx = t136;

    // 0x14159c998: imul r13, rcx
    r13 = t137;

    // 0x14159c99c: add rdx, rdi
    rdx = t138;

    // 0x14159c99f: sub r13, rdi
    r13 = t139;

    // 0x14159c9a2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3457;

    // 0x14159c9a9: add rcx, r13
    rcx = v8348;

    // 0x14159c9ac: add r13, qword ptr [rbp - 0x30]
    r13 = v8348;

    // 0x14159c9b0: imul rcx, rsi
    rcx = v8358;

    // 0x14159c9b4: add rdx, rcx
    rdx = t140;

    // 0x14159c9b7: sub r13, rcx
    r13 = t141;

    // 0x14159c9be: add r13, rdx
    r13 = v8378;

    // 0x14159c9c1: mov rax, qword ptr [rbp - 0xe8]
    rax = v2893;

    // 0x14159c9c8: or rax, qword ptr [rbp - 0x70]
    rax = v8406;

    // 0x14159c9d6: imul rcx, rax
    rcx = v8415;

    // 0x14159c9e7: imul r14, qword ptr [rbp - 0xd0]
    r14 = v3165;

    // 0x14159c9f9: imul rcx, rax
    rcx = v8435;

    // 0x14159ca0a: imul r11, qword ptr [rbp - 0x178]
    r11 = v3178;

    // 0x14159ca1c: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3639;

    // 0x14159ca23: mov rdi, r9
    rdi = v8457;

    // 0x14159ca26: xor rdi, rdx
    rdi = v8455;

    // 0x14159ca2d: mov rcx, rdi
    rcx = v8468;

    // 0x14159ca34: mov rsi, rdi
    rsi = v8468;

    // 0x14159ca48: mov rbx, r9
    rbx = v8457;

    // 0x14159ca4b: xor rbx, r8
    rbx = v8497;

    // 0x14159ca52: mov rcx, rbx
    rcx = v8508;

    // 0x14159ca59: mov rax, rbx
    rax = v8508;

    // 0x14159ca8b: mov rdi, r9
    rdi = v8457;

    // 0x14159ca8e: xor rdi, rsi
    rdi = v8575;

    // 0x14159ca95: mov rcx, rdi
    rcx = v8586;

    // 0x14159ca9c: mov r8, rdi
    r8 = v8586;

    // 0x14159cac7: mov r8, r9
    r8 = v8457;

    // 0x14159caca: xor r8, rdi
    r8 = v8642;

    // 0x14159cad1: mov rcx, r8
    rcx = v8653;

    // 0x14159cad8: mov rbx, r8
    rbx = v8653;

    // 0x14159cb06: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5339;

    // 0x14159cb24: mov rsi, r9
    rsi = v8457;

    // 0x14159cb2b: mov rdx, r9
    rdx = v8457;

    // 0x14159cba1: lea rsi, [rax + r9]
    rsi = v8729;

    // 0x14159cbc0: imul rdx, rsi
    rdx = v8950;

    // 0x14159cbd1: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3204;

    // 0x14159cbd8: imul rsi, rdi
    rsi = t142;

    // 0x14159cbdc: sub rdi, rcx
    rdi = t143;

    // 0x14159cbe9: add rdi, r8
    rdi = t144;

    // 0x14159cbec: add rsi, rax
    rsi = t145;

    // 0x14159cbef: mov rax, qword ptr [rbp - 0x100]
    rax = v7462;

    // 0x14159cbfa: sub rsi, rax
    rsi = v9043;

    // 0x14159cbfd: sub rsi, rdx
    rsi = t146;

    // 0x14159cc04: sub rdi, rax
    rdi = v9035;

    // 0x14159cc07: sub rdi, rsi
    rdi = v9077;

    // 0x14159cc0f: add rax, rcx
    rax = v9009;

    // 0x14159cc12: add rax, rsi
    rax = v9097;

    // 0x14159cc15: mov rcx, rax
    rcx = v9105;

    // 0x14159cc25: add rax, rdi
    rax = v9093;

    // 0x14159cc28: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3243;

    // 0x14159cc2f: mov r8, qword ptr [rbp - 0x180]
    r8 = v3832;

    // 0x14159cc36: sub r8, rdi
    r8 = v9135;

    // 0x14159cc39: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3230;

    // 0x14159cc40: mov r10, qword ptr [rbp - 0x188]
    r10 = v3853;

    // 0x14159cc47: sbb r10, rsi
    r10 = v9147;

    // 0x14159cc56: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2923;

    // 0x14159cc6a: mov rdx, rcx
    rdx = v9184;

    // 0x14159cc6d: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6615;

    // 0x14159cc82: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x14159cc89: mov r15, qword ptr [rbp - 0x58]
    r15 = v6992;

    // 0x14159cc91: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7390;

    // 0x14159cc9a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7553;

    // 0x14159cca3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7663;

    // 0x14159ccac: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7799;

    // 0x14159ccbb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8301;

    // 0x14159ccea: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2893;

    // 0x14159ccfa: mov rdx, r10
    rdx = v9149;

    // 0x14159cd01: mov rcx, r8
    rcx = v9137;

    // 0x14159cd08: add rcx, rdi
    rcx = v9133;

    // 0x14159cd0b: mov rax, rdx
    rax = v9362;

    // 0x14159cd2b: imul rax, qword ptr [rbp - 0x150]
    rax = t147;

    // 0x14159cd33: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3256;

    // 0x14159cd3a: add rax, rdx
    rax = t148;

    // 0x14159cd47: imul rcx, rdx
    rcx = t149;

    // 0x14159cd4b: mov r8, qword ptr [rbp - 0x158]
    r8 = v5744;

    // 0x14159cd52: mov rdx, r8
    rdx = v9434;

    // 0x14159cd55: mov r14, qword ptr [rbp - 0x38]
    r14 = v6041;

    // 0x14159cd59: imul rdx, r14
    rdx = v9436;

    // 0x14159cd5d: add rax, rdx
    rax = t150;

    // 0x14159cd60: mov rsi, qword ptr [rbp - 0x160]
    rsi = v5721;

    // 0x14159cd67: sub rsi, rdx
    rsi = t151;

    // 0x14159cd6a: mov r9, qword ptr [rbp - 0x60]
    r9 = v7095;

    // 0x14159cd72: add rcx, rsi
    rcx = t152;

    // 0x14159cd75: mov rdi, rsi
    rdi = v9454;

    // 0x14159cd78: sub rcx, r9
    rcx = v9468;

    // 0x14159cd7b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6655;

    // 0x14159cd87: add rax, rsi
    rax = v9444;

    // 0x14159cd8a: sub rdi, rsi
    rdi = v9476;

    // 0x14159cd8d: add r9, rdx
    r9 = v9440;

    // 0x14159cd90: mov rdx, r8
    rdx = v9434;

    // 0x14159cd93: sub rdx, r9
    rdx = t153;

    // 0x14159cd96: sub rdx, rcx
    rdx = v9520;

    // 0x14159cd99: mov r10, qword ptr [rbp - 0x48]
    r10 = v6862;

    // 0x14159cda1: add rax, rdi
    rax = v9494;

    // 0x14159cda4: sub rdx, rdi
    rdx = v9528;

    // 0x14159cda7: mov r11, qword ptr [rbp - 0x50]
    r11 = v6970;

    // 0x14159cdaf: add rdx, rax
    rdx = v9542;

    // 0x14159cdba: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5858;

    // 0x14159cdc1: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6232;

    // 0x14159cdc8: sub rdx, rcx
    rdx = t154;

    // 0x14159cdd5: add rax, rdx
    rax = t155;

    // 0x14159cdd8: mov r8, qword ptr [rbp - 0x28]
    r8 = v6161;

    // 0x14159cde0: add rax, rcx
    rax = v9583;

    // 0x14159cded: sub rcx, rax
    rcx = t156;

    // 0x14159cdf0: mov r9, qword ptr [rbp - 8]
    r9 = v6299;

    // 0x14159cdf8: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6746;

    // 0x14159cdff: sub rdx, rax
    rdx = t157;

    // 0x14159ce02: add rax, rcx
    rax = v9611;

    // 0x14159ce05: sub rdx, rcx
    rdx = v9637;

    // 0x14159ce12: sub rcx, rax
    rcx = t158;

    // 0x14159ce19: sub rdx, rcx
    rdx = v9653;

    // 0x14159ce1c: mov rdi, rdx
    rdi = v9675;

    // 0x14159ce29: add rdx, rdi
    rdx = t159;

    // 0x14159ce2c: add rax, qword ptr [rbp - 0xf0]
    rax = t160;

    // 0x14159ce37: add rax, rcx
    rax = v9695;

    // 0x14159ce44: add rcx, rax
    rcx = t161;

    // 0x14159ce47: add rcx, rdx
    rcx = v9717;

    // 0x14159ce5c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5680;

    // 0x14159ce60: imul rax, rcx
    rax = t162;

    // 0x14159ce6e: imul rdx, rcx
    rdx = t163;

    // 0x14159ce7c: add rcx, rdx
    rcx = t164;

    // 0x14159ce7f: imul rcx, r14
    rcx = v9760;

    // 0x14159ce83: sub rdx, rcx
    rdx = t165;

    // 0x14159ce90: add rsi, rdx
    rsi = t166;

    // 0x14159ce97: sub rdx, rsi
    rdx = v9772;

    // 0x14159cea4: lea r8, [rdx + rdi]
    r8 = t167;

    // 0x14159ceac: sub rdx, r8
    rdx = v9794;

    // 0x14159ceb9: add r9, rdx
    r9 = t168;

    // 0x14159cec0: sub rdx, r9
    rdx = v9810;

    // 0x14159cec3: add rdi, rdx
    rdi = t169;

    // 0x14159ceca: sub rdx, rdi
    rdx = v9832;

    // 0x14159ced7: add r10, rdx
    r10 = t170;

    // 0x14159cede: add rax, qword ptr [rbp - 0xe0]
    rax = t171;

    // 0x14159cee5: add rax, rcx
    rax = t172;

    // 0x14159cee8: add rax, rsi
    rax = v9882;

    // 0x14159ceeb: add rax, r8
    rax = v9890;

    // 0x14159ceee: add rax, r9
    rax = v9898;

    // 0x14159cef1: add rax, rdi
    rax = v9906;

    // 0x14159cef4: add rax, r10
    rax = v9914;

    // 0x14159cef7: add rax, r15
    rax = t173;

    // 0x14159cf04: add rcx, rax
    rcx = t174;

    // 0x14159cf0e: pop rbp
    rbp = v2057;

    // 0x14046e088: mov rsp, r12
    rsp = v9209;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9224;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9237;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9250;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9263;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9276;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8398;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8431;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8451;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9125;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9564;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9980;

    // 0x14014ff7b: mov rax, rcx
    rax = v9974;

    // 0x14014ff88: mov r10, rsi
    r10 = v10108;

    // 0x14014ff8b: imul r10, r8
    r10 = t175;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10116;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t176;

    // 0x14014ff96: mov rcx, r10
    rcx = v10116;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t177;

    // 0x14014ff9d: shr rbx, cl
    rbx = t178;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10030;

    // 0x14014ffa3: xor rbx, r10
    rbx = t179;

    // 0x14014ffa6: imul rbx, r8
    rbx = t180;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t181;

    // 0x14014ffad: shl rax, 0x30
    rax = t182;

    // 0x14014ffb1: or rax, r9
    rax = t183;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t184;

    // 0x14014ffc9: neg rcx
    rcx = t185;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t186;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t187;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t188;

    // 0x14014fff8: imul rdx, rbx
    rdx = t189;

    // 0x140150003: sub r9, rdx
    r9 = t190;

    // 0x140150006: mov rdx, rax
    rdx = v10172;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t191;
    *(uint8_t*)0x7fff001fee4e = t192;
    *(uint8_t*)0x7fff001fee4d = t193;
    *(uint8_t*)0x7fff001fee4c = t194;
    *(uint8_t*)0x7fff001fee4b = t195;
    *(uint8_t*)0x7fff001fee4a = t196;
    *(uint8_t*)0x7fff001fee49 = t197;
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
    *(uint8_t*)0x7fff001fee77 = t198;
    *(uint8_t*)0x7fff001fee76 = t199;
    *(uint8_t*)0x7fff001fee75 = t200;
    *(uint8_t*)0x7fff001fee74 = t201;
    *(uint8_t*)0x7fff001fee73 = t202;
    *(uint8_t*)0x7fff001fee72 = t203;
    *(uint8_t*)0x7fff001fee71 = t204;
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
    *(uint8_t*)0x7fff001fee97 = t205;
    *(uint8_t*)0x7fff001fee96 = t206;
    *(uint8_t*)0x7fff001fee95 = t207;
    *(uint8_t*)0x7fff001fee94 = t208;
    *(uint8_t*)0x7fff001fee93 = t209;
    *(uint8_t*)0x7fff001fee92 = t210;
    *(uint8_t*)0x7fff001fee91 = t211;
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
    *(uint8_t*)0x7fff001feecf = t212;
    *(uint8_t*)0x7fff001feece = t213;
    *(uint8_t*)0x7fff001feecd = t214;
    *(uint8_t*)0x7fff001feecc = t215;
    *(uint8_t*)0x7fff001feecb = t216;
    *(uint8_t*)0x7fff001feeca = t217;
    *(uint8_t*)0x7fff001feec9 = t218;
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
    *(uint8_t*)0x7fff001fee27 = t219;
    *(uint8_t*)0x7fff001fee26 = t220;
    *(uint8_t*)0x7fff001fee25 = t221;
    *(uint8_t*)0x7fff001fee24 = t222;
    *(uint8_t*)0x7fff001fee23 = t223;
    *(uint8_t*)0x7fff001fee22 = t224;
    *(uint8_t*)0x7fff001fee21 = t225;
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
    *(uint8_t*)0x7fff001fef2f = t226;
    *(uint8_t*)0x7fff001fef2e = t227;
    *(uint8_t*)0x7fff001fef2d = t228;
    *(uint8_t*)0x7fff001fef2c = t229;
    *(uint8_t*)0x7fff001fef2b = t230;
    *(uint8_t*)0x7fff001fef2a = t231;
    *(uint8_t*)0x7fff001fef29 = t232;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t233;
    *(uint8_t*)0x7fff001fef3e = t234;
    *(uint8_t*)0x7fff001fef3d = t235;
    *(uint8_t*)0x7fff001fef3c = t236;
    *(uint8_t*)0x7fff001fef3b = t237;
    *(uint8_t*)0x7fff001fef3a = t238;
    *(uint8_t*)0x7fff001fef39 = t239;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t240;
    *(uint8_t*)0x7fff001fef46 = t241;
    *(uint8_t*)0x7fff001fef45 = t242;
    *(uint8_t*)0x7fff001fef44 = t243;
    *(uint8_t*)0x7fff001fef43 = t244;
    *(uint8_t*)0x7fff001fef42 = t245;
    *(uint8_t*)0x7fff001fef41 = t246;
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
    *(uint8_t*)0x7fff001fef67 = t247;
    *(uint8_t*)0x7fff001fef66 = t248;
    *(uint8_t*)0x7fff001fef65 = t249;
    *(uint8_t*)0x7fff001fef64 = t250;
    *(uint8_t*)0x7fff001fef63 = t251;
    *(uint8_t*)0x7fff001fef62 = t252;
    *(uint8_t*)0x7fff001fef61 = t253;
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
    *(uint8_t*)0x7fff001fef97 = t254;
    *(uint8_t*)0x7fff001fef96 = t255;
    *(uint8_t*)0x7fff001fef95 = t256;
    *(uint8_t*)0x7fff001fef94 = t257;
    *(uint8_t*)0x7fff001fef93 = t258;
    *(uint8_t*)0x7fff001fef92 = t259;
    *(uint8_t*)0x7fff001fef91 = t260;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t261;
    *(uint8_t*)0x7fff001fef9e = t262;
    *(uint8_t*)0x7fff001fef9d = t263;
    *(uint8_t*)0x7fff001fef9c = t264;
    *(uint8_t*)0x7fff001fef9b = t265;
    *(uint8_t*)0x7fff001fef9a = t266;
    *(uint8_t*)0x7fff001fef99 = t267;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t268;
    *(uint8_t*)0x7fff001fefb6 = t269;
    *(uint8_t*)0x7fff001fefb5 = t270;
    *(uint8_t*)0x7fff001fefb4 = t271;
    *(uint8_t*)0x7fff001fefb3 = t272;
    *(uint8_t*)0x7fff001fefb2 = t273;
    *(uint8_t*)0x7fff001fefb1 = t274;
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

    // 0x14041b5cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14152277c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14152278d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14159b864: push rbp
    *(uint8_t*)0x7fff001fee37 = t247;
    *(uint8_t*)0x7fff001fee36 = t248;
    *(uint8_t*)0x7fff001fee35 = t249;
    *(uint8_t*)0x7fff001fee34 = t250;
    *(uint8_t*)0x7fff001fee33 = t251;
    *(uint8_t*)0x7fff001fee32 = t252;
    *(uint8_t*)0x7fff001fee31 = t253;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14159b87f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x14159b8ae: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x14159b8d6: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xfd0fd7bc8af4f903;

    // 0x14159b8dd: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2893;

    // 0x14159b8f1: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xfd0fd7bc8af4f904;

    // 0x14159b8fb: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2923;

    // 0x14159b90e: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x1c632925ade7c968;

    // 0x14159b915: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2955;

    // 0x14159b926: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x1c632925ade7c967;

    // 0x14159b92d: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v2985;

    // 0x14159b93e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x14159b95f: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x70;
    *(uint8_t*)0x7fff001fed46 = 0xe6;
    *(uint8_t*)0x7fff001fed45 = 0xeb;
    *(uint8_t*)0x7fff001fed44 = 0xe6;
    *(uint8_t*)0x7fff001fed43 = 0x4d;
    *(uint8_t*)0x7fff001fed42 = 0x8a;
    *(uint8_t*)0x7fff001fed41 = 0x8d;
    *(uint64_t*)0x7fff001fed40 = v3072;

    // 0x14159b96b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t275;
    *(uint8_t*)0x7fff001fedce = t276;
    *(uint8_t*)0x7fff001fedcd = t277;
    *(uint8_t*)0x7fff001fedcc = t278;
    *(uint8_t*)0x7fff001fedcb = t279;
    *(uint8_t*)0x7fff001fedca = t280;
    *(uint8_t*)0x7fff001fedc9 = t281;
    *(uint64_t*)0x7fff001fedc8 = v3085;

    // 0x14159b974: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t282;
    *(uint8_t*)0x7fff001fedf6 = t283;
    *(uint8_t*)0x7fff001fedf5 = t284;
    *(uint8_t*)0x7fff001fedf4 = t285;
    *(uint8_t*)0x7fff001fedf3 = t286;
    *(uint8_t*)0x7fff001fedf2 = t287;
    *(uint8_t*)0x7fff001fedf1 = t288;
    *(uint64_t*)0x7fff001fedf0 = v3098;

    // 0x14159b97d: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3111;

    // 0x14159b986: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t289;
    *(uint8_t*)0x7fff001fee16 = t290;
    *(uint8_t*)0x7fff001fee15 = t291;
    *(uint8_t*)0x7fff001fee14 = t292;
    *(uint8_t*)0x7fff001fee13 = t293;
    *(uint8_t*)0x7fff001fee12 = t294;
    *(uint8_t*)0x7fff001fee11 = t295;
    *(uint64_t*)0x7fff001fee10 = v3124;

    // 0x14159b992: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t296;
    *(uint8_t*)0x7fff001fedc6 = t297;
    *(uint8_t*)0x7fff001fedc5 = t298;
    *(uint8_t*)0x7fff001fedc4 = t299;
    *(uint8_t*)0x7fff001fedc3 = t300;
    *(uint8_t*)0x7fff001fedc2 = t301;
    *(uint8_t*)0x7fff001fedc1 = t302;
    *(uint64_t*)0x7fff001fedc0 = v3137;

    // 0x14159b9a6: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t303;
    *(uint8_t*)0x7fff001fed5e = t304;
    *(uint8_t*)0x7fff001fed5d = t305;
    *(uint8_t*)0x7fff001fed5c = t306;
    *(uint8_t*)0x7fff001fed5b = t307;
    *(uint8_t*)0x7fff001fed5a = t308;
    *(uint8_t*)0x7fff001fed59 = t309;
    *(uint64_t*)0x7fff001fed58 = v3152;

    // 0x14159b9b5: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t310;
    *(uint8_t*)0x7fff001fed66 = t311;
    *(uint8_t*)0x7fff001fed65 = t312;
    *(uint8_t*)0x7fff001fed64 = t313;
    *(uint8_t*)0x7fff001fed63 = t314;
    *(uint8_t*)0x7fff001fed62 = t315;
    *(uint8_t*)0x7fff001fed61 = t316;
    *(uint64_t*)0x7fff001fed60 = v3165;

    // 0x14159b9c4: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t317;
    *(uint8_t*)0x7fff001fecbe = t318;
    *(uint8_t*)0x7fff001fecbd = t319;
    *(uint8_t*)0x7fff001fecbc = t320;
    *(uint8_t*)0x7fff001fecbb = t321;
    *(uint8_t*)0x7fff001fecba = t322;
    *(uint8_t*)0x7fff001fecb9 = t323;
    *(uint64_t*)0x7fff001fecb8 = v3178;

    // 0x14159b9d3: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t324;
    *(uint8_t*)0x7fff001fecce = t325;
    *(uint8_t*)0x7fff001feccd = t326;
    *(uint8_t*)0x7fff001feccc = t327;
    *(uint8_t*)0x7fff001feccb = t328;
    *(uint8_t*)0x7fff001fecca = t329;
    *(uint8_t*)0x7fff001fecc9 = t330;
    *(uint64_t*)0x7fff001fecc8 = v3191;

    // 0x14159b9e2: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t331;
    *(uint8_t*)0x7fff001feca6 = t332;
    *(uint8_t*)0x7fff001feca5 = t333;
    *(uint8_t*)0x7fff001feca4 = t334;
    *(uint8_t*)0x7fff001feca3 = t335;
    *(uint8_t*)0x7fff001feca2 = t336;
    *(uint8_t*)0x7fff001feca1 = t337;
    *(uint64_t*)0x7fff001feca0 = v3204;

    // 0x14159b9f1: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t338;
    *(uint8_t*)0x7fff001fedd6 = t339;
    *(uint8_t*)0x7fff001fedd5 = t340;
    *(uint8_t*)0x7fff001fedd4 = t341;
    *(uint8_t*)0x7fff001fedd3 = t342;
    *(uint8_t*)0x7fff001fedd2 = t343;
    *(uint8_t*)0x7fff001fedd1 = t344;
    *(uint64_t*)0x7fff001fedd0 = v3217;

    // 0x14159b9fd: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3230;

    // 0x14159ba0c: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3243;

    // 0x14159ba1b: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t345;
    *(uint8_t*)0x7fff001fed7e = t346;
    *(uint8_t*)0x7fff001fed7d = t347;
    *(uint8_t*)0x7fff001fed7c = t348;
    *(uint8_t*)0x7fff001fed7b = t349;
    *(uint8_t*)0x7fff001fed7a = t350;
    *(uint8_t*)0x7fff001fed79 = t351;
    *(uint64_t*)0x7fff001fed78 = v3256;

    // 0x14159ba47: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3271;

    // 0x14159ba55: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x28;

    // 0x14159ba6f: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14159babd: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3457;

    // 0x14159bace: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x28;

    // 0x14159bae8: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14159bb1b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3639;

    // 0x14159bb4a: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v2874;

    // 0x14159bb5e: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3150;

    // 0x14159bb79: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3763;

    // 0x14159bbcc: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0xf2;
    *(uint8_t*)0x7fff001fecb6 = 0x56;
    *(uint8_t*)0x7fff001fecb5 = 0xb2;
    *(uint8_t*)0x7fff001fecb4 = 0xaa;
    *(uint8_t*)0x7fff001fecb3 = 0xfd;
    *(uint8_t*)0x7fff001fecb2 = 0x57;
    *(uint8_t*)0x7fff001fecb1 = 0xcc;
    *(uint64_t*)0x7fff001fecb0 = v3832;

    // 0x14159bbdc: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint64_t*)0x7fff001feca8 = v3853;

    // 0x14159bcb7: movdqu xmmword ptr [r11 + rsi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0xff;
    *(uint8_t*)0x7fff001fec7e = 0xff;
    *(uint8_t*)0x7fff001fec7d = 0xff;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0xff;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xff;
    *(uint8_t*)0x7fff001fec78 = 0xff;
    *(uint8_t*)0x7fff001fec77 = 0xf2;
    *(uint8_t*)0x7fff001fec76 = 0x56;
    *(uint8_t*)0x7fff001fec75 = 0xb2;
    *(uint8_t*)0x7fff001fec74 = 0xaa;
    *(uint8_t*)0x7fff001fec73 = 0xfd;
    *(uint8_t*)0x7fff001fec72 = 0x57;
    *(uint8_t*)0x7fff001fec71 = 0xcc;
    *(uint128_t*)0x7fff001fec70 = 0xfffffffffffffffff256b2aafd57ccf0;

    // 0x14159bd67: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x14159bdac: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4405;

    // 0x14159bdd2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb8d414afc12ae7a6;

    // 0x14159bddb: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x14159bdee: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4284;

    // 0x14159be14: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4447;

    // 0x14159be24: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf5d36f2c25b81d24;

    // 0x14159be2d: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x14159be6f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2f3e6225833278d9;

    // 0x14159be7a: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x14159be89: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4671;

    // 0x14159bf2b: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x92;
    *(uint8_t*)0x7fff001fecfe = 0x49;
    *(uint8_t*)0x7fff001fecfd = 0xc;
    *(uint8_t*)0x7fff001fecfc = 0xb6;
    *(uint8_t*)0x7fff001fecfb = 0x48;
    *(uint8_t*)0x7fff001fecfa = 0x78;
    *(uint8_t*)0x7fff001fecf9 = 0xdb;
    *(uint64_t*)0x7fff001fecf8 = v4868;

    // 0x14159bfb8: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14159bfbe: cmp edx, r12d
    *(bytes<0>*)<sym> = 0xb8e8ba;

    // 0x14159c008: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14159c018: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14159c026: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xabe79d;

    // 0x14159c074: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x1;
    *(uint8_t*)0x7fff001fed06 = 0x52;
    *(uint8_t*)0x7fff001fed05 = 0xab;
    *(uint8_t*)0x7fff001fed04 = 0xe7;
    *(uint8_t*)0x7fff001fed03 = 0x9d;
    *(uint8_t*)0x7fff001fed02 = 0xb8;
    *(uint8_t*)0x7fff001fed01 = 0xe8;
    *(uint64_t*)0x7fff001fed00 = v5278;

    // 0x14159c0dd: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v5421;

    // 0x14159c1a4: cmp r10, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x14159c1be: and edx, eax
    *(bytes<0>*)<sym> = t353;

    // 0x14159c1ce: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t354;
    *(uint8_t*)0x7fff001fece6 = t355;
    *(uint8_t*)0x7fff001fece5 = t356;
    *(uint8_t*)0x7fff001fece4 = t357;
    *(uint8_t*)0x7fff001fece3 = t358;
    *(uint8_t*)0x7fff001fece2 = t359;
    *(uint8_t*)0x7fff001fece1 = t360;
    *(uint64_t*)0x7fff001fece0 = v5691;

    // 0x14159c1d8: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t361;
    *(uint8_t*)0x7fff001fee26 = t362;
    *(uint8_t*)0x7fff001fee25 = t363;
    *(uint8_t*)0x7fff001fee24 = t364;
    *(uint8_t*)0x7fff001fee23 = t365;
    *(uint8_t*)0x7fff001fee22 = t366;
    *(uint8_t*)0x7fff001fee21 = t367;
    *(uint64_t*)0x7fff001fee20 = v5680;

    // 0x14159c1ea: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t368;
    *(uint8_t*)0x7fff001fecd6 = t369;
    *(uint8_t*)0x7fff001fecd5 = t370;
    *(uint8_t*)0x7fff001fecd4 = t371;
    *(uint8_t*)0x7fff001fecd3 = t372;
    *(uint8_t*)0x7fff001fecd2 = t373;
    *(uint8_t*)0x7fff001fecd1 = t374;
    *(uint64_t*)0x7fff001fecd0 = v5721;

    // 0x14159c1f8: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t375;
    *(uint8_t*)0x7fff001fecde = t376;
    *(uint8_t*)0x7fff001fecdd = t377;
    *(uint8_t*)0x7fff001fecdc = t378;
    *(uint8_t*)0x7fff001fecdb = t379;
    *(uint8_t*)0x7fff001fecda = t380;
    *(uint8_t*)0x7fff001fecd9 = t381;
    *(uint64_t*)0x7fff001fecd8 = v5744;

    // 0x14159c25d: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = t382;
    *(uint8_t*)0x7fff001fecee = t383;
    *(uint8_t*)0x7fff001feced = t384;
    *(uint8_t*)0x7fff001fecec = t385;
    *(uint8_t*)0x7fff001feceb = t386;
    *(uint8_t*)0x7fff001fecea = t387;
    *(uint8_t*)0x7fff001fece9 = t388;
    *(uint64_t*)0x7fff001fece8 = v5858;

    // 0x14159c2ff: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6041;

    // 0x14159c352: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc3f2e99b6e0c436f;

    // 0x14159c365: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6161;

    // 0x14159c398: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0xe5;
    *(uint8_t*)0x7fff001fecf6 = 0xf4;
    *(uint8_t*)0x7fff001fecf5 = 0x5;
    *(uint8_t*)0x7fff001fecf4 = 0x7e;
    *(uint8_t*)0x7fff001fecf3 = 0xd8;
    *(uint8_t*)0x7fff001fecf2 = 0x1;
    *(uint8_t*)0x7fff001fecf1 = 0xcc;
    *(uint64_t*)0x7fff001fecf0 = v6232;

    // 0x14159c3c5: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6299;

    // 0x14159c47e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x2d;
    *(uint8_t*)0x7fff001fed26 = 0x86;
    *(uint8_t*)0x7fff001fed25 = 0x37;
    *(uint8_t*)0x7fff001fed24 = 0xb6;
    *(uint8_t*)0x7fff001fed23 = 0x47;
    *(uint8_t*)0x7fff001fed22 = 0x1b;
    *(uint8_t*)0x7fff001fed21 = 0x45;
    *(uint64_t*)0x7fff001fed20 = v6497;

    // 0x14159c4c1: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x7;
    *(uint8_t*)0x7fff001fed1e = 0x1d;
    *(uint8_t*)0x7fff001fed1d = 0x74;
    *(uint8_t*)0x7fff001fed1c = 0x6c;
    *(uint8_t*)0x7fff001fed1b = 0xf4;
    *(uint8_t*)0x7fff001fed1a = 0x25;
    *(uint8_t*)0x7fff001fed19 = 0x4c;
    *(uint64_t*)0x7fff001fed18 = v6577;

    // 0x14159c4df: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xd5;
    *(uint8_t*)0x7fff001fed2e = 0x9e;
    *(uint8_t*)0x7fff001fed2d = 0xa2;
    *(uint8_t*)0x7fff001fed2c = 0x2c;
    *(uint8_t*)0x7fff001fed2b = 0x33;
    *(uint8_t*)0x7fff001fed2a = 0xe2;
    *(uint8_t*)0x7fff001fed29 = 0x69;
    *(uint64_t*)0x7fff001fed28 = v6615;

    // 0x14159c4f0: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0xc4;
    *(uint8_t*)0x7fff001fed8e = 0x97;
    *(uint8_t*)0x7fff001fed8d = 0xa6;
    *(uint8_t*)0x7fff001fed8c = 0xd6;
    *(uint8_t*)0x7fff001fed8b = 0x65;
    *(uint8_t*)0x7fff001fed8a = 0xa3;
    *(uint8_t*)0x7fff001fed89 = 0xcf;
    *(uint64_t*)0x7fff001fed88 = v5339;

    // 0x14159c502: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6655;

    // 0x14159c540: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x89;
    *(uint8_t*)0x7fff001fed0e = 0x96;
    *(uint8_t*)0x7fff001fed0d = 0x8b;
    *(uint8_t*)0x7fff001fed0c = 0xa6;
    *(uint8_t*)0x7fff001fed0b = 0x2e;
    *(uint8_t*)0x7fff001fed0a = 0xa9;
    *(uint8_t*)0x7fff001fed09 = 0x51;
    *(uint64_t*)0x7fff001fed08 = v6746;

    // 0x14159c59e: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6862;

    // 0x14159c5df: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6970;

    // 0x14159c5ea: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t389;
    *(uint8_t*)0x7fff001fedde = t390;
    *(uint8_t*)0x7fff001feddd = t391;
    *(uint8_t*)0x7fff001feddc = t392;
    *(uint8_t*)0x7fff001feddb = t393;
    *(uint8_t*)0x7fff001fedda = t394;
    *(uint8_t*)0x7fff001fedd9 = t395;
    *(uint64_t*)0x7fff001fedd8 = v6992;

    // 0x14159c645: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7095;

    // 0x14159c6a9: and r11d, r12d
    *(bytes<0>*)<sym> = t396;

    // 0x14159c6ce: cmp rdi, rbx
    *(bytes<0>*)<sym> = t397;

    // 0x14159c6d1: adc r15d, r14d
    *(bytes<0>*)<sym> = t398;

    // 0x14159c6d7: cmp rdi, r10
    *(bytes<0>*)<sym> = t399;

    // 0x14159c6da: sbb r15d, r11d
    *(bytes<0>*)<sym> = t400;

    // 0x14159c6fe: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t401;
    *(uint8_t*)0x7fff001fedbe = t402;
    *(uint8_t*)0x7fff001fedbd = t403;
    *(uint8_t*)0x7fff001fedbc = t404;
    *(uint8_t*)0x7fff001fedbb = t405;
    *(uint8_t*)0x7fff001fedba = t406;
    *(uint8_t*)0x7fff001fedb9 = t407;
    *(uint64_t*)0x7fff001fedb8 = v7390;

    // 0x14159c74b: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7462;

    // 0x14159c77e: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t408;
    *(uint8_t*)0x7fff001fedce = t409;
    *(uint8_t*)0x7fff001fedcd = t410;
    *(uint8_t*)0x7fff001fedcc = t411;
    *(uint8_t*)0x7fff001fedcb = t412;
    *(uint8_t*)0x7fff001fedca = t413;
    *(uint8_t*)0x7fff001fedc9 = t414;
    *(uint64_t*)0x7fff001fedc8 = v7553;

    // 0x14159c7b8: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7551;

    // 0x14159c7c3: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7663;

    // 0x14159c7d4: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7692;

    // 0x14159c819: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t415;
    *(uint8_t*)0x7fff001fee16 = t416;
    *(uint8_t*)0x7fff001fee15 = t417;
    *(uint8_t*)0x7fff001fee14 = t418;
    *(uint8_t*)0x7fff001fee13 = t419;
    *(uint8_t*)0x7fff001fee12 = t420;
    *(uint8_t*)0x7fff001fee11 = t421;
    *(uint64_t*)0x7fff001fee10 = v7757;

    // 0x14159c82e: or eax, r10d
    *(bytes<0>*)<sym> = t422;

    // 0x14159c831: lea r11d, [r9 + r10]
    *(bytes<0>*)<sym> = t422;

    // 0x14159c83e: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7799;

    // 0x14159c848: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t423;
    *(uint8_t*)0x7fff001fed3e = t424;
    *(uint8_t*)0x7fff001fed3d = t425;
    *(uint8_t*)0x7fff001fed3c = t426;
    *(uint8_t*)0x7fff001fed3b = t427;
    *(uint8_t*)0x7fff001fed3a = t428;
    *(uint8_t*)0x7fff001fed39 = t429;
    *(uint64_t*)0x7fff001fed38 = v7818;

    // 0x14159c859: and edx, eax
    *(bytes<0>*)<sym> = t430;

    // 0x14159c875: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t431;

    // 0x14159c878: or eax, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x14159c87d: cmp esi, edx
    *(bytes<0>*)<sym> = t432;

    // 0x14159c886: cmp r11d, edx
    *(bytes<0>*)<sym> = t432;

    // 0x14159c88d: add edi, r13d
    *(bytes<0>*)<sym> = t433;

    // 0x14159c892: sub edi, eax
    *(bytes<0>*)<sym> = t434;

    // 0x14159c894: sub edi, r14d
    *(bytes<0>*)<sym> = t435;

    // 0x14159c8a6: and esi, edx
    *(bytes<0>*)<sym> = t436;

    // 0x14159c8a8: and r8d, edx
    *(bytes<0>*)<sym> = t437;

    // 0x14159c8b6: or edi, r10d
    *(bytes<0>*)<sym> = t438;

    // 0x14159c8bb: cmp ebx, esi
    *(bytes<0>*)<sym> = t439;

    // 0x14159c8d8: mov qword ptr [rbx + r12], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8045;

    // 0x14159c8dc: add ecx, r13d
    *(bytes<0>*)<sym> = t440;

    // 0x14159c8e1: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t441;

    // 0x14159c8ea: and ebx, r13d
    *(bytes<0>*)<sym> = t442;

    // 0x14159c8ed: or ebx, edx
    *(bytes<0>*)<sym> = t443;

    // 0x14159c8f1: cmp r8d, esi
    *(bytes<0>*)<sym> = t444;

    // 0x14159c8f7: add eax, r14d
    *(bytes<0>*)<sym> = t445;

    // 0x14159c8fa: neg eax
    *(bytes<0>*)<sym> = t446;

    // 0x14159c8fe: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t447;

    // 0x14159c906: and edx, r14d
    *(bytes<0>*)<sym> = t448;

    // 0x14159c909: or edx, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x14159c90b: add edx, edi
    *(bytes<0>*)<sym> = t450;

    // 0x14159c90d: add r9d, r10d
    *(bytes<0>*)<sym> = t438;

    // 0x14159c910: add r9d, ebx
    *(bytes<0>*)<sym> = t451;

    // 0x14159c913: sub r9d, edx
    *(bytes<0>*)<sym> = t452;

    // 0x14159c96d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t453;
    *(uint8_t*)0x7fff001fee16 = t454;
    *(uint8_t*)0x7fff001fee15 = t455;
    *(uint8_t*)0x7fff001fee14 = t456;
    *(uint8_t*)0x7fff001fee13 = t457;
    *(uint8_t*)0x7fff001fee12 = t458;
    *(uint8_t*)0x7fff001fee11 = t459;
    *(uint64_t*)0x7fff001fee10 = v8301;

    // 0x14159cb39: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14159cb4f: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14159cb7d: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14159cb8b: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14159cc8d: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t460;
    *(uint8_t*)0x7fff001fee46 = t461;
    *(uint8_t*)0x7fff001fee45 = t462;
    *(uint8_t*)0x7fff001fee44 = t463;
    *(uint8_t*)0x7fff001fee43 = t464;
    *(uint8_t*)0x7fff001fee42 = t465;
    *(uint8_t*)0x7fff001fee41 = t466;
    *(uint64_t*)0x7fff001fee40 = v9211;

    // 0x14159cc95: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t467;
    *(uint8_t*)0x7fff001fee4e = t468;
    *(uint8_t*)0x7fff001fee4d = t469;
    *(uint8_t*)0x7fff001fee4c = t470;
    *(uint8_t*)0x7fff001fee4b = t471;
    *(uint8_t*)0x7fff001fee4a = t472;
    *(uint8_t*)0x7fff001fee49 = t473;
    *(uint64_t*)0x7fff001fee48 = v9224;

    // 0x14159cc9e: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t474;
    *(uint8_t*)0x7fff001fee76 = t475;
    *(uint8_t*)0x7fff001fee75 = t476;
    *(uint8_t*)0x7fff001fee74 = t477;
    *(uint8_t*)0x7fff001fee73 = t478;
    *(uint8_t*)0x7fff001fee72 = t479;
    *(uint8_t*)0x7fff001fee71 = t480;
    *(uint64_t*)0x7fff001fee70 = v9237;

    // 0x14159cca7: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v9250;

    // 0x14159ccb3: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v9263;

    // 0x14159ccbf: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t481;
    *(uint8_t*)0x7fff001fef2e = t482;
    *(uint8_t*)0x7fff001fef2d = t483;
    *(uint8_t*)0x7fff001fef2c = t484;
    *(uint8_t*)0x7fff001fef2b = t485;
    *(uint8_t*)0x7fff001fef2a = t486;
    *(uint8_t*)0x7fff001fef29 = t487;
    *(uint64_t*)0x7fff001fef28 = v9276;

    // 0x14159ccc7: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t488;
    *(uint8_t*)0x7fff001fef36 = t489;
    *(uint8_t*)0x7fff001fef35 = t490;
    *(uint8_t*)0x7fff001fef34 = t491;
    *(uint8_t*)0x7fff001fef33 = t492;
    *(uint8_t*)0x7fff001fef32 = t493;
    *(uint8_t*)0x7fff001fef31 = t494;
    *(uint64_t*)0x7fff001fef30 = v8398;

    // 0x14159cccf: mov qword ptr [r12 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t495;
    *(uint8_t*)0x7fff001fef3e = t496;
    *(uint8_t*)0x7fff001fef3d = t497;
    *(uint8_t*)0x7fff001fef3c = t498;
    *(uint8_t*)0x7fff001fef3b = t499;
    *(uint8_t*)0x7fff001fef3a = t500;
    *(uint8_t*)0x7fff001fef39 = t501;
    *(uint64_t*)0x7fff001fef38 = v8431;

    // 0x14159ccd7: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t502;
    *(uint8_t*)0x7fff001fef46 = t503;
    *(uint8_t*)0x7fff001fef45 = t504;
    *(uint8_t*)0x7fff001fef44 = t505;
    *(uint8_t*)0x7fff001fef43 = t506;
    *(uint8_t*)0x7fff001fef42 = t507;
    *(uint8_t*)0x7fff001fef41 = t508;
    *(uint64_t*)0x7fff001fef40 = v8451;

    // 0x14159ccdf: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v9125;

    // 0x14159cd11: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fefa8 = v9382;

    // 0x14159cd19: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9372;

    // 0x14159cdb2: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t509;
    *(uint8_t*)0x7fff001fefb6 = t510;
    *(uint8_t*)0x7fff001fefb5 = t511;
    *(uint8_t*)0x7fff001fefb4 = t512;
    *(uint8_t*)0x7fff001fefb3 = t513;
    *(uint8_t*)0x7fff001fefb2 = t514;
    *(uint8_t*)0x7fff001fefb1 = t515;
    *(uint64_t*)0x7fff001fefb0 = v9564;

    // 0x14159ce4a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t516;
    *(uint8_t*)0x7fff001fefde = t517;
    *(uint8_t*)0x7fff001fefdd = t518;
    *(uint8_t*)0x7fff001fefdc = t519;
    *(uint8_t*)0x7fff001fefdb = t520;
    *(uint8_t*)0x7fff001fefda = t521;
    *(uint8_t*)0x7fff001fefd9 = t522;
    *(uint64_t*)0x7fff001fefd8 = v9725;

    // 0x14046e08b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xe0;
    *(uint64_t*)0x7fff001fee38 = 0x14046e090;

    // 0x14046e098: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xe0;
    *(uint64_t*)0x7fff001feff8 = 0x14046e09c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v9986;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v9994;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t523;
    *(uint8_t*)0x7fff001fefe6 = t524;
    *(uint8_t*)0x7fff001fefe5 = t525;
    *(uint8_t*)0x7fff001fefe4 = t526;
    *(uint8_t*)0x7fff001fefe3 = t527;
    *(uint8_t*)0x7fff001fefe2 = t528;
    *(uint8_t*)0x7fff001fefe1 = t529;
    *(uint64_t*)0x7fff001fefe0 = v10026;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v10024;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;
```
