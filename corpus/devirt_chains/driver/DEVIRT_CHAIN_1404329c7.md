# Devirtualized pseudocode — chain driver_1404329c7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404329c7` |
| seed | `0x95c5580d97fd4627` |
| insns_emulated | `3501` |
| expected_insns | `1276` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd256ae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1227 |
| raw mem_writes | 5728 |
| stmts after lifting | 2787 |
| constant-only writes before fold | 1454 |
| constant-only writes after fold  | 1454 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 862 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.06 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd256b0
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2794)
    t2 = (v2992 + v2851)
    t3 = (v3001 - v2800)
    t4 = (v2851 + v3220)
    t5 = (v3222 - v2800)
    t6 = (v3241 - v3154)
    t7 = (v3259 + v2794)
    t8 = (v3154 + v3278)
    t9 = zext<?>(v5750)
   t10 = (v6122 ^ v6120)
   t11 = (v6124 * v6120)
   t12 = (v6135 >> 0x3c)
   t13 = (v6144 >> 0x20)
   t14 = (v6146 >> (zext<64>(extract<7:0>(v6137)) & 0x3f))
   t15 = (v6153 ^ v6131)
   t16 = (v6169 ^ v6167)
   t17 = (v6173 * v6167)
   t18 = (v6184 >> 0x3c)
   t19 = (v6193 >> 0x20)
   t20 = (v6195 >> (zext<64>(extract<7:0>(v6186)) & 0x3f))
   t21 = (v6160 * v6120)
   t22 = (v6202 ^ v6180)
   t23 = (v6213 * v6167)
   t24 = (v6220 ^ v6209)
   t25 = (v6233 ^ v6231)
   t26 = (v6235 * v6231)
   t27 = (v6246 >> 0x3c)
   t28 = (v6255 >> 0x20)
   t29 = (v6257 >> (zext<64>(extract<7:0>(v6248)) & 0x3f))
   t30 = (v6271 ^ v6224)
   t31 = (v6264 ^ v6242)
   t32 = (v6280 * v6231)
   t33 = (v6287 ^ v6209)
   t34 = (v6298 ^ v6291)
   t35 = (v6300 | v6273)
   t36 = concat(0x0, ((v6336 == 1) ? 0x1 : 0x0))
   t37 = (v6348 ^ v6346)
   t38 = (v6350 * v6346)
   t39 = (v6361 >> 0x3c)
   t40 = (v6370 >> 0x20)
   t41 = (v6372 >> (zext<64>(extract<7:0>(v6363)) & 0x3f))
   t42 = (v6379 ^ v6357)
   t43 = (v6406 * v6346)
   t44 = concat(0x0, (0x1 & ((v6336 == 1) ? 0x1 : 0x0)))
   t45 = (v6413 ^ v6209)
   t46 = concat(0x0, ((v6441 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v6448)
   t48 = zext<?>(v6451)
   t49 = (v6463 ^ v6461)
   t50 = (v6465 * v6461)
   t51 = (v6476 >> 0x3c)
   t52 = (v6485 >> 0x20)
   t53 = (v6487 >> (zext<64>(extract<7:0>(v6478)) & 0x3f))
   t54 = (v6494 ^ v6472)
   t55 = (v6501 * v6461)
   t56 = (v6508 ^ v6209)
   t57 = (v6530 - v6017)
   t58 = (v6532 - v6088)
   t59 = (v6540 - v6327)
   t60 = (v6556 + v6548)
   t61 = (v6558 * v6459)
   t62 = (v6585 + v6566)
   t63 = (v6635 - v6587)
   t64 = (v6679 - v6566)
   t65 = (v6726 - v6709)
   t66 = (v6742 + v6734)
   t67 = (v6760 + v6566)
   t68 = (v6768 + v6709)
   t69 = (v6784 + v6776)
   t70 = (v6786 + v6794)
   t71 = (v6906 - v6913)
   t72 = (v6900 + v6931)
   t73 = (v6870 - v6935)
   t74 = -(v6913)
   t75 = (v6979 - v6931)
   t76 = (v6931 + v6913)
   t77 = (v6570 | v6713)
   t78 = (v7010 | v7014)
   t79 = (v7023 * v7016)
   t80 = (v6987 - v7025)
   t81 = (v6995 + v7025)
   t82 = (v7050 + v7058)
   t83 = (v7081 - v7083)
   t84 = (v7112 - v7083)
   t85 = (v7123 - v7119)
   t86 = (v7141 + v7119)
   t87 = (v7085 - v7145)
   t88 = (v7153 * v7029)
   t89 = (v7145 + v7083)
   t90 = (v7165 + v7161)
   t91 = (v7161 + v7145)
   t92 = -(v7175)
   t93 = (v7191 + v7167)
   t94 = (v7248 | v7012)
   t95 = (v7264 * v7220)
   t96 = (v7357 | v7012)
   t97 = (v7300 * v7364)
   t98 = (v7012 | v7255)
   t99 = (v7493 * v7486)
  t100 = (v7499 + v7495)
  t101 = (v7501 * v3898)
  t102 = (v7549 & v7547)
  t103 = (v7537 & v7547)
  t104 = (v7565 >> 0x24)
  t105 = zext<?>(v7587)
  t106 = zext<?>(v7603)
  t107 = zext<?>(v7627)
  t108 = (v7628 << 0x24)
  t109 = (v7654 & v7650)
  t110 = (v7656 + v7656)
  t111 = (v7650 + v7214)
  t112 = (v7671 - v7663)
  t113 = (v7689 & v7691)
  t114 = (v7679 & v7691)
  t115 = (v7681 & v7691)
  t116 = (v7714 - v7643)
  t117 = (v7643 + v7728)
  t118 = (v7740 >> 0x29)
  t119 = (v7652 >> 0x28)
  t120 = zext<?>(v7756)
  t121 = concat(0x0, (((~(v7773) & ~(v7777)) == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v7781)
  t123 = zext<?>(v7797)
  t124 = zext<?>(v7823)
  t125 = zext<?>(v7832)
  t126 = (v7833 << 0x29)
  t127 = (v7707 - v7732)
  t128 = (v7848 + v7841)
  t129 = (v7728 + v7864)
  t130 = (v7726 - v7868)
  t131 = zext<?>(v7886)
  t132 = zext<?>(v7894)
  t133 = (v7876 * v7016)
  t134 = (v7732 + v7864)
  t135 = (v7922 + v7907)
  t136 = zext<?>(v7954)
  t137 = (v7969 >> 0x1b)
  t138 = zext<?>(v7998)
  t139 = zext<?>(v8001)
  t140 = concat(0x0, (((~(v8018) & ~(v8022)) == 1) ? 0x1 : 0x0))
  t141 = concat(0x0, (((~(v8035) & ~(v8039)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v8043)
  t143 = zext<?>(v8054)
  t144 = zext<?>(v8062)
  t145 = zext<?>(v8071)
  t146 = zext<?>(v8080)
  t147 = (v8072 << 0x1b)
  t148 = (v7971 >> 0x36)
  t149 = zext<?>(v8129)
  t150 = concat(0x0, (((~(v8146) & ~(v8150)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v8154)
  t152 = concat(0x0, ((v8175 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v8179)
  t154 = zext<?>(v8187)
  t155 = concat(0x0, (((~(v8204) & ~(v8208)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v8292)
  t157 = zext<?>(v8301)
  t158 = concat(0x0, ((v8322 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v8326)
  t160 = zext<?>(v8334)
  t161 = zext<?>(v8342)
  t162 = zext<?>(v8351)
  t163 = zext<?>(v8360)
  t164 = zext<?>(v8369)
  t165 = (v8378 & v8095)
  t166 = (v8380 - v7732)
  t167 = (v8370 << 0x36)
  t168 = (v8387 + v8395)
  t169 = (v8402 - v7864)
  t170 = (v8410 - v7907)
  t171 = (v8426 + v7924)
  t172 = -(v8453)
  t173 = (v8455 * v7364)
  t174 = (v8463 + v8453)
  t175 = (v8624 - v8615)
  t176 = (v8636 * v8626)
  t177 = (v8642 + v8638)
  t178 = (v8745 * v8749)
  t179 = (v8644 + v8753)
  t180 = (v8848 * v8850)
  t181 = (v8850 - v8856)
  t182 = (v8858 + v8866)
  t183 = (v8841 | v6459)
  t184 = (v8876 * v8868)
  t185 = (v8852 - v8883)
  t186 = (v8887 - v8856)
  t187 = (v8895 + v8866)
  t188 = (v8868 - v8911)
  t189 = (v8915 - v8883)
  t190 = (v8883 + v8856)
  t191 = (v8931 + v8911)
  t192 = (v8947 + v8939)
  t193 = (v8949 + v8959)
  t194 = (v8986 * v8993)
  t195 = (v8751 * v8999)
  t196 = (v9001 + v8995)
  t197 = (v8993 * v8999)
  t198 = (v9013 + v8753)
  t199 = (v9005 + v8778)
  t200 = (v9017 - v8778)
  t201 = (v9033 * v7405)
  t202 = (v9041 + v9025)
  t203 = (v9084 - v9078)
  t204 = (v9100 + v9078)
  t205 = (v9068 - v9104)
  t206 = (v9112 * v7016)
  t207 = (v9124 + v9120)
  t208 = (v9120 + v9104)
  t209 = -(v9140)
  t210 = (v9156 + v9132)
  t211 = (v9187 - v9179)
  t212 = (v9197 + v9189)
  t213 = (v9199 * v9207)
  t214 = (v9209 + v9179)
  t215 = (v9221 - v9213)
  t216 = (v9213 + v3820)
  t217 = (v9239 + v9231)
  t218 = (v9241 + v9251)
  t219 = (v9284 * v9207)
  t220 = (v9274 - v9292)
  t221 = (v9304 + v9296)
  t222 = (v9296 - v9314)
  t223 = (v9326 + v9318)
  t224 = (v9364 + v9292)
  t225 = (v9372 + v9314)
  t226 = (v9380 + v9336)
  t227 = (v9396 + v9388)
  t228 = (v9398 + v6798)
  t229 = (v9582 * v9580)
  t230 = (v9588 >> 0x20)
  t231 = (v9597 >> 0x3c)
  t232 = (v9590 >> (zext<64>(extract<7:0>(v9599)) & 0x3f))
  t233 = (v9606 ^ v9584)
  t234 = (v9615 * v9580)
  t235 = (v9622 ^ v9576)
  t236 = (v9578 << 0x30)
  t237 = (v9633 | v9472)
  t238 = (v9647 * v9626)
  t239 = -(v9649)
  t240 = (v9665 * v9626)
  t241 = (v9671 ^ v9576)
  t242 = (v9673 ^ v9667)
  t243 = (v9687 * v9626)
  t244 = (v9693 - v9689)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2054)
  t260 = extract<55:48>(v2054)
  t261 = extract<47:40>(v2054)
  t262 = extract<39:32>(v2054)
  t263 = extract<31:24>(v2054)
  t264 = extract<23:16>(v2054)
  t265 = extract<15:8>(v2054)
  t266 = extract<63:56>(v2058)
  t267 = extract<55:48>(v2058)
  t268 = extract<47:40>(v2058)
  t269 = extract<39:32>(v2058)
  t270 = extract<31:24>(v2058)
  t271 = extract<23:16>(v2058)
  t272 = extract<15:8>(v2058)
  t273 = extract<63:56>(v2056)
  t274 = extract<55:48>(v2056)
  t275 = extract<47:40>(v2056)
  t276 = extract<39:32>(v2056)
  t277 = extract<31:24>(v2056)
  t278 = extract<23:16>(v2056)
  t279 = extract<15:8>(v2056)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2053)
  t288 = extract<55:48>(v2053)
  t289 = extract<47:40>(v2053)
  t290 = extract<39:32>(v2053)
  t291 = extract<31:24>(v2053)
  t292 = extract<23:16>(v2053)
  t293 = extract<15:8>(v2053)
  t294 = extract<63:56>(v2055)
  t295 = extract<55:48>(v2055)
  t296 = extract<47:40>(v2055)
  t297 = extract<39:32>(v2055)
  t298 = extract<31:24>(v2055)
  t299 = extract<23:16>(v2055)
  t300 = extract<15:8>(v2055)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2403)
  t309 = extract<55:48>(v2403)
  t310 = extract<47:40>(v2403)
  t311 = extract<39:32>(v2403)
  t312 = extract<31:24>(v2403)
  t313 = extract<23:16>(v2403)
  t314 = extract<15:8>(v2403)
  t315 = extract<63:56>(v2059)
  t316 = extract<55:48>(v2059)
  t317 = extract<47:40>(v2059)
  t318 = extract<39:32>(v2059)
  t319 = extract<31:24>(v2059)
  t320 = extract<23:16>(v2059)
  t321 = extract<15:8>(v2059)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v2794)
  t330 = extract<55:48>(v2794)
  t331 = extract<47:40>(v2794)
  t332 = extract<39:32>(v2794)
  t333 = extract<31:24>(v2794)
  t334 = extract<23:16>(v2794)
  t335 = extract<15:8>(v2794)
  t336 = extract<63:56>(v3286)
  t337 = extract<55:48>(v3286)
  t338 = extract<47:40>(v3286)
  t339 = extract<39:32>(v3286)
  t340 = extract<31:24>(v3286)
  t341 = extract<23:16>(v3286)
  t342 = extract<15:8>(v3286)
  t343 = extract<63:56>(v3833)
  t344 = extract<55:48>(v3833)
  t345 = extract<47:40>(v3833)
  t346 = extract<39:32>(v3833)
  t347 = extract<31:24>(v3833)
  t348 = extract<23:16>(v3833)
  t349 = extract<15:8>(v3833)
  t350 = extract<63:56>(v3846)
  t351 = extract<55:48>(v3846)
  t352 = extract<47:40>(v3846)
  t353 = extract<39:32>(v3846)
  t354 = extract<31:24>(v3846)
  t355 = extract<23:16>(v3846)
  t356 = extract<15:8>(v3846)
  t357 = extract<63:56>(v3872)
  t358 = extract<55:48>(v3872)
  t359 = extract<47:40>(v3872)
  t360 = extract<39:32>(v3872)
  t361 = extract<31:24>(v3872)
  t362 = extract<23:16>(v3872)
  t363 = extract<15:8>(v3872)
  t364 = extract<63:56>(v3885)
  t365 = extract<55:48>(v3885)
  t366 = extract<47:40>(v3885)
  t367 = extract<39:32>(v3885)
  t368 = extract<31:24>(v3885)
  t369 = extract<23:16>(v3885)
  t370 = extract<15:8>(v3885)
  t371 = extract<63:56>(v3911)
  t372 = extract<55:48>(v3911)
  t373 = extract<47:40>(v3911)
  t374 = extract<39:32>(v3911)
  t375 = extract<31:24>(v3911)
  t376 = extract<23:16>(v3911)
  t377 = extract<15:8>(v3911)
  t378 = extract<63:56>(v3924)
  t379 = extract<55:48>(v3924)
  t380 = extract<47:40>(v3924)
  t381 = extract<39:32>(v3924)
  t382 = extract<31:24>(v3924)
  t383 = extract<23:16>(v3924)
  t384 = extract<15:8>(v3924)
  t385 = extract<63:56>(v3937)
  t386 = extract<55:48>(v3937)
  t387 = extract<47:40>(v3937)
  t388 = extract<39:32>(v3937)
  t389 = extract<31:24>(v3937)
  t390 = extract<23:16>(v3937)
  t391 = extract<15:8>(v3937)
  t392 = extract<63:56>(v3950)
  t393 = extract<55:48>(v3950)
  t394 = extract<47:40>(v3950)
  t395 = extract<39:32>(v3950)
  t396 = extract<31:24>(v3950)
  t397 = extract<23:16>(v3950)
  t398 = extract<15:8>(v3950)
  t399 = extract<7:0>(v3937)
  t400 = extract<31:0>(v3937)
  t401 = extract<63:56>(v6171)
  t402 = extract<55:48>(v6171)
  t403 = extract<47:40>(v6171)
  t404 = extract<39:32>(v6171)
  t405 = (v6426 - v6433)
  t406 = (0x1 & ((v6336 == 1) ? 0x1 : 0x0))
  t407 = zext<?>(v6447)
  t408 = (extract<31:0>(v6445) & v6448)
  t409 = extract<63:56>(v6512)
  t410 = extract<55:48>(v6512)
  t411 = extract<47:40>(v6512)
  t412 = extract<39:32>(v6512)
  t413 = extract<31:24>(v6512)
  t414 = extract<23:16>(v6512)
  t415 = extract<15:8>(v6512)
  t416 = extract<63:56>(v6459)
  t417 = extract<55:48>(v6459)
  t418 = extract<47:40>(v6459)
  t419 = extract<39:32>(v6459)
  t420 = extract<31:24>(v6451)
  t421 = extract<23:16>(v6451)
  t422 = extract<15:8>(v6451)
  t423 = extract<63:56>(v6798)
  t424 = extract<55:48>(v6798)
  t425 = extract<47:40>(v6798)
  t426 = extract<39:32>(v6798)
  t427 = extract<31:24>(v6798)
  t428 = extract<23:16>(v6798)
  t429 = extract<15:8>(v6798)
  t430 = extract<63:56>(v7016)
  t431 = extract<55:48>(v7016)
  t432 = extract<47:40>(v7016)
  t433 = extract<39:32>(v7016)
  t434 = extract<31:24>(v7016)
  t435 = extract<23:16>(v7016)
  t436 = extract<15:8>(v7016)
  t437 = extract<63:56>(v7062)
  t438 = extract<55:48>(v7062)
  t439 = extract<47:40>(v7062)
  t440 = extract<39:32>(v7062)
  t441 = extract<31:24>(v7062)
  t442 = extract<23:16>(v7062)
  t443 = extract<15:8>(v7062)
  t444 = extract<63:56>(v7195)
  t445 = extract<55:48>(v7195)
  t446 = extract<47:40>(v7195)
  t447 = extract<39:32>(v7195)
  t448 = extract<31:24>(v7195)
  t449 = extract<23:16>(v7195)
  t450 = extract<15:8>(v7195)
  t451 = extract<63:56>(v7364)
  t452 = extract<55:48>(v7364)
  t453 = extract<47:40>(v7364)
  t454 = extract<39:32>(v7364)
  t455 = extract<31:24>(v7364)
  t456 = extract<23:16>(v7364)
  t457 = extract<15:8>(v7364)
  t458 = extract<63:56>(v7386)
  t459 = extract<55:48>(v7386)
  t460 = extract<47:40>(v7386)
  t461 = extract<39:32>(v7386)
  t462 = extract<31:24>(v7386)
  t463 = extract<23:16>(v7386)
  t464 = extract<15:8>(v7386)
  t465 = extract<63:56>(v7405)
  t466 = extract<55:48>(v7405)
  t467 = extract<47:40>(v7405)
  t468 = extract<39:32>(v7405)
  t469 = extract<31:24>(v7405)
  t470 = extract<23:16>(v7405)
  t471 = extract<15:8>(v7405)
  t472 = extract<63:56>(v7509)
  t473 = extract<55:48>(v7509)
  t474 = extract<47:40>(v7509)
  t475 = extract<39:32>(v7509)
  t476 = extract<31:24>(v7509)
  t477 = extract<23:16>(v7509)
  t478 = extract<15:8>(v7509)
  t479 = extract<31:0>(v7569)
  t480 = (v7558 - v7551)
  t481 = (extract<31:0>(v7569) + zext<?>(v7597))
  t482 = (v7603 - (v7587 + zext<?>(v7621)))
  t483 = (extract<31:0>(v7749) & 0x33f166)
  t484 = (v7707 - v7700)
  t485 = (extract<31:0>(v7779) | v7756)
  t486 = (v7700 - v7693)
  t487 = (extract<31:0>(v7742) + zext<?>(v7791))
  t488 = (v7797 - v7781)
  t489 = (v7823 + 0x59f8b3)
  t490 = extract<31:0>(v7567)
  t491 = extract<63:56>(v7907)
  t492 = extract<55:48>(v7907)
  t493 = extract<47:40>(v7907)
  t494 = extract<39:32>(v7907)
  t495 = extract<31:24>(v7907)
  t496 = extract<23:16>(v7907)
  t497 = extract<15:8>(v7907)
  t498 = extract<63:56>(v7924)
  t499 = extract<55:48>(v7924)
  t500 = extract<47:40>(v7924)
  t501 = extract<39:32>(v7924)
  t502 = extract<31:24>(v7924)
  t503 = extract<23:16>(v7924)
  t504 = extract<15:8>(v7924)
  t505 = (v7894 & 0x7ffffff)
  t506 = extract<31:0>(v7973)
  t507 = -(v7954)
  t508 = (v7998 + extract<31:0>(v8024))
  t509 = (v8043 & 0x7ffffff)
  t510 = (v8043 - v8001)
  t511 = (v8062 - extract<31:0>(v8041))
  t512 = (0x7ffffff & v8071)
  t513 = extract<63:56>(v8102)
  t514 = extract<55:48>(v8102)
  t515 = extract<47:40>(v8102)
  t516 = extract<39:32>(v8102)
  t517 = extract<31:24>(v8102)
  t518 = extract<23:16>(v8102)
  t519 = extract<15:8>(v8102)
  t520 = extract<31:0>(v8102)
  t521 = -(v8054)
  t522 = (extract<31:0>(v7973) + extract<31:0>(v8024))
  t523 = (v8154 & 0x7ffffff)
  t524 = (extract<31:0>(v8177) & extract<31:0>(v8024))
  t525 = (v8179 | extract<31:0>(v8152))
  t526 = (v8080 - v8054)
  t527 = extract<63:56>(v8212)
  t528 = extract<55:48>(v8212)
  t529 = extract<47:40>(v8212)
  t530 = extract<39:32>(v8212)
  t531 = extract<31:24>(v8212)
  t532 = extract<23:16>(v8212)
  t533 = extract<15:8>(v8212)
  t534 = extract<63:56>(v8225)
  t535 = extract<55:48>(v8225)
  t536 = extract<47:40>(v8225)
  t537 = extract<39:32>(v8225)
  t538 = extract<31:24>(v8225)
  t539 = extract<23:16>(v8225)
  t540 = extract<15:8>(v8225)
  t541 = extract<63:56>(v8238)
  t542 = extract<55:48>(v8238)
  t543 = extract<47:40>(v8238)
  t544 = extract<39:32>(v8238)
  t545 = extract<31:24>(v8238)
  t546 = extract<23:16>(v8238)
  t547 = extract<15:8>(v8238)
  t548 = extract<63:56>(v8251)
  t549 = extract<55:48>(v8251)
  t550 = extract<47:40>(v8251)
  t551 = extract<39:32>(v8251)
  t552 = extract<31:24>(v8251)
  t553 = extract<23:16>(v8251)
  t554 = extract<15:8>(v8251)
  t555 = extract<63:56>(v7275)
  t556 = extract<55:48>(v7275)
  t557 = extract<47:40>(v7275)
  t558 = extract<39:32>(v7275)
  t559 = extract<31:24>(v7275)
  t560 = extract<23:16>(v7275)
  t561 = extract<15:8>(v7275)
  t562 = extract<63:56>(v8275)
  t563 = extract<55:48>(v8275)
  t564 = extract<47:40>(v8275)
  t565 = extract<39:32>(v8275)
  t566 = extract<31:24>(v8275)
  t567 = extract<23:16>(v8275)
  t568 = extract<15:8>(v8275)
  t569 = (v8001 + extract<31:0>(v8041))
  t570 = -(v8292)
  t571 = (v8301 & 0x7ffffff)
  t572 = (extract<31:0>(v8324) & extract<31:0>(v8041))
  t573 = (v8326 | extract<31:0>(v8290))
  t574 = (v8334 + v8129)
  t575 = (v8351 + v8187)
  t576 = (v8360 - v8342)
  t577 = extract<63:56>(v8430)
  t578 = extract<55:48>(v8430)
  t579 = extract<47:40>(v8430)
  t580 = extract<39:32>(v8430)
  t581 = extract<31:24>(v8430)
  t582 = extract<23:16>(v8430)
  t583 = extract<15:8>(v8430)
  t584 = extract<63:56>(v8467)
  t585 = extract<55:48>(v8467)
  t586 = extract<47:40>(v8467)
  t587 = extract<39:32>(v8467)
  t588 = extract<31:24>(v8467)
  t589 = extract<23:16>(v8467)
  t590 = extract<15:8>(v8467)
  t591 = extract<63:56>(v8753)
  t592 = extract<55:48>(v8753)
  t593 = extract<47:40>(v8753)
  t594 = extract<39:32>(v8753)
  t595 = extract<31:24>(v8753)
  t596 = extract<23:16>(v8753)
  t597 = extract<15:8>(v8753)
  t598 = extract<63:56>(v8963)
  t599 = extract<55:48>(v8963)
  t600 = extract<47:40>(v8963)
  t601 = extract<39:32>(v8963)
  t602 = extract<31:24>(v8963)
  t603 = extract<23:16>(v8963)
  t604 = extract<15:8>(v8963)
  t605 = extract<63:56>(v9045)
  t606 = extract<55:48>(v9045)
  t607 = extract<47:40>(v9045)
  t608 = extract<39:32>(v9045)
  t609 = extract<31:24>(v9045)
  t610 = extract<23:16>(v9045)
  t611 = extract<15:8>(v9045)
  t612 = extract<63:56>(v9160)
  t613 = extract<55:48>(v9160)
  t614 = extract<47:40>(v9160)
  t615 = extract<39:32>(v9160)
  t616 = extract<31:24>(v9160)
  t617 = extract<23:16>(v9160)
  t618 = extract<15:8>(v9160)
  t619 = extract<63:56>(v9255)
  t620 = extract<55:48>(v9255)
  t621 = extract<47:40>(v9255)
  t622 = extract<39:32>(v9255)
  t623 = extract<31:24>(v9255)
  t624 = extract<23:16>(v9255)
  t625 = extract<15:8>(v9255)
  t626 = extract<63:56>(v9454)
  t627 = extract<55:48>(v9454)
  t628 = extract<47:40>(v9454)
  t629 = extract<39:32>(v9454)
  t630 = extract<31:24>(v9454)
  t631 = extract<23:16>(v9454)
  t632 = extract<15:8>(v9454)
  t633 = extract<63:56>(v9462)
  t634 = extract<55:48>(v9462)
  t635 = extract<47:40>(v9462)
  t636 = extract<39:32>(v9462)
  t637 = extract<31:24>(v9462)
  t638 = extract<23:16>(v9462)
  t639 = extract<15:8>(v9462)
  t640 = extract<63:56>(v9494)
  t641 = extract<55:48>(v9494)
  t642 = extract<47:40>(v9494)
  t643 = extract<39:32>(v9494)
  t644 = extract<31:24>(v9494)
  t645 = extract<23:16>(v9494)
  t646 = extract<15:8>(v9494)
  t647 = extract<63:56>(v9492)
  t648 = extract<55:48>(v9492)
  t649 = extract<47:40>(v9492)
  t650 = extract<39:32>(v9492)
  t651 = extract<31:24>(v9492)
  t652 = extract<23:16>(v9492)
  t653 = extract<15:8>(v9492)
  t654 = extract<7:0>(v9640)
  t655 = (0x2 * extract<7:0>(v9640))
  t656 = (0x3 * extract<7:0>(v9640))
  t657 = (0x4 * extract<7:0>(v9640))
  t658 = (0x5 * extract<7:0>(v9640))
  t659 = (0x6 * extract<7:0>(v9640))
  t660 = (0x7 * extract<7:0>(v9640))
  t661 = (0x8 * extract<7:0>(v9640))
  t662 = (0x9 * extract<7:0>(v9640))
  t663 = (0xa * extract<7:0>(v9640))
  t664 = (0xb * extract<7:0>(v9640))
  t665 = (0xc * extract<7:0>(v9640))
  t666 = (0xd * extract<7:0>(v9640))
  t667 = (0xe * extract<7:0>(v9640))
  t668 = (0xf * extract<7:0>(v9640))
  t669 = (0x10 * extract<7:0>(v9640))
  t670 = (0x11 * extract<7:0>(v9640))
  t671 = (0x12 * extract<7:0>(v9640))
  t672 = (0x13 * extract<7:0>(v9640))
  t673 = (0x14 * extract<7:0>(v9640))
  t674 = (0x15 * extract<7:0>(v9640))
  t675 = (0x16 * extract<7:0>(v9640))
  t676 = (0x17 * extract<7:0>(v9640))
  t677 = (0x18 * extract<7:0>(v9640))
  t678 = (0x19 * extract<7:0>(v9640))
  t679 = (0x1a * extract<7:0>(v9640))
  t680 = (0x1b * extract<7:0>(v9640))
  t681 = (0x1c * extract<7:0>(v9640))
  t682 = (0x1d * extract<7:0>(v9640))
  t683 = (0x1e * extract<7:0>(v9640))
  t684 = (0x1f * extract<7:0>(v9640))
  t685 = (0x20 * extract<7:0>(v9640))
  t686 = (0x21 * extract<7:0>(v9640))
  t687 = (0x22 * extract<7:0>(v9640))
  t688 = (0x23 * extract<7:0>(v9640))
  t689 = (0x24 * extract<7:0>(v9640))
  t690 = (0x25 * extract<7:0>(v9640))
  t691 = (0x26 * extract<7:0>(v9640))
  t692 = (0x27 * extract<7:0>(v9640))
  t693 = (0x28 * extract<7:0>(v9640))
  t694 = (0x29 * extract<7:0>(v9640))
  t695 = (0x2a * extract<7:0>(v9640))
  t696 = (0x2b * extract<7:0>(v9640))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417e3957: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ca6830: mov rbp, rsp
    rbp = v2770;

    // 0x140ca683a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140ca6842: mov r15, qword ptr [r12 + 0x100]
    r15 = v2055;

    // 0x140ca684a: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140ca6873: mov rsi, rcx
    rsi = v2792;

    // 0x140ca6876: mov r8, rcx
    r8 = v2792;

    // 0x140ca6879: xor rsi, rdx
    rsi = v2809;

    // 0x140ca6880: mov rcx, rsi
    rcx = v2822;

    // 0x140ca6887: mov rdi, rsi
    rdi = v2822;

    // 0x140ca6891: sub rbx, r15
    rbx = t1;

    // 0x140ca68a2: mov r10, rdi
    r10 = v2877;

    // 0x140ca68af: mov rdi, r8
    rdi = v2813;

    // 0x140ca68b2: xor rdi, rsi
    rdi = v2883;

    // 0x140ca68b9: mov rcx, rdi
    rcx = v2894;

    // 0x140ca68c0: mov rdx, rdi
    rdx = v2894;

    // 0x140ca68de: mov rdi, r8
    rdi = v2813;

    // 0x140ca68e1: mov r13, r8
    r13 = v2813;

    // 0x140ca68e4: xor rdi, rsi
    rdi = v2941;

    // 0x140ca68eb: mov rcx, rdi
    rcx = v2954;

    // 0x140ca68f2: mov r8, rdi
    r8 = v2954;

    // 0x140ca6910: add rax, rbx
    rax = t2;

    // 0x140ca6913: sub rax, r14
    rax = t3;

    // 0x140ca6930: or rcx, r9
    rcx = v2985;

    // 0x140ca6941: mov r8, r13
    r8 = v2945;

    // 0x140ca6948: xor r8, rdi
    r8 = v3064;

    // 0x140ca694f: mov rcx, r8
    rcx = v3086;

    // 0x140ca6956: mov r9, r8
    r9 = v3086;

    // 0x140ca6981: imul rax, rcx
    rax = v3009;

    // 0x140ca6985: mov rdx, rcx
    rdx = v3147;

    // 0x140ca69c1: add rbx, rdi
    rbx = t4;

    // 0x140ca69c8: sub rbx, r14
    rbx = t5;

    // 0x140ca69cb: sub rbx, rax
    rbx = t6;

    // 0x140ca69df: add rcx, r15
    rcx = t7;

    // 0x140ca69e2: add rax, rcx
    rax = t8;

    // 0x140ca69f6: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140ca6a02: mov rsi, r15
    rsi = v3316;

    // 0x140ca6a08: mov r9, rsi
    r9 = v3320;

    // 0x140ca6a1b: imul rdx, r9
    rdx = v3340;

    // 0x140ca6a34: mov r12, rdi
    r12 = v3363;

    // 0x140ca6a44: imul rbx, r10
    rbx = v3249;

    // 0x140ca6a48: imul r12, r10
    r12 = v3411;

    // 0x140ca6a66: mov rcx, rax
    rcx = v3314;

    // 0x140ca6a8e: mov rax, r10
    rax = v3517;

    // 0x140ca6a91: xor rax, r13
    rax = v3519;

    // 0x140ca6a98: mov rcx, rax
    rcx = v3530;

    // 0x140ca6a9f: mov r15, rax
    r15 = v3530;

    // 0x140ca6ac7: mov r14, r10
    r14 = v3517;

    // 0x140ca6aca: xor r14, rax
    r14 = v3580;

    // 0x140ca6ad1: mov rcx, r14
    rcx = v3591;

    // 0x140ca6ad8: mov rdx, r14
    rdx = v3591;

    // 0x140ca6b03: mov r15, r10
    r15 = v3517;

    // 0x140ca6b0d: xor r15, r14
    r15 = v3647;

    // 0x140ca6b14: mov rcx, r15
    rcx = v3669;

    // 0x140ca6b1b: mov r13, r15
    r13 = v3669;

    // 0x140ca6b43: or rcx, rax
    rcx = v3640;

    // 0x140ca6b54: xor r10, rax
    r10 = v3752;

    // 0x140ca6b5b: mov rcx, r10
    rcx = v3761;

    // 0x140ca6b62: mov r13, r10
    r13 = v3761;

    // 0x140ca6b83: mov rax, qword ptr [rbp - 0xe8]
    rax = v2673;

    // 0x140ca6b8a: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x140ca6b94: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140ca6b9c: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140ca6bb2: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x140ca6bbd: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x140ca6bcb: mov rcx, qword ptr [rax + 0xa8]
    rcx = v2315;

    // 0x140ca6bd6: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x140ca6be4: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x140ca6bf2: mov r13, qword ptr [rax + 0x150]
    r13 = v2403;

    // 0x140ca6c00: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x140ca6c0e: mov rax, qword ptr [rbp - 0x20]
    rax = v3286;

    // 0x140ca6c28: imul r11, rax
    r11 = v3561;

    // 0x140ca6c2c: mov rbx, rax
    rbx = v3982;

    // 0x140ca6c36: mov rax, qword ptr [rbp - 8]
    rax = v3348;

    // 0x140ca6c40: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3314;

    // 0x140ca6c50: mov r11, qword ptr [rbp - 0x28]
    r11 = v3466;

    // 0x140ca6c54: imul r9, r11
    r9 = v4024;

    // 0x140ca6c7a: mov r15, qword ptr [rbp - 0x38]
    r15 = v2796;

    // 0x140ca6c91: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3147;

    // 0x140ca6c95: imul rcx, rsi
    rcx = v4108;

    // 0x140ca6cc0: imul rdi, qword ptr [rbp - 0x30]
    rdi = v4138;

    // 0x140ca6cc5: imul r8, rbx
    r8 = v4165;

    // 0x140ca6cdb: imul rsi, r11
    rsi = v4197;

    // 0x140ca6d01: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2945;

    // 0x140ca6d05: mov rsi, rbx
    rsi = v4258;

    // 0x140ca6d19: mov r12, rbx
    r12 = v4258;

    // 0x140ca6d37: mov rdi, rbx
    rdi = v4258;

    // 0x140ca6d3a: xor rdi, rsi
    rdi = v4323;

    // 0x140ca6d41: mov rcx, rdi
    rcx = v4334;

    // 0x140ca6d48: mov r8, rdi
    r8 = v4334;

    // 0x140ca6d52: or rax, rdx
    rax = v4282;

    // 0x140ca6d66: mov rsi, rbx
    rsi = v4258;

    // 0x140ca6d69: xor rsi, rdx
    rsi = v4381;

    // 0x140ca6d70: mov rcx, rsi
    rcx = v4392;

    // 0x140ca6d77: mov rdi, rsi
    rdi = v4392;

    // 0x140ca6d8b: mov r9, r8
    r9 = v4377;

    // 0x140ca6d9b: mov r8, rcx
    r8 = v4443;

    // 0x140ca6daf: mov rsi, rbx
    rsi = v4258;

    // 0x140ca6db2: xor rsi, rdx
    rsi = v4463;

    // 0x140ca6db9: mov rcx, rsi
    rcx = v4474;

    // 0x140ca6dc0: mov rdi, rsi
    rdi = v4474;

    // 0x140ca6dd4: mov r10, r9
    r10 = v4439;

    // 0x140ca6df3: mov rdx, r14
    rdx = v4554;

    // 0x140ca6dfb: or rcx, r8
    rcx = v4450;

    // 0x140ca6e0c: mov r8, rbx
    r8 = v4258;

    // 0x140ca6e0f: xor r8, rdi
    r8 = v4582;

    // 0x140ca6e16: mov rcx, r8
    rcx = v4593;

    // 0x140ca6e1d: mov r9, r8
    r9 = v4593;

    // 0x140ca6e4f: imul rdx, rcx
    rdx = v4558;

    // 0x140ca6e53: mov r9, rcx
    r9 = v4664;

    // 0x140ca6e5d: mov rsi, r8
    rsi = v4677;

    // 0x140ca6e69: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3188;

    // 0x140ca6e70: or rcx, r11
    rcx = v4058;

    // 0x140ca6e73: imul rsi, rcx
    rsi = v4697;

    // 0x140ca6e88: mov r10, r14
    r10 = v4554;

    // 0x140ca6e8b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3898;

    // 0x140ca6ea3: imul rsi, r9
    rsi = v4756;

    // 0x140ca6ea7: mov rax, r8
    rax = v4677;

    // 0x140ca6eb9: imul rdx, rcx
    rdx = v4780;

    // 0x140ca6ef8: sub r14, rbx
    r14 = v4554;

    // 0x140ca6efb: imul r14, r9
    r14 = v4874;

    // 0x140ca6f06: sub r15, rbx
    r15 = v4886;

    // 0x140ca6f0c: add r14, rbx
    r14 = v4882;

    // 0x140ca6f0f: imul r15, rcx
    r15 = v4896;

    // 0x140ca6f13: imul r8, r9
    r8 = v4835;

    // 0x140ca6f1a: imul r11, rcx
    r11 = v4920;

    // 0x140ca6f45: or r12, rax
    r12 = v4955;

    // 0x140ca6f48: mov rax, rdi
    rax = v4736;

    // 0x140ca6f5c: mov rbx, r9
    rbx = v4675;

    // 0x140ca6f63: imul rsi, r9
    rsi = v5015;

    // 0x140ca6f7b: imul rdx, rcx
    rdx = v5061;

    // 0x140ca6f86: mov rcx, r10
    rcx = v4738;

    // 0x140ca6f89: mov r12, qword ptr [rbp - 0x10]
    r12 = v2800;

    // 0x140ca6f9d: mov rsi, rcx
    rsi = v5098;

    // 0x140ca6faa: mov r9, qword ptr [rbp - 0x38]
    r9 = v2796;

    // 0x140ca6fc4: imul rdx, rbx
    rdx = v5129;

    // 0x140ca6fcb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3147;

    // 0x140ca6fcf: imul rdx, rsi
    rdx = v5106;

    // 0x140ca7000: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5200;

    // 0x140ca7005: mov rbx, rsi
    rbx = v5106;

    // 0x140ca700b: add rbx, rcx
    rbx = v5208;

    // 0x140ca700e: mov rax, qword ptr [rbp - 0x50]
    rax = v3259;

    // 0x140ca7018: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3218;

    // 0x140ca7020: sub rbx, r10
    rbx = v5222;

    // 0x140ca7023: add rax, r10
    rax = v5240;

    // 0x140ca7054: imul r10, rsi
    r10 = v5309;

    // 0x140ca708f: mov rdi, rcx
    rdi = v5374;

    // 0x140ca7092: mov r9, qword ptr [rbp - 0x28]
    r9 = v3466;

    // 0x140ca7096: imul rdx, r9
    rdx = v5348;

    // 0x140ca70a4: mov rax, qword ptr [rbp - 0x100]
    rax = v4243;

    // 0x140ca70ab: mov r12, rax
    r12 = v5392;

    // 0x140ca70ae: xor r12, r10
    r12 = v5390;

    // 0x140ca70b5: mov rcx, r12
    rcx = v5403;

    // 0x140ca70bc: mov rsi, r12
    rsi = v5403;

    // 0x140ca70e1: mov rdx, rax
    rdx = v5392;

    // 0x140ca70e4: mov rdi, rax
    rdi = v5392;

    // 0x140ca70e7: xor rdx, r10
    rdx = v5462;

    // 0x140ca70ee: mov rcx, rdx
    rcx = v5475;

    // 0x140ca70f5: mov rax, rdx
    rax = v5475;

    // 0x140ca7102: mov r8, rax
    r8 = v5504;

    // 0x140ca710f: mov rax, rdi
    rax = v5466;

    // 0x140ca7112: xor rax, rdx
    rax = v5513;

    // 0x140ca7119: mov rcx, rax
    rcx = v5524;

    // 0x140ca7120: mov r12, rax
    r12 = v5524;

    // 0x140ca7135: imul rbx, r9
    rbx = v5254;

    // 0x140ca717d: mov rax, rdi
    rax = v5466;

    // 0x140ca7180: xor rax, r9
    rax = v5647;

    // 0x140ca7187: mov rcx, rax
    rcx = v5658;

    // 0x140ca718e: mov r12, rax
    r12 = v5658;

    // 0x140ca71c8: mov eax, dword ptr [rax + r13]
    rax = t9;

    // 0x140ca71da: xor rdi, rdx
    rdi = v5755;

    // 0x140ca71e1: mov rcx, rdi
    rcx = v5764;

    // 0x140ca71e8: mov r13, rdi
    r13 = v5764;

    // 0x140ca720f: mov rax, qword ptr [rbp - 8]
    rax = v4932;

    // 0x140ca7213: mov r9d, dword ptr [r11 + rax]
    r9 = t9;

    // 0x140ca722c: mov rsi, rax
    rsi = v5856;

    // 0x140ca723d: mov r8, qword ptr [rbp - 0x78]
    r8 = v2945;

    // 0x140ca7241: mov rdx, r8
    rdx = v5878;

    // 0x140ca7244: xor rdx, rax
    rdx = v5876;

    // 0x140ca724b: mov rcx, rdx
    rcx = v5889;

    // 0x140ca7252: mov rdi, rdx
    rdi = v5889;

    // 0x140ca7272: mov rax, rdi
    rax = v5929;

    // 0x140ca7275: sub rax, r10
    rax = v5951;

    // 0x140ca728f: mov rsi, r8
    rsi = v5878;

    // 0x140ca7292: xor rsi, rax
    rsi = v5971;

    // 0x140ca7299: mov rcx, rsi
    rcx = v5982;

    // 0x140ca72a0: mov rdi, rsi
    rdi = v5982;

    // 0x140ca72aa: mov r13, qword ptr [rbp - 0x18]
    r13 = v3147;

    // 0x140ca72ae: imul rdx, r13
    rdx = v5963;

    // 0x140ca72b2: add rdx, r10
    rdx = v6013;

    // 0x140ca72c7: mov r15, qword ptr [rbp - 0x38]
    r15 = v2796;

    // 0x140ca72ce: mov r12, qword ptr [rbp - 0x30]
    r12 = v3218;

    // 0x140ca72e6: imul rax, rcx
    rax = v6080;

    // 0x140ca72ea: mov rcx, rdi
    rcx = v6036;

    // 0x140ca730a: mov r8, r9
    r8 = v5837;

    // 0x140ca730d: xor r8, rsi
    r8 = t10;

    // 0x140ca7310: imul r8, rsi
    r8 = t11;

    // 0x140ca7314: mov rcx, r8
    rcx = v6131;

    // 0x140ca7317: shr rcx, 0x3c
    rcx = t12;

    // 0x140ca731b: mov r10, r8
    r10 = v6131;

    // 0x140ca731e: shr r10, 0x20
    r10 = t13;

    // 0x140ca7322: shr r10, cl
    r10 = t14;

    // 0x140ca7325: xor r10, r8
    r10 = t15;

    // 0x140ca7332: mov r11, r9
    r11 = v5837;

    // 0x140ca7335: mov rbx, r9
    rbx = v5837;

    // 0x140ca7338: xor r11, r8
    r11 = t16;

    // 0x140ca733b: imul r11, r8
    r11 = t17;

    // 0x140ca733f: mov rcx, r11
    rcx = v6180;

    // 0x140ca7342: shr rcx, 0x3c
    rcx = t18;

    // 0x140ca7346: mov r9, r11
    r9 = v6180;

    // 0x140ca7349: shr r9, 0x20
    r9 = t19;

    // 0x140ca734d: shr r9, cl
    r9 = t20;

    // 0x140ca7350: imul r10, rsi
    r10 = t21;

    // 0x140ca7354: xor r9, r11
    r9 = t22;

    // 0x140ca7357: imul r9, r8
    r9 = t23;

    // 0x140ca735b: xor r9, r10
    r9 = t24;

    // 0x140ca7368: mov r8, rbx
    r8 = v6171;

    // 0x140ca736b: xor r8, rsi
    r8 = t25;

    // 0x140ca736e: imul r8, rsi
    r8 = t26;

    // 0x140ca7372: mov rcx, r8
    rcx = v6242;

    // 0x140ca7375: shr rcx, 0x3c
    rcx = t27;

    // 0x140ca7379: mov r11, r8
    r11 = v6242;

    // 0x140ca737c: shr r11, 0x20
    r11 = t28;

    // 0x140ca7380: shr r11, cl
    r11 = t29;

    // 0x140ca738d: xor rcx, r9
    rcx = t30;

    // 0x140ca7390: xor r11, r8
    r11 = t31;

    // 0x140ca7393: imul r11, rsi
    r11 = t32;

    // 0x140ca7397: xor r11, r10
    r11 = t33;

    // 0x140ca73a4: xor rsi, r11
    rsi = t34;

    // 0x140ca73a7: mov r8, qword ptr [rbp - 0x40]
    r8 = v4675;

    // 0x140ca73b2: imul rdi, r8
    rdi = v6112;

    // 0x140ca73b6: or rsi, rcx
    rsi = t35;

    // 0x140ca73b9: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4985;

    // 0x140ca73c0: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5036;

    // 0x140ca73cb: sete r8b
    r8 = t36;

    // 0x140ca73d9: mov r11, rbx
    r11 = v6171;

    // 0x140ca73dc: xor r11, r9
    r11 = t37;

    // 0x140ca73df: imul r11, r9
    r11 = t38;

    // 0x140ca73e3: mov rcx, r11
    rcx = v6357;

    // 0x140ca73e6: shr rcx, 0x3c
    rcx = t39;

    // 0x140ca73ea: mov r14, r11
    r14 = v6357;

    // 0x140ca73ed: shr r14, 0x20
    r14 = t40;

    // 0x140ca73f1: shr r14, cl
    r14 = t41;

    // 0x140ca73f4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5069;

    // 0x140ca7405: xor r14, r11
    r14 = t42;

    // 0x140ca7408: imul r14, r9
    r14 = t43;

    // 0x140ca740c: mov r9, r12
    r9 = v6058;

    // 0x140ca740f: and r9b, r8b
    r9 = t44;

    // 0x140ca7412: xor r14, r10
    r14 = t45;

    // 0x140ca7427: sete sil
    rsi = t46;

    // 0x140ca742b: movzx ecx, r9b
    rcx = t47;

    // 0x140ca742f: and esi, ecx
    rsi = t48;

    // 0x140ca7431: mov r9, rsi
    r9 = v6452;

    // 0x140ca743e: mov r8, rbx
    r8 = v6171;

    // 0x140ca7441: xor r8, rsi
    r8 = t49;

    // 0x140ca7444: imul r8, rsi
    r8 = t50;

    // 0x140ca7448: mov rcx, r8
    rcx = v6472;

    // 0x140ca744b: shr rcx, 0x3c
    rcx = t51;

    // 0x140ca744f: mov r11, r8
    r11 = v6472;

    // 0x140ca7452: shr r11, 0x20
    r11 = t52;

    // 0x140ca7456: shr r11, cl
    r11 = t53;

    // 0x140ca7459: xor r11, r8
    r11 = t54;

    // 0x140ca745c: imul r11, rsi
    r11 = t55;

    // 0x140ca7460: xor r11, r10
    r11 = t56;

    // 0x140ca746a: mov rcx, r11
    rcx = v6512;

    // 0x140ca746d: sub rcx, rdx
    rcx = t57;

    // 0x140ca7470: sub rcx, rax
    rcx = t58;

    // 0x140ca7473: sub rcx, rdi
    rcx = t59;

    // 0x140ca7480: add rsi, rcx
    rsi = t60;

    // 0x140ca7483: imul rsi, r9
    rsi = t61;

    // 0x140ca7487: mov rbx, r9
    rbx = v6459;

    // 0x140ca7496: add r8, rsi
    r8 = t62;

    // 0x140ca74a3: mov r14, qword ptr [rbp - 0x90]
    r14 = v3517;

    // 0x140ca74aa: xor r14, r11
    r14 = v6595;

    // 0x140ca74b1: mov rcx, r14
    rcx = v6606;

    // 0x140ca74b8: mov r9, r14
    r9 = v6606;

    // 0x140ca74bf: shr r9, cl
    r9 = v6621;

    // 0x140ca74cc: sub rcx, r8
    rcx = t63;

    // 0x140ca74e3: mov r8, qword ptr [rbp - 0x20]
    r8 = v3982;

    // 0x140ca74e7: mov rax, qword ptr [rbp - 0x28]
    rax = v3466;

    // 0x140ca74ee: mov rdi, r15
    rdi = v6054;

    // 0x140ca74f7: imul rcx, rax
    rcx = v6637;

    // 0x140ca74fb: mov r11, rax
    r11 = v6707;

    // 0x140ca7502: sub r9, rsi
    r9 = t64;

    // 0x140ca7505: sub r9, rcx
    r9 = t65;

    // 0x140ca7512: add rax, r9
    rax = t66;

    // 0x140ca751f: add rdx, rsi
    rdx = t67;

    // 0x140ca7522: add rdx, rcx
    rdx = t68;

    // 0x140ca752f: add rcx, rdx
    rcx = t69;

    // 0x140ca7532: imul rax, r8
    rax = v6744;

    // 0x140ca7536: add rcx, rax
    rcx = t70;

    // 0x140ca7547: mov rdx, r15
    rdx = v6054;

    // 0x140ca755c: mov r14, r15
    r14 = v6054;

    // 0x140ca7565: mov r12, qword ptr [rbp - 0x150]
    r12 = v4074;

    // 0x140ca756c: mov rax, r12
    rax = v6857;

    // 0x140ca7572: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3833;

    // 0x140ca7576: sub rdi, rax
    rdi = v6868;

    // 0x140ca7579: mov r10, qword ptr [rbp - 8]
    r10 = v5856;

    // 0x140ca757d: or r10, r13
    r10 = v6011;

    // 0x140ca7580: mov rcx, r10
    rcx = v6880;

    // 0x140ca7587: imul rcx, rdi
    rcx = v6870;

    // 0x140ca758b: mov r15, qword ptr [rbp - 0x138]
    r15 = v4855;

    // 0x140ca7595: add rax, rcx
    rax = v6900;

    // 0x140ca7598: sub rsi, rax
    rsi = t71;

    // 0x140ca759b: mov r9, qword ptr [rbp - 0x48]
    r9 = v6060;

    // 0x140ca759f: imul rsi, r9
    rsi = v6921;

    // 0x140ca75a3: add rcx, rsi
    rcx = t72;

    // 0x140ca75a6: sub rdi, rcx
    rdi = t73;

    // 0x140ca75ac: mov r13, r14
    r13 = v6840;

    // 0x140ca75b5: mov rdx, r12
    rdx = v6857;

    // 0x140ca75bb: sub rdx, rax
    rdx = t74;

    // 0x140ca75be: sub rdx, rsi
    rdx = t75;

    // 0x140ca75c1: add rsi, rax
    rsi = t76;

    // 0x140ca75c4: or rbx, r11
    rbx = t77;

    // 0x140ca75c7: mov rcx, rbx
    rcx = v7003;

    // 0x140ca75ca: mov r14, rbx
    r14 = v7003;

    // 0x140ca75cd: mov r11, qword ptr [rbp - 0x40]
    r11 = v6309;

    // 0x140ca75d1: or rcx, r11
    rcx = t78;

    // 0x140ca75d4: mov rax, rdi
    rax = v6943;

    // 0x140ca75d7: imul rax, rcx
    rax = t79;

    // 0x140ca75db: mov rbx, rcx
    rbx = v7016;

    // 0x140ca75e2: sub rdx, rax
    rdx = t80;

    // 0x140ca75e5: add rsi, rax
    rsi = t81;

    // 0x140ca75e8: imul rdx, r8
    rdx = v7042;

    // 0x140ca75ec: add rsi, rdx
    rsi = t82;

    // 0x140ca75f6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3846;

    // 0x140ca75fd: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3937;

    // 0x140ca7604: sub rdx, rdi
    rdx = t83;

    // 0x140ca760a: mov rsi, r13
    rsi = v6953;

    // 0x140ca7616: imul r10, rdx
    r10 = v7085;

    // 0x140ca761a: sub r15, rdi
    r15 = t84;

    // 0x140ca761d: sub r15, r10
    r15 = t85;

    // 0x140ca7620: mov r13, r9
    r13 = v6929;

    // 0x140ca7623: imul r15, r9
    r15 = v7131;

    // 0x140ca7627: add r15, r10
    r15 = t86;

    // 0x140ca762a: sub rdx, r15
    rdx = t87;

    // 0x140ca762d: imul rdx, rbx
    rdx = t88;

    // 0x140ca7631: lea rax, [r15 + rdi]
    rax = t89;

    // 0x140ca7635: add rax, rdx
    rax = t90;

    // 0x140ca7638: add rdx, r15
    rdx = t91;

    // 0x140ca763b: neg rdx
    rdx = t92;

    // 0x140ca763e: imul rdx, r8
    rdx = v7183;

    // 0x140ca7642: add rdx, rax
    rdx = t93;

    // 0x140ca764c: mov r9, qword ptr [rbp - 0x170]
    r9 = v3885;

    // 0x140ca7653: mov rcx, r9
    rcx = v7214;

    // 0x140ca7656: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3965;

    // 0x140ca765d: sub rcx, rdx
    rcx = v7216;

    // 0x140ca7660: mov rax, r13
    rax = v7139;

    // 0x140ca7663: mov r15, r13
    r15 = v7139;

    // 0x140ca766a: mov r13, rax
    r13 = v7232;

    // 0x140ca766d: or r13, r11
    r13 = v7239;

    // 0x140ca7673: mov rbx, r8
    rbx = v6691;

    // 0x140ca7676: or r13, r14
    r13 = t94;

    // 0x140ca7679: or r13, qword ptr [rbp - 8]
    r13 = v7257;

    // 0x140ca767d: imul r13, rcx
    r13 = t95;

    // 0x140ca7681: add r13, rdx
    r13 = v7271;

    // 0x140ca7684: mov r10, qword ptr [rbp - 0x88]
    r10 = v4642;

    // 0x140ca768b: or r10, qword ptr [rbp - 0xa0]
    r10 = v4443;

    // 0x140ca7696: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3872;

    // 0x140ca769d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2945;

    // 0x140ca76a1: sub rsi, rdi
    rsi = v7296;

    // 0x140ca76b1: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3188;

    // 0x140ca76b8: mov r8, rdx
    r8 = v7328;

    // 0x140ca76bb: or r8, rcx
    r8 = v7310;

    // 0x140ca76be: or r8, r11
    r8 = v7014;

    // 0x140ca76c8: or r8, r14
    r8 = t96;

    // 0x140ca76d2: imul rsi, r8
    rsi = t97;

    // 0x140ca76d6: add rsi, rdi
    rsi = v7382;

    // 0x140ca76e0: or r14, rbx
    r14 = t98;

    // 0x140ca76ea: or r10, qword ptr [rbp - 0x160]
    r10 = v4536;

    // 0x140ca76f4: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5839;

    // 0x140ca7702: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5721;

    // 0x140ca7709: or rsi, rdi
    rsi = v7443;

    // 0x140ca7719: or rax, r14
    rax = v7405;

    // 0x140ca7726: imul rcx, rax
    rcx = t99;

    // 0x140ca7734: add rax, rcx
    rax = t100;

    // 0x140ca7737: imul rax, qword ptr [rbp - 0x70]
    rax = t101;

    // 0x140ca7740: mov rax, r12
    rax = v6857;

    // 0x140ca7743: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3924;

    // 0x140ca774a: or rax, r8
    rax = v7526;

    // 0x140ca774d: lea rcx, [r12 + r8]
    rcx = v7526;

    // 0x140ca7751: mov rdx, rcx
    rdx = v7535;

    // 0x140ca7761: mov rsi, r8
    rsi = v7526;

    // 0x140ca7764: and rsi, rax
    rsi = t102;

    // 0x140ca7767: and rdx, rax
    rdx = t103;

    // 0x140ca776a: mov rdi, r8
    rdi = v7526;

    // 0x140ca776d: mov r10, r8
    r10 = v7526;

    // 0x140ca7770: shr rdi, 0x24
    rdi = t104;

    // 0x140ca7774: mov r14, r12
    r14 = v6857;

    // 0x140ca777e: or ebx, edi
    rbx = t105;

    // 0x140ca7783: adc r14d, edi
    r14 = t106;

    // 0x140ca778c: sbb r14d, ebx
    r14 = t107;

    // 0x140ca778f: shl r14, 0x24
    r14 = t108;

    // 0x140ca7793: or r14, rcx
    r14 = v7636;

    // 0x140ca77a0: mov r8, r9
    r8 = v7214;

    // 0x140ca77a3: mov rax, r9
    rax = v7214;

    // 0x140ca77a6: and rax, rsi
    rax = t109;

    // 0x140ca77a9: add rax, rax
    rax = t110;

    // 0x140ca77ac: add rsi, r9
    rsi = t111;

    // 0x140ca77af: mov rcx, rsi
    rcx = v7671;

    // 0x140ca77b2: sub rsi, rax
    rsi = t112;

    // 0x140ca77b5: mov rdx, r9
    rdx = v7214;

    // 0x140ca77c2: and rdx, rax
    rdx = t113;

    // 0x140ca77c5: and rcx, rax
    rcx = t114;

    // 0x140ca77c8: and rsi, rax
    rsi = t115;

    // 0x140ca77cb: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3911;

    // 0x140ca77d2: sub rdi, r14
    rdi = t116;

    // 0x140ca77d5: mov rax, rdi
    rax = v7716;

    // 0x140ca77d8: mov r9, rdi
    r9 = v7716;

    // 0x140ca77db: imul rax, qword ptr [rbp - 0x68]
    rax = v7724;

    // 0x140ca77e0: add r14, rax
    r14 = t117;

    // 0x140ca77e3: mov rdi, r8
    rdi = v7652;

    // 0x140ca77e6: shr rdi, 0x29
    rdi = t118;

    // 0x140ca77ea: shr r8, 0x28
    r8 = t119;

    // 0x140ca77ee: and r8d, 0x33f166
    r8 = t120;

    // 0x140ca77fa: seta bl
    rbx = t121;

    // 0x140ca77fd: or ebx, r8d
    rbx = t122;

    // 0x140ca7803: adc edi, 0
    rdi = t123;

    // 0x140ca7806: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5262;

    // 0x140ca780a: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5432;

    // 0x140ca7811: mov r8, qword ptr [rbp - 0x140]
    r8 = v5568;

    // 0x140ca781c: sub edi, ebx
    rdi = t124;

    // 0x140ca781e: add edi, 0x59f8b3
    rdi = t125;

    // 0x140ca7824: shl rdi, 0x29
    rdi = t126;

    // 0x140ca7828: sub rsi, r14
    rsi = t127;

    // 0x140ca782b: add rsi, rdi
    rsi = t128;

    // 0x140ca782e: imul rsi, r15
    rsi = v7856;

    // 0x140ca7832: add rax, rsi
    rax = t129;

    // 0x140ca7835: sub r9, rax
    r9 = t130;

    // 0x140ca783b: or eax, r10d
    rax = t131;

    // 0x140ca783e: lea r15d, [r12 + r10]
    r15 = t132;

    // 0x140ca7842: mov edi, r15d
    rdi = t132;

    // 0x140ca7848: imul r9, qword ptr [rbp - 0x58]
    r9 = t133;

    // 0x140ca7854: lea rax, [r14 + rsi]
    rax = t134;

    // 0x140ca7858: add rax, r9
    rax = t135;

    // 0x140ca7869: and edi, edx
    rdi = t136;

    // 0x140ca786e: mov rax, r10
    rax = v7567;

    // 0x140ca7871: mov rcx, r10
    rcx = v7567;

    // 0x140ca7874: shr rax, 0x1b
    rax = t137;

    // 0x140ca7878: mov r8, r12
    r8 = v6857;

    // 0x140ca7885: lea r10d, [r8 + rax]
    r10 = t138;

    // 0x140ca7889: or r8d, eax
    r8 = t139;

    // 0x140ca7891: seta r11b
    r11 = t140;

    // 0x140ca789a: seta bl
    rbx = t141;

    // 0x140ca789d: add r10d, r11d
    r10 = t142;

    // 0x140ca78a0: mov edi, r10d
    rdi = t142;

    // 0x140ca78a3: and edi, edx
    rdi = t143;

    // 0x140ca78a5: sub r10d, r8d
    r10 = t144;

    // 0x140ca78a8: sub r10d, ebx
    r10 = t145;

    // 0x140ca78ab: and edx, r10d
    rdx = t146;

    // 0x140ca78ae: shl r10, 0x1b
    r10 = t147;

    // 0x140ca78b2: or r15, r10
    r15 = v8088;

    // 0x140ca78b5: shr rcx, 0x36
    rcx = t148;

    // 0x140ca78c7: or r10d, ecx
    r10 = t149;

    // 0x140ca78cf: seta cl
    rcx = t150;

    // 0x140ca78d2: add eax, r11d
    rax = t151;

    // 0x140ca78dd: sete r9b
    r9 = t152;

    // 0x140ca78e1: and r9d, r11d
    r9 = t153;

    // 0x140ca78e4: or r9d, ecx
    r9 = t154;

    // 0x140ca78eb: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2673;

    // 0x140ca78f2: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6798;

    // 0x140ca78f9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7062;

    // 0x140ca7904: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7195;

    // 0x140ca790f: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7386;

    // 0x140ca7921: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7509;

    // 0x140ca792c: mov rdx, rcx
    rdx = v8210;

    // 0x140ca792f: seta al
    rax = t155;

    // 0x140ca7932: add r8d, ebx
    r8 = t156;

    // 0x140ca7935: neg r8d
    r8 = t157;

    // 0x140ca7941: sete cl
    rcx = t158;

    // 0x140ca7944: and ecx, ebx
    rcx = t159;

    // 0x140ca7946: or ecx, eax
    rcx = t160;

    // 0x140ca7948: add ecx, r10d
    rcx = t161;

    // 0x140ca794b: add r12d, dword ptr [rbp - 0xd0]
    r12 = t162;

    // 0x140ca7952: add r12d, r9d
    r12 = t163;

    // 0x140ca7955: sub r12d, ecx
    r12 = t164;

    // 0x140ca7962: and rax, r15
    rax = t165;

    // 0x140ca7965: sub rax, r14
    rax = t166;

    // 0x140ca7968: shl r12, 0x36
    r12 = t167;

    // 0x140ca796c: add rax, r12
    rax = t168;

    // 0x140ca796f: sub rax, rsi
    rax = t169;

    // 0x140ca7972: sub rax, qword ptr [rbp - 0xd8]
    rax = t170;

    // 0x140ca7979: imul rax, qword ptr [rbp - 0x20]
    rax = v8418;

    // 0x140ca797e: add rax, qword ptr [rbp - 0x50]
    rax = t171;

    // 0x140ca7989: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2945;

    // 0x140ca798d: mov rax, rdi
    rax = v8449;

    // 0x140ca7990: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6171;

    // 0x140ca7997: sub rax, rcx
    rax = t172;

    // 0x140ca799a: imul rax, qword ptr [rbp - 0x88]
    rax = t173;

    // 0x140ca79a2: add rax, rcx
    rax = t174;

    // 0x140ca79b6: mov rax, rdi
    rax = v8449;

    // 0x140ca79b9: xor rdi, rsi
    rdi = v8486;

    // 0x140ca79c0: mov rcx, rdi
    rcx = v8497;

    // 0x140ca79c7: mov rdx, rdi
    rdx = v8497;

    // 0x140ca79f4: xor rax, rsi
    rax = v8557;

    // 0x140ca79fb: mov rcx, rax
    rcx = v8566;

    // 0x140ca7a02: mov rdi, rax
    rdi = v8566;

    // 0x140ca7a23: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3937;

    // 0x140ca7a2a: mov rdx, r9
    rdx = v8622;

    // 0x140ca7a2d: sub rdx, rcx
    rdx = t175;

    // 0x140ca7a3e: imul rdi, rdx
    rdi = t176;

    // 0x140ca7a4c: add rbx, rdi
    rbx = t177;

    // 0x140ca7a4f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5583;

    // 0x140ca7a56: mov rax, qword ptr [rbp - 0x168]
    rax = v5929;

    // 0x140ca7a6d: mov rax, qword ptr [rbp - 0x18]
    rax = v3147;

    // 0x140ca7a71: imul r10, rax
    r10 = v8666;

    // 0x140ca7a78: mov rcx, qword ptr [rbp - 0x158]
    rcx = v6036;

    // 0x140ca7a99: mov r11, qword ptr [rbp - 8]
    r11 = v5856;

    // 0x140ca7aab: add rcx, r14
    rcx = v8716;

    // 0x140ca7aae: imul rcx, rax
    rcx = v8718;

    // 0x140ca7ab2: mov rdx, rcx
    rdx = v8726;

    // 0x140ca7ab9: mov rax, qword ptr [rbp - 0x10]
    rax = v7450;

    // 0x140ca7abd: imul rax, r9
    rax = v8622;

    // 0x140ca7acb: mov rsi, rax
    rsi = v8745;

    // 0x140ca7ace: imul rax, rcx
    rax = t178;

    // 0x140ca7ad6: add rbx, rax
    rbx = t179;

    // 0x140ca7ad9: mov r9, qword ptr [rbp - 0x40]
    r9 = v6309;

    // 0x140ca7add: imul rbx, r9
    rbx = v8768;

    // 0x140ca7ae1: imul r8, r9
    r8 = v8700;

    // 0x140ca7b03: imul r12, qword ptr [rbp - 0x48]
    r12 = v8802;

    // 0x140ca7b0e: imul r15, r9
    r15 = v8822;

    // 0x140ca7b12: or r9, qword ptr [rbp - 0xe0]
    r9 = v8776;

    // 0x140ca7b19: or r9, qword ptr [rbp - 0xb0]
    r9 = v8834;

    // 0x140ca7b2a: mov rax, qword ptr [rbp - 0x188]
    rax = v2794;

    // 0x140ca7b31: imul r13, rax
    r13 = t180;

    // 0x140ca7b35: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8528;

    // 0x140ca7b39: sub rax, rcx
    rax = t181;

    // 0x140ca7b46: add rax, rdi
    rax = t182;

    // 0x140ca7b49: or r9, qword ptr [rbp - 0x60]
    r9 = t183;

    // 0x140ca7b4d: imul r9, rax
    r9 = t184;

    // 0x140ca7b51: sub r13, r9
    r13 = t185;

    // 0x140ca7b54: sub r13, rcx
    r13 = t186;

    // 0x140ca7b57: add r13, rdi
    r13 = t187;

    // 0x140ca7b5a: imul r13, qword ptr [rbp - 0x28]
    r13 = v8903;

    // 0x140ca7b5f: sub rax, r13
    rax = t188;

    // 0x140ca7b62: sub rax, r9
    rax = t189;

    // 0x140ca7b65: add r9, rcx
    r9 = t190;

    // 0x140ca7b68: add r9, r13
    r9 = t191;

    // 0x140ca7b75: add rcx, r9
    rcx = t192;

    // 0x140ca7b78: mov r9, qword ptr [rbp - 0x20]
    r9 = v7255;

    // 0x140ca7b7c: imul rax, r9
    rax = v8923;

    // 0x140ca7b80: add rcx, rax
    rcx = t193;

    // 0x140ca7b83: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2673;

    // 0x140ca7b9e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3937;

    // 0x140ca7ba5: imul rax, rcx
    rax = t194;

    // 0x140ca7bb3: imul rsi, rdi
    rsi = t195;

    // 0x140ca7bb7: add rsi, rax
    rsi = t196;

    // 0x140ca7bba: imul rcx, rdi
    rcx = t197;

    // 0x140ca7bbe: add rcx, qword ptr [rbp - 0x10]
    rcx = t198;

    // 0x140ca7bc2: add rsi, rbx
    rsi = t199;

    // 0x140ca7bc5: sub rcx, rbx
    rcx = t200;

    // 0x140ca7bc8: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t201;

    // 0x140ca7bd0: add rcx, rsi
    rcx = t202;

    // 0x140ca7bda: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3950;

    // 0x140ca7be1: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4243;

    // 0x140ca7be8: sub rcx, rdx
    rcx = v9064;

    // 0x140ca7beb: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6880;

    // 0x140ca7bef: imul rsi, rcx
    rsi = v9068;

    // 0x140ca7bf3: mov rax, qword ptr [rbp - 0x180]
    rax = v3859;

    // 0x140ca7bfa: sub rax, rdx
    rax = v9082;

    // 0x140ca7bfd: sub rax, rsi
    rax = t203;

    // 0x140ca7c00: imul rax, qword ptr [rbp - 0x48]
    rax = v9092;

    // 0x140ca7c05: add rax, rsi
    rax = t204;

    // 0x140ca7c08: sub rcx, rax
    rcx = t205;

    // 0x140ca7c0b: imul rcx, qword ptr [rbp - 0x58]
    rcx = t206;

    // 0x140ca7c10: add rdx, rax
    rdx = v9104;

    // 0x140ca7c13: add rdx, rcx
    rdx = t207;

    // 0x140ca7c16: add rcx, rax
    rcx = t208;

    // 0x140ca7c19: neg rcx
    rcx = t209;

    // 0x140ca7c1c: imul rcx, r9
    rcx = v9148;

    // 0x140ca7c20: add rcx, rdx
    rcx = t210;

    // 0x140ca7c2d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6512;

    // 0x140ca7c34: sub rcx, r8
    rcx = t211;

    // 0x140ca7c41: add rax, rcx
    rax = t212;

    // 0x140ca7c44: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6459;

    // 0x140ca7c48: imul rax, rsi
    rax = t213;

    // 0x140ca7c4c: add rax, r8
    rax = t214;

    // 0x140ca7c59: sub rcx, rax
    rcx = t215;

    // 0x140ca7c5c: add rax, qword ptr [rbp - 0x108]
    rax = t216;

    // 0x140ca7c6d: add rdx, rax
    rdx = t217;

    // 0x140ca7c70: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6707;

    // 0x140ca7c74: imul rcx, rdi
    rcx = v9223;

    // 0x140ca7c78: add rdx, rcx
    rdx = t218;

    // 0x140ca7c92: imul rax, rsi
    rax = t219;

    // 0x140ca7c96: sub r14, rax
    r14 = t220;

    // 0x140ca7ca3: add rcx, r14
    rcx = t221;

    // 0x140ca7ca6: imul rcx, rdi
    rcx = v9306;

    // 0x140ca7caa: sub r14, rcx
    r14 = t222;

    // 0x140ca7cb7: add rdx, r14
    rdx = t223;

    // 0x140ca7cba: imul rdx, r9
    rdx = v9328;

    // 0x140ca7cbe: add r11, qword ptr [rbp - 0xf0]
    r11 = v3314;

    // 0x140ca7ccf: add r11, rax
    r11 = t224;

    // 0x140ca7cd2: add r11, rcx
    r11 = t225;

    // 0x140ca7cd5: add r11, rdx
    r11 = t226;

    // 0x140ca7ce2: add rax, r11
    rax = t227;

    // 0x140ca7ce5: add rax, qword ptr [rbp - 0x30]
    rax = t228;

    // 0x140ca7ce9: mov r12, r13
    r12 = v8971;

    // 0x140ca7cf3: pop rbp
    rbp = v2057;

    // 0x1403c94e1: mov rsp, r12
    rsp = v9414;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8225;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8238;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8251;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7275;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8430;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8467;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8963;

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
    rbx = v9045;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9160;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9448;

    // 0x14014ff7b: mov rax, rcx
    rax = v9442;

    // 0x14014ff88: mov r10, rsi
    r10 = v9576;

    // 0x14014ff8b: imul r10, r8
    r10 = t229;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9584;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t230;

    // 0x14014ff96: mov rcx, r10
    rcx = v9584;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t231;

    // 0x14014ff9d: shr rbx, cl
    rbx = t232;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9498;

    // 0x14014ffa3: xor rbx, r10
    rbx = t233;

    // 0x14014ffa6: imul rbx, r8
    rbx = t234;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t235;

    // 0x14014ffad: shl rax, 0x30
    rax = t236;

    // 0x14014ffb1: or rax, r9
    rax = t237;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t238;

    // 0x14014ffc9: neg rcx
    rcx = t239;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t240;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t241;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t242;

    // 0x14014fff8: imul rdx, rbx
    rdx = t243;

    // 0x140150003: sub r9, rdx
    r9 = t244;

    // 0x140150006: mov rdx, rax
    rdx = v9640;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee77 = t252;
    *(uint8_t*)0x7fff001fee76 = t253;
    *(uint8_t*)0x7fff001fee75 = t254;
    *(uint8_t*)0x7fff001fee74 = t255;
    *(uint8_t*)0x7fff001fee73 = t256;
    *(uint8_t*)0x7fff001fee72 = t257;
    *(uint8_t*)0x7fff001fee71 = t258;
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
    *(uint8_t*)0x7fff001fee97 = t259;
    *(uint8_t*)0x7fff001fee96 = t260;
    *(uint8_t*)0x7fff001fee95 = t261;
    *(uint8_t*)0x7fff001fee94 = t262;
    *(uint8_t*)0x7fff001fee93 = t263;
    *(uint8_t*)0x7fff001fee92 = t264;
    *(uint8_t*)0x7fff001fee91 = t265;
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
    *(uint8_t*)0x7fff001feecf = t266;
    *(uint8_t*)0x7fff001feece = t267;
    *(uint8_t*)0x7fff001feecd = t268;
    *(uint8_t*)0x7fff001feecc = t269;
    *(uint8_t*)0x7fff001feecb = t270;
    *(uint8_t*)0x7fff001feeca = t271;
    *(uint8_t*)0x7fff001feec9 = t272;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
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
    *(uint8_t*)0x7fff001fef2f = t280;
    *(uint8_t*)0x7fff001fef2e = t281;
    *(uint8_t*)0x7fff001fef2d = t282;
    *(uint8_t*)0x7fff001fef2c = t283;
    *(uint8_t*)0x7fff001fef2b = t284;
    *(uint8_t*)0x7fff001fef2a = t285;
    *(uint8_t*)0x7fff001fef29 = t286;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t287;
    *(uint8_t*)0x7fff001fef3e = t288;
    *(uint8_t*)0x7fff001fef3d = t289;
    *(uint8_t*)0x7fff001fef3c = t290;
    *(uint8_t*)0x7fff001fef3b = t291;
    *(uint8_t*)0x7fff001fef3a = t292;
    *(uint8_t*)0x7fff001fef39 = t293;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t294;
    *(uint8_t*)0x7fff001fef46 = t295;
    *(uint8_t*)0x7fff001fef45 = t296;
    *(uint8_t*)0x7fff001fef44 = t297;
    *(uint8_t*)0x7fff001fef43 = t298;
    *(uint8_t*)0x7fff001fef42 = t299;
    *(uint8_t*)0x7fff001fef41 = t300;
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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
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
    *(uint8_t*)0x7fff001fef97 = t308;
    *(uint8_t*)0x7fff001fef96 = t309;
    *(uint8_t*)0x7fff001fef95 = t310;
    *(uint8_t*)0x7fff001fef94 = t311;
    *(uint8_t*)0x7fff001fef93 = t312;
    *(uint8_t*)0x7fff001fef92 = t313;
    *(uint8_t*)0x7fff001fef91 = t314;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t315;
    *(uint8_t*)0x7fff001fef9e = t316;
    *(uint8_t*)0x7fff001fef9d = t317;
    *(uint8_t*)0x7fff001fef9c = t318;
    *(uint8_t*)0x7fff001fef9b = t319;
    *(uint8_t*)0x7fff001fef9a = t320;
    *(uint8_t*)0x7fff001fef99 = t321;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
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

    // 0x1404329de: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417e3968: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417e3979: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ca682f: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ca6894: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = t329;
    *(uint8_t*)0x7fff001fecae = t330;
    *(uint8_t*)0x7fff001fecad = t331;
    *(uint8_t*)0x7fff001fecac = t332;
    *(uint8_t*)0x7fff001fecab = t333;
    *(uint8_t*)0x7fff001fecaa = t334;
    *(uint8_t*)0x7fff001feca9 = t335;
    *(uint64_t*)0x7fff001feca8 = v2794;

    // 0x140ca691a: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2881;

    // 0x140ca6944: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2945;

    // 0x140ca6974: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ca6988: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3147;

    // 0x140ca6998: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x27775003c229aa53;

    // 0x140ca699f: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3188;

    // 0x140ca69b3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x27775003c229aa54;

    // 0x140ca69c4: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2800;

    // 0x140ca69db: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3259;

    // 0x140ca69e5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t336;
    *(uint8_t*)0x7fff001fee16 = t337;
    *(uint8_t*)0x7fff001fee15 = t338;
    *(uint8_t*)0x7fff001fee14 = t339;
    *(uint8_t*)0x7fff001fee13 = t340;
    *(uint8_t*)0x7fff001fee12 = t341;
    *(uint8_t*)0x7fff001fee11 = t342;
    *(uint64_t*)0x7fff001fee10 = v3286;

    // 0x140ca6a1f: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3348;

    // 0x140ca6a26: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3314;

    // 0x140ca6a2d: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x140ca6a40: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3218;

    // 0x140ca6a58: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x25dfebf9b8cf1c2;

    // 0x140ca6a5b: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2796;

    // 0x140ca6a62: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3466;

    // 0x140ca6a6c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3481;

    // 0x140ca6b06: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3517;

    // 0x140ca6b2f: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3627;

    // 0x140ca6b80: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ca6b8d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x7e;
    *(uint8_t*)0x7fff001fed2e = 0x7f;
    *(uint8_t*)0x7fff001fed2d = 0xde;
    *(uint8_t*)0x7fff001fed2c = 0x76;
    *(uint8_t*)0x7fff001fed2b = 0x7a;
    *(uint8_t*)0x7fff001fed2a = 0x2b;
    *(uint8_t*)0x7fff001fed29 = 0x3e;
    *(uint64_t*)0x7fff001fed28 = v3820;

    // 0x140ca6b98: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t343;
    *(uint8_t*)0x7fff001fedce = t344;
    *(uint8_t*)0x7fff001fedcd = t345;
    *(uint8_t*)0x7fff001fedcc = t346;
    *(uint8_t*)0x7fff001fedcb = t347;
    *(uint8_t*)0x7fff001fedca = t348;
    *(uint8_t*)0x7fff001fedc9 = t349;
    *(uint64_t*)0x7fff001fedc8 = v3833;

    // 0x140ca6ba0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t350;
    *(uint8_t*)0x7fff001fed76 = t351;
    *(uint8_t*)0x7fff001fed75 = t352;
    *(uint8_t*)0x7fff001fed74 = t353;
    *(uint8_t*)0x7fff001fed73 = t354;
    *(uint8_t*)0x7fff001fed72 = t355;
    *(uint8_t*)0x7fff001fed71 = t356;
    *(uint64_t*)0x7fff001fed70 = v3846;

    // 0x140ca6bab: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v3859;

    // 0x140ca6bb6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t357;
    *(uint8_t*)0x7fff001fed6e = t358;
    *(uint8_t*)0x7fff001fed6d = t359;
    *(uint8_t*)0x7fff001fed6c = t360;
    *(uint8_t*)0x7fff001fed6b = t361;
    *(uint8_t*)0x7fff001fed6a = t362;
    *(uint8_t*)0x7fff001fed69 = t363;
    *(uint64_t*)0x7fff001fed68 = v3872;

    // 0x140ca6bc4: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t364;
    *(uint8_t*)0x7fff001fecc6 = t365;
    *(uint8_t*)0x7fff001fecc5 = t366;
    *(uint8_t*)0x7fff001fecc4 = t367;
    *(uint8_t*)0x7fff001fecc3 = t368;
    *(uint8_t*)0x7fff001fecc2 = t369;
    *(uint8_t*)0x7fff001fecc1 = t370;
    *(uint64_t*)0x7fff001fecc0 = v3885;

    // 0x140ca6bd2: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3898;

    // 0x140ca6bdd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t371;
    *(uint8_t*)0x7fff001fed5e = t372;
    *(uint8_t*)0x7fff001fed5d = t373;
    *(uint8_t*)0x7fff001fed5c = t374;
    *(uint8_t*)0x7fff001fed5b = t375;
    *(uint8_t*)0x7fff001fed5a = t376;
    *(uint8_t*)0x7fff001fed59 = t377;
    *(uint64_t*)0x7fff001fed58 = v3911;

    // 0x140ca6beb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t378;
    *(uint8_t*)0x7fff001fed66 = t379;
    *(uint8_t*)0x7fff001fed65 = t380;
    *(uint8_t*)0x7fff001fed64 = t381;
    *(uint8_t*)0x7fff001fed63 = t382;
    *(uint8_t*)0x7fff001fed62 = t383;
    *(uint8_t*)0x7fff001fed61 = t384;
    *(uint64_t*)0x7fff001fed60 = v3924;

    // 0x140ca6bf9: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t385;
    *(uint8_t*)0x7fff001fed7e = t386;
    *(uint8_t*)0x7fff001fed7d = t387;
    *(uint8_t*)0x7fff001fed7c = t388;
    *(uint8_t*)0x7fff001fed7b = t389;
    *(uint8_t*)0x7fff001fed7a = t390;
    *(uint8_t*)0x7fff001fed79 = t391;
    *(uint64_t*)0x7fff001fed78 = v3937;

    // 0x140ca6c07: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t392;
    *(uint8_t*)0x7fff001fecbe = t393;
    *(uint8_t*)0x7fff001fecbd = t394;
    *(uint8_t*)0x7fff001fecbc = t395;
    *(uint8_t*)0x7fff001fecbb = t396;
    *(uint8_t*)0x7fff001fecba = t397;
    *(uint8_t*)0x7fff001fecb9 = t398;
    *(uint64_t*)0x7fff001fecb8 = v3950;

    // 0x140ca6c16: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3965;

    // 0x140ca6c2f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3982;

    // 0x140ca6c69: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4074;

    // 0x140ca6cf0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4243;

    // 0x140ca6d0b: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4262;

    // 0x140ca6d20: cmp rdx, rsi
    *(bytes<0>*)<sym> = v4282;

    // 0x140ca6d9e: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4443;

    // 0x140ca6dd7: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4439;

    // 0x140ca6de8: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4536;

    // 0x140ca6e3e: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4642;

    // 0x140ca6e77: mov dword ptr [rsi + rax], r13d
    *(uint8_t*)0x7fff001fed3b = t389;
    *(uint8_t*)0x7fff001fed3a = t390;
    *(uint8_t*)0x7fff001fed39 = t391;
    *(uint8_t*)0x7fff001fed38 = t399;
    *(uint32_t*)0x7fff001fed38 = t400;

    // 0x140ca6ef1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x2d;
    *(uint8_t*)0x7fff001fecfe = 0xc;
    *(uint8_t*)0x7fff001fecfd = 0x74;
    *(uint8_t*)0x7fff001fecfc = 0x63;
    *(uint8_t*)0x7fff001fecfb = 0x5f;
    *(uint8_t*)0x7fff001fecfa = 0x83;
    *(uint8_t*)0x7fff001fecf9 = 0xaa;
    *(uint64_t*)0x7fff001fecf8 = v4855;

    // 0x140ca6f21: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4932;

    // 0x140ca6f36: cmp rax, qword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = v4955;

    // 0x140ca6f52: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4985;

    // 0x140ca6f5f: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4675;

    // 0x140ca6f67: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xed;
    *(uint64_t*)0x7fff001fed20 = v5036;

    // 0x140ca6f7f: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5069;

    // 0x140ca7026: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5262;

    // 0x140ca70c9: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x14;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v5432;

    // 0x140ca7139: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x2;
    *(uint64_t*)0x7fff001fecf0 = v5568;

    // 0x140ca7143: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x9c;
    *(uint8_t*)0x7fff001fed8e = 0xae;
    *(uint8_t*)0x7fff001fed8d = 0xd4;
    *(uint8_t*)0x7fff001fed8c = 0xc8;
    *(uint8_t*)0x7fff001fed8b = 0xb4;
    *(uint8_t*)0x7fff001fed8a = 0x7e;
    *(uint8_t*)0x7fff001fed89 = 0xa4;
    *(uint64_t*)0x7fff001fed88 = v5583;

    // 0x140ca716c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5634;

    // 0x140ca71b4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5721;

    // 0x140ca71c8: mov eax, dword ptr [rax + r13]
    *(bytes<0>*)<sym> = t400;

    // 0x140ca71f2: mov dword ptr [r15 + r14], eax
    *(uint8_t*)0x7fff001fed3b = t389;
    *(uint8_t*)0x7fff001fed3a = t390;
    *(uint8_t*)0x7fff001fed39 = t391;
    *(uint8_t*)0x7fff001fed38 = t399;
    *(uint32_t*)0x7fff001fed38 = v5750;

    // 0x140ca720c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdcac2eee7dedef1a;

    // 0x140ca721a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5839;

    // 0x140ca722f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5856;

    // 0x140ca7267: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x7;
    *(uint8_t*)0x7fff001fecce = 0xb3;
    *(uint8_t*)0x7fff001feccd = 0xaf;
    *(uint8_t*)0x7fff001feccc = 0x57;
    *(uint8_t*)0x7fff001feccb = 0xef;
    *(uint8_t*)0x7fff001fecca = 0x4d;
    *(uint8_t*)0x7fff001fecc9 = 0xd6;
    *(uint64_t*)0x7fff001fecc8 = v5929;

    // 0x140ca72c0: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xaa;
    *(uint8_t*)0x7fff001fecde = 0xaf;
    *(uint8_t*)0x7fff001fecdd = 0x1b;
    *(uint8_t*)0x7fff001fecdc = 0x4f;
    *(uint8_t*)0x7fff001fecdb = 0x70;
    *(uint8_t*)0x7fff001fecda = 0x1c;
    *(uint8_t*)0x7fff001fecd9 = 0x5e;
    *(uint64_t*)0x7fff001fecd8 = v6036;

    // 0x140ca72d5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6060;

    // 0x140ca73ae: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6309;

    // 0x140ca73fb: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x7fff001fed3b = t389;
    *(uint8_t*)0x7fff001fed3a = t390;
    *(uint8_t*)0x7fff001fed39 = t391;
    *(uint8_t*)0x7fff001fed38 = t399;
    *(uint32_t*)0x7fff001fed38 = v5750;

    // 0x140ca73fe: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t401;
    *(uint8_t*)0x7fff001fed06 = t402;
    *(uint8_t*)0x7fff001fed05 = t403;
    *(uint8_t*)0x7fff001fed04 = t404;
    *(uint8_t*)0x7fff001fed03 = t389;
    *(uint8_t*)0x7fff001fed02 = t390;
    *(uint8_t*)0x7fff001fed01 = t391;
    *(uint64_t*)0x7fff001fed00 = v6171;

    // 0x140ca741f: cmp r14, rcx
    *(bytes<0>*)<sym> = t405;

    // 0x140ca742b: movzx ecx, r9b
    *(bytes<0>*)<sym> = t406;
    *(bytes<0>*)<sym> = t407;

    // 0x140ca742f: and esi, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x140ca7463: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t409;
    *(uint8_t*)0x7fff001fed9e = t410;
    *(uint8_t*)0x7fff001fed9d = t411;
    *(uint8_t*)0x7fff001fed9c = t412;
    *(uint8_t*)0x7fff001fed9b = t413;
    *(uint8_t*)0x7fff001fed9a = t414;
    *(uint8_t*)0x7fff001fed99 = t415;
    *(uint64_t*)0x7fff001fed98 = v6512;

    // 0x140ca748a: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t416;
    *(uint8_t*)0x7fff001fedd6 = t417;
    *(uint8_t*)0x7fff001fedd5 = t418;
    *(uint8_t*)0x7fff001fedd4 = t419;
    *(uint8_t*)0x7fff001fedd3 = t420;
    *(uint8_t*)0x7fff001fedd2 = t421;
    *(uint8_t*)0x7fff001fedd1 = t422;
    *(uint64_t*)0x7fff001fedd0 = v6459;

    // 0x140ca74fe: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6707;

    // 0x140ca7539: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t423;
    *(uint8_t*)0x7fff001fee06 = t424;
    *(uint8_t*)0x7fff001fee05 = t425;
    *(uint8_t*)0x7fff001fee04 = t426;
    *(uint8_t*)0x7fff001fee03 = t427;
    *(uint8_t*)0x7fff001fee02 = t428;
    *(uint8_t*)0x7fff001fee01 = t429;
    *(uint64_t*)0x7fff001fee00 = v6798;

    // 0x140ca7583: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6880;

    // 0x140ca75de: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t430;
    *(uint8_t*)0x7fff001fedde = t431;
    *(uint8_t*)0x7fff001feddd = t432;
    *(uint8_t*)0x7fff001feddc = t433;
    *(uint8_t*)0x7fff001feddb = t434;
    *(uint8_t*)0x7fff001fedda = t435;
    *(uint8_t*)0x7fff001fedd9 = t436;
    *(uint64_t*)0x7fff001fedd8 = v7016;

    // 0x140ca75ef: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t437;
    *(uint8_t*)0x7fff001feda6 = t438;
    *(uint8_t*)0x7fff001feda5 = t439;
    *(uint8_t*)0x7fff001feda4 = t440;
    *(uint8_t*)0x7fff001feda3 = t441;
    *(uint8_t*)0x7fff001feda2 = t442;
    *(uint8_t*)0x7fff001feda1 = t443;
    *(uint64_t*)0x7fff001feda0 = v7062;

    // 0x140ca7645: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t444;
    *(uint8_t*)0x7fff001fed76 = t445;
    *(uint8_t*)0x7fff001fed75 = t446;
    *(uint8_t*)0x7fff001fed74 = t447;
    *(uint8_t*)0x7fff001fed73 = t448;
    *(uint8_t*)0x7fff001fed72 = t449;
    *(uint8_t*)0x7fff001fed71 = t450;
    *(uint64_t*)0x7fff001fed70 = v7195;

    // 0x140ca76aa: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7310;

    // 0x140ca76c1: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7255;

    // 0x140ca76cb: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t451;
    *(uint8_t*)0x7fff001fedae = t452;
    *(uint8_t*)0x7fff001fedad = t453;
    *(uint8_t*)0x7fff001fedac = t454;
    *(uint8_t*)0x7fff001fedab = t455;
    *(uint8_t*)0x7fff001fedaa = t456;
    *(uint8_t*)0x7fff001feda9 = t457;
    *(uint64_t*)0x7fff001feda8 = v7364;

    // 0x140ca76d9: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t458;
    *(uint8_t*)0x7fff001fed6e = t459;
    *(uint8_t*)0x7fff001fed6d = t460;
    *(uint8_t*)0x7fff001fed6c = t461;
    *(uint8_t*)0x7fff001fed6b = t462;
    *(uint8_t*)0x7fff001fed6a = t463;
    *(uint8_t*)0x7fff001fed69 = t464;
    *(uint64_t*)0x7fff001fed68 = v7386;

    // 0x140ca76e3: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t465;
    *(uint8_t*)0x7fff001fed96 = t466;
    *(uint8_t*)0x7fff001fed95 = t467;
    *(uint8_t*)0x7fff001fed94 = t468;
    *(uint8_t*)0x7fff001fed93 = t469;
    *(uint8_t*)0x7fff001fed92 = t470;
    *(uint8_t*)0x7fff001fed91 = t471;
    *(uint64_t*)0x7fff001fed90 = v7405;

    // 0x140ca770c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7450;

    // 0x140ca773c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t472;
    *(uint8_t*)0x7fff001fedc6 = t473;
    *(uint8_t*)0x7fff001fedc5 = t474;
    *(uint8_t*)0x7fff001fedc4 = t475;
    *(uint8_t*)0x7fff001fedc3 = t476;
    *(uint8_t*)0x7fff001fedc2 = t477;
    *(uint8_t*)0x7fff001fedc1 = t478;
    *(uint64_t*)0x7fff001fedc0 = v7509;

    // 0x140ca777e: or ebx, edi
    *(bytes<0>*)<sym> = t479;

    // 0x140ca7780: cmp rdx, rsi
    *(bytes<0>*)<sym> = t480;

    // 0x140ca7783: adc r14d, edi
    *(bytes<0>*)<sym> = t481;

    // 0x140ca7789: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7558;

    // 0x140ca778c: sbb r14d, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x140ca77ee: and r8d, 0x33f166
    *(bytes<0>*)<sym> = t483;

    // 0x140ca77f7: cmp rsi, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x140ca77fd: or ebx, r8d
    *(bytes<0>*)<sym> = t485;

    // 0x140ca7800: cmp rcx, rdx
    *(bytes<0>*)<sym> = t486;

    // 0x140ca7803: adc edi, 0
    *(bytes<0>*)<sym> = t487;

    // 0x140ca7818: mov qword ptr [r8 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7808;

    // 0x140ca781c: sub edi, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x140ca781e: add edi, 0x59f8b3
    *(bytes<0>*)<sym> = t489;

    // 0x140ca783b: or eax, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x140ca783e: lea r15d, [r12 + r10]
    *(bytes<0>*)<sym> = t490;

    // 0x140ca784d: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t491;
    *(uint8_t*)0x7fff001fed5e = t492;
    *(uint8_t*)0x7fff001fed5d = t493;
    *(uint8_t*)0x7fff001fed5c = t494;
    *(uint8_t*)0x7fff001fed5b = t495;
    *(uint8_t*)0x7fff001fed5a = t496;
    *(uint8_t*)0x7fff001fed59 = t497;
    *(uint64_t*)0x7fff001fed58 = v7907;

    // 0x140ca785b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t498;
    *(uint8_t*)0x7fff001fede6 = t499;
    *(uint8_t*)0x7fff001fede5 = t500;
    *(uint8_t*)0x7fff001fede4 = t501;
    *(uint8_t*)0x7fff001fede3 = t502;
    *(uint8_t*)0x7fff001fede2 = t503;
    *(uint8_t*)0x7fff001fede1 = t504;
    *(uint64_t*)0x7fff001fede0 = v7924;

    // 0x140ca7869: and edi, edx
    *(bytes<0>*)<sym> = t505;

    // 0x140ca7885: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t506;

    // 0x140ca7889: or r8d, eax
    *(bytes<0>*)<sym> = t506;

    // 0x140ca788f: cmp ebx, edi
    *(bytes<0>*)<sym> = t507;

    // 0x140ca7897: cmp r15d, edi
    *(bytes<0>*)<sym> = t507;

    // 0x140ca789d: add r10d, r11d
    *(bytes<0>*)<sym> = t508;

    // 0x140ca78a3: and edi, edx
    *(bytes<0>*)<sym> = t509;

    // 0x140ca78a5: sub r10d, r8d
    *(bytes<0>*)<sym> = t510;

    // 0x140ca78a8: sub r10d, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x140ca78ab: and edx, r10d
    *(bytes<0>*)<sym> = t512;

    // 0x140ca78b9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t513;
    *(uint8_t*)0x7fff001fed66 = t514;
    *(uint8_t*)0x7fff001fed65 = t515;
    *(uint8_t*)0x7fff001fed64 = t516;
    *(uint8_t*)0x7fff001fed63 = t517;
    *(uint8_t*)0x7fff001fed62 = t518;
    *(uint8_t*)0x7fff001fed61 = t519;
    *(uint64_t*)0x7fff001fed60 = v8102;

    // 0x140ca78c7: or r10d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x140ca78cc: cmp r9d, edi
    *(bytes<0>*)<sym> = t521;

    // 0x140ca78d2: add eax, r11d
    *(bytes<0>*)<sym> = t522;

    // 0x140ca78d8: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t523;

    // 0x140ca78e1: and r9d, r11d
    *(bytes<0>*)<sym> = t524;

    // 0x140ca78e4: or r9d, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x140ca78e9: cmp edx, edi
    *(bytes<0>*)<sym> = t526;

    // 0x140ca78f6: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t527;
    *(uint8_t*)0x7fff001fee46 = t528;
    *(uint8_t*)0x7fff001fee45 = t529;
    *(uint8_t*)0x7fff001fee44 = t530;
    *(uint8_t*)0x7fff001fee43 = t531;
    *(uint8_t*)0x7fff001fee42 = t532;
    *(uint8_t*)0x7fff001fee41 = t533;
    *(uint64_t*)0x7fff001fee40 = v8212;

    // 0x140ca7900: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t534;
    *(uint8_t*)0x7fff001fee4e = t535;
    *(uint8_t*)0x7fff001fee4d = t536;
    *(uint8_t*)0x7fff001fee4c = t537;
    *(uint8_t*)0x7fff001fee4b = t538;
    *(uint8_t*)0x7fff001fee4a = t539;
    *(uint8_t*)0x7fff001fee49 = t540;
    *(uint64_t*)0x7fff001fee48 = v8225;

    // 0x140ca790b: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t541;
    *(uint8_t*)0x7fff001fee76 = t542;
    *(uint8_t*)0x7fff001fee75 = t543;
    *(uint8_t*)0x7fff001fee74 = t544;
    *(uint8_t*)0x7fff001fee73 = t545;
    *(uint8_t*)0x7fff001fee72 = t546;
    *(uint8_t*)0x7fff001fee71 = t547;
    *(uint64_t*)0x7fff001fee70 = v8238;

    // 0x140ca7916: mov qword ptr [rcx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t548;
    *(uint8_t*)0x7fff001fee96 = t549;
    *(uint8_t*)0x7fff001fee95 = t550;
    *(uint8_t*)0x7fff001fee94 = t551;
    *(uint8_t*)0x7fff001fee93 = t552;
    *(uint8_t*)0x7fff001fee92 = t553;
    *(uint8_t*)0x7fff001fee91 = t554;
    *(uint64_t*)0x7fff001fee90 = v8251;

    // 0x140ca791a: mov qword ptr [rcx + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t555;
    *(uint8_t*)0x7fff001feece = t556;
    *(uint8_t*)0x7fff001feecd = t557;
    *(uint8_t*)0x7fff001feecc = t558;
    *(uint8_t*)0x7fff001feecb = t559;
    *(uint8_t*)0x7fff001feeca = t560;
    *(uint8_t*)0x7fff001feec9 = t561;
    *(uint64_t*)0x7fff001feec8 = v7275;

    // 0x140ca7925: mov qword ptr [rcx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t562;
    *(uint8_t*)0x7fff001feeee = t563;
    *(uint8_t*)0x7fff001feeed = t564;
    *(uint8_t*)0x7fff001feeec = t565;
    *(uint8_t*)0x7fff001feeeb = t566;
    *(uint8_t*)0x7fff001feeea = t567;
    *(uint8_t*)0x7fff001feee9 = t568;
    *(uint64_t*)0x7fff001feee8 = v8275;

    // 0x140ca7932: add r8d, ebx
    *(bytes<0>*)<sym> = t569;

    // 0x140ca7935: neg r8d
    *(bytes<0>*)<sym> = t570;

    // 0x140ca793a: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t571;

    // 0x140ca7944: and ecx, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x140ca7946: or ecx, eax
    *(bytes<0>*)<sym> = t573;

    // 0x140ca7948: add ecx, r10d
    *(bytes<0>*)<sym> = t574;

    // 0x140ca794b: add r12d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t520;

    // 0x140ca7952: add r12d, r9d
    *(bytes<0>*)<sym> = t575;

    // 0x140ca7955: sub r12d, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x140ca7982: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t577;
    *(uint8_t*)0x7fff001fef2e = t578;
    *(uint8_t*)0x7fff001fef2d = t579;
    *(uint8_t*)0x7fff001fef2c = t580;
    *(uint8_t*)0x7fff001fef2b = t581;
    *(uint8_t*)0x7fff001fef2a = t582;
    *(uint8_t*)0x7fff001fef29 = t583;
    *(uint64_t*)0x7fff001fef28 = v8430;

    // 0x140ca79a5: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t584;
    *(uint8_t*)0x7fff001fef36 = t585;
    *(uint8_t*)0x7fff001fef35 = t586;
    *(uint8_t*)0x7fff001fef34 = t587;
    *(uint8_t*)0x7fff001fef33 = t588;
    *(uint8_t*)0x7fff001fef32 = t589;
    *(uint8_t*)0x7fff001fef31 = t590;
    *(uint64_t*)0x7fff001fef30 = v8467;

    // 0x140ca79df: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xa0;
    *(uint8_t*)0x7fff001fedfe = 0xc5;
    *(uint8_t*)0x7fff001fedfd = 0xff;
    *(uint8_t*)0x7fff001fedfc = 0x40;
    *(uint8_t*)0x7fff001fedfb = 0x78;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x6b;
    *(uint64_t*)0x7fff001fedf8 = v8528;

    // 0x140ca7ab5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x3c;
    *(uint8_t*)0x7fff001fee1e = 0xfb;
    *(uint8_t*)0x7fff001fee1d = 0x76;
    *(uint8_t*)0x7fff001fee1c = 0xfe;
    *(uint8_t*)0x7fff001fee1b = 0x7b;
    *(uint8_t*)0x7fff001fee1a = 0xa2;
    *(uint8_t*)0x7fff001fee19 = 0xa9;
    *(uint64_t*)0x7fff001fee18 = v8726;

    // 0x140ca7ad2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t591;
    *(uint8_t*)0x7fff001fee26 = t592;
    *(uint8_t*)0x7fff001fee25 = t593;
    *(uint8_t*)0x7fff001fee24 = t594;
    *(uint8_t*)0x7fff001fee23 = t595;
    *(uint8_t*)0x7fff001fee22 = t596;
    *(uint8_t*)0x7fff001fee21 = t597;
    *(uint64_t*)0x7fff001fee20 = v8753;

    // 0x140ca7b8a: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t598;
    *(uint8_t*)0x7fff001fef46 = t599;
    *(uint8_t*)0x7fff001fef45 = t600;
    *(uint8_t*)0x7fff001fef44 = t601;
    *(uint8_t*)0x7fff001fef43 = t602;
    *(uint8_t*)0x7fff001fef42 = t603;
    *(uint8_t*)0x7fff001fef41 = t604;
    *(uint64_t*)0x7fff001fef40 = v8963;

    // 0x140ca7bd3: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t605;
    *(uint8_t*)0x7fff001fef96 = t606;
    *(uint8_t*)0x7fff001fef95 = t607;
    *(uint8_t*)0x7fff001fef94 = t608;
    *(uint8_t*)0x7fff001fef93 = t609;
    *(uint8_t*)0x7fff001fef92 = t610;
    *(uint8_t*)0x7fff001fef91 = t611;
    *(uint64_t*)0x7fff001fef90 = v9045;

    // 0x140ca7c23: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t612;
    *(uint8_t*)0x7fff001fefb6 = t613;
    *(uint8_t*)0x7fff001fefb5 = t614;
    *(uint8_t*)0x7fff001fefb4 = t615;
    *(uint8_t*)0x7fff001fefb3 = t616;
    *(uint8_t*)0x7fff001fefb2 = t617;
    *(uint8_t*)0x7fff001fefb1 = t618;
    *(uint64_t*)0x7fff001fefb0 = v9160;

    // 0x140ca7c7b: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t619;
    *(uint8_t*)0x7fff001fefde = t620;
    *(uint8_t*)0x7fff001fefdd = t621;
    *(uint8_t*)0x7fff001fefdc = t622;
    *(uint8_t*)0x7fff001fefdb = t623;
    *(uint8_t*)0x7fff001fefda = t624;
    *(uint8_t*)0x7fff001fefd9 = t625;
    *(uint64_t*)0x7fff001fefd8 = v9255;

    // 0x1403c94e4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x1403c94e9;

    // 0x1403c94f1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x94;
    *(uint64_t*)0x7fff001feff8 = 0x1403c94f5;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t626;
    *(uint8_t*)0x7fff001feff6 = t627;
    *(uint8_t*)0x7fff001feff5 = t628;
    *(uint8_t*)0x7fff001feff4 = t629;
    *(uint8_t*)0x7fff001feff3 = t630;
    *(uint8_t*)0x7fff001feff2 = t631;
    *(uint8_t*)0x7fff001feff1 = t632;
    *(uint64_t*)0x7fff001feff0 = v9454;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t633;
    *(uint8_t*)0x7fff001fefee = t634;
    *(uint8_t*)0x7fff001fefed = t635;
    *(uint8_t*)0x7fff001fefec = t636;
    *(uint8_t*)0x7fff001fefeb = t637;
    *(uint8_t*)0x7fff001fefea = t638;
    *(uint8_t*)0x7fff001fefe9 = t639;
    *(uint64_t*)0x7fff001fefe8 = v9462;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t640;
    *(uint8_t*)0x7fff001fefe6 = t641;
    *(uint8_t*)0x7fff001fefe5 = t642;
    *(uint8_t*)0x7fff001fefe4 = t643;
    *(uint8_t*)0x7fff001fefe3 = t644;
    *(uint8_t*)0x7fff001fefe2 = t645;
    *(uint8_t*)0x7fff001fefe1 = t646;
    *(uint64_t*)0x7fff001fefe0 = v9494;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t647;
    *(uint8_t*)0x7fff001fefde = t648;
    *(uint8_t*)0x7fff001fefdd = t649;
    *(uint8_t*)0x7fff001fefdc = t650;
    *(uint8_t*)0x7fff001fefdb = t651;
    *(uint8_t*)0x7fff001fefda = t652;
    *(uint8_t*)0x7fff001fefd9 = t653;
    *(uint64_t*)0x7fff001fefd8 = v9492;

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
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;
```
