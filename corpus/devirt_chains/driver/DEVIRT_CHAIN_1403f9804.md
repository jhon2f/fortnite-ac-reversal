# Devirtualized pseudocode — chain driver_1403f9804

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f9804` |
| seed | `0x3b8f5c64b0b90ea5` |
| insns_emulated | `4000` |
| expected_insns | `1798` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25680` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1732 |
| raw mem_writes | 5826 |
| stmts after lifting | 3432 |
| constant-only writes before fold | 2032 |
| constant-only writes after fold  | 2032 |
| byte-stores coalesced | 161 |
| stmts killed by DCE | 1457 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.95 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25682
```

## CSE common sub-expressions

```
    t1 = -(v6179)
    t2 = (v6131 - v6179)
    t3 = (v6412 - v6419)
    t4 = (v6429 + v6421)
    t5 = (v6445 * v6419)
    t6 = (v6508 - v6510)
    t7 = (v6524 * v6510)
    t8 = (v6793 - v6784)
    t9 = (v6803 + v6795)
   t10 = (v6819 + v6813)
   t11 = (v6889 - v6883)
   t12 = (v6866 - v6883)
   t13 = (v9325 ^ v9321)
   t14 = (v9327 * v9321)
   t15 = (v9338 >> 0x3c)
   t16 = (v9347 >> 0x20)
   t17 = (v9349 >> (zext<64>(extract<7:0>(v9340)) & 0x3f))
   t18 = (v9356 ^ v9334)
   t19 = (v9372 ^ v9370)
   t20 = (v9374 * v9370)
   t21 = (v9385 >> 0x3c)
   t22 = (v9394 >> 0x20)
   t23 = (v9396 >> (zext<64>(extract<7:0>(v9387)) & 0x3f))
   t24 = (v9363 * v9321)
   t25 = (v9403 ^ v9381)
   t26 = (v9414 * v9370)
   t27 = (v9410 ^ v9421)
   t28 = (v9434 ^ v9432)
   t29 = (v9436 * v9432)
   t30 = (v9447 >> 0x3c)
   t31 = (v9456 >> 0x20)
   t32 = (v9458 >> (zext<64>(extract<7:0>(v9449)) & 0x3f))
   t33 = (v9472 ^ v9425)
   t34 = (v9465 ^ v9443)
   t35 = (v9494 * v9432)
   t36 = (v9501 ^ v9421)
   t37 = (v9323 ^ v9512)
   t38 = (v9514 * v9512)
   t39 = (v9525 >> 0x3c)
   t40 = (v9534 >> 0x20)
   t41 = (v9536 >> (zext<64>(extract<7:0>(v9527)) & 0x3f))
   t42 = (v9550 ^ v9505)
   t43 = (v9543 ^ v9521)
   t44 = (v9572 * v9512)
   t45 = (v9579 ^ v9421)
   t46 = (v9590 ^ v9583)
   t47 = (v9663 | v9481)
   t48 = (v9665 | v9599)
   t49 = concat(0x0, ((v9684 == 0) ? 0x1 : 0x0))
   t50 = zext<?>(v9699)
   t51 = (v9722 * v9700)
   t52 = (v9718 + v9730)
   t53 = (v9742 - v9734)
   t54 = (v10194 - v9730)
   t55 = (v10202 - v10039)
   t56 = (v10218 + v10210)
   t57 = (v10236 + v9730)
   t58 = (v10244 + v10039)
   t59 = (v10260 + v10252)
   t60 = (v10295 - v10297)
   t61 = (v10325 - v10313)
   t62 = (v10340 + v10332)
   t63 = (v10299 - v10354)
   t64 = -(v10313)
   t65 = (v10406 - v10350)
   t66 = (v10313 + v10350)
   t67 = (v10464 + v10466)
   t68 = (v10362 - v10466)
   t69 = (v10490 - v10350)
   t70 = (v10498 - v10350)
   t71 = (v10522 - v10460)
   t72 = (v10530 - v10460)
   t73 = (v10554 * v9700)
   t74 = (v10468 + v10556)
   t75 = (v10538 - v10556)
   t76 = (v10546 - v10556)
   t77 = (v10560 + v10586)
   t78 = (v10576 - v10586)
   t79 = (v10629 | v9474)
   t80 = (v10640 - v10638)
   t81 = (v10631 | v9552)
   t82 = concat(0x0, ((v10677 == 1) ? 0x1 : 0x0))
   t83 = concat(extract<63:8>(v10460), 0x0)
   t84 = concat(0x3d5a0dd873b82, (0xbc | ((v10677 == 1) ? 0x1 : 0x0)))
   t85 = zext<?>(v10702)
   t86 = zext<?>(v10705)
   t87 = (v10706 | v10659)
   t88 = (v10713 * v10642)
   t89 = (v10720 + v10638)
   t90 = (v10759 & v10757)
   t91 = (v10747 & v10757)
   t92 = (v10734 >> 0x24)
   t93 = zext<?>(v10793)
   t94 = zext<?>(v10809)
   t95 = zext<?>(v10833)
   t96 = (v10834 << 0x24)
   t97 = (v10865 - v10849)
   t98 = (v10895 * v10867)
   t99 = (v10902 + v10849)
  t100 = zext<?>(v10920)
  t101 = zext<?>(v10928)
  t102 = zext<?>(v10943)
  t103 = zext<?>(v10948)
  t104 = zext<?>(v10956)
  t105 = (v10946 >> 0x1b)
  t106 = zext<?>(v10989)
  t107 = zext<?>(v10992)
  t108 = zext<?>(v11000)
  t109 = zext<?>(v11003)
  t110 = concat(0x0, (((~(v11037) & ~(v11041)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v11055)
  t112 = zext<?>(v11071)
  t113 = zext<?>(v11080)
  t114 = (v11072 << 0x1b)
  t115 = (v11120 >> 0x36)
  t116 = zext<?>(v11142)
  t117 = concat(0x0, (((~(v11214) & ~(v11218)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v11261)
  t119 = zext<?>(v11270)
  t120 = concat(0x0, ((v11291 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v11295)
  t122 = zext<?>(v11303)
  t123 = zext<?>(v11311)
  t124 = zext<?>(v11322)
  t125 = zext<?>(v11339)
  t126 = (v11350 & v11095)
  t127 = (v11348 << 0x36)
  t128 = (v11352 | v11359)
  t129 = (v11373 * v11366)
  t130 = (v11366 - v10906)
  t131 = (v11375 - v10906)
  t132 = (v10906 + v11389)
  t133 = (v11393 - v11389)
  t134 = (v11565 - v11567)
  t135 = -(v11567)
  t136 = (v11567 + v11609)
  t137 = (v11615 - v11609)
  t138 = (v11569 - v11609)
  t139 = (v11623 + v11651)
  t140 = (v11639 - v11651)
  t141 = (v11631 - v11651)
  t142 = (v11679 * v11518)
  t143 = (v11655 + v11681)
  t144 = (v11671 - v11681)
  t145 = (v11701 + v11685)
  t146 = (v11728 * v11518)
  t147 = (v11742 - v11736)
  t148 = (v11760 + v11758)
  t149 = (v11770 + v11736)
  t150 = (v11786 + v11778)
  t151 = (v11887 * v11518)
  t152 = (v11877 - v11895)
  t153 = (v11907 + v11899)
  t154 = (v11899 - v11917)
  t155 = (v11929 + v11921)
  t156 = (v11967 + v11895)
  t157 = (v11975 + v11917)
  t158 = (v11999 + v11991)
  t159 = (v12001 + v10276)
  t160 = (v12185 * v12183)
  t161 = (v12191 >> 0x20)
  t162 = (v12200 >> 0x3c)
  t163 = (v12193 >> (zext<64>(extract<7:0>(v12202)) & 0x3f))
  t164 = (v12209 ^ v12187)
  t165 = (v12218 * v12183)
  t166 = (v12225 ^ v12179)
  t167 = (v12181 << 0x30)
  t168 = (v12236 | v12075)
  t169 = (v12250 * v12229)
  t170 = -(v12252)
  t171 = (v12268 * v12229)
  t172 = (v12274 ^ v12179)
  t173 = (v12276 ^ v12270)
  t174 = (v12290 * v12229)
  t175 = (v12296 - v12292)
  t176 = extract<63:56>(v2048)
  t177 = extract<55:48>(v2048)
  t178 = extract<47:40>(v2048)
  t179 = extract<39:32>(v2048)
  t180 = extract<31:24>(v2048)
  t181 = extract<23:16>(v2048)
  t182 = extract<15:8>(v2048)
  t183 = extract<63:56>(v2050)
  t184 = extract<55:48>(v2050)
  t185 = extract<47:40>(v2050)
  t186 = extract<39:32>(v2050)
  t187 = extract<31:24>(v2050)
  t188 = extract<23:16>(v2050)
  t189 = extract<15:8>(v2050)
  t190 = extract<63:56>(v2054)
  t191 = extract<55:48>(v2054)
  t192 = extract<47:40>(v2054)
  t193 = extract<39:32>(v2054)
  t194 = extract<31:24>(v2054)
  t195 = extract<23:16>(v2054)
  t196 = extract<15:8>(v2054)
  t197 = extract<63:56>(v2058)
  t198 = extract<55:48>(v2058)
  t199 = extract<47:40>(v2058)
  t200 = extract<39:32>(v2058)
  t201 = extract<31:24>(v2058)
  t202 = extract<23:16>(v2058)
  t203 = extract<15:8>(v2058)
  t204 = extract<63:56>(v2056)
  t205 = extract<55:48>(v2056)
  t206 = extract<47:40>(v2056)
  t207 = extract<39:32>(v2056)
  t208 = extract<31:24>(v2056)
  t209 = extract<23:16>(v2056)
  t210 = extract<15:8>(v2056)
  t211 = extract<63:56>(v2051)
  t212 = extract<55:48>(v2051)
  t213 = extract<47:40>(v2051)
  t214 = extract<39:32>(v2051)
  t215 = extract<31:24>(v2051)
  t216 = extract<23:16>(v2051)
  t217 = extract<15:8>(v2051)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2055)
  t226 = extract<55:48>(v2055)
  t227 = extract<47:40>(v2055)
  t228 = extract<39:32>(v2055)
  t229 = extract<31:24>(v2055)
  t230 = extract<23:16>(v2055)
  t231 = extract<15:8>(v2055)
  t232 = extract<63:56>(v2057)
  t233 = extract<55:48>(v2057)
  t234 = extract<47:40>(v2057)
  t235 = extract<39:32>(v2057)
  t236 = extract<31:24>(v2057)
  t237 = extract<23:16>(v2057)
  t238 = extract<15:8>(v2057)
  t239 = extract<63:56>(v2403)
  t240 = extract<55:48>(v2403)
  t241 = extract<47:40>(v2403)
  t242 = extract<39:32>(v2403)
  t243 = extract<31:24>(v2403)
  t244 = extract<23:16>(v2403)
  t245 = extract<15:8>(v2403)
  t246 = extract<63:56>(v2059)
  t247 = extract<55:48>(v2059)
  t248 = extract<47:40>(v2059)
  t249 = extract<39:32>(v2059)
  t250 = extract<31:24>(v2059)
  t251 = extract<23:16>(v2059)
  t252 = extract<15:8>(v2059)
  t253 = extract<63:56>(v2049)
  t254 = extract<55:48>(v2049)
  t255 = extract<47:40>(v2049)
  t256 = extract<39:32>(v2049)
  t257 = extract<31:24>(v2049)
  t258 = extract<23:16>(v2049)
  t259 = extract<15:8>(v2049)
  t260 = extract<63:56>(v2805)
  t261 = extract<55:48>(v2805)
  t262 = extract<47:40>(v2805)
  t263 = extract<39:32>(v2805)
  t264 = extract<31:24>(v2805)
  t265 = extract<23:16>(v2805)
  t266 = extract<15:8>(v2805)
  t267 = extract<63:56>(v2831)
  t268 = extract<55:48>(v2831)
  t269 = extract<47:40>(v2831)
  t270 = extract<39:32>(v2831)
  t271 = extract<31:24>(v2831)
  t272 = extract<23:16>(v2831)
  t273 = extract<15:8>(v2831)
  t274 = extract<63:56>(v2844)
  t275 = extract<55:48>(v2844)
  t276 = extract<47:40>(v2844)
  t277 = extract<39:32>(v2844)
  t278 = extract<31:24>(v2844)
  t279 = extract<23:16>(v2844)
  t280 = extract<15:8>(v2844)
  t281 = extract<63:56>(v2984)
  t282 = extract<55:48>(v2984)
  t283 = extract<47:40>(v2984)
  t284 = extract<39:32>(v2984)
  t285 = extract<31:24>(v2984)
  t286 = extract<23:16>(v2984)
  t287 = extract<15:8>(v2984)
  t288 = extract<63:56>(v2997)
  t289 = extract<55:48>(v2997)
  t290 = extract<47:40>(v2997)
  t291 = extract<39:32>(v2997)
  t292 = extract<31:24>(v2997)
  t293 = extract<23:16>(v2997)
  t294 = extract<15:8>(v2997)
  t295 = extract<63:56>(v6272)
  t296 = extract<55:48>(v6272)
  t297 = extract<47:40>(v6272)
  t298 = extract<39:32>(v6272)
  t299 = extract<31:24>(v6272)
  t300 = extract<23:16>(v6272)
  t301 = extract<15:8>(v6272)
  t302 = extract<63:56>(v6619)
  t303 = extract<55:48>(v6619)
  t304 = extract<47:40>(v6619)
  t305 = extract<39:32>(v6619)
  t306 = extract<31:24>(v6619)
  t307 = extract<23:16>(v6619)
  t308 = extract<15:8>(v6619)
  t309 = extract<63:56>(v6500)
  t310 = extract<55:48>(v6500)
  t311 = extract<47:40>(v6500)
  t312 = extract<39:32>(v6500)
  t313 = extract<31:24>(v6500)
  t314 = extract<23:16>(v6500)
  t315 = extract<15:8>(v6500)
  t316 = extract<63:56>(v6570)
  t317 = extract<55:48>(v6570)
  t318 = extract<47:40>(v6570)
  t319 = extract<39:32>(v6570)
  t320 = extract<31:24>(v6570)
  t321 = extract<23:16>(v6570)
  t322 = extract<15:8>(v6570)
  t323 = extract<63:56>(v6827)
  t324 = extract<55:48>(v6827)
  t325 = extract<47:40>(v6827)
  t326 = extract<39:32>(v6827)
  t327 = extract<31:24>(v6827)
  t328 = extract<23:16>(v6827)
  t329 = extract<15:8>(v6827)
  t330 = extract<63:56>(v6947)
  t331 = extract<55:48>(v6947)
  t332 = extract<47:40>(v6947)
  t333 = extract<39:32>(v6947)
  t334 = extract<31:24>(v6947)
  t335 = extract<23:16>(v6947)
  t336 = extract<15:8>(v6947)
  t337 = extract<63:56>(v7449)
  t338 = extract<55:48>(v7449)
  t339 = extract<47:40>(v7449)
  t340 = extract<39:32>(v7449)
  t341 = extract<31:24>(v7449)
  t342 = extract<23:16>(v7449)
  t343 = extract<15:8>(v7449)
  t344 = extract<63:56>(v7489)
  t345 = extract<55:48>(v7489)
  t346 = extract<47:40>(v7489)
  t347 = extract<39:32>(v7489)
  t348 = extract<31:24>(v7489)
  t349 = extract<23:16>(v7489)
  t350 = extract<15:8>(v7489)
  t351 = extract<63:56>(v7502)
  t352 = extract<55:48>(v7502)
  t353 = extract<47:40>(v7502)
  t354 = extract<39:32>(v7502)
  t355 = extract<31:24>(v7502)
  t356 = extract<23:16>(v7502)
  t357 = extract<15:8>(v7502)
  t358 = extract<63:56>(v7528)
  t359 = extract<55:48>(v7528)
  t360 = extract<47:40>(v7528)
  t361 = extract<39:32>(v7528)
  t362 = extract<31:24>(v7528)
  t363 = extract<23:16>(v7528)
  t364 = extract<15:8>(v7528)
  t365 = extract<63:56>(v7628)
  t366 = extract<55:48>(v7628)
  t367 = extract<47:40>(v7628)
  t368 = extract<39:32>(v7628)
  t369 = extract<31:24>(v7628)
  t370 = extract<23:16>(v7628)
  t371 = extract<15:8>(v7628)
  t372 = extract<63:56>(v7654)
  t373 = extract<55:48>(v7654)
  t374 = extract<47:40>(v7654)
  t375 = extract<39:32>(v7654)
  t376 = extract<31:24>(v7654)
  t377 = extract<23:16>(v7654)
  t378 = extract<15:8>(v7654)
  t379 = extract<63:56>(v7667)
  t380 = extract<55:48>(v7667)
  t381 = extract<47:40>(v7667)
  t382 = extract<39:32>(v7667)
  t383 = extract<31:24>(v7667)
  t384 = extract<23:16>(v7667)
  t385 = extract<15:8>(v7667)
  t386 = extract<63:56>(v7680)
  t387 = extract<55:48>(v7680)
  t388 = extract<47:40>(v7680)
  t389 = extract<39:32>(v7680)
  t390 = extract<31:24>(v7680)
  t391 = extract<23:16>(v7680)
  t392 = extract<15:8>(v7680)
  t393 = extract<63:56>(v7693)
  t394 = extract<55:48>(v7693)
  t395 = extract<47:40>(v7693)
  t396 = extract<39:32>(v7693)
  t397 = extract<31:24>(v7693)
  t398 = extract<23:16>(v7693)
  t399 = extract<15:8>(v7693)
  t400 = extract<63:56>(v7706)
  t401 = extract<55:48>(v7706)
  t402 = extract<47:40>(v7706)
  t403 = extract<39:32>(v7706)
  t404 = extract<31:24>(v7706)
  t405 = extract<23:16>(v7706)
  t406 = extract<15:8>(v7706)
  t407 = extract<63:56>(v9474)
  t408 = extract<55:48>(v9474)
  t409 = extract<47:40>(v9474)
  t410 = extract<39:32>(v9474)
  t411 = extract<31:24>(v9474)
  t412 = extract<23:16>(v9474)
  t413 = extract<15:8>(v9474)
  t414 = extract<63:56>(v9552)
  t415 = extract<55:48>(v9552)
  t416 = extract<47:40>(v9552)
  t417 = extract<39:32>(v9552)
  t418 = extract<31:24>(v9552)
  t419 = extract<23:16>(v9552)
  t420 = extract<15:8>(v9552)
  t421 = extract<63:56>(v9592)
  t422 = extract<55:48>(v9592)
  t423 = extract<47:40>(v9592)
  t424 = extract<39:32>(v9592)
  t425 = extract<31:24>(v9592)
  t426 = extract<23:16>(v9592)
  t427 = extract<15:8>(v9592)
  t428 = (0x1 & extract<31:0>(v9686))
  t429 = extract<63:56>(v9700)
  t430 = extract<55:48>(v9700)
  t431 = extract<47:40>(v9700)
  t432 = extract<39:32>(v9700)
  t433 = extract<31:24>(v9699)
  t434 = extract<23:16>(v9699)
  t435 = extract<15:8>(v9699)
  t436 = extract<63:56>(v10276)
  t437 = extract<55:48>(v10276)
  t438 = extract<47:40>(v10276)
  t439 = extract<39:32>(v10276)
  t440 = extract<31:24>(v10276)
  t441 = extract<23:16>(v10276)
  t442 = extract<15:8>(v10276)
  t443 = (0xbc | ((v10677 == 1) ? 0x1 : 0x0))
  t444 = zext<?>(v10701)
  t445 = (v10702 & 0x1)
  t446 = extract<31:0>(v10775)
  t447 = (v10768 - v10761)
  t448 = (extract<31:0>(v10775) + zext<?>(v10803))
  t449 = (v10809 - (v10793 + zext<?>(v10827)))
  t450 = extract<31:0>(v10918)
  t451 = (v10943 & 0x7ffffff)
  t452 = (v10928 & 0x7ffffff)
  t453 = extract<31:0>(v10982)
  t454 = (v10989 & 0x7ffffff)
  t455 = -(v10956)
  t456 = (v11000 & 0x7ffffff)
  t457 = -(extract<31:0>(v11043))
  t458 = (0x7ffffff & v11071)
  t459 = extract<63:56>(v11122)
  t460 = extract<55:48>(v11122)
  t461 = extract<47:40>(v11122)
  t462 = extract<39:32>(v11122)
  t463 = extract<31:24>(v11122)
  t464 = extract<23:16>(v11122)
  t465 = extract<15:8>(v11122)
  t466 = extract<31:0>(v11122)
  t467 = (v11080 - v11055)
  t468 = extract<63:56>(v11222)
  t469 = extract<55:48>(v11222)
  t470 = extract<47:40>(v11222)
  t471 = extract<39:32>(v11222)
  t472 = extract<31:24>(v11222)
  t473 = extract<23:16>(v11222)
  t474 = extract<15:8>(v11222)
  t475 = extract<63:56>(v10621)
  t476 = extract<55:48>(v10621)
  t477 = extract<47:40>(v10621)
  t478 = extract<39:32>(v10621)
  t479 = extract<31:24>(v10621)
  t480 = extract<23:16>(v10621)
  t481 = extract<15:8>(v10621)
  t482 = extract<63:56>(v10724)
  t483 = extract<55:48>(v10724)
  t484 = extract<47:40>(v10724)
  t485 = extract<39:32>(v10724)
  t486 = extract<31:24>(v10724)
  t487 = extract<23:16>(v10724)
  t488 = extract<15:8>(v10724)
  t489 = (v11003 + extract<31:0>(v11043))
  t490 = -(v11261)
  t491 = (v11270 & 0x7ffffff)
  t492 = (extract<31:0>(v11293) & extract<31:0>(v11043))
  t493 = (v11295 | extract<31:0>(v11259))
  t494 = (v11303 + v11142)
  t495 = (v11322 - v11311)
  t496 = extract<63:56>(v11423)
  t497 = extract<55:48>(v11423)
  t498 = extract<47:40>(v11423)
  t499 = extract<39:32>(v11423)
  t500 = extract<31:24>(v11423)
  t501 = extract<23:16>(v11423)
  t502 = extract<15:8>(v11423)
  t503 = extract<63:56>(v11705)
  t504 = extract<55:48>(v11705)
  t505 = extract<47:40>(v11705)
  t506 = extract<39:32>(v11705)
  t507 = extract<31:24>(v11705)
  t508 = extract<23:16>(v11705)
  t509 = extract<15:8>(v11705)
  t510 = extract<63:56>(v11800)
  t511 = extract<55:48>(v11800)
  t512 = extract<47:40>(v11800)
  t513 = extract<39:32>(v11800)
  t514 = extract<31:24>(v11800)
  t515 = extract<23:16>(v11800)
  t516 = extract<15:8>(v11800)
  t517 = extract<63:56>(v12057)
  t518 = extract<55:48>(v12057)
  t519 = extract<47:40>(v12057)
  t520 = extract<39:32>(v12057)
  t521 = extract<31:24>(v12057)
  t522 = extract<23:16>(v12057)
  t523 = extract<15:8>(v12057)
  t524 = extract<63:56>(v12065)
  t525 = extract<55:48>(v12065)
  t526 = extract<47:40>(v12065)
  t527 = extract<39:32>(v12065)
  t528 = extract<31:24>(v12065)
  t529 = extract<23:16>(v12065)
  t530 = extract<15:8>(v12065)
  t531 = extract<63:56>(v12097)
  t532 = extract<55:48>(v12097)
  t533 = extract<47:40>(v12097)
  t534 = extract<39:32>(v12097)
  t535 = extract<31:24>(v12097)
  t536 = extract<23:16>(v12097)
  t537 = extract<15:8>(v12097)
  t538 = extract<63:56>(v12095)
  t539 = extract<55:48>(v12095)
  t540 = extract<47:40>(v12095)
  t541 = extract<39:32>(v12095)
  t542 = extract<31:24>(v12095)
  t543 = extract<23:16>(v12095)
  t544 = extract<15:8>(v12095)
  t545 = extract<7:0>(v12243)
  t546 = (0x2 * extract<7:0>(v12243))
  t547 = (0x3 * extract<7:0>(v12243))
  t548 = (0x4 * extract<7:0>(v12243))
  t549 = (0x5 * extract<7:0>(v12243))
  t550 = (0x6 * extract<7:0>(v12243))
  t551 = (0x7 * extract<7:0>(v12243))
  t552 = (0x8 * extract<7:0>(v12243))
  t553 = (0x9 * extract<7:0>(v12243))
  t554 = (0xa * extract<7:0>(v12243))
  t555 = (0xb * extract<7:0>(v12243))
  t556 = (0xc * extract<7:0>(v12243))
  t557 = (0xd * extract<7:0>(v12243))
  t558 = (0xe * extract<7:0>(v12243))
  t559 = (0xf * extract<7:0>(v12243))
  t560 = (0x10 * extract<7:0>(v12243))
  t561 = (0x11 * extract<7:0>(v12243))
  t562 = (0x12 * extract<7:0>(v12243))
  t563 = (0x13 * extract<7:0>(v12243))
  t564 = (0x14 * extract<7:0>(v12243))
  t565 = (0x15 * extract<7:0>(v12243))
  t566 = (0x16 * extract<7:0>(v12243))
  t567 = (0x17 * extract<7:0>(v12243))
  t568 = (0x18 * extract<7:0>(v12243))
  t569 = (0x19 * extract<7:0>(v12243))
  t570 = (0x1a * extract<7:0>(v12243))
  t571 = (0x1b * extract<7:0>(v12243))
  t572 = (0x1c * extract<7:0>(v12243))
  t573 = (0x1d * extract<7:0>(v12243))
  t574 = (0x1e * extract<7:0>(v12243))
  t575 = (0x1f * extract<7:0>(v12243))
  t576 = (0x20 * extract<7:0>(v12243))
  t577 = (0x21 * extract<7:0>(v12243))
  t578 = (0x22 * extract<7:0>(v12243))
  t579 = (0x23 * extract<7:0>(v12243))
  t580 = (0x24 * extract<7:0>(v12243))
  t581 = (0x25 * extract<7:0>(v12243))
  t582 = (0x26 * extract<7:0>(v12243))
  t583 = (0x27 * extract<7:0>(v12243))
  t584 = (0x28 * extract<7:0>(v12243))
  t585 = (0x29 * extract<7:0>(v12243))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f0a96: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d9c4f7: mov rbp, rsp
    rbp = v2770;

    // 0x140d9c501: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140d9c50c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140d9c521: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140d9c52d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140d9c53c: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140d9c548: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140d9c550: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140d9c599: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140d9c5ac: add rax, rdx
    rax = v2957;

    // 0x140d9c5b6: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140d9c5c5: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140d9c5f3: mov rcx, rdi
    rcx = v2870;

    // 0x140d9c5f6: mov rbx, rdi
    rbx = v2870;

    // 0x140d9c603: mov r8, rcx
    r8 = v3040;

    // 0x140d9c621: mov rdx, rsi
    rdx = v3012;

    // 0x140d9c624: xor rdx, rax
    rdx = v3079;

    // 0x140d9c62b: mov rcx, rdx
    rcx = v3090;

    // 0x140d9c632: mov rdi, rdx
    rdi = v3090;

    // 0x140d9c649: mov r11, rsi
    r11 = v3012;

    // 0x140d9c64c: xor r11, r9
    r11 = v3126;

    // 0x140d9c653: mov rcx, r11
    rcx = v3137;

    // 0x140d9c65a: mov rdx, r11
    rdx = v3137;

    // 0x140d9c692: mov r9, rsi
    r9 = v3012;

    // 0x140d9c695: xor r9, rdi
    r9 = v3217;

    // 0x140d9c69c: mov rcx, r9
    rcx = v3228;

    // 0x140d9c6a3: mov r11, r9
    r11 = v3228;

    // 0x140d9c6e8: mov r9, rsi
    r9 = v3012;

    // 0x140d9c6eb: xor r9, rax
    r9 = v3331;

    // 0x140d9c6f2: mov rcx, r9
    rcx = v3342;

    // 0x140d9c6f9: mov r11, r9
    r11 = v3342;

    // 0x140d9c730: mov r13, rax
    r13 = v3423;

    // 0x140d9c786: mov r8, rsi
    r8 = v3012;

    // 0x140d9c789: mov rdi, rsi
    rdi = v3012;

    // 0x140d9c78c: xor rdi, rax
    rdi = v3515;

    // 0x140d9c793: mov rcx, rdi
    rcx = v3528;

    // 0x140d9c79a: mov rdx, rdi
    rdx = v3528;

    // 0x140d9c7ae: mov rbx, rsi
    rbx = v3012;

    // 0x140d9c7b1: xor rbx, r15
    rbx = v3557;

    // 0x140d9c7b8: mov rcx, rbx
    rcx = v3568;

    // 0x140d9c7bf: mov r12, rbx
    r12 = v3568;

    // 0x140d9c7f1: mov rdi, rsi
    rdi = v3012;

    // 0x140d9c7f8: xor rdi, rax
    rdi = v3635;

    // 0x140d9c7ff: mov rcx, rdi
    rcx = v3657;

    // 0x140d9c806: mov rbx, rdi
    rbx = v3657;

    // 0x140d9c81a: mov rsi, rdx
    rsi = v3604;

    // 0x140d9c847: sub r12, r10
    r12 = v3745;

    // 0x140d9c84a: add r10, rdi
    r10 = v3743;

    // 0x140d9c84d: mov rdx, qword ptr [rbp - 8]
    rdx = v2900;

    // 0x140d9c859: add rdi, r9
    rdi = v3743;

    // 0x140d9c85e: or rcx, r15
    rcx = v3628;

    // 0x140d9c86e: xor r8, rbx
    r8 = v3803;

    // 0x140d9c875: mov rcx, r8
    rcx = v3812;

    // 0x140d9c87c: mov r15, r8
    r15 = v3812;

    // 0x140d9c8b3: imul r14, rcx
    r14 = v3507;

    // 0x140d9c8b7: mov r13, rcx
    r13 = v3886;

    // 0x140d9c8c1: sub r11, r9
    r11 = v3918;

    // 0x140d9c8d5: mov r9, rdx
    r9 = v3769;

    // 0x140d9c8e6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2872;

    // 0x140d9c8ed: mov r14, qword ptr [rbp - 0x20]
    r14 = v2857;

    // 0x140d9c909: mov r11, rcx
    r11 = v3950;

    // 0x140d9c90c: mov rbx, rcx
    rbx = v3950;

    // 0x140d9c90f: xor r11, r10
    r11 = v3991;

    // 0x140d9c916: mov rcx, r11
    rcx = v4004;

    // 0x140d9c91d: mov r12, r11
    r12 = v4004;

    // 0x140d9c945: mov r10, rbx
    r10 = v3995;

    // 0x140d9c948: xor r10, rax
    r10 = v4054;

    // 0x140d9c94f: mov rcx, r10
    rcx = v4065;

    // 0x140d9c956: mov r11, r10
    r11 = v4065;

    // 0x140d9c981: mov r11, rbx
    r11 = v3995;

    // 0x140d9c984: mov r15, rbx
    r15 = v3995;

    // 0x140d9c98b: xor r11, rax
    r11 = v4121;

    // 0x140d9c992: mov rcx, r11
    rcx = v4145;

    // 0x140d9c999: mov rbx, r11
    rbx = v4145;

    // 0x140d9c9bc: or rcx, r10
    rcx = v4114;

    // 0x140d9c9cc: mov r11, r15
    r11 = v4125;

    // 0x140d9c9cf: xor r11, r10
    r11 = v4217;

    // 0x140d9c9d6: mov rcx, r11
    rcx = v4228;

    // 0x140d9c9dd: mov rbx, r11
    rbx = v4228;

    // 0x140d9ca11: imul rax, r8
    rax = v4035;

    // 0x140d9ca15: mov rcx, r14
    rcx = v3963;

    // 0x140d9ca5a: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3012;

    // 0x140d9ca5e: mov r11, rbx
    r11 = v4379;

    // 0x140d9ca61: xor r11, r10
    r11 = v4377;

    // 0x140d9ca68: mov rcx, r11
    rcx = v4390;

    // 0x140d9ca6f: mov rdx, r11
    rdx = v4390;

    // 0x140d9ca87: mov r15, rdx
    r15 = v4438;

    // 0x140d9ca91: mov rdx, rbx
    rdx = v4379;

    // 0x140d9ca98: add rdx, qword ptr [rbp - 0x30]
    rdx = v3869;

    // 0x140d9caa6: mov r11, rdx
    r11 = v4467;

    // 0x140d9caa9: xor r11, rax
    r11 = v4475;

    // 0x140d9cab0: mov rcx, r11
    rcx = v4486;

    // 0x140d9cab7: mov r10, r11
    r10 = v4486;

    // 0x140d9cace: mov r14, rdx
    r14 = v4467;

    // 0x140d9cad1: xor r14, rbx
    r14 = v4522;

    // 0x140d9cad8: mov rcx, r14
    rcx = v4533;

    // 0x140d9cadf: mov r11, r14
    r11 = v4533;

    // 0x140d9cb01: mov rbx, rdx
    rbx = v4467;

    // 0x140d9cb04: xor rbx, rdi
    rbx = v4584;

    // 0x140d9cb0b: mov rcx, rbx
    rcx = v4595;

    // 0x140d9cb12: mov r14, rbx
    r14 = v4595;

    // 0x140d9cb7e: mov r14, rdx
    r14 = v4467;

    // 0x140d9cb81: xor r14, rbx
    r14 = v4725;

    // 0x140d9cb88: mov rcx, r14
    rcx = v4736;

    // 0x140d9cb8f: mov r15, r14
    r15 = v4736;

    // 0x140d9cbc0: mov rdi, rcx
    rdi = v4821;

    // 0x140d9cbcd: xor rdx, rsi
    rdx = v4825;

    // 0x140d9cbd4: mov rcx, rdx
    rcx = v4834;

    // 0x140d9cbdb: mov r8, rdx
    r8 = v4834;

    // 0x140d9cbe8: mov r14, rdi
    r14 = v4863;

    // 0x140d9cc00: mov rcx, r8
    rcx = v4894;

    // 0x140d9cc03: sub rcx, r9
    rcx = v4912;

    // 0x140d9cc1d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2940;

    // 0x140d9cc21: mov r8, rdx
    r8 = v4934;

    // 0x140d9cc24: xor r8, rdi
    r8 = v4932;

    // 0x140d9cc2b: mov rcx, r8
    rcx = v4945;

    // 0x140d9cc32: mov rsi, r8
    rsi = v4945;

    // 0x140d9cc46: mov rbx, rdx
    rbx = v4934;

    // 0x140d9cc49: mov rax, rdx
    rax = v4934;

    // 0x140d9cc4c: xor rbx, r11
    rbx = v4974;

    // 0x140d9cc53: mov rcx, rbx
    rcx = v4987;

    // 0x140d9cc5a: mov rdx, rbx
    rdx = v4987;

    // 0x140d9cc8c: mov r8, rax
    r8 = v4978;

    // 0x140d9cc8f: xor r8, rsi
    r8 = v5054;

    // 0x140d9cc96: mov rcx, r8
    rcx = v5065;

    // 0x140d9cc9d: mov r11, r8
    r11 = v5065;

    // 0x140d9ccd5: mov r8, rax
    r8 = v4978;

    // 0x140d9ccd8: xor r8, rdi
    r8 = v5141;

    // 0x140d9ccdf: mov rcx, r8
    rcx = v5152;

    // 0x140d9cce6: mov r11, r8
    r11 = v5152;

    // 0x140d9cd11: mov rbx, rcx
    rbx = v5213;

    // 0x140d9cd22: mov rdi, rax
    rdi = v4978;

    // 0x140d9cd25: xor rdi, rsi
    rdi = v5233;

    // 0x140d9cd2c: mov rcx, rdi
    rcx = v5244;

    // 0x140d9cd33: mov r11, rdi
    r11 = v5244;

    // 0x140d9cd47: add r10, r9
    r10 = v4669;

    // 0x140d9cd4a: sub r11, r10
    r11 = v5284;

    // 0x140d9cd64: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3995;

    // 0x140d9cd68: xor rdx, rax
    rdx = v5317;

    // 0x140d9cd6f: mov rcx, rdx
    rcx = v5328;

    // 0x140d9cd76: mov rsi, rdx
    rsi = v5328;

    // 0x140d9cd8a: mov rcx, rsi
    rcx = v5368;

    // 0x140d9cd98: mov rax, qword ptr [rbp - 0x38]
    rax = v2872;

    // 0x140d9cd9c: mov r14, qword ptr [rbp - 8]
    r14 = v2900;

    // 0x140d9cdb5: sub rsi, rdx
    rsi = v5416;

    // 0x140d9cdbc: mov rax, rcx
    rax = v5375;

    // 0x140d9cdbf: sub rax, r10
    rax = v5430;

    // 0x140d9cdc2: sub rax, r8
    rax = v5432;

    // 0x140d9cdc5: sub rax, rsi
    rax = v5440;

    // 0x140d9cddf: mov r15, qword ptr [rbp - 0x28]
    r15 = v3012;

    // 0x140d9cde3: mov r9, r15
    r9 = v5468;

    // 0x140d9cde6: xor r9, r11
    r9 = v5466;

    // 0x140d9cded: mov rcx, r9
    rcx = v5479;

    // 0x140d9cdf4: mov rax, r9
    rax = v5479;

    // 0x140d9ce0b: mov r12, r15
    r12 = v5468;

    // 0x140d9ce0e: xor r12, rbx
    r12 = v5515;

    // 0x140d9ce15: mov rcx, r12
    rcx = v5526;

    // 0x140d9ce1c: mov r9, r12
    r9 = v5526;

    // 0x140d9ce3e: mov rbx, r15
    rbx = v5468;

    // 0x140d9ce41: xor rbx, r11
    rbx = v5577;

    // 0x140d9ce48: mov rcx, rbx
    rcx = v5588;

    // 0x140d9ce4f: mov r12, rbx
    r12 = v5588;

    // 0x140d9ce7d: mov r11, qword ptr [rbp - 0x10]
    r11 = v4289;

    // 0x140d9ce9c: mov rbx, r15
    rbx = v5468;

    // 0x140d9ce9f: xor rbx, r11
    rbx = v5686;

    // 0x140d9cea6: mov rcx, rbx
    rcx = v5697;

    // 0x140d9cead: mov r13, rbx
    r13 = v5697;

    // 0x140d9cee4: mov r13, r15
    r13 = v5468;

    // 0x140d9cee7: xor r13, rax
    r13 = v5772;

    // 0x140d9ceee: mov rcx, r13
    rcx = v5783;

    // 0x140d9cef5: mov r12, r13
    r12 = v5783;

    // 0x140d9cefc: shr r12, cl
    r12 = v5798;

    // 0x140d9cf16: mov rcx, r12
    rcx = v5832;

    // 0x140d9cf19: sub rcx, r10
    rcx = v5850;

    // 0x140d9cf1c: sub rcx, r8
    rcx = v5852;

    // 0x140d9cf1f: sub rcx, rsi
    rcx = v5860;

    // 0x140d9cf22: sub rcx, rdi
    rcx = v5868;

    // 0x140d9cf32: mov r12, qword ptr [rbp - 0x48]
    r12 = v3886;

    // 0x140d9cf44: xor r15, rbx
    r15 = v5903;

    // 0x140d9cf4b: mov rcx, r15
    rcx = v5912;

    // 0x140d9cf52: mov r14, r15
    r14 = v5912;

    // 0x140d9cf6e: mov rcx, r14
    rcx = v5952;

    // 0x140d9cf71: sub rcx, r10
    rcx = v5970;

    // 0x140d9cf74: sub rcx, r8
    rcx = v5972;

    // 0x140d9cf77: mov r10, r11
    r10 = v5814;

    // 0x140d9cf85: sub rcx, rsi
    rcx = v5980;

    // 0x140d9cf88: sub rcx, rdi
    rcx = v6005;

    // 0x140d9cf8b: sub rcx, rax
    rcx = v6013;

    // 0x140d9cf9b: add rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x140d9cfa2: add rdx, rsi
    rdx = v6039;

    // 0x140d9cfa5: add rdx, rdi
    rdx = v6047;

    // 0x140d9cfa8: add rdx, rax
    rdx = v6055;

    // 0x140d9cfc0: add rax, r8
    rax = v6073;

    // 0x140d9cfd1: mov rax, qword ptr [rbp - 0x30]
    rax = v3869;

    // 0x140d9cfe7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2805;

    // 0x140d9cfeb: add rcx, rdx
    rcx = v6129;

    // 0x140d9cfee: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3302;

    // 0x140d9cff5: mov r9, r14
    r9 = v6139;

    // 0x140d9cff8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3204;

    // 0x140d9cfff: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3406;

    // 0x140d9d009: mov r11, qword ptr [rbp - 0x70]
    r11 = v5213;

    // 0x140d9d00d: mov rax, r11
    rax = v6161;

    // 0x140d9d010: or rax, r9
    rax = v6154;

    // 0x140d9d013: or rax, qword ptr [rbp - 0x18]
    rax = v6165;

    // 0x140d9d017: imul rax, rcx
    rax = v6131;

    // 0x140d9d01b: add rdi, rax
    rdi = v6179;

    // 0x140d9d01e: add rdx, qword ptr [rbp - 0x40]
    rdx = v3995;

    // 0x140d9d022: sub rdx, rax
    rdx = t1;

    // 0x140d9d025: sub rcx, rax
    rcx = t2;

    // 0x140d9d028: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5396;

    // 0x140d9d030: add rdi, rdx
    rdi = v6183;

    // 0x140d9d033: mov rax, rcx
    rax = v6207;

    // 0x140d9d036: sub rax, rdx
    rax = v6229;

    // 0x140d9d039: or r12, r10
    r12 = v5988;

    // 0x140d9d03c: mov r15, r12
    r15 = v6239;

    // 0x140d9d03f: mov r8, qword ptr [rbp - 0x10]
    r8 = v5655;

    // 0x140d9d043: or r15, r8
    r15 = v6248;

    // 0x140d9d04e: add rax, rdi
    rax = v6221;

    // 0x140d9d05f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2872;

    // 0x140d9d066: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2818;

    // 0x140d9d07d: mov rdi, rsi
    rdi = v6215;

    // 0x140d9d080: or rdi, r11
    rdi = v6161;

    // 0x140d9d083: mov rcx, rbx
    rcx = v6143;

    // 0x140d9d086: or rcx, rdi
    rcx = v6331;

    // 0x140d9d09c: or rcx, r12
    rcx = v6347;

    // 0x140d9d09f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4863;

    // 0x140d9d0a3: or rcx, rbx
    rcx = v6364;

    // 0x140d9d0a6: or rcx, r8
    rcx = v6373;

    // 0x140d9d0ad: imul r10, rcx
    r10 = v6314;

    // 0x140d9d0c1: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2831;

    // 0x140d9d0c8: sub rax, rsi
    rax = t3;

    // 0x140d9d0d5: add r10, rax
    r10 = t4;

    // 0x140d9d0d8: mov rax, qword ptr [rbp - 0x50]
    rax = v3430;

    // 0x140d9d0ea: imul rcx, rsi
    rcx = t5;

    // 0x140d9d0ee: sub rcx, r10
    rcx = v6447;

    // 0x140d9d0f5: mov rdx, rbx
    rdx = v6371;

    // 0x140d9d0f8: add rcx, r10
    rcx = v6441;

    // 0x140d9d0fb: add rsi, rcx
    rsi = v6419;

    // 0x140d9d0fe: or r15, rdi
    r15 = v6324;

    // 0x140d9d108: add rcx, rsi
    rcx = v6473;

    // 0x140d9d115: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2844;

    // 0x140d9d11c: sub rbx, rsi
    rbx = t6;

    // 0x140d9d12d: imul rax, rsi
    rax = t7;

    // 0x140d9d131: sub rax, rbx
    rax = v6526;

    // 0x140d9d138: add rax, rbx
    rax = v6520;

    // 0x140d9d13b: add rsi, rax
    rsi = v6510;

    // 0x140d9d145: add rax, rsi
    rax = v6550;

    // 0x140d9d156: mov r11, qword ptr [rbp - 0x78]
    r11 = v2940;

    // 0x140d9d160: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4803;

    // 0x140d9d16e: mov r13, qword ptr [rbp - 0xf8]
    r13 = v2673;

    // 0x140d9d175: mov rdx, qword ptr [rbp - 8]
    rdx = v6096;

    // 0x140d9d17d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6272;

    // 0x140d9d197: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4696;

    // 0x140d9d19e: mov r8, r10
    r8 = v6667;

    // 0x140d9d1a1: or r8, rdi
    r8 = v6669;

    // 0x140d9d1a7: mov rdx, r11
    rdx = v6582;

    // 0x140d9d1b8: mov rax, r8
    rax = v6687;

    // 0x140d9d1bf: add rax, rsi
    rax = v6584;

    // 0x140d9d1d8: add rcx, r8
    rcx = v6707;

    // 0x140d9d1db: add rdx, r8
    rdx = v6707;

    // 0x140d9d1de: mov r11, qword ptr [rbp - 0x10]
    r11 = v5655;

    // 0x140d9d1e6: add rax, rcx
    rax = v6739;

    // 0x140d9d1e9: sub rdx, rcx
    rdx = v6729;

    // 0x140d9d1f0: add rdx, rax
    rdx = v6743;

    // 0x140d9d208: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2984;

    // 0x140d9d20f: mov rcx, rdi
    rcx = v6791;

    // 0x140d9d212: sub rcx, rax
    rcx = t8;

    // 0x140d9d21f: add rdx, rcx
    rdx = t9;

    // 0x140d9d222: imul rdx, qword ptr [rbp - 0x58]
    rdx = v6805;

    // 0x140d9d234: add rcx, rdx
    rcx = t10;

    // 0x140d9d247: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2997;

    // 0x140d9d24e: mov rax, qword ptr [rbp - 0x40]
    rax = v3995;

    // 0x140d9d252: sub rcx, rax
    rcx = v6862;

    // 0x140d9d255: mov r12, qword ptr [rbp - 0x70]
    r12 = v5213;

    // 0x140d9d25c: imul r9, rcx
    r9 = v6866;

    // 0x140d9d260: mov rdx, rdi
    rdx = v6791;

    // 0x140d9d263: sub rdx, rax
    rdx = v6887;

    // 0x140d9d266: add rax, r9
    rax = v6883;

    // 0x140d9d269: sub rdx, r9
    rdx = t11;

    // 0x140d9d26c: sub rcx, r9
    rcx = t12;

    // 0x140d9d26f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5396;

    // 0x140d9d277: add rax, rdx
    rax = v6897;

    // 0x140d9d27a: sub rcx, rdx
    rcx = v6913;

    // 0x140d9d282: add rcx, rax
    rcx = v6927;

    // 0x140d9d296: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2792;

    // 0x140d9d2a7: mov r15, qword ptr [rbp - 0x50]
    r15 = v3430;

    // 0x140d9d2bc: sub rcx, rax
    rcx = v6968;

    // 0x140d9d2d3: mov r14, qword ptr [rbp - 0x18]
    r14 = v4863;

    // 0x140d9d2db: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5368;

    // 0x140d9d2e5: sub rdi, rsi
    rdi = v7036;

    // 0x140d9d2e8: mov r8, rdi
    r8 = v7044;

    // 0x140d9d2ff: mov r9, r11
    r9 = v6737;

    // 0x140d9d306: sub rcx, rsi
    rcx = v7064;

    // 0x140d9d309: sub rcx, rdi
    rcx = v7078;

    // 0x140d9d319: add rsi, rax
    rsi = v6988;

    // 0x140d9d31c: add rsi, rdi
    rsi = v7074;

    // 0x140d9d31f: mov r11, qword ptr [rbp - 0x90]
    r11 = v5814;

    // 0x140d9d32a: add rsi, r8
    rsi = v7122;

    // 0x140d9d337: sub rax, rsi
    rax = v7134;

    // 0x140d9d344: add rcx, rsi
    rcx = v7144;

    // 0x140d9d347: mov r10, qword ptr [rbp - 0x48]
    r10 = v5896;

    // 0x140d9d34f: add rcx, rax
    rcx = v7146;

    // 0x140d9d371: add rcx, rax
    rcx = v7185;

    // 0x140d9d38d: add rdx, rax
    rdx = v6994;

    // 0x140d9d3bd: add rsi, rdx
    rsi = v7251;

    // 0x140d9d3c4: sub rdx, rsi
    rdx = v7247;

    // 0x140d9d3d1: add rdi, rdx
    rdi = v7273;

    // 0x140d9d3d8: sub rdx, rdi
    rdx = v7265;

    // 0x140d9d3e5: add rcx, rdx
    rcx = v7295;

    // 0x140d9d3ec: sub rdx, rcx
    rdx = v7287;

    // 0x140d9d3f9: add r8, rdx
    r8 = v7317;

    // 0x140d9d400: sub rdx, r8
    rdx = v7309;

    // 0x140d9d40d: add r9, rdx
    r9 = v7339;

    // 0x140d9d414: sub rdx, r9
    rdx = v7331;

    // 0x140d9d41b: add rax, qword ptr [rbp - 0x80]
    rax = v2870;

    // 0x140d9d41f: add rax, rsi
    rax = v7365;

    // 0x140d9d422: add rax, rdi
    rax = v7373;

    // 0x140d9d425: add rax, rcx
    rax = v7381;

    // 0x140d9d428: add rax, r8
    rax = v7389;

    // 0x140d9d42b: add rax, r9
    rax = v7397;

    // 0x140d9d42e: add rax, rdx
    rax = v7405;

    // 0x140d9d442: mov r12, r13
    r12 = v6604;

    // 0x140d9d44c: pop rbp
    rbp = v2057;

    // 0x14091fa19: mov rbp, rsp
    rbp = v7454;

    // 0x14091fa23: mov rax, qword ptr [r12]
    rax = v6606;

    // 0x14091fa2e: mov rax, qword ptr [r12 + 8]
    rax = v6619;

    // 0x14091fa3a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14091fa46: mov rax, qword ptr [r12 + 0x48]
    rax = v6402;

    // 0x14091fa4f: mov rax, qword ptr [r12 + 0x50]
    rax = v6500;

    // 0x14091fa58: mov rax, qword ptr [r12 + 0x1a8]
    rax = v7220;

    // 0x14091fa74: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14091fa90: mov rdx, rdi
    rdx = v7562;

    // 0x14091fa93: mov r8, rdi
    r8 = v7562;

    // 0x14091faa9: imul rdi, r15
    rdi = v7597;

    // 0x14091fab5: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14091fabd: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14091facc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6763;

    // 0x14091fad8: mov r9, qword ptr [r12 + 0x100]
    r9 = v6827;

    // 0x14091fae7: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14091faf3: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14091fb02: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14091fb0e: mov r9, qword ptr [r12 + 0x170]
    r9 = v6947;

    // 0x14091fb1d: mov r9, qword ptr [r12 + 0x198]
    r9 = v7160;

    // 0x14091fb2c: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v7187;

    // 0x14091fb7a: mov r9, rdi
    r9 = v7782;

    // 0x14091fb9d: mov r11, rcx
    r11 = v7732;

    // 0x14091fbae: imul rbx, rsi
    rbx = v7813;

    // 0x14091fbb5: imul r9, r10
    r9 = v7872;

    // 0x14091fc06: imul rbx, rsi
    rbx = v7938;

    // 0x14091fc2e: imul rdi, r10
    rdi = v7979;

    // 0x14091fc49: imul rcx, r15
    rcx = v7911;

    // 0x14091fc51: imul rdx, r15
    rdx = v8047;

    // 0x14091fc59: mov rcx, r15
    rcx = v7560;

    // 0x14091fcc3: imul rbx, rdx
    rbx = v8134;

    // 0x14091fcca: imul r15, rsi
    r15 = v8179;

    // 0x14091fce1: imul rdi, r10
    rdi = v8221;

    // 0x14091fd0b: mov rsi, rcx
    rsi = v8085;

    // 0x14091fd12: imul r14, rcx
    r14 = v8260;

    // 0x14091fd4a: imul rcx, rdx
    rcx = v8348;

    // 0x14091fd6e: imul r11, r10
    r11 = v8387;

    // 0x14091fd72: mov rbx, r10
    rbx = v7769;

    // 0x14091fd82: mov r10, rax
    r10 = v7541;

    // 0x14091fdab: imul r14, rsi
    r14 = v8430;

    // 0x14091fdc0: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7641;

    // 0x14091fdc4: mov r15, rdi
    r15 = v8489;

    // 0x14091fdc7: xor r15, r11
    r15 = v8487;

    // 0x14091fdce: mov rcx, r15
    rcx = v8500;

    // 0x14091fdd5: mov r14, r15
    r14 = v8500;

    // 0x14091fdf0: mov r13, rdi
    r13 = v8489;

    // 0x14091fdf3: mov rax, rdi
    rax = v8489;

    // 0x14091fdf6: xor r13, r12
    r13 = v8540;

    // 0x14091fdfd: mov rcx, r13
    rcx = v8553;

    // 0x14091fe04: mov rdi, r13
    rdi = v8553;

    // 0x14091fe36: mov r15, rax
    r15 = v8544;

    // 0x14091fe39: xor r15, r14
    r15 = v8621;

    // 0x14091fe40: mov rcx, r15
    rcx = v8632;

    // 0x14091fe47: mov r12, r15
    r12 = v8632;

    // 0x14091fe4e: shr r12, cl
    r12 = v8647;

    // 0x14091fe72: mov r12, rax
    r12 = v8544;

    // 0x14091fe75: xor r12, r14
    r12 = v8688;

    // 0x14091fe7c: mov rcx, r12
    rcx = v8699;

    // 0x14091fe83: mov r13, r12
    r13 = v8699;

    // 0x14091feb8: mov r12, rax
    r12 = v8544;

    // 0x14091febb: xor r12, r15
    r12 = v8771;

    // 0x14091fec2: mov rcx, r12
    rcx = v8782;

    // 0x14091fec9: mov r13, r12
    r13 = v8782;

    // 0x14091fef0: mov r8, rdi
    r8 = v8846;

    // 0x14091fefd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7515;

    // 0x14091ff01: mov r12, rsi
    r12 = v8852;

    // 0x14091ff0b: mov rcx, r12
    rcx = v8863;

    // 0x14091ff12: mov rdi, r12
    rdi = v8863;

    // 0x14091ff34: mov r12, rsi
    r12 = v8852;

    // 0x14091ff3e: mov rcx, r12
    rcx = v8932;

    // 0x14091ff45: mov r14, r12
    r14 = v8932;

    // 0x14091ff63: mov r12, rsi
    r12 = v8852;

    // 0x14091ff6d: mov rcx, r12
    rcx = v8990;

    // 0x14091ff74: mov r13, r12
    r13 = v8990;

    // 0x14091ffaf: mov r12, rsi
    r12 = v8852;

    // 0x14091ffb9: mov rcx, r12
    rcx = v9073;

    // 0x14091ffc0: mov r13, r12
    r13 = v9073;

    // 0x140920000: sub r14, r11
    r14 = v9164;

    // 0x140920003: imul r14, r8
    r14 = v9166;

    // 0x140920011: mov r12, r8
    r12 = v9192;

    // 0x140920025: mov rcx, rsi
    rcx = v9205;

    // 0x14092002c: mov r8, rsi
    r8 = v9205;

    // 0x14092004e: add r14, r11
    r14 = v9174;

    // 0x140920051: mov rcx, r8
    rcx = v9263;

    // 0x140920068: add r8, r14
    r8 = v9281;

    // 0x140920075: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7528;

    // 0x140920079: mov rsi, rdx
    rsi = v9323;

    // 0x14092007c: xor rsi, r11
    rsi = t13;

    // 0x14092007f: imul rsi, r11
    rsi = t14;

    // 0x140920083: mov rcx, rsi
    rcx = v9334;

    // 0x140920086: shr rcx, 0x3c
    rcx = t15;

    // 0x14092008a: mov rdi, rsi
    rdi = v9334;

    // 0x14092008d: shr rdi, 0x20
    rdi = t16;

    // 0x140920091: shr rdi, cl
    rdi = t17;

    // 0x140920094: xor rdi, rsi
    rdi = t18;

    // 0x1409200a1: mov r15, rdx
    r15 = v9323;

    // 0x1409200a4: xor r15, r14
    r15 = t19;

    // 0x1409200a7: imul r15, r14
    r15 = t20;

    // 0x1409200ab: mov rcx, r15
    rcx = v9381;

    // 0x1409200ae: shr rcx, 0x3c
    rcx = t21;

    // 0x1409200b2: mov rsi, r15
    rsi = v9381;

    // 0x1409200b5: shr rsi, 0x20
    rsi = t22;

    // 0x1409200b9: shr rsi, cl
    rsi = t23;

    // 0x1409200bc: imul rdi, r11
    rdi = t24;

    // 0x1409200c0: xor rsi, r15
    rsi = t25;

    // 0x1409200c3: imul rsi, r14
    rsi = t26;

    // 0x1409200c7: xor rdi, rsi
    rdi = t27;

    // 0x1409200d4: mov r15, rdx
    r15 = v9323;

    // 0x1409200d7: xor r15, r14
    r15 = t28;

    // 0x1409200da: imul r15, r14
    r15 = t29;

    // 0x1409200de: mov rcx, r15
    rcx = v9443;

    // 0x1409200e1: shr rcx, 0x3c
    rcx = t30;

    // 0x1409200e5: mov r11, r15
    r11 = v9443;

    // 0x1409200e8: shr r11, 0x20
    r11 = t31;

    // 0x1409200ec: shr r11, cl
    r11 = t32;

    // 0x1409200f9: xor rcx, rdi
    rcx = t33;

    // 0x1409200fc: mov r12, rcx
    r12 = v9474;

    // 0x140920106: xor r11, r15
    r11 = t34;

    // 0x140920109: imul r11, r14
    r11 = t35;

    // 0x14092010d: xor r11, rsi
    r11 = t36;

    // 0x14092011a: xor rdx, rdi
    rdx = t37;

    // 0x14092011d: imul rdx, rdi
    rdx = t38;

    // 0x140920121: mov rcx, rdx
    rcx = v9521;

    // 0x140920124: shr rcx, 0x3c
    rcx = t39;

    // 0x140920128: mov r14, rdx
    r14 = v9521;

    // 0x14092012b: shr r14, 0x20
    r14 = t40;

    // 0x14092012f: shr r14, cl
    r14 = t41;

    // 0x14092013c: xor rcx, r11
    rcx = t42;

    // 0x14092013f: mov r11, rcx
    r11 = v9552;

    // 0x140920149: xor r14, rdx
    r14 = t43;

    // 0x14092014c: imul r14, rdi
    r14 = t44;

    // 0x140920150: xor r14, rsi
    r14 = t45;

    // 0x14092015d: xor rcx, r14
    rcx = t46;

    // 0x140920160: mov rdi, rcx
    rdi = v9592;

    // 0x14092016a: mov rsi, rbx
    rsi = v8399;

    // 0x140920186: imul rdx, rcx
    rdx = v9625;

    // 0x14092018a: mov r10, rdx
    r10 = v9646;

    // 0x140920194: mov rcx, r11
    rcx = v9559;

    // 0x140920197: or rcx, r12
    rcx = t47;

    // 0x14092019c: or rcx, rdi
    rcx = t48;

    // 0x14092019f: setne dl
    rdx = t49;

    // 0x1409201a2: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7841;

    // 0x1409201aa: and edi, edx
    rdi = t50;

    // 0x1409201c1: imul rbx, rdi
    rbx = t51;

    // 0x1409201c5: add rcx, rbx
    rcx = t52;

    // 0x1409201d2: sub r13, rcx
    r13 = t53;

    // 0x1409201df: mov rdi, rax
    rdi = v8544;

    // 0x1409201e2: mov r14, rax
    r14 = v8544;

    // 0x1409201e5: xor r14, rsi
    r14 = v9752;

    // 0x1409201ec: mov rcx, r14
    rcx = v9765;

    // 0x1409201f3: mov r10, r14
    r10 = v9765;

    // 0x140920207: mov r15, rax
    r15 = v8544;

    // 0x14092020a: xor r15, r12
    r15 = v9794;

    // 0x140920211: mov rcx, r15
    rcx = v9805;

    // 0x140920218: mov rax, r15
    rax = v9805;

    // 0x14092024a: mov r14, rdi
    r14 = v9754;

    // 0x14092024d: xor r14, r10
    r14 = v9872;

    // 0x140920254: mov rcx, r14
    rcx = v9883;

    // 0x14092025b: mov r15, r14
    r15 = v9883;

    // 0x140920286: mov r15, rdi
    r15 = v9754;

    // 0x140920289: xor r15, r14
    r15 = v9939;

    // 0x140920290: mov rcx, r15
    rcx = v9950;

    // 0x140920297: mov r12, r15
    r12 = v9950;

    // 0x1409202bb: mov r14, qword ptr [rbp - 0x40]
    r14 = v8085;

    // 0x1409202c2: mov r15, qword ptr [rbp - 0x90]
    r15 = v8410;

    // 0x1409202d3: imul r13, rdx
    r13 = v9744;

    // 0x1409202dd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8055;

    // 0x1409202e9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8018;

    // 0x1409202ed: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8070;

    // 0x140920307: xor rdi, rdx
    rdi = v10091;

    // 0x14092030e: mov rcx, rdi
    rcx = v10100;

    // 0x140920315: mov r12, rdi
    r12 = v10100;

    // 0x140920329: mov r10, qword ptr [rbp - 0x48]
    r10 = v8468;

    // 0x14092032d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8301;

    // 0x140920349: mov rax, r12
    rax = v10164;

    // 0x14092034f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9646;

    // 0x140920359: sub rax, rbx
    rax = t54;

    // 0x14092035c: sub rax, r13
    rax = t55;

    // 0x140920369: add rcx, rax
    rcx = t56;

    // 0x140920376: add r8, rbx
    r8 = t57;

    // 0x140920379: add r8, r13
    r8 = t58;

    // 0x140920386: add rax, r8
    rax = t59;

    // 0x14092038d: mov r14, r11
    r14 = v10146;

    // 0x140920390: add rax, rcx
    rax = v10262;

    // 0x140920397: mov r8, qword ptr [rbp - 0xd8]
    r8 = v7489;

    // 0x14092039e: mov r9, qword ptr [rbp - 0xc8]
    r9 = v7680;

    // 0x1409203a5: sub r8, r9
    r8 = t60;

    // 0x1409203a8: mov rax, qword ptr [rbp - 0x80]
    rax = v8892;

    // 0x1409203b0: add r9, rax
    r9 = v10297;

    // 0x1409203bd: mov rdx, r15
    rdx = v10017;

    // 0x1409203c3: sub rcx, r9
    rcx = t61;

    // 0x1409203d0: add rsi, rcx
    rsi = t62;

    // 0x1409203d3: imul rsi, qword ptr [rbp - 0x78]
    rsi = v10342;

    // 0x1409203d8: add rax, rsi
    rax = v10350;

    // 0x1409203db: sub r8, rax
    r8 = t63;

    // 0x1409203e0: mov rax, r15
    rax = v10017;

    // 0x1409203e9: mov r11, qword ptr [rbp - 0x10]
    r11 = v10059;

    // 0x1409203ed: mov r15, r11
    r15 = v10389;

    // 0x1409203f3: mov rdi, r8
    rdi = v10362;

    // 0x1409203fb: sub r15, r9
    r15 = t64;

    // 0x1409203fe: sub r15, rsi
    r15 = t65;

    // 0x140920401: mov rcx, rax
    rcx = v10372;

    // 0x14092040d: mov rdx, r11
    rdx = v10389;

    // 0x140920413: sub r15, rdi
    r15 = v10414;

    // 0x140920416: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9633;

    // 0x14092041a: imul r15, rbx
    r15 = v10450;

    // 0x14092041e: lea rcx, [r9 + rsi]
    rcx = t66;

    // 0x140920422: lea rax, [rdi + r15]
    rax = v10460;

    // 0x140920426: add rcx, rax
    rcx = t67;

    // 0x140920429: sub r8, rax
    r8 = t68;

    // 0x14092043a: sub rdx, r9
    rdx = t64;

    // 0x14092043d: sub r10, r9
    r10 = t64;

    // 0x140920440: sub rdx, rsi
    rdx = t69;

    // 0x140920443: sub r10, rsi
    r10 = t70;

    // 0x140920446: sub rdx, rdi
    rdx = v10506;

    // 0x140920449: sub r10, rdi
    r10 = v10514;

    // 0x14092044c: sub rdx, r15
    rdx = t71;

    // 0x14092044f: sub r10, r15
    r10 = t72;

    // 0x140920452: mov rax, r8
    rax = v10476;

    // 0x140920455: imul rax, qword ptr [rbp - 0x18]
    rax = t73;

    // 0x14092045a: add rcx, rax
    rcx = t74;

    // 0x14092045d: sub rdx, rax
    rdx = t75;

    // 0x140920460: sub r10, rax
    r10 = t76;

    // 0x140920463: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10026;

    // 0x140920467: imul rdx, rsi
    rdx = v10568;

    // 0x14092046b: add rcx, rdx
    rcx = t77;

    // 0x14092046e: sub r10, rdx
    r10 = t78;

    // 0x140920479: add r10, rcx
    r10 = v10590;

    // 0x14092047c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9592;

    // 0x140920483: or r8, qword ptr [rbp - 0xa8]
    r8 = t79;

    // 0x14092048a: mov rax, qword ptr [rbp - 0xe0]
    rax = v7502;

    // 0x140920491: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7667;

    // 0x140920495: sub rdx, rax
    rdx = t80;

    // 0x140920498: mov rcx, r14
    rcx = v10274;

    // 0x14092049b: or rcx, rsi
    rcx = v10584;

    // 0x14092049e: mov rdi, rcx
    rdi = v10652;

    // 0x1409204a5: or r8, qword ptr [rbp - 0xb0]
    r8 = t81;

    // 0x1409204ac: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7841;

    // 0x1409204b3: sete cl
    rcx = t82;

    // 0x1409204b6: mov r15b, byte ptr [rbp - 1]
    r15 = t83;

    // 0x1409204bd: or sil, cl
    rsi = t84;

    // 0x1409204c0: movzx r14d, sil
    r14 = t85;

    // 0x1409204c4: and r14d, ebx
    r14 = t86;

    // 0x1409204c7: or r14, rdi
    r14 = t87;

    // 0x1409204ca: imul r14, rdx
    r14 = t88;

    // 0x1409204ce: add r14, rax
    r14 = t89;

    // 0x1409204d1: mov rcx, r11
    rcx = v10389;

    // 0x1409204d4: mov r9, qword ptr [rbp - 0x20]
    r9 = v7693;

    // 0x1409204d8: or rcx, r9
    rcx = v10734;

    // 0x1409204db: lea rdx, [r11 + r9]
    rdx = v10734;

    // 0x1409204df: mov rbx, r11
    rbx = v10389;

    // 0x1409204e2: mov rsi, rdx
    rsi = v10743;

    // 0x1409204f2: mov r8, r9
    r8 = v10734;

    // 0x1409204f5: and r8, rdi
    r8 = t90;

    // 0x1409204f8: and rsi, rdi
    rsi = t91;

    // 0x1409204fb: shr r9, 0x24
    r9 = t92;

    // 0x1409204ff: mov rcx, r11
    rcx = v10389;

    // 0x140920509: or r11d, r9d
    r11 = t93;

    // 0x14092050f: adc ecx, r9d
    rcx = t94;

    // 0x140920518: sbb ecx, r11d
    rcx = t95;

    // 0x14092051b: shl rcx, 0x24
    rcx = t96;

    // 0x14092051f: or rcx, rdx
    rcx = v10842;

    // 0x140920528: mov rax, qword ptr [rbp - 0xe8]
    rax = v7628;

    // 0x14092052f: sub rax, rcx
    rax = t97;

    // 0x14092053e: or r12, qword ptr [rbp - 0x18]
    r12 = v9700;

    // 0x140920542: imul r12, rax
    r12 = t98;

    // 0x140920546: add r12, rcx
    r12 = t99;

    // 0x140920549: mov rax, rbx
    rax = v10745;

    // 0x14092054e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7693;

    // 0x140920552: or ecx, edx
    rcx = t100;

    // 0x140920554: lea r11d, [rbx + rdx]
    r11 = t101;

    // 0x140920558: mov esi, r11d
    rsi = t101;

    // 0x140920564: mov edi, edx
    rdi = t102;

    // 0x140920566: mov r15, rdx
    r15 = v10918;

    // 0x140920569: and edi, r13d
    rdi = t103;

    // 0x14092056c: and esi, r13d
    rsi = t104;

    // 0x140920572: mov rdx, rbx
    rdx = v10745;

    // 0x140920575: mov rcx, rbx
    rcx = v10745;

    // 0x14092057c: shr r15, 0x1b
    r15 = t105;

    // 0x140920580: mov r9d, r15d
    r9 = t106;

    // 0x140920583: and r9d, r13d
    r9 = t107;

    // 0x140920586: lea r8d, [rdx + r15]
    r8 = t108;

    // 0x14092058a: or r15d, edx
    r15 = t109;

    // 0x140920599: seta dil
    rdi = t110;

    // 0x14092059d: add r8d, ebx
    r8 = t108;

    // 0x1409205a0: mov esi, r8d
    rsi = t108;

    // 0x1409205a3: and esi, r13d
    rsi = t111;

    // 0x1409205a9: sub r8d, edi
    r8 = t112;

    // 0x1409205ac: and r13d, r8d
    r13 = t113;

    // 0x1409205af: shl r8, 0x1b
    r8 = t114;

    // 0x1409205b3: or r11, r8
    r11 = v11088;

    // 0x1409205be: mov rax, qword ptr [rbp - 0x20]
    rax = v7693;

    // 0x1409205c2: shr rax, 0x36
    rax = t115;

    // 0x1409205cd: or r8d, eax
    r8 = t116;

    // 0x1409205f2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7439;

    // 0x1409205f9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10276;

    // 0x140920608: mov r14, rcx
    r14 = v11220;

    // 0x14092060b: seta al
    rax = t117;

    // 0x14092060e: add r15d, edi
    r15 = t118;

    // 0x140920611: neg r15d
    r15 = t119;

    // 0x14092061d: sete cl
    rcx = t120;

    // 0x140920620: and ecx, edi
    rcx = t121;

    // 0x140920622: or ecx, eax
    rcx = t122;

    // 0x140920624: add ecx, r8d
    rcx = t123;

    // 0x140920627: mov rax, qword ptr [rbp - 0x10]
    rax = v11102;

    // 0x14092062b: add eax, dword ptr [rbp - 0x20]
    rax = t124;

    // 0x14092062e: add eax, r9d
    rax = t124;

    // 0x140920631: sub eax, ecx
    rax = t125;

    // 0x140920633: mov rcx, rax
    rcx = v11340;

    // 0x140920640: and rax, r11
    rax = t126;

    // 0x140920643: shl rcx, 0x36
    rcx = t127;

    // 0x140920647: or rax, rcx
    rax = t128;

    // 0x140920654: imul rcx, rax
    rcx = t129;

    // 0x140920658: sub rax, r12
    rax = t130;

    // 0x14092065b: mov r13, qword ptr [rbp - 0x60]
    r13 = v10026;

    // 0x14092065f: imul rax, r13
    rax = v11379;

    // 0x140920663: sub rcx, r12
    rcx = t131;

    // 0x140920666: add r12, rax
    r12 = t132;

    // 0x140920669: sub rcx, rax
    rcx = t133;

    // 0x14092066c: mov r15, qword ptr [rbp - 0x40]
    r15 = v10274;

    // 0x140920674: add rcx, r12
    rcx = v11401;

    // 0x14092067e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7641;

    // 0x140920682: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7719;

    // 0x14092068c: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v7861;

    // 0x140920693: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10877;

    // 0x140920697: or rcx, rdi
    rcx = v11454;

    // 0x14092069a: imul rcx, rdx
    rcx = v11446;

    // 0x1409206a2: mov r8, rcx
    r8 = v11465;

    // 0x1409206ba: imul rcx, rdi
    rcx = v11486;

    // 0x1409206c7: mov r11, qword ptr [rbp - 0x18]
    r11 = v9700;

    // 0x1409206cf: add rax, rcx
    rax = v11520;

    // 0x1409206d2: sub rdx, rcx
    rdx = v11510;

    // 0x1409206d5: mov r12, qword ptr [rbp - 0x58]
    r12 = v10652;

    // 0x1409206dd: add rdx, rax
    rdx = v11524;

    // 0x1409206e7: mov rdi, qword ptr [rbp - 0x108]
    rdi = v7706;

    // 0x1409206ee: mov rsi, qword ptr [rbp - 0x110]
    rsi = v7654;

    // 0x1409206f5: sub rdi, rsi
    rdi = t134;

    // 0x140920702: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8892;

    // 0x140920718: mov r8, qword ptr [rbp - 0x78]
    r8 = v9146;

    // 0x14092071c: or rcx, r8
    rcx = v11591;

    // 0x14092071f: mov r9, qword ptr [rbp - 0x30]
    r9 = v9234;

    // 0x140920723: or rcx, r9
    rcx = v11593;

    // 0x140920726: imul rcx, rdi
    rcx = v11569;

    // 0x14092072a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10076;

    // 0x14092072e: sub rbx, rsi
    rbx = t135;

    // 0x140920731: add rsi, rcx
    rsi = t136;

    // 0x140920734: sub rbx, rcx
    rbx = t137;

    // 0x140920737: sub rdi, rcx
    rdi = t138;

    // 0x14092073a: mov rcx, rbx
    rcx = v11631;

    // 0x14092073d: mov r10, qword ptr [rbp - 0x68]
    r10 = v9633;

    // 0x140920741: imul rcx, r10
    rcx = v11647;

    // 0x140920745: add rsi, rcx
    rsi = t139;

    // 0x140920748: sub rdi, rcx
    rdi = t140;

    // 0x14092074b: sub rbx, rcx
    rbx = t141;

    // 0x14092074e: mov rcx, rdi
    rcx = v11663;

    // 0x140920751: imul rcx, r11
    rcx = t142;

    // 0x140920755: add rsi, rcx
    rsi = t143;

    // 0x140920758: sub rbx, rcx
    rbx = t144;

    // 0x14092075b: imul rbx, r12
    rbx = v11693;

    // 0x14092075f: add rbx, rsi
    rbx = t145;

    // 0x140920773: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9263;

    // 0x14092077d: imul rcx, r11
    rcx = t146;

    // 0x140920781: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10164;

    // 0x140920788: sub rsi, rcx
    rsi = t147;

    // 0x14092078b: mov rbx, rsi
    rbx = v11750;

    // 0x140920798: add rsi, rbx
    rsi = t148;

    // 0x1409207a2: add rdi, rcx
    rdi = t149;

    // 0x1409207af: add rcx, rdi
    rcx = t150;

    // 0x1409207b6: add rcx, rsi
    rcx = v11788;

    // 0x1409207ca: add rcx, rdx
    rcx = v11819;

    // 0x1409207cd: imul rcx, r8
    rcx = v11821;

    // 0x1409207e5: sub rdx, rsi
    rdx = v11833;

    // 0x1409207f5: imul rdi, r10
    rdi = v11865;

    // 0x140920809: imul r8, r11
    r8 = t151;

    // 0x14092080d: sub rdx, r8
    rdx = t152;

    // 0x14092081a: add r9, rdx
    r9 = t153;

    // 0x14092081d: imul r9, r13
    r9 = v11909;

    // 0x140920821: sub rdx, r9
    rdx = t154;

    // 0x14092082e: add r10, rdx
    r10 = t155;

    // 0x140920835: add rax, qword ptr [rbp - 0xf8]
    rax = v7577;

    // 0x14092083f: add rax, rsi
    rax = v11951;

    // 0x140920845: add rax, r8
    rax = t156;

    // 0x140920848: add rax, r9
    rax = t157;

    // 0x14092084b: add rax, r10
    rax = v11983;

    // 0x140920858: add rcx, rax
    rcx = t158;

    // 0x14092085b: add rcx, qword ptr [rbp - 0x28]
    rcx = t159;

    // 0x14092085f: mov r12, r14
    r12 = v11257;

    // 0x140920869: pop rbp
    rbp = v7449;

    // 0x14040b59f: mov rsp, r12
    rsp = v12017;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10621;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10724;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6402;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6500;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6570;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11423;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11546;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6827;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11705;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12051;

    // 0x14014ff7b: mov rax, rcx
    rax = v12045;

    // 0x14014ff88: mov r10, rsi
    r10 = v12179;

    // 0x14014ff8b: imul r10, r8
    r10 = t160;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12187;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t161;

    // 0x14014ff96: mov rcx, r10
    rcx = v12187;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t162;

    // 0x14014ff9d: shr rbx, cl
    rbx = t163;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12101;

    // 0x14014ffa3: xor rbx, r10
    rbx = t164;

    // 0x14014ffa6: imul rbx, r8
    rbx = t165;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t166;

    // 0x14014ffad: shl rax, 0x30
    rax = t167;

    // 0x14014ffb1: or rax, r9
    rax = t168;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t169;

    // 0x14014ffc9: neg rcx
    rcx = t170;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t171;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t172;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t173;

    // 0x14014fff8: imul rdx, rbx
    rdx = t174;

    // 0x140150003: sub r9, rdx
    r9 = t175;

    // 0x140150006: mov rdx, rax
    rdx = v12243;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t176;
    *(uint8_t*)0x7fff001fee4e = t177;
    *(uint8_t*)0x7fff001fee4d = t178;
    *(uint8_t*)0x7fff001fee4c = t179;
    *(uint8_t*)0x7fff001fee4b = t180;
    *(uint8_t*)0x7fff001fee4a = t181;
    *(uint8_t*)0x7fff001fee49 = t182;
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
    *(uint8_t*)0x7fff001fee77 = t183;
    *(uint8_t*)0x7fff001fee76 = t184;
    *(uint8_t*)0x7fff001fee75 = t185;
    *(uint8_t*)0x7fff001fee74 = t186;
    *(uint8_t*)0x7fff001fee73 = t187;
    *(uint8_t*)0x7fff001fee72 = t188;
    *(uint8_t*)0x7fff001fee71 = t189;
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
    *(uint8_t*)0x7fff001fee97 = t190;
    *(uint8_t*)0x7fff001fee96 = t191;
    *(uint8_t*)0x7fff001fee95 = t192;
    *(uint8_t*)0x7fff001fee94 = t193;
    *(uint8_t*)0x7fff001fee93 = t194;
    *(uint8_t*)0x7fff001fee92 = t195;
    *(uint8_t*)0x7fff001fee91 = t196;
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
    *(uint8_t*)0x7fff001feecf = t197;
    *(uint8_t*)0x7fff001feece = t198;
    *(uint8_t*)0x7fff001feecd = t199;
    *(uint8_t*)0x7fff001feecc = t200;
    *(uint8_t*)0x7fff001feecb = t201;
    *(uint8_t*)0x7fff001feeca = t202;
    *(uint8_t*)0x7fff001feec9 = t203;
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
    *(uint8_t*)0x7fff001fee27 = t204;
    *(uint8_t*)0x7fff001fee26 = t205;
    *(uint8_t*)0x7fff001fee25 = t206;
    *(uint8_t*)0x7fff001fee24 = t207;
    *(uint8_t*)0x7fff001fee23 = t208;
    *(uint8_t*)0x7fff001fee22 = t209;
    *(uint8_t*)0x7fff001fee21 = t210;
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
    *(uint8_t*)0x7fff001fef2f = t211;
    *(uint8_t*)0x7fff001fef2e = t212;
    *(uint8_t*)0x7fff001fef2d = t213;
    *(uint8_t*)0x7fff001fef2c = t214;
    *(uint8_t*)0x7fff001fef2b = t215;
    *(uint8_t*)0x7fff001fef2a = t216;
    *(uint8_t*)0x7fff001fef29 = t217;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t218;
    *(uint8_t*)0x7fff001fef3e = t219;
    *(uint8_t*)0x7fff001fef3d = t220;
    *(uint8_t*)0x7fff001fef3c = t221;
    *(uint8_t*)0x7fff001fef3b = t222;
    *(uint8_t*)0x7fff001fef3a = t223;
    *(uint8_t*)0x7fff001fef39 = t224;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t225;
    *(uint8_t*)0x7fff001fef46 = t226;
    *(uint8_t*)0x7fff001fef45 = t227;
    *(uint8_t*)0x7fff001fef44 = t228;
    *(uint8_t*)0x7fff001fef43 = t229;
    *(uint8_t*)0x7fff001fef42 = t230;
    *(uint8_t*)0x7fff001fef41 = t231;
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
    *(uint8_t*)0x7fff001fef67 = t232;
    *(uint8_t*)0x7fff001fef66 = t233;
    *(uint8_t*)0x7fff001fef65 = t234;
    *(uint8_t*)0x7fff001fef64 = t235;
    *(uint8_t*)0x7fff001fef63 = t236;
    *(uint8_t*)0x7fff001fef62 = t237;
    *(uint8_t*)0x7fff001fef61 = t238;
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
    *(uint8_t*)0x7fff001fef97 = t239;
    *(uint8_t*)0x7fff001fef96 = t240;
    *(uint8_t*)0x7fff001fef95 = t241;
    *(uint8_t*)0x7fff001fef94 = t242;
    *(uint8_t*)0x7fff001fef93 = t243;
    *(uint8_t*)0x7fff001fef92 = t244;
    *(uint8_t*)0x7fff001fef91 = t245;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t246;
    *(uint8_t*)0x7fff001fef9e = t247;
    *(uint8_t*)0x7fff001fef9d = t248;
    *(uint8_t*)0x7fff001fef9c = t249;
    *(uint8_t*)0x7fff001fef9b = t250;
    *(uint8_t*)0x7fff001fef9a = t251;
    *(uint8_t*)0x7fff001fef99 = t252;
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
    *(uint8_t*)0x7fff001fefb7 = t253;
    *(uint8_t*)0x7fff001fefb6 = t254;
    *(uint8_t*)0x7fff001fefb5 = t255;
    *(uint8_t*)0x7fff001fefb4 = t256;
    *(uint8_t*)0x7fff001fefb3 = t257;
    *(uint8_t*)0x7fff001fefb2 = t258;
    *(uint8_t*)0x7fff001fefb1 = t259;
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

    // 0x1403f981b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f0aa7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f0ab8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d9c4f6: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d9c505: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x140d9c511: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t260;
    *(uint8_t*)0x7fff001fedd6 = t261;
    *(uint8_t*)0x7fff001fedd5 = t262;
    *(uint8_t*)0x7fff001fedd4 = t263;
    *(uint8_t*)0x7fff001fedd3 = t264;
    *(uint8_t*)0x7fff001fedd2 = t265;
    *(uint8_t*)0x7fff001fedd1 = t266;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x140d9c51a: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x140d9c526: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t267;
    *(uint8_t*)0x7fff001fed46 = t268;
    *(uint8_t*)0x7fff001fed45 = t269;
    *(uint8_t*)0x7fff001fed44 = t270;
    *(uint8_t*)0x7fff001fed43 = t271;
    *(uint8_t*)0x7fff001fed42 = t272;
    *(uint8_t*)0x7fff001fed41 = t273;
    *(uint64_t*)0x7fff001fed40 = v2831;

    // 0x140d9c535: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t274;
    *(uint8_t*)0x7fff001fed36 = t275;
    *(uint8_t*)0x7fff001fed35 = t276;
    *(uint8_t*)0x7fff001fed34 = t277;
    *(uint8_t*)0x7fff001fed33 = t278;
    *(uint8_t*)0x7fff001fed32 = t279;
    *(uint8_t*)0x7fff001fed31 = t280;
    *(uint64_t*)0x7fff001fed30 = v2844;

    // 0x140d9c544: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2857;

    // 0x140d9c571: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe5bbefc1c252d974;

    // 0x140d9c578: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2900;

    // 0x140d9c5a1: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2940;

    // 0x140d9c5af: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x140d9c5be: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t281;
    *(uint8_t*)0x7fff001fed2e = t282;
    *(uint8_t*)0x7fff001fed2d = t283;
    *(uint8_t*)0x7fff001fed2c = t284;
    *(uint8_t*)0x7fff001fed2b = t285;
    *(uint8_t*)0x7fff001fed2a = t286;
    *(uint8_t*)0x7fff001fed29 = t287;
    *(uint64_t*)0x7fff001fed28 = v2984;

    // 0x140d9c5cd: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t288;
    *(uint8_t*)0x7fff001fed26 = t289;
    *(uint8_t*)0x7fff001fed25 = t290;
    *(uint8_t*)0x7fff001fed24 = t291;
    *(uint8_t*)0x7fff001fed23 = t292;
    *(uint8_t*)0x7fff001fed22 = t293;
    *(uint8_t*)0x7fff001fed21 = t294;
    *(uint64_t*)0x7fff001fed20 = v2997;

    // 0x140d9c5f9: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v2870;

    // 0x140d9c606: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3040;

    // 0x140d9c684: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3204;

    // 0x140d9c6b4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3177;

    // 0x140d9c6ce: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3302;

    // 0x140d9c719: cmp r11, rax
    *(bytes<0>*)<sym> = 0x22b54d71ba2eb0df;

    // 0x140d9c71f: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3406;

    // 0x140d9c73d: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2872;

    // 0x140d9c7f4: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3012;

    // 0x140d9c81d: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3604;

    // 0x140d9c831: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3430;

    // 0x140d9c89a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9c8a1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3869;

    // 0x140d9c8ba: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3886;

    // 0x140d9c987: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3995;

    // 0x140d9c9fb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9ca08: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4289;

    // 0x140d9ca8a: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4438;

    // 0x140d9cb29: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4626;

    // 0x140d9cb63: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v4696;

    // 0x140d9cb99: mov qword ptr [rsi + r13], r8
    *(uint8_t*)0x7fff001fed1f = 0x6e;
    *(uint8_t*)0x7fff001fed1e = 0x4d;
    *(uint8_t*)0x7fff001fed1d = 0xb4;
    *(uint8_t*)0x7fff001fed1c = 0x3e;
    *(uint8_t*)0x7fff001fed1b = 0xfb;
    *(uint8_t*)0x7fff001fed1a = 0x8c;
    *(uint8_t*)0x7fff001fed19 = 0xf6;
    *(uint64_t*)0x7fff001fed18 = v4419;

    // 0x140d9cbb6: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4803;

    // 0x140d9cbeb: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4863;

    // 0x140d9cbf9: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v4894;

    // 0x140d9cd04: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd548816eeb92931;

    // 0x140d9cd14: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5213;

    // 0x140d9cd8d: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v5368;

    // 0x140d9cda3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5396;

    // 0x140d9ce84: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5655;

    // 0x140d9ced3: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe9996cb6e593dfc;

    // 0x140d9cf0f: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v5832;

    // 0x140d9cf6a: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v5952;

    // 0x140d9cf7a: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v5814;

    // 0x140d9cfbc: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v5896;

    // 0x140d9cfc3: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2e = 0x6c;
    *(uint8_t*)0x7fff001fee2d = 0xd3;
    *(uint8_t*)0x7fff001fee2c = 0xae;
    *(uint8_t*)0x7fff001fee2b = 0xf4;
    *(uint8_t*)0x7fff001fee2a = 0x3b;
    *(uint8_t*)0x7fff001fee29 = 0x24;
    *(uint64_t*)0x7fff001fee28 = v6096;

    // 0x140d9d04a: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v6250;

    // 0x140d9d051: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t295;
    *(uint8_t*)0x7fff001fedd6 = t296;
    *(uint8_t*)0x7fff001fedd5 = t297;
    *(uint8_t*)0x7fff001fedd4 = t298;
    *(uint8_t*)0x7fff001fedd3 = t299;
    *(uint8_t*)0x7fff001fedd2 = t300;
    *(uint8_t*)0x7fff001fedd1 = t301;
    *(uint64_t*)0x7fff001fedd0 = v6272;

    // 0x140d9d0a9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6380;

    // 0x140d9d179: mov qword ptr [r13], rdx
    *(uint64_t*)0x7fff001fee40 = v6606;

    // 0x140d9d181: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t302;
    *(uint8_t*)0x7fff001fee4e = t303;
    *(uint8_t*)0x7fff001fee4d = t304;
    *(uint8_t*)0x7fff001fee4c = t305;
    *(uint8_t*)0x7fff001fee4b = t306;
    *(uint8_t*)0x7fff001fee4a = t307;
    *(uint8_t*)0x7fff001fee49 = t308;
    *(uint64_t*)0x7fff001fee48 = v6619;

    // 0x140d9d185: mov qword ptr [r13 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6402;

    // 0x140d9d189: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t309;
    *(uint8_t*)0x7fff001fee96 = t310;
    *(uint8_t*)0x7fff001fee95 = t311;
    *(uint8_t*)0x7fff001fee94 = t312;
    *(uint8_t*)0x7fff001fee93 = t313;
    *(uint8_t*)0x7fff001fee92 = t314;
    *(uint8_t*)0x7fff001fee91 = t315;
    *(uint64_t*)0x7fff001fee90 = v6500;

    // 0x140d9d18d: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t316;
    *(uint8_t*)0x7fff001feece = t317;
    *(uint8_t*)0x7fff001feecd = t318;
    *(uint8_t*)0x7fff001feecc = t319;
    *(uint8_t*)0x7fff001feecb = t320;
    *(uint8_t*)0x7fff001feeca = t321;
    *(uint8_t*)0x7fff001feec9 = t322;
    *(uint64_t*)0x7fff001feec8 = v6570;

    // 0x140d9d1f3: mov qword ptr [r13 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v6763;

    // 0x140d9d237: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t323;
    *(uint8_t*)0x7fff001fef46 = t324;
    *(uint8_t*)0x7fff001fef45 = t325;
    *(uint8_t*)0x7fff001fef44 = t326;
    *(uint8_t*)0x7fff001fef43 = t327;
    *(uint8_t*)0x7fff001fef42 = t328;
    *(uint8_t*)0x7fff001fef41 = t329;
    *(uint64_t*)0x7fff001fef40 = v6827;

    // 0x140d9d285: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t330;
    *(uint8_t*)0x7fff001fefb6 = t331;
    *(uint8_t*)0x7fff001fefb5 = t332;
    *(uint8_t*)0x7fff001fefb4 = t333;
    *(uint8_t*)0x7fff001fefb3 = t334;
    *(uint8_t*)0x7fff001fefb2 = t335;
    *(uint8_t*)0x7fff001fefb1 = t336;
    *(uint64_t*)0x7fff001fefb0 = v6947;

    // 0x140d9d352: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7160;

    // 0x140d9d374: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7187;

    // 0x140d9d390: mov qword ptr [r13 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7220;

    // 0x14091fa18: push rbp
    *(uint8_t*)0x7fff001fee37 = t337;
    *(uint8_t*)0x7fff001fee36 = t338;
    *(uint8_t*)0x7fff001fee35 = t339;
    *(uint8_t*)0x7fff001fee34 = t340;
    *(uint8_t*)0x7fff001fee33 = t341;
    *(uint8_t*)0x7fff001fee32 = t342;
    *(uint8_t*)0x7fff001fee31 = t343;
    *(uint64_t*)0x7fff001fee30 = v7449;

    // 0x14091fa27: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x5d;
    *(uint8_t*)0x7fff001fedae = 0x6c;
    *(uint8_t*)0x7fff001fedad = 0xd3;
    *(uint8_t*)0x7fff001fedac = 0xae;
    *(uint8_t*)0x7fff001fedab = 0xf4;
    *(uint8_t*)0x7fff001fedaa = 0x3b;
    *(uint8_t*)0x7fff001feda9 = 0x24;
    *(uint64_t*)0x7fff001feda8 = v7476;

    // 0x14091fa33: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t344;
    *(uint8_t*)0x7fff001fed5e = t345;
    *(uint8_t*)0x7fff001fed5d = t346;
    *(uint8_t*)0x7fff001fed5c = t347;
    *(uint8_t*)0x7fff001fed5b = t348;
    *(uint8_t*)0x7fff001fed5a = t349;
    *(uint8_t*)0x7fff001fed59 = t350;
    *(uint64_t*)0x7fff001fed58 = v7489;

    // 0x14091fa3f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t351;
    *(uint8_t*)0x7fff001fed56 = t352;
    *(uint8_t*)0x7fff001fed55 = t353;
    *(uint8_t*)0x7fff001fed54 = t354;
    *(uint8_t*)0x7fff001fed53 = t355;
    *(uint8_t*)0x7fff001fed52 = t356;
    *(uint8_t*)0x7fff001fed51 = t357;
    *(uint64_t*)0x7fff001fed50 = v7502;

    // 0x14091fa4b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7515;

    // 0x14091fa54: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t358;
    *(uint8_t*)0x7fff001fee1e = t359;
    *(uint8_t*)0x7fff001fee1d = t360;
    *(uint8_t*)0x7fff001fee1c = t361;
    *(uint8_t*)0x7fff001fee1b = t362;
    *(uint8_t*)0x7fff001fee1a = t363;
    *(uint8_t*)0x7fff001fee19 = t364;
    *(uint64_t*)0x7fff001fee18 = v7528;

    // 0x14091fa6d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1106afcd2fbd6bbe;

    // 0x14091fac5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t365;
    *(uint8_t*)0x7fff001fed4e = t366;
    *(uint8_t*)0x7fff001fed4d = t367;
    *(uint8_t*)0x7fff001fed4c = t368;
    *(uint8_t*)0x7fff001fed4b = t369;
    *(uint8_t*)0x7fff001fed4a = t370;
    *(uint8_t*)0x7fff001fed49 = t371;
    *(uint64_t*)0x7fff001fed48 = v7628;

    // 0x14091fad4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7641;

    // 0x14091fae0: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t372;
    *(uint8_t*)0x7fff001fed26 = t373;
    *(uint8_t*)0x7fff001fed25 = t374;
    *(uint8_t*)0x7fff001fed24 = t375;
    *(uint8_t*)0x7fff001fed23 = t376;
    *(uint8_t*)0x7fff001fed22 = t377;
    *(uint8_t*)0x7fff001fed21 = t378;
    *(uint64_t*)0x7fff001fed20 = v7654;

    // 0x14091faef: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t379;
    *(uint8_t*)0x7fff001fedde = t380;
    *(uint8_t*)0x7fff001feddd = t381;
    *(uint8_t*)0x7fff001feddc = t382;
    *(uint8_t*)0x7fff001feddb = t383;
    *(uint8_t*)0x7fff001fedda = t384;
    *(uint8_t*)0x7fff001fedd9 = t385;
    *(uint64_t*)0x7fff001fedd8 = v7667;

    // 0x14091fafb: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t386;
    *(uint8_t*)0x7fff001fed6e = t387;
    *(uint8_t*)0x7fff001fed6d = t388;
    *(uint8_t*)0x7fff001fed6c = t389;
    *(uint8_t*)0x7fff001fed6b = t390;
    *(uint8_t*)0x7fff001fed6a = t391;
    *(uint8_t*)0x7fff001fed69 = t392;
    *(uint64_t*)0x7fff001fed68 = v7680;

    // 0x14091fb0a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t393;
    *(uint8_t*)0x7fff001fee16 = t394;
    *(uint8_t*)0x7fff001fee15 = t395;
    *(uint8_t*)0x7fff001fee14 = t396;
    *(uint8_t*)0x7fff001fee13 = t397;
    *(uint8_t*)0x7fff001fee12 = t398;
    *(uint8_t*)0x7fff001fee11 = t399;
    *(uint64_t*)0x7fff001fee10 = v7693;

    // 0x14091fb16: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t400;
    *(uint8_t*)0x7fff001fed2e = t401;
    *(uint8_t*)0x7fff001fed2d = t402;
    *(uint8_t*)0x7fff001fed2c = t403;
    *(uint8_t*)0x7fff001fed2b = t404;
    *(uint8_t*)0x7fff001fed2a = t405;
    *(uint8_t*)0x7fff001fed29 = t406;
    *(uint64_t*)0x7fff001fed28 = v7706;

    // 0x14091fb25: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x59;
    *(uint8_t*)0x7fff001fed36 = 0x55;
    *(uint8_t*)0x7fff001fed35 = 0xca;
    *(uint8_t*)0x7fff001fed34 = 0xcf;
    *(uint8_t*)0x7fff001fed33 = 0x30;
    *(uint8_t*)0x7fff001fed32 = 0x4f;
    *(uint8_t*)0x7fff001fed31 = 0x51;
    *(uint64_t*)0x7fff001fed30 = v7719;

    // 0x14091fb34: mov byte ptr [rdi + rsi], bl
    *(uint8_t*)0x140334299 = 0x1;

    // 0x14091fb41: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x308d6696358a68c5;

    // 0x14091fb44: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14091fb55: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x308d6696358a68c6;

    // 0x14091fb73: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v7577;

    // 0x14091fba4: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v7841;

    // 0x14091fc0a: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7861;

    // 0x14091fc35: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8018;

    // 0x14091fc4d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8055;

    // 0x14091fc55: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v8070;

    // 0x14091fc75: cmp rax, r11
    *(bytes<0>*)<sym> = 0x84681844e7601264;

    // 0x14091fd0e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8085;

    // 0x14091fd19: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x8a;
    *(uint8_t*)0x7fff001fed7e = 0x9b;
    *(uint8_t*)0x7fff001fed7d = 0xe;
    *(uint8_t*)0x7fff001fed7c = 0xac;
    *(uint8_t*)0x7fff001fed7b = 0x9;
    *(uint8_t*)0x7fff001fed7a = 0x70;
    *(uint8_t*)0x7fff001fed79 = 0xd;
    *(uint64_t*)0x7fff001fed78 = v8301;

    // 0x14091fdb2: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8468;

    // 0x14091fddf: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v7439;

    // 0x14091fee9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x75779635d99dfec7;

    // 0x14091ff1f: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8892;

    // 0x14091ffe5: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xfe;
    *(uint8_t*)0x7fff001feda6 = 0x71;
    *(uint8_t*)0x7fff001feda5 = 0x85;
    *(uint8_t*)0x7fff001feda4 = 0x46;
    *(uint8_t*)0x7fff001feda3 = 0xe2;
    *(uint8_t*)0x7fff001feda2 = 0xe9;
    *(uint8_t*)0x7fff001feda1 = 0x53;
    *(uint64_t*)0x7fff001feda0 = v8410;

    // 0x14091fff2: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9146;

    // 0x140920039: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9234;

    // 0x140920047: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xcc;
    *(uint8_t*)0x7fff001fed76 = 0xf5;
    *(uint8_t*)0x7fff001fed75 = 0x4e;
    *(uint8_t*)0x7fff001fed74 = 0xa1;
    *(uint8_t*)0x7fff001fed73 = 0x9a;
    *(uint8_t*)0x7fff001fed72 = 0xc;
    *(uint8_t*)0x7fff001fed71 = 0xb0;
    *(uint64_t*)0x7fff001fed70 = v9263;

    // 0x1409200ff: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t407;
    *(uint8_t*)0x7fff001fed8e = t408;
    *(uint8_t*)0x7fff001fed8d = t409;
    *(uint8_t*)0x7fff001fed8c = t410;
    *(uint8_t*)0x7fff001fed8b = t411;
    *(uint8_t*)0x7fff001fed8a = t412;
    *(uint8_t*)0x7fff001fed89 = t413;
    *(uint64_t*)0x7fff001fed88 = v9474;

    // 0x140920142: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t414;
    *(uint8_t*)0x7fff001fed86 = t415;
    *(uint8_t*)0x7fff001fed85 = t416;
    *(uint8_t*)0x7fff001fed84 = t417;
    *(uint8_t*)0x7fff001fed83 = t418;
    *(uint8_t*)0x7fff001fed82 = t419;
    *(uint8_t*)0x7fff001fed81 = t420;
    *(uint64_t*)0x7fff001fed80 = v9552;

    // 0x140920163: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t421;
    *(uint8_t*)0x7fff001fed96 = t422;
    *(uint8_t*)0x7fff001fed95 = t423;
    *(uint8_t*)0x7fff001fed94 = t424;
    *(uint8_t*)0x7fff001fed93 = t425;
    *(uint8_t*)0x7fff001fed92 = t426;
    *(uint8_t*)0x7fff001fed91 = t427;
    *(uint64_t*)0x7fff001fed90 = v9592;

    // 0x140920182: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9633;

    // 0x14092018d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xdb;
    *(uint8_t*)0x7fff001fed9e = 0x4c;
    *(uint8_t*)0x7fff001fed9d = 0x2a;
    *(uint8_t*)0x7fff001fed9c = 0xb4;
    *(uint8_t*)0x7fff001fed9b = 0x96;
    *(uint8_t*)0x7fff001fed9a = 0x26;
    *(uint8_t*)0x7fff001fed99 = 0x78;
    *(uint64_t*)0x7fff001fed98 = v9646;

    // 0x1409201aa: and edi, edx
    *(bytes<0>*)<sym> = t428;

    // 0x1409201ac: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t429;
    *(uint8_t*)0x7fff001fee1e = t430;
    *(uint8_t*)0x7fff001fee1d = t431;
    *(uint8_t*)0x7fff001fee1c = t432;
    *(uint8_t*)0x7fff001fee1b = t433;
    *(uint8_t*)0x7fff001fee1a = t434;
    *(uint8_t*)0x7fff001fee19 = t435;
    *(uint64_t*)0x7fff001fee18 = v9700;

    // 0x1409202cf: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10026;

    // 0x1409202e5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10059;

    // 0x1409202f5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10076;

    // 0x140920334: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10131;

    // 0x140920345: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x5;
    *(uint8_t*)0x7fff001fedee = 0x70;
    *(uint8_t*)0x7fff001feded = 0x89;
    *(uint8_t*)0x7fff001fedec = 0x27;
    *(uint8_t*)0x7fff001fedeb = 0x22;
    *(uint8_t*)0x7fff001fedea = 0xa4;
    *(uint8_t*)0x7fff001fede9 = 0xbe;
    *(uint64_t*)0x7fff001fede8 = v10164;

    // 0x140920393: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t436;
    *(uint8_t*)0x7fff001fee0e = t437;
    *(uint8_t*)0x7fff001fee0d = t438;
    *(uint8_t*)0x7fff001fee0c = t439;
    *(uint8_t*)0x7fff001fee0b = t440;
    *(uint8_t*)0x7fff001fee0a = t441;
    *(uint8_t*)0x7fff001fee09 = t442;
    *(uint64_t*)0x7fff001fee08 = v10276;

    // 0x140920471: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10274;

    // 0x1409204a1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10652;

    // 0x1409204c0: movzx r14d, sil
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x1409204c4: and r14d, ebx
    *(bytes<0>*)<sym> = t445;

    // 0x140920509: or r11d, r9d
    *(bytes<0>*)<sym> = t446;

    // 0x14092050c: cmp rsi, r8
    *(bytes<0>*)<sym> = t447;

    // 0x14092050f: adc ecx, r9d
    *(bytes<0>*)<sym> = t448;

    // 0x140920515: cmp rsi, rdx
    *(bytes<0>*)<sym> = v10768;

    // 0x140920518: sbb ecx, r11d
    *(bytes<0>*)<sym> = t449;

    // 0x14092053a: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10877;

    // 0x140920552: or ecx, edx
    *(bytes<0>*)<sym> = t450;

    // 0x140920554: lea r11d, [rbx + rdx]
    *(bytes<0>*)<sym> = t450;

    // 0x140920564: mov edi, edx
    *(bytes<0>*)<sym> = t450;

    // 0x140920569: and edi, r13d
    *(bytes<0>*)<sym> = t451;

    // 0x14092056c: and esi, r13d
    *(bytes<0>*)<sym> = t452;

    // 0x140920580: mov r9d, r15d
    *(bytes<0>*)<sym> = t453;

    // 0x140920583: and r9d, r13d
    *(bytes<0>*)<sym> = t454;

    // 0x140920586: lea r8d, [rdx + r15]
    *(bytes<0>*)<sym> = t453;

    // 0x14092058a: or r15d, edx
    *(bytes<0>*)<sym> = t453;

    // 0x14092058f: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140920596: cmp r11d, esi
    *(bytes<0>*)<sym> = t455;

    // 0x1409205a3: and esi, r13d
    *(bytes<0>*)<sym> = t456;

    // 0x1409205a9: sub r8d, edi
    *(bytes<0>*)<sym> = t457;

    // 0x1409205ac: and r13d, r8d
    *(bytes<0>*)<sym> = t458;

    // 0x1409205ba: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11102;

    // 0x1409205c6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t459;
    *(uint8_t*)0x7fff001fee16 = t460;
    *(uint8_t*)0x7fff001fee15 = t461;
    *(uint8_t*)0x7fff001fee14 = t462;
    *(uint8_t*)0x7fff001fee13 = t463;
    *(uint8_t*)0x7fff001fee12 = t464;
    *(uint8_t*)0x7fff001fee11 = t465;
    *(uint64_t*)0x7fff001fee10 = v11122;

    // 0x1409205cd: or r8d, eax
    *(bytes<0>*)<sym> = t466;

    // 0x1409205d2: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409205dd: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409205ef: cmp r13d, esi
    *(bytes<0>*)<sym> = t467;

    // 0x1409205fd: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t468;
    *(uint8_t*)0x7fff001fee46 = t469;
    *(uint8_t*)0x7fff001fee45 = t470;
    *(uint8_t*)0x7fff001fee44 = t471;
    *(uint8_t*)0x7fff001fee43 = t472;
    *(uint8_t*)0x7fff001fee42 = t473;
    *(uint8_t*)0x7fff001fee41 = t474;
    *(uint64_t*)0x7fff001fee40 = v11222;

    // 0x140920600: mov qword ptr [rcx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t475;
    *(uint8_t*)0x7fff001fee4e = t476;
    *(uint8_t*)0x7fff001fee4d = t477;
    *(uint8_t*)0x7fff001fee4c = t478;
    *(uint8_t*)0x7fff001fee4b = t479;
    *(uint8_t*)0x7fff001fee4a = t480;
    *(uint8_t*)0x7fff001fee49 = t481;
    *(uint64_t*)0x7fff001fee48 = v10621;

    // 0x140920604: mov qword ptr [rcx + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t482;
    *(uint8_t*)0x7fff001fee76 = t483;
    *(uint8_t*)0x7fff001fee75 = t484;
    *(uint8_t*)0x7fff001fee74 = t485;
    *(uint8_t*)0x7fff001fee73 = t486;
    *(uint8_t*)0x7fff001fee72 = t487;
    *(uint8_t*)0x7fff001fee71 = t488;
    *(uint64_t*)0x7fff001fee70 = v10724;

    // 0x14092060e: add r15d, edi
    *(bytes<0>*)<sym> = t489;

    // 0x140920611: neg r15d
    *(bytes<0>*)<sym> = t490;

    // 0x140920616: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t491;

    // 0x140920620: and ecx, edi
    *(bytes<0>*)<sym> = t492;

    // 0x140920622: or ecx, eax
    *(bytes<0>*)<sym> = t493;

    // 0x140920624: add ecx, r8d
    *(bytes<0>*)<sym> = t494;

    // 0x14092062b: add eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t466;

    // 0x140920631: sub eax, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x140920677: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t496;
    *(uint8_t*)0x7fff001fef2e = t497;
    *(uint8_t*)0x7fff001fef2d = t498;
    *(uint8_t*)0x7fff001fef2c = t499;
    *(uint8_t*)0x7fff001fef2b = t500;
    *(uint8_t*)0x7fff001fef2a = t501;
    *(uint8_t*)0x7fff001fef29 = t502;
    *(uint64_t*)0x7fff001fef28 = v11423;

    // 0x1409206e0: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11546;

    // 0x140920762: mov qword ptr [r14 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t503;
    *(uint8_t*)0x7fff001fefb6 = t504;
    *(uint8_t*)0x7fff001fefb5 = t505;
    *(uint8_t*)0x7fff001fefb4 = t506;
    *(uint8_t*)0x7fff001fefb3 = t507;
    *(uint8_t*)0x7fff001fefb2 = t508;
    *(uint8_t*)0x7fff001fefb1 = t509;
    *(uint64_t*)0x7fff001fefb0 = v11705;

    // 0x1409207b9: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t510;
    *(uint8_t*)0x7fff001fefde = t511;
    *(uint8_t*)0x7fff001fefdd = t512;
    *(uint8_t*)0x7fff001fefdc = t513;
    *(uint8_t*)0x7fff001fefdb = t514;
    *(uint8_t*)0x7fff001fefda = t515;
    *(uint8_t*)0x7fff001fefd9 = t516;
    *(uint64_t*)0x7fff001fefd8 = v11800;

    // 0x14040b5a2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xb5;
    *(uint64_t*)0x7fff001fee38 = 0x14040b5a7;

    // 0x14040b5af: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xb5;
    *(uint64_t*)0x7fff001feff8 = 0x14040b5b3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t517;
    *(uint8_t*)0x7fff001feff6 = t518;
    *(uint8_t*)0x7fff001feff5 = t519;
    *(uint8_t*)0x7fff001feff4 = t520;
    *(uint8_t*)0x7fff001feff3 = t521;
    *(uint8_t*)0x7fff001feff2 = t522;
    *(uint8_t*)0x7fff001feff1 = t523;
    *(uint64_t*)0x7fff001feff0 = v12057;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t524;
    *(uint8_t*)0x7fff001fefee = t525;
    *(uint8_t*)0x7fff001fefed = t526;
    *(uint8_t*)0x7fff001fefec = t527;
    *(uint8_t*)0x7fff001fefeb = t528;
    *(uint8_t*)0x7fff001fefea = t529;
    *(uint8_t*)0x7fff001fefe9 = t530;
    *(uint64_t*)0x7fff001fefe8 = v12065;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t531;
    *(uint8_t*)0x7fff001fefe6 = t532;
    *(uint8_t*)0x7fff001fefe5 = t533;
    *(uint8_t*)0x7fff001fefe4 = t534;
    *(uint8_t*)0x7fff001fefe3 = t535;
    *(uint8_t*)0x7fff001fefe2 = t536;
    *(uint8_t*)0x7fff001fefe1 = t537;
    *(uint64_t*)0x7fff001fefe0 = v12097;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t538;
    *(uint8_t*)0x7fff001fefde = t539;
    *(uint8_t*)0x7fff001fefdd = t540;
    *(uint8_t*)0x7fff001fefdc = t541;
    *(uint8_t*)0x7fff001fefdb = t542;
    *(uint8_t*)0x7fff001fefda = t543;
    *(uint8_t*)0x7fff001fefd9 = t544;
    *(uint64_t*)0x7fff001fefd8 = v12095;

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
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;
```
