# Devirtualized pseudocode — chain driver_1403c0655

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c0655` |
| seed | `0xbcaf54f936f3e746` |
| insns_emulated | `1149` |
| expected_insns | `962` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1036 |
| raw mem_writes | 1317 |
| stmts after lifting | 2353 |
| constant-only writes before fold | 1363 |
| constant-only writes after fold  | 1363 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 787 |
| CSE duplicate RHS avoided | 30 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3968 >> 0xb)
    t2 = zext<?>(v4043)
    t3 = zext<?>(v4046)
    t4 = (v5525 ^ v5521)
    t5 = (v5527 * v5521)
    t6 = (v5538 >> 0x3c)
    t7 = (v5547 >> 0x20)
    t8 = (v5549 >> (zext<64>(extract<7:0>(v5540)) & 0x3f))
    t9 = (v5565 ^ v5563)
   t10 = (v5567 * v5563)
   t11 = (v5578 >> 0x3c)
   t12 = (v5587 >> 0x20)
   t13 = (v5589 >> (zext<64>(extract<7:0>(v5580)) & 0x3f))
   t14 = (v5556 ^ v5534)
   t15 = (v5603 * v5521)
   t16 = (v5596 ^ v5574)
   t17 = (v5614 * v5563)
   t18 = (v5610 ^ v5621)
   t19 = (v5632 ^ v5625)
   t20 = (v5643 ^ v5641)
   t21 = (v5645 * v5641)
   t22 = (v5656 >> 0x3c)
   t23 = (v5665 >> 0x20)
   t24 = (v5667 >> (zext<64>(extract<7:0>(v5658)) & 0x3f))
   t25 = (v5674 ^ v5652)
   t26 = (v5681 * v5641)
   t27 = (v5688 ^ v5621)
   t28 = (v5699 ^ v5692)
   t29 = (v5710 ^ v5708)
   t30 = (v5712 * v5708)
   t31 = (v5723 >> 0x3c)
   t32 = (v5732 >> 0x20)
   t33 = (v5734 >> (zext<64>(extract<7:0>(v5725)) & 0x3f))
   t34 = (v5701 | v5634)
   t35 = (v5741 ^ v5719)
   t36 = (v5755 * v5708)
   t37 = (v5762 ^ v5621)
   t38 = (v5773 ^ v5766)
   t39 = (v5775 | v5748)
   t40 = concat(0x0, ((v5848 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v5854)
   t42 = (v5864 ^ v5862)
   t43 = (v5866 * v5862)
   t44 = (v5877 >> 0x3c)
   t45 = (v5886 >> 0x20)
   t46 = (v5888 >> (zext<64>(extract<7:0>(v5879)) & 0x3f))
   t47 = (v5895 ^ v5873)
   t48 = (v5902 * v5862)
   t49 = (v5909 ^ v5621)
   t50 = (v5920 - v5066)
   t51 = (v5922 - v5321)
   t52 = (v5938 - v5839)
   t53 = (v5954 + v5946)
   t54 = (v5956 * v5855)
   t55 = (v5972 + v5980)
   t56 = (v5994 - v5992)
   t57 = (v6044 - v5992)
   t58 = (v6046 - v6038)
   t59 = (v5996 - v6038)
   t60 = (v6038 + v5992)
   t61 = (v6070 + v6080)
   t62 = (v6062 - v6080)
   t63 = (v6092 * v5855)
   t64 = (v6100 + v6084)
   t65 = (v6132 - v6042)
   t66 = (v6134 + v6125)
   t67 = (v6150 - v6042)
   t68 = (v6142 - v6162)
   t69 = (v6174 + v6166)
   t70 = (v6162 + v6042)
   t71 = (v6194 + v6202)
   t72 = -(v6202)
   t73 = (v6214 * v5855)
   t74 = (v6222 + v6206)
   t75 = concat(extract<63:8>(v6206), 0x6)
   t76 = concat(extract<63:8>(v6152), 0x0)
   t77 = (0x7bc32 + (v6275 + v5984))
   t78 = concat(extract<63:8>(v6228), 0x1)
   t79 = concat(extract<63:8>(v6228), 0x0)
   t80 = (v6345 | v6226)
   t81 = (v6347 | v6006)
   t82 = (v6370 * v6363)
   t83 = (v6372 + v6245)
   t84 = (v6395 - v6397)
   t85 = (v6399 * v6363)
   t86 = (v6407 + v6397)
   t87 = (v6432 - v6434)
   t88 = (v6436 * v6363)
   t89 = (v6444 + v6434)
   t90 = (v6478 - v6471)
   t91 = (v6488 + v6480)
   t92 = (v6490 * v6537)
   t93 = (v6500 + v6544)
   t94 = -(v6569)
   t95 = (v6571 * v6537)
   t96 = (v6579 + v6569)
   t97 = (v6602 - v6604)
   t98 = (v6606 * v6363)
   t99 = (v6614 + v6604)
  t100 = (v6637 - v6639)
  t101 = (v6641 * v6363)
  t102 = (v6649 + v6639)
  t103 = (v6672 - v6674)
  t104 = (v6676 * v6363)
  t105 = (v6684 + v6674)
  t106 = (v6714 - v6716)
  t107 = (v6730 - v6716)
  t108 = (v6716 + v6726)
  t109 = (v6732 - v6726)
  t110 = (v6718 - v6726)
  t111 = (v6740 + v6764)
  t112 = (v6756 - v6764)
  t113 = (v6776 * v6226)
  t114 = (v6784 + v6768)
  t115 = (v6819 & v6430)
  t116 = (v6823 + v6823)
  t117 = (v6811 + v6430)
  t118 = (v6840 - v6830)
  t119 = (v6867 - v6860)
  t120 = (v6869 + v6877)
  t121 = (v6848 & v6891)
  t122 = (v6916 >> 0x27)
  t123 = (v6821 >> 0x26)
  t124 = zext<?>(v6981)
  t125 = zext<?>(v6997)
  t126 = (v6850 & v6891)
  t127 = zext<?>(v7021)
  t128 = (v7022 << 0x27)
  t129 = (v7030 | v7006)
  t130 = (v7044 & v7037)
  t131 = (v7037 >> 0x23)
  t132 = (v7060 * v7053)
  t133 = (v7066 * v7046)
  t134 = (v7068 + v7062)
  t135 = (v6860 + v6887)
  t136 = (v7072 - v7080)
  t137 = (v7088 + v7096)
  t138 = (v6879 - v6887)
  t139 = (v7106 - v7116)
  t140 = (v7116 + v7080)
  t141 = (v7136 + v7128)
  t142 = (v7120 * v7146)
  t143 = (v7138 + v7148)
  t144 = (v5913 - v7246)
  t145 = (v7266 - v7232)
  t146 = (v7296 + v7288)
  t147 = (v7298 * v7146)
  t148 = (v7332 + v7340)
  t149 = (v7546 * v7146)
  t150 = (v7590 + v7554)
  t151 = (v7606 + v7598)
  t152 = (v7608 + v6277)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2056)
  t182 = extract<55:48>(v2056)
  t183 = extract<47:40>(v2056)
  t184 = extract<39:32>(v2056)
  t185 = extract<31:24>(v2056)
  t186 = extract<23:16>(v2056)
  t187 = extract<15:8>(v2056)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2055)
  t203 = extract<55:48>(v2055)
  t204 = extract<47:40>(v2055)
  t205 = extract<39:32>(v2055)
  t206 = extract<31:24>(v2055)
  t207 = extract<23:16>(v2055)
  t208 = extract<15:8>(v2055)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2403)
  t217 = extract<55:48>(v2403)
  t218 = extract<47:40>(v2403)
  t219 = extract<39:32>(v2403)
  t220 = extract<31:24>(v2403)
  t221 = extract<23:16>(v2403)
  t222 = extract<15:8>(v2403)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v3063)
  t238 = extract<55:48>(v3063)
  t239 = extract<47:40>(v3063)
  t240 = extract<39:32>(v3063)
  t241 = extract<31:24>(v3063)
  t242 = extract<23:16>(v3063)
  t243 = extract<15:8>(v3063)
  t244 = extract<63:56>(v3076)
  t245 = extract<55:48>(v3076)
  t246 = extract<47:40>(v3076)
  t247 = extract<39:32>(v3076)
  t248 = extract<31:24>(v3076)
  t249 = extract<23:16>(v3076)
  t250 = extract<15:8>(v3076)
  t251 = extract<63:56>(v3102)
  t252 = extract<55:48>(v3102)
  t253 = extract<47:40>(v3102)
  t254 = extract<39:32>(v3102)
  t255 = extract<31:24>(v3102)
  t256 = extract<23:16>(v3102)
  t257 = extract<15:8>(v3102)
  t258 = extract<63:56>(v3115)
  t259 = extract<55:48>(v3115)
  t260 = extract<47:40>(v3115)
  t261 = extract<39:32>(v3115)
  t262 = extract<31:24>(v3115)
  t263 = extract<23:16>(v3115)
  t264 = extract<15:8>(v3115)
  t265 = extract<63:56>(v3128)
  t266 = extract<55:48>(v3128)
  t267 = extract<47:40>(v3128)
  t268 = extract<39:32>(v3128)
  t269 = extract<31:24>(v3128)
  t270 = extract<23:16>(v3128)
  t271 = extract<15:8>(v3128)
  t272 = extract<63:56>(v3154)
  t273 = extract<55:48>(v3154)
  t274 = extract<47:40>(v3154)
  t275 = extract<39:32>(v3154)
  t276 = extract<31:24>(v3154)
  t277 = extract<23:16>(v3154)
  t278 = extract<15:8>(v3154)
  t279 = extract<63:56>(v3167)
  t280 = extract<55:48>(v3167)
  t281 = extract<47:40>(v3167)
  t282 = extract<39:32>(v3167)
  t283 = extract<31:24>(v3167)
  t284 = extract<23:16>(v3167)
  t285 = extract<15:8>(v3167)
  t286 = extract<63:56>(v3180)
  t287 = extract<55:48>(v3180)
  t288 = extract<47:40>(v3180)
  t289 = extract<39:32>(v3180)
  t290 = extract<31:24>(v3180)
  t291 = extract<23:16>(v3180)
  t292 = extract<15:8>(v3180)
  t293 = extract<63:56>(v3193)
  t294 = extract<55:48>(v3193)
  t295 = extract<47:40>(v3193)
  t296 = extract<39:32>(v3193)
  t297 = extract<31:24>(v3193)
  t298 = extract<23:16>(v3193)
  t299 = extract<15:8>(v3193)
  t300 = extract<63:56>(v3206)
  t301 = extract<55:48>(v3206)
  t302 = extract<47:40>(v3206)
  t303 = extract<39:32>(v3206)
  t304 = extract<31:24>(v3206)
  t305 = extract<23:16>(v3206)
  t306 = extract<15:8>(v3206)
  t307 = extract<63:56>(v3970)
  t308 = extract<55:48>(v3970)
  t309 = extract<47:40>(v3970)
  t310 = extract<39:32>(v3970)
  t311 = extract<31:24>(v3970)
  t312 = extract<23:16>(v3970)
  t313 = extract<15:8>(v3970)
  t314 = extract<31:0>(v3966)
  t315 = (v4043 & 0x7ff)
  t316 = extract<63:56>(v4047)
  t317 = extract<55:48>(v4047)
  t318 = extract<47:40>(v4047)
  t319 = extract<39:32>(v4047)
  t320 = extract<31:24>(v4046)
  t321 = extract<23:16>(v4046)
  t322 = extract<15:8>(v4046)
  t323 = (extract<31:0>(v5852) & 0x1)
  t324 = extract<63:56>(v6104)
  t325 = extract<55:48>(v6104)
  t326 = extract<47:40>(v6104)
  t327 = extract<39:32>(v6104)
  t328 = extract<31:24>(v6104)
  t329 = extract<23:16>(v6104)
  t330 = extract<15:8>(v6104)
  t331 = extract<63:56>(v6277)
  t332 = extract<55:48>(v6277)
  t333 = extract<47:40>(v6277)
  t334 = extract<39:32>(v6277)
  t335 = extract<31:24>(v6277)
  t336 = extract<23:16>(v6277)
  t337 = extract<15:8>(v6277)
  t338 = extract<63:56>(v6303)
  t339 = extract<55:48>(v6303)
  t340 = extract<47:40>(v6303)
  t341 = extract<39:32>(v6303)
  t342 = extract<31:24>(v6303)
  t343 = extract<23:16>(v6303)
  t344 = extract<15:8>(v6303)
  t345 = extract<63:56>(v6228)
  t346 = extract<55:48>(v6228)
  t347 = extract<47:40>(v6228)
  t348 = extract<39:32>(v6228)
  t349 = extract<31:24>(v6228)
  t350 = extract<23:16>(v6228)
  t351 = extract<15:8>(v6228)
  t352 = extract<63:56>(v6376)
  t353 = extract<55:48>(v6376)
  t354 = extract<47:40>(v6376)
  t355 = extract<39:32>(v6376)
  t356 = extract<31:24>(v6376)
  t357 = extract<23:16>(v6376)
  t358 = extract<15:8>(v6376)
  t359 = extract<63:56>(v6411)
  t360 = extract<55:48>(v6411)
  t361 = extract<47:40>(v6411)
  t362 = extract<39:32>(v6411)
  t363 = extract<31:24>(v6411)
  t364 = extract<23:16>(v6411)
  t365 = extract<15:8>(v6411)
  t366 = extract<63:56>(v6448)
  t367 = extract<55:48>(v6448)
  t368 = extract<47:40>(v6448)
  t369 = extract<39:32>(v6448)
  t370 = extract<31:24>(v6448)
  t371 = extract<23:16>(v6448)
  t372 = extract<15:8>(v6448)
  t373 = extract<63:56>(v6226)
  t374 = extract<55:48>(v6226)
  t375 = extract<47:40>(v6226)
  t376 = extract<39:32>(v6226)
  t377 = extract<31:24>(v5854)
  t378 = extract<23:16>(v5854)
  t379 = extract<15:8>(v5854)
  t380 = extract<63:56>(v6548)
  t381 = extract<55:48>(v6548)
  t382 = extract<47:40>(v6548)
  t383 = extract<39:32>(v6548)
  t384 = extract<31:24>(v6548)
  t385 = extract<23:16>(v6548)
  t386 = extract<15:8>(v6548)
  t387 = extract<63:56>(v6583)
  t388 = extract<55:48>(v6583)
  t389 = extract<47:40>(v6583)
  t390 = extract<39:32>(v6583)
  t391 = extract<31:24>(v6583)
  t392 = extract<23:16>(v6583)
  t393 = extract<15:8>(v6583)
  t394 = extract<63:56>(v6618)
  t395 = extract<55:48>(v6618)
  t396 = extract<47:40>(v6618)
  t397 = extract<39:32>(v6618)
  t398 = extract<31:24>(v6618)
  t399 = extract<23:16>(v6618)
  t400 = extract<15:8>(v6618)
  t401 = extract<63:56>(v6653)
  t402 = extract<55:48>(v6653)
  t403 = extract<47:40>(v6653)
  t404 = extract<39:32>(v6653)
  t405 = extract<31:24>(v6653)
  t406 = extract<23:16>(v6653)
  t407 = extract<15:8>(v6653)
  t408 = extract<63:56>(v6688)
  t409 = extract<55:48>(v6688)
  t410 = extract<47:40>(v6688)
  t411 = extract<39:32>(v6688)
  t412 = extract<31:24>(v6688)
  t413 = extract<23:16>(v6688)
  t414 = extract<15:8>(v6688)
  t415 = extract<63:56>(v6788)
  t416 = extract<55:48>(v6788)
  t417 = extract<47:40>(v6788)
  t418 = extract<39:32>(v6788)
  t419 = extract<31:24>(v6788)
  t420 = extract<23:16>(v6788)
  t421 = extract<15:8>(v6788)
  t422 = extract<63:56>(v6966)
  t423 = extract<55:48>(v6966)
  t424 = extract<47:40>(v6966)
  t425 = extract<39:32>(v6966)
  t426 = extract<31:24>(v6966)
  t427 = extract<23:16>(v6966)
  t428 = extract<15:8>(v6966)
  t429 = (0x40c81af & extract<31:0>(v6934))
  t430 = (v6909 - v6902)
  t431 = ((0x20640d7 + extract<31:0>(v6918)) + zext<?>(v6991))
  t432 = (v6909 - v7006)
  t433 = (v6997 - (v6981 + zext<?>(v7015)))
  t434 = extract<63:56>(v7152)
  t435 = extract<55:48>(v7152)
  t436 = extract<47:40>(v7152)
  t437 = extract<39:32>(v7152)
  t438 = extract<31:24>(v7152)
  t439 = extract<23:16>(v7152)
  t440 = extract<15:8>(v7152)
  t441 = extract<63:56>(v7344)
  t442 = extract<55:48>(v7344)
  t443 = extract<47:40>(v7344)
  t444 = extract<39:32>(v7344)
  t445 = extract<31:24>(v7344)
  t446 = extract<23:16>(v7344)
  t447 = extract<15:8>(v7344)
  t448 = extract<63:56>(v7686)
  t449 = extract<55:48>(v7686)
  t450 = extract<47:40>(v7686)
  t451 = extract<39:32>(v7686)
  t452 = extract<31:24>(v7686)
  t453 = extract<23:16>(v7686)
  t454 = extract<15:8>(v7686)
  t455 = extract<63:56>(v7662)
  t456 = extract<55:48>(v7662)
  t457 = extract<47:40>(v7662)
  t458 = extract<39:32>(v7662)
  t459 = extract<31:24>(v7662)
  t460 = extract<23:16>(v7662)
  t461 = extract<15:8>(v7662)
  t462 = extract<63:56>(v7684)
  t463 = extract<55:48>(v7684)
  t464 = extract<47:40>(v7684)
  t465 = extract<39:32>(v7684)
  t466 = extract<31:24>(v7684)
  t467 = extract<23:16>(v7684)
  t468 = extract<15:8>(v7684)
  t469 = extract<63:56>(v7660)
  t470 = extract<55:48>(v7660)
  t471 = extract<47:40>(v7660)
  t472 = extract<39:32>(v7660)
  t473 = extract<31:24>(v7660)
  t474 = extract<23:16>(v7660)
  t475 = extract<15:8>(v7660)
  t476 = extract<63:56>(v7670)
  t477 = extract<55:48>(v7670)
  t478 = extract<47:40>(v7670)
  t479 = extract<39:32>(v7670)
  t480 = extract<31:24>(v7670)
  t481 = extract<23:16>(v7670)
  t482 = extract<15:8>(v7670)
  t483 = extract<63:56>(v7702)
  t484 = extract<55:48>(v7702)
  t485 = extract<47:40>(v7702)
  t486 = extract<39:32>(v7702)
  t487 = extract<31:24>(v7702)
  t488 = extract<23:16>(v7702)
  t489 = extract<15:8>(v7702)
  t490 = extract<63:56>(v7692)
  t491 = extract<55:48>(v7692)
  t492 = extract<47:40>(v7692)
  t493 = extract<39:32>(v7692)
  t494 = extract<31:24>(v7692)
  t495 = extract<23:16>(v7692)
  t496 = extract<15:8>(v7692)
  t497 = extract<63:56>(v7700)
  t498 = extract<55:48>(v7700)
  t499 = extract<47:40>(v7700)
  t500 = extract<39:32>(v7700)
  t501 = extract<31:24>(v7700)
  t502 = extract<23:16>(v7700)
  t503 = extract<15:8>(v7700)
  t504 = extract<63:56>(v7706)
  t505 = extract<55:48>(v7706)
  t506 = extract<47:40>(v7706)
  t507 = extract<39:32>(v7706)
  t508 = extract<31:24>(v7706)
  t509 = extract<23:16>(v7706)
  t510 = extract<15:8>(v7706)
  t511 = extract<63:56>(v7834)
  t512 = extract<55:48>(v7834)
  t513 = extract<47:40>(v7834)
  t514 = extract<39:32>(v7834)
  t515 = extract<31:24>(v7834)
  t516 = extract<23:16>(v7834)
  t517 = extract<15:8>(v7834)
  t518 = extract<63:56>(v7832)
  t519 = extract<55:48>(v7832)
  t520 = extract<47:40>(v7832)
  t521 = extract<39:32>(v7832)
  t522 = extract<31:24>(v7832)
  t523 = extract<23:16>(v7832)
  t524 = extract<15:8>(v7832)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142275006: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408b4566: mov rbp, rsp
    rbp = v2770;

    // 0x1408b4570: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1408b4578: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x1408b4580: mov r11, r12
    r11 = v2673;

    // 0x1408b4583: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1408b45dc: imul r8, r12
    r8 = v2863;

    // 0x1408b45fb: mov rcx, rdx
    rcx = v2894;

    // 0x1408b4601: mov r9, rcx
    r9 = v2898;

    // 0x1408b4617: imul r10, r14
    r10 = v2926;

    // 0x1408b4662: mov r8, qword ptr [r11]
    r8 = v2710;

    // 0x1408b4669: imul r10, r12
    r10 = v3009;

    // 0x1408b4677: mov r8, qword ptr [r11 + 8]
    r8 = v2048;

    // 0x1408b467f: mov r8, qword ptr [r11 + 0x30]
    r8 = v2050;

    // 0x1408b4692: mov r8, qword ptr [r11 + 0x50]
    r8 = v2054;

    // 0x1408b469d: mov r8, qword ptr [r11 + 0x88]
    r8 = v2058;

    // 0x1408b46ab: mov r8, qword ptr [r11 + 0xe8]
    r8 = v2051;

    // 0x1408b46b9: mov r8, qword ptr [r11 + 0xf0]
    r8 = v2406;

    // 0x1408b46c4: mov r8, qword ptr [r11 + 0xf8]
    r8 = v2053;

    // 0x1408b46d2: mov r8, qword ptr [r11 + 0x120]
    r8 = v2057;

    // 0x1408b46e0: mov r8, qword ptr [r11 + 0x150]
    r8 = v2403;

    // 0x1408b46ee: mov r8, qword ptr [r11 + 0x158]
    r8 = v2059;

    // 0x1408b46f9: mov r8, qword ptr [r11 + 0x170]
    r8 = v2049;

    // 0x1408b4722: mov rdi, rcx
    rdi = v2898;

    // 0x1408b473b: imul r9, rdi
    r9 = v3253;

    // 0x1408b474f: mov rax, qword ptr [r9 + r8]
    rax = v3044;

    // 0x1408b4767: mov r9, rcx
    r9 = v2898;

    // 0x1408b477a: imul r10, rdi
    r10 = v3326;

    // 0x1408b478e: mov rax, qword ptr [r9 + r8]
    rax = v3044;

    // 0x1408b47a6: mov r9, rcx
    r9 = v2898;

    // 0x1408b47b9: imul r10, rdi
    r10 = v3390;

    // 0x1408b47cd: mov rax, qword ptr [r9 + r8]
    rax = v3044;

    // 0x1408b47e5: mov r9, rcx
    r9 = v2898;

    // 0x1408b47f8: imul r10, rdi
    r10 = v3454;

    // 0x1408b480c: mov rbx, qword ptr [r9 + r8]
    rbx = v3044;

    // 0x1408b481d: mov r9, rcx
    r9 = v2898;

    // 0x1408b4830: imul r10, rdi
    r10 = v3507;

    // 0x1408b4844: mov rax, qword ptr [r9 + r8]
    rax = v3044;

    // 0x1408b485c: mov r9, rcx
    r9 = v2898;

    // 0x1408b486f: imul r10, rdi
    r10 = v3571;

    // 0x1408b4883: mov rax, qword ptr [r9 + r8]
    rax = v3044;

    // 0x1408b489b: mov r9, rcx
    r9 = v2898;

    // 0x1408b48ae: imul r10, rdi
    r10 = v3635;

    // 0x1408b48c2: mov rax, qword ptr [r9 + r8]
    rax = v3044;

    // 0x1408b48ea: imul r9, rdi
    r9 = v3697;

    // 0x1408b4924: mov rdi, r13
    rdi = v2794;

    // 0x1408b4946: imul rcx, r11
    rcx = v3798;

    // 0x1408b4999: imul rdi, r11
    rdi = v3876;

    // 0x1408b49be: imul rdi, r11
    rdi = v3937;

    // 0x1408b49cb: mov rax, qword ptr [rbp - 0x10]
    rax = v3193;

    // 0x1408b49cf: mov r8, rax
    r8 = v3966;

    // 0x1408b49d2: shr r8, cl
    r8 = t1;

    // 0x1408b4a0c: mov r8d, eax
    r8 = t2;

    // 0x1408b4a0f: and r8d, ecx
    r8 = t3;

    // 0x1408b4a19: imul rdi, r11
    rdi = v4018;

    // 0x1408b4a3e: imul rdi, r11
    rdi = v4099;

    // 0x1408b4a8e: imul rsi, r11
    rsi = v4154;

    // 0x1408b4aa0: mov rax, qword ptr [rbp - 0x20]
    rax = v3089;

    // 0x1408b4aa4: mov rsi, rax
    rsi = v4206;

    // 0x1408b4aae: mov rcx, rsi
    rcx = v4217;

    // 0x1408b4ab5: mov rdi, rsi
    rdi = v4217;

    // 0x1408b4ac2: mov r10, rdi
    r10 = v4246;

    // 0x1408b4acf: mov r8, rax
    r8 = v4206;

    // 0x1408b4ad9: mov rcx, r8
    rcx = v4266;

    // 0x1408b4ae0: mov rsi, r8
    rsi = v4266;

    // 0x1408b4aff: mov rdi, rax
    rdi = v4206;

    // 0x1408b4b09: mov rcx, rdi
    rcx = v4321;

    // 0x1408b4b10: mov r9, rdi
    r9 = v4321;

    // 0x1408b4b3b: mov rdi, rax
    rdi = v4206;

    // 0x1408b4b45: mov rcx, rdi
    rcx = v4388;

    // 0x1408b4b4c: mov r9, rdi
    r9 = v4388;

    // 0x1408b4b97: mov r9, rax
    r9 = v4206;

    // 0x1408b4ba1: mov rcx, r9
    rcx = v4499;

    // 0x1408b4ba8: mov r10, r9
    r10 = v4499;

    // 0x1408b4bd3: mov r14, rax
    r14 = v4560;

    // 0x1408b4be4: mov rsi, rbx
    rsi = v3484;

    // 0x1408b4bee: mov rcx, rsi
    rcx = v4591;

    // 0x1408b4bf5: mov rdi, rsi
    rdi = v4591;

    // 0x1408b4c0c: mov r10, rbx
    r10 = v3484;

    // 0x1408b4c16: mov rcx, r10
    rcx = v4638;

    // 0x1408b4c1d: mov rsi, r10
    rsi = v4638;

    // 0x1408b4c24: shr rsi, cl
    rsi = v4653;

    // 0x1408b4c3f: mov r9, rbx
    r9 = v3484;

    // 0x1408b4c42: mov r13, rbx
    r13 = v3484;

    // 0x1408b4c4c: mov rcx, r9
    rcx = v4702;

    // 0x1408b4c53: mov r10, r9
    r10 = v4702;

    // 0x1408b4c6a: mov rcx, rax
    rcx = v4733;

    // 0x1408b4caa: sub r8, rdx
    r8 = v4815;

    // 0x1408b4cad: imul r8, rax
    r8 = v4817;

    // 0x1408b4cc1: mov r9, r13
    r9 = v4693;

    // 0x1408b4cd2: mov rcx, r9
    rcx = v4860;

    // 0x1408b4cd9: mov r10, r9
    r10 = v4860;

    // 0x1408b4d09: mov r10, rax
    r10 = v4941;

    // 0x1408b4d16: mov r9, r13
    r9 = v4693;

    // 0x1408b4d20: mov rcx, r9
    rcx = v4956;

    // 0x1408b4d27: mov rbx, r9
    rbx = v4956;

    // 0x1408b4d4d: add r8, rdx
    r8 = v4825;

    // 0x1408b4d50: mov rax, rbx
    rax = v5016;

    // 0x1408b4d67: add r14, r8
    r14 = v5034;

    // 0x1408b4d74: mov rax, qword ptr [rbp - 0x38]
    rax = v3141;

    // 0x1408b4d78: mov rdi, rax
    rdi = v5076;

    // 0x1408b4d7b: xor rdi, rdx
    rdi = v5074;

    // 0x1408b4d82: mov rcx, rdi
    rcx = v5087;

    // 0x1408b4d89: mov rsi, rdi
    rsi = v5087;

    // 0x1408b4d9d: mov r10, rax
    r10 = v5076;

    // 0x1408b4da0: mov r9, rax
    r9 = v5076;

    // 0x1408b4da3: xor r10, r8
    r10 = v5116;

    // 0x1408b4daa: mov rcx, r10
    rcx = v5129;

    // 0x1408b4db1: mov rax, r10
    rax = v5129;

    // 0x1408b4de3: mov rdi, r9
    rdi = v5120;

    // 0x1408b4de6: xor rdi, rsi
    rdi = v5196;

    // 0x1408b4ded: mov rcx, rdi
    rcx = v5207;

    // 0x1408b4df4: mov r8, rdi
    r8 = v5207;

    // 0x1408b4e25: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2892;

    // 0x1408b4e40: imul r10, rdi
    r10 = v5300;

    // 0x1408b4e57: mov rdi, r9
    rdi = v5120;

    // 0x1408b4e5a: xor rdi, rsi
    rdi = v5341;

    // 0x1408b4e61: mov rcx, rdi
    rcx = v5352;

    // 0x1408b4e68: mov r8, rdi
    r8 = v5352;

    // 0x1408b4e97: mov rbx, rsi
    rbx = v5415;

    // 0x1408b4ea4: mov rsi, r9
    rsi = v5120;

    // 0x1408b4ea7: xor rsi, rdx
    rsi = v5424;

    // 0x1408b4eae: mov rcx, rsi
    rcx = v5435;

    // 0x1408b4eb5: mov rdi, rsi
    rdi = v5435;

    // 0x1408b4ed0: mov rax, rdi
    rax = v5475;

    // 0x1408b4ef0: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3102;

    // 0x1408b4ef7: mov rdi, r12
    rdi = v5523;

    // 0x1408b4efa: xor rdi, r9
    rdi = t4;

    // 0x1408b4efd: imul rdi, r9
    rdi = t5;

    // 0x1408b4f01: mov rcx, rdi
    rcx = v5534;

    // 0x1408b4f04: shr rcx, 0x3c
    rcx = t6;

    // 0x1408b4f08: mov rsi, rdi
    rsi = v5534;

    // 0x1408b4f0b: shr rsi, 0x20
    rsi = t7;

    // 0x1408b4f0f: shr rsi, cl
    rsi = t8;

    // 0x1408b4f1c: mov rax, r12
    rax = v5523;

    // 0x1408b4f1f: xor rax, r15
    rax = t9;

    // 0x1408b4f22: imul rax, r15
    rax = t10;

    // 0x1408b4f26: mov rcx, rax
    rcx = v5574;

    // 0x1408b4f29: shr rcx, 0x3c
    rcx = t11;

    // 0x1408b4f2d: mov rdx, rax
    rdx = v5574;

    // 0x1408b4f30: shr rdx, 0x20
    rdx = t12;

    // 0x1408b4f34: shr rdx, cl
    rdx = t13;

    // 0x1408b4f37: xor rsi, rdi
    rsi = t14;

    // 0x1408b4f3a: imul rsi, r9
    rsi = t15;

    // 0x1408b4f3e: xor rdx, rax
    rdx = t16;

    // 0x1408b4f41: imul rdx, r15
    rdx = t17;

    // 0x1408b4f45: xor rsi, rdx
    rsi = t18;

    // 0x1408b4f52: xor rax, rsi
    rax = t19;

    // 0x1408b4f5f: mov rdi, r12
    rdi = v5523;

    // 0x1408b4f62: xor rdi, rsi
    rdi = t20;

    // 0x1408b4f65: imul rdi, rsi
    rdi = t21;

    // 0x1408b4f69: mov rcx, rdi
    rcx = v5652;

    // 0x1408b4f6c: shr rcx, 0x3c
    rcx = t22;

    // 0x1408b4f70: mov r9, rdi
    r9 = v5652;

    // 0x1408b4f73: shr r9, 0x20
    r9 = t23;

    // 0x1408b4f77: shr r9, cl
    r9 = t24;

    // 0x1408b4f7a: xor r9, rdi
    r9 = t25;

    // 0x1408b4f7d: imul r9, rsi
    r9 = t26;

    // 0x1408b4f81: xor r9, rdx
    r9 = t27;

    // 0x1408b4f8e: xor rsi, r9
    rsi = t28;

    // 0x1408b4f9b: mov r9, r12
    r9 = v5523;

    // 0x1408b4f9e: xor r9, rdi
    r9 = t29;

    // 0x1408b4fa1: imul r9, rdi
    r9 = t30;

    // 0x1408b4fa5: mov rcx, r9
    rcx = v5719;

    // 0x1408b4fa8: shr rcx, 0x3c
    rcx = t31;

    // 0x1408b4fac: mov r15, r9
    r15 = v5719;

    // 0x1408b4faf: shr r15, 0x20
    r15 = t32;

    // 0x1408b4fb3: shr r15, cl
    r15 = t33;

    // 0x1408b4fb6: or rsi, rax
    rsi = t34;

    // 0x1408b4fb9: xor r15, r9
    r15 = t35;

    // 0x1408b4fbc: imul r15, rdi
    r15 = t36;

    // 0x1408b4fc0: xor r15, rdx
    r15 = t37;

    // 0x1408b4fcd: xor rcx, r15
    rcx = t38;

    // 0x1408b4fdf: lea rdi, [r10 + r8]
    rdi = v5321;

    // 0x1408b4ffb: imul rax, r9
    rax = v5818;

    // 0x1408b4fff: or rcx, rsi
    rcx = t39;

    // 0x1408b5008: sete r13b
    r13 = t40;

    // 0x1408b500c: and r13d, r11d
    r13 = t41;

    // 0x1408b5019: mov r9, r12
    r9 = v5523;

    // 0x1408b501c: xor r9, rsi
    r9 = t42;

    // 0x1408b501f: imul r9, rsi
    r9 = t43;

    // 0x1408b5023: mov rcx, r9
    rcx = v5873;

    // 0x1408b5026: shr rcx, 0x3c
    rcx = t44;

    // 0x1408b502a: mov r11, r9
    r11 = v5873;

    // 0x1408b502d: shr r11, 0x20
    r11 = t45;

    // 0x1408b5031: shr r11, cl
    r11 = t46;

    // 0x1408b5034: xor r11, r9
    r11 = t47;

    // 0x1408b5037: imul r11, rsi
    r11 = t48;

    // 0x1408b503b: xor r11, rdx
    r11 = t49;

    // 0x1408b503e: mov rcx, r11
    rcx = v5913;

    // 0x1408b5041: sub rcx, r14
    rcx = t50;

    // 0x1408b5044: sub rcx, r10
    rcx = t51;

    // 0x1408b5047: sub rcx, r8
    rcx = v5930;

    // 0x1408b504a: sub rcx, rax
    rcx = t52;

    // 0x1408b5057: add rdx, rcx
    rdx = t53;

    // 0x1408b5061: imul rdx, r13
    rdx = t54;

    // 0x1408b5065: add rdi, rdx
    rdi = t55;

    // 0x1408b5068: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3193;

    // 0x1408b506c: mov r9, qword ptr [rbp - 0x30]
    r9 = v3063;

    // 0x1408b5070: sub r9, rsi
    r9 = t56;

    // 0x1408b5073: mov rax, rbx
    rax = v5422;

    // 0x1408b5076: or rax, qword ptr [rbp - 0x40]
    rax = v5308;

    // 0x1408b507a: mov r15, qword ptr [rbp - 0x58]
    r15 = v4560;

    // 0x1408b507e: or r15, qword ptr [rbp - 0x50]
    r15 = v4797;

    // 0x1408b5082: or r15, rax
    r15 = v6015;

    // 0x1408b5085: or r15, qword ptr [rbp - 0x48]
    r15 = v6022;

    // 0x1408b5089: mov rcx, r15
    rcx = v6029;

    // 0x1408b508c: imul rcx, r9
    rcx = v5996;

    // 0x1408b5090: mov r8, r12
    r8 = v5523;

    // 0x1408b5093: mov rdx, r12
    rdx = v5523;

    // 0x1408b5096: sub rdx, rsi
    rdx = t57;

    // 0x1408b5099: sub rdx, rcx
    rdx = t58;

    // 0x1408b509c: sub r9, rcx
    r9 = t59;

    // 0x1408b509f: add rcx, rsi
    rcx = t60;

    // 0x1408b50a2: mov r10, qword ptr [rbp - 0x18]
    r10 = v5826;

    // 0x1408b50a6: imul rdx, r10
    rdx = v6054;

    // 0x1408b50aa: add rcx, rdx
    rcx = t61;

    // 0x1408b50ad: sub r9, rdx
    r9 = t62;

    // 0x1408b50b0: imul r9, r13
    r9 = t63;

    // 0x1408b50b4: add r9, rcx
    r9 = t64;

    // 0x1408b50c9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2794;

    // 0x1408b50cd: sub rdx, r8
    rdx = t65;

    // 0x1408b50d0: add rdx, rcx
    rdx = t66;

    // 0x1408b50d3: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3076;

    // 0x1408b50da: sub rbx, r8
    rbx = t67;

    // 0x1408b50dd: mov rcx, r15
    rcx = v6029;

    // 0x1408b50e0: imul rcx, rbx
    rcx = v6152;

    // 0x1408b50e4: sub rdx, rcx
    rdx = t68;

    // 0x1408b50f1: add rsi, rdx
    rsi = t69;

    // 0x1408b50f4: mov rdx, rbx
    rdx = v6152;

    // 0x1408b50fa: add rcx, r8
    rcx = t70;

    // 0x1408b50fd: imul rsi, r10
    rsi = v6176;

    // 0x1408b5101: add rcx, rsi
    rcx = t71;

    // 0x1408b5104: sub rdx, rsi
    rdx = t72;

    // 0x1408b5107: imul rdx, r13
    rdx = t73;

    // 0x1408b510b: mov r9, r13
    r9 = v5855;

    // 0x1408b510e: add rdx, rcx
    rdx = t74;

    // 0x1408b5111: mov r12, qword ptr [rbp - 0x88]
    r12 = v4923;

    // 0x1408b511f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3537;

    // 0x1408b5126: mov r14, qword ptr [rbp - 0x20]
    r14 = v3089;

    // 0x1408b512d: mov cl, byte ptr [rbp - 1]
    rcx = t75;

    // 0x1408b5130: mov bl, byte ptr [rbp - 3]
    rbx = t76;

    // 0x1408b5133: or cl, bl
    rcx = t75;

    // 0x1408b5146: lea rdi, [r12 + rdi + 0x7bc32]
    rdi = t77;

    // 0x1408b5152: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2796;

    // 0x1408b515d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6104;

    // 0x1408b516b: setne dl
    rdx = t78;

    // 0x1408b516e: or dl, bl
    rdx = t78;

    // 0x1408b5170: and dl, cl
    rdx = t79;

    // 0x1408b5172: mov r13, r10
    r13 = v6078;

    // 0x1408b5175: mov rdi, r10
    rdi = v6078;

    // 0x1408b5178: or rdi, r9
    rdi = t80;

    // 0x1408b517b: or rdi, rax
    rdi = t81;

    // 0x1408b5181: or rdi, rdx
    rdi = v6354;

    // 0x1408b5184: mov rcx, r14
    rcx = v6249;

    // 0x1408b5187: imul rcx, rdi
    rcx = t82;

    // 0x1408b518b: add rcx, rsi
    rcx = t83;

    // 0x1408b5193: mov rcx, r8
    rcx = v6042;

    // 0x1408b5196: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3665;

    // 0x1408b519d: sub rcx, rsi
    rcx = t84;

    // 0x1408b51a0: imul rcx, rdi
    rcx = t85;

    // 0x1408b51a4: add rcx, rsi
    rcx = t86;

    // 0x1408b51ac: mov r8, qword ptr [rbp - 0x100]
    r8 = v3115;

    // 0x1408b51b3: mov rcx, r8
    rcx = v6430;

    // 0x1408b51b6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4693;

    // 0x1408b51bd: sub rcx, rsi
    rcx = t87;

    // 0x1408b51c0: imul rcx, rdi
    rcx = t88;

    // 0x1408b51c4: add rcx, rsi
    rcx = t89;

    // 0x1408b51d9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2798;

    // 0x1408b51e0: mov r10, qword ptr [rbp - 0x118]
    r10 = v3128;

    // 0x1408b51e7: sub r10, rcx
    r10 = t90;

    // 0x1408b51f4: add rsi, r10
    rsi = t91;

    // 0x1408b5214: or rcx, r9
    rcx = v6226;

    // 0x1408b5217: imul rsi, rcx
    rsi = t92;

    // 0x1408b521b: add r10, rsi
    r10 = t93;

    // 0x1408b5226: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3141;

    // 0x1408b522a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4047;

    // 0x1408b5231: sub rsi, r10
    rsi = t94;

    // 0x1408b5234: imul rsi, rcx
    rsi = t95;

    // 0x1408b5238: add rsi, r10
    rsi = t96;

    // 0x1408b5243: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3154;

    // 0x1408b524a: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3601;

    // 0x1408b5251: sub rcx, rsi
    rcx = t97;

    // 0x1408b5254: imul rcx, rdi
    rcx = t98;

    // 0x1408b5258: add rcx, rsi
    rcx = t99;

    // 0x1408b5263: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3167;

    // 0x1408b526a: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3356;

    // 0x1408b5271: sub rcx, rsi
    rcx = t100;

    // 0x1408b5274: imul rcx, rdi
    rcx = t101;

    // 0x1408b5278: add rcx, rsi
    rcx = t102;

    // 0x1408b5283: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3180;

    // 0x1408b528a: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3292;

    // 0x1408b5291: sub rcx, rsi
    rcx = t103;

    // 0x1408b5294: imul rcx, rdi
    rcx = t104;

    // 0x1408b5298: add rcx, rsi
    rcx = t105;

    // 0x1408b52a3: or rax, rdx
    rax = v6006;

    // 0x1408b52a6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3193;

    // 0x1408b52aa: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3420;

    // 0x1408b52b1: sub rdx, rcx
    rdx = t106;

    // 0x1408b52b4: imul rax, rdx
    rax = v6718;

    // 0x1408b52b8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3970;

    // 0x1408b52bf: sub rsi, rcx
    rsi = t107;

    // 0x1408b52c2: add rcx, rax
    rcx = t108;

    // 0x1408b52c5: sub rsi, rax
    rsi = t109;

    // 0x1408b52c8: sub rdx, rax
    rdx = t110;

    // 0x1408b52cb: imul rsi, r13
    rsi = v6748;

    // 0x1408b52cf: add rcx, rsi
    rcx = t111;

    // 0x1408b52d2: sub rdx, rsi
    rdx = t112;

    // 0x1408b52d5: imul rdx, r9
    rdx = t113;

    // 0x1408b52d9: add rdx, rcx
    rdx = t114;

    // 0x1408b52ea: mov r10, qword ptr [rbp - 0x60]
    r10 = v3836;

    // 0x1408b52f1: mov rax, rdi
    rax = v6811;

    // 0x1408b52f4: mov rsi, r8
    rsi = v6430;

    // 0x1408b52f7: and rax, r8
    rax = t115;

    // 0x1408b52fa: add rax, rax
    rax = t116;

    // 0x1408b52fd: mov rcx, rdi
    rcx = v6811;

    // 0x1408b5300: add rdi, r8
    rdi = t117;

    // 0x1408b5303: mov r9, rdi
    r9 = v6840;

    // 0x1408b5306: sub rdi, rax
    rdi = t118;

    // 0x1408b5316: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3206;

    // 0x1408b531d: sub rdx, r8
    rdx = t119;

    // 0x1408b532a: add rdx, rax
    rdx = t120;

    // 0x1408b532d: imul r15, rdx
    r15 = v6879;

    // 0x1408b533b: mov r14, r10
    r14 = v6809;

    // 0x1408b5344: and r9, rbx
    r9 = t121;

    // 0x1408b5347: mov r13, rsi
    r13 = v6821;

    // 0x1408b534a: shr r13, 0x27
    r13 = t122;

    // 0x1408b534e: mov rax, r10
    rax = v6809;

    // 0x1408b5355: shr rsi, 0x26
    rsi = t123;

    // 0x1408b5359: mov r10, rcx
    r10 = v6902;

    // 0x1408b5368: mov r14, qword ptr [rbp - 0x10]
    r14 = v6788;

    // 0x1408b5378: and r10d, esi
    r10 = t124;

    // 0x1408b537e: adc eax, r13d
    rax = t125;

    // 0x1408b5381: and rdi, rbx
    rdi = t126;

    // 0x1408b5387: sbb eax, r10d
    rax = t127;

    // 0x1408b538a: shl rax, 0x27
    rax = t128;

    // 0x1408b538e: or rax, rdi
    rax = t129;

    // 0x1408b539b: and rcx, rax
    rcx = t130;

    // 0x1408b539e: shr rax, 0x23
    rax = t131;

    // 0x1408b53ac: imul rsi, rax
    rsi = t132;

    // 0x1408b53ba: imul rax, rcx
    rax = t133;

    // 0x1408b53be: add rax, rsi
    rax = t134;

    // 0x1408b53c1: add r8, r15
    r8 = t135;

    // 0x1408b53c4: sub rax, r8
    rax = t136;

    // 0x1408b53d1: add rax, rcx
    rax = t137;

    // 0x1408b53d4: sub rdx, r15
    rdx = t138;

    // 0x1408b53d7: mov r13, qword ptr [rbp - 0x18]
    r13 = v5826;

    // 0x1408b53db: imul rax, r13
    rax = v7098;

    // 0x1408b53df: sub rdx, rax
    rdx = t139;

    // 0x1408b53e2: add rax, r8
    rax = t140;

    // 0x1408b53ef: add rcx, rax
    rcx = t141;

    // 0x1408b53f2: mov r15, qword ptr [rbp - 0x78]
    r15 = v6226;

    // 0x1408b53f6: imul rdx, r15
    rdx = t142;

    // 0x1408b53fa: add rcx, rdx
    rcx = t143;

    // 0x1408b5405: mov r8, qword ptr [rbp - 0x70]
    r8 = v3027;

    // 0x1408b5409: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4444;

    // 0x1408b5414: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3836;

    // 0x1408b5428: mov r10, qword ptr [rbp - 0x50]
    r10 = v4797;

    // 0x1408b542c: mov r9, qword ptr [rbp - 0x48]
    r9 = v4987;

    // 0x1408b5430: or r10, r9
    r10 = v7197;

    // 0x1408b5433: imul rax, r10
    rax = v7189;

    // 0x1408b5447: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5308;

    // 0x1408b544b: imul rcx, rbx
    rcx = v7222;

    // 0x1408b544f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5475;

    // 0x1408b5459: mov rdi, rsi
    rdi = v7212;

    // 0x1408b546c: sub r11, rdi
    r11 = t144;

    // 0x1408b546f: mov r14, qword ptr [rbp - 0x80]
    r14 = v5422;

    // 0x1408b5477: sub r11, rcx
    r11 = t145;

    // 0x1408b547a: sub r11, rsi
    r11 = v7280;

    // 0x1408b5487: add rdi, r11
    rdi = t146;

    // 0x1408b5490: add rax, rsi
    rax = v7314;

    // 0x1408b54a0: imul rdi, r15
    rdi = t147;

    // 0x1408b54a4: add rcx, rdi
    rcx = t148;

    // 0x1408b54e7: mov r9, qword ptr [rbp - 0x68]
    r9 = v2794;

    // 0x1408b54eb: mov rdx, r8
    rdx = v7171;

    // 0x1408b54fe: add rcx, rax
    rcx = v7421;

    // 0x1408b5513: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4560;

    // 0x1408b5533: add rcx, rdx
    rcx = v7462;

    // 0x1408b5536: imul rcx, r10
    rcx = v7464;

    // 0x1408b554b: imul rdi, rbx
    rdi = v7486;

    // 0x1408b5563: sub rdx, r8
    rdx = v7492;

    // 0x1408b5566: mov r10, r8
    r10 = v7510;

    // 0x1408b5576: imul r8, r13
    r8 = v7526;

    // 0x1408b5580: imul rdx, r15
    rdx = t149;

    // 0x1408b5584: add rax, r9
    rax = v7407;

    // 0x1408b558d: add rax, r10
    rax = v7574;

    // 0x1408b5593: add rax, rdx
    rax = t150;

    // 0x1408b55a0: add rcx, rax
    rcx = t151;

    // 0x1408b55a3: add rcx, qword ptr [rbp - 0x20]
    rcx = t152;

    // 0x1408b55ae: pop rbp
    rbp = v2057;

    // 0x140468e33: mov rsp, r12
    rsp = v6290;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6303;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6228;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6376;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6411;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6448;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6548;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6583;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6618;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6653;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6688;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6966;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7152;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v7680;

    // 0x1401c07ec: mov rsi, r8
    rsi = v7656;

    // 0x1401c07f4: mov r15, rcx
    r15 = v7650;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3895;

    // 0x1401c0824: mov r8, rbx
    r8 = v7851;

    // 0x1401c082b: mov r13, r8
    r13 = v7861;

    // 0x1401c0832: mov rcx, r8
    rcx = v7861;

    // 0x1401c0843: xor r13, rbx
    r13 = 0x8681c1b2370bded3;

    // 0x1401c0861: imul r14, rax
    r14 = 0x0;

    // 0x1401c08b8: xor rbp, rax
    rbp = 0x6e0ef6515c7010d0;

    // 0x1401c08bb: mov r9, rcx
    r9 = v7943;

    // 0x1401c08c5: imul r12, r13
    r12 = 0xc7ac1462e6ef78ba;

    // 0x1401c08d3: mov r8, rbp
    r8 = v7978;

    // 0x14014ff78: mov rsi, r8
    rsi = v8015;

    // 0x14014ff7b: mov rax, rcx
    rax = v7994;

    // 0x14014ff88: mov r10, rsi
    r10 = v8085;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8093;

    // 0x14014ff96: mov rcx, r10
    rcx = v8093;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7961;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v7987;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v8149;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v8212;

    // 0x140097d94: mov rax, rcx
    rax = v8189;

    // 0x140097da1: mov r10, rcx
    r10 = v8189;

    // 0x140097da8: mov rsi, r10
    rsi = v8270;

    // 0x140097daf: mov rcx, r10
    rcx = v8270;

    // 0x140097db6: shr rsi, cl
    rsi = v8276;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v8325;

    // 0x140097e1c: mov rax, r10
    rax = v8362;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee77 = t160;
    *(uint8_t*)0x7fff001fee76 = t161;
    *(uint8_t*)0x7fff001fee75 = t162;
    *(uint8_t*)0x7fff001fee74 = t163;
    *(uint8_t*)0x7fff001fee73 = t164;
    *(uint8_t*)0x7fff001fee72 = t165;
    *(uint8_t*)0x7fff001fee71 = t166;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t167;
    *(uint8_t*)0x7fff001fee96 = t168;
    *(uint8_t*)0x7fff001fee95 = t169;
    *(uint8_t*)0x7fff001fee94 = t170;
    *(uint8_t*)0x7fff001fee93 = t171;
    *(uint8_t*)0x7fff001fee92 = t172;
    *(uint8_t*)0x7fff001fee91 = t173;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t174;
    *(uint8_t*)0x7fff001feece = t175;
    *(uint8_t*)0x7fff001feecd = t176;
    *(uint8_t*)0x7fff001feecc = t177;
    *(uint8_t*)0x7fff001feecb = t178;
    *(uint8_t*)0x7fff001feeca = t179;
    *(uint8_t*)0x7fff001feec9 = t180;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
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
    *(uint8_t*)0x7fff001fef2f = t188;
    *(uint8_t*)0x7fff001fef2e = t189;
    *(uint8_t*)0x7fff001fef2d = t190;
    *(uint8_t*)0x7fff001fef2c = t191;
    *(uint8_t*)0x7fff001fef2b = t192;
    *(uint8_t*)0x7fff001fef2a = t193;
    *(uint8_t*)0x7fff001fef29 = t194;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t195;
    *(uint8_t*)0x7fff001fef3e = t196;
    *(uint8_t*)0x7fff001fef3d = t197;
    *(uint8_t*)0x7fff001fef3c = t198;
    *(uint8_t*)0x7fff001fef3b = t199;
    *(uint8_t*)0x7fff001fef3a = t200;
    *(uint8_t*)0x7fff001fef39 = t201;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t202;
    *(uint8_t*)0x7fff001fef46 = t203;
    *(uint8_t*)0x7fff001fef45 = t204;
    *(uint8_t*)0x7fff001fef44 = t205;
    *(uint8_t*)0x7fff001fef43 = t206;
    *(uint8_t*)0x7fff001fef42 = t207;
    *(uint8_t*)0x7fff001fef41 = t208;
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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef97 = t216;
    *(uint8_t*)0x7fff001fef96 = t217;
    *(uint8_t*)0x7fff001fef95 = t218;
    *(uint8_t*)0x7fff001fef94 = t219;
    *(uint8_t*)0x7fff001fef93 = t220;
    *(uint8_t*)0x7fff001fef92 = t221;
    *(uint8_t*)0x7fff001fef91 = t222;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t223;
    *(uint8_t*)0x7fff001fef9e = t224;
    *(uint8_t*)0x7fff001fef9d = t225;
    *(uint8_t*)0x7fff001fef9c = t226;
    *(uint8_t*)0x7fff001fef9b = t227;
    *(uint8_t*)0x7fff001fef9a = t228;
    *(uint8_t*)0x7fff001fef99 = t229;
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
    *(uint8_t*)0x7fff001fefb7 = t230;
    *(uint8_t*)0x7fff001fefb6 = t231;
    *(uint8_t*)0x7fff001fefb5 = t232;
    *(uint8_t*)0x7fff001fefb4 = t233;
    *(uint8_t*)0x7fff001fefb3 = t234;
    *(uint8_t*)0x7fff001fefb2 = t235;
    *(uint8_t*)0x7fff001fefb1 = t236;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c066c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142275017: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142275028: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408b4565: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408b45a2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3df08f546e266023;

    // 0x1408b45a8: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1408b45b8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3df08f546e266024;

    // 0x1408b45ed: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x25ef49ca9fe308e6;

    // 0x1408b461b: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2892;

    // 0x1408b4665: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0xc9;
    *(uint8_t*)0x7fff001fedc6 = 0x4c;
    *(uint8_t*)0x7fff001fedc5 = 0x3a;
    *(uint8_t*)0x7fff001fedc4 = 0x34;
    *(uint8_t*)0x7fff001fedc3 = 0x89;
    *(uint8_t*)0x7fff001fedc2 = 0x6f;
    *(uint8_t*)0x7fff001fedc1 = 0x61;
    *(uint64_t*)0x7fff001fedc0 = v3027;

    // 0x1408b4670: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2796;

    // 0x1408b467b: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t237;
    *(uint8_t*)0x7fff001fee06 = t238;
    *(uint8_t*)0x7fff001fee05 = t239;
    *(uint8_t*)0x7fff001fee04 = t240;
    *(uint8_t*)0x7fff001fee03 = t241;
    *(uint8_t*)0x7fff001fee02 = t242;
    *(uint8_t*)0x7fff001fee01 = t243;
    *(uint64_t*)0x7fff001fee00 = v3063;

    // 0x1408b4683: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t244;
    *(uint8_t*)0x7fff001fed46 = t245;
    *(uint8_t*)0x7fff001fed45 = t246;
    *(uint8_t*)0x7fff001fed44 = t247;
    *(uint8_t*)0x7fff001fed43 = t248;
    *(uint8_t*)0x7fff001fed42 = t249;
    *(uint8_t*)0x7fff001fed41 = t250;
    *(uint64_t*)0x7fff001fed40 = v3076;

    // 0x1408b468e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3089;

    // 0x1408b4696: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t251;
    *(uint8_t*)0x7fff001fed86 = t252;
    *(uint8_t*)0x7fff001fed85 = t253;
    *(uint8_t*)0x7fff001fed84 = t254;
    *(uint8_t*)0x7fff001fed83 = t255;
    *(uint8_t*)0x7fff001fed82 = t256;
    *(uint8_t*)0x7fff001fed81 = t257;
    *(uint64_t*)0x7fff001fed80 = v3102;

    // 0x1408b46a4: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t258;
    *(uint8_t*)0x7fff001fed36 = t259;
    *(uint8_t*)0x7fff001fed35 = t260;
    *(uint8_t*)0x7fff001fed34 = t261;
    *(uint8_t*)0x7fff001fed33 = t262;
    *(uint8_t*)0x7fff001fed32 = t263;
    *(uint8_t*)0x7fff001fed31 = t264;
    *(uint64_t*)0x7fff001fed30 = v3115;

    // 0x1408b46b2: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t265;
    *(uint8_t*)0x7fff001fed1e = t266;
    *(uint8_t*)0x7fff001fed1d = t267;
    *(uint8_t*)0x7fff001fed1c = t268;
    *(uint8_t*)0x7fff001fed1b = t269;
    *(uint8_t*)0x7fff001fed1a = t270;
    *(uint8_t*)0x7fff001fed19 = t271;
    *(uint64_t*)0x7fff001fed18 = v3128;

    // 0x1408b46c0: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3141;

    // 0x1408b46cb: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t272;
    *(uint8_t*)0x7fff001fed0e = t273;
    *(uint8_t*)0x7fff001fed0d = t274;
    *(uint8_t*)0x7fff001fed0c = t275;
    *(uint8_t*)0x7fff001fed0b = t276;
    *(uint8_t*)0x7fff001fed0a = t277;
    *(uint8_t*)0x7fff001fed09 = t278;
    *(uint64_t*)0x7fff001fed08 = v3154;

    // 0x1408b46d9: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t279;
    *(uint8_t*)0x7fff001fed06 = t280;
    *(uint8_t*)0x7fff001fed05 = t281;
    *(uint8_t*)0x7fff001fed04 = t282;
    *(uint8_t*)0x7fff001fed03 = t283;
    *(uint8_t*)0x7fff001fed02 = t284;
    *(uint8_t*)0x7fff001fed01 = t285;
    *(uint64_t*)0x7fff001fed00 = v3167;

    // 0x1408b46e7: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t286;
    *(uint8_t*)0x7fff001fecfe = t287;
    *(uint8_t*)0x7fff001fecfd = t288;
    *(uint8_t*)0x7fff001fecfc = t289;
    *(uint8_t*)0x7fff001fecfb = t290;
    *(uint8_t*)0x7fff001fecfa = t291;
    *(uint8_t*)0x7fff001fecf9 = t292;
    *(uint64_t*)0x7fff001fecf8 = v3180;

    // 0x1408b46f5: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
    *(uint64_t*)0x7fff001fee20 = v3193;

    // 0x1408b4700: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t300;
    *(uint8_t*)0x7fff001fecf6 = t301;
    *(uint8_t*)0x7fff001fecf5 = t302;
    *(uint8_t*)0x7fff001fecf4 = t303;
    *(uint8_t*)0x7fff001fecf3 = t304;
    *(uint8_t*)0x7fff001fecf2 = t305;
    *(uint8_t*)0x7fff001fecf1 = t306;
    *(uint64_t*)0x7fff001fecf0 = v3206;

    // 0x1408b4711: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fecef = 0x2a;
    *(uint8_t*)0x7fff001fecee = 0x50;
    *(uint8_t*)0x7fff001feced = 0x6c;
    *(uint8_t*)0x7fff001fecec = 0x97;
    *(uint8_t*)0x7fff001feceb = 0x43;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0x5d;
    *(uint64_t*)0x7fff001fece8 = v3044;

    // 0x1408b4753: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x2a;
    *(uint8_t*)0x7fff001fed16 = 0x50;
    *(uint8_t*)0x7fff001fed15 = 0x6c;
    *(uint8_t*)0x7fff001fed14 = 0x97;
    *(uint8_t*)0x7fff001fed13 = 0x43;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0x5d;
    *(uint64_t*)0x7fff001fed10 = v3292;

    // 0x1408b4792: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x2a;
    *(uint8_t*)0x7fff001fed2e = 0x50;
    *(uint8_t*)0x7fff001fed2d = 0x6c;
    *(uint8_t*)0x7fff001fed2c = 0x97;
    *(uint8_t*)0x7fff001fed2b = 0x43;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0x5d;
    *(uint64_t*)0x7fff001fed28 = v3356;

    // 0x1408b47d1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x2a;
    *(uint8_t*)0x7fff001fed26 = 0x50;
    *(uint8_t*)0x7fff001fed25 = 0x6c;
    *(uint8_t*)0x7fff001fed24 = 0x97;
    *(uint8_t*)0x7fff001fed23 = 0x43;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0x5d;
    *(uint64_t*)0x7fff001fed20 = v3420;

    // 0x1408b4848: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x2a;
    *(uint8_t*)0x7fff001fed56 = 0x50;
    *(uint8_t*)0x7fff001fed55 = 0x6c;
    *(uint8_t*)0x7fff001fed54 = 0x97;
    *(uint8_t*)0x7fff001fed53 = 0x43;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0x5d;
    *(uint64_t*)0x7fff001fed50 = v3537;

    // 0x1408b4887: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x2a;
    *(uint8_t*)0x7fff001fed4e = 0x50;
    *(uint8_t*)0x7fff001fed4d = 0x6c;
    *(uint8_t*)0x7fff001fed4c = 0x97;
    *(uint8_t*)0x7fff001fed4b = 0x43;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0x5d;
    *(uint64_t*)0x7fff001fed48 = v3601;

    // 0x1408b48c6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x2a;
    *(uint8_t*)0x7fff001fed5e = 0x50;
    *(uint8_t*)0x7fff001fed5d = 0x6c;
    *(uint8_t*)0x7fff001fed5c = 0x97;
    *(uint8_t*)0x7fff001fed5b = 0x43;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0x5d;
    *(uint64_t*)0x7fff001fed58 = v3665;

    // 0x1408b48f8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9a22aee44fed547;

    // 0x1408b48fb: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1408b490c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9a22aee44fed548;

    // 0x1408b4920: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1408b495b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xbb;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x2b;
    *(uint8_t*)0x7fff001fedd4 = 0x8c;
    *(uint8_t*)0x7fff001fedd3 = 0x2b;
    *(uint8_t*)0x7fff001fedd2 = 0xa0;
    *(uint8_t*)0x7fff001fedd1 = 0x7d;
    *(uint64_t*)0x7fff001fedd0 = v3836;

    // 0x1408b499d: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff03f = 0xc;
    *(uint8_t*)0x7fff001ff03e = 0x3c;
    *(uint8_t*)0x7fff001ff03d = 0xf7;
    *(uint8_t*)0x7fff001ff03c = 0xb1;
    *(uint8_t*)0x7fff001ff03b = 0x36;
    *(uint8_t*)0x7fff001ff03a = 0x9b;
    *(uint8_t*)0x7fff001ff039 = 0xd7;
    *(uint64_t*)0x7fff001ff038 = v3895;

    // 0x1408b49d5: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t307;
    *(uint8_t*)0x7fff001fed66 = t308;
    *(uint8_t*)0x7fff001fed65 = t309;
    *(uint8_t*)0x7fff001fed64 = t310;
    *(uint8_t*)0x7fff001fed63 = t311;
    *(uint8_t*)0x7fff001fed62 = t312;
    *(uint8_t*)0x7fff001fed61 = t313;
    *(uint64_t*)0x7fff001fed60 = v3970;

    // 0x1408b49dc: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff02f = t307;
    *(uint8_t*)0x7fff001ff02e = t308;
    *(uint8_t*)0x7fff001ff02d = t309;
    *(uint8_t*)0x7fff001ff02c = t310;
    *(uint8_t*)0x7fff001ff02b = t311;
    *(uint8_t*)0x7fff001ff02a = t312;
    *(uint8_t*)0x7fff001ff029 = t313;
    *(uint64_t*)0x7fff001ff028 = v3970;

    // 0x1408b4a0c: mov r8d, eax
    *(bytes<0>*)<sym> = t314;

    // 0x1408b4a0f: and r8d, ecx
    *(bytes<0>*)<sym> = t315;

    // 0x1408b4a12: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t316;
    *(uint8_t*)0x7fff001fed76 = t317;
    *(uint8_t*)0x7fff001fed75 = t318;
    *(uint8_t*)0x7fff001fed74 = t319;
    *(uint8_t*)0x7fff001fed73 = t320;
    *(uint8_t*)0x7fff001fed72 = t321;
    *(uint8_t*)0x7fff001fed71 = t322;
    *(uint64_t*)0x7fff001fed70 = v4047;

    // 0x1408b4a1d: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff037 = t316;
    *(uint8_t*)0x7fff001ff036 = t317;
    *(uint8_t*)0x7fff001ff035 = t318;
    *(uint8_t*)0x7fff001ff034 = t319;
    *(uint8_t*)0x7fff001ff033 = t320;
    *(uint8_t*)0x7fff001ff032 = t321;
    *(uint8_t*)0x7fff001ff031 = t322;
    *(uint64_t*)0x7fff001ff030 = v4047;

    // 0x1408b4a51: mov dword ptr [rdi + rdx], ecx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x1408b4a92: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v4181;

    // 0x1408b4b70: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x6c;
    *(uint8_t*)0x7fff001fed6e = 0x42;
    *(uint8_t*)0x7fff001fed6d = 0xc8;
    *(uint8_t*)0x7fff001fed6c = 0xd0;
    *(uint8_t*)0x7fff001fed6b = 0xfa;
    *(uint8_t*)0x7fff001fed6a = 0x92;
    *(uint8_t*)0x7fff001fed69 = 0x46;
    *(uint64_t*)0x7fff001fed68 = v4444;

    // 0x1408b4bc6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbf9e2ae86aefc522;

    // 0x1408b4bd6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4560;

    // 0x1408b4c6d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x5f;
    *(uint8_t*)0x7fff001fed9e = 0x6e;
    *(uint8_t*)0x7fff001fed9d = 0xaa;
    *(uint8_t*)0x7fff001fed9c = 0x20;
    *(uint8_t*)0x7fff001fed9b = 0xe8;
    *(uint8_t*)0x7fff001fed9a = 0x83;
    *(uint8_t*)0x7fff001fed99 = 0x2c;
    *(uint64_t*)0x7fff001fed98 = v4733;

    // 0x1408b4c8b: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x6e;
    *(uint8_t*)0x7fff001fed96 = 0x49;
    *(uint8_t*)0x7fff001fed95 = 0x11;
    *(uint8_t*)0x7fff001fed94 = 0xf2;
    *(uint8_t*)0x7fff001fed93 = 0xe7;
    *(uint8_t*)0x7fff001fed92 = 0x61;
    *(uint8_t*)0x7fff001fed91 = 0xc0;
    *(uint64_t*)0x7fff001fed90 = v4773;

    // 0x1408b4c9c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4797;

    // 0x1408b4cc4: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x2a;
    *(uint8_t*)0x7fff001feda6 = 0x50;
    *(uint8_t*)0x7fff001feda5 = 0x6c;
    *(uint8_t*)0x7fff001feda4 = 0x97;
    *(uint8_t*)0x7fff001feda3 = 0x43;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0x5d;
    *(uint64_t*)0x7fff001feda0 = v4693;

    // 0x1408b4cff: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x41;
    *(uint8_t*)0x7fff001fedae = 0x35;
    *(uint8_t*)0x7fff001fedad = 0x4c;
    *(uint8_t*)0x7fff001fedac = 0xc;
    *(uint8_t*)0x7fff001fedab = 0x69;
    *(uint8_t*)0x7fff001fedaa = 0xb8;
    *(uint8_t*)0x7fff001feda9 = 0x47;
    *(uint64_t*)0x7fff001feda8 = v4923;

    // 0x1408b4d38: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4987;

    // 0x1408b4d46: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x9e;
    *(uint8_t*)0x7fff001fed7e = 0x2a;
    *(uint8_t*)0x7fff001fed7d = 0x53;
    *(uint8_t*)0x7fff001fed7c = 0x9;
    *(uint8_t*)0x7fff001fed7b = 0x8;
    *(uint8_t*)0x7fff001fed7a = 0x2f;
    *(uint8_t*)0x7fff001fed79 = 0x75;
    *(uint64_t*)0x7fff001fed78 = v5016;

    // 0x1408b4e15: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0xed;
    *(uint8_t*)0x7fff001fee0e = 0xc7;
    *(uint8_t*)0x7fff001fee0d = 0x3e;
    *(uint8_t*)0x7fff001fee0c = 0x8b;
    *(uint8_t*)0x7fff001fee0b = 0x6b;
    *(uint8_t*)0x7fff001fee0a = 0xc1;
    *(uint8_t*)0x7fff001fee09 = 0x78;
    *(uint64_t*)0x7fff001fee08 = v2798;

    // 0x1408b4e1f: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x6;

    // 0x1408b4e3c: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5308;

    // 0x1408b4e86: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2b561a4d2fb598bd;

    // 0x1408b4ec9: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x28;
    *(uint8_t*)0x7fff001fed8e = 0xa0;
    *(uint8_t*)0x7fff001fed8d = 0x11;
    *(uint8_t*)0x7fff001fed8c = 0xca;
    *(uint8_t*)0x7fff001fed8b = 0xbf;
    *(uint8_t*)0x7fff001fed8a = 0x73;
    *(uint8_t*)0x7fff001fed89 = 0xa;
    *(uint64_t*)0x7fff001fed88 = v5475;

    // 0x1408b4fd0: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5422;

    // 0x1408b4ff7: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5826;

    // 0x1408b500c: and r13d, r11d
    *(bytes<0>*)<sym> = t323;

    // 0x1408b50b7: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t324;
    *(uint8_t*)0x7fff001fee06 = t325;
    *(uint8_t*)0x7fff001fee05 = t326;
    *(uint8_t*)0x7fff001fee04 = t327;
    *(uint8_t*)0x7fff001fee03 = t328;
    *(uint8_t*)0x7fff001fee02 = t329;
    *(uint8_t*)0x7fff001fee01 = t330;
    *(uint64_t*)0x7fff001fee00 = v6104;

    // 0x1408b514e: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t331;
    *(uint8_t*)0x7fff001fee16 = t332;
    *(uint8_t*)0x7fff001fee15 = t333;
    *(uint8_t*)0x7fff001fee14 = t334;
    *(uint8_t*)0x7fff001fee13 = t335;
    *(uint8_t*)0x7fff001fee12 = t336;
    *(uint8_t*)0x7fff001fee11 = t337;
    *(uint64_t*)0x7fff001fee10 = v6277;

    // 0x1408b5159: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t331;
    *(uint8_t*)0x7fff001fee46 = t332;
    *(uint8_t*)0x7fff001fee45 = t333;
    *(uint8_t*)0x7fff001fee44 = t334;
    *(uint8_t*)0x7fff001fee43 = t335;
    *(uint8_t*)0x7fff001fee42 = t336;
    *(uint8_t*)0x7fff001fee41 = t337;
    *(uint64_t*)0x7fff001fee40 = v6277;

    // 0x1408b5161: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t338;
    *(uint8_t*)0x7fff001fee4e = t339;
    *(uint8_t*)0x7fff001fee4d = t340;
    *(uint8_t*)0x7fff001fee4c = t341;
    *(uint8_t*)0x7fff001fee4b = t342;
    *(uint8_t*)0x7fff001fee4a = t343;
    *(uint8_t*)0x7fff001fee49 = t344;
    *(uint64_t*)0x7fff001fee48 = v6303;

    // 0x1408b5166: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t345;
    *(uint8_t*)0x7fff001fee76 = t346;
    *(uint8_t*)0x7fff001fee75 = t347;
    *(uint8_t*)0x7fff001fee74 = t348;
    *(uint8_t*)0x7fff001fee73 = t349;
    *(uint8_t*)0x7fff001fee72 = t350;
    *(uint8_t*)0x7fff001fee71 = t351;
    *(uint64_t*)0x7fff001fee70 = v6228;

    // 0x1408b518e: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t352;
    *(uint8_t*)0x7fff001fee8e = t353;
    *(uint8_t*)0x7fff001fee8d = t354;
    *(uint8_t*)0x7fff001fee8c = t355;
    *(uint8_t*)0x7fff001fee8b = t356;
    *(uint8_t*)0x7fff001fee8a = t357;
    *(uint8_t*)0x7fff001fee89 = t358;
    *(uint64_t*)0x7fff001fee88 = v6376;

    // 0x1408b51a7: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t359;
    *(uint8_t*)0x7fff001fee96 = t360;
    *(uint8_t*)0x7fff001fee95 = t361;
    *(uint8_t*)0x7fff001fee94 = t362;
    *(uint8_t*)0x7fff001fee93 = t363;
    *(uint8_t*)0x7fff001fee92 = t364;
    *(uint8_t*)0x7fff001fee91 = t365;
    *(uint64_t*)0x7fff001fee90 = v6411;

    // 0x1408b51c7: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t366;
    *(uint8_t*)0x7fff001feece = t367;
    *(uint8_t*)0x7fff001feecd = t368;
    *(uint8_t*)0x7fff001feecc = t369;
    *(uint8_t*)0x7fff001feecb = t370;
    *(uint8_t*)0x7fff001feeca = t371;
    *(uint8_t*)0x7fff001feec9 = t372;
    *(uint64_t*)0x7fff001feec8 = v6448;

    // 0x1408b5210: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t373;
    *(uint8_t*)0x7fff001fedbe = t374;
    *(uint8_t*)0x7fff001fedbd = t375;
    *(uint8_t*)0x7fff001fedbc = t376;
    *(uint8_t*)0x7fff001fedbb = t377;
    *(uint8_t*)0x7fff001fedba = t378;
    *(uint8_t*)0x7fff001fedb9 = t379;
    *(uint64_t*)0x7fff001fedb8 = v6226;

    // 0x1408b521e: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t380;
    *(uint8_t*)0x7fff001fef2e = t381;
    *(uint8_t*)0x7fff001fef2d = t382;
    *(uint8_t*)0x7fff001fef2c = t383;
    *(uint8_t*)0x7fff001fef2b = t384;
    *(uint8_t*)0x7fff001fef2a = t385;
    *(uint8_t*)0x7fff001fef29 = t386;
    *(uint64_t*)0x7fff001fef28 = v6548;

    // 0x1408b523b: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t387;
    *(uint8_t*)0x7fff001fef36 = t388;
    *(uint8_t*)0x7fff001fef35 = t389;
    *(uint8_t*)0x7fff001fef34 = t390;
    *(uint8_t*)0x7fff001fef33 = t391;
    *(uint8_t*)0x7fff001fef32 = t392;
    *(uint8_t*)0x7fff001fef31 = t393;
    *(uint64_t*)0x7fff001fef30 = v6583;

    // 0x1408b525b: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t394;
    *(uint8_t*)0x7fff001fef3e = t395;
    *(uint8_t*)0x7fff001fef3d = t396;
    *(uint8_t*)0x7fff001fef3c = t397;
    *(uint8_t*)0x7fff001fef3b = t398;
    *(uint8_t*)0x7fff001fef3a = t399;
    *(uint8_t*)0x7fff001fef39 = t400;
    *(uint64_t*)0x7fff001fef38 = v6618;

    // 0x1408b527b: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
    *(uint64_t*)0x7fff001fef60 = v6653;

    // 0x1408b529b: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t408;
    *(uint8_t*)0x7fff001fef96 = t409;
    *(uint8_t*)0x7fff001fef95 = t410;
    *(uint8_t*)0x7fff001fef94 = t411;
    *(uint8_t*)0x7fff001fef93 = t412;
    *(uint8_t*)0x7fff001fef92 = t413;
    *(uint8_t*)0x7fff001fef91 = t414;
    *(uint64_t*)0x7fff001fef90 = v6688;

    // 0x1408b52dc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t415;
    *(uint8_t*)0x7fff001fee26 = t416;
    *(uint8_t*)0x7fff001fee25 = t417;
    *(uint8_t*)0x7fff001fee24 = t418;
    *(uint8_t*)0x7fff001fee23 = t419;
    *(uint8_t*)0x7fff001fee22 = t420;
    *(uint8_t*)0x7fff001fee21 = t421;
    *(uint64_t*)0x7fff001fee20 = v6788;

    // 0x1408b5360: cmp rcx, r14
    *(bytes<0>*)<sym> = 0x6b3861499b;

    // 0x1408b536c: mov qword ptr [r12 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t422;
    *(uint8_t*)0x7fff001fef9e = t423;
    *(uint8_t*)0x7fff001fef9d = t424;
    *(uint8_t*)0x7fff001fef9c = t425;
    *(uint8_t*)0x7fff001fef9b = t426;
    *(uint8_t*)0x7fff001fef9a = t427;
    *(uint8_t*)0x7fff001fef99 = t428;
    *(uint64_t*)0x7fff001fef98 = v6966;

    // 0x1408b5378: and r10d, esi
    *(bytes<0>*)<sym> = t429;

    // 0x1408b537b: cmp r9, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x1408b537e: adc eax, r13d
    *(bytes<0>*)<sym> = t431;

    // 0x1408b5384: cmp r9, rdi
    *(bytes<0>*)<sym> = t432;

    // 0x1408b5387: sbb eax, r10d
    *(bytes<0>*)<sym> = t433;

    // 0x1408b53fd: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t434;
    *(uint8_t*)0x7fff001fefb6 = t435;
    *(uint8_t*)0x7fff001fefb5 = t436;
    *(uint8_t*)0x7fff001fefb4 = t437;
    *(uint8_t*)0x7fff001fefb3 = t438;
    *(uint8_t*)0x7fff001fefb2 = t439;
    *(uint8_t*)0x7fff001fefb1 = t440;
    *(uint64_t*)0x7fff001fefb0 = v7152;

    // 0x1408b54a7: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t441;
    *(uint8_t*)0x7fff001fefde = t442;
    *(uint8_t*)0x7fff001fefdd = t443;
    *(uint8_t*)0x7fff001fefdc = t444;
    *(uint8_t*)0x7fff001fefdb = t445;
    *(uint8_t*)0x7fff001fefda = t446;
    *(uint8_t*)0x7fff001fefd9 = t447;
    *(uint64_t*)0x7fff001fefd8 = v7344;

    // 0x1408b54ca: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7374;

    // 0x1408b5501: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7429;

    // 0x140468e36: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x8e;
    *(uint64_t*)0x7fff001fee38 = 0x140468e3b;

    // 0x140468e43: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x8e;
    *(uint64_t*)0x7fff001feff8 = 0x140468e47;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t448;
    *(uint8_t*)0x7fff001feff6 = t449;
    *(uint8_t*)0x7fff001feff5 = t450;
    *(uint8_t*)0x7fff001feff4 = t451;
    *(uint8_t*)0x7fff001feff3 = t452;
    *(uint8_t*)0x7fff001feff2 = t453;
    *(uint8_t*)0x7fff001feff1 = t454;
    *(uint64_t*)0x7fff001feff0 = v7686;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t455;
    *(uint8_t*)0x7fff001fefee = t456;
    *(uint8_t*)0x7fff001fefed = t457;
    *(uint8_t*)0x7fff001fefec = t458;
    *(uint8_t*)0x7fff001fefeb = t459;
    *(uint8_t*)0x7fff001fefea = t460;
    *(uint8_t*)0x7fff001fefe9 = t461;
    *(uint64_t*)0x7fff001fefe8 = v7662;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t462;
    *(uint8_t*)0x7fff001fefe6 = t463;
    *(uint8_t*)0x7fff001fefe5 = t464;
    *(uint8_t*)0x7fff001fefe4 = t465;
    *(uint8_t*)0x7fff001fefe3 = t466;
    *(uint8_t*)0x7fff001fefe2 = t467;
    *(uint8_t*)0x7fff001fefe1 = t468;
    *(uint64_t*)0x7fff001fefe0 = v7684;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = t469;
    *(uint8_t*)0x7fff001fefde = t470;
    *(uint8_t*)0x7fff001fefdd = t471;
    *(uint8_t*)0x7fff001fefdc = t472;
    *(uint8_t*)0x7fff001fefdb = t473;
    *(uint8_t*)0x7fff001fefda = t474;
    *(uint8_t*)0x7fff001fefd9 = t475;
    *(uint64_t*)0x7fff001fefd8 = v7660;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t476;
    *(uint8_t*)0x7fff001fefd6 = t477;
    *(uint8_t*)0x7fff001fefd5 = t478;
    *(uint8_t*)0x7fff001fefd4 = t479;
    *(uint8_t*)0x7fff001fefd3 = t480;
    *(uint8_t*)0x7fff001fefd2 = t481;
    *(uint8_t*)0x7fff001fefd1 = t482;
    *(uint64_t*)0x7fff001fefd0 = v7670;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t483;
    *(uint8_t*)0x7fff001fefce = t484;
    *(uint8_t*)0x7fff001fefcd = t485;
    *(uint8_t*)0x7fff001fefcc = t486;
    *(uint8_t*)0x7fff001fefcb = t487;
    *(uint8_t*)0x7fff001fefca = t488;
    *(uint8_t*)0x7fff001fefc9 = t489;
    *(uint64_t*)0x7fff001fefc8 = v7702;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t490;
    *(uint8_t*)0x7fff001fefc6 = t491;
    *(uint8_t*)0x7fff001fefc5 = t492;
    *(uint8_t*)0x7fff001fefc4 = t493;
    *(uint8_t*)0x7fff001fefc3 = t494;
    *(uint8_t*)0x7fff001fefc2 = t495;
    *(uint8_t*)0x7fff001fefc1 = t496;
    *(uint64_t*)0x7fff001fefc0 = v7692;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t497;
    *(uint8_t*)0x7fff001fefbe = t498;
    *(uint8_t*)0x7fff001fefbd = t499;
    *(uint8_t*)0x7fff001fefbc = t500;
    *(uint8_t*)0x7fff001fefbb = t501;
    *(uint8_t*)0x7fff001fefba = t502;
    *(uint8_t*)0x7fff001fefb9 = t503;
    *(uint64_t*)0x7fff001fefb8 = v7700;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t504;
    *(uint8_t*)0x7fff001fef16 = t505;
    *(uint8_t*)0x7fff001fef15 = t506;
    *(uint8_t*)0x7fff001fef14 = t507;
    *(uint8_t*)0x7fff001fef13 = t508;
    *(uint8_t*)0x7fff001fef12 = t509;
    *(uint8_t*)0x7fff001fef11 = t510;
    *(uint64_t*)0x7fff001fef10 = v7706;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v7923;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t511;
    *(uint8_t*)0x7fff001feece = t512;
    *(uint8_t*)0x7fff001feecd = t513;
    *(uint8_t*)0x7fff001feecc = t514;
    *(uint8_t*)0x7fff001feecb = t515;
    *(uint8_t*)0x7fff001feeca = t516;
    *(uint8_t*)0x7fff001feec9 = t517;
    *(uint64_t*)0x7fff001feec8 = v7834;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t518;
    *(uint8_t*)0x7fff001feec6 = t519;
    *(uint8_t*)0x7fff001feec5 = t520;
    *(uint8_t*)0x7fff001feec4 = t521;
    *(uint8_t*)0x7fff001feec3 = t522;
    *(uint8_t*)0x7fff001feec2 = t523;
    *(uint8_t*)0x7fff001feec1 = t524;
    *(uint64_t*)0x7fff001feec0 = v7832;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = 0xc;
    *(uint8_t*)0x7fff001feebe = 0x3c;
    *(uint8_t*)0x7fff001feebd = 0xf7;
    *(uint8_t*)0x7fff001feebc = 0xb1;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x9b;
    *(uint8_t*)0x7fff001feeb9 = 0xd7;
    *(uint64_t*)0x7fff001feeb8 = v7851;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = 0x6e;
    *(uint8_t*)0x7fff001fee86 = 0xe;
    *(uint8_t*)0x7fff001fee85 = 0xf6;
    *(uint8_t*)0x7fff001fee84 = 0x51;
    *(uint8_t*)0x7fff001fee83 = 0x5c;
    *(uint8_t*)0x7fff001fee82 = 0x70;
    *(uint8_t*)0x7fff001fee81 = 0x10;
    *(uint64_t*)0x7fff001fee80 = v8085;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8122;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = 0x16;
    *(uint8_t*)0x7fff001fee76 = 0xe1;
    *(uint8_t*)0x7fff001fee75 = 0x72;
    *(uint8_t*)0x7fff001fee74 = 0x3a;
    *(uint8_t*)0x7fff001fee73 = 0xc;
    *(uint8_t*)0x7fff001fee72 = 0x47;
    *(uint8_t*)0x7fff001fee71 = 0x6b;
    *(uint64_t*)0x7fff001fee70 = v8135;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
