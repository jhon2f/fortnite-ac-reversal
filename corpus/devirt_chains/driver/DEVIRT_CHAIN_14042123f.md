# Devirtualized pseudocode — chain driver_14042123f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042123f` |
| seed | `0x6853e709574a1364` |
| insns_emulated | `3543` |
| expected_insns | `883` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef402` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 831 |
| raw mem_writes | 6415 |
| stmts after lifting | 2134 |
| constant-only writes before fold | 1152 |
| constant-only writes after fold  | 1152 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 618 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef404
```

## CSE common sub-expressions

```
    t1 = (0x8 + v2844)
    t2 = (v2852 >> 0x27)
    t3 = (v2850 & v2861)
    t4 = zext<?>(v2878)
    t5 = (v2879 << 0x27)
    t6 = (v2887 | v2863)
    t7 = (v2922 - v2894)
    t8 = (v4520 ^ v4518)
    t9 = (v4522 * v4518)
   t10 = (v4533 >> 0x3c)
   t11 = (v4542 >> 0x20)
   t12 = (v4544 >> (zext<64>(extract<7:0>(v4535)) & 0x3f))
   t13 = (v4551 ^ v4529)
   t14 = (v4567 ^ v4565)
   t15 = (v4569 * v4565)
   t16 = (v4580 >> 0x3c)
   t17 = (v4589 >> 0x20)
   t18 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
   t19 = (v4558 * v4518)
   t20 = (v4598 ^ v4576)
   t21 = (v4609 * v4565)
   t22 = (v4605 ^ v4616)
   t23 = (v4629 ^ v4627)
   t24 = (v4631 * v4627)
   t25 = (v4642 >> 0x3c)
   t26 = (v4651 >> 0x20)
   t27 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
   t28 = (v4667 ^ v4620)
   t29 = (v4660 ^ v4638)
   t30 = (v4676 * v4627)
   t31 = (v4683 ^ v4616)
   t32 = (v4694 ^ v4687)
   t33 = (v4696 | v4669)
   t34 = (v4712 ^ v4710)
   t35 = (v4714 * v4710)
   t36 = (v4725 >> 0x3c)
   t37 = (v4734 >> 0x20)
   t38 = (v4736 >> (zext<64>(extract<7:0>(v4727)) & 0x3f))
   t39 = (v4743 ^ v4721)
   t40 = (v4750 * v4710)
   t41 = (v4757 ^ v4616)
   t42 = (v4768 ^ v4761)
   t43 = (v4770 | v4703)
   t44 = concat(0x0, ((v4829 == 1) ? 0x1 : 0x0))
   t45 = (v2844 ^ v4850)
   t46 = (v4852 * v4850)
   t47 = (v4863 >> 0x3c)
   t48 = (v4872 >> 0x20)
   t49 = (v4874 >> (zext<64>(extract<7:0>(v4865)) & 0x3f))
   t50 = zext<?>(v4903)
   t51 = (v4881 ^ v4859)
   t52 = (v4924 * v4850)
   t53 = (v4931 ^ v4616)
   t54 = (v4953 - v4510)
   t55 = (v4955 - v4813)
   t56 = (v5013 + v4963)
   t57 = (v5015 * v4911)
   t58 = (v4813 + v5242)
   t59 = (v5257 + v4510)
   t60 = (v5267 - v5259)
   t61 = (v5378 - v5242)
   t62 = (v5402 + v5394)
   t63 = (v5259 + v2792)
   t64 = (v5420 + v5445)
   t65 = (v5500 * v5502)
   t66 = (v5508 - v5568)
   t67 = (v5738 * v5625)
   t68 = (v5761 | v5616)
   t69 = (v5895 * v5897)
   t70 = (v5903 * v5897)
   t71 = (v5897 - v5909)
   t72 = (v5899 - v5923)
   t73 = (v5911 - v5956)
   t74 = (v6137 - v6118)
   t75 = (v6147 + v6139)
   t76 = (v5905 - v5923)
   t77 = (v6183 - v5950)
   t78 = (v6191 - v6168)
   t79 = (v6199 * v6207)
   t80 = (v6224 * v6226)
   t81 = (v6266 - v6251)
   t82 = (v6274 * v6207)
   t83 = (v6362 * v6207)
   t84 = (v6149 * v6207)
   t85 = (v6207 | v6329)
   t86 = (v6400 - v6408)
   t87 = (v6434 * v6389)
   t88 = (v6442 - v6458)
   t89 = (v6450 + v6458)
   t90 = (v6553 - v6525)
   t91 = (v6561 * v6389)
   t92 = (v6612 * v6593)
   t93 = (v6618 * v6595)
   t94 = (v6614 + v6620)
   t95 = (v6584 * v6624)
   t96 = (v6610 * v6593)
   t97 = (v6636 + v6620)
   t98 = (v6648 * v6593)
   t99 = (v6593 & 0xffffffffffffff00)
  t100 = (v6689 | v6682)
  t101 = (v6698 * v6691)
  t102 = (v6700 + v6640)
  t103 = (v6691 + v6640)
  t104 = (v6720 - v5746)
  t105 = (v6722 + v6730)
  t106 = (v6704 - v6632)
  t107 = (v6712 - v6632)
  t108 = (v5950 + v5923)
  t109 = (v5964 - v6848)
  t110 = (v6840 + v6848)
  t111 = (v6850 - v6866)
  t112 = (v6858 + v6866)
  t113 = (v6243 - v6907)
  t114 = (v6911 + v6282)
  t115 = (v6919 - v6282)
  t116 = (v6984 - v6370)
  t117 = (v6992 + v6370)
  t118 = (v7016 + v7008)
  t119 = (v7061 * v7053)
  t120 = (v7086 * v6595)
  t121 = (v7088 + v6650)
  t122 = (v7092 + v6632)
  t123 = (v7147 - v7137)
  t124 = (v7139 + v7157)
  t125 = (v7149 - v7157)
  t126 = (v7198 + v6118)
  t127 = (v7208 - v7200)
  t128 = (v7200 + v2792)
  t129 = (v7232 + v7230)
  t130 = (v7287 + v5746)
  t131 = (v7313 + v7311)
  t132 = (v7315 + v5455)
  t133 = extract<63:56>(v2048)
  t134 = extract<55:48>(v2048)
  t135 = extract<47:40>(v2048)
  t136 = extract<39:32>(v2048)
  t137 = extract<31:24>(v2048)
  t138 = extract<23:16>(v2048)
  t139 = extract<15:8>(v2048)
  t140 = extract<63:56>(v2050)
  t141 = extract<55:48>(v2050)
  t142 = extract<47:40>(v2050)
  t143 = extract<39:32>(v2050)
  t144 = extract<31:24>(v2050)
  t145 = extract<23:16>(v2050)
  t146 = extract<15:8>(v2050)
  t147 = extract<63:56>(v2054)
  t148 = extract<55:48>(v2054)
  t149 = extract<47:40>(v2054)
  t150 = extract<39:32>(v2054)
  t151 = extract<31:24>(v2054)
  t152 = extract<23:16>(v2054)
  t153 = extract<15:8>(v2054)
  t154 = extract<63:56>(v2058)
  t155 = extract<55:48>(v2058)
  t156 = extract<47:40>(v2058)
  t157 = extract<39:32>(v2058)
  t158 = extract<31:24>(v2058)
  t159 = extract<23:16>(v2058)
  t160 = extract<15:8>(v2058)
  t161 = extract<63:56>(v2056)
  t162 = extract<55:48>(v2056)
  t163 = extract<47:40>(v2056)
  t164 = extract<39:32>(v2056)
  t165 = extract<31:24>(v2056)
  t166 = extract<23:16>(v2056)
  t167 = extract<15:8>(v2056)
  t168 = extract<63:56>(v2051)
  t169 = extract<55:48>(v2051)
  t170 = extract<47:40>(v2051)
  t171 = extract<39:32>(v2051)
  t172 = extract<31:24>(v2051)
  t173 = extract<23:16>(v2051)
  t174 = extract<15:8>(v2051)
  t175 = extract<63:56>(v2053)
  t176 = extract<55:48>(v2053)
  t177 = extract<47:40>(v2053)
  t178 = extract<39:32>(v2053)
  t179 = extract<31:24>(v2053)
  t180 = extract<23:16>(v2053)
  t181 = extract<15:8>(v2053)
  t182 = extract<63:56>(v2055)
  t183 = extract<55:48>(v2055)
  t184 = extract<47:40>(v2055)
  t185 = extract<39:32>(v2055)
  t186 = extract<31:24>(v2055)
  t187 = extract<23:16>(v2055)
  t188 = extract<15:8>(v2055)
  t189 = extract<63:56>(v2057)
  t190 = extract<55:48>(v2057)
  t191 = extract<47:40>(v2057)
  t192 = extract<39:32>(v2057)
  t193 = extract<31:24>(v2057)
  t194 = extract<23:16>(v2057)
  t195 = extract<15:8>(v2057)
  t196 = extract<63:56>(v2403)
  t197 = extract<55:48>(v2403)
  t198 = extract<47:40>(v2403)
  t199 = extract<39:32>(v2403)
  t200 = extract<31:24>(v2403)
  t201 = extract<23:16>(v2403)
  t202 = extract<15:8>(v2403)
  t203 = extract<63:56>(v2059)
  t204 = extract<55:48>(v2059)
  t205 = extract<47:40>(v2059)
  t206 = extract<39:32>(v2059)
  t207 = extract<31:24>(v2059)
  t208 = extract<23:16>(v2059)
  t209 = extract<15:8>(v2059)
  t210 = extract<63:56>(v2049)
  t211 = extract<55:48>(v2049)
  t212 = extract<47:40>(v2049)
  t213 = extract<39:32>(v2049)
  t214 = extract<31:24>(v2049)
  t215 = extract<23:16>(v2049)
  t216 = extract<15:8>(v2049)
  t217 = extract<63:56>(v2805)
  t218 = extract<55:48>(v2805)
  t219 = extract<47:40>(v2805)
  t220 = extract<39:32>(v2805)
  t221 = extract<31:24>(v2805)
  t222 = extract<23:16>(v2805)
  t223 = extract<15:8>(v2805)
  t224 = extract<63:56>(v2818)
  t225 = extract<55:48>(v2818)
  t226 = extract<47:40>(v2818)
  t227 = extract<39:32>(v2818)
  t228 = extract<31:24>(v2818)
  t229 = extract<23:16>(v2818)
  t230 = extract<15:8>(v2818)
  t231 = (v2863 - 0x8)
  t232 = (extract<31:0>(v2854) + zext<?>(v2872))
  t233 = extract<63:56>(v2938)
  t234 = extract<55:48>(v2938)
  t235 = extract<47:40>(v2938)
  t236 = extract<39:32>(v2938)
  t237 = extract<31:24>(v2938)
  t238 = extract<23:16>(v2938)
  t239 = extract<15:8>(v2938)
  t240 = extract<63:56>(v2964)
  t241 = extract<55:48>(v2964)
  t242 = extract<47:40>(v2964)
  t243 = extract<39:32>(v2964)
  t244 = extract<31:24>(v2964)
  t245 = extract<23:16>(v2964)
  t246 = extract<15:8>(v2964)
  t247 = extract<63:56>(v2977)
  t248 = extract<55:48>(v2977)
  t249 = extract<47:40>(v2977)
  t250 = extract<39:32>(v2977)
  t251 = extract<31:24>(v2977)
  t252 = extract<23:16>(v2977)
  t253 = extract<15:8>(v2977)
  t254 = extract<63:56>(v2990)
  t255 = extract<55:48>(v2990)
  t256 = extract<47:40>(v2990)
  t257 = extract<39:32>(v2990)
  t258 = extract<31:24>(v2990)
  t259 = extract<23:16>(v2990)
  t260 = extract<15:8>(v2990)
  t261 = extract<63:56>(v3003)
  t262 = extract<55:48>(v3003)
  t263 = extract<47:40>(v3003)
  t264 = extract<39:32>(v3003)
  t265 = extract<31:24>(v3003)
  t266 = extract<23:16>(v3003)
  t267 = extract<15:8>(v3003)
  t268 = extract<63:56>(v3016)
  t269 = extract<55:48>(v3016)
  t270 = extract<47:40>(v3016)
  t271 = extract<39:32>(v3016)
  t272 = extract<31:24>(v3016)
  t273 = extract<23:16>(v3016)
  t274 = extract<15:8>(v3016)
  t275 = (extract<31:0>(v4848) & 0x1)
  t276 = extract<63:56>(v4904)
  t277 = extract<55:48>(v4904)
  t278 = extract<47:40>(v4904)
  t279 = extract<39:32>(v4904)
  t280 = extract<31:24>(v4903)
  t281 = extract<23:16>(v4903)
  t282 = extract<15:8>(v4903)
  t283 = extract<63:56>(v4935)
  t284 = extract<55:48>(v4935)
  t285 = extract<47:40>(v4935)
  t286 = extract<39:32>(v4935)
  t287 = extract<31:24>(v4935)
  t288 = extract<23:16>(v4935)
  t289 = extract<15:8>(v4935)
  t290 = extract<63:56>(v5455)
  t291 = extract<55:48>(v5455)
  t292 = extract<47:40>(v5455)
  t293 = extract<39:32>(v5455)
  t294 = extract<31:24>(v5455)
  t295 = extract<23:16>(v5455)
  t296 = extract<15:8>(v5455)
  t297 = extract<63:56>(v5553)
  t298 = extract<55:48>(v5553)
  t299 = extract<47:40>(v5553)
  t300 = extract<39:32>(v5553)
  t301 = extract<31:24>(v5553)
  t302 = extract<23:16>(v5553)
  t303 = extract<15:8>(v5553)
  t304 = extract<63:56>(v5576)
  t305 = extract<55:48>(v5576)
  t306 = extract<47:40>(v5576)
  t307 = extract<39:32>(v5576)
  t308 = extract<31:24>(v5576)
  t309 = extract<23:16>(v5576)
  t310 = extract<15:8>(v5576)
  t311 = extract<63:56>(v5746)
  t312 = extract<55:48>(v5746)
  t313 = extract<47:40>(v5746)
  t314 = extract<39:32>(v5746)
  t315 = extract<31:24>(v5746)
  t316 = extract<23:16>(v5746)
  t317 = extract<15:8>(v5746)
  t318 = extract<63:56>(v5834)
  t319 = extract<55:48>(v5834)
  t320 = extract<47:40>(v5834)
  t321 = extract<39:32>(v5834)
  t322 = extract<31:24>(v5834)
  t323 = extract<23:16>(v5834)
  t324 = extract<15:8>(v5834)
  t325 = extract<63:56>(v5923)
  t326 = extract<55:48>(v5923)
  t327 = extract<47:40>(v5923)
  t328 = extract<39:32>(v5923)
  t329 = extract<31:24>(v5923)
  t330 = extract<23:16>(v5923)
  t331 = extract<15:8>(v5923)
  t332 = extract<63:56>(v6168)
  t333 = extract<55:48>(v6168)
  t334 = extract<47:40>(v6168)
  t335 = extract<39:32>(v6168)
  t336 = extract<31:24>(v6168)
  t337 = extract<23:16>(v6168)
  t338 = extract<15:8>(v6168)
  t339 = extract<63:56>(v6209)
  t340 = extract<55:48>(v6209)
  t341 = extract<47:40>(v6209)
  t342 = extract<39:32>(v6209)
  t343 = extract<31:24>(v6209)
  t344 = extract<23:16>(v6209)
  t345 = extract<15:8>(v6209)
  t346 = extract<63:56>(v6251)
  t347 = extract<55:48>(v6251)
  t348 = extract<47:40>(v6251)
  t349 = extract<39:32>(v6251)
  t350 = extract<31:24>(v6251)
  t351 = extract<23:16>(v6251)
  t352 = extract<15:8>(v6251)
  t353 = extract<63:56>(v6374)
  t354 = extract<55:48>(v6374)
  t355 = extract<47:40>(v6374)
  t356 = extract<39:32>(v6374)
  t357 = extract<31:24>(v6374)
  t358 = extract<23:16>(v6374)
  t359 = extract<15:8>(v6374)
  t360 = extract<63:56>(v6462)
  t361 = extract<55:48>(v6462)
  t362 = extract<47:40>(v6462)
  t363 = extract<39:32>(v6462)
  t364 = extract<31:24>(v6462)
  t365 = extract<23:16>(v6462)
  t366 = extract<15:8>(v6462)
  t367 = extract<63:56>(v6481)
  t368 = extract<55:48>(v6481)
  t369 = extract<47:40>(v6481)
  t370 = extract<39:32>(v6481)
  t371 = extract<31:24>(v6481)
  t372 = extract<23:16>(v6481)
  t373 = extract<15:8>(v6481)
  t374 = extract<63:56>(v6504)
  t375 = extract<55:48>(v6504)
  t376 = extract<47:40>(v6504)
  t377 = extract<39:32>(v6504)
  t378 = extract<31:24>(v6504)
  t379 = extract<23:16>(v6504)
  t380 = extract<15:8>(v6504)
  t381 = extract<63:56>(v6525)
  t382 = extract<55:48>(v6525)
  t383 = extract<47:40>(v6525)
  t384 = extract<39:32>(v6525)
  t385 = extract<31:24>(v6525)
  t386 = extract<23:16>(v6525)
  t387 = extract<15:8>(v6525)
  t388 = extract<63:56>(v6540)
  t389 = extract<55:48>(v6540)
  t390 = extract<47:40>(v6540)
  t391 = extract<39:32>(v6540)
  t392 = extract<31:24>(v6540)
  t393 = extract<23:16>(v6540)
  t394 = extract<15:8>(v6540)
  t395 = extract<63:56>(v6569)
  t396 = extract<55:48>(v6569)
  t397 = extract<47:40>(v6569)
  t398 = extract<39:32>(v6569)
  t399 = extract<31:24>(v6569)
  t400 = extract<23:16>(v6569)
  t401 = extract<15:8>(v6569)
  t402 = extract<63:56>(v6595)
  t403 = extract<55:48>(v6595)
  t404 = extract<47:40>(v6595)
  t405 = extract<39:32>(v6595)
  t406 = extract<31:24>(v6595)
  t407 = extract<23:16>(v6595)
  t408 = extract<15:8>(v6595)
  t409 = extract<63:56>(v6650)
  t410 = extract<55:48>(v6650)
  t411 = extract<47:40>(v6650)
  t412 = extract<39:32>(v6650)
  t413 = extract<31:24>(v6650)
  t414 = extract<23:16>(v6650)
  t415 = extract<15:8>(v6650)
  t416 = extract<63:56>(v6816)
  t417 = extract<55:48>(v6816)
  t418 = extract<47:40>(v6816)
  t419 = extract<39:32>(v6816)
  t420 = extract<31:24>(v6816)
  t421 = extract<23:16>(v6816)
  t422 = extract<15:8>(v6816)
  t423 = extract<63:56>(v6806)
  t424 = extract<55:48>(v6806)
  t425 = extract<47:40>(v6806)
  t426 = extract<39:32>(v6806)
  t427 = extract<31:24>(v6806)
  t428 = extract<23:16>(v6806)
  t429 = extract<15:8>(v6806)
  t430 = extract<63:56>(v6888)
  t431 = extract<55:48>(v6888)
  t432 = extract<47:40>(v6888)
  t433 = extract<39:32>(v6888)
  t434 = extract<31:24>(v6888)
  t435 = extract<23:16>(v6888)
  t436 = extract<15:8>(v6888)
  t437 = extract<63:56>(v6947)
  t438 = extract<55:48>(v6947)
  t439 = extract<47:40>(v6947)
  t440 = extract<39:32>(v6947)
  t441 = extract<31:24>(v6947)
  t442 = extract<23:16>(v6947)
  t443 = extract<15:8>(v6947)
  t444 = extract<63:56>(v7030)
  t445 = extract<55:48>(v7030)
  t446 = extract<47:40>(v7030)
  t447 = extract<39:32>(v7030)
  t448 = extract<31:24>(v7030)
  t449 = extract<23:16>(v7030)
  t450 = extract<15:8>(v7030)
  t451 = extract<63:56>(v7067)
  t452 = extract<55:48>(v7067)
  t453 = extract<47:40>(v7067)
  t454 = extract<39:32>(v7067)
  t455 = extract<31:24>(v7067)
  t456 = extract<23:16>(v7067)
  t457 = extract<15:8>(v7067)
  t458 = extract<63:56>(v7116)
  t459 = extract<55:48>(v7116)
  t460 = extract<47:40>(v7116)
  t461 = extract<39:32>(v7116)
  t462 = extract<31:24>(v7116)
  t463 = extract<23:16>(v7116)
  t464 = extract<15:8>(v7116)
  t465 = extract<63:56>(v7179)
  t466 = extract<55:48>(v7179)
  t467 = extract<47:40>(v7179)
  t468 = extract<39:32>(v7179)
  t469 = extract<31:24>(v7179)
  t470 = extract<23:16>(v7179)
  t471 = extract<15:8>(v7179)
  t472 = extract<63:56>(v7242)
  t473 = extract<55:48>(v7242)
  t474 = extract<47:40>(v7242)
  t475 = extract<39:32>(v7242)
  t476 = extract<31:24>(v7242)
  t477 = extract<23:16>(v7242)
  t478 = extract<15:8>(v7242)
  t479 = extract<7:0>(v7391)
  t480 = (0x2 * extract<7:0>(v7391))
  t481 = (0x3 * extract<7:0>(v7391))
  t482 = (0x4 * extract<7:0>(v7391))
  t483 = (0x5 * extract<7:0>(v7391))
  t484 = (0x6 * extract<7:0>(v7391))
  t485 = (0x7 * extract<7:0>(v7391))
  t486 = (0x8 * extract<7:0>(v7391))
  t487 = (0x9 * extract<7:0>(v7391))
  t488 = (0xa * extract<7:0>(v7391))
  t489 = (0xb * extract<7:0>(v7391))
  t490 = (0xc * extract<7:0>(v7391))
  t491 = (0xd * extract<7:0>(v7391))
  t492 = (0xe * extract<7:0>(v7391))
  t493 = (0xf * extract<7:0>(v7391))
  t494 = (0x10 * extract<7:0>(v7391))
  t495 = (0x11 * extract<7:0>(v7391))
  t496 = (0x12 * extract<7:0>(v7391))
  t497 = (0x13 * extract<7:0>(v7391))
  t498 = (0x14 * extract<7:0>(v7391))
  t499 = (0x15 * extract<7:0>(v7391))
  t500 = (0x16 * extract<7:0>(v7391))
  t501 = (0x17 * extract<7:0>(v7391))
  t502 = (0x18 * extract<7:0>(v7391))
  t503 = (0x19 * extract<7:0>(v7391))
  t504 = (0x1a * extract<7:0>(v7391))
  t505 = (0x1b * extract<7:0>(v7391))
  t506 = (0x1c * extract<7:0>(v7391))
  t507 = (0x1d * extract<7:0>(v7391))
  t508 = (0x1e * extract<7:0>(v7391))
  t509 = (0x1f * extract<7:0>(v7391))
  t510 = (0x20 * extract<7:0>(v7391))
  t511 = (0x21 * extract<7:0>(v7391))
  t512 = (0x22 * extract<7:0>(v7391))
  t513 = (0x23 * extract<7:0>(v7391))
  t514 = (0x24 * extract<7:0>(v7391))
  t515 = (0x25 * extract<7:0>(v7391))
  t516 = (0x26 * extract<7:0>(v7391))
  t517 = (0x27 * extract<7:0>(v7391))
  t518 = (0x28 * extract<7:0>(v7391))
  t519 = (0x29 * extract<7:0>(v7391))
  t520 = (0x2a * extract<7:0>(v7391))
  t521 = (0x2b * extract<7:0>(v7391))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422162a3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a71ad6: mov rbp, rsp
    rbp = v2770;

    // 0x141a71ae0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141a71aeb: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141a71af4: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141a71b06: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141a71b0b: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141a71b13: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141a71b1b: lea rdx, [r9 + 8]
    rdx = t1;

    // 0x141a71b1f: mov rcx, r9
    rcx = v2844;

    // 0x141a71b22: shr rcx, 0x27
    rcx = t2;

    // 0x141a71b30: and rdx, rsi
    rdx = t3;

    // 0x141a71b37: adc ecx, 0
    rcx = t4;

    // 0x141a71b3a: shl rcx, 0x27
    rcx = t5;

    // 0x141a71b3e: or rcx, rdx
    rcx = t6;

    // 0x141a71b5c: mov rsi, rdx
    rsi = v2920;

    // 0x141a71b5f: sub rsi, rcx
    rsi = t7;

    // 0x141a71b62: imul rsi, r14
    rsi = v2924;

    // 0x141a71b66: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141a71b6e: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141a71b7d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141a71b89: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x141a71b98: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141a71ba7: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141a71bb6: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141a71bc5: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141a71bec: mov rsi, rdx
    rsi = v2920;

    // 0x141a71bf2: mov rdi, rsi
    rdi = v3053;

    // 0x141a71c05: imul r11, r14
    r11 = v3073;

    // 0x141a71c19: mov r11, r15
    r11 = v2848;

    // 0x141a71c2f: imul rdi, r14
    rdi = v3122;

    // 0x141a71c36: mov r15, rbx
    r15 = v2936;

    // 0x141a71c54: mov r13, r11
    r13 = v3103;

    // 0x141a71c6a: mov rdx, rsi
    rdx = v3203;

    // 0x141a71c6d: imul rdx, r14
    rdx = v3211;

    // 0x141a71ca5: imul rbx, r8
    rbx = v3263;

    // 0x141a71cef: add rdi, rsi
    rdi = v3374;

    // 0x141a71cf2: mov r11, qword ptr [rbp - 8]
    r11 = v2951;

    // 0x141a71cf6: mov rcx, r11
    rcx = v3394;

    // 0x141a71d07: mov rax, rcx
    rax = v3398;

    // 0x141a71d0d: mov rsi, rax
    rsi = v3409;

    // 0x141a71d3f: add rax, rsi
    rax = v3414;

    // 0x141a71d58: add rsi, rax
    rsi = v3483;

    // 0x141a71d5b: add r11, r11
    r11 = v3476;

    // 0x141a71d5e: mov rbx, rsi
    rbx = v3485;

    // 0x141a71d61: sub rsi, r11
    rsi = v3485;

    // 0x141a71d67: mov r13, rax
    r13 = v3458;

    // 0x141a71d7b: mov r11, rax
    r11 = v3458;

    // 0x141a71db2: mov rax, r13
    rax = v3620;

    // 0x141a71dd2: imul rdx, r8
    rdx = v3658;

    // 0x141a71de7: mov rax, qword ptr [rbp - 0x40]
    rax = v3329;

    // 0x141a71deb: mov r11, rax
    r11 = v3701;

    // 0x141a71dee: xor r11, rdx
    r11 = v3699;

    // 0x141a71df5: mov rcx, r11
    rcx = v3712;

    // 0x141a71dfc: mov rsi, r11
    rsi = v3712;

    // 0x141a71e10: mov r15, rax
    r15 = v3701;

    // 0x141a71e13: xor r15, rbx
    r15 = v3741;

    // 0x141a71e1a: mov rcx, r15
    rcx = v3752;

    // 0x141a71e21: mov r13, r15
    r13 = v3752;

    // 0x141a71e43: mov rbx, rax
    rbx = v3701;

    // 0x141a71e46: xor rbx, r11
    rbx = v3803;

    // 0x141a71e4d: mov rcx, rbx
    rcx = v3814;

    // 0x141a71e54: mov rdx, rbx
    rdx = v3814;

    // 0x141a71e72: mov rbx, rax
    rbx = v3701;

    // 0x141a71e75: xor rbx, r11
    rbx = v3861;

    // 0x141a71e7c: mov rcx, rbx
    rcx = v3872;

    // 0x141a71e83: mov r15, rbx
    r15 = v3872;

    // 0x141a71ed7: xor rax, r11
    rax = v3981;

    // 0x141a71ede: mov rcx, rax
    rcx = v3990;

    // 0x141a71eec: mov r12, rax
    r12 = v3990;

    // 0x141a71f1c: mov r10, qword ptr [rbp - 0x10]
    r10 = v2831;

    // 0x141a71f20: mov r15, r10
    r15 = v4069;

    // 0x141a71f2a: mov rcx, r15
    rcx = v4080;

    // 0x141a71f31: mov rsi, r15
    rsi = v4080;

    // 0x141a71f52: mov rbx, r10
    rbx = v4069;

    // 0x141a71f5c: mov rcx, rbx
    rcx = v4149;

    // 0x141a71f63: mov r15, rbx
    r15 = v4149;

    // 0x141a71f8e: mov r12, r10
    r12 = v4069;

    // 0x141a71f98: mov rcx, r12
    rcx = v4216;

    // 0x141a71f9f: mov rbx, r12
    rbx = v4216;

    // 0x141a71fbd: mov r12, r10
    r12 = v4069;

    // 0x141a71fc0: mov r8, r10
    r8 = v4069;

    // 0x141a71fca: mov rcx, r12
    rcx = v4276;

    // 0x141a71fd1: mov r13, r12
    r13 = v4276;

    // 0x141a72006: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3183;

    // 0x141a72024: sub r11, rdx
    r11 = v4374;

    // 0x141a72027: imul r11, rax
    r11 = v4376;

    // 0x141a7203d: mov r15, r8
    r15 = v4267;

    // 0x141a72047: mov rcx, r15
    rcx = v4415;

    // 0x141a7204e: mov r12, r15
    r12 = v4415;

    // 0x141a72069: add r11, rdx
    r11 = v4384;

    // 0x141a72080: add r13, r11
    r13 = v4480;

    // 0x141a7208d: mov r8, r9
    r8 = v2844;

    // 0x141a72090: xor r8, r11
    r8 = t8;

    // 0x141a72093: imul r8, r11
    r8 = t9;

    // 0x141a72097: mov rcx, r8
    rcx = v4529;

    // 0x141a7209a: shr rcx, 0x3c
    rcx = t10;

    // 0x141a7209e: mov rsi, r8
    rsi = v4529;

    // 0x141a720a1: shr rsi, 0x20
    rsi = t11;

    // 0x141a720a5: shr rsi, cl
    rsi = t12;

    // 0x141a720a8: xor rsi, r8
    rsi = t13;

    // 0x141a720b5: mov r15, r9
    r15 = v2844;

    // 0x141a720b8: xor r15, rbx
    r15 = t14;

    // 0x141a720bb: imul r15, rbx
    r15 = t15;

    // 0x141a720bf: mov rcx, r15
    rcx = v4576;

    // 0x141a720c2: shr rcx, 0x3c
    rcx = t16;

    // 0x141a720c6: mov r8, r15
    r8 = v4576;

    // 0x141a720c9: shr r8, 0x20
    r8 = t17;

    // 0x141a720cd: shr r8, cl
    r8 = t18;

    // 0x141a720d0: imul rsi, r11
    rsi = t19;

    // 0x141a720d4: xor r8, r15
    r8 = t20;

    // 0x141a720d7: imul r8, rbx
    r8 = t21;

    // 0x141a720db: xor rsi, r8
    rsi = t22;

    // 0x141a720e8: mov rbx, r9
    rbx = v2844;

    // 0x141a720eb: xor rbx, r11
    rbx = t23;

    // 0x141a720ee: imul rbx, r11
    rbx = t24;

    // 0x141a720f2: mov rcx, rbx
    rcx = v4638;

    // 0x141a720f5: shr rcx, 0x3c
    rcx = t25;

    // 0x141a720f9: mov r15, rbx
    r15 = v4638;

    // 0x141a720fc: shr r15, 0x20
    r15 = t26;

    // 0x141a72100: shr r15, cl
    r15 = t27;

    // 0x141a7210d: xor rcx, rsi
    rcx = t28;

    // 0x141a72110: xor r15, rbx
    r15 = t29;

    // 0x141a72113: imul r15, r11
    r15 = t30;

    // 0x141a72117: xor r15, r8
    r15 = t31;

    // 0x141a72124: xor r11, r15
    r11 = t32;

    // 0x141a72127: or r11, rcx
    r11 = t33;

    // 0x141a72134: mov rbx, r9
    rbx = v2844;

    // 0x141a72137: xor rbx, rsi
    rbx = t34;

    // 0x141a7213a: imul rbx, rsi
    rbx = t35;

    // 0x141a7213e: mov rcx, rbx
    rcx = v4721;

    // 0x141a72141: shr rcx, 0x3c
    rcx = t36;

    // 0x141a72145: mov r15, rbx
    r15 = v4721;

    // 0x141a72148: shr r15, 0x20
    r15 = t37;

    // 0x141a7214c: shr r15, cl
    r15 = t38;

    // 0x141a7214f: xor r15, rbx
    r15 = t39;

    // 0x141a72152: imul r15, rsi
    r15 = t40;

    // 0x141a72156: xor r15, r8
    r15 = t41;

    // 0x141a72163: xor rcx, r15
    rcx = t42;

    // 0x141a72166: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3234;

    // 0x141a7216f: mov r14, r10
    r14 = v4352;

    // 0x141a72186: imul r15, rax
    r15 = v4792;

    // 0x141a7218c: or rcx, r11
    rcx = t43;

    // 0x141a72199: mov rax, qword ptr [rbp - 0x30]
    rax = v3155;

    // 0x141a721a8: sete bl
    rbx = t44;

    // 0x141a721b5: xor r9, r11
    r9 = t45;

    // 0x141a721b8: imul r9, r11
    r9 = t46;

    // 0x141a721bc: mov rcx, r9
    rcx = v4859;

    // 0x141a721bf: shr rcx, 0x3c
    rcx = t47;

    // 0x141a721c3: mov rax, r9
    rax = v4859;

    // 0x141a721c6: shr rax, 0x20
    rax = t48;

    // 0x141a721ca: shr rax, cl
    rax = t49;

    // 0x141a721d7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3680;

    // 0x141a721df: and ebx, edx
    rbx = t50;

    // 0x141a721e1: mov r10, rbx
    r10 = v4904;

    // 0x141a721e8: xor rax, r9
    rax = t51;

    // 0x141a721eb: imul rax, r11
    rax = t52;

    // 0x141a721ef: xor rax, r8
    rax = t53;

    // 0x141a721f6: mov r8, rax
    r8 = v4935;

    // 0x141a721f9: sub r8, r13
    r8 = t54;

    // 0x141a721fc: sub r8, r15
    r8 = t55;

    // 0x141a72209: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2831;

    // 0x141a7220d: mov r11, rdx
    r11 = v4973;

    // 0x141a72217: mov rcx, r11
    rcx = v4984;

    // 0x141a7221e: mov rdi, r11
    rdi = v4984;

    // 0x141a72232: add rsi, r8
    rsi = t56;

    // 0x141a72246: mov r11, rdx
    r11 = v4973;

    // 0x141a72250: mov rcx, r11
    rcx = v5045;

    // 0x141a72257: mov r8, r11
    r8 = v5045;

    // 0x141a72275: mov r11, rdx
    r11 = v4973;

    // 0x141a7227f: mov rcx, r11
    rcx = v5103;

    // 0x141a72286: mov rbx, r11
    rbx = v5103;

    // 0x141a722c1: mov r11, rdx
    r11 = v4973;

    // 0x141a722cb: mov rcx, r11
    rcx = v5186;

    // 0x141a722d2: mov rbx, r11
    rbx = v5186;

    // 0x141a722f3: imul rsi, r10
    rsi = t57;

    // 0x141a722f7: mov r11, qword ptr [rbp - 0x20]
    r11 = v3314;

    // 0x141a72301: lea r12, [r15 + rsi]
    r12 = t58;

    // 0x141a72305: add r12, r13
    r12 = t59;

    // 0x141a72312: sub r8, r12
    r8 = t60;

    // 0x141a72341: mov rax, rdx
    rax = v5321;

    // 0x141a72348: mov r11, rdx
    r11 = v5321;

    // 0x141a72364: sub r11, rsi
    r11 = t61;

    // 0x141a72367: sub r11, r8
    r11 = v5386;

    // 0x141a72374: add rax, r11
    rax = t62;

    // 0x141a72377: add r12, qword ptr [rbp - 0xc8]
    r12 = t63;

    // 0x141a7237e: add r12, r8
    r12 = v5412;

    // 0x141a72385: mov r8, r10
    r8 = v5305;

    // 0x141a72399: add r12, rcx
    r12 = t64;

    // 0x141a7239c: add r12, rax
    r12 = v5447;

    // 0x141a723ac: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3329;

    // 0x141a723bd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2805;

    // 0x141a723c1: imul rbx, rcx
    rbx = t65;

    // 0x141a723c5: sub rcx, rdx
    rcx = v5502;

    // 0x141a723c8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4109;

    // 0x141a723cc: mov rax, rsi
    rax = v5516;

    // 0x141a723d3: add rdx, rax
    rdx = v5520;

    // 0x141a723dd: sub rbx, rdx
    rbx = v5504;

    // 0x141a723e0: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4356;

    // 0x141a723e7: imul rbx, r9
    rbx = v5543;

    // 0x141a723ef: add rax, rbx
    rax = v5553;

    // 0x141a723f2: sub rcx, rax
    rcx = t66;

    // 0x141a72407: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4444;

    // 0x141a7240b: mov rdi, rdx
    rdi = v5601;

    // 0x141a7240e: or rdi, r9
    rdi = v5551;

    // 0x141a72411: mov r12, rdi
    r12 = v5605;

    // 0x141a72414: mov r11, qword ptr [rbp - 0x38]
    r11 = v4800;

    // 0x141a7241b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5277;

    // 0x141a7241f: or rcx, qword ptr [rbp - 0x48]
    rcx = v4904;

    // 0x141a7242d: add r13, rbx
    r13 = v5632;

    // 0x141a72430: imul r13, r9
    r13 = v5634;

    // 0x141a72457: sub rbx, r13
    rbx = v5657;

    // 0x141a72467: imul rdx, r11
    rdx = v5694;

    // 0x141a72486: imul rdx, rcx
    rdx = t67;

    // 0x141a72491: or rcx, r8
    rcx = v5625;

    // 0x141a72494: or rcx, r12
    rcx = t68;

    // 0x141a72497: mov rdx, rcx
    rdx = v5768;

    // 0x141a7249a: or r12, rsi
    r12 = v5616;

    // 0x141a724b4: mov rcx, qword ptr [rbp - 8]
    rcx = v2951;

    // 0x141a724d4: or rdx, rsi
    rdx = v5775;

    // 0x141a724de: or rdi, rsi
    rdi = v5605;

    // 0x141a7250b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2818;

    // 0x141a7250f: imul rdx, rbx
    rdx = t69;

    // 0x141a7251d: imul r11, rbx
    r11 = t70;

    // 0x141a72521: mov r10, qword ptr [rbp - 0x90]
    r10 = v2977;

    // 0x141a72528: sub rbx, r10
    rbx = t71;

    // 0x141a7252f: add r10, rsi
    r10 = v5909;

    // 0x141a72532: sub rdx, r10
    rdx = t72;

    // 0x141a7253c: imul rdx, r9
    rdx = v5931;

    // 0x141a72540: mov r14, r9
    r14 = v5551;

    // 0x141a72543: add rsi, rdx
    rsi = v5950;

    // 0x141a72546: sub rbx, rsi
    rbx = t73;

    // 0x141a72549: mov r9, qword ptr [rbp - 0x40]
    r9 = v3329;

    // 0x141a7254d: mov rsi, r9
    rsi = v5972;

    // 0x141a72564: mov rdi, r9
    rdi = v5972;

    // 0x141a72578: or rdi, rsi
    rdi = v6021;

    // 0x141a7257b: mov r9, rdi
    r9 = v6028;

    // 0x141a7257e: add rax, rcx
    rax = v5786;

    // 0x141a72587: imul r13, r14
    r13 = v6053;

    // 0x141a7258b: add rcx, r13
    rcx = v6061;

    // 0x141a7258e: mov rsi, qword ptr [rbp - 8]
    rsi = v5801;

    // 0x141a725a6: mov rax, qword ptr [rbp - 0x70]
    rax = v3937;

    // 0x141a725ad: imul rcx, r14
    rcx = v6106;

    // 0x141a725b8: mov rax, qword ptr [rbp - 0x68]
    rax = v4935;

    // 0x141a725bc: sub rax, rcx
    rax = t74;

    // 0x141a725c9: add rcx, rax
    rcx = t75;

    // 0x141a725cc: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4444;

    // 0x141a725d0: mov rax, rdi
    rax = v6157;

    // 0x141a725d3: or rax, qword ptr [rbp - 0x38]
    rax = v4800;

    // 0x141a725d7: imul rax, rbx
    rax = v5964;

    // 0x141a725df: sub r11, r10
    r11 = t76;

    // 0x141a725e2: sub r11, rdx
    r11 = t77;

    // 0x141a725e5: sub r11, rax
    r11 = t78;

    // 0x141a725e8: mov r14, qword ptr [rbp - 0x48]
    r14 = v4904;

    // 0x141a725ec: imul r11, r14
    r11 = t79;

    // 0x141a72601: mov r8, qword ptr [rbp - 0x88]
    r8 = v2938;

    // 0x141a72608: imul r11, r8
    r11 = t80;

    // 0x141a72610: sub r8, r9
    r8 = v6226;

    // 0x141a72613: imul r12, r8
    r12 = v6243;

    // 0x141a7261b: sub r11, r9
    r11 = v6228;

    // 0x141a7261e: sub r11, r12
    r11 = t81;

    // 0x141a72621: imul r11, r14
    r11 = t82;

    // 0x141a72631: sub r15, rax
    r15 = v5820;

    // 0x141a7263e: mov rax, qword ptr [rbp - 0x78]
    rax = v3620;

    // 0x141a7264d: mov rax, qword ptr [rbp - 0x38]
    rax = v4800;

    // 0x141a72651: imul r9, rax
    r9 = v6321;

    // 0x141a72662: imul rsi, r14
    rsi = t83;

    // 0x141a72666: imul rcx, r14
    rcx = t84;

    // 0x141a72671: or r14, rax
    r14 = t85;

    // 0x141a72674: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2990;

    // 0x141a7267b: mov rax, qword ptr [rbp - 0x108]
    rax = v5524;

    // 0x141a72682: sub rcx, rax
    rcx = v6396;

    // 0x141a72685: mov r10, qword ptr [rbp - 0x28]
    r10 = v5553;

    // 0x141a72689: sub rcx, r10
    rcx = t86;

    // 0x141a7268c: add r10, rax
    r10 = v6408;

    // 0x141a7268f: mov r9, qword ptr [rbp - 0x10]
    r9 = v5576;

    // 0x141a72693: mov rax, r9
    rax = v6426;

    // 0x141a7269a: sub rcx, rax
    rcx = v6410;

    // 0x141a7269d: sub r9, rax
    r9 = v6426;

    // 0x141a726a0: add r10, rax
    r10 = v6418;

    // 0x141a726a3: imul rcx, r14
    rcx = t87;

    // 0x141a726a7: sub r9, rcx
    r9 = t88;

    // 0x141a726ae: add r10, rcx
    r10 = t89;

    // 0x141a726b5: mov rax, qword ptr [rbp - 0x98]
    rax = v3016;

    // 0x141a726bc: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4835;

    // 0x141a726c3: sub rax, rcx
    rax = v6500;

    // 0x141a726cd: mov r9, qword ptr [rbp - 0x18]
    r9 = v5852;

    // 0x141a726d1: imul r9, rax
    r9 = v6504;

    // 0x141a726d9: mov rax, qword ptr [rbp - 0xa0]
    rax = v2964;

    // 0x141a726e4: sub rax, rcx
    rax = v6540;

    // 0x141a726e7: sub rax, r9
    rax = t90;

    // 0x141a726ea: imul rax, r14
    rax = t91;

    // 0x141a726f5: or r14, rdi
    r14 = v6389;

    // 0x141a726f8: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4356;

    // 0x141a726ff: mov r9, qword ptr [rbp - 0x128]
    r9 = v3003;

    // 0x141a72706: imul r12, r9
    r12 = v6593;

    // 0x141a7271c: imul rax, r9
    rax = t92;

    // 0x141a7272a: imul rcx, r12
    rcx = t93;

    // 0x141a7272e: add rax, rcx
    rax = t94;

    // 0x141a72731: imul r14, rax
    r14 = t95;

    // 0x141a72735: imul rdi, r9
    rdi = t96;

    // 0x141a72739: add rdi, rcx
    rdi = t97;

    // 0x141a72746: imul rax, r9
    rax = t98;

    // 0x141a7274e: mov rax, qword ptr [rbp - 0xb0]
    rax = v3183;

    // 0x141a72759: and r9, 0xffffffffffffff00
    r9 = t99;

    // 0x141a72763: or rax, r9
    rax = t100;

    // 0x141a72770: imul r10, rax
    r10 = t101;

    // 0x141a72774: add r10, rdi
    r10 = t102;

    // 0x141a72777: add rax, rdi
    rax = t103;

    // 0x141a7277a: mov r12, qword ptr [rbp - 0x20]
    r12 = v5717;

    // 0x141a7277e: sub r12, qword ptr [rbp - 0xa8]
    r12 = t104;

    // 0x141a7278f: add r12, rdi
    r12 = t105;

    // 0x141a72792: sub r10, r14
    r10 = t106;

    // 0x141a72795: mov r9, qword ptr [rbp - 0x30]
    r9 = v5277;

    // 0x141a7279d: sub rax, r14
    rax = t107;

    // 0x141a727a0: sub rax, r10
    rax = v6754;

    // 0x141a727a3: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5305;

    // 0x141a727b6: or rdi, r9
    rdi = v6748;

    // 0x141a727b9: mov r9, qword ptr [rbp - 0x10]
    r9 = v6462;

    // 0x141a727c1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6481;

    // 0x141a727c5: add rcx, r9
    rcx = v6804;

    // 0x141a727c8: mov r9, qword ptr [rbp - 0x110]
    r9 = v2673;

    // 0x141a727cf: mov r12, qword ptr [rbp - 0x50]
    r12 = v5455;

    // 0x141a727da: add rdx, qword ptr [rbp - 0x90]
    rdx = t108;

    // 0x141a727e1: mov r12, qword ptr [rbp - 0x68]
    r12 = v6168;

    // 0x141a727e5: sub rbx, r12
    rbx = t109;

    // 0x141a727e8: add rdx, r12
    rdx = t110;

    // 0x141a727eb: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6209;

    // 0x141a727f2: sub rbx, rcx
    rbx = t111;

    // 0x141a727f5: add rdx, rcx
    rdx = t112;

    // 0x141a727fc: add rdx, rbx
    rdx = v6876;

    // 0x141a72803: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6251;

    // 0x141a72807: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6035;

    // 0x141a7280b: add rdx, rbx
    rdx = v6907;

    // 0x141a7280e: sub r8, rbx
    r8 = t113;

    // 0x141a72811: add rdx, r11
    rdx = t114;

    // 0x141a72814: sub r8, r11
    r8 = t115;

    // 0x141a7281b: add r8, rdx
    r8 = v6927;

    // 0x141a72829: add r13, qword ptr [rbp - 0x70]
    r13 = v6094;

    // 0x141a7282d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6331;

    // 0x141a72837: sub r15, rsi
    r15 = t116;

    // 0x141a7283a: add r13, rsi
    r13 = t117;

    // 0x141a72847: add rdx, r13
    rdx = t118;

    // 0x141a7284e: add rdx, r15
    rdx = v7018;

    // 0x141a72858: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3029;

    // 0x141a7285f: mov r8, qword ptr [rbp - 0x38]
    r8 = v6540;

    // 0x141a72863: sub r8, rdx
    r8 = v7051;

    // 0x141a72866: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5834;

    // 0x141a7286d: imul rsi, r8
    rsi = t119;

    // 0x141a72871: add rsi, rdx
    rsi = v7063;

    // 0x141a72885: imul rdx, qword ptr [rbp - 0x58]
    rdx = t120;

    // 0x141a7288a: add rdx, qword ptr [rbp - 0x48]
    rdx = t121;

    // 0x141a7288e: add rdx, r14
    rdx = t122;

    // 0x141a72891: add rdx, r10
    rdx = v7100;

    // 0x141a72894: add rax, rdx
    rax = v7108;

    // 0x141a7289e: mov rax, qword ptr [rbp - 0xc0]
    rax = v4835;

    // 0x141a728a5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6525;

    // 0x141a728a9: add rax, rdx
    rax = v7137;

    // 0x141a728ac: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6504;

    // 0x141a728b3: sub rcx, rdx
    rcx = t123;

    // 0x141a728b6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6569;

    // 0x141a728bd: add rax, rdx
    rax = t124;

    // 0x141a728c0: sub rcx, rdx
    rcx = t125;

    // 0x141a728c7: add rcx, rax
    rcx = v7159;

    // 0x141a728d1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6374;

    // 0x141a728d8: add rcx, qword ptr [rbp - 0x80]
    rcx = t126;

    // 0x141a728e6: sub rax, rcx
    rax = t127;

    // 0x141a728ee: add rcx, qword ptr [rbp - 0xc8]
    rcx = t128;

    // 0x141a728f5: mov rdx, rcx
    rdx = v7222;

    // 0x141a72902: add rcx, rdx
    rcx = t129;

    // 0x141a72905: add rcx, rax
    rcx = v7234;

    // 0x141a7290f: mov rax, qword ptr [rbp - 0xe8]
    rax = v5880;

    // 0x141a72916: add rax, qword ptr [rbp - 0x118]
    rax = v2936;

    // 0x141a72924: add rax, qword ptr [rbp - 0xf8]
    rax = v7271;

    // 0x141a72932: add rax, qword ptr [rbp - 0xa8]
    rax = t130;

    // 0x141a72939: add rax, qword ptr [rbp - 0x20]
    rax = v7295;

    // 0x141a7293d: mov rcx, rax
    rcx = v7303;

    // 0x141a7294a: add rax, rcx
    rax = t131;

    // 0x141a7294d: add rax, qword ptr [rbp - 0x50]
    rax = t132;

    // 0x141a72951: mov r12, r9
    r12 = v6814;

    // 0x141a7295b: pop rbp
    rbp = v2057;

    // 0x1403cc7a2: mov rsp, r12
    rsp = v7331;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6806;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6888;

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
    r9 = v6947;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7030;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7067;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v7116;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7179;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403cc7b2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t133;
    *(uint8_t*)0x7fff001fee4e = t134;
    *(uint8_t*)0x7fff001fee4d = t135;
    *(uint8_t*)0x7fff001fee4c = t136;
    *(uint8_t*)0x7fff001fee4b = t137;
    *(uint8_t*)0x7fff001fee4a = t138;
    *(uint8_t*)0x7fff001fee49 = t139;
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
    *(uint8_t*)0x7fff001fee77 = t140;
    *(uint8_t*)0x7fff001fee76 = t141;
    *(uint8_t*)0x7fff001fee75 = t142;
    *(uint8_t*)0x7fff001fee74 = t143;
    *(uint8_t*)0x7fff001fee73 = t144;
    *(uint8_t*)0x7fff001fee72 = t145;
    *(uint8_t*)0x7fff001fee71 = t146;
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
    *(uint8_t*)0x7fff001fee97 = t147;
    *(uint8_t*)0x7fff001fee96 = t148;
    *(uint8_t*)0x7fff001fee95 = t149;
    *(uint8_t*)0x7fff001fee94 = t150;
    *(uint8_t*)0x7fff001fee93 = t151;
    *(uint8_t*)0x7fff001fee92 = t152;
    *(uint8_t*)0x7fff001fee91 = t153;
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
    *(uint8_t*)0x7fff001feecf = t154;
    *(uint8_t*)0x7fff001feece = t155;
    *(uint8_t*)0x7fff001feecd = t156;
    *(uint8_t*)0x7fff001feecc = t157;
    *(uint8_t*)0x7fff001feecb = t158;
    *(uint8_t*)0x7fff001feeca = t159;
    *(uint8_t*)0x7fff001feec9 = t160;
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
    *(uint8_t*)0x7fff001fee27 = t161;
    *(uint8_t*)0x7fff001fee26 = t162;
    *(uint8_t*)0x7fff001fee25 = t163;
    *(uint8_t*)0x7fff001fee24 = t164;
    *(uint8_t*)0x7fff001fee23 = t165;
    *(uint8_t*)0x7fff001fee22 = t166;
    *(uint8_t*)0x7fff001fee21 = t167;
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
    *(uint8_t*)0x7fff001fef2f = t168;
    *(uint8_t*)0x7fff001fef2e = t169;
    *(uint8_t*)0x7fff001fef2d = t170;
    *(uint8_t*)0x7fff001fef2c = t171;
    *(uint8_t*)0x7fff001fef2b = t172;
    *(uint8_t*)0x7fff001fef2a = t173;
    *(uint8_t*)0x7fff001fef29 = t174;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t175;
    *(uint8_t*)0x7fff001fef3e = t176;
    *(uint8_t*)0x7fff001fef3d = t177;
    *(uint8_t*)0x7fff001fef3c = t178;
    *(uint8_t*)0x7fff001fef3b = t179;
    *(uint8_t*)0x7fff001fef3a = t180;
    *(uint8_t*)0x7fff001fef39 = t181;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t182;
    *(uint8_t*)0x7fff001fef46 = t183;
    *(uint8_t*)0x7fff001fef45 = t184;
    *(uint8_t*)0x7fff001fef44 = t185;
    *(uint8_t*)0x7fff001fef43 = t186;
    *(uint8_t*)0x7fff001fef42 = t187;
    *(uint8_t*)0x7fff001fef41 = t188;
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
    *(uint8_t*)0x7fff001fef67 = t189;
    *(uint8_t*)0x7fff001fef66 = t190;
    *(uint8_t*)0x7fff001fef65 = t191;
    *(uint8_t*)0x7fff001fef64 = t192;
    *(uint8_t*)0x7fff001fef63 = t193;
    *(uint8_t*)0x7fff001fef62 = t194;
    *(uint8_t*)0x7fff001fef61 = t195;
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
    *(uint8_t*)0x7fff001fef97 = t196;
    *(uint8_t*)0x7fff001fef96 = t197;
    *(uint8_t*)0x7fff001fef95 = t198;
    *(uint8_t*)0x7fff001fef94 = t199;
    *(uint8_t*)0x7fff001fef93 = t200;
    *(uint8_t*)0x7fff001fef92 = t201;
    *(uint8_t*)0x7fff001fef91 = t202;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t203;
    *(uint8_t*)0x7fff001fef9e = t204;
    *(uint8_t*)0x7fff001fef9d = t205;
    *(uint8_t*)0x7fff001fef9c = t206;
    *(uint8_t*)0x7fff001fef9b = t207;
    *(uint8_t*)0x7fff001fef9a = t208;
    *(uint8_t*)0x7fff001fef99 = t209;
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
    *(uint8_t*)0x7fff001fefb7 = t210;
    *(uint8_t*)0x7fff001fefb6 = t211;
    *(uint8_t*)0x7fff001fefb5 = t212;
    *(uint8_t*)0x7fff001fefb4 = t213;
    *(uint8_t*)0x7fff001fefb3 = t214;
    *(uint8_t*)0x7fff001fefb2 = t215;
    *(uint8_t*)0x7fff001fefb1 = t216;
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

    // 0x140421256: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422162b4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422162c5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a71ad5: push rbp
    *(uint8_t*)0x7fff001fee37 = t189;
    *(uint8_t*)0x7fff001fee36 = t190;
    *(uint8_t*)0x7fff001fee35 = t191;
    *(uint8_t*)0x7fff001fee34 = t192;
    *(uint8_t*)0x7fff001fee33 = t193;
    *(uint8_t*)0x7fff001fee32 = t194;
    *(uint8_t*)0x7fff001fee31 = t195;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a71ae4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xf1;
    *(uint8_t*)0x7fff001fed6e = 0xd7;
    *(uint8_t*)0x7fff001fed6d = 0x40;
    *(uint8_t*)0x7fff001fed6c = 0xb5;
    *(uint8_t*)0x7fff001fed6b = 0x91;
    *(uint8_t*)0x7fff001fed6a = 0x23;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141a71af0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t217;
    *(uint8_t*)0x7fff001fee0e = t218;
    *(uint8_t*)0x7fff001fee0d = t219;
    *(uint8_t*)0x7fff001fee0c = t220;
    *(uint8_t*)0x7fff001fee0b = t221;
    *(uint8_t*)0x7fff001fee0a = t222;
    *(uint8_t*)0x7fff001fee09 = t223;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x141a71af9: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t224;
    *(uint8_t*)0x7fff001fedb6 = t225;
    *(uint8_t*)0x7fff001fedb5 = t226;
    *(uint8_t*)0x7fff001fedb4 = t227;
    *(uint8_t*)0x7fff001fedb3 = t228;
    *(uint8_t*)0x7fff001fedb2 = t229;
    *(uint8_t*)0x7fff001fedb1 = t230;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x141a71b02: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x141a71b33: cmp rdx, 8
    *(bytes<0>*)<sym> = t231;

    // 0x141a71b37: adc ecx, 0
    *(bytes<0>*)<sym> = t232;

    // 0x141a71b4e: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x34f3e6b511c91344;

    // 0x141a71b76: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t233;
    *(uint8_t*)0x7fff001fedae = t234;
    *(uint8_t*)0x7fff001fedad = t235;
    *(uint8_t*)0x7fff001fedac = t236;
    *(uint8_t*)0x7fff001fedab = t237;
    *(uint8_t*)0x7fff001fedaa = t238;
    *(uint8_t*)0x7fff001feda9 = t239;
    *(uint64_t*)0x7fff001feda8 = v2938;

    // 0x141a71b85: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2951;

    // 0x141a71b91: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t240;
    *(uint8_t*)0x7fff001fed96 = t241;
    *(uint8_t*)0x7fff001fed95 = t242;
    *(uint8_t*)0x7fff001fed94 = t243;
    *(uint8_t*)0x7fff001fed93 = t244;
    *(uint8_t*)0x7fff001fed92 = t245;
    *(uint8_t*)0x7fff001fed91 = t246;
    *(uint64_t*)0x7fff001fed90 = v2964;

    // 0x141a71ba0: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t247;
    *(uint8_t*)0x7fff001feda6 = t248;
    *(uint8_t*)0x7fff001feda5 = t249;
    *(uint8_t*)0x7fff001feda4 = t250;
    *(uint8_t*)0x7fff001feda3 = t251;
    *(uint8_t*)0x7fff001feda2 = t252;
    *(uint8_t*)0x7fff001feda1 = t253;
    *(uint64_t*)0x7fff001feda0 = v2977;

    // 0x141a71baf: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t254;
    *(uint8_t*)0x7fff001fed16 = t255;
    *(uint8_t*)0x7fff001fed15 = t256;
    *(uint8_t*)0x7fff001fed14 = t257;
    *(uint8_t*)0x7fff001fed13 = t258;
    *(uint8_t*)0x7fff001fed12 = t259;
    *(uint8_t*)0x7fff001fed11 = t260;
    *(uint64_t*)0x7fff001fed10 = v2990;

    // 0x141a71bbe: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t261;
    *(uint8_t*)0x7fff001fed0e = t262;
    *(uint8_t*)0x7fff001fed0d = t263;
    *(uint8_t*)0x7fff001fed0c = t264;
    *(uint8_t*)0x7fff001fed0b = t265;
    *(uint8_t*)0x7fff001fed0a = t266;
    *(uint8_t*)0x7fff001fed09 = t267;
    *(uint64_t*)0x7fff001fed08 = v3003;

    // 0x141a71bcd: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t268;
    *(uint8_t*)0x7fff001fed9e = t269;
    *(uint8_t*)0x7fff001fed9d = t270;
    *(uint8_t*)0x7fff001fed9c = t271;
    *(uint8_t*)0x7fff001fed9b = t272;
    *(uint8_t*)0x7fff001fed9a = t273;
    *(uint8_t*)0x7fff001fed99 = t274;
    *(uint64_t*)0x7fff001fed98 = v3016;

    // 0x141a71bd8: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3029;

    // 0x141a71c39: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v2936;

    // 0x141a71c43: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3155;

    // 0x141a71c7e: cmp r13, r11
    *(bytes<0>*)<sym> = 0x1ca4e0aa74efe6ba;

    // 0x141a71ca9: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3234;

    // 0x141a71cb9: cmp r13, r11
    *(bytes<0>*)<sym> = 0xffbb5327ebccae44;

    // 0x141a71cbc: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0xe4;
    *(uint8_t*)0x7fff001fed86 = 0xcf;
    *(uint8_t*)0x7fff001fed85 = 0xac;
    *(uint8_t*)0x7fff001fed84 = 0xd7;
    *(uint8_t*)0x7fff001fed83 = 0xa6;
    *(uint8_t*)0x7fff001fed82 = 0xb6;
    *(uint8_t*)0x7fff001fed81 = 0xd2;
    *(uint64_t*)0x7fff001fed80 = v3183;

    // 0x141a71cc6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3314;

    // 0x141a71cd8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3329;

    // 0x141a71d8d: cmp rbx, r11
    *(bytes<0>*)<sym> = v3545;

    // 0x141a71d97: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a71dab: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v3620;

    // 0x141a71dd9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3680;

    // 0x141a71eb4: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3937;

    // 0x141a71ee5: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x141a71f0c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x92bdbe4f487723f1;

    // 0x141a71f3d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4109;

    // 0x141a72013: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4356;

    // 0x141a7205b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4444;

    // 0x141a72182: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4800;

    // 0x141a721a1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4835;

    // 0x141a721db: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v4890;

    // 0x141a721df: and ebx, edx
    *(bytes<0>*)<sym> = t275;

    // 0x141a721e4: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t276;
    *(uint8_t*)0x7fff001fedee = t277;
    *(uint8_t*)0x7fff001feded = t278;
    *(uint8_t*)0x7fff001fedec = t279;
    *(uint8_t*)0x7fff001fedeb = t280;
    *(uint8_t*)0x7fff001fedea = t281;
    *(uint8_t*)0x7fff001fede9 = t282;
    *(uint64_t*)0x7fff001fede8 = v4904;

    // 0x141a721f2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t283;
    *(uint8_t*)0x7fff001fedce = t284;
    *(uint8_t*)0x7fff001fedcd = t285;
    *(uint8_t*)0x7fff001fedcc = t286;
    *(uint8_t*)0x7fff001fedcb = t287;
    *(uint8_t*)0x7fff001fedca = t288;
    *(uint8_t*)0x7fff001fedc9 = t289;
    *(uint64_t*)0x7fff001fedc8 = v4935;

    // 0x141a72318: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5277;

    // 0x141a72388: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5305;

    // 0x141a7239f: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t290;
    *(uint8_t*)0x7fff001fede6 = t291;
    *(uint8_t*)0x7fff001fede5 = t292;
    *(uint8_t*)0x7fff001fede4 = t293;
    *(uint8_t*)0x7fff001fede3 = t294;
    *(uint8_t*)0x7fff001fede2 = t295;
    *(uint8_t*)0x7fff001fede1 = t296;
    *(uint64_t*)0x7fff001fede0 = v5455;

    // 0x141a723d6: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5524;

    // 0x141a723eb: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t297;
    *(uint8_t*)0x7fff001fee0e = t298;
    *(uint8_t*)0x7fff001fee0d = t299;
    *(uint8_t*)0x7fff001fee0c = t300;
    *(uint8_t*)0x7fff001fee0b = t301;
    *(uint8_t*)0x7fff001fee0a = t302;
    *(uint8_t*)0x7fff001fee09 = t303;
    *(uint64_t*)0x7fff001fee08 = v5553;

    // 0x141a723f5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t304;
    *(uint8_t*)0x7fff001fee26 = t305;
    *(uint8_t*)0x7fff001fee25 = t306;
    *(uint8_t*)0x7fff001fee24 = t307;
    *(uint8_t*)0x7fff001fee23 = t308;
    *(uint8_t*)0x7fff001fee22 = t309;
    *(uint8_t*)0x7fff001fee21 = t310;
    *(uint64_t*)0x7fff001fee20 = v5576;

    // 0x141a72434: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x2b;
    *(uint8_t*)0x7fff001fed36 = 0x86;
    *(uint8_t*)0x7fff001fed35 = 0xe;
    *(uint8_t*)0x7fff001fed34 = 0x2c;
    *(uint8_t*)0x7fff001fed33 = 0x26;
    *(uint8_t*)0x7fff001fed32 = 0xc;
    *(uint8_t*)0x7fff001fed31 = 0xd8;
    *(uint64_t*)0x7fff001fed30 = v5642;

    // 0x141a72450: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5669;

    // 0x141a7246b: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x45;
    *(uint8_t*)0x7fff001fed46 = 0x3b;
    *(uint8_t*)0x7fff001fed45 = 0xd6;
    *(uint8_t*)0x7fff001fed44 = 0xa8;
    *(uint8_t*)0x7fff001fed43 = 0x8d;
    *(uint8_t*)0x7fff001fed42 = 0xda;
    *(uint8_t*)0x7fff001fed41 = 0x47;
    *(uint64_t*)0x7fff001fed40 = v5702;

    // 0x141a72475: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v5717;

    // 0x141a7248a: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t311;
    *(uint8_t*)0x7fff001fed8e = t312;
    *(uint8_t*)0x7fff001fed8d = t313;
    *(uint8_t*)0x7fff001fed8c = t314;
    *(uint8_t*)0x7fff001fed8b = t315;
    *(uint8_t*)0x7fff001fed8a = t316;
    *(uint8_t*)0x7fff001fed89 = t317;
    *(uint64_t*)0x7fff001fed88 = v5746;

    // 0x141a724bf: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5801;

    // 0x141a724d7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t318;
    *(uint8_t*)0x7fff001fed56 = t319;
    *(uint8_t*)0x7fff001fed55 = t320;
    *(uint8_t*)0x7fff001fed54 = t321;
    *(uint8_t*)0x7fff001fed53 = t322;
    *(uint8_t*)0x7fff001fed52 = t323;
    *(uint8_t*)0x7fff001fed51 = t324;
    *(uint64_t*)0x7fff001fed50 = v5834;

    // 0x141a724e1: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5852;

    // 0x141a724fa: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5880;

    // 0x141a72535: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t325;
    *(uint8_t*)0x7fff001feda6 = t326;
    *(uint8_t*)0x7fff001feda5 = t327;
    *(uint8_t*)0x7fff001feda4 = t328;
    *(uint8_t*)0x7fff001feda3 = t329;
    *(uint8_t*)0x7fff001feda2 = t330;
    *(uint8_t*)0x7fff001feda1 = t331;
    *(uint64_t*)0x7fff001feda0 = v5923;

    // 0x141a72595: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x3d;
    *(uint8_t*)0x7fff001fee2e = 0x3f;
    *(uint8_t*)0x7fff001fee2d = 0x93;
    *(uint8_t*)0x7fff001fee2c = 0xd5;
    *(uint8_t*)0x7fff001fee2b = 0xc4;
    *(uint8_t*)0x7fff001fee2a = 0x90;
    *(uint8_t*)0x7fff001fee29 = 0x3c;
    *(uint64_t*)0x7fff001fee28 = v6075;

    // 0x141a725b4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xdc;
    *(uint8_t*)0x7fff001fedb6 = 0x30;
    *(uint8_t*)0x7fff001fedb5 = 0x6b;
    *(uint8_t*)0x7fff001fedb4 = 0x84;
    *(uint8_t*)0x7fff001fedb3 = 0xb9;
    *(uint8_t*)0x7fff001fedb2 = 0xfc;
    *(uint8_t*)0x7fff001fedb1 = 0x83;
    *(uint64_t*)0x7fff001fedb0 = v6118;

    // 0x141a725db: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t332;
    *(uint8_t*)0x7fff001fedce = t333;
    *(uint8_t*)0x7fff001fedcd = t334;
    *(uint8_t*)0x7fff001fedcc = t335;
    *(uint8_t*)0x7fff001fedcb = t336;
    *(uint8_t*)0x7fff001fedca = t337;
    *(uint8_t*)0x7fff001fedc9 = t338;
    *(uint64_t*)0x7fff001fedc8 = v6168;

    // 0x141a725f0: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t339;
    *(uint8_t*)0x7fff001fed66 = t340;
    *(uint8_t*)0x7fff001fed65 = t341;
    *(uint8_t*)0x7fff001fed64 = t342;
    *(uint8_t*)0x7fff001fed63 = t343;
    *(uint8_t*)0x7fff001fed62 = t344;
    *(uint8_t*)0x7fff001fed61 = t345;
    *(uint64_t*)0x7fff001fed60 = v6209;

    // 0x141a7260c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6035;

    // 0x141a72617: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t346;
    *(uint8_t*)0x7fff001fedd6 = t347;
    *(uint8_t*)0x7fff001fedd5 = t348;
    *(uint8_t*)0x7fff001fedd4 = t349;
    *(uint8_t*)0x7fff001fedd3 = t350;
    *(uint8_t*)0x7fff001fedd2 = t351;
    *(uint8_t*)0x7fff001fedd1 = t352;
    *(uint64_t*)0x7fff001fedd0 = v6251;

    // 0x141a7262d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6288;

    // 0x141a72655: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x45;
    *(uint8_t*)0x7fff001fedbe = 0x8b;
    *(uint8_t*)0x7fff001fedbd = 0x65;
    *(uint8_t*)0x7fff001fedbc = 0xc3;
    *(uint8_t*)0x7fff001fedbb = 0x4;
    *(uint8_t*)0x7fff001fedba = 0x6e;
    *(uint8_t*)0x7fff001fedb9 = 0xdf;
    *(uint64_t*)0x7fff001fedb8 = v6331;

    // 0x141a7266a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t353;
    *(uint8_t*)0x7fff001fedae = t354;
    *(uint8_t*)0x7fff001fedad = t355;
    *(uint8_t*)0x7fff001fedac = t356;
    *(uint8_t*)0x7fff001fedab = t357;
    *(uint8_t*)0x7fff001fedaa = t358;
    *(uint8_t*)0x7fff001feda9 = t359;
    *(uint64_t*)0x7fff001feda8 = v6374;

    // 0x141a726aa: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t360;
    *(uint8_t*)0x7fff001fee26 = t361;
    *(uint8_t*)0x7fff001fee25 = t362;
    *(uint8_t*)0x7fff001fee24 = t363;
    *(uint8_t*)0x7fff001fee23 = t364;
    *(uint8_t*)0x7fff001fee22 = t365;
    *(uint8_t*)0x7fff001fee21 = t366;
    *(uint64_t*)0x7fff001fee20 = v6462;

    // 0x141a726b1: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t367;
    *(uint8_t*)0x7fff001fee0e = t368;
    *(uint8_t*)0x7fff001fee0d = t369;
    *(uint8_t*)0x7fff001fee0c = t370;
    *(uint8_t*)0x7fff001fee0b = t371;
    *(uint8_t*)0x7fff001fee0a = t372;
    *(uint8_t*)0x7fff001fee09 = t373;
    *(uint64_t*)0x7fff001fee08 = v6481;

    // 0x141a726c6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t374;
    *(uint8_t*)0x7fff001fed9e = t375;
    *(uint8_t*)0x7fff001fed9d = t376;
    *(uint8_t*)0x7fff001fed9c = t377;
    *(uint8_t*)0x7fff001fed9b = t378;
    *(uint8_t*)0x7fff001fed9a = t379;
    *(uint8_t*)0x7fff001fed99 = t380;
    *(uint64_t*)0x7fff001fed98 = v6504;

    // 0x141a726d5: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t381;
    *(uint8_t*)0x7fff001fee1e = t382;
    *(uint8_t*)0x7fff001fee1d = t383;
    *(uint8_t*)0x7fff001fee1c = t384;
    *(uint8_t*)0x7fff001fee1b = t385;
    *(uint8_t*)0x7fff001fee1a = t386;
    *(uint8_t*)0x7fff001fee19 = t387;
    *(uint64_t*)0x7fff001fee18 = v6525;

    // 0x141a726e0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t388;
    *(uint8_t*)0x7fff001fedfe = t389;
    *(uint8_t*)0x7fff001fedfd = t390;
    *(uint8_t*)0x7fff001fedfc = t391;
    *(uint8_t*)0x7fff001fedfb = t392;
    *(uint8_t*)0x7fff001fedfa = t393;
    *(uint8_t*)0x7fff001fedf9 = t394;
    *(uint64_t*)0x7fff001fedf8 = v6540;

    // 0x141a726ee: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t395;
    *(uint8_t*)0x7fff001fed96 = t396;
    *(uint8_t*)0x7fff001fed95 = t397;
    *(uint8_t*)0x7fff001fed94 = t398;
    *(uint8_t*)0x7fff001fed93 = t399;
    *(uint8_t*)0x7fff001fed92 = t400;
    *(uint8_t*)0x7fff001fed91 = t401;
    *(uint64_t*)0x7fff001fed90 = v6569;

    // 0x141a7270a: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t402;
    *(uint8_t*)0x7fff001fedde = t403;
    *(uint8_t*)0x7fff001feddd = t404;
    *(uint8_t*)0x7fff001feddc = t405;
    *(uint8_t*)0x7fff001feddb = t406;
    *(uint8_t*)0x7fff001fedda = t407;
    *(uint8_t*)0x7fff001fedd9 = t408;
    *(uint64_t*)0x7fff001fedd8 = v6595;

    // 0x141a7274a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t409;
    *(uint8_t*)0x7fff001fedee = t410;
    *(uint8_t*)0x7fff001feded = t411;
    *(uint8_t*)0x7fff001fedec = t412;
    *(uint8_t*)0x7fff001fedeb = t413;
    *(uint8_t*)0x7fff001fedea = t414;
    *(uint8_t*)0x7fff001fede9 = t415;
    *(uint64_t*)0x7fff001fede8 = v6650;

    // 0x141a727b2: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6776;

    // 0x141a727d3: mov qword ptr [r9], r12
    *(uint8_t*)0x7fff001fee47 = t416;
    *(uint8_t*)0x7fff001fee46 = t417;
    *(uint8_t*)0x7fff001fee45 = t418;
    *(uint8_t*)0x7fff001fee44 = t419;
    *(uint8_t*)0x7fff001fee43 = t420;
    *(uint8_t*)0x7fff001fee42 = t421;
    *(uint8_t*)0x7fff001fee41 = t422;
    *(uint64_t*)0x7fff001fee40 = v6816;

    // 0x141a727d6: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t423;
    *(uint8_t*)0x7fff001fee4e = t424;
    *(uint8_t*)0x7fff001fee4d = t425;
    *(uint8_t*)0x7fff001fee4c = t426;
    *(uint8_t*)0x7fff001fee4b = t427;
    *(uint8_t*)0x7fff001fee4a = t428;
    *(uint8_t*)0x7fff001fee49 = t429;
    *(uint64_t*)0x7fff001fee48 = v6806;

    // 0x141a727ff: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t430;
    *(uint8_t*)0x7fff001fee76 = t431;
    *(uint8_t*)0x7fff001fee75 = t432;
    *(uint8_t*)0x7fff001fee74 = t433;
    *(uint8_t*)0x7fff001fee73 = t434;
    *(uint8_t*)0x7fff001fee72 = t435;
    *(uint8_t*)0x7fff001fee71 = t436;
    *(uint64_t*)0x7fff001fee70 = v6888;

    // 0x141a7281e: mov qword ptr [r9 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t437;
    *(uint8_t*)0x7fff001fef2e = t438;
    *(uint8_t*)0x7fff001fef2d = t439;
    *(uint8_t*)0x7fff001fef2c = t440;
    *(uint8_t*)0x7fff001fef2b = t441;
    *(uint8_t*)0x7fff001fef2a = t442;
    *(uint8_t*)0x7fff001fef29 = t443;
    *(uint64_t*)0x7fff001fef28 = v6947;

    // 0x141a72851: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t444;
    *(uint8_t*)0x7fff001fef36 = t445;
    *(uint8_t*)0x7fff001fef35 = t446;
    *(uint8_t*)0x7fff001fef34 = t447;
    *(uint8_t*)0x7fff001fef33 = t448;
    *(uint8_t*)0x7fff001fef32 = t449;
    *(uint8_t*)0x7fff001fef31 = t450;
    *(uint64_t*)0x7fff001fef30 = v7030;

    // 0x141a72874: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t451;
    *(uint8_t*)0x7fff001fef3e = t452;
    *(uint8_t*)0x7fff001fef3d = t453;
    *(uint8_t*)0x7fff001fef3c = t454;
    *(uint8_t*)0x7fff001fef3b = t455;
    *(uint8_t*)0x7fff001fef3a = t456;
    *(uint8_t*)0x7fff001fef39 = t457;
    *(uint64_t*)0x7fff001fef38 = v7067;

    // 0x141a72897: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t458;
    *(uint8_t*)0x7fff001fef96 = t459;
    *(uint8_t*)0x7fff001fef95 = t460;
    *(uint8_t*)0x7fff001fef94 = t461;
    *(uint8_t*)0x7fff001fef93 = t462;
    *(uint8_t*)0x7fff001fef92 = t463;
    *(uint8_t*)0x7fff001fef91 = t464;
    *(uint64_t*)0x7fff001fef90 = v7116;

    // 0x141a728ca: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
    *(uint64_t*)0x7fff001fefb0 = v7179;

    // 0x141a72908: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t472;
    *(uint8_t*)0x7fff001fefde = t473;
    *(uint8_t*)0x7fff001fefdd = t474;
    *(uint8_t*)0x7fff001fefdc = t475;
    *(uint8_t*)0x7fff001fefdb = t476;
    *(uint8_t*)0x7fff001fefda = t477;
    *(uint8_t*)0x7fff001fefd9 = t478;
    *(uint64_t*)0x7fff001fefd8 = v7242;

    // 0x1403cc7a5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xc7;
    *(uint64_t*)0x7fff001fee38 = 0x1403cc7aa;

    // 0x1403cc7b2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xc7;
    *(uint64_t*)0x7fff001feff8 = 0x1403cc7b6;

    // 0x458b65c3046edfb6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t479;
    *(uint8_t*)0x458b65c3046edfb6 = t479;

    // 0x458b65c3046edfb8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t480;
    *(uint8_t*)0x458b65c3046edfb6 = t480;

    // 0x458b65c3046edfba: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t481;
    *(uint8_t*)0x458b65c3046edfb6 = t481;

    // 0x458b65c3046edfbc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t482;
    *(uint8_t*)0x458b65c3046edfb6 = t482;

    // 0x458b65c3046edfbe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t483;
    *(uint8_t*)0x458b65c3046edfb6 = t483;

    // 0x458b65c3046edfc0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t484;
    *(uint8_t*)0x458b65c3046edfb6 = t484;

    // 0x458b65c3046edfc2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t485;
    *(uint8_t*)0x458b65c3046edfb6 = t485;

    // 0x458b65c3046edfc4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t486;
    *(uint8_t*)0x458b65c3046edfb6 = t486;

    // 0x458b65c3046edfc6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t487;
    *(uint8_t*)0x458b65c3046edfb6 = t487;

    // 0x458b65c3046edfc8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t488;
    *(uint8_t*)0x458b65c3046edfb6 = t488;

    // 0x458b65c3046edfca: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t489;
    *(uint8_t*)0x458b65c3046edfb6 = t489;

    // 0x458b65c3046edfcc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t490;
    *(uint8_t*)0x458b65c3046edfb6 = t490;

    // 0x458b65c3046edfce: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t491;
    *(uint8_t*)0x458b65c3046edfb6 = t491;

    // 0x458b65c3046edfd0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t492;
    *(uint8_t*)0x458b65c3046edfb6 = t492;

    // 0x458b65c3046edfd2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t493;
    *(uint8_t*)0x458b65c3046edfb6 = t493;

    // 0x458b65c3046edfd4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t494;
    *(uint8_t*)0x458b65c3046edfb6 = t494;

    // 0x458b65c3046edfd6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t495;
    *(uint8_t*)0x458b65c3046edfb6 = t495;

    // 0x458b65c3046edfd8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t496;
    *(uint8_t*)0x458b65c3046edfb6 = t496;

    // 0x458b65c3046edfda: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t497;
    *(uint8_t*)0x458b65c3046edfb6 = t497;

    // 0x458b65c3046edfdc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t498;
    *(uint8_t*)0x458b65c3046edfb6 = t498;

    // 0x458b65c3046edfde: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t499;
    *(uint8_t*)0x458b65c3046edfb6 = t499;

    // 0x458b65c3046edfe0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t500;
    *(uint8_t*)0x458b65c3046edfb6 = t500;

    // 0x458b65c3046edfe2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t501;
    *(uint8_t*)0x458b65c3046edfb6 = t501;

    // 0x458b65c3046edfe4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t502;
    *(uint8_t*)0x458b65c3046edfb6 = t502;

    // 0x458b65c3046edfe6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t503;
    *(uint8_t*)0x458b65c3046edfb6 = t503;

    // 0x458b65c3046edfe8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t504;
    *(uint8_t*)0x458b65c3046edfb6 = t504;

    // 0x458b65c3046edfea: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t505;
    *(uint8_t*)0x458b65c3046edfb6 = t505;

    // 0x458b65c3046edfec: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t506;
    *(uint8_t*)0x458b65c3046edfb6 = t506;

    // 0x458b65c3046edfee: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t507;
    *(uint8_t*)0x458b65c3046edfb6 = t507;

    // 0x458b65c3046edff0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t508;
    *(uint8_t*)0x458b65c3046edfb6 = t508;

    // 0x458b65c3046edff2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t509;
    *(uint8_t*)0x458b65c3046edfb6 = t509;

    // 0x458b65c3046edff4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t510;
    *(uint8_t*)0x458b65c3046edfb6 = t510;

    // 0x458b65c3046edff6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t511;
    *(uint8_t*)0x458b65c3046edfb6 = t511;

    // 0x458b65c3046edff8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t512;
    *(uint8_t*)0x458b65c3046edfb6 = t512;

    // 0x458b65c3046edffa: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t513;
    *(uint8_t*)0x458b65c3046edfb6 = t513;

    // 0x458b65c3046edffc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t514;
    *(uint8_t*)0x458b65c3046edfb6 = t514;

    // 0x458b65c3046edffe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t515;
    *(uint8_t*)0x458b65c3046edfb6 = t515;

    // 0x458b65c3046ee000: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t516;
    *(uint8_t*)0x458b65c3046edfb6 = t516;

    // 0x458b65c3046ee002: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t517;
    *(uint8_t*)0x458b65c3046edfb6 = t517;

    // 0x458b65c3046ee004: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t518;
    *(uint8_t*)0x458b65c3046edfb6 = t518;

    // 0x458b65c3046ee006: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t519;
    *(uint8_t*)0x458b65c3046edfb6 = t519;

    // 0x458b65c3046ee008: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t520;
    *(uint8_t*)0x458b65c3046edfb6 = t520;

    // 0x458b65c3046ee00a: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t521;
    *(uint8_t*)0x458b65c3046edfb6 = t521;
```
