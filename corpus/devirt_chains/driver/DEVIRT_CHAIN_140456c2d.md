# Devirtualized pseudocode — chain driver_140456c2d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140456c2d` |
| seed | `0x4b07dcd5b9079766` |
| insns_emulated | `3703` |
| expected_insns | `1016` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc776ea9533c5d7d1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 962 |
| raw mem_writes | 6410 |
| stmts after lifting | 2206 |
| constant-only writes before fold | 1133 |
| constant-only writes after fold  | 1133 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 558 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xc776ea9533c5c34f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc776ea9533c5d7d3
```

## CSE common sub-expressions

```
    t1 = (v2883 - v2879)
    t2 = (v2893 - v2835)
    t3 = (v2903 + v2895)
    t4 = (v2835 + v2879)
    t5 = (v2930 + v2926)
    t6 = (v3254 - v2985)
    t7 = (v3256 + v3247)
    t8 = (v3275 - v3165)
    t9 = (v3283 - v3192)
   t10 = (v3299 + v3291)
   t11 = -(v3309)
   t12 = (v3393 + v3309)
   t13 = (v3409 + v3417)
   t14 = (v2885 - v3446)
   t15 = (v3461 + v3453)
   t16 = (v3488 - v3475)
   t17 = (v3504 + v3496)
   t18 = (v3463 - v3475)
   t19 = (v3446 + v2879)
   t20 = (v3522 + v3475)
   t21 = (v3514 - v3549)
   t22 = (v3530 + v3549)
   t23 = (v3561 + v3569)
   t24 = (v3607 + v2879)
   t25 = (v3683 + v3598)
   t26 = (v5320 ^ v5316)
   t27 = (v5322 * v5316)
   t28 = (v5333 >> 0x3c)
   t29 = (v5342 >> 0x20)
   t30 = (v5344 >> (zext<64>(extract<7:0>(v5335)) & 0x3f))
   t31 = (v5351 ^ v5329)
   t32 = (v5367 ^ v5365)
   t33 = (v5369 * v5365)
   t34 = (v5380 >> 0x3c)
   t35 = (v5389 >> 0x20)
   t36 = (v5391 >> (zext<64>(extract<7:0>(v5382)) & 0x3f))
   t37 = (v5358 * v5316)
   t38 = (v5398 ^ v5376)
   t39 = (v5409 * v5365)
   t40 = (v5416 ^ v5405)
   t41 = (v5429 ^ v5427)
   t42 = (v5431 * v5427)
   t43 = (v5442 >> 0x3c)
   t44 = (v5451 >> 0x20)
   t45 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
   t46 = (v5467 ^ v5420)
   t47 = (v5460 ^ v5438)
   t48 = (v5476 * v5427)
   t49 = (v5483 ^ v5405)
   t50 = (v5494 ^ v5487)
   t51 = (v5496 | v5469)
   t52 = (v5512 ^ v5510)
   t53 = (v5516 * v5510)
   t54 = (v5527 >> 0x3c)
   t55 = (v5536 >> 0x20)
   t56 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
   t57 = (v5545 ^ v5523)
   t58 = (v5552 * v5510)
   t59 = (v5559 ^ v5405)
   t60 = (v5570 ^ v5563)
   t61 = (v5572 | v5503)
   t62 = concat(0x0, ((v5622 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v5628)
   t64 = (v5651 ^ v5649)
   t65 = (v5653 * v5649)
   t66 = (v5664 >> 0x3c)
   t67 = (v5673 >> 0x20)
   t68 = (v5675 >> (zext<64>(extract<7:0>(v5666)) & 0x3f))
   t69 = (v5682 ^ v5660)
   t70 = (v5689 * v5649)
   t71 = (v5696 ^ v5405)
   t72 = (v5700 - v5308)
   t73 = (v5707 - v5613)
   t74 = (v5727 ^ v5723)
   t75 = (v5729 * v5723)
   t76 = (v5740 >> 0x3c)
   t77 = (v5749 >> 0x20)
   t78 = (v5751 >> (zext<64>(extract<7:0>(v5742)) & 0x3f))
   t79 = (v5765 + v5715)
   t80 = (v5758 ^ v5736)
   t81 = (v5775 * v5723)
   t82 = (v5788 ^ v5786)
   t83 = (v5790 * v5786)
   t84 = (v5801 >> 0x3c)
   t85 = (v5810 >> 0x20)
   t86 = (v5812 >> (zext<64>(extract<7:0>(v5803)) & 0x3f))
   t87 = (v5819 ^ v5797)
   t88 = (v5826 * v5786)
   t89 = (v5782 ^ v5833)
   t90 = (v5846 ^ v5844)
   t91 = (v5848 * v5844)
   t92 = (v5859 >> 0x3c)
   t93 = (v5868 >> 0x20)
   t94 = (v5870 >> (zext<64>(extract<7:0>(v5861)) & 0x3f))
   t95 = (v5884 ^ v5837)
   t96 = (v5877 ^ v5855)
   t97 = (v5893 * v5844)
   t98 = (v5900 ^ v5833)
   t99 = (v5911 ^ v5904)
  t100 = (v5913 | v5886)
  t101 = (v5929 ^ v5927)
  t102 = (v5931 * v5927)
  t103 = (v5942 >> 0x3c)
  t104 = (v5951 >> 0x20)
  t105 = (v5953 >> (zext<64>(extract<7:0>(v5944)) & 0x3f))
  t106 = (v5960 ^ v5938)
  t107 = (v5967 * v5927)
  t108 = (v5974 ^ v5833)
  t109 = (v5985 ^ v5978)
  t110 = (v5767 * v5636)
  t111 = (v5613 + v5994)
  t112 = (v6011 + v5308)
  t113 = (v6021 - v6013)
  t114 = (v5987 | v5920)
  t115 = concat(0x0, ((v6060 == 1) ? 0x1 : 0x0))
  t116 = (v5725 ^ v6064)
  t117 = (v6066 * v6064)
  t118 = (v6077 >> 0x3c)
  t119 = (v6086 >> 0x20)
  t120 = (v6088 >> (zext<64>(extract<7:0>(v6079)) & 0x3f))
  t121 = zext<?>(v6102)
  t122 = (v6095 ^ v6073)
  t123 = (v6110 * v6064)
  t124 = (v6117 ^ v5833)
  t125 = (v6139 - v5308)
  t126 = (v6141 - v5613)
  t127 = (v6149 - v5994)
  t128 = (v6157 - v6044)
  t129 = (v6173 + v6165)
  t130 = (v6013 + v2792)
  t131 = (v6183 + v6044)
  t132 = (v6199 + v6191)
  t133 = (v6175 * v6103)
  t134 = (v6209 + v6240)
  t135 = (v6287 - v6279)
  t136 = (v6299 | v6301)
  t137 = (v6345 * v6327)
  t138 = (v6351 - v6279)
  t139 = (v6279 + v6347)
  t140 = (v6353 - v6347)
  t141 = (v6289 - v6347)
  t142 = (v6361 + v6387)
  t143 = (v6377 - v6387)
  t144 = (v6399 * v6238)
  t145 = (v6407 + v6391)
  t146 = (v6460 | v6312)
  t147 = (v6480 * v6445)
  t148 = -(v6482)
  t149 = (v6445 - v6482)
  t150 = (v6514 + v6522)
  t151 = (v6506 - v6522)
  t152 = (v6534 * v6238)
  t153 = (v6542 + v6526)
  t154 = (v6565 - v6215)
  t155 = (v6567 + v6575)
  t156 = (v6575 - v6581)
  t157 = (v6585 + v6579)
  t158 = (v6593 - v6215)
  t159 = (v6581 + v6215)
  t160 = (v6637 - v6633)
  t161 = (v6595 - v6633)
  t162 = (v6611 + v6633)
  t163 = (v6645 * v6297)
  t164 = (v6653 - v6669)
  t165 = (v6661 + v6669)
  t166 = (v6689 + v6681)
  t167 = (v6701 | v6385)
  t168 = (v6673 * v6703)
  t169 = (v6691 + v6721)
  t170 = (v6733 - v3633)
  t171 = (v6743 + v6735)
  t172 = (v6773 * v6745)
  t173 = (v6918 * v6473)
  t174 = -(v6920)
  t175 = (v6910 - v6920)
  t176 = (v6934 + v6960)
  t177 = (v6950 - v6960)
  t178 = (v6972 * v6699)
  t179 = (v6980 + v6964)
  t180 = (v7074 * v6699)
  t181 = (v7082 + v7066)
  t182 = (v7254 | v7256)
  t183 = (v7265 | v7258)
  t184 = (v7258 | v7117)
  t185 = (v7288 * v7107)
  t186 = (v7318 * v7272)
  t187 = (v7324 + v7320)
  t188 = (v7326 * v7334)
  t189 = (v7117 | v7256)
  t190 = (v7363 | v7370)
  t191 = -(v7379)
  t192 = (v7415 * v6303)
  t193 = (v7355 - v7379)
  t194 = (v7427 + v7423)
  t195 = (v7435 - v7423)
  t196 = (v7459 * v6703)
  t197 = (v7461 + v7443)
  t198 = (v7372 | v6699)
  t199 = (v7498 * v7490)
  t200 = zext<?>(v7528)
  t201 = (v7531 - v7399)
  t202 = (v7541 * v7533)
  t203 = (v7529 - v7399)
  t204 = (v7399 + v7543)
  t205 = (v7547 - v7543)
  t206 = (v7533 - v7543)
  t207 = (v7555 + v7579)
  t208 = (v7571 - v7579)
  t209 = (v7591 * v6699)
  t210 = (v7599 + v7583)
  t211 = (v7624 - v7622)
  t212 = (v7626 - v7656)
  t213 = (v7670 + v7668)
  t214 = (v7672 * v6699)
  t215 = (v7690 + v7698)
  t216 = (v7802 * v7256)
  t217 = (v7792 - v7810)
  t218 = (v7822 + v7814)
  t219 = (v7814 - v7832)
  t220 = (v7846 + v7844)
  t221 = (v7848 * v6699)
  t222 = (v7876 + v7810)
  t223 = (v7884 + v7832)
  t224 = (v7892 + v7856)
  t225 = (v7908 + v7900)
  t226 = (v7910 + v6244)
  t227 = extract<63:56>(v2048)
  t228 = extract<55:48>(v2048)
  t229 = extract<47:40>(v2048)
  t230 = extract<39:32>(v2048)
  t231 = extract<31:24>(v2048)
  t232 = extract<23:16>(v2048)
  t233 = extract<15:8>(v2048)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2057)
  t284 = extract<55:48>(v2057)
  t285 = extract<47:40>(v2057)
  t286 = extract<39:32>(v2057)
  t287 = extract<31:24>(v2057)
  t288 = extract<23:16>(v2057)
  t289 = extract<15:8>(v2057)
  t290 = extract<63:56>(v2403)
  t291 = extract<55:48>(v2403)
  t292 = extract<47:40>(v2403)
  t293 = extract<39:32>(v2403)
  t294 = extract<31:24>(v2403)
  t295 = extract<23:16>(v2403)
  t296 = extract<15:8>(v2403)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = extract<63:56>(v2805)
  t312 = extract<55:48>(v2805)
  t313 = extract<47:40>(v2805)
  t314 = extract<39:32>(v2805)
  t315 = extract<31:24>(v2805)
  t316 = extract<23:16>(v2805)
  t317 = extract<15:8>(v2805)
  t318 = extract<63:56>(v2818)
  t319 = extract<55:48>(v2818)
  t320 = extract<47:40>(v2818)
  t321 = extract<39:32>(v2818)
  t322 = extract<31:24>(v2818)
  t323 = extract<23:16>(v2818)
  t324 = extract<15:8>(v2818)
  t325 = extract<63:56>(v2946)
  t326 = extract<55:48>(v2946)
  t327 = extract<47:40>(v2946)
  t328 = extract<39:32>(v2946)
  t329 = extract<31:24>(v2946)
  t330 = extract<23:16>(v2946)
  t331 = extract<15:8>(v2946)
  t332 = extract<63:56>(v2959)
  t333 = extract<55:48>(v2959)
  t334 = extract<47:40>(v2959)
  t335 = extract<39:32>(v2959)
  t336 = extract<31:24>(v2959)
  t337 = extract<23:16>(v2959)
  t338 = extract<15:8>(v2959)
  t339 = extract<63:56>(v2987)
  t340 = extract<55:48>(v2987)
  t341 = extract<47:40>(v2987)
  t342 = extract<39:32>(v2987)
  t343 = extract<31:24>(v2987)
  t344 = extract<23:16>(v2987)
  t345 = extract<15:8>(v2987)
  t346 = extract<63:56>(v3013)
  t347 = extract<55:48>(v3013)
  t348 = extract<47:40>(v3013)
  t349 = extract<39:32>(v3013)
  t350 = extract<31:24>(v3013)
  t351 = extract<23:16>(v3013)
  t352 = extract<15:8>(v3013)
  t353 = extract<63:56>(v3026)
  t354 = extract<55:48>(v3026)
  t355 = extract<47:40>(v3026)
  t356 = extract<39:32>(v3026)
  t357 = extract<31:24>(v3026)
  t358 = extract<23:16>(v3026)
  t359 = extract<15:8>(v3026)
  t360 = extract<63:56>(v3039)
  t361 = extract<55:48>(v3039)
  t362 = extract<47:40>(v3039)
  t363 = extract<39:32>(v3039)
  t364 = extract<31:24>(v3039)
  t365 = extract<23:16>(v3039)
  t366 = extract<15:8>(v3039)
  t367 = extract<63:56>(v3052)
  t368 = extract<55:48>(v3052)
  t369 = extract<47:40>(v3052)
  t370 = extract<39:32>(v3052)
  t371 = extract<31:24>(v3052)
  t372 = extract<23:16>(v3052)
  t373 = extract<15:8>(v3052)
  t374 = extract<63:56>(v3065)
  t375 = extract<55:48>(v3065)
  t376 = extract<47:40>(v3065)
  t377 = extract<39:32>(v3065)
  t378 = extract<31:24>(v3065)
  t379 = extract<23:16>(v3065)
  t380 = extract<15:8>(v3065)
  t381 = extract<63:56>(v3714)
  t382 = extract<55:48>(v3714)
  t383 = extract<47:40>(v3714)
  t384 = extract<39:32>(v3714)
  t385 = extract<31:24>(v3714)
  t386 = extract<23:16>(v3714)
  t387 = extract<15:8>(v3714)
  t388 = (extract<31:0>(v5626) & 0x1)
  t389 = extract<63:56>(v5629)
  t390 = extract<55:48>(v5629)
  t391 = extract<47:40>(v5629)
  t392 = extract<39:32>(v5629)
  t393 = extract<31:24>(v5628)
  t394 = extract<23:16>(v5628)
  t395 = extract<15:8>(v5628)
  t396 = (extract<31:0>(v6062) & 0x1)
  t397 = extract<63:56>(v6121)
  t398 = extract<55:48>(v6121)
  t399 = extract<47:40>(v6121)
  t400 = extract<39:32>(v6121)
  t401 = extract<31:24>(v6121)
  t402 = extract<23:16>(v6121)
  t403 = extract<15:8>(v6121)
  t404 = extract<63:56>(v6244)
  t405 = extract<55:48>(v6244)
  t406 = extract<47:40>(v6244)
  t407 = extract<39:32>(v6244)
  t408 = extract<31:24>(v6244)
  t409 = extract<23:16>(v6244)
  t410 = extract<15:8>(v6244)
  t411 = extract<63:56>(v6303)
  t412 = extract<55:48>(v6303)
  t413 = extract<47:40>(v6303)
  t414 = extract<39:32>(v6303)
  t415 = extract<31:24>(v6303)
  t416 = extract<23:16>(v6303)
  t417 = extract<15:8>(v6303)
  t418 = extract<63:56>(v6327)
  t419 = extract<55:48>(v6327)
  t420 = extract<47:40>(v6327)
  t421 = extract<39:32>(v6327)
  t422 = extract<31:24>(v6327)
  t423 = extract<23:16>(v6327)
  t424 = extract<15:8>(v6327)
  t425 = extract<63:56>(v6238)
  t426 = extract<55:48>(v6238)
  t427 = extract<47:40>(v6238)
  t428 = extract<39:32>(v6238)
  t429 = extract<31:24>(v6102)
  t430 = extract<23:16>(v6102)
  t431 = extract<15:8>(v6102)
  t432 = extract<63:56>(v6422)
  t433 = extract<55:48>(v6422)
  t434 = extract<47:40>(v6422)
  t435 = extract<39:32>(v6422)
  t436 = extract<31:24>(v6422)
  t437 = extract<23:16>(v6422)
  t438 = extract<15:8>(v6422)
  t439 = extract<63:56>(v6546)
  t440 = extract<55:48>(v6546)
  t441 = extract<47:40>(v6546)
  t442 = extract<39:32>(v6546)
  t443 = extract<31:24>(v6546)
  t444 = extract<23:16>(v6546)
  t445 = extract<15:8>(v6546)
  t446 = extract<63:56>(v6703)
  t447 = extract<55:48>(v6703)
  t448 = extract<47:40>(v6703)
  t449 = extract<39:32>(v6703)
  t450 = extract<31:24>(v6703)
  t451 = extract<23:16>(v6703)
  t452 = extract<15:8>(v6703)
  t453 = extract<63:56>(v6784)
  t454 = extract<55:48>(v6784)
  t455 = extract<47:40>(v6784)
  t456 = extract<39:32>(v6784)
  t457 = extract<31:24>(v6784)
  t458 = extract<23:16>(v6784)
  t459 = extract<15:8>(v6784)
  t460 = extract<63:56>(v7142)
  t461 = extract<55:48>(v7142)
  t462 = extract<47:40>(v7142)
  t463 = extract<39:32>(v7142)
  t464 = extract<31:24>(v7142)
  t465 = extract<23:16>(v7142)
  t466 = extract<15:8>(v7142)
  t467 = extract<63:56>(v7155)
  t468 = extract<55:48>(v7155)
  t469 = extract<47:40>(v7155)
  t470 = extract<39:32>(v7155)
  t471 = extract<31:24>(v7155)
  t472 = extract<23:16>(v7155)
  t473 = extract<15:8>(v7155)
  t474 = extract<63:56>(v7168)
  t475 = extract<55:48>(v7168)
  t476 = extract<47:40>(v7168)
  t477 = extract<39:32>(v7168)
  t478 = extract<31:24>(v7168)
  t479 = extract<23:16>(v7168)
  t480 = extract<15:8>(v7168)
  t481 = extract<63:56>(v6725)
  t482 = extract<55:48>(v6725)
  t483 = extract<47:40>(v6725)
  t484 = extract<39:32>(v6725)
  t485 = extract<31:24>(v6725)
  t486 = extract<23:16>(v6725)
  t487 = extract<15:8>(v6725)
  t488 = extract<63:56>(v7192)
  t489 = extract<55:48>(v7192)
  t490 = extract<47:40>(v7192)
  t491 = extract<39:32>(v7192)
  t492 = extract<31:24>(v7192)
  t493 = extract<23:16>(v7192)
  t494 = extract<15:8>(v7192)
  t495 = extract<63:56>(v6992)
  t496 = extract<55:48>(v6992)
  t497 = extract<47:40>(v6992)
  t498 = extract<39:32>(v6992)
  t499 = extract<31:24>(v6992)
  t500 = extract<23:16>(v6992)
  t501 = extract<15:8>(v6992)
  t502 = extract<63:56>(v7086)
  t503 = extract<55:48>(v7086)
  t504 = extract<47:40>(v7086)
  t505 = extract<39:32>(v7086)
  t506 = extract<31:24>(v7086)
  t507 = extract<23:16>(v7086)
  t508 = extract<15:8>(v7086)
  t509 = extract<63:56>(v7299)
  t510 = extract<55:48>(v7299)
  t511 = extract<47:40>(v7299)
  t512 = extract<39:32>(v7299)
  t513 = extract<31:24>(v7299)
  t514 = extract<23:16>(v7299)
  t515 = extract<15:8>(v7299)
  t516 = extract<63:56>(v7336)
  t517 = extract<55:48>(v7336)
  t518 = extract<47:40>(v7336)
  t519 = extract<39:32>(v7336)
  t520 = extract<31:24>(v7336)
  t521 = extract<23:16>(v7336)
  t522 = extract<15:8>(v7336)
  t523 = extract<63:56>(v7465)
  t524 = extract<55:48>(v7465)
  t525 = extract<47:40>(v7465)
  t526 = extract<39:32>(v7465)
  t527 = extract<31:24>(v7465)
  t528 = extract<23:16>(v7465)
  t529 = extract<15:8>(v7465)
  t530 = extract<63:56>(v7509)
  t531 = extract<55:48>(v7509)
  t532 = extract<47:40>(v7509)
  t533 = extract<39:32>(v7509)
  t534 = extract<31:24>(v7509)
  t535 = extract<23:16>(v7509)
  t536 = extract<15:8>(v7509)
  t537 = extract<31:0>(v7484)
  t538 = extract<63:56>(v7603)
  t539 = extract<55:48>(v7603)
  t540 = extract<47:40>(v7603)
  t541 = extract<39:32>(v7603)
  t542 = extract<31:24>(v7603)
  t543 = extract<23:16>(v7603)
  t544 = extract<15:8>(v7603)
  t545 = extract<63:56>(v7702)
  t546 = extract<55:48>(v7702)
  t547 = extract<47:40>(v7702)
  t548 = extract<39:32>(v7702)
  t549 = extract<31:24>(v7702)
  t550 = extract<23:16>(v7702)
  t551 = extract<15:8>(v7702)
  t552 = extract<7:0>(v7986)
  t553 = (0x2 * extract<7:0>(v7986))
  t554 = (0x3 * extract<7:0>(v7986))
  t555 = (0x4 * extract<7:0>(v7986))
  t556 = (0x5 * extract<7:0>(v7986))
  t557 = (0x6 * extract<7:0>(v7986))
  t558 = (0x7 * extract<7:0>(v7986))
  t559 = (0x8 * extract<7:0>(v7986))
  t560 = (0x9 * extract<7:0>(v7986))
  t561 = (0xa * extract<7:0>(v7986))
  t562 = (0xb * extract<7:0>(v7986))
  t563 = (0xc * extract<7:0>(v7986))
  t564 = (0xd * extract<7:0>(v7986))
  t565 = (0xe * extract<7:0>(v7986))
  t566 = (0xf * extract<7:0>(v7986))
  t567 = (0x10 * extract<7:0>(v7986))
  t568 = (0x11 * extract<7:0>(v7986))
  t569 = (0x12 * extract<7:0>(v7986))
  t570 = (0x13 * extract<7:0>(v7986))
  t571 = (0x14 * extract<7:0>(v7986))
  t572 = (0x15 * extract<7:0>(v7986))
  t573 = (0x16 * extract<7:0>(v7986))
  t574 = (0x17 * extract<7:0>(v7986))
  t575 = (0x18 * extract<7:0>(v7986))
  t576 = (0x19 * extract<7:0>(v7986))
  t577 = (0x1a * extract<7:0>(v7986))
  t578 = (0x1b * extract<7:0>(v7986))
  t579 = (0x1c * extract<7:0>(v7986))
  t580 = (0x1d * extract<7:0>(v7986))
  t581 = (0x1e * extract<7:0>(v7986))
  t582 = (0x1f * extract<7:0>(v7986))
  t583 = (0x20 * extract<7:0>(v7986))
  t584 = (0x21 * extract<7:0>(v7986))
  t585 = (0x22 * extract<7:0>(v7986))
  t586 = (0x23 * extract<7:0>(v7986))
  t587 = (0x24 * extract<7:0>(v7986))
  t588 = (0x25 * extract<7:0>(v7986))
  t589 = (0x26 * extract<7:0>(v7986))
  t590 = (0x27 * extract<7:0>(v7986))
  t591 = (0x28 * extract<7:0>(v7986))
  t592 = (0x29 * extract<7:0>(v7986))
  t593 = (0x2a * extract<7:0>(v7986))
  t594 = (0x2b * extract<7:0>(v7986))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14222ecc3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141fafc72: mov rbp, rsp
    rbp = v2770;

    // 0x141fafc7c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141fafc87: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141fafc90: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141fafc99: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141fafcce: mov rax, rcx
    rax = v2831;

    // 0x141fafcd4: mov rbx, rdx
    rbx = v2875;

    // 0x141fafcd7: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141fafce6: mov rsi, r15
    rsi = v2881;

    // 0x141fafce9: sub rsi, rdx
    rsi = t1;

    // 0x141fafcec: mov rcx, rsi
    rcx = v2885;

    // 0x141fafcef: sub rcx, rdi
    rcx = t2;

    // 0x141fafcfc: add r8, rcx
    r8 = t3;

    // 0x141fafd08: imul r8, rbx
    r8 = v2905;

    // 0x141fafd0c: add rdi, rdx
    rdi = t4;

    // 0x141fafd0f: add rdi, r8
    rdi = t5;

    // 0x141fafd12: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141fafd1b: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141fafd2a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141fafd36: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x141fafd3e: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141fafd4d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141fafd59: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141fafd65: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141fafd74: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141fafd83: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141fafd92: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141fafdc3: mov r8, r15
    r8 = v2881;

    // 0x141fafdc9: mov rdi, r8
    rdi = v3104;

    // 0x141fafde0: imul r10, rbx
    r10 = v3124;

    // 0x141fafe07: mov r11, r10
    r11 = v3182;

    // 0x141fafe0a: imul r11, rbx
    r11 = v3190;

    // 0x141fafe46: mov rbx, rdx
    rbx = v2879;

    // 0x141fafe49: sub rbx, r14
    rbx = t6;

    // 0x141fafe53: add rbx, r8
    rbx = t7;

    // 0x141fafe56: sub rbx, rdi
    rbx = t8;

    // 0x141fafe59: sub rbx, r11
    rbx = t9;

    // 0x141fafe66: add r8, rbx
    r8 = t10;

    // 0x141fafe69: imul r8, rcx
    r8 = v3301;

    // 0x141fafeb4: sub r10, r8
    r10 = t11;

    // 0x141fafeb7: add rdi, r8
    rdi = t12;

    // 0x141fafeba: imul r10, r13
    r10 = v3401;

    // 0x141fafebe: add rdi, r10
    rdi = t13;

    // 0x141fafee3: sub rsi, rdi
    rsi = t14;

    // 0x141fafef0: add r8, rsi
    r8 = t15;

    // 0x141fafef3: mov rsi, r8
    rsi = v3463;

    // 0x141fafef6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2877;

    // 0x141fafefa: imul rsi, rbx
    rsi = v3471;

    // 0x141faff0e: sub r9, rsi
    r9 = t16;

    // 0x141faff1b: add r10, r9
    r10 = t17;

    // 0x141faff1e: sub r8, rsi
    r8 = t18;

    // 0x141faff21: add rdi, rdx
    rdi = t19;

    // 0x141faff24: add rdi, rsi
    rdi = t20;

    // 0x141faff2b: imul r10, rcx
    r10 = v3506;

    // 0x141faff2f: sub r8, r10
    r8 = t21;

    // 0x141faff32: add rdi, r10
    rdi = t22;

    // 0x141faff35: imul r8, r13
    r8 = v3553;

    // 0x141faff39: add rdi, r8
    rdi = t23;

    // 0x141faff6b: mov r14, qword ptr [rbp - 0x20]
    r14 = v2972;

    // 0x141faff76: imul r8, r13
    r8 = v3619;

    // 0x141faffa6: add rdi, rdx
    rdi = t24;

    // 0x141faffa9: add rdi, rsi
    rdi = t25;

    // 0x141faffac: imul rdi, r13
    rdi = v3691;

    // 0x141faffb4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3013;

    // 0x141faffd6: mov rdi, rax
    rdi = v2873;

    // 0x141faffe9: imul r11, rbx
    r11 = v3757;

    // 0x141fb0003: imul rdx, rcx
    rdx = v3795;

    // 0x141fb002d: imul rsi, r13
    rsi = v3834;

    // 0x141fb0062: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3000;

    // 0x141fb0066: mov rcx, rdi
    rcx = v3917;

    // 0x141fb0077: mov rax, rcx
    rax = v3921;

    // 0x141fb007d: mov rsi, rax
    rsi = v3932;

    // 0x141fb009f: mov r8, rdx
    r8 = v3963;

    // 0x141fb00a2: imul r13, rbx
    r13 = v3909;

    // 0x141fb00a6: add rax, rsi
    rax = v3937;

    // 0x141fb00d2: mov r15, rax
    r15 = v3973;

    // 0x141fb00d9: mov r9, rax
    r9 = v3973;

    // 0x141fb0120: mov rdx, rax
    rdx = v3973;

    // 0x141fb019b: mov rax, rdi
    rax = v4350;

    // 0x141fb01bb: mov r14, qword ptr [rbp - 0x30]
    r14 = v3360;

    // 0x141fb01bf: imul rcx, r14
    rcx = v4396;

    // 0x141fb01d0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3364;

    // 0x141fb01d4: mov r8, rdx
    r8 = v4430;

    // 0x141fb01d7: xor r8, rsi
    r8 = v4428;

    // 0x141fb01de: mov rcx, r8
    rcx = v4441;

    // 0x141fb01e5: mov rdi, r8
    rdi = v4441;

    // 0x141fb01f9: mov r10, rdx
    r10 = v4430;

    // 0x141fb01fc: mov rbx, rdx
    rbx = v4430;

    // 0x141fb01ff: xor r10, r9
    r10 = v4470;

    // 0x141fb0206: mov rcx, r10
    rcx = v4483;

    // 0x141fb020d: mov rdx, r10
    rdx = v4483;

    // 0x141fb023f: mov r8, rbx
    r8 = v4474;

    // 0x141fb0242: xor r8, rdi
    r8 = v4551;

    // 0x141fb0249: mov rcx, r8
    rcx = v4562;

    // 0x141fb0250: mov r9, r8
    r9 = v4562;

    // 0x141fb027b: mov r9, rbx
    r9 = v4474;

    // 0x141fb027e: xor r9, rdi
    r9 = v4618;

    // 0x141fb0285: mov rcx, r9
    rcx = v4629;

    // 0x141fb028c: mov r10, r9
    r10 = v4629;

    // 0x141fb02c0: mov r9, rbx
    r9 = v4474;

    // 0x141fb02c3: xor r9, r8
    r9 = v4701;

    // 0x141fb02ca: mov rcx, r9
    rcx = v4712;

    // 0x141fb02d1: mov r10, r9
    r10 = v4712;

    // 0x141fb0315: mov r10, qword ptr [rbp - 0x48]
    r10 = v3000;

    // 0x141fb0319: mov rdi, r10
    rdi = v4804;

    // 0x141fb031c: xor rdi, rsi
    rdi = v4802;

    // 0x141fb0323: mov rcx, rdi
    rcx = v4815;

    // 0x141fb032a: mov rdx, rdi
    rdx = v4815;

    // 0x141fb0341: mov r9, r10
    r9 = v4804;

    // 0x141fb0344: mov r11, r10
    r11 = v4804;

    // 0x141fb0347: xor r9, r8
    r9 = v4851;

    // 0x141fb034e: mov rcx, r9
    rcx = v4864;

    // 0x141fb0355: mov rdi, r9
    rdi = v4864;

    // 0x141fb0377: mov r8, r10
    r8 = v4804;

    // 0x141fb037a: xor r8, rsi
    r8 = v4915;

    // 0x141fb0381: mov rcx, r8
    rcx = v4926;

    // 0x141fb0388: mov r9, r8
    r9 = v4926;

    // 0x141fb039f: mov r10, rcx
    r10 = v4957;

    // 0x141fb03c0: mov r8, rcx
    r8 = v4997;

    // 0x141fb03ca: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3745;

    // 0x141fb03d8: mov r15, rcx
    r15 = v5017;

    // 0x141fb03db: mov r9, qword ptr [rbp - 0x10]
    r9 = v2877;

    // 0x141fb03f0: sub rsi, rax
    rsi = v5056;

    // 0x141fb03fa: imul rsi, rdi
    rsi = v5066;

    // 0x141fb03fe: mov rcx, r10
    rcx = v4964;

    // 0x141fb0411: mov r8, r11
    r8 = v4855;

    // 0x141fb0414: xor r8, rdi
    r8 = v5089;

    // 0x141fb041b: mov rcx, r8
    rcx = v5100;

    // 0x141fb0422: mov r10, r8
    r10 = v5100;

    // 0x141fb0429: shr r10, cl
    r10 = v5115;

    // 0x141fb0433: mov r8, r9
    r8 = v5036;

    // 0x141fb0455: mov rbx, rcx
    rbx = v5183;

    // 0x141fb0466: mov r10, r11
    r10 = v4855;

    // 0x141fb0469: xor r10, r8
    r10 = v5189;

    // 0x141fb0470: mov rcx, r10
    rcx = v5200;

    // 0x141fb0477: mov r9, r10
    r9 = v5200;

    // 0x141fb049b: add rsi, rax
    rsi = v5074;

    // 0x141fb049e: mov rax, r9
    rax = v5258;

    // 0x141fb04b5: add rdx, rsi
    rdx = v5276;

    // 0x141fb04c2: mov r9, qword ptr [rbp - 0x28]
    r9 = v2946;

    // 0x141fb04c6: mov rdi, r9
    rdi = v5318;

    // 0x141fb04c9: xor rdi, rax
    rdi = t26;

    // 0x141fb04cc: imul rdi, rax
    rdi = t27;

    // 0x141fb04d0: mov rcx, rdi
    rcx = v5329;

    // 0x141fb04d3: shr rcx, 0x3c
    rcx = t28;

    // 0x141fb04d7: mov rsi, rdi
    rsi = v5329;

    // 0x141fb04da: shr rsi, 0x20
    rsi = t29;

    // 0x141fb04de: shr rsi, cl
    rsi = t30;

    // 0x141fb04e1: xor rsi, rdi
    rsi = t31;

    // 0x141fb04ee: mov r10, r9
    r10 = v5318;

    // 0x141fb04f1: xor r10, r8
    r10 = t32;

    // 0x141fb04f4: imul r10, r8
    r10 = t33;

    // 0x141fb04f8: mov rcx, r10
    rcx = v5376;

    // 0x141fb04fb: shr rcx, 0x3c
    rcx = t34;

    // 0x141fb04ff: mov rdi, r10
    rdi = v5376;

    // 0x141fb0502: shr rdi, 0x20
    rdi = t35;

    // 0x141fb0506: shr rdi, cl
    rdi = t36;

    // 0x141fb0509: imul rsi, rax
    rsi = t37;

    // 0x141fb050d: xor rdi, r10
    rdi = t38;

    // 0x141fb0510: imul rdi, r8
    rdi = t39;

    // 0x141fb0514: xor rdi, rsi
    rdi = t40;

    // 0x141fb0521: mov r8, r9
    r8 = v5318;

    // 0x141fb0524: xor r8, rax
    r8 = t41;

    // 0x141fb0527: imul r8, rax
    r8 = t42;

    // 0x141fb052b: mov rcx, r8
    rcx = v5438;

    // 0x141fb052e: shr rcx, 0x3c
    rcx = t43;

    // 0x141fb0532: mov r10, r8
    r10 = v5438;

    // 0x141fb0535: shr r10, 0x20
    r10 = t44;

    // 0x141fb0539: shr r10, cl
    r10 = t45;

    // 0x141fb0546: xor rcx, rdi
    rcx = t46;

    // 0x141fb0549: xor r10, r8
    r10 = t47;

    // 0x141fb054c: imul r10, rax
    r10 = t48;

    // 0x141fb0550: xor r10, rsi
    r10 = t49;

    // 0x141fb055d: xor rdi, r10
    rdi = t50;

    // 0x141fb0560: or rdi, rcx
    rdi = t51;

    // 0x141fb056d: mov r8, r9
    r8 = v5318;

    // 0x141fb0570: mov r11, r9
    r11 = v5318;

    // 0x141fb0573: xor r8, rax
    r8 = t52;

    // 0x141fb0576: imul r8, rax
    r8 = t53;

    // 0x141fb057a: mov rcx, r8
    rcx = v5523;

    // 0x141fb057d: shr rcx, 0x3c
    rcx = t54;

    // 0x141fb0581: mov r10, r8
    r10 = v5523;

    // 0x141fb0584: shr r10, 0x20
    r10 = t55;

    // 0x141fb0588: shr r10, cl
    r10 = t56;

    // 0x141fb058b: xor r10, r8
    r10 = t57;

    // 0x141fb058e: imul r10, rax
    r10 = t58;

    // 0x141fb0592: xor r10, rsi
    r10 = t59;

    // 0x141fb059f: xor rcx, r10
    rcx = t60;

    // 0x141fb05a2: mov r8, qword ptr [rbp - 0x18]
    r8 = v3243;

    // 0x141fb05c1: imul rax, r9
    rax = v5592;

    // 0x141fb05c5: or rcx, rdi
    rcx = t61;

    // 0x141fb05cd: sete cl
    rcx = t62;

    // 0x141fb05d0: and ecx, r8d
    rcx = t63;

    // 0x141fb05d3: mov r13, rcx
    r13 = v5629;

    // 0x141fb05e4: mov r10, r11
    r10 = v5514;

    // 0x141fb05e7: xor r10, rdi
    r10 = t64;

    // 0x141fb05ea: imul r10, rdi
    r10 = t65;

    // 0x141fb05ee: mov rcx, r10
    rcx = v5660;

    // 0x141fb05f1: shr rcx, 0x3c
    rcx = t66;

    // 0x141fb05f5: mov r8, r10
    r8 = v5660;

    // 0x141fb05f8: shr r8, 0x20
    r8 = t67;

    // 0x141fb05fc: shr r8, cl
    r8 = t68;

    // 0x141fb05ff: xor r8, r10
    r8 = t69;

    // 0x141fb0602: imul r8, rdi
    r8 = t70;

    // 0x141fb0606: xor r8, rsi
    r8 = t71;

    // 0x141fb0609: sub r8, rdx
    r8 = t72;

    // 0x141fb060c: sub r8, rax
    r8 = t73;

    // 0x141fb0619: mov r12, qword ptr [rbp - 0x90]
    r12 = v2959;

    // 0x141fb0620: mov r11, r12
    r11 = v5725;

    // 0x141fb0623: xor r11, r10
    r11 = t74;

    // 0x141fb0626: imul r11, r10
    r11 = t75;

    // 0x141fb062a: mov rcx, r11
    rcx = v5736;

    // 0x141fb062d: shr rcx, 0x3c
    rcx = t76;

    // 0x141fb0631: mov rsi, r11
    rsi = v5736;

    // 0x141fb0634: shr rsi, 0x20
    rsi = t77;

    // 0x141fb0638: shr rsi, cl
    rsi = t78;

    // 0x141fb0645: add rdi, r8
    rdi = t79;

    // 0x141fb0648: xor rsi, r11
    rsi = t80;

    // 0x141fb064b: imul rsi, r10
    rsi = t81;

    // 0x141fb0659: mov r10, r12
    r10 = v5725;

    // 0x141fb065c: xor r10, r8
    r10 = t82;

    // 0x141fb065f: imul r10, r8
    r10 = t83;

    // 0x141fb0663: mov rcx, r10
    rcx = v5797;

    // 0x141fb0666: shr rcx, 0x3c
    rcx = t84;

    // 0x141fb066a: mov r11, r10
    r11 = v5797;

    // 0x141fb066d: shr r11, 0x20
    r11 = t85;

    // 0x141fb0671: shr r11, cl
    r11 = t86;

    // 0x141fb0674: xor r11, r10
    r11 = t87;

    // 0x141fb0677: imul r11, r8
    r11 = t88;

    // 0x141fb067b: xor rsi, r11
    rsi = t89;

    // 0x141fb0688: mov r10, r12
    r10 = v5725;

    // 0x141fb068b: xor r10, r8
    r10 = t90;

    // 0x141fb068e: imul r10, r8
    r10 = t91;

    // 0x141fb0692: mov rcx, r10
    rcx = v5855;

    // 0x141fb0695: shr rcx, 0x3c
    rcx = t92;

    // 0x141fb0699: mov rbx, r10
    rbx = v5855;

    // 0x141fb069c: shr rbx, 0x20
    rbx = t93;

    // 0x141fb06a0: shr rbx, cl
    rbx = t94;

    // 0x141fb06ad: xor rcx, rsi
    rcx = t95;

    // 0x141fb06b0: xor rbx, r10
    rbx = t96;

    // 0x141fb06b3: imul rbx, r8
    rbx = t97;

    // 0x141fb06b7: xor rbx, r11
    rbx = t98;

    // 0x141fb06c4: xor rsi, rbx
    rsi = t99;

    // 0x141fb06c7: or rsi, rcx
    rsi = t100;

    // 0x141fb06d4: mov r10, r12
    r10 = v5725;

    // 0x141fb06d7: xor r10, r8
    r10 = t101;

    // 0x141fb06da: imul r10, r8
    r10 = t102;

    // 0x141fb06de: mov rcx, r10
    rcx = v5938;

    // 0x141fb06e1: shr rcx, 0x3c
    rcx = t103;

    // 0x141fb06e5: mov rbx, r10
    rbx = v5938;

    // 0x141fb06e8: shr rbx, 0x20
    rbx = t104;

    // 0x141fb06ec: shr rbx, cl
    rbx = t105;

    // 0x141fb06ef: xor rbx, r10
    rbx = t106;

    // 0x141fb06f2: imul rbx, r8
    rbx = t107;

    // 0x141fb06f6: xor rbx, r11
    rbx = t108;

    // 0x141fb0703: xor rcx, rbx
    rcx = t109;

    // 0x141fb0706: imul rdi, r13
    rdi = t110;

    // 0x141fb070a: mov r8, r14
    r8 = v4414;

    // 0x141fb0710: mov r10, r15
    r10 = v5034;

    // 0x141fb0716: lea r13, [rax + rdi]
    r13 = t111;

    // 0x141fb071a: add r13, rdx
    r13 = t112;

    // 0x141fb0727: sub r15, r13
    r15 = t113;

    // 0x141fb0732: imul r15, r9
    r15 = v6023;

    // 0x141fb0739: or rcx, rsi
    rcx = t114;

    // 0x141fb073c: sete r9b
    r9 = t115;

    // 0x141fb074a: xor r12, rbx
    r12 = t116;

    // 0x141fb074d: imul r12, rbx
    r12 = t117;

    // 0x141fb0751: mov rcx, r12
    rcx = v6073;

    // 0x141fb0754: shr rcx, 0x3c
    rcx = t118;

    // 0x141fb0758: mov rsi, r12
    rsi = v6073;

    // 0x141fb075b: shr rsi, 0x20
    rsi = t119;

    // 0x141fb075f: shr rsi, cl
    rsi = t120;

    // 0x141fb0762: and r9d, r8d
    r9 = t121;

    // 0x141fb0765: xor rsi, r12
    rsi = t122;

    // 0x141fb0768: imul rsi, rbx
    rsi = t123;

    // 0x141fb076c: xor rsi, r11
    rsi = t124;

    // 0x141fb0776: mov rcx, rsi
    rcx = v6121;

    // 0x141fb0779: sub rcx, rdx
    rcx = t125;

    // 0x141fb077c: sub rcx, rax
    rcx = t126;

    // 0x141fb077f: sub rcx, rdi
    rcx = t127;

    // 0x141fb0782: sub rcx, r15
    rcx = t128;

    // 0x141fb078f: add rax, rcx
    rax = t129;

    // 0x141fb0792: add r13, qword ptr [rbp - 0xa8]
    r13 = t130;

    // 0x141fb0799: add r13, r15
    r13 = t131;

    // 0x141fb07a6: add rcx, r13
    rcx = t132;

    // 0x141fb07a9: mov rsi, rcx
    rsi = v6201;

    // 0x141fb07b6: mov rcx, r10
    rcx = v6002;

    // 0x141fb07bf: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3364;

    // 0x141fb07c6: mov rdi, r9
    rdi = v6103;

    // 0x141fb07c9: imul rax, r9
    rax = t133;

    // 0x141fb07cd: add rsi, rax
    rsi = t134;

    // 0x141fb07d4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2913;

    // 0x141fb07d8: sub rsi, rdx
    rsi = v6263;

    // 0x141fb07db: mov r9, qword ptr [rbp - 0x20]
    r9 = v5038;

    // 0x141fb07df: imul rsi, r9
    rsi = v6265;

    // 0x141fb07e3: add rsi, rdx
    rsi = v6275;

    // 0x141fb07e6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x141fb07ea: sub rdx, rsi
    rdx = t135;

    // 0x141fb07ed: mov r12, qword ptr [rbp - 0x80]
    r12 = v5629;

    // 0x141fb07f1: mov rax, r12
    rax = v6297;

    // 0x141fb07f4: mov r14, qword ptr [rbp - 0x10]
    r14 = v5600;

    // 0x141fb07f8: or rax, r14
    rax = t136;

    // 0x141fb07fb: mov rcx, rax
    rcx = v6303;

    // 0x141fb07fe: mov r15, rax
    r15 = v6303;

    // 0x141fb0805: mov r10, qword ptr [rbp - 0x88]
    r10 = v5229;

    // 0x141fb080c: or rcx, r10
    rcx = v6310;

    // 0x141fb0813: mov rax, rdx
    rax = v6289;

    // 0x141fb0816: imul rax, rcx
    rax = t137;

    // 0x141fb081a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3013;

    // 0x141fb081e: sub rcx, rsi
    rcx = t138;

    // 0x141fb0821: add rsi, rax
    rsi = t139;

    // 0x141fb0824: sub rcx, rax
    rcx = t140;

    // 0x141fb0827: sub rdx, rax
    rdx = t141;

    // 0x141fb082a: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6031;

    // 0x141fb082e: imul rcx, rbx
    rcx = v6369;

    // 0x141fb0832: add rsi, rcx
    rsi = t142;

    // 0x141fb0835: sub rdx, rcx
    rdx = t143;

    // 0x141fb0838: imul rdx, rdi
    rdx = t144;

    // 0x141fb0843: add rdx, rsi
    rdx = t145;

    // 0x141fb084a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2818;

    // 0x141fb084e: mov r8, qword ptr [rbp - 0x98]
    r8 = v3583;

    // 0x141fb0855: sub rdx, r8
    rdx = v6441;

    // 0x141fb0858: or r10, r9
    r10 = v6273;

    // 0x141fb085b: mov rsi, r10
    rsi = v6453;

    // 0x141fb0862: or rsi, r15
    rsi = t146;

    // 0x141fb0865: mov rax, rsi
    rax = v6473;

    // 0x141fb0868: imul rax, rdx
    rax = t147;

    // 0x141fb086c: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3653;

    // 0x141fb0873: mov rcx, r13
    rcx = v6486;

    // 0x141fb0876: sub rcx, r8
    rcx = v6488;

    // 0x141fb0879: sub rcx, rax
    rcx = t148;

    // 0x141fb087c: sub rdx, rax
    rdx = t149;

    // 0x141fb087f: add rax, r8
    rax = v6482;

    // 0x141fb0882: imul rcx, rbx
    rcx = v6498;

    // 0x141fb0886: add rax, rcx
    rax = t150;

    // 0x141fb0889: sub rdx, rcx
    rdx = t151;

    // 0x141fb088c: imul rdx, rdi
    rdx = t152;

    // 0x141fb0890: add rdx, rax
    rdx = t153;

    // 0x141fb0897: mov rax, qword ptr [rbp - 0x28]
    rax = v2946;

    // 0x141fb089b: sub rax, r11
    rax = t154;

    // 0x141fb08a8: lea r15, [rax + rcx]
    r15 = t155;

    // 0x141fb08ac: mov rdx, rax
    rdx = v6567;

    // 0x141fb08af: imul r15, r10
    r15 = v6577;

    // 0x141fb08b3: sub rcx, r15
    rcx = t156;

    // 0x141fb08b6: mov rax, rcx
    rax = v6585;

    // 0x141fb08b9: add rcx, rdx
    rcx = t157;

    // 0x141fb08bc: sub rax, r11
    rax = t158;

    // 0x141fb08bf: add r15, r11
    r15 = t159;

    // 0x141fb08d0: add rdi, rax
    rdi = v6603;

    // 0x141fb08d3: imul rdi, r14
    rdi = v6625;

    // 0x141fb08d7: add rax, r8
    rax = v6603;

    // 0x141fb08da: sub rax, rdi
    rax = t160;

    // 0x141fb08dd: sub rcx, rdi
    rcx = t161;

    // 0x141fb08e0: add r15, rdi
    r15 = t162;

    // 0x141fb08e3: imul rax, r12
    rax = t163;

    // 0x141fb08e7: sub rcx, rax
    rcx = t164;

    // 0x141fb08ea: add r15, rax
    r15 = t165;

    // 0x141fb08f7: add r9, r15
    r9 = t166;

    // 0x141fb08fa: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6238;

    // 0x141fb0901: mov rax, r15
    rax = v6699;

    // 0x141fb0904: or rax, rbx
    rax = t167;

    // 0x141fb090b: imul rcx, rax
    rcx = t168;

    // 0x141fb090f: add r9, rcx
    r9 = t169;

    // 0x141fb0912: mov rax, qword ptr [rbp - 0x90]
    rax = v2959;

    // 0x141fb0919: sub rax, qword ptr [rbp - 0xf0]
    rax = t170;

    // 0x141fb092a: add r14, rax
    r14 = t171;

    // 0x141fb0938: mov rax, qword ptr [rbp - 0x58]
    rax = v3330;

    // 0x141fb093c: or rax, rbx
    rax = v6757;

    // 0x141fb093f: or rax, r15
    rax = v6699;

    // 0x141fb0942: imul rax, r14
    rax = t172;

    // 0x141fb0946: add rax, r13
    rax = v6780;

    // 0x141fb094d: mov r10, r13
    r10 = v6486;

    // 0x141fb0950: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3364;

    // 0x141fb0954: mov r14, rdi
    r14 = v6805;

    // 0x141fb0975: and rcx, r8
    rcx = v6829;

    // 0x141fb0992: or rax, rdi
    rax = v6863;

    // 0x141fb0995: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2987;

    // 0x141fb099c: sub rdx, rax
    rdx = v6908;

    // 0x141fb099f: mov rcx, rdx
    rcx = v6910;

    // 0x141fb09a2: imul rcx, rsi
    rcx = t173;

    // 0x141fb09a6: mov rdi, r10
    rdi = v6803;

    // 0x141fb09a9: sub rdi, rax
    rdi = v6924;

    // 0x141fb09ac: add rax, rcx
    rax = v6920;

    // 0x141fb09af: sub rdi, rcx
    rdi = t174;

    // 0x141fb09b2: sub rdx, rcx
    rdx = t175;

    // 0x141fb09b5: mov r10, qword ptr [rbp - 0x78]
    r10 = v6031;

    // 0x141fb09b9: imul rdi, r10
    rdi = v6942;

    // 0x141fb09bd: add rax, rdi
    rax = t176;

    // 0x141fb09c0: sub rdx, rdi
    rdx = t177;

    // 0x141fb09c3: imul rdx, r15
    rdx = t178;

    // 0x141fb09c7: add rdx, rax
    rdx = t179;

    // 0x141fb09ca: mov rdi, rdx
    rdi = v6984;

    // 0x141fb09db: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3000;

    // 0x141fb09f1: mov r14, rsi
    r14 = v7004;

    // 0x141fb09f8: add r14, rcx
    r14 = v7000;

    // 0x141fb0a07: add rax, rsi
    rax = v7024;

    // 0x141fb0a0a: add rax, qword ptr [rbp - 0xe0]
    rax = v4350;

    // 0x141fb0a15: add r13, rsi
    r13 = v7024;

    // 0x141fb0a18: imul rax, r10
    rax = v7042;

    // 0x141fb0a1c: add r14, rax
    r14 = v7062;

    // 0x141fb0a22: imul r13, r15
    r13 = t180;

    // 0x141fb0a26: add r13, r14
    r13 = t181;

    // 0x141fb0a29: mov rax, qword ptr [rbp - 0xc0]
    rax = v5165;

    // 0x141fb0a3a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3013;

    // 0x141fb0a3e: sub rsi, r14
    rsi = v7105;

    // 0x141fb0a41: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5600;

    // 0x141fb0a45: or rdx, r10
    rdx = v7115;

    // 0x141fb0a55: mov rax, qword ptr [rbp - 0xf8]
    rax = v2673;

    // 0x141fb0a5c: mov r8, qword ptr [rbp - 0x18]
    r8 = v6244;

    // 0x141fb0a63: mov r8, qword ptr [rbp - 0x60]
    r8 = v6422;

    // 0x141fb0a6b: mov r8, qword ptr [rbp - 0x70]
    r8 = v6546;

    // 0x141fb0a77: mov r8, qword ptr [rbp - 0x58]
    r8 = v6784;

    // 0x141fb0a90: mov r13, rax
    r13 = v7140;

    // 0x141fb0a9b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3213;

    // 0x141fb0aa2: or rdi, rbx
    rdi = v6757;

    // 0x141fb0aa5: mov rcx, r15
    rcx = v6699;

    // 0x141fb0aa8: mov r9, qword ptr [rbp - 0x80]
    r9 = v5629;

    // 0x141fb0aac: or rcx, r9
    rcx = t182;

    // 0x141fb0aaf: or rdi, r10
    rdi = v6958;

    // 0x141fb0ab2: or rdi, rcx
    rdi = t183;

    // 0x141fb0ab5: or rcx, rdx
    rcx = t184;

    // 0x141fb0abb: or rcx, rax
    rcx = v7279;

    // 0x141fb0abe: imul rcx, rsi
    rcx = t185;

    // 0x141fb0ac2: add rcx, r14
    rcx = v7295;

    // 0x141fb0ad6: imul rax, rdi
    rax = t186;

    // 0x141fb0ae4: add rcx, rax
    rcx = t187;

    // 0x141fb0ae7: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3026;

    // 0x141fb0aee: imul rcx, rdi
    rcx = t188;

    // 0x141fb0af9: mov r8, qword ptr [rbp - 0x120]
    r8 = v3039;

    // 0x141fb0b00: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3583;

    // 0x141fb0b07: sub r8, rsi
    r8 = v7351;

    // 0x141fb0b0a: or rdx, r9
    rdx = t189;

    // 0x141fb0b0d: mov rax, qword ptr [rbp - 0x30]
    rax = v6453;

    // 0x141fb0b11: or rdx, rax
    rdx = t190;

    // 0x141fb0b14: imul rax, r8
    rax = v7355;

    // 0x141fb0b18: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3431;

    // 0x141fb0b1f: sub rdi, rcx
    rdi = v7334;

    // 0x141fb0b22: mov r11, qword ptr [rbp - 0x20]
    r11 = v5038;

    // 0x141fb0b26: imul rdi, r11
    rdi = v7385;

    // 0x141fb0b2a: add rdi, rcx
    rdi = v7395;

    // 0x141fb0b2d: sub rcx, rsi
    rcx = v7383;

    // 0x141fb0b30: sub rcx, rax
    rcx = t191;

    // 0x141fb0b33: imul rcx, qword ptr [rbp - 0x38]
    rcx = t192;

    // 0x141fb0b38: add rsi, rax
    rsi = v7379;

    // 0x141fb0b3b: sub r8, rax
    r8 = t193;

    // 0x141fb0b3e: add rsi, rcx
    rsi = t194;

    // 0x141fb0b41: sub r8, rcx
    r8 = t195;

    // 0x141fb0b44: mov rax, r8
    rax = v7451;

    // 0x141fb0b47: imul rax, qword ptr [rbp - 0x28]
    rax = t196;

    // 0x141fb0b4c: add rax, rsi
    rax = t197;

    // 0x141fb0b56: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3052;

    // 0x141fb0b5d: mov rax, rcx
    rax = v7484;

    // 0x141fb0b60: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3080;

    // 0x141fb0b67: sub rax, rsi
    rax = v7486;

    // 0x141fb0b6a: or rdx, r15
    rdx = t198;

    // 0x141fb0b6d: imul rdx, rax
    rdx = t199;

    // 0x141fb0b71: add rdx, rsi
    rdx = v7505;

    // 0x141fb0b7b: mov eax, ecx
    rax = t200;

    // 0x141fb0b7d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3065;

    // 0x141fb0b84: sub rcx, rdi
    rcx = t201;

    // 0x141fb0b87: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6327;

    // 0x141fb0b8b: imul rdx, rcx
    rdx = t202;

    // 0x141fb0b8f: sub rax, rdi
    rax = t203;

    // 0x141fb0b92: add rdi, rdx
    rdi = t204;

    // 0x141fb0b95: sub rax, rdx
    rax = t205;

    // 0x141fb0b98: sub rcx, rdx
    rcx = t206;

    // 0x141fb0b9b: imul rax, r10
    rax = v7563;

    // 0x141fb0b9f: add rdi, rax
    rdi = t207;

    // 0x141fb0ba2: sub rcx, rax
    rcx = t208;

    // 0x141fb0ba5: imul rcx, r15
    rcx = t209;

    // 0x141fb0ba9: add rcx, rdi
    rcx = t210;

    // 0x141fb0bb3: mov rax, qword ptr [rbp - 0xd8]
    rax = v5258;

    // 0x141fb0bba: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6121;

    // 0x141fb0bc1: sub rdx, rax
    rdx = t211;

    // 0x141fb0bc4: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2792;

    // 0x141fb0bdb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5600;

    // 0x141fb0bdf: imul rcx, rdi
    rcx = v7646;

    // 0x141fb0be3: sub rdx, rcx
    rdx = t212;

    // 0x141fb0be6: mov r8, rdx
    r8 = v7660;

    // 0x141fb0bf3: add rdx, r8
    rdx = t213;

    // 0x141fb0c06: imul rdx, r15
    rdx = t214;

    // 0x141fb0c0a: add rax, rdx
    rax = t215;

    // 0x141fb0c32: mov r8, r11
    r8 = v7393;

    // 0x141fb0c35: imul rax, r11
    rax = v7742;

    // 0x141fb0c43: imul r8, rcx
    r8 = v7750;

    // 0x141fb0c5c: sub r8, rcx
    r8 = v7752;

    // 0x141fb0c6c: imul rdx, rdi
    rdx = v7780;

    // 0x141fb0c80: imul rsi, r9
    rsi = t216;

    // 0x141fb0c84: sub r8, rsi
    r8 = t217;

    // 0x141fb0c91: add rdi, r8
    rdi = t218;

    // 0x141fb0c94: imul rdi, r10
    rdi = v7824;

    // 0x141fb0c98: sub r8, rdi
    r8 = t219;

    // 0x141fb0c9b: mov r9, r8
    r9 = v7836;

    // 0x141fb0ca8: add r8, r9
    r8 = t220;

    // 0x141fb0cab: imul r8, r15
    r8 = t221;

    // 0x141fb0cb6: add rax, rcx
    rax = v7860;

    // 0x141fb0cbc: add rax, rsi
    rax = t222;

    // 0x141fb0cbf: add rax, rdi
    rax = t223;

    // 0x141fb0cc2: add rax, r8
    rax = t224;

    // 0x141fb0ccf: add rcx, rax
    rcx = t225;

    // 0x141fb0cd2: add rcx, qword ptr [rbp - 0x18]
    rcx = t226;

    // 0x141fb0cd6: mov r12, r13
    r12 = v7227;

    // 0x141fb0ce0: pop rbp
    rbp = v2057;

    // 0x1404145f2: mov rsp, r12
    rsp = v7926;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7155;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7168;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6725;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7192;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6992;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7086;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7299;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7336;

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
    rbx = v7465;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7509;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7603;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140414602: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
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
    *(uint8_t*)0x7fff001fee77 = t234;
    *(uint8_t*)0x7fff001fee76 = t235;
    *(uint8_t*)0x7fff001fee75 = t236;
    *(uint8_t*)0x7fff001fee74 = t237;
    *(uint8_t*)0x7fff001fee73 = t238;
    *(uint8_t*)0x7fff001fee72 = t239;
    *(uint8_t*)0x7fff001fee71 = t240;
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
    *(uint8_t*)0x7fff001fee97 = t241;
    *(uint8_t*)0x7fff001fee96 = t242;
    *(uint8_t*)0x7fff001fee95 = t243;
    *(uint8_t*)0x7fff001fee94 = t244;
    *(uint8_t*)0x7fff001fee93 = t245;
    *(uint8_t*)0x7fff001fee92 = t246;
    *(uint8_t*)0x7fff001fee91 = t247;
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
    *(uint8_t*)0x7fff001feecf = t248;
    *(uint8_t*)0x7fff001feece = t249;
    *(uint8_t*)0x7fff001feecd = t250;
    *(uint8_t*)0x7fff001feecc = t251;
    *(uint8_t*)0x7fff001feecb = t252;
    *(uint8_t*)0x7fff001feeca = t253;
    *(uint8_t*)0x7fff001feec9 = t254;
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
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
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
    *(uint8_t*)0x7fff001fef2f = t262;
    *(uint8_t*)0x7fff001fef2e = t263;
    *(uint8_t*)0x7fff001fef2d = t264;
    *(uint8_t*)0x7fff001fef2c = t265;
    *(uint8_t*)0x7fff001fef2b = t266;
    *(uint8_t*)0x7fff001fef2a = t267;
    *(uint8_t*)0x7fff001fef29 = t268;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t269;
    *(uint8_t*)0x7fff001fef3e = t270;
    *(uint8_t*)0x7fff001fef3d = t271;
    *(uint8_t*)0x7fff001fef3c = t272;
    *(uint8_t*)0x7fff001fef3b = t273;
    *(uint8_t*)0x7fff001fef3a = t274;
    *(uint8_t*)0x7fff001fef39 = t275;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t276;
    *(uint8_t*)0x7fff001fef46 = t277;
    *(uint8_t*)0x7fff001fef45 = t278;
    *(uint8_t*)0x7fff001fef44 = t279;
    *(uint8_t*)0x7fff001fef43 = t280;
    *(uint8_t*)0x7fff001fef42 = t281;
    *(uint8_t*)0x7fff001fef41 = t282;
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
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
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
    *(uint8_t*)0x7fff001fef97 = t290;
    *(uint8_t*)0x7fff001fef96 = t291;
    *(uint8_t*)0x7fff001fef95 = t292;
    *(uint8_t*)0x7fff001fef94 = t293;
    *(uint8_t*)0x7fff001fef93 = t294;
    *(uint8_t*)0x7fff001fef92 = t295;
    *(uint8_t*)0x7fff001fef91 = t296;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t297;
    *(uint8_t*)0x7fff001fef9e = t298;
    *(uint8_t*)0x7fff001fef9d = t299;
    *(uint8_t*)0x7fff001fef9c = t300;
    *(uint8_t*)0x7fff001fef9b = t301;
    *(uint8_t*)0x7fff001fef9a = t302;
    *(uint8_t*)0x7fff001fef99 = t303;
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
    *(uint8_t*)0x7fff001fefb7 = t304;
    *(uint8_t*)0x7fff001fefb6 = t305;
    *(uint8_t*)0x7fff001fefb5 = t306;
    *(uint8_t*)0x7fff001fefb4 = t307;
    *(uint8_t*)0x7fff001fefb3 = t308;
    *(uint8_t*)0x7fff001fefb2 = t309;
    *(uint8_t*)0x7fff001fefb1 = t310;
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

    // 0x140456c44: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14222ecd4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14222ece5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141fafc71: push rbp
    *(uint8_t*)0x7fff001fee37 = t283;
    *(uint8_t*)0x7fff001fee36 = t284;
    *(uint8_t*)0x7fff001fee35 = t285;
    *(uint8_t*)0x7fff001fee34 = t286;
    *(uint8_t*)0x7fff001fee33 = t287;
    *(uint8_t*)0x7fff001fee32 = t288;
    *(uint8_t*)0x7fff001fee31 = t289;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141fafc80: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xf9;
    *(uint8_t*)0x7fff001fed8e = 0x96;
    *(uint8_t*)0x7fff001fed8d = 0xaa;
    *(uint8_t*)0x7fff001fed8c = 0x64;
    *(uint8_t*)0x7fff001fed8b = 0x6;
    *(uint8_t*)0x7fff001fed8a = 0xba;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x141fafc8c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t311;
    *(uint8_t*)0x7fff001fedd6 = t312;
    *(uint8_t*)0x7fff001fedd5 = t313;
    *(uint8_t*)0x7fff001fedd4 = t314;
    *(uint8_t*)0x7fff001fedd3 = t315;
    *(uint8_t*)0x7fff001fedd2 = t316;
    *(uint8_t*)0x7fff001fedd1 = t317;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141fafc95: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t318;
    *(uint8_t*)0x7fff001fedc6 = t319;
    *(uint8_t*)0x7fff001fedc5 = t320;
    *(uint8_t*)0x7fff001fedc4 = t321;
    *(uint8_t*)0x7fff001fedc3 = t322;
    *(uint8_t*)0x7fff001fedc2 = t323;
    *(uint8_t*)0x7fff001fedc1 = t324;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x141fafcb8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x751d3bfb3f4e5d97;

    // 0x141fafcbb: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141fafccb: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x751d3bfb3f4e5d98;

    // 0x141fafd04: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2913;

    // 0x141fafd17: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t325;
    *(uint8_t*)0x7fff001fee0e = t326;
    *(uint8_t*)0x7fff001fee0d = t327;
    *(uint8_t*)0x7fff001fee0c = t328;
    *(uint8_t*)0x7fff001fee0b = t329;
    *(uint8_t*)0x7fff001fee0a = t330;
    *(uint8_t*)0x7fff001fee09 = t331;
    *(uint64_t*)0x7fff001fee08 = v2946;

    // 0x141fafd23: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t332;
    *(uint8_t*)0x7fff001feda6 = t333;
    *(uint8_t*)0x7fff001feda5 = t334;
    *(uint8_t*)0x7fff001feda4 = t335;
    *(uint8_t*)0x7fff001feda3 = t336;
    *(uint8_t*)0x7fff001feda2 = t337;
    *(uint8_t*)0x7fff001feda1 = t338;
    *(uint64_t*)0x7fff001feda0 = v2959;

    // 0x141fafd32: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2972;

    // 0x141fafd46: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t339;
    *(uint8_t*)0x7fff001fed36 = t340;
    *(uint8_t*)0x7fff001fed35 = t341;
    *(uint8_t*)0x7fff001fed34 = t342;
    *(uint8_t*)0x7fff001fed33 = t343;
    *(uint8_t*)0x7fff001fed32 = t344;
    *(uint8_t*)0x7fff001fed31 = t345;
    *(uint64_t*)0x7fff001fed30 = v2987;

    // 0x141fafd55: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3000;

    // 0x141fafd61: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t346;
    *(uint8_t*)0x7fff001fedce = t347;
    *(uint8_t*)0x7fff001fedcd = t348;
    *(uint8_t*)0x7fff001fedcc = t349;
    *(uint8_t*)0x7fff001fedcb = t350;
    *(uint8_t*)0x7fff001fedca = t351;
    *(uint8_t*)0x7fff001fedc9 = t352;
    *(uint64_t*)0x7fff001fedc8 = v3013;

    // 0x141fafd6d: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t353;
    *(uint8_t*)0x7fff001fed1e = t354;
    *(uint8_t*)0x7fff001fed1d = t355;
    *(uint8_t*)0x7fff001fed1c = t356;
    *(uint8_t*)0x7fff001fed1b = t357;
    *(uint8_t*)0x7fff001fed1a = t358;
    *(uint8_t*)0x7fff001fed19 = t359;
    *(uint64_t*)0x7fff001fed18 = v3026;

    // 0x141fafd7c: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t360;
    *(uint8_t*)0x7fff001fed16 = t361;
    *(uint8_t*)0x7fff001fed15 = t362;
    *(uint8_t*)0x7fff001fed14 = t363;
    *(uint8_t*)0x7fff001fed13 = t364;
    *(uint8_t*)0x7fff001fed12 = t365;
    *(uint8_t*)0x7fff001fed11 = t366;
    *(uint64_t*)0x7fff001fed10 = v3039;

    // 0x141fafd8b: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t367;
    *(uint8_t*)0x7fff001fed06 = t368;
    *(uint8_t*)0x7fff001fed05 = t369;
    *(uint8_t*)0x7fff001fed04 = t370;
    *(uint8_t*)0x7fff001fed03 = t371;
    *(uint8_t*)0x7fff001fed02 = t372;
    *(uint8_t*)0x7fff001fed01 = t373;
    *(uint64_t*)0x7fff001fed00 = v3052;

    // 0x141fafd9a: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t374;
    *(uint8_t*)0x7fff001fecfe = t375;
    *(uint8_t*)0x7fff001fecfd = t376;
    *(uint8_t*)0x7fff001fecfc = t377;
    *(uint8_t*)0x7fff001fecfb = t378;
    *(uint8_t*)0x7fff001fecfa = t379;
    *(uint8_t*)0x7fff001fecf9 = t380;
    *(uint64_t*)0x7fff001fecf8 = v3065;

    // 0x141fafdaf: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3080;

    // 0x141fafddc: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x141fafe1a: cmp rax, r8
    *(bytes<0>*)<sym> = 0x5d3f6af5f1959dcd;

    // 0x141fafe20: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3213;

    // 0x141fafe33: cmp rax, r8
    *(bytes<0>*)<sym> = 0x5d3f6af5f1959dce;

    // 0x141fafe4c: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2985;

    // 0x141fafe7a: cmp rax, rbx
    *(bytes<0>*)<sym> = 0x17b113bf567aa91b;

    // 0x141fafe81: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3330;

    // 0x141fafe92: cmp rax, rbx
    *(bytes<0>*)<sym> = 0x17b113bf567aa91c;

    // 0x141fafea7: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3364;

    // 0x141fafecf: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3431;

    // 0x141faff27: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3243;

    // 0x141faff4a: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3583;

    // 0x141faff87: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xa3;
    *(uint8_t*)0x7fff001fed46 = 0xa7;
    *(uint8_t*)0x7fff001fed45 = 0x22;
    *(uint8_t*)0x7fff001fed44 = 0x74;
    *(uint8_t*)0x7fff001fed43 = 0x6c;
    *(uint8_t*)0x7fff001fed42 = 0x8a;
    *(uint8_t*)0x7fff001fed41 = 0xeb;
    *(uint64_t*)0x7fff001fed40 = v3633;

    // 0x141faff9b: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3653;

    // 0x141faffa2: mov qword ptr [r8 + r15], r9
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3653;

    // 0x141faffb0: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3360;

    // 0x141faffb8: mov qword ptr [rdi + r15], rdx
    *(uint8_t*)0x27 = t381;
    *(uint8_t*)0x26 = t382;
    *(uint8_t*)0x25 = t383;
    *(uint8_t*)0x24 = t384;
    *(uint8_t*)0x23 = t385;
    *(uint8_t*)0x22 = t386;
    *(uint8_t*)0x21 = t387;
    *(uint64_t*)0x20 = v3714;

    // 0x141fb003e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3745;

    // 0x141fb00e9: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb00ee: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x141fb00f8: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb0139: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb013f: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb0153: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb0160: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb018a: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xc7;
    *(uint8_t*)0x7fff001fed56 = 0x76;
    *(uint8_t*)0x7fff001fed55 = 0xea;
    *(uint8_t*)0x7fff001fed54 = 0x95;
    *(uint8_t*)0x7fff001fed53 = 0x33;
    *(uint8_t*)0x7fff001fed52 = 0xc5;
    *(uint8_t*)0x7fff001fed51 = 0xc3;
    *(uint64_t*)0x7fff001fed50 = v4350;

    // 0x141fb02e5: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff00f = 0xc7;
    *(uint8_t*)0x7fff001ff00e = 0x76;
    *(uint8_t*)0x7fff001ff00d = 0xea;
    *(uint8_t*)0x7fff001ff00c = 0x95;
    *(uint8_t*)0x7fff001ff00b = 0x33;
    *(uint8_t*)0x7fff001ff00a = 0xc5;
    *(uint8_t*)0x7fff001ff009 = 0xc3;
    *(uint64_t*)0x7fff001ff008 = v4420;

    // 0x141fb02ff: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x923c40634f59fb8e;

    // 0x141fb03a2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x53;
    *(uint8_t*)0x7fff001fed6e = 0x58;
    *(uint8_t*)0x7fff001fed6d = 0x68;
    *(uint8_t*)0x7fff001fed6c = 0x6a;
    *(uint8_t*)0x7fff001fed6b = 0x18;
    *(uint8_t*)0x7fff001fed6a = 0xab;
    *(uint8_t*)0x7fff001fed69 = 0x82;
    *(uint64_t*)0x7fff001fed68 = v4957;

    // 0x141fb03c3: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x8d;
    *(uint8_t*)0x7fff001fed66 = 0x67;
    *(uint8_t*)0x7fff001fed65 = 0xd3;
    *(uint8_t*)0x7fff001fed64 = 0xe3;
    *(uint8_t*)0x7fff001fed63 = 0x82;
    *(uint8_t*)0x7fff001fed62 = 0x4b;
    *(uint8_t*)0x7fff001fed61 = 0x7d;
    *(uint64_t*)0x7fff001fed60 = v4997;

    // 0x141fb03d3: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x4e;

    // 0x141fb03e2: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5038;

    // 0x141fb044b: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xf9;
    *(uint8_t*)0x7fff001fed76 = 0x5c;
    *(uint8_t*)0x7fff001fed75 = 0x23;
    *(uint8_t*)0x7fff001fed74 = 0xe1;
    *(uint8_t*)0x7fff001fed73 = 0xce;
    *(uint8_t*)0x7fff001fed72 = 0x7a;
    *(uint8_t*)0x7fff001fed71 = 0xae;
    *(uint64_t*)0x7fff001fed70 = v5165;

    // 0x141fb0483: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5229;

    // 0x141fb0494: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x40;
    *(uint8_t*)0x7fff001fed5e = 0x6f;
    *(uint8_t*)0x7fff001fed5d = 0xe8;
    *(uint8_t*)0x7fff001fed5c = 0x91;
    *(uint8_t*)0x7fff001fed5b = 0x15;
    *(uint8_t*)0x7fff001fed5a = 0xaf;
    *(uint8_t*)0x7fff001fed59 = 0x8d;
    *(uint64_t*)0x7fff001fed58 = v5258;

    // 0x141fb05bd: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5600;

    // 0x141fb05d0: and ecx, r8d
    *(bytes<0>*)<sym> = t388;

    // 0x141fb05d6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t389;
    *(uint8_t*)0x7fff001fedb6 = t390;
    *(uint8_t*)0x7fff001fedb5 = t391;
    *(uint8_t*)0x7fff001fedb4 = t392;
    *(uint8_t*)0x7fff001fedb3 = t393;
    *(uint8_t*)0x7fff001fedb2 = t394;
    *(uint8_t*)0x7fff001fedb1 = t395;
    *(uint64_t*)0x7fff001fedb0 = v5629;

    // 0x141fb072e: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6031;

    // 0x141fb0762: and r9d, r8d
    *(bytes<0>*)<sym> = t396;

    // 0x141fb076f: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t397;
    *(uint8_t*)0x7fff001fed7e = t398;
    *(uint8_t*)0x7fff001fed7d = t399;
    *(uint8_t*)0x7fff001fed7c = t400;
    *(uint8_t*)0x7fff001fed7b = t401;
    *(uint8_t*)0x7fff001fed7a = t402;
    *(uint8_t*)0x7fff001fed79 = t403;
    *(uint64_t*)0x7fff001fed78 = v6121;

    // 0x141fb07d0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t404;
    *(uint8_t*)0x7fff001fee1e = t405;
    *(uint8_t*)0x7fff001fee1d = t406;
    *(uint8_t*)0x7fff001fee1c = t407;
    *(uint8_t*)0x7fff001fee1b = t408;
    *(uint8_t*)0x7fff001fee1a = t409;
    *(uint8_t*)0x7fff001fee19 = t410;
    *(uint64_t*)0x7fff001fee18 = v6244;

    // 0x141fb0801: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t411;
    *(uint8_t*)0x7fff001fedfe = t412;
    *(uint8_t*)0x7fff001fedfd = t413;
    *(uint8_t*)0x7fff001fedfc = t414;
    *(uint8_t*)0x7fff001fedfb = t415;
    *(uint8_t*)0x7fff001fedfa = t416;
    *(uint8_t*)0x7fff001fedf9 = t417;
    *(uint64_t*)0x7fff001fedf8 = v6303;

    // 0x141fb080f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t418;
    *(uint8_t*)0x7fff001fedf6 = t419;
    *(uint8_t*)0x7fff001fedf5 = t420;
    *(uint8_t*)0x7fff001fedf4 = t421;
    *(uint8_t*)0x7fff001fedf3 = t422;
    *(uint8_t*)0x7fff001fedf2 = t423;
    *(uint8_t*)0x7fff001fedf1 = t424;
    *(uint64_t*)0x7fff001fedf0 = v6327;

    // 0x141fb083c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t425;
    *(uint8_t*)0x7fff001fed86 = t426;
    *(uint8_t*)0x7fff001fed85 = t427;
    *(uint8_t*)0x7fff001fed84 = t428;
    *(uint8_t*)0x7fff001fed83 = t429;
    *(uint8_t*)0x7fff001fed82 = t430;
    *(uint8_t*)0x7fff001fed81 = t431;
    *(uint64_t*)0x7fff001fed80 = v6238;

    // 0x141fb0846: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t432;
    *(uint8_t*)0x7fff001fedd6 = t433;
    *(uint8_t*)0x7fff001fedd5 = t434;
    *(uint8_t*)0x7fff001fedd4 = t435;
    *(uint8_t*)0x7fff001fedd3 = t436;
    *(uint8_t*)0x7fff001fedd2 = t437;
    *(uint8_t*)0x7fff001fedd1 = t438;
    *(uint64_t*)0x7fff001fedd0 = v6422;

    // 0x141fb085e: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6453;

    // 0x141fb0893: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t439;
    *(uint8_t*)0x7fff001fedc6 = t440;
    *(uint8_t*)0x7fff001fedc5 = t441;
    *(uint8_t*)0x7fff001fedc4 = t442;
    *(uint8_t*)0x7fff001fedc3 = t443;
    *(uint8_t*)0x7fff001fedc2 = t444;
    *(uint8_t*)0x7fff001fedc1 = t445;
    *(uint64_t*)0x7fff001fedc0 = v6546;

    // 0x141fb0907: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t446;
    *(uint8_t*)0x7fff001fee0e = t447;
    *(uint8_t*)0x7fff001fee0d = t448;
    *(uint8_t*)0x7fff001fee0c = t449;
    *(uint8_t*)0x7fff001fee0b = t450;
    *(uint8_t*)0x7fff001fee0a = t451;
    *(uint8_t*)0x7fff001fee09 = t452;
    *(uint64_t*)0x7fff001fee08 = v6703;

    // 0x141fb0949: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t453;
    *(uint8_t*)0x7fff001fedde = t454;
    *(uint8_t*)0x7fff001feddd = t455;
    *(uint8_t*)0x7fff001feddc = t456;
    *(uint8_t*)0x7fff001feddb = t457;
    *(uint8_t*)0x7fff001fedda = t458;
    *(uint8_t*)0x7fff001fedd9 = t459;
    *(uint64_t*)0x7fff001fedd8 = v6784;

    // 0x141fb097a: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb0986: cmp rcx, rdi
    *(bytes<0>*)<sym> = v6831;

    // 0x141fb0a60: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t460;
    *(uint8_t*)0x7fff001fee46 = t461;
    *(uint8_t*)0x7fff001fee45 = t462;
    *(uint8_t*)0x7fff001fee44 = t463;
    *(uint8_t*)0x7fff001fee43 = t464;
    *(uint8_t*)0x7fff001fee42 = t465;
    *(uint8_t*)0x7fff001fee41 = t466;
    *(uint64_t*)0x7fff001fee40 = v7142;

    // 0x141fb0a67: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = t467;
    *(uint8_t*)0x7fff001fee4e = t468;
    *(uint8_t*)0x7fff001fee4d = t469;
    *(uint8_t*)0x7fff001fee4c = t470;
    *(uint8_t*)0x7fff001fee4b = t471;
    *(uint8_t*)0x7fff001fee4a = t472;
    *(uint8_t*)0x7fff001fee49 = t473;
    *(uint64_t*)0x7fff001fee48 = v7155;

    // 0x141fb0a6f: mov qword ptr [rax + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t474;
    *(uint8_t*)0x7fff001fee76 = t475;
    *(uint8_t*)0x7fff001fee75 = t476;
    *(uint8_t*)0x7fff001fee74 = t477;
    *(uint8_t*)0x7fff001fee73 = t478;
    *(uint8_t*)0x7fff001fee72 = t479;
    *(uint8_t*)0x7fff001fee71 = t480;
    *(uint64_t*)0x7fff001fee70 = v7168;

    // 0x141fb0a73: mov qword ptr [rax + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t481;
    *(uint8_t*)0x7fff001fee96 = t482;
    *(uint8_t*)0x7fff001fee95 = t483;
    *(uint8_t*)0x7fff001fee94 = t484;
    *(uint8_t*)0x7fff001fee93 = t485;
    *(uint8_t*)0x7fff001fee92 = t486;
    *(uint8_t*)0x7fff001fee91 = t487;
    *(uint64_t*)0x7fff001fee90 = v6725;

    // 0x141fb0a7b: mov qword ptr [rax + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t488;
    *(uint8_t*)0x7fff001feece = t489;
    *(uint8_t*)0x7fff001feecd = t490;
    *(uint8_t*)0x7fff001feecc = t491;
    *(uint8_t*)0x7fff001feecb = t492;
    *(uint8_t*)0x7fff001feeca = t493;
    *(uint8_t*)0x7fff001feec9 = t494;
    *(uint64_t*)0x7fff001feec8 = v7192;

    // 0x141fb0a82: mov qword ptr [rax + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t495;
    *(uint8_t*)0x7fff001fef2e = t496;
    *(uint8_t*)0x7fff001fef2d = t497;
    *(uint8_t*)0x7fff001fef2c = t498;
    *(uint8_t*)0x7fff001fef2b = t499;
    *(uint8_t*)0x7fff001fef2a = t500;
    *(uint8_t*)0x7fff001fef29 = t501;
    *(uint64_t*)0x7fff001fef28 = v6992;

    // 0x141fb0a89: mov qword ptr [rax + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t502;
    *(uint8_t*)0x7fff001fef36 = t503;
    *(uint8_t*)0x7fff001fef35 = t504;
    *(uint8_t*)0x7fff001fef34 = t505;
    *(uint8_t*)0x7fff001fef33 = t506;
    *(uint8_t*)0x7fff001fef32 = t507;
    *(uint8_t*)0x7fff001fef31 = t508;
    *(uint64_t*)0x7fff001fef30 = v7086;

    // 0x141fb0ac5: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t509;
    *(uint8_t*)0x7fff001fef3e = t510;
    *(uint8_t*)0x7fff001fef3d = t511;
    *(uint8_t*)0x7fff001fef3c = t512;
    *(uint8_t*)0x7fff001fef3b = t513;
    *(uint8_t*)0x7fff001fef3a = t514;
    *(uint8_t*)0x7fff001fef39 = t515;
    *(uint64_t*)0x7fff001fef38 = v7299;

    // 0x141fb0af2: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t516;
    *(uint8_t*)0x7fff001fef46 = t517;
    *(uint8_t*)0x7fff001fef45 = t518;
    *(uint8_t*)0x7fff001fef44 = t519;
    *(uint8_t*)0x7fff001fef43 = t520;
    *(uint8_t*)0x7fff001fef42 = t521;
    *(uint8_t*)0x7fff001fef41 = t522;
    *(uint64_t*)0x7fff001fef40 = v7336;

    // 0x141fb0b4f: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t523;
    *(uint8_t*)0x7fff001fef96 = t524;
    *(uint8_t*)0x7fff001fef95 = t525;
    *(uint8_t*)0x7fff001fef94 = t526;
    *(uint8_t*)0x7fff001fef93 = t527;
    *(uint8_t*)0x7fff001fef92 = t528;
    *(uint8_t*)0x7fff001fef91 = t529;
    *(uint64_t*)0x7fff001fef90 = v7465;

    // 0x141fb0b74: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t530;
    *(uint8_t*)0x7fff001fef9e = t531;
    *(uint8_t*)0x7fff001fef9d = t532;
    *(uint8_t*)0x7fff001fef9c = t533;
    *(uint8_t*)0x7fff001fef9b = t534;
    *(uint8_t*)0x7fff001fef9a = t535;
    *(uint8_t*)0x7fff001fef99 = t536;
    *(uint64_t*)0x7fff001fef98 = v7509;

    // 0x141fb0b7b: mov eax, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x141fb0bac: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t538;
    *(uint8_t*)0x7fff001fefb6 = t539;
    *(uint8_t*)0x7fff001fefb5 = t540;
    *(uint8_t*)0x7fff001fefb4 = t541;
    *(uint8_t*)0x7fff001fefb3 = t542;
    *(uint8_t*)0x7fff001fefb2 = t543;
    *(uint8_t*)0x7fff001fefb1 = t544;
    *(uint64_t*)0x7fff001fefb0 = v7603;

    // 0x141fb0c0d: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t545;
    *(uint8_t*)0x7fff001fefde = t546;
    *(uint8_t*)0x7fff001fefdd = t547;
    *(uint8_t*)0x7fff001fefdc = t548;
    *(uint8_t*)0x7fff001fefdb = t549;
    *(uint8_t*)0x7fff001fefda = t550;
    *(uint8_t*)0x7fff001fefd9 = t551;
    *(uint64_t*)0x7fff001fefd8 = v7702;

    // 0x141fb0c21: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x3c;
    *(uint8_t*)0x7fff001fefe6 = 0xd2;
    *(uint8_t*)0x7fff001fefe5 = 0xd1;
    *(uint8_t*)0x7fff001fefe4 = 0x8a;
    *(uint8_t*)0x7fff001fefe3 = 0x99;
    *(uint8_t*)0x7fff001fefe2 = 0xcf;
    *(uint8_t*)0x7fff001fefe1 = 0x3f;
    *(uint64_t*)0x7fff001fefe0 = v7723;

    // 0x1404145f5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x1404145fa;

    // 0x140414602: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x140414606;

    // 0xc776ea9533c5c34f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t552;
    *(uint8_t*)0xc776ea9533c5c34f = t552;

    // 0xc776ea9533c5c351: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t553;
    *(uint8_t*)0xc776ea9533c5c34f = t553;

    // 0xc776ea9533c5c353: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t554;
    *(uint8_t*)0xc776ea9533c5c34f = t554;

    // 0xc776ea9533c5c355: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t555;
    *(uint8_t*)0xc776ea9533c5c34f = t555;

    // 0xc776ea9533c5c357: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t556;
    *(uint8_t*)0xc776ea9533c5c34f = t556;

    // 0xc776ea9533c5c359: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t557;
    *(uint8_t*)0xc776ea9533c5c34f = t557;

    // 0xc776ea9533c5c35b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t558;
    *(uint8_t*)0xc776ea9533c5c34f = t558;

    // 0xc776ea9533c5c35d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t559;
    *(uint8_t*)0xc776ea9533c5c34f = t559;

    // 0xc776ea9533c5c35f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t560;
    *(uint8_t*)0xc776ea9533c5c34f = t560;

    // 0xc776ea9533c5c361: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t561;
    *(uint8_t*)0xc776ea9533c5c34f = t561;

    // 0xc776ea9533c5c363: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t562;
    *(uint8_t*)0xc776ea9533c5c34f = t562;

    // 0xc776ea9533c5c365: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t563;
    *(uint8_t*)0xc776ea9533c5c34f = t563;

    // 0xc776ea9533c5c367: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t564;
    *(uint8_t*)0xc776ea9533c5c34f = t564;

    // 0xc776ea9533c5c369: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t565;
    *(uint8_t*)0xc776ea9533c5c34f = t565;

    // 0xc776ea9533c5c36b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t566;
    *(uint8_t*)0xc776ea9533c5c34f = t566;

    // 0xc776ea9533c5c36d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t567;
    *(uint8_t*)0xc776ea9533c5c34f = t567;

    // 0xc776ea9533c5c36f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t568;
    *(uint8_t*)0xc776ea9533c5c34f = t568;

    // 0xc776ea9533c5c371: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t569;
    *(uint8_t*)0xc776ea9533c5c34f = t569;

    // 0xc776ea9533c5c373: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t570;
    *(uint8_t*)0xc776ea9533c5c34f = t570;

    // 0xc776ea9533c5c375: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t571;
    *(uint8_t*)0xc776ea9533c5c34f = t571;

    // 0xc776ea9533c5c377: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t572;
    *(uint8_t*)0xc776ea9533c5c34f = t572;

    // 0xc776ea9533c5c379: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t573;
    *(uint8_t*)0xc776ea9533c5c34f = t573;

    // 0xc776ea9533c5c37b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t574;
    *(uint8_t*)0xc776ea9533c5c34f = t574;

    // 0xc776ea9533c5c37d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t575;
    *(uint8_t*)0xc776ea9533c5c34f = t575;

    // 0xc776ea9533c5c37f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t576;
    *(uint8_t*)0xc776ea9533c5c34f = t576;

    // 0xc776ea9533c5c381: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t577;
    *(uint8_t*)0xc776ea9533c5c34f = t577;

    // 0xc776ea9533c5c383: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t578;
    *(uint8_t*)0xc776ea9533c5c34f = t578;

    // 0xc776ea9533c5c385: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t579;
    *(uint8_t*)0xc776ea9533c5c34f = t579;

    // 0xc776ea9533c5c387: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t580;
    *(uint8_t*)0xc776ea9533c5c34f = t580;

    // 0xc776ea9533c5c389: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t581;
    *(uint8_t*)0xc776ea9533c5c34f = t581;

    // 0xc776ea9533c5c38b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t582;
    *(uint8_t*)0xc776ea9533c5c34f = t582;

    // 0xc776ea9533c5c38d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t583;
    *(uint8_t*)0xc776ea9533c5c34f = t583;

    // 0xc776ea9533c5c38f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t584;
    *(uint8_t*)0xc776ea9533c5c34f = t584;

    // 0xc776ea9533c5c391: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t585;
    *(uint8_t*)0xc776ea9533c5c34f = t585;

    // 0xc776ea9533c5c393: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t586;
    *(uint8_t*)0xc776ea9533c5c34f = t586;

    // 0xc776ea9533c5c395: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t587;
    *(uint8_t*)0xc776ea9533c5c34f = t587;

    // 0xc776ea9533c5c397: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t588;
    *(uint8_t*)0xc776ea9533c5c34f = t588;

    // 0xc776ea9533c5c399: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t589;
    *(uint8_t*)0xc776ea9533c5c34f = t589;

    // 0xc776ea9533c5c39b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t590;
    *(uint8_t*)0xc776ea9533c5c34f = t590;

    // 0xc776ea9533c5c39d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t591;
    *(uint8_t*)0xc776ea9533c5c34f = t591;

    // 0xc776ea9533c5c39f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t592;
    *(uint8_t*)0xc776ea9533c5c34f = t592;

    // 0xc776ea9533c5c3a1: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t593;
    *(uint8_t*)0xc776ea9533c5c34f = t593;

    // 0xc776ea9533c5c3a3: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t594;
    *(uint8_t*)0xc776ea9533c5c34f = t594;
```
