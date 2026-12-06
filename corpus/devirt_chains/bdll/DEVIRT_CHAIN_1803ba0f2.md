# Devirtualized pseudocode — chain bdll_1803ba0f2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ba0f2` |
| seed | `0xb137fae889b50797` |
| insns_emulated | `4390` |
| expected_insns | `1822` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x42d739e94c26fe79` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1751 |
| raw mem_writes | 6443 |
| stmts after lifting | 3404 |
| constant-only writes before fold | 2206 |
| constant-only writes after fold  | 2206 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 1405 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x147b018df2d3b29c
   rcx = 0x3f9383a5dca96691
   rdx = 0x4
   r12 = 0x0
   r13 = 0x321f26008c9f9817
   rsp = 0x7fff001fef48
   rip = 0x42d739e94c26fe7b
```

## CSE common sub-expressions

```
    t1 = (v3354 ^ v3341)
    t2 = zext<?>(v5736)
    t3 = zext<?>(v5739)
    t4 = (v5747 >> 0x1b)
    t5 = concat(0x0, ((v5767 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v5775)
    t7 = (v5784 << 0x1b)
    t8 = (v5740 | v5786)
    t9 = (v5800 >> 0x36)
   t10 = concat(0x0, ((v5821 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v5825)
   t12 = zext<?>(v5833)
   t13 = (v5842 & v5793)
   t14 = (v5834 << 0x36)
   t15 = (v5844 - v5851)
   t16 = (v5877 + v5870)
   t17 = (v7930 - v7938)
   t18 = (v7940 + v7922)
   t19 = (v7938 + v7928)
   t20 = (v8182 ^ v8178)
   t21 = (v8184 * v8178)
   t22 = (v8195 >> 0x3c)
   t23 = (v8204 >> 0x20)
   t24 = (v8206 >> (zext<64>(extract<7:0>(v8197)) & 0x3f))
   t25 = (v8213 ^ v8191)
   t26 = (v8232 * v8178)
   t27 = (v8245 ^ v8243)
   t28 = (v8247 * v8243)
   t29 = (v8258 >> 0x3c)
   t30 = (v8267 >> 0x20)
   t31 = (v8269 >> (zext<64>(extract<7:0>(v8260)) & 0x3f))
   t32 = (v8276 ^ v8254)
   t33 = (v8283 * v8243)
   t34 = (v8290 ^ v8239)
   t35 = (v8303 ^ v8301)
   t36 = (v8307 * v8301)
   t37 = (v8318 >> 0x3c)
   t38 = (v8327 >> 0x20)
   t39 = (v8329 >> (zext<64>(extract<7:0>(v8320)) & 0x3f))
   t40 = (v8343 ^ v8294)
   t41 = (v8336 ^ v8314)
   t42 = (v8352 * v8301)
   t43 = (v8359 ^ v8239)
   t44 = (v8370 ^ v8363)
   t45 = (v8372 | v8345)
   t46 = (v8388 ^ v8386)
   t47 = (v8390 * v8386)
   t48 = (v8401 >> 0x3c)
   t49 = (v8410 >> 0x20)
   t50 = (v8412 >> (zext<64>(extract<7:0>(v8403)) & 0x3f))
   t51 = (v8419 ^ v8397)
   t52 = (v8426 * v8386)
   t53 = (v8433 ^ v8239)
   t54 = (v8444 ^ v8437)
   t55 = (v8446 | v8379)
   t56 = concat(0x0, ((v8500 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v8506)
   t58 = (v8529 ^ v8527)
   t59 = (v8531 * v8527)
   t60 = (v8542 >> 0x3c)
   t61 = (v8551 >> 0x20)
   t62 = (v8553 >> (zext<64>(extract<7:0>(v8544)) & 0x3f))
   t63 = (v8560 ^ v8538)
   t64 = (v8567 * v8527)
   t65 = (v8574 ^ v8239)
   t66 = (v8596 - v8224)
   t67 = (v8598 - v8491)
   t68 = (v8614 + v8606)
   t69 = (v8616 * v8514)
   t70 = (v8491 + v8624)
   t71 = (v8628 + v8224)
   t72 = (v8649 - v8641)
   t73 = (v8733 - v8725)
   t74 = (v9147 - v8624)
   t75 = (v9179 + v9171)
   t76 = (v9189 + v8628)
   t77 = (v9221 + v9213)
   t78 = (v9763 - v9750)
   t79 = (v9779 + v9771)
   t80 = (v9793 + v9789)
   t81 = (v9738 * v9803)
   t82 = (v9809 - v9750)
   t83 = (v9817 - v9789)
   t84 = (v9825 * v8507)
   t85 = -(v9750)
   t86 = (v10074 - v9789)
   t87 = (v10082 - v9844)
   t88 = (v9795 + v10102)
   t89 = (v10320 - v10102)
   t90 = (v10354 - v9789)
   t91 = (v10362 - v9789)
   t92 = (v10370 - v9844)
   t93 = (v10378 - v9844)
   t94 = (v10510 * v10512)
   t95 = (v10512 - v10518)
   t96 = (v10518 + v10530)
   t97 = -(v10534)
   t98 = (v10530 + v10548)
   t99 = (v10514 - v10552)
  t100 = (v10560 - v10518)
  t101 = (v10518 * v10508)
  t102 = (v10580 * v10582)
  t103 = (v10552 + v10584)
  t104 = (v10576 - v10588)
  t105 = -(v10588)
  t106 = (v10568 - v10584)
  t107 = (v10548 + v10534)
  t108 = (v10632 + v10584)
  t109 = (v10911 + v10919)
  t110 = (v10911 - v10923)
  t111 = (v10935 + v10927)
  t112 = (v10919 * v10949)
  t113 = (v10951 + v10927)
  t114 = (v10955 - v10945)
  t115 = (v10971 * v10582)
  t116 = (v11091 - v10923)
  t117 = (v10927 + v11143)
  t118 = (v11154 + v10927)
  t119 = (v11099 - v10945)
  t120 = (v11166 - v10975)
  t121 = (v11150 - v10945)
  t122 = (v11186 - v10975)
  t123 = (v11158 - v10945)
  t124 = (v11210 - v10975)
  t125 = (v11236 + v10923)
  t126 = (v11244 + v10945)
  t127 = (v10973 - v11226)
  t128 = (v11252 + v11226)
  t129 = (v11412 * v11461)
  t130 = (v11477 - v11424)
  t131 = (v11499 - v11424)
  t132 = (v11507 - v11495)
  t133 = (v11523 * v8507)
  t134 = -(v11424)
  t135 = (v11537 - v11495)
  t136 = (v11545 - v11525)
  t137 = (v11573 - v11495)
  t138 = (v11581 - v11525)
  t139 = (v11613 - v11495)
  t140 = (v11621 - v11525)
  t141 = (v11653 + v11495)
  t142 = (v11515 - v11637)
  t143 = (v11661 + v11637)
  t144 = (v11900 * v11902)
  t145 = (v11916 - v11904)
  t146 = (v11960 - v11904)
  t147 = (v12024 - v11984)
  t148 = (v12016 + v11984)
  t149 = (v12133 - v12131)
  t150 = (v12143 + v12135)
  t151 = (v12145 * v11902)
  t152 = (v12159 - v12153)
  t153 = (v12177 - v12153)
  t154 = (v12205 + v12197)
  t155 = (v12223 + v12153)
  t156 = (v12247 + v12239)
  t157 = (v12332 * v11902)
  t158 = (v12322 - v12334)
  t159 = (v12346 + v12338)
  t160 = (v12369 + v12330)
  t161 = (v12397 + v12334)
  t162 = (v12429 + v12421)
  t163 = (v12431 + v9235)
  t164 = (v12665 * v12663)
  t165 = (v12671 >> 0x20)
  t166 = (v12680 >> 0x3c)
  t167 = (v12673 >> (zext<64>(extract<7:0>(v12682)) & 0x3f))
  t168 = (v12667 ^ v12689)
  t169 = (v12729 * v12663)
  t170 = (v12736 ^ v12503)
  t171 = (v12791 * v12740)
  t172 = (v12808 ^ v12793)
  t173 = zext<?>(v12819)
  t174 = (v12829 * v12740)
  t175 = (v12835 ^ v12831)
  t176 = (((v12863 | v12867) == 1) ? v12781 : v12853)
  t177 = (((~(v12884) & ~(v12888)) == 1) ? v12837 : v12880)
  t178 = (v12892 * v12740)
  t179 = (v12898 ^ v12503)
  t180 = (v12911 ^ v12894)
  t181 = (v12925 * v12740)
  t182 = (v12931 - v12927)
  t183 = extract<63:56>(v2059)
  t184 = extract<55:48>(v2059)
  t185 = extract<47:40>(v2059)
  t186 = extract<39:32>(v2059)
  t187 = extract<31:24>(v2059)
  t188 = extract<23:16>(v2059)
  t189 = extract<15:8>(v2059)
  t190 = extract<63:56>(v2050)
  t191 = extract<55:48>(v2050)
  t192 = extract<47:40>(v2050)
  t193 = extract<39:32>(v2050)
  t194 = extract<31:24>(v2050)
  t195 = extract<23:16>(v2050)
  t196 = extract<15:8>(v2050)
  t197 = extract<63:56>(v2056)
  t198 = extract<55:48>(v2056)
  t199 = extract<47:40>(v2056)
  t200 = extract<39:32>(v2056)
  t201 = extract<31:24>(v2056)
  t202 = extract<23:16>(v2056)
  t203 = extract<15:8>(v2056)
  t204 = extract<63:56>(v2048)
  t205 = extract<55:48>(v2048)
  t206 = extract<47:40>(v2048)
  t207 = extract<39:32>(v2048)
  t208 = extract<31:24>(v2048)
  t209 = extract<23:16>(v2048)
  t210 = extract<15:8>(v2048)
  t211 = extract<63:56>(v2049)
  t212 = extract<55:48>(v2049)
  t213 = extract<47:40>(v2049)
  t214 = extract<39:32>(v2049)
  t215 = extract<31:24>(v2049)
  t216 = extract<23:16>(v2049)
  t217 = extract<15:8>(v2049)
  t218 = extract<63:56>(v2055)
  t219 = extract<55:48>(v2055)
  t220 = extract<47:40>(v2055)
  t221 = extract<39:32>(v2055)
  t222 = extract<31:24>(v2055)
  t223 = extract<23:16>(v2055)
  t224 = extract<15:8>(v2055)
  t225 = extract<63:56>(v2054)
  t226 = extract<55:48>(v2054)
  t227 = extract<47:40>(v2054)
  t228 = extract<39:32>(v2054)
  t229 = extract<31:24>(v2054)
  t230 = extract<23:16>(v2054)
  t231 = extract<15:8>(v2054)
  t232 = extract<63:56>(v2051)
  t233 = extract<55:48>(v2051)
  t234 = extract<47:40>(v2051)
  t235 = extract<39:32>(v2051)
  t236 = extract<31:24>(v2051)
  t237 = extract<23:16>(v2051)
  t238 = extract<15:8>(v2051)
  t239 = extract<63:56>(v2247)
  t240 = extract<55:48>(v2247)
  t241 = extract<47:40>(v2247)
  t242 = extract<39:32>(v2247)
  t243 = extract<31:24>(v2247)
  t244 = extract<23:16>(v2247)
  t245 = extract<15:8>(v2247)
  t246 = extract<63:56>(v2058)
  t247 = extract<55:48>(v2058)
  t248 = extract<47:40>(v2058)
  t249 = extract<39:32>(v2058)
  t250 = extract<31:24>(v2058)
  t251 = extract<23:16>(v2058)
  t252 = extract<15:8>(v2058)
  t253 = extract<63:56>(v2053)
  t254 = extract<55:48>(v2053)
  t255 = extract<47:40>(v2053)
  t256 = extract<39:32>(v2053)
  t257 = extract<31:24>(v2053)
  t258 = extract<23:16>(v2053)
  t259 = extract<15:8>(v2053)
  t260 = extract<63:56>(v2057)
  t261 = extract<55:48>(v2057)
  t262 = extract<47:40>(v2057)
  t263 = extract<39:32>(v2057)
  t264 = extract<31:24>(v2057)
  t265 = extract<23:16>(v2057)
  t266 = extract<15:8>(v2057)
  t267 = extract<63:56>(v3276)
  t268 = extract<55:48>(v3276)
  t269 = extract<47:40>(v3276)
  t270 = extract<39:32>(v3276)
  t271 = extract<31:24>(v3276)
  t272 = extract<23:16>(v3276)
  t273 = extract<15:8>(v3276)
  t274 = extract<63:56>(v3289)
  t275 = extract<55:48>(v3289)
  t276 = extract<47:40>(v3289)
  t277 = extract<39:32>(v3289)
  t278 = extract<31:24>(v3289)
  t279 = extract<23:16>(v3289)
  t280 = extract<15:8>(v3289)
  t281 = extract<63:56>(v3302)
  t282 = extract<55:48>(v3302)
  t283 = extract<47:40>(v3302)
  t284 = extract<39:32>(v3302)
  t285 = extract<31:24>(v3302)
  t286 = extract<23:16>(v3302)
  t287 = extract<15:8>(v3302)
  t288 = extract<63:56>(v3315)
  t289 = extract<55:48>(v3315)
  t290 = extract<47:40>(v3315)
  t291 = extract<39:32>(v3315)
  t292 = extract<31:24>(v3315)
  t293 = extract<23:16>(v3315)
  t294 = extract<15:8>(v3315)
  t295 = extract<63:56>(v3328)
  t296 = extract<55:48>(v3328)
  t297 = extract<47:40>(v3328)
  t298 = extract<39:32>(v3328)
  t299 = extract<31:24>(v3328)
  t300 = extract<23:16>(v3328)
  t301 = extract<15:8>(v3328)
  t302 = extract<63:56>(v3619)
  t303 = extract<55:48>(v3619)
  t304 = extract<47:40>(v3619)
  t305 = extract<39:32>(v3619)
  t306 = extract<31:24>(v3619)
  t307 = extract<23:16>(v3619)
  t308 = extract<15:8>(v3619)
  t309 = extract<31:0>((0x8 + v5734))
  t310 = (v5736 & 0x7ffffff)
  t311 = (v5739 - 0x8)
  t312 = (extract<31:0>(v5751) + extract<31:0>(v5773))
  t313 = (v5775 & 0x7ffffff)
  t314 = (extract<31:0>(v5823) & extract<31:0>(v5773))
  t315 = (v5825 + extract<31:0>(v5802))
  t316 = extract<63:56>(v5893)
  t317 = extract<55:48>(v5893)
  t318 = extract<47:40>(v5893)
  t319 = extract<39:32>(v5893)
  t320 = extract<31:24>(v5893)
  t321 = extract<23:16>(v5893)
  t322 = extract<15:8>(v5893)
  t323 = extract<63:56>(v7958)
  t324 = extract<55:48>(v7958)
  t325 = extract<47:40>(v7958)
  t326 = extract<39:32>(v7958)
  t327 = extract<31:24>(v7958)
  t328 = extract<23:16>(v7958)
  t329 = extract<15:8>(v7958)
  t330 = (extract<31:0>(v8504) & 0x1)
  t331 = extract<63:56>(v8507)
  t332 = extract<55:48>(v8507)
  t333 = extract<47:40>(v8507)
  t334 = extract<39:32>(v8507)
  t335 = extract<31:24>(v8506)
  t336 = extract<23:16>(v8506)
  t337 = extract<15:8>(v8506)
  t338 = extract<63:56>(v8578)
  t339 = extract<55:48>(v8578)
  t340 = extract<47:40>(v8578)
  t341 = extract<39:32>(v8578)
  t342 = extract<31:24>(v8578)
  t343 = extract<23:16>(v8578)
  t344 = extract<15:8>(v8578)
  t345 = extract<63:56>(v8628)
  t346 = extract<55:48>(v8628)
  t347 = extract<47:40>(v8628)
  t348 = extract<39:32>(v8628)
  t349 = extract<31:24>(v8628)
  t350 = extract<23:16>(v8628)
  t351 = extract<15:8>(v8628)
  t352 = extract<63:56>(v9235)
  t353 = extract<55:48>(v9235)
  t354 = extract<47:40>(v9235)
  t355 = extract<39:32>(v9235)
  t356 = extract<31:24>(v9235)
  t357 = extract<23:16>(v9235)
  t358 = extract<15:8>(v9235)
  t359 = extract<63:56>(v9825)
  t360 = extract<55:48>(v9825)
  t361 = extract<47:40>(v9825)
  t362 = extract<39:32>(v9825)
  t363 = extract<31:24>(v9825)
  t364 = extract<23:16>(v9825)
  t365 = extract<15:8>(v9825)
  t366 = extract<63:56>(v10484)
  t367 = extract<55:48>(v10484)
  t368 = extract<47:40>(v10484)
  t369 = extract<39:32>(v10484)
  t370 = extract<31:24>(v10484)
  t371 = extract<23:16>(v10484)
  t372 = extract<15:8>(v10484)
  t373 = extract<63:56>(v10474)
  t374 = extract<55:48>(v10474)
  t375 = extract<47:40>(v10474)
  t376 = extract<39:32>(v10474)
  t377 = extract<31:24>(v10474)
  t378 = extract<23:16>(v10474)
  t379 = extract<15:8>(v10474)
  t380 = extract<63:56>(v10690)
  t381 = extract<55:48>(v10690)
  t382 = extract<47:40>(v10690)
  t383 = extract<39:32>(v10690)
  t384 = extract<31:24>(v10690)
  t385 = extract<23:16>(v10690)
  t386 = extract<15:8>(v10690)
  t387 = extract<63:56>(v11332)
  t388 = extract<55:48>(v11332)
  t389 = extract<47:40>(v11332)
  t390 = extract<39:32>(v11332)
  t391 = extract<31:24>(v11332)
  t392 = extract<23:16>(v11332)
  t393 = extract<15:8>(v11332)
  t394 = extract<63:56>(v11741)
  t395 = extract<55:48>(v11741)
  t396 = extract<47:40>(v11741)
  t397 = extract<39:32>(v11741)
  t398 = extract<31:24>(v11741)
  t399 = extract<23:16>(v11741)
  t400 = extract<15:8>(v11741)
  t401 = extract<63:56>(v12096)
  t402 = extract<55:48>(v12096)
  t403 = extract<47:40>(v12096)
  t404 = extract<39:32>(v12096)
  t405 = extract<31:24>(v12096)
  t406 = extract<23:16>(v12096)
  t407 = extract<15:8>(v12096)
  t408 = extract<63:56>(v12261)
  t409 = extract<55:48>(v12261)
  t410 = extract<47:40>(v12261)
  t411 = extract<39:32>(v12261)
  t412 = extract<31:24>(v12261)
  t413 = extract<23:16>(v12261)
  t414 = extract<15:8>(v12261)
  t415 = extract<63:56>(v12497)
  t416 = extract<55:48>(v12497)
  t417 = extract<47:40>(v12497)
  t418 = extract<39:32>(v12497)
  t419 = extract<31:24>(v12497)
  t420 = extract<23:16>(v12497)
  t421 = extract<15:8>(v12497)
  t422 = extract<63:56>(v12501)
  t423 = extract<55:48>(v12501)
  t424 = extract<47:40>(v12501)
  t425 = extract<39:32>(v12501)
  t426 = extract<31:24>(v12501)
  t427 = extract<23:16>(v12501)
  t428 = extract<15:8>(v12501)
  t429 = extract<63:56>(v12521)
  t430 = extract<55:48>(v12521)
  t431 = extract<47:40>(v12521)
  t432 = extract<39:32>(v12521)
  t433 = extract<31:24>(v12521)
  t434 = extract<23:16>(v12521)
  t435 = extract<15:8>(v12521)
  t436 = extract<63:56>(v12517)
  t437 = extract<55:48>(v12517)
  t438 = extract<47:40>(v12517)
  t439 = extract<39:32>(v12517)
  t440 = extract<31:24>(v12517)
  t441 = extract<23:16>(v12517)
  t442 = extract<15:8>(v12517)
  t443 = extract<63:56>(v12475)
  t444 = extract<55:48>(v12475)
  t445 = extract<47:40>(v12475)
  t446 = extract<39:32>(v12475)
  t447 = extract<31:24>(v12475)
  t448 = extract<23:16>(v12475)
  t449 = extract<15:8>(v12475)
  t450 = extract<63:56>(v12531)
  t451 = extract<55:48>(v12531)
  t452 = extract<47:40>(v12531)
  t453 = extract<39:32>(v12531)
  t454 = extract<31:24>(v12531)
  t455 = extract<23:16>(v12531)
  t456 = extract<15:8>(v12531)
  t457 = extract<63:56>(v12509)
  t458 = extract<55:48>(v12509)
  t459 = extract<47:40>(v12509)
  t460 = extract<39:32>(v12509)
  t461 = extract<31:24>(v12509)
  t462 = extract<23:16>(v12509)
  t463 = extract<15:8>(v12509)
  t464 = extract<63:56>(v12659)
  t465 = extract<55:48>(v12659)
  t466 = extract<47:40>(v12659)
  t467 = extract<39:32>(v12659)
  t468 = extract<31:24>(v12659)
  t469 = extract<23:16>(v12659)
  t470 = extract<15:8>(v12659)
  t471 = extract<31:0>(v12810)
  t472 = -(v12781)
  t473 = extract<63:56>(v12781)
  t474 = extract<55:48>(v12781)
  t475 = extract<47:40>(v12781)
  t476 = extract<39:32>(v12781)
  t477 = extract<31:24>(v12781)
  t478 = extract<23:16>(v12781)
  t479 = extract<15:8>(v12781)
  t480 = -(v12846)
  t481 = extract<63:56>(v12503)
  t482 = extract<55:48>(v12503)
  t483 = extract<47:40>(v12503)
  t484 = extract<39:32>(v12503)
  t485 = extract<31:24>(v12503)
  t486 = extract<23:16>(v12503)
  t487 = extract<15:8>(v12503)
  t488 = extract<7:0>(v12927)
  t489 = (0x2 * extract<7:0>(v12927))
  t490 = (0x3 * extract<7:0>(v12927))
  t491 = (0x4 * extract<7:0>(v12927))
  t492 = (0x5 * extract<7:0>(v12927))
  t493 = (0x6 * extract<7:0>(v12927))
  t494 = (0x7 * extract<7:0>(v12927))
  t495 = (0x8 * extract<7:0>(v12927))
  t496 = (0x9 * extract<7:0>(v12927))
  t497 = (0xa * extract<7:0>(v12927))
  t498 = (0xb * extract<7:0>(v12927))
  t499 = (0xc * extract<7:0>(v12927))
  t500 = (0xd * extract<7:0>(v12927))
  t501 = (0xe * extract<7:0>(v12927))
  t502 = (0xf * extract<7:0>(v12927))
  t503 = (0x10 * extract<7:0>(v12927))
  t504 = (0x11 * extract<7:0>(v12927))
  t505 = (0x12 * extract<7:0>(v12927))
  t506 = (0x13 * extract<7:0>(v12927))
  t507 = (0x14 * extract<7:0>(v12927))
  t508 = (0x15 * extract<7:0>(v12927))
  t509 = (0x16 * extract<7:0>(v12927))
  t510 = (0x17 * extract<7:0>(v12927))
  t511 = (0x18 * extract<7:0>(v12927))
  t512 = (0x19 * extract<7:0>(v12927))
  t513 = (0x1a * extract<7:0>(v12927))
  t514 = (0x1b * extract<7:0>(v12927))
  t515 = (0x1c * extract<7:0>(v12927))
  t516 = (0x1d * extract<7:0>(v12927))
  t517 = (0x1e * extract<7:0>(v12927))
  t518 = (0x1f * extract<7:0>(v12927))
  t519 = (0x20 * extract<7:0>(v12927))
  t520 = (0x21 * extract<7:0>(v12927))
  t521 = (0x22 * extract<7:0>(v12927))
  t522 = (0x23 * extract<7:0>(v12927))
  t523 = (0x24 * extract<7:0>(v12927))
  t524 = (0x25 * extract<7:0>(v12927))
  t525 = (0x26 * extract<7:0>(v12927))
  t526 = (0x27 * extract<7:0>(v12927))
  t527 = (0x28 * extract<7:0>(v12927))
  t528 = (0x29 * extract<7:0>(v12927))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18177630f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808c660f: mov rbp, rsp
    rbp = v2770;

    // 0x1808c6619: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x1808c6621: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x1808c6629: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1808c6662: mov rax, rsi
    rax = v2838;

    // 0x1808c6687: imul rsi, rax
    rsi = v2884;

    // 0x1808c669c: mov rax, r8
    rax = v2794;

    // 0x1808c669f: xor r8, rdi
    r8 = v2915;

    // 0x1808c66a6: mov rcx, r8
    rcx = v2926;

    // 0x1808c66ad: mov r9, r8
    r9 = v2926;

    // 0x1808c66cb: mov rdi, rax
    rdi = v2917;

    // 0x1808c66ce: xor rdi, rsi
    rdi = v2974;

    // 0x1808c66d5: mov rcx, rdi
    rcx = v2985;

    // 0x1808c66dc: mov r8, rdi
    r8 = v2985;

    // 0x1808c66f0: mov r10, r9
    r10 = v2970;

    // 0x1808c670a: mov r8, rax
    r8 = v2917;

    // 0x1808c6714: xor r8, rsi
    r8 = v3043;

    // 0x1808c671b: mov rcx, r8
    rcx = v3065;

    // 0x1808c6722: mov r9, r8
    r9 = v3065;

    // 0x1808c675a: mov r8, rax
    r8 = v2917;

    // 0x1808c675d: xor r8, rdi
    r8 = v3148;

    // 0x1808c6764: mov rcx, r8
    rcx = v3159;

    // 0x1808c676b: mov r9, r8
    r9 = v3159;

    // 0x1808c678c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1808c67b6: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1808c67c2: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1808c67ce: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808c67d7: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1808c67e3: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1808c67f2: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1808c6810: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x1808c6830: mov rsi, rax
    rsi = v3358;

    // 0x1808c6833: xor rsi, rdx
    rsi = v3360;

    // 0x1808c683a: mov rcx, rsi
    rcx = v3371;

    // 0x1808c6841: mov rdi, rsi
    rdi = v3371;

    // 0x1808c685c: mov r8, rax
    r8 = v3358;

    // 0x1808c685f: xor r8, rsi
    r8 = v3411;

    // 0x1808c6866: mov rcx, r8
    rcx = v3422;

    // 0x1808c686d: mov rdx, r8
    rdx = v3422;

    // 0x1808c6898: mov r9, rax
    r9 = v3358;

    // 0x1808c689b: xor r9, r8
    r9 = v3478;

    // 0x1808c68a2: mov rcx, r9
    rcx = v3489;

    // 0x1808c68a9: mov rdi, r9
    rdi = v3489;

    // 0x1808c68c7: mov r9, rax
    r9 = v3358;

    // 0x1808c68ca: xor r9, r8
    r9 = v3536;

    // 0x1808c68d1: mov rcx, r9
    rcx = v3547;

    // 0x1808c68d8: mov r10, r9
    r10 = v3547;

    // 0x1808c68df: shr r10, cl
    r10 = v3562;

    // 0x1808c6909: xor r14, rbx
    r14 = t1;

    // 0x1808c693e: mov rdx, rax
    rdx = v3358;

    // 0x1808c694c: mov rsi, rax
    rsi = v3358;

    // 0x1808c695b: mov r14, rsi
    r14 = v3697;

    // 0x1808c6976: mov rsi, rax
    rsi = v3358;

    // 0x1808c69ef: mov r14, rsi
    r14 = v3753;

    // 0x1808c6a26: imul r10, rax
    r10 = v4050;

    // 0x1808c6a31: mov rax, qword ptr [rbp - 0x10]
    rax = v2838;

    // 0x1808c6a35: imul rdi, rax
    rdi = v4064;

    // 0x1808c6a6f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2792;

    // 0x1808c6a7d: add r10, r11
    r10 = v4150;

    // 0x1808c6ac7: mov rdi, rcx
    rdi = v4140;

    // 0x1808c6af9: imul r10, rax
    r10 = v4286;

    // 0x1808c6b61: mov r11, rdx
    r11 = v4402;

    // 0x1808c6b64: xor r11, r15
    r11 = v4404;

    // 0x1808c6b6b: mov rcx, r11
    rcx = v4415;

    // 0x1808c6b72: mov r14, r11
    r14 = v4415;

    // 0x1808c6b89: mov r13, rdx
    r13 = v4402;

    // 0x1808c6b8c: xor r13, r12
    r13 = v4451;

    // 0x1808c6b93: mov rcx, r13
    rcx = v4462;

    // 0x1808c6b9a: mov r11, r13
    r11 = v4462;

    // 0x1808c6bbc: mov r12, rdx
    r12 = v4402;

    // 0x1808c6bbf: xor r12, r15
    r12 = v4513;

    // 0x1808c6bc6: mov rcx, r12
    rcx = v4524;

    // 0x1808c6bcd: mov r13, r12
    r13 = v4524;

    // 0x1808c6c08: mov r12, rdx
    r12 = v4402;

    // 0x1808c6c0b: xor r12, r15
    r12 = v4596;

    // 0x1808c6c12: mov rcx, r12
    rcx = v4607;

    // 0x1808c6c19: mov r13, r12
    r13 = v4607;

    // 0x1808c6c40: mov r11, rdx
    r11 = v4402;

    // 0x1808c6c47: mov r15, rdx
    r15 = v4402;

    // 0x1808c6cef: imul r9, rax
    r9 = v4379;

    // 0x1808c6cfa: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4172;

    // 0x1808c6d1e: mov rcx, rdx
    rcx = v4989;

    // 0x1808c6d21: mov r14, rdx
    r14 = v4989;

    // 0x1808c6d2a: mov rdx, rcx
    rdx = v5024;

    // 0x1808c6d57: mov r9, r14
    r9 = v5022;

    // 0x1808c6d8c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3753;

    // 0x1808c6d93: mov r15, rdx
    r15 = v5179;

    // 0x1808c6d96: xor r15, r10
    r15 = v5177;

    // 0x1808c6d9d: mov rcx, r15
    rcx = v5190;

    // 0x1808c6da4: mov r14, r15
    r14 = v5190;

    // 0x1808c6db8: mov r12, rdx
    r12 = v5179;

    // 0x1808c6dbb: xor r12, rax
    r12 = v5219;

    // 0x1808c6dc2: mov rcx, r12
    rcx = v5230;

    // 0x1808c6dc9: mov r9, r12
    r9 = v5230;

    // 0x1808c6dd0: shr r9, cl
    r9 = v5245;

    // 0x1808c6dfb: mov r14, rdx
    r14 = v5179;

    // 0x1808c6dfe: xor r14, rax
    r14 = v5297;

    // 0x1808c6e05: mov rcx, r14
    rcx = v5308;

    // 0x1808c6e0c: mov r15, r14
    r15 = v5308;

    // 0x1808c6e37: mov r15, rdx
    r15 = v5179;

    // 0x1808c6e3a: xor r15, rax
    r15 = v5364;

    // 0x1808c6e41: mov rcx, r15
    rcx = v5375;

    // 0x1808c6e48: mov r12, r15
    r12 = v5375;

    // 0x1808c6e73: mov rcx, r15
    rcx = v5438;

    // 0x1808c6eca: mov rax, qword ptr [rbp - 0x150]
    rax = v3697;

    // 0x1808c6eeb: mov rax, qword ptr [rbp - 0x148]
    rax = v3677;

    // 0x1808c6f20: or rax, qword ptr [rbp - 0x80]
    rax = v5708;

    // 0x1808c6f24: imul rax, rcx
    rax = v5442;

    // 0x1808c6f28: mov r9, rax
    r9 = v5728;

    // 0x1808c6f2b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3276;

    // 0x1808c6f32: lea eax, [rdx + 8]
    rax = t2;

    // 0x1808c6f35: and eax, 0x7ffffff
    rax = t3;

    // 0x1808c6f3a: mov rcx, rdx
    rcx = v5734;

    // 0x1808c6f3d: mov rdi, rdx
    rdi = v5734;

    // 0x1808c6f40: shr rcx, 0x1b
    rcx = t4;

    // 0x1808c6f49: setb dl
    rdx = t5;

    // 0x1808c6f4c: add ecx, edx
    rcx = t6;

    // 0x1808c6f4e: mov rsi, rcx
    rsi = v5776;

    // 0x1808c6f51: shl rsi, 0x1b
    rsi = t7;

    // 0x1808c6f55: or rax, rsi
    rax = t8;

    // 0x1808c6f58: mov rsi, rdi
    rsi = v5749;

    // 0x1808c6f5b: shr rsi, 0x36
    rsi = t9;

    // 0x1808c6f67: sete dil
    rdi = t10;

    // 0x1808c6f6b: and edi, edx
    rdi = t11;

    // 0x1808c6f6d: add edi, esi
    rdi = t12;

    // 0x1808c6f79: and rcx, rax
    rcx = t13;

    // 0x1808c6f86: shl rdi, 0x36
    rdi = t14;

    // 0x1808c6f8a: sub rcx, r9
    rcx = t15;

    // 0x1808c6f8d: add rcx, rdi
    rcx = t16;

    // 0x1808c6f90: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5885;

    // 0x1808c6faf: mov rax, r8
    rax = v5618;

    // 0x1808c6fbf: mov rsi, rax
    rsi = v5941;

    // 0x1808c6feb: mov rcx, r8
    rcx = v5618;

    // 0x1808c701b: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4402;

    // 0x1808c7022: mov r14, rcx
    r14 = v6099;

    // 0x1808c7045: mov rsi, rdx
    rsi = v6136;

    // 0x1808c7064: mov rax, rcx
    rax = v6099;

    // 0x1808c709f: mov rbx, rdx
    rbx = v6258;

    // 0x1808c70b3: mov rax, rcx
    rax = v6099;

    // 0x1808c70e1: mov r9, rsi
    r9 = v6380;

    // 0x1808c715b: mov rbx, qword ptr [rbp - 8]
    rbx = v6267;

    // 0x1808c71c7: mov rax, qword ptr [rbp - 0x18]
    rax = v6347;

    // 0x1808c7227: mov rsi, qword ptr [rbp - 8]
    rsi = v6577;

    // 0x1808c7298: mov r15, qword ptr [rbp - 0x170]
    r15 = v6700;

    // 0x1808c72e5: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6114;

    // 0x1808c72ef: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6187;

    // 0x1808c72f9: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6143;

    // 0x1808c7303: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6258;

    // 0x1808c732f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6380;

    // 0x1808c733a: mov r11, qword ptr [rbp - 0x18]
    r11 = v6347;

    // 0x1808c7342: mov r9, qword ptr [rbp - 0x50]
    r9 = v6327;

    // 0x1808c73de: or r12, r14
    r12 = v7574;

    // 0x1808c73f2: or rsi, r15
    rsi = v7597;

    // 0x1808c73ff: mov r9, rsi
    r9 = v7604;

    // 0x1808c7402: xor r9, r8
    r9 = v7611;

    // 0x1808c7409: mov rcx, r9
    rcx = v7622;

    // 0x1808c7410: mov rdi, r9
    rdi = v7622;

    // 0x1808c7424: mov r11, rsi
    r11 = v7604;

    // 0x1808c7427: xor r11, r10
    r11 = v7651;

    // 0x1808c742e: mov rcx, r11
    rcx = v7662;

    // 0x1808c7435: mov rbx, r11
    rbx = v7662;

    // 0x1808c7467: mov r10, rsi
    r10 = v7604;

    // 0x1808c746a: xor r10, r9
    r10 = v7729;

    // 0x1808c7471: mov rcx, r10
    rcx = v7740;

    // 0x1808c7478: mov r11, r10
    r11 = v7740;

    // 0x1808c74a6: xor rsi, r8
    rsi = v7803;

    // 0x1808c74ad: mov rcx, rsi
    rcx = v7812;

    // 0x1808c74b4: mov r10, rsi
    r10 = v7812;

    // 0x1808c74f3: imul rax, qword ptr [rbp - 0x178]
    rax = v6237;

    // 0x1808c74fb: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6081;

    // 0x1808c7502: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5851;

    // 0x1808c750c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5893;

    // 0x1808c7510: sub rdx, rcx
    rdx = t17;

    // 0x1808c7513: add rdx, rax
    rdx = t18;

    // 0x1808c7516: mov r13, rdx
    r13 = v7948;

    // 0x1808c7519: add rcx, rsi
    rcx = t19;

    // 0x1808c752a: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2796;

    // 0x1808c7534: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2855;

    // 0x1808c754b: mov r11, qword ptr [rbp - 0x98]
    r11 = v4095;

    // 0x1808c755c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2792;

    // 0x1808c7563: add rdx, rax
    rdx = v8027;

    // 0x1808c758f: mov rbx, qword ptr [rbp - 0x138]
    rbx = v2917;

    // 0x1808c7596: mov rdx, rbx
    rdx = v8085;

    // 0x1808c7599: xor rdx, rax
    rdx = v8083;

    // 0x1808c75a0: mov rcx, rdx
    rcx = v8096;

    // 0x1808c75a7: mov rsi, rdx
    rsi = v8096;

    // 0x1808c75e2: sub r15, rax
    r15 = v8168;

    // 0x1808c75ef: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3276;

    // 0x1808c75f6: mov rdi, r8
    rdi = v8180;

    // 0x1808c75f9: xor rdi, rsi
    rdi = t20;

    // 0x1808c75fc: imul rdi, rsi
    rdi = t21;

    // 0x1808c7600: mov rcx, rdi
    rcx = v8191;

    // 0x1808c7603: shr rcx, 0x3c
    rcx = t22;

    // 0x1808c7607: mov rdx, rdi
    rdx = v8191;

    // 0x1808c760a: shr rdx, 0x20
    rdx = t23;

    // 0x1808c760e: shr rdx, cl
    rdx = t24;

    // 0x1808c7611: imul r15, qword ptr [rbp - 0x80]
    r15 = v8170;

    // 0x1808c7616: add r15, rax
    r15 = v8220;

    // 0x1808c7619: xor rdx, rdi
    rdx = t25;

    // 0x1808c761c: imul rdx, rsi
    rdx = t26;

    // 0x1808c762a: mov rdi, r8
    rdi = v8180;

    // 0x1808c762d: xor rdi, rsi
    rdi = t27;

    // 0x1808c7630: imul rdi, rsi
    rdi = t28;

    // 0x1808c7634: mov rcx, rdi
    rcx = v8254;

    // 0x1808c7637: shr rcx, 0x3c
    rcx = t29;

    // 0x1808c763b: mov rax, rdi
    rax = v8254;

    // 0x1808c763e: shr rax, 0x20
    rax = t30;

    // 0x1808c7642: shr rax, cl
    rax = t31;

    // 0x1808c7645: xor rax, rdi
    rax = t32;

    // 0x1808c7648: imul rax, rsi
    rax = t33;

    // 0x1808c764c: xor rax, rdx
    rax = t34;

    // 0x1808c7659: mov rdi, r8
    rdi = v8180;

    // 0x1808c765c: mov r14, r8
    r14 = v8180;

    // 0x1808c765f: xor rdi, rsi
    rdi = t35;

    // 0x1808c7662: imul rdi, rsi
    rdi = t36;

    // 0x1808c7666: mov rcx, rdi
    rcx = v8314;

    // 0x1808c7669: shr rcx, 0x3c
    rcx = t37;

    // 0x1808c766d: mov r8, rdi
    r8 = v8314;

    // 0x1808c7670: shr r8, 0x20
    r8 = t38;

    // 0x1808c7674: shr r8, cl
    r8 = t39;

    // 0x1808c7681: xor rcx, rax
    rcx = t40;

    // 0x1808c7684: xor r8, rdi
    r8 = t41;

    // 0x1808c7687: imul r8, rsi
    r8 = t42;

    // 0x1808c768b: xor r8, rdx
    r8 = t43;

    // 0x1808c7698: xor rsi, r8
    rsi = t44;

    // 0x1808c769b: or rsi, rcx
    rsi = t45;

    // 0x1808c76a8: mov rdi, r14
    rdi = v8305;

    // 0x1808c76ab: xor rdi, rax
    rdi = t46;

    // 0x1808c76ae: imul rdi, rax
    rdi = t47;

    // 0x1808c76b2: mov rcx, rdi
    rcx = v8397;

    // 0x1808c76b5: shr rcx, 0x3c
    rcx = t48;

    // 0x1808c76b9: mov r8, rdi
    r8 = v8397;

    // 0x1808c76bc: shr r8, 0x20
    r8 = t49;

    // 0x1808c76c0: shr r8, cl
    r8 = t50;

    // 0x1808c76c3: xor r8, rdi
    r8 = t51;

    // 0x1808c76c6: imul r8, rax
    r8 = t52;

    // 0x1808c76ca: xor r8, rdx
    r8 = t53;

    // 0x1808c76d7: xor rcx, r8
    rcx = t54;

    // 0x1808c76de: mov r8, qword ptr [rbp - 0x10]
    r8 = v2838;

    // 0x1808c76fd: imul rax, rdi
    rax = v8470;

    // 0x1808c7701: or rcx, rsi
    rcx = t55;

    // 0x1808c7709: sete cl
    rcx = t56;

    // 0x1808c770c: and ecx, r8d
    rcx = t57;

    // 0x1808c770f: mov r8, rcx
    r8 = v8507;

    // 0x1808c7720: mov rdi, r14
    rdi = v8305;

    // 0x1808c7723: xor rdi, rsi
    rdi = t58;

    // 0x1808c7726: imul rdi, rsi
    rdi = t59;

    // 0x1808c772a: mov rcx, rdi
    rcx = v8538;

    // 0x1808c772d: shr rcx, 0x3c
    rcx = t60;

    // 0x1808c7731: mov r14, rdi
    r14 = v8538;

    // 0x1808c7734: shr r14, 0x20
    r14 = t61;

    // 0x1808c7738: shr r14, cl
    r14 = t62;

    // 0x1808c773b: xor r14, rdi
    r14 = t63;

    // 0x1808c773e: imul r14, rsi
    r14 = t64;

    // 0x1808c7742: xor r14, rdx
    r14 = t65;

    // 0x1808c774c: mov rcx, r14
    rcx = v8578;

    // 0x1808c774f: sub rcx, r15
    rcx = t66;

    // 0x1808c7752: sub rcx, rax
    rcx = t67;

    // 0x1808c775f: add rdx, rcx
    rdx = t68;

    // 0x1808c7762: imul rdx, r8
    rdx = t69;

    // 0x1808c7766: lea rcx, [rax + rdx]
    rcx = t70;

    // 0x1808c776e: add rcx, r15
    rcx = t71;

    // 0x1808c777b: sub rdi, rcx
    rdi = t72;

    // 0x1808c7781: mov rsi, r11
    rsi = v8010;

    // 0x1808c779a: or r8, r11
    r8 = v8677;

    // 0x1808c77a5: add rcx, rdi
    rcx = v8641;

    // 0x1808c77b2: sub r9, rcx
    r9 = t73;

    // 0x1808c77bf: mov r10, rbx
    r10 = v8085;

    // 0x1808c77c2: xor r10, r11
    r10 = v8743;

    // 0x1808c77c9: mov rcx, r10
    rcx = v8754;

    // 0x1808c77d0: mov r8, r10
    r8 = v8754;

    // 0x1808c77e7: mov r12, rbx
    r12 = v8085;

    // 0x1808c77ea: xor r12, r14
    r12 = v8790;

    // 0x1808c77f1: mov rcx, r12
    rcx = v8801;

    // 0x1808c77f8: mov r10, r12
    r10 = v8801;

    // 0x1808c781a: mov r14, rbx
    r14 = v8085;

    // 0x1808c781d: xor r14, r11
    r14 = v8852;

    // 0x1808c7824: mov rcx, r14
    rcx = v8863;

    // 0x1808c782b: mov r12, r14
    r12 = v8863;

    // 0x1808c7859: mov r11, qword ptr [rbp - 0x38]
    r11 = v4960;

    // 0x1808c787d: mov r14, rbx
    r14 = v8085;

    // 0x1808c7880: xor r14, r8
    r14 = v8963;

    // 0x1808c7887: mov rcx, r14
    rcx = v8974;

    // 0x1808c788e: mov r12, r14
    r12 = v8974;

    // 0x1808c78b2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7958;

    // 0x1808c78ca: mov r8, rsi
    r8 = v9048;

    // 0x1808c78db: mov r12, rbx
    r12 = v8085;

    // 0x1808c78de: xor r12, r14
    r12 = v9068;

    // 0x1808c78e5: mov rcx, r12
    rcx = v9079;

    // 0x1808c78ec: mov rsi, r12
    rsi = v9079;

    // 0x1808c78f3: shr rsi, cl
    rsi = v9094;

    // 0x1808c7907: mov rcx, rsi
    rcx = v9119;

    // 0x1808c7910: sub rcx, rdx
    rcx = t74;

    // 0x1808c7913: sub rcx, rdi
    rcx = v9155;

    // 0x1808c7916: sub rcx, r9
    rcx = v9163;

    // 0x1808c7923: add rax, rcx
    rax = t75;

    // 0x1808c792d: add r15, qword ptr [rbp - 0x18]
    r15 = t76;

    // 0x1808c7931: add r15, rdi
    r15 = v9197;

    // 0x1808c7934: add r15, r9
    r15 = v9205;

    // 0x1808c7941: add rcx, r15
    rcx = t77;

    // 0x1808c7948: add rcx, rax
    rcx = v9223;

    // 0x1808c7993: mov rax, r9
    rax = v9341;

    // 0x1808c799a: or rcx, rax
    rcx = v9351;

    // 0x1808c79e0: or rcx, rax
    rcx = v9456;

    // 0x1808c79e3: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4172;

    // 0x1808c7a26: mov r14, r10
    r14 = v9562;

    // 0x1808c7a2d: or rdi, r14
    rdi = v9572;

    // 0x1808c7a30: mov r8, qword ptr [rbp - 0x188]
    r8 = v5024;

    // 0x1808c7a6f: or rdi, r10
    rdi = v9677;

    // 0x1808c7a72: sub rdi, rcx
    rdi = v9691;

    // 0x1808c7a7a: add rdi, rcx
    rdi = v9472;

    // 0x1808c7a7d: mov rax, qword ptr [rbp - 0x80]
    rax = v4037;

    // 0x1808c7a81: or rax, qword ptr [rbp - 0x88]
    rax = v9718;

    // 0x1808c7a8c: mov r8, qword ptr [rbp - 0x60]
    r8 = v3289;

    // 0x1808c7a90: mov r14, r8
    r14 = v9738;

    // 0x1808c7a93: sub r14, rdi
    r14 = v9740;

    // 0x1808c7a96: imul r14, rax
    r14 = v9742;

    // 0x1808c7aab: sub rax, rdi
    rax = v9756;

    // 0x1808c7aae: sub rax, r14
    rax = t78;

    // 0x1808c7abb: add r10, rax
    r10 = t79;

    // 0x1808c7abe: imul r10, qword ptr [rbp - 8]
    r10 = v9781;

    // 0x1808c7ac3: lea r9, [rdi + r14]
    r9 = v9750;

    // 0x1808c7ac7: add r9, r10
    r9 = t80;

    // 0x1808c7ad4: imul r8, rsi
    r8 = t81;

    // 0x1808c7ad8: sub r8, rdi
    r8 = v9805;

    // 0x1808c7adb: sub r8, r14
    r8 = t82;

    // 0x1808c7ade: sub r8, r10
    r8 = t83;

    // 0x1808c7ae5: imul r8, qword ptr [rbp - 0x28]
    r8 = t84;

    // 0x1808c7aea: mov r11, r13
    r11 = v9040;

    // 0x1808c7b19: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8064;

    // 0x1808c7b1d: mov r12, qword ptr [rbp - 0x90]
    r12 = v8035;

    // 0x1808c7b2c: mov r13, rdx
    r13 = v9939;

    // 0x1808c7b33: or rbx, r13
    rbx = v9949;

    // 0x1808c7b6f: sub rbx, rdi
    rbx = v10051;

    // 0x1808c7b72: add rbx, rax
    rbx = v10042;

    // 0x1808c7b75: sub rbx, r14
    rbx = t85;

    // 0x1808c7b78: sub rbx, r10
    rbx = t86;

    // 0x1808c7b7b: sub rbx, r8
    rbx = t87;

    // 0x1808c7b83: lea r12, [r8 + rbx]
    r12 = v9844;

    // 0x1808c7b87: add r9, r12
    r9 = t88;

    // 0x1808c7b8a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5618;

    // 0x1808c7bc3: mov r15, rcx
    r15 = v10201;

    // 0x1808c7bca: or rdx, r15
    rdx = v10211;

    // 0x1808c7bcd: mov rsi, qword ptr [rbp - 0x180]
    rsi = v5941;

    // 0x1808c7c0d: or rdx, rax
    rdx = v10297;

    // 0x1808c7c10: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9825;

    // 0x1808c7c14: sub rcx, r12
    rcx = t89;

    // 0x1808c7c17: mov rax, rdx
    rax = v10313;

    // 0x1808c7c28: sub rax, rdi
    rax = v10330;

    // 0x1808c7c2b: sub rdx, rdi
    rdx = v10334;

    // 0x1808c7c2e: sub rax, r14
    rax = t85;

    // 0x1808c7c31: sub rdx, r14
    rdx = t85;

    // 0x1808c7c34: sub rax, r10
    rax = t90;

    // 0x1808c7c37: sub rdx, r10
    rdx = t91;

    // 0x1808c7c3a: sub rax, r8
    rax = t92;

    // 0x1808c7c3d: sub rdx, r8
    rdx = t93;

    // 0x1808c7c40: sub rax, rbx
    rax = v10386;

    // 0x1808c7c43: sub rdx, rbx
    rdx = v10394;

    // 0x1808c7c4b: add r9, rax
    r9 = v10104;

    // 0x1808c7c4e: sub rcx, rax
    rcx = v10322;

    // 0x1808c7c51: sub rdx, rax
    rdx = v10410;

    // 0x1808c7c54: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8937;

    // 0x1808c7c5c: add r9, rcx
    r9 = v10422;

    // 0x1808c7c5f: sub rdx, rcx
    rdx = v10438;

    // 0x1808c7c62: mov r14, qword ptr [rbp - 0x20]
    r14 = v9048;

    // 0x1808c7c6a: add rdx, r9
    rdx = v10452;

    // 0x1808c7c6d: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x1808c7c74: mov rax, qword ptr [rbp - 0x18]
    rax = v9235;

    // 0x1808c7c8f: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3302;

    // 0x1808c7c96: imul rax, rsi
    rax = t94;

    // 0x1808c7c9a: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v3619;

    // 0x1808c7ca1: sub rsi, r9
    rsi = t95;

    // 0x1808c7ca4: mov r13, qword ptr [rbp - 0x70]
    r13 = v9720;

    // 0x1808c7ca8: imul rsi, r13
    rsi = v10520;

    // 0x1808c7cac: lea rdx, [r9 + rsi]
    rdx = t96;

    // 0x1808c7cb0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9040;

    // 0x1808c7cb4: sub rcx, rdx
    rcx = t97;

    // 0x1808c7cb7: mov r15, qword ptr [rbp - 8]
    r15 = v8478;

    // 0x1808c7cbb: imul rcx, r15
    rcx = v10538;

    // 0x1808c7cbf: add rsi, rcx
    rsi = t98;

    // 0x1808c7cc2: sub rax, rsi
    rax = t99;

    // 0x1808c7cc5: sub rax, r9
    rax = t100;

    // 0x1808c7cc8: imul r9, rdi
    r9 = t101;

    // 0x1808c7ccc: mov rdi, rax
    rdi = v10568;

    // 0x1808c7ccf: mov r10, qword ptr [rbp - 0x28]
    r10 = v8507;

    // 0x1808c7cd3: imul rdi, r10
    rdi = t102;

    // 0x1808c7cd7: add rsi, rdi
    rsi = t103;

    // 0x1808c7cda: sub r9, rsi
    r9 = t104;

    // 0x1808c7cdd: neg rsi
    rsi = t105;

    // 0x1808c7ce5: sub rax, rdi
    rax = t106;

    // 0x1808c7ce8: sub rax, rsi
    rax = v10616;

    // 0x1808c7ceb: add rcx, rdx
    rcx = t107;

    // 0x1808c7cee: add rcx, rdi
    rcx = t108;

    // 0x1808c7cf5: mov rdx, r9
    rdx = v10596;

    // 0x1808c7cf8: sub rdx, rax
    rdx = v10652;

    // 0x1808c7cfb: sub rdx, rsi
    rdx = v10654;

    // 0x1808c7cfe: add rcx, rsi
    rcx = v10640;

    // 0x1808c7d01: add rcx, rax
    rcx = v10670;

    // 0x1808c7d08: add rcx, rdx
    rcx = v10678;

    // 0x1808c7d10: mov rax, qword ptr [rbp - 0xf0]
    rax = v3753;

    // 0x1808c7d29: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3697;

    // 0x1808c7d32: mov rcx, rdx
    rcx = v10741;

    // 0x1808c7d39: or rsi, rcx
    rsi = v10715;

    // 0x1808c7d60: or rsi, rcx
    rsi = v10805;

    // 0x1808c7d63: mov rdx, qword ptr [rbp - 0x190]
    rdx = v5582;

    // 0x1808c7d6e: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v5554;

    // 0x1808c7d75: or rcx, rdx
    rcx = v10828;

    // 0x1808c7d7b: mov rax, qword ptr [rbp - 0x198]
    rax = v5622;

    // 0x1808c7d86: or rcx, rax
    rcx = v10837;

    // 0x1808c7d89: mov rax, qword ptr [rbp - 0xa0]
    rax = v7327;

    // 0x1808c7d90: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7386;

    // 0x1808c7da1: mov r14, rsi
    r14 = v10812;

    // 0x1808c7daa: mov r9, rsi
    r9 = v10812;

    // 0x1808c7dad: mov r12, qword ptr [rbp - 0x58]
    r12 = v5708;

    // 0x1808c7db1: imul rcx, r12
    rcx = v10893;

    // 0x1808c7db5: mov rdx, r14
    rdx = v10885;

    // 0x1808c7dbb: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3315;

    // 0x1808c7dc2: lea rax, [rdx + r8]
    rax = t109;

    // 0x1808c7dc6: imul rax, r13
    rax = v10921;

    // 0x1808c7dca: sub rdx, rax
    rdx = t110;

    // 0x1808c7dcd: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3276;

    // 0x1808c7dd4: add rdi, rdx
    rdi = t111;

    // 0x1808c7dd7: imul rdi, r15
    rdi = v10937;

    // 0x1808c7de5: imul r8, rsi
    r8 = t112;

    // 0x1808c7de9: add r8, rdx
    r8 = t113;

    // 0x1808c7dec: sub r8, rdi
    r8 = t114;

    // 0x1808c7def: mov rsi, r8
    rsi = v10963;

    // 0x1808c7df2: mov r15, r8
    r15 = v10963;

    // 0x1808c7df5: imul rsi, r10
    rsi = t115;

    // 0x1808c7e03: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7476;

    // 0x1808c7e0d: mov r10, r13
    r10 = v10998;

    // 0x1808c7e14: or rbx, r10
    rbx = v10876;

    // 0x1808c7e3b: add rbx, r8
    rbx = v11062;

    // 0x1808c7e3e: mov r11, rbx
    r11 = v11081;

    // 0x1808c7e44: sub r11, rax
    r11 = t116;

    // 0x1808c7e47: mov r10, qword ptr [rbp - 0xb8]
    r10 = v7494;

    // 0x1808c7e52: mov r8, qword ptr [rbp - 0xc8]
    r8 = v7414;

    // 0x1808c7e59: or r8, r10
    r8 = v11116;

    // 0x1808c7e75: or r10, r8
    r10 = v11127;

    // 0x1808c7e78: lea r13, [rdx + r10]
    r13 = t117;

    // 0x1808c7e8a: add r10, rdx
    r10 = t118;

    // 0x1808c7e8d: sub r11, rdi
    r11 = t119;

    // 0x1808c7e90: sub r11, rsi
    r11 = t120;

    // 0x1808c7e98: sub r13, rdi
    r13 = t121;

    // 0x1808c7e9b: sub r13, rsi
    r13 = t122;

    // 0x1808c7e9e: sub r13, r11
    r13 = v11194;

    // 0x1808c7ea1: sub r10, rdi
    r10 = t123;

    // 0x1808c7ea4: sub r10, rsi
    r10 = t124;

    // 0x1808c7ea7: lea rdx, [rsi + r11]
    rdx = v10975;

    // 0x1808c7eab: sub r10, r11
    r10 = v11218;

    // 0x1808c7eb1: add rcx, rax
    rcx = t125;

    // 0x1808c7eb4: add rcx, rdi
    rcx = t126;

    // 0x1808c7eb7: sub r15, rdx
    r15 = t127;

    // 0x1808c7eba: add rcx, rdx
    rcx = t128;

    // 0x1808c7ebd: mov r11, qword ptr [rbp - 0x40]
    r11 = v8690;

    // 0x1808c7ec5: sub r15, r13
    r15 = v11260;

    // 0x1808c7ec8: sub r10, r13
    r10 = v11228;

    // 0x1808c7ecb: add rcx, r13
    rcx = v11268;

    // 0x1808c7ed3: sub r10, r15
    r10 = v11290;

    // 0x1808c7ed6: add rcx, r15
    rcx = v11298;

    // 0x1808c7ed9: mov r13, qword ptr [rbp - 0x20]
    r13 = v9048;

    // 0x1808c7ee1: add rcx, r10
    rcx = v11318;

    // 0x1808c7ee4: mov rax, qword ptr [rbp - 0xf8]
    rax = v2673;

    // 0x1808c7ef2: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2796;

    // 0x1808c7f01: mov rax, qword ptr [rbp - 0x78]
    rax = v9040;

    // 0x1808c7f05: mov rdx, rax
    rdx = v11372;

    // 0x1808c7f0b: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4172;

    // 0x1808c7f15: sub r10, rdx
    r10 = v11385;

    // 0x1808c7f1c: add r10, rdx
    r10 = v11376;

    // 0x1808c7f1f: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v3328;

    // 0x1808c7f26: mov rdx, r9
    rdx = v11412;

    // 0x1808c7f29: sub rdx, r10
    rdx = v11414;

    // 0x1808c7f2c: imul rdx, qword ptr [rbp - 0x70]
    rdx = v11416;

    // 0x1808c7f31: mov rcx, rsi
    rcx = v11353;

    // 0x1808c7f3d: mov r8, qword ptr [rbp - 0x130]
    r8 = v5618;

    // 0x1808c7f51: imul r9, rsi
    r9 = t129;

    // 0x1808c7f55: mov rcx, r8
    rcx = v11454;

    // 0x1808c7f58: mov r15, r8
    r15 = v11454;

    // 0x1808c7f5f: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3341;

    // 0x1808c7f66: sub r8, r10
    r8 = v11475;

    // 0x1808c7f69: sub r8, rdx
    r8 = t130;

    // 0x1808c7f6c: mov r12, qword ptr [rbp - 8]
    r12 = v8478;

    // 0x1808c7f70: imul r8, r12
    r8 = v11485;

    // 0x1808c7f74: sub r9, r10
    r9 = v11463;

    // 0x1808c7f77: sub r9, rdx
    r9 = t131;

    // 0x1808c7f7a: sub r9, r8
    r9 = t132;

    // 0x1808c7f7d: mov rsi, r9
    rsi = v11515;

    // 0x1808c7f80: imul rsi, qword ptr [rbp - 0x28]
    rsi = t133;

    // 0x1808c7f85: sub rax, r10
    rax = v11445;

    // 0x1808c7f88: sub rax, rdx
    rax = t134;

    // 0x1808c7f8b: sub rax, r8
    rax = t135;

    // 0x1808c7f8e: sub rax, rsi
    rax = t136;

    // 0x1808c7f96: sub rcx, r10
    rcx = v11467;

    // 0x1808c7f99: sub rcx, rdx
    rcx = t134;

    // 0x1808c7f9c: sub rcx, r8
    rcx = t137;

    // 0x1808c7f9f: sub rcx, rsi
    rcx = t138;

    // 0x1808c7fa2: sub rcx, rax
    rcx = v11589;

    // 0x1808c7fa5: sub r15, r10
    r15 = v11471;

    // 0x1808c7fa8: sub r15, rdx
    r15 = t134;

    // 0x1808c7fab: sub r15, r8
    r15 = t139;

    // 0x1808c7fae: sub r15, rsi
    r15 = t140;

    // 0x1808c7fb1: add rsi, rax
    rsi = v11525;

    // 0x1808c7fb4: sub r15, rax
    r15 = v11629;

    // 0x1808c7fb7: add rdx, r10
    rdx = v11424;

    // 0x1808c7fba: add rdx, r8
    rdx = t141;

    // 0x1808c7fbd: sub r9, rsi
    r9 = t142;

    // 0x1808c7fc0: add rdx, rsi
    rdx = t143;

    // 0x1808c7fc7: mov rax, r11
    rax = v11276;

    // 0x1808c7fca: sub r9, rcx
    r9 = v11669;

    // 0x1808c7fcd: sub r15, rcx
    r15 = v11645;

    // 0x1808c7fd0: add rdx, rcx
    rdx = v11677;

    // 0x1808c7fd3: mov r11, qword ptr [rbp - 0x38]
    r11 = v8937;

    // 0x1808c7fdb: sub r15, r9
    r15 = v11699;

    // 0x1808c7fde: add rdx, r9
    rdx = v11707;

    // 0x1808c7fe5: add rdx, r15
    rdx = v11729;

    // 0x1808c7fe8: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2673;

    // 0x1808c8000: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3753;

    // 0x1808c800b: mov r9, qword ptr [rbp - 0x60]
    r9 = v10901;

    // 0x1808c8012: imul rcx, qword ptr [rbp - 0x58]
    rcx = v11772;

    // 0x1808c801a: mov r10, qword ptr [rbp - 0x138]
    r10 = v2917;

    // 0x1808c8021: add r10, r14
    r10 = v11784;

    // 0x1808c8024: mov rsi, r10
    rsi = v11794;

    // 0x1808c802f: add rdx, r14
    rdx = v11784;

    // 0x1808c8032: sub rdx, rsi
    rdx = v11808;

    // 0x1808c8035: mov r13, qword ptr [rbp - 0x80]
    r13 = v4037;

    // 0x1808c803d: sub r10, rsi
    r10 = v11794;

    // 0x1808c8040: sub r10, rdx
    r10 = v11830;

    // 0x1808c8046: sub rbx, rsi
    rbx = v11846;

    // 0x1808c8049: mov r8, qword ptr [rbp - 0x68]
    r8 = v8064;

    // 0x1808c804d: add r8, r14
    r8 = v11862;

    // 0x1808c8050: sub r8, rsi
    r8 = v11864;

    // 0x1808c8053: sub r8, rdx
    r8 = v11872;

    // 0x1808c8056: imul r8, r12
    r8 = v11880;

    // 0x1808c805d: mov rdi, r10
    rdi = v11892;

    // 0x1808c8060: mov r12, qword ptr [rbp - 0x28]
    r12 = v8507;

    // 0x1808c8064: imul rdi, r12
    rdi = t144;

    // 0x1808c8068: sub rbx, rdx
    rbx = v11854;

    // 0x1808c806e: sub rbx, rdi
    rbx = t145;

    // 0x1808c8076: add r14, qword ptr [rbp - 0x140]
    r14 = v4402;

    // 0x1808c807d: sub r14, rsi
    r14 = v11936;

    // 0x1808c8080: sub r14, rdx
    r14 = v11944;

    // 0x1808c8086: sub r14, rdi
    r14 = t146;

    // 0x1808c8089: sub r14, rbx
    r14 = v11968;

    // 0x1808c808c: add rbx, rdi
    rbx = v11904;

    // 0x1808c8092: add rcx, rsi
    rcx = v11804;

    // 0x1808c8095: add rcx, rdx
    rcx = v11826;

    // 0x1808c8098: add rcx, r8
    rcx = v11888;

    // 0x1808c809b: mov rdx, r10
    rdx = v11892;

    // 0x1808c809e: sub rdx, rbx
    rdx = t147;

    // 0x1808c80a1: add rcx, rbx
    rcx = t148;

    // 0x1808c80a8: sub rdx, rax
    rdx = v12026;

    // 0x1808c80ab: sub r14, rax
    r14 = v11976;

    // 0x1808c80ae: add rcx, rax
    rcx = v12034;

    // 0x1808c80b5: sub r14, rdx
    r14 = v12054;

    // 0x1808c80b8: add rcx, rdx
    rcx = v12062;

    // 0x1808c80bb: mov rbx, qword ptr [rbp - 0x20]
    rbx = v9048;

    // 0x1808c80c3: add rcx, r14
    rcx = v12082;

    // 0x1808c80d7: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8136;

    // 0x1808c80e1: imul rax, r13
    rax = v12119;

    // 0x1808c80e9: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8578;

    // 0x1808c80f0: sub rsi, rcx
    rsi = t149;

    // 0x1808c80fd: add rdx, rsi
    rdx = t150;

    // 0x1808c8100: imul rdx, r12
    rdx = t151;

    // 0x1808c8111: sub rdi, rdx
    rdi = t152;

    // 0x1808c8114: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9119;

    // 0x1808c8122: sub rsi, rdx
    rsi = t153;

    // 0x1808c8125: sub rsi, rdi
    rsi = v12189;

    // 0x1808c8132: add rcx, rsi
    rcx = t154;

    // 0x1808c813f: add r9, rdx
    r9 = t155;

    // 0x1808c8142: add r9, rdi
    r9 = v12231;

    // 0x1808c814f: add rax, r9
    rax = t156;

    // 0x1808c8156: add rax, rcx
    rax = v12249;

    // 0x1808c817c: add rax, rcx
    rax = v12286;

    // 0x1808c817f: imul rax, r13
    rax = v12288;

    // 0x1808c8193: imul rdx, qword ptr [rbp - 8]
    rdx = v12310;

    // 0x1808c81a9: imul rdi, r12
    rdi = t157;

    // 0x1808c81ad: sub rcx, rdi
    rcx = t158;

    // 0x1808c81ba: add r8, rcx
    r8 = t159;

    // 0x1808c81c2: mov r9, r11
    r9 = v11715;

    // 0x1808c81c5: or r9, rbx
    r9 = v12090;

    // 0x1808c81c8: sub rcx, r8
    rcx = v12338;

    // 0x1808c81cb: add rcx, rsi
    rcx = t160;

    // 0x1808c81dc: add rax, rdi
    rax = t161;

    // 0x1808c81df: add rax, r8
    rax = v12405;

    // 0x1808c81e2: add rax, rcx
    rax = v12413;

    // 0x1808c81ef: add rcx, rax
    rcx = t162;

    // 0x1808c81f2: add rcx, qword ptr [rbp - 0x18]
    rcx = t163;

    // 0x1808c81f6: mov r12, r15
    r12 = v11749;

    // 0x1808c8200: pop rbp
    rbp = v2057;

    // 0x1803c3766: mov rsp, r12
    rsp = v12447;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10474;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10690;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11332;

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
    r9 = v11741;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v12096;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d4e4: mov r14, r8
    r14 = v12481;

    // 0x18006d4e7: mov r12, rdx
    r12 = v12491;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v12489;

    // 0x18006d4f7: mov rdi, r9
    rdi = v12503;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t164;

    // 0x18006d4fe: mov r8, rdi
    r8 = v12667;

    // 0x18006d501: shr r8, 0x20
    r8 = t165;

    // 0x18006d505: mov rcx, rdi
    rcx = v12667;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t166;

    // 0x18006d50c: shr r8, cl
    r8 = t167;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v9922;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v12708;

    // 0x18006d52d: sub rcx, r15
    rcx = v12710;

    // 0x18006d539: xor rdi, r8
    rdi = t168;

    // 0x18006d53c: imul rdi, rdx
    rdi = t169;

    // 0x18006d540: xor rdi, r9
    rdi = t170;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v12706;

    // 0x18006d54f: sub rcx, r12
    rcx = v12760;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v12657;

    // 0x18006d55b: sub rax, r12
    rax = v12708;

    // 0x18006d568: imul rcx, rdi
    rcx = t171;

    // 0x18006d57b: xor r13, rcx
    r13 = t172;

    // 0x18006d57e: mov rbp, rax
    rbp = v12783;

    // 0x18006d581: mov ecx, r13d
    rcx = t173;

    // 0x18006d591: imul rcx, rdi
    rcx = t174;

    // 0x18006d59f: xor rdx, rcx
    rdx = t175;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v12837;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v12844;

    // 0x18006d5a8: add rbp, rax
    rbp = v12783;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t176;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t177;

    // 0x18006d5c8: imul rax, rdi
    rax = t178;

    // 0x18006d5db: xor rcx, r9
    rcx = t179;

    // 0x18006d5de: xor rcx, rax
    rcx = t180;

    // 0x18006d5eb: imul rax, rdi
    rax = t181;

    // 0x18006d5f6: sub r8, rax
    r8 = t182;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v12890;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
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
    *(uint8_t*)0x7fff001fee7f = t190;
    *(uint8_t*)0x7fff001fee7e = t191;
    *(uint8_t*)0x7fff001fee7d = t192;
    *(uint8_t*)0x7fff001fee7c = t193;
    *(uint8_t*)0x7fff001fee7b = t194;
    *(uint8_t*)0x7fff001fee7a = t195;
    *(uint8_t*)0x7fff001fee79 = t196;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t197;
    *(uint8_t*)0x7fff001fee26 = t198;
    *(uint8_t*)0x7fff001fee25 = t199;
    *(uint8_t*)0x7fff001fee24 = t200;
    *(uint8_t*)0x7fff001fee23 = t201;
    *(uint8_t*)0x7fff001fee22 = t202;
    *(uint8_t*)0x7fff001fee21 = t203;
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
    *(uint8_t*)0x7fff001feebf = t204;
    *(uint8_t*)0x7fff001feebe = t205;
    *(uint8_t*)0x7fff001feebd = t206;
    *(uint8_t*)0x7fff001feebc = t207;
    *(uint8_t*)0x7fff001feebb = t208;
    *(uint8_t*)0x7fff001feeba = t209;
    *(uint8_t*)0x7fff001feeb9 = t210;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t211;
    *(uint8_t*)0x7fff001feec6 = t212;
    *(uint8_t*)0x7fff001feec5 = t213;
    *(uint8_t*)0x7fff001feec4 = t214;
    *(uint8_t*)0x7fff001feec3 = t215;
    *(uint8_t*)0x7fff001feec2 = t216;
    *(uint8_t*)0x7fff001feec1 = t217;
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
    *(uint8_t*)0x7fff001feee7 = t218;
    *(uint8_t*)0x7fff001feee6 = t219;
    *(uint8_t*)0x7fff001feee5 = t220;
    *(uint8_t*)0x7fff001feee4 = t221;
    *(uint8_t*)0x7fff001feee3 = t222;
    *(uint8_t*)0x7fff001feee2 = t223;
    *(uint8_t*)0x7fff001feee1 = t224;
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
    *(uint8_t*)0x7fff001feeff = t225;
    *(uint8_t*)0x7fff001feefe = t226;
    *(uint8_t*)0x7fff001feefd = t227;
    *(uint8_t*)0x7fff001feefc = t228;
    *(uint8_t*)0x7fff001feefb = t229;
    *(uint8_t*)0x7fff001feefa = t230;
    *(uint8_t*)0x7fff001feef9 = t231;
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
    *(uint8_t*)0x7fff001fef0f = t232;
    *(uint8_t*)0x7fff001fef0e = t233;
    *(uint8_t*)0x7fff001fef0d = t234;
    *(uint8_t*)0x7fff001fef0c = t235;
    *(uint8_t*)0x7fff001fef0b = t236;
    *(uint8_t*)0x7fff001fef0a = t237;
    *(uint8_t*)0x7fff001fef09 = t238;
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
    *(uint8_t*)0x7fff001fef37 = t239;
    *(uint8_t*)0x7fff001fef36 = t240;
    *(uint8_t*)0x7fff001fef35 = t241;
    *(uint8_t*)0x7fff001fef34 = t242;
    *(uint8_t*)0x7fff001fef33 = t243;
    *(uint8_t*)0x7fff001fef32 = t244;
    *(uint8_t*)0x7fff001fef31 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef7f = t253;
    *(uint8_t*)0x7fff001fef7e = t254;
    *(uint8_t*)0x7fff001fef7d = t255;
    *(uint8_t*)0x7fff001fef7c = t256;
    *(uint8_t*)0x7fff001fef7b = t257;
    *(uint8_t*)0x7fff001fef7a = t258;
    *(uint8_t*)0x7fff001fef79 = t259;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t260;
    *(uint8_t*)0x7fff001fefbe = t261;
    *(uint8_t*)0x7fff001fefbd = t262;
    *(uint8_t*)0x7fff001fefbc = t263;
    *(uint8_t*)0x7fff001fefbb = t264;
    *(uint8_t*)0x7fff001fefba = t265;
    *(uint8_t*)0x7fff001fefb9 = t266;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ba109: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181776320: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181776331: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808c660e: push rbp
    *(uint8_t*)0x7fff001fee37 = t260;
    *(uint8_t*)0x7fff001fee36 = t261;
    *(uint8_t*)0x7fff001fee35 = t262;
    *(uint8_t*)0x7fff001fee34 = t263;
    *(uint8_t*)0x7fff001fee33 = t264;
    *(uint8_t*)0x7fff001fee32 = t265;
    *(uint8_t*)0x7fff001fee31 = t266;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808c6648: cmp r13, rax
    *(bytes<0>*)<sym> = 0xef7a1412891f415;

    // 0x1808c665b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xef7a1412891f416;

    // 0x1808c6665: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x1808c6673: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2855;

    // 0x1808c668e: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1808c670d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2917;

    // 0x1808c6736: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3032;

    // 0x1808c6789: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4e6a2697aea3d22a;

    // 0x1808c6790: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x81;
    *(uint8_t*)0x7fff001fecde = 0x61;
    *(uint8_t*)0x7fff001fecdd = 0x3e;
    *(uint8_t*)0x7fff001fecdc = 0xd2;
    *(uint8_t*)0x7fff001fecdb = 0xfb;
    *(uint8_t*)0x7fff001fecda = 0xd5;
    *(uint8_t*)0x7fff001fecd9 = 0x49;
    *(uint64_t*)0x7fff001fecd8 = v3216;

    // 0x1808c67a1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3233;

    // 0x1808c67bb: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x1;
    *(uint8_t*)0x7fff001fec63 = 0x7f;
    *(uint8_t*)0x7fff001fec62 = 0xff;
    *(uint8_t*)0x7fff001fec61 = 0xb6;
    *(uint64_t*)0x7fff001fec60 = v3257;

    // 0x1808c67c7: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t267;
    *(uint8_t*)0x7fff001fed5e = t268;
    *(uint8_t*)0x7fff001fed5d = t269;
    *(uint8_t*)0x7fff001fed5c = t270;
    *(uint8_t*)0x7fff001fed5b = t271;
    *(uint8_t*)0x7fff001fed5a = t272;
    *(uint8_t*)0x7fff001fed59 = t273;
    *(uint64_t*)0x7fff001fed58 = v3276;

    // 0x1808c67d3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t274;
    *(uint8_t*)0x7fff001fedd6 = t275;
    *(uint8_t*)0x7fff001fedd5 = t276;
    *(uint8_t*)0x7fff001fedd4 = t277;
    *(uint8_t*)0x7fff001fedd3 = t278;
    *(uint8_t*)0x7fff001fedd2 = t279;
    *(uint8_t*)0x7fff001fedd1 = t280;
    *(uint64_t*)0x7fff001fedd0 = v3289;

    // 0x1808c67dc: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t281;
    *(uint8_t*)0x7fff001fec86 = t282;
    *(uint8_t*)0x7fff001fec85 = t283;
    *(uint8_t*)0x7fff001fec84 = t284;
    *(uint8_t*)0x7fff001fec83 = t285;
    *(uint8_t*)0x7fff001fec82 = t286;
    *(uint8_t*)0x7fff001fec81 = t287;
    *(uint64_t*)0x7fff001fec80 = v3302;

    // 0x1808c67eb: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t288;
    *(uint8_t*)0x7fff001fec7e = t289;
    *(uint8_t*)0x7fff001fec7d = t290;
    *(uint8_t*)0x7fff001fec7c = t291;
    *(uint8_t*)0x7fff001fec7b = t292;
    *(uint8_t*)0x7fff001fec7a = t293;
    *(uint8_t*)0x7fff001fec79 = t294;
    *(uint64_t*)0x7fff001fec78 = v3315;

    // 0x1808c67fa: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t295;
    *(uint8_t*)0x7fff001fec6e = t296;
    *(uint8_t*)0x7fff001fec6d = t297;
    *(uint8_t*)0x7fff001fec6c = t298;
    *(uint8_t*)0x7fff001fec6b = t299;
    *(uint8_t*)0x7fff001fec6a = t300;
    *(uint8_t*)0x7fff001fec69 = t301;
    *(uint64_t*)0x7fff001fec68 = v3328;

    // 0x1808c6809: mov qword ptr [rbp - 0x1c0], rbx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x60;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x4;
    *(uint64_t*)0x7fff001fec70 = v3341;

    // 0x1808c690c: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = t302;
    *(uint8_t*)0x7fff001fec8e = t303;
    *(uint8_t*)0x7fff001fec8d = t304;
    *(uint8_t*)0x7fff001fec8c = t305;
    *(uint8_t*)0x7fff001fec8b = t306;
    *(uint8_t*)0x7fff001fec8a = t307;
    *(uint8_t*)0x7fff001fec89 = t308;
    *(uint64_t*)0x7fff001fec88 = v3619;

    // 0x1808c6945: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3677;

    // 0x1808c695e: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3697;

    // 0x1808c6968: mov dword ptr [rbp - 8], r8d
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1808c6970: mov dword ptr [rbp - 0x58], esi
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1808c698d: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1808c699f: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3753;

    // 0x1808c69a9: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1808c69b9: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x1808c69c6: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c69da: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c6a1e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4037;

    // 0x1808c6a45: cmp r13, r11
    *(bytes<0>*)<sym> = 0xf7d9cce35a708ccc;

    // 0x1808c6a8e: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4172;

    // 0x1808c6aa1: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0xb4;
    *(uint8_t*)0x7fff001fed56 = 0xa4;
    *(uint8_t*)0x7fff001fed55 = 0x18;
    *(uint8_t*)0x7fff001fed54 = 0x44;
    *(uint8_t*)0x7fff001fed53 = 0x52;
    *(uint8_t*)0x7fff001fed52 = 0xf9;
    *(uint8_t*)0x7fff001fed51 = 0xca;
    *(uint64_t*)0x7fff001fed50 = v2796;

    // 0x1808c6ae1: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4264;

    // 0x1808c6b0a: mov dword ptr [r11 + r10], r9d
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x10;
    *(uint32_t*)0x7fff001ff048 = 0x10;

    // 0x1808c6b4c: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4095;

    // 0x1808c6c65: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4402;

    // 0x1808c6c72: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c6c83: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1808c6c90: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c6ca3: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c6ceb: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4960;

    // 0x1808c6d0e: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1808c6d2d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5024;

    // 0x1808c6d39: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0xffc00008;

    // 0x1808c6d5e: cmp eax, r10d
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1808c6e92: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c6ea1: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c6ec0: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5554;

    // 0x1808c6ec7: cmp eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x1;

    // 0x1808c6ed4: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5582;

    // 0x1808c6edd: cmp eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c6ef5: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5622;

    // 0x1808c6f1c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5708;

    // 0x1808c6f32: lea eax, [rdx + 8]
    *(bytes<0>*)<sym> = t309;

    // 0x1808c6f35: and eax, 0x7ffffff
    *(bytes<0>*)<sym> = t310;

    // 0x1808c6f46: cmp eax, 8
    *(bytes<0>*)<sym> = t311;

    // 0x1808c6f4c: add ecx, edx
    *(bytes<0>*)<sym> = t312;

    // 0x1808c6f61: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t313;

    // 0x1808c6f6b: and edi, edx
    *(bytes<0>*)<sym> = t314;

    // 0x1808c6f6d: add edi, esi
    *(bytes<0>*)<sym> = t315;

    // 0x1808c6f7f: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v5851;

    // 0x1808c6f95: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t316;
    *(uint8_t*)0x7fff001fee16 = t317;
    *(uint8_t*)0x7fff001fee15 = t318;
    *(uint8_t*)0x7fff001fee14 = t319;
    *(uint8_t*)0x7fff001fee13 = t320;
    *(uint8_t*)0x7fff001fee12 = t321;
    *(uint8_t*)0x7fff001fee11 = t322;
    *(uint64_t*)0x7fff001fee10 = v5893;

    // 0x1808c6fb2: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5618;

    // 0x1808c6fc2: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5941;

    // 0x1808c6fce: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xe0000008;

    // 0x1808c6ff2: cmp edx, esi
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x1808c7014: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v6081;

    // 0x1808c7039: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v6114;

    // 0x1808c7057: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v6143;

    // 0x1808c706b: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v6187;

    // 0x1808c707b: mov dword ptr [rbp - 0x120], ebx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1808c7084: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xec;
    *(uint64_t*)0x7fff001fecb8 = v6237;

    // 0x1808c7097: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6267;

    // 0x1808c70a2: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v6258;

    // 0x1808c70ac: mov dword ptr [rbp - 0x11c], r10d
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x1808c70bb: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6327;

    // 0x1808c70cd: mov dword ptr [rbp - 0x114], esi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x1808c70e4: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v6380;

    // 0x1808c70f1: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x1808c70fd: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1808c7103: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6347;

    // 0x1808c711a: mov dword ptr [rbp - 0x104], edi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x1808c712c: mov dword ptr [rbp - 0x110], esi
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1808c7146: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c714c: mov dword ptr [rbp - 0x108], r13d
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1808c7162: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v6577;

    // 0x1808c7172: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6596;

    // 0x1808c717c: mov dword ptr [rbp - 0x100], r13d
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1808c7194: mov dword ptr [rbp - 0xfc], ecx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x1808c71a9: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1808c71ae: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c71b3: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6700;

    // 0x1808c71ce: mov dword ptr [rbp - 0x124], esi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x1808c71e6: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c71f9: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c721e: cmp dword ptr [rbp - 0x40], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c728c: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7295: cmp dword ptr [rbp - 0x40], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c72a2: cmp edx, dword ptr [rbp - 0xfc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c72ca: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c72dc: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7328: cmp dword ptr [rbp - 0x2c], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7350: cmp r11d, dword ptr [rbp - 0x124]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7357: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7327;

    // 0x1808c736a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7373: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7386;

    // 0x1808c7380: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7414;

    // 0x1808c738f: mov dword ptr [rbp - 0x2c], eax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x1808c7392: cmp ecx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c73a6: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7476;

    // 0x1808c73b1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7494;

    // 0x1808c73b8: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c73c4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7523;

    // 0x1808c751c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t323;
    *(uint8_t*)0x7fff001fee16 = t324;
    *(uint8_t*)0x7fff001fee15 = t325;
    *(uint8_t*)0x7fff001fee14 = t326;
    *(uint8_t*)0x7fff001fee13 = t327;
    *(uint8_t*)0x7fff001fee12 = t328;
    *(uint8_t*)0x7fff001fee11 = t329;
    *(uint64_t*)0x7fff001fee10 = v7958;

    // 0x1808c7566: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xfc;
    *(uint8_t*)0x7fff001feda6 = 0x5;
    *(uint8_t*)0x7fff001feda5 = 0x5;
    *(uint8_t*)0x7fff001feda4 = 0x87;
    *(uint8_t*)0x7fff001feda3 = 0x2a;
    *(uint8_t*)0x7fff001feda2 = 0x45;
    *(uint8_t*)0x7fff001feda1 = 0x69;
    *(uint64_t*)0x7fff001feda0 = v8035;

    // 0x1808c7581: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v8064;

    // 0x1808c75bc: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0xf7;
    *(uint8_t*)0x7fff001fed66 = 0x1;
    *(uint8_t*)0x7fff001fed65 = 0xa2;
    *(uint8_t*)0x7fff001fed64 = 0x8b;
    *(uint8_t*)0x7fff001fed63 = 0x17;
    *(uint8_t*)0x7fff001fed62 = 0xf;
    *(uint8_t*)0x7fff001fed61 = 0x95;
    *(uint64_t*)0x7fff001fed60 = v8136;

    // 0x1808c76f9: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8478;

    // 0x1808c770c: and ecx, r8d
    *(bytes<0>*)<sym> = t330;

    // 0x1808c7712: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t331;
    *(uint8_t*)0x7fff001fee0e = t332;
    *(uint8_t*)0x7fff001fee0d = t333;
    *(uint8_t*)0x7fff001fee0c = t334;
    *(uint8_t*)0x7fff001fee0b = t335;
    *(uint8_t*)0x7fff001fee0a = t336;
    *(uint8_t*)0x7fff001fee09 = t337;
    *(uint64_t*)0x7fff001fee08 = v8507;

    // 0x1808c7745: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t338;
    *(uint8_t*)0x7fff001fed86 = t339;
    *(uint8_t*)0x7fff001fed85 = t340;
    *(uint8_t*)0x7fff001fed84 = t341;
    *(uint8_t*)0x7fff001fed83 = t342;
    *(uint8_t*)0x7fff001fed82 = t343;
    *(uint8_t*)0x7fff001fed81 = t344;
    *(uint64_t*)0x7fff001fed80 = v8578;

    // 0x1808c776a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t345;
    *(uint8_t*)0x7fff001fee1e = t346;
    *(uint8_t*)0x7fff001fee1d = t347;
    *(uint8_t*)0x7fff001fee1c = t348;
    *(uint8_t*)0x7fff001fee1b = t349;
    *(uint8_t*)0x7fff001fee1a = t350;
    *(uint8_t*)0x7fff001fee19 = t351;
    *(uint64_t*)0x7fff001fee18 = v8628;

    // 0x1808c778e: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8677;

    // 0x1808c7796: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8690;

    // 0x1808c779d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8703;

    // 0x1808c7864: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8937;

    // 0x1808c78af: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc8ae4fb11472fc02;

    // 0x1808c78cd: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9048;

    // 0x1808c7900: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x7e;
    *(uint8_t*)0x7fff001fed9e = 0x5f;
    *(uint8_t*)0x7fff001fed9d = 0xf8;
    *(uint8_t*)0x7fff001fed9c = 0x91;
    *(uint8_t*)0x7fff001fed9b = 0x54;
    *(uint8_t*)0x7fff001fed9a = 0x60;
    *(uint8_t*)0x7fff001fed99 = 0x3;
    *(uint64_t*)0x7fff001fed98 = v9119;

    // 0x1808c794b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t352;
    *(uint8_t*)0x7fff001fee1e = t353;
    *(uint8_t*)0x7fff001fee1d = t354;
    *(uint8_t*)0x7fff001fee1c = t355;
    *(uint8_t*)0x7fff001fee1b = t356;
    *(uint8_t*)0x7fff001fee1a = t357;
    *(uint8_t*)0x7fff001fee19 = t358;
    *(uint64_t*)0x7fff001fee18 = v9235;

    // 0x1808c797d: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7986: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1808c79b5: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7a0d: cmp dword ptr [rbp - 0x128], r10d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1808c7a1a: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1808c7a44: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7a5e: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7a88: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9720;

    // 0x1808c7ae1: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t359;
    *(uint8_t*)0x7fff001fedd6 = t360;
    *(uint8_t*)0x7fff001fedd5 = t361;
    *(uint8_t*)0x7fff001fedd4 = t362;
    *(uint8_t*)0x7fff001fedd3 = t363;
    *(uint8_t*)0x7fff001fedd2 = t364;
    *(uint8_t*)0x7fff001fedd1 = t365;
    *(uint64_t*)0x7fff001fedd0 = v9825;

    // 0x1808c7aed: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9040;

    // 0x1808c7b02: cmp r12d, edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1808c7b0a: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1808c7b24: mov qword ptr [rdx + r12], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v9922;

    // 0x1808c7b40: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7b54: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7bb0: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7bb9: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1808c7be4: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7c78: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t366;
    *(uint8_t*)0x7fff001fee46 = t367;
    *(uint8_t*)0x7fff001fee45 = t368;
    *(uint8_t*)0x7fff001fee44 = t369;
    *(uint8_t*)0x7fff001fee43 = t370;
    *(uint8_t*)0x7fff001fee42 = t371;
    *(uint8_t*)0x7fff001fee41 = t372;
    *(uint64_t*)0x7fff001fee40 = v10484;

    // 0x1808c7c7c: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t373;
    *(uint8_t*)0x7fff001fee7e = t374;
    *(uint8_t*)0x7fff001fee7d = t375;
    *(uint8_t*)0x7fff001fee7c = t376;
    *(uint8_t*)0x7fff001fee7b = t377;
    *(uint8_t*)0x7fff001fee7a = t378;
    *(uint8_t*)0x7fff001fee79 = t379;
    *(uint64_t*)0x7fff001fee78 = v10474;

    // 0x1808c7d0b: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t380;
    *(uint8_t*)0x7fff001feebe = t381;
    *(uint8_t*)0x7fff001feebd = t382;
    *(uint8_t*)0x7fff001feebc = t383;
    *(uint8_t*)0x7fff001feebb = t384;
    *(uint8_t*)0x7fff001feeba = t385;
    *(uint8_t*)0x7fff001feeb9 = t386;
    *(uint64_t*)0x7fff001feeb8 = v10690;

    // 0x1808c7d23: cmp esi, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7d3e: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7dfc: cmp ebx, 0x29
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7e17: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808c7e37: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10901;

    // 0x1808c7eeb: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t387;
    *(uint8_t*)0x7fff001feec6 = t388;
    *(uint8_t*)0x7fff001feec5 = t389;
    *(uint8_t*)0x7fff001feec4 = t390;
    *(uint8_t*)0x7fff001feec3 = t391;
    *(uint8_t*)0x7fff001feec2 = t392;
    *(uint8_t*)0x7fff001feec1 = t393;
    *(uint64_t*)0x7fff001feec0 = v11332;

    // 0x1808c7fef: mov qword ptr [r15 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t394;
    *(uint8_t*)0x7fff001fef0e = t395;
    *(uint8_t*)0x7fff001fef0d = t396;
    *(uint8_t*)0x7fff001fef0c = t397;
    *(uint8_t*)0x7fff001fef0b = t398;
    *(uint8_t*)0x7fff001fef0a = t399;
    *(uint8_t*)0x7fff001fef09 = t400;
    *(uint64_t*)0x7fff001fef08 = v11741;

    // 0x1808c80c6: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t401;
    *(uint8_t*)0x7fff001fefb6 = t402;
    *(uint8_t*)0x7fff001fefb5 = t403;
    *(uint8_t*)0x7fff001fefb4 = t404;
    *(uint8_t*)0x7fff001fefb3 = t405;
    *(uint8_t*)0x7fff001fefb2 = t406;
    *(uint8_t*)0x7fff001fefb1 = t407;
    *(uint64_t*)0x7fff001fefb0 = v12096;

    // 0x1808c8159: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t408;
    *(uint8_t*)0x7fff001fefde = t409;
    *(uint8_t*)0x7fff001fefdd = t410;
    *(uint8_t*)0x7fff001fefdc = t411;
    *(uint8_t*)0x7fff001fefdb = t412;
    *(uint8_t*)0x7fff001fefda = t413;
    *(uint8_t*)0x7fff001fefd9 = t414;
    *(uint64_t*)0x7fff001fefd8 = v12261;

    // 0x1803c3769: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1803c376e;

    // 0x1803c3776: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1803c377b;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t415;
    *(uint8_t*)0x7fff001feff6 = t416;
    *(uint8_t*)0x7fff001feff5 = t417;
    *(uint8_t*)0x7fff001feff4 = t418;
    *(uint8_t*)0x7fff001feff3 = t419;
    *(uint8_t*)0x7fff001feff2 = t420;
    *(uint8_t*)0x7fff001feff1 = t421;
    *(uint64_t*)0x7fff001feff0 = v12497;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t422;
    *(uint8_t*)0x7fff001fefee = t423;
    *(uint8_t*)0x7fff001fefed = t424;
    *(uint8_t*)0x7fff001fefec = t425;
    *(uint8_t*)0x7fff001fefeb = t426;
    *(uint8_t*)0x7fff001fefea = t427;
    *(uint8_t*)0x7fff001fefe9 = t428;
    *(uint64_t*)0x7fff001fefe8 = v12501;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t429;
    *(uint8_t*)0x7fff001fefe6 = t430;
    *(uint8_t*)0x7fff001fefe5 = t431;
    *(uint8_t*)0x7fff001fefe4 = t432;
    *(uint8_t*)0x7fff001fefe3 = t433;
    *(uint8_t*)0x7fff001fefe2 = t434;
    *(uint8_t*)0x7fff001fefe1 = t435;
    *(uint64_t*)0x7fff001fefe0 = v12521;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12511;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t436;
    *(uint8_t*)0x7fff001fefd6 = t437;
    *(uint8_t*)0x7fff001fefd5 = t438;
    *(uint8_t*)0x7fff001fefd4 = t439;
    *(uint8_t*)0x7fff001fefd3 = t440;
    *(uint8_t*)0x7fff001fefd2 = t441;
    *(uint8_t*)0x7fff001fefd1 = t442;
    *(uint64_t*)0x7fff001fefd0 = v12517;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t443;
    *(uint8_t*)0x7fff001fefce = t444;
    *(uint8_t*)0x7fff001fefcd = t445;
    *(uint8_t*)0x7fff001fefcc = t446;
    *(uint8_t*)0x7fff001fefcb = t447;
    *(uint8_t*)0x7fff001fefca = t448;
    *(uint8_t*)0x7fff001fefc9 = t449;
    *(uint64_t*)0x7fff001fefc8 = v12475;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t450;
    *(uint8_t*)0x7fff001fefc6 = t451;
    *(uint8_t*)0x7fff001fefc5 = t452;
    *(uint8_t*)0x7fff001fefc4 = t453;
    *(uint8_t*)0x7fff001fefc3 = t454;
    *(uint8_t*)0x7fff001fefc2 = t455;
    *(uint8_t*)0x7fff001fefc1 = t456;
    *(uint64_t*)0x7fff001fefc0 = v12531;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t457;
    *(uint8_t*)0x7fff001fefbe = t458;
    *(uint8_t*)0x7fff001fefbd = t459;
    *(uint8_t*)0x7fff001fefbc = t460;
    *(uint8_t*)0x7fff001fefbb = t461;
    *(uint8_t*)0x7fff001fefba = t462;
    *(uint8_t*)0x7fff001fefb9 = t463;
    *(uint64_t*)0x7fff001fefb8 = v12509;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v12657;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v12657;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t464;
    *(uint8_t*)0x7fff001fefb6 = t465;
    *(uint8_t*)0x7fff001fefb5 = t466;
    *(uint8_t*)0x7fff001fefb4 = t467;
    *(uint8_t*)0x7fff001fefb3 = t468;
    *(uint8_t*)0x7fff001fefb2 = t469;
    *(uint8_t*)0x7fff001fefb1 = t470;
    *(uint64_t*)0x7fff001fefb0 = v12659;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v12762;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v12704;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t471;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t472;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t473;
    *(uint8_t*)0x7fff001fefae = t474;
    *(uint8_t*)0x7fff001fefad = t475;
    *(uint8_t*)0x7fff001fefac = t476;
    *(uint8_t*)0x7fff001fefab = t477;
    *(uint8_t*)0x7fff001fefaa = t478;
    *(uint8_t*)0x7fff001fefa9 = t479;
    *(uint64_t*)0x7fff001fefa8 = v12781;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t481;
    *(uint8_t*)0x7fff001fefa6 = t482;
    *(uint8_t*)0x7fff001fefa5 = t483;
    *(uint8_t*)0x7fff001fefa4 = t484;
    *(uint8_t*)0x7fff001fefa3 = t485;
    *(uint8_t*)0x7fff001fefa2 = t486;
    *(uint8_t*)0x7fff001fefa1 = t487;
    *(uint64_t*)0x7fff001fefa0 = v12503;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x42d739e94c26eb73: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t488;
    *(uint8_t*)0x147b018df2d3b29c = t488;

    // 0x42d739e94c26eb75: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t489;
    *(uint8_t*)0x147b018df2d3b29c = t489;

    // 0x42d739e94c26eb77: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t490;
    *(uint8_t*)0x147b018df2d3b29c = t490;

    // 0x42d739e94c26eb79: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t491;
    *(uint8_t*)0x147b018df2d3b29c = t491;

    // 0x42d739e94c26eb7b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t492;
    *(uint8_t*)0x147b018df2d3b29c = t492;

    // 0x42d739e94c26eb7d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t493;
    *(uint8_t*)0x147b018df2d3b29c = t493;

    // 0x42d739e94c26eb7f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t494;
    *(uint8_t*)0x147b018df2d3b29c = t494;

    // 0x42d739e94c26eb81: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t495;
    *(uint8_t*)0x147b018df2d3b29c = t495;

    // 0x42d739e94c26eb83: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t496;
    *(uint8_t*)0x147b018df2d3b29c = t496;

    // 0x42d739e94c26eb85: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t497;
    *(uint8_t*)0x147b018df2d3b29c = t497;

    // 0x42d739e94c26eb87: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t498;
    *(uint8_t*)0x147b018df2d3b29c = t498;

    // 0x42d739e94c26eb89: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t499;
    *(uint8_t*)0x147b018df2d3b29c = t499;

    // 0x42d739e94c26eb8b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t500;
    *(uint8_t*)0x147b018df2d3b29c = t500;

    // 0x42d739e94c26eb8d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t501;
    *(uint8_t*)0x147b018df2d3b29c = t501;

    // 0x42d739e94c26eb8f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t502;
    *(uint8_t*)0x147b018df2d3b29c = t502;

    // 0x42d739e94c26eb91: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t503;
    *(uint8_t*)0x147b018df2d3b29c = t503;

    // 0x42d739e94c26eb93: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t504;
    *(uint8_t*)0x147b018df2d3b29c = t504;

    // 0x42d739e94c26eb95: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t505;
    *(uint8_t*)0x147b018df2d3b29c = t505;

    // 0x42d739e94c26eb97: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t506;
    *(uint8_t*)0x147b018df2d3b29c = t506;

    // 0x42d739e94c26eb99: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t507;
    *(uint8_t*)0x147b018df2d3b29c = t507;

    // 0x42d739e94c26eb9b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t508;
    *(uint8_t*)0x147b018df2d3b29c = t508;

    // 0x42d739e94c26eb9d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t509;
    *(uint8_t*)0x147b018df2d3b29c = t509;

    // 0x42d739e94c26eb9f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t510;
    *(uint8_t*)0x147b018df2d3b29c = t510;

    // 0x42d739e94c26eba1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t511;
    *(uint8_t*)0x147b018df2d3b29c = t511;

    // 0x42d739e94c26eba3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t512;
    *(uint8_t*)0x147b018df2d3b29c = t512;

    // 0x42d739e94c26eba5: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t513;
    *(uint8_t*)0x147b018df2d3b29c = t513;

    // 0x42d739e94c26eba7: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t514;
    *(uint8_t*)0x147b018df2d3b29c = t514;

    // 0x42d739e94c26eba9: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t515;
    *(uint8_t*)0x147b018df2d3b29c = t515;

    // 0x42d739e94c26ebab: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t516;
    *(uint8_t*)0x147b018df2d3b29c = t516;

    // 0x42d739e94c26ebad: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t517;
    *(uint8_t*)0x147b018df2d3b29c = t517;

    // 0x42d739e94c26ebaf: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t518;
    *(uint8_t*)0x147b018df2d3b29c = t518;

    // 0x42d739e94c26ebb1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t519;
    *(uint8_t*)0x147b018df2d3b29c = t519;

    // 0x42d739e94c26ebb3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t520;
    *(uint8_t*)0x147b018df2d3b29c = t520;

    // 0x42d739e94c26ebb5: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t521;
    *(uint8_t*)0x147b018df2d3b29c = t521;

    // 0x42d739e94c26ebb7: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t522;
    *(uint8_t*)0x147b018df2d3b29c = t522;

    // 0x42d739e94c26ebb9: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t523;
    *(uint8_t*)0x147b018df2d3b29c = t523;

    // 0x42d739e94c26ebbb: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t524;
    *(uint8_t*)0x147b018df2d3b29c = t524;

    // 0x42d739e94c26ebbd: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t525;
    *(uint8_t*)0x147b018df2d3b29c = t525;

    // 0x42d739e94c26ebbf: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t526;
    *(uint8_t*)0x147b018df2d3b29c = t526;

    // 0x42d739e94c26ebc1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t527;
    *(uint8_t*)0x147b018df2d3b29c = t527;

    // 0x42d739e94c26ebc3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t528;
    *(uint8_t*)0x147b018df2d3b29c = t528;
```
