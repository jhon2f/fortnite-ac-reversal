# Devirtualized pseudocode — chain driver_1403ff874

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ff874` |
| seed | `0x7189c5d199c60258` |
| insns_emulated | `4000` |
| expected_insns | `3917` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14014ffb4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3610 |
| raw mem_writes | 2632 |
| stmts after lifting | 6242 |
| constant-only writes before fold | 4327 |
| constant-only writes after fold  | 4327 |
| byte-stores coalesced | 274 |
| stmts killed by DCE | 3480 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xed9e169c7cd2a4a1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb0
   rip = 0x14014ffbe
```

## CSE common sub-expressions

```
    t1 = (v2800 - v2794)
    t2 = (v3333 - v3275)
    t3 = (v3335 + v3354)
    t4 = (v3437 + v2794)
    t5 = (v3439 + v3275)
    t6 = (v3703 - v2794)
    t7 = (v4766 - v4751)
    t8 = (v4804 + v4751)
    t9 = (v6004 - v3275)
   t10 = (v6006 + v6014)
   t11 = (v6024 - v3284)
   t12 = (v6034 + v6026)
   t13 = (v6044 + v3314)
   t14 = (v6073 - v6069)
   t15 = (v6059 - v6069)
   t16 = (v6069 + v3458)
   t17 = (v6438 - v6420)
   t18 = (v6440 + v6448)
   t19 = concat(extract<63:8>(v6143), 0x1)
   t20 = (v7479 + v7464)
   t21 = (v7500 - v7481)
   t22 = (v7502 + v7510)
   t23 = (v7553 - v7535)
   t24 = (v7563 + v7555)
   t25 = (v8482 - v7481)
   t26 = (v8498 + v8494)
   t27 = (v8500 + v8510)
   t28 = (v8526 + v8528)
   t29 = (v8530 + v6420)
   t30 = (v8556 + v8538)
   t31 = (v8538 - v8845)
   t32 = (v8859 - v8845)
   t33 = (v8861 + v8480)
   t34 = (v8877 + v8869)
   t35 = (v8845 + v8855)
   t36 = (v8895 - v8855)
   t37 = (v8887 - v8855)
   t38 = (v11247 ^ v11243)
   t39 = (v11249 * v11243)
   t40 = (v11260 >> 0x3c)
   t41 = (v11269 >> 0x20)
   t42 = (v11271 >> (zext<64>(extract<7:0>(v11262)) & 0x3f))
   t43 = (v11278 ^ v11256)
   t44 = (v11295 * v11243)
   t45 = (v11308 ^ v11306)
   t46 = (v11310 * v11306)
   t47 = (v11321 >> 0x3c)
   t48 = (v11330 >> 0x20)
   t49 = (v11332 >> (zext<64>(extract<7:0>(v11323)) & 0x3f))
   t50 = (v11339 ^ v11317)
   t51 = (v11346 * v11306)
   t52 = (v11302 ^ v11353)
   t53 = (v11366 ^ v11364)
   t54 = (v11368 * v11364)
   t55 = (v11379 >> 0x3c)
   t56 = (v11388 >> 0x20)
   t57 = (v11390 >> (zext<64>(extract<7:0>(v11381)) & 0x3f))
   t58 = (v11404 ^ v11357)
   t59 = (v11397 ^ v11375)
   t60 = (v11413 * v11364)
   t61 = (v11420 ^ v11353)
   t62 = (v11431 ^ v11424)
   t63 = (v11433 | v11406)
   t64 = (v11449 ^ v11447)
   t65 = (v11451 * v11447)
   t66 = (v11462 >> 0x3c)
   t67 = (v11471 >> 0x20)
   t68 = (v11473 >> (zext<64>(extract<7:0>(v11464)) & 0x3f))
   t69 = (v11480 ^ v11458)
   t70 = (v11487 * v11447)
   t71 = (v11494 ^ v11353)
   t72 = (v11505 ^ v11498)
   t73 = (v11507 | v11440)
   t74 = concat(0x0, ((v11578 == 1) ? 0x1 : 0x0))
   t75 = (v11595 ^ v11593)
   t76 = (v11597 * v11593)
   t77 = (v11608 >> 0x3c)
   t78 = (v11617 >> 0x20)
   t79 = (v11619 >> (zext<64>(extract<7:0>(v11610)) & 0x3f))
   t80 = (v11626 ^ v11604)
   t81 = (v11633 * v11593)
   t82 = (v11640 ^ v11353)
   t83 = (v11696 + v11688)
   t84 = (v11245 - v11787)
   t85 = (v11856 + v11787)
   t86 = zext<?>(v11896)
   t87 = zext<?>(v11899)
   t88 = zext<?>(v11907)
   t89 = (v11894 + v11916)
   t90 = (v11918 - v11908)
   t91 = (v11920 & v11930)
   t92 = (v11939 >> 0x22)
   t93 = (v11948 >> 0x21)
   t94 = zext<?>(v11957)
   t95 = zext<?>(v11973)
   t96 = (v11922 & v11930)
   t97 = zext<?>(v11997)
   t98 = zext<?>(v12006)
   t99 = (v12007 << 0x22)
  t100 = (v12015 | v11982)
  t101 = (v12029 - v12022)
  t102 = (v12050 + v12022)
  t103 = (v12108 - v12110)
  t104 = (v12143 - v12022)
  t105 = (v12153 + v12022)
  t106 = (v12165 - v12157)
  t107 = (v12288 - v12281)
  t108 = (v12298 + v12281)
  t109 = (v12413 - v12411)
  t110 = (v12448 - v12446)
  t111 = (v12481 + v2794)
  t112 = (v12703 - v12701)
  t113 = (v12736 - v12738)
  t114 = (v12748 + v12738)
  t115 = (v12908 + v11644)
  t116 = (v21569 ^ v21565)
  t117 = (v21571 * v21565)
  t118 = (v21582 >> 0x3c)
  t119 = (v21591 >> 0x20)
  t120 = (v21593 >> (zext<64>(extract<7:0>(v21584)) & 0x3f))
  t121 = (v21600 ^ v21578)
  t122 = (v21617 * v21565)
  t123 = (v21630 ^ v21628)
  t124 = (v21632 * v21628)
  t125 = (v21643 >> 0x3c)
  t126 = (v21652 >> 0x20)
  t127 = (v21654 >> (zext<64>(extract<7:0>(v21645)) & 0x3f))
  t128 = (v21661 ^ v21639)
  t129 = (v21668 * v21628)
  t130 = (v21624 ^ v21675)
  t131 = (v21688 ^ v21686)
  t132 = (v21690 * v21686)
  t133 = (v21701 >> 0x3c)
  t134 = (v21710 >> 0x20)
  t135 = (v21712 >> (zext<64>(extract<7:0>(v21703)) & 0x3f))
  t136 = (v21726 ^ v21679)
  t137 = (v21719 ^ v21697)
  t138 = (v21735 * v21686)
  t139 = (v21742 ^ v21675)
  t140 = (v21753 ^ v21746)
  t141 = (v21755 | v21728)
  t142 = (v21771 ^ v21769)
  t143 = (v21773 * v21769)
  t144 = (v21784 >> 0x3c)
  t145 = (v21793 >> 0x20)
  t146 = (v21795 >> (zext<64>(extract<7:0>(v21786)) & 0x3f))
  t147 = (v21802 ^ v21780)
  t148 = (v21809 * v21769)
  t149 = (v21816 ^ v21675)
  t150 = (v21827 ^ v21820)
  t151 = (v21829 | v21762)
  t152 = concat(0x0, ((v21900 == 1) ? 0x1 : 0x0))
  t153 = (v21917 ^ v21915)
  t154 = (v21919 * v21915)
  t155 = (v21930 >> 0x3c)
  t156 = (v21939 >> 0x20)
  t157 = (v21941 >> (zext<64>(extract<7:0>(v21932)) & 0x3f))
  t158 = (v21948 ^ v21926)
  t159 = (v21955 * v21915)
  t160 = (v21962 ^ v21675)
  t161 = (v21984 - v21192)
  t162 = (v22018 + v22010)
  t163 = zext<?>(v22218)
  t164 = zext<?>(v22221)
  t165 = zext<?>(v22229)
  t166 = (v22216 + v22238)
  t167 = (v22240 - v22230)
  t168 = (v22242 & v22252)
  t169 = (v22261 >> 0x22)
  t170 = (v22270 >> 0x21)
  t171 = zext<?>(v22279)
  t172 = zext<?>(v22295)
  t173 = (v22244 & v22252)
  t174 = zext<?>(v22319)
  t175 = zext<?>(v22328)
  t176 = (v22329 << 0x22)
  t177 = (v22337 | v22304)
  t178 = (v22351 - v22344)
  t179 = -(v22432)
  t180 = (v22465 - v22344)
  t181 = (v22487 - v22479)
  t182 = (v22735 - v22733)
  t183 = (v22770 - v22768)
  t184 = (v23025 - v23023)
  t185 = (v23230 + v21966)
  t186 = (v23567 * v23565)
  t187 = (v23573 >> 0x20)
  t188 = (v23582 >> 0x3c)
  t189 = (v23575 >> (zext<64>(extract<7:0>(v23584)) & 0x3f))
  t190 = (v23591 ^ v23569)
  t191 = (v23600 * v23565)
  t192 = (v23607 ^ v23561)
  t193 = extract<63:56>(v2048)
  t194 = extract<55:48>(v2048)
  t195 = extract<47:40>(v2048)
  t196 = extract<39:32>(v2048)
  t197 = extract<31:24>(v2048)
  t198 = extract<23:16>(v2048)
  t199 = extract<15:8>(v2048)
  t200 = extract<63:56>(v2050)
  t201 = extract<55:48>(v2050)
  t202 = extract<47:40>(v2050)
  t203 = extract<39:32>(v2050)
  t204 = extract<31:24>(v2050)
  t205 = extract<23:16>(v2050)
  t206 = extract<15:8>(v2050)
  t207 = extract<63:56>(v2054)
  t208 = extract<55:48>(v2054)
  t209 = extract<47:40>(v2054)
  t210 = extract<39:32>(v2054)
  t211 = extract<31:24>(v2054)
  t212 = extract<23:16>(v2054)
  t213 = extract<15:8>(v2054)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2056)
  t222 = extract<55:48>(v2056)
  t223 = extract<47:40>(v2056)
  t224 = extract<39:32>(v2056)
  t225 = extract<31:24>(v2056)
  t226 = extract<23:16>(v2056)
  t227 = extract<15:8>(v2056)
  t228 = extract<63:56>(v2051)
  t229 = extract<55:48>(v2051)
  t230 = extract<47:40>(v2051)
  t231 = extract<39:32>(v2051)
  t232 = extract<31:24>(v2051)
  t233 = extract<23:16>(v2051)
  t234 = extract<15:8>(v2051)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2055)
  t243 = extract<55:48>(v2055)
  t244 = extract<47:40>(v2055)
  t245 = extract<39:32>(v2055)
  t246 = extract<31:24>(v2055)
  t247 = extract<23:16>(v2055)
  t248 = extract<15:8>(v2055)
  t249 = extract<63:56>(v2057)
  t250 = extract<55:48>(v2057)
  t251 = extract<47:40>(v2057)
  t252 = extract<39:32>(v2057)
  t253 = extract<31:24>(v2057)
  t254 = extract<23:16>(v2057)
  t255 = extract<15:8>(v2057)
  t256 = extract<63:56>(v2403)
  t257 = extract<55:48>(v2403)
  t258 = extract<47:40>(v2403)
  t259 = extract<39:32>(v2403)
  t260 = extract<31:24>(v2403)
  t261 = extract<23:16>(v2403)
  t262 = extract<15:8>(v2403)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2049)
  t271 = extract<55:48>(v2049)
  t272 = extract<47:40>(v2049)
  t273 = extract<39:32>(v2049)
  t274 = extract<31:24>(v2049)
  t275 = extract<23:16>(v2049)
  t276 = extract<15:8>(v2049)
  t277 = extract<63:56>(v2812)
  t278 = extract<55:48>(v2812)
  t279 = extract<47:40>(v2812)
  t280 = extract<39:32>(v2812)
  t281 = extract<31:24>(v2812)
  t282 = extract<23:16>(v2812)
  t283 = extract<15:8>(v2812)
  t284 = extract<63:56>(v3100)
  t285 = extract<55:48>(v3100)
  t286 = extract<47:40>(v3100)
  t287 = extract<39:32>(v3100)
  t288 = extract<31:24>(v3100)
  t289 = extract<23:16>(v3100)
  t290 = extract<15:8>(v3100)
  t291 = extract<63:56>(v3113)
  t292 = extract<55:48>(v3113)
  t293 = extract<47:40>(v3113)
  t294 = extract<39:32>(v3113)
  t295 = extract<31:24>(v3113)
  t296 = extract<23:16>(v3113)
  t297 = extract<15:8>(v3113)
  t298 = extract<63:56>(v3139)
  t299 = extract<55:48>(v3139)
  t300 = extract<47:40>(v3139)
  t301 = extract<39:32>(v3139)
  t302 = extract<31:24>(v3139)
  t303 = extract<23:16>(v3139)
  t304 = extract<15:8>(v3139)
  t305 = extract<63:56>(v3152)
  t306 = extract<55:48>(v3152)
  t307 = extract<47:40>(v3152)
  t308 = extract<39:32>(v3152)
  t309 = extract<31:24>(v3152)
  t310 = extract<23:16>(v3152)
  t311 = extract<15:8>(v3152)
  t312 = extract<63:56>(v3178)
  t313 = extract<55:48>(v3178)
  t314 = extract<47:40>(v3178)
  t315 = extract<39:32>(v3178)
  t316 = extract<31:24>(v3178)
  t317 = extract<23:16>(v3178)
  t318 = extract<15:8>(v3178)
  t319 = extract<63:56>(v3204)
  t320 = extract<55:48>(v3204)
  t321 = extract<47:40>(v3204)
  t322 = extract<39:32>(v3204)
  t323 = extract<31:24>(v3204)
  t324 = extract<23:16>(v3204)
  t325 = extract<15:8>(v3204)
  t326 = extract<63:56>(v3217)
  t327 = extract<55:48>(v3217)
  t328 = extract<47:40>(v3217)
  t329 = extract<39:32>(v3217)
  t330 = extract<31:24>(v3217)
  t331 = extract<23:16>(v3217)
  t332 = extract<15:8>(v3217)
  t333 = extract<63:56>(v3230)
  t334 = extract<55:48>(v3230)
  t335 = extract<47:40>(v3230)
  t336 = extract<39:32>(v3230)
  t337 = extract<31:24>(v3230)
  t338 = extract<23:16>(v3230)
  t339 = extract<15:8>(v3230)
  t340 = extract<63:56>(v3243)
  t341 = extract<55:48>(v3243)
  t342 = extract<47:40>(v3243)
  t343 = extract<39:32>(v3243)
  t344 = extract<31:24>(v3243)
  t345 = extract<23:16>(v3243)
  t346 = extract<15:8>(v3243)
  t347 = extract<63:56>(v3356)
  t348 = extract<55:48>(v3356)
  t349 = extract<47:40>(v3356)
  t350 = extract<39:32>(v3356)
  t351 = extract<31:24>(v3356)
  t352 = extract<23:16>(v3356)
  t353 = extract<15:8>(v3356)
  t354 = extract<63:56>(v2794)
  t355 = extract<55:48>(v2794)
  t356 = extract<47:40>(v2794)
  t357 = extract<39:32>(v2794)
  t358 = extract<31:24>(v2794)
  t359 = extract<23:16>(v2794)
  t360 = extract<15:8>(v2794)
  t361 = extract<63:56>(v3458)
  t362 = extract<55:48>(v3458)
  t363 = extract<47:40>(v3458)
  t364 = extract<39:32>(v3458)
  t365 = extract<31:24>(v3458)
  t366 = extract<23:16>(v3458)
  t367 = extract<15:8>(v3458)
  t368 = extract<63:56>(v3705)
  t369 = extract<55:48>(v3705)
  t370 = extract<47:40>(v3705)
  t371 = extract<39:32>(v3705)
  t372 = extract<31:24>(v3705)
  t373 = extract<23:16>(v3705)
  t374 = extract<15:8>(v3705)
  t375 = extract<63:56>(v4751)
  t376 = extract<55:48>(v4751)
  t377 = extract<47:40>(v4751)
  t378 = extract<39:32>(v4751)
  t379 = extract<31:24>(v4751)
  t380 = extract<23:16>(v4751)
  t381 = extract<15:8>(v4751)
  t382 = extract<63:56>(v4768)
  t383 = extract<55:48>(v4768)
  t384 = extract<47:40>(v4768)
  t385 = extract<39:32>(v4768)
  t386 = extract<31:24>(v4768)
  t387 = extract<23:16>(v4768)
  t388 = extract<15:8>(v4768)
  t389 = extract<63:56>(v4814)
  t390 = extract<55:48>(v4814)
  t391 = extract<47:40>(v4814)
  t392 = extract<39:32>(v4814)
  t393 = extract<31:24>(v4814)
  t394 = extract<23:16>(v4814)
  t395 = extract<15:8>(v4814)
  t396 = extract<63:56>(v6450)
  t397 = extract<55:48>(v6450)
  t398 = extract<47:40>(v6450)
  t399 = extract<39:32>(v6450)
  t400 = extract<31:24>(v6450)
  t401 = extract<23:16>(v6450)
  t402 = extract<15:8>(v6450)
  t403 = extract<63:56>(v7464)
  t404 = extract<55:48>(v7464)
  t405 = extract<47:40>(v7464)
  t406 = extract<39:32>(v7464)
  t407 = extract<31:24>(v7464)
  t408 = extract<23:16>(v7464)
  t409 = extract<15:8>(v7464)
  t410 = extract<63:56>(v7481)
  t411 = extract<55:48>(v7481)
  t412 = extract<47:40>(v7481)
  t413 = extract<39:32>(v7481)
  t414 = extract<31:24>(v7481)
  t415 = extract<23:16>(v7481)
  t416 = extract<15:8>(v7481)
  t417 = extract<63:56>(v7512)
  t418 = extract<55:48>(v7512)
  t419 = extract<47:40>(v7512)
  t420 = extract<39:32>(v7512)
  t421 = extract<31:24>(v7512)
  t422 = extract<23:16>(v7512)
  t423 = extract<15:8>(v7512)
  t424 = extract<63:56>(v7565)
  t425 = extract<55:48>(v7565)
  t426 = extract<47:40>(v7565)
  t427 = extract<39:32>(v7565)
  t428 = extract<31:24>(v7565)
  t429 = extract<23:16>(v7565)
  t430 = extract<15:8>(v7565)
  t431 = extract<63:56>(v11644)
  t432 = extract<55:48>(v11644)
  t433 = extract<47:40>(v11644)
  t434 = extract<39:32>(v11644)
  t435 = extract<31:24>(v11644)
  t436 = extract<23:16>(v11644)
  t437 = extract<15:8>(v11644)
  t438 = extract<63:56>(v11862)
  t439 = extract<55:48>(v11862)
  t440 = extract<47:40>(v11862)
  t441 = extract<39:32>(v11862)
  t442 = extract<31:24>(v11862)
  t443 = extract<23:16>(v11862)
  t444 = extract<15:8>(v11862)
  t445 = extract<31:0>(v11894)
  t446 = (v11896 & 0x418a83f6)
  t447 = (v11899 + v11899)
  t448 = (extract<31:0>(v11950) & 0x2709d22d)
  t449 = (v11932 - v11916)
  t450 = (extract<31:0>(v11941) + zext<?>(v11967))
  t451 = (v11932 - v11982)
  t452 = (v11973 - (v11957 + zext<?>(v11991)))
  t453 = (v11997 + 0x1384e916)
  t454 = extract<63:56>(v12054)
  t455 = extract<55:48>(v12054)
  t456 = extract<47:40>(v12054)
  t457 = extract<39:32>(v12054)
  t458 = extract<31:24>(v12054)
  t459 = extract<23:16>(v12054)
  t460 = extract<15:8>(v12054)
  t461 = extract<63:56>(v12124)
  t462 = extract<55:48>(v12124)
  t463 = extract<47:40>(v12124)
  t464 = extract<39:32>(v12124)
  t465 = extract<31:24>(v12124)
  t466 = extract<23:16>(v12124)
  t467 = extract<15:8>(v12124)
  t468 = extract<63:56>(v12179)
  t469 = extract<55:48>(v12179)
  t470 = extract<47:40>(v12179)
  t471 = extract<39:32>(v12179)
  t472 = extract<31:24>(v12179)
  t473 = extract<23:16>(v12179)
  t474 = extract<15:8>(v12179)
  t475 = extract<63:56>(v12302)
  t476 = extract<55:48>(v12302)
  t477 = extract<47:40>(v12302)
  t478 = extract<39:32>(v12302)
  t479 = extract<31:24>(v12302)
  t480 = extract<23:16>(v12302)
  t481 = extract<15:8>(v12302)
  t482 = extract<63:56>(v12427)
  t483 = extract<55:48>(v12427)
  t484 = extract<47:40>(v12427)
  t485 = extract<39:32>(v12427)
  t486 = extract<31:24>(v12427)
  t487 = extract<23:16>(v12427)
  t488 = extract<15:8>(v12427)
  t489 = extract<63:56>(v12462)
  t490 = extract<55:48>(v12462)
  t491 = extract<47:40>(v12462)
  t492 = extract<39:32>(v12462)
  t493 = extract<31:24>(v12462)
  t494 = extract<23:16>(v12462)
  t495 = extract<15:8>(v12462)
  t496 = extract<63:56>(v12717)
  t497 = extract<55:48>(v12717)
  t498 = extract<47:40>(v12717)
  t499 = extract<39:32>(v12717)
  t500 = extract<31:24>(v12717)
  t501 = extract<23:16>(v12717)
  t502 = extract<15:8>(v12717)
  t503 = extract<63:56>(v12752)
  t504 = extract<55:48>(v12752)
  t505 = extract<47:40>(v12752)
  t506 = extract<39:32>(v12752)
  t507 = extract<31:24>(v12752)
  t508 = extract<23:16>(v12752)
  t509 = extract<15:8>(v12752)
  t510 = extract<63:56>(v13087)
  t511 = extract<55:48>(v13087)
  t512 = extract<47:40>(v13087)
  t513 = extract<39:32>(v13087)
  t514 = extract<31:24>(v13087)
  t515 = extract<23:16>(v13087)
  t516 = extract<15:8>(v13087)
  t517 = extract<63:56>(v13422)
  t518 = extract<55:48>(v13422)
  t519 = extract<47:40>(v13422)
  t520 = extract<39:32>(v13422)
  t521 = extract<31:24>(v13422)
  t522 = extract<23:16>(v13422)
  t523 = extract<15:8>(v13422)
  t524 = extract<63:56>(v13435)
  t525 = extract<55:48>(v13435)
  t526 = extract<47:40>(v13435)
  t527 = extract<39:32>(v13435)
  t528 = extract<31:24>(v13435)
  t529 = extract<23:16>(v13435)
  t530 = extract<15:8>(v13435)
  t531 = extract<63:56>(v13461)
  t532 = extract<55:48>(v13461)
  t533 = extract<47:40>(v13461)
  t534 = extract<39:32>(v13461)
  t535 = extract<31:24>(v13461)
  t536 = extract<23:16>(v13461)
  t537 = extract<15:8>(v13461)
  t538 = extract<63:56>(v13474)
  t539 = extract<55:48>(v13474)
  t540 = extract<47:40>(v13474)
  t541 = extract<39:32>(v13474)
  t542 = extract<31:24>(v13474)
  t543 = extract<23:16>(v13474)
  t544 = extract<15:8>(v13474)
  t545 = extract<63:56>(v13500)
  t546 = extract<55:48>(v13500)
  t547 = extract<47:40>(v13500)
  t548 = extract<39:32>(v13500)
  t549 = extract<31:24>(v13500)
  t550 = extract<23:16>(v13500)
  t551 = extract<15:8>(v13500)
  t552 = extract<63:56>(v13526)
  t553 = extract<55:48>(v13526)
  t554 = extract<47:40>(v13526)
  t555 = extract<39:32>(v13526)
  t556 = extract<31:24>(v13526)
  t557 = extract<23:16>(v13526)
  t558 = extract<15:8>(v13526)
  t559 = extract<63:56>(v13539)
  t560 = extract<55:48>(v13539)
  t561 = extract<47:40>(v13539)
  t562 = extract<39:32>(v13539)
  t563 = extract<31:24>(v13539)
  t564 = extract<23:16>(v13539)
  t565 = extract<15:8>(v13539)
  t566 = extract<63:56>(v13552)
  t567 = extract<55:48>(v13552)
  t568 = extract<47:40>(v13552)
  t569 = extract<39:32>(v13552)
  t570 = extract<31:24>(v13552)
  t571 = extract<23:16>(v13552)
  t572 = extract<15:8>(v13552)
  t573 = extract<63:56>(v13565)
  t574 = extract<55:48>(v13565)
  t575 = extract<47:40>(v13565)
  t576 = extract<39:32>(v13565)
  t577 = extract<31:24>(v13565)
  t578 = extract<23:16>(v13565)
  t579 = extract<15:8>(v13565)
  t580 = extract<63:56>(v21966)
  t581 = extract<55:48>(v21966)
  t582 = extract<47:40>(v21966)
  t583 = extract<39:32>(v21966)
  t584 = extract<31:24>(v21966)
  t585 = extract<23:16>(v21966)
  t586 = extract<15:8>(v21966)
  t587 = extract<31:0>(v22216)
  t588 = (v22218 & 0x418a83f6)
  t589 = (v22221 + v22221)
  t590 = (extract<31:0>(v22272) & 0x2709d22d)
  t591 = (v22254 - v22238)
  t592 = (extract<31:0>(v22263) + zext<?>(v22289))
  t593 = (v22254 - v22304)
  t594 = (v22295 - (v22279 + zext<?>(v22313)))
  t595 = (v22319 + 0x1384e916)
  t596 = extract<63:56>(v22376)
  t597 = extract<55:48>(v22376)
  t598 = extract<47:40>(v22376)
  t599 = extract<39:32>(v22376)
  t600 = extract<31:24>(v22376)
  t601 = extract<23:16>(v22376)
  t602 = extract<15:8>(v22376)
  t603 = extract<63:56>(v22446)
  t604 = extract<55:48>(v22446)
  t605 = extract<47:40>(v22446)
  t606 = extract<39:32>(v22446)
  t607 = extract<31:24>(v22446)
  t608 = extract<23:16>(v22446)
  t609 = extract<15:8>(v22446)
  t610 = extract<63:56>(v22501)
  t611 = extract<55:48>(v22501)
  t612 = extract<47:40>(v22501)
  t613 = extract<39:32>(v22501)
  t614 = extract<31:24>(v22501)
  t615 = extract<23:16>(v22501)
  t616 = extract<15:8>(v22501)
  t617 = extract<63:56>(v22749)
  t618 = extract<55:48>(v22749)
  t619 = extract<47:40>(v22749)
  t620 = extract<39:32>(v22749)
  t621 = extract<31:24>(v22749)
  t622 = extract<23:16>(v22749)
  t623 = extract<15:8>(v22749)
  t624 = extract<63:56>(v22784)
  t625 = extract<55:48>(v22784)
  t626 = extract<47:40>(v22784)
  t627 = extract<39:32>(v22784)
  t628 = extract<31:24>(v22784)
  t629 = extract<23:16>(v22784)
  t630 = extract<15:8>(v22784)
  t631 = extract<63:56>(v23039)
  t632 = extract<55:48>(v23039)
  t633 = extract<47:40>(v23039)
  t634 = extract<39:32>(v23039)
  t635 = extract<31:24>(v23039)
  t636 = extract<23:16>(v23039)
  t637 = extract<15:8>(v23039)
  t638 = extract<63:56>(v23439)
  t639 = extract<55:48>(v23439)
  t640 = extract<47:40>(v23439)
  t641 = extract<39:32>(v23439)
  t642 = extract<31:24>(v23439)
  t643 = extract<23:16>(v23439)
  t644 = extract<15:8>(v23439)
  t645 = extract<63:56>(v23447)
  t646 = extract<55:48>(v23447)
  t647 = extract<47:40>(v23447)
  t648 = extract<39:32>(v23447)
  t649 = extract<31:24>(v23447)
  t650 = extract<23:16>(v23447)
  t651 = extract<15:8>(v23447)
  t652 = extract<63:56>(v23479)
  t653 = extract<55:48>(v23479)
  t654 = extract<47:40>(v23479)
  t655 = extract<39:32>(v23479)
  t656 = extract<31:24>(v23479)
  t657 = extract<23:16>(v23479)
  t658 = extract<15:8>(v23479)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142586386: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e537ba: mov rbp, rsp
    rbp = v2770;

    // 0x140e537c4: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140e537cc: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x140e537d4: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140e537e3: mov rdi, rcx
    rdi = v2798;

    // 0x140e537e6: mov rsi, rcx
    rsi = v2798;

    // 0x140e537e9: sub rdi, r10
    rdi = t1;

    // 0x140e537ec: mov r14, rdi
    r14 = v2804;

    // 0x140e5387a: mov rsi, rdx
    rsi = v2953;

    // 0x140e53891: sub rdi, rsi
    rdi = v2976;

    // 0x140e538a1: sub rdx, rsi
    rdx = v2953;

    // 0x140e538a7: add rcx, rsi
    rcx = v3010;

    // 0x140e538ae: sub rdx, r8
    rdx = v3002;

    // 0x140e538b1: add rcx, r8
    rcx = v3018;

    // 0x140e538b8: add rcx, rdx
    rcx = v3038;

    // 0x140e538be: or rax, rbx
    rax = v2831;

    // 0x140e538c9: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140e538d4: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140e538e0: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140e538f8: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140e53904: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140e53913: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140e53922: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140e53931: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140e53940: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140e5394f: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140e5395e: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140e5396d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140e539b0: mov r9, r11
    r9 = v2796;

    // 0x140e539c7: mov rcx, r14
    rcx = v2812;

    // 0x140e539ca: sub rcx, rsi
    rcx = t2;

    // 0x140e539de: add rcx, rax
    rcx = t3;

    // 0x140e539e5: mov r14, rcx
    r14 = v3356;

    // 0x140e539e8: mov r11, r15
    r11 = v2864;

    // 0x140e539f3: mov rax, rdx
    rax = v3314;

    // 0x140e539f6: sub rax, r14
    rax = v3394;

    // 0x140e53a04: sub rcx, r14
    rcx = v3356;

    // 0x140e53a07: sub rcx, rax
    rcx = v3419;

    // 0x140e53a0a: mov r15, rcx
    r15 = v3427;

    // 0x140e53a17: add rcx, r10
    rcx = t4;

    // 0x140e53a21: add rcx, rsi
    rcx = t5;

    // 0x140e53a2b: add r14, rcx
    r14 = v3458;

    // 0x140e53a2e: add r14, rax
    r14 = v3477;

    // 0x140e53a42: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2913;

    // 0x140e53a56: mov rcx, rax
    rcx = v3525;

    // 0x140e53a6d: sub rdx, rcx
    rdx = v3548;

    // 0x140e53a7d: sub rax, rcx
    rax = v3525;

    // 0x140e53a87: add rdi, rcx
    rdi = v3582;

    // 0x140e53a8e: sub rax, rsi
    rax = v3574;

    // 0x140e53a91: add rdi, rsi
    rdi = v3590;

    // 0x140e53a9c: add rdi, rax
    rdi = v3610;

    // 0x140e53a9f: mov rax, r8
    rax = v3271;

    // 0x140e53aa4: mov r8, qword ptr [rbp - 0x10]
    r8 = v3256;

    // 0x140e53ab5: mov rdx, rax
    rdx = v3641;

    // 0x140e53abb: mov r13, rcx
    r13 = v3647;

    // 0x140e53ad7: sub rax, r10
    rax = t6;

    // 0x140e53ae3: mov rax, rdx
    rax = v3663;

    // 0x140e53b09: mov r15, r13
    r15 = v3667;

    // 0x140e53b4a: mov r11, qword ptr [rbp - 0x28]
    r11 = v3663;

    // 0x140e53b54: mov r11, qword ptr [rbp - 0x10]
    r11 = v3256;

    // 0x140e53b84: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3688;

    // 0x140e53bd0: mov rcx, rsi
    rcx = v4006;

    // 0x140e53be4: mov rdi, rsi
    rdi = v4006;

    // 0x140e53bfe: mov rcx, r8
    rcx = v4002;

    // 0x140e53c20: or rax, rdx
    rax = v4208;

    // 0x140e53c58: mov r13, r11
    r13 = v4322;

    // 0x140e53c6c: or rax, r13
    rax = v4332;

    // 0x140e53cb1: or rax, rcx
    rax = v4437;

    // 0x140e53cbe: mov rdi, rax
    rdi = v4453;

    // 0x140e53cc1: xor rdi, rsi
    rdi = v4460;

    // 0x140e53cc8: mov rcx, rdi
    rcx = v4471;

    // 0x140e53ccf: mov rdx, rdi
    rdx = v4471;

    // 0x140e53cea: mov r8, rax
    r8 = v4453;

    // 0x140e53ced: xor r8, rdi
    r8 = v4511;

    // 0x140e53cf4: mov rcx, r8
    rcx = v4522;

    // 0x140e53cfb: mov rsi, r8
    rsi = v4522;

    // 0x140e53d19: mov r8, rax
    r8 = v4453;

    // 0x140e53d1c: xor r8, rdi
    r8 = v4569;

    // 0x140e53d23: mov rcx, r8
    rcx = v4580;

    // 0x140e53d2a: mov r11, r8
    r11 = v4580;

    // 0x140e53d5a: or rdi, rcx
    rdi = v4611;

    // 0x140e53d6b: xor rax, rdi
    rax = v4661;

    // 0x140e53d72: mov rcx, rax
    rcx = v4670;

    // 0x140e53d79: mov r8, rax
    r8 = v4670;

    // 0x140e53da8: mov rdx, rax
    rdx = v4731;

    // 0x140e53dab: imul rdx, qword ptr [rbp - 8]
    rdx = v3705;

    // 0x140e53db7: mov rax, qword ptr [rbp - 0x18]
    rax = v2812;

    // 0x140e53dbb: sub rax, rdx
    rax = t7;

    // 0x140e53dc2: mov rcx, rax
    rcx = v4768;

    // 0x140e53dd1: mov rax, qword ptr [rbp - 0xe8]
    rax = v2794;

    // 0x140e53dd8: add rax, rdx
    rax = t8;

    // 0x140e53ddb: add rax, rcx
    rax = v4806;

    // 0x140e53deb: mov r15, qword ptr [rbp - 0x10]
    r15 = v3256;

    // 0x140e53e05: mov r14, qword ptr [rbp - 0x28]
    r14 = v3663;

    // 0x140e53e1e: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3667;

    // 0x140e53eb2: add rax, qword ptr [rbp - 0xd0]
    rax = v4208;

    // 0x140e53eb9: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4006;

    // 0x140e53ed2: mov r8, qword ptr [rbp - 0x80]
    r8 = v4149;

    // 0x140e53edd: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4002;

    // 0x140e53ef2: mov r11, rdi
    r11 = v5238;

    // 0x140e53f0e: mov r9, r8
    r9 = v5292;

    // 0x140e53f22: or rax, r9
    rax = v5302;

    // 0x140e53f63: or rax, rcx
    rax = v5401;

    // 0x140e53f70: mov r8, rax
    r8 = v5417;

    // 0x140e53f73: xor r8, rdx
    r8 = v5424;

    // 0x140e53f7a: mov rcx, r8
    rcx = v5435;

    // 0x140e53f81: mov rsi, r8
    rsi = v5435;

    // 0x140e53f88: shr rsi, cl
    rsi = v5450;

    // 0x140e53f9c: mov r9, rax
    r9 = v5417;

    // 0x140e53f9f: xor r9, r8
    r9 = v5475;

    // 0x140e53fa6: mov rcx, r9
    rcx = v5486;

    // 0x140e53fad: mov rdx, r9
    rdx = v5486;

    // 0x140e53fcb: mov r9, rax
    r9 = v5417;

    // 0x140e53fce: xor r9, r8
    r9 = v5533;

    // 0x140e53fd5: mov rcx, r9
    rcx = v5544;

    // 0x140e53fdc: mov r10, r9
    r10 = v5544;

    // 0x140e5400c: or r8, rcx
    r8 = v5575;

    // 0x140e5401c: xor rax, r8
    rax = v5625;

    // 0x140e54023: mov rcx, rax
    rcx = v5634;

    // 0x140e5402a: mov r9, rax
    r9 = v5634;

    // 0x140e54058: mov rax, r15
    rax = v5695;

    // 0x140e5405b: imul rax, qword ptr [rbp - 8]
    rax = v3705;

    // 0x140e54067: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4789;

    // 0x140e5406e: sub rax, rdx
    rax = v5708;

    // 0x140e54071: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4768;

    // 0x140e54075: sub rcx, rdx
    rcx = v5726;

    // 0x140e54078: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2883;

    // 0x140e54083: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4814;

    // 0x140e5408a: add rdx, rax
    rdx = v5742;

    // 0x140e5408d: sub rcx, rax
    rcx = v5728;

    // 0x140e54090: mov r12, qword ptr [rbp - 0x60]
    r12 = v2831;

    // 0x140e540a9: mov r9, qword ptr [rbp - 0x68]
    r9 = v3302;

    // 0x140e540b7: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2792;

    // 0x140e540c1: mov rsi, rax
    rsi = v5794;

    // 0x140e540d4: mov r14, qword ptr [rbp - 0x20]
    r14 = v4731;

    // 0x140e540d8: imul rsi, r14
    rsi = v5814;

    // 0x140e540e0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2913;

    // 0x140e540f7: mov r9, rax
    r9 = v5794;

    // 0x140e5410d: imul r10, r15
    r10 = v5869;

    // 0x140e5411e: mov r9, rdx
    r9 = v5840;

    // 0x140e54121: mov r11, qword ptr [rbp - 0x38]
    r11 = v2864;

    // 0x140e54129: sub rdi, r9
    rdi = v5877;

    // 0x140e54135: sub rdx, r9
    rdx = v5840;

    // 0x140e54138: add rcx, r9
    rcx = v5931;

    // 0x140e5413f: sub rdx, r8
    rdx = v5939;

    // 0x140e54142: add rcx, r8
    rcx = v5947;

    // 0x140e54149: add rcx, rdx
    rcx = v5967;

    // 0x140e5415d: mov rdx, qword ptr [rbp - 8]
    rdx = v3705;

    // 0x140e54161: mov rcx, rdx
    rcx = v6002;

    // 0x140e54164: sub rcx, qword ptr [rbp - 0x98]
    rcx = t9;

    // 0x140e54175: add rcx, rsi
    rcx = t10;

    // 0x140e54178: mov rsi, rdx
    rsi = v6002;

    // 0x140e5417b: sub rsi, qword ptr [rbp - 0x58]
    rsi = t11;

    // 0x140e54189: add rdx, rsi
    rdx = t12;

    // 0x140e5418c: imul rdx, r15
    rdx = v6036;

    // 0x140e54197: add rdx, qword ptr [rbp - 0x50]
    rdx = t13;

    // 0x140e5419b: mov r9, r14
    r9 = v5822;

    // 0x140e5419e: imul rcx, r14
    rcx = v6016;

    // 0x140e541a2: mov r8, qword ptr [rbp - 0x30]
    r8 = v3356;

    // 0x140e541a6: sub r8, rcx
    r8 = t14;

    // 0x140e541a9: sub rdx, rcx
    rdx = t15;

    // 0x140e541ac: add rcx, qword ptr [rbp - 0xa0]
    rcx = t16;

    // 0x140e541b3: mov rsi, r8
    rsi = v6075;

    // 0x140e541ba: sub rdx, rsi
    rdx = v6083;

    // 0x140e541bd: sub r8, rsi
    r8 = v6075;

    // 0x140e541c0: add rcx, rsi
    rcx = v6091;

    // 0x140e541c7: sub r8, rdx
    r8 = v6113;

    // 0x140e541ca: mov r14, r8
    r14 = v6133;

    // 0x140e541cd: add rcx, rdx
    rcx = v6121;

    // 0x140e541da: mov r12, qword ptr [rbp - 0x68]
    r12 = v3302;

    // 0x140e541e1: mov rdi, rax
    rdi = v5794;

    // 0x140e541f4: imul rdi, r9
    rdi = v6174;

    // 0x140e541fc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2913;

    // 0x140e54226: imul r10, r15
    r10 = v6225;

    // 0x140e54237: mov r9, rsi
    r9 = v6198;

    // 0x140e5423e: sub r8, r9
    r8 = v6233;

    // 0x140e5424a: sub rsi, r9
    rsi = v6198;

    // 0x140e5424d: add rdx, r9
    rdx = v6285;

    // 0x140e54254: sub rsi, rax
    rsi = v6293;

    // 0x140e54257: add rdx, rax
    rdx = v6301;

    // 0x140e5425a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2831;

    // 0x140e54262: add rdx, rsi
    rdx = v6321;

    // 0x140e54265: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5989;

    // 0x140e5426c: mov r10, qword ptr [rbp - 0x40]
    r10 = v5766;

    // 0x140e542ad: mov rdi, qword ptr [rbp - 8]
    rdi = v3705;

    // 0x140e542b1: sub rdi, rax
    rdi = t17;

    // 0x140e542be: add rdi, rax
    rdi = t18;

    // 0x140e542c5: mov r15, rsi
    r15 = v6343;

    // 0x140e5432a: mov r11, qword ptr [rbp - 0x40]
    r11 = v5766;

    // 0x140e54335: mov r11, qword ptr [rbp - 0x28]
    r11 = v5989;

    // 0x140e5433d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6349;

    // 0x140e54363: mov rax, qword ptr [rbp - 0x30]
    rax = v6403;

    // 0x140e54387: sete cl
    rcx = t19;

    // 0x140e543ae: mov rax, rdx
    rax = v6716;

    // 0x140e543c0: mov r8, rdx
    r8 = v6716;

    // 0x140e543ec: or r15, rdx
    r15 = v6914;

    // 0x140e54430: mov r8, rax
    r8 = v7037;

    // 0x140e54437: or r15, r8
    r15 = v7047;

    // 0x140e5447c: or r15, rax
    r15 = v7152;

    // 0x140e54489: mov rdx, r15
    rdx = v7159;

    // 0x140e5448c: xor rdx, rax
    rdx = v7166;

    // 0x140e54493: mov rcx, rdx
    rcx = v7177;

    // 0x140e5449a: mov r11, rdx
    r11 = v7177;

    // 0x140e544b5: mov rsi, r15
    rsi = v7159;

    // 0x140e544b8: xor rsi, rdx
    rsi = v7217;

    // 0x140e544bf: mov rcx, rsi
    rcx = v7228;

    // 0x140e544c6: mov rax, rsi
    rax = v7228;

    // 0x140e544cd: shr rax, cl
    rax = v7243;

    // 0x140e544e4: mov rsi, r15
    rsi = v7159;

    // 0x140e544e7: xor rsi, rdx
    rsi = v7275;

    // 0x140e544ee: mov rcx, rsi
    rcx = v7286;

    // 0x140e544f5: mov rdi, rsi
    rdi = v7286;

    // 0x140e54525: or rax, rcx
    rax = v7317;

    // 0x140e54535: xor r15, rax
    r15 = v7367;

    // 0x140e5453c: mov rcx, r15
    rcx = v7376;

    // 0x140e54543: mov rsi, r15
    rsi = v7376;

    // 0x140e54575: mov rax, qword ptr [rbp - 0x10]
    rax = v6450;

    // 0x140e54579: imul rax, rcx
    rax = v7462;

    // 0x140e54581: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6420;

    // 0x140e54585: add rcx, rax
    rcx = t20;

    // 0x140e5458f: mov rax, qword ptr [rbp - 0x18]
    rax = v2812;

    // 0x140e54593: sub rax, rcx
    rax = t21;

    // 0x140e545a0: add rax, rcx
    rax = t22;

    // 0x140e545a3: mov rdx, rax
    rdx = v7512;

    // 0x140e545bf: mov rax, qword ptr [rbp - 8]
    rax = v3705;

    // 0x140e545c3: sub rax, rcx
    rax = t23;

    // 0x140e545d0: add rcx, rax
    rcx = t24;

    // 0x140e545e3: mov r15, qword ptr [rbp - 0x40]
    r15 = v5766;

    // 0x140e54611: mov r10, qword ptr [rbp - 0x28]
    r10 = v5989;

    // 0x140e54623: mov r8, qword ptr [rbp - 0x50]
    r8 = v6349;

    // 0x140e54699: mov rcx, r10
    rcx = v7769;

    // 0x140e546b3: add rdx, qword ptr [rbp - 0x70]
    rdx = v6914;

    // 0x140e546b7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6712;

    // 0x140e546cc: mov r8, qword ptr [rbp - 0x78]
    r8 = v6859;

    // 0x140e546d6: mov r9, qword ptr [rbp - 0x80]
    r9 = v6716;

    // 0x140e54713: mov rbx, r8
    rbx = v8067;

    // 0x140e5471a: or rdx, rbx
    rdx = v8077;

    // 0x140e5475a: or rdx, rax
    rdx = v8176;

    // 0x140e54767: mov rdi, rdx
    rdi = v8183;

    // 0x140e5476a: xor rdi, rax
    rdi = v8190;

    // 0x140e54771: mov rcx, rdi
    rcx = v8201;

    // 0x140e54778: mov rsi, rdi
    rsi = v8201;

    // 0x140e54793: mov r8, rdx
    r8 = v8183;

    // 0x140e54796: xor r8, rdi
    r8 = v8241;

    // 0x140e5479d: mov rcx, r8
    rcx = v8252;

    // 0x140e547a4: mov rax, r8
    rax = v8252;

    // 0x140e547c2: mov r8, rdx
    r8 = v8183;

    // 0x140e547c5: xor r8, rdi
    r8 = v8299;

    // 0x140e547cc: mov rcx, r8
    rcx = v8310;

    // 0x140e547d3: mov r9, r8
    r9 = v8310;

    // 0x140e54803: or rdi, rcx
    rdi = v8341;

    // 0x140e54814: xor rdx, rdi
    rdx = v8391;

    // 0x140e5481b: mov rcx, rdx
    rcx = v8400;

    // 0x140e54822: mov r8, rdx
    r8 = v8400;

    // 0x140e54850: mov r10, qword ptr [rbp - 0xd0]
    r10 = v7535;

    // 0x140e54857: mov rax, r10
    rax = v8480;

    // 0x140e5485a: sub rax, qword ptr [rbp - 0xd8]
    rax = t25;

    // 0x140e54861: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7565;

    // 0x140e54868: imul rdx, rcx
    rdx = v8492;

    // 0x140e54876: add rsi, rdx
    rsi = t26;

    // 0x140e54879: mov rdi, qword ptr [rbp - 8]
    rdi = v7584;

    // 0x140e5487d: sub rax, rdi
    rax = v8484;

    // 0x140e54880: add rsi, rax
    rsi = t27;

    // 0x140e5488d: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2794;

    // 0x140e54894: add rdx, r9
    rdx = t28;

    // 0x140e54897: add rdx, qword ptr [rbp - 0x58]
    rdx = t29;

    // 0x140e5489b: mov r11, qword ptr [rbp - 0x18]
    r11 = v7512;

    // 0x140e5489f: sub r11, rdi
    r11 = v8546;

    // 0x140e548a2: mov r14, qword ptr [rbp - 0x10]
    r14 = v7464;

    // 0x140e548a6: add r14, rdx
    r14 = t30;

    // 0x140e548a9: add r14, rdi
    r14 = v8558;

    // 0x140e548ac: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2883;

    // 0x140e548b7: sub r11, rsi
    r11 = v8548;

    // 0x140e548ba: add r14, rsi
    r14 = v8566;

    // 0x140e548bd: mov r12, qword ptr [rbp - 0x60]
    r12 = v2831;

    // 0x140e54950: sub rdx, rsi
    rdx = t31;

    // 0x140e54953: imul rdx, qword ptr [rbp - 0x20]
    rdx = v8847;

    // 0x140e54958: mov rax, r9
    rax = v8528;

    // 0x140e5495b: sub rax, rsi
    rax = t32;

    // 0x140e5495e: add rax, r10
    rax = t33;

    // 0x140e5496b: add rdi, rax
    rdi = t34;

    // 0x140e5496e: imul rdi, rcx
    rdi = v8879;

    // 0x140e54979: mov rcx, r9
    rcx = v8891;

    // 0x140e5497f: add rsi, rdx
    rsi = t35;

    // 0x140e54982: sub rcx, rdx
    rcx = t36;

    // 0x140e54985: sub rdi, rdx
    rdi = t37;

    // 0x140e54988: mov rax, rcx
    rax = v8911;

    // 0x140e54990: add rsi, rax
    rsi = v8903;

    // 0x140e54993: sub rdi, rax
    rdi = v8919;

    // 0x140e54996: sub rcx, rax
    rcx = v8911;

    // 0x140e5499d: add rsi, rdi
    rsi = v8933;

    // 0x140e549a0: sub rcx, rdi
    rcx = v8949;

    // 0x140e54a2a: mov r14, qword ptr [rbp - 0x68]
    r14 = v3302;

    // 0x140e54a66: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2792;

    // 0x140e54a71: mov rax, rcx
    rax = v9285;

    // 0x140e54a74: mov rbx, r9
    rbx = v8891;

    // 0x140e54b33: mov rax, r12
    rax = v8596;

    // 0x140e54b3e: mov r10, rbx
    r10 = v9291;

    // 0x140e54b41: mov r12, qword ptr [rdx + rbx]
    r12 = v9271;

    // 0x140e54b45: mov rdx, qword ptr [rsi + rbx]
    rdx = v9271;

    // 0x140e54b51: mov rdx, qword ptr [rdi + rbx]
    rdx = v9271;

    // 0x140e54b5d: mov rdx, qword ptr [r8 + rbx]
    rdx = v9271;

    // 0x140e54b69: mov rdx, qword ptr [r9 + rbx]
    rdx = v9271;

    // 0x140e54b78: mov rbx, rax
    rbx = v9486;

    // 0x140e54b7b: mov rax, qword ptr [r11 + r10]
    rax = v9271;

    // 0x140e54b90: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3165;

    // 0x140e54b9a: mov rdx, r10
    rdx = v9594;

    // 0x140e54bb9: imul rsi, rdi
    rsi = v9614;

    // 0x140e54bed: add rax, r8
    rax = v9696;

    // 0x140e54c1d: imul rsi, rdi
    rsi = v9735;

    // 0x140e54c34: mov r10, r9
    r10 = v9592;

    // 0x140e54c41: add rdx, rcx
    rdx = v9800;

    // 0x140e54c51: mov r9, qword ptr [rbp - 0x48]
    r9 = v2913;

    // 0x140e54c65: imul rcx, rdi
    rcx = v9841;

    // 0x140e54c7c: mov rdi, r14
    rdi = v9241;

    // 0x140e54c9d: mov r13, qword ptr [rbp - 0x30]
    r13 = v6712;

    // 0x140e54ca1: mov r10, r13
    r10 = v9911;

    // 0x140e54ca4: xor r10, r9
    r10 = v9909;

    // 0x140e54cab: mov rcx, r10
    rcx = v9922;

    // 0x140e54cb2: mov r8, r10
    r8 = v9922;

    // 0x140e54cc9: mov r11, r13
    r11 = v9911;

    // 0x140e54ccc: xor r11, r10
    r11 = v9958;

    // 0x140e54cd3: mov rcx, r11
    rcx = v9969;

    // 0x140e54cda: mov rbx, r11
    rbx = v9969;

    // 0x140e54cef: mov r14, rbx
    r14 = v10009;

    // 0x140e54cfc: mov r10, r13
    r10 = v9911;

    // 0x140e54cff: xor r10, r9
    r10 = v10015;

    // 0x140e54d06: mov rcx, r10
    rcx = v10026;

    // 0x140e54d0d: mov r11, r10
    r11 = v10026;

    // 0x140e54d14: shr r11, cl
    r11 = v10041;

    // 0x140e54d38: mov r11, r13
    r11 = v9911;

    // 0x140e54d3b: xor r11, r9
    r11 = v10082;

    // 0x140e54d42: mov rcx, r11
    rcx = v10093;

    // 0x140e54d49: mov rbx, r11
    rbx = v10093;

    // 0x140e54dbf: mov r11, r13
    r11 = v9911;

    // 0x140e54dc2: xor r11, r10
    r11 = v10253;

    // 0x140e54dc9: mov rcx, r11
    rcx = v10264;

    // 0x140e54dd0: mov r15, r11
    r15 = v10264;

    // 0x140e54e0a: mov r14, qword ptr [rbp - 0x100]
    r14 = v3191;

    // 0x140e54e11: mov r10, r14
    r10 = v10345;

    // 0x140e54e14: xor r10, r8
    r10 = v10343;

    // 0x140e54e1b: mov rcx, r10
    rcx = v10356;

    // 0x140e54e22: mov r11, r10
    r11 = v10356;

    // 0x140e54e36: mov r15, r14
    r15 = v10345;

    // 0x140e54e39: xor r15, rbx
    r15 = v10385;

    // 0x140e54e40: mov rcx, r15
    rcx = v10396;

    // 0x140e54e47: mov r12, r15
    r12 = v10396;

    // 0x140e54e79: mov rbx, r14
    rbx = v10345;

    // 0x140e54e7c: xor rbx, r10
    rbx = v10463;

    // 0x140e54e83: mov rcx, rbx
    rcx = v10474;

    // 0x140e54e8a: mov r15, rbx
    r15 = v10474;

    // 0x140e54eaf: mov r12, qword ptr [rbp - 0x68]
    r12 = v3302;

    // 0x140e54eb6: mov r10, qword ptr [rbp - 0x38]
    r10 = v2864;

    // 0x140e54ecb: sub r15, r9
    r15 = v10558;

    // 0x140e54edf: mov rax, qword ptr [rcx + rax]
    rax = v9271;

    // 0x140e54ef1: mov rax, qword ptr [rax + rdx]
    rax = v9271;

    // 0x140e54f09: mov r8, r14
    r8 = v10345;

    // 0x140e54f0c: xor r8, rdx
    r8 = v10611;

    // 0x140e54f13: mov rcx, r8
    rcx = v10622;

    // 0x140e54f1a: mov rbx, r8
    rbx = v10622;

    // 0x140e54f2e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9890;

    // 0x140e54f3d: mov rcx, r10
    rcx = v10538;

    // 0x140e54f5f: mov rdi, rdx
    rdi = v10709;

    // 0x140e54f70: mov rdx, r14
    rdx = v10345;

    // 0x140e54f73: xor rdx, rax
    rdx = v10729;

    // 0x140e54f7a: mov rcx, rdx
    rcx = v10740;

    // 0x140e54f81: mov rsi, rdx
    rsi = v10740;

    // 0x140e54f99: add r15, r9
    r15 = v10530;

    // 0x140e54f9c: mov rax, rsi
    rax = v10780;

    // 0x140e54f9f: sub rax, r15
    rax = v10806;

    // 0x140e54fb9: mov rsi, r13
    rsi = v9911;

    // 0x140e54fbc: xor rsi, rax
    rsi = v10826;

    // 0x140e54fc3: mov rcx, rsi
    rcx = v10837;

    // 0x140e54fca: mov rdx, rsi
    rdx = v10837;

    // 0x140e54fd8: add r10, r15
    r10 = v10798;

    // 0x140e54fec: mov rdi, r13
    rdi = v9911;

    // 0x140e54fef: xor rdi, rsi
    rdi = v10889;

    // 0x140e54ff6: mov rcx, rdi
    rcx = v10900;

    // 0x140e54ffd: mov rax, rdi
    rax = v10900;

    // 0x140e5501b: mov rdi, r13
    rdi = v9911;

    // 0x140e5501e: xor rdi, rsi
    rdi = v10947;

    // 0x140e55025: mov rcx, rdi
    rcx = v10958;

    // 0x140e5502c: mov r9, rdi
    r9 = v10958;

    // 0x140e5505d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2883;

    // 0x140e55071: sub rbx, r10
    rbx = v11034;

    // 0x140e55093: mov rdi, r13
    rdi = v9911;

    // 0x140e55096: xor rdi, rsi
    rdi = v11077;

    // 0x140e5509d: mov rcx, rdi
    rcx = v11088;

    // 0x140e550a4: mov r9, rdi
    r9 = v11088;

    // 0x140e550d3: mov r14, rsi
    r14 = v11151;

    // 0x140e550e4: xor r13, rsi
    r13 = v11171;

    // 0x140e550eb: mov rcx, r13
    rcx = v11180;

    // 0x140e550f2: mov rdx, r13
    rdx = v11180;

    // 0x140e55106: sub rdx, r10
    rdx = v11220;

    // 0x140e55109: sub rdx, rbx
    rdx = v11227;

    // 0x140e55116: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3100;

    // 0x140e5511d: mov rdi, r8
    rdi = v11245;

    // 0x140e55120: xor rdi, rsi
    rdi = t38;

    // 0x140e55123: imul rdi, rsi
    rdi = t39;

    // 0x140e55127: mov rcx, rdi
    rcx = v11256;

    // 0x140e5512a: shr rcx, 0x3c
    rcx = t40;

    // 0x140e5512e: mov rax, rdi
    rax = v11256;

    // 0x140e55131: shr rax, 0x20
    rax = t41;

    // 0x140e55135: shr rax, cl
    rax = t42;

    // 0x140e55145: xor rax, rdi
    rax = t43;

    // 0x140e55148: imul rax, rsi
    rax = t44;

    // 0x140e55156: mov rdi, r8
    rdi = v11245;

    // 0x140e55159: xor rdi, rdx
    rdi = t45;

    // 0x140e5515c: imul rdi, rdx
    rdi = t46;

    // 0x140e55160: mov rcx, rdi
    rcx = v11317;

    // 0x140e55163: shr rcx, 0x3c
    rcx = t47;

    // 0x140e55167: mov rsi, rdi
    rsi = v11317;

    // 0x140e5516a: shr rsi, 0x20
    rsi = t48;

    // 0x140e5516e: shr rsi, cl
    rsi = t49;

    // 0x140e55171: xor rsi, rdi
    rsi = t50;

    // 0x140e55174: imul rsi, rdx
    rsi = t51;

    // 0x140e55178: xor rax, rsi
    rax = t52;

    // 0x140e55185: mov rdi, r8
    rdi = v11245;

    // 0x140e55188: xor rdi, rdx
    rdi = t53;

    // 0x140e5518b: imul rdi, rdx
    rdi = t54;

    // 0x140e5518f: mov rcx, rdi
    rcx = v11375;

    // 0x140e55192: shr rcx, 0x3c
    rcx = t55;

    // 0x140e55196: mov r11, rdi
    r11 = v11375;

    // 0x140e55199: shr r11, 0x20
    r11 = t56;

    // 0x140e5519d: shr r11, cl
    r11 = t57;

    // 0x140e551aa: xor rcx, rax
    rcx = t58;

    // 0x140e551ad: xor r11, rdi
    r11 = t59;

    // 0x140e551b0: imul r11, rdx
    r11 = t60;

    // 0x140e551b4: xor r11, rsi
    r11 = t61;

    // 0x140e551c1: xor r9, r11
    r9 = t62;

    // 0x140e551c4: or r9, rcx
    r9 = t63;

    // 0x140e551d1: mov rdx, r8
    rdx = v11245;

    // 0x140e551d4: xor rdx, rax
    rdx = t64;

    // 0x140e551d7: imul rdx, rax
    rdx = t65;

    // 0x140e551db: mov rcx, rdx
    rcx = v11458;

    // 0x140e551de: shr rcx, 0x3c
    rcx = t66;

    // 0x140e551e2: mov rdi, rdx
    rdi = v11458;

    // 0x140e551e5: shr rdi, 0x20
    rdi = t67;

    // 0x140e551e9: shr rdi, cl
    rdi = t68;

    // 0x140e551ec: xor rdi, rdx
    rdi = t69;

    // 0x140e551ef: imul rdi, rax
    rdi = t70;

    // 0x140e551f3: xor rdi, rsi
    rdi = t71;

    // 0x140e55200: xor rcx, rdi
    rcx = t72;

    // 0x140e5520b: add rax, r10
    rax = v10870;

    // 0x140e5520e: mov r11, qword ptr [rbp - 0x60]
    r11 = v2831;

    // 0x140e55215: mov r15, r12
    r15 = v10534;

    // 0x140e55225: sub rdx, rax
    rdx = v11541;

    // 0x140e55228: add rax, qword ptr [rbp - 0xf0]
    rax = v3087;

    // 0x140e55237: add rax, rdx
    rax = v11551;

    // 0x140e5523a: or rcx, r9
    rcx = t73;

    // 0x140e55242: sete cl
    rcx = t74;

    // 0x140e55248: mov r11, rcx
    r11 = v11584;

    // 0x140e55255: mov r9, r8
    r9 = v11245;

    // 0x140e55258: xor r9, rdi
    r9 = t75;

    // 0x140e5525b: imul r9, rdi
    r9 = t76;

    // 0x140e5525f: mov rcx, r9
    rcx = v11604;

    // 0x140e55262: shr rcx, 0x3c
    rcx = t77;

    // 0x140e55266: mov r12, r9
    r12 = v11604;

    // 0x140e55269: shr r12, 0x20
    r12 = t78;

    // 0x140e5526d: shr r12, cl
    r12 = t79;

    // 0x140e55270: xor r12, r9
    r12 = t80;

    // 0x140e55273: imul r12, rdi
    r12 = t81;

    // 0x140e55277: xor r12, rsi
    r12 = t82;

    // 0x140e5527e: mov rcx, r12
    rcx = v11644;

    // 0x140e55281: sub rcx, r10
    rcx = v11662;

    // 0x140e55284: sub rcx, rbx
    rcx = v11664;

    // 0x140e55287: sub rcx, r13
    rcx = v11672;

    // 0x140e5528a: sub rcx, rdx
    rcx = v11680;

    // 0x140e55297: add rdx, rcx
    rdx = t83;

    // 0x140e552a5: add rdx, rax
    rdx = v11565;

    // 0x140e552a8: mov rdi, rdx
    rdi = v11721;

    // 0x140e552af: mov rbx, r15
    rbx = v11532;

    // 0x140e552bc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11044;

    // 0x140e552cc: mov r12, qword ptr [rbp - 0x70]
    r12 = v10581;

    // 0x140e552d0: mov rax, r12
    rax = v11783;

    // 0x140e552d6: sub r8, rax
    r8 = t84;

    // 0x140e552e1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11151;

    // 0x140e552e5: or rcx, qword ptr [rbp - 0x48]
    rcx = v10709;

    // 0x140e552f0: or r13, rcx
    r13 = v11804;

    // 0x140e552f3: mov r10, r14
    r10 = v11559;

    // 0x140e552f6: or r10, r11
    r10 = v11591;

    // 0x140e552f9: mov rcx, r13
    rcx = v11831;

    // 0x140e552fc: or rcx, r10
    rcx = v11847;

    // 0x140e552ff: imul r8, rcx
    r8 = v11794;

    // 0x140e55303: mov r14, rcx
    r14 = v11849;

    // 0x140e55306: add r8, rax
    r8 = t85;

    // 0x140e55309: mov r15, qword ptr [rbp - 0x120]
    r15 = v2673;

    // 0x140e55317: mov r11, qword ptr [rbp - 0x128]
    r11 = v3152;

    // 0x140e5531e: mov eax, r11d
    rax = t86;

    // 0x140e55321: and eax, 0x418a83f6
    rax = t87;

    // 0x140e55326: add eax, eax
    rax = t88;

    // 0x140e55332: lea r8, [r11 + rdi]
    r8 = t89;

    // 0x140e55336: mov r9, r8
    r9 = v11918;

    // 0x140e55339: sub r8, rax
    r8 = t90;

    // 0x140e55346: and r9, rcx
    r9 = t91;

    // 0x140e55349: mov rdx, r11
    rdx = v11894;

    // 0x140e5534c: shr rdx, 0x22
    rdx = t92;

    // 0x140e55350: mov rax, r11
    rax = v11894;

    // 0x140e55353: shr rax, 0x21
    rax = t93;

    // 0x140e55357: and eax, 0x2709d22d
    rax = t94;

    // 0x140e5535f: adc edx, 0
    rdx = t95;

    // 0x140e55362: and r8, rcx
    r8 = t96;

    // 0x140e55368: sbb edx, eax
    rdx = t97;

    // 0x140e5536a: add edx, 0x1384e916
    rdx = t98;

    // 0x140e55370: shl rdx, 0x22
    rdx = t99;

    // 0x140e55374: or rdx, r8
    rdx = t100;

    // 0x140e55377: mov rax, qword ptr [rbp - 0x130]
    rax = v3113;

    // 0x140e5537e: sub rax, rdx
    rax = t101;

    // 0x140e55388: imul rax, r14
    rax = v12031;

    // 0x140e5538c: add rax, rdx
    rax = t102;

    // 0x140e55393: mov rax, qword ptr [rbp - 0x138]
    rax = v3126;

    // 0x140e5539a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9551;

    // 0x140e553a8: add rsi, rax
    rsi = v12073;

    // 0x140e553af: mov rax, r12
    rax = v11783;

    // 0x140e553b2: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3139;

    // 0x140e553b9: sub rax, rdi
    rax = t103;

    // 0x140e553c0: add rax, rdi
    rax = v12110;

    // 0x140e553c7: mov rax, r11
    rax = v11894;

    // 0x140e553ca: sub rax, rdx
    rax = t104;

    // 0x140e553cd: imul rax, r13
    rax = v12145;

    // 0x140e553d1: add rax, rdx
    rax = t105;

    // 0x140e553d4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9534;

    // 0x140e553d8: sub rdx, rax
    rdx = t106;

    // 0x140e553df: add rdx, rax
    rdx = v12157;

    // 0x140e553e9: mov rax, qword ptr [rbp - 0xc0]
    rax = v2792;

    // 0x140e55402: add rdx, rax
    rdx = v12198;

    // 0x140e5540c: mov rax, r12
    rax = v11783;

    // 0x140e55420: mov rdx, r12
    rdx = v11783;

    // 0x140e5542d: mov rax, qword ptr [rbp - 0x148]
    rax = v3178;

    // 0x140e55434: sub rax, rdx
    rax = t107;

    // 0x140e55437: imul rax, r14
    rax = v12290;

    // 0x140e5543b: add rax, rdx
    rax = t108;

    // 0x140e5545f: mov r9, qword ptr [rbp - 0x100]
    r9 = v3191;

    // 0x140e55466: lea rdi, [rdx + r9]
    rdi = v12332;

    // 0x140e5546a: imul rdi, r13
    rdi = v12342;

    // 0x140e5547c: add r8, rdx
    r8 = v12332;

    // 0x140e55496: add rax, r8
    rax = v12388;

    // 0x140e554a0: mov rax, qword ptr [rbp - 0x150]
    rax = v3204;

    // 0x140e554a7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9570;

    // 0x140e554ab: sub rdx, rax
    rdx = t109;

    // 0x140e554b2: add rdx, rax
    rdx = v12411;

    // 0x140e554bc: mov rax, qword ptr [rbp - 0x158]
    rax = v3217;

    // 0x140e554c3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9500;

    // 0x140e554c7: sub rdx, rax
    rdx = t110;

    // 0x140e554ce: add rdx, rax
    rdx = v12446;

    // 0x140e554d8: mov r9, qword ptr [rbp - 0x88]
    r9 = v10171;

    // 0x140e554df: add r9, qword ptr [rbp - 0xe8]
    r9 = t111;

    // 0x140e554f7: mov rcx, qword ptr [rbp - 8]
    rcx = v10325;

    // 0x140e554ff: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10780;

    // 0x140e55503: sub rdx, r8
    rdx = v12507;

    // 0x140e55513: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10709;

    // 0x140e55533: add rsi, rbx
    rsi = v12539;

    // 0x140e55536: mov rax, qword ptr [rbp - 0x80]
    rax = v10540;

    // 0x140e5553e: sub rbx, rsi
    rbx = v12535;

    // 0x140e5554b: add r13, rbx
    r13 = v12563;

    // 0x140e55552: add r8, qword ptr [rbp - 0xf0]
    r8 = v3087;

    // 0x140e55559: lea r14, [r8 + r11]
    r14 = v12577;

    // 0x140e5556a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11044;

    // 0x140e55572: sub rbx, r13
    rbx = v12555;

    // 0x140e5557f: add r12, rbx
    r12 = v12611;

    // 0x140e55586: or rdi, rax
    rdi = v12549;

    // 0x140e55589: or rdi, rcx
    rdi = v12501;

    // 0x140e5558c: or rdi, qword ptr [rbp - 0xb8]
    rdi = v11813;

    // 0x140e55597: mov rax, qword ptr [rbp - 0x20]
    rax = v10190;

    // 0x140e5559b: sub rax, rdi
    rax = v12650;

    // 0x140e5559e: add rdi, qword ptr [rbp - 0x58]
    rdi = v10151;

    // 0x140e555b3: add r9, rax
    r9 = v12670;

    // 0x140e555bd: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3230;

    // 0x140e555c4: mov r9, qword ptr [rbp - 0x10]
    r9 = v9517;

    // 0x140e555c8: sub r9, rdi
    r9 = t112;

    // 0x140e555cf: add r9, rdi
    r9 = v12701;

    // 0x140e555d9: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3243;

    // 0x140e555e0: mov rax, qword ptr [rbp - 0x90]
    rax = v10596;

    // 0x140e555e7: sub rdi, rax
    rdi = t113;

    // 0x140e555ea: imul rdi, qword ptr [rbp - 0xe0]
    rdi = v12740;

    // 0x140e555f2: add rdi, rax
    rdi = t114;

    // 0x140e555ff: sub rax, r11
    rax = v12771;

    // 0x140e55602: sub rax, rdx
    rax = v12779;

    // 0x140e55612: add rdx, r14
    rdx = v12585;

    // 0x140e55626: add rdi, rcx
    rdi = v12815;

    // 0x140e5563e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3087;

    // 0x140e55666: add rcx, rdx
    rcx = v12881;

    // 0x140e5567a: add rcx, qword ptr [rbp - 0x60]
    rcx = t115;

    // 0x140e55686: mov rax, qword ptr [rbp - 0xf8]
    rax = v3165;

    // 0x140e55690: add rdi, rcx
    rdi = v12924;

    // 0x140e556be: sub rbx, r12
    rbx = v12603;

    // 0x140e556cb: add rdi, rbx
    rdi = v12977;

    // 0x140e556d3: sub rbx, rdi
    rbx = v12969;

    // 0x140e556e0: add r8, rbx
    r8 = v12999;

    // 0x140e556e7: add rcx, rax
    rcx = v12922;

    // 0x140e556ea: add rcx, rsi
    rcx = v13013;

    // 0x140e556ed: add rcx, r13
    rcx = v13021;

    // 0x140e556f0: add rcx, r12
    rcx = v13029;

    // 0x140e556f3: add rcx, rdi
    rcx = v13037;

    // 0x140e556f6: add rcx, r8
    rcx = v13045;

    // 0x140e55700: mov r12, r15
    r12 = v11870;

    // 0x140e5570a: pop rbp
    rbp = v2057;

    // 0x140e537ba: mov rbp, rsp
    rbp = v13092;

    // 0x140e537c4: mov r9, qword ptr [r12 + 0xa8]
    r9 = v12210;

    // 0x140e537cc: mov r10, qword ptr [r12 + 0x150]
    r10 = v12682;

    // 0x140e537d4: mov r11, qword ptr [r12 + 0x198]
    r11 = v12827;

    // 0x140e537e3: mov rdi, rcx
    rdi = v13120;

    // 0x140e537e6: mov rsi, rcx
    rsi = v13120;

    // 0x140e537ec: mov r14, rdi
    r14 = v13126;

    // 0x140e5387a: mov rsi, rdx
    rsi = v13275;

    // 0x140e5387d: imul rsi, r15
    rsi = v13283;

    // 0x140e538ae: sub rdx, r8
    rdx = v13324;

    // 0x140e538b1: add rcx, r8
    rcx = v13340;

    // 0x140e538b8: add rcx, rdx
    rcx = v13360;

    // 0x140e538be: or rax, rbx
    rax = v13380;

    // 0x140e538c5: imul rax, r14
    rax = v13134;

    // 0x140e538c9: mov rdx, qword ptr [r12]
    rdx = v11729;

    // 0x140e538d4: mov rdx, qword ptr [r12 + 8]
    rdx = v11862;

    // 0x140e538e0: mov rdx, qword ptr [r12 + 0x30]
    rdx = v12054;

    // 0x140e538ec: mov rdx, qword ptr [r12 + 0x48]
    rdx = v12089;

    // 0x140e538f8: mov rdx, qword ptr [r12 + 0x50]
    rdx = v12124;

    // 0x140e53904: mov rdx, qword ptr [r12 + 0x88]
    rdx = v12179;

    // 0x140e53913: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140e53922: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v12302;

    // 0x140e53931: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v12392;

    // 0x140e53940: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v12427;

    // 0x140e5394f: mov rdx, qword ptr [r12 + 0x120]
    rdx = v12462;

    // 0x140e5395e: mov rdx, qword ptr [r12 + 0x158]
    rdx = v12717;

    // 0x140e5396d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v12752;

    // 0x140e539b0: mov r9, r11
    r9 = v13118;

    // 0x140e539c7: mov rcx, r14
    rcx = v13134;

    // 0x140e539e5: mov r14, rcx
    r14 = v13678;

    // 0x140e539e8: mov r11, r15
    r11 = v13186;

    // 0x140e539ef: imul r14, r15
    r14 = v13697;

    // 0x140e539f3: mov rax, rdx
    rax = v13636;

    // 0x140e53a07: sub rcx, rax
    rcx = v13741;

    // 0x140e53a0a: mov r15, rcx
    r15 = v13749;

    // 0x140e53a2e: add r14, rax
    r14 = v13799;

    // 0x140e53a42: mov rcx, qword ptr [rbp - 0x48]
    rcx = v13235;

    // 0x140e53a56: mov rcx, rax
    rcx = v13847;

    // 0x140e53a59: imul rcx, r11
    rcx = v13855;

    // 0x140e53a8e: sub rax, rsi
    rax = v13896;

    // 0x140e53a91: add rdi, rsi
    rdi = v13912;

    // 0x140e53a9c: add rdi, rax
    rdi = v13932;

    // 0x140e53a9f: mov rax, r8
    rax = v13593;

    // 0x140e53aa4: mov r8, qword ptr [rbp - 0x10]
    r8 = v13578;

    // 0x140e53ab5: mov rdx, rax
    rdx = v13963;

    // 0x140e53abb: mov r13, rcx
    r13 = v13969;

    // 0x140e53ae3: mov rax, rdx
    rax = v13985;

    // 0x140e53b09: mov r15, r13
    r15 = v13989;

    // 0x140e53b4a: mov r11, qword ptr [rbp - 0x28]
    r11 = v13985;

    // 0x140e53b54: mov r11, qword ptr [rbp - 0x10]
    r11 = v13578;

    // 0x140e53b84: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14010;

    // 0x140e53bd0: mov rcx, rsi
    rcx = v14328;

    // 0x140e53be4: mov rdi, rsi
    rdi = v14328;

    // 0x140e53bfe: mov rcx, r8
    rcx = v14324;

    // 0x140e53c20: or rax, rdx
    rax = v14530;

    // 0x140e53c58: mov r13, r11
    r13 = v14644;

    // 0x140e53c6c: or rax, r13
    rax = v14654;

    // 0x140e53cb1: or rax, rcx
    rax = v14759;

    // 0x140e53cbe: mov rdi, rax
    rdi = v14775;

    // 0x140e53cc1: xor rdi, rsi
    rdi = v14782;

    // 0x140e53cc8: mov rcx, rdi
    rcx = v14793;

    // 0x140e53ccf: mov rdx, rdi
    rdx = v14793;

    // 0x140e53cea: mov r8, rax
    r8 = v14775;

    // 0x140e53ced: xor r8, rdi
    r8 = v14833;

    // 0x140e53cf4: mov rcx, r8
    rcx = v14844;

    // 0x140e53cfb: mov rsi, r8
    rsi = v14844;

    // 0x140e53d19: mov r8, rax
    r8 = v14775;

    // 0x140e53d1c: xor r8, rdi
    r8 = v14891;

    // 0x140e53d23: mov rcx, r8
    rcx = v14902;

    // 0x140e53d2a: mov r11, r8
    r11 = v14902;

    // 0x140e53d5a: or rdi, rcx
    rdi = v14933;

    // 0x140e53d6b: xor rax, rdi
    rax = v14983;

    // 0x140e53d72: mov rcx, rax
    rcx = v14992;

    // 0x140e53d79: mov r8, rax
    r8 = v14992;

    // 0x140e53da8: mov rdx, rax
    rdx = v15053;

    // 0x140e53dab: imul rdx, qword ptr [rbp - 8]
    rdx = v14027;

    // 0x140e53db7: mov rax, qword ptr [rbp - 0x18]
    rax = v13134;

    // 0x140e53dc2: mov rcx, rax
    rcx = v15090;

    // 0x140e53dc5: imul rcx, qword ptr [rbp - 0x38]
    rcx = v15109;

    // 0x140e53dd1: mov rax, qword ptr [rbp - 0xe8]
    rax = v13116;

    // 0x140e53deb: mov r15, qword ptr [rbp - 0x10]
    r15 = v13578;

    // 0x140e53e05: mov r14, qword ptr [rbp - 0x28]
    r14 = v13985;

    // 0x140e53e1e: mov rdi, qword ptr [rbp - 0x108]
    rdi = v13989;

    // 0x140e53eb2: add rax, qword ptr [rbp - 0xd0]
    rax = v14530;

    // 0x140e53eb9: mov r10, qword ptr [rbp - 0xc8]
    r10 = v14328;

    // 0x140e53ed2: mov r8, qword ptr [rbp - 0x80]
    r8 = v14471;

    // 0x140e53edd: mov rdi, qword ptr [rbp - 0x70]
    rdi = v14324;

    // 0x140e53ef2: mov r11, rdi
    r11 = v15560;

    // 0x140e53f0e: mov r9, r8
    r9 = v15614;

    // 0x140e53f22: or rax, r9
    rax = v15624;

    // 0x140e53f63: or rax, rcx
    rax = v15723;

    // 0x140e53f70: mov r8, rax
    r8 = v15739;

    // 0x140e53f73: xor r8, rdx
    r8 = v15746;

    // 0x140e53f7a: mov rcx, r8
    rcx = v15757;

    // 0x140e53f81: mov rsi, r8
    rsi = v15757;

    // 0x140e53f88: shr rsi, cl
    rsi = v15772;

    // 0x140e53f9c: mov r9, rax
    r9 = v15739;

    // 0x140e53f9f: xor r9, r8
    r9 = v15797;

    // 0x140e53fa6: mov rcx, r9
    rcx = v15808;

    // 0x140e53fad: mov rdx, r9
    rdx = v15808;

    // 0x140e53fcb: mov r9, rax
    r9 = v15739;

    // 0x140e53fce: xor r9, r8
    r9 = v15855;

    // 0x140e53fd5: mov rcx, r9
    rcx = v15866;

    // 0x140e53fdc: mov r10, r9
    r10 = v15866;

    // 0x140e5400c: or r8, rcx
    r8 = v15897;

    // 0x140e5401c: xor rax, r8
    rax = v15947;

    // 0x140e54023: mov rcx, rax
    rcx = v15956;

    // 0x140e5402a: mov r9, rax
    r9 = v15956;

    // 0x140e54058: mov rax, r15
    rax = v16017;

    // 0x140e5405b: imul rax, qword ptr [rbp - 8]
    rax = v14027;

    // 0x140e54067: mov rdx, qword ptr [rbp - 0x110]
    rdx = v15111;

    // 0x140e54071: mov rcx, qword ptr [rbp - 0x78]
    rcx = v15090;

    // 0x140e54078: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v13205;

    // 0x140e54083: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v15136;

    // 0x140e5408a: add rdx, rax
    rdx = v16064;

    // 0x140e5408d: sub rcx, rax
    rcx = v16050;

    // 0x140e54090: mov r12, qword ptr [rbp - 0x60]
    r12 = v13153;

    // 0x140e540a9: mov r9, qword ptr [rbp - 0x68]
    r9 = v13624;

    // 0x140e540b7: mov r13, qword ptr [rbp - 0xc0]
    r13 = v13114;

    // 0x140e540c1: mov rsi, rax
    rsi = v16116;

    // 0x140e540d4: mov r14, qword ptr [rbp - 0x20]
    r14 = v15053;

    // 0x140e540d8: imul rsi, r14
    rsi = v16136;

    // 0x140e540e0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v13235;

    // 0x140e540f7: mov r9, rax
    r9 = v16116;

    // 0x140e5410d: imul r10, r15
    r10 = v16191;

    // 0x140e5411e: mov r9, rdx
    r9 = v16162;

    // 0x140e54121: mov r11, qword ptr [rbp - 0x38]
    r11 = v13186;

    // 0x140e54125: imul r9, r11
    r9 = v16221;

    // 0x140e5413f: sub rdx, r8
    rdx = v16261;

    // 0x140e54142: add rcx, r8
    rcx = v16269;

    // 0x140e54149: add rcx, rdx
    rcx = v16289;

    // 0x140e5415d: mov rdx, qword ptr [rbp - 8]
    rdx = v14027;

    // 0x140e54161: mov rcx, rdx
    rcx = v16324;

    // 0x140e54178: mov rsi, rdx
    rsi = v16324;

    // 0x140e5418c: imul rdx, r15
    rdx = v16358;

    // 0x140e5419b: mov r9, r14
    r9 = v16144;

    // 0x140e5419e: imul rcx, r14
    rcx = v16338;

    // 0x140e541a2: mov r8, qword ptr [rbp - 0x30]
    r8 = v13678;

    // 0x140e541b3: mov rsi, r8
    rsi = v16397;

    // 0x140e541b6: imul rsi, r11
    rsi = v16421;

    // 0x140e541c7: sub r8, rdx
    r8 = v16435;

    // 0x140e541ca: mov r14, r8
    r14 = v16455;

    // 0x140e541cd: add rcx, rdx
    rcx = v16443;

    // 0x140e541da: mov r12, qword ptr [rbp - 0x68]
    r12 = v13624;

    // 0x140e541e1: mov rdi, rax
    rdi = v16116;

    // 0x140e541f4: imul rdi, r9
    rdi = v16496;

    // 0x140e541fc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v13235;

    // 0x140e54226: imul r10, r15
    r10 = v16547;

    // 0x140e54237: mov r9, rsi
    r9 = v16520;

    // 0x140e5423a: imul r9, r11
    r9 = v16577;

    // 0x140e54254: sub rsi, rax
    rsi = v16615;

    // 0x140e54257: add rdx, rax
    rdx = v16623;

    // 0x140e5425a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v13153;

    // 0x140e54262: add rdx, rsi
    rdx = v16643;

    // 0x140e54265: mov rsi, qword ptr [rbp - 0x28]
    rsi = v16311;

    // 0x140e5426c: mov r10, qword ptr [rbp - 0x40]
    r10 = v16088;

    // 0x140e542ad: mov rdi, qword ptr [rbp - 8]
    rdi = v14027;

    // 0x140e542c5: mov r15, rsi
    r15 = v16665;

    // 0x140e5432a: mov r11, qword ptr [rbp - 0x40]
    r11 = v16088;

    // 0x140e54335: mov r11, qword ptr [rbp - 0x28]
    r11 = v16311;

    // 0x140e5433d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v16671;

    // 0x140e54363: mov rax, qword ptr [rbp - 0x30]
    rax = v16725;

    // 0x140e543ae: mov rax, rdx
    rax = v17038;

    // 0x140e543c0: mov r8, rdx
    r8 = v17038;

    // 0x140e543ec: or r15, rdx
    r15 = v17236;

    // 0x140e54430: mov r8, rax
    r8 = v17359;

    // 0x140e54437: or r15, r8
    r15 = v17369;

    // 0x140e5447c: or r15, rax
    r15 = v17474;

    // 0x140e54489: mov rdx, r15
    rdx = v17481;

    // 0x140e5448c: xor rdx, rax
    rdx = v17488;

    // 0x140e54493: mov rcx, rdx
    rcx = v17499;

    // 0x140e5449a: mov r11, rdx
    r11 = v17499;

    // 0x140e544b5: mov rsi, r15
    rsi = v17481;

    // 0x140e544b8: xor rsi, rdx
    rsi = v17539;

    // 0x140e544bf: mov rcx, rsi
    rcx = v17550;

    // 0x140e544c6: mov rax, rsi
    rax = v17550;

    // 0x140e544cd: shr rax, cl
    rax = v17565;

    // 0x140e544e4: mov rsi, r15
    rsi = v17481;

    // 0x140e544e7: xor rsi, rdx
    rsi = v17597;

    // 0x140e544ee: mov rcx, rsi
    rcx = v17608;

    // 0x140e544f5: mov rdi, rsi
    rdi = v17608;

    // 0x140e54525: or rax, rcx
    rax = v17639;

    // 0x140e54535: xor r15, rax
    r15 = v17689;

    // 0x140e5453c: mov rcx, r15
    rcx = v17698;

    // 0x140e54543: mov rsi, r15
    rsi = v17698;

    // 0x140e54575: mov rax, qword ptr [rbp - 0x10]
    rax = v16772;

    // 0x140e54579: imul rax, rcx
    rax = v17784;

    // 0x140e54581: mov rcx, qword ptr [rbp - 0x58]
    rcx = v16742;

    // 0x140e5458f: mov rax, qword ptr [rbp - 0x18]
    rax = v13134;

    // 0x140e545a3: mov rdx, rax
    rdx = v17834;

    // 0x140e545bf: mov rax, qword ptr [rbp - 8]
    rax = v14027;

    // 0x140e545da: imul rdx, qword ptr [rbp - 0x38]
    rdx = v17842;

    // 0x140e545e3: mov r15, qword ptr [rbp - 0x40]
    r15 = v16088;

    // 0x140e54611: mov r10, qword ptr [rbp - 0x28]
    r10 = v16311;

    // 0x140e54623: mov r8, qword ptr [rbp - 0x50]
    r8 = v16671;

    // 0x140e54699: mov rcx, r10
    rcx = v18091;

    // 0x140e546b3: add rdx, qword ptr [rbp - 0x70]
    rdx = v17236;

    // 0x140e546b7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v17034;

    // 0x140e546cc: mov r8, qword ptr [rbp - 0x78]
    r8 = v17181;

    // 0x140e546d6: mov r9, qword ptr [rbp - 0x80]
    r9 = v17038;

    // 0x140e54713: mov rbx, r8
    rbx = v18389;

    // 0x140e5471a: or rdx, rbx
    rdx = v18399;

    // 0x140e5475a: or rdx, rax
    rdx = v18498;

    // 0x140e54767: mov rdi, rdx
    rdi = v18505;

    // 0x140e5476a: xor rdi, rax
    rdi = v18512;

    // 0x140e54771: mov rcx, rdi
    rcx = v18523;

    // 0x140e54778: mov rsi, rdi
    rsi = v18523;

    // 0x140e54793: mov r8, rdx
    r8 = v18505;

    // 0x140e54796: xor r8, rdi
    r8 = v18563;

    // 0x140e5479d: mov rcx, r8
    rcx = v18574;

    // 0x140e547a4: mov rax, r8
    rax = v18574;

    // 0x140e547c2: mov r8, rdx
    r8 = v18505;

    // 0x140e547c5: xor r8, rdi
    r8 = v18621;

    // 0x140e547cc: mov rcx, r8
    rcx = v18632;

    // 0x140e547d3: mov r9, r8
    r9 = v18632;

    // 0x140e54803: or rdi, rcx
    rdi = v18663;

    // 0x140e54814: xor rdx, rdi
    rdx = v18713;

    // 0x140e5481b: mov rcx, rdx
    rcx = v18722;

    // 0x140e54822: mov r8, rdx
    r8 = v18722;

    // 0x140e54850: mov r10, qword ptr [rbp - 0xd0]
    r10 = v17857;

    // 0x140e54857: mov rax, r10
    rax = v18802;

    // 0x140e54861: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v17887;

    // 0x140e54868: imul rdx, rcx
    rdx = v18814;

    // 0x140e54879: mov rdi, qword ptr [rbp - 8]
    rdi = v17906;

    // 0x140e5488d: mov r9, qword ptr [rbp - 0xe8]
    r9 = v13116;

    // 0x140e5489b: mov r11, qword ptr [rbp - 0x18]
    r11 = v17834;

    // 0x140e548a2: mov r14, qword ptr [rbp - 0x10]
    r14 = v17786;

    // 0x140e548ac: mov r13, qword ptr [rbp - 0xa8]
    r13 = v13205;

    // 0x140e548b7: sub r11, rsi
    r11 = v18870;

    // 0x140e548ba: add r14, rsi
    r14 = v18888;

    // 0x140e548bd: mov r12, qword ptr [rbp - 0x60]
    r12 = v13153;

    // 0x140e54953: imul rdx, qword ptr [rbp - 0x20]
    rdx = v19169;

    // 0x140e54958: mov rax, r9
    rax = v18850;

    // 0x140e5496e: imul rdi, rcx
    rdi = v19201;

    // 0x140e54979: mov rcx, r9
    rcx = v19213;

    // 0x140e54988: mov rax, rcx
    rax = v19233;

    // 0x140e5498b: imul rax, qword ptr [rbp - 0x38]
    rax = v19249;

    // 0x140e5499d: add rsi, rdi
    rsi = v19255;

    // 0x140e549a0: sub rcx, rdi
    rcx = v19271;

    // 0x140e54a2a: mov r14, qword ptr [rbp - 0x68]
    r14 = v13624;

    // 0x140e54a66: mov r15, qword ptr [rbp - 0xc0]
    r15 = v13114;

    // 0x140e54a71: mov rax, rcx
    rax = v19607;

    // 0x140e54a74: mov rbx, r9
    rbx = v19213;

    // 0x140e54b33: mov rax, r12
    rax = v18918;

    // 0x140e54b3e: mov r10, rbx
    r10 = v19613;

    // 0x140e54b41: mov r12, qword ptr [rdx + rbx]
    r12 = v19593;

    // 0x140e54b45: mov rdx, qword ptr [rsi + rbx]
    rdx = v19593;

    // 0x140e54b51: mov rdx, qword ptr [rdi + rbx]
    rdx = v19593;

    // 0x140e54b5d: mov rdx, qword ptr [r8 + rbx]
    rdx = v19593;

    // 0x140e54b69: mov rdx, qword ptr [r9 + rbx]
    rdx = v19593;

    // 0x140e54b78: mov rbx, rax
    rbx = v19808;

    // 0x140e54b7b: mov rax, qword ptr [r11 + r10]
    rax = v19593;

    // 0x140e54b90: mov r9, qword ptr [rbp - 0xf8]
    r9 = v13487;

    // 0x140e54b9a: mov rdx, r10
    rdx = v19916;

    // 0x140e54bd3: sub rdx, rsi
    rdx = v19984;

    // 0x140e54be6: add rax, rsi
    rax = v20010;

    // 0x140e54bed: add rax, r8
    rax = v20018;

    // 0x140e54c24: sub r8, rsi
    r8 = v20086;

    // 0x140e54c34: mov r10, r9
    r10 = v19914;

    // 0x140e54c3a: add rdx, rsi
    rdx = v20114;

    // 0x140e54c41: add rdx, rcx
    rdx = v20122;

    // 0x140e54c51: mov r9, qword ptr [rbp - 0x48]
    r9 = v13235;

    // 0x140e54c6c: add rsi, rcx
    rsi = v20175;

    // 0x140e54c7c: mov rdi, r14
    rdi = v19563;

    // 0x140e54c9d: mov r13, qword ptr [rbp - 0x30]
    r13 = v17034;

    // 0x140e54ca1: mov r10, r13
    r10 = v20233;

    // 0x140e54cab: mov rcx, r10
    rcx = v20244;

    // 0x140e54cb2: mov r8, r10
    r8 = v20244;

    // 0x140e54cc9: mov r11, r13
    r11 = v20233;

    // 0x140e54cd3: mov rcx, r11
    rcx = v20291;

    // 0x140e54cda: mov rbx, r11
    rbx = v20291;

    // 0x140e54cef: mov r14, rbx
    r14 = v20331;

    // 0x140e54cfc: mov r10, r13
    r10 = v20233;

    // 0x140e54d06: mov rcx, r10
    rcx = v20348;

    // 0x140e54d0d: mov r11, r10
    r11 = v20348;

    // 0x140e54d38: mov r11, r13
    r11 = v20233;

    // 0x140e54d42: mov rcx, r11
    rcx = v20415;

    // 0x140e54d49: mov rbx, r11
    rbx = v20415;

    // 0x140e54dbf: mov r11, r13
    r11 = v20233;

    // 0x140e54dc9: mov rcx, r11
    rcx = v20586;

    // 0x140e54dd0: mov r15, r11
    r15 = v20586;

    // 0x140e54e0a: mov r14, qword ptr [rbp - 0x100]
    r14 = v13513;

    // 0x140e54e11: mov r10, r14
    r10 = v20667;

    // 0x140e54e14: xor r10, r8
    r10 = v20665;

    // 0x140e54e1b: mov rcx, r10
    rcx = v20678;

    // 0x140e54e22: mov r11, r10
    r11 = v20678;

    // 0x140e54e36: mov r15, r14
    r15 = v20667;

    // 0x140e54e39: xor r15, rbx
    r15 = v20707;

    // 0x140e54e40: mov rcx, r15
    rcx = v20718;

    // 0x140e54e47: mov r12, r15
    r12 = v20718;

    // 0x140e54e79: mov rbx, r14
    rbx = v20667;

    // 0x140e54e7c: xor rbx, r10
    rbx = v20785;

    // 0x140e54e83: mov rcx, rbx
    rcx = v20796;

    // 0x140e54e8a: mov r15, rbx
    r15 = v20796;

    // 0x140e54eaf: mov r12, qword ptr [rbp - 0x68]
    r12 = v13624;

    // 0x140e54eb6: mov r10, qword ptr [rbp - 0x38]
    r10 = v13186;

    // 0x140e54ecb: sub r15, r9
    r15 = v20880;

    // 0x140e54ece: imul r15, rdi
    r15 = v20882;

    // 0x140e54f09: mov r8, r14
    r8 = v20667;

    // 0x140e54f0c: xor r8, rdx
    r8 = v20933;

    // 0x140e54f13: mov rcx, r8
    rcx = v20944;

    // 0x140e54f1a: mov rbx, r8
    rbx = v20944;

    // 0x140e54f2e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v20212;

    // 0x140e54f3d: mov rcx, r10
    rcx = v20860;

    // 0x140e54f5f: mov rdi, rdx
    rdi = v21031;

    // 0x140e54f70: mov rdx, r14
    rdx = v20667;

    // 0x140e54f73: xor rdx, rax
    rdx = v21051;

    // 0x140e54f7a: mov rcx, rdx
    rcx = v21062;

    // 0x140e54f81: mov rsi, rdx
    rsi = v21062;

    // 0x140e54f99: add r15, r9
    r15 = v20890;

    // 0x140e54f9c: mov rax, rsi
    rax = v21102;

    // 0x140e54fb9: mov rsi, r13
    rsi = v20233;

    // 0x140e54fc3: mov rcx, rsi
    rcx = v21159;

    // 0x140e54fca: mov rdx, rsi
    rdx = v21159;

    // 0x140e54fd8: add r10, r15
    r10 = v21120;

    // 0x140e54fec: mov rdi, r13
    rdi = v20233;

    // 0x140e54ff6: mov rcx, rdi
    rcx = v21222;

    // 0x140e54ffd: mov rax, rdi
    rax = v21222;

    // 0x140e5501b: mov rdi, r13
    rdi = v20233;

    // 0x140e55025: mov rcx, rdi
    rcx = v21280;

    // 0x140e5502c: mov r9, rdi
    r9 = v21280;

    // 0x140e5505d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v13205;

    // 0x140e55093: mov rdi, r13
    rdi = v20233;

    // 0x140e5509d: mov rcx, rdi
    rcx = v21410;

    // 0x140e550a4: mov r9, rdi
    r9 = v21410;

    // 0x140e550d3: mov r14, rsi
    r14 = v21473;

    // 0x140e550eb: mov rcx, r13
    rcx = v21502;

    // 0x140e550f2: mov rdx, r13
    rdx = v21502;

    // 0x140e55109: sub rdx, rbx
    rdx = v21549;

    // 0x140e55116: mov r8, qword ptr [rbp - 0xe0]
    r8 = v13422;

    // 0x140e5511d: mov rdi, r8
    rdi = v21567;

    // 0x140e55120: xor rdi, rsi
    rdi = t116;

    // 0x140e55123: imul rdi, rsi
    rdi = t117;

    // 0x140e55127: mov rcx, rdi
    rcx = v21578;

    // 0x140e5512a: shr rcx, 0x3c
    rcx = t118;

    // 0x140e5512e: mov rax, rdi
    rax = v21578;

    // 0x140e55131: shr rax, 0x20
    rax = t119;

    // 0x140e55135: shr rax, cl
    rax = t120;

    // 0x140e55145: xor rax, rdi
    rax = t121;

    // 0x140e55148: imul rax, rsi
    rax = t122;

    // 0x140e55156: mov rdi, r8
    rdi = v21567;

    // 0x140e55159: xor rdi, rdx
    rdi = t123;

    // 0x140e5515c: imul rdi, rdx
    rdi = t124;

    // 0x140e55160: mov rcx, rdi
    rcx = v21639;

    // 0x140e55163: shr rcx, 0x3c
    rcx = t125;

    // 0x140e55167: mov rsi, rdi
    rsi = v21639;

    // 0x140e5516a: shr rsi, 0x20
    rsi = t126;

    // 0x140e5516e: shr rsi, cl
    rsi = t127;

    // 0x140e55171: xor rsi, rdi
    rsi = t128;

    // 0x140e55174: imul rsi, rdx
    rsi = t129;

    // 0x140e55178: xor rax, rsi
    rax = t130;

    // 0x140e55185: mov rdi, r8
    rdi = v21567;

    // 0x140e55188: xor rdi, rdx
    rdi = t131;

    // 0x140e5518b: imul rdi, rdx
    rdi = t132;

    // 0x140e5518f: mov rcx, rdi
    rcx = v21697;

    // 0x140e55192: shr rcx, 0x3c
    rcx = t133;

    // 0x140e55196: mov r11, rdi
    r11 = v21697;

    // 0x140e55199: shr r11, 0x20
    r11 = t134;

    // 0x140e5519d: shr r11, cl
    r11 = t135;

    // 0x140e551aa: xor rcx, rax
    rcx = t136;

    // 0x140e551ad: xor r11, rdi
    r11 = t137;

    // 0x140e551b0: imul r11, rdx
    r11 = t138;

    // 0x140e551b4: xor r11, rsi
    r11 = t139;

    // 0x140e551c1: xor r9, r11
    r9 = t140;

    // 0x140e551c4: or r9, rcx
    r9 = t141;

    // 0x140e551d1: mov rdx, r8
    rdx = v21567;

    // 0x140e551d4: xor rdx, rax
    rdx = t142;

    // 0x140e551d7: imul rdx, rax
    rdx = t143;

    // 0x140e551db: mov rcx, rdx
    rcx = v21780;

    // 0x140e551de: shr rcx, 0x3c
    rcx = t144;

    // 0x140e551e2: mov rdi, rdx
    rdi = v21780;

    // 0x140e551e5: shr rdi, 0x20
    rdi = t145;

    // 0x140e551e9: shr rdi, cl
    rdi = t146;

    // 0x140e551ec: xor rdi, rdx
    rdi = t147;

    // 0x140e551ef: imul rdi, rax
    rdi = t148;

    // 0x140e551f3: xor rdi, rsi
    rdi = t149;

    // 0x140e55200: xor rcx, rdi
    rcx = t150;

    // 0x140e5520b: add rax, r10
    rax = v21192;

    // 0x140e5520e: mov r11, qword ptr [rbp - 0x60]
    r11 = v13153;

    // 0x140e55215: mov r15, r12
    r15 = v20856;

    // 0x140e55237: add rax, rdx
    rax = v21873;

    // 0x140e5523a: or rcx, r9
    rcx = t151;

    // 0x140e55242: sete cl
    rcx = t152;

    // 0x140e55248: mov r11, rcx
    r11 = v21906;

    // 0x140e55255: mov r9, r8
    r9 = v21567;

    // 0x140e55258: xor r9, rdi
    r9 = t153;

    // 0x140e5525b: imul r9, rdi
    r9 = t154;

    // 0x140e5525f: mov rcx, r9
    rcx = v21926;

    // 0x140e55262: shr rcx, 0x3c
    rcx = t155;

    // 0x140e55266: mov r12, r9
    r12 = v21926;

    // 0x140e55269: shr r12, 0x20
    r12 = t156;

    // 0x140e5526d: shr r12, cl
    r12 = t157;

    // 0x140e55270: xor r12, r9
    r12 = t158;

    // 0x140e55273: imul r12, rdi
    r12 = t159;

    // 0x140e55277: xor r12, rsi
    r12 = t160;

    // 0x140e5527e: mov rcx, r12
    rcx = v21966;

    // 0x140e55281: sub rcx, r10
    rcx = t161;

    // 0x140e55284: sub rcx, rbx
    rcx = v21986;

    // 0x140e55287: sub rcx, r13
    rcx = v21994;

    // 0x140e5528a: sub rcx, rdx
    rcx = v22002;

    // 0x140e55297: add rdx, rcx
    rdx = t162;

    // 0x140e552a5: add rdx, rax
    rdx = v21887;

    // 0x140e552a8: mov rdi, rdx
    rdi = v22043;

    // 0x140e552af: mov rbx, r15
    rbx = v21854;

    // 0x140e552bc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v21366;

    // 0x140e552cc: mov r12, qword ptr [rbp - 0x70]
    r12 = v20903;

    // 0x140e552d0: mov rax, r12
    rax = v22105;

    // 0x140e552d6: sub r8, rax
    r8 = v21567;

    // 0x140e552e1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v21473;

    // 0x140e552e5: or rcx, qword ptr [rbp - 0x48]
    rcx = v21031;

    // 0x140e552f0: or r13, rcx
    r13 = v22135;

    // 0x140e552f3: mov r10, r14
    r10 = v21881;

    // 0x140e552f6: or r10, r11
    r10 = v21913;

    // 0x140e552f9: mov rcx, r13
    rcx = v22153;

    // 0x140e552fc: or rcx, r10
    rcx = v22162;

    // 0x140e55303: mov r14, rcx
    r14 = v22171;

    // 0x140e55306: add r8, rax
    r8 = v22109;

    // 0x140e55309: mov r15, qword ptr [rbp - 0x120]
    r15 = v13077;

    // 0x140e55317: mov r11, qword ptr [rbp - 0x128]
    r11 = v13474;

    // 0x140e5531e: mov eax, r11d
    rax = t163;

    // 0x140e55321: and eax, 0x418a83f6
    rax = t164;

    // 0x140e55326: add eax, eax
    rax = t165;

    // 0x140e55332: lea r8, [r11 + rdi]
    r8 = t166;

    // 0x140e55336: mov r9, r8
    r9 = v22240;

    // 0x140e55339: sub r8, rax
    r8 = t167;

    // 0x140e55346: and r9, rcx
    r9 = t168;

    // 0x140e55349: mov rdx, r11
    rdx = v22216;

    // 0x140e5534c: shr rdx, 0x22
    rdx = t169;

    // 0x140e55350: mov rax, r11
    rax = v22216;

    // 0x140e55353: shr rax, 0x21
    rax = t170;

    // 0x140e55357: and eax, 0x2709d22d
    rax = t171;

    // 0x140e5535f: adc edx, 0
    rdx = t172;

    // 0x140e55362: and r8, rcx
    r8 = t173;

    // 0x140e55368: sbb edx, eax
    rdx = t174;

    // 0x140e5536a: add edx, 0x1384e916
    rdx = t175;

    // 0x140e55370: shl rdx, 0x22
    rdx = t176;

    // 0x140e55374: or rdx, r8
    rdx = t177;

    // 0x140e55377: mov rax, qword ptr [rbp - 0x130]
    rax = v13435;

    // 0x140e5537e: sub rax, rdx
    rax = t178;

    // 0x140e5538c: add rax, rdx
    rax = v22344;

    // 0x140e55393: mov rax, qword ptr [rbp - 0x138]
    rax = v13448;

    // 0x140e5539a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v19873;

    // 0x140e553a8: add rsi, rax
    rsi = v22395;

    // 0x140e553af: mov rax, r12
    rax = v22105;

    // 0x140e553b2: mov rdi, qword ptr [rbp - 0x140]
    rdi = v13461;

    // 0x140e553b9: sub rax, rdi
    rax = t179;

    // 0x140e553c0: add rax, rdi
    rax = v22432;

    // 0x140e553c7: mov rax, r11
    rax = v22216;

    // 0x140e553ca: sub rax, rdx
    rax = t180;

    // 0x140e553d1: add rax, rdx
    rax = v22344;

    // 0x140e553d4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v19856;

    // 0x140e553d8: sub rdx, rax
    rdx = t181;

    // 0x140e553df: add rdx, rax
    rdx = v22479;

    // 0x140e553e9: mov rax, qword ptr [rbp - 0xc0]
    rax = v13114;

    // 0x140e55402: add rdx, rax
    rdx = v22520;

    // 0x140e5540c: mov rax, r12
    rax = v22105;

    // 0x140e55420: mov rdx, r12
    rdx = v22105;

    // 0x140e5542a: or rdx, rax
    rdx = v22596;

    // 0x140e5542d: mov rax, qword ptr [rbp - 0x148]
    rax = v13500;

    // 0x140e55434: sub rax, rdx
    rax = v22610;

    // 0x140e5543b: add rax, rdx
    rax = v22603;

    // 0x140e5545f: mov r9, qword ptr [rbp - 0x100]
    r9 = v13513;

    // 0x140e55466: lea rdi, [rdx + r9]
    rdi = v22654;

    // 0x140e5547c: add r8, rdx
    r8 = v22654;

    // 0x140e5547f: sub r8, rdi
    r8 = v22676;

    // 0x140e55482: add rdi, rax
    rdi = v22645;

    // 0x140e55496: add rax, r8
    rax = v22702;

    // 0x140e554a0: mov rax, qword ptr [rbp - 0x150]
    rax = v13526;

    // 0x140e554a7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v19892;

    // 0x140e554ab: sub rdx, rax
    rdx = t182;

    // 0x140e554b2: add rdx, rax
    rdx = v22733;

    // 0x140e554bc: mov rax, qword ptr [rbp - 0x158]
    rax = v13539;

    // 0x140e554c3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v19822;

    // 0x140e554c7: sub rdx, rax
    rdx = t183;

    // 0x140e554ce: add rdx, rax
    rdx = v22768;

    // 0x140e554d8: mov r9, qword ptr [rbp - 0x88]
    r9 = v20493;

    // 0x140e554f7: mov rcx, qword ptr [rbp - 8]
    rcx = v20647;

    // 0x140e554ff: mov rdx, qword ptr [rbp - 0x78]
    rdx = v21102;

    // 0x140e55503: sub rdx, r8
    rdx = v22829;

    // 0x140e55513: mov rdx, qword ptr [rbp - 0x48]
    rdx = v21031;

    // 0x140e55533: add rsi, rbx
    rsi = v22861;

    // 0x140e55536: mov rax, qword ptr [rbp - 0x80]
    rax = v20862;

    // 0x140e5553a: imul rsi, rax
    rsi = v22863;

    // 0x140e55552: add r8, qword ptr [rbp - 0xf0]
    r8 = v13409;

    // 0x140e55559: lea r14, [r8 + r11]
    r14 = v22899;

    // 0x140e5556a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v21366;

    // 0x140e55572: sub rbx, r13
    rbx = v22877;

    // 0x140e55586: or rdi, rax
    rdi = v22871;

    // 0x140e55589: or rdi, rcx
    rdi = v22947;

    // 0x140e5558c: or rdi, qword ptr [rbp - 0xb8]
    rdi = v22954;

    // 0x140e55593: imul rdi, r9
    rdi = v22805;

    // 0x140e55597: mov rax, qword ptr [rbp - 0x20]
    rax = v20512;

    // 0x140e555b3: add r9, rax
    r9 = v22992;

    // 0x140e555bd: mov rdi, qword ptr [rbp - 0x160]
    rdi = v13552;

    // 0x140e555c4: mov r9, qword ptr [rbp - 0x10]
    r9 = v19839;

    // 0x140e555c8: sub r9, rdi
    r9 = t184;

    // 0x140e555cf: add r9, rdi
    r9 = v23023;

    // 0x140e555d9: mov rdi, qword ptr [rbp - 0x168]
    rdi = v13565;

    // 0x140e555e0: mov rax, qword ptr [rbp - 0x90]
    rax = v20918;

    // 0x140e555e7: sub rdi, rax
    rdi = v23058;

    // 0x140e555f2: add rdi, rax
    rdi = v23060;

    // 0x140e555ff: sub rax, r11
    rax = v23093;

    // 0x140e55602: sub rax, rdx
    rax = v23101;

    // 0x140e55612: add rdx, r14
    rdx = v22907;

    // 0x140e55626: add rdi, rcx
    rdi = v23137;

    // 0x140e5563e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v13409;

    // 0x140e55666: add rcx, rdx
    rcx = v23203;

    // 0x140e5567a: add rcx, qword ptr [rbp - 0x60]
    rcx = t185;

    // 0x140e55686: mov rax, qword ptr [rbp - 0xf8]
    rax = v13487;

    // 0x140e55690: add rdi, rcx
    rdi = v23246;

    // 0x140e556be: sub rbx, r12
    rbx = v22925;

    // 0x140e556d3: sub rbx, rdi
    rbx = v23291;

    // 0x140e556e7: add rcx, rax
    rcx = v23244;

    // 0x140e556ed: add rcx, r13
    rcx = v23343;

    // 0x140e556f0: add rcx, r12
    rcx = v23351;

    // 0x140e556f3: add rcx, rdi
    rcx = v23359;

    // 0x140e556f6: add rcx, r8
    rcx = v23367;

    // 0x140e55700: mov r12, r15
    r12 = v22192;

    // 0x140e5570a: pop rbp
    rbp = v13087;

    // 0x14048b36c: mov rsp, r12
    rsp = v23399;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v22184;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v22376;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v22411;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v22446;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v22501;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v22624;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v22714;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v22749;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v22784;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v23004;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v23039;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v23074;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff74: sub rsp, 0x28
    rsp = 0x7fff001fefb0;

    // 0x14014ff78: mov rsi, r8
    rsi = v23433;

    // 0x14014ff7b: mov rax, rcx
    rax = v23427;

    // 0x14014ff7e: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14014ff88: mov r10, rsi
    r10 = v23561;

    // 0x14014ff8b: imul r10, r8
    r10 = t186;

    // 0x14014ff8f: mov rbx, r10
    rbx = v23569;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t187;

    // 0x14014ff96: mov rcx, r10
    rcx = v23569;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t188;

    // 0x14014ff9d: shr rbx, cl
    rbx = t189;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v23483;

    // 0x14014ffa3: xor rbx, r10
    rbx = t190;

    // 0x14014ffa6: imul rbx, r8
    rbx = t191;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t192;

    // 0x14014ffb1: or rax, r9
    rax = v23457;

    // 0x14014ffb4: movabs rcx, 0xed9e169c7cd2a4a1
    rcx = 0xed9e169c7cd2a4a1;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t193;
    *(uint8_t*)0x7fff001fee4e = t194;
    *(uint8_t*)0x7fff001fee4d = t195;
    *(uint8_t*)0x7fff001fee4c = t196;
    *(uint8_t*)0x7fff001fee4b = t197;
    *(uint8_t*)0x7fff001fee4a = t198;
    *(uint8_t*)0x7fff001fee49 = t199;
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
    *(uint8_t*)0x7fff001fee77 = t200;
    *(uint8_t*)0x7fff001fee76 = t201;
    *(uint8_t*)0x7fff001fee75 = t202;
    *(uint8_t*)0x7fff001fee74 = t203;
    *(uint8_t*)0x7fff001fee73 = t204;
    *(uint8_t*)0x7fff001fee72 = t205;
    *(uint8_t*)0x7fff001fee71 = t206;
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
    *(uint8_t*)0x7fff001fee97 = t207;
    *(uint8_t*)0x7fff001fee96 = t208;
    *(uint8_t*)0x7fff001fee95 = t209;
    *(uint8_t*)0x7fff001fee94 = t210;
    *(uint8_t*)0x7fff001fee93 = t211;
    *(uint8_t*)0x7fff001fee92 = t212;
    *(uint8_t*)0x7fff001fee91 = t213;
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
    *(uint8_t*)0x7fff001feecf = t214;
    *(uint8_t*)0x7fff001feece = t215;
    *(uint8_t*)0x7fff001feecd = t216;
    *(uint8_t*)0x7fff001feecc = t217;
    *(uint8_t*)0x7fff001feecb = t218;
    *(uint8_t*)0x7fff001feeca = t219;
    *(uint8_t*)0x7fff001feec9 = t220;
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
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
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
    *(uint8_t*)0x7fff001fef2f = t228;
    *(uint8_t*)0x7fff001fef2e = t229;
    *(uint8_t*)0x7fff001fef2d = t230;
    *(uint8_t*)0x7fff001fef2c = t231;
    *(uint8_t*)0x7fff001fef2b = t232;
    *(uint8_t*)0x7fff001fef2a = t233;
    *(uint8_t*)0x7fff001fef29 = t234;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t235;
    *(uint8_t*)0x7fff001fef3e = t236;
    *(uint8_t*)0x7fff001fef3d = t237;
    *(uint8_t*)0x7fff001fef3c = t238;
    *(uint8_t*)0x7fff001fef3b = t239;
    *(uint8_t*)0x7fff001fef3a = t240;
    *(uint8_t*)0x7fff001fef39 = t241;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t242;
    *(uint8_t*)0x7fff001fef46 = t243;
    *(uint8_t*)0x7fff001fef45 = t244;
    *(uint8_t*)0x7fff001fef44 = t245;
    *(uint8_t*)0x7fff001fef43 = t246;
    *(uint8_t*)0x7fff001fef42 = t247;
    *(uint8_t*)0x7fff001fef41 = t248;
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
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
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
    *(uint8_t*)0x7fff001fef97 = t256;
    *(uint8_t*)0x7fff001fef96 = t257;
    *(uint8_t*)0x7fff001fef95 = t258;
    *(uint8_t*)0x7fff001fef94 = t259;
    *(uint8_t*)0x7fff001fef93 = t260;
    *(uint8_t*)0x7fff001fef92 = t261;
    *(uint8_t*)0x7fff001fef91 = t262;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t263;
    *(uint8_t*)0x7fff001fef9e = t264;
    *(uint8_t*)0x7fff001fef9d = t265;
    *(uint8_t*)0x7fff001fef9c = t266;
    *(uint8_t*)0x7fff001fef9b = t267;
    *(uint8_t*)0x7fff001fef9a = t268;
    *(uint8_t*)0x7fff001fef99 = t269;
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
    *(uint8_t*)0x7fff001fefb7 = t270;
    *(uint8_t*)0x7fff001fefb6 = t271;
    *(uint8_t*)0x7fff001fefb5 = t272;
    *(uint8_t*)0x7fff001fefb4 = t273;
    *(uint8_t*)0x7fff001fefb3 = t274;
    *(uint8_t*)0x7fff001fefb2 = t275;
    *(uint8_t*)0x7fff001fefb1 = t276;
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

    // 0x1403ff88b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142586397: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425863a8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e537b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t249;
    *(uint8_t*)0x7fff001fee36 = t250;
    *(uint8_t*)0x7fff001fee35 = t251;
    *(uint8_t*)0x7fff001fee34 = t252;
    *(uint8_t*)0x7fff001fee33 = t253;
    *(uint8_t*)0x7fff001fee32 = t254;
    *(uint8_t*)0x7fff001fee31 = t255;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e537fb: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa6efaf16eeceb25c;

    // 0x140e5380b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe1731d6e6f8cfc43;

    // 0x140e53822: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe1731d6e6f8cfc44;

    // 0x140e53836: cmp r11, rax
    *(bytes<0>*)<sym> = 0xadb21f4452dab6b2;

    // 0x140e53849: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xadb21f4452dab6b1;

    // 0x140e5385f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2913;

    // 0x140e53863: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x140e538c1: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t277;
    *(uint8_t*)0x7fff001fee1e = t278;
    *(uint8_t*)0x7fff001fee1d = t279;
    *(uint8_t*)0x7fff001fee1c = t280;
    *(uint8_t*)0x7fff001fee1b = t281;
    *(uint8_t*)0x7fff001fee1a = t282;
    *(uint8_t*)0x7fff001fee19 = t283;
    *(uint64_t*)0x7fff001fee18 = v2812;

    // 0x140e538cd: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v3087;

    // 0x140e538d9: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t284;
    *(uint8_t*)0x7fff001fed56 = t285;
    *(uint8_t*)0x7fff001fed55 = t286;
    *(uint8_t*)0x7fff001fed54 = t287;
    *(uint8_t*)0x7fff001fed53 = t288;
    *(uint8_t*)0x7fff001fed52 = t289;
    *(uint8_t*)0x7fff001fed51 = t290;
    *(uint64_t*)0x7fff001fed50 = v3100;

    // 0x140e538e5: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t291;
    *(uint8_t*)0x7fff001fed06 = t292;
    *(uint8_t*)0x7fff001fed05 = t293;
    *(uint8_t*)0x7fff001fed04 = t294;
    *(uint8_t*)0x7fff001fed03 = t295;
    *(uint8_t*)0x7fff001fed02 = t296;
    *(uint8_t*)0x7fff001fed01 = t297;
    *(uint64_t*)0x7fff001fed00 = v3113;

    // 0x140e538f1: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v3126;

    // 0x140e538fd: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t298;
    *(uint8_t*)0x7fff001fecf6 = t299;
    *(uint8_t*)0x7fff001fecf5 = t300;
    *(uint8_t*)0x7fff001fecf4 = t301;
    *(uint8_t*)0x7fff001fecf3 = t302;
    *(uint8_t*)0x7fff001fecf2 = t303;
    *(uint8_t*)0x7fff001fecf1 = t304;
    *(uint64_t*)0x7fff001fecf0 = v3139;

    // 0x140e5390c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t305;
    *(uint8_t*)0x7fff001fed0e = t306;
    *(uint8_t*)0x7fff001fed0d = t307;
    *(uint8_t*)0x7fff001fed0c = t308;
    *(uint8_t*)0x7fff001fed0b = t309;
    *(uint8_t*)0x7fff001fed0a = t310;
    *(uint8_t*)0x7fff001fed09 = t311;
    *(uint64_t*)0x7fff001fed08 = v3152;

    // 0x140e5391b: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v3165;

    // 0x140e5392a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t312;
    *(uint8_t*)0x7fff001fecee = t313;
    *(uint8_t*)0x7fff001feced = t314;
    *(uint8_t*)0x7fff001fecec = t315;
    *(uint8_t*)0x7fff001feceb = t316;
    *(uint8_t*)0x7fff001fecea = t317;
    *(uint8_t*)0x7fff001fece9 = t318;
    *(uint64_t*)0x7fff001fece8 = v3178;

    // 0x140e53939: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3191;

    // 0x140e53948: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t319;
    *(uint8_t*)0x7fff001fece6 = t320;
    *(uint8_t*)0x7fff001fece5 = t321;
    *(uint8_t*)0x7fff001fece4 = t322;
    *(uint8_t*)0x7fff001fece3 = t323;
    *(uint8_t*)0x7fff001fece2 = t324;
    *(uint8_t*)0x7fff001fece1 = t325;
    *(uint64_t*)0x7fff001fece0 = v3204;

    // 0x140e53957: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t326;
    *(uint8_t*)0x7fff001fecde = t327;
    *(uint8_t*)0x7fff001fecdd = t328;
    *(uint8_t*)0x7fff001fecdc = t329;
    *(uint8_t*)0x7fff001fecdb = t330;
    *(uint8_t*)0x7fff001fecda = t331;
    *(uint8_t*)0x7fff001fecd9 = t332;
    *(uint64_t*)0x7fff001fecd8 = v3217;

    // 0x140e53966: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t333;
    *(uint8_t*)0x7fff001fecd6 = t334;
    *(uint8_t*)0x7fff001fecd5 = t335;
    *(uint8_t*)0x7fff001fecd4 = t336;
    *(uint8_t*)0x7fff001fecd3 = t337;
    *(uint8_t*)0x7fff001fecd2 = t338;
    *(uint8_t*)0x7fff001fecd1 = t339;
    *(uint64_t*)0x7fff001fecd0 = v3230;

    // 0x140e53975: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t340;
    *(uint8_t*)0x7fff001fecce = t341;
    *(uint8_t*)0x7fff001feccd = t342;
    *(uint8_t*)0x7fff001feccc = t343;
    *(uint8_t*)0x7fff001feccb = t344;
    *(uint8_t*)0x7fff001fecca = t345;
    *(uint8_t*)0x7fff001fecc9 = t346;
    *(uint64_t*)0x7fff001fecc8 = v3243;

    // 0x140e53980: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3256;

    // 0x140e539ac: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3284;

    // 0x140e539c3: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3314;

    // 0x140e539cd: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3275;

    // 0x140e539e1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t347;
    *(uint8_t*)0x7fff001fee06 = t348;
    *(uint8_t*)0x7fff001fee05 = t349;
    *(uint8_t*)0x7fff001fee04 = t350;
    *(uint8_t*)0x7fff001fee03 = t351;
    *(uint8_t*)0x7fff001fee02 = t352;
    *(uint8_t*)0x7fff001fee01 = t353;
    *(uint64_t*)0x7fff001fee00 = v3356;

    // 0x140e539eb: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2864;

    // 0x140e539f9: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v2883;

    // 0x140e53a1a: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t354;
    *(uint8_t*)0x7fff001fed4e = t355;
    *(uint8_t*)0x7fff001fed4d = t356;
    *(uint8_t*)0x7fff001fed4c = t357;
    *(uint8_t*)0x7fff001fed4b = t358;
    *(uint8_t*)0x7fff001fed4a = t359;
    *(uint8_t*)0x7fff001fed49 = t360;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x140e53a24: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t361;
    *(uint8_t*)0x7fff001fed96 = t362;
    *(uint8_t*)0x7fff001fed95 = t363;
    *(uint8_t*)0x7fff001fed94 = t364;
    *(uint8_t*)0x7fff001fed93 = t365;
    *(uint8_t*)0x7fff001fed92 = t366;
    *(uint8_t*)0x7fff001fed91 = t367;
    *(uint64_t*)0x7fff001fed90 = v3458;

    // 0x140e53a3b: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3302;

    // 0x140e53a94: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x140e53acc: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3688;

    // 0x140e53ada: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t368;
    *(uint8_t*)0x7fff001fee2e = t369;
    *(uint8_t*)0x7fff001fee2d = t370;
    *(uint8_t*)0x7fff001fee2c = t371;
    *(uint8_t*)0x7fff001fee2b = t372;
    *(uint8_t*)0x7fff001fee2a = t373;
    *(uint8_t*)0x7fff001fee29 = t374;
    *(uint64_t*)0x7fff001fee28 = v3705;

    // 0x140e53ae6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3663;

    // 0x140e53b0c: mov qword ptr [rbp - 0x108], r13
    *(uint64_t*)0x7fff001fed28 = v3667;

    // 0x140e53b1a: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53b21: mov qword ptr [rbp - 0x120], r12
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x140e53b2b: cmp r11w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53b66: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53b71: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53b81: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53ba4: test r9d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53be7: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v4006;

    // 0x140e53bf7: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4149;

    // 0x140e53c01: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4002;

    // 0x140e53c19: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4208;

    // 0x140e53c3c: cmp si, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53c45: cmp r13w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53c6f: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53c85: cmp r11w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53d97: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53da4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4731;

    // 0x140e53db0: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t375;
    *(uint8_t*)0x7fff001fed1e = t376;
    *(uint8_t*)0x7fff001fed1d = t377;
    *(uint8_t*)0x7fff001fed1c = t378;
    *(uint8_t*)0x7fff001fed1b = t379;
    *(uint8_t*)0x7fff001fed1a = t380;
    *(uint8_t*)0x7fff001fed19 = t381;
    *(uint64_t*)0x7fff001fed18 = v4751;

    // 0x140e53dbe: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t382;
    *(uint8_t*)0x7fff001fedbe = t383;
    *(uint8_t*)0x7fff001fedbd = t384;
    *(uint8_t*)0x7fff001fedbc = t385;
    *(uint8_t*)0x7fff001fedbb = t386;
    *(uint8_t*)0x7fff001fedba = t387;
    *(uint8_t*)0x7fff001fedb9 = t388;
    *(uint64_t*)0x7fff001fedb8 = v4768;

    // 0x140e53dca: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4789;

    // 0x140e53dde: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t389;
    *(uint8_t*)0x7fff001fed5e = t390;
    *(uint8_t*)0x7fff001fed5d = t391;
    *(uint8_t*)0x7fff001fed5c = t392;
    *(uint8_t*)0x7fff001fed5b = t393;
    *(uint8_t*)0x7fff001fed5a = t394;
    *(uint8_t*)0x7fff001fed59 = t395;
    *(uint64_t*)0x7fff001fed58 = v4814;

    // 0x140e53e2c: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53e36: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53e62: cmp r13w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53e6d: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53e7e: cmp r11w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53e89: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53ee6: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53efe: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53f25: cmp r10w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53f2c: test r11w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53f39: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53f40: test r12w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54048: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5409b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5766;

    // 0x140e54159: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5989;

    // 0x140e54190: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v5695;

    // 0x140e54277: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v6349;

    // 0x140e54298: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v6403;

    // 0x140e542a9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6420;

    // 0x140e542c1: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t396;
    *(uint8_t*)0x7fff001fee26 = t397;
    *(uint8_t*)0x7fff001fee25 = t398;
    *(uint8_t*)0x7fff001fee24 = t399;
    *(uint8_t*)0x7fff001fee23 = t400;
    *(uint8_t*)0x7fff001fee22 = t401;
    *(uint8_t*)0x7fff001fee21 = t402;
    *(uint64_t*)0x7fff001fee20 = v6450;

    // 0x140e542fc: cmp ax, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54306: cmp r11w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54344: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5434f: test edi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5435f: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54381: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e543c3: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6716;

    // 0x140e543cf: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v6859;

    // 0x140e543d5: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v6712;

    // 0x140e543e8: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6914;

    // 0x140e5440b: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54413: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5443a: cmp r11w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54451: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54561: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54571: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7444;

    // 0x140e5457d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t403;
    *(uint8_t*)0x7fff001fee26 = t404;
    *(uint8_t*)0x7fff001fee25 = t405;
    *(uint8_t*)0x7fff001fee24 = t406;
    *(uint8_t*)0x7fff001fee23 = t407;
    *(uint8_t*)0x7fff001fee22 = t408;
    *(uint8_t*)0x7fff001fee21 = t409;
    *(uint64_t*)0x7fff001fee20 = v7464;

    // 0x140e54588: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t410;
    *(uint8_t*)0x7fff001fed5e = t411;
    *(uint8_t*)0x7fff001fed5d = t412;
    *(uint8_t*)0x7fff001fed5c = t413;
    *(uint8_t*)0x7fff001fed5b = t414;
    *(uint8_t*)0x7fff001fed5a = t415;
    *(uint8_t*)0x7fff001fed59 = t416;
    *(uint64_t*)0x7fff001fed58 = v7481;

    // 0x140e545a6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t417;
    *(uint8_t*)0x7fff001fee1e = t418;
    *(uint8_t*)0x7fff001fee1d = t419;
    *(uint8_t*)0x7fff001fee1c = t420;
    *(uint8_t*)0x7fff001fee1b = t421;
    *(uint8_t*)0x7fff001fee1a = t422;
    *(uint8_t*)0x7fff001fee19 = t423;
    *(uint64_t*)0x7fff001fee18 = v7512;

    // 0x140e545b8: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v7535;

    // 0x140e545d3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t424;
    *(uint8_t*)0x7fff001fed6e = t425;
    *(uint8_t*)0x7fff001fed6d = t426;
    *(uint8_t*)0x7fff001fed6c = t427;
    *(uint8_t*)0x7fff001fed6b = t428;
    *(uint8_t*)0x7fff001fed6a = t429;
    *(uint8_t*)0x7fff001fed69 = t430;
    *(uint64_t*)0x7fff001fed68 = v7565;

    // 0x140e545df: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7584;

    // 0x140e5462f: cmp ax, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54639: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54663: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5466d: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5467e: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54689: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e546e0: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e546f6: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5471d: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54723: test r9w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54730: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54737: test r12w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54842: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e548fa: cmp dil, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54902: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54929: cmp r8b, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54933: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54945: mov byte ptr [r11 + r14], al
    *(uint8_t*)0x7fff001fed84 = 0x8;

    // 0x140e549d5: cmp dil, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e549dc: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54a06: cmp dil, 1
    *(bytes<0>*)<sym> = 0xf;

    // 0x140e54a0c: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54a1d: mov byte ptr [rcx + rsi], al
    *(uint8_t*)0x6 = 0x10;

    // 0x140e54a81: mov qword ptr [rdx + r9], rsi
    *(uint64_t*)0x7fff001fecc0 = v9271;

    // 0x140e54b49: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9500;

    // 0x140e54b55: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9517;

    // 0x140e54b61: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9534;

    // 0x140e54b6d: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v9551;

    // 0x140e54b7f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9570;

    // 0x140e54c8f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v9890;

    // 0x140e54d77: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v10151;

    // 0x140e54d88: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v10171;

    // 0x140e54d92: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v10190;

    // 0x140e54d99: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v10209;

    // 0x140e54dee: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x102e6bc6d9397d92;

    // 0x140e54dfc: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v10325;

    // 0x140e54ebd: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v10540;

    // 0x140e54ee3: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10581;

    // 0x140e54ef5: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v10596;

    // 0x140e54f32: mov qword ptr [rcx + rsi], rdi
    *(uint64_t*)0x7fff001fecc0 = v10653;

    // 0x140e54f4f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9f3bf35b3562a5f7;

    // 0x140e54f62: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v10709;

    // 0x140e54f95: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v10780;

    // 0x140e55078: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v11044;

    // 0x140e550c2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb710e1c9c0691df5;

    // 0x140e550d6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v11151;

    // 0x140e5527a: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t431;
    *(uint8_t*)0x7fff001fedd6 = t432;
    *(uint8_t*)0x7fff001fedd5 = t433;
    *(uint8_t*)0x7fff001fedd4 = t434;
    *(uint8_t*)0x7fff001fedd3 = t435;
    *(uint8_t*)0x7fff001fedd2 = t436;
    *(uint8_t*)0x7fff001fedd1 = t437;
    *(uint64_t*)0x7fff001fedd0 = v11644;

    // 0x140e5529a: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v11591;

    // 0x140e552ab: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v11721;

    // 0x140e552e9: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v11813;

    // 0x140e55310: mov qword ptr [r15], rdi
    *(uint64_t*)0x7fff001fee40 = v11729;

    // 0x140e55313: mov qword ptr [r15 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t442;
    *(uint8_t*)0x7fff001fee4a = t443;
    *(uint8_t*)0x7fff001fee49 = t444;
    *(uint64_t*)0x7fff001fee48 = v11862;

    // 0x140e5531e: mov eax, r11d
    *(bytes<0>*)<sym> = t445;

    // 0x140e55321: and eax, 0x418a83f6
    *(bytes<0>*)<sym> = t446;

    // 0x140e55326: add eax, eax
    *(bytes<0>*)<sym> = t447;

    // 0x140e55357: and eax, 0x2709d22d
    *(bytes<0>*)<sym> = t448;

    // 0x140e5535c: cmp r9, rdi
    *(bytes<0>*)<sym> = t449;

    // 0x140e5535f: adc edx, 0
    *(bytes<0>*)<sym> = t450;

    // 0x140e55365: cmp r9, r8
    *(bytes<0>*)<sym> = t451;

    // 0x140e55368: sbb edx, eax
    *(bytes<0>*)<sym> = t452;

    // 0x140e5536a: add edx, 0x1384e916
    *(bytes<0>*)<sym> = t453;

    // 0x140e55381: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v11860;

    // 0x140e5538f: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t454;
    *(uint8_t*)0x7fff001fee76 = t455;
    *(uint8_t*)0x7fff001fee75 = t456;
    *(uint8_t*)0x7fff001fee74 = t457;
    *(uint8_t*)0x7fff001fee73 = t458;
    *(uint8_t*)0x7fff001fee72 = t459;
    *(uint8_t*)0x7fff001fee71 = t460;
    *(uint64_t*)0x7fff001fee70 = v12054;

    // 0x140e553ab: mov qword ptr [r15 + 0x48], rsi
    *(uint64_t*)0x7fff001fee88 = v12089;

    // 0x140e553c3: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t461;
    *(uint8_t*)0x7fff001fee96 = t462;
    *(uint8_t*)0x7fff001fee95 = t463;
    *(uint8_t*)0x7fff001fee94 = t464;
    *(uint8_t*)0x7fff001fee93 = t465;
    *(uint8_t*)0x7fff001fee92 = t466;
    *(uint8_t*)0x7fff001fee91 = t467;
    *(uint64_t*)0x7fff001fee90 = v12124;

    // 0x140e553e2: mov qword ptr [r15 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t468;
    *(uint8_t*)0x7fff001feece = t469;
    *(uint8_t*)0x7fff001feecd = t470;
    *(uint8_t*)0x7fff001feecc = t471;
    *(uint8_t*)0x7fff001feecb = t472;
    *(uint8_t*)0x7fff001feeca = t473;
    *(uint8_t*)0x7fff001feec9 = t474;
    *(uint64_t*)0x7fff001feec8 = v12179;

    // 0x140e55405: mov qword ptr [r15 + 0xa8], rdx
    *(uint64_t*)0x7fff001feee8 = v12210;

    // 0x140e5543e: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t475;
    *(uint8_t*)0x7fff001fef2e = t476;
    *(uint8_t*)0x7fff001fef2d = t477;
    *(uint8_t*)0x7fff001fef2c = t478;
    *(uint8_t*)0x7fff001fef2b = t479;
    *(uint8_t*)0x7fff001fef2a = t480;
    *(uint8_t*)0x7fff001fef29 = t481;
    *(uint64_t*)0x7fff001fef28 = v12302;

    // 0x140e55499: mov qword ptr [r15 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v12392;

    // 0x140e554b5: mov qword ptr [r15 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t482;
    *(uint8_t*)0x7fff001fef3e = t483;
    *(uint8_t*)0x7fff001fef3d = t484;
    *(uint8_t*)0x7fff001fef3c = t485;
    *(uint8_t*)0x7fff001fef3b = t486;
    *(uint8_t*)0x7fff001fef3a = t487;
    *(uint8_t*)0x7fff001fef39 = t488;
    *(uint64_t*)0x7fff001fef38 = v12427;

    // 0x140e554d1: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t489;
    *(uint8_t*)0x7fff001fef66 = t490;
    *(uint8_t*)0x7fff001fef65 = t491;
    *(uint8_t*)0x7fff001fef64 = t492;
    *(uint8_t*)0x7fff001fef63 = t493;
    *(uint8_t*)0x7fff001fef62 = t494;
    *(uint8_t*)0x7fff001fef61 = t495;
    *(uint64_t*)0x7fff001fef60 = v12462;

    // 0x140e555b6: mov qword ptr [r15 + 0x150], r9
    *(uint64_t*)0x7fff001fef90 = v12682;

    // 0x140e555d2: mov qword ptr [r15 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t496;
    *(uint8_t*)0x7fff001fef9e = t497;
    *(uint8_t*)0x7fff001fef9d = t498;
    *(uint8_t*)0x7fff001fef9c = t499;
    *(uint8_t*)0x7fff001fef9b = t500;
    *(uint8_t*)0x7fff001fef9a = t501;
    *(uint8_t*)0x7fff001fef99 = t502;
    *(uint64_t*)0x7fff001fef98 = v12717;

    // 0x140e555f5: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t503;
    *(uint8_t*)0x7fff001fefb6 = t504;
    *(uint8_t*)0x7fff001fefb5 = t505;
    *(uint8_t*)0x7fff001fefb4 = t506;
    *(uint8_t*)0x7fff001fefb3 = t507;
    *(uint8_t*)0x7fff001fefb2 = t508;
    *(uint8_t*)0x7fff001fefb1 = t509;
    *(uint64_t*)0x7fff001fefb0 = v12752;

    // 0x140e55629: mov qword ptr [r15 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v12827;

    // 0x140e55669: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v12889;

    // 0x140e556a8: mov qword ptr [r15 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v12944;

    // 0x140e537b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t510;
    *(uint8_t*)0x7fff001fee36 = t511;
    *(uint8_t*)0x7fff001fee35 = t512;
    *(uint8_t*)0x7fff001fee34 = t513;
    *(uint8_t*)0x7fff001fee33 = t514;
    *(uint8_t*)0x7fff001fee32 = t515;
    *(uint8_t*)0x7fff001fee31 = t516;
    *(uint64_t*)0x7fff001fee30 = v13087;

    // 0x140e537fb: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe60fc5119a002e14;

    // 0x140e5380b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x209333691abe77fb;

    // 0x140e53822: cmp r11, rax
    *(bytes<0>*)<sym> = 0x209333691abe77fc;

    // 0x140e53836: cmp r11, rax
    *(bytes<0>*)<sym> = 0xecd2353efe0c326a;

    // 0x140e53849: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xecd2353efe0c3269;

    // 0x140e5385f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v13235;

    // 0x140e53863: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v13114;

    // 0x140e538c1: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v13134;

    // 0x140e538cd: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xe8;
    *(uint8_t*)0x7fff001fed46 = 0x75;
    *(uint8_t*)0x7fff001fed45 = 0xb0;
    *(uint8_t*)0x7fff001fed44 = 0x5e;
    *(uint8_t*)0x7fff001fed43 = 0x92;
    *(uint8_t*)0x7fff001fed42 = 0xdd;
    *(uint8_t*)0x7fff001fed41 = 0x60;
    *(uint64_t*)0x7fff001fed40 = v13409;

    // 0x140e538d9: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t517;
    *(uint8_t*)0x7fff001fed56 = t518;
    *(uint8_t*)0x7fff001fed55 = t519;
    *(uint8_t*)0x7fff001fed54 = t520;
    *(uint8_t*)0x7fff001fed53 = t521;
    *(uint8_t*)0x7fff001fed52 = t522;
    *(uint8_t*)0x7fff001fed51 = t523;
    *(uint64_t*)0x7fff001fed50 = v13422;

    // 0x140e538e5: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t524;
    *(uint8_t*)0x7fff001fed06 = t525;
    *(uint8_t*)0x7fff001fed05 = t526;
    *(uint8_t*)0x7fff001fed04 = t527;
    *(uint8_t*)0x7fff001fed03 = t528;
    *(uint8_t*)0x7fff001fed02 = t529;
    *(uint8_t*)0x7fff001fed01 = t530;
    *(uint64_t*)0x7fff001fed00 = v13435;

    // 0x140e538f1: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v13448;

    // 0x140e538fd: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t531;
    *(uint8_t*)0x7fff001fecf6 = t532;
    *(uint8_t*)0x7fff001fecf5 = t533;
    *(uint8_t*)0x7fff001fecf4 = t534;
    *(uint8_t*)0x7fff001fecf3 = t535;
    *(uint8_t*)0x7fff001fecf2 = t536;
    *(uint8_t*)0x7fff001fecf1 = t537;
    *(uint64_t*)0x7fff001fecf0 = v13461;

    // 0x140e5390c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t538;
    *(uint8_t*)0x7fff001fed0e = t539;
    *(uint8_t*)0x7fff001fed0d = t540;
    *(uint8_t*)0x7fff001fed0c = t541;
    *(uint8_t*)0x7fff001fed0b = t542;
    *(uint8_t*)0x7fff001fed0a = t543;
    *(uint8_t*)0x7fff001fed09 = t544;
    *(uint64_t*)0x7fff001fed08 = v13474;

    // 0x140e5391b: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v13487;

    // 0x140e5392a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t545;
    *(uint8_t*)0x7fff001fecee = t546;
    *(uint8_t*)0x7fff001feced = t547;
    *(uint8_t*)0x7fff001fecec = t548;
    *(uint8_t*)0x7fff001feceb = t549;
    *(uint8_t*)0x7fff001fecea = t550;
    *(uint8_t*)0x7fff001fece9 = t551;
    *(uint64_t*)0x7fff001fece8 = v13500;

    // 0x140e53939: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13513;

    // 0x140e53948: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t552;
    *(uint8_t*)0x7fff001fece6 = t553;
    *(uint8_t*)0x7fff001fece5 = t554;
    *(uint8_t*)0x7fff001fece4 = t555;
    *(uint8_t*)0x7fff001fece3 = t556;
    *(uint8_t*)0x7fff001fece2 = t557;
    *(uint8_t*)0x7fff001fece1 = t558;
    *(uint64_t*)0x7fff001fece0 = v13526;

    // 0x140e53957: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t559;
    *(uint8_t*)0x7fff001fecde = t560;
    *(uint8_t*)0x7fff001fecdd = t561;
    *(uint8_t*)0x7fff001fecdc = t562;
    *(uint8_t*)0x7fff001fecdb = t563;
    *(uint8_t*)0x7fff001fecda = t564;
    *(uint8_t*)0x7fff001fecd9 = t565;
    *(uint64_t*)0x7fff001fecd8 = v13539;

    // 0x140e53966: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t566;
    *(uint8_t*)0x7fff001fecd6 = t567;
    *(uint8_t*)0x7fff001fecd5 = t568;
    *(uint8_t*)0x7fff001fecd4 = t569;
    *(uint8_t*)0x7fff001fecd3 = t570;
    *(uint8_t*)0x7fff001fecd2 = t571;
    *(uint8_t*)0x7fff001fecd1 = t572;
    *(uint64_t*)0x7fff001fecd0 = v13552;

    // 0x140e53975: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t573;
    *(uint8_t*)0x7fff001fecce = t574;
    *(uint8_t*)0x7fff001feccd = t575;
    *(uint8_t*)0x7fff001feccc = t576;
    *(uint8_t*)0x7fff001feccb = t577;
    *(uint8_t*)0x7fff001fecca = t578;
    *(uint8_t*)0x7fff001fecc9 = t579;
    *(uint64_t*)0x7fff001fecc8 = v13565;

    // 0x140e53980: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13578;

    // 0x140e539ac: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v13606;

    // 0x140e539c3: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v13636;

    // 0x140e539cd: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v13597;

    // 0x140e539e1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13678;

    // 0x140e539eb: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v13186;

    // 0x140e539f9: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v13205;

    // 0x140e53a1a: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x80;
    *(uint64_t*)0x7fff001fed48 = v13116;

    // 0x140e53a24: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v13780;

    // 0x140e53a3b: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x9d;
    *(uint8_t*)0x7fff001fedce = 0xde;
    *(uint8_t*)0x7fff001fedcd = 0xa2;
    *(uint8_t*)0x7fff001fedcc = 0x3a;
    *(uint8_t*)0x7fff001fedcb = 0xea;
    *(uint8_t*)0x7fff001fedca = 0x99;
    *(uint8_t*)0x7fff001fedc9 = 0x9c;
    *(uint64_t*)0x7fff001fedc8 = v13624;

    // 0x140e53a94: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v13153;

    // 0x140e53aaf: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0xd608d74e;

    // 0x140e53ac5: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140e53acc: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v14010;

    // 0x140e53ada: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v14027;

    // 0x140e53ae6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v13985;

    // 0x140e53b0c: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x6b;
    *(uint8_t*)0x7fff001fed2a = 0x4;
    *(uint8_t*)0x7fff001fed29 = 0x6b;
    *(uint64_t*)0x7fff001fed28 = v13989;

    // 0x140e53b1a: cmp cx, dx
    *(bytes<0>*)<sym> = 0x459;

    // 0x140e53b21: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v13077;

    // 0x140e53b2b: cmp r11w, dx
    *(bytes<0>*)<sym> = 0xf8b2;

    // 0x140e53b66: cmp r8w, cx
    *(bytes<0>*)<sym> = 0xffb9;

    // 0x140e53b71: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x47;

    // 0x140e53b81: cmp dx, cx
    *(bytes<0>*)<sym> = 0xff73;

    // 0x140e53ba4: test r9d, 0xfff
    *(bytes<0>*)<sym> = 0xf73;

    // 0x140e53be7: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v14328;

    // 0x140e53bf7: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v14471;

    // 0x140e53c01: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v14324;

    // 0x140e53c19: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v14530;

    // 0x140e53c3c: cmp si, r11w
    *(bytes<0>*)<sym> = 0x459;

    // 0x140e53c45: cmp r13w, r11w
    *(bytes<0>*)<sym> = 0xf8b2;

    // 0x140e53c6f: cmp bx, di
    *(bytes<0>*)<sym> = 0xfff9;

    // 0x140e53c85: cmp r11w, di
    *(bytes<0>*)<sym> = 0xfff3;

    // 0x140e53d97: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53da4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15053;

    // 0x140e53db0: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0x6d;
    *(uint64_t*)0x7fff001fed18 = v15073;

    // 0x140e53dbe: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v15090;

    // 0x140e53dca: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v15111;

    // 0x140e53dde: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v15136;

    // 0x140e53e2c: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x1459;

    // 0x140e53e36: cmp bx, r10w
    *(bytes<0>*)<sym> = 0xe8b2;

    // 0x140e53e62: cmp r13w, bx
    *(bytes<0>*)<sym> = 0x13ee;

    // 0x140e53e6d: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x2c12;

    // 0x140e53e7e: cmp r11w, bx
    *(bytes<0>*)<sym> = 0xe7dd;

    // 0x140e53e89: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x27dd;

    // 0x140e53ee6: cmp dx, si
    *(bytes<0>*)<sym> = 0x1459;

    // 0x140e53efe: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xe8b2;

    // 0x140e53f25: cmp r10w, si
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x140e53f2c: test r11w, r11w
    *(bytes<0>*)<sym> = 0x2;

    // 0x140e53f39: cmp r8w, si
    *(bytes<0>*)<sym> = 0xfffd;

    // 0x140e53f40: test r12w, r12w
    *(bytes<0>*)<sym> = 0x3;

    // 0x140e54048: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5409b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v16088;

    // 0x140e54159: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v16311;

    // 0x140e54190: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v16017;

    // 0x140e54277: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v16671;

    // 0x140e5427e: mov dword ptr [rbp - 0x98], r9d
    *(uint32_t*)0x7fff001fed98 = 0xd608d74e;

    // 0x140e5428e: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140e54298: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v16725;

    // 0x140e542a9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v16742;

    // 0x140e542c1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v16772;

    // 0x140e542fc: cmp ax, bx
    *(bytes<0>*)<sym> = 0x459;

    // 0x140e54306: cmp r11w, bx
    *(bytes<0>*)<sym> = 0xf8b2;

    // 0x140e54344: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0xffb9;

    // 0x140e5434f: test edi, 0xfff
    *(bytes<0>*)<sym> = 0x47;

    // 0x140e5435f: cmp ax, r12w
    *(bytes<0>*)<sym> = 0xff73;

    // 0x140e54381: test esi, 0xfff
    *(bytes<0>*)<sym> = 0xf73;

    // 0x140e543ba: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0xd74e;

    // 0x140e543c3: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v17038;

    // 0x140e543cf: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v17181;

    // 0x140e543d5: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v17034;

    // 0x140e543e8: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v17236;

    // 0x140e5440b: cmp si, ax
    *(bytes<0>*)<sym> = 0x459;

    // 0x140e54413: cmp r13w, ax
    *(bytes<0>*)<sym> = 0xf8b2;

    // 0x140e5443a: cmp r11w, di
    *(bytes<0>*)<sym> = 0xfff9;

    // 0x140e54451: cmp ax, di
    *(bytes<0>*)<sym> = 0xfff3;

    // 0x140e54561: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54571: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v17766;

    // 0x140e5457d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v17786;

    // 0x140e54588: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x1a;
    *(uint8_t*)0x7fff001fed5e = 0xe0;
    *(uint8_t*)0x7fff001fed5d = 0xcd;
    *(uint8_t*)0x7fff001fed5c = 0x31;
    *(uint8_t*)0x7fff001fed5b = 0x51;
    *(uint8_t*)0x7fff001fed5a = 0x15;
    *(uint8_t*)0x7fff001fed59 = 0xf9;
    *(uint64_t*)0x7fff001fed58 = v17803;

    // 0x140e545a6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v17834;

    // 0x140e545b8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x54;
    *(uint8_t*)0x7fff001fed66 = 0xe0;
    *(uint8_t*)0x7fff001fed65 = 0x79;
    *(uint8_t*)0x7fff001fed64 = 0xc8;
    *(uint8_t*)0x7fff001fed63 = 0xbe;
    *(uint8_t*)0x7fff001fed62 = 0x53;
    *(uint8_t*)0x7fff001fed61 = 0x45;
    *(uint64_t*)0x7fff001fed60 = v17857;

    // 0x140e545d3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x28;
    *(uint8_t*)0x7fff001fed6e = 0x2;
    *(uint8_t*)0x7fff001fed6d = 0x81;
    *(uint8_t*)0x7fff001fed6c = 0xe3;
    *(uint8_t*)0x7fff001fed6b = 0x5e;
    *(uint8_t*)0x7fff001fed6a = 0x2f;
    *(uint8_t*)0x7fff001fed69 = 0x96;
    *(uint64_t*)0x7fff001fed68 = v17887;

    // 0x140e545df: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v17906;

    // 0x140e5462f: cmp ax, r9w
    *(bytes<0>*)<sym> = 0x1459;

    // 0x140e54639: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0xe8b2;

    // 0x140e54663: cmp di, bx
    *(bytes<0>*)<sym> = 0x13ee;

    // 0x140e5466d: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x2c12;

    // 0x140e5467e: cmp r9w, bx
    *(bytes<0>*)<sym> = 0xe7dd;

    // 0x140e54689: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x27dd;

    // 0x140e546e0: cmp cx, di
    *(bytes<0>*)<sym> = 0x1459;

    // 0x140e546f6: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xe8b2;

    // 0x140e5471d: cmp si, di
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x140e54723: test r9w, r9w
    *(bytes<0>*)<sym> = 0x2;

    // 0x140e54730: cmp r8w, di
    *(bytes<0>*)<sym> = 0xfffd;

    // 0x140e54737: test r12w, r12w
    *(bytes<0>*)<sym> = 0x3;

    // 0x140e54842: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e548fa: cmp dil, 1
    *(bytes<0>*)<sym> = 0x4;

    // 0x140e54902: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54929: cmp r8b, 8
    *(bytes<0>*)<sym> = 0x7;

    // 0x140e54933: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e549d5: cmp dil, 2
    *(bytes<0>*)<sym> = 0x5;

    // 0x140e549dc: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54a06: cmp dil, 1
    *(bytes<0>*)<sym> = 0xf;

    // 0x140e54a0c: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54a81: mov qword ptr [rdx + r9], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x98;
    *(uint8_t*)0x7fff001fecc6 = 0xab;
    *(uint8_t*)0x7fff001fecc5 = 0x90;
    *(uint8_t*)0x7fff001fecc4 = 0x2;
    *(uint8_t*)0x7fff001fecc3 = 0x33;
    *(uint8_t*)0x7fff001fecc2 = 0xfb;
    *(uint8_t*)0x7fff001fecc1 = 0x33;
    *(uint64_t*)0x7fff001fecc0 = v19593;

    // 0x140e54b49: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x98;
    *(uint8_t*)0x7fff001fee0e = 0xab;
    *(uint8_t*)0x7fff001fee0d = 0x90;
    *(uint8_t*)0x7fff001fee0c = 0x2;
    *(uint8_t*)0x7fff001fee0b = 0x33;
    *(uint8_t*)0x7fff001fee0a = 0xfb;
    *(uint8_t*)0x7fff001fee09 = 0x33;
    *(uint64_t*)0x7fff001fee08 = v19822;

    // 0x140e54b55: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x98;
    *(uint8_t*)0x7fff001fee26 = 0xab;
    *(uint8_t*)0x7fff001fee25 = 0x90;
    *(uint8_t*)0x7fff001fee24 = 0x2;
    *(uint8_t*)0x7fff001fee23 = 0x33;
    *(uint8_t*)0x7fff001fee22 = 0xfb;
    *(uint8_t*)0x7fff001fee21 = 0x33;
    *(uint64_t*)0x7fff001fee20 = v19839;

    // 0x140e54b61: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x98;
    *(uint8_t*)0x7fff001fede6 = 0xab;
    *(uint8_t*)0x7fff001fede5 = 0x90;
    *(uint8_t*)0x7fff001fede4 = 0x2;
    *(uint8_t*)0x7fff001fede3 = 0x33;
    *(uint8_t*)0x7fff001fede2 = 0xfb;
    *(uint8_t*)0x7fff001fede1 = 0x33;
    *(uint64_t*)0x7fff001fede0 = v19856;

    // 0x140e54b6d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x98;
    *(uint8_t*)0x7fff001fed96 = 0xab;
    *(uint8_t*)0x7fff001fed95 = 0x90;
    *(uint8_t*)0x7fff001fed94 = 0x2;
    *(uint8_t*)0x7fff001fed93 = 0x33;
    *(uint8_t*)0x7fff001fed92 = 0xfb;
    *(uint8_t*)0x7fff001fed91 = 0x33;
    *(uint64_t*)0x7fff001fed90 = v19873;

    // 0x140e54b7f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x98;
    *(uint8_t*)0x7fff001fedf6 = 0xab;
    *(uint8_t*)0x7fff001fedf5 = 0x90;
    *(uint8_t*)0x7fff001fedf4 = 0x2;
    *(uint8_t*)0x7fff001fedf3 = 0x33;
    *(uint8_t*)0x7fff001fedf2 = 0xfb;
    *(uint8_t*)0x7fff001fedf1 = 0x33;
    *(uint64_t*)0x7fff001fedf0 = v19892;

    // 0x140e54c8f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v20212;

    // 0x140e54d77: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xa1;
    *(uint8_t*)0x7fff001fedde = 0x82;
    *(uint8_t*)0x7fff001feddd = 0x35;
    *(uint8_t*)0x7fff001feddc = 0x6a;
    *(uint8_t*)0x7fff001feddb = 0xe6;
    *(uint8_t*)0x7fff001fedda = 0xa7;
    *(uint8_t*)0x7fff001fedd9 = 0xdb;
    *(uint64_t*)0x7fff001fedd8 = v20473;

    // 0x140e54d88: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xc1;
    *(uint8_t*)0x7fff001fedae = 0x5f;
    *(uint8_t*)0x7fff001fedad = 0xe5;
    *(uint8_t*)0x7fff001fedac = 0xa5;
    *(uint8_t*)0x7fff001fedab = 0x4c;
    *(uint8_t*)0x7fff001fedaa = 0xae;
    *(uint8_t*)0x7fff001feda9 = 0xb;
    *(uint64_t*)0x7fff001feda8 = v20493;

    // 0x140e54d92: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x5a;
    *(uint8_t*)0x7fff001fee16 = 0xb;
    *(uint8_t*)0x7fff001fee15 = 0x75;
    *(uint8_t*)0x7fff001fee14 = 0xa7;
    *(uint8_t*)0x7fff001fee13 = 0x80;
    *(uint8_t*)0x7fff001fee12 = 0xa9;
    *(uint8_t*)0x7fff001fee11 = 0x3e;
    *(uint64_t*)0x7fff001fee10 = v20512;

    // 0x140e54d99: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0xdd;
    *(uint8_t*)0x7fff001fed9e = 0xfd;
    *(uint8_t*)0x7fff001fed9d = 0xed;
    *(uint8_t*)0x7fff001fed9c = 0xb8;
    *(uint8_t*)0x7fff001fed9b = 0x33;
    *(uint8_t*)0x7fff001fed9a = 0x32;
    *(uint8_t*)0x7fff001fed99 = 0x6a;
    *(uint64_t*)0x7fff001fed98 = v20531;

    // 0x140e54dee: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfc94436b90e5707;

    // 0x140e54dfc: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v20647;

    // 0x140e54ebd: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v20862;

    // 0x140e54ee3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20903;

    // 0x140e54ef5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v20918;

    // 0x140e54f32: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v20975;

    // 0x140e54f4f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9f3bf35b3562a5f7;

    // 0x140e54f62: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21031;

    // 0x140e54f95: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xf3;
    *(uint8_t*)0x7fff001fedbe = 0xe8;
    *(uint8_t*)0x7fff001fedbd = 0xbb;
    *(uint8_t*)0x7fff001fedbc = 0x59;
    *(uint8_t*)0x7fff001fedbb = 0xa7;
    *(uint8_t*)0x7fff001fedba = 0x13;
    *(uint8_t*)0x7fff001fedb9 = 0x2e;
    *(uint64_t*)0x7fff001fedb8 = v21102;

    // 0x140e55078: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21366;

    // 0x140e550c2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x960e5d16057d8aa0;

    // 0x140e550d6: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21473;

    // 0x140e5527a: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t580;
    *(uint8_t*)0x7fff001fedd6 = t581;
    *(uint8_t*)0x7fff001fedd5 = t582;
    *(uint8_t*)0x7fff001fedd4 = t583;
    *(uint8_t*)0x7fff001fedd3 = t584;
    *(uint8_t*)0x7fff001fedd2 = t585;
    *(uint8_t*)0x7fff001fedd1 = t586;
    *(uint64_t*)0x7fff001fedd0 = v21966;

    // 0x140e5529a: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v21913;

    // 0x140e552ab: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xf3;
    *(uint8_t*)0x7fff001fee06 = 0xc2;
    *(uint8_t*)0x7fff001fee05 = 0xdc;
    *(uint8_t*)0x7fff001fee04 = 0x19;
    *(uint8_t*)0x7fff001fee03 = 0xaa;
    *(uint8_t*)0x7fff001fee02 = 0x56;
    *(uint8_t*)0x7fff001fee01 = 0x4b;
    *(uint64_t*)0x7fff001fee00 = v22043;

    // 0x140e552e9: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v22135;

    // 0x140e55310: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = 0xf3;
    *(uint8_t*)0x7fff001fee46 = 0xc2;
    *(uint8_t*)0x7fff001fee45 = 0xdc;
    *(uint8_t*)0x7fff001fee44 = 0x19;
    *(uint8_t*)0x7fff001fee43 = 0xaa;
    *(uint8_t*)0x7fff001fee42 = 0x56;
    *(uint8_t*)0x7fff001fee41 = 0x4b;
    *(uint64_t*)0x7fff001fee40 = v22051;

    // 0x140e55313: mov qword ptr [r15 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v22184;

    // 0x140e5531e: mov eax, r11d
    *(bytes<0>*)<sym> = t587;

    // 0x140e55321: and eax, 0x418a83f6
    *(bytes<0>*)<sym> = t588;

    // 0x140e55326: add eax, eax
    *(bytes<0>*)<sym> = t589;

    // 0x140e55357: and eax, 0x2709d22d
    *(bytes<0>*)<sym> = t590;

    // 0x140e5535c: cmp r9, rdi
    *(bytes<0>*)<sym> = t591;

    // 0x140e5535f: adc edx, 0
    *(bytes<0>*)<sym> = t592;

    // 0x140e55365: cmp r9, r8
    *(bytes<0>*)<sym> = t593;

    // 0x140e55368: sbb edx, eax
    *(bytes<0>*)<sym> = t594;

    // 0x140e5536a: add edx, 0x1384e916
    *(bytes<0>*)<sym> = t595;

    // 0x140e55381: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22182;

    // 0x140e5538f: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t596;
    *(uint8_t*)0x7fff001fee76 = t597;
    *(uint8_t*)0x7fff001fee75 = t598;
    *(uint8_t*)0x7fff001fee74 = t599;
    *(uint8_t*)0x7fff001fee73 = t600;
    *(uint8_t*)0x7fff001fee72 = t601;
    *(uint8_t*)0x7fff001fee71 = t602;
    *(uint64_t*)0x7fff001fee70 = v22376;

    // 0x140e553ab: mov qword ptr [r15 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v22411;

    // 0x140e553c3: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t603;
    *(uint8_t*)0x7fff001fee96 = t604;
    *(uint8_t*)0x7fff001fee95 = t605;
    *(uint8_t*)0x7fff001fee94 = t606;
    *(uint8_t*)0x7fff001fee93 = t607;
    *(uint8_t*)0x7fff001fee92 = t608;
    *(uint8_t*)0x7fff001fee91 = t609;
    *(uint64_t*)0x7fff001fee90 = v22446;

    // 0x140e553e2: mov qword ptr [r15 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t610;
    *(uint8_t*)0x7fff001feece = t611;
    *(uint8_t*)0x7fff001feecd = t612;
    *(uint8_t*)0x7fff001feecc = t613;
    *(uint8_t*)0x7fff001feecb = t614;
    *(uint8_t*)0x7fff001feeca = t615;
    *(uint8_t*)0x7fff001feec9 = t616;
    *(uint64_t*)0x7fff001feec8 = v22501;

    // 0x140e55405: mov qword ptr [r15 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v22532;

    // 0x140e5543e: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v22624;

    // 0x140e55499: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x4e;
    *(uint8_t*)0x7fff001fef36 = 0x13;
    *(uint8_t*)0x7fff001fef35 = 0xa4;
    *(uint8_t*)0x7fff001fef34 = 0x5a;
    *(uint8_t*)0x7fff001fef33 = 0x41;
    *(uint8_t*)0x7fff001fef32 = 0x8a;
    *(uint8_t*)0x7fff001fef31 = 0x83;
    *(uint64_t*)0x7fff001fef30 = v22714;

    // 0x140e554b5: mov qword ptr [r15 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t617;
    *(uint8_t*)0x7fff001fef3e = t618;
    *(uint8_t*)0x7fff001fef3d = t619;
    *(uint8_t*)0x7fff001fef3c = t620;
    *(uint8_t*)0x7fff001fef3b = t621;
    *(uint8_t*)0x7fff001fef3a = t622;
    *(uint8_t*)0x7fff001fef39 = t623;
    *(uint64_t*)0x7fff001fef38 = v22749;

    // 0x140e554d1: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t624;
    *(uint8_t*)0x7fff001fef66 = t625;
    *(uint8_t*)0x7fff001fef65 = t626;
    *(uint8_t*)0x7fff001fef64 = t627;
    *(uint8_t*)0x7fff001fef63 = t628;
    *(uint8_t*)0x7fff001fef62 = t629;
    *(uint8_t*)0x7fff001fef61 = t630;
    *(uint64_t*)0x7fff001fef60 = v22784;

    // 0x140e555b6: mov qword ptr [r15 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x80;
    *(uint64_t*)0x7fff001fef90 = v23004;

    // 0x140e555d2: mov qword ptr [r15 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t631;
    *(uint8_t*)0x7fff001fef9e = t632;
    *(uint8_t*)0x7fff001fef9d = t633;
    *(uint8_t*)0x7fff001fef9c = t634;
    *(uint8_t*)0x7fff001fef9b = t635;
    *(uint8_t*)0x7fff001fef9a = t636;
    *(uint8_t*)0x7fff001fef99 = t637;
    *(uint64_t*)0x7fff001fef98 = v23039;

    // 0x140e555f5: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v23074;

    // 0x140e55629: mov qword ptr [r15 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v23149;

    // 0x140e55669: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v23211;

    // 0x140e556a8: mov qword ptr [r15 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v23266;

    // 0x14048b36f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x14048b374;

    // 0x14048b37c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x14048b380;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t638;
    *(uint8_t*)0x7fff001feff6 = t639;
    *(uint8_t*)0x7fff001feff5 = t640;
    *(uint8_t*)0x7fff001feff4 = t641;
    *(uint8_t*)0x7fff001feff3 = t642;
    *(uint8_t*)0x7fff001feff2 = t643;
    *(uint8_t*)0x7fff001feff1 = t644;
    *(uint64_t*)0x7fff001feff0 = v23439;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t645;
    *(uint8_t*)0x7fff001fefee = t646;
    *(uint8_t*)0x7fff001fefed = t647;
    *(uint8_t*)0x7fff001fefec = t648;
    *(uint8_t*)0x7fff001fefeb = t649;
    *(uint8_t*)0x7fff001fefea = t650;
    *(uint8_t*)0x7fff001fefe9 = t651;
    *(uint64_t*)0x7fff001fefe8 = v23447;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t652;
    *(uint8_t*)0x7fff001fefe6 = t653;
    *(uint8_t*)0x7fff001fefe5 = t654;
    *(uint8_t*)0x7fff001fefe4 = t655;
    *(uint8_t*)0x7fff001fefe3 = t656;
    *(uint8_t*)0x7fff001fefe2 = t657;
    *(uint8_t*)0x7fff001fefe1 = t658;
    *(uint64_t*)0x7fff001fefe0 = v23479;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x80;
    *(uint64_t*)0x7fff001fefd8 = v23477;
```
