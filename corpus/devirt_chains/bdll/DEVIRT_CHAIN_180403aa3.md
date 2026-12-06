# Devirtualized pseudocode — chain bdll_180403aa3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180403aa3` |
| seed | `0xbff38104afcfddc8` |
| insns_emulated | `4000` |
| expected_insns | `1640` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x11f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1516 |
| raw mem_writes | 6194 |
| stmts after lifting | 7710 |
| constant-only writes before fold | 6550 |
| constant-only writes after fold  | 6550 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 5901 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x350
   rdx = 0xc802fae7fafe8701
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x11f6
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v3098 - v3087)
    t3 = (v3100 + v3091)
    t4 = (v3171 + v3108)
    t5 = (v3506 + v3243)
    t6 = (v5624 ^ v5173)
    t7 = (v5639 * v5632)
    t8 = (v5632 - v5645)
    t9 = (v5641 - v5645)
   t10 = -(v5691)
   t11 = (v5173 - v5691)
   t12 = -(v5748)
   t13 = (v5132 - v5748)
   t14 = concat(extract<63:8>(v5885), 0x1)
   t15 = (v6135 + v2832)
   t16 = (v6137 + v6147)
   t17 = zext<?>(v6217)
   t18 = zext<?>(v6220)
   t19 = (v6154 >> 0x20)
   t20 = zext<?>(v6341)
   t21 = (v6952 - v6840)
   t22 = (v6965 - v6846)
   t23 = (v6981 + v6973)
   t24 = (v6846 + v6840)
   t25 = (v7336 ^ v7334)
   t26 = (v7338 * v7334)
   t27 = (v7349 >> 0x3c)
   t28 = (v7358 >> 0x20)
   t29 = (v7360 >> (zext<64>(extract<7:0>(v7351)) & 0x3f))
   t30 = (v7367 ^ v7345)
   t31 = (v7392 * v7334)
   t32 = (v7405 ^ v7403)
   t33 = (v7407 * v7403)
   t34 = (v7418 >> 0x3c)
   t35 = (v7427 >> 0x20)
   t36 = (v7429 >> (zext<64>(extract<7:0>(v7420)) & 0x3f))
   t37 = (v7436 ^ v7414)
   t38 = (v7443 * v7403)
   t39 = (v7450 ^ v7399)
   t40 = (v7461 ^ v7454)
   t41 = (v7483 ^ v7481)
   t42 = (v7496 * v7481)
   t43 = (v7507 >> 0x3c)
   t44 = (v7516 >> 0x20)
   t45 = (v7518 >> (zext<64>(extract<7:0>(v7509)) & 0x3f))
   t46 = (v7525 ^ v7503)
   t47 = (v7532 * v7481)
   t48 = (v7539 ^ v7399)
   t49 = (v7563 ^ v7561)
   t50 = (v7565 * v7561)
   t51 = (v7576 >> 0x3c)
   t52 = (v7585 >> 0x20)
   t53 = (v7587 >> (zext<64>(extract<7:0>(v7578)) & 0x3f))
   t54 = (v7601 ^ v7543)
   t55 = (v7594 ^ v7572)
   t56 = (v7621 * v7561)
   t57 = (v7628 ^ v7399)
   t58 = (v7681 ^ v7632)
   t59 = (v8015 & v8002)
   t60 = (v8081 | v7683)
   t61 = (v8083 | v7603)
   t62 = concat(extract<63:8>(v8090), ((v8095 == 0) ? 0x1 : 0x0))
   t63 = concat(extract<63:8>(v8090), (((v8095 == 0) ? 0x1 : 0x0) | 0x1))
   t64 = concat(extract<63:8>(v8090), ((((v8095 == 0) ? 0x1 : 0x0) | 0x1) & 0xe1))
   t65 = zext<?>(v8114)
   t66 = (v8124 * v8117)
   t67 = (v8130 + v8126)
   t68 = (v8292 & v8288)
   t69 = (v8314 >> 0x29)
   t70 = (v8290 + v8323)
   t71 = (v8325 & v8288)
   t72 = zext<?>(v8342)
   t73 = zext<?>(v8345)
   t74 = (v8346 << 0x29)
   t75 = (v8354 | v8327)
   t76 = (v8379 - v8361)
   t77 = (0x920 + v8290)
   t78 = (v8452 & v8288)
   t79 = zext<?>(v8469)
   t80 = zext<?>(v8472)
   t81 = (v8473 << 0x29)
   t82 = (v8454 - v8446)
   t83 = (v8488 - v8448)
   t84 = (v8496 + v8481)
   t85 = (v9168 | v7463)
   t86 = (v9170 | v7683)
   t87 = concat(0x0, ((v9227 == 1) ? 0x1 : 0x0))
   t88 = (v9250 ^ v9248)
   t89 = (v9252 * v9248)
   t90 = (v9263 >> 0x3c)
   t91 = (v9272 >> 0x20)
   t92 = (v9274 >> (zext<64>(extract<7:0>(v9265)) & 0x3f))
   t93 = (v9281 ^ v9259)
   t94 = (v9306 * v9248)
   t95 = (v9313 ^ v7399)
   t96 = (v9317 - v9160)
   t97 = (v9340 + v9332)
   t98 = -(v9544)
   t99 = (v9544 + v9561)
  t100 = (0x890 + v9573)
  t101 = zext<?>(v9577)
  t102 = (v9575 & v9580)
  t103 = (v9600 | 0x7f)
  t104 = -(v9602)
  t105 = (v9578 + v9609)
  t106 = (v9617 + 0x7f)
  t107 = (0x7f + v9578)
  t108 = concat(0x0, (((~(v9638) & ~(v9642)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v9654)
  t110 = (v9655 << 0x29)
  t111 = (v9619 & v9580)
  t112 = (v9670 - v9565)
  t113 = (v9677 + v9663)
  t114 = -(v9565)
  t115 = -(v9729)
  t116 = (v9898 + v9573)
  t117 = (v9900 + v9880)
  t118 = (v9908 - v9927)
  t119 = (v9927 + v9937)
  t120 = (v10059 - v9941)
  t121 = (v10075 - v9941)
  t122 = -(v10087)
  t123 = (v10179 - v10186)
  t124 = (v10196 + v10188)
  t125 = zext<?>(v10228)
  t126 = (v10229 << 0x29)
  t127 = (v10237 | v10218)
  t128 = (v10244 >> 0x3f)
  t129 = (v10260 + v10206)
  t130 = (v10253 - v10262)
  t131 = (v10290 - v10262)
  t132 = -(v10282)
  t133 = -(v10401)
  t134 = (v10481 - v6840)
  t135 = (v10483 - v9880)
  t136 = (v10501 + v10499)
  t137 = concat(extract<63:8>(v10451), 0x0)
  t138 = concat(extract<63:8>(v10473), 0x1)
  t139 = concat(extract<63:8>(v10473), 0x0)
  t140 = (v10658 * v10660)
  t141 = (v10681 * v10679)
  t142 = (v10683 + v10662)
  t143 = (v10675 * v10656)
  t144 = (v10699 * v10660)
  t145 = (v10701 + v10695)
  t146 = (v10705 + v10052)
  t147 = (v10721 * v10660)
  t148 = (v10660 * v10679)
  t149 = (v10723 + v10737)
  t150 = (v10727 + v10737)
  t151 = extract<63:56>(v2059)
  t152 = extract<55:48>(v2059)
  t153 = extract<47:40>(v2059)
  t154 = extract<39:32>(v2059)
  t155 = extract<31:24>(v2059)
  t156 = extract<23:16>(v2059)
  t157 = extract<15:8>(v2059)
  t158 = extract<63:56>(v2050)
  t159 = extract<55:48>(v2050)
  t160 = extract<47:40>(v2050)
  t161 = extract<39:32>(v2050)
  t162 = extract<31:24>(v2050)
  t163 = extract<23:16>(v2050)
  t164 = extract<15:8>(v2050)
  t165 = extract<63:56>(v2056)
  t166 = extract<55:48>(v2056)
  t167 = extract<47:40>(v2056)
  t168 = extract<39:32>(v2056)
  t169 = extract<31:24>(v2056)
  t170 = extract<23:16>(v2056)
  t171 = extract<15:8>(v2056)
  t172 = extract<63:56>(v2048)
  t173 = extract<55:48>(v2048)
  t174 = extract<47:40>(v2048)
  t175 = extract<39:32>(v2048)
  t176 = extract<31:24>(v2048)
  t177 = extract<23:16>(v2048)
  t178 = extract<15:8>(v2048)
  t179 = extract<63:56>(v2049)
  t180 = extract<55:48>(v2049)
  t181 = extract<47:40>(v2049)
  t182 = extract<39:32>(v2049)
  t183 = extract<31:24>(v2049)
  t184 = extract<23:16>(v2049)
  t185 = extract<15:8>(v2049)
  t186 = extract<63:56>(v2055)
  t187 = extract<55:48>(v2055)
  t188 = extract<47:40>(v2055)
  t189 = extract<39:32>(v2055)
  t190 = extract<31:24>(v2055)
  t191 = extract<23:16>(v2055)
  t192 = extract<15:8>(v2055)
  t193 = extract<63:56>(v2054)
  t194 = extract<55:48>(v2054)
  t195 = extract<47:40>(v2054)
  t196 = extract<39:32>(v2054)
  t197 = extract<31:24>(v2054)
  t198 = extract<23:16>(v2054)
  t199 = extract<15:8>(v2054)
  t200 = extract<63:56>(v2051)
  t201 = extract<55:48>(v2051)
  t202 = extract<47:40>(v2051)
  t203 = extract<39:32>(v2051)
  t204 = extract<31:24>(v2051)
  t205 = extract<23:16>(v2051)
  t206 = extract<15:8>(v2051)
  t207 = extract<63:56>(v2247)
  t208 = extract<55:48>(v2247)
  t209 = extract<47:40>(v2247)
  t210 = extract<39:32>(v2247)
  t211 = extract<31:24>(v2247)
  t212 = extract<23:16>(v2247)
  t213 = extract<15:8>(v2247)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2053)
  t222 = extract<55:48>(v2053)
  t223 = extract<47:40>(v2053)
  t224 = extract<39:32>(v2053)
  t225 = extract<31:24>(v2053)
  t226 = extract<23:16>(v2053)
  t227 = extract<15:8>(v2053)
  t228 = extract<63:56>(v2057)
  t229 = extract<55:48>(v2057)
  t230 = extract<47:40>(v2057)
  t231 = extract<39:32>(v2057)
  t232 = extract<31:24>(v2057)
  t233 = extract<23:16>(v2057)
  t234 = extract<15:8>(v2057)
  t235 = extract<63:56>(v2832)
  t236 = extract<55:48>(v2832)
  t237 = extract<47:40>(v2832)
  t238 = extract<39:32>(v2832)
  t239 = extract<31:24>(v2832)
  t240 = extract<23:16>(v2832)
  t241 = extract<15:8>(v2832)
  t242 = extract<63:56>(v5134)
  t243 = extract<55:48>(v5134)
  t244 = extract<47:40>(v5134)
  t245 = extract<39:32>(v5134)
  t246 = extract<31:24>(v5134)
  t247 = extract<23:16>(v5134)
  t248 = extract<15:8>(v5134)
  t249 = extract<63:56>(v5147)
  t250 = extract<55:48>(v5147)
  t251 = extract<47:40>(v5147)
  t252 = extract<39:32>(v5147)
  t253 = extract<31:24>(v5147)
  t254 = extract<23:16>(v5147)
  t255 = extract<15:8>(v5147)
  t256 = extract<63:56>(v5160)
  t257 = extract<55:48>(v5160)
  t258 = extract<47:40>(v5160)
  t259 = extract<39:32>(v5160)
  t260 = extract<31:24>(v5160)
  t261 = extract<23:16>(v5160)
  t262 = extract<15:8>(v5160)
  t263 = extract<63:56>(v5175)
  t264 = extract<55:48>(v5175)
  t265 = extract<47:40>(v5175)
  t266 = extract<39:32>(v5175)
  t267 = extract<31:24>(v5175)
  t268 = extract<23:16>(v5175)
  t269 = extract<15:8>(v5175)
  t270 = extract<63:56>(v5877)
  t271 = extract<55:48>(v5877)
  t272 = extract<47:40>(v5877)
  t273 = extract<39:32>(v5877)
  t274 = extract<31:24>(v5877)
  t275 = extract<23:16>(v5877)
  t276 = extract<15:8>(v5877)
  t277 = extract<63:56>(v5885)
  t278 = extract<55:48>(v5885)
  t279 = extract<47:40>(v5885)
  t280 = extract<39:32>(v5885)
  t281 = extract<31:24>(v5885)
  t282 = extract<23:16>(v5885)
  t283 = extract<15:8>(v5885)
  t284 = extract<63:56>(v5893)
  t285 = extract<55:48>(v5893)
  t286 = extract<47:40>(v5893)
  t287 = extract<39:32>(v5893)
  t288 = extract<31:24>(v5893)
  t289 = extract<23:16>(v5893)
  t290 = extract<15:8>(v5893)
  t291 = extract<63:56>(v6017)
  t292 = extract<55:48>(v6017)
  t293 = extract<47:40>(v6017)
  t294 = extract<39:32>(v6017)
  t295 = extract<31:24>(v6017)
  t296 = extract<23:16>(v6017)
  t297 = extract<15:8>(v6017)
  t298 = extract<31:0>(v6154)
  t299 = (v6217 - 0x64fa7e1)
  t300 = (extract<31:0>(v6334) - 0x720cc364)
  t301 = extract<63:56>(v6811)
  t302 = extract<55:48>(v6811)
  t303 = extract<47:40>(v6811)
  t304 = extract<39:32>(v6811)
  t305 = extract<31:24>(v6811)
  t306 = extract<23:16>(v6811)
  t307 = extract<15:8>(v6811)
  t308 = extract<63:56>(v6840)
  t309 = extract<55:48>(v6840)
  t310 = extract<47:40>(v6840)
  t311 = extract<39:32>(v6840)
  t312 = extract<31:24>(v6840)
  t313 = extract<23:16>(v6840)
  t314 = extract<15:8>(v6840)
  t315 = extract<63:56>(v7463)
  t316 = extract<55:48>(v7463)
  t317 = extract<47:40>(v7463)
  t318 = extract<39:32>(v7463)
  t319 = extract<31:24>(v7463)
  t320 = extract<23:16>(v7463)
  t321 = extract<15:8>(v7463)
  t322 = extract<63:56>(v7332)
  t323 = extract<55:48>(v7332)
  t324 = extract<47:40>(v7332)
  t325 = extract<39:32>(v7332)
  t326 = extract<31:24>(v7332)
  t327 = extract<23:16>(v7332)
  t328 = extract<15:8>(v7332)
  t329 = extract<63:56>(v7399)
  t330 = extract<55:48>(v7399)
  t331 = extract<47:40>(v7399)
  t332 = extract<39:32>(v7399)
  t333 = extract<31:24>(v7399)
  t334 = extract<23:16>(v7399)
  t335 = extract<15:8>(v7399)
  t336 = extract<63:56>(v7603)
  t337 = extract<55:48>(v7603)
  t338 = extract<47:40>(v7603)
  t339 = extract<39:32>(v7603)
  t340 = extract<31:24>(v7603)
  t341 = extract<23:16>(v7603)
  t342 = extract<15:8>(v7603)
  t343 = extract<63:56>(v7683)
  t344 = extract<55:48>(v7683)
  t345 = extract<47:40>(v7683)
  t346 = extract<39:32>(v7683)
  t347 = extract<31:24>(v7683)
  t348 = extract<23:16>(v7683)
  t349 = extract<15:8>(v7683)
  t350 = extract<63:56>(v8017)
  t351 = extract<55:48>(v8017)
  t352 = extract<47:40>(v8017)
  t353 = extract<39:32>(v8017)
  t354 = extract<31:24>(v8017)
  t355 = extract<23:16>(v8017)
  t356 = extract<15:8>(v8017)
  t357 = ((((v8095 == 0) ? 0x1 : 0x0) | 0x1) & 0xe1)
  t358 = zext<?>(v8113)
  t359 = extract<63:56>(v8193)
  t360 = extract<55:48>(v8193)
  t361 = extract<47:40>(v8193)
  t362 = extract<39:32>(v8193)
  t363 = extract<31:24>(v8193)
  t364 = extract<23:16>(v8193)
  t365 = extract<15:8>(v8193)
  t366 = extract<63:56>(v8206)
  t367 = extract<55:48>(v8206)
  t368 = extract<47:40>(v8206)
  t369 = extract<39:32>(v8206)
  t370 = extract<31:24>(v8206)
  t371 = extract<23:16>(v8206)
  t372 = extract<15:8>(v8206)
  t373 = extract<63:56>(v8221)
  t374 = extract<55:48>(v8221)
  t375 = extract<47:40>(v8221)
  t376 = extract<39:32>(v8221)
  t377 = extract<31:24>(v8221)
  t378 = extract<23:16>(v8221)
  t379 = extract<15:8>(v8221)
  t380 = extract<63:56>(v8234)
  t381 = extract<55:48>(v8234)
  t382 = extract<47:40>(v8234)
  t383 = extract<39:32>(v8234)
  t384 = extract<31:24>(v8234)
  t385 = extract<23:16>(v8234)
  t386 = extract<15:8>(v8234)
  t387 = extract<63:56>(v8247)
  t388 = extract<55:48>(v8247)
  t389 = extract<47:40>(v8247)
  t390 = extract<39:32>(v8247)
  t391 = extract<31:24>(v8247)
  t392 = extract<23:16>(v8247)
  t393 = extract<15:8>(v8247)
  t394 = extract<63:56>(v8260)
  t395 = extract<55:48>(v8260)
  t396 = extract<47:40>(v8260)
  t397 = extract<39:32>(v8260)
  t398 = extract<31:24>(v8260)
  t399 = extract<23:16>(v8260)
  t400 = extract<15:8>(v8260)
  t401 = extract<63:56>(v8294)
  t402 = extract<55:48>(v8294)
  t403 = extract<47:40>(v8294)
  t404 = extract<39:32>(v8294)
  t405 = extract<31:24>(v8294)
  t406 = extract<23:16>(v8294)
  t407 = extract<15:8>(v8294)
  t408 = (v8327 - v8323)
  t409 = extract<31:0>(v8316)
  t410 = (v8342 + zext<?>(v8336))
  t411 = extract<63:56>(v8391)
  t412 = extract<55:48>(v8391)
  t413 = extract<47:40>(v8391)
  t414 = extract<39:32>(v8391)
  t415 = extract<31:24>(v8391)
  t416 = extract<23:16>(v8391)
  t417 = extract<15:8>(v8391)
  t418 = (v8454 - v8301)
  t419 = (v8469 + zext<?>(v8463))
  t420 = extract<31:0>(v9575)
  t421 = extract<63:56>(v9582)
  t422 = extract<55:48>(v9582)
  t423 = extract<47:40>(v9582)
  t424 = extract<39:32>(v9582)
  t425 = extract<31:24>(v9582)
  t426 = extract<23:16>(v9582)
  t427 = extract<15:8>(v9582)
  t428 = (v9578 - v9627)
  t429 = (v9627 - v9619)
  t430 = (extract<31:0>(v9644) - zext<?>(v9648))
  t431 = extract<63:56>(v9908)
  t432 = extract<55:48>(v9908)
  t433 = extract<47:40>(v9908)
  t434 = extract<39:32>(v9908)
  t435 = extract<31:24>(v9908)
  t436 = extract<23:16>(v9908)
  t437 = extract<15:8>(v9908)
  t438 = extract<63:56>(v10012)
  t439 = extract<55:48>(v10012)
  t440 = extract<47:40>(v10012)
  t441 = extract<39:32>(v10012)
  t442 = extract<31:24>(v10012)
  t443 = extract<23:16>(v10012)
  t444 = extract<15:8>(v10012)
  t445 = (v10218 - v8294)
  t446 = (extract<31:0>(v8316) + zext<?>(v10222))
  t447 = extract<63:56>(v9807)
  t448 = extract<55:48>(v9807)
  t449 = extract<47:40>(v9807)
  t450 = extract<39:32>(v9807)
  t451 = extract<31:24>(v9807)
  t452 = extract<23:16>(v9807)
  t453 = extract<15:8>(v9807)
  t454 = extract<63:56>(v10169)
  t455 = extract<55:48>(v10169)
  t456 = extract<47:40>(v10169)
  t457 = extract<39:32>(v10169)
  t458 = extract<31:24>(v10169)
  t459 = extract<23:16>(v10169)
  t460 = extract<15:8>(v10169)
  t461 = extract<63:56>(v10382)
  t462 = extract<55:48>(v10382)
  t463 = extract<47:40>(v10382)
  t464 = extract<39:32>(v10382)
  t465 = extract<31:24>(v10382)
  t466 = extract<23:16>(v10382)
  t467 = extract<15:8>(v10382)
  t468 = extract<63:56>(v10473)
  t469 = extract<55:48>(v10473)
  t470 = extract<47:40>(v10473)
  t471 = extract<39:32>(v10473)
  t472 = extract<31:24>(v10473)
  t473 = extract<23:16>(v10473)
  t474 = extract<15:8>(v10473)
  t475 = extract<63:56>(v10637)
  t476 = extract<55:48>(v10637)
  t477 = extract<47:40>(v10637)
  t478 = extract<39:32>(v10637)
  t479 = extract<31:24>(v10637)
  t480 = extract<23:16>(v10637)
  t481 = extract<15:8>(v10637)
  t482 = extract<63:56>(v10795)
  t483 = extract<55:48>(v10795)
  t484 = extract<47:40>(v10795)
  t485 = extract<39:32>(v10795)
  t486 = extract<31:24>(v10795)
  t487 = extract<23:16>(v10795)
  t488 = extract<15:8>(v10795)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18168e8d9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809d4bfb: mov rbp, rsp
    rbp = v2770;

    // 0x1809d4c05: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1809d4c11: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1809d4c33: seta bl
    rbx = t1;

    // 0x1809d4c39: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x1809d4c7c: mov rcx, rdx
    rcx = v2896;

    // 0x1809d4c7f: mov r13, rdx
    r13 = v2896;

    // 0x1809d4c85: mov rdx, rcx
    rdx = v2902;

    // 0x1809d4c98: imul rsi, rax
    rsi = v2922;

    // 0x1809d4caf: mov rdx, rcx
    rdx = v2902;

    // 0x1809d4cc2: imul rsi, rax
    rsi = v2971;

    // 0x1809d4ced: imul rdx, rax
    rdx = v3029;

    // 0x1809d4d1e: mov rsi, r9
    rsi = v2832;

    // 0x1809d4d21: sub rsi, r11
    rsi = t2;

    // 0x1809d4d24: add rsi, rcx
    rsi = t3;

    // 0x1809d4d2b: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x1809d4d41: mov r8, rax
    r8 = v3129;

    // 0x1809d4d44: xor r8, rdi
    r8 = v3131;

    // 0x1809d4d4b: mov rcx, r8
    rcx = v3142;

    // 0x1809d4d52: mov rdx, r8
    rdx = v3142;

    // 0x1809d4d66: add r10, rsi
    r10 = t4;

    // 0x1809d4d7a: mov rdi, rax
    rdi = v3129;

    // 0x1809d4d7d: xor rdi, rsi
    rdi = v3192;

    // 0x1809d4d84: mov rcx, rdi
    rcx = v3203;

    // 0x1809d4d8b: mov r8, rdi
    r8 = v3203;

    // 0x1809d4da2: mov r9, r8
    r9 = v3239;

    // 0x1809d4dc8: mov rsi, rax
    rsi = v3129;

    // 0x1809d4dcb: mov r13, rax
    r13 = v3129;

    // 0x1809d4dd2: xor rsi, rdx
    rsi = v3288;

    // 0x1809d4dd9: mov rcx, rsi
    rcx = v3312;

    // 0x1809d4de0: mov rdi, rsi
    rdi = v3312;

    // 0x1809d4df4: mov rax, r9
    rax = v3258;

    // 0x1809d4e20: mov rsi, r13
    rsi = v3292;

    // 0x1809d4e23: xor rsi, rdx
    rsi = v3400;

    // 0x1809d4e2a: mov rcx, rsi
    rcx = v3411;

    // 0x1809d4e31: mov rdi, rsi
    rdi = v3411;

    // 0x1809d4e6c: imul r10, rdx
    r10 = v3173;

    // 0x1809d4e70: add r10, r11
    r10 = t5;

    // 0x1809d4e7d: mov rsi, r12
    rsi = v3127;

    // 0x1809d4e80: xor rsi, rax
    rsi = v3518;

    // 0x1809d4e87: mov rcx, rsi
    rcx = v3529;

    // 0x1809d4e8e: mov rdx, rsi
    rdx = v3529;

    // 0x1809d4ea5: mov r8, r12
    r8 = v3127;

    // 0x1809d4ea8: xor r8, rdi
    r8 = v3565;

    // 0x1809d4eaf: mov rcx, r8
    rcx = v3576;

    // 0x1809d4eb6: mov rsi, r8
    rsi = v3576;

    // 0x1809d4ed8: mov r8, r12
    r8 = v3127;

    // 0x1809d4edb: xor r8, rdi
    r8 = v3627;

    // 0x1809d4ee2: mov rcx, r8
    rcx = v3638;

    // 0x1809d4ee9: mov r9, r8
    r9 = v3638;

    // 0x1809d4ef0: shr r9, cl
    r9 = v3653;

    // 0x1809d4f21: mov r8, r12
    r8 = v3127;

    // 0x1809d4f24: xor r8, rsi
    r8 = v3704;

    // 0x1809d4f2b: mov rcx, r8
    rcx = v3715;

    // 0x1809d4f32: mov r9, r8
    r9 = v3715;

    // 0x1809d4f5e: mov r13, rbx
    r13 = v3085;

    // 0x1809d4f84: mov r8, r12
    r8 = v3127;

    // 0x1809d4f87: xor r8, rdi
    r8 = v3836;

    // 0x1809d4f8e: mov rcx, r8
    rcx = v3847;

    // 0x1809d4f95: mov r9, r8
    r9 = v3847;

    // 0x1809d4fc0: mov r10, rcx
    r10 = v3908;

    // 0x1809d4fd4: mov rsi, r12
    rsi = v3127;

    // 0x1809d4fd7: xor rsi, rdx
    rsi = v3928;

    // 0x1809d4fde: mov rcx, rsi
    rcx = v3939;

    // 0x1809d4fe5: mov rdi, rsi
    rdi = v3939;

    // 0x1809d4ffc: mov r9, r12
    r9 = v3127;

    // 0x1809d4fff: xor r9, r8
    r9 = v3975;

    // 0x1809d5006: mov rcx, r9
    rcx = v3986;

    // 0x1809d500d: mov rsi, r9
    rsi = v3986;

    // 0x1809d5026: mov r10, r14
    r10 = v2805;

    // 0x1809d5042: sub rdx, rax
    rdx = v4060;

    // 0x1809d5075: mov r8, r12
    r8 = v3127;

    // 0x1809d5078: xor r8, rdi
    r8 = v4119;

    // 0x1809d507f: mov rcx, r8
    rcx = v4130;

    // 0x1809d5086: mov r9, r8
    r9 = v4130;

    // 0x1809d508d: shr r9, cl
    r9 = v4145;

    // 0x1809d50c7: mov r9, r12
    r9 = v3127;

    // 0x1809d50ca: xor r9, r8
    r9 = v4224;

    // 0x1809d50d1: mov rcx, r9
    rcx = v4235;

    // 0x1809d50d8: mov r11, r9
    r11 = v4235;

    // 0x1809d5115: mov r9, r12
    r9 = v3127;

    // 0x1809d5118: xor r9, r8
    r9 = v4320;

    // 0x1809d511f: mov rcx, r9
    rcx = v4331;

    // 0x1809d5126: mov r14, r9
    r14 = v4331;

    // 0x1809d514c: add rdx, rax
    rdx = v4030;

    // 0x1809d514f: mov rax, r14
    rax = v4398;

    // 0x1809d5152: sub rax, rdx
    rax = v4424;

    // 0x1809d5166: add rsi, rdx
    rsi = v4416;

    // 0x1809d5169: mov r11, rsi
    r11 = v4448;

    // 0x1809d5176: mov rsi, r12
    rsi = v3127;

    // 0x1809d5179: xor rsi, rdx
    rsi = v4458;

    // 0x1809d5180: mov rcx, rsi
    rcx = v4469;

    // 0x1809d5187: mov rax, rsi
    rax = v4469;

    // 0x1809d519b: mov r8, r12
    r8 = v3127;

    // 0x1809d519e: xor r8, rdi
    r8 = v4498;

    // 0x1809d51a5: mov rcx, r8
    rcx = v4509;

    // 0x1809d51ac: mov r9, r8
    r9 = v4509;

    // 0x1809d51de: mov rdi, r12
    rdi = v3127;

    // 0x1809d51e1: xor rdi, rsi
    rdi = v4576;

    // 0x1809d51e8: mov rcx, rdi
    rcx = v4587;

    // 0x1809d51ef: mov r8, rdi
    r8 = v4587;

    // 0x1809d51f6: shr r8, cl
    r8 = v4602;

    // 0x1809d521a: mov r14, r10
    r14 = v4034;

    // 0x1809d522e: sub rdi, r11
    rdi = v4667;

    // 0x1809d523c: mov r10, rdi
    r10 = v4690;

    // 0x1809d524f: mov rdi, r12
    rdi = v3127;

    // 0x1809d5252: xor rdi, rsi
    rdi = v4705;

    // 0x1809d5259: mov rcx, rdi
    rcx = v4716;

    // 0x1809d5260: mov r8, rdi
    r8 = v4716;

    // 0x1809d528a: mov r8, rsi
    r8 = v4787;

    // 0x1809d5297: mov rdi, r12
    rdi = v3127;

    // 0x1809d529a: xor rdi, rsi
    rdi = v4791;

    // 0x1809d52a1: mov rcx, rdi
    rcx = v4802;

    // 0x1809d52a8: mov r9, rdi
    r9 = v4802;

    // 0x1809d52d0: mov rax, r9
    rax = v4862;

    // 0x1809d52da: sub rax, r11
    rax = v4880;

    // 0x1809d52e4: sub rax, r10
    rax = v4893;

    // 0x1809d52f1: mov rsi, r12
    rsi = v3127;

    // 0x1809d52f4: xor rsi, rdx
    rsi = v4920;

    // 0x1809d52fb: mov rcx, rsi
    rcx = v4931;

    // 0x1809d5302: mov rbx, rsi
    rbx = v4931;

    // 0x1809d532a: mov rdx, r12
    rdx = v3127;

    // 0x1809d532d: xor rdx, rax
    rdx = v4981;

    // 0x1809d5334: mov rcx, rdx
    rcx = v4992;

    // 0x1809d533b: mov r9, rdx
    r9 = v4992;

    // 0x1809d5361: add rsi, r11
    rsi = v4456;

    // 0x1809d536e: sub rdi, rsi
    rdi = v5066;

    // 0x1809d538f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x1809d5393: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1809d539a: mov r10, qword ptr [rcx + 8]
    r10 = v2059;

    // 0x1809d539e: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x1809d53a9: mov rax, qword ptr [rcx + 0x78]
    rax = v2048;

    // 0x1809d53b4: mov rax, qword ptr [rcx + 0x80]
    rax = v2049;

    // 0x1809d53c2: mov rax, qword ptr [rcx + 0xf0]
    rax = v2247;

    // 0x1809d53c9: mov rcx, qword ptr [rcx + 0x120]
    rcx = v2058;

    // 0x1809d53f6: mov r8, qword ptr [rbp - 0x30]
    r8 = v2991;

    // 0x1809d541a: mov r15, r12
    r15 = v3127;

    // 0x1809d541d: xor r15, r8
    r15 = v5231;

    // 0x1809d5424: mov rcx, r15
    rcx = v5242;

    // 0x1809d542b: mov r14, r15
    r14 = v5242;

    // 0x1809d543f: mov r13, qword ptr [rbp - 0x28]
    r13 = v3049;

    // 0x1809d5455: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3771;

    // 0x1809d5493: xor r12, r8
    r12 = v5344;

    // 0x1809d549a: mov rcx, r12
    rcx = v5353;

    // 0x1809d54a1: mov r15, r12
    r15 = v5353;

    // 0x1809d54d9: mov r12, qword ptr [rbp - 0x20]
    r12 = v3129;

    // 0x1809d54dd: xor r12, r8
    r12 = v5428;

    // 0x1809d54e4: mov rcx, r12
    rcx = v5439;

    // 0x1809d54eb: mov r15, r12
    r15 = v5439;

    // 0x1809d54f2: shr r15, cl
    r15 = v5454;

    // 0x1809d550c: mov rcx, r15
    rcx = v5493;

    // 0x1809d550f: sub rcx, qword ptr [rbp - 0x88]
    rcx = v5500;

    // 0x1809d5516: sub rcx, qword ptr [rbp - 0x90]
    rcx = v5502;

    // 0x1809d551d: sub rcx, qword ptr [rbp - 0x98]
    rcx = v5510;

    // 0x1809d5524: sub rcx, rdi
    rcx = v5518;

    // 0x1809d5534: add rsi, qword ptr [rbp - 0x10]
    rsi = v5119;

    // 0x1809d5538: add rsi, rdi
    rsi = v5544;

    // 0x1809d5553: add r12, r8
    r12 = v5562;

    // 0x1809d5564: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4034;

    // 0x1809d557b: xor rdi, rax
    rdi = t6;

    // 0x1809d5588: imul rsi, rdi
    rsi = t7;

    // 0x1809d558c: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5134;

    // 0x1809d5593: sub rdi, rbx
    rdi = t8;

    // 0x1809d5596: mov r9, qword ptr [rbp - 0x70]
    r9 = v4047;

    // 0x1809d559e: sub rsi, rbx
    rsi = t9;

    // 0x1809d55a1: sub rsi, rdi
    rsi = v5661;

    // 0x1809d55a4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4369;

    // 0x1809d55ac: add rsi, rdi
    rsi = v5657;

    // 0x1809d55af: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5147;

    // 0x1809d55b6: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5190;

    // 0x1809d55bd: sub r13, r11
    r13 = t10;

    // 0x1809d55c0: mov rdi, rcx
    rdi = v5677;

    // 0x1809d55c3: or rdi, r9
    rdi = v5655;

    // 0x1809d55ca: sub rax, r11
    rax = t11;

    // 0x1809d55cd: mov r9, r11
    r9 = v5691;

    // 0x1809d55d0: sub rax, r13
    rax = v5716;

    // 0x1809d55d3: mov r11, qword ptr [rbp - 0x60]
    r11 = v4677;

    // 0x1809d55db: add rax, r13
    rax = v5712;

    // 0x1809d55de: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5160;

    // 0x1809d55e5: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5275;

    // 0x1809d55ec: sub r13, rcx
    r13 = t12;

    // 0x1809d55f3: sub r10, rcx
    r10 = t13;

    // 0x1809d55f6: sub r10, r13
    r10 = v5764;

    // 0x1809d55fd: add r10, r13
    r10 = v5760;

    // 0x1809d5600: add rbx, rsi
    rbx = v5645;

    // 0x1809d5606: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4833;

    // 0x1809d560d: mov rdi, r13
    rdi = v5808;

    // 0x1809d5610: or rdi, qword ptr [rbp - 0x78]
    rdi = v5076;

    // 0x1809d5614: or rdi, rdx
    rdi = v5570;

    // 0x1809d5617: add r9, rax
    r9 = v5724;

    // 0x1809d5621: add rcx, r10
    rcx = v5748;

    // 0x1809d562b: or rdi, r11
    rdi = v5734;

    // 0x1809d5632: add rsi, rbx
    rsi = v5792;

    // 0x1809d5635: add rax, r9
    rax = v5826;

    // 0x1809d5638: add r10, rcx
    r10 = v5846;

    // 0x1809d563b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4291;

    // 0x1809d5649: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5175;

    // 0x1809d5650: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5207;

    // 0x1809d5657: sub rdx, r9
    rdx = v5910;

    // 0x1809d565a: mov rbx, r8
    rbx = v5613;

    // 0x1809d566e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x1809d5684: setne al
    rax = t14;

    // 0x1809d5687: or al, r11b
    rax = t14;

    // 0x1809d568a: and al, r8b
    rax = t14;

    // 0x1809d5690: or rax, rdi
    rax = v6004;

    // 0x1809d5693: imul rax, rdx
    rax = v5914;

    // 0x1809d5697: add rax, r9
    rax = v6013;

    // 0x1809d56ab: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5119;

    // 0x1809d56fb: add rsi, qword ptr [rbp - 0x130]
    rsi = t15;

    // 0x1809d570f: add rsi, rdx
    rsi = t16;

    // 0x1809d572b: mov r9, qword ptr [rbp - 0x58]
    r9 = v3085;

    // 0x1809d5735: mov r9d, esi
    r9 = t17;

    // 0x1809d5738: sub r9d, r8d
    r9 = t18;

    // 0x1809d577b: shr rsi, 0x20
    rsi = t19;

    // 0x1809d577f: sub esi, edi
    rsi = t20;

    // 0x1809d57a7: mov r8, qword ptr [rbp - 0x10]
    r8 = v5119;

    // 0x1809d57b5: mov r12, qword ptr [rbp - 0x138]
    r12 = v2792;

    // 0x1809d5835: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3908;

    // 0x1809d5858: add rdx, rsi
    rdx = v6603;

    // 0x1809d5860: sub rsi, rdx
    rsi = v6599;

    // 0x1809d586d: add rdi, rsi
    rdi = v6625;

    // 0x1809d5875: sub rsi, rdi
    rsi = v6617;

    // 0x1809d5882: add r8, rsi
    r8 = v6647;

    // 0x1809d588a: sub rsi, r8
    rsi = v6639;

    // 0x1809d5897: add r9, rsi
    r9 = v6669;

    // 0x1809d589e: sub rsi, r9
    rsi = v6661;

    // 0x1809d58ab: add r10, rsi
    r10 = v6691;

    // 0x1809d58b3: sub rsi, r10
    rsi = v6683;

    // 0x1809d58c0: add r11, rsi
    r11 = v6713;

    // 0x1809d58c8: add rax, r12
    rax = v6419;

    // 0x1809d58cb: add rax, rdx
    rax = v6727;

    // 0x1809d58ce: add rax, rdi
    rax = v6735;

    // 0x1809d58d1: add rax, r8
    rax = v6743;

    // 0x1809d58d4: add rax, r9
    rax = v6751;

    // 0x1809d58d7: add rax, r10
    rax = v6759;

    // 0x1809d58da: add rax, r11
    rax = v6767;

    // 0x1809d58ee: mov r12, rcx
    r12 = v5942;

    // 0x1809d58f8: pop rbp
    rbp = v2057;

    // 0x1813ded38: mov rbp, rsp
    rbp = v6816;

    // 0x1813ded42: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1813ded4a: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1813dedc8: sub rdx, rdi
    rdx = t21;

    // 0x1813dedcb: sub rdx, r13
    rdx = t22;

    // 0x1813dedd8: add rsi, rdx
    rsi = t23;

    // 0x1813deddf: add r13, rdi
    r13 = t24;

    // 0x1813dede2: add r13, rsi
    r13 = v6995;

    // 0x1813dee05: mov rsi, r10
    rsi = v6838;

    // 0x1813dee08: xor rsi, rdx
    rsi = v7041;

    // 0x1813dee0f: mov rcx, rsi
    rcx = v7052;

    // 0x1813dee16: mov rax, rsi
    rax = v7052;

    // 0x1813dee31: mov rsi, r10
    rsi = v6838;

    // 0x1813dee34: xor rsi, rdx
    rsi = v7092;

    // 0x1813dee3b: mov rcx, rsi
    rcx = v7103;

    // 0x1813dee42: mov r8, rsi
    r8 = v7103;

    // 0x1813dee6d: mov r8, r10
    r8 = v6838;

    // 0x1813dee70: xor r8, rdx
    r8 = v7159;

    // 0x1813dee77: mov rcx, r8
    rcx = v7170;

    // 0x1813dee7e: mov r9, r8
    r9 = v7170;

    // 0x1813deeb5: mov r8, r10
    r8 = v6838;

    // 0x1813deeb8: xor r8, rsi
    r8 = v7253;

    // 0x1813deebf: mov rcx, r8
    rcx = v7264;

    // 0x1813deec6: mov r9, r8
    r9 = v7264;

    // 0x1813deeed: mov rdi, rsi
    rdi = v7328;

    // 0x1813deef0: mov rax, qword ptr [r12 + 0x78]
    rax = v5885;

    // 0x1813deeff: mov r8, rax
    r8 = v7332;

    // 0x1813def02: xor r8, rsi
    r8 = t25;

    // 0x1813def05: imul r8, rsi
    r8 = t26;

    // 0x1813def09: mov rcx, r8
    rcx = v7345;

    // 0x1813def0c: shr rcx, 0x3c
    rcx = t27;

    // 0x1813def10: mov r15, r8
    r15 = v7345;

    // 0x1813def13: shr r15, 0x20
    r15 = t28;

    // 0x1813def17: shr r15, cl
    r15 = t29;

    // 0x1813def23: xor r15, r8
    r15 = t30;

    // 0x1813def26: imul r15, rsi
    r15 = t31;

    // 0x1813def34: mov rsi, rax
    rsi = v7332;

    // 0x1813def37: xor rsi, rdx
    rsi = t32;

    // 0x1813def3a: imul rsi, rdx
    rsi = t33;

    // 0x1813def3e: mov rcx, rsi
    rcx = v7414;

    // 0x1813def41: shr rcx, 0x3c
    rcx = t34;

    // 0x1813def45: mov r8, rsi
    r8 = v7414;

    // 0x1813def48: shr r8, 0x20
    r8 = t35;

    // 0x1813def4c: shr r8, cl
    r8 = t36;

    // 0x1813def4f: xor r8, rsi
    r8 = t37;

    // 0x1813def52: imul r8, rdx
    r8 = t38;

    // 0x1813def56: xor r8, r15
    r8 = t39;

    // 0x1813def63: xor rcx, r8
    rcx = t40;

    // 0x1813def74: mov r8, rax
    r8 = v7332;

    // 0x1813def7e: xor r8, rdx
    r8 = t41;

    // 0x1813def81: imul r8, rdx
    r8 = t42;

    // 0x1813def85: mov rcx, r8
    rcx = v7503;

    // 0x1813def88: shr rcx, 0x3c
    rcx = t43;

    // 0x1813def8c: mov rsi, r8
    rsi = v7503;

    // 0x1813def8f: shr rsi, 0x20
    rsi = t44;

    // 0x1813def93: shr rsi, cl
    rsi = t45;

    // 0x1813def96: xor rsi, r8
    rsi = t46;

    // 0x1813def99: imul rsi, rdx
    rsi = t47;

    // 0x1813def9d: xor rsi, r15
    rsi = t48;

    // 0x1813defae: mov r9, rax
    r9 = v7332;

    // 0x1813defb1: xor r9, r8
    r9 = t49;

    // 0x1813defb4: imul r9, r8
    r9 = t50;

    // 0x1813defb8: mov rcx, r9
    rcx = v7572;

    // 0x1813defbb: shr rcx, 0x3c
    rcx = t51;

    // 0x1813defbf: mov rdx, r9
    rdx = v7572;

    // 0x1813defc2: shr rdx, 0x20
    rdx = t52;

    // 0x1813defc6: shr rdx, cl
    rdx = t53;

    // 0x1813defd3: xor rax, rsi
    rax = t54;

    // 0x1813defda: xor rdx, r9
    rdx = t55;

    // 0x1813defdd: imul rdx, r8
    rdx = t56;

    // 0x1813defe1: xor rdx, r15
    rdx = t57;

    // 0x1813defee: mov rdi, r10
    rdi = v6838;

    // 0x1813deff1: mov r8, r10
    r8 = v6838;

    // 0x1813deff4: xor r8, rsi
    r8 = v7639;

    // 0x1813deffb: mov rcx, r8
    rcx = v7652;

    // 0x1813df002: mov r9, r8
    r9 = v7652;

    // 0x1813df016: xor r11, rdx
    r11 = t58;

    // 0x1813df031: mov r8, r10
    r8 = v6838;

    // 0x1813df034: xor r8, rsi
    r8 = v7712;

    // 0x1813df03b: mov rcx, r8
    rcx = v7723;

    // 0x1813df042: mov rdx, r8
    rdx = v7723;

    // 0x1813df060: mov r8, r10
    r8 = v6838;

    // 0x1813df06a: xor r8, rsi
    r8 = v7770;

    // 0x1813df071: mov rcx, r8
    rcx = v7792;

    // 0x1813df078: mov r10, r8
    r10 = v7792;

    // 0x1813df0aa: mov r15, r14
    r15 = v6842;

    // 0x1813df0b9: mov rax, qword ptr [rbp - 0x30]
    rax = v7028;

    // 0x1813df0d0: xor rdi, r8
    rdi = v7903;

    // 0x1813df0d7: mov rcx, rdi
    rcx = v7912;

    // 0x1813df0de: mov r14, rdi
    r14 = v7912;

    // 0x1813df0f2: mov r10, rax
    r10 = v7885;

    // 0x1813df127: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1813df12f: and rax, rcx
    rax = t59;

    // 0x1813df143: mov rdx, rdi
    rdx = v7984;

    // 0x1813df146: or rdx, rax
    rdx = v8035;

    // 0x1813df149: mov rax, rdx
    rax = v8050;

    // 0x1813df15a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7463;

    // 0x1813df15e: or rdx, r11
    rdx = t60;

    // 0x1813df161: or rdx, qword ptr [rbp - 0x18]
    rdx = t61;

    // 0x1813df165: setne dl
    rdx = t62;

    // 0x1813df168: or dl, bl
    rdx = t63;

    // 0x1813df16a: and dl, cl
    rdx = t64;

    // 0x1813df16c: movzx ecx, dl
    rcx = t65;

    // 0x1813df16f: or rcx, rax
    rcx = v8115;

    // 0x1813df17c: imul rdx, rcx
    rdx = t66;

    // 0x1813df18a: add rcx, rdx
    rcx = t67;

    // 0x1813df1af: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1813df1bb: mov rcx, qword ptr [r12]
    rcx = v5592;

    // 0x1813df1c6: mov rax, qword ptr [r12 + 0x38]
    rax = v5877;

    // 0x1813df1cf: mov rax, qword ptr [r12 + 0x80]
    rax = v5893;

    // 0x1813df1de: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1813df1e6: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1813df1f5: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1813df204: mov rax, qword ptr [r12 + 0x120]
    rax = v6017;

    // 0x1813df213: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1813df241: mov r11, qword ptr [rbp - 0x80]
    r11 = v6840;

    // 0x1813df245: mov rax, r11
    rax = v8290;

    // 0x1813df248: and rax, rdi
    rax = t68;

    // 0x1813df24b: mov r8, rax
    r8 = v8294;

    // 0x1813df255: mov r12, r11
    r12 = v8290;

    // 0x1813df258: shr r12, 0x29
    r12 = t69;

    // 0x1813df261: lea rdx, [r11 + rax]
    rdx = t70;

    // 0x1813df265: and rdx, rdi
    rdx = t71;

    // 0x1813df26b: mov r14d, r12d
    r14 = t72;

    // 0x1813df26e: adc r14d, 0
    r14 = t73;

    // 0x1813df272: shl r14, 0x29
    r14 = t74;

    // 0x1813df276: or r14, rdx
    r14 = t75;

    // 0x1813df285: mov rsi, rdx
    rsi = v8377;

    // 0x1813df288: sub rsi, r14
    rsi = t76;

    // 0x1813df28e: imul rsi, rax
    rsi = v8381;

    // 0x1813df296: mov rsi, r15
    rsi = v7868;

    // 0x1813df2ae: mov rax, r13
    rax = v8286;

    // 0x1813df2b4: mov r10, rdx
    r10 = v8377;

    // 0x1813df2b7: imul rax, qword ptr [rbp - 0x28]
    rax = v8438;

    // 0x1813df2bc: lea rdx, [r11 + 0x920]
    rdx = t77;

    // 0x1813df2c3: and rdx, rdi
    rdx = t78;

    // 0x1813df2c9: mov r15d, r12d
    r15 = t79;

    // 0x1813df2cc: adc r15d, 0
    r15 = t80;

    // 0x1813df2d0: shl r15, 0x29
    r15 = t81;

    // 0x1813df2d4: sub rdx, r10
    rdx = t82;

    // 0x1813df2d7: sub rdx, rax
    rdx = t83;

    // 0x1813df2da: add rdx, r15
    rdx = t84;

    // 0x1813df2e2: add rdx, rax
    rdx = v8448;

    // 0x1813df305: mov rdi, rax
    rdi = v8551;

    // 0x1813df326: mov rax, qword ptr [rbp - 0x98]
    rax = v6838;

    // 0x1813df32d: xor rax, rsi
    rax = v8590;

    // 0x1813df334: mov rcx, rax
    rcx = v8601;

    // 0x1813df33b: mov r15, rax
    r15 = v8601;

    // 0x1813df345: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7028;

    // 0x1813df37a: mov rsi, r13
    rsi = v8286;

    // 0x1813df37d: xor rsi, rax
    rsi = v8679;

    // 0x1813df384: mov rcx, rsi
    rcx = v8690;

    // 0x1813df38b: mov rbx, rsi
    rbx = v8690;

    // 0x1813df3a2: mov r8, r13
    r8 = v8286;

    // 0x1813df3a5: xor r8, rsi
    r8 = v8726;

    // 0x1813df3ac: mov rcx, r8
    rcx = v8737;

    // 0x1813df3b3: mov r15, r8
    r15 = v8737;

    // 0x1813df3d5: mov rsi, r13
    rsi = v8286;

    // 0x1813df3d8: xor rsi, rax
    rsi = v8788;

    // 0x1813df3df: mov rcx, rsi
    rcx = v8799;

    // 0x1813df3e6: mov r8, rsi
    r8 = v8799;

    // 0x1813df3fd: mov rdi, rcx
    rdi = v8830;

    // 0x1813df42a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7868;

    // 0x1813df42e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6914;

    // 0x1813df442: sub rax, r10
    rax = v8914;

    // 0x1813df445: imul rax, rcx
    rax = v8916;

    // 0x1813df449: mov rcx, rdi
    rcx = v8837;

    // 0x1813df45d: mov r11, r13
    r11 = v8286;

    // 0x1813df460: xor r11, r8
    r11 = v8939;

    // 0x1813df467: mov rcx, r11
    rcx = v8950;

    // 0x1813df46e: mov r15, r11
    r15 = v8950;

    // 0x1813df478: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8391;

    // 0x1813df487: mov rcx, rsi
    rcx = v8894;

    // 0x1813df4bb: mov r8, r13
    r8 = v8286;

    // 0x1813df4be: xor r8, rsi
    r8 = v9048;

    // 0x1813df4c5: mov rcx, r8
    rcx = v9059;

    // 0x1813df4cc: mov rdi, r8
    rdi = v9059;

    // 0x1813df4d3: shr rdi, cl
    rdi = v9074;

    // 0x1813df4e4: add rax, r10
    rax = v8924;

    // 0x1813df4e7: mov rcx, rdi
    rcx = v9099;

    // 0x1813df505: add rdi, rax
    rdi = v9117;

    // 0x1813df508: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7603;

    // 0x1813df50c: or rcx, qword ptr [rbp - 0x20]
    rcx = t85;

    // 0x1813df510: mov rax, qword ptr [rbp - 0x38]
    rax = v7868;

    // 0x1813df514: mov r8, qword ptr [rbp - 0x10]
    r8 = v6884;

    // 0x1813df536: or rcx, qword ptr [rbp - 0xd0]
    rcx = t86;

    // 0x1813df53d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8563;

    // 0x1813df54c: sete al
    rax = t87;

    // 0x1813df54f: mov r11, rax
    r11 = v9244;

    // 0x1813df55c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7332;

    // 0x1813df563: xor rdx, rax
    rdx = t88;

    // 0x1813df566: imul rdx, rax
    rdx = t89;

    // 0x1813df56a: mov rcx, rdx
    rcx = v9259;

    // 0x1813df56d: shr rcx, 0x3c
    rcx = t90;

    // 0x1813df571: mov rsi, rdx
    rsi = v9259;

    // 0x1813df574: shr rsi, 0x20
    rsi = t91;

    // 0x1813df578: shr rsi, cl
    rsi = t92;

    // 0x1813df582: xor rsi, rdx
    rsi = t93;

    // 0x1813df585: imul rsi, rax
    rsi = t94;

    // 0x1813df589: xor rsi, qword ptr [rbp - 0x58]
    rsi = t95;

    // 0x1813df58d: sub rsi, rdi
    rsi = t96;

    // 0x1813df590: sub rsi, rbx
    rsi = v9324;

    // 0x1813df59d: add rdx, rsi
    rdx = t97;

    // 0x1813df5aa: mov r8, qword ptr [rbp - 0x98]
    r8 = v6838;

    // 0x1813df5b1: xor r8, rax
    r8 = v9350;

    // 0x1813df5b8: mov rcx, r8
    rcx = v9361;

    // 0x1813df5bf: mov rsi, r8
    rsi = v9361;

    // 0x1813df5e0: add rax, rdi
    rax = v9160;

    // 0x1813df5e3: mov rcx, rsi
    rcx = v9401;

    // 0x1813df5e9: sub rcx, rbx
    rcx = v9435;

    // 0x1813df5ec: sub rcx, rdx
    rcx = v9443;

    // 0x1813df5fc: mov r15, qword ptr [rbp - 0x88]
    r15 = v8035;

    // 0x1813df607: sub rcx, rdx
    rcx = v9451;

    // 0x1813df61e: add rax, rdx
    rax = v9493;

    // 0x1813df62e: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v7984;

    // 0x1813df639: add rcx, rdi
    rcx = v9511;

    // 0x1813df640: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8193;

    // 0x1813df644: sub r13, rsi
    r13 = t98;

    // 0x1813df647: or r14, qword ptr [rbp - 0x30]
    r14 = v8896;

    // 0x1813df64b: imul r13, r14
    r13 = v9546;

    // 0x1813df64f: add rsi, r13
    rsi = t99;

    // 0x1813df652: mov r11, qword ptr [rbp - 0x80]
    r11 = v6840;

    // 0x1813df656: lea rax, [r11 + 0x890]
    rax = t100;

    // 0x1813df65d: mov ecx, eax
    rcx = t101;

    // 0x1813df669: and rax, r8
    rax = t102;

    // 0x1813df670: mov rax, rcx
    rax = v9578;

    // 0x1813df673: or rax, 0x7f
    rax = t103;

    // 0x1813df677: neg rax
    rax = t104;

    // 0x1813df67a: lea rdx, [rcx + rax]
    rdx = t105;

    // 0x1813df67e: add rdx, 0x7f
    rdx = t106;

    // 0x1813df682: lea rax, [rcx + 0x7f]
    rax = t107;

    // 0x1813df68b: seta dil
    rdi = t108;

    // 0x1813df692: sbb edi, 0
    rdi = t109;

    // 0x1813df695: shl rdi, 0x29
    rdi = t110;

    // 0x1813df699: and rdx, r8
    rdx = t111;

    // 0x1813df69c: sub rdx, rsi
    rdx = t112;

    // 0x1813df69f: add rdx, rdi
    rdx = t113;

    // 0x1813df6a6: mov r10, qword ptr [rbp - 0x38]
    r10 = v7868;

    // 0x1813df6b5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8002;

    // 0x1813df6bc: sub rdi, rsi
    rdi = t114;

    // 0x1813df6bf: lea rax, [rsi + rdx]
    rax = v9565;

    // 0x1813df6c3: add r13, rdx
    r13 = v9561;

    // 0x1813df6c6: sub rdi, rdx
    rdi = v9719;

    // 0x1813df6c9: neg r13
    r13 = t115;

    // 0x1813df6cc: mov rcx, r13
    rcx = v9745;

    // 0x1813df6d4: add rax, rcx
    rax = v9727;

    // 0x1813df6d7: sub rdi, rcx
    rdi = v9737;

    // 0x1813df6da: sub r13, rcx
    r13 = v9745;

    // 0x1813df6e1: add rax, rdi
    rax = v9759;

    // 0x1813df6e4: sub r13, rdi
    r13 = v9775;

    // 0x1813df6eb: add r13, rax
    r13 = v9787;

    // 0x1813df6f8: mov r8, qword ptr [rbp - 0x20]
    r8 = v9231;

    // 0x1813df6fc: mov rax, r8
    rax = v9817;

    // 0x1813df711: lea rcx, [r8 + r15]
    rcx = v9815;

    // 0x1813df715: mov rdx, rcx
    rdx = v9850;

    // 0x1813df718: sub rcx, rdi
    rcx = v9850;

    // 0x1813df746: add rbx, r11
    rbx = t116;

    // 0x1813df749: add rbx, rax
    rbx = t117;

    // 0x1813df750: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7332;

    // 0x1813df757: sub rbx, rsi
    rbx = t118;

    // 0x1813df75a: imul rbx, r14
    rbx = v9929;

    // 0x1813df75e: add rsi, rbx
    rsi = t119;

    // 0x1813df761: mov rdi, r8
    rdi = v9817;

    // 0x1813df784: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8260;

    // 0x1813df792: mov r15, qword ptr [rbp - 0xe0]
    r15 = v8636;

    // 0x1813df7ac: mov rax, rdi
    rax = v10052;

    // 0x1813df7af: sub rax, rsi
    rax = t120;

    // 0x1813df7b2: mov r8, qword ptr [rbp - 0x18]
    r8 = v9198;

    // 0x1813df7ba: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8234;

    // 0x1813df7c1: sub rcx, rsi
    rcx = t121;

    // 0x1813df7c4: lea rdx, [rsi + rax]
    rdx = v9941;

    // 0x1813df7c8: add rbx, rax
    rbx = v9937;

    // 0x1813df7cb: sub rcx, rax
    rcx = v10077;

    // 0x1813df7ce: neg rbx
    rbx = t122;

    // 0x1813df7d1: mov rax, rbx
    rax = v10103;

    // 0x1813df7d9: add rdx, rax
    rdx = v10085;

    // 0x1813df7dc: sub rcx, rax
    rcx = v10095;

    // 0x1813df7df: sub rbx, rax
    rbx = v10103;

    // 0x1813df7e2: mov r11, qword ptr [rbp - 0x88]
    r11 = v8035;

    // 0x1813df7ed: add rdx, rcx
    rdx = v10117;

    // 0x1813df7f0: sub rbx, rcx
    rbx = v10133;

    // 0x1813df7f3: mov r10, qword ptr [rbp - 0xa8]
    r10 = v7984;

    // 0x1813df7fe: add rbx, rdx
    rbx = v10147;

    // 0x1813df80f: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8206;

    // 0x1813df816: sub rax, rsi
    rax = t123;

    // 0x1813df823: add rdx, rax
    rdx = t124;

    // 0x1813df826: imul rdx, r14
    rdx = v10198;

    // 0x1813df82e: mov rax, qword ptr [rbp - 0x58]
    rax = v9582;

    // 0x1813df839: adc r12d, 0
    r12 = t125;

    // 0x1813df83d: shl r12, 0x29
    r12 = t126;

    // 0x1813df841: or r12, rax
    r12 = t127;

    // 0x1813df847: shr r12, cl
    r12 = t128;

    // 0x1813df84a: mov rax, rsi
    rax = v10186;

    // 0x1813df84d: add rax, rdx
    rax = t129;

    // 0x1813df850: sub r12, rax
    r12 = t130;

    // 0x1813df857: add rdx, r12
    rdx = v10206;

    // 0x1813df85a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v8017;

    // 0x1813df861: sub rcx, rax
    rcx = t131;

    // 0x1813df864: sub rcx, r12
    rcx = v10292;

    // 0x1813df867: add r12, rax
    r12 = v10262;

    // 0x1813df86a: neg rdx
    rdx = t132;

    // 0x1813df86d: mov rax, rdx
    rax = v10316;

    // 0x1813df870: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9288;

    // 0x1813df878: sub rcx, rax
    rcx = v10300;

    // 0x1813df87b: sub rdx, rax
    rdx = v10316;

    // 0x1813df87e: add r12, rax
    r12 = v10308;

    // 0x1813df885: mov r9, r11
    r9 = v10141;

    // 0x1813df888: sub rdx, rcx
    rdx = v10340;

    // 0x1813df88b: add r12, rcx
    r12 = v10348;

    // 0x1813df892: add r12, rdx
    r12 = v10370;

    // 0x1813df895: mov rcx, rsi
    rcx = v10326;

    // 0x1813df898: or rcx, r8
    rcx = v10069;

    // 0x1813df89b: mov rdx, rcx
    rdx = v10392;

    // 0x1813df89e: mov rax, qword ptr [rbp - 0x108]
    rax = v8221;

    // 0x1813df8b7: add r8, rax
    r8 = v10401;

    // 0x1813df8ba: mov r15, qword ptr [rbp - 0x98]
    r15 = v6838;

    // 0x1813df8c1: mov r11, r15
    r11 = v10421;

    // 0x1813df8c4: sub r11, rax
    r11 = t133;

    // 0x1813df8d5: add r11, rax
    r11 = v10425;

    // 0x1813df8dc: add r8, r11
    r8 = v10413;

    // 0x1813df8df: sub rax, r11
    rax = v10435;

    // 0x1813df8e6: mov r9, r10
    r9 = v10163;

    // 0x1813df8e9: add rax, r8
    rax = v10451;

    // 0x1813df8ec: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8234;

    // 0x1813df8f3: sub rdx, qword ptr [rbp - 0x80]
    rdx = t134;

    // 0x1813df8f7: sub rdx, qword ptr [rbp - 0x40]
    rdx = t135;

    // 0x1813df8fb: mov rsi, rdx
    rsi = v10491;

    // 0x1813df908: add rdx, rsi
    rdx = t136;

    // 0x1813df90b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9017;

    // 0x1813df916: mov r8b, byte ptr [rbp - 1]
    r8 = t137;

    // 0x1813df91a: mov r10, qword ptr [rbp - 0x70]
    r10 = v9828;

    // 0x1813df925: mov r11, qword ptr [rbp - 0x118]
    r11 = v6801;

    // 0x1813df92c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9525;

    // 0x1813df949: mov r12, r11
    r12 = v10538;

    // 0x1813df94c: setne al
    rax = t138;

    // 0x1813df94f: or al, r8b
    rax = t138;

    // 0x1813df952: and al, r10b
    rax = t139;

    // 0x1813df955: mov rsi, qword ptr [rbp - 0x128]
    rsi = v8050;

    // 0x1813df95c: or rcx, rsi
    rcx = v10615;

    // 0x1813df962: or rcx, rax
    rcx = v10624;

    // 0x1813df969: add rdx, qword ptr [rbp - 0x60]
    rdx = v9908;

    // 0x1813df982: mov rbx, qword ptr [rbp - 0x120]
    rbx = v8247;

    // 0x1813df989: imul r8, rbx
    r8 = t140;

    // 0x1813df98d: mov r11, qword ptr [rbp - 0x90]
    r11 = v7374;

    // 0x1813df994: or r14, r11
    r14 = v9554;

    // 0x1813df997: imul r14, rbx
    r14 = v10660;

    // 0x1813df9a5: mov rdx, r14
    rdx = v10675;

    // 0x1813df9a8: imul rdx, r10
    rdx = t141;

    // 0x1813df9ac: add rdx, r8
    rdx = t142;

    // 0x1813df9af: imul r14, rax
    r14 = t143;

    // 0x1813df9b7: imul rax, rbx
    rax = t144;

    // 0x1813df9bb: add rax, r14
    rax = t145;

    // 0x1813df9be: add rax, rdi
    rax = t146;

    // 0x1813df9cb: imul rdi, rbx
    rdi = t147;

    // 0x1813df9cf: imul rbx, r10
    rbx = t148;

    // 0x1813df9d3: mov r8, qword ptr [rbp - 0x18]
    r8 = v9198;

    // 0x1813df9db: sub r14, rax
    r14 = v10695;

    // 0x1813df9de: add rdi, r14
    rdi = t149;

    // 0x1813df9e1: add rbx, r14
    rbx = t150;

    // 0x1813df9e4: mov r10, qword ptr [rbp - 0x10]
    r10 = v9288;

    // 0x1813df9ec: sub rbx, rdi
    rbx = v10753;

    // 0x1813df9f3: add rax, rdx
    rax = v10687;

    // 0x1813df9f6: add rax, rdi
    rax = v10779;

    // 0x1813df9f9: add rax, rbx
    rax = v10787;

    // 0x1813dfa04: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9231;

    // 0x1813dfa08: sub r15, rdx
    r15 = v10421;

    // 0x1813dfa0f: add r15, rdx
    r15 = v10814;

    // 0x1813dfa1a: mov rax, qword ptr [rbp - 0x130]
    rax = v8140;

    // 0x1813dfa33: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8180;

    // 0x1813dfa41: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v9041;

    // 0x1813dfa4c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9401;

    // 0x1813dfa53: sub rdx, rax
    rdx = v10888;

    // 0x1813dfa6d: add rdx, rax
    rdx = v10914;

    // 0x1813dfa70: mov rbx, r9
    rbx = v10471;

    // 0x1813dfa77: add rdx, rcx
    rdx = v10916;

    // 0x1813dfaaf: add rax, rcx
    rax = v10976;

    // 0x1813dfab2: imul rax, qword ptr [rbp - 0x30]
    rax = v10978;

    // 0x1813dfacb: sub rcx, rdx
    rcx = v10990;

    // 0x1813dfadf: sub rcx, rsi
    rcx = v11012;

    // 0x1813dfaf3: sub rcx, rdi
    rcx = v11034;

    // 0x1813dfb0b: sub rcx, r8
    rcx = v11056;

    // 0x1813dfb26: add rax, rdx
    rax = v11100;

    // 0x1813dfb29: add rax, rsi
    rax = v11108;

    // 0x1813dfb2c: add rax, rdi
    rax = v11116;

    // 0x1813dfb2f: add rax, r8
    rax = v11124;

    // 0x1813dfb32: add rax, r9
    rax = v11132;

    // 0x1813dfb4d: pop rbp
    rbp = v6811;

    // 0x180399e8b: mov rsp, r12
    rsp = v10597;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9807;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10169;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10382;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10473;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10637;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10795;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10828;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v10847;

    // 0x180399e9b: call qword ptr [rax + 0x168]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t151;
    *(uint8_t*)0x7fff001fee4e = t152;
    *(uint8_t*)0x7fff001fee4d = t153;
    *(uint8_t*)0x7fff001fee4c = t154;
    *(uint8_t*)0x7fff001fee4b = t155;
    *(uint8_t*)0x7fff001fee4a = t156;
    *(uint8_t*)0x7fff001fee49 = t157;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t158;
    *(uint8_t*)0x7fff001fee7e = t159;
    *(uint8_t*)0x7fff001fee7d = t160;
    *(uint8_t*)0x7fff001fee7c = t161;
    *(uint8_t*)0x7fff001fee7b = t162;
    *(uint8_t*)0x7fff001fee7a = t163;
    *(uint8_t*)0x7fff001fee79 = t164;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t165;
    *(uint8_t*)0x7fff001fee26 = t166;
    *(uint8_t*)0x7fff001fee25 = t167;
    *(uint8_t*)0x7fff001fee24 = t168;
    *(uint8_t*)0x7fff001fee23 = t169;
    *(uint8_t*)0x7fff001fee22 = t170;
    *(uint8_t*)0x7fff001fee21 = t171;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t172;
    *(uint8_t*)0x7fff001feebe = t173;
    *(uint8_t*)0x7fff001feebd = t174;
    *(uint8_t*)0x7fff001feebc = t175;
    *(uint8_t*)0x7fff001feebb = t176;
    *(uint8_t*)0x7fff001feeba = t177;
    *(uint8_t*)0x7fff001feeb9 = t178;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t179;
    *(uint8_t*)0x7fff001feec6 = t180;
    *(uint8_t*)0x7fff001feec5 = t181;
    *(uint8_t*)0x7fff001feec4 = t182;
    *(uint8_t*)0x7fff001feec3 = t183;
    *(uint8_t*)0x7fff001feec2 = t184;
    *(uint8_t*)0x7fff001feec1 = t185;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t186;
    *(uint8_t*)0x7fff001feee6 = t187;
    *(uint8_t*)0x7fff001feee5 = t188;
    *(uint8_t*)0x7fff001feee4 = t189;
    *(uint8_t*)0x7fff001feee3 = t190;
    *(uint8_t*)0x7fff001feee2 = t191;
    *(uint8_t*)0x7fff001feee1 = t192;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t193;
    *(uint8_t*)0x7fff001feefe = t194;
    *(uint8_t*)0x7fff001feefd = t195;
    *(uint8_t*)0x7fff001feefc = t196;
    *(uint8_t*)0x7fff001feefb = t197;
    *(uint8_t*)0x7fff001feefa = t198;
    *(uint8_t*)0x7fff001feef9 = t199;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t200;
    *(uint8_t*)0x7fff001fef0e = t201;
    *(uint8_t*)0x7fff001fef0d = t202;
    *(uint8_t*)0x7fff001fef0c = t203;
    *(uint8_t*)0x7fff001fef0b = t204;
    *(uint8_t*)0x7fff001fef0a = t205;
    *(uint8_t*)0x7fff001fef09 = t206;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t207;
    *(uint8_t*)0x7fff001fef36 = t208;
    *(uint8_t*)0x7fff001fef35 = t209;
    *(uint8_t*)0x7fff001fef34 = t210;
    *(uint8_t*)0x7fff001fef33 = t211;
    *(uint8_t*)0x7fff001fef32 = t212;
    *(uint8_t*)0x7fff001fef31 = t213;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t214;
    *(uint8_t*)0x7fff001fef66 = t215;
    *(uint8_t*)0x7fff001fef65 = t216;
    *(uint8_t*)0x7fff001fef64 = t217;
    *(uint8_t*)0x7fff001fef63 = t218;
    *(uint8_t*)0x7fff001fef62 = t219;
    *(uint8_t*)0x7fff001fef61 = t220;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t221;
    *(uint8_t*)0x7fff001fef7e = t222;
    *(uint8_t*)0x7fff001fef7d = t223;
    *(uint8_t*)0x7fff001fef7c = t224;
    *(uint8_t*)0x7fff001fef7b = t225;
    *(uint8_t*)0x7fff001fef7a = t226;
    *(uint8_t*)0x7fff001fef79 = t227;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t228;
    *(uint8_t*)0x7fff001fefbe = t229;
    *(uint8_t*)0x7fff001fefbd = t230;
    *(uint8_t*)0x7fff001fefbc = t231;
    *(uint8_t*)0x7fff001fefbb = t232;
    *(uint8_t*)0x7fff001fefba = t233;
    *(uint8_t*)0x7fff001fefb9 = t234;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180403aba: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18168e8ea: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18168e8fb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809d4bfa: push rbp
    *(uint8_t*)0x7fff001fee37 = t228;
    *(uint8_t*)0x7fff001fee36 = t229;
    *(uint8_t*)0x7fff001fee35 = t230;
    *(uint8_t*)0x7fff001fee34 = t231;
    *(uint8_t*)0x7fff001fee33 = t232;
    *(uint8_t*)0x7fff001fee32 = t233;
    *(uint8_t*)0x7fff001fee31 = t234;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809d4c0a: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x1809d4c30: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9bfba15f95b292b6;

    // 0x1809d4c41: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t235;
    *(uint8_t*)0x7fff001fed06 = t236;
    *(uint8_t*)0x7fff001fed05 = t237;
    *(uint8_t*)0x7fff001fed04 = t238;
    *(uint8_t*)0x7fff001fed03 = t239;
    *(uint8_t*)0x7fff001fed02 = t240;
    *(uint8_t*)0x7fff001fed01 = t241;
    *(uint64_t*)0x7fff001fed00 = v2832;

    // 0x1809d4c54: cmp r14, rax
    *(bytes<0>*)<sym> = 0xef1bea29a9e151c6;

    // 0x1809d4c5a: mov dword ptr [rbp - 0x14], edx
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x1809d4c67: cmp r14, rax
    *(bytes<0>*)<sym> = 0xef1bea29a9e151c5;

    // 0x1809d4c6d: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1809d4ccc: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2991;

    // 0x1809d4cf7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3049;

    // 0x1809d4d07: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4ed849a31c8d883e;

    // 0x1809d4d27: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1809d4db1: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d4dbb: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x1809d4dce: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3129;

    // 0x1809d4df7: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v3258;

    // 0x1809d4e0a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d4e13: mov dword ptr [rbp - 0x4c], edx
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x1809d4e55: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d4e60: mov dword ptr [rbp - 0x44], ecx
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x1809d4e65: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3488;

    // 0x1809d4f57: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v3771;

    // 0x1809d4f61: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3085;

    // 0x1809d4fb3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdb34597204f2b598;

    // 0x1809d4fc3: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3908;

    // 0x1809d5034: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4047;

    // 0x1809d505b: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v4090;

    // 0x1809d5068: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1809d50ae: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v4195;

    // 0x1809d50ba: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1809d50fb: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v4291;

    // 0x1809d5108: mov dword ptr [rbp - 0x3c], ecx
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1809d5137: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4369;

    // 0x1809d5145: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v4398;

    // 0x1809d521d: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v4034;

    // 0x1809d5234: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4677;

    // 0x1809d5283: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x240f71d729d230bf;

    // 0x1809d52b8: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v4833;

    // 0x1809d52c9: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v4862;

    // 0x1809d52d3: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v4456;

    // 0x1809d52dd: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v4694;

    // 0x1809d5350: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v5032;

    // 0x1809d5374: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5076;

    // 0x1809d538c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xaa83879d9d5e01d3;

    // 0x1809d5396: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5119;

    // 0x1809d53a2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t242;
    *(uint8_t*)0x7fff001fed8e = t243;
    *(uint8_t*)0x7fff001fed8d = t244;
    *(uint8_t*)0x7fff001fed8c = t245;
    *(uint8_t*)0x7fff001fed8b = t246;
    *(uint8_t*)0x7fff001fed8a = t247;
    *(uint8_t*)0x7fff001fed89 = t248;
    *(uint64_t*)0x7fff001fed88 = v5134;

    // 0x1809d53ad: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t249;
    *(uint8_t*)0x7fff001fed7e = t250;
    *(uint8_t*)0x7fff001fed7d = t251;
    *(uint8_t*)0x7fff001fed7c = t252;
    *(uint8_t*)0x7fff001fed7b = t253;
    *(uint8_t*)0x7fff001fed7a = t254;
    *(uint8_t*)0x7fff001fed79 = t255;
    *(uint64_t*)0x7fff001fed78 = v5147;

    // 0x1809d53bb: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t256;
    *(uint8_t*)0x7fff001fed6e = t257;
    *(uint8_t*)0x7fff001fed6d = t258;
    *(uint8_t*)0x7fff001fed6c = t259;
    *(uint8_t*)0x7fff001fed6b = t260;
    *(uint8_t*)0x7fff001fed6a = t261;
    *(uint8_t*)0x7fff001fed69 = t262;
    *(uint64_t*)0x7fff001fed68 = v5160;

    // 0x1809d53d0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t263;
    *(uint8_t*)0x7fff001fed56 = t264;
    *(uint8_t*)0x7fff001fed55 = t265;
    *(uint8_t*)0x7fff001fed54 = t266;
    *(uint8_t*)0x7fff001fed53 = t267;
    *(uint8_t*)0x7fff001fed52 = t268;
    *(uint8_t*)0x7fff001fed51 = t269;
    *(uint64_t*)0x7fff001fed50 = v5175;

    // 0x1809d53e5: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5190;

    // 0x1809d53fe: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5207;

    // 0x1809d540c: mov dword ptr [rbp - 0x34], r11d
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1809d5447: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5275;

    // 0x1809d5460: mov byte ptr [r11 + rcx], r13b
    *(uint8_t*)0x7fff001fecf0 = 0xc2;

    // 0x1809d547b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3dfe6a5ff2047bdc;

    // 0x1809d5485: mov dword ptr [rbp - 0x28], r8d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1809d54c8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7102b5948105be53;

    // 0x1809d554f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5570;

    // 0x1809d5556: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v5592;

    // 0x1809d5672: mov qword ptr [rcx], r12
    *(uint64_t*)0x7fff001fee40 = v5592;

    // 0x1809d5675: mov qword ptr [rcx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t270;
    *(uint8_t*)0x7fff001fee7e = t271;
    *(uint8_t*)0x7fff001fee7d = t272;
    *(uint8_t*)0x7fff001fee7c = t273;
    *(uint8_t*)0x7fff001fee7b = t274;
    *(uint8_t*)0x7fff001fee7a = t275;
    *(uint8_t*)0x7fff001fee79 = t276;
    *(uint64_t*)0x7fff001fee78 = v5877;

    // 0x1809d5679: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t277;
    *(uint8_t*)0x7fff001feebe = t278;
    *(uint8_t*)0x7fff001feebd = t279;
    *(uint8_t*)0x7fff001feebc = t280;
    *(uint8_t*)0x7fff001feebb = t281;
    *(uint8_t*)0x7fff001feeba = t282;
    *(uint8_t*)0x7fff001feeb9 = t283;
    *(uint64_t*)0x7fff001feeb8 = v5885;

    // 0x1809d567d: mov qword ptr [rcx + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t284;
    *(uint8_t*)0x7fff001feec6 = t285;
    *(uint8_t*)0x7fff001feec5 = t286;
    *(uint8_t*)0x7fff001feec4 = t287;
    *(uint8_t*)0x7fff001feec3 = t288;
    *(uint8_t*)0x7fff001feec2 = t289;
    *(uint8_t*)0x7fff001feec1 = t290;
    *(uint64_t*)0x7fff001feec0 = v5893;

    // 0x1809d569a: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
    *(uint64_t*)0x7fff001fef60 = v6017;

    // 0x1809d5735: mov r9d, esi
    *(bytes<0>*)<sym> = t298;

    // 0x1809d5738: sub r9d, r8d
    *(bytes<0>*)<sym> = t299;

    // 0x1809d5757: mov dword ptr [rcx + 0x198], r8d
    *(uint32_t*)0x7fff001fefd8 = 0x64fa7e1;

    // 0x1809d577f: sub esi, edi
    *(bytes<0>*)<sym> = t300;

    // 0x1809d5797: mov dword ptr [rcx + 0x19c], edi
    *(uint32_t*)0x7fff001fefdc = 0x720cc364;

    // 0x1809d57e2: mov dword ptr [rcx + 0x1a0], ebx
    *(uint32_t*)0x7fff001fefe0 = 0x15921d96;

    // 0x1809d5804: mov dword ptr [rcx + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x84533c47;

    // 0x1809d5817: mov dword ptr [rcx + 0x1a8], 0x59002c17
    *(uint8_t*)0x7fff001fefeb = 0x59;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x2c;
    *(uint8_t*)0x7fff001fefe8 = 0x17;
    *(uint32_t*)0x7fff001fefe8 = 0x59002c17;

    // 0x1809d5824: mov qword ptr [rcx + 0x1ac], rax
    *(uint8_t*)0x7fff001feff3 = 0xf5;
    *(uint8_t*)0x7fff001feff2 = 0xdf;
    *(uint8_t*)0x7fff001feff1 = 0xd4;
    *(uint8_t*)0x7fff001feff0 = 0xaf;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0xad;
    *(uint8_t*)0x7fff001fefed = 0xd9;
    *(uint64_t*)0x7fff001fefec = v6570;

    // 0x1813ded37: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v6811;

    // 0x1813ded71: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x948319218cb30903;

    // 0x1813ded84: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x948319218cb30904;

    // 0x1813ded8a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6884;

    // 0x1813ded9a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2ad1013710665b10;

    // 0x1813deda1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6914;

    // 0x1813dedaf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2ad1013710665b0f;

    // 0x1813dedb5: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1813dedc4: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t308;
    *(uint8_t*)0x7fff001fedb6 = t309;
    *(uint8_t*)0x7fff001fedb5 = t310;
    *(uint8_t*)0x7fff001fedb4 = t311;
    *(uint8_t*)0x7fff001fedb3 = t312;
    *(uint8_t*)0x7fff001fedb2 = t313;
    *(uint8_t*)0x7fff001fedb1 = t314;
    *(uint64_t*)0x7fff001fedb0 = v6840;

    // 0x1813dedf1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x80669f5e2e2c045c;

    // 0x1813dedf7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7028;

    // 0x1813dee92: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7088;

    // 0x1813deee6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x369b4cdaf244192d;

    // 0x1813def1c: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7374;

    // 0x1813def66: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t315;
    *(uint8_t*)0x7fff001fee16 = t316;
    *(uint8_t*)0x7fff001fee15 = t317;
    *(uint8_t*)0x7fff001fee14 = t318;
    *(uint8_t*)0x7fff001fee13 = t319;
    *(uint8_t*)0x7fff001fee12 = t320;
    *(uint8_t*)0x7fff001fee11 = t321;
    *(uint64_t*)0x7fff001fee10 = v7463;

    // 0x1813def77: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t322;
    *(uint8_t*)0x7fff001fed86 = t323;
    *(uint8_t*)0x7fff001fed85 = t324;
    *(uint8_t*)0x7fff001fed84 = t325;
    *(uint8_t*)0x7fff001fed83 = t326;
    *(uint8_t*)0x7fff001fed82 = t327;
    *(uint8_t*)0x7fff001fed81 = t328;
    *(uint64_t*)0x7fff001fed80 = v7332;

    // 0x1813defa0: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t329;
    *(uint8_t*)0x7fff001fedde = t330;
    *(uint8_t*)0x7fff001feddd = t331;
    *(uint8_t*)0x7fff001feddc = t332;
    *(uint8_t*)0x7fff001feddb = t333;
    *(uint8_t*)0x7fff001fedda = t334;
    *(uint8_t*)0x7fff001fedd9 = t335;
    *(uint64_t*)0x7fff001fedd8 = v7399;

    // 0x1813defd6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t336;
    *(uint8_t*)0x7fff001fee1e = t337;
    *(uint8_t*)0x7fff001fee1d = t338;
    *(uint8_t*)0x7fff001fee1c = t339;
    *(uint8_t*)0x7fff001fee1b = t340;
    *(uint8_t*)0x7fff001fee1a = t341;
    *(uint8_t*)0x7fff001fee19 = t342;
    *(uint64_t*)0x7fff001fee18 = v7603;

    // 0x1813df019: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t343;
    *(uint8_t*)0x7fff001fed66 = t344;
    *(uint8_t*)0x7fff001fed65 = t345;
    *(uint8_t*)0x7fff001fed64 = t346;
    *(uint8_t*)0x7fff001fed63 = t347;
    *(uint8_t*)0x7fff001fed62 = t348;
    *(uint8_t*)0x7fff001fed61 = t349;
    *(uint64_t*)0x7fff001fed60 = v7683;

    // 0x1813df063: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6838;

    // 0x1813df099: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v7708;

    // 0x1813df102: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaec38659a1213266;

    // 0x1813df114: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7984;

    // 0x1813df123: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8002;

    // 0x1813df132: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t350;
    *(uint8_t*)0x7fff001fed26 = t351;
    *(uint8_t*)0x7fff001fed25 = t352;
    *(uint8_t*)0x7fff001fed24 = t353;
    *(uint8_t*)0x7fff001fed23 = t354;
    *(uint8_t*)0x7fff001fed22 = t355;
    *(uint8_t*)0x7fff001fed21 = t356;
    *(uint64_t*)0x7fff001fed20 = v8017;

    // 0x1813df13c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8035;

    // 0x1813df14c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8050;

    // 0x1813df16c: movzx ecx, dl
    *(bytes<0>*)<sym> = t357;
    *(bytes<0>*)<sym> = t358;

    // 0x1813df196: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8140;

    // 0x1813df1b4: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v8161;

    // 0x1813df1bf: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x64;
    *(uint8_t*)0x7fff001fed76 = 0xbc;
    *(uint8_t*)0x7fff001fed75 = 0x9a;
    *(uint8_t*)0x7fff001fed74 = 0x80;
    *(uint8_t*)0x7fff001fed73 = 0xac;
    *(uint8_t*)0x7fff001fed72 = 0x92;
    *(uint8_t*)0x7fff001fed71 = 0xdb;
    *(uint64_t*)0x7fff001fed70 = v8180;

    // 0x1813df1cb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t359;
    *(uint8_t*)0x7fff001fedf6 = t360;
    *(uint8_t*)0x7fff001fedf5 = t361;
    *(uint8_t*)0x7fff001fedf4 = t362;
    *(uint8_t*)0x7fff001fedf3 = t363;
    *(uint8_t*)0x7fff001fedf2 = t364;
    *(uint8_t*)0x7fff001fedf1 = t365;
    *(uint64_t*)0x7fff001fedf0 = v8193;

    // 0x1813df1d7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t366;
    *(uint8_t*)0x7fff001fed36 = t367;
    *(uint8_t*)0x7fff001fed35 = t368;
    *(uint8_t*)0x7fff001fed34 = t369;
    *(uint8_t*)0x7fff001fed33 = t370;
    *(uint8_t*)0x7fff001fed32 = t371;
    *(uint8_t*)0x7fff001fed31 = t372;
    *(uint64_t*)0x7fff001fed30 = v8206;

    // 0x1813df1ee: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t373;
    *(uint8_t*)0x7fff001fed2e = t374;
    *(uint8_t*)0x7fff001fed2d = t375;
    *(uint8_t*)0x7fff001fed2c = t376;
    *(uint8_t*)0x7fff001fed2b = t377;
    *(uint8_t*)0x7fff001fed2a = t378;
    *(uint8_t*)0x7fff001fed29 = t379;
    *(uint64_t*)0x7fff001fed28 = v8221;

    // 0x1813df1fd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t380;
    *(uint8_t*)0x7fff001fed7e = t381;
    *(uint8_t*)0x7fff001fed7d = t382;
    *(uint8_t*)0x7fff001fed7c = t383;
    *(uint8_t*)0x7fff001fed7b = t384;
    *(uint8_t*)0x7fff001fed7a = t385;
    *(uint8_t*)0x7fff001fed79 = t386;
    *(uint64_t*)0x7fff001fed78 = v8234;

    // 0x1813df20c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t387;
    *(uint8_t*)0x7fff001fed16 = t388;
    *(uint8_t*)0x7fff001fed15 = t389;
    *(uint8_t*)0x7fff001fed14 = t390;
    *(uint8_t*)0x7fff001fed13 = t391;
    *(uint8_t*)0x7fff001fed12 = t392;
    *(uint8_t*)0x7fff001fed11 = t393;
    *(uint64_t*)0x7fff001fed10 = v8247;

    // 0x1813df21b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t394;
    *(uint8_t*)0x7fff001fed46 = t395;
    *(uint8_t*)0x7fff001fed45 = t396;
    *(uint8_t*)0x7fff001fed44 = t397;
    *(uint8_t*)0x7fff001fed43 = t398;
    *(uint8_t*)0x7fff001fed42 = t399;
    *(uint8_t*)0x7fff001fed41 = t400;
    *(uint64_t*)0x7fff001fed40 = v8260;

    // 0x1813df22c: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v6801;

    // 0x1813df24e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t401;
    *(uint8_t*)0x7fff001fed3e = t402;
    *(uint8_t*)0x7fff001fed3d = t403;
    *(uint8_t*)0x7fff001fed3c = t404;
    *(uint8_t*)0x7fff001fed3b = t405;
    *(uint8_t*)0x7fff001fed3a = t406;
    *(uint8_t*)0x7fff001fed39 = t407;
    *(uint64_t*)0x7fff001fed38 = v8294;

    // 0x1813df268: cmp rdx, rax
    *(bytes<0>*)<sym> = t408;

    // 0x1813df26b: mov r14d, r12d
    *(bytes<0>*)<sym> = t409;

    // 0x1813df26e: adc r14d, 0
    *(bytes<0>*)<sym> = t410;

    // 0x1813df292: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t411;
    *(uint8_t*)0x7fff001fede6 = t412;
    *(uint8_t*)0x7fff001fede5 = t413;
    *(uint8_t*)0x7fff001fede4 = t414;
    *(uint8_t*)0x7fff001fede3 = t415;
    *(uint8_t*)0x7fff001fede2 = t416;
    *(uint8_t*)0x7fff001fede1 = t417;
    *(uint64_t*)0x7fff001fede0 = v8391;

    // 0x1813df299: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x72;
    *(uint8_t*)0x7fff001fedfe = 0xc;
    *(uint8_t*)0x7fff001fedfd = 0xc3;
    *(uint8_t*)0x7fff001fedfc = 0x64;
    *(uint8_t*)0x7fff001fedfb = 0x6;
    *(uint8_t*)0x7fff001fedfa = 0x4f;
    *(uint8_t*)0x7fff001fedf9 = 0xa7;
    *(uint64_t*)0x7fff001fedf8 = v7868;

    // 0x1813df2c6: cmp rdx, r8
    *(bytes<0>*)<sym> = t418;

    // 0x1813df2c9: mov r15d, r12d
    *(bytes<0>*)<sym> = t409;

    // 0x1813df2cc: adc r15d, 0
    *(bytes<0>*)<sym> = t419;

    // 0x1813df312: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8563;

    // 0x1813df351: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8636;

    // 0x1813df400: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xe5;
    *(uint8_t*)0x7fff001fed4e = 0x62;
    *(uint8_t*)0x7fff001fed4d = 0xda;
    *(uint8_t*)0x7fff001fed4c = 0xf7;
    *(uint8_t*)0x7fff001fed4b = 0x2b;
    *(uint8_t*)0x7fff001fed4a = 0xa8;
    *(uint8_t*)0x7fff001fed49 = 0x1e;
    *(uint64_t*)0x7fff001fed48 = v8830;

    // 0x1813df41e: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xd9;
    *(uint8_t*)0x7fff001fedce = 0x33;
    *(uint8_t*)0x7fff001fedcd = 0xe4;
    *(uint8_t*)0x7fff001fedcc = 0xb4;
    *(uint8_t*)0x7fff001fedcb = 0xa9;
    *(uint8_t*)0x7fff001fedca = 0x7e;
    *(uint8_t*)0x7fff001fedc9 = 0x6c;
    *(uint64_t*)0x7fff001fedc8 = v8870;

    // 0x1813df434: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8896;

    // 0x1813df47c: mov dword ptr [rcx + r14], r9d
    *(uint32_t*)0x7fff001fed90 = 0x6aa55499;

    // 0x1813df49d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x32;
    *(uint8_t*)0x7fff001fede6 = 0xab;
    *(uint8_t*)0x7fff001fede5 = 0xc6;
    *(uint8_t*)0x7fff001fede4 = 0xfc;
    *(uint8_t*)0x7fff001fede3 = 0xab;
    *(uint8_t*)0x7fff001fede2 = 0x12;
    *(uint8_t*)0x7fff001fede1 = 0x2;
    *(uint64_t*)0x7fff001fede0 = v9017;

    // 0x1813df4e0: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x9;
    *(uint8_t*)0x7fff001fedbe = 0x52;
    *(uint8_t*)0x7fff001fedbd = 0x77;
    *(uint8_t*)0x7fff001fedbc = 0xd8;
    *(uint8_t*)0x7fff001fedbb = 0x13;
    *(uint8_t*)0x7fff001fedba = 0x2;
    *(uint8_t*)0x7fff001fedb9 = 0xc1;
    *(uint64_t*)0x7fff001fedb8 = v9099;

    // 0x1813df4fe: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9041;

    // 0x1813df530: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9198;

    // 0x1813df548: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9231;

    // 0x1813df57e: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9288;

    // 0x1813df5d4: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x8;
    *(uint8_t*)0x7fff001fedee = 0xe4;
    *(uint8_t*)0x7fff001feded = 0x48;
    *(uint8_t*)0x7fff001fedec = 0x55;
    *(uint8_t*)0x7fff001fedeb = 0xf8;
    *(uint8_t*)0x7fff001fedea = 0x40;
    *(uint8_t*)0x7fff001fede9 = 0xd1;
    *(uint64_t*)0x7fff001fede8 = v9401;

    // 0x1813df63c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x73;
    *(uint8_t*)0x7fff001fee0e = 0x28;
    *(uint8_t*)0x7fff001fee0d = 0x87;
    *(uint8_t*)0x7fff001fee0c = 0x2b;
    *(uint8_t*)0x7fff001fee0b = 0x6b;
    *(uint8_t*)0x7fff001fee0a = 0x3;
    *(uint8_t*)0x7fff001fee09 = 0xba;
    *(uint64_t*)0x7fff001fee08 = v9525;

    // 0x1813df65d: mov ecx, eax
    *(bytes<0>*)<sym> = t420;

    // 0x1813df66c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t421;
    *(uint8_t*)0x7fff001fedde = t422;
    *(uint8_t*)0x7fff001feddd = t423;
    *(uint8_t*)0x7fff001feddc = t424;
    *(uint8_t*)0x7fff001feddb = t425;
    *(uint8_t*)0x7fff001fedda = t426;
    *(uint8_t*)0x7fff001fedd9 = t427;
    *(uint64_t*)0x7fff001fedd8 = v9582;

    // 0x1813df688: cmp rcx, rax
    *(bytes<0>*)<sym> = t428;

    // 0x1813df68f: cmp rax, rdx
    *(bytes<0>*)<sym> = t429;

    // 0x1813df692: sbb edi, 0
    *(bytes<0>*)<sym> = t430;

    // 0x1813df706: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9828;

    // 0x1813df738: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x6c;
    *(uint8_t*)0x7fff001fedf6 = 0x9c;
    *(uint8_t*)0x7fff001fedf5 = 0x44;
    *(uint8_t*)0x7fff001fedf4 = 0x96;
    *(uint8_t*)0x7fff001fedf3 = 0xfe;
    *(uint8_t*)0x7fff001fedf2 = 0xd7;
    *(uint8_t*)0x7fff001fedf1 = 0x1f;
    *(uint64_t*)0x7fff001fedf0 = v9880;

    // 0x1813df74c: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t431;
    *(uint8_t*)0x7fff001fedd6 = t432;
    *(uint8_t*)0x7fff001fedd5 = t433;
    *(uint8_t*)0x7fff001fedd4 = t434;
    *(uint8_t*)0x7fff001fedd3 = t435;
    *(uint8_t*)0x7fff001fedd2 = t436;
    *(uint8_t*)0x7fff001fedd1 = t437;
    *(uint64_t*)0x7fff001fedd0 = v9908;

    // 0x1813df775: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813df77e: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813df799: mov qword ptr [r15 + r11], rdx
    *(uint8_t*)0x7fff001fed97 = t438;
    *(uint8_t*)0x7fff001fed96 = t439;
    *(uint8_t*)0x7fff001fed95 = t440;
    *(uint8_t*)0x7fff001fed94 = t441;
    *(uint8_t*)0x7fff001fed93 = t442;
    *(uint8_t*)0x7fff001fed92 = t443;
    *(uint8_t*)0x7fff001fed91 = t444;
    *(uint64_t*)0x7fff001fed90 = v10012;

    // 0x1813df832: cmp rax, qword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t445;

    // 0x1813df839: adc r12d, 0
    *(bytes<0>*)<sym> = t446;

    // 0x1813df930: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = 0x73;
    *(uint8_t*)0x7fff001fee46 = 0x28;
    *(uint8_t*)0x7fff001fee45 = 0x87;
    *(uint8_t*)0x7fff001fee44 = 0x2b;
    *(uint8_t*)0x7fff001fee43 = 0x6b;
    *(uint8_t*)0x7fff001fee42 = 0x3;
    *(uint8_t*)0x7fff001fee41 = 0xba;
    *(uint64_t*)0x7fff001fee40 = v10540;

    // 0x1813df933: mov qword ptr [r11 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t447;
    *(uint8_t*)0x7fff001fee7e = t448;
    *(uint8_t*)0x7fff001fee7d = t449;
    *(uint8_t*)0x7fff001fee7c = t450;
    *(uint8_t*)0x7fff001fee7b = t451;
    *(uint8_t*)0x7fff001fee7a = t452;
    *(uint8_t*)0x7fff001fee79 = t453;
    *(uint64_t*)0x7fff001fee78 = v9807;

    // 0x1813df937: mov qword ptr [r11 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t454;
    *(uint8_t*)0x7fff001feebe = t455;
    *(uint8_t*)0x7fff001feebd = t456;
    *(uint8_t*)0x7fff001feebc = t457;
    *(uint8_t*)0x7fff001feebb = t458;
    *(uint8_t*)0x7fff001feeba = t459;
    *(uint8_t*)0x7fff001feeb9 = t460;
    *(uint64_t*)0x7fff001feeb8 = v10169;

    // 0x1813df93b: mov qword ptr [r11 + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t461;
    *(uint8_t*)0x7fff001feec6 = t462;
    *(uint8_t*)0x7fff001feec5 = t463;
    *(uint8_t*)0x7fff001feec4 = t464;
    *(uint8_t*)0x7fff001feec3 = t465;
    *(uint8_t*)0x7fff001feec2 = t466;
    *(uint8_t*)0x7fff001feec1 = t467;
    *(uint64_t*)0x7fff001feec0 = v10382;

    // 0x1813df942: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t468;
    *(uint8_t*)0x7fff001fef0e = t469;
    *(uint8_t*)0x7fff001fef0d = t470;
    *(uint8_t*)0x7fff001fef0c = t471;
    *(uint8_t*)0x7fff001fef0b = t472;
    *(uint8_t*)0x7fff001fef0a = t473;
    *(uint8_t*)0x7fff001fef09 = t474;
    *(uint64_t*)0x7fff001fef08 = v10473;

    // 0x1813df96d: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t475;
    *(uint8_t*)0x7fff001fef36 = t476;
    *(uint8_t*)0x7fff001fef35 = t477;
    *(uint8_t*)0x7fff001fef34 = t478;
    *(uint8_t*)0x7fff001fef33 = t479;
    *(uint8_t*)0x7fff001fef32 = t480;
    *(uint8_t*)0x7fff001fef31 = t481;
    *(uint64_t*)0x7fff001fef30 = v10637;

    // 0x1813df9fc: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t482;
    *(uint8_t*)0x7fff001fef66 = t483;
    *(uint8_t*)0x7fff001fef65 = t484;
    *(uint8_t*)0x7fff001fef64 = t485;
    *(uint8_t*)0x7fff001fef63 = t486;
    *(uint8_t*)0x7fff001fef62 = t487;
    *(uint8_t*)0x7fff001fef61 = t488;
    *(uint64_t*)0x7fff001fef60 = v10795;

    // 0x1813dfa12: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10828;

    // 0x1813dfa21: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v10847;

    // 0x1813dfa7a: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x82;
    *(uint8_t*)0x7fff001fefde = 0x60;
    *(uint8_t*)0x7fff001fefdd = 0xc3;
    *(uint8_t*)0x7fff001fefdc = 0x6b;
    *(uint8_t*)0x7fff001fefdb = 0xb2;
    *(uint8_t*)0x7fff001fefda = 0x9;
    *(uint8_t*)0x7fff001fefd9 = 0xe5;
    *(uint64_t*)0x7fff001fefd8 = v10930;

    // 0x1813dfa8f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xf1;
    *(uint8_t*)0x7fff001fefe6 = 0x80;
    *(uint8_t*)0x7fff001fefe5 = 0x24;
    *(uint8_t*)0x7fff001fefe4 = 0x8;
    *(uint8_t*)0x7fff001fefe3 = 0x8a;
    *(uint8_t*)0x7fff001fefe2 = 0x6f;
    *(uint8_t*)0x7fff001fefe1 = 0x48;
    *(uint64_t*)0x7fff001fefe0 = v10951;

    // 0x180399e8e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x180399e93;

    // 0x180399e9b: call qword ptr [rax + 0x168]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x180399ea1;

    // 0x11f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
