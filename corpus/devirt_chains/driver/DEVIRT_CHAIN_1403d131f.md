# Devirtualized pseudocode — chain driver_1403d131f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d131f` |
| seed | `0xd01e4d60eb88d9fc` |
| insns_emulated | `3900` |
| expected_insns | `1406` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1953da522ee51ecb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1315 |
| raw mem_writes | 6252 |
| stmts after lifting | 2783 |
| constant-only writes before fold | 1647 |
| constant-only writes after fold  | 1647 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 978 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x1953da522ee50bcb
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1953da522ee51ecd
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4696)
    t2 = zext<?>(v4705)
    t3 = (v4745 - v4718)
    t4 = (v5605 ^ v5601)
    t5 = (v5607 * v5601)
    t6 = (v5618 >> 0x3c)
    t7 = (v5627 >> 0x20)
    t8 = (v5629 >> (zext<64>(extract<7:0>(v5620)) & 0x3f))
    t9 = (v5645 ^ v5643)
   t10 = (v5647 * v5643)
   t11 = (v5658 >> 0x3c)
   t12 = (v5667 >> 0x20)
   t13 = (v5669 >> (zext<64>(extract<7:0>(v5660)) & 0x3f))
   t14 = (v5636 ^ v5614)
   t15 = (v5683 * v5601)
   t16 = (v5676 ^ v5654)
   t17 = (v5694 * v5643)
   t18 = (v5701 ^ v5690)
   t19 = (v5712 ^ v5705)
   t20 = (v5723 ^ v5721)
   t21 = (v5725 * v5721)
   t22 = (v5736 >> 0x3c)
   t23 = (v5745 >> 0x20)
   t24 = (v5747 >> (zext<64>(extract<7:0>(v5738)) & 0x3f))
   t25 = (v5754 ^ v5732)
   t26 = (v5761 * v5721)
   t27 = (v5768 ^ v5690)
   t28 = (v5779 ^ v5772)
   t29 = (v5790 ^ v5788)
   t30 = (v5792 * v5788)
   t31 = (v5803 >> 0x3c)
   t32 = (v5812 >> 0x20)
   t33 = (v5814 >> (zext<64>(extract<7:0>(v5805)) & 0x3f))
   t34 = (v5781 | v5714)
   t35 = (v5821 ^ v5799)
   t36 = (v5835 * v5788)
   t37 = (v5842 ^ v5690)
   t38 = (v5853 ^ v5846)
   t39 = (v5855 | v5828)
   t40 = concat(0x0, ((v5922 == 1) ? 0x1 : 0x0))
   t41 = (v5966 ^ v5964)
   t42 = (v5968 * v5964)
   t43 = (v5979 >> 0x3c)
   t44 = (v5988 >> 0x20)
   t45 = (v5990 >> (zext<64>(extract<7:0>(v5981)) & 0x3f))
   t46 = zext<?>(v6004)
   t47 = (v5997 ^ v5975)
   t48 = (v6023 * v5964)
   t49 = (v6030 ^ v5690)
   t50 = (v6034 - v6041)
   t51 = (v6057 + v6049)
   t52 = (v6059 * v6005)
   t53 = (v6107 + v6041)
   t54 = (v6275 - v6111)
   t55 = (v6502 - v6111)
   t56 = (v6520 + v6512)
   t57 = (v6676 - v6668)
   t58 = (v6985 - v6111)
   t59 = (v7019 + v7011)
   t60 = (v6668 + v2792)
   t61 = (v7045 + v7037)
   t62 = (v7106 - v7098)
   t63 = (v7094 + v7118)
   t64 = (v7082 - v7122)
   t65 = (v7164 * v7166)
   t66 = -(v7098)
   t67 = (v7178 - v7118)
   t68 = (v7186 - v7168)
   t69 = (v7208 - v7118)
   t70 = (v7216 - v7168)
   t71 = (v7240 - v7098)
   t72 = (v7242 - v7118)
   t73 = (v7250 - v7168)
   t74 = (v7282 + v7098)
   t75 = (v7130 - v7274)
   t76 = (v7284 + v7274)
   t77 = (v7385 * v7387)
   t78 = (v7395 * v7393)
   t79 = (v7401 * v7387)
   t80 = (v7389 + v7454)
   t81 = (v7408 - v7454)
   t82 = (v7397 - v7454)
   t83 = (v7491 + v7474)
   t84 = (v7517 * v7166)
   t85 = (v7501 - v7519)
   t86 = (v7509 - v7519)
   t87 = (v7579 + v7571)
   t88 = (v7458 + v7563)
   t89 = (v7466 - v7563)
   t90 = (v7659 * v7661)
   t91 = (v7673 * v7669)
   t92 = (v7675 + v7663)
   t93 = (v7687 * v7661)
   t94 = (v7693 * v7669)
   t95 = (v7695 + v7689)
   t96 = (v7709 | v7166)
   t97 = (v7699 * v7730)
   t98 = (v7748 + v7679)
   t99 = (v7771 * v7730)
  t100 = (v7773 + v3247)
  t101 = (v7796 - v7416)
  t102 = concat(extract<63:8>(v7777), 0x0)
  t103 = concat(extract<63:8>(v7777), 0xe8)
  t104 = (v7798 + v7842)
  t105 = (v7835 * v7844)
  t106 = (v7842 - v7850)
  t107 = (v8099 - v7416)
  t108 = (v8681 + v8673)
  t109 = (v8091 + v7798)
  t110 = (v8878 * v8880)
  t111 = (v8897 - v8882)
  t112 = (v8905 - v8858)
  t113 = (v8921 + v8913)
  t114 = (v8963 - v8882)
  t115 = (v8991 + v8983)
  t116 = (v8955 - v8882)
  t117 = (v9005 - v8858)
  t118 = (v9037 + v9029)
  t119 = (v8870 - v8882)
  t120 = (v9065 + v8882)
  t121 = concat(extract<63:8>(v9222), 0x1)
  t122 = (v9354 - v9358)
  t123 = (v9350 + v9368)
  t124 = (v9382 - v9372)
  t125 = -(v9372)
  t126 = (v9384 * v8880)
  t127 = (v9415 - v9411)
  t128 = -(v9431)
  t129 = (v9555 * v7730)
  t130 = (v9561 + v9557)
  t131 = (v9563 * v3117)
  t132 = (v9594 - v9411)
  t133 = (v9380 + v9358)
  t134 = (v9634 - v9618)
  t135 = (v9626 + v9618)
  t136 = (v9849 * v6005)
  t137 = (v9839 - v9857)
  t138 = (v9869 + v9861)
  t139 = (v9891 + v9883)
  t140 = (v9913 + v9905)
  t141 = (v9935 + v9927)
  t142 = (v9957 + v9857)
  t143 = (v10005 + v9997)
  t144 = (v10007 + v7059)
  t145 = extract<63:56>(v2048)
  t146 = extract<55:48>(v2048)
  t147 = extract<47:40>(v2048)
  t148 = extract<39:32>(v2048)
  t149 = extract<31:24>(v2048)
  t150 = extract<23:16>(v2048)
  t151 = extract<15:8>(v2048)
  t152 = extract<63:56>(v2050)
  t153 = extract<55:48>(v2050)
  t154 = extract<47:40>(v2050)
  t155 = extract<39:32>(v2050)
  t156 = extract<31:24>(v2050)
  t157 = extract<23:16>(v2050)
  t158 = extract<15:8>(v2050)
  t159 = extract<63:56>(v2054)
  t160 = extract<55:48>(v2054)
  t161 = extract<47:40>(v2054)
  t162 = extract<39:32>(v2054)
  t163 = extract<31:24>(v2054)
  t164 = extract<23:16>(v2054)
  t165 = extract<15:8>(v2054)
  t166 = extract<63:56>(v2058)
  t167 = extract<55:48>(v2058)
  t168 = extract<47:40>(v2058)
  t169 = extract<39:32>(v2058)
  t170 = extract<31:24>(v2058)
  t171 = extract<23:16>(v2058)
  t172 = extract<15:8>(v2058)
  t173 = extract<63:56>(v2056)
  t174 = extract<55:48>(v2056)
  t175 = extract<47:40>(v2056)
  t176 = extract<39:32>(v2056)
  t177 = extract<31:24>(v2056)
  t178 = extract<23:16>(v2056)
  t179 = extract<15:8>(v2056)
  t180 = extract<63:56>(v2051)
  t181 = extract<55:48>(v2051)
  t182 = extract<47:40>(v2051)
  t183 = extract<39:32>(v2051)
  t184 = extract<31:24>(v2051)
  t185 = extract<23:16>(v2051)
  t186 = extract<15:8>(v2051)
  t187 = extract<63:56>(v2053)
  t188 = extract<55:48>(v2053)
  t189 = extract<47:40>(v2053)
  t190 = extract<39:32>(v2053)
  t191 = extract<31:24>(v2053)
  t192 = extract<23:16>(v2053)
  t193 = extract<15:8>(v2053)
  t194 = extract<63:56>(v2055)
  t195 = extract<55:48>(v2055)
  t196 = extract<47:40>(v2055)
  t197 = extract<39:32>(v2055)
  t198 = extract<31:24>(v2055)
  t199 = extract<23:16>(v2055)
  t200 = extract<15:8>(v2055)
  t201 = extract<63:56>(v2057)
  t202 = extract<55:48>(v2057)
  t203 = extract<47:40>(v2057)
  t204 = extract<39:32>(v2057)
  t205 = extract<31:24>(v2057)
  t206 = extract<23:16>(v2057)
  t207 = extract<15:8>(v2057)
  t208 = extract<63:56>(v2403)
  t209 = extract<55:48>(v2403)
  t210 = extract<47:40>(v2403)
  t211 = extract<39:32>(v2403)
  t212 = extract<31:24>(v2403)
  t213 = extract<23:16>(v2403)
  t214 = extract<15:8>(v2403)
  t215 = extract<63:56>(v2059)
  t216 = extract<55:48>(v2059)
  t217 = extract<47:40>(v2059)
  t218 = extract<39:32>(v2059)
  t219 = extract<31:24>(v2059)
  t220 = extract<23:16>(v2059)
  t221 = extract<15:8>(v2059)
  t222 = extract<63:56>(v2049)
  t223 = extract<55:48>(v2049)
  t224 = extract<47:40>(v2049)
  t225 = extract<39:32>(v2049)
  t226 = extract<31:24>(v2049)
  t227 = extract<23:16>(v2049)
  t228 = extract<15:8>(v2049)
  t229 = extract<63:56>(v2805)
  t230 = extract<55:48>(v2805)
  t231 = extract<47:40>(v2805)
  t232 = extract<39:32>(v2805)
  t233 = extract<31:24>(v2805)
  t234 = extract<23:16>(v2805)
  t235 = extract<15:8>(v2805)
  t236 = extract<63:56>(v2985)
  t237 = extract<55:48>(v2985)
  t238 = extract<47:40>(v2985)
  t239 = extract<39:32>(v2985)
  t240 = extract<31:24>(v2985)
  t241 = extract<23:16>(v2985)
  t242 = extract<15:8>(v2985)
  t243 = extract<63:56>(v3011)
  t244 = extract<55:48>(v3011)
  t245 = extract<47:40>(v3011)
  t246 = extract<39:32>(v3011)
  t247 = extract<31:24>(v3011)
  t248 = extract<23:16>(v3011)
  t249 = extract<15:8>(v3011)
  t250 = extract<63:56>(v3024)
  t251 = extract<55:48>(v3024)
  t252 = extract<47:40>(v3024)
  t253 = extract<39:32>(v3024)
  t254 = extract<31:24>(v3024)
  t255 = extract<23:16>(v3024)
  t256 = extract<15:8>(v3024)
  t257 = extract<63:56>(v3039)
  t258 = extract<55:48>(v3039)
  t259 = extract<47:40>(v3039)
  t260 = extract<39:32>(v3039)
  t261 = extract<31:24>(v3039)
  t262 = extract<23:16>(v3039)
  t263 = extract<15:8>(v3039)
  t264 = extract<63:56>(v3065)
  t265 = extract<55:48>(v3065)
  t266 = extract<47:40>(v3065)
  t267 = extract<39:32>(v3065)
  t268 = extract<31:24>(v3065)
  t269 = extract<23:16>(v3065)
  t270 = extract<15:8>(v3065)
  t271 = extract<63:56>(v3078)
  t272 = extract<55:48>(v3078)
  t273 = extract<47:40>(v3078)
  t274 = extract<39:32>(v3078)
  t275 = extract<31:24>(v3078)
  t276 = extract<23:16>(v3078)
  t277 = extract<15:8>(v3078)
  t278 = extract<63:56>(v3091)
  t279 = extract<55:48>(v3091)
  t280 = extract<47:40>(v3091)
  t281 = extract<39:32>(v3091)
  t282 = extract<31:24>(v3091)
  t283 = extract<23:16>(v3091)
  t284 = extract<15:8>(v3091)
  t285 = extract<63:56>(v3104)
  t286 = extract<55:48>(v3104)
  t287 = extract<47:40>(v3104)
  t288 = extract<39:32>(v3104)
  t289 = extract<31:24>(v3104)
  t290 = extract<23:16>(v3104)
  t291 = extract<15:8>(v3104)
  t292 = extract<63:56>(v3117)
  t293 = extract<55:48>(v3117)
  t294 = extract<47:40>(v3117)
  t295 = extract<39:32>(v3117)
  t296 = extract<31:24>(v3117)
  t297 = extract<23:16>(v3117)
  t298 = extract<15:8>(v3117)
  t299 = extract<63:56>(v3130)
  t300 = extract<55:48>(v3130)
  t301 = extract<47:40>(v3130)
  t302 = extract<39:32>(v3130)
  t303 = extract<31:24>(v3130)
  t304 = extract<23:16>(v3130)
  t305 = extract<15:8>(v3130)
  t306 = (extract<31:0>(v4694) - 0x145006f6)
  t307 = (v4696 + 0x145006f5)
  t308 = extract<63:56>(v5251)
  t309 = extract<55:48>(v5251)
  t310 = extract<47:40>(v5251)
  t311 = extract<39:32>(v5251)
  t312 = extract<31:24>(v5251)
  t313 = extract<23:16>(v5251)
  t314 = extract<15:8>(v5251)
  t315 = (extract<31:0>(v5962) & 0x1)
  t316 = extract<63:56>(v6005)
  t317 = extract<55:48>(v6005)
  t318 = extract<47:40>(v6005)
  t319 = extract<39:32>(v6005)
  t320 = extract<31:24>(v6004)
  t321 = extract<23:16>(v6004)
  t322 = extract<15:8>(v6004)
  t323 = extract<63:56>(v7059)
  t324 = extract<55:48>(v7059)
  t325 = extract<47:40>(v7059)
  t326 = extract<39:32>(v7059)
  t327 = extract<31:24>(v7059)
  t328 = extract<23:16>(v7059)
  t329 = extract<15:8>(v7059)
  t330 = extract<63:56>(v7366)
  t331 = extract<55:48>(v7366)
  t332 = extract<47:40>(v7366)
  t333 = extract<39:32>(v7366)
  t334 = extract<31:24>(v7366)
  t335 = extract<23:16>(v7366)
  t336 = extract<15:8>(v7366)
  t337 = extract<63:56>(v7640)
  t338 = extract<55:48>(v7640)
  t339 = extract<47:40>(v7640)
  t340 = extract<39:32>(v7640)
  t341 = extract<31:24>(v7640)
  t342 = extract<23:16>(v7640)
  t343 = extract<15:8>(v7640)
  t344 = extract<63:56>(v7730)
  t345 = extract<55:48>(v7730)
  t346 = extract<47:40>(v7730)
  t347 = extract<39:32>(v7730)
  t348 = extract<31:24>(v7730)
  t349 = extract<23:16>(v7730)
  t350 = extract<15:8>(v7730)
  t351 = extract<63:56>(v7752)
  t352 = extract<55:48>(v7752)
  t353 = extract<47:40>(v7752)
  t354 = extract<39:32>(v7752)
  t355 = extract<31:24>(v7752)
  t356 = extract<23:16>(v7752)
  t357 = extract<15:8>(v7752)
  t358 = extract<63:56>(v7777)
  t359 = extract<55:48>(v7777)
  t360 = extract<47:40>(v7777)
  t361 = extract<39:32>(v7777)
  t362 = extract<31:24>(v7777)
  t363 = extract<23:16>(v7777)
  t364 = extract<15:8>(v7777)
  t365 = extract<63:56>(v7798)
  t366 = extract<55:48>(v7798)
  t367 = extract<47:40>(v7798)
  t368 = extract<39:32>(v7798)
  t369 = extract<31:24>(v7798)
  t370 = extract<23:16>(v7798)
  t371 = extract<15:8>(v7798)
  t372 = extract<63:56>(v7846)
  t373 = extract<55:48>(v7846)
  t374 = extract<47:40>(v7846)
  t375 = extract<39:32>(v7846)
  t376 = extract<31:24>(v7846)
  t377 = extract<23:16>(v7846)
  t378 = extract<15:8>(v7846)
  t379 = extract<63:56>(v9170)
  t380 = extract<55:48>(v9170)
  t381 = extract<47:40>(v9170)
  t382 = extract<39:32>(v9170)
  t383 = extract<31:24>(v9170)
  t384 = extract<23:16>(v9170)
  t385 = extract<15:8>(v9170)
  t386 = extract<63:56>(v9183)
  t387 = extract<55:48>(v9183)
  t388 = extract<47:40>(v9183)
  t389 = extract<39:32>(v9183)
  t390 = extract<31:24>(v9183)
  t391 = extract<23:16>(v9183)
  t392 = extract<15:8>(v9183)
  t393 = extract<63:56>(v9196)
  t394 = extract<55:48>(v9196)
  t395 = extract<47:40>(v9196)
  t396 = extract<39:32>(v9196)
  t397 = extract<31:24>(v9196)
  t398 = extract<23:16>(v9196)
  t399 = extract<15:8>(v9196)
  t400 = extract<63:56>(v9209)
  t401 = extract<55:48>(v9209)
  t402 = extract<47:40>(v9209)
  t403 = extract<39:32>(v9209)
  t404 = extract<31:24>(v9209)
  t405 = extract<23:16>(v9209)
  t406 = extract<15:8>(v9209)
  t407 = extract<63:56>(v9222)
  t408 = extract<55:48>(v9222)
  t409 = extract<47:40>(v9222)
  t410 = extract<39:32>(v9222)
  t411 = extract<31:24>(v9222)
  t412 = extract<23:16>(v9222)
  t413 = extract<15:8>(v9222)
  t414 = extract<63:56>(v8777)
  t415 = extract<55:48>(v8777)
  t416 = extract<47:40>(v8777)
  t417 = extract<39:32>(v8777)
  t418 = extract<31:24>(v8777)
  t419 = extract<23:16>(v8777)
  t420 = extract<15:8>(v8777)
  t421 = extract<63:56>(v9131)
  t422 = extract<55:48>(v9131)
  t423 = extract<47:40>(v9131)
  t424 = extract<39:32>(v9131)
  t425 = extract<31:24>(v9131)
  t426 = extract<23:16>(v9131)
  t427 = extract<15:8>(v9131)
  t428 = extract<63:56>(v9309)
  t429 = extract<55:48>(v9309)
  t430 = extract<47:40>(v9309)
  t431 = extract<39:32>(v9309)
  t432 = extract<31:24>(v9309)
  t433 = extract<23:16>(v9309)
  t434 = extract<15:8>(v9309)
  t435 = extract<63:56>(v9384)
  t436 = extract<55:48>(v9384)
  t437 = extract<47:40>(v9384)
  t438 = extract<39:32>(v9384)
  t439 = extract<31:24>(v9384)
  t440 = extract<23:16>(v9384)
  t441 = extract<15:8>(v9384)
  t442 = extract<63:56>(v9501)
  t443 = extract<55:48>(v9501)
  t444 = extract<47:40>(v9501)
  t445 = extract<39:32>(v9501)
  t446 = extract<31:24>(v9501)
  t447 = extract<23:16>(v9501)
  t448 = extract<15:8>(v9501)
  t449 = extract<63:56>(v9536)
  t450 = extract<55:48>(v9536)
  t451 = extract<47:40>(v9536)
  t452 = extract<39:32>(v9536)
  t453 = extract<31:24>(v9536)
  t454 = extract<23:16>(v9536)
  t455 = extract<15:8>(v9536)
  t456 = extract<63:56>(v9571)
  t457 = extract<55:48>(v9571)
  t458 = extract<47:40>(v9571)
  t459 = extract<39:32>(v9571)
  t460 = extract<31:24>(v9571)
  t461 = extract<23:16>(v9571)
  t462 = extract<15:8>(v9571)
  t463 = extract<63:56>(v9678)
  t464 = extract<55:48>(v9678)
  t465 = extract<47:40>(v9678)
  t466 = extract<39:32>(v9678)
  t467 = extract<31:24>(v9678)
  t468 = extract<23:16>(v9678)
  t469 = extract<15:8>(v9678)
  t470 = extract<7:0>(v10083)
  t471 = (0x2 * extract<7:0>(v10083))
  t472 = (0x3 * extract<7:0>(v10083))
  t473 = (0x4 * extract<7:0>(v10083))
  t474 = (0x5 * extract<7:0>(v10083))
  t475 = (0x6 * extract<7:0>(v10083))
  t476 = (0x7 * extract<7:0>(v10083))
  t477 = (0x8 * extract<7:0>(v10083))
  t478 = (0x9 * extract<7:0>(v10083))
  t479 = (0xa * extract<7:0>(v10083))
  t480 = (0xb * extract<7:0>(v10083))
  t481 = (0xc * extract<7:0>(v10083))
  t482 = (0xd * extract<7:0>(v10083))
  t483 = (0xe * extract<7:0>(v10083))
  t484 = (0xf * extract<7:0>(v10083))
  t485 = (0x10 * extract<7:0>(v10083))
  t486 = (0x11 * extract<7:0>(v10083))
  t487 = (0x12 * extract<7:0>(v10083))
  t488 = (0x13 * extract<7:0>(v10083))
  t489 = (0x14 * extract<7:0>(v10083))
  t490 = (0x15 * extract<7:0>(v10083))
  t491 = (0x16 * extract<7:0>(v10083))
  t492 = (0x17 * extract<7:0>(v10083))
  t493 = (0x18 * extract<7:0>(v10083))
  t494 = (0x19 * extract<7:0>(v10083))
  t495 = (0x1a * extract<7:0>(v10083))
  t496 = (0x1b * extract<7:0>(v10083))
  t497 = (0x1c * extract<7:0>(v10083))
  t498 = (0x1d * extract<7:0>(v10083))
  t499 = (0x1e * extract<7:0>(v10083))
  t500 = (0x1f * extract<7:0>(v10083))
  t501 = (0x20 * extract<7:0>(v10083))
  t502 = (0x21 * extract<7:0>(v10083))
  t503 = (0x22 * extract<7:0>(v10083))
  t504 = (0x23 * extract<7:0>(v10083))
  t505 = (0x24 * extract<7:0>(v10083))
  t506 = (0x25 * extract<7:0>(v10083))
  t507 = (0x26 * extract<7:0>(v10083))
  t508 = (0x27 * extract<7:0>(v10083))
  t509 = (0x28 * extract<7:0>(v10083))
  t510 = (0x29 * extract<7:0>(v10083))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141957414: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141984072: mov rbp, rsp
    rbp = v2770;

    // 0x14198407c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141984087: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141984093: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1419840ba: mov rsi, rdx
    rsi = v2846;

    // 0x1419840cf: mov rbx, rdx
    rbx = v2867;

    // 0x1419840d6: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1419840f4: mov r14, rsi
    r14 = v2848;

    // 0x141984102: mov rsi, rdx
    rsi = v2920;

    // 0x141984105: mov r10, rdx
    r10 = v2920;

    // 0x141984122: imul rdi, rcx
    rdi = v2955;

    // 0x14198412c: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141984141: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14198414d: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141984159: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141984161: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141984170: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14198417f: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14198418e: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14198419d: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1419841ac: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1419841bb: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1419841ca: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1419841fb: mov rdx, r10
    rdx = v2924;

    // 0x1419841fe: mov rsi, r10
    rsi = v2924;

    // 0x141984214: imul rdi, rcx
    rdi = v3189;

    // 0x14198421b: mov r10, r8
    r10 = v3037;

    // 0x141984248: mov r11, rax
    r11 = v3247;

    // 0x14198427c: mov rax, r9
    rax = v2818;

    // 0x141984283: mov r9, rsi
    r9 = v3306;

    // 0x1419842a0: mov r8, rsi
    r8 = v3329;

    // 0x1419842b3: mov r8, rdi
    r8 = v3343;

    // 0x1419842b6: imul r8, r9
    r8 = v3351;

    // 0x1419842ed: sub rdi, r10
    rdi = v3408;

    // 0x1419842f0: add rcx, r10
    rcx = v3424;

    // 0x1419842f7: add rcx, rdi
    rcx = v3444;

    // 0x141984312: mov r9, rcx
    r9 = v3466;

    // 0x141984315: mov r10, rcx
    r10 = v3466;

    // 0x141984318: xor r9, r8
    r9 = v3468;

    // 0x14198431f: mov rcx, r9
    rcx = v3481;

    // 0x141984326: mov rdi, r9
    rdi = v3481;

    // 0x14198434b: mov r9, r10
    r9 = v3472;

    // 0x14198434e: xor r9, r8
    r9 = v3531;

    // 0x141984355: mov rcx, r9
    rcx = v3542;

    // 0x14198435c: mov rdx, r9
    rdx = v3542;

    // 0x14198437a: mov r9, r10
    r9 = v3472;

    // 0x14198437d: mov r14, r10
    r14 = v3472;

    // 0x141984387: xor r9, r8
    r9 = v3589;

    // 0x14198438e: mov rcx, r9
    rcx = v3613;

    // 0x141984395: mov r10, r9
    r10 = v3613;

    // 0x1419843d4: mov r8, r13
    r8 = v3512;

    // 0x1419843e9: or r11, rcx
    r11 = v3644;

    // 0x1419843f9: mov r11, r14
    r11 = v3593;

    // 0x1419843fc: xor r11, r10
    r11 = v3734;

    // 0x141984403: mov rcx, r11
    rcx = v3745;

    // 0x14198440a: mov r14, r11
    r14 = v3745;

    // 0x141984439: imul r8, rcx
    r8 = v3710;

    // 0x141984466: mov r11, rax
    r11 = v3304;

    // 0x14198446f: mov rcx, rsi
    rcx = v3838;

    // 0x141984472: imul rcx, qword ptr [rbp - 0x20]
    rcx = v3890;

    // 0x141984487: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3247;

    // 0x141984497: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2867;

    // 0x14198449f: sub rsi, r10
    rsi = v3932;

    // 0x1419844a2: add rdi, r10
    rdi = v3940;

    // 0x1419844a5: mov r14, qword ptr [rbp - 0x28]
    r14 = v2848;

    // 0x1419844ad: add rdi, rsi
    rdi = v3962;

    // 0x1419844cf: mov r10, qword ptr [rbp - 0x18]
    r10 = v2926;

    // 0x1419844d3: mov rax, r10
    rax = v4008;

    // 0x1419844f6: add rsi, rcx
    rsi = v4045;

    // 0x141984531: mov rcx, r10
    rcx = v4008;

    // 0x14198454b: add rax, rdi
    rax = v4143;

    // 0x141984583: sub rax, rcx
    rax = v4210;

    // 0x14198459d: add rsi, rcx
    rsi = v4247;

    // 0x1419845a4: add rsi, rdx
    rsi = v4255;

    // 0x1419845d5: mov r15, rax
    r15 = v4315;

    // 0x1419845f5: imul rax, qword ptr [rbp - 0x50]
    rax = v4344;

    // 0x141984607: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3848;

    // 0x141984621: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4393;

    // 0x141984656: mov r8, r11
    r8 = v3873;

    // 0x141984666: sub rdi, rsi
    rdi = v4479;

    // 0x141984680: add r10, rsi
    r10 = v4521;

    // 0x141984683: mov rbx, r14
    rbx = v3970;

    // 0x14198468a: add r10, rdx
    r10 = v4529;

    // 0x141984699: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3052;

    // 0x1419846a0: mov rdx, rcx
    rdx = v4564;

    // 0x1419846a6: mov rsi, rcx
    rsi = v4564;

    // 0x1419846a9: mov r10, rcx
    r10 = v4564;

    // 0x1419846ba: mov rax, r9
    rax = v4593;

    // 0x1419846c8: mov rdi, rcx
    rdi = v4606;

    // 0x1419846dd: add rdi, r11
    rdi = v4619;

    // 0x1419846e0: mov r14, rdi
    r14 = v4634;

    // 0x1419846e3: add rdi, rax
    rdi = v4599;

    // 0x141984703: mov r12, qword ptr [rbp - 0x118]
    r12 = v3091;

    // 0x14198470a: sub r12d, eax
    r12 = t1;

    // 0x14198470d: add r12d, 0x145006f5
    r12 = t2;

    // 0x14198471f: mov r11, qword ptr [rbp - 0x10]
    r11 = v2998;

    // 0x14198472e: mov r11, qword ptr [rbp - 0x88]
    r11 = v3011;

    // 0x141984735: sub r11, rax
    r11 = t3;

    // 0x1419847b7: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4053;

    // 0x1419847be: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4091;

    // 0x1419847c9: mov r8, rax
    r8 = v4814;

    // 0x1419847db: mov r15, r10
    r15 = v4577;

    // 0x1419848a3: mov r9, qword ptr [rbp - 0x120]
    r9 = v3117;

    // 0x1419848aa: mov r10, qword ptr [rbp - 0x58]
    r10 = v4151;

    // 0x1419848bb: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4665;

    // 0x1419848d7: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4267;

    // 0x141984904: mov rax, qword ptr [rbp - 0x128]
    rax = v3037;

    // 0x14198490b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4787;

    // 0x141984916: mov rdx, rsi
    rdx = v5345;

    // 0x141984929: mov r11, qword ptr [rbp - 0x20]
    r11 = v3306;

    // 0x14198492d: imul rax, r11
    rax = v5381;

    // 0x14198493b: mov r13, qword ptr [rbp - 0x90]
    r13 = v4457;

    // 0x141984945: mov rsi, rdi
    rsi = v5365;

    // 0x14198494e: mov r8, rsi
    r8 = v5408;

    // 0x14198496e: mov r12, qword ptr [rbp - 0x38]
    r12 = v2867;

    // 0x141984976: sub rdi, rsi
    rdi = v5445;

    // 0x141984989: add rax, rsi
    rax = v5477;

    // 0x141984999: mov r8, rcx
    r8 = v5495;

    // 0x1419849ab: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3472;

    // 0x1419849b2: mov rsi, rbx
    rsi = v5511;

    // 0x1419849b5: xor rsi, rax
    rsi = v5509;

    // 0x1419849bc: mov rcx, rsi
    rcx = v5522;

    // 0x1419849c3: mov rdi, rsi
    rdi = v5522;

    // 0x1419849cd: add r8, rdx
    r8 = v5503;

    // 0x1419849e2: mov r10, rdi
    r10 = v5581;

    // 0x1419849f6: mov r14, qword ptr [rbp - 0x68]
    r14 = v3024;

    // 0x1419849fa: mov rsi, r14
    rsi = v5603;

    // 0x1419849fd: xor rsi, rdx
    rsi = t4;

    // 0x141984a00: imul rsi, rdx
    rsi = t5;

    // 0x141984a04: mov rcx, rsi
    rcx = v5614;

    // 0x141984a07: shr rcx, 0x3c
    rcx = t6;

    // 0x141984a0b: mov rax, rsi
    rax = v5614;

    // 0x141984a0e: shr rax, 0x20
    rax = t7;

    // 0x141984a12: shr rax, cl
    rax = t8;

    // 0x141984a1f: mov r8, r14
    r8 = v5603;

    // 0x141984a22: xor r8, rdi
    r8 = t9;

    // 0x141984a25: imul r8, rdi
    r8 = t10;

    // 0x141984a29: mov rcx, r8
    rcx = v5654;

    // 0x141984a2c: shr rcx, 0x3c
    rcx = t11;

    // 0x141984a30: mov r9, r8
    r9 = v5654;

    // 0x141984a33: shr r9, 0x20
    r9 = t12;

    // 0x141984a37: shr r9, cl
    r9 = t13;

    // 0x141984a3a: xor rax, rsi
    rax = t14;

    // 0x141984a3d: imul rax, rdx
    rax = t15;

    // 0x141984a41: xor r9, r8
    r9 = t16;

    // 0x141984a44: imul r9, rdi
    r9 = t17;

    // 0x141984a48: xor r9, rax
    r9 = t18;

    // 0x141984a55: xor rdx, r9
    rdx = t19;

    // 0x141984a62: mov rdi, r14
    rdi = v5603;

    // 0x141984a65: xor rdi, rsi
    rdi = t20;

    // 0x141984a68: imul rdi, rsi
    rdi = t21;

    // 0x141984a6c: mov rcx, rdi
    rcx = v5732;

    // 0x141984a6f: shr rcx, 0x3c
    rcx = t22;

    // 0x141984a73: mov r8, rdi
    r8 = v5732;

    // 0x141984a76: shr r8, 0x20
    r8 = t23;

    // 0x141984a7a: shr r8, cl
    r8 = t24;

    // 0x141984a7d: xor r8, rdi
    r8 = t25;

    // 0x141984a80: imul r8, rsi
    r8 = t26;

    // 0x141984a84: xor r8, rax
    r8 = t27;

    // 0x141984a91: xor rdi, r8
    rdi = t28;

    // 0x141984a9e: mov r8, r14
    r8 = v5603;

    // 0x141984aa1: xor r8, rsi
    r8 = t29;

    // 0x141984aa4: imul r8, rsi
    r8 = t30;

    // 0x141984aa8: mov rcx, r8
    rcx = v5799;

    // 0x141984aab: shr rcx, 0x3c
    rcx = t31;

    // 0x141984aaf: mov r9, r8
    r9 = v5799;

    // 0x141984ab2: shr r9, 0x20
    r9 = t32;

    // 0x141984ab6: shr r9, cl
    r9 = t33;

    // 0x141984ab9: or rdi, rdx
    rdi = t34;

    // 0x141984abc: xor r9, r8
    r9 = t35;

    // 0x141984abf: imul r9, rsi
    r9 = t36;

    // 0x141984ac3: xor r9, rax
    r9 = t37;

    // 0x141984ad0: xor rcx, r9
    rcx = t38;

    // 0x141984ae0: imul rsi, qword ptr [rbp - 0x50]
    rsi = v5864;

    // 0x141984afc: imul rdx, r8
    rdx = v5898;

    // 0x141984b03: or rcx, rdi
    rcx = t39;

    // 0x141984b0d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4730;

    // 0x141984b1c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4755;

    // 0x141984b2b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4770;

    // 0x141984b33: sete r8b
    r8 = t40;

    // 0x141984b37: mov r15, r8
    r15 = v5960;

    // 0x141984b44: mov r8, r14
    r8 = v5603;

    // 0x141984b47: xor r8, rdi
    r8 = t41;

    // 0x141984b4a: imul r8, rdi
    r8 = t42;

    // 0x141984b4e: mov rcx, r8
    rcx = v5975;

    // 0x141984b51: shr rcx, 0x3c
    rcx = t43;

    // 0x141984b55: mov r9, r8
    r9 = v5975;

    // 0x141984b58: shr r9, 0x20
    r9 = t44;

    // 0x141984b5c: shr r9, cl
    r9 = t45;

    // 0x141984b5f: and r15d, r11d
    r15 = t46;

    // 0x141984b66: xor r9, r8
    r9 = t47;

    // 0x141984b69: imul r9, rdi
    r9 = t48;

    // 0x141984b6d: xor r9, rax
    r9 = t49;

    // 0x141984b73: sub r9, rdx
    r9 = t50;

    // 0x141984b80: add r14, r9
    r14 = t51;

    // 0x141984b8d: mov r8, rbx
    r8 = v5511;

    // 0x141984b90: xor r8, rdi
    r8 = v6067;

    // 0x141984b97: mov rcx, r8
    rcx = v6078;

    // 0x141984b9e: mov rsi, r8
    rsi = v6078;

    // 0x141984ba8: imul r14, r15
    r14 = t52;

    // 0x141984bac: add r14, rdx
    r14 = t53;

    // 0x141984bc0: mov r8, rbx
    r8 = v5511;

    // 0x141984bc3: xor r8, rdi
    r8 = v6130;

    // 0x141984bca: mov rcx, r8
    rcx = v6141;

    // 0x141984bd1: mov rdx, r8
    rdx = v6141;

    // 0x141984bef: mov r8, rbx
    r8 = v5511;

    // 0x141984bf2: mov r11, rbx
    r11 = v5511;

    // 0x141984bf5: xor r8, rdi
    r8 = v6188;

    // 0x141984bfc: mov rcx, r8
    rcx = v6201;

    // 0x141984c03: mov r9, r8
    r9 = v6201;

    // 0x141984c41: sub rsi, r14
    rsi = t54;

    // 0x141984c69: mov r8, r11
    r8 = v6192;

    // 0x141984c6c: xor r8, rdi
    r8 = v6329;

    // 0x141984c73: mov rcx, r8
    rcx = v6340;

    // 0x141984c7a: mov r9, r8
    r9 = v6340;

    // 0x141984cb0: mov rax, rdi
    rax = v6413;

    // 0x141984cc1: mov r8, r11
    r8 = v6192;

    // 0x141984cc4: xor r8, rdi
    r8 = v6433;

    // 0x141984ccb: mov rcx, r8
    rcx = v6444;

    // 0x141984cd2: mov r9, r8
    r9 = v6444;

    // 0x141984ced: mov rcx, r9
    rcx = v6484;

    // 0x141984cf0: sub rcx, r14
    rcx = t55;

    // 0x141984cf3: sub rcx, rsi
    rcx = v6504;

    // 0x141984d00: add r8, rcx
    r8 = t56;

    // 0x141984d0d: mov rdi, r10
    rdi = v5958;

    // 0x141984d10: mov r9, r10
    r9 = v5958;

    // 0x141984d13: xor r9, rdx
    r9 = v6530;

    // 0x141984d1a: mov rcx, r9
    rcx = v6543;

    // 0x141984d21: mov r10, r9
    r10 = v6543;

    // 0x141984d35: mov rbx, rdi
    rbx = v6532;

    // 0x141984d38: mov r15, rdi
    r15 = v6532;

    // 0x141984d3b: xor rbx, r11
    rbx = v6572;

    // 0x141984d42: mov rcx, rbx
    rcx = v6585;

    // 0x141984d49: mov rdi, rbx
    rdi = v6585;

    // 0x141984d50: shr rdi, cl
    rdi = v6600;

    // 0x141984d65: mov r12, r13
    r12 = v5397;

    // 0x141984d73: mov rax, qword ptr [rbp - 0x28]
    rax = v2848;

    // 0x141984d7d: add rdx, r14
    rdx = v6111;

    // 0x141984d8a: sub r9, rdx
    r9 = t57;

    // 0x141984db7: mov r11, r15
    r11 = v6576;

    // 0x141984dba: mov r13, r15
    r13 = v6576;

    // 0x141984dbd: xor r11, r10
    r11 = v6729;

    // 0x141984dc4: mov rcx, r11
    rcx = v6742;

    // 0x141984dcb: mov r15, r11
    r15 = v6742;

    // 0x141984dff: mov r15, r13
    r15 = v6733;

    // 0x141984e02: mov rax, r13
    rax = v6733;

    // 0x141984e0c: xor r15, r11
    r15 = v6815;

    // 0x141984e13: mov rcx, r15
    rcx = v6839;

    // 0x141984e1a: mov r13, r15
    r13 = v6839;

    // 0x141984e48: mov r15, rcx
    r15 = v6907;

    // 0x141984e55: mov r11, rax
    r11 = v6819;

    // 0x141984e58: xor r11, r10
    r11 = v6916;

    // 0x141984e5f: mov rcx, r11
    rcx = v6927;

    // 0x141984e66: mov rax, r11
    rax = v6927;

    // 0x141984e81: mov rcx, rax
    rcx = v6967;

    // 0x141984e84: sub rcx, r14
    rcx = t58;

    // 0x141984e87: sub rcx, rsi
    rcx = v6987;

    // 0x141984e8a: sub rcx, r8
    rcx = v6995;

    // 0x141984e8d: sub rcx, r9
    rcx = v7003;

    // 0x141984e9a: add rax, rcx
    rax = t59;

    // 0x141984e9d: add rdx, qword ptr [rbp - 0x130]
    rdx = t60;

    // 0x141984ea4: add rdx, r9
    rdx = v7029;

    // 0x141984eb1: add rcx, rdx
    rcx = t61;

    // 0x141984eb8: add rcx, rax
    rcx = v7047;

    // 0x141984ebf: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2805;

    // 0x141984ec6: mov rax, qword ptr [rbp - 0x70]
    rax = v3986;

    // 0x141984eca: sub rdi, rax
    rdi = v7078;

    // 0x141984ecd: mov r9, qword ptr [rbp - 0x50]
    r9 = v3806;

    // 0x141984ed1: mov rcx, r9
    rcx = v7090;

    // 0x141984ed4: imul rcx, rdi
    rcx = v7082;

    // 0x141984ed8: add rax, rcx
    rax = v7094;

    // 0x141984edb: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3078;

    // 0x141984ee2: sub r11, rax
    r11 = t62;

    // 0x141984ee5: mov r14, qword ptr [rbp - 0x40]
    r14 = v5878;

    // 0x141984ee9: imul r11, r14
    r11 = v7108;

    // 0x141984eed: add rcx, r11
    rcx = t63;

    // 0x141984ef0: sub rdi, rcx
    rdi = t64;

    // 0x141984efc: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3232;

    // 0x141984f03: mov rdx, rdi
    rdx = v7130;

    // 0x141984f06: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6005;

    // 0x141984f0a: imul rdx, rbx
    rdx = t65;

    // 0x141984f1c: sub rsi, rax
    rsi = t66;

    // 0x141984f1f: sub rsi, r11
    rsi = t67;

    // 0x141984f22: sub rsi, rdx
    rsi = t68;

    // 0x141984f25: mov r12, qword ptr [rbp - 0x20]
    r12 = v6285;

    // 0x141984f2d: sub rcx, rax
    rcx = t66;

    // 0x141984f30: sub rcx, r11
    rcx = t69;

    // 0x141984f33: sub rcx, rdx
    rcx = t70;

    // 0x141984f36: sub rcx, rsi
    rcx = v7224;

    // 0x141984f39: mov r10, qword ptr [rbp - 0x88]
    r10 = v3011;

    // 0x141984f40: sub r10, rax
    r10 = t71;

    // 0x141984f43: sub r10, r11
    r10 = t72;

    // 0x141984f46: sub r10, rdx
    r10 = t73;

    // 0x141984f49: sub r10, rsi
    r10 = v7258;

    // 0x141984f4c: add rsi, rdx
    rsi = v7168;

    // 0x141984f4f: mov rdx, r11
    rdx = v7118;

    // 0x141984f52: add rdx, rax
    rdx = t74;

    // 0x141984f55: sub rdi, rsi
    rdi = t75;

    // 0x141984f58: add rdx, rsi
    rdx = t76;

    // 0x141984f5b: mov r11, qword ptr [rbp - 0x10]
    r11 = v6413;

    // 0x141984f63: sub r10, rcx
    r10 = v7266;

    // 0x141984f66: mov rax, rdi
    rax = v7292;

    // 0x141984f69: sub rax, rcx
    rax = v7322;

    // 0x141984f6c: add rdx, rcx
    rdx = v7300;

    // 0x141984f6f: mov r8, qword ptr [rbp - 0x60]
    r8 = v6686;

    // 0x141984f77: sub rax, r10
    rax = v7324;

    // 0x141984f7a: add rdx, r10
    rdx = v7332;

    // 0x141984f81: add rdx, rax
    rdx = v7354;

    // 0x141984f95: mov rax, qword ptr [rbp - 0xd8]
    rax = v2985;

    // 0x141984f9c: imul rcx, rax
    rcx = t77;

    // 0x141984faa: mov rdx, rax
    rdx = v7387;

    // 0x141984fad: imul rdx, r13
    rdx = t78;

    // 0x141984fb4: imul r13, rax
    r13 = t79;

    // 0x141984fc2: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4457;

    // 0x141984fe0: add rsi, rdx
    rsi = v7397;

    // 0x141984fe3: mov r10, r14
    r10 = v7116;

    // 0x141984fe6: imul rsi, r14
    rsi = v7444;

    // 0x141984fea: add rcx, rsi
    rcx = t80;

    // 0x141984fed: sub r13, rsi
    r13 = t81;

    // 0x141984ff0: sub rdx, rsi
    rdx = t82;

    // 0x141985007: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3986;

    // 0x14198500b: add rdi, rdx
    rdi = v7474;

    // 0x14198500e: add rsi, rdx
    rsi = t83;

    // 0x141985011: mov rdx, r13
    rdx = v7466;

    // 0x141985014: imul rdx, rbx
    rdx = t84;

    // 0x141985018: mov r14, r11
    r14 = v7308;

    // 0x14198501b: or r14, r12
    r14 = v7202;

    // 0x14198501e: sub rdi, rdx
    rdi = t85;

    // 0x141985029: sub rsi, rdx
    rsi = t86;

    // 0x14198502c: add rdx, rdi
    rdx = v7519;

    // 0x14198502f: sub rsi, rdi
    rsi = v7555;

    // 0x14198503c: add rdi, rsi
    rdi = t87;

    // 0x14198503f: add rcx, rdx
    rcx = t88;

    // 0x141985042: sub r13, rdx
    r13 = t89;

    // 0x141985049: add rcx, rdi
    rcx = v7589;

    // 0x14198504c: sub r13, rdi
    r13 = v7597;

    // 0x141985057: add r13, rcx
    r13 = v7609;

    // 0x14198506b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3024;

    // 0x14198506f: imul rcx, rdi
    rcx = t90;

    // 0x141985073: mov rdx, r9
    rdx = v7090;

    // 0x141985076: imul rdx, rdi
    rdx = v7661;

    // 0x141985084: imul rsi, rdx
    rsi = t91;

    // 0x141985088: add rsi, rcx
    rsi = t92;

    // 0x141985095: imul rcx, rdi
    rcx = t93;

    // 0x1419850a3: imul r9, rdx
    r9 = t94;

    // 0x1419850a7: add r9, rcx
    r9 = t95;

    // 0x1419850aa: mov rdx, r10
    rdx = v7452;

    // 0x1419850ad: or rdx, r8
    rdx = v7707;

    // 0x1419850b0: or rdx, rbx
    rdx = t96;

    // 0x1419850b3: or rdx, r15
    rdx = v7716;

    // 0x1419850b6: or rdx, r14
    rdx = v7723;

    // 0x1419850c0: imul r9, rdx
    r9 = t97;

    // 0x1419850c4: add r9, rsi
    r9 = t98;

    // 0x1419850cb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3848;

    // 0x1419850cf: imul rcx, rdx
    rcx = t99;

    // 0x1419850d3: add rcx, qword ptr [rbp - 0x48]
    rcx = t100;

    // 0x1419850db: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3039;

    // 0x1419850e2: sub rdx, rax
    rdx = t101;

    // 0x1419850ec: mov cl, byte ptr [rbp - 0x78]
    rcx = t102;

    // 0x1419850ef: or cl, byte ptr [rbp - 0x38]
    rcx = t103;

    // 0x1419850f8: or rsi, rbx
    rsi = v7166;

    // 0x141985105: lea rcx, [rdx + r10]
    rcx = t104;

    // 0x141985109: imul rsi, rcx
    rsi = t105;

    // 0x14198510d: mov rbx, rsi
    rbx = v7846;

    // 0x141985119: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3232;

    // 0x141985121: mov r8, rdx
    r8 = v7865;

    // 0x14198512c: mov r11, rdx
    r11 = v7865;

    // 0x14198515b: or r11, r15
    r11 = v7944;

    // 0x1419851a8: or rdx, r13
    rdx = v8077;

    // 0x1419851ab: sub r10, rbx
    r10 = t106;

    // 0x1419851ae: mov rdi, r10
    rdi = v8091;

    // 0x1419851b1: sub rdi, rax
    rdi = t107;

    // 0x1419851b9: mov r14, qword ptr [rbp - 0x138]
    r14 = v5928;

    // 0x1419851c5: mov r8, qword ptr [rbp - 0x140]
    r8 = v5943;

    // 0x1419851e1: lea rax, [rdi + rdx]
    rax = v8101;

    // 0x1419851ed: sub rdi, rax
    rdi = v8101;

    // 0x1419851f0: add r11, rdi
    r11 = v8156;

    // 0x1419851fc: mov rax, r14
    rax = v8111;

    // 0x141985212: mov r14, qword ptr [rbp - 0x90]
    r14 = v4457;

    // 0x141985258: mov r13, r15
    r13 = v8317;

    // 0x14198525b: xor r13, rbx
    r13 = v8319;

    // 0x141985262: mov rcx, r13
    rcx = v8330;

    // 0x141985269: mov rax, r13
    rax = v8330;

    // 0x141985270: shr rax, cl
    rax = v8345;

    // 0x141985280: mov r13, r15
    r13 = v8317;

    // 0x141985283: xor r13, r8
    r13 = v8366;

    // 0x14198528a: mov rcx, r13
    rcx = v8377;

    // 0x141985291: mov rdx, r13
    rdx = v8377;

    // 0x1419852b3: mov rbx, r15
    rbx = v8317;

    // 0x1419852ba: xor rbx, r8
    rbx = v8428;

    // 0x1419852c1: mov rcx, rbx
    rcx = v8450;

    // 0x1419852c8: mov r13, rbx
    r13 = v8450;

    // 0x14198530d: or r8, rcx
    r8 = v8481;

    // 0x14198531d: xor r15, r8
    r15 = v8570;

    // 0x141985324: mov rcx, r15
    rcx = v8579;

    // 0x14198532b: mov r13, r15
    r13 = v8579;

    // 0x14198533f: mov r12, qword ptr [rbp - 0x158]
    r12 = v4543;

    // 0x141985346: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5551;

    // 0x141985374: sub rdi, r11
    rdi = v8156;

    // 0x141985377: add rdi, rdx
    rdi = t108;

    // 0x14198537a: add r10, qword ptr [rbp - 0xf8]
    r10 = t109;

    // 0x141985381: mov r15, qword ptr [rbp - 0x78]
    r15 = v7846;

    // 0x141985385: add r15, qword ptr [rbp - 0xd0]
    r15 = v8705;

    // 0x14198538c: mov rax, qword ptr [rbp - 0x80]
    rax = v8141;

    // 0x141985390: sub r10, rax
    r10 = v8697;

    // 0x141985393: add r15, rax
    r15 = v8707;

    // 0x141985396: sub r10, r11
    r10 = v8717;

    // 0x141985399: add r15, r11
    r15 = v8725;

    // 0x14198539c: mov r12, qword ptr [rbp - 0x60]
    r12 = v6686;

    // 0x1419853a4: sub r10, rdi
    r10 = v8733;

    // 0x1419853a7: add r15, rdi
    r15 = v8741;

    // 0x1419853aa: mov r13, qword ptr [rbp - 0x58]
    r13 = v6914;

    // 0x1419853b2: add r15, r10
    r15 = v8763;

    // 0x1419853bf: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3052;

    // 0x1419853ca: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3806;

    // 0x1419853e0: add rdx, rax
    rdx = v8789;

    // 0x1419853fb: mov r8, rdi
    r8 = v8787;

    // 0x141985409: add r8, rcx
    r8 = v8815;

    // 0x14198540c: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5345;

    // 0x141985413: add r10, r8
    r10 = v8846;

    // 0x141985416: mov r11, qword ptr [rbp - 0x40]
    r11 = v5878;

    // 0x14198541a: imul r10, r11
    r10 = v8848;

    // 0x141985421: add rcx, rax
    rcx = v8862;

    // 0x141985424: mov rsi, rcx
    rsi = v8870;

    // 0x141985427: mov r14, qword ptr [rbp - 0x18]
    r14 = v6005;

    // 0x14198542b: imul rsi, r14
    rsi = t110;

    // 0x141985439: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4457;

    // 0x141985443: add rax, r8
    rax = v8890;

    // 0x141985446: sub rax, rsi
    rax = t111;

    // 0x141985449: sub rax, r10
    rax = t112;

    // 0x141985456: add rdi, rax
    rdi = t113;

    // 0x14198546a: add r9, rax
    r9 = v8940;

    // 0x14198546d: add r9, r8
    r9 = v8947;

    // 0x141985473: sub r8, rsi
    r8 = t114;

    // 0x14198547b: sub r8, rdi
    r8 = v8971;

    // 0x141985488: add rax, r8
    rax = t115;

    // 0x141985490: sub r9, rsi
    r9 = t116;

    // 0x141985493: sub r9, r10
    r9 = t117;

    // 0x141985496: sub r9, rdi
    r9 = v9013;

    // 0x141985499: sub r9, rax
    r9 = v9021;

    // 0x1419854a6: add r8, r9
    r8 = t118;

    // 0x1419854a9: sub rcx, rsi
    rcx = t119;

    // 0x1419854ac: sub rcx, rdi
    rcx = v9047;

    // 0x1419854af: mov r9, r10
    r9 = v8858;

    // 0x1419854b2: add r9, rdx
    r9 = v9063;

    // 0x1419854b5: add r9, rsi
    r9 = t120;

    // 0x1419854b8: add r9, rdi
    r9 = v9073;

    // 0x1419854bb: sub rcx, rax
    rcx = v9055;

    // 0x1419854be: add r9, rax
    r9 = v9081;

    // 0x1419854c1: mov rdi, r12
    rdi = v8749;

    // 0x1419854c8: sub rcx, r8
    rcx = v9089;

    // 0x1419854cb: add r9, r8
    r9 = v9097;

    // 0x1419854d2: add r9, rcx
    r9 = v9119;

    // 0x1419854d5: mov rcx, r13
    rcx = v8771;

    // 0x1419854d8: or rcx, r12
    rcx = v8749;

    // 0x1419854e3: mov rax, qword ptr [rbp - 0x148]
    rax = v6389;

    // 0x1419854f1: mov r13, qword ptr [rbp - 0x110]
    r13 = v2673;

    // 0x1419854f8: mov rax, qword ptr [rbp - 0x28]
    rax = v7059;

    // 0x141985500: mov rax, qword ptr [rbp - 0xe8]
    rax = v7366;

    // 0x14198550b: mov rax, qword ptr [rbp - 0xd8]
    rax = v7640;

    // 0x141985516: mov rax, qword ptr [rbp - 0x68]
    rax = v7752;

    // 0x141985521: mov rax, qword ptr [rbp - 0x30]
    rax = v7777;

    // 0x14198553a: setne al
    rax = t121;

    // 0x14198553d: or al, dl
    rax = t121;

    // 0x14198553f: and al, bl
    rax = t121;

    // 0x141985544: or rax, rcx
    rax = v9273;

    // 0x141985555: imul rcx, rax
    rcx = v9293;

    // 0x141985566: imul rdx, qword ptr [rbp - 0x160]
    rdx = v3065;

    // 0x141985575: mov r12, qword ptr [rbp - 0x100]
    r12 = v3130;

    // 0x14198557c: mov rax, qword ptr [rbp - 0xe0]
    rax = v3472;

    // 0x141985583: sub r12, rax
    r12 = v9324;

    // 0x141985590: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3806;

    // 0x141985594: imul rcx, rsi
    rcx = v9336;

    // 0x1419855a2: imul rdx, rsi
    rdx = v9344;

    // 0x1419855a6: imul rsi, r12
    rsi = v9328;

    // 0x1419855aa: mov r8, qword ptr [rbp - 0x168]
    r8 = v3104;

    // 0x1419855b1: mov r10, r8
    r10 = v9354;

    // 0x1419855b4: lea r13, [rax + rsi]
    r13 = v9350;

    // 0x1419855b8: sub r8, r13
    r8 = t122;

    // 0x1419855bb: imul r8, r11
    r8 = v9360;

    // 0x1419855bf: add rsi, r8
    rsi = t123;

    // 0x1419855c2: mov r15, r8
    r15 = v9368;

    // 0x1419855c5: mov r9, r12
    r9 = v9328;

    // 0x1419855c8: sub r9, rsi
    r9 = t124;

    // 0x1419855d2: neg rsi
    rsi = t125;

    // 0x1419855d5: imul r9, r14
    r9 = t126;

    // 0x1419855d9: mov r8, rsi
    r8 = v9403;

    // 0x1419855dc: sub r8, r9
    r8 = t127;

    // 0x1419855df: mov r11, qword ptr [rbp - 0x70]
    r11 = v7525;

    // 0x1419855e7: mov r14, qword ptr [rbp - 0x118]
    r14 = v3091;

    // 0x141985600: add rbx, r14
    rbx = v9431;

    // 0x141985603: mov rax, qword ptr [rbp - 0x48]
    rax = v8317;

    // 0x141985607: sub rax, r14
    rax = t128;

    // 0x141985618: add rax, r14
    rax = v9453;

    // 0x14198561f: add rbx, rax
    rbx = v9443;

    // 0x141985622: sub r14, rax
    r14 = v9463;

    // 0x141985625: mov r12, qword ptr [rbp - 0x58]
    r12 = v6914;

    // 0x14198562d: add r14, rbx
    r14 = v9479;

    // 0x141985630: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2673;

    // 0x14198563e: mov r11, qword ptr [rbp - 0x170]
    r11 = v3145;

    // 0x141985645: sub r10, r11
    r10 = v9356;

    // 0x141985648: imul r10, qword ptr [rbp - 0x30]
    r10 = v9524;

    // 0x14198564d: add r10, r11
    r10 = v9532;

    // 0x141985661: imul rax, qword ptr [rbp - 0x88]
    rax = t129;

    // 0x141985673: add r10, rax
    r10 = t130;

    // 0x141985676: imul r10, qword ptr [rbp - 0x120]
    r10 = t131;

    // 0x141985685: sub rsi, qword ptr [rbp - 0xe0]
    rsi = v9403;

    // 0x14198568c: add rsi, qword ptr [rbp - 0xa8]
    rsi = v9586;

    // 0x141985693: sub rsi, r9
    rsi = t132;

    // 0x141985696: sub rsi, r8
    rsi = v9602;

    // 0x141985699: add r8, r9
    r8 = v9411;

    // 0x14198569c: add r15, r13
    r15 = t133;

    // 0x14198569f: mov rax, qword ptr [rbp - 0x100]
    rax = v9384;

    // 0x1419856a6: sub rax, r8
    rax = t134;

    // 0x1419856a9: add r15, r8
    r15 = t135;

    // 0x1419856b0: mov r14, rdi
    r14 = v9105;

    // 0x1419856b3: sub rax, rsi
    rax = v9636;

    // 0x1419856b6: add r15, rsi
    r15 = v9644;

    // 0x1419856bd: add r15, rax
    r15 = v9666;

    // 0x1419856c7: mov rax, qword ptr [rbp - 0xc8]
    rax = v5581;

    // 0x1419856ce: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6967;

    // 0x1419856d8: mov r8, qword ptr [rbp - 0x130]
    r8 = v2792;

    // 0x1419856ef: mov r9, qword ptr [rbp - 0x10]
    r9 = v6413;

    // 0x1419856f7: sub rdi, rsi
    rdi = v9701;

    // 0x1419856fa: mov r10, rdi
    r10 = v9735;

    // 0x14198570a: add rsi, rax
    rsi = v9711;

    // 0x14198571e: add rax, rdi
    rax = v9765;

    // 0x141985750: imul rax, qword ptr [rbp - 0x40]
    rax = v9827;

    // 0x141985765: imul rsi, qword ptr [rbp - 0x18]
    rsi = t136;

    // 0x14198576a: sub rdx, rsi
    rdx = t137;

    // 0x141985777: add rdi, rdx
    rdi = t138;

    // 0x14198577f: sub rdx, rdi
    rdx = v9861;

    // 0x14198578c: add r8, rdx
    r8 = t139;

    // 0x141985793: sub rdx, r8
    rdx = v9883;

    // 0x1419857a0: add r9, rdx
    r9 = t140;

    // 0x1419857a7: sub rdx, r9
    rdx = v9905;

    // 0x1419857b4: add r10, rdx
    r10 = t141;

    // 0x1419857c5: add rcx, rsi
    rcx = t142;

    // 0x1419857c8: add rcx, rdi
    rcx = v9965;

    // 0x1419857cb: add rcx, r8
    rcx = v9973;

    // 0x1419857ce: add rcx, r9
    rcx = v9981;

    // 0x1419857d1: add rcx, r10
    rcx = v9989;

    // 0x1419857de: add rax, rcx
    rax = t143;

    // 0x1419857e1: add rax, qword ptr [rbp - 0x28]
    rax = t144;

    // 0x1419857e5: mov r12, rbx
    r12 = v9509;

    // 0x1419857ef: pop rbp
    rbp = v2057;

    // 0x14038faff: mov rsp, r12
    rsp = v10023;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9183;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9196;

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
    rsi = v9209;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8777;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9131;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9309;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9501;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9536;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9571;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9678;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038fb0f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t145;
    *(uint8_t*)0x7fff001fee4e = t146;
    *(uint8_t*)0x7fff001fee4d = t147;
    *(uint8_t*)0x7fff001fee4c = t148;
    *(uint8_t*)0x7fff001fee4b = t149;
    *(uint8_t*)0x7fff001fee4a = t150;
    *(uint8_t*)0x7fff001fee49 = t151;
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
    *(uint8_t*)0x7fff001fee77 = t152;
    *(uint8_t*)0x7fff001fee76 = t153;
    *(uint8_t*)0x7fff001fee75 = t154;
    *(uint8_t*)0x7fff001fee74 = t155;
    *(uint8_t*)0x7fff001fee73 = t156;
    *(uint8_t*)0x7fff001fee72 = t157;
    *(uint8_t*)0x7fff001fee71 = t158;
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
    *(uint8_t*)0x7fff001fee97 = t159;
    *(uint8_t*)0x7fff001fee96 = t160;
    *(uint8_t*)0x7fff001fee95 = t161;
    *(uint8_t*)0x7fff001fee94 = t162;
    *(uint8_t*)0x7fff001fee93 = t163;
    *(uint8_t*)0x7fff001fee92 = t164;
    *(uint8_t*)0x7fff001fee91 = t165;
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
    *(uint8_t*)0x7fff001feecf = t166;
    *(uint8_t*)0x7fff001feece = t167;
    *(uint8_t*)0x7fff001feecd = t168;
    *(uint8_t*)0x7fff001feecc = t169;
    *(uint8_t*)0x7fff001feecb = t170;
    *(uint8_t*)0x7fff001feeca = t171;
    *(uint8_t*)0x7fff001feec9 = t172;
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
    *(uint8_t*)0x7fff001fee27 = t173;
    *(uint8_t*)0x7fff001fee26 = t174;
    *(uint8_t*)0x7fff001fee25 = t175;
    *(uint8_t*)0x7fff001fee24 = t176;
    *(uint8_t*)0x7fff001fee23 = t177;
    *(uint8_t*)0x7fff001fee22 = t178;
    *(uint8_t*)0x7fff001fee21 = t179;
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
    *(uint8_t*)0x7fff001fef2f = t180;
    *(uint8_t*)0x7fff001fef2e = t181;
    *(uint8_t*)0x7fff001fef2d = t182;
    *(uint8_t*)0x7fff001fef2c = t183;
    *(uint8_t*)0x7fff001fef2b = t184;
    *(uint8_t*)0x7fff001fef2a = t185;
    *(uint8_t*)0x7fff001fef29 = t186;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t187;
    *(uint8_t*)0x7fff001fef3e = t188;
    *(uint8_t*)0x7fff001fef3d = t189;
    *(uint8_t*)0x7fff001fef3c = t190;
    *(uint8_t*)0x7fff001fef3b = t191;
    *(uint8_t*)0x7fff001fef3a = t192;
    *(uint8_t*)0x7fff001fef39 = t193;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t194;
    *(uint8_t*)0x7fff001fef46 = t195;
    *(uint8_t*)0x7fff001fef45 = t196;
    *(uint8_t*)0x7fff001fef44 = t197;
    *(uint8_t*)0x7fff001fef43 = t198;
    *(uint8_t*)0x7fff001fef42 = t199;
    *(uint8_t*)0x7fff001fef41 = t200;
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
    *(uint8_t*)0x7fff001fef67 = t201;
    *(uint8_t*)0x7fff001fef66 = t202;
    *(uint8_t*)0x7fff001fef65 = t203;
    *(uint8_t*)0x7fff001fef64 = t204;
    *(uint8_t*)0x7fff001fef63 = t205;
    *(uint8_t*)0x7fff001fef62 = t206;
    *(uint8_t*)0x7fff001fef61 = t207;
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
    *(uint8_t*)0x7fff001fef97 = t208;
    *(uint8_t*)0x7fff001fef96 = t209;
    *(uint8_t*)0x7fff001fef95 = t210;
    *(uint8_t*)0x7fff001fef94 = t211;
    *(uint8_t*)0x7fff001fef93 = t212;
    *(uint8_t*)0x7fff001fef92 = t213;
    *(uint8_t*)0x7fff001fef91 = t214;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t215;
    *(uint8_t*)0x7fff001fef9e = t216;
    *(uint8_t*)0x7fff001fef9d = t217;
    *(uint8_t*)0x7fff001fef9c = t218;
    *(uint8_t*)0x7fff001fef9b = t219;
    *(uint8_t*)0x7fff001fef9a = t220;
    *(uint8_t*)0x7fff001fef99 = t221;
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
    *(uint8_t*)0x7fff001fefb7 = t222;
    *(uint8_t*)0x7fff001fefb6 = t223;
    *(uint8_t*)0x7fff001fefb5 = t224;
    *(uint8_t*)0x7fff001fefb4 = t225;
    *(uint8_t*)0x7fff001fefb3 = t226;
    *(uint8_t*)0x7fff001fefb2 = t227;
    *(uint8_t*)0x7fff001fefb1 = t228;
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

    // 0x1403d1336: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141957425: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141957436: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141984071: push rbp
    *(uint8_t*)0x7fff001fee37 = t201;
    *(uint8_t*)0x7fff001fee36 = t202;
    *(uint8_t*)0x7fff001fee35 = t203;
    *(uint8_t*)0x7fff001fee34 = t204;
    *(uint8_t*)0x7fff001fee33 = t205;
    *(uint8_t*)0x7fff001fee32 = t206;
    *(uint8_t*)0x7fff001fee31 = t207;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141984080: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x8e;
    *(uint8_t*)0x7fff001fed06 = 0x68;
    *(uint8_t*)0x7fff001fed05 = 0xb7;
    *(uint8_t*)0x7fff001fed04 = 0x34;
    *(uint8_t*)0x7fff001fed03 = 0xa8;
    *(uint8_t*)0x7fff001fed02 = 0xc2;
    *(uint8_t*)0x7fff001fed01 = 0x72;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x14198408c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t229;
    *(uint8_t*)0x7fff001fed66 = t230;
    *(uint8_t*)0x7fff001fed65 = t231;
    *(uint8_t*)0x7fff001fed64 = t232;
    *(uint8_t*)0x7fff001fed63 = t233;
    *(uint8_t*)0x7fff001fed62 = t234;
    *(uint8_t*)0x7fff001fed61 = t235;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x1419840b4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd86033207afcdf04;

    // 0x1419840c9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe3ab23ce19c7b692;

    // 0x1419840d2: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2867;

    // 0x1419840e8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe3ab23ce19c7b691;

    // 0x1419840ee: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1419840f7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2848;

    // 0x14198410b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2926;

    // 0x141984131: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t236;
    *(uint8_t*)0x7fff001fed5e = t237;
    *(uint8_t*)0x7fff001fed5d = t238;
    *(uint8_t*)0x7fff001fed5c = t239;
    *(uint8_t*)0x7fff001fed5b = t240;
    *(uint8_t*)0x7fff001fed5a = t241;
    *(uint8_t*)0x7fff001fed59 = t242;
    *(uint64_t*)0x7fff001fed58 = v2985;

    // 0x14198413d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2998;

    // 0x141984146: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t243;
    *(uint8_t*)0x7fff001fedae = t244;
    *(uint8_t*)0x7fff001fedad = t245;
    *(uint8_t*)0x7fff001fedac = t246;
    *(uint8_t*)0x7fff001fedab = t247;
    *(uint8_t*)0x7fff001fedaa = t248;
    *(uint8_t*)0x7fff001feda9 = t249;
    *(uint64_t*)0x7fff001feda8 = v3011;

    // 0x141984155: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t250;
    *(uint8_t*)0x7fff001fedce = t251;
    *(uint8_t*)0x7fff001fedcd = t252;
    *(uint8_t*)0x7fff001fedcc = t253;
    *(uint8_t*)0x7fff001fedcb = t254;
    *(uint8_t*)0x7fff001fedca = t255;
    *(uint8_t*)0x7fff001fedc9 = t256;
    *(uint64_t*)0x7fff001fedc8 = v3024;

    // 0x141984169: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t257;
    *(uint8_t*)0x7fff001fed3e = t258;
    *(uint8_t*)0x7fff001fed3d = t259;
    *(uint8_t*)0x7fff001fed3c = t260;
    *(uint8_t*)0x7fff001fed3b = t261;
    *(uint8_t*)0x7fff001fed3a = t262;
    *(uint8_t*)0x7fff001fed39 = t263;
    *(uint64_t*)0x7fff001fed38 = v3039;

    // 0x141984178: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3052;

    // 0x141984187: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t264;
    *(uint8_t*)0x7fff001fecd6 = t265;
    *(uint8_t*)0x7fff001fecd5 = t266;
    *(uint8_t*)0x7fff001fecd4 = t267;
    *(uint8_t*)0x7fff001fecd3 = t268;
    *(uint8_t*)0x7fff001fecd2 = t269;
    *(uint8_t*)0x7fff001fecd1 = t270;
    *(uint64_t*)0x7fff001fecd0 = v3065;

    // 0x141984196: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t271;
    *(uint8_t*)0x7fff001fed4e = t272;
    *(uint8_t*)0x7fff001fed4d = t273;
    *(uint8_t*)0x7fff001fed4c = t274;
    *(uint8_t*)0x7fff001fed4b = t275;
    *(uint8_t*)0x7fff001fed4a = t276;
    *(uint8_t*)0x7fff001fed49 = t277;
    *(uint64_t*)0x7fff001fed48 = v3078;

    // 0x1419841a5: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t278;
    *(uint8_t*)0x7fff001fed1e = t279;
    *(uint8_t*)0x7fff001fed1d = t280;
    *(uint8_t*)0x7fff001fed1c = t281;
    *(uint8_t*)0x7fff001fed1b = t282;
    *(uint8_t*)0x7fff001fed1a = t283;
    *(uint8_t*)0x7fff001fed19 = t284;
    *(uint64_t*)0x7fff001fed18 = v3091;

    // 0x1419841b4: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t285;
    *(uint8_t*)0x7fff001fecce = t286;
    *(uint8_t*)0x7fff001feccd = t287;
    *(uint8_t*)0x7fff001feccc = t288;
    *(uint8_t*)0x7fff001feccb = t289;
    *(uint8_t*)0x7fff001fecca = t290;
    *(uint8_t*)0x7fff001fecc9 = t291;
    *(uint64_t*)0x7fff001fecc8 = v3104;

    // 0x1419841c3: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t292;
    *(uint8_t*)0x7fff001fed16 = t293;
    *(uint8_t*)0x7fff001fed15 = t294;
    *(uint8_t*)0x7fff001fed14 = t295;
    *(uint8_t*)0x7fff001fed13 = t296;
    *(uint8_t*)0x7fff001fed12 = t297;
    *(uint8_t*)0x7fff001fed11 = t298;
    *(uint64_t*)0x7fff001fed10 = v3117;

    // 0x1419841d2: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t299;
    *(uint8_t*)0x7fff001fed36 = t300;
    *(uint8_t*)0x7fff001fed35 = t301;
    *(uint8_t*)0x7fff001fed34 = t302;
    *(uint8_t*)0x7fff001fed33 = t303;
    *(uint8_t*)0x7fff001fed32 = t304;
    *(uint8_t*)0x7fff001fed31 = t305;
    *(uint64_t*)0x7fff001fed30 = v3130;

    // 0x1419841e7: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3145;

    // 0x14198421e: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3037;

    // 0x141984236: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3232;

    // 0x14198424b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3247;

    // 0x141984266: cmp r9, rax
    *(bytes<0>*)<sym> = 0x20021d8ac29a0aeb;

    // 0x141984279: cmp r9, rax
    *(bytes<0>*)<sym> = 0x20021d8ac29a0aec;

    // 0x141984286: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3306;

    // 0x141984380: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3472;

    // 0x1419843b6: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3578;

    // 0x141984428: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141984435: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3806;

    // 0x141984455: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3848;

    // 0x1419844be: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3986;

    // 0x1419844f9: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4053;

    // 0x14198451d: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4091;

    // 0x14198454e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4151;

    // 0x141984593: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v2882;

    // 0x1419845a7: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v4267;

    // 0x14198468d: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x9d;
    *(uint8_t*)0x7fff001fecde = 0xa9;
    *(uint8_t*)0x7fff001fecdd = 0xee;
    *(uint8_t*)0x7fff001fecdc = 0x7b;
    *(uint8_t*)0x7fff001fecdb = 0x70;
    *(uint8_t*)0x7fff001fecda = 0x2d;
    *(uint8_t*)0x7fff001fecd9 = 0x71;
    *(uint64_t*)0x7fff001fecd8 = v4543;

    // 0x1419846d6: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4619;

    // 0x1419846e6: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x76;
    *(uint8_t*)0x7fff001feda6 = 0xf2;
    *(uint8_t*)0x7fff001feda5 = 0x70;
    *(uint8_t*)0x7fff001feda4 = 0x6e;
    *(uint8_t*)0x7fff001feda3 = 0xea;
    *(uint8_t*)0x7fff001feda2 = 0xe8;
    *(uint8_t*)0x7fff001feda1 = 0x76;
    *(uint64_t*)0x7fff001feda0 = v4457;

    // 0x1419846f5: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4665;

    // 0x1419846fc: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x14198470a: sub r12d, eax
    *(bytes<0>*)<sym> = t306;

    // 0x14198470d: add r12d, 0x145006f5
    *(bytes<0>*)<sym> = t307;

    // 0x14198472a: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4730;

    // 0x14198473c: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4755;

    // 0x141984744: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v4770;

    // 0x141984755: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4787;

    // 0x141984798: mov dword ptr [rbp - 0x98], r8d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1419847a6: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419847c5: mov qword ptr [r15 + r8], r11
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v4911;

    // 0x1419847fd: cmp qword ptr [rbp - 0xa0], r14
    *(bytes<0>*)<sym> = v4619;

    // 0x141984822: cmp rax, r14
    *(bytes<0>*)<sym> = v4814;

    // 0x14198484e: cmp ebx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0xee50bcb;

    // 0x141984888: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141984893: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419848ae: mov qword ptr [rsi + r10], r9
    *(uint8_t*)0x7fff001ff02f = t308;
    *(uint8_t*)0x7fff001ff02e = t309;
    *(uint8_t*)0x7fff001ff02d = t310;
    *(uint8_t*)0x7fff001ff02c = t311;
    *(uint8_t*)0x7fff001ff02b = t312;
    *(uint8_t*)0x7fff001ff02a = t313;
    *(uint8_t*)0x7fff001ff029 = t314;
    *(uint64_t*)0x7fff001ff028 = v5251;

    // 0x1419848b8: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x53da522;

    // 0x1419848de: mov dword ptr [rsi + rdi], ecx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x1;
    *(uint32_t*)0x7fff001ff020 = 0x1;

    // 0x1419848fd: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x19;
    *(uint8_t*)0x7fff001fed76 = 0x53;
    *(uint8_t*)0x7fff001fed75 = 0xda;
    *(uint8_t*)0x7fff001fed74 = 0x52;
    *(uint8_t*)0x7fff001fed73 = 0x2e;
    *(uint8_t*)0x7fff001fed72 = 0xe5;
    *(uint8_t*)0x7fff001fed71 = 0xb;
    *(uint64_t*)0x7fff001fed70 = v5345;

    // 0x1419849d0: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x19;
    *(uint8_t*)0x7fff001fed86 = 0x53;
    *(uint8_t*)0x7fff001fed85 = 0xda;
    *(uint8_t*)0x7fff001fed84 = 0x52;
    *(uint8_t*)0x7fff001fed83 = 0x2e;
    *(uint8_t*)0x7fff001fed82 = 0xe5;
    *(uint8_t*)0x7fff001fed81 = 0xb;
    *(uint64_t*)0x7fff001fed80 = v5551;

    // 0x1419849e5: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x3c;
    *(uint8_t*)0x7fff001fed6e = 0x44;
    *(uint8_t*)0x7fff001fed6d = 0x76;
    *(uint8_t*)0x7fff001fed6c = 0xfd;
    *(uint8_t*)0x7fff001fed6b = 0x7b;
    *(uint8_t*)0x7fff001fed6a = 0xf7;
    *(uint8_t*)0x7fff001fed69 = 0xfd;
    *(uint64_t*)0x7fff001fed68 = v5581;

    // 0x141984aeb: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5878;

    // 0x141984b15: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5928;

    // 0x141984b24: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5943;

    // 0x141984b5f: and r15d, r11d
    *(bytes<0>*)<sym> = t315;

    // 0x141984b62: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t316;
    *(uint8_t*)0x7fff001fee1e = t317;
    *(uint8_t*)0x7fff001fee1d = t318;
    *(uint8_t*)0x7fff001fee1c = t319;
    *(uint8_t*)0x7fff001fee1b = t320;
    *(uint8_t*)0x7fff001fee1a = t321;
    *(uint8_t*)0x7fff001fee19 = t322;
    *(uint64_t*)0x7fff001fee18 = v6005;

    // 0x141984c47: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6285;

    // 0x141984c52: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xef;
    *(uint8_t*)0x7fff001fed96 = 0xc0;
    *(uint8_t*)0x7fff001fed95 = 0xef;
    *(uint8_t*)0x7fff001fed94 = 0x3b;
    *(uint8_t*)0x7fff001fed93 = 0xfe;
    *(uint8_t*)0x7fff001fed92 = 0xec;
    *(uint8_t*)0x7fff001fed91 = 0xed;
    *(uint64_t*)0x7fff001fed90 = v6302;

    // 0x141984c9b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xf6;
    *(uint8_t*)0x7fff001fecee = 0x96;
    *(uint8_t*)0x7fff001feced = 0x9d;
    *(uint8_t*)0x7fff001fecec = 0x35;
    *(uint8_t*)0x7fff001feceb = 0x3c;
    *(uint8_t*)0x7fff001fecea = 0xbf;
    *(uint8_t*)0x7fff001fece9 = 0xf5;
    *(uint64_t*)0x7fff001fece8 = v6389;

    // 0x141984cb3: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6413;

    // 0x141984ce6: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x54;
    *(uint8_t*)0x7fff001fed7e = 0x50;
    *(uint8_t*)0x7fff001fed7d = 0x65;
    *(uint8_t*)0x7fff001fed7c = 0xc5;
    *(uint8_t*)0x7fff001fed7b = 0xd0;
    *(uint8_t*)0x7fff001fed7a = 0x22;
    *(uint8_t*)0x7fff001fed79 = 0x31;
    *(uint64_t*)0x7fff001fed78 = v6484;

    // 0x141984d90: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6686;

    // 0x141984da7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4ce6e2058224bcac;

    // 0x141984dee: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbc5096da54c8ab3c;

    // 0x141984e05: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6733;

    // 0x141984e38: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb2a372d7574115f0;

    // 0x141984e7a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xa0;
    *(uint8_t*)0x7fff001fed9e = 0x36;
    *(uint8_t*)0x7fff001fed9d = 0x8c;
    *(uint8_t*)0x7fff001fed9c = 0xea;
    *(uint8_t*)0x7fff001fed9b = 0x42;
    *(uint8_t*)0x7fff001fed9a = 0x32;
    *(uint8_t*)0x7fff001fed99 = 0xa6;
    *(uint64_t*)0x7fff001fed98 = v6967;

    // 0x141984ebb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t323;
    *(uint8_t*)0x7fff001fee0e = t324;
    *(uint8_t*)0x7fff001fee0d = t325;
    *(uint8_t*)0x7fff001fee0c = t326;
    *(uint8_t*)0x7fff001fee0b = t327;
    *(uint8_t*)0x7fff001fee0a = t328;
    *(uint8_t*)0x7fff001fee09 = t329;
    *(uint64_t*)0x7fff001fee08 = v7059;

    // 0x141984f84: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t330;
    *(uint8_t*)0x7fff001fed4e = t331;
    *(uint8_t*)0x7fff001fed4d = t332;
    *(uint8_t*)0x7fff001fed4c = t333;
    *(uint8_t*)0x7fff001fed4b = t334;
    *(uint8_t*)0x7fff001fed4a = t335;
    *(uint8_t*)0x7fff001fed49 = t336;
    *(uint64_t*)0x7fff001fed48 = v7366;

    // 0x141984fd9: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7425;

    // 0x141985025: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7525;

    // 0x14198504f: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6914;

    // 0x14198505a: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t337;
    *(uint8_t*)0x7fff001fed5e = t338;
    *(uint8_t*)0x7fff001fed5d = t339;
    *(uint8_t*)0x7fff001fed5c = t340;
    *(uint8_t*)0x7fff001fed5b = t341;
    *(uint8_t*)0x7fff001fed5a = t342;
    *(uint8_t*)0x7fff001fed59 = t343;
    *(uint64_t*)0x7fff001fed58 = v7640;

    // 0x1419850b9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t344;
    *(uint8_t*)0x7fff001fedae = t345;
    *(uint8_t*)0x7fff001fedad = t346;
    *(uint8_t*)0x7fff001fedac = t347;
    *(uint8_t*)0x7fff001fedab = t348;
    *(uint8_t*)0x7fff001fedaa = t349;
    *(uint8_t*)0x7fff001feda9 = t350;
    *(uint64_t*)0x7fff001feda8 = v7730;

    // 0x1419850c7: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t351;
    *(uint8_t*)0x7fff001fedce = t352;
    *(uint8_t*)0x7fff001fedcd = t353;
    *(uint8_t*)0x7fff001fedcc = t354;
    *(uint8_t*)0x7fff001fedcb = t355;
    *(uint8_t*)0x7fff001fedca = t356;
    *(uint8_t*)0x7fff001fedc9 = t357;
    *(uint64_t*)0x7fff001fedc8 = v7752;

    // 0x1419850d7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t358;
    *(uint8_t*)0x7fff001fee06 = t359;
    *(uint8_t*)0x7fff001fee05 = t360;
    *(uint8_t*)0x7fff001fee04 = t361;
    *(uint8_t*)0x7fff001fee03 = t362;
    *(uint8_t*)0x7fff001fee02 = t363;
    *(uint8_t*)0x7fff001fee01 = t364;
    *(uint64_t*)0x7fff001fee00 = v7777;

    // 0x1419850e5: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t365;
    *(uint8_t*)0x7fff001fed3e = t366;
    *(uint8_t*)0x7fff001fed3d = t367;
    *(uint8_t*)0x7fff001fed3c = t368;
    *(uint8_t*)0x7fff001fed3b = t369;
    *(uint8_t*)0x7fff001fed3a = t370;
    *(uint8_t*)0x7fff001fed39 = t371;
    *(uint64_t*)0x7fff001fed38 = v7798;

    // 0x141985110: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t372;
    *(uint8_t*)0x7fff001fedbe = t373;
    *(uint8_t*)0x7fff001fedbd = t374;
    *(uint8_t*)0x7fff001fedbc = t375;
    *(uint8_t*)0x7fff001fedbb = t376;
    *(uint8_t*)0x7fff001fedba = t377;
    *(uint8_t*)0x7fff001fedb9 = t378;
    *(uint64_t*)0x7fff001fedb8 = v7846;

    // 0x141985134: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198513d: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14198516c: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141985176: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141985187: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1419851e9: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8141;

    // 0x141985202: cmp r9w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198523c: cmp eax, edx
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x1419852b6: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8317;

    // 0x14198534d: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001ff00f = 0x19;
    *(uint8_t*)0x7fff001ff00e = 0x53;
    *(uint8_t*)0x7fff001ff00d = 0xda;
    *(uint8_t*)0x7fff001ff00c = 0x52;
    *(uint8_t*)0x7fff001ff00b = 0x2e;
    *(uint8_t*)0x7fff001ff00a = 0xe5;
    *(uint8_t*)0x7fff001ff009 = 0xb;
    *(uint64_t*)0x7fff001ff008 = v8612;

    // 0x141985367: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419854fc: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t379;
    *(uint8_t*)0x7fff001fee46 = t380;
    *(uint8_t*)0x7fff001fee45 = t381;
    *(uint8_t*)0x7fff001fee44 = t382;
    *(uint8_t*)0x7fff001fee43 = t383;
    *(uint8_t*)0x7fff001fee42 = t384;
    *(uint8_t*)0x7fff001fee41 = t385;
    *(uint64_t*)0x7fff001fee40 = v9170;

    // 0x141985507: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t386;
    *(uint8_t*)0x7fff001fee4e = t387;
    *(uint8_t*)0x7fff001fee4d = t388;
    *(uint8_t*)0x7fff001fee4c = t389;
    *(uint8_t*)0x7fff001fee4b = t390;
    *(uint8_t*)0x7fff001fee4a = t391;
    *(uint8_t*)0x7fff001fee49 = t392;
    *(uint64_t*)0x7fff001fee48 = v9183;

    // 0x141985512: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t393;
    *(uint8_t*)0x7fff001fee76 = t394;
    *(uint8_t*)0x7fff001fee75 = t395;
    *(uint8_t*)0x7fff001fee74 = t396;
    *(uint8_t*)0x7fff001fee73 = t397;
    *(uint8_t*)0x7fff001fee72 = t398;
    *(uint8_t*)0x7fff001fee71 = t399;
    *(uint64_t*)0x7fff001fee70 = v9196;

    // 0x14198551a: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t400;
    *(uint8_t*)0x7fff001feece = t401;
    *(uint8_t*)0x7fff001feecd = t402;
    *(uint8_t*)0x7fff001feecc = t403;
    *(uint8_t*)0x7fff001feecb = t404;
    *(uint8_t*)0x7fff001feeca = t405;
    *(uint8_t*)0x7fff001feec9 = t406;
    *(uint64_t*)0x7fff001feec8 = v9209;

    // 0x141985525: mov qword ptr [r13 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t407;
    *(uint8_t*)0x7fff001feeee = t408;
    *(uint8_t*)0x7fff001feeed = t409;
    *(uint8_t*)0x7fff001feeec = t410;
    *(uint8_t*)0x7fff001feeeb = t411;
    *(uint8_t*)0x7fff001feeea = t412;
    *(uint8_t*)0x7fff001feee9 = t413;
    *(uint64_t*)0x7fff001feee8 = v9222;

    // 0x14198552c: mov qword ptr [r13 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t414;
    *(uint8_t*)0x7fff001fef2e = t415;
    *(uint8_t*)0x7fff001fef2d = t416;
    *(uint8_t*)0x7fff001fef2c = t417;
    *(uint8_t*)0x7fff001fef2b = t418;
    *(uint8_t*)0x7fff001fef2a = t419;
    *(uint8_t*)0x7fff001fef29 = t420;
    *(uint64_t*)0x7fff001fef28 = v8777;

    // 0x141985533: mov qword ptr [r13 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t421;
    *(uint8_t*)0x7fff001fef36 = t422;
    *(uint8_t*)0x7fff001fef35 = t423;
    *(uint8_t*)0x7fff001fef34 = t424;
    *(uint8_t*)0x7fff001fef33 = t425;
    *(uint8_t*)0x7fff001fef32 = t426;
    *(uint8_t*)0x7fff001fef31 = t427;
    *(uint64_t*)0x7fff001fef30 = v9131;

    // 0x141985547: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9275;

    // 0x14198556e: mov qword ptr [r13 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t428;
    *(uint8_t*)0x7fff001fef3e = t429;
    *(uint8_t*)0x7fff001fef3d = t430;
    *(uint8_t*)0x7fff001fef3c = t431;
    *(uint8_t*)0x7fff001fef3b = t432;
    *(uint8_t*)0x7fff001fef3a = t433;
    *(uint8_t*)0x7fff001fef39 = t434;
    *(uint64_t*)0x7fff001fef38 = v9309;

    // 0x1419855cb: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t435;
    *(uint8_t*)0x7fff001fed36 = t436;
    *(uint8_t*)0x7fff001fed35 = t437;
    *(uint8_t*)0x7fff001fed34 = t438;
    *(uint8_t*)0x7fff001fed33 = t439;
    *(uint8_t*)0x7fff001fed32 = t440;
    *(uint8_t*)0x7fff001fed31 = t441;
    *(uint64_t*)0x7fff001fed30 = v9384;

    // 0x141985637: mov qword ptr [rbx + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t442;
    *(uint8_t*)0x7fff001fef66 = t443;
    *(uint8_t*)0x7fff001fef65 = t444;
    *(uint8_t*)0x7fff001fef64 = t445;
    *(uint8_t*)0x7fff001fef63 = t446;
    *(uint8_t*)0x7fff001fef62 = t447;
    *(uint8_t*)0x7fff001fef61 = t448;
    *(uint64_t*)0x7fff001fef60 = v9501;

    // 0x141985650: mov qword ptr [rbx + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t449;
    *(uint8_t*)0x7fff001fef96 = t450;
    *(uint8_t*)0x7fff001fef95 = t451;
    *(uint8_t*)0x7fff001fef94 = t452;
    *(uint8_t*)0x7fff001fef93 = t453;
    *(uint8_t*)0x7fff001fef92 = t454;
    *(uint8_t*)0x7fff001fef91 = t455;
    *(uint64_t*)0x7fff001fef90 = v9536;

    // 0x14198567e: mov qword ptr [rbx + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t456;
    *(uint8_t*)0x7fff001fef9e = t457;
    *(uint8_t*)0x7fff001fef9d = t458;
    *(uint8_t*)0x7fff001fef9c = t459;
    *(uint8_t*)0x7fff001fef9b = t460;
    *(uint8_t*)0x7fff001fef9a = t461;
    *(uint8_t*)0x7fff001fef99 = t462;
    *(uint64_t*)0x7fff001fef98 = v9571;

    // 0x1419856c0: mov qword ptr [rbx + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t463;
    *(uint8_t*)0x7fff001fefb6 = t464;
    *(uint8_t*)0x7fff001fefb5 = t465;
    *(uint8_t*)0x7fff001fefb4 = t466;
    *(uint8_t*)0x7fff001fefb3 = t467;
    *(uint8_t*)0x7fff001fefb2 = t468;
    *(uint8_t*)0x7fff001fefb1 = t469;
    *(uint64_t*)0x7fff001fefb0 = v9678;

    // 0x141985721: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x6d;
    *(uint8_t*)0x7fff001fefde = 0x33;
    *(uint8_t*)0x7fff001fefdd = 0xfb;
    *(uint8_t*)0x7fff001fefdc = 0x2d;
    *(uint8_t*)0x7fff001fefdb = 0x2c;
    *(uint8_t*)0x7fff001fefda = 0x22;
    *(uint8_t*)0x7fff001fefd9 = 0xdd;
    *(uint64_t*)0x7fff001fefd8 = v9777;

    // 0x14198573c: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x4c;
    *(uint8_t*)0x7fff001fefe6 = 0xd0;
    *(uint8_t*)0x7fff001fefe5 = 0x5;
    *(uint8_t*)0x7fff001fefe4 = 0x55;
    *(uint8_t*)0x7fff001fefe3 = 0xe4;
    *(uint8_t*)0x7fff001fefe2 = 0x32;
    *(uint8_t*)0x7fff001fefe1 = 0xa6;
    *(uint64_t*)0x7fff001fefe0 = v9806;

    // 0x14038fb02: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x14038fb07;

    // 0x14038fb0f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x14038fb13;

    // 0x1953da522ee50bcb: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t470;
    *(uint8_t*)0x1953da522ee50bcb = t470;

    // 0x1953da522ee50bcd: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t471;
    *(uint8_t*)0x1953da522ee50bcb = t471;

    // 0x1953da522ee50bcf: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t472;
    *(uint8_t*)0x1953da522ee50bcb = t472;

    // 0x1953da522ee50bd1: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t473;
    *(uint8_t*)0x1953da522ee50bcb = t473;

    // 0x1953da522ee50bd3: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t474;
    *(uint8_t*)0x1953da522ee50bcb = t474;

    // 0x1953da522ee50bd5: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t475;
    *(uint8_t*)0x1953da522ee50bcb = t475;

    // 0x1953da522ee50bd7: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t476;
    *(uint8_t*)0x1953da522ee50bcb = t476;

    // 0x1953da522ee50bd9: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t477;
    *(uint8_t*)0x1953da522ee50bcb = t477;

    // 0x1953da522ee50bdb: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t478;
    *(uint8_t*)0x1953da522ee50bcb = t478;

    // 0x1953da522ee50bdd: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t479;
    *(uint8_t*)0x1953da522ee50bcb = t479;

    // 0x1953da522ee50bdf: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t480;
    *(uint8_t*)0x1953da522ee50bcb = t480;

    // 0x1953da522ee50be1: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t481;
    *(uint8_t*)0x1953da522ee50bcb = t481;

    // 0x1953da522ee50be3: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t482;
    *(uint8_t*)0x1953da522ee50bcb = t482;

    // 0x1953da522ee50be5: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t483;
    *(uint8_t*)0x1953da522ee50bcb = t483;

    // 0x1953da522ee50be7: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t484;
    *(uint8_t*)0x1953da522ee50bcb = t484;

    // 0x1953da522ee50be9: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t485;
    *(uint8_t*)0x1953da522ee50bcb = t485;

    // 0x1953da522ee50beb: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t486;
    *(uint8_t*)0x1953da522ee50bcb = t486;

    // 0x1953da522ee50bed: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t487;
    *(uint8_t*)0x1953da522ee50bcb = t487;

    // 0x1953da522ee50bef: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t488;
    *(uint8_t*)0x1953da522ee50bcb = t488;

    // 0x1953da522ee50bf1: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t489;
    *(uint8_t*)0x1953da522ee50bcb = t489;

    // 0x1953da522ee50bf3: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t490;
    *(uint8_t*)0x1953da522ee50bcb = t490;

    // 0x1953da522ee50bf5: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t491;
    *(uint8_t*)0x1953da522ee50bcb = t491;

    // 0x1953da522ee50bf7: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t492;
    *(uint8_t*)0x1953da522ee50bcb = t492;

    // 0x1953da522ee50bf9: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t493;
    *(uint8_t*)0x1953da522ee50bcb = t493;

    // 0x1953da522ee50bfb: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t494;
    *(uint8_t*)0x1953da522ee50bcb = t494;

    // 0x1953da522ee50bfd: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t495;
    *(uint8_t*)0x1953da522ee50bcb = t495;

    // 0x1953da522ee50bff: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t496;
    *(uint8_t*)0x1953da522ee50bcb = t496;

    // 0x1953da522ee50c01: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t497;
    *(uint8_t*)0x1953da522ee50bcb = t497;

    // 0x1953da522ee50c03: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t498;
    *(uint8_t*)0x1953da522ee50bcb = t498;

    // 0x1953da522ee50c05: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t499;
    *(uint8_t*)0x1953da522ee50bcb = t499;

    // 0x1953da522ee50c07: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t500;
    *(uint8_t*)0x1953da522ee50bcb = t500;

    // 0x1953da522ee50c09: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t501;
    *(uint8_t*)0x1953da522ee50bcb = t501;

    // 0x1953da522ee50c0b: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t502;
    *(uint8_t*)0x1953da522ee50bcb = t502;

    // 0x1953da522ee50c0d: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t503;
    *(uint8_t*)0x1953da522ee50bcb = t503;

    // 0x1953da522ee50c0f: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t504;
    *(uint8_t*)0x1953da522ee50bcb = t504;

    // 0x1953da522ee50c11: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t505;
    *(uint8_t*)0x1953da522ee50bcb = t505;

    // 0x1953da522ee50c13: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t506;
    *(uint8_t*)0x1953da522ee50bcb = t506;

    // 0x1953da522ee50c15: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t507;
    *(uint8_t*)0x1953da522ee50bcb = t507;

    // 0x1953da522ee50c17: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t508;
    *(uint8_t*)0x1953da522ee50bcb = t508;

    // 0x1953da522ee50c19: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t509;
    *(uint8_t*)0x1953da522ee50bcb = t509;

    // 0x1953da522ee50c1b: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t510;
    *(uint8_t*)0x1953da522ee50bcb = t510;
```
