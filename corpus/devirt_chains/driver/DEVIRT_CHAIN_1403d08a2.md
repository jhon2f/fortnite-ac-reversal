# Devirtualized pseudocode — chain driver_1403d08a2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d08a2` |
| seed | `0xa66e664ba2a307c5` |
| insns_emulated | `4000` |
| expected_insns | `2404` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd251c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2285 |
| raw mem_writes | 4989 |
| stmts after lifting | 7274 |
| constant-only writes before fold | 5620 |
| constant-only writes after fold  | 5620 |
| byte-stores coalesced | 203 |
| stmts killed by DCE | 4899 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.28 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd251c6
```

## CSE common sub-expressions

```
    t1 = (v6794 * v6796)
    t2 = (v6796 - v6760)
    t3 = (v6760 + v6832)
    t4 = (v6844 - v6836)
    t5 = (v6832 + v6856)
    t6 = (v6802 - v6860)
    t7 = (v6846 - v6856)
    t8 = (v6884 - v6880)
    t9 = (v6868 - v6880)
   t10 = (v6798 - v6836)
   t11 = (v6836 + v6856)
   t12 = (v6920 - v6856)
   t13 = (v6944 - v6880)
   t14 = (v6880 + v6928)
   t15 = (v7019 - v4072)
   t16 = (v7436 - v7438)
   t17 = (v7432 + v7438)
   t18 = (v7440 - v7432)
   t19 = (v7430 - v7432)
   t20 = (v7649 * v7651)
   t21 = (v7653 - v7640)
   t22 = (v7651 - v7640)
   t23 = (v7665 + v7640)
   t24 = (v7669 - v7665)
   t25 = (v7681 - v7665)
   t26 = (v7723 + v7707)
   t27 = (v7810 * v7812)
   t28 = (v7814 - v7818)
   t29 = (v7832 - v7828)
   t30 = (v7812 - v7818)
   t31 = (v7828 + v7818)
   t32 = (v7848 - v7828)
   t33 = (v7882 + v7866)
   t34 = (v9040 & v9042)
   t35 = (v9078 >> 0x27)
   t36 = (v9070 & v9042)
   t37 = zext<?>(v9111)
   t38 = zext<?>(v9128)
   t39 = (v9137 << 0x27)
   t40 = (v9145 | v9096)
   t41 = (v9161 ^ v9159)
   t42 = (v9163 * v9159)
   t43 = (v9174 >> 0x3c)
   t44 = (v9183 >> 0x20)
   t45 = (v9185 >> (zext<64>(extract<7:0>(v9176)) & 0x3f))
   t46 = (v9192 ^ v9170)
   t47 = (v9199 * v9159)
   t48 = (v9212 ^ v9210)
   t49 = (v9214 * v9210)
   t50 = (v9225 >> 0x3c)
   t51 = (v9234 >> 0x20)
   t52 = (v9236 >> (zext<64>(extract<7:0>(v9227)) & 0x3f))
   t53 = (v9243 ^ v9221)
   t54 = (v9250 * v9210)
   t55 = (v9206 ^ v9257)
   t56 = (v9270 ^ v9261)
   t57 = (v9281 ^ v9279)
   t58 = (v9294 * v9279)
   t59 = (v9305 >> 0x3c)
   t60 = (v9314 >> 0x20)
   t61 = (v9316 >> (zext<64>(extract<7:0>(v9307)) & 0x3f))
   t62 = (v9323 ^ v9301)
   t63 = (v9330 * v9279)
   t64 = (v9337 ^ v9268)
   t65 = (v9359 ^ v9341)
   t66 = (v9361 | v9272)
   t67 = concat(0x0, ((v9380 == 1) ? 0x1 : 0x0))
   t68 = (v9386 ^ v9384)
   t69 = (v9388 * v9384)
   t70 = (v9399 >> 0x3c)
   t71 = (v9408 >> 0x20)
   t72 = (v9410 >> (zext<64>(extract<7:0>(v9401)) & 0x3f))
   t73 = (v9417 ^ v9395)
   t74 = (v9424 * v9384)
   t75 = (v9431 ^ v9268)
   t76 = concat(0x0, ((v9450 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v9456)
   t78 = (v9021 * v9457)
   t79 = (v9464 + v9011)
   t80 = concat(extract<63:8>(v9268), 0x1)
   t81 = (v10093 * v9468)
   t82 = (v10119 + v10107)
   t83 = (v10268 * v9468)
   t84 = (v10305 + v10282)
   t85 = (v10483 * v9468)
   t86 = (v10495 + v10491)
   t87 = (v11623 ^ v11619)
   t88 = (v11625 * v11619)
   t89 = (v11636 >> 0x3c)
   t90 = (v11645 >> 0x20)
   t91 = (v11647 >> (zext<64>(extract<7:0>(v11638)) & 0x3f))
   t92 = (v11654 ^ v11632)
   t93 = (v11670 ^ v11668)
   t94 = (v11674 * v11668)
   t95 = (v11685 >> 0x3c)
   t96 = (v11694 >> 0x20)
   t97 = (v11696 >> (zext<64>(extract<7:0>(v11687)) & 0x3f))
   t98 = (v11661 * v11619)
   t99 = (v11703 ^ v11681)
  t100 = (v11714 * v11668)
  t101 = (v11710 ^ v11721)
  t102 = (v11734 ^ v11732)
  t103 = (v11736 * v11732)
  t104 = (v11747 >> 0x3c)
  t105 = (v11756 >> 0x20)
  t106 = (v11758 >> (zext<64>(extract<7:0>(v11749)) & 0x3f))
  t107 = (v11772 ^ v11725)
  t108 = (v11765 ^ v11743)
  t109 = (v11781 * v11732)
  t110 = (v11788 ^ v11721)
  t111 = (v11799 ^ v11792)
  t112 = (v11801 | v11774)
  t113 = (v11817 ^ v11815)
  t114 = (v11821 * v11815)
  t115 = (v11832 >> 0x3c)
  t116 = (v11841 >> 0x20)
  t117 = (v11843 >> (zext<64>(extract<7:0>(v11834)) & 0x3f))
  t118 = (v11850 ^ v11828)
  t119 = (v11857 * v11815)
  t120 = (v11864 ^ v11721)
  t121 = (v11875 ^ v11868)
  t122 = (v11877 | v11808)
  t123 = concat(0x0, ((v11924 == 1) ? 0x1 : 0x0))
  t124 = (v11955 ^ v11953)
  t125 = (v11957 * v11953)
  t126 = (v11968 >> 0x3c)
  t127 = (v11977 >> 0x20)
  t128 = (v11979 >> (zext<64>(extract<7:0>(v11970)) & 0x3f))
  t129 = (v11986 ^ v11964)
  t130 = (v12010 * v11953)
  t131 = (v12017 ^ v11721)
  t132 = (v12065 + v12057)
  t133 = (v12095 ^ v12093)
  t134 = (v12097 * v12093)
  t135 = (v12108 >> 0x3c)
  t136 = (v12117 >> 0x20)
  t137 = (v12119 >> (zext<64>(extract<7:0>(v12110)) & 0x3f))
  t138 = (v12126 ^ v12104)
  t139 = (v12153 * v12093)
  t140 = (v12160 ^ v9268)
  t141 = (v12215 + v12207)
  t142 = (v12840 - v12838)
  t143 = (v12830 ^ v8907)
  t144 = (v12856 - v12838)
  t145 = (v13540 & v13542)
  t146 = (v13526 & v13542)
  t147 = (v13515 >> 0x27)
  t148 = zext<?>(v13574)
  t149 = zext<?>(v13590)
  t150 = zext<?>(v13614)
  t151 = (v13615 << 0x27)
  t152 = (v13769 ^ v13765)
  t153 = (v13771 * v13765)
  t154 = (v13782 >> 0x3c)
  t155 = (v13791 >> 0x20)
  t156 = (v13793 >> (zext<64>(extract<7:0>(v13784)) & 0x3f))
  t157 = (v13800 ^ v13778)
  t158 = (v13767 ^ v13814)
  t159 = (v13816 * v13814)
  t160 = (v13827 >> 0x3c)
  t161 = (v13836 >> 0x20)
  t162 = (v13838 >> (zext<64>(extract<7:0>(v13829)) & 0x3f))
  t163 = (v13807 * v13765)
  t164 = (v13845 ^ v13823)
  t165 = (v13856 * v13814)
  t166 = (v13863 ^ v13852)
  t167 = (v13874 ^ v13867)
  t168 = (v13883 + v13876)
  t169 = (v13893 ^ v13867)
  t170 = (v13909 + v13895)
  t171 = zext<?>(v13919)
  t172 = (v13928 & v13930)
  t173 = (v13939 >> 0x1a)
  t174 = (v13941 & v13930)
  t175 = zext<?>(v14082)
  t176 = (v13911 >> 0x34)
  t177 = zext<?>(v14097)
  t178 = (v14072 & v14155)
  t179 = (v14173 >> 0x27)
  t180 = (v13885 >> 0x26)
  t181 = zext<?>(v14276)
  t182 = (v14074 & v14155)
  t183 = (v14333 + v14308)
  t184 = (v14323 << 0x27)
  t185 = (v14341 + v14349)
  t186 = (v14444 * v14446)
  t187 = (v14476 * v14474)
  t188 = (v14480 + v14448)
  t189 = (v14492 * v14446)
  t190 = (v14502 + v14494)
  t191 = (v14478 * v14442)
  t192 = (v14521 + v14509)
  t193 = (v14531 * v14474)
  t194 = (v14523 + v14517)
  t195 = (v14533 + v14517)
  t196 = (v14602 - v14600)
  t197 = (v14637 * v14639)
  t198 = (v14662 * v14660)
  t199 = (v14666 + v14641)
  t200 = (v14664 * v14635)
  t201 = (v14709 * v14639)
  t202 = (v14711 + v14701)
  t203 = (v14639 * v14660)
  t204 = (v14715 + v14687)
  t205 = (v14832 + v14687)
  t206 = (v14998 + v14996)
  t207 = (v15451 * v15449)
  t208 = (v15457 >> 0x20)
  t209 = (v15466 >> 0x3c)
  t210 = (v15459 >> (zext<64>(extract<7:0>(v15468)) & 0x3f))
  t211 = (v15475 ^ v15453)
  t212 = (v15484 * v15449)
  t213 = (v15491 ^ v15445)
  t214 = (v15516 * v15495)
  t215 = -(v15518)
  t216 = (v15534 * v15495)
  t217 = (v15540 ^ v15445)
  t218 = (v15542 ^ v15536)
  t219 = (v15556 * v15495)
  t220 = (v15562 - v15558)
  t221 = extract<63:56>(v2048)
  t222 = extract<55:48>(v2048)
  t223 = extract<47:40>(v2048)
  t224 = extract<39:32>(v2048)
  t225 = extract<31:24>(v2048)
  t226 = extract<23:16>(v2048)
  t227 = extract<15:8>(v2048)
  t228 = extract<63:56>(v2050)
  t229 = extract<55:48>(v2050)
  t230 = extract<47:40>(v2050)
  t231 = extract<39:32>(v2050)
  t232 = extract<31:24>(v2050)
  t233 = extract<23:16>(v2050)
  t234 = extract<15:8>(v2050)
  t235 = extract<63:56>(v2054)
  t236 = extract<55:48>(v2054)
  t237 = extract<47:40>(v2054)
  t238 = extract<39:32>(v2054)
  t239 = extract<31:24>(v2054)
  t240 = extract<23:16>(v2054)
  t241 = extract<15:8>(v2054)
  t242 = extract<63:56>(v2058)
  t243 = extract<55:48>(v2058)
  t244 = extract<47:40>(v2058)
  t245 = extract<39:32>(v2058)
  t246 = extract<31:24>(v2058)
  t247 = extract<23:16>(v2058)
  t248 = extract<15:8>(v2058)
  t249 = extract<63:56>(v2056)
  t250 = extract<55:48>(v2056)
  t251 = extract<47:40>(v2056)
  t252 = extract<39:32>(v2056)
  t253 = extract<31:24>(v2056)
  t254 = extract<23:16>(v2056)
  t255 = extract<15:8>(v2056)
  t256 = extract<63:56>(v2051)
  t257 = extract<55:48>(v2051)
  t258 = extract<47:40>(v2051)
  t259 = extract<39:32>(v2051)
  t260 = extract<31:24>(v2051)
  t261 = extract<23:16>(v2051)
  t262 = extract<15:8>(v2051)
  t263 = extract<63:56>(v2053)
  t264 = extract<55:48>(v2053)
  t265 = extract<47:40>(v2053)
  t266 = extract<39:32>(v2053)
  t267 = extract<31:24>(v2053)
  t268 = extract<23:16>(v2053)
  t269 = extract<15:8>(v2053)
  t270 = extract<63:56>(v2055)
  t271 = extract<55:48>(v2055)
  t272 = extract<47:40>(v2055)
  t273 = extract<39:32>(v2055)
  t274 = extract<31:24>(v2055)
  t275 = extract<23:16>(v2055)
  t276 = extract<15:8>(v2055)
  t277 = extract<63:56>(v2057)
  t278 = extract<55:48>(v2057)
  t279 = extract<47:40>(v2057)
  t280 = extract<39:32>(v2057)
  t281 = extract<31:24>(v2057)
  t282 = extract<23:16>(v2057)
  t283 = extract<15:8>(v2057)
  t284 = extract<63:56>(v2403)
  t285 = extract<55:48>(v2403)
  t286 = extract<47:40>(v2403)
  t287 = extract<39:32>(v2403)
  t288 = extract<31:24>(v2403)
  t289 = extract<23:16>(v2403)
  t290 = extract<15:8>(v2403)
  t291 = extract<63:56>(v2059)
  t292 = extract<55:48>(v2059)
  t293 = extract<47:40>(v2059)
  t294 = extract<39:32>(v2059)
  t295 = extract<31:24>(v2059)
  t296 = extract<23:16>(v2059)
  t297 = extract<15:8>(v2059)
  t298 = extract<63:56>(v2049)
  t299 = extract<55:48>(v2049)
  t300 = extract<47:40>(v2049)
  t301 = extract<39:32>(v2049)
  t302 = extract<31:24>(v2049)
  t303 = extract<23:16>(v2049)
  t304 = extract<15:8>(v2049)
  t305 = extract<63:56>(v3981)
  t306 = extract<55:48>(v3981)
  t307 = extract<47:40>(v3981)
  t308 = extract<39:32>(v3981)
  t309 = extract<31:24>(v3981)
  t310 = extract<23:16>(v3981)
  t311 = extract<15:8>(v3981)
  t312 = extract<63:56>(v3994)
  t313 = extract<55:48>(v3994)
  t314 = extract<47:40>(v3994)
  t315 = extract<39:32>(v3994)
  t316 = extract<31:24>(v3994)
  t317 = extract<23:16>(v3994)
  t318 = extract<15:8>(v3994)
  t319 = extract<63:56>(v4020)
  t320 = extract<55:48>(v4020)
  t321 = extract<47:40>(v4020)
  t322 = extract<39:32>(v4020)
  t323 = extract<31:24>(v4020)
  t324 = extract<23:16>(v4020)
  t325 = extract<15:8>(v4020)
  t326 = extract<63:56>(v4033)
  t327 = extract<55:48>(v4033)
  t328 = extract<47:40>(v4033)
  t329 = extract<39:32>(v4033)
  t330 = extract<31:24>(v4033)
  t331 = extract<23:16>(v4033)
  t332 = extract<15:8>(v4033)
  t333 = extract<63:56>(v4046)
  t334 = extract<55:48>(v4046)
  t335 = extract<47:40>(v4046)
  t336 = extract<39:32>(v4046)
  t337 = extract<31:24>(v4046)
  t338 = extract<23:16>(v4046)
  t339 = extract<15:8>(v4046)
  t340 = extract<63:56>(v4059)
  t341 = extract<55:48>(v4059)
  t342 = extract<47:40>(v4059)
  t343 = extract<39:32>(v4059)
  t344 = extract<31:24>(v4059)
  t345 = extract<23:16>(v4059)
  t346 = extract<15:8>(v4059)
  t347 = extract<63:56>(v4072)
  t348 = extract<55:48>(v4072)
  t349 = extract<47:40>(v4072)
  t350 = extract<39:32>(v4072)
  t351 = extract<31:24>(v4072)
  t352 = extract<23:16>(v4072)
  t353 = extract<15:8>(v4072)
  t354 = extract<63:56>(v4085)
  t355 = extract<55:48>(v4085)
  t356 = extract<47:40>(v4085)
  t357 = extract<39:32>(v4085)
  t358 = extract<31:24>(v4085)
  t359 = extract<23:16>(v4085)
  t360 = extract<15:8>(v4085)
  t361 = extract<63:56>(v7021)
  t362 = extract<55:48>(v7021)
  t363 = extract<47:40>(v7021)
  t364 = extract<39:32>(v7021)
  t365 = extract<31:24>(v7021)
  t366 = extract<23:16>(v7021)
  t367 = extract<15:8>(v7021)
  t368 = extract<63:56>(v7002)
  t369 = extract<55:48>(v7002)
  t370 = extract<47:40>(v7002)
  t371 = extract<39:32>(v7002)
  t372 = extract<31:24>(v7002)
  t373 = extract<23:16>(v7002)
  t374 = extract<15:8>(v7002)
  t375 = extract<63:56>(v7492)
  t376 = extract<55:48>(v7492)
  t377 = extract<47:40>(v7492)
  t378 = extract<39:32>(v7492)
  t379 = extract<31:24>(v7492)
  t380 = extract<23:16>(v7492)
  t381 = extract<15:8>(v7492)
  t382 = extract<63:56>(v7727)
  t383 = extract<55:48>(v7727)
  t384 = extract<47:40>(v7727)
  t385 = extract<39:32>(v7727)
  t386 = extract<31:24>(v7727)
  t387 = extract<23:16>(v7727)
  t388 = extract<15:8>(v7727)
  t389 = extract<63:56>(v7886)
  t390 = extract<55:48>(v7886)
  t391 = extract<47:40>(v7886)
  t392 = extract<39:32>(v7886)
  t393 = extract<31:24>(v7886)
  t394 = extract<23:16>(v7886)
  t395 = extract<15:8>(v7886)
  t396 = extract<63:56>(v7980)
  t397 = extract<55:48>(v7980)
  t398 = extract<47:40>(v7980)
  t399 = extract<39:32>(v7980)
  t400 = extract<31:24>(v7980)
  t401 = extract<23:16>(v7980)
  t402 = extract<15:8>(v7980)
  t403 = extract<63:56>(v8134)
  t404 = extract<55:48>(v8134)
  t405 = extract<47:40>(v8134)
  t406 = extract<39:32>(v8134)
  t407 = extract<31:24>(v8134)
  t408 = extract<23:16>(v8134)
  t409 = extract<15:8>(v8134)
  t410 = extract<63:56>(v8803)
  t411 = extract<55:48>(v8803)
  t412 = extract<47:40>(v8803)
  t413 = extract<39:32>(v8803)
  t414 = extract<31:24>(v8803)
  t415 = extract<23:16>(v8803)
  t416 = extract<15:8>(v8803)
  t417 = extract<63:56>(v8816)
  t418 = extract<55:48>(v8816)
  t419 = extract<47:40>(v8816)
  t420 = extract<39:32>(v8816)
  t421 = extract<31:24>(v8816)
  t422 = extract<23:16>(v8816)
  t423 = extract<15:8>(v8816)
  t424 = extract<63:56>(v8842)
  t425 = extract<55:48>(v8842)
  t426 = extract<47:40>(v8842)
  t427 = extract<39:32>(v8842)
  t428 = extract<31:24>(v8842)
  t429 = extract<23:16>(v8842)
  t430 = extract<15:8>(v8842)
  t431 = extract<63:56>(v8855)
  t432 = extract<55:48>(v8855)
  t433 = extract<47:40>(v8855)
  t434 = extract<39:32>(v8855)
  t435 = extract<31:24>(v8855)
  t436 = extract<23:16>(v8855)
  t437 = extract<15:8>(v8855)
  t438 = extract<63:56>(v8881)
  t439 = extract<55:48>(v8881)
  t440 = extract<47:40>(v8881)
  t441 = extract<39:32>(v8881)
  t442 = extract<31:24>(v8881)
  t443 = extract<23:16>(v8881)
  t444 = extract<15:8>(v8881)
  t445 = extract<63:56>(v8894)
  t446 = extract<55:48>(v8894)
  t447 = extract<47:40>(v8894)
  t448 = extract<39:32>(v8894)
  t449 = extract<31:24>(v8894)
  t450 = extract<23:16>(v8894)
  t451 = extract<15:8>(v8894)
  t452 = extract<63:56>(v8907)
  t453 = extract<55:48>(v8907)
  t454 = extract<47:40>(v8907)
  t455 = extract<39:32>(v8907)
  t456 = extract<31:24>(v8907)
  t457 = extract<23:16>(v8907)
  t458 = extract<15:8>(v8907)
  t459 = extract<63:56>(v8920)
  t460 = extract<55:48>(v8920)
  t461 = extract<47:40>(v8920)
  t462 = extract<39:32>(v8920)
  t463 = extract<31:24>(v8920)
  t464 = extract<23:16>(v8920)
  t465 = extract<15:8>(v8920)
  t466 = extract<63:56>(v8933)
  t467 = extract<55:48>(v8933)
  t468 = extract<47:40>(v8933)
  t469 = extract<39:32>(v8933)
  t470 = extract<31:24>(v8933)
  t471 = extract<23:16>(v8933)
  t472 = extract<15:8>(v8933)
  t473 = extract<63:56>(v8948)
  t474 = extract<55:48>(v8948)
  t475 = extract<47:40>(v8948)
  t476 = extract<39:32>(v8948)
  t477 = extract<31:24>(v8948)
  t478 = extract<23:16>(v8948)
  t479 = extract<15:8>(v8948)
  t480 = extract<63:56>(v8946)
  t481 = extract<55:48>(v8946)
  t482 = extract<47:40>(v8946)
  t483 = extract<39:32>(v8946)
  t484 = extract<31:24>(v8946)
  t485 = extract<23:16>(v8946)
  t486 = extract<15:8>(v8946)
  t487 = (v9096 - v9044)
  t488 = (extract<31:0>(v9080) + zext<?>(v9105))
  t489 = ((v9111 + 0xffffffff) + 0x1)
  t490 = extract<63:56>(v9152)
  t491 = extract<55:48>(v9152)
  t492 = extract<47:40>(v9152)
  t493 = extract<39:32>(v9152)
  t494 = extract<31:24>(v9152)
  t495 = extract<23:16>(v9152)
  t496 = extract<15:8>(v9152)
  t497 = extract<63:56>(v9268)
  t498 = extract<55:48>(v9268)
  t499 = extract<47:40>(v9268)
  t500 = extract<39:32>(v9268)
  t501 = extract<31:24>(v9268)
  t502 = extract<23:16>(v9268)
  t503 = extract<15:8>(v9268)
  t504 = (v9435 - v9442)
  t505 = (extract<31:0>(v9454) & extract<31:0>(v9382))
  t506 = extract<63:56>(v9468)
  t507 = extract<55:48>(v9468)
  t508 = extract<47:40>(v9468)
  t509 = extract<39:32>(v9468)
  t510 = extract<31:24>(v9456)
  t511 = extract<23:16>(v9456)
  t512 = extract<15:8>(v9456)
  t513 = extract<63:56>(v12021)
  t514 = extract<55:48>(v12021)
  t515 = extract<47:40>(v12021)
  t516 = extract<39:32>(v12021)
  t517 = extract<31:24>(v12021)
  t518 = extract<23:16>(v12021)
  t519 = extract<15:8>(v12021)
  t520 = extract<63:56>(v12974)
  t521 = extract<55:48>(v12974)
  t522 = extract<47:40>(v12974)
  t523 = extract<39:32>(v12974)
  t524 = extract<31:24>(v12974)
  t525 = extract<23:16>(v12974)
  t526 = extract<15:8>(v12974)
  t527 = extract<63:56>(v13341)
  t528 = extract<55:48>(v13341)
  t529 = extract<47:40>(v13341)
  t530 = extract<39:32>(v13341)
  t531 = extract<31:24>(v13341)
  t532 = extract<23:16>(v13341)
  t533 = extract<15:8>(v13341)
  t534 = extract<63:56>(v13123)
  t535 = extract<55:48>(v13123)
  t536 = extract<47:40>(v13123)
  t537 = extract<39:32>(v13123)
  t538 = extract<31:24>(v13123)
  t539 = extract<23:16>(v13123)
  t540 = extract<15:8>(v13123)
  t541 = extract<31:0>(v13558)
  t542 = (v13551 - v13544)
  t543 = (extract<31:0>(v13558) + zext<?>(v13584))
  t544 = (v13590 - (v13574 + zext<?>(v13608)))
  t545 = (0xffffffff + zext<?>(v13913))
  t546 = (v13919 << 0xc)
  t547 = (extract<31:0>(v14090) | v14082)
  t548 = (extract<31:0>(v14175) + zext<?>(v14270))
  t549 = extract<63:56>(v14427)
  t550 = extract<55:48>(v14427)
  t551 = extract<47:40>(v14427)
  t552 = extract<39:32>(v14427)
  t553 = extract<31:24>(v14427)
  t554 = extract<23:16>(v14427)
  t555 = extract<15:8>(v14427)
  t556 = extract<63:56>(v14581)
  t557 = extract<55:48>(v14581)
  t558 = extract<47:40>(v14581)
  t559 = extract<39:32>(v14581)
  t560 = extract<31:24>(v14581)
  t561 = extract<23:16>(v14581)
  t562 = extract<15:8>(v14581)
  t563 = extract<63:56>(v14616)
  t564 = extract<55:48>(v14616)
  t565 = extract<47:40>(v14616)
  t566 = extract<39:32>(v14616)
  t567 = extract<31:24>(v14616)
  t568 = extract<23:16>(v14616)
  t569 = extract<15:8>(v14616)
  t570 = extract<63:56>(v14876)
  t571 = extract<55:48>(v14876)
  t572 = extract<47:40>(v14876)
  t573 = extract<39:32>(v14876)
  t574 = extract<31:24>(v14876)
  t575 = extract<23:16>(v14876)
  t576 = extract<15:8>(v14876)
  t577 = extract<63:56>(v15323)
  t578 = extract<55:48>(v15323)
  t579 = extract<47:40>(v15323)
  t580 = extract<39:32>(v15323)
  t581 = extract<31:24>(v15323)
  t582 = extract<23:16>(v15323)
  t583 = extract<15:8>(v15323)
  t584 = extract<63:56>(v15331)
  t585 = extract<55:48>(v15331)
  t586 = extract<47:40>(v15331)
  t587 = extract<39:32>(v15331)
  t588 = extract<31:24>(v15331)
  t589 = extract<23:16>(v15331)
  t590 = extract<15:8>(v15331)
  t591 = extract<63:56>(v15363)
  t592 = extract<55:48>(v15363)
  t593 = extract<47:40>(v15363)
  t594 = extract<39:32>(v15363)
  t595 = extract<31:24>(v15363)
  t596 = extract<23:16>(v15363)
  t597 = extract<15:8>(v15363)
  t598 = extract<63:56>(v15361)
  t599 = extract<55:48>(v15361)
  t600 = extract<47:40>(v15361)
  t601 = extract<39:32>(v15361)
  t602 = extract<31:24>(v15361)
  t603 = extract<23:16>(v15361)
  t604 = extract<15:8>(v15361)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420b27d6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bdeae1: mov rbp, rsp
    rbp = v2770;

    // 0x141bdeaeb: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141bdeaf3: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141bdeb02: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141bdeb0a: mov r14, r12
    r14 = v2673;

    // 0x141bdeb2e: mov rsi, rax
    rsi = v2831;

    // 0x141bdeb31: mov rdi, rax
    rdi = v2831;

    // 0x141bdeb34: xor rsi, rdx
    rsi = v2833;

    // 0x141bdeb3b: mov rcx, rsi
    rcx = v2846;

    // 0x141bdeb42: mov rax, rsi
    rax = v2846;

    // 0x141bdeb64: mov rsi, rdi
    rsi = v2837;

    // 0x141bdeb67: mov r8, rdi
    r8 = v2837;

    // 0x141bdeb6a: xor rsi, rdx
    rsi = v2888;

    // 0x141bdeb71: mov rcx, rsi
    rcx = v2901;

    // 0x141bdeb78: mov rdi, rsi
    rdi = v2901;

    // 0x141bdeb8c: mov r9, rdi
    r9 = v2937;

    // 0x141bdeba6: mov rax, r8
    rax = v2892;

    // 0x141bdebad: xor rax, rdx
    rax = v2959;

    // 0x141bdebb4: mov rcx, rax
    rcx = v2981;

    // 0x141bdebbb: mov rdi, rax
    rdi = v2981;

    // 0x141bdebc5: mov rcx, r13
    rcx = v2875;

    // 0x141bdebcb: mov r15, rcx
    r15 = v3012;

    // 0x141bdebe9: mov r11, r9
    r11 = v2948;

    // 0x141bdebff: or rcx, rsi
    rcx = v2952;

    // 0x141bdec0f: mov rdi, r8
    rdi = v2892;

    // 0x141bdec12: xor rdi, rsi
    rdi = v3099;

    // 0x141bdec19: mov rcx, rdi
    rcx = v3110;

    // 0x141bdec20: mov r9, rdi
    r9 = v3110;

    // 0x141bdec50: imul rcx, rsi
    rcx = v3167;

    // 0x141bdec78: mov r15, rdi
    r15 = v3215;

    // 0x141bdec88: mov rdi, qword ptr [r14 + 0xc0]
    rdi = v2390;

    // 0x141bdec8f: mov r11, r13
    r11 = v2875;

    // 0x141bdecbf: imul rax, r15
    rax = v3278;

    // 0x141bdece4: mov r12, qword ptr [rbp - 0x28]
    r12 = v3012;

    // 0x141bdecec: imul rcx, rsi
    rcx = v3346;

    // 0x141bded00: imul rax, r15
    rax = v3360;

    // 0x141bded2f: imul rcx, rsi
    rcx = v3437;

    // 0x141bded40: imul rax, r15
    rax = v3451;

    // 0x141bded47: imul r14, rsi
    r14 = v3252;

    // 0x141bded4b: mov r10, rsi
    r10 = v3173;

    // 0x141bded65: imul r9, r15
    r9 = v3534;

    // 0x141bdeda2: mov r11, rbx
    r11 = v2807;

    // 0x141bdedbf: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2892;

    // 0x141bdedc3: mov r12, rdx
    r12 = v3661;

    // 0x141bdedc6: xor r12, rdi
    r12 = v3659;

    // 0x141bdedcd: mov rcx, r12
    rcx = v3672;

    // 0x141bdedd4: mov rax, r12
    rax = v3672;

    // 0x141bdede8: mov r14, rdx
    r14 = v3661;

    // 0x141bdedeb: mov r9, rdx
    r9 = v3661;

    // 0x141bdedee: xor r14, rsi
    r14 = v3701;

    // 0x141bdedf5: mov rcx, r14
    rcx = v3714;

    // 0x141bdedfc: mov rdx, r14
    rdx = v3714;

    // 0x141bdee17: mov r12, rdx
    r12 = v3761;

    // 0x141bdee31: mov rsi, r9
    rsi = v3705;

    // 0x141bdee34: xor rsi, rax
    rsi = v3783;

    // 0x141bdee3b: mov rcx, rsi
    rcx = v3794;

    // 0x141bdee42: mov r14, rsi
    r14 = v3794;

    // 0x141bdee92: mov rax, qword ptr [rbp - 0x38]
    rax = v3611;

    // 0x141bdee96: imul rax, r10
    rax = v3902;

    // 0x141bdee9d: or rcx, rdx
    rcx = v3776;

    // 0x141bdeeae: mov rsi, r9
    rsi = v3705;

    // 0x141bdeeb1: xor rsi, rdx
    rsi = v3924;

    // 0x141bdeeb8: mov rcx, rsi
    rcx = v3935;

    // 0x141bdeebf: mov r14, rsi
    r14 = v3935;

    // 0x141bdeec9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2673;

    // 0x141bdeed7: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x141bdeee1: mov rcx, qword ptr [rdi + 8]
    rcx = v2048;

    // 0x141bdeee9: mov rcx, qword ptr [rdi + 0x30]
    rcx = v2050;

    // 0x141bdeefc: mov rcx, qword ptr [rdi + 0xe8]
    rcx = v2051;

    // 0x141bdef0a: mov rcx, qword ptr [rdi + 0xf8]
    rcx = v2053;

    // 0x141bdef15: mov rcx, qword ptr [rdi + 0x100]
    rcx = v2055;

    // 0x141bdef23: mov rcx, qword ptr [rdi + 0x120]
    rcx = v2057;

    // 0x141bdef31: mov rcx, qword ptr [rdi + 0x150]
    rcx = v2403;

    // 0x141bdef3f: mov rcx, qword ptr [rdi + 0x170]
    rcx = v2049;

    // 0x141bdef57: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3306;

    // 0x141bdef85: imul r8, rcx
    r8 = v3651;

    // 0x141bdef89: mov r10, qword ptr [rbp - 0x30]
    r10 = v2792;

    // 0x141bdefa1: mov rbx, rax
    rbx = v3904;

    // 0x141bdeff1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3012;

    // 0x141bdf002: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2794;

    // 0x141bdf009: mov r15, rdi
    r15 = v4309;

    // 0x141bdf00c: xor r15, r14
    r15 = v4307;

    // 0x141bdf013: mov rcx, r15
    rcx = v4320;

    // 0x141bdf01a: mov rax, r15
    rax = v4320;

    // 0x141bdf042: mov r14, rdi
    r14 = v4309;

    // 0x141bdf045: mov rdx, rdi
    rdx = v4309;

    // 0x141bdf048: xor r14, rsi
    r14 = v4370;

    // 0x141bdf04f: mov rcx, r14
    rcx = v4383;

    // 0x141bdf056: mov rdi, r14
    rdi = v4383;

    // 0x141bdf06a: mov r15, rdi
    r15 = v4419;

    // 0x141bdf084: mov rax, rdx
    rax = v4374;

    // 0x141bdf087: mov r11, rdx
    r11 = v4374;

    // 0x141bdf08a: xor rax, rdi
    rax = v4441;

    // 0x141bdf091: mov rcx, rax
    rcx = v4454;

    // 0x141bdf098: mov r14, rax
    r14 = v4454;

    // 0x141bdf0ac: mov rdx, r15
    rdx = v4430;

    // 0x141bdf0c2: or rcx, rsi
    rcx = v4434;

    // 0x141bdf0d2: mov rdi, r11
    rdi = v4445;

    // 0x141bdf0d5: xor rdi, rsi
    rdi = v4539;

    // 0x141bdf0dc: mov rcx, rdi
    rcx = v4550;

    // 0x141bdf0e3: mov r14, rdi
    r14 = v4550;

    // 0x141bdf0f7: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3883;

    // 0x141bdf0fe: mov r11, qword ptr [rbp - 0x88]
    r11 = v3399;

    // 0x141bdf12a: mov rcx, qword ptr [rcx + r13]
    rcx = v4581;

    // 0x141bdf13f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3562;

    // 0x141bdf143: mov rcx, qword ptr [rcx + rdx]
    rcx = v4581;

    // 0x141bdf158: imul r8, rcx
    r8 = v4351;

    // 0x141bdf15c: mov r11, rcx
    r11 = v4660;

    // 0x141bdf166: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3583;

    // 0x141bdf173: sub r12, r9
    r12 = v4710;

    // 0x141bdf183: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3228;

    // 0x141bdf190: add rdx, r9
    rdx = v4746;

    // 0x141bdf193: mov r10, qword ptr [rbp - 0x48]
    r10 = v4275;

    // 0x141bdf19b: add rdx, rax
    rdx = v4754;

    // 0x141bdf1ac: mov r13, qword ptr [rbp - 0x98]
    r13 = v3639;

    // 0x141bdf1b6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3012;

    // 0x141bdf1ba: mov rcx, rsi
    rcx = v4798;

    // 0x141bdf1da: mov rdx, rsi
    rdx = v4798;

    // 0x141bdf1dd: mov r9, rsi
    r9 = v4798;

    // 0x141bdf1f0: mov r8, qword ptr [rbp - 0x58]
    r8 = v3173;

    // 0x141bdf1f4: imul r12, r8
    r12 = v4812;

    // 0x141bdf1fb: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4843;

    // 0x141bdf230: imul rdx, r11
    rdx = v4914;

    // 0x141bdf23a: mov r14, qword ptr [rbp - 0x20]
    r14 = v3217;

    // 0x141bdf242: sub rcx, rax
    rcx = v4934;

    // 0x141bdf256: add r12, rax
    r12 = v4966;

    // 0x141bdf25d: add r12, rdx
    r12 = v4974;

    // 0x141bdf28a: imul rsi, r14
    rsi = v5022;

    // 0x141bdf2c1: mov r11, rcx
    r11 = v5087;

    // 0x141bdf2ce: mov r9, qword ptr [rbp - 0x40]
    r9 = v2892;

    // 0x141bdf2d2: mov rsi, r9
    rsi = v5099;

    // 0x141bdf2d5: xor rsi, rax
    rsi = v5097;

    // 0x141bdf2dc: mov rcx, rsi
    rcx = v5110;

    // 0x141bdf2e3: mov rdi, rsi
    rdi = v5110;

    // 0x141bdf2f1: add r11, rdx
    r11 = v5095;

    // 0x141bdf302: mov r10, rdi
    r10 = v5169;

    // 0x141bdf30f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2794;

    // 0x141bdf316: mov rsi, rdi
    rsi = v5177;

    // 0x141bdf319: xor rsi, rdx
    rsi = v5175;

    // 0x141bdf320: mov rcx, rsi
    rcx = v5188;

    // 0x141bdf327: mov rax, rsi
    rax = v5188;

    // 0x141bdf34a: mov rsi, rdi
    rsi = v5177;

    // 0x141bdf34d: mov rbx, rdi
    rbx = v5177;

    // 0x141bdf350: xor rsi, rdx
    rsi = v5246;

    // 0x141bdf357: mov rcx, rsi
    rcx = v5259;

    // 0x141bdf35e: mov rdi, rsi
    rdi = v5259;

    // 0x141bdf37f: mov r11, rcx
    r11 = v5308;

    // 0x141bdf393: mov rsi, rbx
    rsi = v5250;

    // 0x141bdf396: xor rsi, rdx
    rsi = v5328;

    // 0x141bdf39d: mov rcx, rsi
    rcx = v5339;

    // 0x141bdf3a4: mov rdi, rsi
    rdi = v5339;

    // 0x141bdf3d9: imul rsi, r8
    rsi = v5408;

    // 0x141bdf3ef: mov r8, rbx
    r8 = v5250;

    // 0x141bdf3f2: xor r8, rdi
    r8 = v5436;

    // 0x141bdf3f9: mov rcx, r8
    rcx = v5447;

    // 0x141bdf400: mov r10, r8
    r10 = v5447;

    // 0x141bdf42d: mov r10, rcx
    r10 = v5521;

    // 0x141bdf43a: mov r8, rbx
    r8 = v5250;

    // 0x141bdf43d: xor r8, rdi
    r8 = v5525;

    // 0x141bdf444: mov rcx, r8
    rcx = v5536;

    // 0x141bdf44b: mov r15, r8
    r15 = v5536;

    // 0x141bdf45f: mov r11, qword ptr [rbp - 0x18]
    r11 = v4768;

    // 0x141bdf467: mov rcx, r10
    rcx = v5523;

    // 0x141bdf481: mov rax, r15
    rax = v5602;

    // 0x141bdf498: add r10, rsi
    r10 = v5416;

    // 0x141bdf4a5: mov rdx, r11
    rdx = v5569;

    // 0x141bdf4a8: mov rdi, r11
    rdi = v5569;

    // 0x141bdf4ab: xor rdi, rsi
    rdi = v5652;

    // 0x141bdf4b2: mov rcx, rdi
    rcx = v5665;

    // 0x141bdf4b9: mov rax, rdi
    rax = v5665;

    // 0x141bdf4d0: xor r11, r8
    r11 = v5701;

    // 0x141bdf4d7: mov rcx, r11
    rcx = v5710;

    // 0x141bdf4de: mov rdi, r11
    rdi = v5710;

    // 0x141bdf500: mov r8, rdx
    r8 = v5654;

    // 0x141bdf507: xor r8, rsi
    r8 = v5761;

    // 0x141bdf50e: mov rcx, r8
    rcx = v5783;

    // 0x141bdf515: mov r11, r8
    r11 = v5783;

    // 0x141bdf550: mov r8, rdx
    r8 = v5654;

    // 0x141bdf553: xor r8, rdi
    r8 = v5855;

    // 0x141bdf55a: mov rcx, r8
    rcx = v5866;

    // 0x141bdf561: mov r11, r8
    r11 = v5866;

    // 0x141bdf568: shr r11, cl
    r11 = v5881;

    // 0x141bdf58e: mov rcx, r14
    rcx = v4942;

    // 0x141bdf5a4: imul r15, rdx
    r15 = v5959;

    // 0x141bdf5b8: mov rsi, rax
    rsi = v5989;

    // 0x141bdf5cc: mov rdx, r9
    rdx = v5099;

    // 0x141bdf5cf: xor rdx, rax
    rdx = v6009;

    // 0x141bdf5d6: mov rcx, rdx
    rcx = v6020;

    // 0x141bdf5dd: mov r8, rdx
    r8 = v6020;

    // 0x141bdf5f9: mov rax, r8
    rax = v6060;

    // 0x141bdf619: mov r9, rbx
    r9 = v5250;

    // 0x141bdf61c: mov r14, rbx
    r14 = v5250;

    // 0x141bdf61f: xor r14, rax
    r14 = v6106;

    // 0x141bdf626: mov rcx, r14
    rcx = v6119;

    // 0x141bdf62d: mov rbx, r14
    rbx = v6119;

    // 0x141bdf637: imul r11, rsi
    r11 = v6098;

    // 0x141bdf664: mov rax, r9
    rax = v6108;

    // 0x141bdf667: xor rax, r14
    rax = v6194;

    // 0x141bdf66e: mov rcx, rax
    rcx = v6205;

    // 0x141bdf675: mov rdx, rax
    rdx = v6205;

    // 0x141bdf6a0: mov rax, r9
    rax = v6108;

    // 0x141bdf6a3: xor rax, rsi
    rax = v6261;

    // 0x141bdf6aa: mov rcx, rax
    rcx = v6272;

    // 0x141bdf6b1: mov rbx, rax
    rbx = v6272;

    // 0x141bdf6d5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4275;

    // 0x141bdf6f8: mov rbx, r9
    rbx = v6108;

    // 0x141bdf6fb: xor rbx, rax
    rbx = v6365;

    // 0x141bdf702: mov rcx, rbx
    rcx = v6376;

    // 0x141bdf709: mov rsi, rbx
    rsi = v6376;

    // 0x141bdf71d: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5143;

    // 0x141bdf732: mov rbx, rdi
    rbx = v6330;

    // 0x141bdf760: mov rdi, r9
    rdi = v6108;

    // 0x141bdf763: mov rsi, r9
    rsi = v6108;

    // 0x141bdf766: xor rsi, rax
    rsi = v6470;

    // 0x141bdf76d: mov rcx, rsi
    rcx = v6483;

    // 0x141bdf774: mov r14, rsi
    r14 = v6483;

    // 0x141bdf788: mov r9, r14
    r9 = v6523;

    // 0x141bdf794: sub r9, r8
    r9 = v6548;

    // 0x141bdf7a1: mov rsi, rdi
    rsi = v6472;

    // 0x141bdf7a4: xor rsi, rdx
    rsi = v6564;

    // 0x141bdf7ab: mov rcx, rsi
    rcx = v6575;

    // 0x141bdf7b2: mov rax, rsi
    rax = v6575;

    // 0x141bdf7c9: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4660;

    // 0x141bdf7de: mov rdx, rax
    rdx = v6634;

    // 0x141bdf7ee: sub rdx, r8
    rdx = v6659;

    // 0x141bdf7f1: sub rdx, rcx
    rdx = v6671;

    // 0x141bdf80c: add r10, r8
    r10 = v6705;

    // 0x141bdf80f: add r10, rcx
    r10 = v6713;

    // 0x141bdf81f: mov rdi, rcx
    rdi = v6731;

    // 0x141bdf822: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3639;

    // 0x141bdf82f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4643;

    // 0x141bdf83a: mov r11, r9
    r11 = v6616;

    // 0x141bdf83d: add rdi, rsi
    rdi = v6739;

    // 0x141bdf840: mov r15, rdi
    r15 = v6773;

    // 0x141bdf851: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3981;

    // 0x141bdf855: imul rcx, rdi
    rcx = t1;

    // 0x141bdf859: sub rdi, rdx
    rdi = t2;

    // 0x141bdf85c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3173;

    // 0x141bdf860: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5573;

    // 0x141bdf864: or rsi, rbx
    rsi = v6810;

    // 0x141bdf86b: imul rsi, rdi
    rsi = v6802;

    // 0x141bdf86f: add rdx, rsi
    rdx = t3;

    // 0x141bdf872: mov r8, qword ptr [rbp - 0x80]
    r8 = v4033;

    // 0x141bdf876: sub r8, rdx
    r8 = t4;

    // 0x141bdf879: mov r9, r8
    r9 = v6846;

    // 0x141bdf87c: imul r9, qword ptr [rbp - 0x30]
    r9 = v6854;

    // 0x141bdf881: add rsi, r9
    rsi = t5;

    // 0x141bdf884: sub rdi, rsi
    rdi = t6;

    // 0x141bdf887: mov r13, qword ptr [rbp - 0xc8]
    r13 = v5989;

    // 0x141bdf88e: mov rsi, r13
    rsi = v6876;

    // 0x141bdf891: imul rsi, rdi
    rsi = v6868;

    // 0x141bdf895: sub r8, r9
    r8 = t7;

    // 0x141bdf898: sub r8, rsi
    r8 = t8;

    // 0x141bdf8a0: sub rdi, rsi
    rdi = t9;

    // 0x141bdf8a3: sub rdi, r8
    rdi = v6904;

    // 0x141bdf8a6: sub rcx, rdx
    rcx = t10;

    // 0x141bdf8a9: add rdx, r9
    rdx = t11;

    // 0x141bdf8ac: sub rcx, r9
    rcx = t12;

    // 0x141bdf8af: sub rcx, r8
    rcx = v6936;

    // 0x141bdf8b2: sub rcx, rsi
    rcx = t13;

    // 0x141bdf8b5: add rsi, rdx
    rsi = t14;

    // 0x141bdf8b8: add rsi, r8
    rsi = v6960;

    // 0x141bdf8bf: sub rcx, rdi
    rcx = v6952;

    // 0x141bdf8c2: add rsi, rdi
    rsi = v6968;

    // 0x141bdf8c9: mov r10, r11
    r10 = v6771;

    // 0x141bdf8cc: add rsi, rcx
    rsi = v6988;

    // 0x141bdf8cf: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5503;

    // 0x141bdf8dd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3994;

    // 0x141bdf8e1: sub rdx, qword ptr [rbp - 0xb0]
    rdx = t15;

    // 0x141bdf8f5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x141bdf906: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5217;

    // 0x141bdf90a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5602;

    // 0x141bdf925: add rsi, rcx
    rsi = v7080;

    // 0x141bdf928: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6060;

    // 0x141bdf93c: imul rdi, r13
    rdi = v7126;

    // 0x141bdf946: mov r9, rdi
    r9 = v7134;

    // 0x141bdf95a: mov rcx, r12
    rcx = v6463;

    // 0x141bdf96b: sub rax, rdi
    rax = v7202;

    // 0x141bdf97b: mov rbx, rdi
    rbx = v7220;

    // 0x141bdf988: imul rax, qword ptr [rbp - 0x10]
    rax = v7230;

    // 0x141bdf99a: mov r9, qword ptr [rbp - 0x30]
    r9 = v5939;

    // 0x141bdf99e: imul rdi, r9
    rdi = v7238;

    // 0x141bdf9b6: imul rdi, r13
    rdi = v7273;

    // 0x141bdf9be: mov r11, r13
    r11 = v6876;

    // 0x141bdf9d1: mov r8, qword ptr [rbp - 0x18]
    r8 = v6339;

    // 0x141bdf9d9: sub rax, r13
    rax = v7298;

    // 0x141bdf9ed: sub rax, r12
    rax = v7322;

    // 0x141bdf9fd: mov r15, r10
    r15 = v7000;

    // 0x141bdfa10: or r15, rcx
    r15 = v7177;

    // 0x141bdfa13: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3173;

    // 0x141bdfa17: mov r14, rdx
    r14 = v7078;

    // 0x141bdfa1d: mov r10, r14
    r10 = v7405;

    // 0x141bdfa20: or r10, r9
    r10 = v7412;

    // 0x141bdfa23: mov rdi, r11
    rdi = v7296;

    // 0x141bdfa26: or r10, r11
    r10 = v7414;

    // 0x141bdfa29: mov rax, qword ptr [rbp - 0x38]
    rax = v7021;

    // 0x141bdfa2d: imul r10, rax
    r10 = v7430;

    // 0x141bdfa31: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4059;

    // 0x141bdfa38: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4072;

    // 0x141bdfa3f: sub rdx, r11
    rdx = t16;

    // 0x141bdfa42: lea rbx, [r10 + r11]
    rbx = t17;

    // 0x141bdfa46: sub rdx, r10
    rdx = t18;

    // 0x141bdfa49: sub rax, r10
    rax = t19;

    // 0x141bdfa4c: mov r11, r8
    r11 = v7316;

    // 0x141bdfa53: add rbx, rdx
    rbx = v7448;

    // 0x141bdfa56: sub rax, rdx
    rax = v7458;

    // 0x141bdfa5d: add rax, rbx
    rax = v7472;

    // 0x141bdfa60: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2673;

    // 0x141bdfa6b: mov rax, qword ptr [rbp - 0x110]
    rax = v4007;

    // 0x141bdfa86: mov r10, r9
    r10 = v7246;

    // 0x141bdfa89: or r10, r11
    r10 = v7533;

    // 0x141bdfa8c: or r10, r15
    r10 = v7535;

    // 0x141bdfa92: mov r9, rdi
    r9 = v7421;

    // 0x141bdfa95: or r14, r10
    r14 = v7405;

    // 0x141bdfa98: imul rbx, r14
    rbx = v7525;

    // 0x141bdfab1: mov rax, qword ptr [rbp - 0x50]
    rax = v4643;

    // 0x141bdfae1: mov r11, qword ptr [rbp - 0x120]
    r11 = v4020;

    // 0x141bdfae8: imul rdx, r11
    rdx = t20;

    // 0x141bdfaec: sub rdx, rbx
    rdx = t21;

    // 0x141bdfaef: imul rdx, rcx
    rdx = v7657;

    // 0x141bdfaf7: sub r11, rbx
    r11 = t22;

    // 0x141bdfafa: mov rcx, r11
    rcx = v7673;

    // 0x141bdfafd: lea r11, [rdx + rbx]
    r11 = t23;

    // 0x141bdfb01: sub rax, rdx
    rax = t24;

    // 0x141bdfb04: sub rcx, rdx
    rcx = t25;

    // 0x141bdfb07: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5573;

    // 0x141bdfb0f: add r11, rax
    r11 = v7683;

    // 0x141bdfb12: sub rcx, rax
    rcx = v7693;

    // 0x141bdfb15: imul rcx, r10
    rcx = v7715;

    // 0x141bdfb19: add rcx, r11
    rcx = t26;

    // 0x141bdfb34: mov r11, qword ptr [rbp - 0x90]
    r11 = v2794;

    // 0x141bdfb4b: imul rdx, r14
    rdx = v7767;

    // 0x141bdfb74: mov rbx, qword ptr [rbp - 0x128]
    rbx = v4046;

    // 0x141bdfb7b: imul rdx, rbx
    rdx = t27;

    // 0x141bdfb7f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4626;

    // 0x141bdfb86: sub rdx, rcx
    rdx = t28;

    // 0x141bdfb89: imul rdx, qword ptr [rbp - 0x58]
    rdx = v7820;

    // 0x141bdfb92: sub rax, rdx
    rax = t29;

    // 0x141bdfb99: sub rbx, rcx
    rbx = t30;

    // 0x141bdfb9c: lea r11, [rdx + rcx]
    r11 = t31;

    // 0x141bdfba0: sub rbx, rdx
    rbx = t32;

    // 0x141bdfba3: add r11, rax
    r11 = v7856;

    // 0x141bdfba6: sub rbx, rax
    rbx = v7858;

    // 0x141bdfba9: imul rbx, r10
    rbx = v7874;

    // 0x141bdfbad: add rbx, r11
    rbx = t33;

    // 0x141bdfbc5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6814;

    // 0x141bdfbd6: or rdx, r15
    rdx = v7950;

    // 0x141bdfbd9: mov rax, qword ptr [rbp - 0x130]
    rax = v4085;

    // 0x141bdfbe0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5654;

    // 0x141bdfbe4: sub rax, rcx
    rax = v7964;

    // 0x141bdfbe7: imul rdx, rax
    rdx = v7968;

    // 0x141bdfbeb: add rdx, rcx
    rdx = v7976;

    // 0x141bdfc00: add rsi, qword ptr [rbp - 0x40]
    rsi = v8007;

    // 0x141bdfc11: add rax, qword ptr [rbp - 0x60]
    rax = v8025;

    // 0x141bdfc26: imul rax, rdi
    rax = v8052;

    // 0x141bdfc39: add rax, r13
    rax = v8074;

    // 0x141bdfc3c: add rax, r12
    rax = v8082;

    // 0x141bdfc3f: add rax, qword ptr [rbp - 0x68]
    rax = v8090;

    // 0x141bdfc54: mov r12, r8
    r12 = v7500;

    // 0x141bdfc5e: pop rbp
    rbp = v2057;

    // 0x1410efdeb: mov rbp, rsp
    rbp = v8139;

    // 0x1410efdf5: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1410efe04: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v7789;

    // 0x1410efe0c: mov r9, qword ptr [r12 + 0x198]
    r9 = v8033;

    // 0x1410efe79: mov rsi, rdi
    rsi = v8174;

    // 0x1410efe80: mov r9, rdi
    r9 = v8174;

    // 0x1410efe94: mov rcx, rsi
    rcx = v8326;

    // 0x1410efe9e: mov rbx, rdi
    rbx = v8333;

    // 0x1410efeac: mov rsi, r11
    rsi = v8359;

    // 0x1410efeba: mov r13, r9
    r13 = v8312;

    // 0x1410efec4: add rsi, r10
    rsi = v8372;

    // 0x1410efec7: mov r9, rsi
    r9 = v8389;

    // 0x1410efeca: add rsi, rbx
    rsi = v8352;

    // 0x1410efed7: mov r14, rsi
    r14 = v8399;

    // 0x1410efedd: mov rax, rsi
    rax = v8399;

    // 0x1410efee0: add rsi, rbx
    rsi = v8407;

    // 0x1410efee3: add r14, r14
    r14 = v8411;

    // 0x1410efee6: mov r15, rsi
    r15 = v8420;

    // 0x1410efee9: sub rsi, r14
    rsi = v8420;

    // 0x1410eff09: mov rbx, r15
    rbx = v8464;

    // 0x1410eff24: mov r13, r12
    r13 = v8124;

    // 0x1410eff2e: add r12, r15
    r12 = v8504;

    // 0x1410eff35: add rdi, r12
    rdi = v8514;

    // 0x1410eff3c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8174;

    // 0x1410eff52: add r15, r11
    r15 = v8537;

    // 0x1410eff55: add r15, rdi
    r15 = v8529;

    // 0x1410eff5c: mov rdi, rax
    rdi = v8455;

    // 0x1410eff9e: sub rdx, r8
    rdx = v8249;

    // 0x1410effb1: add r8, qword ptr [rbp - 0x18]
    r8 = v8228;

    // 0x1410effb5: mov r9, qword ptr [rbp - 8]
    r9 = v8282;

    // 0x1410effbd: add r8, rdx
    r8 = v8757;

    // 0x1410effc7: mov rcx, qword ptr [r13]
    rcx = v6781;

    // 0x1410effd2: mov rax, qword ptr [r13 + 8]
    rax = v7002;

    // 0x1410effda: mov rax, qword ptr [r13 + 0x30]
    rax = v7492;

    // 0x1410effe2: mov rax, qword ptr [r13 + 0x48]
    rax = v7569;

    // 0x1410effea: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x1410efff5: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x1410f0003: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x1410f0011: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v7727;

    // 0x1410f001f: mov rcx, qword ptr [r13 + 0xf8]
    rcx = v2053;

    // 0x1410f002d: mov rcx, qword ptr [r13 + 0x100]
    rcx = v7886;

    // 0x1410f003b: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2057;

    // 0x1410f0049: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x1410f0054: mov r10, qword ptr [r13 + 0x158]
    r10 = v2059;

    // 0x1410f005b: mov rcx, qword ptr [r13 + 0x170]
    rcx = v7980;

    // 0x1410f0081: mov r15, qword ptr [rbp - 0x60]
    r15 = v8176;

    // 0x1410f00aa: mov rdx, rsi
    rdx = v9005;

    // 0x1410f00b7: mov rax, rcx
    rax = v8986;

    // 0x1410f00c4: mov rcx, r10
    rcx = v8946;

    // 0x1410f00d1: and rcx, r11
    rcx = t34;

    // 0x1410f00d4: mov rsi, r14
    rsi = v8963;

    // 0x1410f00dd: mov rdi, r10
    rdi = v8946;

    // 0x1410f00e0: sub rdi, r14
    rdi = v9068;

    // 0x1410f00e3: mov r8, r10
    r8 = v8946;

    // 0x1410f00e6: shr r8, 0x27
    r8 = t35;

    // 0x1410f00ea: mov r10, r14
    r10 = v8963;

    // 0x1410f00f1: and rdi, r11
    rdi = t36;

    // 0x1410f00f7: adc r8d, 0
    r8 = t37;

    // 0x1410f00ff: adc r8d, -1
    r8 = t38;

    // 0x1410f0103: sub r8d, r10d
    r8 = t38;

    // 0x1410f0106: shl r8, 0x27
    r8 = t39;

    // 0x1410f010a: or r8, rdi
    r8 = t40;

    // 0x1410f0117: mov r10, r8
    r10 = v9152;

    // 0x1410f011a: xor r10, rdi
    r10 = t41;

    // 0x1410f011d: imul r10, rdi
    r10 = t42;

    // 0x1410f0121: mov rcx, r10
    rcx = v9170;

    // 0x1410f0124: shr rcx, 0x3c
    rcx = t43;

    // 0x1410f0128: mov rsi, r10
    rsi = v9170;

    // 0x1410f012b: shr rsi, 0x20
    rsi = t44;

    // 0x1410f012f: shr rsi, cl
    rsi = t45;

    // 0x1410f0132: xor rsi, r10
    rsi = t46;

    // 0x1410f0135: imul rsi, rdi
    rsi = t47;

    // 0x1410f0143: mov r10, r8
    r10 = v9152;

    // 0x1410f0146: xor r10, rdi
    r10 = t48;

    // 0x1410f0149: imul r10, rdi
    r10 = t49;

    // 0x1410f014d: mov rcx, r10
    rcx = v9221;

    // 0x1410f0150: shr rcx, 0x3c
    rcx = t50;

    // 0x1410f0154: mov r11, r10
    r11 = v9221;

    // 0x1410f0157: shr r11, 0x20
    r11 = t51;

    // 0x1410f015b: shr r11, cl
    r11 = t52;

    // 0x1410f015e: xor r11, r10
    r11 = t53;

    // 0x1410f0161: imul r11, rdi
    r11 = t54;

    // 0x1410f0165: xor rsi, r11
    rsi = t55;

    // 0x1410f0168: mov rbx, r11
    rbx = v9257;

    // 0x1410f0175: xor rdi, rsi
    rdi = t56;

    // 0x1410f0182: mov r10, r8
    r10 = v9152;

    // 0x1410f018c: xor r10, rsi
    r10 = t57;

    // 0x1410f018f: imul r10, rsi
    r10 = t58;

    // 0x1410f0193: mov rcx, r10
    rcx = v9301;

    // 0x1410f0196: shr rcx, 0x3c
    rcx = t59;

    // 0x1410f019a: mov r11, r10
    r11 = v9301;

    // 0x1410f019d: shr r11, 0x20
    r11 = t60;

    // 0x1410f01a1: shr r11, cl
    r11 = t61;

    // 0x1410f01a4: xor r11, r10
    r11 = t62;

    // 0x1410f01a7: imul r11, rsi
    r11 = t63;

    // 0x1410f01ab: xor r11, rbx
    r11 = t64;

    // 0x1410f01bc: xor rcx, r11
    rcx = t65;

    // 0x1410f01c1: or rcx, rdi
    rcx = t66;

    // 0x1410f01c4: sete sil
    rsi = t67;

    // 0x1410f01d2: mov r10, r8
    r10 = v9152;

    // 0x1410f01d5: xor r10, rdi
    r10 = t68;

    // 0x1410f01d8: imul r10, rdi
    r10 = t69;

    // 0x1410f01dc: mov rcx, r10
    rcx = v9395;

    // 0x1410f01df: shr rcx, 0x3c
    rcx = t70;

    // 0x1410f01e3: mov r11, r10
    r11 = v9395;

    // 0x1410f01e6: shr r11, 0x20
    r11 = t71;

    // 0x1410f01ea: shr r11, cl
    r11 = t72;

    // 0x1410f01ed: xor r11, r10
    r11 = t73;

    // 0x1410f01f0: imul r11, rdi
    r11 = t74;

    // 0x1410f01f4: xor r11, rbx
    r11 = t75;

    // 0x1410f0209: sete cl
    rcx = t76;

    // 0x1410f020c: and ecx, esi
    rcx = t77;

    // 0x1410f020e: imul rax, rcx
    rax = t78;

    // 0x1410f0212: mov r13, rcx
    r13 = v9457;

    // 0x1410f0215: add rax, rdx
    rax = t79;

    // 0x1410f023c: mov r10, r14
    r10 = v8963;

    // 0x1410f023f: xor r10, rdi
    r10 = v9497;

    // 0x1410f0246: mov rcx, r10
    rcx = v9508;

    // 0x1410f024d: mov rdx, r10
    rdx = v9508;

    // 0x1410f0270: mov rdi, r14
    rdi = v8963;

    // 0x1410f0273: xor rdi, rsi
    rdi = v9563;

    // 0x1410f027a: mov rcx, rdi
    rcx = v9574;

    // 0x1410f0281: mov rax, rdi
    rax = v9574;

    // 0x1410f0288: shr rax, cl
    rax = v9589;

    // 0x1410f029f: mov rdi, r14
    rdi = v8963;

    // 0x1410f02a2: xor rdi, rsi
    rdi = v9621;

    // 0x1410f02a9: mov rcx, rdi
    rcx = v9632;

    // 0x1410f02b0: mov r10, rdi
    r10 = v9632;

    // 0x1410f02eb: mov rdi, r14
    rdi = v8963;

    // 0x1410f02ee: xor rdi, rdx
    rdi = v9704;

    // 0x1410f02f5: mov rcx, rdi
    rcx = v9715;

    // 0x1410f02fc: mov r10, rdi
    r10 = v9715;

    // 0x1410f0327: mov r12, r15
    r12 = v8967;

    // 0x1410f0334: mov rax, r9
    rax = v9782;

    // 0x1410f0337: mov r15, qword ptr [rbp - 0xd0]
    r15 = v8868;

    // 0x1410f0341: mov rcx, rax
    rcx = v9788;

    // 0x1410f0357: setne bl
    rbx = t80;

    // 0x1410f035a: mov rsi, r14
    rsi = v8963;

    // 0x1410f035d: mov r10, r14
    r10 = v8963;

    // 0x1410f0364: mov r11, r14
    r11 = v8963;

    // 0x1410f036f: mov rdi, rsi
    rdi = v9825;

    // 0x1410f03a4: mov r10, rdi
    r10 = v9853;

    // 0x1410f03d1: mov rsi, rdi
    rsi = v10014;

    // 0x1410f03d4: mov r14, rdi
    r14 = v10014;

    // 0x1410f03db: mov rdi, r15
    rdi = v9786;

    // 0x1410f03e8: mov r10, r11
    r10 = v10028;

    // 0x1410f03eb: mov r15, r11
    r15 = v10028;

    // 0x1410f03ee: sub r10, rsi
    r10 = v10036;

    // 0x1410f0404: mov rdx, rdi
    rdx = v10024;

    // 0x1410f041a: mov r11, qword ptr [rbp - 0x28]
    r11 = v8215;

    // 0x1410f0422: imul rbx, r13
    rbx = t81;

    // 0x1410f0426: sub rcx, r10
    rcx = v9808;

    // 0x1410f0429: sub rcx, rsi
    rcx = v10111;

    // 0x1410f042c: add rcx, rbx
    rcx = t82;

    // 0x1410f0432: mov r9, rdi
    r9 = v10024;

    // 0x1410f0435: add r8, rsi
    r8 = v10135;

    // 0x1410f0438: add r8, r10
    r8 = v10145;

    // 0x1410f043b: mov r10, qword ptr [rbp - 8]
    r10 = v8282;

    // 0x1410f0443: add r8, rcx
    r8 = v10153;

    // 0x1410f0454: mov rbx, r12
    rbx = v9773;

    // 0x1410f046a: mov r12, r14
    r12 = v10018;

    // 0x1410f046d: mov rcx, r14
    rcx = v10018;

    // 0x1410f0474: sub r15, rcx
    r15 = v10038;

    // 0x1410f048a: mov r14, rbx
    r14 = v10188;

    // 0x1410f04a1: mov rbx, r11
    rbx = v10101;

    // 0x1410f04a4: imul rdx, r13
    rdx = t83;

    // 0x1410f04ac: sub rax, r15
    rax = v10207;

    // 0x1410f04af: sub rax, rcx
    rax = v10297;

    // 0x1410f04b2: add rax, rdx
    rax = t84;

    // 0x1410f04b5: mov rdx, rdi
    rdx = v10190;

    // 0x1410f04bb: mov rdi, r9
    rdi = v10143;

    // 0x1410f04be: add rdx, rcx
    rdx = v10323;

    // 0x1410f04c1: add rdx, r15
    rdx = v10333;

    // 0x1410f04c8: add rdx, rax
    rdx = v10341;

    // 0x1410f04dc: mov rax, qword ptr [rbp - 0x98]
    rax = v8161;

    // 0x1410f04e3: mov rcx, rax
    rcx = v10381;

    // 0x1410f04f3: mov r11, rax
    r11 = v10381;

    // 0x1410f0506: mov rdx, r12
    rdx = v10215;

    // 0x1410f051d: sub rsi, rdx
    rsi = v10438;

    // 0x1410f054a: imul rsi, r13
    rsi = t85;

    // 0x1410f054e: sub rax, rdx
    rax = v10415;

    // 0x1410f0551: add rax, rsi
    rax = t86;

    // 0x1410f0557: add r15, rdx
    r15 = v10511;

    // 0x1410f055e: sub rax, r8
    rax = v10503;

    // 0x1410f0561: add r15, r8
    r15 = v10519;

    // 0x1410f0568: add r15, rax
    r15 = v10539;

    // 0x1410f059d: mov r15, rbx
    r15 = v10280;

    // 0x1410f05ad: mov r13, r14
    r13 = v10256;

    // 0x1410f05b3: sub rsi, rdx
    rsi = v10623;

    // 0x1410f05c6: add rcx, rdx
    rcx = v10649;

    // 0x1410f05d6: mov r9, rdx
    r9 = v10667;

    // 0x1410f05e3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8829;

    // 0x1410f05e7: mov r8, rdi
    r8 = v10679;

    // 0x1410f05f1: mov rcx, r8
    rcx = v10690;

    // 0x1410f05f8: mov rdx, r8
    rdx = v10690;

    // 0x1410f05ff: shr rdx, cl
    rdx = v10705;

    // 0x1410f0606: add r9, rax
    r9 = v10675;

    // 0x1410f0621: mov r8, rdi
    r8 = v10679;

    // 0x1410f0624: mov rbx, rdi
    rbx = v10679;

    // 0x1410f062e: mov rcx, r8
    rcx = v10766;

    // 0x1410f0635: mov rax, r8
    rax = v10766;

    // 0x1410f0653: mov r8, rdi
    r8 = v10679;

    // 0x1410f065d: mov rcx, r8
    rcx = v10824;

    // 0x1410f0664: mov r9, r8
    r9 = v10824;

    // 0x1410f069c: mov rdi, r12
    rdi = v10215;

    // 0x1410f06a6: mov r8, r12
    r8 = v10215;

    // 0x1410f06c6: mov r9, rbx
    r9 = v10757;

    // 0x1410f06d0: mov rcx, r9
    rcx = v10948;

    // 0x1410f06d7: mov r10, r9
    r10 = v10948;

    // 0x1410f06fe: mov r8, rsi
    r8 = v11012;

    // 0x1410f070b: mov r9, rbx
    r9 = v10757;

    // 0x1410f0715: mov rcx, r9
    rcx = v11027;

    // 0x1410f071c: mov r10, r9
    r10 = v11027;

    // 0x1410f0729: mov r11, r8
    r11 = v11056;

    // 0x1410f0744: mov rsi, rbx
    rsi = v10757;

    // 0x1410f074e: mov rcx, rsi
    rcx = v11098;

    // 0x1410f0755: mov r9, rsi
    r9 = v11098;

    // 0x1410f0762: mov r14, r10
    r14 = v11127;

    // 0x1410f077d: mov rsi, rbx
    rsi = v10757;

    // 0x1410f0787: mov rcx, rsi
    rcx = v11169;

    // 0x1410f078e: mov rax, rsi
    rax = v11169;

    // 0x1410f07b9: mov r10, rbx
    r10 = v10757;

    // 0x1410f07c3: mov rcx, r10
    rcx = v11236;

    // 0x1410f07ca: mov r9, r10
    r9 = v11236;

    // 0x1410f07e8: mov r10, rbx
    r10 = v10757;

    // 0x1410f07eb: mov r12, rbx
    r12 = v10757;

    // 0x1410f07f5: mov rcx, r10
    rcx = v11296;

    // 0x1410f07fc: mov rbx, r10
    rbx = v11296;

    // 0x1410f0852: add rdi, r10
    rdi = v11380;

    // 0x1410f0863: mov r11, r13
    r11 = v10621;

    // 0x1410f0866: mov r8, r15
    r8 = v10610;

    // 0x1410f0873: sub r10, rdi
    r10 = v11374;

    // 0x1410f0880: add rbx, r10
    rbx = v11443;

    // 0x1410f0890: mov rdi, rsi
    rdi = v11471;

    // 0x1410f089d: mov rsi, r12
    rsi = v11287;

    // 0x1410f08a7: mov rcx, rsi
    rcx = v11486;

    // 0x1410f08ae: mov r9, rsi
    r9 = v11486;

    // 0x1410f08d0: lea rax, [r10 + r9]
    rax = v11544;

    // 0x1410f08d4: sub rax, rbx
    rax = v11562;

    // 0x1410f08f3: mov rax, r10
    rax = v11435;

    // 0x1410f08f6: sub rax, rcx
    rax = v11599;

    // 0x1410f0903: add r13, rax
    r13 = v11609;

    // 0x1410f0910: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8855;

    // 0x1410f0917: mov rax, rdx
    rax = v11621;

    // 0x1410f091a: xor rax, r9
    rax = t87;

    // 0x1410f091d: imul rax, r9
    rax = t88;

    // 0x1410f0921: mov rcx, rax
    rcx = v11632;

    // 0x1410f0924: shr rcx, 0x3c
    rcx = t89;

    // 0x1410f0928: mov r14, rax
    r14 = v11632;

    // 0x1410f092b: shr r14, 0x20
    r14 = t90;

    // 0x1410f092f: shr r14, cl
    r14 = t91;

    // 0x1410f0932: xor r14, rax
    r14 = t92;

    // 0x1410f093f: mov rax, rdx
    rax = v11621;

    // 0x1410f0942: mov rdi, rdx
    rdi = v11621;

    // 0x1410f0945: xor rax, rsi
    rax = t93;

    // 0x1410f0948: imul rax, rsi
    rax = t94;

    // 0x1410f094c: mov rcx, rax
    rcx = v11681;

    // 0x1410f094f: shr rcx, 0x3c
    rcx = t95;

    // 0x1410f0953: mov rdx, rax
    rdx = v11681;

    // 0x1410f0956: shr rdx, 0x20
    rdx = t96;

    // 0x1410f095a: shr rdx, cl
    rdx = t97;

    // 0x1410f095d: imul r14, r9
    r14 = t98;

    // 0x1410f0961: xor rdx, rax
    rdx = t99;

    // 0x1410f0964: imul rdx, rsi
    rdx = t100;

    // 0x1410f0968: xor r14, rdx
    r14 = t101;

    // 0x1410f0975: mov rsi, rdi
    rsi = v11672;

    // 0x1410f0978: xor rsi, rax
    rsi = t102;

    // 0x1410f097b: imul rsi, rax
    rsi = t103;

    // 0x1410f097f: mov rcx, rsi
    rcx = v11743;

    // 0x1410f0982: shr rcx, 0x3c
    rcx = t104;

    // 0x1410f0986: mov r9, rsi
    r9 = v11743;

    // 0x1410f0989: shr r9, 0x20
    r9 = t105;

    // 0x1410f098d: shr r9, cl
    r9 = t106;

    // 0x1410f099a: xor rcx, r14
    rcx = t107;

    // 0x1410f099d: xor r9, rsi
    r9 = t108;

    // 0x1410f09a0: imul r9, rax
    r9 = t109;

    // 0x1410f09a4: xor r9, rdx
    r9 = t110;

    // 0x1410f09b1: xor r14, r9
    r14 = t111;

    // 0x1410f09b4: or r14, rcx
    r14 = t112;

    // 0x1410f09c1: mov rsi, rdi
    rsi = v11672;

    // 0x1410f09c4: mov r15, rdi
    r15 = v11672;

    // 0x1410f09c7: xor rsi, rax
    rsi = t113;

    // 0x1410f09ca: imul rsi, rax
    rsi = t114;

    // 0x1410f09ce: mov rcx, rsi
    rcx = v11828;

    // 0x1410f09d1: shr rcx, 0x3c
    rcx = t115;

    // 0x1410f09d5: mov r9, rsi
    r9 = v11828;

    // 0x1410f09d8: shr r9, 0x20
    r9 = t116;

    // 0x1410f09dc: shr r9, cl
    r9 = t117;

    // 0x1410f09df: xor r9, rsi
    r9 = t118;

    // 0x1410f09e2: imul r9, rax
    r9 = t119;

    // 0x1410f09e6: xor r9, rdx
    r9 = t120;

    // 0x1410f09f3: xor rax, r9
    rax = t121;

    // 0x1410f09f6: mov rdi, qword ptr [rbp - 8]
    rdi = v8282;

    // 0x1410f0a0f: or rax, r14
    rax = t122;

    // 0x1410f0a1c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10167;

    // 0x1410f0a2e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10353;

    // 0x1410f0a3d: sete cl
    rcx = t123;

    // 0x1410f0a40: mov r9, rcx
    r9 = v11949;

    // 0x1410f0a4d: mov rsi, r15
    rsi = v11819;

    // 0x1410f0a50: xor rsi, rax
    rsi = t124;

    // 0x1410f0a53: imul rsi, rax
    rsi = t125;

    // 0x1410f0a57: mov rcx, rsi
    rcx = v11964;

    // 0x1410f0a5a: shr rcx, 0x3c
    rcx = t126;

    // 0x1410f0a5e: mov r14, rsi
    r14 = v11964;

    // 0x1410f0a61: shr r14, 0x20
    r14 = t127;

    // 0x1410f0a65: shr r14, cl
    r14 = t128;

    // 0x1410f0a72: mov r15, qword ptr [rbp - 0x68]
    r15 = v10551;

    // 0x1410f0a76: mov r11, qword ptr [rbp - 0x108]
    r11 = v10723;

    // 0x1410f0a81: xor r14, rsi
    r14 = t129;

    // 0x1410f0a84: imul r14, rax
    r14 = t130;

    // 0x1410f0a88: xor r14, rdx
    r14 = t131;

    // 0x1410f0a8f: lea rcx, [r10 + r14]
    rcx = v12021;

    // 0x1410f0a93: sub rcx, rbx
    rcx = v12039;

    // 0x1410f0a96: sub rcx, r8
    rcx = v12041;

    // 0x1410f0a99: sub rcx, r13
    rcx = v12049;

    // 0x1410f0aa6: add rax, rcx
    rax = t132;

    // 0x1410f0aba: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v9152;

    // 0x1410f0ac1: xor rsi, rdx
    rsi = t133;

    // 0x1410f0ac4: imul rsi, rdx
    rsi = t134;

    // 0x1410f0ac8: mov rcx, rsi
    rcx = v12104;

    // 0x1410f0acb: shr rcx, 0x3c
    rcx = t135;

    // 0x1410f0acf: mov r14, rsi
    r14 = v12104;

    // 0x1410f0ad2: shr r14, 0x20
    r14 = t136;

    // 0x1410f0ad6: shr r14, cl
    r14 = t137;

    // 0x1410f0ad9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9468;

    // 0x1410f0ae3: xor r14, rsi
    r14 = t138;

    // 0x1410f0ae6: imul r14, rdx
    r14 = t139;

    // 0x1410f0aea: xor r14, qword ptr [rbp - 0x58]
    r14 = t140;

    // 0x1410f0aee: add r14, r10
    r14 = v12164;

    // 0x1410f0af1: sub r14, rbx
    r14 = v12171;

    // 0x1410f0af4: sub r14, r8
    r14 = v12179;

    // 0x1410f0afb: sub r14, r13
    r14 = v12187;

    // 0x1410f0afe: sub r14, rax
    r14 = v12199;

    // 0x1410f0b0b: add rdx, r14
    rdx = t141;

    // 0x1410f0b0e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v10906;

    // 0x1410f0b15: add rsi, qword ptr [rbp - 0xe0]
    rsi = v8790;

    // 0x1410f0b1c: add rsi, qword ptr [rbp - 0x100]
    rsi = v12227;

    // 0x1410f0b23: add rsi, qword ptr [rbp - 0xf8]
    rsi = v12235;

    // 0x1410f0b2a: add rsi, r13
    rsi = v12243;

    // 0x1410f0b2d: add rsi, rax
    rsi = v12251;

    // 0x1410f0b41: mov r14, qword ptr [rbp - 0x60]
    r14 = v8176;

    // 0x1410f0b4e: mov r10, r12
    r10 = v11930;

    // 0x1410f0b54: add rax, rdx
    rax = v12269;

    // 0x1410f0b5b: mov r11, qword ptr [rbp - 0x30]
    r11 = v8174;

    // 0x1410f0b5f: mov rcx, r11
    rcx = v12328;

    // 0x1410f0b70: mov rax, rcx
    rax = v12332;

    // 0x1410f0b76: mov rsi, rax
    rsi = v12343;

    // 0x1410f0b81: mov r9, qword ptr [rbp - 0x20]
    r9 = v8803;

    // 0x1410f0b85: sub r9, r10
    r9 = v12362;

    // 0x1410f0b88: mov r15, qword ptr [rbp - 0x90]
    r15 = v10215;

    // 0x1410f0b8f: mov rcx, r15
    rcx = v12372;

    // 0x1410f0b92: mov r13, qword ptr [rbp - 0xb0]
    r13 = v11056;

    // 0x1410f0b99: or rcx, r13
    rcx = v12376;

    // 0x1410f0bae: mov rax, r11
    rax = v12328;

    // 0x1410f0bc1: add rax, rsi
    rax = v12348;

    // 0x1410f0bd0: lea rdi, [rax + rsi]
    rdi = v12434;

    // 0x1410f0be1: add rsi, rsi
    rsi = v12440;

    // 0x1410f0be4: mov r11, rdi
    r11 = v12436;

    // 0x1410f0be7: sub rdi, rsi
    rdi = v12436;

    // 0x1410f0bea: mov rsi, rax
    rsi = v12418;

    // 0x1410f0c34: add r10, rcx
    r10 = v12396;

    // 0x1410f0c37: mov r8, rdi
    r8 = v12527;

    // 0x1410f0c3a: sub r8, r10
    r8 = v12609;

    // 0x1410f0c40: mov rbx, qword ptr [rbp - 0x88]
    rbx = v11417;

    // 0x1410f0c4b: add rcx, r8
    rcx = v12629;

    // 0x1410f0c4e: sub r9, rcx
    r9 = v12364;

    // 0x1410f0c51: mov rax, qword ptr [rbp - 0x80]
    rax = v8629;

    // 0x1410f0c59: add rax, qword ptr [rbp - 0x40]
    rax = v8455;

    // 0x1410f0c5d: mov rcx, rax
    rcx = v12658;

    // 0x1410f0c6e: sub rax, r10
    rax = v12670;

    // 0x1410f0c71: mov rsi, r14
    rsi = v12281;

    // 0x1410f0c7c: mov rdx, r12
    rdx = v11930;

    // 0x1410f0c82: sub rax, r8
    rax = v12674;

    // 0x1410f0c85: sub rdx, r10
    rdx = v12703;

    // 0x1410f0c88: sub rdx, r8
    rdx = v12718;

    // 0x1410f0c8b: add r8, r10
    r8 = v12601;

    // 0x1410f0c8e: mov rcx, r9
    rcx = v12641;

    // 0x1410f0c91: mov r10, qword ptr [rbp - 0x28]
    r10 = v11515;

    // 0x1410f0c99: sub rax, rcx
    rax = v12710;

    // 0x1410f0c9c: sub rdx, rcx
    rdx = v12726;

    // 0x1410f0c9f: add r8, rcx
    r8 = v12746;

    // 0x1410f0ca2: mov r9, qword ptr [rbp - 0xa8]
    r9 = v11895;

    // 0x1410f0cad: sub rdx, rax
    rdx = v12758;

    // 0x1410f0cb0: add r8, rax
    r8 = v12776;

    // 0x1410f0cb3: mov r14, qword ptr [rbp - 0x18]
    r14 = v12135;

    // 0x1410f0cb7: or r14, qword ptr [rbp - 0x50]
    r14 = v12075;

    // 0x1410f0cbf: mov r11, r14
    r11 = v12798;

    // 0x1410f0cc2: add r8, rdx
    r8 = v12805;

    // 0x1410f0cdf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8933;

    // 0x1410f0ce3: mov r14, qword ptr [rbp - 0x38]
    r14 = v8816;

    // 0x1410f0ce7: sub r14, rdx
    r14 = t142;

    // 0x1410f0cea: mov rax, qword ptr [rbp - 8]
    rax = v12378;

    // 0x1410f0cf2: xor rcx, qword ptr [rbp - 0xd8]
    rcx = t143;

    // 0x1410f0cf9: sub rcx, rdx
    rcx = t144;

    // 0x1410f0cfc: sub rcx, rax
    rcx = v12863;

    // 0x1410f0cff: mov rsi, rbx
    rsi = v12627;

    // 0x1410f0d06: add rcx, rax
    rcx = v12852;

    // 0x1410f0d09: add rdx, rcx
    rdx = v12838;

    // 0x1410f0d0c: mov rax, r10
    rax = v12744;

    // 0x1410f0d0f: or r10, r9
    r10 = v12774;

    // 0x1410f0d16: mov rbx, r14
    rbx = v12842;

    // 0x1410f0d19: sub rbx, rcx
    rbx = v12921;

    // 0x1410f0d20: add rdx, rbx
    rdx = v12893;

    // 0x1410f0d23: add rbx, rcx
    rbx = v12885;

    // 0x1410f0d31: add rbx, rdx
    rbx = v12935;

    // 0x1410f0d38: mov r14, qword ptr [rbp - 0x10]
    r14 = v8829;

    // 0x1410f0d3c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9825;

    // 0x1410f0d40: sub r14, rcx
    r14 = v12993;

    // 0x1410f0d43: or rsi, r13
    rsi = v12376;

    // 0x1410f0d4a: or rsi, r9
    rsi = v12774;

    // 0x1410f0d4d: or rsi, rax
    rsi = v12901;

    // 0x1410f0d54: or r11, rsi
    r11 = v13030;

    // 0x1410f0d5b: add r14, rcx
    r14 = v12995;

    // 0x1410f0d6a: or r11, rax
    r11 = v13076;

    // 0x1410f0d7b: imul rax, r11
    rax = v13107;

    // 0x1410f0d8c: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v8855;

    // 0x1410f0d94: mov rdx, r12
    rdx = v11930;

    // 0x1410f0dbd: or r9, r11
    r9 = v13165;

    // 0x1410f0e0f: mov rax, qword ptr [rbp - 0xc0]
    rax = v8508;

    // 0x1410f0e16: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12309;

    // 0x1410f0e21: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12974;

    // 0x1410f0e50: or r8, rax
    r8 = v13403;

    // 0x1410f0e53: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12550;

    // 0x1410f0e5e: mov rdi, qword ptr [rbp - 0x130]
    rdi = v8881;

    // 0x1410f0e65: sub rdi, r8
    rdi = v13433;

    // 0x1410f0e68: mov rax, qword ptr [rbp - 8]
    rax = v12378;

    // 0x1410f0e70: mov r10, qword ptr [rbp - 0x60]
    r10 = v8176;

    // 0x1410f0e80: add r8, rax
    r8 = v13445;

    // 0x1410f0e83: sub rdx, r8
    rdx = v13468;

    // 0x1410f0e8e: add rax, rdx
    rax = v13491;

    // 0x1410f0e91: mov r11, rdx
    r11 = v13491;

    // 0x1410f0e94: sub rdi, rax
    rdi = v13435;

    // 0x1410f0e97: mov rcx, r12
    rcx = v11930;

    // 0x1410f0e9a: mov r9, qword ptr [rbp - 0x138]
    r9 = v8842;

    // 0x1410f0ea1: or rcx, r9
    rcx = v13515;

    // 0x1410f0ea4: lea rax, [r12 + r9]
    rax = v13515;

    // 0x1410f0ea8: mov rdx, rax
    rdx = v13524;

    // 0x1410f0eb3: mov rcx, r9
    rcx = v13515;

    // 0x1410f0ec0: and rcx, rbx
    rcx = t145;

    // 0x1410f0ec3: and rdx, rbx
    rdx = t146;

    // 0x1410f0ec6: shr r9, 0x27
    r9 = t147;

    // 0x1410f0ed1: or esi, r9d
    rsi = t148;

    // 0x1410f0ed7: adc r12d, r9d
    r12 = t149;

    // 0x1410f0ee0: sbb r12d, esi
    r12 = t150;

    // 0x1410f0ee3: shl r12, 0x27
    r12 = t151;

    // 0x1410f0ee7: sub rax, r8
    rax = v13599;

    // 0x1410f0eea: add rax, r12
    rax = v13623;

    // 0x1410f0eed: sub rax, r11
    rax = v13638;

    // 0x1410f0ef0: add r11, r8
    r11 = v13475;

    // 0x1410f0ef3: sub rax, rdi
    rax = v13646;

    // 0x1410f0ef6: add r11, rdi
    r11 = v13536;

    // 0x1410f0efe: add r11, rax
    r11 = v13678;

    // 0x1410f0f23: mov rax, qword ptr [rbp - 0x30]
    rax = v8174;

    // 0x1410f0f27: add rax, r14
    rax = v13723;

    // 0x1410f0f2a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13030;

    // 0x1410f0f2e: or rcx, qword ptr [rbp - 0x90]
    rcx = v10215;

    // 0x1410f0f47: mov r8, qword ptr [rbp - 0xc8]
    r8 = v9152;

    // 0x1410f0f4e: mov rsi, r8
    rsi = v13767;

    // 0x1410f0f51: xor rsi, rax
    rsi = t152;

    // 0x1410f0f54: imul rsi, rax
    rsi = t153;

    // 0x1410f0f58: mov rcx, rsi
    rcx = v13778;

    // 0x1410f0f5b: shr rcx, 0x3c
    rcx = t154;

    // 0x1410f0f5f: mov rdx, rsi
    rdx = v13778;

    // 0x1410f0f62: shr rdx, 0x20
    rdx = t155;

    // 0x1410f0f66: shr rdx, cl
    rdx = t156;

    // 0x1410f0f69: xor rdx, rsi
    rdx = t157;

    // 0x1410f0f76: xor r8, rsi
    r8 = t158;

    // 0x1410f0f79: imul r8, rsi
    r8 = t159;

    // 0x1410f0f7d: mov rcx, r8
    rcx = v13823;

    // 0x1410f0f80: shr rcx, 0x3c
    rcx = t160;

    // 0x1410f0f84: mov rdi, r8
    rdi = v13823;

    // 0x1410f0f87: shr rdi, 0x20
    rdi = t161;

    // 0x1410f0f8b: shr rdi, cl
    rdi = t162;

    // 0x1410f0f8e: imul rdx, rax
    rdx = t163;

    // 0x1410f0f92: xor rdi, r8
    rdi = t164;

    // 0x1410f0f95: imul rdi, rsi
    rdi = t165;

    // 0x1410f0f99: xor rdi, rdx
    rdi = t166;

    // 0x1410f0fa6: xor rax, rdi
    rax = t167;

    // 0x1410f0fb3: add rbx, rax
    rbx = t168;

    // 0x1410f0fc0: xor rax, rdi
    rax = t169;

    // 0x1410f0fd0: add r15, rax
    r15 = t170;

    // 0x1410f0fd3: adc r9d, -1
    r9 = t171;

    // 0x1410f0fd7: mov r10, r15
    r10 = v13911;

    // 0x1410f0fdf: and r10, rdx
    r10 = t172;

    // 0x1410f0fe2: mov rax, r15
    rax = v13911;

    // 0x1410f0fe5: shr rax, 0x1a
    rax = t173;

    // 0x1410f0fe9: and rax, rdx
    rax = t174;

    // 0x1410f0fec: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8546;

    // 0x1410f0ffe: mov r13, r10
    r13 = v13932;

    // 0x1410f1001: mov r8, qword ptr [rbp - 0x148]
    r8 = v8312;

    // 0x1410f100c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v8326;

    // 0x1410f101e: mov rsi, rax
    rsi = v13990;

    // 0x1410f1025: add rsi, r10
    rsi = v13976;

    // 0x1410f1028: mov r12, r13
    r12 = v13982;

    // 0x1410f102f: add r12, rsi
    r12 = v14003;

    // 0x1410f1046: lea rdx, [r12 + rbx]
    rdx = v13885;

    // 0x1410f104d: add r12, r12
    r12 = v14057;

    // 0x1410f1050: mov r11, rdx
    r11 = v14055;

    // 0x1410f1053: sub rdx, r12
    rdx = v14055;

    // 0x1410f1056: shl r9d, 0xc
    r9 = t175;

    // 0x1410f105a: shr r15, 0x34
    r15 = t176;

    // 0x1410f105e: or r15d, r9d
    r15 = t177;

    // 0x1410f1086: mov rdi, qword ptr [rbp - 0x30]
    rdi = v14020;

    // 0x1410f108d: and r11, r13
    r11 = t178;

    // 0x1410f1090: mov r15, rbx
    r15 = v13885;

    // 0x1410f1093: shr r15, 0x27
    r15 = t179;

    // 0x1410f1097: mov r9, rcx
    r9 = v14037;

    // 0x1410f10bc: shr rbx, 0x26
    rbx = t180;

    // 0x1410f10c8: adc r9d, r15d
    r9 = t181;

    // 0x1410f10cb: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8508;

    // 0x1410f10d2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13682;

    // 0x1410f10dd: add r9d, eax
    r9 = t181;

    // 0x1410f10e0: and rdx, r13
    rdx = t182;

    // 0x1410f10e6: sbb r9d, ecx
    r9 = t181;

    // 0x1410f10e9: mov rax, qword ptr [rbp - 0x10]
    rax = v13750;

    // 0x1410f10ed: sub r14, rax
    r14 = v13723;

    // 0x1410f10f0: add r14, rdx
    r14 = t183;

    // 0x1410f10f3: shl r9, 0x27
    r9 = t184;

    // 0x1410f10f7: add r14, r9
    r14 = t185;

    // 0x1410f10fa: add rax, qword ptr [rbp - 0x38]
    rax = v13703;

    // 0x1410f10fe: mov rcx, rax
    rcx = v14364;

    // 0x1410f110e: mov r11, qword ptr [rbp - 0x40]
    r11 = v12809;

    // 0x1410f1116: add rax, r14
    rax = v14376;

    // 0x1410f1119: mov r13, rsi
    r13 = v14285;

    // 0x1410f112d: imul rax, qword ptr [rbp - 0x68]
    rax = v14411;

    // 0x1410f113f: imul rcx, qword ptr [rbp - 0x150]
    rcx = v8894;

    // 0x1410f115c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v8907;

    // 0x1410f1163: imul rdx, r8
    rdx = t186;

    // 0x1410f1167: mov rdi, qword ptr [rbp - 0x80]
    rdi = v13005;

    // 0x1410f116b: or rdi, qword ptr [rbp - 0x28]
    rdi = v11515;

    // 0x1410f116f: mov r10, qword ptr [rbp - 0x78]
    r10 = v13076;

    // 0x1410f1173: or rdi, r10
    rdi = v14461;

    // 0x1410f1176: imul rdi, r8
    rdi = v14446;

    // 0x1410f1184: mov rax, rdi
    rax = v14470;

    // 0x1410f1187: mov r9, rdi
    r9 = v14470;

    // 0x1410f118a: imul rax, rsi
    rax = t187;

    // 0x1410f118e: add rax, rdx
    rax = t188;

    // 0x1410f1195: imul rdx, r8
    rdx = t189;

    // 0x1410f11a3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v8176;

    // 0x1410f11aa: add rdi, rdx
    rdi = t190;

    // 0x1410f11ad: imul r9, rcx
    r9 = t191;

    // 0x1410f11bb: add rcx, rdi
    rcx = t192;

    // 0x1410f11be: mov rdx, r8
    rdx = v14446;

    // 0x1410f11c1: imul rdx, rsi
    rdx = t193;

    // 0x1410f11c5: add rcx, r9
    rcx = t194;

    // 0x1410f11c8: add rdx, r9
    rdx = t195;

    // 0x1410f11cb: mov r15, qword ptr [rbp - 0xa8]
    r15 = v11895;

    // 0x1410f11d6: add rax, rcx
    rax = v14484;

    // 0x1410f11d9: sub rdx, rcx
    rdx = v14545;

    // 0x1410f11dc: mov r14, r11
    r14 = v14384;

    // 0x1410f11e3: add rdx, rax
    rdx = v14559;

    // 0x1410f11ed: mov rax, qword ptr [rbp - 0x168]
    rax = v8920;

    // 0x1410f11f4: mov rcx, qword ptr [rbp - 0x160]
    rcx = v8986;

    // 0x1410f11fb: sub rcx, rax
    rcx = t196;

    // 0x1410f1202: add rcx, rax
    rcx = v14600;

    // 0x1410f121a: mov r8, qword ptr [rbp - 0x158]
    r8 = v8946;

    // 0x1410f1221: imul rsi, r8
    rsi = t197;

    // 0x1410f1225: mov r9, qword ptr [rbp - 0xb0]
    r9 = v11056;

    // 0x1410f122c: mov rdi, r10
    rdi = v14461;

    // 0x1410f122f: or rdi, r9
    rdi = v14647;

    // 0x1410f1232: imul rdi, r8
    rdi = v14639;

    // 0x1410f1240: mov rax, rdi
    rax = v14656;

    // 0x1410f1243: mov r12, rdi
    r12 = v14656;

    // 0x1410f1246: imul rax, rcx
    rax = t198;

    // 0x1410f124a: add rax, rsi
    rax = t199;

    // 0x1410f125a: imul r12, rdx
    r12 = t200;

    // 0x1410f1276: imul rdx, r8
    rdx = t201;

    // 0x1410f127a: add rdx, rsi
    rdx = t202;

    // 0x1410f127d: mov rdi, qword ptr [rbp - 0x170]
    rdi = v8948;

    // 0x1410f1284: mov r11, qword ptr [rbp - 0x118]
    r11 = v11936;

    // 0x1410f128b: sub rdi, r11
    rdi = v14723;

    // 0x1410f128e: mov r10, qword ptr [rbp - 8]
    r10 = v12378;

    // 0x1410f1296: sub rsi, r11
    rsi = v14701;

    // 0x1410f1299: sub rsi, r10
    rsi = v14741;

    // 0x1410f129c: mov rbx, r10
    rbx = v14737;

    // 0x1410f129f: mov r10, qword ptr [rbp - 0x88]
    r10 = v11417;

    // 0x1410f12aa: add rsi, rbx
    rsi = v14757;

    // 0x1410f12ad: add r11, rsi
    r11 = v14765;

    // 0x1410f12b0: sub rdi, rsi
    rdi = v14727;

    // 0x1410f12b3: mov rbx, qword ptr [rbp - 0x48]
    rbx = v12903;

    // 0x1410f12bb: add r11, rdi
    r11 = v14791;

    // 0x1410f12be: add rdi, rsi
    rdi = v14765;

    // 0x1410f12c8: mov rsi, r14
    rsi = v14575;

    // 0x1410f12cb: or rsi, rbx
    rsi = v14789;

    // 0x1410f12ce: imul r8, rcx
    r8 = t203;

    // 0x1410f12d2: add rdx, r12
    rdx = t204;

    // 0x1410f12d5: add r8, r12
    r8 = t205;

    // 0x1410f12dc: add rax, rdx
    rax = v14670;

    // 0x1410f12df: sub r8, rdx
    r8 = v14844;

    // 0x1410f12e6: add r8, rax
    r8 = v14856;

    // 0x1410f12f0: add rdi, r11
    rdi = v14795;

    // 0x1410f130b: mov rsi, r9
    rsi = v14645;

    // 0x1410f1312: mov rdx, qword ptr [rbp - 0x120]
    rdx = v11544;

    // 0x1410f1319: sub rdx, rax
    rdx = v14930;

    // 0x1410f1329: mov rbx, qword ptr [rbp - 0x28]
    rbx = v11515;

    // 0x1410f1331: add rcx, rax
    rcx = v14926;

    // 0x1410f133e: sub rax, rcx
    rax = v14964;

    // 0x1410f1345: mov rdx, qword ptr [rbp - 0x70]
    rdx = v12021;

    // 0x1410f1349: sub rdx, rcx
    rdx = v14978;

    // 0x1410f134c: sub rdx, rax
    rdx = v14980;

    // 0x1410f134f: mov rdi, rdx
    rdi = v14988;

    // 0x1410f135c: add rdx, rdi
    rdx = t206;

    // 0x1410f135f: add rcx, qword ptr [rbp - 0xe0]
    rcx = v8790;

    // 0x1410f1366: add rcx, rax
    rcx = v15008;

    // 0x1410f1376: mov r9, qword ptr [rbp - 0x50]
    r9 = v12075;

    // 0x1410f137e: add rax, rdx
    rax = v15026;

    // 0x1410f139a: mov rax, qword ptr [rbp - 0x90]
    rax = v10215;

    // 0x1410f13af: add rcx, r8
    rcx = v15077;

    // 0x1410f13b6: sub r8, rcx
    r8 = v15073;

    // 0x1410f13c3: add rdx, r8
    rdx = v15099;

    // 0x1410f13d8: sub r8, rdx
    r8 = v15091;

    // 0x1410f13db: add rsi, r8
    rsi = v15113;

    // 0x1410f13e2: sub r8, rsi
    r8 = v15119;

    // 0x1410f13e5: mov r10, rsi
    r10 = v15135;

    // 0x1410f13f2: add rsi, r8
    rsi = v15149;

    // 0x1410f13f9: sub r8, rsi
    r8 = v15139;

    // 0x1410f1406: add rdi, r8
    rdi = v15171;

    // 0x1410f140d: sub r8, rdi
    r8 = v15163;

    // 0x1410f1410: mov r9, r8
    r9 = v15185;

    // 0x1410f141d: add r8, r9
    r8 = v15195;

    // 0x1410f1425: add rax, qword ptr [rbp - 0xd0]
    rax = v8868;

    // 0x1410f142c: add rax, rcx
    rax = v15209;

    // 0x1410f142f: add rax, rdx
    rax = v15217;

    // 0x1410f1432: add rax, r10
    rax = v15225;

    // 0x1410f1435: add rax, rsi
    rax = v15233;

    // 0x1410f1438: add rax, rdi
    rax = v15241;

    // 0x1410f143b: add rax, r8
    rax = v15249;

    // 0x1410f144f: mov r12, r13
    r12 = v14398;

    // 0x1410f1459: pop rbp
    rbp = v8134;

    // 0x14044c8c9: mov rsp, r12
    rsp = v15283;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12811;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13341;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13059;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13123;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14287;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14390;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14427;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14581;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v14616;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14876;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14895;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v15317;

    // 0x14014ff7b: mov rax, rcx
    rax = v15311;

    // 0x14014ff88: mov r10, rsi
    r10 = v15445;

    // 0x14014ff8b: imul r10, r8
    r10 = t207;

    // 0x14014ff8f: mov rbx, r10
    rbx = v15453;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t208;

    // 0x14014ff96: mov rcx, r10
    rcx = v15453;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t209;

    // 0x14014ff9d: shr rbx, cl
    rbx = t210;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v15367;

    // 0x14014ffa3: xor rbx, r10
    rbx = t211;

    // 0x14014ffa6: imul rbx, r8
    rbx = t212;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t213;

    // 0x14014ffb1: or rax, r9
    rax = v15341;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t214;

    // 0x14014ffc9: neg rcx
    rcx = t215;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t216;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t217;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t218;

    // 0x14014fff8: imul rdx, rbx
    rdx = t219;

    // 0x140150003: sub r9, rdx
    r9 = t220;

    // 0x140150006: mov rdx, rax
    rdx = v15509;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t221;
    *(uint8_t*)0x7fff001fee4e = t222;
    *(uint8_t*)0x7fff001fee4d = t223;
    *(uint8_t*)0x7fff001fee4c = t224;
    *(uint8_t*)0x7fff001fee4b = t225;
    *(uint8_t*)0x7fff001fee4a = t226;
    *(uint8_t*)0x7fff001fee49 = t227;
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
    *(uint8_t*)0x7fff001fee77 = t228;
    *(uint8_t*)0x7fff001fee76 = t229;
    *(uint8_t*)0x7fff001fee75 = t230;
    *(uint8_t*)0x7fff001fee74 = t231;
    *(uint8_t*)0x7fff001fee73 = t232;
    *(uint8_t*)0x7fff001fee72 = t233;
    *(uint8_t*)0x7fff001fee71 = t234;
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
    *(uint8_t*)0x7fff001fee97 = t235;
    *(uint8_t*)0x7fff001fee96 = t236;
    *(uint8_t*)0x7fff001fee95 = t237;
    *(uint8_t*)0x7fff001fee94 = t238;
    *(uint8_t*)0x7fff001fee93 = t239;
    *(uint8_t*)0x7fff001fee92 = t240;
    *(uint8_t*)0x7fff001fee91 = t241;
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
    *(uint8_t*)0x7fff001feecf = t242;
    *(uint8_t*)0x7fff001feece = t243;
    *(uint8_t*)0x7fff001feecd = t244;
    *(uint8_t*)0x7fff001feecc = t245;
    *(uint8_t*)0x7fff001feecb = t246;
    *(uint8_t*)0x7fff001feeca = t247;
    *(uint8_t*)0x7fff001feec9 = t248;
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
    *(uint8_t*)0x7fff001fee27 = t249;
    *(uint8_t*)0x7fff001fee26 = t250;
    *(uint8_t*)0x7fff001fee25 = t251;
    *(uint8_t*)0x7fff001fee24 = t252;
    *(uint8_t*)0x7fff001fee23 = t253;
    *(uint8_t*)0x7fff001fee22 = t254;
    *(uint8_t*)0x7fff001fee21 = t255;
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
    *(uint8_t*)0x7fff001fef2f = t256;
    *(uint8_t*)0x7fff001fef2e = t257;
    *(uint8_t*)0x7fff001fef2d = t258;
    *(uint8_t*)0x7fff001fef2c = t259;
    *(uint8_t*)0x7fff001fef2b = t260;
    *(uint8_t*)0x7fff001fef2a = t261;
    *(uint8_t*)0x7fff001fef29 = t262;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t263;
    *(uint8_t*)0x7fff001fef3e = t264;
    *(uint8_t*)0x7fff001fef3d = t265;
    *(uint8_t*)0x7fff001fef3c = t266;
    *(uint8_t*)0x7fff001fef3b = t267;
    *(uint8_t*)0x7fff001fef3a = t268;
    *(uint8_t*)0x7fff001fef39 = t269;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t270;
    *(uint8_t*)0x7fff001fef46 = t271;
    *(uint8_t*)0x7fff001fef45 = t272;
    *(uint8_t*)0x7fff001fef44 = t273;
    *(uint8_t*)0x7fff001fef43 = t274;
    *(uint8_t*)0x7fff001fef42 = t275;
    *(uint8_t*)0x7fff001fef41 = t276;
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
    *(uint8_t*)0x7fff001fef67 = t277;
    *(uint8_t*)0x7fff001fef66 = t278;
    *(uint8_t*)0x7fff001fef65 = t279;
    *(uint8_t*)0x7fff001fef64 = t280;
    *(uint8_t*)0x7fff001fef63 = t281;
    *(uint8_t*)0x7fff001fef62 = t282;
    *(uint8_t*)0x7fff001fef61 = t283;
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
    *(uint8_t*)0x7fff001fef97 = t284;
    *(uint8_t*)0x7fff001fef96 = t285;
    *(uint8_t*)0x7fff001fef95 = t286;
    *(uint8_t*)0x7fff001fef94 = t287;
    *(uint8_t*)0x7fff001fef93 = t288;
    *(uint8_t*)0x7fff001fef92 = t289;
    *(uint8_t*)0x7fff001fef91 = t290;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t291;
    *(uint8_t*)0x7fff001fef9e = t292;
    *(uint8_t*)0x7fff001fef9d = t293;
    *(uint8_t*)0x7fff001fef9c = t294;
    *(uint8_t*)0x7fff001fef9b = t295;
    *(uint8_t*)0x7fff001fef9a = t296;
    *(uint8_t*)0x7fff001fef99 = t297;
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
    *(uint8_t*)0x7fff001fefb7 = t298;
    *(uint8_t*)0x7fff001fefb6 = t299;
    *(uint8_t*)0x7fff001fefb5 = t300;
    *(uint8_t*)0x7fff001fefb4 = t301;
    *(uint8_t*)0x7fff001fefb3 = t302;
    *(uint8_t*)0x7fff001fefb2 = t303;
    *(uint8_t*)0x7fff001fefb1 = t304;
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

    // 0x1403d08b9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420b27e7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420b27f8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bdeae0: push rbp
    *(uint8_t*)0x7fff001fee37 = t277;
    *(uint8_t*)0x7fff001fee36 = t278;
    *(uint8_t*)0x7fff001fee35 = t279;
    *(uint8_t*)0x7fff001fee34 = t280;
    *(uint8_t*)0x7fff001fee33 = t281;
    *(uint8_t*)0x7fff001fee32 = t282;
    *(uint8_t*)0x7fff001fee31 = t283;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bdeafb: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x141bdeb0d: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x141bdeba9: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2892;

    // 0x141bdebce: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3012;

    // 0x141bdebec: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v2948;

    // 0x141bdec3e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bdec5e: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x1342ed9277c4e48f;

    // 0x141bdec71: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x1342ed9277c4e490;

    // 0x141bdecc6: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3306;

    // 0x141bdecf9: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x141bded07: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v3399;

    // 0x141bded3c: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3217;

    // 0x141bded4e: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3173;

    // 0x141bded52: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3228;

    // 0x141bded6c: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3562;

    // 0x141bded7d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3583;

    // 0x141bded91: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3611;

    // 0x141bdee56: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v3772;

    // 0x141bdee77: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v3863;

    // 0x141bdee8b: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3883;

    // 0x141bdeeda: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3968;

    // 0x141bdeee5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t305;
    *(uint8_t*)0x7fff001fedbe = t306;
    *(uint8_t*)0x7fff001fedbd = t307;
    *(uint8_t*)0x7fff001fedbc = t308;
    *(uint8_t*)0x7fff001fedbb = t309;
    *(uint8_t*)0x7fff001fedba = t310;
    *(uint8_t*)0x7fff001fedb9 = t311;
    *(uint64_t*)0x7fff001fedb8 = v3981;

    // 0x141bdeeed: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t312;
    *(uint8_t*)0x7fff001fedfe = t313;
    *(uint8_t*)0x7fff001fedfd = t314;
    *(uint8_t*)0x7fff001fedfc = t315;
    *(uint8_t*)0x7fff001fedfb = t316;
    *(uint8_t*)0x7fff001fedfa = t317;
    *(uint8_t*)0x7fff001fedf9 = t318;
    *(uint64_t*)0x7fff001fedf8 = v3994;

    // 0x141bdeef5: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4007;

    // 0x141bdef03: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t319;
    *(uint8_t*)0x7fff001fed16 = t320;
    *(uint8_t*)0x7fff001fed15 = t321;
    *(uint8_t*)0x7fff001fed14 = t322;
    *(uint8_t*)0x7fff001fed13 = t323;
    *(uint8_t*)0x7fff001fed12 = t324;
    *(uint8_t*)0x7fff001fed11 = t325;
    *(uint64_t*)0x7fff001fed10 = v4020;

    // 0x141bdef11: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t326;
    *(uint8_t*)0x7fff001fedb6 = t327;
    *(uint8_t*)0x7fff001fedb5 = t328;
    *(uint8_t*)0x7fff001fedb4 = t329;
    *(uint8_t*)0x7fff001fedb3 = t330;
    *(uint8_t*)0x7fff001fedb2 = t331;
    *(uint8_t*)0x7fff001fedb1 = t332;
    *(uint64_t*)0x7fff001fedb0 = v4033;

    // 0x141bdef1c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t333;
    *(uint8_t*)0x7fff001fed0e = t334;
    *(uint8_t*)0x7fff001fed0d = t335;
    *(uint8_t*)0x7fff001fed0c = t336;
    *(uint8_t*)0x7fff001fed0b = t337;
    *(uint8_t*)0x7fff001fed0a = t338;
    *(uint8_t*)0x7fff001fed09 = t339;
    *(uint64_t*)0x7fff001fed08 = v4046;

    // 0x141bdef2a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t340;
    *(uint8_t*)0x7fff001fed2e = t341;
    *(uint8_t*)0x7fff001fed2d = t342;
    *(uint8_t*)0x7fff001fed2c = t343;
    *(uint8_t*)0x7fff001fed2b = t344;
    *(uint8_t*)0x7fff001fed2a = t345;
    *(uint8_t*)0x7fff001fed29 = t346;
    *(uint64_t*)0x7fff001fed28 = v4059;

    // 0x141bdef38: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t347;
    *(uint8_t*)0x7fff001fed86 = t348;
    *(uint8_t*)0x7fff001fed85 = t349;
    *(uint8_t*)0x7fff001fed84 = t350;
    *(uint8_t*)0x7fff001fed83 = t351;
    *(uint8_t*)0x7fff001fed82 = t352;
    *(uint8_t*)0x7fff001fed81 = t353;
    *(uint64_t*)0x7fff001fed80 = v4072;

    // 0x141bdef46: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t354;
    *(uint8_t*)0x7fff001fed06 = t355;
    *(uint8_t*)0x7fff001fed05 = t356;
    *(uint8_t*)0x7fff001fed04 = t357;
    *(uint8_t*)0x7fff001fed03 = t358;
    *(uint8_t*)0x7fff001fed02 = t359;
    *(uint8_t*)0x7fff001fed01 = t360;
    *(uint64_t*)0x7fff001fed00 = v4085;

    // 0x141bdef5b: movups xmmword ptr [rcx + rdi], xmm0
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x141bdef73: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bdef81: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4153;

    // 0x141bdefc0: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v3639;

    // 0x141bdefc7: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa59e836181db2de7;

    // 0x141bdefda: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa59e836181db2de8;

    // 0x141bdefe0: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4275;

    // 0x141bdf0af: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v4430;

    // 0x141bdf105: mov qword ptr [rcx + r11], r15
    *(uint64_t*)0x7fff001fece0 = v4581;

    // 0x141bdf11d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bdf12e: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4626;

    // 0x141bdf147: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4643;

    // 0x141bdf15f: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4660;

    // 0x141bdf19e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4768;

    // 0x141bdf2f4: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v5143;

    // 0x141bdf335: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v5217;

    // 0x141bdf382: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5308;

    // 0x141bdf3c5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xb;
    *(uint8_t*)0x7fff001fed4e = 0x2e;
    *(uint8_t*)0x7fff001fed4d = 0x5b;
    *(uint8_t*)0x7fff001fed4c = 0xea;
    *(uint8_t*)0x7fff001fed4b = 0xa1;
    *(uint8_t*)0x7fff001fed4a = 0x19;
    *(uint8_t*)0x7fff001fed49 = 0xd2;
    *(uint64_t*)0x7fff001fed48 = v5388;

    // 0x141bdf423: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v5503;

    // 0x141bdf46c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5573;

    // 0x141bdf47a: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v5602;

    // 0x141bdf503: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5654;

    // 0x141bdf593: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5939;

    // 0x141bdf5bb: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v5989;

    // 0x141bdf5f5: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6060;

    // 0x141bdf63f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6152;

    // 0x141bdf6df: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6339;

    // 0x141bdf724: mov qword ptr [rcx + r12], r13
    *(uint64_t*)0x7fff001fecf0 = v6407;

    // 0x141bdf742: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x891d2beb32d2add6;

    // 0x141bdf843: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v6773;

    // 0x141bdf867: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6814;

    // 0x141bdf8e8: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t361;
    *(uint8_t*)0x7fff001fedfe = t362;
    *(uint8_t*)0x7fff001fedfd = t363;
    *(uint8_t*)0x7fff001fedfc = t364;
    *(uint8_t*)0x7fff001fedfb = t365;
    *(uint8_t*)0x7fff001fedfa = t366;
    *(uint8_t*)0x7fff001fedf9 = t367;
    *(uint64_t*)0x7fff001fedf8 = v7021;

    // 0x141bdf8fc: mov qword ptr [rcx], r15
    *(uint64_t*)0x7fff001fee40 = v6781;

    // 0x141bdf8ff: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t368;
    *(uint8_t*)0x7fff001fee4e = t369;
    *(uint8_t*)0x7fff001fee4d = t370;
    *(uint8_t*)0x7fff001fee4c = t371;
    *(uint8_t*)0x7fff001fee4b = t372;
    *(uint8_t*)0x7fff001fee4a = t373;
    *(uint8_t*)0x7fff001fee49 = t374;
    *(uint64_t*)0x7fff001fee48 = v7002;

    // 0x141bdf949: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7134;

    // 0x141bdf961: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v7179;

    // 0x141bdf9a2: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v7248;

    // 0x141bdf9ba: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v7281;

    // 0x141bdfa04: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v7364;

    // 0x141bdfa0c: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v7379;

    // 0x141bdfa67: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t375;
    *(uint8_t*)0x7fff001fee76 = t376;
    *(uint8_t*)0x7fff001fee75 = t377;
    *(uint8_t*)0x7fff001fee74 = t378;
    *(uint8_t*)0x7fff001fee73 = t379;
    *(uint8_t*)0x7fff001fee72 = t380;
    *(uint8_t*)0x7fff001fee71 = t381;
    *(uint64_t*)0x7fff001fee70 = v7492;

    // 0x141bdfaa3: mov qword ptr [r8 + 0x48], rbx
    *(uint64_t*)0x7fff001fee88 = v7569;

    // 0x141bdfb1c: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t382;
    *(uint8_t*)0x7fff001fef2e = t383;
    *(uint8_t*)0x7fff001fef2d = t384;
    *(uint8_t*)0x7fff001fef2c = t385;
    *(uint8_t*)0x7fff001fef2b = t386;
    *(uint8_t*)0x7fff001fef2a = t387;
    *(uint8_t*)0x7fff001fef29 = t388;
    *(uint64_t*)0x7fff001fef28 = v7727;

    // 0x141bdfb5f: mov qword ptr [r8 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v7789;

    // 0x141bdfbb0: mov qword ptr [r8 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t389;
    *(uint8_t*)0x7fff001fef46 = t390;
    *(uint8_t*)0x7fff001fef45 = t391;
    *(uint8_t*)0x7fff001fef44 = t392;
    *(uint8_t*)0x7fff001fef43 = t393;
    *(uint8_t*)0x7fff001fef42 = t394;
    *(uint8_t*)0x7fff001fef41 = t395;
    *(uint64_t*)0x7fff001fef40 = v7886;

    // 0x141bdfbee: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
    *(uint64_t*)0x7fff001fefb0 = v7980;

    // 0x141bdfc15: mov qword ptr [r8 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8033;

    // 0x1410efdea: push rbp
    *(uint8_t*)0x7fff001fee37 = t403;
    *(uint8_t*)0x7fff001fee36 = t404;
    *(uint8_t*)0x7fff001fee35 = t405;
    *(uint8_t*)0x7fff001fee34 = t406;
    *(uint8_t*)0x7fff001fee33 = t407;
    *(uint8_t*)0x7fff001fee32 = t408;
    *(uint8_t*)0x7fff001fee31 = t409;
    *(uint64_t*)0x7fff001fee30 = v8134;

    // 0x1410efdfd: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v8161;

    // 0x1410efe2d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x97d8efd617e51b7e;

    // 0x1410efe30: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x17;
    *(uint8_t*)0x7fff001fedd6 = 0xe2;
    *(uint8_t*)0x7fff001fedd5 = 0x38;
    *(uint8_t*)0x7fff001fedd4 = 0xcf;
    *(uint8_t*)0x7fff001fedd3 = 0x5f;
    *(uint8_t*)0x7fff001fedd2 = 0x72;
    *(uint8_t*)0x7fff001fedd1 = 0x64;
    *(uint64_t*)0x7fff001fedd0 = v8176;

    // 0x1410efe37: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8215;

    // 0x1410efe3e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v8228;

    // 0x1410efe6a: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x6e9770026e995df6;

    // 0x1410efe70: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8282;

    // 0x1410efe7c: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v8174;

    // 0x1410efe97: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8326;

    // 0x1410efebd: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8312;

    // 0x1410eff16: cmp rsi, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410eff44: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v8546;

    // 0x1410eff58: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8455;

    // 0x1410eff65: cmp r10, r9
    *(bytes<0>*)<sym> = v8372;

    // 0x1410eff6b: cmp rax, r9
    *(bytes<0>*)<sym> = v8455;

    // 0x1410eff78: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v8629;

    // 0x1410eff92: cmp rbx, 0x7a982c1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410effc0: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v8508;

    // 0x1410effcb: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x1b;
    *(uint8_t*)0x7fff001fed56 = 0xa1;
    *(uint8_t*)0x7fff001fed55 = 0xa7;
    *(uint8_t*)0x7fff001fed54 = 0x9d;
    *(uint8_t*)0x7fff001fed53 = 0x29;
    *(uint8_t*)0x7fff001fed52 = 0x74;
    *(uint8_t*)0x7fff001fed51 = 0xb7;
    *(uint64_t*)0x7fff001fed50 = v8790;

    // 0x1410effd6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t410;
    *(uint8_t*)0x7fff001fee16 = t411;
    *(uint8_t*)0x7fff001fee15 = t412;
    *(uint8_t*)0x7fff001fee14 = t413;
    *(uint8_t*)0x7fff001fee13 = t414;
    *(uint8_t*)0x7fff001fee12 = t415;
    *(uint8_t*)0x7fff001fee11 = t416;
    *(uint64_t*)0x7fff001fee10 = v8803;

    // 0x1410effde: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t417;
    *(uint8_t*)0x7fff001fedfe = t418;
    *(uint8_t*)0x7fff001fedfd = t419;
    *(uint8_t*)0x7fff001fedfc = t420;
    *(uint8_t*)0x7fff001fedfb = t421;
    *(uint8_t*)0x7fff001fedfa = t422;
    *(uint8_t*)0x7fff001fedf9 = t423;
    *(uint64_t*)0x7fff001fedf8 = v8816;

    // 0x1410effe6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8829;

    // 0x1410effee: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t424;
    *(uint8_t*)0x7fff001fecfe = t425;
    *(uint8_t*)0x7fff001fecfd = t426;
    *(uint8_t*)0x7fff001fecfc = t427;
    *(uint8_t*)0x7fff001fecfb = t428;
    *(uint8_t*)0x7fff001fecfa = t429;
    *(uint8_t*)0x7fff001fecf9 = t430;
    *(uint64_t*)0x7fff001fecf8 = v8842;

    // 0x1410efffc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t431;
    *(uint8_t*)0x7fff001fed7e = t432;
    *(uint8_t*)0x7fff001fed7d = t433;
    *(uint8_t*)0x7fff001fed7c = t434;
    *(uint8_t*)0x7fff001fed7b = t435;
    *(uint8_t*)0x7fff001fed7a = t436;
    *(uint8_t*)0x7fff001fed79 = t437;
    *(uint64_t*)0x7fff001fed78 = v8855;

    // 0x1410f000a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v8868;

    // 0x1410f0018: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t438;
    *(uint8_t*)0x7fff001fed06 = t439;
    *(uint8_t*)0x7fff001fed05 = t440;
    *(uint8_t*)0x7fff001fed04 = t441;
    *(uint8_t*)0x7fff001fed03 = t442;
    *(uint8_t*)0x7fff001fed02 = t443;
    *(uint8_t*)0x7fff001fed01 = t444;
    *(uint64_t*)0x7fff001fed00 = v8881;

    // 0x1410f0026: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t445;
    *(uint8_t*)0x7fff001fece6 = t446;
    *(uint8_t*)0x7fff001fece5 = t447;
    *(uint8_t*)0x7fff001fece4 = t448;
    *(uint8_t*)0x7fff001fece3 = t449;
    *(uint8_t*)0x7fff001fece2 = t450;
    *(uint8_t*)0x7fff001fece1 = t451;
    *(uint64_t*)0x7fff001fece0 = v8894;

    // 0x1410f0034: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t452;
    *(uint8_t*)0x7fff001fed5e = t453;
    *(uint8_t*)0x7fff001fed5d = t454;
    *(uint8_t*)0x7fff001fed5c = t455;
    *(uint8_t*)0x7fff001fed5b = t456;
    *(uint8_t*)0x7fff001fed5a = t457;
    *(uint8_t*)0x7fff001fed59 = t458;
    *(uint64_t*)0x7fff001fed58 = v8907;

    // 0x1410f0042: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t459;
    *(uint8_t*)0x7fff001fecce = t460;
    *(uint8_t*)0x7fff001feccd = t461;
    *(uint8_t*)0x7fff001feccc = t462;
    *(uint8_t*)0x7fff001feccb = t463;
    *(uint8_t*)0x7fff001fecca = t464;
    *(uint8_t*)0x7fff001fecc9 = t465;
    *(uint64_t*)0x7fff001fecc8 = v8920;

    // 0x1410f0050: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t466;
    *(uint8_t*)0x7fff001fedee = t467;
    *(uint8_t*)0x7fff001feded = t468;
    *(uint8_t*)0x7fff001fedec = t469;
    *(uint8_t*)0x7fff001fedeb = t470;
    *(uint8_t*)0x7fff001fedea = t471;
    *(uint8_t*)0x7fff001fede9 = t472;
    *(uint64_t*)0x7fff001fede8 = v8933;

    // 0x1410f0062: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t473;
    *(uint8_t*)0x7fff001fecc6 = t474;
    *(uint8_t*)0x7fff001fecc5 = t475;
    *(uint8_t*)0x7fff001fecc4 = t476;
    *(uint8_t*)0x7fff001fecc3 = t477;
    *(uint8_t*)0x7fff001fecc2 = t478;
    *(uint8_t*)0x7fff001fecc1 = t479;
    *(uint64_t*)0x7fff001fecc0 = v8948;

    // 0x1410f009c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xab;
    *(uint8_t*)0x7fff001fecd6 = 0xcf;
    *(uint8_t*)0x7fff001fecd5 = 0x88;
    *(uint8_t*)0x7fff001fecd4 = 0xb2;
    *(uint8_t*)0x7fff001fecd3 = 0x6e;
    *(uint8_t*)0x7fff001fecd2 = 0xcb;
    *(uint8_t*)0x7fff001fecd1 = 0x35;
    *(uint64_t*)0x7fff001fecd0 = v8986;

    // 0x1410f00bd: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t480;
    *(uint8_t*)0x7fff001fecde = t481;
    *(uint8_t*)0x7fff001fecdd = t482;
    *(uint8_t*)0x7fff001fecdc = t483;
    *(uint8_t*)0x7fff001fecdb = t484;
    *(uint8_t*)0x7fff001fecda = t485;
    *(uint8_t*)0x7fff001fecd9 = t486;
    *(uint64_t*)0x7fff001fecd8 = v8946;

    // 0x1410f00f4: cmp rdi, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x1410f00f7: adc r8d, 0
    *(bytes<0>*)<sym> = t488;

    // 0x1410f00fb: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1410f00ff: adc r8d, -1
    *(bytes<0>*)<sym> = t489;

    // 0x1410f0185: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t490;
    *(uint8_t*)0x7fff001fed6e = t491;
    *(uint8_t*)0x7fff001fed6d = t492;
    *(uint8_t*)0x7fff001fed6c = t493;
    *(uint8_t*)0x7fff001fed6b = t494;
    *(uint8_t*)0x7fff001fed6a = t495;
    *(uint8_t*)0x7fff001fed69 = t496;
    *(uint64_t*)0x7fff001fed68 = v9152;

    // 0x1410f01ae: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t497;
    *(uint8_t*)0x7fff001fedde = t498;
    *(uint8_t*)0x7fff001feddd = t499;
    *(uint8_t*)0x7fff001feddc = t500;
    *(uint8_t*)0x7fff001feddb = t501;
    *(uint8_t*)0x7fff001fedda = t502;
    *(uint8_t*)0x7fff001fedd9 = t503;
    *(uint64_t*)0x7fff001fedd8 = v9268;

    // 0x1410f0201: cmp r11, rcx
    *(bytes<0>*)<sym> = t504;

    // 0x1410f020c: and ecx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x1410f025b: mov qword ptr [rax + r12], rsi
    *(uint8_t*)0x7fff001fed47 = 0xa3;
    *(uint8_t*)0x7fff001fed46 = 0xd0;
    *(uint8_t*)0x7fff001fed45 = 0xd7;
    *(uint8_t*)0x7fff001fed44 = 0x54;
    *(uint8_t*)0x7fff001fed43 = 0x72;
    *(uint8_t*)0x7fff001fed42 = 0x47;
    *(uint8_t*)0x7fff001fed41 = 0x3a;
    *(uint64_t*)0x7fff001fed40 = v9489;

    // 0x1410f0372: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v9825;

    // 0x1410f0380: cmp r14d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f038b: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f0446: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v10167;

    // 0x1410f04a8: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t506;
    *(uint8_t*)0x7fff001fee1e = t507;
    *(uint8_t*)0x7fff001fee1d = t508;
    *(uint8_t*)0x7fff001fee1c = t509;
    *(uint8_t*)0x7fff001fee1b = t510;
    *(uint8_t*)0x7fff001fee1a = t511;
    *(uint8_t*)0x7fff001fee19 = t512;
    *(uint64_t*)0x7fff001fee18 = v9468;

    // 0x1410f04cb: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v10353;

    // 0x1410f056b: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v10551;

    // 0x1410f0609: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v10723;

    // 0x1410f069f: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10215;

    // 0x1410f06ad: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10906;

    // 0x1410f06f7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x15b9de189a522c3b;

    // 0x1410f072c: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11056;

    // 0x1410f0765: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x97;
    *(uint8_t*)0x7fff001fed0e = 0x98;
    *(uint8_t*)0x7fff001fed0d = 0x5a;
    *(uint8_t*)0x7fff001fed0c = 0x43;
    *(uint8_t*)0x7fff001fed0b = 0xa;
    *(uint8_t*)0x7fff001fed0a = 0xc0;
    *(uint8_t*)0x7fff001fed09 = 0xcd;
    *(uint64_t*)0x7fff001fed08 = v11127;

    // 0x1410f0859: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11396;

    // 0x1410f086c: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11417;

    // 0x1410f08bb: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11515;

    // 0x1410f08c9: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x5a;
    *(uint8_t*)0x7fff001fed16 = 0xa6;
    *(uint8_t*)0x7fff001fed15 = 0xb;
    *(uint8_t*)0x7fff001fed14 = 0xa;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x73;
    *(uint8_t*)0x7fff001fed11 = 0xb2;
    *(uint64_t*)0x7fff001fed10 = v11544;

    // 0x1410f08ec: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11586;

    // 0x1410f0a02: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11895;

    // 0x1410f0a36: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11936;

    // 0x1410f0a7d: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11997;

    // 0x1410f0a8b: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t513;
    *(uint8_t*)0x7fff001fedc6 = t514;
    *(uint8_t*)0x7fff001fedc5 = t515;
    *(uint8_t*)0x7fff001fedc4 = t516;
    *(uint8_t*)0x7fff001fedc3 = t517;
    *(uint8_t*)0x7fff001fedc2 = t518;
    *(uint8_t*)0x7fff001fedc1 = t519;
    *(uint64_t*)0x7fff001fedc0 = v12021;

    // 0x1410f0aac: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12075;

    // 0x1410f0adf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12135;

    // 0x1410f0b57: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x6d;
    *(uint8_t*)0x7fff001fedde = 0x14;
    *(uint8_t*)0x7fff001feddd = 0x17;
    *(uint8_t*)0x7fff001feddc = 0x12;
    *(uint8_t*)0x7fff001feddb = 0x74;
    *(uint8_t*)0x7fff001fedda = 0x69;
    *(uint8_t*)0x7fff001fedd9 = 0x23;
    *(uint64_t*)0x7fff001fedd8 = v12309;

    // 0x1410f0b9c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12378;

    // 0x1410f0c0c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f0c15: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f0c20: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12550;

    // 0x1410f0d12: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12903;

    // 0x1410f0d29: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12809;

    // 0x1410f0d34: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t520;
    *(uint8_t*)0x7fff001fedfe = t521;
    *(uint8_t*)0x7fff001fedfd = t522;
    *(uint8_t*)0x7fff001fedfc = t523;
    *(uint8_t*)0x7fff001fedfb = t524;
    *(uint8_t*)0x7fff001fedfa = t525;
    *(uint8_t*)0x7fff001fedf9 = t526;
    *(uint64_t*)0x7fff001fedf8 = v12974;

    // 0x1410f0d46: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13005;

    // 0x1410f0d50: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13030;

    // 0x1410f0d66: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13076;

    // 0x1410f0d6d: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13089;

    // 0x1410f0de3: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x1410f0df5: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x1410f0e02: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x1410f0e0c: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x1410f0e1a: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = 0x6d;
    *(uint8_t*)0x7fff001fee46 = 0x14;
    *(uint8_t*)0x7fff001fee45 = 0x17;
    *(uint8_t*)0x7fff001fee44 = 0x12;
    *(uint8_t*)0x7fff001fee43 = 0x74;
    *(uint8_t*)0x7fff001fee42 = 0x69;
    *(uint8_t*)0x7fff001fee41 = 0x23;
    *(uint64_t*)0x7fff001fee40 = v13317;

    // 0x1410f0e1d: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12811;

    // 0x1410f0e25: mov qword ptr [rax + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t527;
    *(uint8_t*)0x7fff001fee76 = t528;
    *(uint8_t*)0x7fff001fee75 = t529;
    *(uint8_t*)0x7fff001fee74 = t530;
    *(uint8_t*)0x7fff001fee73 = t531;
    *(uint8_t*)0x7fff001fee72 = t532;
    *(uint8_t*)0x7fff001fee71 = t533;
    *(uint64_t*)0x7fff001fee70 = v13341;

    // 0x1410f0e29: mov qword ptr [rax + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v13059;

    // 0x1410f0e31: mov qword ptr [rax + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t534;
    *(uint8_t*)0x7fff001feece = t535;
    *(uint8_t*)0x7fff001feecd = t536;
    *(uint8_t*)0x7fff001feecc = t537;
    *(uint8_t*)0x7fff001feecb = t538;
    *(uint8_t*)0x7fff001feeca = t539;
    *(uint8_t*)0x7fff001feec9 = t540;
    *(uint64_t*)0x7fff001feec8 = v13123;

    // 0x1410f0ed1: or esi, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x1410f0ed4: cmp rdx, rcx
    *(bytes<0>*)<sym> = t542;

    // 0x1410f0ed7: adc r12d, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x1410f0edd: cmp rdx, rax
    *(bytes<0>*)<sym> = v13551;

    // 0x1410f0ee0: sbb r12d, esi
    *(bytes<0>*)<sym> = t544;

    // 0x1410f0f01: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13682;

    // 0x1410f0f12: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xf;
    *(uint8_t*)0x7fff001fedfe = 0xa;
    *(uint8_t*)0x7fff001fedfd = 0x65;
    *(uint8_t*)0x7fff001fedfc = 0x2a;
    *(uint8_t*)0x7fff001fedfb = 0xa7;
    *(uint8_t*)0x7fff001fedfa = 0x67;
    *(uint8_t*)0x7fff001fedf9 = 0xc5;
    *(uint64_t*)0x7fff001fedf8 = v13703;

    // 0x1410f0f39: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13750;

    // 0x1410f0fd3: adc r9d, -1
    *(bytes<0>*)<sym> = t545;

    // 0x1410f0ff7: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13957;

    // 0x1410f1042: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14020;

    // 0x1410f1056: shl r9d, 0xc
    *(bytes<0>*)<sym> = t546;

    // 0x1410f105e: or r15d, r9d
    *(bytes<0>*)<sym> = t547;

    // 0x1410f10a1: cmp r10, rsi
    *(bytes<0>*)<sym> = v13976;

    // 0x1410f10a8: cmp rcx, rsi
    *(bytes<0>*)<sym> = v14037;

    // 0x1410f10c5: cmp r11, rdi
    *(bytes<0>*)<sym> = v14166;

    // 0x1410f10c8: adc r9d, r15d
    *(bytes<0>*)<sym> = t548;

    // 0x1410f10d6: mov qword ptr [rsi + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v14287;

    // 0x1410f10e3: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f111c: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v14390;

    // 0x1410f1147: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t549;
    *(uint8_t*)0x7fff001fef3e = t550;
    *(uint8_t*)0x7fff001fef3d = t551;
    *(uint8_t*)0x7fff001fef3c = t552;
    *(uint8_t*)0x7fff001fef3b = t553;
    *(uint8_t*)0x7fff001fef3a = t554;
    *(uint8_t*)0x7fff001fef39 = t555;
    *(uint64_t*)0x7fff001fef38 = v14427;

    // 0x1410f11e6: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t556;
    *(uint8_t*)0x7fff001fef46 = t557;
    *(uint8_t*)0x7fff001fef45 = t558;
    *(uint8_t*)0x7fff001fef44 = t559;
    *(uint8_t*)0x7fff001fef43 = t560;
    *(uint8_t*)0x7fff001fef42 = t561;
    *(uint8_t*)0x7fff001fef41 = t562;
    *(uint64_t*)0x7fff001fef40 = v14581;

    // 0x1410f1205: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t563;
    *(uint8_t*)0x7fff001fef66 = t564;
    *(uint8_t*)0x7fff001fef65 = t565;
    *(uint8_t*)0x7fff001fef64 = t566;
    *(uint8_t*)0x7fff001fef63 = t567;
    *(uint8_t*)0x7fff001fef62 = t568;
    *(uint8_t*)0x7fff001fef61 = t569;
    *(uint64_t*)0x7fff001fef60 = v14616;

    // 0x1410f12e9: mov qword ptr [r13 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t570;
    *(uint8_t*)0x7fff001fef9e = t571;
    *(uint8_t*)0x7fff001fef9d = t572;
    *(uint8_t*)0x7fff001fef9c = t573;
    *(uint8_t*)0x7fff001fef9b = t574;
    *(uint8_t*)0x7fff001fef9a = t575;
    *(uint8_t*)0x7fff001fef99 = t576;
    *(uint64_t*)0x7fff001fef98 = v14876;

    // 0x1410f12f3: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14895;

    // 0x1410f1381: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v15040;

    // 0x14044c8cc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x14044c8d1;

    // 0x14044c8d9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x14044c8dd;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t577;
    *(uint8_t*)0x7fff001feff6 = t578;
    *(uint8_t*)0x7fff001feff5 = t579;
    *(uint8_t*)0x7fff001feff4 = t580;
    *(uint8_t*)0x7fff001feff3 = t581;
    *(uint8_t*)0x7fff001feff2 = t582;
    *(uint8_t*)0x7fff001feff1 = t583;
    *(uint64_t*)0x7fff001feff0 = v15323;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t584;
    *(uint8_t*)0x7fff001fefee = t585;
    *(uint8_t*)0x7fff001fefed = t586;
    *(uint8_t*)0x7fff001fefec = t587;
    *(uint8_t*)0x7fff001fefeb = t588;
    *(uint8_t*)0x7fff001fefea = t589;
    *(uint8_t*)0x7fff001fefe9 = t590;
    *(uint64_t*)0x7fff001fefe8 = v15331;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t591;
    *(uint8_t*)0x7fff001fefe6 = t592;
    *(uint8_t*)0x7fff001fefe5 = t593;
    *(uint8_t*)0x7fff001fefe4 = t594;
    *(uint8_t*)0x7fff001fefe3 = t595;
    *(uint8_t*)0x7fff001fefe2 = t596;
    *(uint8_t*)0x7fff001fefe1 = t597;
    *(uint64_t*)0x7fff001fefe0 = v15363;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t598;
    *(uint8_t*)0x7fff001fefde = t599;
    *(uint8_t*)0x7fff001fefdd = t600;
    *(uint8_t*)0x7fff001fefdc = t601;
    *(uint8_t*)0x7fff001fefdb = t602;
    *(uint8_t*)0x7fff001fefda = t603;
    *(uint8_t*)0x7fff001fefd9 = t604;
    *(uint64_t*)0x7fff001fefd8 = v15361;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd251c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
