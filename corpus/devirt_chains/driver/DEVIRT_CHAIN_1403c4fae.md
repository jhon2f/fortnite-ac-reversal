# Devirtualized pseudocode — chain driver_1403c4fae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c4fae` |
| seed | `0xe42ab9b2b92ac196` |
| insns_emulated | `4000` |
| expected_insns | `1658` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x74ed77ed19d46eb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1551 |
| raw mem_writes | 5991 |
| stmts after lifting | 3062 |
| constant-only writes before fold | 1798 |
| constant-only writes after fold  | 1798 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 1158 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x74ed77ed19d351b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x74ed77ed19d46ed
```

## CSE common sub-expressions

```
    t1 = (v7375 ^ v7371)
    t2 = (v7377 * v7371)
    t3 = (v7388 >> 0x3c)
    t4 = (v7397 >> 0x20)
    t5 = (v7399 >> (zext<64>(extract<7:0>(v7390)) & 0x3f))
    t6 = (v7406 ^ v7384)
    t7 = (v7447 * v7371)
    t8 = (v7460 ^ v7458)
    t9 = (v7462 * v7458)
   t10 = (v7473 >> 0x3c)
   t11 = (v7482 >> 0x20)
   t12 = (v7484 >> (zext<64>(extract<7:0>(v7475)) & 0x3f))
   t13 = (v7491 ^ v7469)
   t14 = (v7498 * v7458)
   t15 = (v7505 ^ v7454)
   t16 = (v7516 ^ v7509)
   t17 = (v7527 ^ v7525)
   t18 = (v7529 * v7525)
   t19 = (v7540 >> 0x3c)
   t20 = (v7549 >> 0x20)
   t21 = (v7551 >> (zext<64>(extract<7:0>(v7542)) & 0x3f))
   t22 = (v7558 ^ v7536)
   t23 = (v7565 * v7525)
   t24 = (v7572 ^ v7454)
   t25 = (v7585 ^ v7583)
   t26 = (v7587 * v7583)
   t27 = (v7598 >> 0x3c)
   t28 = (v7607 >> 0x20)
   t29 = (v7609 >> (zext<64>(extract<7:0>(v7600)) & 0x3f))
   t30 = (v7623 ^ v7576)
   t31 = (v7625 | v7518)
   t32 = (v7616 ^ v7594)
   t33 = (v7639 * v7583)
   t34 = (v7646 ^ v7454)
   t35 = (v7657 ^ v7650)
   t36 = (v7659 | v7632)
   t37 = concat(0x0, ((v7690 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v7713)
   t39 = (v7725 ^ v7723)
   t40 = (v7727 * v7723)
   t41 = (v7738 >> 0x3c)
   t42 = (v7747 >> 0x20)
   t43 = (v7749 >> (zext<64>(extract<7:0>(v7740)) & 0x3f))
   t44 = (v7756 ^ v7734)
   t45 = (v7763 * v7723)
   t46 = (v7770 ^ v7454)
   t47 = (v7789 - v7679)
   t48 = (v7805 + v7797)
   t49 = (v7807 * v7721)
   t50 = (v7849 + v7877)
   t51 = (v8012 - v8006)
   t52 = (v8047 | v7683)
   t53 = (v8028 * v8060)
   t54 = (v8067 + v8020)
   t55 = (v8103 - v8105)
   t56 = (v8117 | v7721)
   t57 = (v8142 | v7970)
   t58 = (v7217 | v8144)
   t59 = (v8107 * v8182)
   t60 = (v8200 + v8105)
   t61 = (v8240 & 0xffffffffffffff00)
   t62 = (v8249 | v8242)
   t63 = (v8282 * v8278)
   t64 = (v8288 * v8278)
   t65 = (v8284 + v8251)
   t66 = (v8302 * v8251)
   t67 = (v8304 + v8290)
   t68 = (v8290 + v8238)
   t69 = (v8336 - v8328)
   t70 = (v8344 * v8071)
   t71 = (v8394 + v8320)
   t72 = -(v9437)
   t73 = (v9449 - v9437)
   t74 = (v9439 + v9461)
   t75 = (v9451 - v9461)
   t76 = (v9473 * v8162)
   t77 = (v9481 + v9465)
   t78 = (v9554 * v8060)
   t79 = (v9717 - v9681)
   t80 = (v9725 - v9711)
   t81 = (v9743 + v9741)
   t82 = (v9745 * v8124)
   t83 = (v9771 + v9821)
   t84 = (v9915 + v9913)
   t85 = (v9934 - v9919)
   t86 = (v9988 + v9938)
   t87 = (v9919 + v10084)
   t88 = (v10076 - v10088)
   t89 = (v10104 + v10096)
   t90 = (v10122 - v10088)
   t91 = (v10124 - v10118)
   t92 = (v10132 + v9913)
   t93 = (v9990 - v10084)
   t94 = (v10150 - v10118)
   t95 = (v10106 - v10118)
   t96 = (v10118 + v10088)
   t97 = (v10158 - v10184)
   t98 = (v10166 - v10184)
   t99 = (v10174 + v10184)
  t100 = (v10196 - v10222)
  t101 = -(v10222)
  t102 = (v10212 + v10222)
  t103 = (v10234 - v10252)
  t104 = (v10242 + v10252)
  t105 = (v10272 + v10264)
  t106 = (v10256 * v8124)
  t107 = (v10274 + v10282)
  t108 = (v10305 + v10303)
  t109 = (v10317 - v10311)
  t110 = (v10329 + v10321)
  t111 = (v10311 + v10354)
  t112 = (v10348 - v10358)
  t113 = (v10374 + v10366)
  t114 = (v10305 - v10358)
  t115 = (v10390 - v10386)
  t116 = (v10398 + v10303)
  t117 = (v10331 - v10354)
  t118 = (v10414 - v10386)
  t119 = (v10430 - v10424)
  t120 = (v10376 - v10386)
  t121 = (v10450 - v10424)
  t122 = (v10458 - v10446)
  t123 = (v10406 - v10424)
  t124 = (v10478 - v10446)
  t125 = (v10486 - v10474)
  t126 = (v10494 * v8124)
  t127 = (v10386 + v10358)
  t128 = (v10506 + v10424)
  t129 = (v10514 + v10446)
  t130 = (v10522 + v10474)
  t131 = (v10538 + v10530)
  t132 = (v10540 + v10502)
  t133 = (v10775 - v10791)
  t134 = -(v10791)
  t135 = (v10817 - v10811)
  t136 = (v10811 + v10839)
  t137 = (v10791 + v10843)
  t138 = (v10801 - v10843)
  t139 = -(v10843)
  t140 = (v10859 - v10879)
  t141 = (v10879 + v10891)
  t142 = (v10879 + v10839)
  t143 = (v10835 - v10897)
  t144 = (v10905 - v10891)
  t145 = (v10851 + v10895)
  t146 = (v10867 - v10895)
  t147 = (v10921 + v10939)
  t148 = (v10929 - v10939)
  t149 = (v10951 * v8144)
  t150 = (v10959 + v10943)
  t151 = (v10986 * v8182)
  t152 = (v11267 * v7721)
  t153 = (v11295 + v11275)
  t154 = (v11311 + v11303)
  t155 = (v11313 + v10652)
  t156 = extract<63:56>(v2048)
  t157 = extract<55:48>(v2048)
  t158 = extract<47:40>(v2048)
  t159 = extract<39:32>(v2048)
  t160 = extract<31:24>(v2048)
  t161 = extract<23:16>(v2048)
  t162 = extract<15:8>(v2048)
  t163 = extract<63:56>(v2050)
  t164 = extract<55:48>(v2050)
  t165 = extract<47:40>(v2050)
  t166 = extract<39:32>(v2050)
  t167 = extract<31:24>(v2050)
  t168 = extract<23:16>(v2050)
  t169 = extract<15:8>(v2050)
  t170 = extract<63:56>(v2054)
  t171 = extract<55:48>(v2054)
  t172 = extract<47:40>(v2054)
  t173 = extract<39:32>(v2054)
  t174 = extract<31:24>(v2054)
  t175 = extract<23:16>(v2054)
  t176 = extract<15:8>(v2054)
  t177 = extract<63:56>(v2058)
  t178 = extract<55:48>(v2058)
  t179 = extract<47:40>(v2058)
  t180 = extract<39:32>(v2058)
  t181 = extract<31:24>(v2058)
  t182 = extract<23:16>(v2058)
  t183 = extract<15:8>(v2058)
  t184 = extract<63:56>(v2056)
  t185 = extract<55:48>(v2056)
  t186 = extract<47:40>(v2056)
  t187 = extract<39:32>(v2056)
  t188 = extract<31:24>(v2056)
  t189 = extract<23:16>(v2056)
  t190 = extract<15:8>(v2056)
  t191 = extract<63:56>(v2051)
  t192 = extract<55:48>(v2051)
  t193 = extract<47:40>(v2051)
  t194 = extract<39:32>(v2051)
  t195 = extract<31:24>(v2051)
  t196 = extract<23:16>(v2051)
  t197 = extract<15:8>(v2051)
  t198 = extract<63:56>(v2053)
  t199 = extract<55:48>(v2053)
  t200 = extract<47:40>(v2053)
  t201 = extract<39:32>(v2053)
  t202 = extract<31:24>(v2053)
  t203 = extract<23:16>(v2053)
  t204 = extract<15:8>(v2053)
  t205 = extract<63:56>(v2055)
  t206 = extract<55:48>(v2055)
  t207 = extract<47:40>(v2055)
  t208 = extract<39:32>(v2055)
  t209 = extract<31:24>(v2055)
  t210 = extract<23:16>(v2055)
  t211 = extract<15:8>(v2055)
  t212 = extract<63:56>(v2057)
  t213 = extract<55:48>(v2057)
  t214 = extract<47:40>(v2057)
  t215 = extract<39:32>(v2057)
  t216 = extract<31:24>(v2057)
  t217 = extract<23:16>(v2057)
  t218 = extract<15:8>(v2057)
  t219 = extract<63:56>(v2403)
  t220 = extract<55:48>(v2403)
  t221 = extract<47:40>(v2403)
  t222 = extract<39:32>(v2403)
  t223 = extract<31:24>(v2403)
  t224 = extract<23:16>(v2403)
  t225 = extract<15:8>(v2403)
  t226 = extract<63:56>(v2059)
  t227 = extract<55:48>(v2059)
  t228 = extract<47:40>(v2059)
  t229 = extract<39:32>(v2059)
  t230 = extract<31:24>(v2059)
  t231 = extract<23:16>(v2059)
  t232 = extract<15:8>(v2059)
  t233 = extract<63:56>(v2049)
  t234 = extract<55:48>(v2049)
  t235 = extract<47:40>(v2049)
  t236 = extract<39:32>(v2049)
  t237 = extract<31:24>(v2049)
  t238 = extract<23:16>(v2049)
  t239 = extract<15:8>(v2049)
  t240 = extract<63:56>(v3041)
  t241 = extract<55:48>(v3041)
  t242 = extract<47:40>(v3041)
  t243 = extract<39:32>(v3041)
  t244 = extract<31:24>(v3041)
  t245 = extract<23:16>(v3041)
  t246 = extract<15:8>(v3041)
  t247 = extract<63:56>(v3054)
  t248 = extract<55:48>(v3054)
  t249 = extract<47:40>(v3054)
  t250 = extract<39:32>(v3054)
  t251 = extract<31:24>(v3054)
  t252 = extract<23:16>(v3054)
  t253 = extract<15:8>(v3054)
  t254 = extract<63:56>(v3067)
  t255 = extract<55:48>(v3067)
  t256 = extract<47:40>(v3067)
  t257 = extract<39:32>(v3067)
  t258 = extract<31:24>(v3067)
  t259 = extract<23:16>(v3067)
  t260 = extract<15:8>(v3067)
  t261 = extract<63:56>(v3080)
  t262 = extract<55:48>(v3080)
  t263 = extract<47:40>(v3080)
  t264 = extract<39:32>(v3080)
  t265 = extract<31:24>(v3080)
  t266 = extract<23:16>(v3080)
  t267 = extract<15:8>(v3080)
  t268 = extract<63:56>(v3119)
  t269 = extract<55:48>(v3119)
  t270 = extract<47:40>(v3119)
  t271 = extract<39:32>(v3119)
  t272 = extract<31:24>(v3119)
  t273 = extract<23:16>(v3119)
  t274 = extract<15:8>(v3119)
  t275 = extract<63:56>(v3145)
  t276 = extract<55:48>(v3145)
  t277 = extract<47:40>(v3145)
  t278 = extract<39:32>(v3145)
  t279 = extract<31:24>(v3145)
  t280 = extract<23:16>(v3145)
  t281 = extract<15:8>(v3145)
  t282 = extract<63:56>(v3158)
  t283 = extract<55:48>(v3158)
  t284 = extract<47:40>(v3158)
  t285 = extract<39:32>(v3158)
  t286 = extract<31:24>(v3158)
  t287 = extract<23:16>(v3158)
  t288 = extract<15:8>(v3158)
  t289 = extract<63:56>(v3171)
  t290 = extract<55:48>(v3171)
  t291 = extract<47:40>(v3171)
  t292 = extract<39:32>(v3171)
  t293 = extract<31:24>(v3171)
  t294 = extract<23:16>(v3171)
  t295 = extract<15:8>(v3171)
  t296 = extract<63:56>(v3184)
  t297 = extract<55:48>(v3184)
  t298 = extract<47:40>(v3184)
  t299 = extract<39:32>(v3184)
  t300 = extract<31:24>(v3184)
  t301 = extract<23:16>(v3184)
  t302 = extract<15:8>(v3184)
  t303 = extract<63:56>(v3197)
  t304 = extract<55:48>(v3197)
  t305 = extract<47:40>(v3197)
  t306 = extract<39:32>(v3197)
  t307 = extract<31:24>(v3197)
  t308 = extract<23:16>(v3197)
  t309 = extract<15:8>(v3197)
  t310 = extract<63:56>(v3210)
  t311 = extract<55:48>(v3210)
  t312 = extract<47:40>(v3210)
  t313 = extract<39:32>(v3210)
  t314 = extract<31:24>(v3210)
  t315 = extract<23:16>(v3210)
  t316 = extract<15:8>(v3210)
  t317 = (extract<31:0>(v7711) & 0x1)
  t318 = extract<63:56>(v7881)
  t319 = extract<55:48>(v7881)
  t320 = extract<47:40>(v7881)
  t321 = extract<39:32>(v7881)
  t322 = extract<31:24>(v7881)
  t323 = extract<23:16>(v7881)
  t324 = extract<15:8>(v7881)
  t325 = extract<63:56>(v7721)
  t326 = extract<55:48>(v7721)
  t327 = extract<47:40>(v7721)
  t328 = extract<39:32>(v7721)
  t329 = extract<31:24>(v7713)
  t330 = extract<23:16>(v7713)
  t331 = extract<15:8>(v7713)
  t332 = extract<63:56>(v8060)
  t333 = extract<55:48>(v8060)
  t334 = extract<47:40>(v8060)
  t335 = extract<39:32>(v8060)
  t336 = extract<31:24>(v8060)
  t337 = extract<23:16>(v8060)
  t338 = extract<15:8>(v8060)
  t339 = extract<63:56>(v8084)
  t340 = extract<55:48>(v8084)
  t341 = extract<47:40>(v8084)
  t342 = extract<39:32>(v8084)
  t343 = extract<31:24>(v8084)
  t344 = extract<23:16>(v8084)
  t345 = extract<15:8>(v8084)
  t346 = extract<63:56>(v8124)
  t347 = extract<55:48>(v8124)
  t348 = extract<47:40>(v8124)
  t349 = extract<39:32>(v8124)
  t350 = extract<31:24>(v8124)
  t351 = extract<23:16>(v8124)
  t352 = extract<15:8>(v8124)
  t353 = extract<63:56>(v8144)
  t354 = extract<55:48>(v8144)
  t355 = extract<47:40>(v8144)
  t356 = extract<39:32>(v8144)
  t357 = extract<31:24>(v8144)
  t358 = extract<23:16>(v8144)
  t359 = extract<15:8>(v8144)
  t360 = extract<63:56>(v8162)
  t361 = extract<55:48>(v8162)
  t362 = extract<47:40>(v8162)
  t363 = extract<39:32>(v8162)
  t364 = extract<31:24>(v8162)
  t365 = extract<23:16>(v8162)
  t366 = extract<15:8>(v8162)
  t367 = extract<63:56>(v8182)
  t368 = extract<55:48>(v8182)
  t369 = extract<47:40>(v8182)
  t370 = extract<39:32>(v8182)
  t371 = extract<31:24>(v8182)
  t372 = extract<23:16>(v8182)
  t373 = extract<15:8>(v8182)
  t374 = extract<63:56>(v8204)
  t375 = extract<55:48>(v8204)
  t376 = extract<47:40>(v8204)
  t377 = extract<39:32>(v8204)
  t378 = extract<31:24>(v8204)
  t379 = extract<23:16>(v8204)
  t380 = extract<15:8>(v8204)
  t381 = extract<63:56>(v8398)
  t382 = extract<55:48>(v8398)
  t383 = extract<47:40>(v8398)
  t384 = extract<39:32>(v8398)
  t385 = extract<31:24>(v8398)
  t386 = extract<23:16>(v8398)
  t387 = extract<15:8>(v8398)
  t388 = extract<63:56>(v9060)
  t389 = extract<55:48>(v9060)
  t390 = extract<47:40>(v9060)
  t391 = extract<39:32>(v9060)
  t392 = extract<31:24>(v9060)
  t393 = extract<23:16>(v9060)
  t394 = extract<15:8>(v9060)
  t395 = extract<63:56>(v9081)
  t396 = extract<55:48>(v9081)
  t397 = extract<47:40>(v9081)
  t398 = extract<39:32>(v9081)
  t399 = extract<31:24>(v9081)
  t400 = extract<23:16>(v9081)
  t401 = extract<15:8>(v9081)
  t402 = extract<63:56>(v9485)
  t403 = extract<55:48>(v9485)
  t404 = extract<47:40>(v9485)
  t405 = extract<39:32>(v9485)
  t406 = extract<31:24>(v9485)
  t407 = extract<23:16>(v9485)
  t408 = extract<15:8>(v9485)
  t409 = extract<63:56>(v9582)
  t410 = extract<55:48>(v9582)
  t411 = extract<47:40>(v9582)
  t412 = extract<39:32>(v9582)
  t413 = extract<31:24>(v9582)
  t414 = extract<23:16>(v9582)
  t415 = extract<15:8>(v9582)
  t416 = extract<63:56>(v9825)
  t417 = extract<55:48>(v9825)
  t418 = extract<47:40>(v9825)
  t419 = extract<39:32>(v9825)
  t420 = extract<31:24>(v9825)
  t421 = extract<23:16>(v9825)
  t422 = extract<15:8>(v9825)
  t423 = extract<63:56>(v10652)
  t424 = extract<55:48>(v10652)
  t425 = extract<47:40>(v10652)
  t426 = extract<39:32>(v10652)
  t427 = extract<31:24>(v10652)
  t428 = extract<23:16>(v10652)
  t429 = extract<15:8>(v10652)
  t430 = extract<63:56>(v10665)
  t431 = extract<55:48>(v10665)
  t432 = extract<47:40>(v10665)
  t433 = extract<39:32>(v10665)
  t434 = extract<31:24>(v10665)
  t435 = extract<23:16>(v10665)
  t436 = extract<15:8>(v10665)
  t437 = extract<63:56>(v10678)
  t438 = extract<55:48>(v10678)
  t439 = extract<47:40>(v10678)
  t440 = extract<39:32>(v10678)
  t441 = extract<31:24>(v10678)
  t442 = extract<23:16>(v10678)
  t443 = extract<15:8>(v10678)
  t444 = extract<63:56>(v10691)
  t445 = extract<55:48>(v10691)
  t446 = extract<47:40>(v10691)
  t447 = extract<39:32>(v10691)
  t448 = extract<31:24>(v10691)
  t449 = extract<23:16>(v10691)
  t450 = extract<15:8>(v10691)
  t451 = extract<63:56>(v10704)
  t452 = extract<55:48>(v10704)
  t453 = extract<47:40>(v10704)
  t454 = extract<39:32>(v10704)
  t455 = extract<31:24>(v10704)
  t456 = extract<23:16>(v10704)
  t457 = extract<15:8>(v10704)
  t458 = extract<63:56>(v10717)
  t459 = extract<55:48>(v10717)
  t460 = extract<47:40>(v10717)
  t461 = extract<39:32>(v10717)
  t462 = extract<31:24>(v10717)
  t463 = extract<23:16>(v10717)
  t464 = extract<15:8>(v10717)
  t465 = extract<63:56>(v10730)
  t466 = extract<55:48>(v10730)
  t467 = extract<47:40>(v10730)
  t468 = extract<39:32>(v10730)
  t469 = extract<31:24>(v10730)
  t470 = extract<23:16>(v10730)
  t471 = extract<15:8>(v10730)
  t472 = extract<63:56>(v10286)
  t473 = extract<55:48>(v10286)
  t474 = extract<47:40>(v10286)
  t475 = extract<39:32>(v10286)
  t476 = extract<31:24>(v10286)
  t477 = extract<23:16>(v10286)
  t478 = extract<15:8>(v10286)
  t479 = extract<63:56>(v10548)
  t480 = extract<55:48>(v10548)
  t481 = extract<47:40>(v10548)
  t482 = extract<39:32>(v10548)
  t483 = extract<31:24>(v10548)
  t484 = extract<23:16>(v10548)
  t485 = extract<15:8>(v10548)
  t486 = extract<63:56>(v10963)
  t487 = extract<55:48>(v10963)
  t488 = extract<47:40>(v10963)
  t489 = extract<39:32>(v10963)
  t490 = extract<31:24>(v10963)
  t491 = extract<23:16>(v10963)
  t492 = extract<15:8>(v10963)
  t493 = extract<63:56>(v10998)
  t494 = extract<55:48>(v10998)
  t495 = extract<47:40>(v10998)
  t496 = extract<39:32>(v10998)
  t497 = extract<31:24>(v10998)
  t498 = extract<23:16>(v10998)
  t499 = extract<15:8>(v10998)
  t500 = extract<7:0>(v11387)
  t501 = (0x2 * extract<7:0>(v11387))
  t502 = (0x3 * extract<7:0>(v11387))
  t503 = (0x4 * extract<7:0>(v11387))
  t504 = (0x5 * extract<7:0>(v11387))
  t505 = (0x6 * extract<7:0>(v11387))
  t506 = (0x7 * extract<7:0>(v11387))
  t507 = (0x8 * extract<7:0>(v11387))
  t508 = (0x9 * extract<7:0>(v11387))
  t509 = (0xa * extract<7:0>(v11387))
  t510 = (0xb * extract<7:0>(v11387))
  t511 = (0xc * extract<7:0>(v11387))
  t512 = (0xd * extract<7:0>(v11387))
  t513 = (0xe * extract<7:0>(v11387))
  t514 = (0xf * extract<7:0>(v11387))
  t515 = (0x10 * extract<7:0>(v11387))
  t516 = (0x11 * extract<7:0>(v11387))
  t517 = (0x12 * extract<7:0>(v11387))
  t518 = (0x13 * extract<7:0>(v11387))
  t519 = (0x14 * extract<7:0>(v11387))
  t520 = (0x15 * extract<7:0>(v11387))
  t521 = (0x16 * extract<7:0>(v11387))
  t522 = (0x17 * extract<7:0>(v11387))
  t523 = (0x18 * extract<7:0>(v11387))
  t524 = (0x19 * extract<7:0>(v11387))
  t525 = (0x1a * extract<7:0>(v11387))
  t526 = (0x1b * extract<7:0>(v11387))
  t527 = (0x1c * extract<7:0>(v11387))
  t528 = (0x1d * extract<7:0>(v11387))
  t529 = (0x1e * extract<7:0>(v11387))
  t530 = (0x1f * extract<7:0>(v11387))
  t531 = (0x20 * extract<7:0>(v11387))
  t532 = (0x21 * extract<7:0>(v11387))
  t533 = (0x22 * extract<7:0>(v11387))
  t534 = (0x23 * extract<7:0>(v11387))
  t535 = (0x24 * extract<7:0>(v11387))
  t536 = (0x25 * extract<7:0>(v11387))
  t537 = (0x26 * extract<7:0>(v11387))
  t538 = (0x27 * extract<7:0>(v11387))
  t539 = (0x28 * extract<7:0>(v11387))
  t540 = (0x29 * extract<7:0>(v11387))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14022780d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140847670: mov rbp, rsp
    rbp = v2770;

    // 0x14084767a: mov rax, r12
    rax = v2673;

    // 0x140847682: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140847691: mov r12, rdx
    r12 = v2794;

    // 0x140847694: mov rsi, rdx
    rsi = v2794;

    // 0x140847699: mov r15, rdx
    r15 = v2794;

    // 0x1408476c4: mov r9, rdi
    r9 = v2888;

    // 0x1408476e5: mov r13, rsi
    r13 = v2906;

    // 0x1408476fd: or rcx, r9
    rcx = v2966;

    // 0x140847717: mov rdx, rdi
    rdx = v2999;

    // 0x14084771d: imul rdx, rsi
    rdx = v3003;

    // 0x140847721: mov r14, rsi
    r14 = v2997;

    // 0x14084772b: mov r9, qword ptr [rax]
    r9 = v2710;

    // 0x140847735: mov rsi, qword ptr [rax + 8]
    rsi = v2048;

    // 0x140847740: mov rsi, qword ptr [rax + 0x30]
    rsi = v2050;

    // 0x14084774b: mov rsi, qword ptr [rax + 0x50]
    rsi = v2054;

    // 0x140847756: mov rsi, qword ptr [rax + 0x88]
    rsi = v2058;

    // 0x140847761: mov rsi, qword ptr [rax + 0xa8]
    rsi = v2315;

    // 0x14084776c: mov rsi, qword ptr [rax + 0xc0]
    rsi = v2390;

    // 0x14084777a: mov r9, qword ptr [rax + 0xe8]
    r9 = v2051;

    // 0x140847785: mov rsi, qword ptr [rax + 0xf0]
    rsi = v2406;

    // 0x140847793: mov r9, qword ptr [rax + 0xf8]
    r9 = v2053;

    // 0x1408477a1: mov r9, qword ptr [rax + 0x100]
    r9 = v2055;

    // 0x1408477af: mov r9, qword ptr [rax + 0x120]
    r9 = v2057;

    // 0x1408477bd: mov rsi, qword ptr [rax + 0x150]
    rsi = v2403;

    // 0x1408477cb: mov r9, qword ptr [rax + 0x158]
    r9 = v2059;

    // 0x1408477d9: mov r9, qword ptr [rax + 0x170]
    r9 = v2049;

    // 0x140847829: mov r15, r11
    r15 = v2964;

    // 0x14084782c: or rcx, r9
    rcx = v3306;

    // 0x140847839: mov r10, rax
    r10 = v3329;

    // 0x14084783c: mov r9, rax
    r9 = v3329;

    // 0x14084784e: mov rdx, rdi
    rdx = v2999;

    // 0x140847854: add rcx, r10
    rcx = v3315;

    // 0x140847857: sub rdx, r10
    rdx = v3362;

    // 0x14084785a: imul rdx, r14
    rdx = v3378;

    // 0x14084785e: mov rdi, r14
    rdi = v3015;

    // 0x140847870: mov rcx, rax
    rcx = v3403;

    // 0x140847882: mov r11, rcx
    r11 = v3440;

    // 0x140847889: or r10, r11
    r10 = v3407;

    // 0x14084788c: mov r11, rax
    r11 = v3403;

    // 0x1408478ad: or r10, r14
    r10 = v3511;

    // 0x1408478ba: mov r14, rax
    r14 = v3403;

    // 0x1408478bd: xor r14, r11
    r14 = v3525;

    // 0x1408478c4: mov rcx, r14
    rcx = v3536;

    // 0x1408478cb: mov rdx, r14
    rdx = v3536;

    // 0x1408478df: mov r13, rax
    r13 = v3403;

    // 0x1408478e2: xor r13, r15
    r13 = v3565;

    // 0x1408478e9: mov rcx, r13
    rcx = v3576;

    // 0x1408478f0: mov rsi, r13
    rsi = v3576;

    // 0x140847922: mov r11, rax
    r11 = v3403;

    // 0x140847929: xor r11, rdx
    r11 = v3643;

    // 0x140847930: mov rcx, r11
    rcx = v3665;

    // 0x140847937: mov r14, r11
    r14 = v3665;

    // 0x140847961: mov rcx, r13
    rcx = v3725;

    // 0x140847964: or rcx, r15
    rcx = v3636;

    // 0x140847974: xor rax, r11
    rax = v3750;

    // 0x14084797b: mov rcx, rax
    rcx = v3759;

    // 0x140847982: mov r14, rax
    r14 = v3759;

    // 0x1408479b1: or rax, r8
    rax = v3819;

    // 0x1408479b4: mov r11, r9
    r11 = v3333;

    // 0x1408479ba: imul r11, rax
    r11 = v3846;

    // 0x1408479c8: imul rdx, rdi
    rdx = v3868;

    // 0x1408479cc: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2794;

    // 0x1408479f6: mov rax, qword ptr [rbp - 0x10]
    rax = v2906;

    // 0x140847a12: or r14, rax
    r14 = v3963;

    // 0x140847a15: or rcx, r15
    rcx = v3636;

    // 0x140847a18: mov rbx, r9
    rbx = v3333;

    // 0x140847a20: or rcx, r13
    rcx = v3725;

    // 0x140847a2f: mov r15, rsi
    r15 = v4012;

    // 0x140847a43: mov rdx, rcx
    rdx = v4027;

    // 0x140847a46: mov rsi, rcx
    rsi = v4027;

    // 0x140847a49: xor rdx, rax
    rdx = v4034;

    // 0x140847a50: mov rcx, rdx
    rcx = v4047;

    // 0x140847a57: mov r8, rdx
    r8 = v4047;

    // 0x140847a72: mov rdx, rsi
    rdx = v4038;

    // 0x140847a75: xor rdx, rax
    rdx = v4087;

    // 0x140847a7c: mov rcx, rdx
    rcx = v4098;

    // 0x140847a83: mov r10, rdx
    r10 = v4098;

    // 0x140847a97: mov r11, r8
    r11 = v4083;

    // 0x140847ab1: mov rdx, rsi
    rdx = v4038;

    // 0x140847ab8: xor rdx, rax
    rdx = v4156;

    // 0x140847abf: mov rcx, rdx
    rcx = v4178;

    // 0x140847ac6: mov r10, rdx
    r10 = v4178;

    // 0x140847ada: mov r9, r11
    r9 = v4145;

    // 0x140847b01: mov r10, rsi
    r10 = v4038;

    // 0x140847b04: xor r10, rax
    r10 = v4267;

    // 0x140847b0b: mov rcx, r10
    rcx = v4278;

    // 0x140847b12: mov r11, r10
    r11 = v4278;

    // 0x140847b19: shr r11, cl
    r11 = v4293;

    // 0x140847b33: or rax, r8
    rax = v4149;

    // 0x140847b3f: or rdx, rax
    rdx = v4334;

    // 0x140847b47: mov r13, rcx
    r13 = v4366;

    // 0x140847b4d: mov r15, qword ptr [rbp - 0x50]
    r15 = v3343;

    // 0x140847b64: lea rdx, [rax + r14]
    rdx = v3970;

    // 0x140847b68: sub rcx, rax
    rcx = v4398;

    // 0x140847b6b: mov r9, qword ptr [rbp - 8]
    r9 = v3015;

    // 0x140847b6f: imul rcx, r9
    rcx = v4408;

    // 0x140847b8c: mov rdx, r12
    rdx = v4452;

    // 0x140847bc6: mov r10, r11
    r10 = v4422;

    // 0x140847bc9: xor r10, rsi
    r10 = v4523;

    // 0x140847bd0: mov rcx, r10
    rcx = v4534;

    // 0x140847bd7: mov rdx, r10
    rdx = v4534;

    // 0x140847be1: or rax, r8
    rax = v4516;

    // 0x140847bf5: mov r8, r11
    r8 = v4422;

    // 0x140847bf8: xor r8, rsi
    r8 = v4581;

    // 0x140847bff: mov rcx, r8
    rcx = v4592;

    // 0x140847c06: mov r10, r8
    r10 = v4592;

    // 0x140847c1e: mov rsi, rdi
    rsi = v4632;

    // 0x140847c27: mov r14, r10
    r14 = v4628;

    // 0x140847c4c: mov r8, r11
    r8 = v4422;

    // 0x140847c56: xor r8, rdx
    r8 = v4679;

    // 0x140847c5d: mov rcx, r8
    rcx = v4701;

    // 0x140847c64: mov r10, r8
    r10 = v4701;

    // 0x140847c78: mov r12, r14
    r12 = v4651;

    // 0x140847c94: mov r14, rdx
    r14 = v4778;

    // 0x140847ca5: mov r8, r11
    r8 = v4422;

    // 0x140847ca8: xor r8, rdx
    r8 = v4793;

    // 0x140847caf: mov rcx, r8
    rcx = v4804;

    // 0x140847cb6: mov r10, r8
    r10 = v4804;

    // 0x140847cf8: mov rcx, r13
    rcx = v4370;

    // 0x140847cfb: or rcx, r12
    rcx = v4883;

    // 0x140847cfe: imul rcx, rsi
    rcx = v4636;

    // 0x140847d02: mov rdx, r12
    rdx = v4883;

    // 0x140847d0c: imul rdx, rsi
    rdx = v4636;

    // 0x140847d18: add rdx, rcx
    rdx = v4910;

    // 0x140847d2f: add rdx, rsi
    rdx = v4969;

    // 0x140847d32: sub rcx, rsi
    rcx = v4977;

    // 0x140847d35: imul rcx, r9
    rcx = v4997;

    // 0x140847d47: mov rsi, rcx
    rsi = v5009;

    // 0x140847d4a: mov r10, rcx
    r10 = v5009;

    // 0x140847d4d: xor rsi, rax
    rsi = v5011;

    // 0x140847d54: mov rcx, rsi
    rcx = v5024;

    // 0x140847d5b: mov rdx, rsi
    rdx = v5024;

    // 0x140847d72: mov r8, r10
    r8 = v5015;

    // 0x140847d75: xor r8, rsi
    r8 = v5060;

    // 0x140847d7c: mov rcx, r8
    rcx = v5071;

    // 0x140847d83: mov r9, r8
    r9 = v5071;

    // 0x140847d98: mov rcx, r9
    rcx = v5111;

    // 0x140847da9: mov rsi, rdi
    rsi = v4632;

    // 0x140847dac: mov r14, qword ptr [rbp - 0x108]
    r14 = v3106;

    // 0x140847db6: mov rax, rsi
    rax = v5130;

    // 0x140847dcc: mov rdi, rcx
    rdi = v5115;

    // 0x140847df4: mov rbx, r10
    rbx = v5015;

    // 0x140847dfe: xor r10, rdx
    r10 = v5195;

    // 0x140847e05: mov rcx, r10
    rcx = v5217;

    // 0x140847e0c: mov r11, r10
    r11 = v5217;

    // 0x140847e39: mov r15, rdx
    r15 = v5292;

    // 0x140847e4a: mov r10, rbx
    r10 = v5197;

    // 0x140847e4d: xor r10, rdx
    r10 = v5307;

    // 0x140847e54: mov rcx, r10
    rcx = v5318;

    // 0x140847e5b: mov r11, r10
    r11 = v5318;

    // 0x140847e9c: mov r8, r13
    r8 = v4370;

    // 0x140847e9f: or r8, rcx
    r8 = v5415;

    // 0x140847ea2: mov rdx, r8
    rdx = v5424;

    // 0x140847ea5: imul rdx, rax
    rdx = v5150;

    // 0x140847ea9: mov r10, rcx
    r10 = v5415;

    // 0x140847eac: imul r10, rax
    r10 = v5150;

    // 0x140847eb3: mov r15, qword ptr [rbp - 0x68]
    r15 = v3819;

    // 0x140847ebe: sub rax, r10
    rax = v5457;

    // 0x140847ec1: mov r13, qword ptr [rbp - 0x50]
    r13 = v3343;

    // 0x140847edd: sub r11, r10
    r11 = v5508;

    // 0x140847ee0: sub r11, rax
    r11 = v5516;

    // 0x140847ef6: add r9, r10
    r9 = v5550;

    // 0x140847ef9: add r9, rax
    r9 = v5558;

    // 0x140847efc: mov r12, qword ptr [rbp - 8]
    r12 = v3015;

    // 0x140847f00: imul r11, r12
    r11 = v5534;

    // 0x140847f18: mov r11, qword ptr [rbp - 0x40]
    r11 = v2796;

    // 0x140847f2f: mov rbx, r8
    rbx = v5424;

    // 0x140847f32: imul rbx, rsi
    rbx = v5620;

    // 0x140847f36: mov rdx, rcx
    rdx = v5415;

    // 0x140847f39: imul rdx, rsi
    rdx = v5620;

    // 0x140847f47: sub rsi, rdx
    rsi = v5652;

    // 0x140847f4e: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5481;

    // 0x140847f5b: sub rdi, rdx
    rdi = v5682;

    // 0x140847f5e: sub rdi, rsi
    rdi = v5690;

    // 0x140847f6a: add rax, rdx
    rax = v5722;

    // 0x140847f6d: add rax, rsi
    rax = v5730;

    // 0x140847f70: imul rdi, r12
    rdi = v5706;

    // 0x140847f88: mov rsi, r11
    rsi = v5601;

    // 0x140847f8e: mov r11, qword ptr [rbp - 0x20]
    r11 = v3093;

    // 0x140847f9f: mov rdx, rax
    rdx = v5792;

    // 0x140847faf: imul r8, rax
    r8 = v5804;

    // 0x140847fb3: imul rcx, rax
    rcx = v5804;

    // 0x140847fc1: sub rax, rcx
    rax = v5832;

    // 0x140847fc4: add rcx, r8
    rcx = v5812;

    // 0x140847fd8: mov r14, rsi
    r14 = v5771;

    // 0x140847fe1: sub rdx, rax
    rdx = v5879;

    // 0x140847ff7: add rdi, rax
    rdi = v5913;

    // 0x140847ffa: imul rsi, r12
    rsi = v5897;

    // 0x14084800d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3132;

    // 0x140848014: mov r12, rcx
    r12 = v5954;

    // 0x14084801a: mov rdi, rcx
    rdi = v5954;

    // 0x14084802b: mov rsi, r8
    rsi = v5981;

    // 0x140848039: add rsi, r15
    rsi = v5994;

    // 0x140848043: mov r10, rbx
    r10 = v6006;

    // 0x14084804a: add r10, rsi
    r10 = v5998;

    // 0x14084805a: add rax, rax
    rax = v6029;

    // 0x140848067: add rdx, r10
    rdx = v6044;

    // 0x14084806a: mov r11, rdx
    r11 = v6046;

    // 0x14084806d: sub rdx, rax
    rdx = v6046;

    // 0x14084808d: mov r14, r10
    r14 = v6019;

    // 0x1408480a0: mov r10, r13
    r10 = v6082;

    // 0x1408480ab: mov rax, rcx
    rax = v5954;

    // 0x140848162: imul rcx, qword ptr [rbp - 8]
    rcx = v6373;

    // 0x14084817b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4038;

    // 0x14084817f: xor rdx, rax
    rdx = v6414;

    // 0x140848186: mov rcx, rdx
    rcx = v6425;

    // 0x14084818d: mov rdi, rdx
    rdi = v6425;

    // 0x140848194: shr rdi, cl
    rdi = v6440;

    // 0x1408481af: mov r9, rdi
    r9 = v6465;

    // 0x1408481c9: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5015;

    // 0x1408481d0: xor rdi, rdx
    rdi = v6501;

    // 0x1408481d7: mov rcx, rdi
    rcx = v6512;

    // 0x1408481de: mov r8, rdi
    r8 = v6512;

    // 0x1408481f2: mov r10, qword ptr [rbp - 0x88]
    r10 = v5580;

    // 0x1408481fd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4254;

    // 0x140848211: mov rbx, r8
    rbx = v6567;

    // 0x140848216: mov r8, rcx
    r8 = v6549;

    // 0x14084821f: mov r11, rax
    r11 = v6580;

    // 0x140848230: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4422;

    // 0x140848237: xor rdi, rax
    rdi = v6600;

    // 0x14084823e: mov rcx, rdi
    rcx = v6611;

    // 0x140848245: mov rdx, rdi
    rdx = v6611;

    // 0x14084825d: mov rax, r8
    rax = v6578;

    // 0x140848264: imul rsi, r8
    rsi = v6474;

    // 0x140848268: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5397;

    // 0x14084828f: imul rax, rcx
    rax = v6728;

    // 0x14084829d: mov r8, qword ptr [rbp - 0x48]
    r8 = v3403;

    // 0x1408482a1: xor r8, rdi
    r8 = v6740;

    // 0x1408482a8: mov rcx, r8
    rcx = v6751;

    // 0x1408482af: mov r10, r8
    r10 = v6751;

    // 0x1408482ca: mov r15, r10
    r15 = v6799;

    // 0x1408482cd: mov r10, r9
    r10 = v6695;

    // 0x1408482da: sub r10, rax
    r10 = v6810;

    // 0x1408482ee: add r10, rax
    r10 = v6780;

    // 0x1408482f1: mov rax, r15
    rax = v6806;

    // 0x1408482f4: sub rax, r10
    rax = v6859;

    // 0x14084830e: mov rdi, r14
    rdi = v6545;

    // 0x140848311: xor rdi, rax
    rdi = v6879;

    // 0x140848318: mov rcx, rdi
    rcx = v6890;

    // 0x14084831f: mov rsi, rdi
    rsi = v6890;

    // 0x140848336: mov r9, r14
    r9 = v6545;

    // 0x140848339: xor r9, r11
    r9 = v6926;

    // 0x140848340: mov rcx, r9
    rcx = v6937;

    // 0x140848347: mov rdi, r9
    rdi = v6937;

    // 0x140848369: mov r9, r14
    r9 = v6545;

    // 0x14084836c: mov r12, r14
    r12 = v6545;

    // 0x140848373: xor r9, rax
    r9 = v6988;

    // 0x14084837a: mov rcx, r9
    rcx = v7012;

    // 0x140848381: mov r11, r9
    r11 = v7012;

    // 0x1408483af: mov r14, qword ptr [rbp - 0x68]
    r14 = v3819;

    // 0x1408483b3: imul r8, r14
    r8 = v6871;

    // 0x1408483c9: mov r9, r12
    r9 = v6992;

    // 0x1408483cc: xor r9, rdi
    r9 = v7099;

    // 0x1408483d3: mov rcx, r9
    rcx = v7110;

    // 0x1408483da: mov r11, r9
    r11 = v7110;

    // 0x140848403: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5292;

    // 0x14084840d: mov rax, r14
    rax = v7077;

    // 0x14084841c: mov r13, rcx
    r13 = v7210;

    // 0x14084841f: add r8, r10
    r8 = v7079;

    // 0x140848422: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4778;

    // 0x140848439: mov rsi, rcx
    rsi = v7249;

    // 0x140848440: mov rax, rbx
    rax = v6574;

    // 0x140848450: mov rdx, r15
    rdx = v7290;

    // 0x14084846a: imul rax, r13
    rax = v7321;

    // 0x140848471: sub rdx, rax
    rdx = v7298;

    // 0x140848485: add rdx, rax
    rdx = v7333;

    // 0x140848492: mov r15, qword ptr [rbp - 0x18]
    r15 = v3080;

    // 0x140848496: mov rsi, r15
    rsi = v7373;

    // 0x140848499: xor rsi, rax
    rsi = t1;

    // 0x14084849c: imul rsi, rax
    rsi = t2;

    // 0x1408484a0: mov rcx, rsi
    rcx = v7384;

    // 0x1408484a3: shr rcx, 0x3c
    rcx = t3;

    // 0x1408484a7: mov r11, rsi
    r11 = v7384;

    // 0x1408484aa: shr r11, 0x20
    r11 = t4;

    // 0x1408484ae: shr r11, cl
    r11 = t5;

    // 0x1408484bb: sub r8, rdx
    r8 = v7413;

    // 0x1408484be: mov r12, qword ptr [rbp - 0x50]
    r12 = v3343;

    // 0x1408484d0: sub r14, rdx
    r14 = v7429;

    // 0x1408484d3: sub r14, r8
    r14 = v7431;

    // 0x1408484d6: xor r11, rsi
    r11 = t6;

    // 0x1408484d9: imul r11, rax
    r11 = t7;

    // 0x1408484e7: mov rsi, r15
    rsi = v7373;

    // 0x1408484ea: xor rsi, rax
    rsi = t8;

    // 0x1408484ed: imul rsi, rax
    rsi = t9;

    // 0x1408484f1: mov rcx, rsi
    rcx = v7469;

    // 0x1408484f4: shr rcx, 0x3c
    rcx = t10;

    // 0x1408484f8: mov rdi, rsi
    rdi = v7469;

    // 0x1408484fb: shr rdi, 0x20
    rdi = t11;

    // 0x1408484ff: shr rdi, cl
    rdi = t12;

    // 0x140848502: xor rdi, rsi
    rdi = t13;

    // 0x140848505: imul rdi, rax
    rdi = t14;

    // 0x140848509: xor rdi, r11
    rdi = t15;

    // 0x140848516: xor rax, rdi
    rax = t16;

    // 0x140848523: mov r9, r15
    r9 = v7373;

    // 0x140848526: xor r9, rdi
    r9 = t17;

    // 0x140848529: imul r9, rdi
    r9 = t18;

    // 0x14084852d: mov rcx, r9
    rcx = v7536;

    // 0x140848530: shr rcx, 0x3c
    rcx = t19;

    // 0x140848534: mov rsi, r9
    rsi = v7536;

    // 0x140848537: shr rsi, 0x20
    rsi = t20;

    // 0x14084853b: shr rsi, cl
    rsi = t21;

    // 0x14084853e: xor rsi, r9
    rsi = t22;

    // 0x140848541: imul rsi, rdi
    rsi = t23;

    // 0x140848545: xor rsi, r11
    rsi = t24;

    // 0x140848552: mov r9, r15
    r9 = v7373;

    // 0x140848555: xor r9, rdi
    r9 = t25;

    // 0x140848558: imul r9, rdi
    r9 = t26;

    // 0x14084855c: mov rcx, r9
    rcx = v7594;

    // 0x14084855f: shr rcx, 0x3c
    rcx = t27;

    // 0x140848563: mov rbx, r9
    rbx = v7594;

    // 0x140848566: shr rbx, 0x20
    rbx = t28;

    // 0x14084856a: shr rbx, cl
    rbx = t29;

    // 0x140848577: xor rcx, rsi
    rcx = t30;

    // 0x14084857a: or rcx, rax
    rcx = t31;

    // 0x14084857d: xor rbx, r9
    rbx = t32;

    // 0x140848580: imul rbx, rdi
    rbx = t33;

    // 0x140848584: xor rbx, r11
    rbx = t34;

    // 0x140848591: xor rax, rbx
    rax = t35;

    // 0x140848594: mov r10, qword ptr [rbp - 0x40]
    r10 = v2796;

    // 0x14084859b: mov rsi, qword ptr [rbp - 8]
    rsi = v3015;

    // 0x1408485a1: imul r14, rdi
    r14 = v7439;

    // 0x1408485a5: mov r9, rdi
    r9 = v7672;

    // 0x1408485a8: or rax, rcx
    rax = t36;

    // 0x1408485b5: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5750;

    // 0x1408485cc: sete al
    rax = t37;

    // 0x1408485cf: and eax, esi
    rax = t38;

    // 0x1408485d1: mov rbx, rax
    rbx = v7714;

    // 0x1408485de: mov rdi, r15
    rdi = v7373;

    // 0x1408485e1: xor rdi, rax
    rdi = t39;

    // 0x1408485e4: imul rdi, rax
    rdi = t40;

    // 0x1408485e8: mov rcx, rdi
    rcx = v7734;

    // 0x1408485eb: shr rcx, 0x3c
    rcx = t41;

    // 0x1408485ef: mov rsi, rdi
    rsi = v7734;

    // 0x1408485f2: shr rsi, 0x20
    rsi = t42;

    // 0x1408485f6: shr rsi, cl
    rsi = t43;

    // 0x1408485f9: xor rsi, rdi
    rsi = t44;

    // 0x1408485fc: imul rsi, rax
    rsi = t45;

    // 0x140848600: xor rsi, r11
    rsi = t46;

    // 0x140848603: sub rsi, rdx
    rsi = v7774;

    // 0x140848606: sub rsi, r8
    rsi = v7781;

    // 0x140848609: sub rsi, r14
    rsi = t47;

    // 0x140848616: add rdi, rsi
    rdi = t48;

    // 0x140848619: add rdx, qword ptr [rbp - 0x128]
    rdx = v3028;

    // 0x140848620: add rdx, r8
    rdx = v7815;

    // 0x140848633: mov rdx, rax
    rdx = v7841;

    // 0x14084863f: mov rax, qword ptr [rbp - 0x38]
    rax = v6545;

    // 0x140848646: imul rdi, rbx
    rdi = t49;

    // 0x14084864a: add rdx, rdi
    rdx = t50;

    // 0x140848654: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6677;

    // 0x140848663: or rcx, qword ptr [rbp - 0xa8]
    rcx = v7902;

    // 0x14084866e: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3041;

    // 0x140848675: sub rsi, rax
    rsi = v7938;

    // 0x140848678: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4012;

    // 0x140848682: mov r8, r13
    r8 = v7217;

    // 0x140848685: mov r11, qword ptr [rbp - 0x28]
    r11 = v7249;

    // 0x14084868c: mov rcx, r12
    rcx = v7423;

    // 0x14084868f: or rcx, rdi
    rcx = v7950;

    // 0x140848692: or rcx, r8
    rcx = v7972;

    // 0x14084869c: imul rcx, rsi
    rcx = v7940;

    // 0x1408486a0: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3197;

    // 0x1408486a7: sub rsi, rax
    rsi = v8010;

    // 0x1408486aa: add rax, rcx
    rax = v8006;

    // 0x1408486ad: sub rsi, rcx
    rsi = t51;

    // 0x1408486b7: mov rcx, rbx
    rcx = v7721;

    // 0x1408486c1: or rcx, r9
    rcx = t52;

    // 0x1408486c4: imul rsi, rcx
    rsi = t53;

    // 0x1408486c8: mov r15, rcx
    r15 = v8060;

    // 0x1408486d2: add rsi, rax
    rsi = t54;

    // 0x1408486dc: mov rax, qword ptr [rbp - 0x100]
    rax = v3054;

    // 0x1408486e3: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3184;

    // 0x1408486ea: sub rax, rcx
    rax = t55;

    // 0x1408486ed: mov rsi, r12
    rsi = v7423;

    // 0x1408486f0: or rsi, r9
    rsi = v7683;

    // 0x1408486f3: or rsi, rbx
    rsi = t56;

    // 0x1408486fa: mov rdx, rsi
    rdx = v8124;

    // 0x1408486fd: or rdx, r11
    rdx = t57;

    // 0x140848707: or r13, rdx
    r13 = t58;

    // 0x140848711: mov rdx, rdi
    rdx = v7950;

    // 0x140848714: or rdx, r13
    rdx = v8162;

    // 0x14084871e: imul rax, rdx
    rax = t59;

    // 0x140848722: add rax, rcx
    rax = t60;

    // 0x140848734: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3067;

    // 0x14084873b: mov rax, rsi
    rax = v8238;

    // 0x14084873e: and rax, 0xffffffffffffff00
    rax = t61;

    // 0x140848748: or rcx, rax
    rcx = t62;

    // 0x14084874b: mov rdx, rdi
    rdx = v7950;

    // 0x14084874e: or rdx, r8
    rdx = v7972;

    // 0x140848755: imul rdx, rcx
    rdx = v8251;

    // 0x140848763: imul rax, rdx
    rax = t63;

    // 0x140848771: imul r9, rdx
    r9 = t64;

    // 0x140848775: add rax, rcx
    rax = t65;

    // 0x140848782: imul rdx, rcx
    rdx = t66;

    // 0x140848786: add rdx, r9
    rdx = t67;

    // 0x14084878d: add rax, rdx
    rax = v8294;

    // 0x140848790: add rdx, rcx
    rdx = v8251;

    // 0x140848793: add r9, rsi
    r9 = t68;

    // 0x140848796: sub r9, rdx
    r9 = t69;

    // 0x1408487a3: mov r8, qword ptr [rbp - 0x60]
    r8 = v4038;

    // 0x1408487a7: mov rdi, r8
    rdi = v8354;

    // 0x1408487aa: xor rdi, rsi
    rdi = v8352;

    // 0x1408487b1: mov rcx, rdi
    rcx = v8365;

    // 0x1408487b8: mov rdx, rdi
    rdx = v8365;

    // 0x1408487c2: imul r9, r15
    r9 = t70;

    // 0x1408487c6: add r9, rax
    r9 = t71;

    // 0x1408487de: mov rdi, r8
    rdi = v8354;

    // 0x1408487e1: xor rdi, rax
    rdi = v8428;

    // 0x1408487e8: mov rcx, rdi
    rcx = v8439;

    // 0x1408487ef: mov rsi, rdi
    rsi = v8439;

    // 0x140848823: mov r13, qword ptr [rbp - 0x38]
    r13 = v6545;

    // 0x140848843: mov r12, r13
    r12 = v8518;

    // 0x140848856: mov rsi, rcx
    rsi = v8508;

    // 0x14084887b: mov r8, qword ptr [rbp - 0x150]
    r8 = v5933;

    // 0x140848882: mov r10, qword ptr [rbp - 0x148]
    r10 = v6395;

    // 0x1408488a4: or r15, r8
    r15 = v8683;

    // 0x140848911: or r15, rcx
    r15 = v8884;

    // 0x14084891e: mov r8, qword ptr [rbp - 0x48]
    r8 = v3403;

    // 0x140848922: mov rsi, r8
    rsi = v8909;

    // 0x140848925: xor rsi, rax
    rsi = v8907;

    // 0x14084892c: mov rcx, rsi
    rcx = v8920;

    // 0x140848933: mov rdx, rsi
    rdx = v8920;

    // 0x140848947: xor r8, rdi
    r8 = v8949;

    // 0x14084894e: mov rcx, r8
    rcx = v8958;

    // 0x140848955: mov r9, r8
    r9 = v8958;

    // 0x14084898c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6545;

    // 0x140848999: mov rax, qword ptr [rbp - 0x58]
    rax = v3119;

    // 0x14084899d: sub rax, r15
    rax = v9058;

    // 0x1408489a4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7920;

    // 0x1408489a8: imul rsi, rax
    rsi = v9060;

    // 0x1408489bd: mov rax, rcx
    rax = v9027;

    // 0x1408489f5: or rbx, r10
    rbx = v9210;

    // 0x140848a64: or rbx, rcx
    rbx = v9406;

    // 0x140848a67: sub rbx, r15
    rbx = v9422;

    // 0x140848a6a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9081;

    // 0x140848a6e: lea rax, [rcx + r15]
    rax = v9437;

    // 0x140848a72: sub rbx, rcx
    rbx = t72;

    // 0x140848a75: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9060;

    // 0x140848a79: sub rdx, rcx
    rdx = t73;

    // 0x140848a7c: mov r13, qword ptr [rbp - 0x68]
    r13 = v3819;

    // 0x140848a80: imul rbx, r13
    rbx = v9441;

    // 0x140848a84: add rax, rbx
    rax = t74;

    // 0x140848a87: sub rdx, rbx
    rdx = t75;

    // 0x140848a8a: imul rdx, qword ptr [rbp - 0x140]
    rdx = t76;

    // 0x140848a92: add rdx, rax
    rdx = t77;

    // 0x140848a99: mov rax, qword ptr [rbp - 0x30]
    rax = v8260;

    // 0x140848a9d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3403;

    // 0x140848ac1: sub rcx, rdx
    rcx = v9520;

    // 0x140848ac4: mov rax, qword ptr [rbp - 0x110]
    rax = v3132;

    // 0x140848acb: add rax, rcx
    rax = v9524;

    // 0x140848ad3: sub rcx, rax
    rcx = v9524;

    // 0x140848ad6: add rcx, qword ptr [rbp - 0xc8]
    rcx = v6337;

    // 0x140848add: imul rcx, qword ptr [rbp - 0x138]
    rcx = t78;

    // 0x140848ae5: add rsi, rdx
    rsi = v9506;

    // 0x140848ae8: add rsi, rax
    rsi = v9542;

    // 0x140848aeb: add rsi, rcx
    rsi = v9562;

    // 0x140848afc: mov rax, qword ptr [rbp - 0x60]
    rax = v8488;

    // 0x140848b03: mov r10, qword ptr [rbp - 0x78]
    r10 = v6578;

    // 0x140848b07: imul rcx, r10
    rcx = v9605;

    // 0x140848b1c: mov rsi, rax
    rsi = v9625;

    // 0x140848b2c: imul rax, qword ptr [rbp - 0x90]
    rax = v9637;

    // 0x140848b37: mov rsi, r14
    rsi = v9018;

    // 0x140848b3a: sub rsi, rax
    rsi = v9657;

    // 0x140848b4e: imul rcx, r13
    rcx = v9669;

    // 0x140848b52: sub r14, rax
    r14 = v9677;

    // 0x140848b65: imul rsi, qword ptr [rbp - 0x88]
    rsi = v9703;

    // 0x140848b6d: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3145;

    // 0x140848b74: sub rdx, rax
    rdx = v9715;

    // 0x140848b77: sub rdx, rcx
    rdx = t79;

    // 0x140848b7a: sub rdx, rsi
    rdx = t80;

    // 0x140848b7d: mov rdi, rdx
    rdi = v9733;

    // 0x140848b8a: add rdx, rdi
    rdx = t81;

    // 0x140848b8d: add rcx, rax
    rcx = v9681;

    // 0x140848b9d: add rax, rcx
    rax = v9769;

    // 0x140848baa: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5015;

    // 0x140848bb1: mov r8, r9
    r8 = v9781;

    // 0x140848bb4: xor r8, rdi
    r8 = v9779;

    // 0x140848bbb: mov rcx, r8
    rcx = v9792;

    // 0x140848bc2: mov rsi, r8
    rsi = v9792;

    // 0x140848bcc: imul rdx, qword ptr [rbp - 8]
    rdx = t82;

    // 0x140848bd1: add rax, rdx
    rax = t83;

    // 0x140848be9: mov r8, r9
    r8 = v9781;

    // 0x140848bec: xor r8, rdi
    r8 = v9855;

    // 0x140848bf3: mov rcx, r8
    rcx = v9866;

    // 0x140848bfa: mov rdx, r8
    rdx = v9866;

    // 0x140848c18: mov r12, qword ptr [rbp - 0x170]
    r12 = v3158;

    // 0x140848c1f: lea r11, [r12 + r14]
    r11 = t84;

    // 0x140848c23: imul r11, r10
    r11 = v9917;

    // 0x140848c42: sub rsi, r11
    rsi = t85;

    // 0x140848c4f: mov rax, qword ptr [rbp - 0x118]
    rax = v4422;

    // 0x140848c56: mov r15, rax
    r15 = v9948;

    // 0x140848c59: xor r15, r8
    r15 = v9946;

    // 0x140848c60: mov rcx, r15
    rcx = v9959;

    // 0x140848c67: mov r10, r15
    r10 = v9959;

    // 0x140848c7b: add rbx, rsi
    rbx = t86;

    // 0x140848c81: mov r15, rax
    r15 = v9948;

    // 0x140848c8e: xor r15, rax
    r15 = v10007;

    // 0x140848c95: mov rcx, r15
    rcx = v10016;

    // 0x140848c9c: mov rsi, r15
    rsi = v10016;

    // 0x140848cc5: mov r10, rbx
    r10 = v9990;

    // 0x140848cc8: mov r9, qword ptr [rbp - 0x10]
    r9 = v6677;

    // 0x140848ccc: imul r10, r9
    r10 = v10080;

    // 0x140848cd0: add r11, r10
    r11 = t87;

    // 0x140848cd3: sub r8, r11
    r8 = t88;

    // 0x140848ce0: add rcx, r8
    rcx = t89;

    // 0x140848ce3: mov rdi, rcx
    rdi = v10106;

    // 0x140848ce6: mov r15, qword ptr [rbp - 0x20]
    r15 = v6580;

    // 0x140848cea: imul rdi, r15
    rdi = v10114;

    // 0x140848cee: mov r8, r12
    r8 = v9915;

    // 0x140848cf1: sub r8, r11
    r8 = t90;

    // 0x140848cf4: sub r8, rdi
    r8 = t91;

    // 0x140848cf7: add r8, r14
    r8 = t92;

    // 0x140848cfa: mov r14, r8
    r14 = v10140;

    // 0x140848cfd: sub rbx, r10
    rbx = t93;

    // 0x140848d00: sub rbx, rdi
    rbx = t94;

    // 0x140848d03: sub rcx, rdi
    rcx = t95;

    // 0x140848d06: add rdi, r11
    rdi = t96;

    // 0x140848d09: mov rax, r13
    rax = v9459;

    // 0x140848d0c: imul r8, r13
    r8 = v10140;

    // 0x140848d10: sub rbx, r8
    rbx = t97;

    // 0x140848d13: sub rcx, r8
    rcx = t98;

    // 0x140848d19: add rdi, r8
    rdi = t99;

    // 0x140848d1c: mov r12, qword ptr [rbp - 0x70]
    r12 = v7217;

    // 0x140848d20: imul rbx, r12
    rbx = v10188;

    // 0x140848d24: sub rcx, rbx
    rcx = t100;

    // 0x140848d27: sub r14, rbx
    r14 = t101;

    // 0x140848d2a: add rdi, rbx
    rdi = t102;

    // 0x140848d2d: mov r13, qword ptr [rbp - 0x28]
    r13 = v7249;

    // 0x140848d31: imul rcx, r13
    rcx = v10226;

    // 0x140848d35: sub r14, rcx
    r14 = t103;

    // 0x140848d38: add rdi, rcx
    rdi = t104;

    // 0x140848d45: add rcx, rdi
    rcx = t105;

    // 0x140848d48: imul r14, qword ptr [rbp - 8]
    r14 = t106;

    // 0x140848d4d: add rcx, r14
    rcx = t107;

    // 0x140848d67: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3171;

    // 0x140848d6e: lea rdx, [rbx + r10]
    rdx = t108;

    // 0x140848d72: mov r14, qword ptr [rbp - 0x78]
    r14 = v6578;

    // 0x140848d76: imul rdx, r14
    rdx = v10307;

    // 0x140848d88: sub r8, rdx
    r8 = t109;

    // 0x140848d95: add rdi, r8
    rdi = t110;

    // 0x140848da9: mov r11, rdi
    r11 = v10331;

    // 0x140848dac: imul r11, r9
    r11 = v10352;

    // 0x140848db0: add rdx, r11
    rdx = t111;

    // 0x140848db3: sub r8, rdx
    r8 = t112;

    // 0x140848dc0: add rsi, r8
    rsi = t113;

    // 0x140848dc3: mov r8, rsi
    r8 = v10376;

    // 0x140848dc6: imul r8, r15
    r8 = v10384;

    // 0x140848dca: sub rbx, rdx
    rbx = t114;

    // 0x140848dcd: sub rbx, r8
    rbx = t115;

    // 0x140848dd0: add rbx, r10
    rbx = t116;

    // 0x140848dd3: sub rdi, r11
    rdi = t117;

    // 0x140848dd6: mov r10, rbx
    r10 = v10406;

    // 0x140848dd9: imul r10, rax
    r10 = v10422;

    // 0x140848ddd: mov r15, rax
    r15 = v10182;

    // 0x140848de0: sub rdi, r8
    rdi = t118;

    // 0x140848de3: sub rdi, r10
    rdi = t119;

    // 0x140848de6: imul rdi, r12
    rdi = v10438;

    // 0x140848dea: sub rsi, r8
    rsi = t120;

    // 0x140848ded: sub rsi, r10
    rsi = t121;

    // 0x140848df0: sub rsi, rdi
    rsi = t122;

    // 0x140848df3: imul rsi, r13
    rsi = v10466;

    // 0x140848df7: sub rbx, r10
    rbx = t123;

    // 0x140848dfa: sub rbx, rdi
    rbx = t124;

    // 0x140848dfd: sub rbx, rsi
    rbx = t125;

    // 0x140848e00: imul rbx, qword ptr [rbp - 8]
    rbx = t126;

    // 0x140848e05: add r8, rdx
    r8 = t127;

    // 0x140848e08: add r8, r10
    r8 = t128;

    // 0x140848e0b: add r8, rdi
    r8 = t129;

    // 0x140848e0e: add r8, rsi
    r8 = t130;

    // 0x140848e1b: add rsi, r8
    rsi = t131;

    // 0x140848e1e: add rsi, rbx
    rsi = t132;

    // 0x140848e21: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5015;

    // 0x140848e3b: mov r8, r10
    r8 = v10556;

    // 0x140848e54: or rdx, r8
    rdx = v10571;

    // 0x140848e57: mov rdi, r10
    rdi = v10556;

    // 0x140848e60: mov r12, qword ptr [rbp - 0x180]
    r12 = v2792;

    // 0x140848e67: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v7881;

    // 0x140848e72: mov rax, qword ptr [rbp - 0x98]
    rax = v8084;

    // 0x140848e7e: mov rax, qword ptr [rbp - 0x100]
    rax = v8204;

    // 0x140848e8a: mov rax, qword ptr [rbp - 0x40]
    rax = v8398;

    // 0x140848e93: mov rax, qword ptr [rbp - 0x58]
    rax = v9485;

    // 0x140848e9f: mov rax, qword ptr [rbp - 0x48]
    rax = v9582;

    // 0x140848eab: mov rax, qword ptr [rbp - 0x18]
    rax = v9825;

    // 0x140848edf: mov r8, qword ptr [rbp - 0x120]
    r8 = v3197;

    // 0x140848ee6: sub rdx, r8
    rdx = t133;

    // 0x140848ee9: add rdx, rax
    rdx = v10793;

    // 0x140848eec: mov rax, rdx
    rax = v10801;

    // 0x140848eef: imul rax, r14
    rax = v10809;

    // 0x140848ef3: mov rsi, r10
    rsi = v10556;

    // 0x140848ef6: sub rsi, r8
    rsi = t134;

    // 0x140848ef9: sub rsi, rax
    rsi = t135;

    // 0x140848efc: mov rcx, rsi
    rcx = v10825;

    // 0x140848eff: mov r9, rsi
    r9 = v10825;

    // 0x140848f02: mov r11, qword ptr [rbp - 0x10]
    r11 = v6677;

    // 0x140848f06: imul rcx, r11
    rcx = v10833;

    // 0x140848f0a: add rax, rcx
    rax = t136;

    // 0x140848f0d: add r8, rax
    r8 = t137;

    // 0x140848f10: sub rdx, rax
    rdx = t138;

    // 0x140848f13: neg rax
    rax = t139;

    // 0x140848f16: mov rsi, rax
    rsi = v10867;

    // 0x140848f19: mov r10, qword ptr [rbp - 0x20]
    r10 = v6580;

    // 0x140848f1d: imul rsi, r10
    rsi = v10875;

    // 0x140848f21: sub rdx, rsi
    rdx = t140;

    // 0x140848f24: imul rdx, r15
    rdx = v10883;

    // 0x140848f28: lea rdi, [rsi + rdx]
    rdi = t141;

    // 0x140848f2c: add rsi, rcx
    rsi = t142;

    // 0x140848f2f: sub r9, rsi
    r9 = t143;

    // 0x140848f32: sub r9, rdx
    r9 = t144;

    // 0x140848f35: add r8, rdi
    r8 = t145;

    // 0x140848f38: sub rax, rdi
    rax = t146;

    // 0x140848f3b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7217;

    // 0x140848f3f: imul r9, rdi
    r9 = v10913;

    // 0x140848f43: add r8, r9
    r8 = t147;

    // 0x140848f46: sub rax, r9
    rax = t148;

    // 0x140848f49: imul rax, qword ptr [rbp - 0xa8]
    rax = t149;

    // 0x140848f51: add rax, r8
    rax = t150;

    // 0x140848f5c: mov rax, qword ptr [rbp - 0x188]
    rax = v3210;

    // 0x140848f63: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7696;

    // 0x140848f6a: sub rax, rcx
    rax = v10982;

    // 0x140848f6d: imul rax, qword ptr [rbp - 0xf0]
    rax = t151;

    // 0x140848f75: add rax, rcx
    rax = v10994;

    // 0x140848f80: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6709;

    // 0x140848f8b: mov rax, qword ptr [rbp - 0xe0]
    rax = v6810;

    // 0x140848f92: sub rax, rcx
    rax = v11023;

    // 0x140848fa6: add rax, rcx
    rax = v11019;

    // 0x140848fa9: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7271;

    // 0x140848fb0: sub rsi, rax
    rsi = v11055;

    // 0x140848fc4: add rsi, rax
    rsi = v11047;

    // 0x140848fc7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7290;

    // 0x140848fce: sub rcx, rsi
    rcx = v11087;

    // 0x140848fe2: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3028;

    // 0x140848fe9: lea rax, [rcx + rdx]
    rax = v11111;

    // 0x140848fed: mov rdi, rcx
    rdi = v11107;

    // 0x140848ff0: add rax, rsi
    rax = v11113;

    // 0x140849000: add rsi, rdx
    rsi = v11111;

    // 0x140849003: add rsi, rdi
    rsi = v11135;

    // 0x140849013: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3343;

    // 0x14084901b: add rax, rcx
    rax = v11153;

    // 0x140849045: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8260;

    // 0x140849049: imul rax, rdx
    rax = v11207;

    // 0x140849057: imul rcx, rdx
    rcx = v11215;

    // 0x14084906c: sub rcx, rdx
    rcx = v11217;

    // 0x14084907c: imul rsi, qword ptr [rbp - 0xb0]
    rsi = v11245;

    // 0x140849094: imul rdi, qword ptr [rbp - 0xb8]
    rdi = t152;

    // 0x1408490a3: add rax, rdx
    rax = v11279;

    // 0x1408490a9: add rax, rdi
    rax = t153;

    // 0x1408490b6: add rcx, rax
    rcx = t154;

    // 0x1408490b9: add rcx, rbx
    rcx = t155;

    // 0x1408490c3: pop rbp
    rbp = v2057;

    // 0x1403c75c2: mov rsp, r12
    rsp = v10650;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10665;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10678;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10691;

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
    r9 = v10704;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10717;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10730;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10286;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10548;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10963;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10998;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c75d2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t156;
    *(uint8_t*)0x7fff001fee4e = t157;
    *(uint8_t*)0x7fff001fee4d = t158;
    *(uint8_t*)0x7fff001fee4c = t159;
    *(uint8_t*)0x7fff001fee4b = t160;
    *(uint8_t*)0x7fff001fee4a = t161;
    *(uint8_t*)0x7fff001fee49 = t162;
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
    *(uint8_t*)0x7fff001fee77 = t163;
    *(uint8_t*)0x7fff001fee76 = t164;
    *(uint8_t*)0x7fff001fee75 = t165;
    *(uint8_t*)0x7fff001fee74 = t166;
    *(uint8_t*)0x7fff001fee73 = t167;
    *(uint8_t*)0x7fff001fee72 = t168;
    *(uint8_t*)0x7fff001fee71 = t169;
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
    *(uint8_t*)0x7fff001fee97 = t170;
    *(uint8_t*)0x7fff001fee96 = t171;
    *(uint8_t*)0x7fff001fee95 = t172;
    *(uint8_t*)0x7fff001fee94 = t173;
    *(uint8_t*)0x7fff001fee93 = t174;
    *(uint8_t*)0x7fff001fee92 = t175;
    *(uint8_t*)0x7fff001fee91 = t176;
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
    *(uint8_t*)0x7fff001feecf = t177;
    *(uint8_t*)0x7fff001feece = t178;
    *(uint8_t*)0x7fff001feecd = t179;
    *(uint8_t*)0x7fff001feecc = t180;
    *(uint8_t*)0x7fff001feecb = t181;
    *(uint8_t*)0x7fff001feeca = t182;
    *(uint8_t*)0x7fff001feec9 = t183;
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
    *(uint8_t*)0x7fff001fee27 = t184;
    *(uint8_t*)0x7fff001fee26 = t185;
    *(uint8_t*)0x7fff001fee25 = t186;
    *(uint8_t*)0x7fff001fee24 = t187;
    *(uint8_t*)0x7fff001fee23 = t188;
    *(uint8_t*)0x7fff001fee22 = t189;
    *(uint8_t*)0x7fff001fee21 = t190;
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
    *(uint8_t*)0x7fff001fef2f = t191;
    *(uint8_t*)0x7fff001fef2e = t192;
    *(uint8_t*)0x7fff001fef2d = t193;
    *(uint8_t*)0x7fff001fef2c = t194;
    *(uint8_t*)0x7fff001fef2b = t195;
    *(uint8_t*)0x7fff001fef2a = t196;
    *(uint8_t*)0x7fff001fef29 = t197;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t198;
    *(uint8_t*)0x7fff001fef3e = t199;
    *(uint8_t*)0x7fff001fef3d = t200;
    *(uint8_t*)0x7fff001fef3c = t201;
    *(uint8_t*)0x7fff001fef3b = t202;
    *(uint8_t*)0x7fff001fef3a = t203;
    *(uint8_t*)0x7fff001fef39 = t204;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t205;
    *(uint8_t*)0x7fff001fef46 = t206;
    *(uint8_t*)0x7fff001fef45 = t207;
    *(uint8_t*)0x7fff001fef44 = t208;
    *(uint8_t*)0x7fff001fef43 = t209;
    *(uint8_t*)0x7fff001fef42 = t210;
    *(uint8_t*)0x7fff001fef41 = t211;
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
    *(uint8_t*)0x7fff001fef67 = t212;
    *(uint8_t*)0x7fff001fef66 = t213;
    *(uint8_t*)0x7fff001fef65 = t214;
    *(uint8_t*)0x7fff001fef64 = t215;
    *(uint8_t*)0x7fff001fef63 = t216;
    *(uint8_t*)0x7fff001fef62 = t217;
    *(uint8_t*)0x7fff001fef61 = t218;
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
    *(uint8_t*)0x7fff001fef97 = t219;
    *(uint8_t*)0x7fff001fef96 = t220;
    *(uint8_t*)0x7fff001fef95 = t221;
    *(uint8_t*)0x7fff001fef94 = t222;
    *(uint8_t*)0x7fff001fef93 = t223;
    *(uint8_t*)0x7fff001fef92 = t224;
    *(uint8_t*)0x7fff001fef91 = t225;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t226;
    *(uint8_t*)0x7fff001fef9e = t227;
    *(uint8_t*)0x7fff001fef9d = t228;
    *(uint8_t*)0x7fff001fef9c = t229;
    *(uint8_t*)0x7fff001fef9b = t230;
    *(uint8_t*)0x7fff001fef9a = t231;
    *(uint8_t*)0x7fff001fef99 = t232;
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
    *(uint8_t*)0x7fff001fefb7 = t233;
    *(uint8_t*)0x7fff001fefb6 = t234;
    *(uint8_t*)0x7fff001fefb5 = t235;
    *(uint8_t*)0x7fff001fefb4 = t236;
    *(uint8_t*)0x7fff001fefb3 = t237;
    *(uint8_t*)0x7fff001fefb2 = t238;
    *(uint8_t*)0x7fff001fefb1 = t239;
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

    // 0x1403c4fc5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14022781e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14022782f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14084766f: push rbp
    *(uint8_t*)0x7fff001fee37 = t212;
    *(uint8_t*)0x7fff001fee36 = t213;
    *(uint8_t*)0x7fff001fee35 = t214;
    *(uint8_t*)0x7fff001fee34 = t215;
    *(uint8_t*)0x7fff001fee33 = t216;
    *(uint8_t*)0x7fff001fee32 = t217;
    *(uint8_t*)0x7fff001fee31 = t218;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14084768a: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x14084769c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x1408476b5: mov dword ptr [rbp - 0x30], edi
    *(uint32_t*)0x7fff001fee00 = 0x600000;

    // 0x1408476ba: cmp ecx, 0x30
    *(bytes<0>*)<sym> = 0x400;

    // 0x1408476d5: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x1408476e8: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2906;

    // 0x14084770c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x14618ffb2753b1d2;

    // 0x140847724: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2792;

    // 0x14084772e: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x72;
    *(uint8_t*)0x7fff001fed0e = 0xca;
    *(uint8_t*)0x7fff001fed0d = 0x11;
    *(uint8_t*)0x7fff001fed0c = 0x68;
    *(uint8_t*)0x7fff001fed0b = 0xfb;
    *(uint8_t*)0x7fff001fed0a = 0xe6;
    *(uint8_t*)0x7fff001fed09 = 0xcf;
    *(uint64_t*)0x7fff001fed08 = v3028;

    // 0x140847739: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t240;
    *(uint8_t*)0x7fff001fed46 = t241;
    *(uint8_t*)0x7fff001fed45 = t242;
    *(uint8_t*)0x7fff001fed44 = t243;
    *(uint8_t*)0x7fff001fed43 = t244;
    *(uint8_t*)0x7fff001fed42 = t245;
    *(uint8_t*)0x7fff001fed41 = t246;
    *(uint64_t*)0x7fff001fed40 = v3041;

    // 0x140847744: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t247;
    *(uint8_t*)0x7fff001fed36 = t248;
    *(uint8_t*)0x7fff001fed35 = t249;
    *(uint8_t*)0x7fff001fed34 = t250;
    *(uint8_t*)0x7fff001fed33 = t251;
    *(uint8_t*)0x7fff001fed32 = t252;
    *(uint8_t*)0x7fff001fed31 = t253;
    *(uint64_t*)0x7fff001fed30 = v3054;

    // 0x14084774f: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t254;
    *(uint8_t*)0x7fff001fecd6 = t255;
    *(uint8_t*)0x7fff001fecd5 = t256;
    *(uint8_t*)0x7fff001fecd4 = t257;
    *(uint8_t*)0x7fff001fecd3 = t258;
    *(uint8_t*)0x7fff001fecd2 = t259;
    *(uint8_t*)0x7fff001fecd1 = t260;
    *(uint64_t*)0x7fff001fecd0 = v3067;

    // 0x14084775d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t261;
    *(uint8_t*)0x7fff001fee1e = t262;
    *(uint8_t*)0x7fff001fee1d = t263;
    *(uint8_t*)0x7fff001fee1c = t264;
    *(uint8_t*)0x7fff001fee1b = t265;
    *(uint8_t*)0x7fff001fee1a = t266;
    *(uint8_t*)0x7fff001fee19 = t267;
    *(uint64_t*)0x7fff001fee18 = v3080;

    // 0x140847768: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3093;

    // 0x140847773: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3106;

    // 0x140847781: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t268;
    *(uint8_t*)0x7fff001fedde = t269;
    *(uint8_t*)0x7fff001feddd = t270;
    *(uint8_t*)0x7fff001feddc = t271;
    *(uint8_t*)0x7fff001feddb = t272;
    *(uint8_t*)0x7fff001fedda = t273;
    *(uint8_t*)0x7fff001fedd9 = t274;
    *(uint64_t*)0x7fff001fedd8 = v3119;

    // 0x14084778c: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3132;

    // 0x14084779a: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t275;
    *(uint8_t*)0x7fff001fecce = t276;
    *(uint8_t*)0x7fff001feccd = t277;
    *(uint8_t*)0x7fff001feccc = t278;
    *(uint8_t*)0x7fff001feccb = t279;
    *(uint8_t*)0x7fff001fecca = t280;
    *(uint8_t*)0x7fff001fecc9 = t281;
    *(uint64_t*)0x7fff001fecc8 = v3145;

    // 0x1408477a8: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t282;
    *(uint8_t*)0x7fff001fecc6 = t283;
    *(uint8_t*)0x7fff001fecc5 = t284;
    *(uint8_t*)0x7fff001fecc4 = t285;
    *(uint8_t*)0x7fff001fecc3 = t286;
    *(uint8_t*)0x7fff001fecc2 = t287;
    *(uint8_t*)0x7fff001fecc1 = t288;
    *(uint64_t*)0x7fff001fecc0 = v3158;

    // 0x1408477b6: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t289;
    *(uint8_t*)0x7fff001fecbe = t290;
    *(uint8_t*)0x7fff001fecbd = t291;
    *(uint8_t*)0x7fff001fecbc = t292;
    *(uint8_t*)0x7fff001fecbb = t293;
    *(uint8_t*)0x7fff001fecba = t294;
    *(uint8_t*)0x7fff001fecb9 = t295;
    *(uint64_t*)0x7fff001fecb8 = v3171;

    // 0x1408477c4: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t296;
    *(uint8_t*)0x7fff001fecde = t297;
    *(uint8_t*)0x7fff001fecdd = t298;
    *(uint8_t*)0x7fff001fecdc = t299;
    *(uint8_t*)0x7fff001fecdb = t300;
    *(uint8_t*)0x7fff001fecda = t301;
    *(uint8_t*)0x7fff001fecd9 = t302;
    *(uint64_t*)0x7fff001fecd8 = v3184;

    // 0x1408477d2: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t303;
    *(uint8_t*)0x7fff001fed16 = t304;
    *(uint8_t*)0x7fff001fed15 = t305;
    *(uint8_t*)0x7fff001fed14 = t306;
    *(uint8_t*)0x7fff001fed13 = t307;
    *(uint8_t*)0x7fff001fed12 = t308;
    *(uint8_t*)0x7fff001fed11 = t309;
    *(uint64_t*)0x7fff001fed10 = v3197;

    // 0x1408477e0: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t310;
    *(uint8_t*)0x7fff001fecae = t311;
    *(uint8_t*)0x7fff001fecad = t312;
    *(uint8_t*)0x7fff001fecac = t313;
    *(uint8_t*)0x7fff001fecab = t314;
    *(uint8_t*)0x7fff001fecaa = t315;
    *(uint8_t*)0x7fff001feca9 = t316;
    *(uint64_t*)0x7fff001feca8 = v3210;

    // 0x1408477f8: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x138;

    // 0x140847813: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14084784a: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3343;

    // 0x140847861: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3015;

    // 0x140847879: cmp r10d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x140847896: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140847925: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3403;

    // 0x14084794b: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v3623;

    // 0x1408479ad: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3819;

    // 0x1408479dc: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x18;

    // 0x1408479f2: cmp r8d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140847a32: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4012;

    // 0x140847ab4: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4038;

    // 0x140847add: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4145;

    // 0x140847af3: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4254;

    // 0x140847b36: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4334;

    // 0x140847b83: cmp eax, 0x40
    *(bytes<0>*)<sym> = 0x400;

    // 0x140847b99: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x140847c36: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140847c3c: mov dword ptr [rbp - 0xd8], ebx
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x140847c4f: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4422;

    // 0x140847c7b: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v4651;

    // 0x140847c8e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140847c97: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4778;

    // 0x140847cd9: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140847ce4: mov dword ptr [rbp - 0xd0], edx
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x140847cf1: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v4370;

    // 0x140847d05: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v4883;

    // 0x140847ddb: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140847de4: mov dword ptr [rbp - 0xb8], ebx
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x140847df7: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5015;

    // 0x140847e20: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5165;

    // 0x140847e33: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140847e3c: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5292;

    // 0x140847e7f: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140847e8a: mov dword ptr [rbp - 0xb0], ebx
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x140847e95: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5397;

    // 0x140847ed0: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v5481;

    // 0x140847f07: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v5580;

    // 0x140847f77: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v5750;

    // 0x140848001: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x3f;
    *(uint8_t*)0x7fff001fece6 = 0x46;
    *(uint8_t*)0x7fff001fece5 = 0x76;
    *(uint8_t*)0x7fff001fece4 = 0xee;
    *(uint8_t*)0x7fff001fece3 = 0x56;
    *(uint8_t*)0x7fff001fece2 = 0xea;
    *(uint8_t*)0x7fff001fece1 = 0x69;
    *(uint64_t*)0x7fff001fece0 = v5933;

    // 0x1408480c7: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1408480cc: cmp r15, rsi
    *(bytes<0>*)<sym> = v5994;

    // 0x1408480f3: cmp r13, rsi
    *(bytes<0>*)<sym> = v6082;

    // 0x140848110: cmp r11, r14
    *(bytes<0>*)<sym> = v6100;

    // 0x140848123: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140848137: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x7;
    *(uint8_t*)0x7fff001fed6e = 0x4e;
    *(uint8_t*)0x7fff001fed6d = 0xd7;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd1;
    *(uint8_t*)0x7fff001fed6a = 0x9d;
    *(uint8_t*)0x7fff001fed69 = 0x35;
    *(uint64_t*)0x7fff001fed68 = v6337;

    // 0x14084816a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x7;
    *(uint8_t*)0x7fff001fecee = 0x4e;
    *(uint8_t*)0x7fff001feced = 0xd7;
    *(uint8_t*)0x7fff001fecec = 0x7e;
    *(uint8_t*)0x7fff001feceb = 0xd1;
    *(uint8_t*)0x7fff001fecea = 0x9d;
    *(uint8_t*)0x7fff001fece9 = 0x35;
    *(uint64_t*)0x7fff001fece8 = v6395;

    // 0x1408481b4: cmp qword ptr [rbp - 0xe8], 0
    *(bytes<0>*)<sym> = v4334;

    // 0x140848222: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6580;

    // 0x140848260: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6578;

    // 0x14084826e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6677;

    // 0x140848285: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6709;

    // 0x1408482d3: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0xc4;
    *(uint8_t*)0x7fff001fed56 = 0x75;
    *(uint8_t*)0x7fff001fed55 = 0x66;
    *(uint8_t*)0x7fff001fed54 = 0x7d;
    *(uint8_t*)0x7fff001fed53 = 0xe5;
    *(uint8_t*)0x7fff001fed52 = 0x10;
    *(uint8_t*)0x7fff001fed51 = 0x11;
    *(uint64_t*)0x7fff001fed50 = v6810;

    // 0x14084836f: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6545;

    // 0x1408483fa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbdcf8e594773c5b7;

    // 0x14084843c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7249;

    // 0x140848446: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xc7;
    *(uint8_t*)0x7fff001fed66 = 0x29;
    *(uint8_t*)0x7fff001fed65 = 0x96;
    *(uint8_t*)0x7fff001fed64 = 0xa9;
    *(uint8_t*)0x7fff001fed63 = 0x2d;
    *(uint8_t*)0x7fff001fed62 = 0x81;
    *(uint8_t*)0x7fff001fed61 = 0x67;
    *(uint64_t*)0x7fff001fed60 = v7271;

    // 0x140848453: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x98;
    *(uint8_t*)0x7fff001fed5e = 0xac;
    *(uint8_t*)0x7fff001fed5d = 0xb4;
    *(uint8_t*)0x7fff001fed5c = 0xa0;
    *(uint8_t*)0x7fff001fed5b = 0x54;
    *(uint8_t*)0x7fff001fed5a = 0x68;
    *(uint8_t*)0x7fff001fed59 = 0x85;
    *(uint64_t*)0x7fff001fed58 = v7290;

    // 0x1408485c0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7696;

    // 0x1408485cf: and eax, esi
    *(bytes<0>*)<sym> = t317;

    // 0x14084864d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t318;
    *(uint8_t*)0x7fff001fed96 = t319;
    *(uint8_t*)0x7fff001fed95 = t320;
    *(uint8_t*)0x7fff001fed94 = t321;
    *(uint8_t*)0x7fff001fed93 = t322;
    *(uint8_t*)0x7fff001fed92 = t323;
    *(uint8_t*)0x7fff001fed91 = t324;
    *(uint64_t*)0x7fff001fed90 = v7881;

    // 0x14084865c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7902;

    // 0x14084866a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7920;

    // 0x14084867e: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7217;

    // 0x140848695: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7972;

    // 0x1408486b0: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t325;
    *(uint8_t*)0x7fff001fed7e = t326;
    *(uint8_t*)0x7fff001fed7d = t327;
    *(uint8_t*)0x7fff001fed7c = t328;
    *(uint8_t*)0x7fff001fed7b = t329;
    *(uint8_t*)0x7fff001fed7a = t330;
    *(uint8_t*)0x7fff001fed79 = t331;
    *(uint64_t*)0x7fff001fed78 = v7721;

    // 0x1408486ba: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7683;

    // 0x1408486cb: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t332;
    *(uint8_t*)0x7fff001fecfe = t333;
    *(uint8_t*)0x7fff001fecfd = t334;
    *(uint8_t*)0x7fff001fecfc = t335;
    *(uint8_t*)0x7fff001fecfb = t336;
    *(uint8_t*)0x7fff001fecfa = t337;
    *(uint8_t*)0x7fff001fecf9 = t338;
    *(uint64_t*)0x7fff001fecf8 = v8060;

    // 0x1408486d5: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t339;
    *(uint8_t*)0x7fff001fed9e = t340;
    *(uint8_t*)0x7fff001fed9d = t341;
    *(uint8_t*)0x7fff001fed9c = t342;
    *(uint8_t*)0x7fff001fed9b = t343;
    *(uint8_t*)0x7fff001fed9a = t344;
    *(uint8_t*)0x7fff001fed99 = t345;
    *(uint64_t*)0x7fff001fed98 = v8084;

    // 0x1408486f6: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t346;
    *(uint8_t*)0x7fff001fee2e = t347;
    *(uint8_t*)0x7fff001fee2d = t348;
    *(uint8_t*)0x7fff001fee2c = t349;
    *(uint8_t*)0x7fff001fee2b = t350;
    *(uint8_t*)0x7fff001fee2a = t351;
    *(uint8_t*)0x7fff001fee29 = t352;
    *(uint64_t*)0x7fff001fee28 = v8124;

    // 0x140848700: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t353;
    *(uint8_t*)0x7fff001fed8e = t354;
    *(uint8_t*)0x7fff001fed8d = t355;
    *(uint8_t*)0x7fff001fed8c = t356;
    *(uint8_t*)0x7fff001fed8b = t357;
    *(uint8_t*)0x7fff001fed8a = t358;
    *(uint8_t*)0x7fff001fed89 = t359;
    *(uint64_t*)0x7fff001fed88 = v8144;

    // 0x14084870a: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = t360;
    *(uint8_t*)0x7fff001fecf6 = t361;
    *(uint8_t*)0x7fff001fecf5 = t362;
    *(uint8_t*)0x7fff001fecf4 = t363;
    *(uint8_t*)0x7fff001fecf3 = t364;
    *(uint8_t*)0x7fff001fecf2 = t365;
    *(uint8_t*)0x7fff001fecf1 = t366;
    *(uint64_t*)0x7fff001fecf0 = v8162;

    // 0x140848717: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t367;
    *(uint8_t*)0x7fff001fed46 = t368;
    *(uint8_t*)0x7fff001fed45 = t369;
    *(uint8_t*)0x7fff001fed44 = t370;
    *(uint8_t*)0x7fff001fed43 = t371;
    *(uint8_t*)0x7fff001fed42 = t372;
    *(uint8_t*)0x7fff001fed41 = t373;
    *(uint64_t*)0x7fff001fed40 = v8182;

    // 0x140848725: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t374;
    *(uint8_t*)0x7fff001fed36 = t375;
    *(uint8_t*)0x7fff001fed35 = t376;
    *(uint8_t*)0x7fff001fed34 = t377;
    *(uint8_t*)0x7fff001fed33 = t378;
    *(uint8_t*)0x7fff001fed32 = t379;
    *(uint8_t*)0x7fff001fed31 = t380;
    *(uint64_t*)0x7fff001fed30 = v8204;

    // 0x140848751: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8260;

    // 0x1408487c9: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t381;
    *(uint8_t*)0x7fff001fedf6 = t382;
    *(uint8_t*)0x7fff001fedf5 = t383;
    *(uint8_t*)0x7fff001fedf4 = t384;
    *(uint8_t*)0x7fff001fedf3 = t385;
    *(uint8_t*)0x7fff001fedf2 = t386;
    *(uint8_t*)0x7fff001fedf1 = t387;
    *(uint64_t*)0x7fff001fedf0 = v8398;

    // 0x140848810: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xfc;
    *(uint8_t*)0x7fff001fedd6 = 0x2c;
    *(uint8_t*)0x7fff001fedd5 = 0xa6;
    *(uint8_t*)0x7fff001fedd4 = 0xf6;
    *(uint8_t*)0x7fff001fedd3 = 0x20;
    *(uint8_t*)0x7fff001fedd2 = 0x48;
    *(uint8_t*)0x7fff001fedd1 = 0x48;
    *(uint64_t*)0x7fff001fedd0 = v8488;

    // 0x140848864: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14084886b: cmp r15d, edi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x140848889: mov qword ptr [rdi + r8], r10
    *(uint8_t*)0x7fff001ff00f = 0x7;
    *(uint8_t*)0x7fff001ff00e = 0x4e;
    *(uint8_t*)0x7fff001ff00d = 0xd7;
    *(uint8_t*)0x7fff001ff00c = 0x7e;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v8640;

    // 0x1408488be: cmp r9d, edi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1408488ca: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0xffffff;

    // 0x1408488dc: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1408488e8: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x1408489a0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t388;
    *(uint8_t*)0x7fff001fedde = t389;
    *(uint8_t*)0x7fff001feddd = t390;
    *(uint8_t*)0x7fff001feddc = t391;
    *(uint8_t*)0x7fff001feddb = t392;
    *(uint8_t*)0x7fff001fedda = t393;
    *(uint8_t*)0x7fff001fedd9 = t394;
    *(uint64_t*)0x7fff001fedd8 = v9060;

    // 0x1408489ac: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t395;
    *(uint8_t*)0x7fff001fee1e = t396;
    *(uint8_t*)0x7fff001fee1d = t397;
    *(uint8_t*)0x7fff001fee1c = t398;
    *(uint8_t*)0x7fff001fee1b = t399;
    *(uint8_t*)0x7fff001fee1a = t400;
    *(uint8_t*)0x7fff001fee19 = t401;
    *(uint64_t*)0x7fff001fee18 = v9081;

    // 0x1408489d3: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408489dc: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x140848a0e: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140848a1a: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140848a2d: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x140848a3a: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x140848a95: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t402;
    *(uint8_t*)0x7fff001fedde = t403;
    *(uint8_t*)0x7fff001feddd = t404;
    *(uint8_t*)0x7fff001feddc = t405;
    *(uint8_t*)0x7fff001feddb = t406;
    *(uint8_t*)0x7fff001fedda = t407;
    *(uint8_t*)0x7fff001fedd9 = t408;
    *(uint64_t*)0x7fff001fedd8 = v9485;

    // 0x140848aee: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t409;
    *(uint8_t*)0x7fff001fedee = t410;
    *(uint8_t*)0x7fff001feded = t411;
    *(uint8_t*)0x7fff001fedec = t412;
    *(uint8_t*)0x7fff001fedeb = t413;
    *(uint8_t*)0x7fff001fedea = t414;
    *(uint8_t*)0x7fff001fede9 = t415;
    *(uint64_t*)0x7fff001fede8 = v9582;

    // 0x140848bd4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t416;
    *(uint8_t*)0x7fff001fee1e = t417;
    *(uint8_t*)0x7fff001fee1d = t418;
    *(uint8_t*)0x7fff001fee1c = t419;
    *(uint8_t*)0x7fff001fee1b = t420;
    *(uint8_t*)0x7fff001fee1a = t421;
    *(uint8_t*)0x7fff001fee19 = t422;
    *(uint64_t*)0x7fff001fee18 = v9825;

    // 0x140848e47: cmp edx, edi
    *(bytes<0>*)<sym> = 0xe0;

    // 0x140848e5e: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140848e6e: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t423;
    *(uint8_t*)0x7fff001fee46 = t424;
    *(uint8_t*)0x7fff001fee45 = t425;
    *(uint8_t*)0x7fff001fee44 = t426;
    *(uint8_t*)0x7fff001fee43 = t427;
    *(uint8_t*)0x7fff001fee42 = t428;
    *(uint8_t*)0x7fff001fee41 = t429;
    *(uint64_t*)0x7fff001fee40 = v10652;

    // 0x140848e79: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t430;
    *(uint8_t*)0x7fff001fee4e = t431;
    *(uint8_t*)0x7fff001fee4d = t432;
    *(uint8_t*)0x7fff001fee4c = t433;
    *(uint8_t*)0x7fff001fee4b = t434;
    *(uint8_t*)0x7fff001fee4a = t435;
    *(uint8_t*)0x7fff001fee49 = t436;
    *(uint64_t*)0x7fff001fee48 = v10665;

    // 0x140848e85: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t437;
    *(uint8_t*)0x7fff001fee76 = t438;
    *(uint8_t*)0x7fff001fee75 = t439;
    *(uint8_t*)0x7fff001fee74 = t440;
    *(uint8_t*)0x7fff001fee73 = t441;
    *(uint8_t*)0x7fff001fee72 = t442;
    *(uint8_t*)0x7fff001fee71 = t443;
    *(uint64_t*)0x7fff001fee70 = v10678;

    // 0x140848e8e: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t444;
    *(uint8_t*)0x7fff001fee96 = t445;
    *(uint8_t*)0x7fff001fee95 = t446;
    *(uint8_t*)0x7fff001fee94 = t447;
    *(uint8_t*)0x7fff001fee93 = t448;
    *(uint8_t*)0x7fff001fee92 = t449;
    *(uint8_t*)0x7fff001fee91 = t450;
    *(uint64_t*)0x7fff001fee90 = v10691;

    // 0x140848e97: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t451;
    *(uint8_t*)0x7fff001fef2e = t452;
    *(uint8_t*)0x7fff001fef2d = t453;
    *(uint8_t*)0x7fff001fef2c = t454;
    *(uint8_t*)0x7fff001fef2b = t455;
    *(uint8_t*)0x7fff001fef2a = t456;
    *(uint8_t*)0x7fff001fef29 = t457;
    *(uint64_t*)0x7fff001fef28 = v10704;

    // 0x140848ea3: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t458;
    *(uint8_t*)0x7fff001fef36 = t459;
    *(uint8_t*)0x7fff001fef35 = t460;
    *(uint8_t*)0x7fff001fef34 = t461;
    *(uint8_t*)0x7fff001fef33 = t462;
    *(uint8_t*)0x7fff001fef32 = t463;
    *(uint8_t*)0x7fff001fef31 = t464;
    *(uint64_t*)0x7fff001fef30 = v10717;

    // 0x140848eaf: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t465;
    *(uint8_t*)0x7fff001fef3e = t466;
    *(uint8_t*)0x7fff001fef3d = t467;
    *(uint8_t*)0x7fff001fef3c = t468;
    *(uint8_t*)0x7fff001fef3b = t469;
    *(uint8_t*)0x7fff001fef3a = t470;
    *(uint8_t*)0x7fff001fef39 = t471;
    *(uint64_t*)0x7fff001fef38 = v10730;

    // 0x140848eb7: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t472;
    *(uint8_t*)0x7fff001fef46 = t473;
    *(uint8_t*)0x7fff001fef45 = t474;
    *(uint8_t*)0x7fff001fef44 = t475;
    *(uint8_t*)0x7fff001fef43 = t476;
    *(uint8_t*)0x7fff001fef42 = t477;
    *(uint8_t*)0x7fff001fef41 = t478;
    *(uint64_t*)0x7fff001fef40 = v10286;

    // 0x140848ebf: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t479;
    *(uint8_t*)0x7fff001fef66 = t480;
    *(uint8_t*)0x7fff001fef65 = t481;
    *(uint8_t*)0x7fff001fef64 = t482;
    *(uint8_t*)0x7fff001fef63 = t483;
    *(uint8_t*)0x7fff001fef62 = t484;
    *(uint8_t*)0x7fff001fef61 = t485;
    *(uint64_t*)0x7fff001fef60 = v10548;

    // 0x140848f54: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t486;
    *(uint8_t*)0x7fff001fef9e = t487;
    *(uint8_t*)0x7fff001fef9d = t488;
    *(uint8_t*)0x7fff001fef9c = t489;
    *(uint8_t*)0x7fff001fef9b = t490;
    *(uint8_t*)0x7fff001fef9a = t491;
    *(uint8_t*)0x7fff001fef99 = t492;
    *(uint64_t*)0x7fff001fef98 = v10963;

    // 0x140848f78: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t493;
    *(uint8_t*)0x7fff001fefb6 = t494;
    *(uint8_t*)0x7fff001fefb5 = t495;
    *(uint8_t*)0x7fff001fefb4 = t496;
    *(uint8_t*)0x7fff001fefb3 = t497;
    *(uint8_t*)0x7fff001fefb2 = t498;
    *(uint8_t*)0x7fff001fefb1 = t499;
    *(uint64_t*)0x7fff001fefb0 = v10998;

    // 0x14084901e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xae;
    *(uint8_t*)0x7fff001fefde = 0x6b;
    *(uint8_t*)0x7fff001fefdd = 0x26;
    *(uint8_t*)0x7fff001fefdc = 0xcb;
    *(uint8_t*)0x7fff001fefdb = 0x8c;
    *(uint8_t*)0x7fff001fefda = 0xbd;
    *(uint8_t*)0x7fff001fefd9 = 0x8c;
    *(uint64_t*)0x7fff001fefd8 = v11167;

    // 0x140849033: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xf6;
    *(uint8_t*)0x7fff001fefe6 = 0x5d;
    *(uint8_t*)0x7fff001fefe5 = 0xc5;
    *(uint8_t*)0x7fff001fefe4 = 0x7f;
    *(uint8_t*)0x7fff001fefe3 = 0x32;
    *(uint8_t*)0x7fff001fefe2 = 0x7f;
    *(uint8_t*)0x7fff001fefe1 = 0x80;
    *(uint64_t*)0x7fff001fefe0 = v11188;

    // 0x1403c75c5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x75;
    *(uint64_t*)0x7fff001fee38 = 0x1403c75ca;

    // 0x1403c75d2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x75;
    *(uint64_t*)0x7fff001feff8 = 0x1403c75d6;

    // 0x74ed77ed19d351b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t500;
    *(uint8_t*)0x74ed77ed19d351b = t500;

    // 0x74ed77ed19d351d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t501;
    *(uint8_t*)0x74ed77ed19d351b = t501;

    // 0x74ed77ed19d351f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t502;
    *(uint8_t*)0x74ed77ed19d351b = t502;

    // 0x74ed77ed19d3521: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t503;
    *(uint8_t*)0x74ed77ed19d351b = t503;

    // 0x74ed77ed19d3523: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t504;
    *(uint8_t*)0x74ed77ed19d351b = t504;

    // 0x74ed77ed19d3525: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t505;
    *(uint8_t*)0x74ed77ed19d351b = t505;

    // 0x74ed77ed19d3527: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t506;
    *(uint8_t*)0x74ed77ed19d351b = t506;

    // 0x74ed77ed19d3529: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t507;
    *(uint8_t*)0x74ed77ed19d351b = t507;

    // 0x74ed77ed19d352b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t508;
    *(uint8_t*)0x74ed77ed19d351b = t508;

    // 0x74ed77ed19d352d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t509;
    *(uint8_t*)0x74ed77ed19d351b = t509;

    // 0x74ed77ed19d352f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t510;
    *(uint8_t*)0x74ed77ed19d351b = t510;

    // 0x74ed77ed19d3531: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t511;
    *(uint8_t*)0x74ed77ed19d351b = t511;

    // 0x74ed77ed19d3533: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t512;
    *(uint8_t*)0x74ed77ed19d351b = t512;

    // 0x74ed77ed19d3535: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t513;
    *(uint8_t*)0x74ed77ed19d351b = t513;

    // 0x74ed77ed19d3537: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t514;
    *(uint8_t*)0x74ed77ed19d351b = t514;

    // 0x74ed77ed19d3539: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t515;
    *(uint8_t*)0x74ed77ed19d351b = t515;

    // 0x74ed77ed19d353b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t516;
    *(uint8_t*)0x74ed77ed19d351b = t516;

    // 0x74ed77ed19d353d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t517;
    *(uint8_t*)0x74ed77ed19d351b = t517;

    // 0x74ed77ed19d353f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t518;
    *(uint8_t*)0x74ed77ed19d351b = t518;

    // 0x74ed77ed19d3541: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t519;
    *(uint8_t*)0x74ed77ed19d351b = t519;

    // 0x74ed77ed19d3543: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t520;
    *(uint8_t*)0x74ed77ed19d351b = t520;

    // 0x74ed77ed19d3545: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t521;
    *(uint8_t*)0x74ed77ed19d351b = t521;

    // 0x74ed77ed19d3547: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t522;
    *(uint8_t*)0x74ed77ed19d351b = t522;

    // 0x74ed77ed19d3549: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t523;
    *(uint8_t*)0x74ed77ed19d351b = t523;

    // 0x74ed77ed19d354b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t524;
    *(uint8_t*)0x74ed77ed19d351b = t524;

    // 0x74ed77ed19d354d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t525;
    *(uint8_t*)0x74ed77ed19d351b = t525;

    // 0x74ed77ed19d354f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t526;
    *(uint8_t*)0x74ed77ed19d351b = t526;

    // 0x74ed77ed19d3551: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t527;
    *(uint8_t*)0x74ed77ed19d351b = t527;

    // 0x74ed77ed19d3553: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t528;
    *(uint8_t*)0x74ed77ed19d351b = t528;

    // 0x74ed77ed19d3555: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t529;
    *(uint8_t*)0x74ed77ed19d351b = t529;

    // 0x74ed77ed19d3557: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t530;
    *(uint8_t*)0x74ed77ed19d351b = t530;

    // 0x74ed77ed19d3559: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t531;
    *(uint8_t*)0x74ed77ed19d351b = t531;

    // 0x74ed77ed19d355b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t532;
    *(uint8_t*)0x74ed77ed19d351b = t532;

    // 0x74ed77ed19d355d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t533;
    *(uint8_t*)0x74ed77ed19d351b = t533;

    // 0x74ed77ed19d355f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t534;
    *(uint8_t*)0x74ed77ed19d351b = t534;

    // 0x74ed77ed19d3561: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t535;
    *(uint8_t*)0x74ed77ed19d351b = t535;

    // 0x74ed77ed19d3563: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t536;
    *(uint8_t*)0x74ed77ed19d351b = t536;

    // 0x74ed77ed19d3565: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t537;
    *(uint8_t*)0x74ed77ed19d351b = t537;

    // 0x74ed77ed19d3567: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t538;
    *(uint8_t*)0x74ed77ed19d351b = t538;

    // 0x74ed77ed19d3569: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t539;
    *(uint8_t*)0x74ed77ed19d351b = t539;

    // 0x74ed77ed19d356b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t540;
    *(uint8_t*)0x74ed77ed19d351b = t540;
```
