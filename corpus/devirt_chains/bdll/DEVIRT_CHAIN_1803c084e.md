# Devirtualized pseudocode — chain bdll_1803c084e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c084e` |
| seed | `0x18a339106e1e908d` |
| insns_emulated | `4000` |
| expected_insns | `950` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db680959` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3272 |
| raw mem_writes | 4712 |
| stmts after lifting | 7426 |
| constant-only writes before fold | 4750 |
| constant-only writes after fold  | 4750 |
| byte-stores coalesced | 425 |
| stmts killed by DCE | 3982 |
| CSE duplicate RHS avoided | 118 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db68095b
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v2851 - v2794)
    t3 = (v2909 - v2902)
    t4 = (v2938 + v2930)
    t5 = (v3012 + v2993)
    t6 = (v3033 + v2902)
    t7 = (v3225 - v3215)
    t8 = (v3240 + v3232)
    t9 = (v3289 - v3215)
   t10 = (v3296 - v3250)
   t11 = (v3312 + v3304)
   t12 = (v3215 + v2917)
   t13 = (v3322 + v3250)
   t14 = concat(extract<63:8>(v2247), 0x1)
   t15 = (v3844 + v3846)
   t16 = (v3854 - v3850)
   t17 = (v3850 + v3870)
   t18 = -(v5991)
   t19 = (v6018 - v6001)
   t20 = (v6260 + v3193)
   t21 = (v6262 - v6256)
   t22 = (v6256 + v6278)
   t23 = (v6256 + v2973)
   t24 = (v6296 - v6286)
   t25 = (v6303 - v6284)
   t26 = (v6254 - v6282)
   t27 = (v6343 + v6335)
   t28 = (v6353 + v6282)
   t29 = concat(extract<63:8>(v6403), 0x1)
   t30 = concat(extract<63:8>(v6403), 0x97)
   t31 = (v6495 - v5991)
   t32 = (v6577 - v6559)
   t33 = (v6579 - v6599)
   t34 = (v6711 - v6713)
   t35 = (v6715 - v6704)
   t36 = (v6731 + v6723)
   t37 = (v6704 + v6741)
   t38 = (v6747 - v6754)
   t39 = (v6764 + v6756)
   t40 = (v6733 - v6741)
   t41 = (v6778 - v6774)
   t42 = (v6796 - v6754)
   t43 = (v6803 - v6774)
   t44 = (v6835 + v6827)
   t45 = (v6845 + v6741)
   t46 = (v6853 + v6774)
   t47 = (v6907 + v6899)
   t48 = (v6944 - v6946)
   t49 = (v7147 + v6979)
   t50 = -(v6979)
   t51 = (v7172 + v7149)
   t52 = (v7329 - v7327)
   t53 = (v7331 - v7320)
   t54 = (v7349 + v7347)
   t55 = (v7770 * v7768)
   t56 = (v7776 >> 0x20)
   t57 = (v7785 >> 0x3c)
   t58 = (v7778 >> (zext<64>(extract<7:0>(v7787)) & 0x3f))
   t59 = concat(extract<63:8>(v8031), 0x1)
   t60 = concat(extract<63:8>(v8031), 0x9)
   t61 = (v10956 - v10958)
   t62 = (v10960 - v10949)
   t63 = (v10937 + v10968)
   t64 = (v10986 + v10968)
   t65 = (v10993 - v11003)
   t66 = (v11015 + v11007)
   t67 = (v11003 + v10949)
   t68 = (v11039 - v11025)
   t69 = (v11041 - v10958)
   t70 = (v11051 - v11035)
   t71 = (v11069 + v11067)
   t72 = (v11025 + v11049)
   t73 = (v11079 + v11035)
   t74 = (v11380 ^ v11376)
   t75 = (v11382 * v11376)
   t76 = (v11393 >> 0x3c)
   t77 = (v11402 >> 0x20)
   t78 = (v11404 >> (zext<64>(extract<7:0>(v11395)) & 0x3f))
   t79 = (v11411 ^ v11389)
   t80 = (v11426 * v11376)
   t81 = (v11439 ^ v11437)
   t82 = (v11441 * v11437)
   t83 = (v11452 >> 0x3c)
   t84 = (v11461 >> 0x20)
   t85 = (v11463 >> (zext<64>(extract<7:0>(v11454)) & 0x3f))
   t86 = (v11470 ^ v11448)
   t87 = (v11477 * v11437)
   t88 = (v11433 ^ v11484)
   t89 = (v11495 + v11488)
   t90 = (v11507 ^ v11505)
   t91 = (v11509 * v11505)
   t92 = (v11520 >> 0x3c)
   t93 = (v11529 >> 0x20)
   t94 = (v11531 >> (zext<64>(extract<7:0>(v11522)) & 0x3f))
   t95 = (v11538 ^ v11516)
   t96 = (v11545 * v11505)
   t97 = (v11552 ^ v11484)
   t98 = (v11565 ^ v11563)
   t99 = (v11567 * v11563)
  t100 = (v11578 >> 0x3c)
  t101 = (v11587 >> 0x20)
  t102 = (v11589 >> (zext<64>(extract<7:0>(v11580)) & 0x3f))
  t103 = (v11603 ^ v11556)
  t104 = (v11596 ^ v11574)
  t105 = (v11612 * v11563)
  t106 = (v11619 ^ v11484)
  t107 = (v11630 ^ v11623)
  t108 = (v11632 | v11605)
  t109 = concat(0x0, ((v11668 == 1) ? 0x1 : 0x0))
  t110 = (v11674 ^ v11672)
  t111 = (v11676 * v11672)
  t112 = (v11687 >> 0x3c)
  t113 = (v11696 >> 0x20)
  t114 = (v11698 >> (zext<64>(extract<7:0>(v11689)) & 0x3f))
  t115 = (v11705 ^ v11683)
  t116 = (v11712 * v11672)
  t117 = (v11719 ^ v11484)
  t118 = concat(0x0, ((v11745 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v11799)
  t120 = (v11497 * v11800)
  t121 = (v11976 - v11963)
  t122 = (v11988 + v11963)
  t123 = (v12179 - v12171)
  t124 = (v12189 + v12181)
  t125 = (v12411 - v12245)
  t126 = (v12608 - v12245)
  t127 = (v12610 - v12434)
  t128 = (v12626 + v12618)
  t129 = (v12747 + v12245)
  t130 = (v12723 - v12245)
  t131 = (v12757 - v12434)
  t132 = (v12781 - v12749)
  t133 = (v12818 + v12810)
  t134 = (v12749 + v9071)
  t135 = (v12844 + v12836)
  t136 = (v12888 * v12890)
  t137 = zext<?>(v12896)
  t138 = (v12890 - v12897)
  t139 = (v12892 - v12897)
  t140 = (v12915 - v12911)
  t141 = (v12899 - v12911)
  t142 = (v12911 + v12897)
  t143 = (v13027 + v12964)
  t144 = (v13222 - v13215)
  t145 = (v13240 - v13215)
  t146 = (v13242 - v13236)
  t147 = (v13224 - v13236)
  t148 = (v13236 + v13215)
  t149 = (v13280 + v13304)
  t150 = (v13296 - v13304)
  t151 = (v13788 - v13215)
  t152 = (v13790 - v13784)
  t153 = (v13862 + v9162)
  t154 = (v13880 - v13888)
  t155 = (v13945 - v13947)
  t156 = (v14006 * v11800)
  t157 = (v14012 + v14008)
  t158 = (v14030 - v13947)
  t159 = (v14026 + v13947)
  t160 = (v14032 - v14026)
  t161 = (v13949 - v14026)
  t162 = (v14008 - v14022)
  t163 = (v14090 + v14082)
  t164 = (v14110 + v14136)
  t165 = (v14126 - v14136)
  t166 = concat(extract<63:8>(v14042), 0x0)
  t167 = concat(extract<63:8>(v14042), 0x8)
  t168 = (v14197 * v14199)
  t169 = (v14199 - v14181)
  t170 = (v14205 + v14213)
  t171 = (v14245 - v14181)
  t172 = (v14253 + v14213)
  t173 = (v14629 * v11800)
  t174 = (v14643 + v14635)
  t175 = (v14635 - v14653)
  t176 = (v14665 + v14657)
  t177 = (v14687 + v14679)
  t178 = (v14631 + v9110)
  t179 = (v14701 + v14022)
  t180 = (v14717 + v14653)
  t181 = (v14749 + v14741)
  t182 = (v14751 + v12869)
  t183 = (v14985 * v14983)
  t184 = (v14991 >> 0x20)
  t185 = (v15000 >> 0x3c)
  t186 = (v14993 >> (zext<64>(extract<7:0>(v15002)) & 0x3f))
  t187 = concat(extract<63:8>(v15246), 0x1)
  t188 = concat(extract<63:8>(v15246), 0x6b)
  t189 = (v18171 - v18173)
  t190 = (v18175 - v18164)
  t191 = (v18152 + v18183)
  t192 = (v18201 + v18183)
  t193 = (v18208 - v18218)
  t194 = (v18230 + v18222)
  t195 = (v18218 + v18164)
  t196 = (v18254 - v18240)
  t197 = (v18256 - v18173)
  t198 = (v18284 + v18282)
  t199 = (v18240 + v18264)
  t200 = (v18595 ^ v18591)
  t201 = (v18597 * v18591)
  t202 = (v18608 >> 0x3c)
  t203 = (v18617 >> 0x20)
  t204 = (v18619 >> (zext<64>(extract<7:0>(v18610)) & 0x3f))
  t205 = (v18626 ^ v18604)
  t206 = (v18641 * v18591)
  t207 = (v18654 ^ v18652)
  t208 = (v18656 * v18652)
  t209 = (v18667 >> 0x3c)
  t210 = (v18676 >> 0x20)
  t211 = (v18678 >> (zext<64>(extract<7:0>(v18669)) & 0x3f))
  t212 = (v18685 ^ v18663)
  t213 = (v18692 * v18652)
  t214 = (v18648 ^ v18699)
  t215 = (v18710 + v18703)
  t216 = (v18722 ^ v18720)
  t217 = (v18724 * v18720)
  t218 = (v18735 >> 0x3c)
  t219 = (v18744 >> 0x20)
  t220 = (v18746 >> (zext<64>(extract<7:0>(v18737)) & 0x3f))
  t221 = (v18753 ^ v18731)
  t222 = (v18760 * v18720)
  t223 = (v18767 ^ v18699)
  t224 = (v18780 ^ v18778)
  t225 = (v18782 * v18778)
  t226 = (v18793 >> 0x3c)
  t227 = (v18802 >> 0x20)
  t228 = (v18804 >> (zext<64>(extract<7:0>(v18795)) & 0x3f))
  t229 = (v18818 ^ v18771)
  t230 = (v18811 ^ v18789)
  t231 = (v18827 * v18778)
  t232 = (v18834 ^ v18699)
  t233 = (v18845 ^ v18838)
  t234 = (v18847 | v18820)
  t235 = concat(0x0, ((v18883 == 1) ? 0x1 : 0x0))
  t236 = (v18889 ^ v18887)
  t237 = (v18891 * v18887)
  t238 = (v18902 >> 0x3c)
  t239 = (v18911 >> 0x20)
  t240 = (v18913 >> (zext<64>(extract<7:0>(v18904)) & 0x3f))
  t241 = (v18920 ^ v18898)
  t242 = (v18927 * v18887)
  t243 = (v18934 ^ v18699)
  t244 = concat(0x0, ((v18960 == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v19014)
  t246 = (v18712 * v19015)
  t247 = (v19191 - v19178)
  t248 = (v19203 + v19178)
  t249 = (v19394 - v19386)
  t250 = (v19404 + v19396)
  t251 = (v19626 - v19460)
  t252 = (v19823 - v19460)
  t253 = (v19841 + v19833)
  t254 = (v19938 - v19460)
  t255 = (v19996 - v19964)
  t256 = (v20033 + v20025)
  t257 = (v19964 + v16286)
  t258 = (v20059 + v20051)
  t259 = (v20103 * v20105)
  t260 = zext<?>(v20111)
  t261 = (v20105 - v20112)
  t262 = (v20107 - v20112)
  t263 = (v20130 - v20126)
  t264 = (v20114 - v20126)
  t265 = (v20126 + v20112)
  t266 = (v20437 - v20430)
  t267 = (v20455 - v20430)
  t268 = (v20457 - v20451)
  t269 = (v20439 - v20451)
  t270 = (v20451 + v20430)
  t271 = (v21003 - v20430)
  t272 = (v21005 - v20999)
  t273 = (v21077 + v16377)
  t274 = (v21095 - v21103)
  t275 = (v21160 - v21162)
  t276 = (v21221 * v19015)
  t277 = (v21227 + v21223)
  t278 = (v21245 - v21162)
  t279 = (v21241 + v21162)
  t280 = (v21247 - v21241)
  t281 = (v21164 - v21241)
  t282 = (v21223 - v21237)
  t283 = (v21305 + v21297)
  t284 = concat(extract<63:8>(v21257), 0x1)
  t285 = concat(extract<63:8>(v21257), 0x6b)
  t286 = (v21844 * v19015)
  t287 = (v21858 + v21850)
  t288 = (v21880 + v21872)
  t289 = (v21902 + v21894)
  t290 = (v21846 + v16325)
  t291 = (v21916 + v21237)
  t292 = (v21964 + v21956)
  t293 = (v21966 + v20084)
  t294 = (v22200 * v22198)
  t295 = (v22206 >> 0x20)
  t296 = (v22215 >> 0x3c)
  t297 = (v22208 >> (zext<64>(extract<7:0>(v22217)) & 0x3f))
  t298 = (v22202 ^ v22224)
  t299 = (v22262 * v22198)
  t300 = (v22269 ^ v22036)
  t301 = (v22324 * v22273)
  t302 = (v22330 ^ v22326)
  t303 = zext<?>(v22352)
  t304 = (v22362 * v22273)
  t305 = (v22368 ^ v22364)
  t306 = (((~(v22417) & ~(v22421)) == 1) ? v22370 : v22413)
  t307 = (v22425 * v22273)
  t308 = (v22431 ^ v22036)
  t309 = (v22444 ^ v22427)
  t310 = (v22458 * v22273)
  t311 = (v22464 - v22460)
  t312 = extract<63:56>(v2059)
  t313 = extract<55:48>(v2059)
  t314 = extract<47:40>(v2059)
  t315 = extract<39:32>(v2059)
  t316 = extract<31:24>(v2059)
  t317 = extract<23:16>(v2059)
  t318 = extract<15:8>(v2059)
  t319 = extract<63:56>(v2050)
  t320 = extract<55:48>(v2050)
  t321 = extract<47:40>(v2050)
  t322 = extract<39:32>(v2050)
  t323 = extract<31:24>(v2050)
  t324 = extract<23:16>(v2050)
  t325 = extract<15:8>(v2050)
  t326 = extract<63:56>(v2056)
  t327 = extract<55:48>(v2056)
  t328 = extract<47:40>(v2056)
  t329 = extract<39:32>(v2056)
  t330 = extract<31:24>(v2056)
  t331 = extract<23:16>(v2056)
  t332 = extract<15:8>(v2056)
  t333 = extract<63:56>(v2048)
  t334 = extract<55:48>(v2048)
  t335 = extract<47:40>(v2048)
  t336 = extract<39:32>(v2048)
  t337 = extract<31:24>(v2048)
  t338 = extract<23:16>(v2048)
  t339 = extract<15:8>(v2048)
  t340 = extract<63:56>(v2049)
  t341 = extract<55:48>(v2049)
  t342 = extract<47:40>(v2049)
  t343 = extract<39:32>(v2049)
  t344 = extract<31:24>(v2049)
  t345 = extract<23:16>(v2049)
  t346 = extract<15:8>(v2049)
  t347 = extract<63:56>(v2055)
  t348 = extract<55:48>(v2055)
  t349 = extract<47:40>(v2055)
  t350 = extract<39:32>(v2055)
  t351 = extract<31:24>(v2055)
  t352 = extract<23:16>(v2055)
  t353 = extract<15:8>(v2055)
  t354 = extract<63:56>(v2054)
  t355 = extract<55:48>(v2054)
  t356 = extract<47:40>(v2054)
  t357 = extract<39:32>(v2054)
  t358 = extract<31:24>(v2054)
  t359 = extract<23:16>(v2054)
  t360 = extract<15:8>(v2054)
  t361 = extract<63:56>(v2051)
  t362 = extract<55:48>(v2051)
  t363 = extract<47:40>(v2051)
  t364 = extract<39:32>(v2051)
  t365 = extract<31:24>(v2051)
  t366 = extract<23:16>(v2051)
  t367 = extract<15:8>(v2051)
  t368 = extract<63:56>(v2247)
  t369 = extract<55:48>(v2247)
  t370 = extract<47:40>(v2247)
  t371 = extract<39:32>(v2247)
  t372 = extract<31:24>(v2247)
  t373 = extract<23:16>(v2247)
  t374 = extract<15:8>(v2247)
  t375 = extract<63:56>(v2058)
  t376 = extract<55:48>(v2058)
  t377 = extract<47:40>(v2058)
  t378 = extract<39:32>(v2058)
  t379 = extract<31:24>(v2058)
  t380 = extract<23:16>(v2058)
  t381 = extract<15:8>(v2058)
  t382 = extract<63:56>(v2053)
  t383 = extract<55:48>(v2053)
  t384 = extract<47:40>(v2053)
  t385 = extract<39:32>(v2053)
  t386 = extract<31:24>(v2053)
  t387 = extract<23:16>(v2053)
  t388 = extract<15:8>(v2053)
  t389 = extract<63:56>(v2057)
  t390 = extract<55:48>(v2057)
  t391 = extract<47:40>(v2057)
  t392 = extract<39:32>(v2057)
  t393 = extract<31:24>(v2057)
  t394 = extract<23:16>(v2057)
  t395 = extract<15:8>(v2057)
  t396 = extract<63:56>(v2794)
  t397 = extract<55:48>(v2794)
  t398 = extract<47:40>(v2794)
  t399 = extract<39:32>(v2794)
  t400 = extract<31:24>(v2794)
  t401 = extract<23:16>(v2794)
  t402 = extract<15:8>(v2794)
  t403 = extract<63:56>(v3014)
  t404 = extract<55:48>(v3014)
  t405 = extract<47:40>(v3014)
  t406 = extract<39:32>(v3014)
  t407 = extract<31:24>(v3014)
  t408 = extract<23:16>(v3014)
  t409 = extract<15:8>(v3014)
  t410 = extract<63:56>(v3100)
  t411 = extract<55:48>(v3100)
  t412 = extract<47:40>(v3100)
  t413 = extract<39:32>(v3100)
  t414 = extract<31:24>(v3100)
  t415 = extract<23:16>(v3100)
  t416 = extract<15:8>(v3100)
  t417 = extract<63:56>(v3126)
  t418 = extract<55:48>(v3126)
  t419 = extract<47:40>(v3126)
  t420 = extract<39:32>(v3126)
  t421 = extract<31:24>(v3126)
  t422 = extract<23:16>(v3126)
  t423 = extract<15:8>(v3126)
  t424 = extract<63:56>(v3139)
  t425 = extract<55:48>(v3139)
  t426 = extract<47:40>(v3139)
  t427 = extract<39:32>(v3139)
  t428 = extract<31:24>(v3139)
  t429 = extract<23:16>(v3139)
  t430 = extract<15:8>(v3139)
  t431 = extract<63:56>(v3152)
  t432 = extract<55:48>(v3152)
  t433 = extract<47:40>(v3152)
  t434 = extract<39:32>(v3152)
  t435 = extract<31:24>(v3152)
  t436 = extract<23:16>(v3152)
  t437 = extract<15:8>(v3152)
  t438 = extract<63:56>(v3165)
  t439 = extract<55:48>(v3165)
  t440 = extract<47:40>(v3165)
  t441 = extract<39:32>(v3165)
  t442 = extract<31:24>(v3165)
  t443 = extract<23:16>(v3165)
  t444 = extract<15:8>(v3165)
  t445 = extract<63:56>(v3178)
  t446 = extract<55:48>(v3178)
  t447 = extract<47:40>(v3178)
  t448 = extract<39:32>(v3178)
  t449 = extract<31:24>(v3178)
  t450 = extract<23:16>(v3178)
  t451 = extract<15:8>(v3178)
  t452 = extract<63:56>(v3193)
  t453 = extract<55:48>(v3193)
  t454 = extract<47:40>(v3193)
  t455 = extract<39:32>(v3193)
  t456 = extract<31:24>(v3193)
  t457 = extract<23:16>(v3193)
  t458 = extract<15:8>(v3193)
  t459 = extract<63:56>(v3897)
  t460 = extract<55:48>(v3897)
  t461 = extract<47:40>(v3897)
  t462 = extract<39:32>(v3897)
  t463 = extract<31:24>(v3897)
  t464 = extract<23:16>(v3897)
  t465 = extract<15:8>(v3897)
  t466 = extract<63:56>(v6001)
  t467 = extract<55:48>(v6001)
  t468 = extract<47:40>(v6001)
  t469 = extract<39:32>(v6001)
  t470 = extract<31:24>(v6001)
  t471 = extract<23:16>(v6001)
  t472 = extract<15:8>(v6001)
  t473 = extract<63:56>(v6149)
  t474 = extract<55:48>(v6149)
  t475 = extract<47:40>(v6149)
  t476 = extract<39:32>(v6149)
  t477 = extract<31:24>(v6149)
  t478 = extract<23:16>(v6149)
  t479 = extract<15:8>(v6149)
  t480 = extract<63:56>(v6403)
  t481 = extract<55:48>(v6403)
  t482 = extract<47:40>(v6403)
  t483 = extract<39:32>(v6403)
  t484 = extract<31:24>(v6403)
  t485 = extract<23:16>(v6403)
  t486 = extract<15:8>(v6403)
  t487 = extract<63:56>(v6536)
  t488 = extract<55:48>(v6536)
  t489 = extract<47:40>(v6536)
  t490 = extract<39:32>(v6536)
  t491 = extract<31:24>(v6536)
  t492 = extract<23:16>(v6536)
  t493 = extract<15:8>(v6536)
  t494 = extract<63:56>(v6923)
  t495 = extract<55:48>(v6923)
  t496 = extract<47:40>(v6923)
  t497 = extract<39:32>(v6923)
  t498 = extract<31:24>(v6923)
  t499 = extract<23:16>(v6923)
  t500 = extract<15:8>(v6923)
  t501 = extract<63:56>(v6960)
  t502 = extract<55:48>(v6960)
  t503 = extract<47:40>(v6960)
  t504 = extract<39:32>(v6960)
  t505 = extract<31:24>(v6960)
  t506 = extract<23:16>(v6960)
  t507 = extract<15:8>(v6960)
  t508 = extract<63:56>(v7176)
  t509 = extract<55:48>(v7176)
  t510 = extract<47:40>(v7176)
  t511 = extract<39:32>(v7176)
  t512 = extract<31:24>(v7176)
  t513 = extract<23:16>(v7176)
  t514 = extract<15:8>(v7176)
  t515 = extract<63:56>(v7220)
  t516 = extract<55:48>(v7220)
  t517 = extract<47:40>(v7220)
  t518 = extract<39:32>(v7220)
  t519 = extract<31:24>(v7220)
  t520 = extract<23:16>(v7220)
  t521 = extract<15:8>(v7220)
  t522 = extract<63:56>(v7600)
  t523 = extract<55:48>(v7600)
  t524 = extract<47:40>(v7600)
  t525 = extract<39:32>(v7600)
  t526 = extract<31:24>(v7600)
  t527 = extract<23:16>(v7600)
  t528 = extract<15:8>(v7600)
  t529 = extract<63:56>(v7604)
  t530 = extract<55:48>(v7604)
  t531 = extract<47:40>(v7604)
  t532 = extract<39:32>(v7604)
  t533 = extract<31:24>(v7604)
  t534 = extract<23:16>(v7604)
  t535 = extract<15:8>(v7604)
  t536 = extract<63:56>(v7624)
  t537 = extract<55:48>(v7624)
  t538 = extract<47:40>(v7624)
  t539 = extract<39:32>(v7624)
  t540 = extract<31:24>(v7624)
  t541 = extract<23:16>(v7624)
  t542 = extract<15:8>(v7624)
  t543 = extract<63:56>(v7620)
  t544 = extract<55:48>(v7620)
  t545 = extract<47:40>(v7620)
  t546 = extract<39:32>(v7620)
  t547 = extract<31:24>(v7620)
  t548 = extract<23:16>(v7620)
  t549 = extract<15:8>(v7620)
  t550 = extract<63:56>(v7578)
  t551 = extract<55:48>(v7578)
  t552 = extract<47:40>(v7578)
  t553 = extract<39:32>(v7578)
  t554 = extract<31:24>(v7578)
  t555 = extract<23:16>(v7578)
  t556 = extract<15:8>(v7578)
  t557 = extract<63:56>(v7612)
  t558 = extract<55:48>(v7612)
  t559 = extract<47:40>(v7612)
  t560 = extract<39:32>(v7612)
  t561 = extract<31:24>(v7612)
  t562 = extract<23:16>(v7612)
  t563 = extract<15:8>(v7612)
  t564 = extract<63:56>(v7824)
  t565 = extract<55:48>(v7824)
  t566 = extract<47:40>(v7824)
  t567 = extract<39:32>(v7824)
  t568 = extract<31:24>(v7824)
  t569 = extract<23:16>(v7824)
  t570 = extract<15:8>(v7824)
  t571 = extract<63:56>(v7794)
  t572 = extract<55:48>(v7794)
  t573 = extract<47:40>(v7794)
  t574 = extract<39:32>(v7794)
  t575 = extract<31:24>(v7794)
  t576 = extract<23:16>(v7794)
  t577 = extract<15:8>(v7794)
  t578 = extract<63:56>(v7818)
  t579 = extract<55:48>(v7818)
  t580 = extract<47:40>(v7818)
  t581 = extract<39:32>(v7818)
  t582 = extract<31:24>(v7818)
  t583 = extract<23:16>(v7818)
  t584 = extract<15:8>(v7818)
  t585 = extract<63:56>(v7787)
  t586 = extract<55:48>(v7787)
  t587 = extract<47:40>(v7787)
  t588 = extract<39:32>(v7787)
  t589 = extract<31:24>(v7787)
  t590 = extract<23:16>(v7787)
  t591 = extract<15:8>(v7787)
  t592 = extract<63:56>(v7839)
  t593 = extract<55:48>(v7839)
  t594 = extract<47:40>(v7839)
  t595 = extract<39:32>(v7839)
  t596 = extract<31:24>(v7839)
  t597 = extract<23:16>(v7839)
  t598 = extract<15:8>(v7839)
  t599 = extract<63:56>(v7836)
  t600 = extract<55:48>(v7836)
  t601 = extract<47:40>(v7836)
  t602 = extract<39:32>(v7836)
  t603 = extract<31:24>(v7836)
  t604 = extract<23:16>(v7836)
  t605 = extract<15:8>(v7836)
  t606 = extract<63:56>(v7606)
  t607 = extract<55:48>(v7606)
  t608 = extract<47:40>(v7606)
  t609 = extract<39:32>(v7606)
  t610 = extract<31:24>(v7606)
  t611 = extract<23:16>(v7606)
  t612 = extract<15:8>(v7606)
  t613 = extract<63:56>(v8031)
  t614 = extract<55:48>(v8031)
  t615 = extract<47:40>(v8031)
  t616 = extract<39:32>(v8031)
  t617 = extract<31:24>(v8031)
  t618 = extract<23:16>(v8031)
  t619 = extract<15:8>(v8031)
  t620 = extract<63:56>(v7827)
  t621 = extract<55:48>(v7827)
  t622 = extract<47:40>(v7827)
  t623 = extract<39:32>(v7827)
  t624 = extract<31:24>(v7827)
  t625 = extract<23:16>(v7827)
  t626 = extract<15:8>(v7827)
  t627 = extract<63:56>(v7833)
  t628 = extract<55:48>(v7833)
  t629 = extract<47:40>(v7833)
  t630 = extract<39:32>(v7833)
  t631 = extract<31:24>(v7833)
  t632 = extract<23:16>(v7833)
  t633 = extract<15:8>(v7833)
  t634 = extract<63:56>(v9084)
  t635 = extract<55:48>(v9084)
  t636 = extract<47:40>(v9084)
  t637 = extract<39:32>(v9084)
  t638 = extract<31:24>(v9084)
  t639 = extract<23:16>(v9084)
  t640 = extract<15:8>(v9084)
  t641 = extract<63:56>(v9097)
  t642 = extract<55:48>(v9097)
  t643 = extract<47:40>(v9097)
  t644 = extract<39:32>(v9097)
  t645 = extract<31:24>(v9097)
  t646 = extract<23:16>(v9097)
  t647 = extract<15:8>(v9097)
  t648 = extract<63:56>(v9123)
  t649 = extract<55:48>(v9123)
  t650 = extract<47:40>(v9123)
  t651 = extract<39:32>(v9123)
  t652 = extract<31:24>(v9123)
  t653 = extract<23:16>(v9123)
  t654 = extract<15:8>(v9123)
  t655 = extract<63:56>(v9149)
  t656 = extract<55:48>(v9149)
  t657 = extract<47:40>(v9149)
  t658 = extract<39:32>(v9149)
  t659 = extract<31:24>(v9149)
  t660 = extract<23:16>(v9149)
  t661 = extract<15:8>(v9149)
  t662 = extract<63:56>(v9162)
  t663 = extract<55:48>(v9162)
  t664 = extract<47:40>(v9162)
  t665 = extract<39:32>(v9162)
  t666 = extract<31:24>(v9162)
  t667 = extract<23:16>(v9162)
  t668 = extract<15:8>(v9162)
  t669 = extract<63:56>(v9175)
  t670 = extract<55:48>(v9175)
  t671 = extract<47:40>(v9175)
  t672 = extract<39:32>(v9175)
  t673 = extract<31:24>(v9175)
  t674 = extract<23:16>(v9175)
  t675 = extract<15:8>(v9175)
  t676 = extract<63:56>(v9188)
  t677 = extract<55:48>(v9188)
  t678 = extract<47:40>(v9188)
  t679 = extract<39:32>(v9188)
  t680 = extract<31:24>(v9188)
  t681 = extract<23:16>(v9188)
  t682 = extract<15:8>(v9188)
  t683 = extract<63:56>(v9214)
  t684 = extract<55:48>(v9214)
  t685 = extract<47:40>(v9214)
  t686 = extract<39:32>(v9214)
  t687 = extract<31:24>(v9214)
  t688 = extract<23:16>(v9214)
  t689 = extract<15:8>(v9214)
  t690 = extract<63:56>(v9227)
  t691 = extract<55:48>(v9227)
  t692 = extract<47:40>(v9227)
  t693 = extract<39:32>(v9227)
  t694 = extract<31:24>(v9227)
  t695 = extract<23:16>(v9227)
  t696 = extract<15:8>(v9227)
  t697 = extract<63:56>(v9707)
  t698 = extract<55:48>(v9707)
  t699 = extract<47:40>(v9707)
  t700 = extract<39:32>(v9707)
  t701 = extract<31:24>(v9707)
  t702 = extract<23:16>(v9707)
  t703 = extract<15:8>(v9707)
  t704 = extract<63:56>(v9835)
  t705 = extract<55:48>(v9835)
  t706 = extract<47:40>(v9835)
  t707 = extract<39:32>(v9835)
  t708 = extract<31:24>(v9835)
  t709 = extract<23:16>(v9835)
  t710 = extract<15:8>(v9835)
  t711 = extract<63:56>(v11314)
  t712 = extract<55:48>(v11314)
  t713 = extract<47:40>(v11314)
  t714 = extract<39:32>(v11314)
  t715 = extract<31:24>(v11314)
  t716 = extract<23:16>(v11314)
  t717 = extract<15:8>(v11314)
  t718 = (v11723 - v11730)
  t719 = (extract<31:0>(v11749) & extract<31:0>(v11670))
  t720 = extract<63:56>(v11800)
  t721 = extract<55:48>(v11800)
  t722 = extract<47:40>(v11800)
  t723 = extract<39:32>(v11800)
  t724 = extract<31:24>(v11799)
  t725 = extract<23:16>(v11799)
  t726 = extract<15:8>(v11799)
  t727 = extract<63:56>(v12869)
  t728 = extract<55:48>(v12869)
  t729 = extract<47:40>(v12869)
  t730 = extract<39:32>(v12869)
  t731 = extract<31:24>(v12869)
  t732 = extract<23:16>(v12869)
  t733 = extract<15:8>(v12869)
  t734 = extract<31:0>(v9123)
  t735 = extract<63:56>(v12897)
  t736 = extract<55:48>(v12897)
  t737 = extract<47:40>(v12897)
  t738 = extract<39:32>(v12897)
  t739 = extract<63:56>(v13031)
  t740 = extract<55:48>(v13031)
  t741 = extract<47:40>(v13031)
  t742 = extract<39:32>(v13031)
  t743 = extract<31:24>(v13031)
  t744 = extract<23:16>(v13031)
  t745 = extract<15:8>(v13031)
  t746 = extract<63:56>(v13330)
  t747 = extract<55:48>(v13330)
  t748 = extract<47:40>(v13330)
  t749 = extract<39:32>(v13330)
  t750 = extract<31:24>(v13330)
  t751 = extract<23:16>(v13330)
  t752 = extract<15:8>(v13330)
  t753 = extract<63:56>(v13832)
  t754 = extract<55:48>(v13832)
  t755 = extract<47:40>(v13832)
  t756 = extract<39:32>(v13832)
  t757 = extract<31:24>(v13832)
  t758 = extract<23:16>(v13832)
  t759 = extract<15:8>(v13832)
  t760 = extract<63:56>(v13924)
  t761 = extract<55:48>(v13924)
  t762 = extract<47:40>(v13924)
  t763 = extract<39:32>(v13924)
  t764 = extract<31:24>(v13924)
  t765 = extract<23:16>(v13924)
  t766 = extract<15:8>(v13924)
  t767 = extract<63:56>(v14160)
  t768 = extract<55:48>(v14160)
  t769 = extract<47:40>(v14160)
  t770 = extract<39:32>(v14160)
  t771 = extract<31:24>(v14160)
  t772 = extract<23:16>(v14160)
  t773 = extract<15:8>(v14160)
  t774 = extract<63:56>(v14815)
  t775 = extract<55:48>(v14815)
  t776 = extract<47:40>(v14815)
  t777 = extract<39:32>(v14815)
  t778 = extract<31:24>(v14815)
  t779 = extract<23:16>(v14815)
  t780 = extract<15:8>(v14815)
  t781 = extract<63:56>(v14819)
  t782 = extract<55:48>(v14819)
  t783 = extract<47:40>(v14819)
  t784 = extract<39:32>(v14819)
  t785 = extract<31:24>(v14819)
  t786 = extract<23:16>(v14819)
  t787 = extract<15:8>(v14819)
  t788 = extract<63:56>(v14839)
  t789 = extract<55:48>(v14839)
  t790 = extract<47:40>(v14839)
  t791 = extract<39:32>(v14839)
  t792 = extract<31:24>(v14839)
  t793 = extract<23:16>(v14839)
  t794 = extract<15:8>(v14839)
  t795 = extract<63:56>(v14793)
  t796 = extract<55:48>(v14793)
  t797 = extract<47:40>(v14793)
  t798 = extract<39:32>(v14793)
  t799 = extract<31:24>(v14793)
  t800 = extract<23:16>(v14793)
  t801 = extract<15:8>(v14793)
  t802 = extract<63:56>(v14827)
  t803 = extract<55:48>(v14827)
  t804 = extract<47:40>(v14827)
  t805 = extract<39:32>(v14827)
  t806 = extract<31:24>(v14827)
  t807 = extract<23:16>(v14827)
  t808 = extract<15:8>(v14827)
  t809 = extract<63:56>(v15039)
  t810 = extract<55:48>(v15039)
  t811 = extract<47:40>(v15039)
  t812 = extract<39:32>(v15039)
  t813 = extract<31:24>(v15039)
  t814 = extract<23:16>(v15039)
  t815 = extract<15:8>(v15039)
  t816 = extract<63:56>(v15009)
  t817 = extract<55:48>(v15009)
  t818 = extract<47:40>(v15009)
  t819 = extract<39:32>(v15009)
  t820 = extract<31:24>(v15009)
  t821 = extract<23:16>(v15009)
  t822 = extract<15:8>(v15009)
  t823 = extract<63:56>(v15033)
  t824 = extract<55:48>(v15033)
  t825 = extract<47:40>(v15033)
  t826 = extract<39:32>(v15033)
  t827 = extract<31:24>(v15033)
  t828 = extract<23:16>(v15033)
  t829 = extract<15:8>(v15033)
  t830 = extract<63:56>(v15002)
  t831 = extract<55:48>(v15002)
  t832 = extract<47:40>(v15002)
  t833 = extract<39:32>(v15002)
  t834 = extract<31:24>(v15002)
  t835 = extract<23:16>(v15002)
  t836 = extract<15:8>(v15002)
  t837 = extract<63:56>(v15054)
  t838 = extract<55:48>(v15054)
  t839 = extract<47:40>(v15054)
  t840 = extract<39:32>(v15054)
  t841 = extract<31:24>(v15054)
  t842 = extract<23:16>(v15054)
  t843 = extract<15:8>(v15054)
  t844 = extract<63:56>(v15051)
  t845 = extract<55:48>(v15051)
  t846 = extract<47:40>(v15051)
  t847 = extract<39:32>(v15051)
  t848 = extract<31:24>(v15051)
  t849 = extract<23:16>(v15051)
  t850 = extract<15:8>(v15051)
  t851 = extract<63:56>(v14821)
  t852 = extract<55:48>(v14821)
  t853 = extract<47:40>(v14821)
  t854 = extract<39:32>(v14821)
  t855 = extract<31:24>(v14821)
  t856 = extract<23:16>(v14821)
  t857 = extract<15:8>(v14821)
  t858 = extract<63:56>(v15246)
  t859 = extract<55:48>(v15246)
  t860 = extract<47:40>(v15246)
  t861 = extract<39:32>(v15246)
  t862 = extract<31:24>(v15246)
  t863 = extract<23:16>(v15246)
  t864 = extract<15:8>(v15246)
  t865 = extract<63:56>(v15048)
  t866 = extract<55:48>(v15048)
  t867 = extract<47:40>(v15048)
  t868 = extract<39:32>(v15048)
  t869 = extract<31:24>(v15048)
  t870 = extract<23:16>(v15048)
  t871 = extract<15:8>(v15048)
  t872 = extract<63:56>(v16299)
  t873 = extract<55:48>(v16299)
  t874 = extract<47:40>(v16299)
  t875 = extract<39:32>(v16299)
  t876 = extract<31:24>(v16299)
  t877 = extract<23:16>(v16299)
  t878 = extract<15:8>(v16299)
  t879 = extract<63:56>(v16312)
  t880 = extract<55:48>(v16312)
  t881 = extract<47:40>(v16312)
  t882 = extract<39:32>(v16312)
  t883 = extract<31:24>(v16312)
  t884 = extract<23:16>(v16312)
  t885 = extract<15:8>(v16312)
  t886 = extract<63:56>(v16338)
  t887 = extract<55:48>(v16338)
  t888 = extract<47:40>(v16338)
  t889 = extract<39:32>(v16338)
  t890 = extract<31:24>(v16338)
  t891 = extract<23:16>(v16338)
  t892 = extract<15:8>(v16338)
  t893 = extract<63:56>(v16364)
  t894 = extract<55:48>(v16364)
  t895 = extract<47:40>(v16364)
  t896 = extract<39:32>(v16364)
  t897 = extract<31:24>(v16364)
  t898 = extract<23:16>(v16364)
  t899 = extract<15:8>(v16364)
  t900 = extract<63:56>(v16377)
  t901 = extract<55:48>(v16377)
  t902 = extract<47:40>(v16377)
  t903 = extract<39:32>(v16377)
  t904 = extract<31:24>(v16377)
  t905 = extract<23:16>(v16377)
  t906 = extract<15:8>(v16377)
  t907 = extract<63:56>(v16390)
  t908 = extract<55:48>(v16390)
  t909 = extract<47:40>(v16390)
  t910 = extract<39:32>(v16390)
  t911 = extract<31:24>(v16390)
  t912 = extract<23:16>(v16390)
  t913 = extract<15:8>(v16390)
  t914 = extract<63:56>(v16403)
  t915 = extract<55:48>(v16403)
  t916 = extract<47:40>(v16403)
  t917 = extract<39:32>(v16403)
  t918 = extract<31:24>(v16403)
  t919 = extract<23:16>(v16403)
  t920 = extract<15:8>(v16403)
  t921 = extract<63:56>(v16442)
  t922 = extract<55:48>(v16442)
  t923 = extract<47:40>(v16442)
  t924 = extract<39:32>(v16442)
  t925 = extract<31:24>(v16442)
  t926 = extract<23:16>(v16442)
  t927 = extract<15:8>(v16442)
  t928 = extract<63:56>(v16922)
  t929 = extract<55:48>(v16922)
  t930 = extract<47:40>(v16922)
  t931 = extract<39:32>(v16922)
  t932 = extract<31:24>(v16922)
  t933 = extract<23:16>(v16922)
  t934 = extract<15:8>(v16922)
  t935 = extract<63:56>(v17050)
  t936 = extract<55:48>(v17050)
  t937 = extract<47:40>(v17050)
  t938 = extract<39:32>(v17050)
  t939 = extract<31:24>(v17050)
  t940 = extract<23:16>(v17050)
  t941 = extract<15:8>(v17050)
  t942 = (v18938 - v18945)
  t943 = (extract<31:0>(v18964) & extract<31:0>(v18885))
  t944 = extract<63:56>(v19015)
  t945 = extract<55:48>(v19015)
  t946 = extract<47:40>(v19015)
  t947 = extract<39:32>(v19015)
  t948 = extract<31:24>(v19014)
  t949 = extract<23:16>(v19014)
  t950 = extract<15:8>(v19014)
  t951 = extract<63:56>(v20084)
  t952 = extract<55:48>(v20084)
  t953 = extract<47:40>(v20084)
  t954 = extract<39:32>(v20084)
  t955 = extract<31:24>(v20084)
  t956 = extract<23:16>(v20084)
  t957 = extract<15:8>(v20084)
  t958 = extract<31:0>(v16338)
  t959 = extract<63:56>(v20112)
  t960 = extract<55:48>(v20112)
  t961 = extract<47:40>(v20112)
  t962 = extract<39:32>(v20112)
  t963 = extract<63:56>(v20246)
  t964 = extract<55:48>(v20246)
  t965 = extract<47:40>(v20246)
  t966 = extract<39:32>(v20246)
  t967 = extract<31:24>(v20246)
  t968 = extract<23:16>(v20246)
  t969 = extract<15:8>(v20246)
  t970 = extract<63:56>(v20545)
  t971 = extract<55:48>(v20545)
  t972 = extract<47:40>(v20545)
  t973 = extract<39:32>(v20545)
  t974 = extract<31:24>(v20545)
  t975 = extract<23:16>(v20545)
  t976 = extract<15:8>(v20545)
  t977 = extract<63:56>(v21375)
  t978 = extract<55:48>(v21375)
  t979 = extract<47:40>(v21375)
  t980 = extract<39:32>(v21375)
  t981 = extract<31:24>(v21375)
  t982 = extract<23:16>(v21375)
  t983 = extract<15:8>(v21375)
  t984 = extract<63:56>(v22054)
  t985 = extract<55:48>(v22054)
  t986 = extract<47:40>(v22054)
  t987 = extract<39:32>(v22054)
  t988 = extract<31:24>(v22054)
  t989 = extract<23:16>(v22054)
  t990 = extract<15:8>(v22054)
  t991 = extract<63:56>(v22008)
  t992 = extract<55:48>(v22008)
  t993 = extract<47:40>(v22008)
  t994 = extract<39:32>(v22008)
  t995 = extract<31:24>(v22008)
  t996 = extract<23:16>(v22008)
  t997 = extract<15:8>(v22008)
  t998 = extract<63:56>(v22042)
  t999 = extract<55:48>(v22042)
  t1000 = extract<47:40>(v22042)
  t1001 = extract<39:32>(v22042)
  t1002 = extract<31:24>(v22042)
  t1003 = extract<23:16>(v22042)
  t1004 = extract<15:8>(v22042)
  t1005 = extract<63:56>(v22190)
  t1006 = extract<55:48>(v22190)
  t1007 = extract<47:40>(v22190)
  t1008 = extract<39:32>(v22190)
  t1009 = extract<31:24>(v22190)
  t1010 = extract<23:16>(v22190)
  t1011 = extract<15:8>(v22190)
  t1012 = extract<31:0>(v22332)
  t1013 = -(v22379)
  t1014 = extract<63:56>(v22036)
  t1015 = extract<55:48>(v22036)
  t1016 = extract<47:40>(v22036)
  t1017 = extract<39:32>(v22036)
  t1018 = extract<31:24>(v22036)
  t1019 = extract<23:16>(v22036)
  t1020 = extract<15:8>(v22036)
  t1021 = extract<7:0>(v22460)
  t1022 = (0x2 * extract<7:0>(v22460))
  t1023 = (0x3 * extract<7:0>(v22460))
  t1024 = (0x4 * extract<7:0>(v22460))
  t1025 = (0x5 * extract<7:0>(v22460))
  t1026 = (0x6 * extract<7:0>(v22460))
  t1027 = (0x7 * extract<7:0>(v22460))
  t1028 = (0x8 * extract<7:0>(v22460))
  t1029 = (0x9 * extract<7:0>(v22460))
  t1030 = (0xa * extract<7:0>(v22460))
  t1031 = (0xb * extract<7:0>(v22460))
  t1032 = (0xc * extract<7:0>(v22460))
  t1033 = (0xd * extract<7:0>(v22460))
  t1034 = (0xe * extract<7:0>(v22460))
  t1035 = (0xf * extract<7:0>(v22460))
  t1036 = (0x10 * extract<7:0>(v22460))
  t1037 = (0x11 * extract<7:0>(v22460))
  t1038 = (0x12 * extract<7:0>(v22460))
  t1039 = (0x13 * extract<7:0>(v22460))
  t1040 = (0x14 * extract<7:0>(v22460))
  t1041 = (0x15 * extract<7:0>(v22460))
  t1042 = (0x16 * extract<7:0>(v22460))
  t1043 = (0x17 * extract<7:0>(v22460))
  t1044 = (0x18 * extract<7:0>(v22460))
  t1045 = (0x19 * extract<7:0>(v22460))
  t1046 = (0x1a * extract<7:0>(v22460))
  t1047 = (0x1b * extract<7:0>(v22460))
  t1048 = (0x1c * extract<7:0>(v22460))
  t1049 = (0x1d * extract<7:0>(v22460))
  t1050 = (0x1e * extract<7:0>(v22460))
  t1051 = (0x1f * extract<7:0>(v22460))
  t1052 = (0x20 * extract<7:0>(v22460))
  t1053 = (0x21 * extract<7:0>(v22460))
  t1054 = (0x22 * extract<7:0>(v22460))
  t1055 = (0x23 * extract<7:0>(v22460))
  t1056 = (0x24 * extract<7:0>(v22460))
  t1057 = (0x25 * extract<7:0>(v22460))
  t1058 = (0x26 * extract<7:0>(v22460))
  t1059 = (0x27 * extract<7:0>(v22460))
  t1060 = (0x28 * extract<7:0>(v22460))
  t1061 = (0x29 * extract<7:0>(v22460))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18152f3d8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805ba1ed: mov rbp, rsp
    rbp = v2770;

    // 0x1805ba1f7: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1805ba1ff: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x1805ba207: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1805ba231: setb bl
    rbx = t1;

    // 0x1805ba24d: mov rcx, rax
    rcx = v2851;

    // 0x1805ba253: mov rdi, rcx
    rdi = v2855;

    // 0x1805ba266: imul rdi, rdx
    rdi = v2875;

    // 0x1805ba26a: mov r14, rdx
    r14 = v2849;

    // 0x1805ba27e: sub rax, r9
    rax = t2;

    // 0x1805ba281: mov rdx, r9
    rdx = v2794;

    // 0x1805ba28b: sub rax, r8
    rax = t3;

    // 0x1805ba298: add rsi, rax
    rsi = t4;

    // 0x1805ba2a8: mov r11, rax
    r11 = v2950;

    // 0x1805ba2d7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1805ba2dc: add rax, r9
    rax = t5;

    // 0x1805ba2e6: imul rsi, r14
    rsi = v2940;

    // 0x1805ba30a: mov r15, r12
    r15 = v2673;

    // 0x1805ba320: mov r12, rax
    r12 = v3083;

    // 0x1805ba323: mov r9, qword ptr [r15]
    r9 = v2710;

    // 0x1805ba32d: mov r9, qword ptr [r15 + 0x38]
    r9 = v2050;

    // 0x1805ba338: mov r14, qword ptr [r15 + 0x50]
    r14 = v2234;

    // 0x1805ba340: mov r9, qword ptr [r15 + 0x78]
    r9 = v2048;

    // 0x1805ba348: mov r9, qword ptr [r15 + 0x80]
    r9 = v2049;

    // 0x1805ba356: mov r9, qword ptr [r15 + 0xc8]
    r9 = v2051;

    // 0x1805ba364: mov rax, qword ptr [r15 + 0x120]
    rax = v2058;

    // 0x1805ba372: mov r9, qword ptr [r15 + 0x138]
    r9 = v2053;

    // 0x1805ba380: mov rax, qword ptr [r15 + 0x170]
    rax = v2411;

    // 0x1805ba387: mov r9, qword ptr [r15 + 0x178]
    r9 = v2057;

    // 0x1805ba399: mov r15, rax
    r15 = v3191;

    // 0x1805ba39c: add rsi, r8
    rsi = t6;

    // 0x1805ba3ac: sub r8, rsi
    r8 = t7;

    // 0x1805ba3b9: add rdi, r8
    rdi = t8;

    // 0x1805ba3bc: imul rdi, r12
    rdi = v3242;

    // 0x1805ba3f2: sub r8, rsi
    r8 = t9;

    // 0x1805ba3f5: sub r8, rdi
    r8 = t10;

    // 0x1805ba402: add r9, r8
    r9 = t11;

    // 0x1805ba405: add rsi, rdx
    rsi = t12;

    // 0x1805ba408: add rsi, rdi
    rsi = t13;

    // 0x1805ba40f: add rsi, r9
    rsi = v3330;

    // 0x1805ba431: mov rsi, rcx
    rsi = v2855;

    // 0x1805ba444: or bl, r12b
    rbx = t14;

    // 0x1805ba44a: imul r8, rsi
    r8 = v3386;

    // 0x1805ba46f: mov r8, rcx
    r8 = v2855;

    // 0x1805ba482: imul r9, rsi
    r9 = v3450;

    // 0x1805ba4a8: mov r8, rcx
    r8 = v2855;

    // 0x1805ba4bb: imul r9, rsi
    r9 = v3520;

    // 0x1805ba50e: imul r8, rsi
    r8 = v3610;

    // 0x1805ba571: mov r14, qword ptr [rbp - 0x10]
    r14 = v2849;

    // 0x1805ba575: imul rdi, r14
    rdi = v3717;

    // 0x1805ba599: imul rsi, r12
    rsi = v3758;

    // 0x1805ba5cb: add rdi, r8
    rdi = v3813;

    // 0x1805ba5ce: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2993;

    // 0x1805ba5d5: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3165;

    // 0x1805ba5dc: lea r8, [rcx + rdx]
    r8 = t15;

    // 0x1805ba5e0: imul r8, r14
    r8 = v3848;

    // 0x1805ba5e4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3014;

    // 0x1805ba5eb: sub rcx, r8
    rcx = t16;

    // 0x1805ba607: add r8, rdx
    r8 = t17;

    // 0x1805ba60a: add r8, rcx
    r8 = v3889;

    // 0x1805ba617: mov rax, r15
    rax = v3213;

    // 0x1805ba61a: mov r10, r15
    r10 = v3213;

    // 0x1805ba61d: xor r10, rsi
    r10 = v3905;

    // 0x1805ba624: mov rcx, r10
    rcx = v3918;

    // 0x1805ba62b: mov r9, r10
    r9 = v3918;

    // 0x1805ba63f: mov rbx, r15
    rbx = v3213;

    // 0x1805ba642: xor rbx, r11
    rbx = v3947;

    // 0x1805ba649: mov rcx, rbx
    rcx = v3958;

    // 0x1805ba650: mov rdx, rbx
    rdx = v3958;

    // 0x1805ba672: mov r11, r15
    r11 = v3213;

    // 0x1805ba675: xor r11, r10
    r11 = v4009;

    // 0x1805ba67c: mov rcx, r11
    rcx = v4020;

    // 0x1805ba683: mov rsi, r11
    rsi = v4020;

    // 0x1805ba6a1: mov r11, r15
    r11 = v3213;

    // 0x1805ba6a4: xor r11, r10
    r11 = v4067;

    // 0x1805ba6ab: mov rcx, r11
    rcx = v4078;

    // 0x1805ba6b2: mov rbx, r11
    rbx = v4078;

    // 0x1805ba706: mov r11, r15
    r11 = v3213;

    // 0x1805ba709: xor r11, r10
    r11 = v4187;

    // 0x1805ba710: mov rcx, r11
    rcx = v4198;

    // 0x1805ba717: mov r15, r11
    r15 = v4198;

    // 0x1805ba747: mov r11, rax
    r11 = v3907;

    // 0x1805ba74a: xor r11, r10
    r11 = v4264;

    // 0x1805ba751: mov rcx, r11
    rcx = v4275;

    // 0x1805ba758: mov r9, r11
    r9 = v4275;

    // 0x1805ba78a: mov r10, rax
    r10 = v3907;

    // 0x1805ba78d: xor r10, r8
    r10 = v4346;

    // 0x1805ba794: mov rcx, r10
    rcx = v4357;

    // 0x1805ba79b: mov rdi, r10
    rdi = v4357;

    // 0x1805ba7b9: mov r10, rax
    r10 = v3907;

    // 0x1805ba7bc: xor r10, r8
    r10 = v4404;

    // 0x1805ba7c3: mov rcx, r10
    rcx = v4415;

    // 0x1805ba7ca: mov r11, r10
    r11 = v4415;

    // 0x1805ba7fc: mov r10, r14
    r10 = v3725;

    // 0x1805ba80f: sub r8, rsi
    r8 = v4495;

    // 0x1805ba81c: imul r8, rdx
    r8 = v4497;

    // 0x1805ba833: mov r9, rax
    r9 = v3907;

    // 0x1805ba83a: xor r9, rdx
    r9 = v4538;

    // 0x1805ba841: mov rcx, r9
    rcx = v4560;

    // 0x1805ba848: mov r10, r9
    r10 = v4560;

    // 0x1805ba84f: shr r10, cl
    r10 = v4575;

    // 0x1805ba86e: mov r11, rdx
    r11 = v4624;

    // 0x1805ba87b: xor rax, rdx
    rax = v4628;

    // 0x1805ba882: mov rcx, rax
    rcx = v4637;

    // 0x1805ba889: mov r15, rax
    r15 = v4637;

    // 0x1805ba8aa: add r8, rsi
    r8 = v4518;

    // 0x1805ba8ad: mov rcx, r15
    rcx = v4697;

    // 0x1805ba8c4: add r14, r8
    r14 = v4704;

    // 0x1805ba8d1: mov rax, qword ptr [rbp - 0x58]
    rax = v3352;

    // 0x1805ba8d5: mov rdi, rax
    rdi = v4746;

    // 0x1805ba8d8: xor rdi, rsi
    rdi = v4744;

    // 0x1805ba8df: mov rcx, rdi
    rcx = v4757;

    // 0x1805ba8e6: mov rdx, rdi
    rdx = v4757;

    // 0x1805ba8fd: mov r10, rax
    r10 = v4746;

    // 0x1805ba900: mov r11, rax
    r11 = v4746;

    // 0x1805ba903: xor r10, r8
    r10 = v4793;

    // 0x1805ba90a: mov rcx, r10
    rcx = v4806;

    // 0x1805ba911: mov rdi, r10
    rdi = v4806;

    // 0x1805ba918: shr rdi, cl
    rdi = v4821;

    // 0x1805ba933: mov r8, rax
    r8 = v4746;

    // 0x1805ba936: xor r8, rsi
    r8 = v4857;

    // 0x1805ba93d: mov rcx, r8
    rcx = v4868;

    // 0x1805ba944: mov r10, r8
    r10 = v4868;

    // 0x1805ba98c: imul rdi, rax
    rdi = v4944;

    // 0x1805ba990: mov r9, rdi
    r9 = v4965;

    // 0x1805ba9a6: mov rsi, r11
    rsi = v4797;

    // 0x1805ba9a9: xor rsi, rax
    rsi = v4987;

    // 0x1805ba9b0: mov rcx, rsi
    rcx = v4998;

    // 0x1805ba9b7: mov rdi, rsi
    rdi = v4998;

    // 0x1805ba9dd: mov rdi, rcx
    rdi = v5062;

    // 0x1805ba9ea: mov rsi, r11
    rsi = v4797;

    // 0x1805ba9ed: xor rsi, rax
    rsi = v5066;

    // 0x1805ba9f4: mov rcx, rsi
    rcx = v5077;

    // 0x1805ba9fb: mov r8, rsi
    r8 = v5077;

    // 0x1805baa0a: mov r10, rdi
    r10 = v5108;

    // 0x1805baa1f: mov rax, r8
    rax = v5139;

    // 0x1805baa22: mov r12, r14
    r12 = v4736;

    // 0x1805baa35: mov r14, qword ptr [rbp - 0x40]
    r14 = v3907;

    // 0x1805baa39: mov rdi, r14
    rdi = v5179;

    // 0x1805baa3c: xor rdi, rdx
    rdi = v5177;

    // 0x1805baa43: mov rcx, rdi
    rcx = v5190;

    // 0x1805baa4a: mov rsi, rdi
    rsi = v5190;

    // 0x1805baa72: mov rdi, r14
    rdi = v5179;

    // 0x1805baa75: mov r11, r14
    r11 = v5179;

    // 0x1805baa78: xor rdi, rax
    rdi = v5240;

    // 0x1805baa7f: mov rcx, rdi
    rcx = v5253;

    // 0x1805baa86: mov rdx, rdi
    rdx = v5253;

    // 0x1805baab1: mov rdi, r14
    rdi = v5179;

    // 0x1805baab4: xor rdi, rsi
    rdi = v5309;

    // 0x1805baabb: mov rcx, rdi
    rcx = v5320;

    // 0x1805baac2: mov r8, rdi
    r8 = v5320;

    // 0x1805baae3: mov rdi, rbx
    rdi = v5221;

    // 0x1805baafa: mov r8, qword ptr [rbp - 0x38]
    r8 = v3285;

    // 0x1805bab01: lea rsi, [r9 + rdi]
    rsi = v4969;

    // 0x1805bab05: mov r13, rdi
    r13 = v5378;

    // 0x1805bab23: mov rbx, r10
    rbx = v5452;

    // 0x1805bab39: mov r8, r14
    r8 = v5179;

    // 0x1805bab3c: xor r8, rdi
    r8 = v5474;

    // 0x1805bab43: mov rcx, r8
    rcx = v5485;

    // 0x1805bab4a: mov r10, r8
    r10 = v5485;

    // 0x1805bab85: mov r8, r11
    r8 = v5244;

    // 0x1805bab88: xor r8, rdi
    r8 = v5555;

    // 0x1805bab8f: mov rcx, r8
    rcx = v5566;

    // 0x1805bab96: mov rax, r8
    rax = v5566;

    // 0x1805babb4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4143;

    // 0x1805babbb: mov r8, qword ptr [rbp - 0x108]
    r8 = v4505;

    // 0x1805babc2: imul rdx, r8
    rdx = v5617;

    // 0x1805babc9: mov r10, rdx
    r10 = v5631;

    // 0x1805babdd: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4317;

    // 0x1805babe8: mov rdi, rcx
    rdi = v5656;

    // 0x1805babeb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3113;

    // 0x1805babef: add rdi, rcx
    rdi = v5662;

    // 0x1805bac0d: sub rax, r13
    rax = v5735;

    // 0x1805bac10: sub rax, rbx
    rax = v5743;

    // 0x1805bac27: add rsi, rbx
    rsi = v5769;

    // 0x1805bac3b: add rax, rcx
    rax = v5787;

    // 0x1805bac42: mov rsi, r11
    rsi = v5244;

    // 0x1805bac48: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x1805bac60: mov r11, rdx
    r11 = v5654;

    // 0x1805bac7b: sub rsi, r11
    rsi = v5872;

    // 0x1805bac88: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2796;

    // 0x1805bac92: mov rcx, r8
    rcx = v5625;

    // 0x1805bac95: imul rsi, r8
    rsi = v5880;

    // 0x1805baca0: sub rax, r11
    rax = v5899;

    // 0x1805bacb3: mov rbx, rsi
    rbx = v5942;

    // 0x1805bacc6: mov r8, rax
    r8 = v5962;

    // 0x1805bacd3: mov r11, r9
    r11 = v5820;

    // 0x1805bace1: mov r13, qword ptr [rbp - 0x88]
    r13 = v2794;

    // 0x1805bace8: sub r10, r13
    r10 = t18;

    // 0x1805baceb: imul r10, rcx
    r10 = v5993;

    // 0x1805bacf6: mov rsi, rcx
    rsi = v5907;

    // 0x1805bacf9: sub r11, r13
    r11 = t18;

    // 0x1805bacfc: sub r11, r10
    r11 = t19;

    // 0x1805bacff: mov rax, qword ptr [rbp - 0x118]
    rax = v4668;

    // 0x1805bad27: mov rcx, rdx
    rcx = v5654;

    // 0x1805bad38: add rdx, r9
    rdx = v6078;

    // 0x1805bad3b: imul rdx, rsi
    rdx = v6080;

    // 0x1805bad5e: mov rdx, rax
    rdx = v6034;

    // 0x1805bad61: or rdx, rsi
    rdx = v6016;

    // 0x1805bad64: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3126;

    // 0x1805bad68: mov rax, qword ptr [rbp - 0x58]
    rax = v3352;

    // 0x1805bad6c: sub rsi, rax
    rsi = v6145;

    // 0x1805bad73: mov r12, rcx
    r12 = v6072;

    // 0x1805bad7a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3559;

    // 0x1805bad7e: sub rsi, rax
    rsi = v6174;

    // 0x1805bad81: sub rsi, r12
    rsi = v6176;

    // 0x1805bad84: imul rsi, rdx
    rsi = v6184;

    // 0x1805bad8c: mov r8, qword ptr [rbp - 0x10]
    r8 = v4952;

    // 0x1805bad90: mov r10, r8
    r10 = v6207;

    // 0x1805bad93: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5439;

    // 0x1805bad97: or r10, rbx
    r10 = v6209;

    // 0x1805bad9a: or r10, rcx
    r10 = v6213;

    // 0x1805bad9d: mov r15, r14
    r15 = v5548;

    // 0x1805bada0: or r10, r14
    r10 = v6220;

    // 0x1805bada6: mov r14, rdx
    r14 = v6138;

    // 0x1805bada9: or r14, rcx
    r14 = v6243;

    // 0x1805badac: mov rdx, r14
    rdx = v6245;

    // 0x1805badaf: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3014;

    // 0x1805badb6: imul rdx, rsi
    rdx = v6254;

    // 0x1805badba: mov rax, qword ptr [rbp - 0xa8]
    rax = v2993;

    // 0x1805badc1: add rax, qword ptr [rbp - 0xb0]
    rax = t20;

    // 0x1805badc8: sub rax, rdx
    rax = t21;

    // 0x1805badcb: imul rax, r8
    rax = v6270;

    // 0x1805badcf: lea r8, [rdx + rax]
    r8 = t22;

    // 0x1805badd3: mov rcx, rax
    rcx = v6278;

    // 0x1805badd6: add rdx, qword ptr [rbp - 0x30]
    rdx = t23;

    // 0x1805bade7: sub rax, rdx
    rax = t24;

    // 0x1805badea: sub rax, rcx
    rax = t25;

    // 0x1805baded: sub rsi, r8
    rsi = t26;

    // 0x1805badf0: mov rdx, rsi
    rdx = v6319;

    // 0x1805badf3: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5108;

    // 0x1805badfb: sub rax, rdx
    rax = v6311;

    // 0x1805bae08: add rcx, rax
    rcx = t27;

    // 0x1805bae0b: mov rax, qword ptr [rbp - 0x120]
    rax = v3870;

    // 0x1805bae12: add rax, r8
    rax = t28;

    // 0x1805bae15: sub rsi, rdx
    rsi = v6319;

    // 0x1805bae18: add rax, rdx
    rax = v6355;

    // 0x1805bae1f: sub rsi, rcx
    rsi = v6363;

    // 0x1805bae22: add rax, rcx
    rax = v6371;

    // 0x1805bae29: add rax, rsi
    rax = v6391;

    // 0x1805bae2c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5799;

    // 0x1805bae30: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x1805bae3e: mov al, byte ptr [rbp - 2]
    rax = t29;

    // 0x1805bae44: or al, cl
    rax = t30;

    // 0x1805bae57: mov rbx, rdi
    rbx = v6329;

    // 0x1805bae5f: mov rax, qword ptr [rbp - 0x128]
    rax = v3100;

    // 0x1805bae66: sub rax, r13
    rax = t31;

    // 0x1805bae6f: mov rdi, r15
    rdi = v6227;

    // 0x1805bae7d: add rax, r13
    rax = v5991;

    // 0x1805bae84: mov r15, r8
    r15 = v6413;

    // 0x1805bae87: mov r8, qword ptr [rbp - 0x60]
    r8 = v6192;

    // 0x1805bae8b: add r8, r12
    r8 = v6557;

    // 0x1805bae8e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3352;

    // 0x1805bae92: add rdx, r8
    rdx = v6559;

    // 0x1805bae95: mov rax, qword ptr [rbp - 0x68]
    rax = v6149;

    // 0x1805bae99: sub rax, r8
    rax = t32;

    // 0x1805bae9f: mov rcx, r8
    rcx = v6587;

    // 0x1805baea2: mov r13, qword ptr [rbp - 0x10]
    r13 = v4952;

    // 0x1805baea6: imul rcx, r13
    rcx = v6595;

    // 0x1805baead: sub rax, rcx
    rax = t33;

    // 0x1805baeb3: mov rcx, rax
    rcx = v6611;

    // 0x1805baeba: add rdx, rcx
    rdx = v6629;

    // 0x1805baebd: sub r8, rcx
    r8 = v6619;

    // 0x1805baec0: sub rax, rcx
    rax = v6611;

    // 0x1805baec8: add rdx, r8
    rdx = v6657;

    // 0x1805baecb: sub rax, r8
    rax = v6649;

    // 0x1805baed2: add rax, rdx
    rax = v6661;

    // 0x1805baee3: mov r12, qword ptr [rbp - 0x48]
    r12 = v2796;

    // 0x1805baeea: mov rax, qword ptr [rbp - 0x130]
    rax = v3139;

    // 0x1805baef1: mov r15, qword ptr [rbp - 0x80]
    r15 = v2792;

    // 0x1805baef5: sub rax, r15
    rax = t34;

    // 0x1805baef8: sub rax, rdi
    rax = t35;

    // 0x1805baf05: add r8, rax
    r8 = t36;

    // 0x1805baf08: imul r14, r8
    r14 = v6733;

    // 0x1805baf19: lea rbx, [rdi + r14]
    rbx = t37;

    // 0x1805baf1d: sub rcx, rbx
    rcx = t38;

    // 0x1805baf2a: add rdx, rcx
    rdx = t39;

    // 0x1805baf2d: imul rdx, r13
    rdx = v6766;

    // 0x1805baf31: sub r8, r14
    r8 = t40;

    // 0x1805baf34: sub r8, rdx
    r8 = t41;

    // 0x1805baf44: sub rcx, rbx
    rcx = t42;

    // 0x1805baf47: mov rbx, r8
    rbx = v6786;

    // 0x1805baf4a: mov r12, qword ptr [rbp - 0x70]
    r12 = v5108;

    // 0x1805baf52: sub rcx, rdx
    rcx = t43;

    // 0x1805baf55: sub rcx, rbx
    rcx = v6819;

    // 0x1805baf62: add rax, rcx
    rax = t44;

    // 0x1805baf68: add rdi, r14
    rdi = t45;

    // 0x1805baf6b: add rdi, rdx
    rdi = t46;

    // 0x1805baf6e: sub r8, rbx
    r8 = v6786;

    // 0x1805baf71: add rdi, rbx
    rdi = v6861;

    // 0x1805baf74: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5439;

    // 0x1805baf7c: sub r8, rax
    r8 = v6869;

    // 0x1805baf7f: add rdi, rax
    rdi = v6877;

    // 0x1805baf8c: add rax, rdi
    rax = t47;

    // 0x1805baf8f: mov r13, qword ptr [rbp - 0xc0]
    r13 = v6227;

    // 0x1805baf9a: add rax, r8
    rax = v6909;

    // 0x1805baf9d: mov r15, qword ptr [rbp - 0x98]
    r15 = v2673;

    // 0x1805bafab: mov rax, qword ptr [rbp - 0x140]
    rax = v3152;

    // 0x1805bafb2: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3178;

    // 0x1805bafb9: sub rax, rcx
    rax = t48;

    // 0x1805bafc0: add rax, rcx
    rax = v6946;

    // 0x1805bafca: add r11, qword ptr [rbp - 0xd0]
    r11 = v6001;

    // 0x1805bafd5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6055;

    // 0x1805bafd9: sub rax, rcx
    rax = v6987;

    // 0x1805bafe9: mov r14, r12
    r14 = v6813;

    // 0x1805baff0: mov rax, qword ptr [rbp - 0xe8]
    rax = v5708;

    // 0x1805baff7: sub rax, rcx
    rax = v7015;

    // 0x1805baffa: sub rax, rsi
    rax = v7017;

    // 0x1805bb00a: sub r9, qword ptr [rbp - 0x20]
    r9 = v6103;

    // 0x1805bb01b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4952;

    // 0x1805bb01f: imul rdi, rcx
    rdi = v7053;

    // 0x1805bb038: sub r9, r12
    r9 = v7067;

    // 0x1805bb04c: sub r9, rdx
    r9 = v7083;

    // 0x1805bb05a: mov rax, r13
    rax = v6917;

    // 0x1805bb05d: or rax, rbx
    rax = v6885;

    // 0x1805bb060: mov rbx, rax
    rbx = v7131;

    // 0x1805bb063: or rbx, rcx
    rbx = v7061;

    // 0x1805bb066: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2794;

    // 0x1805bb06d: add rcx, r11
    rcx = t49;

    // 0x1805bb070: or rbx, r14
    rbx = v7140;

    // 0x1805bb073: neg r11
    r11 = t50;

    // 0x1805bb076: imul r11, rbx
    r11 = v7164;

    // 0x1805bb07a: add r11, rcx
    r11 = t51;

    // 0x1805bb084: mov r11, qword ptr [rbp - 0x90]
    r11 = v3165;

    // 0x1805bb08b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5820;

    // 0x1805bb092: sub r11, rcx
    r11 = v7195;

    // 0x1805bb095: or r10, r14
    r10 = v6236;

    // 0x1805bb098: mov r13, r14
    r13 = v7009;

    // 0x1805bb09b: imul r10, r11
    r10 = v7199;

    // 0x1805bb09f: add r10, rcx
    r10 = v7216;

    // 0x1805bb0a9: mov r10, qword ptr [rbp - 0x40]
    r10 = v5834;

    // 0x1805bb0ad: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5855;

    // 0x1805bb0b4: sub r10, rcx
    r10 = v7239;

    // 0x1805bb0b7: mov r11, qword ptr [rbp - 0xf0]
    r11 = v5909;

    // 0x1805bb0c1: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6040;

    // 0x1805bb0c8: sub r10, r14
    r10 = v7253;

    // 0x1805bb0cb: imul r10, rbx
    r10 = v7263;

    // 0x1805bb0cf: add rcx, qword ptr [rbp - 0x148]
    rcx = v2950;

    // 0x1805bb0d9: add rcx, r14
    rcx = v7283;

    // 0x1805bb0f4: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2792;

    // 0x1805bb0f8: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3193;

    // 0x1805bb0ff: sub r11, rbx
    r11 = t52;

    // 0x1805bb102: sub r11, r10
    r11 = t53;

    // 0x1805bb105: mov r14, r11
    r14 = v7339;

    // 0x1805bb112: add r11, r14
    r11 = t54;

    // 0x1805bb115: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6457;

    // 0x1805bb11c: or rax, rcx
    rax = v7361;

    // 0x1805bb11f: or rax, r13
    rax = v7214;

    // 0x1805bb136: add r11, rax
    r11 = v7396;

    // 0x1805bb140: mov rax, qword ptr [rbp - 0x100]
    rax = v5631;

    // 0x1805bb14e: add rax, qword ptr [rbp - 0x18]
    rax = v7425;

    // 0x1805bb152: add rax, rsi
    rax = v7433;

    // 0x1805bb155: mov rcx, rax
    rcx = v7441;

    // 0x1805bb165: add rax, r8
    rax = v7453;

    // 0x1805bb16f: mov rax, qword ptr [rbp - 0x38]
    rax = v5664;

    // 0x1805bb17a: add rax, qword ptr [rbp - 0x20]
    rax = v7482;

    // 0x1805bb181: add rax, r12
    rax = v7498;

    // 0x1805bb184: add rax, rdx
    rax = v7506;

    // 0x1805bb187: add rax, r9
    rax = v7514;

    // 0x1805bb18a: mov rcx, rax
    rcx = v7522;

    // 0x1805bb19e: mov r12, r15
    r12 = v6931;

    // 0x1805bb1a8: pop rbp
    rbp = v2057;

    // 0x1803f1fde: mov rsp, r12
    rsp = v7550;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6403;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6536;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6681;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6923;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6960;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7176;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7220;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7299;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7404;

    // 0x180019c50: mov r15, r8
    r15 = v7584;

    // 0x180019c53: mov rbp, rdx
    rbp = v7594;

    // 0x180019c56: mov rsi, rcx
    rsi = v7592;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v3897;

    // 0x180019c6b: mov rdi, r9
    rdi = v7606;

    // 0x180019c6e: imul rdi, rdx
    rdi = t55;

    // 0x180019c72: mov r8, rdi
    r8 = v7772;

    // 0x180019c75: shr r8, 0x20
    r8 = t56;

    // 0x180019c79: mov rcx, rdi
    rcx = v7772;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t57;

    // 0x180019c80: shr r8, cl
    r8 = t58;

    // 0x180019e8d: pop rbx
    rbx = v7612;

    // 0x180019e8e: pop rbp
    rbp = v7634;

    // 0x180019e8f: pop rdi
    rdi = v7578;

    // 0x180019e90: pop rsi
    rsi = v7620;

    // 0x180019e91: pop r12
    r12 = v7614;

    // 0x180019e93: pop r13
    r13 = v7624;

    // 0x180019e95: pop r14
    r14 = v7604;

    // 0x180019e97: pop r15
    r15 = v7600;

    // 0x180390143: pop rax
    rax = v7632;

    // 0x18039025e: pop rbx
    rbx = v7818;

    // 0x18039025f: pop rax
    rax = v7907;

    // 0x1803901b4: pop rax
    rax = v8034;

    // 0x180036afa: mov rax, qword ptr [r12]
    rax = v8461;

    // 0x180c48373: mov rbp, rsp
    rbp = v8554;

    // 0x180c4837d: mov r9, qword ptr [r12 + 0x198]
    r9 = v8515;

    // 0x180c483b5: mov rsi, rcx
    rsi = v8618;

    // 0x180c483bc: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v8182;

    // 0x180c483e6: imul rcx, rsi
    rcx = v8677;

    // 0x180c48406: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8195;

    // 0x180c4841b: setb bl
    rbx = t59;

    // 0x180c48428: mov rdi, rcx
    rdi = v8735;

    // 0x180c4842b: mov rdx, rcx
    rdx = v8735;

    // 0x180c4842e: xor rdi, rsi
    rdi = v8749;

    // 0x180c48435: mov rcx, rdi
    rcx = v8762;

    // 0x180c4843c: mov rax, rdi
    rax = v8762;

    // 0x180c48457: mov rdi, rdx
    rdi = v8753;

    // 0x180c4845a: mov r10, rdx
    r10 = v8753;

    // 0x180c4845d: xor rdi, rsi
    rdi = v8802;

    // 0x180c48464: mov rcx, rdi
    rcx = v8815;

    // 0x180c4846b: mov rdx, rdi
    rdx = v8815;

    // 0x180c484ad: mov rsi, r10
    rsi = v8806;

    // 0x180c484b0: mov r15, r10
    r15 = v8806;

    // 0x180c484ba: xor rsi, rax
    rsi = v8903;

    // 0x180c484c1: mov rcx, rsi
    rcx = v8927;

    // 0x180c484c8: mov rdi, rsi
    rdi = v8927;

    // 0x180c484ff: mov rsi, r15
    rsi = v8907;

    // 0x180c48502: xor rsi, rax
    rsi = v9001;

    // 0x180c48509: mov rcx, rsi
    rcx = v9012;

    // 0x180c48510: mov rdi, rsi
    rdi = v9012;

    // 0x180c48517: shr rdi, cl
    rdi = v9027;

    // 0x180c4853a: mov rax, qword ptr [r12]
    rax = v8494;

    // 0x180c48545: mov rax, qword ptr [r12 + 8]
    rax = v7824;

    // 0x180c4854e: mov rax, qword ptr [r12 + 0x38]
    rax = v7794;

    // 0x180c4855a: mov rax, qword ptr [r12 + 0x50]
    rax = v8018;

    // 0x180c48566: mov rax, qword ptr [r12 + 0x78]
    rax = v7787;

    // 0x180c48572: mov rax, qword ptr [r12 + 0x80]
    rax = v7768;

    // 0x180c48581: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v7839;

    // 0x180c48590: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v7836;

    // 0x180c4859f: mov rax, qword ptr [r12 + 0xc8]
    rax = v7606;

    // 0x180c485ae: mov rax, qword ptr [r12 + 0xf0]
    rax = v8031;

    // 0x180c485ba: mov rax, qword ptr [r12 + 0xf8]
    rax = v7830;

    // 0x180c485c6: mov r13, qword ptr [r12 + 0x120]
    r13 = v7827;

    // 0x180c485d5: mov rdx, qword ptr [r12 + 0x138]
    rdx = v7833;

    // 0x180c485e4: mov rax, qword ptr [r12 + 0x178]
    rax = v7821;

    // 0x180c48625: or bl, r11b
    rbx = t60;

    // 0x180c4863c: or rsi, rax
    rsi = v9305;

    // 0x180c48649: imul rax, rsi
    rax = v9344;

    // 0x180c48657: imul rdi, rsi
    rdi = v9350;

    // 0x180c48668: mov r8, rsi
    r8 = v9358;

    // 0x180c48693: mov r11, qword ptr [rbp - 0x20]
    r11 = v8648;

    // 0x180c48697: mov rsi, r11
    rsi = v9409;

    // 0x180c486aa: mov r10, qword ptr [rbp - 0x30]
    r10 = v8618;

    // 0x180c486ae: imul rdi, r10
    rdi = v9423;

    // 0x180c486b2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8633;

    // 0x180c486d7: mov rsi, r11
    rsi = v9409;

    // 0x180c486ea: imul rdi, r10
    rdi = v9489;

    // 0x180c4870f: mov rsi, r11
    rsi = v9409;

    // 0x180c48722: imul rdi, r10
    rdi = v9551;

    // 0x180c48736: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9201;

    // 0x180c4874b: mov rcx, r11
    rcx = v9409;

    // 0x180c4875e: imul rsi, r10
    rsi = v9615;

    // 0x180c48783: mov rcx, r11
    rcx = v9409;

    // 0x180c48796: imul rsi, r10
    rsi = v9677;

    // 0x180c487aa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9084;

    // 0x180c487bf: mov rcx, r11
    rcx = v9409;

    // 0x180c487d2: imul rsi, r10
    rsi = v9741;

    // 0x180c487e6: mov r14, qword ptr [rbp - 0x58]
    r14 = v9240;

    // 0x180c487fb: mov rcx, r11
    rcx = v9409;

    // 0x180c4880e: imul rsi, r10
    rsi = v9805;

    // 0x180c48822: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9188;

    // 0x180c48837: mov rcx, r11
    rcx = v9409;

    // 0x180c4884a: imul rsi, r10
    rsi = v9869;

    // 0x180c48851: mov r10, rbx
    r10 = v9437;

    // 0x180c4889d: mov r8, r9
    r8 = v8576;

    // 0x180c488a3: mov rdx, rcx
    rdx = v9977;

    // 0x180c488b4: mov rcx, rax
    rcx = v9994;

    // 0x180c488d0: imul rdi, r9
    rdi = v10014;

    // 0x180c488f4: mov rdx, rax
    rdx = v9994;

    // 0x180c48907: imul rsi, r9
    rsi = v10078;

    // 0x180c4893a: mov r15, r9
    r15 = v10031;

    // 0x180c4893d: imul r15, rax
    r15 = v9994;

    // 0x180c48951: imul rcx, r9
    rcx = v10168;

    // 0x180c48976: mov rax, r11
    rax = v9409;

    // 0x180c48993: imul rcx, r9
    rcx = v10221;

    // 0x180c489a9: mov r8, rdi
    r8 = v10055;

    // 0x180c48a49: mov rax, qword ptr [rbp - 0x58]
    rax = v9240;

    // 0x180c48a6d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8648;

    // 0x180c48a81: imul r15, r9
    r15 = v10600;

    // 0x180c48b41: mov r15, qword ptr [rbp - 0x50]
    r15 = v9975;

    // 0x180c48b48: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9188;

    // 0x180c48b4c: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v9110;

    // 0x180c48b53: sub rdx, rdi
    rdx = t61;

    // 0x180c48b56: sub rdx, rcx
    rdx = t62;

    // 0x180c48b59: add rax, rdx
    rax = t63;

    // 0x180c48b69: add rsi, rdx
    rsi = t64;

    // 0x180c48b6c: mov r12, qword ptr [rbp - 0x30]
    r12 = v8618;

    // 0x180c48b70: imul rax, r12
    rax = v10976;

    // 0x180c48b74: sub rsi, rax
    rsi = t65;

    // 0x180c48b81: add rdx, rsi
    rdx = t66;

    // 0x180c48b84: add rax, rcx
    rax = t67;

    // 0x180c48b87: mov r8, qword ptr [rbp - 0x18]
    r8 = v9977;

    // 0x180c48b8b: imul rdx, r8
    rdx = v11017;

    // 0x180c48b96: sub rcx, rax
    rcx = t68;

    // 0x180c48b99: mov rsi, rdi
    rsi = v10958;

    // 0x180c48b9c: sub rcx, rdi
    rcx = t69;

    // 0x180c48b9f: sub rcx, rdx
    rcx = t70;

    // 0x180c48ba2: mov rdi, rcx
    rdi = v11059;

    // 0x180c48baf: add rcx, rdi
    rcx = t71;

    // 0x180c48bb2: add rax, rsi
    rax = t72;

    // 0x180c48bb5: add rax, rdx
    rax = t73;

    // 0x180c48bb8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8722;

    // 0x180c48bc0: add rax, rcx
    rax = v11087;

    // 0x180c48c02: imul rax, r12
    rax = v11152;

    // 0x180c48c26: imul rdx, r8
    rdx = v11191;

    // 0x180c48c2a: mov r10, qword ptr [rbp - 0x20]
    r10 = v8648;

    // 0x180c48c2e: mov rcx, r10
    rcx = v11203;

    // 0x180c48c44: mov r14, qword ptr [rbp - 0x10]
    r14 = v8633;

    // 0x180c48c52: add rax, r8
    rax = v11243;

    // 0x180c48c5e: mov rdx, r9
    rdx = v11111;

    // 0x180c48c68: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9214;

    // 0x180c48c6f: sub rcx, rdx
    rcx = v11300;

    // 0x180c48c72: imul rcx, r12
    rcx = v11302;

    // 0x180c48c76: add rcx, rdx
    rcx = v11310;

    // 0x180c48c94: mov rcx, r10
    rcx = v11203;

    // 0x180c48caa: imul rax, r12
    rax = v11356;

    // 0x180c48cb8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9175;

    // 0x180c48cbf: mov r9, rsi
    r9 = v11378;

    // 0x180c48cc2: xor r9, r8
    r9 = t74;

    // 0x180c48cc5: imul r9, r8
    r9 = t75;

    // 0x180c48cc9: mov rcx, r9
    rcx = v11389;

    // 0x180c48ccc: shr rcx, 0x3c
    rcx = t76;

    // 0x180c48cd0: mov rdx, r9
    rdx = v11389;

    // 0x180c48cd3: shr rdx, 0x20
    rdx = t77;

    // 0x180c48cd7: shr rdx, cl
    rdx = t78;

    // 0x180c48cdd: xor rdx, r9
    rdx = t79;

    // 0x180c48ce0: imul rdx, r8
    rdx = t80;

    // 0x180c48cee: mov r9, rsi
    r9 = v11378;

    // 0x180c48cf1: xor r9, r8
    r9 = t81;

    // 0x180c48cf4: imul r9, r8
    r9 = t82;

    // 0x180c48cf8: mov rcx, r9
    rcx = v11448;

    // 0x180c48cfb: shr rcx, 0x3c
    rcx = t83;

    // 0x180c48cff: mov rax, r9
    rax = v11448;

    // 0x180c48d02: shr rax, 0x20
    rax = t84;

    // 0x180c48d06: shr rax, cl
    rax = t85;

    // 0x180c48d09: xor rax, r9
    rax = t86;

    // 0x180c48d0c: imul rax, r8
    rax = t87;

    // 0x180c48d10: xor rdx, rax
    rdx = t88;

    // 0x180c48d1d: add r14, rdx
    r14 = t89;

    // 0x180c48d2a: mov r8, rsi
    r8 = v11378;

    // 0x180c48d2d: xor r8, rdx
    r8 = t90;

    // 0x180c48d30: imul r8, rdx
    r8 = t91;

    // 0x180c48d34: mov rcx, r8
    rcx = v11516;

    // 0x180c48d37: shr rcx, 0x3c
    rcx = t92;

    // 0x180c48d3b: mov r9, r8
    r9 = v11516;

    // 0x180c48d3e: shr r9, 0x20
    r9 = t93;

    // 0x180c48d42: shr r9, cl
    r9 = t94;

    // 0x180c48d45: xor r9, r8
    r9 = t95;

    // 0x180c48d48: imul r9, rdx
    r9 = t96;

    // 0x180c48d4c: xor r9, rax
    r9 = t97;

    // 0x180c48d59: mov r8, rsi
    r8 = v11378;

    // 0x180c48d5c: xor r8, rdx
    r8 = t98;

    // 0x180c48d5f: imul r8, rdx
    r8 = t99;

    // 0x180c48d63: mov rcx, r8
    rcx = v11574;

    // 0x180c48d66: shr rcx, 0x3c
    rcx = t100;

    // 0x180c48d6a: mov r10, r8
    r10 = v11574;

    // 0x180c48d6d: shr r10, 0x20
    r10 = t101;

    // 0x180c48d71: shr r10, cl
    r10 = t102;

    // 0x180c48d7e: xor rcx, r9
    rcx = t103;

    // 0x180c48d81: xor r10, r8
    r10 = t104;

    // 0x180c48d84: imul r10, rdx
    r10 = t105;

    // 0x180c48d88: xor r10, rax
    r10 = t106;

    // 0x180c48d95: xor r8, r10
    r8 = t107;

    // 0x180c48da5: or r8, rcx
    r8 = t108;

    // 0x180c48da8: sete dl
    rdx = t109;

    // 0x180c48db5: mov r9, rsi
    r9 = v11378;

    // 0x180c48db8: xor r9, r8
    r9 = t110;

    // 0x180c48dbb: imul r9, r8
    r9 = t111;

    // 0x180c48dbf: mov rcx, r9
    rcx = v11683;

    // 0x180c48dc2: shr rcx, 0x3c
    rcx = t112;

    // 0x180c48dc6: mov rbx, r9
    rbx = v11683;

    // 0x180c48dc9: shr rbx, 0x20
    rbx = t113;

    // 0x180c48dcd: shr rbx, cl
    rbx = t114;

    // 0x180c48dd0: xor rbx, r9
    rbx = t115;

    // 0x180c48dd3: imul rbx, r8
    rbx = t116;

    // 0x180c48dd7: xor rbx, rax
    rbx = t117;

    // 0x180c48de9: sete cl
    rcx = t118;

    // 0x180c48dec: mov rsi, rcx
    rsi = v11747;

    // 0x180c48df9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v10055;

    // 0x180c48dfd: mov r8, rdi
    r8 = v11753;

    // 0x180c48e00: xor r8, rax
    r8 = v11751;

    // 0x180c48e07: mov rcx, r8
    rcx = v11764;

    // 0x180c48e0e: mov r9, r8
    r9 = v11764;

    // 0x180c48e26: and esi, edx
    rsi = t119;

    // 0x180c48e3d: mov rdx, rdi
    rdx = v11753;

    // 0x180c48e40: xor rdx, rax
    rdx = v11829;

    // 0x180c48e47: mov rcx, rdx
    rcx = v11840;

    // 0x180c48e4e: mov r8, rdx
    r8 = v11840;

    // 0x180c48e6c: mov rdx, rdi
    rdx = v11753;

    // 0x180c48e6f: xor rdx, rax
    rdx = v11887;

    // 0x180c48e76: mov rcx, rdx
    rcx = v11898;

    // 0x180c48e7d: mov r10, rdx
    r10 = v11898;

    // 0x180c48eab: imul r14, rsi
    r14 = t120;

    // 0x180c48ebf: sub rax, r14
    rax = t121;

    // 0x180c48ec5: imul rax, rsi
    rax = v11978;

    // 0x180c48ec9: mov r11, rsi
    r11 = v11986;

    // 0x180c48edf: mov r10, rdi
    r10 = v11753;

    // 0x180c48ee2: xor r10, r8
    r10 = v12010;

    // 0x180c48ee9: mov rcx, r10
    rcx = v12021;

    // 0x180c48ef0: mov rbx, r10
    rbx = v12021;

    // 0x180c48f1f: mov r10, rsi
    r10 = v12084;

    // 0x180c48f30: xor rdi, rdx
    rdi = v12104;

    // 0x180c48f37: mov rcx, rdi
    rcx = v12113;

    // 0x180c48f3e: mov rsi, rdi
    rsi = v12113;

    // 0x180c48f56: add rax, r14
    rax = t122;

    // 0x180c48f59: mov rcx, rsi
    rcx = v12153;

    // 0x180c48f5c: sub rcx, rax
    rcx = t123;

    // 0x180c48f69: add rbx, rcx
    rbx = t124;

    // 0x180c48f76: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8806;

    // 0x180c48f7d: mov r9, rsi
    r9 = v12201;

    // 0x180c48f80: xor r9, r8
    r9 = v12199;

    // 0x180c48f87: mov rcx, r9
    rcx = v12212;

    // 0x180c48f8e: mov rdx, r9
    rdx = v12212;

    // 0x180c48f9c: add rbx, rax
    rbx = v12171;

    // 0x180c48fb0: mov r8, rsi
    r8 = v12201;

    // 0x180c48fb3: xor r8, rax
    r8 = v12264;

    // 0x180c48fba: mov rcx, r8
    rcx = v12275;

    // 0x180c48fc1: mov r10, r8
    r10 = v12275;

    // 0x180c48fdf: mov r8, rsi
    r8 = v12201;

    // 0x180c48fe2: mov rdi, rsi
    rdi = v12201;

    // 0x180c48fe5: xor r8, rax
    r8 = v12322;

    // 0x180c48fec: mov rcx, r8
    rcx = v12335;

    // 0x180c48ff3: mov r9, r8
    r9 = v12335;

    // 0x180c49024: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9977;

    // 0x180c49035: sub rax, rbx
    rax = t125;

    // 0x180c49040: imul rax, r8
    rax = v12413;

    // 0x180c49057: mov r9, rdi
    r9 = v12326;

    // 0x180c4905a: mov r12, rdi
    r12 = v12326;

    // 0x180c4905d: xor r9, r8
    r9 = v12454;

    // 0x180c49064: mov rcx, r9
    rcx = v12467;

    // 0x180c4906b: mov r14, r9
    r14 = v12467;

    // 0x180c4909a: mov rdi, rsi
    rdi = v12530;

    // 0x180c490a7: mov r8, r12
    r8 = v12458;

    // 0x180c490aa: xor r8, rdx
    r8 = v12539;

    // 0x180c490b1: mov rcx, r8
    rcx = v12550;

    // 0x180c490b8: mov rsi, r8
    rsi = v12550;

    // 0x180c490d0: mov rcx, rsi
    rcx = v12590;

    // 0x180c490d3: sub rcx, rbx
    rcx = t126;

    // 0x180c490d6: sub rcx, rax
    rcx = t127;

    // 0x180c490e3: add rdx, rcx
    rdx = t128;

    // 0x180c490f0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8722;

    // 0x180c49104: xor r12, r14
    r12 = v12663;

    // 0x180c4910b: mov rcx, r12
    rcx = v12672;

    // 0x180c49112: mov r10, r12
    r10 = v12672;

    // 0x180c49120: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9283;

    // 0x180c49134: mov r14, rdi
    r14 = v12537;

    // 0x180c49142: lea rcx, [rax + rdx]
    rcx = v12434;

    // 0x180c49146: add rcx, rbx
    rcx = t129;

    // 0x180c49149: sub r10, rbx
    r10 = t130;

    // 0x180c4914c: sub r10, rax
    r10 = t131;

    // 0x180c4914f: sub r10, rdx
    r10 = v12765;

    // 0x180c4915c: sub rax, rcx
    rax = t132;

    // 0x180c49167: mov r8, rdx
    r8 = v12791;

    // 0x180c4916e: sub r10, rax
    r10 = v12773;

    // 0x180c4917b: add rdx, r10
    rdx = t133;

    // 0x180c4917e: add rcx, qword ptr [rbp - 0xc0]
    rcx = t134;

    // 0x180c49185: add rcx, rax
    rcx = v12828;

    // 0x180c49192: add rbx, rcx
    rbx = t135;

    // 0x180c491a0: add rbx, rdx
    rbx = v12846;

    // 0x180c491b1: mov r10, qword ptr [rbp - 0x48]
    r10 = v9084;

    // 0x180c491b5: imul rax, r10
    rax = t136;

    // 0x180c491b9: mov edx, dword ptr [rbp - 0xa8]
    rdx = t137;

    // 0x180c491bf: sub r10, rdx
    r10 = t138;

    // 0x180c491c2: mov r9, r11
    r9 = v11992;

    // 0x180c491c5: mov rcx, r11
    rcx = v11992;

    // 0x180c491c8: imul rcx, r10
    rcx = v12899;

    // 0x180c491cc: sub rax, rdx
    rax = t139;

    // 0x180c491d3: sub rax, rcx
    rax = t140;

    // 0x180c491d6: sub r10, rcx
    r10 = t141;

    // 0x180c491d9: add rcx, rdx
    rcx = t142;

    // 0x180c491dc: mov r11, qword ptr [rbp - 0x30]
    r11 = v12084;

    // 0x180c491e4: add rcx, rax
    rcx = v12950;

    // 0x180c491e7: sub r10, rax
    r10 = v12942;

    // 0x180c491ea: or r14, r8
    r14 = v12797;

    // 0x180c491f1: or r14, rsi
    r14 = v12705;

    // 0x180c491f4: mov rax, r14
    rax = v12998;

    // 0x180c491f7: mov r15, qword ptr [rbp - 0x10]
    r15 = v12421;

    // 0x180c491fb: or rax, r15
    rax = v13007;

    // 0x180c49202: imul r10, rax
    r10 = v12972;

    // 0x180c49206: add r10, rcx
    r10 = t143;

    // 0x180c49213: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9136;

    // 0x180c4921a: mov rax, rcx
    rax = v13041;

    // 0x180c49226: mov r8, rdx
    r8 = v13060;

    // 0x180c49236: mov r12, rcx
    r12 = v13041;

    // 0x180c4923f: mov rdi, rcx
    rdi = v13041;

    // 0x180c49246: mov rax, rcx
    rax = v13041;

    // 0x180c49262: mov r13, qword ptr [rbp - 0xe8]
    r13 = v8457;

    // 0x180c49283: mov r8, qword ptr [rbp - 0x40]
    r8 = v9188;

    // 0x180c49287: sub r8, rdi
    r8 = t144;

    // 0x180c4928a: mov r12, r9
    r12 = v12907;

    // 0x180c4928d: mov rax, r9
    rax = v12907;

    // 0x180c49290: imul rax, r8
    rax = v13224;

    // 0x180c49294: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9097;

    // 0x180c4929b: sub rdx, rdi
    rdx = t145;

    // 0x180c4929e: sub rdx, rax
    rdx = t146;

    // 0x180c492a1: sub r8, rax
    r8 = t147;

    // 0x180c492a4: add rax, rdi
    rax = t148;

    // 0x180c492a7: mov rcx, r11
    rcx = v12958;

    // 0x180c492ae: add rax, rcx
    rax = v13266;

    // 0x180c492b1: sub r8, rcx
    r8 = v13258;

    // 0x180c492b4: sub rdx, rcx
    rdx = v13250;

    // 0x180c492b7: imul r8, r15
    r8 = v13288;

    // 0x180c492bb: add rax, r8
    rax = t149;

    // 0x180c492be: sub rdx, r8
    rdx = t150;

    // 0x180c492c1: mov rbx, r14
    rbx = v12998;

    // 0x180c492c8: add rdx, rax
    rdx = v13308;

    // 0x180c492cf: mov r9, qword ptr [rbp - 0xe0]
    r9 = v11111;

    // 0x180c492d6: mov rax, r9
    rax = v13349;

    // 0x180c492ea: and r8, rsi
    r8 = v13078;

    // 0x180c4930a: or r10, rsi
    r10 = v13405;

    // 0x180c4930d: mov rsi, r9
    rsi = v13349;

    // 0x180c49310: sub rsi, r10
    rsi = v13450;

    // 0x180c49313: mov rax, rsi
    rax = v13452;

    // 0x180c4931a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9123;

    // 0x180c49321: sub rdx, r10
    rdx = v13466;

    // 0x180c49328: sub rdx, rax
    rdx = v13468;

    // 0x180c4932b: sub rsi, rax
    rsi = v13452;

    // 0x180c4932e: mov rax, rdx
    rax = v13478;

    // 0x180c49331: mov r14, r11
    r14 = v12958;

    // 0x180c49338: add rcx, rax
    rcx = v13498;

    // 0x180c4933b: sub rsi, rax
    rsi = v13486;

    // 0x180c4933e: sub rdx, rax
    rdx = v13478;

    // 0x180c49341: mov r10, r15
    r10 = v13007;

    // 0x180c49348: add rcx, rsi
    rcx = v13528;

    // 0x180c4934b: sub rdx, rsi
    rdx = v13518;

    // 0x180c49359: add rdx, rcx
    rdx = v13532;

    // 0x180c4936a: mov r9, qword ptr [rbp - 0x50]
    r9 = v9975;

    // 0x180c49371: mov rax, qword ptr [rbp - 0xf8]
    rax = v10229;

    // 0x180c49388: imul rcx, r12
    rcx = v13605;

    // 0x180c49396: mov r15, qword ptr [rbp - 0x90]
    r15 = v9136;

    // 0x180c493b4: mov rax, qword ptr [rbp - 0x58]
    rax = v9240;

    // 0x180c493cb: sub rax, r8
    rax = v13661;

    // 0x180c493ce: sub rdx, r8
    rdx = v13677;

    // 0x180c493d1: add rcx, r8
    rcx = v13685;

    // 0x180c493d4: imul rax, r10
    rax = v13697;

    // 0x180c493ef: add rax, rdx
    rax = v13743;

    // 0x180c493f9: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10548;

    // 0x180c49403: imul rdx, r12
    rdx = v13776;

    // 0x180c49407: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9149;

    // 0x180c4940e: sub rcx, rdi
    rcx = t151;

    // 0x180c49415: sub rcx, rdx
    rcx = t152;

    // 0x180c49418: mov rdx, r14
    rdx = v13496;

    // 0x180c4941b: or rdx, qword ptr [rbp - 0x28]
    rdx = v13009;

    // 0x180c4941f: imul rcx, rdx
    rcx = v13800;

    // 0x180c49427: add rcx, rax
    rcx = v13817;

    // 0x180c4944b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v10910;

    // 0x180c49452: add r8, rcx
    r8 = v13862;

    // 0x180c49455: add rcx, qword ptr [rbp - 0x110]
    rcx = t153;

    // 0x180c4945c: imul r8, r12
    r8 = v13872;

    // 0x180c49460: mov rdi, r12
    rdi = v13232;

    // 0x180c49463: sub rcx, r8
    rcx = t154;

    // 0x180c49476: imul rcx, rdx
    rcx = v13894;

    // 0x180c4947a: add rax, rcx
    rax = v13920;

    // 0x180c49484: mov rsi, r13
    rsi = v13160;

    // 0x180c49487: mov r13, qword ptr [rbp - 0x108]
    r13 = v9227;

    // 0x180c4948e: mov r9, qword ptr [rbp - 0x70]
    r9 = v12897;

    // 0x180c49492: sub r13, r9
    r13 = t155;

    // 0x180c4949f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8806;

    // 0x180c494aa: mov rbx, qword ptr [rbp - 0x68]
    rbx = v11282;

    // 0x180c494ae: sub rdx, rbx
    rdx = v13959;

    // 0x180c494b1: mov r8, rdx
    r8 = v13967;

    // 0x180c494b8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10622;

    // 0x180c494bf: imul rcx, r12
    rcx = v13983;

    // 0x180c494d1: imul rcx, qword ptr [rbp - 0x20]
    rcx = t156;

    // 0x180c494e0: add r10, rcx
    r10 = t157;

    // 0x180c494e3: imul r10, r12
    r10 = v14014;

    // 0x180c494e7: imul rdi, r13
    rdi = v13949;

    // 0x180c494eb: mov r12, qword ptr [rbp - 0x98]
    r12 = v9175;

    // 0x180c494f2: sub r12, r9
    r12 = t158;

    // 0x180c494f5: lea r15, [rdi + r9]
    r15 = t159;

    // 0x180c494f9: sub r12, rdi
    r12 = t160;

    // 0x180c494fc: sub r13, rdi
    r13 = t161;

    // 0x180c494ff: sub rax, rbx
    rax = v13961;

    // 0x180c49502: mov r9, rbx
    r9 = v13965;

    // 0x180c49505: sub rax, r8
    rax = v14058;

    // 0x180c49508: mov r11, qword ptr [rbp - 0x30]
    r11 = v12084;

    // 0x180c49510: sub rcx, r10
    rcx = t162;

    // 0x180c4951d: add r14, rcx
    r14 = t163;

    // 0x180c49524: mov rdi, r12
    rdi = v14042;

    // 0x180c4952b: add r15, r11
    r15 = v14040;

    // 0x180c4952e: sub r13, r11
    r13 = v14050;

    // 0x180c49531: sub rdi, r11
    rdi = v14104;

    // 0x180c49534: mov r11, r13
    r11 = v14118;

    // 0x180c49537: imul r11, qword ptr [rbp - 0x10]
    r11 = v14134;

    // 0x180c4953c: add r15, r11
    r15 = t164;

    // 0x180c4953f: sub rdi, r11
    rdi = t165;

    // 0x180c4954a: add rdi, r15
    rdi = v14140;

    // 0x180c49562: mov r12b, byte ptr [rbp - 1]
    r12 = t166;

    // 0x180c49566: or r12b, byte ptr [rbp - 2]
    r12 = t167;

    // 0x180c49574: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v9214;

    // 0x180c4957b: imul r11, rbx
    r11 = t168;

    // 0x180c4957f: sub rbx, rdi
    rbx = t169;

    // 0x180c4958c: add rbx, r15
    rbx = t170;

    // 0x180c49597: mov r13, qword ptr [rbp - 0xd8]
    r13 = v12537;

    // 0x180c4959e: or r12, r13
    r12 = v14232;

    // 0x180c495a5: sub r11, r12
    r11 = v14201;

    // 0x180c495a8: sub r11, rdi
    r11 = t171;

    // 0x180c495ab: add r11, r15
    r11 = t172;

    // 0x180c495ae: mov r15, qword ptr [rbp - 0x78]
    r15 = v12791;

    // 0x180c495b6: sub rbx, r11
    rbx = v14215;

    // 0x180c495b9: sub rbx, r12
    rbx = v14275;

    // 0x180c495bc: add r12, rdi
    r12 = v14181;

    // 0x180c495bf: add r12, r11
    r12 = v14291;

    // 0x180c495cf: mov r11, qword ptr [rbp - 0x88]
    r11 = v12705;

    // 0x180c495da: add rdi, rbx
    rdi = v14309;

    // 0x180c495dd: mov r12, rsi
    r12 = v13943;

    // 0x180c495eb: sub rdx, r8
    rdx = v13967;

    // 0x180c495ee: add rdi, rax
    rdi = v14078;

    // 0x180c495f1: sub rdx, rax
    rdx = v14346;

    // 0x180c495f9: add rdx, rdi
    rdx = v14354;

    // 0x180c49603: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9240;

    // 0x180c49607: mov rax, qword ptr [rbp - 0x90]
    rax = v9136;

    // 0x180c49611: mov rsi, qword ptr [rbp - 0x38]
    rsi = v13991;

    // 0x180c4961b: imul rdx, qword ptr [rbp - 0x40]
    rdx = v14415;

    // 0x180c4962b: mov rax, qword ptr [rbp - 0x120]
    rax = v9358;

    // 0x180c49632: mov rdi, qword ptr [rbp - 0x138]
    rdi = v9253;

    // 0x180c4963c: mov r8, qword ptr [rbp - 0x130]
    r8 = v9381;

    // 0x180c49647: add rdx, r8
    rdx = v14457;

    // 0x180c4964a: add rdx, qword ptr [rbp - 0x128]
    rdx = v9920;

    // 0x180c4966b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9071;

    // 0x180c4968a: sub rdi, rax
    rdi = v14501;

    // 0x180c496a8: add rdi, rax
    rdi = v14555;

    // 0x180c496ab: add rdi, r8
    rdi = v14557;

    // 0x180c496f0: imul rax, qword ptr [rbp - 0x20]
    rax = t173;

    // 0x180c496f5: sub rcx, r14
    rcx = v14082;

    // 0x180c49702: add rdx, rcx
    rdx = t174;

    // 0x180c49705: imul rdx, qword ptr [rbp - 0x10]
    rdx = v14645;

    // 0x180c4970a: sub rcx, rdx
    rcx = t175;

    // 0x180c49717: add rdi, rcx
    rdi = t176;

    // 0x180c4971f: sub rcx, rdi
    rcx = v14657;

    // 0x180c4972c: add r8, rcx
    r8 = t177;

    // 0x180c49733: add rax, qword ptr [rbp - 0xb0]
    rax = t178;

    // 0x180c4973a: add rax, r10
    rax = t179;

    // 0x180c4973d: add rax, r14
    rax = v14709;

    // 0x180c49740: add rax, rdx
    rax = t180;

    // 0x180c49743: add rax, rdi
    rax = v14725;

    // 0x180c49746: add rax, r8
    rax = v14733;

    // 0x180c49753: add rcx, rax
    rcx = t181;

    // 0x180c49756: add rcx, qword ptr [rbp - 0x80]
    rcx = t182;

    // 0x180c49761: pop rbp
    rbp = v7821;

    // 0x1803a6e59: mov rsp, r12
    rsp = v14331;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13031;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13330;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13563;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13755;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7596;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13832;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13924;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14160;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8031;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7830;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14323;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7833;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14374;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14427;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7638;

    // 0x180019c50: mov r15, r8
    r15 = v14799;

    // 0x180019c53: mov rbp, rdx
    rbp = v14809;

    // 0x180019c56: mov rsi, rcx
    rsi = v14807;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v11314;

    // 0x180019c6b: mov rdi, r9
    rdi = v14821;

    // 0x180019c6e: imul rdi, rdx
    rdi = t183;

    // 0x180019c72: mov r8, rdi
    r8 = v14987;

    // 0x180019c75: shr r8, 0x20
    r8 = t184;

    // 0x180019c79: mov rcx, rdi
    rcx = v14987;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t185;

    // 0x180019c80: shr r8, cl
    r8 = t186;

    // 0x180019e8d: pop rbx
    rbx = v14827;

    // 0x180019e8e: pop rbp
    rbp = v14849;

    // 0x180019e8f: pop rdi
    rdi = v14793;

    // 0x180019e90: pop rsi
    rsi = v14835;

    // 0x180019e91: pop r12
    r12 = v14829;

    // 0x180019e93: pop r13
    r13 = v14839;

    // 0x180019e95: pop r14
    r14 = v14819;

    // 0x180019e97: pop r15
    r15 = v14815;

    // 0x180390143: pop rax
    rax = v14847;

    // 0x18039025e: pop rbx
    rbx = v15033;

    // 0x18039025f: pop rax
    rax = v15122;

    // 0x1803901b4: pop rax
    rax = v15249;

    // 0x180cf55a2: mov rax, qword ptr [r12]
    rax = v15676;

    // 0x180c48373: mov rbp, rsp
    rbp = v15769;

    // 0x180c4837d: mov r9, qword ptr [r12 + 0x198]
    r9 = v15730;

    // 0x180c483b5: mov rsi, rcx
    rsi = v15833;

    // 0x180c483bc: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v15397;

    // 0x180c483e6: imul rcx, rsi
    rcx = v15892;

    // 0x180c48406: mov rcx, qword ptr [r12 + 0x170]
    rcx = v15410;

    // 0x180c4841b: setb bl
    rbx = t187;

    // 0x180c48428: mov rdi, rcx
    rdi = v15950;

    // 0x180c4842b: mov rdx, rcx
    rdx = v15950;

    // 0x180c4842e: xor rdi, rsi
    rdi = v15964;

    // 0x180c48435: mov rcx, rdi
    rcx = v15977;

    // 0x180c4843c: mov rax, rdi
    rax = v15977;

    // 0x180c48457: mov rdi, rdx
    rdi = v15968;

    // 0x180c4845a: mov r10, rdx
    r10 = v15968;

    // 0x180c4845d: xor rdi, rsi
    rdi = v16017;

    // 0x180c48464: mov rcx, rdi
    rcx = v16030;

    // 0x180c4846b: mov rdx, rdi
    rdx = v16030;

    // 0x180c484ad: mov rsi, r10
    rsi = v16021;

    // 0x180c484b0: mov r15, r10
    r15 = v16021;

    // 0x180c484ba: xor rsi, rax
    rsi = v16118;

    // 0x180c484c1: mov rcx, rsi
    rcx = v16142;

    // 0x180c484c8: mov rdi, rsi
    rdi = v16142;

    // 0x180c484ff: mov rsi, r15
    rsi = v16122;

    // 0x180c48502: xor rsi, rax
    rsi = v16216;

    // 0x180c48509: mov rcx, rsi
    rcx = v16227;

    // 0x180c48510: mov rdi, rsi
    rdi = v16227;

    // 0x180c48517: shr rdi, cl
    rdi = v16242;

    // 0x180c4853a: mov rax, qword ptr [r12]
    rax = v15709;

    // 0x180c48545: mov rax, qword ptr [r12 + 8]
    rax = v15039;

    // 0x180c4854e: mov rax, qword ptr [r12 + 0x38]
    rax = v15009;

    // 0x180c4855a: mov rax, qword ptr [r12 + 0x50]
    rax = v15233;

    // 0x180c48566: mov rax, qword ptr [r12 + 0x78]
    rax = v15002;

    // 0x180c48572: mov rax, qword ptr [r12 + 0x80]
    rax = v14983;

    // 0x180c48581: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15054;

    // 0x180c48590: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v15051;

    // 0x180c4859f: mov rax, qword ptr [r12 + 0xc8]
    rax = v14821;

    // 0x180c485ae: mov rax, qword ptr [r12 + 0xf0]
    rax = v15246;

    // 0x180c485ba: mov rax, qword ptr [r12 + 0xf8]
    rax = v15045;

    // 0x180c485c6: mov r13, qword ptr [r12 + 0x120]
    r13 = v15042;

    // 0x180c485d5: mov rdx, qword ptr [r12 + 0x138]
    rdx = v15048;

    // 0x180c485e4: mov rax, qword ptr [r12 + 0x178]
    rax = v15036;

    // 0x180c48625: or bl, r11b
    rbx = t188;

    // 0x180c4863c: or rsi, rax
    rsi = v16520;

    // 0x180c48649: imul rax, rsi
    rax = v16559;

    // 0x180c48657: imul rdi, rsi
    rdi = v16565;

    // 0x180c48668: mov r8, rsi
    r8 = v16573;

    // 0x180c48693: mov r11, qword ptr [rbp - 0x20]
    r11 = v15863;

    // 0x180c48697: mov rsi, r11
    rsi = v16624;

    // 0x180c486aa: mov r10, qword ptr [rbp - 0x30]
    r10 = v15833;

    // 0x180c486ae: imul rdi, r10
    rdi = v16638;

    // 0x180c486b2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v15848;

    // 0x180c486d7: mov rsi, r11
    rsi = v16624;

    // 0x180c486ea: imul rdi, r10
    rdi = v16704;

    // 0x180c4870f: mov rsi, r11
    rsi = v16624;

    // 0x180c48722: imul rdi, r10
    rdi = v16766;

    // 0x180c48736: mov rcx, qword ptr [rbp - 0x18]
    rcx = v16416;

    // 0x180c4874b: mov rcx, r11
    rcx = v16624;

    // 0x180c4875e: imul rsi, r10
    rsi = v16830;

    // 0x180c48783: mov rcx, r11
    rcx = v16624;

    // 0x180c48796: imul rsi, r10
    rsi = v16892;

    // 0x180c487aa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v16299;

    // 0x180c487bf: mov rcx, r11
    rcx = v16624;

    // 0x180c487d2: imul rsi, r10
    rsi = v16956;

    // 0x180c487e6: mov r14, qword ptr [rbp - 0x58]
    r14 = v16455;

    // 0x180c487fb: mov rcx, r11
    rcx = v16624;

    // 0x180c4880e: imul rsi, r10
    rsi = v17020;

    // 0x180c48822: mov rdx, qword ptr [rbp - 0x40]
    rdx = v16403;

    // 0x180c48837: mov rcx, r11
    rcx = v16624;

    // 0x180c4884a: imul rsi, r10
    rsi = v17084;

    // 0x180c48851: mov r10, rbx
    r10 = v16652;

    // 0x180c4889d: mov r8, r9
    r8 = v15791;

    // 0x180c488a3: mov rdx, rcx
    rdx = v17192;

    // 0x180c488b4: mov rcx, rax
    rcx = v17209;

    // 0x180c488d7: add rsi, rdi
    rsi = v17252;

    // 0x180c488f4: mov rdx, rax
    rdx = v17209;

    // 0x180c4890e: add rcx, rsi
    rcx = v17305;

    // 0x180c4893a: mov r15, r9
    r15 = v17246;

    // 0x180c48955: add rcx, r14
    rcx = v16986;

    // 0x180c48976: mov rax, r11
    rax = v16624;

    // 0x180c48997: add rcx, rdx
    rcx = v17444;

    // 0x180c489a9: mov r8, rdi
    r8 = v17270;

    // 0x180c48a49: mov rax, qword ptr [rbp - 0x58]
    rax = v16455;

    // 0x180c48a6d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15863;

    // 0x180c48b41: mov r15, qword ptr [rbp - 0x50]
    r15 = v17190;

    // 0x180c48b48: mov rdx, qword ptr [rbp - 0x40]
    rdx = v16403;

    // 0x180c48b4c: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v16325;

    // 0x180c48b53: sub rdx, rdi
    rdx = t189;

    // 0x180c48b56: sub rdx, rcx
    rdx = t190;

    // 0x180c48b59: add rax, rdx
    rax = t191;

    // 0x180c48b69: add rsi, rdx
    rsi = t192;

    // 0x180c48b6c: mov r12, qword ptr [rbp - 0x30]
    r12 = v15833;

    // 0x180c48b70: imul rax, r12
    rax = v18191;

    // 0x180c48b74: sub rsi, rax
    rsi = t193;

    // 0x180c48b81: add rdx, rsi
    rdx = t194;

    // 0x180c48b84: add rax, rcx
    rax = t195;

    // 0x180c48b87: mov r8, qword ptr [rbp - 0x18]
    r8 = v17192;

    // 0x180c48b96: sub rcx, rax
    rcx = t196;

    // 0x180c48b99: mov rsi, rdi
    rsi = v18173;

    // 0x180c48b9c: sub rcx, rdi
    rcx = t197;

    // 0x180c48b9f: sub rcx, rdx
    rcx = v18266;

    // 0x180c48ba2: mov rdi, rcx
    rdi = v18274;

    // 0x180c48baf: add rcx, rdi
    rcx = t198;

    // 0x180c48bb2: add rax, rsi
    rax = t199;

    // 0x180c48bb5: add rax, rdx
    rax = v18294;

    // 0x180c48bb8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v15937;

    // 0x180c48bc0: add rax, rcx
    rax = v18302;

    // 0x180c48c02: imul rax, r12
    rax = v18367;

    // 0x180c48c2a: mov r10, qword ptr [rbp - 0x20]
    r10 = v15863;

    // 0x180c48c2e: mov rcx, r10
    rcx = v18418;

    // 0x180c48c34: sub rcx, rdx
    rcx = v18422;

    // 0x180c48c44: mov r14, qword ptr [rbp - 0x10]
    r14 = v15848;

    // 0x180c48c4b: add rax, rdx
    rax = v18450;

    // 0x180c48c52: add rax, r8
    rax = v18458;

    // 0x180c48c5e: mov rdx, r9
    rdx = v18326;

    // 0x180c48c68: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v16429;

    // 0x180c48c6f: sub rcx, rdx
    rcx = v18515;

    // 0x180c48c72: imul rcx, r12
    rcx = v18517;

    // 0x180c48c76: add rcx, rdx
    rcx = v18525;

    // 0x180c48c94: mov rcx, r10
    rcx = v18418;

    // 0x180c48caa: imul rax, r12
    rax = v18571;

    // 0x180c48cb8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v16390;

    // 0x180c48cbf: mov r9, rsi
    r9 = v18593;

    // 0x180c48cc2: xor r9, r8
    r9 = t200;

    // 0x180c48cc5: imul r9, r8
    r9 = t201;

    // 0x180c48cc9: mov rcx, r9
    rcx = v18604;

    // 0x180c48ccc: shr rcx, 0x3c
    rcx = t202;

    // 0x180c48cd0: mov rdx, r9
    rdx = v18604;

    // 0x180c48cd3: shr rdx, 0x20
    rdx = t203;

    // 0x180c48cd7: shr rdx, cl
    rdx = t204;

    // 0x180c48cdd: xor rdx, r9
    rdx = t205;

    // 0x180c48ce0: imul rdx, r8
    rdx = t206;

    // 0x180c48cee: mov r9, rsi
    r9 = v18593;

    // 0x180c48cf1: xor r9, r8
    r9 = t207;

    // 0x180c48cf4: imul r9, r8
    r9 = t208;

    // 0x180c48cf8: mov rcx, r9
    rcx = v18663;

    // 0x180c48cfb: shr rcx, 0x3c
    rcx = t209;

    // 0x180c48cff: mov rax, r9
    rax = v18663;

    // 0x180c48d02: shr rax, 0x20
    rax = t210;

    // 0x180c48d06: shr rax, cl
    rax = t211;

    // 0x180c48d09: xor rax, r9
    rax = t212;

    // 0x180c48d0c: imul rax, r8
    rax = t213;

    // 0x180c48d10: xor rdx, rax
    rdx = t214;

    // 0x180c48d1d: add r14, rdx
    r14 = t215;

    // 0x180c48d2a: mov r8, rsi
    r8 = v18593;

    // 0x180c48d2d: xor r8, rdx
    r8 = t216;

    // 0x180c48d30: imul r8, rdx
    r8 = t217;

    // 0x180c48d34: mov rcx, r8
    rcx = v18731;

    // 0x180c48d37: shr rcx, 0x3c
    rcx = t218;

    // 0x180c48d3b: mov r9, r8
    r9 = v18731;

    // 0x180c48d3e: shr r9, 0x20
    r9 = t219;

    // 0x180c48d42: shr r9, cl
    r9 = t220;

    // 0x180c48d45: xor r9, r8
    r9 = t221;

    // 0x180c48d48: imul r9, rdx
    r9 = t222;

    // 0x180c48d4c: xor r9, rax
    r9 = t223;

    // 0x180c48d59: mov r8, rsi
    r8 = v18593;

    // 0x180c48d5c: xor r8, rdx
    r8 = t224;

    // 0x180c48d5f: imul r8, rdx
    r8 = t225;

    // 0x180c48d63: mov rcx, r8
    rcx = v18789;

    // 0x180c48d66: shr rcx, 0x3c
    rcx = t226;

    // 0x180c48d6a: mov r10, r8
    r10 = v18789;

    // 0x180c48d6d: shr r10, 0x20
    r10 = t227;

    // 0x180c48d71: shr r10, cl
    r10 = t228;

    // 0x180c48d7e: xor rcx, r9
    rcx = t229;

    // 0x180c48d81: xor r10, r8
    r10 = t230;

    // 0x180c48d84: imul r10, rdx
    r10 = t231;

    // 0x180c48d88: xor r10, rax
    r10 = t232;

    // 0x180c48d95: xor r8, r10
    r8 = t233;

    // 0x180c48da5: or r8, rcx
    r8 = t234;

    // 0x180c48da8: sete dl
    rdx = t235;

    // 0x180c48db5: mov r9, rsi
    r9 = v18593;

    // 0x180c48db8: xor r9, r8
    r9 = t236;

    // 0x180c48dbb: imul r9, r8
    r9 = t237;

    // 0x180c48dbf: mov rcx, r9
    rcx = v18898;

    // 0x180c48dc2: shr rcx, 0x3c
    rcx = t238;

    // 0x180c48dc6: mov rbx, r9
    rbx = v18898;

    // 0x180c48dc9: shr rbx, 0x20
    rbx = t239;

    // 0x180c48dcd: shr rbx, cl
    rbx = t240;

    // 0x180c48dd0: xor rbx, r9
    rbx = t241;

    // 0x180c48dd3: imul rbx, r8
    rbx = t242;

    // 0x180c48dd7: xor rbx, rax
    rbx = t243;

    // 0x180c48de9: sete cl
    rcx = t244;

    // 0x180c48dec: mov rsi, rcx
    rsi = v18962;

    // 0x180c48df9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v17270;

    // 0x180c48dfd: mov r8, rdi
    r8 = v18968;

    // 0x180c48e00: xor r8, rax
    r8 = v18966;

    // 0x180c48e07: mov rcx, r8
    rcx = v18979;

    // 0x180c48e0e: mov r9, r8
    r9 = v18979;

    // 0x180c48e26: and esi, edx
    rsi = t245;

    // 0x180c48e3d: mov rdx, rdi
    rdx = v18968;

    // 0x180c48e40: xor rdx, rax
    rdx = v19044;

    // 0x180c48e47: mov rcx, rdx
    rcx = v19055;

    // 0x180c48e4e: mov r8, rdx
    r8 = v19055;

    // 0x180c48e6c: mov rdx, rdi
    rdx = v18968;

    // 0x180c48e6f: xor rdx, rax
    rdx = v19102;

    // 0x180c48e76: mov rcx, rdx
    rcx = v19113;

    // 0x180c48e7d: mov r10, rdx
    r10 = v19113;

    // 0x180c48eab: imul r14, rsi
    r14 = t246;

    // 0x180c48ebf: sub rax, r14
    rax = t247;

    // 0x180c48ec5: imul rax, rsi
    rax = v19193;

    // 0x180c48ec9: mov r11, rsi
    r11 = v19201;

    // 0x180c48edf: mov r10, rdi
    r10 = v18968;

    // 0x180c48ee2: xor r10, r8
    r10 = v19225;

    // 0x180c48ee9: mov rcx, r10
    rcx = v19236;

    // 0x180c48ef0: mov rbx, r10
    rbx = v19236;

    // 0x180c48f1f: mov r10, rsi
    r10 = v19299;

    // 0x180c48f30: xor rdi, rdx
    rdi = v19319;

    // 0x180c48f37: mov rcx, rdi
    rcx = v19328;

    // 0x180c48f3e: mov rsi, rdi
    rsi = v19328;

    // 0x180c48f56: add rax, r14
    rax = t248;

    // 0x180c48f59: mov rcx, rsi
    rcx = v19368;

    // 0x180c48f5c: sub rcx, rax
    rcx = t249;

    // 0x180c48f69: add rbx, rcx
    rbx = t250;

    // 0x180c48f76: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v16021;

    // 0x180c48f7d: mov r9, rsi
    r9 = v19416;

    // 0x180c48f80: xor r9, r8
    r9 = v19414;

    // 0x180c48f87: mov rcx, r9
    rcx = v19427;

    // 0x180c48f8e: mov rdx, r9
    rdx = v19427;

    // 0x180c48f9c: add rbx, rax
    rbx = v19386;

    // 0x180c48fb0: mov r8, rsi
    r8 = v19416;

    // 0x180c48fb3: xor r8, rax
    r8 = v19479;

    // 0x180c48fba: mov rcx, r8
    rcx = v19490;

    // 0x180c48fc1: mov r10, r8
    r10 = v19490;

    // 0x180c48fdf: mov r8, rsi
    r8 = v19416;

    // 0x180c48fe2: mov rdi, rsi
    rdi = v19416;

    // 0x180c48fe5: xor r8, rax
    r8 = v19537;

    // 0x180c48fec: mov rcx, r8
    rcx = v19550;

    // 0x180c48ff3: mov r9, r8
    r9 = v19550;

    // 0x180c49024: mov rsi, qword ptr [rbp - 0x18]
    rsi = v17192;

    // 0x180c49035: sub rax, rbx
    rax = t251;

    // 0x180c49057: mov r9, rdi
    r9 = v19541;

    // 0x180c4905a: mov r12, rdi
    r12 = v19541;

    // 0x180c4905d: xor r9, r8
    r9 = v19669;

    // 0x180c49064: mov rcx, r9
    rcx = v19682;

    // 0x180c4906b: mov r14, r9
    r14 = v19682;

    // 0x180c4909a: mov rdi, rsi
    rdi = v19745;

    // 0x180c490a7: mov r8, r12
    r8 = v19673;

    // 0x180c490aa: xor r8, rdx
    r8 = v19754;

    // 0x180c490b1: mov rcx, r8
    rcx = v19765;

    // 0x180c490b8: mov rsi, r8
    rsi = v19765;

    // 0x180c490d0: mov rcx, rsi
    rcx = v19805;

    // 0x180c490d3: sub rcx, rbx
    rcx = t252;

    // 0x180c490d6: sub rcx, rax
    rcx = v19825;

    // 0x180c490e3: add rdx, rcx
    rdx = t253;

    // 0x180c490f0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15937;

    // 0x180c49104: xor r12, r14
    r12 = v19878;

    // 0x180c4910b: mov rcx, r12
    rcx = v19887;

    // 0x180c49112: mov r10, r12
    r10 = v19887;

    // 0x180c49120: mov rsi, qword ptr [rbp - 0x88]
    rsi = v16498;

    // 0x180c49134: mov r14, rdi
    r14 = v19752;

    // 0x180c49146: add rcx, rbx
    rcx = v19460;

    // 0x180c49149: sub r10, rbx
    r10 = t254;

    // 0x180c4914c: sub r10, rax
    r10 = v19972;

    // 0x180c4914f: sub r10, rdx
    r10 = v19980;

    // 0x180c4915c: sub rax, rcx
    rax = t255;

    // 0x180c49167: mov r8, rdx
    r8 = v20006;

    // 0x180c4916e: sub r10, rax
    r10 = v19988;

    // 0x180c4917b: add rdx, r10
    rdx = t256;

    // 0x180c4917e: add rcx, qword ptr [rbp - 0xc0]
    rcx = t257;

    // 0x180c49185: add rcx, rax
    rcx = v20043;

    // 0x180c49192: add rbx, rcx
    rbx = t258;

    // 0x180c491a0: add rbx, rdx
    rbx = v20061;

    // 0x180c491b1: mov r10, qword ptr [rbp - 0x48]
    r10 = v16299;

    // 0x180c491b5: imul rax, r10
    rax = t259;

    // 0x180c491b9: mov edx, dword ptr [rbp - 0xa8]
    rdx = t260;

    // 0x180c491bf: sub r10, rdx
    r10 = t261;

    // 0x180c491c2: mov r9, r11
    r9 = v19207;

    // 0x180c491c5: mov rcx, r11
    rcx = v19207;

    // 0x180c491c8: imul rcx, r10
    rcx = v20114;

    // 0x180c491cc: sub rax, rdx
    rax = t262;

    // 0x180c491d3: sub rax, rcx
    rax = t263;

    // 0x180c491d6: sub r10, rcx
    r10 = t264;

    // 0x180c491d9: add rcx, rdx
    rcx = t265;

    // 0x180c491dc: mov r11, qword ptr [rbp - 0x30]
    r11 = v19299;

    // 0x180c491e4: add rcx, rax
    rcx = v20165;

    // 0x180c491e7: sub r10, rax
    r10 = v20157;

    // 0x180c491ea: or r14, r8
    r14 = v20012;

    // 0x180c491f1: or r14, rsi
    r14 = v19920;

    // 0x180c491f4: mov rax, r14
    rax = v20213;

    // 0x180c491f7: mov r15, qword ptr [rbp - 0x10]
    r15 = v19636;

    // 0x180c491fb: or rax, r15
    rax = v20222;

    // 0x180c49206: add r10, rcx
    r10 = v20179;

    // 0x180c49213: mov rcx, qword ptr [rbp - 0x90]
    rcx = v16351;

    // 0x180c4921a: mov rax, rcx
    rax = v20256;

    // 0x180c49226: mov r8, rdx
    r8 = v20275;

    // 0x180c49236: mov r12, rcx
    r12 = v20256;

    // 0x180c4923f: mov rdi, rcx
    rdi = v20256;

    // 0x180c49246: mov rax, rcx
    rax = v20256;

    // 0x180c49262: mov r13, qword ptr [rbp - 0xe8]
    r13 = v15672;

    // 0x180c49283: mov r8, qword ptr [rbp - 0x40]
    r8 = v16403;

    // 0x180c49287: sub r8, rdi
    r8 = t266;

    // 0x180c4928a: mov r12, r9
    r12 = v20122;

    // 0x180c4928d: mov rax, r9
    rax = v20122;

    // 0x180c49290: imul rax, r8
    rax = v20439;

    // 0x180c49294: mov rdx, qword ptr [rbp - 0x100]
    rdx = v16312;

    // 0x180c4929b: sub rdx, rdi
    rdx = t267;

    // 0x180c4929e: sub rdx, rax
    rdx = t268;

    // 0x180c492a1: sub r8, rax
    r8 = t269;

    // 0x180c492a4: add rax, rdi
    rax = t270;

    // 0x180c492a7: mov rcx, r11
    rcx = v20173;

    // 0x180c492ae: add rax, rcx
    rax = v20481;

    // 0x180c492b1: sub r8, rcx
    r8 = v20473;

    // 0x180c492b4: sub rdx, rcx
    rdx = v20465;

    // 0x180c492bb: add rax, r8
    rax = v20495;

    // 0x180c492be: sub rdx, r8
    rdx = v20511;

    // 0x180c492c1: mov rbx, r14
    rbx = v20213;

    // 0x180c492c8: add rdx, rax
    rdx = v20523;

    // 0x180c492cf: mov r9, qword ptr [rbp - 0xe0]
    r9 = v18326;

    // 0x180c492d6: mov rax, r9
    rax = v20564;

    // 0x180c492ea: and r8, rsi
    r8 = v20293;

    // 0x180c4930a: or r10, rsi
    r10 = v20620;

    // 0x180c4930d: mov rsi, r9
    rsi = v20564;

    // 0x180c49310: sub rsi, r10
    rsi = v20665;

    // 0x180c49313: mov rax, rsi
    rax = v20667;

    // 0x180c4931a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v16338;

    // 0x180c49321: sub rdx, r10
    rdx = v20681;

    // 0x180c49328: sub rdx, rax
    rdx = v20683;

    // 0x180c4932b: sub rsi, rax
    rsi = v20667;

    // 0x180c4932e: mov rax, rdx
    rax = v20693;

    // 0x180c49331: mov r14, r11
    r14 = v20173;

    // 0x180c49338: add rcx, rax
    rcx = v20713;

    // 0x180c4933b: sub rsi, rax
    rsi = v20701;

    // 0x180c4933e: sub rdx, rax
    rdx = v20693;

    // 0x180c49341: mov r10, r15
    r10 = v20222;

    // 0x180c49348: add rcx, rsi
    rcx = v20743;

    // 0x180c4934b: sub rdx, rsi
    rdx = v20733;

    // 0x180c49359: add rdx, rcx
    rdx = v20747;

    // 0x180c4936a: mov r9, qword ptr [rbp - 0x50]
    r9 = v17190;

    // 0x180c49371: mov rax, qword ptr [rbp - 0xf8]
    rax = v17444;

    // 0x180c49388: imul rcx, r12
    rcx = v20820;

    // 0x180c49396: mov r15, qword ptr [rbp - 0x90]
    r15 = v16351;

    // 0x180c493b4: mov rax, qword ptr [rbp - 0x58]
    rax = v16455;

    // 0x180c493cb: sub rax, r8
    rax = v20876;

    // 0x180c493ce: sub rdx, r8
    rdx = v20892;

    // 0x180c493d1: add rcx, r8
    rcx = v20900;

    // 0x180c493d8: sub rdx, rax
    rdx = v20920;

    // 0x180c493db: add rcx, rax
    rcx = v20928;

    // 0x180c493ef: add rax, rdx
    rax = v20958;

    // 0x180c493f9: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v17763;

    // 0x180c49403: imul rdx, r12
    rdx = v20991;

    // 0x180c49407: mov rcx, qword ptr [rbp - 0x118]
    rcx = v16364;

    // 0x180c4940e: sub rcx, rdi
    rcx = t271;

    // 0x180c49415: sub rcx, rdx
    rcx = t272;

    // 0x180c49418: mov rdx, r14
    rdx = v20711;

    // 0x180c4941b: or rdx, qword ptr [rbp - 0x28]
    rdx = v20224;

    // 0x180c49427: add rcx, rax
    rcx = v21013;

    // 0x180c4944b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v18125;

    // 0x180c49452: add r8, rcx
    r8 = v21077;

    // 0x180c49455: add rcx, qword ptr [rbp - 0x110]
    rcx = t273;

    // 0x180c4945c: imul r8, r12
    r8 = v21087;

    // 0x180c49460: mov rdi, r12
    rdi = v20447;

    // 0x180c49463: sub rcx, r8
    rcx = t274;

    // 0x180c4947a: add rax, rcx
    rax = v21135;

    // 0x180c49484: mov rsi, r13
    rsi = v20375;

    // 0x180c49487: mov r13, qword ptr [rbp - 0x108]
    r13 = v16442;

    // 0x180c4948e: mov r9, qword ptr [rbp - 0x70]
    r9 = v20112;

    // 0x180c49492: sub r13, r9
    r13 = t275;

    // 0x180c4949f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v16021;

    // 0x180c494aa: mov rbx, qword ptr [rbp - 0x68]
    rbx = v18497;

    // 0x180c494ae: sub rdx, rbx
    rdx = v21174;

    // 0x180c494b1: mov r8, rdx
    r8 = v21182;

    // 0x180c494b8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v17837;

    // 0x180c494bf: imul rcx, r12
    rcx = v21198;

    // 0x180c494d1: imul rcx, qword ptr [rbp - 0x20]
    rcx = t276;

    // 0x180c494e0: add r10, rcx
    r10 = t277;

    // 0x180c494e3: imul r10, r12
    r10 = v21229;

    // 0x180c494e7: imul rdi, r13
    rdi = v21164;

    // 0x180c494eb: mov r12, qword ptr [rbp - 0x98]
    r12 = v16390;

    // 0x180c494f2: sub r12, r9
    r12 = t278;

    // 0x180c494f5: lea r15, [rdi + r9]
    r15 = t279;

    // 0x180c494f9: sub r12, rdi
    r12 = t280;

    // 0x180c494fc: sub r13, rdi
    r13 = t281;

    // 0x180c494ff: sub rax, rbx
    rax = v21176;

    // 0x180c49502: mov r9, rbx
    r9 = v21180;

    // 0x180c49505: sub rax, r8
    rax = v21273;

    // 0x180c49508: mov r11, qword ptr [rbp - 0x30]
    r11 = v19299;

    // 0x180c49510: sub rcx, r10
    rcx = t282;

    // 0x180c4951d: add r14, rcx
    r14 = t283;

    // 0x180c49524: mov rdi, r12
    rdi = v21257;

    // 0x180c4952b: add r15, r11
    r15 = v21255;

    // 0x180c4952e: sub r13, r11
    r13 = v21265;

    // 0x180c49531: sub rdi, r11
    rdi = v21319;

    // 0x180c49534: mov r11, r13
    r11 = v21333;

    // 0x180c4953c: add r15, r11
    r15 = v21325;

    // 0x180c4953f: sub rdi, r11
    rdi = v21341;

    // 0x180c4954a: add rdi, r15
    rdi = v21355;

    // 0x180c49562: mov r12b, byte ptr [rbp - 1]
    r12 = t284;

    // 0x180c49566: or r12b, byte ptr [rbp - 2]
    r12 = t285;

    // 0x180c49574: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v16429;

    // 0x180c49597: mov r13, qword ptr [rbp - 0xd8]
    r13 = v19752;

    // 0x180c4959e: or r12, r13
    r12 = v21440;

    // 0x180c495a1: imul r12, rbx
    r12 = v21430;

    // 0x180c495ae: mov r15, qword ptr [rbp - 0x78]
    r15 = v20006;

    // 0x180c495b6: sub rbx, r11
    rbx = v21430;

    // 0x180c495bf: add r12, r11
    r12 = v21506;

    // 0x180c495cf: mov r11, qword ptr [rbp - 0x88]
    r11 = v19920;

    // 0x180c495da: add rdi, rbx
    rdi = v21524;

    // 0x180c495dd: mov r12, rsi
    r12 = v21158;

    // 0x180c495eb: sub rdx, r8
    rdx = v21182;

    // 0x180c495ee: add rdi, rax
    rdi = v21293;

    // 0x180c495f1: sub rdx, rax
    rdx = v21561;

    // 0x180c495f9: add rdx, rdi
    rdx = v21569;

    // 0x180c49603: mov rdx, qword ptr [rbp - 0x58]
    rdx = v16455;

    // 0x180c49607: mov rax, qword ptr [rbp - 0x90]
    rax = v16351;

    // 0x180c49611: mov rsi, qword ptr [rbp - 0x38]
    rsi = v21206;

    // 0x180c49620: add rdx, rax
    rdx = v21622;

    // 0x180c4962b: mov rax, qword ptr [rbp - 0x120]
    rax = v16573;

    // 0x180c49632: mov rdi, qword ptr [rbp - 0x138]
    rdi = v16468;

    // 0x180c4963c: mov r8, qword ptr [rbp - 0x130]
    r8 = v16596;

    // 0x180c49647: add rdx, r8
    rdx = v21672;

    // 0x180c4964a: add rdx, qword ptr [rbp - 0x128]
    rdx = v17135;

    // 0x180c4966b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v16286;

    // 0x180c4968a: sub rdi, rax
    rdi = v21716;

    // 0x180c496a8: add rdi, rax
    rdi = v21770;

    // 0x180c496ab: add rdi, r8
    rdi = v21772;

    // 0x180c496f0: imul rax, qword ptr [rbp - 0x20]
    rax = t286;

    // 0x180c496f5: sub rcx, r14
    rcx = v21297;

    // 0x180c49702: add rdx, rcx
    rdx = t287;

    // 0x180c4970a: sub rcx, rdx
    rcx = v21850;

    // 0x180c49717: add rdi, rcx
    rdi = t288;

    // 0x180c4971f: sub rcx, rdi
    rcx = v21872;

    // 0x180c4972c: add r8, rcx
    r8 = t289;

    // 0x180c49733: add rax, qword ptr [rbp - 0xb0]
    rax = t290;

    // 0x180c4973a: add rax, r10
    rax = t291;

    // 0x180c4973d: add rax, r14
    rax = v21924;

    // 0x180c49740: add rax, rdx
    rax = v21932;

    // 0x180c49743: add rax, rdi
    rax = v21940;

    // 0x180c49746: add rax, r8
    rax = v21948;

    // 0x180c49753: add rcx, rax
    rcx = t292;

    // 0x180c49756: add rcx, qword ptr [rbp - 0x80]
    rcx = t293;

    // 0x180c49761: pop rbp
    rbp = v15036;

    // 0x18040b6bc: mov rsp, r12
    rsp = v21546;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v20246;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v20545;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v20778;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v20970;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14811;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v21047;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v21139;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v21375;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v15246;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15045;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v21538;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v15048;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v21589;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v21642;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v14853;

    // 0x180019c50: mov r15, r8
    r15 = v22014;

    // 0x180019c53: mov rbp, rdx
    rbp = v22024;

    // 0x180019c56: mov rsi, rcx
    rsi = v22022;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v18529;

    // 0x180019c6b: mov rdi, r9
    rdi = v22036;

    // 0x180019c6e: imul rdi, rdx
    rdi = t294;

    // 0x180019c72: mov r8, rdi
    r8 = v22202;

    // 0x180019c75: shr r8, 0x20
    r8 = t295;

    // 0x180019c79: mov rcx, rdi
    rcx = v22202;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t296;

    // 0x180019c80: shr r8, cl
    r8 = t297;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v22241;

    // 0x180019c97: sub rcx, r12
    rcx = v22243;

    // 0x180019ca3: xor rdi, r8
    rdi = t298;

    // 0x180019ca6: imul rdi, rdx
    rdi = t299;

    // 0x180019caa: xor rdi, r9
    rdi = t300;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v22239;

    // 0x180019cb8: sub rcx, r13
    rcx = v22293;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v22196;

    // 0x180019cc4: sub rax, r13
    rax = v22241;

    // 0x180019cd1: imul rcx, rdi
    rcx = t301;

    // 0x180019cdf: xor r15, rcx
    r15 = t302;

    // 0x180019ce7: mov rbp, rax
    rbp = v22316;

    // 0x180019cea: mov ecx, r15d
    rcx = t303;

    // 0x180019cfa: imul rcx, rdi
    rcx = t304;

    // 0x180019d08: xor rdx, rcx
    rdx = t305;

    // 0x180019d0b: mov rcx, rdx
    rcx = v22370;

    // 0x180019d0e: xor rcx, rbp
    rcx = v22377;

    // 0x180019d11: add rbp, rax
    rbp = v22316;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v22314;

    // 0x180019d23: cmova rbp, rdx
    rbp = t306;

    // 0x180019d31: imul rax, rdi
    rax = t307;

    // 0x180019d44: xor rcx, r9
    rcx = t308;

    // 0x180019d47: xor rcx, rax
    rcx = t309;

    // 0x180019d54: imul rax, rdi
    rax = t310;

    // 0x180019d5f: sub r8, rax
    r8 = t311;

    // 0x180019d62: mov rdx, rbp
    rdx = v22423;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t312;
    *(uint8_t*)0x7fff001fee4e = t313;
    *(uint8_t*)0x7fff001fee4d = t314;
    *(uint8_t*)0x7fff001fee4c = t315;
    *(uint8_t*)0x7fff001fee4b = t316;
    *(uint8_t*)0x7fff001fee4a = t317;
    *(uint8_t*)0x7fff001fee49 = t318;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t319;
    *(uint8_t*)0x7fff001fee7e = t320;
    *(uint8_t*)0x7fff001fee7d = t321;
    *(uint8_t*)0x7fff001fee7c = t322;
    *(uint8_t*)0x7fff001fee7b = t323;
    *(uint8_t*)0x7fff001fee7a = t324;
    *(uint8_t*)0x7fff001fee79 = t325;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t333;
    *(uint8_t*)0x7fff001feebe = t334;
    *(uint8_t*)0x7fff001feebd = t335;
    *(uint8_t*)0x7fff001feebc = t336;
    *(uint8_t*)0x7fff001feebb = t337;
    *(uint8_t*)0x7fff001feeba = t338;
    *(uint8_t*)0x7fff001feeb9 = t339;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t340;
    *(uint8_t*)0x7fff001feec6 = t341;
    *(uint8_t*)0x7fff001feec5 = t342;
    *(uint8_t*)0x7fff001feec4 = t343;
    *(uint8_t*)0x7fff001feec3 = t344;
    *(uint8_t*)0x7fff001feec2 = t345;
    *(uint8_t*)0x7fff001feec1 = t346;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t347;
    *(uint8_t*)0x7fff001feee6 = t348;
    *(uint8_t*)0x7fff001feee5 = t349;
    *(uint8_t*)0x7fff001feee4 = t350;
    *(uint8_t*)0x7fff001feee3 = t351;
    *(uint8_t*)0x7fff001feee2 = t352;
    *(uint8_t*)0x7fff001feee1 = t353;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t354;
    *(uint8_t*)0x7fff001feefe = t355;
    *(uint8_t*)0x7fff001feefd = t356;
    *(uint8_t*)0x7fff001feefc = t357;
    *(uint8_t*)0x7fff001feefb = t358;
    *(uint8_t*)0x7fff001feefa = t359;
    *(uint8_t*)0x7fff001feef9 = t360;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t361;
    *(uint8_t*)0x7fff001fef0e = t362;
    *(uint8_t*)0x7fff001fef0d = t363;
    *(uint8_t*)0x7fff001fef0c = t364;
    *(uint8_t*)0x7fff001fef0b = t365;
    *(uint8_t*)0x7fff001fef0a = t366;
    *(uint8_t*)0x7fff001fef09 = t367;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t368;
    *(uint8_t*)0x7fff001fef36 = t369;
    *(uint8_t*)0x7fff001fef35 = t370;
    *(uint8_t*)0x7fff001fef34 = t371;
    *(uint8_t*)0x7fff001fef33 = t372;
    *(uint8_t*)0x7fff001fef32 = t373;
    *(uint8_t*)0x7fff001fef31 = t374;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t375;
    *(uint8_t*)0x7fff001fef66 = t376;
    *(uint8_t*)0x7fff001fef65 = t377;
    *(uint8_t*)0x7fff001fef64 = t378;
    *(uint8_t*)0x7fff001fef63 = t379;
    *(uint8_t*)0x7fff001fef62 = t380;
    *(uint8_t*)0x7fff001fef61 = t381;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t382;
    *(uint8_t*)0x7fff001fef7e = t383;
    *(uint8_t*)0x7fff001fef7d = t384;
    *(uint8_t*)0x7fff001fef7c = t385;
    *(uint8_t*)0x7fff001fef7b = t386;
    *(uint8_t*)0x7fff001fef7a = t387;
    *(uint8_t*)0x7fff001fef79 = t388;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t389;
    *(uint8_t*)0x7fff001fefbe = t390;
    *(uint8_t*)0x7fff001fefbd = t391;
    *(uint8_t*)0x7fff001fefbc = t392;
    *(uint8_t*)0x7fff001fefbb = t393;
    *(uint8_t*)0x7fff001fefba = t394;
    *(uint8_t*)0x7fff001fefb9 = t395;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c0865: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18152f3e9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18152f3fa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805ba1ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805ba220: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1805ba22e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x66670eed4ba3d279;

    // 0x1805ba240: cmp r13, rax
    *(bytes<0>*)<sym> = 0x66670eed4ba3d27a;

    // 0x1805ba26d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2849;

    // 0x1805ba284: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t396;
    *(uint8_t*)0x7fff001fedae = t397;
    *(uint8_t*)0x7fff001fedad = t398;
    *(uint8_t*)0x7fff001fedac = t399;
    *(uint8_t*)0x7fff001fedab = t400;
    *(uint8_t*)0x7fff001fedaa = t401;
    *(uint8_t*)0x7fff001feda9 = t402;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1805ba2ab: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v2950;

    // 0x1805ba2bf: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2973;

    // 0x1805ba2d0: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v2993;

    // 0x1805ba2df: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t403;
    *(uint8_t*)0x7fff001fed96 = t404;
    *(uint8_t*)0x7fff001fed95 = t405;
    *(uint8_t*)0x7fff001fed94 = t406;
    *(uint8_t*)0x7fff001fed93 = t407;
    *(uint8_t*)0x7fff001fed92 = t408;
    *(uint8_t*)0x7fff001fed91 = t409;
    *(uint64_t*)0x7fff001fed90 = v3014;

    // 0x1805ba2f4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x411e09b393db29a7;

    // 0x1805ba307: cmp r13, r9
    *(bytes<0>*)<sym> = 0x411e09b393db29a8;

    // 0x1805ba30d: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1805ba326: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v3087;

    // 0x1805ba331: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t410;
    *(uint8_t*)0x7fff001fed0e = t411;
    *(uint8_t*)0x7fff001fed0d = t412;
    *(uint8_t*)0x7fff001fed0c = t413;
    *(uint8_t*)0x7fff001fed0b = t414;
    *(uint8_t*)0x7fff001fed0a = t415;
    *(uint8_t*)0x7fff001fed09 = t416;
    *(uint64_t*)0x7fff001fed08 = v3100;

    // 0x1805ba33c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3113;

    // 0x1805ba344: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t417;
    *(uint8_t*)0x7fff001fedce = t418;
    *(uint8_t*)0x7fff001fedcd = t419;
    *(uint8_t*)0x7fff001fedcc = t420;
    *(uint8_t*)0x7fff001fedcb = t421;
    *(uint8_t*)0x7fff001fedca = t422;
    *(uint8_t*)0x7fff001fedc9 = t423;
    *(uint64_t*)0x7fff001fedc8 = v3126;

    // 0x1805ba34f: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t424;
    *(uint8_t*)0x7fff001fed06 = t425;
    *(uint8_t*)0x7fff001fed05 = t426;
    *(uint8_t*)0x7fff001fed04 = t427;
    *(uint8_t*)0x7fff001fed03 = t428;
    *(uint8_t*)0x7fff001fed02 = t429;
    *(uint8_t*)0x7fff001fed01 = t430;
    *(uint64_t*)0x7fff001fed00 = v3139;

    // 0x1805ba35d: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t431;
    *(uint8_t*)0x7fff001fecf6 = t432;
    *(uint8_t*)0x7fff001fecf5 = t433;
    *(uint8_t*)0x7fff001fecf4 = t434;
    *(uint8_t*)0x7fff001fecf3 = t435;
    *(uint8_t*)0x7fff001fecf2 = t436;
    *(uint8_t*)0x7fff001fecf1 = t437;
    *(uint64_t*)0x7fff001fecf0 = v3152;

    // 0x1805ba36b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t438;
    *(uint8_t*)0x7fff001feda6 = t439;
    *(uint8_t*)0x7fff001feda5 = t440;
    *(uint8_t*)0x7fff001feda4 = t441;
    *(uint8_t*)0x7fff001feda3 = t442;
    *(uint8_t*)0x7fff001feda2 = t443;
    *(uint8_t*)0x7fff001feda1 = t444;
    *(uint64_t*)0x7fff001feda0 = v3165;

    // 0x1805ba379: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t445;
    *(uint8_t*)0x7fff001fecfe = t446;
    *(uint8_t*)0x7fff001fecfd = t447;
    *(uint8_t*)0x7fff001fecfc = t448;
    *(uint8_t*)0x7fff001fecfb = t449;
    *(uint8_t*)0x7fff001fecfa = t450;
    *(uint8_t*)0x7fff001fecf9 = t451;
    *(uint64_t*)0x7fff001fecf8 = v3178;

    // 0x1805ba38e: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t452;
    *(uint8_t*)0x7fff001fed86 = t453;
    *(uint8_t*)0x7fff001fed85 = t454;
    *(uint8_t*)0x7fff001fed84 = t455;
    *(uint8_t*)0x7fff001fed83 = t456;
    *(uint8_t*)0x7fff001fed82 = t457;
    *(uint8_t*)0x7fff001fed81 = t458;
    *(uint64_t*)0x7fff001fed80 = v3193;

    // 0x1805ba395: mov dword ptr [rdi + r11], eax
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1805ba3ca: cmp r13, r8
    *(bytes<0>*)<sym> = 0xfc572057a00f08b7;

    // 0x1805ba3de: cmp r13, r8
    *(bytes<0>*)<sym> = 0xfc572057a00f08b8;

    // 0x1805ba420: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3352;

    // 0x1805ba496: movups xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x1805ba4df: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3559;

    // 0x1805ba4ed: mov qword ptr [r8 + rdi], rdx
    *(uint64_t*)0x7fff001fecd0 = v3559;

    // 0x1805ba515: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1805ba543: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x9f;
    *(uint8_t*)0x7fff001fecd6 = 0x6f;
    *(uint8_t*)0x7fff001fecd5 = 0x79;
    *(uint8_t*)0x7fff001fecd4 = 0xd3;
    *(uint8_t*)0x7fff001fecd3 = 0x6c;
    *(uint8_t*)0x7fff001fecd2 = 0xc7;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v3668;

    // 0x1805ba5c3: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3285;

    // 0x1805ba600: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v3870;

    // 0x1805ba6e3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4143;

    // 0x1805ba737: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x561cb0187a925610;

    // 0x1805ba76c: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff027 = t459;
    *(uint8_t*)0x7fff001ff026 = t460;
    *(uint8_t*)0x7fff001ff025 = t461;
    *(uint8_t*)0x7fff001ff024 = t462;
    *(uint8_t*)0x7fff001ff023 = t463;
    *(uint8_t*)0x7fff001ff022 = t464;
    *(uint8_t*)0x7fff001ff021 = t465;
    *(uint64_t*)0x7fff001ff020 = v3897;

    // 0x1805ba772: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v4317;

    // 0x1805ba815: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v4505;

    // 0x1805ba836: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3907;

    // 0x1805ba868: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x38b1c7bd1a48fe45;

    // 0x1805ba899: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v4668;

    // 0x1805ba988: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4952;

    // 0x1805ba9d7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x17861009639ad39c;

    // 0x1805baa0d: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5108;

    // 0x1805baa1b: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5139;

    // 0x1805baaea: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2796;

    // 0x1805bab1b: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5439;

    // 0x1805bab68: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xffe5edea973ed8c5;

    // 0x1805babcc: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v5631;

    // 0x1805babf2: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5664;

    // 0x1805bac00: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5708;

    // 0x1805bac3e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5799;

    // 0x1805bac5c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5834;

    // 0x1805bac67: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v5855;

    // 0x1805bac99: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v5909;

    // 0x1805bacd6: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v5820;

    // 0x1805bacef: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t466;
    *(uint8_t*)0x7fff001fed66 = t467;
    *(uint8_t*)0x7fff001fed65 = t468;
    *(uint8_t*)0x7fff001fed64 = t469;
    *(uint8_t*)0x7fff001fed63 = t470;
    *(uint8_t*)0x7fff001fed62 = t471;
    *(uint8_t*)0x7fff001fed61 = t472;
    *(uint64_t*)0x7fff001fed60 = v6001;

    // 0x1805bad0e: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v6040;

    // 0x1805bad19: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6055;

    // 0x1805bad3f: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v6088;

    // 0x1805bad5a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6121;

    // 0x1805bad6f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t473;
    *(uint8_t*)0x7fff001fedce = t474;
    *(uint8_t*)0x7fff001fedcd = t475;
    *(uint8_t*)0x7fff001fedcc = t476;
    *(uint8_t*)0x7fff001fedcb = t477;
    *(uint8_t*)0x7fff001fedca = t478;
    *(uint8_t*)0x7fff001fedc9 = t479;
    *(uint64_t*)0x7fff001fedc8 = v6149;

    // 0x1805bad88: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v6192;

    // 0x1805bae37: mov qword ptr [r8], rcx
    *(uint64_t*)0x7fff001fee40 = v6411;

    // 0x1805bae3a: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t480;
    *(uint8_t*)0x7fff001fee4e = t481;
    *(uint8_t*)0x7fff001fee4d = t482;
    *(uint8_t*)0x7fff001fee4c = t483;
    *(uint8_t*)0x7fff001fee4b = t484;
    *(uint8_t*)0x7fff001fee4a = t485;
    *(uint8_t*)0x7fff001fee49 = t486;
    *(uint64_t*)0x7fff001fee48 = v6403;

    // 0x1805bae4e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6457;

    // 0x1805bae72: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v6227;

    // 0x1805bae80: mov qword ptr [r8 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t487;
    *(uint8_t*)0x7fff001fee7e = t488;
    *(uint8_t*)0x7fff001fee7d = t489;
    *(uint8_t*)0x7fff001fee7c = t490;
    *(uint8_t*)0x7fff001fee7b = t491;
    *(uint8_t*)0x7fff001fee7a = t492;
    *(uint8_t*)0x7fff001fee79 = t493;
    *(uint64_t*)0x7fff001fee78 = v6536;

    // 0x1805baed5: mov qword ptr [r15 + 0x78], rax
    *(uint64_t*)0x7fff001feeb8 = v6681;

    // 0x1805bafa4: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t494;
    *(uint8_t*)0x7fff001feec6 = t495;
    *(uint8_t*)0x7fff001feec5 = t496;
    *(uint8_t*)0x7fff001feec4 = t497;
    *(uint8_t*)0x7fff001feec3 = t498;
    *(uint8_t*)0x7fff001feec2 = t499;
    *(uint8_t*)0x7fff001feec1 = t500;
    *(uint64_t*)0x7fff001feec0 = v6923;

    // 0x1805bafc3: mov qword ptr [r15 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t501;
    *(uint8_t*)0x7fff001fef0e = t502;
    *(uint8_t*)0x7fff001fef0d = t503;
    *(uint8_t*)0x7fff001fef0c = t504;
    *(uint8_t*)0x7fff001fef0b = t505;
    *(uint8_t*)0x7fff001fef0a = t506;
    *(uint8_t*)0x7fff001fef09 = t507;
    *(uint64_t*)0x7fff001fef08 = v6960;

    // 0x1805bb07d: mov qword ptr [r15 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t508;
    *(uint8_t*)0x7fff001fef36 = t509;
    *(uint8_t*)0x7fff001fef35 = t510;
    *(uint8_t*)0x7fff001fef34 = t511;
    *(uint8_t*)0x7fff001fef33 = t512;
    *(uint8_t*)0x7fff001fef32 = t513;
    *(uint8_t*)0x7fff001fef31 = t514;
    *(uint64_t*)0x7fff001fef30 = v7176;

    // 0x1805bb0a2: mov qword ptr [r15 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t515;
    *(uint8_t*)0x7fff001fef66 = t516;
    *(uint8_t*)0x7fff001fef65 = t517;
    *(uint8_t*)0x7fff001fef64 = t518;
    *(uint8_t*)0x7fff001fef63 = t519;
    *(uint8_t*)0x7fff001fef62 = t520;
    *(uint8_t*)0x7fff001fef61 = t521;
    *(uint64_t*)0x7fff001fef60 = v7220;

    // 0x1805bb0df: mov qword ptr [r15 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7299;

    // 0x1805bb139: mov qword ptr [r15 + 0x178], r11
    *(uint64_t*)0x7fff001fefb8 = v7404;

    // 0x1805bb168: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7461;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t522;
    *(uint8_t*)0x7fff001feff6 = t523;
    *(uint8_t*)0x7fff001feff5 = t524;
    *(uint8_t*)0x7fff001feff4 = t525;
    *(uint8_t*)0x7fff001feff3 = t526;
    *(uint8_t*)0x7fff001feff2 = t527;
    *(uint8_t*)0x7fff001feff1 = t528;
    *(uint64_t*)0x7fff001feff0 = v7600;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t529;
    *(uint8_t*)0x7fff001fefee = t530;
    *(uint8_t*)0x7fff001fefed = t531;
    *(uint8_t*)0x7fff001fefec = t532;
    *(uint8_t*)0x7fff001fefeb = t533;
    *(uint8_t*)0x7fff001fefea = t534;
    *(uint8_t*)0x7fff001fefe9 = t535;
    *(uint64_t*)0x7fff001fefe8 = v7604;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t536;
    *(uint8_t*)0x7fff001fefe6 = t537;
    *(uint8_t*)0x7fff001fefe5 = t538;
    *(uint8_t*)0x7fff001fefe4 = t539;
    *(uint8_t*)0x7fff001fefe3 = t540;
    *(uint8_t*)0x7fff001fefe2 = t541;
    *(uint8_t*)0x7fff001fefe1 = t542;
    *(uint64_t*)0x7fff001fefe0 = v7624;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v7614;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t543;
    *(uint8_t*)0x7fff001fefd6 = t544;
    *(uint8_t*)0x7fff001fefd5 = t545;
    *(uint8_t*)0x7fff001fefd4 = t546;
    *(uint8_t*)0x7fff001fefd3 = t547;
    *(uint8_t*)0x7fff001fefd2 = t548;
    *(uint8_t*)0x7fff001fefd1 = t549;
    *(uint64_t*)0x7fff001fefd0 = v7620;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t550;
    *(uint8_t*)0x7fff001fefce = t551;
    *(uint8_t*)0x7fff001fefcd = t552;
    *(uint8_t*)0x7fff001fefcc = t553;
    *(uint8_t*)0x7fff001fefcb = t554;
    *(uint8_t*)0x7fff001fefca = t555;
    *(uint8_t*)0x7fff001fefc9 = t556;
    *(uint64_t*)0x7fff001fefc8 = v7578;

    // 0x180019c4a: push rbp
    *(uint64_t*)0x7fff001fefc0 = v7634;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t557;
    *(uint8_t*)0x7fff001fefbe = t558;
    *(uint8_t*)0x7fff001fefbd = t559;
    *(uint8_t*)0x7fff001fefbc = t560;
    *(uint8_t*)0x7fff001fefbb = t561;
    *(uint8_t*)0x7fff001fefba = t562;
    *(uint8_t*)0x7fff001fefb9 = t563;
    *(uint64_t*)0x7fff001fefb8 = v7612;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7766;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t564;
    *(uint8_t*)0x7fff001fee4e = t565;
    *(uint8_t*)0x7fff001fee4d = t566;
    *(uint8_t*)0x7fff001fee4c = t567;
    *(uint8_t*)0x7fff001fee4b = t568;
    *(uint8_t*)0x7fff001fee4a = t569;
    *(uint8_t*)0x7fff001fee49 = t570;
    *(uint64_t*)0x7fff001fee48 = v7824;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v7632;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v7893;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t571;
    *(uint8_t*)0x7fff001fee7e = t572;
    *(uint8_t*)0x7fff001fee7d = t573;
    *(uint8_t*)0x7fff001fee7c = t574;
    *(uint8_t*)0x7fff001fee7b = t575;
    *(uint8_t*)0x7fff001fee7a = t576;
    *(uint8_t*)0x7fff001fee79 = t577;
    *(uint64_t*)0x7fff001fee78 = v7794;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v7907;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t578;
    *(uint8_t*)0x7fff001fee26 = t579;
    *(uint8_t*)0x7fff001fee25 = t580;
    *(uint8_t*)0x7fff001fee24 = t581;
    *(uint8_t*)0x7fff001fee23 = t582;
    *(uint8_t*)0x7fff001fee22 = t583;
    *(uint8_t*)0x7fff001fee21 = t584;
    *(uint64_t*)0x7fff001fee20 = v7818;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v8018;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t585;
    *(uint8_t*)0x7fff001feebe = t586;
    *(uint8_t*)0x7fff001feebd = t587;
    *(uint8_t*)0x7fff001feebc = t588;
    *(uint8_t*)0x7fff001feebb = t589;
    *(uint8_t*)0x7fff001feeba = t590;
    *(uint8_t*)0x7fff001feeb9 = t591;
    *(uint64_t*)0x7fff001feeb8 = v7787;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v7768;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v7596;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t592;
    *(uint8_t*)0x7fff001feee6 = t593;
    *(uint8_t*)0x7fff001feee5 = t594;
    *(uint8_t*)0x7fff001feee4 = t595;
    *(uint8_t*)0x7fff001feee3 = t596;
    *(uint8_t*)0x7fff001feee2 = t597;
    *(uint8_t*)0x7fff001feee1 = t598;
    *(uint64_t*)0x7fff001feee0 = v7839;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t599;
    *(uint8_t*)0x7fff001feefe = t600;
    *(uint8_t*)0x7fff001feefd = t601;
    *(uint8_t*)0x7fff001feefc = t602;
    *(uint8_t*)0x7fff001feefb = t603;
    *(uint8_t*)0x7fff001feefa = t604;
    *(uint8_t*)0x7fff001feef9 = t605;
    *(uint64_t*)0x7fff001feef8 = v7836;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8034;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v8182;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t606;
    *(uint8_t*)0x7fff001fef0e = t607;
    *(uint8_t*)0x7fff001fef0d = t608;
    *(uint8_t*)0x7fff001fef0c = t609;
    *(uint8_t*)0x7fff001fef0b = t610;
    *(uint8_t*)0x7fff001fef0a = t611;
    *(uint8_t*)0x7fff001fef09 = t612;
    *(uint64_t*)0x7fff001fef08 = v7606;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t613;
    *(uint8_t*)0x7fff001fef36 = t614;
    *(uint8_t*)0x7fff001fef35 = t615;
    *(uint8_t*)0x7fff001fef34 = t616;
    *(uint8_t*)0x7fff001fef33 = t617;
    *(uint8_t*)0x7fff001fef32 = t618;
    *(uint8_t*)0x7fff001fef31 = t619;
    *(uint64_t*)0x7fff001fef30 = v8031;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v7830;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t620;
    *(uint8_t*)0x7fff001fef66 = t621;
    *(uint8_t*)0x7fff001fef65 = t622;
    *(uint8_t*)0x7fff001fef64 = t623;
    *(uint8_t*)0x7fff001fef63 = t624;
    *(uint8_t*)0x7fff001fef62 = t625;
    *(uint8_t*)0x7fff001fef61 = t626;
    *(uint64_t*)0x7fff001fef60 = v7827;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t627;
    *(uint8_t*)0x7fff001fef7e = t628;
    *(uint8_t*)0x7fff001fef7d = t629;
    *(uint8_t*)0x7fff001fef7c = t630;
    *(uint8_t*)0x7fff001fef7b = t631;
    *(uint8_t*)0x7fff001fef7a = t632;
    *(uint8_t*)0x7fff001fef79 = t633;
    *(uint64_t*)0x7fff001fef78 = v7833;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v8195;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint64_t*)0x7fff001fefb8 = v7821;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v7638;

    // 0x1803f200a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8461;

    // 0x180036b0b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8494;

    // 0x180036b1c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8515;

    // 0x180c48372: push rbp
    *(uint64_t*)0x7fff001fee30 = v7821;

    // 0x180c4839c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x310955b15b6c5817;

    // 0x180c483af: cmp r9, rax
    *(bytes<0>*)<sym> = 0x310955b15b6c5818;

    // 0x180c483b8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8618;

    // 0x180c483c4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8633;

    // 0x180c483d2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8648;

    // 0x180c483fc: cmp r9, rax
    *(bytes<0>*)<sym> = 0xac8564b7313161da;

    // 0x180c48402: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8722;

    // 0x180c48418: cmp r9, rax
    *(bytes<0>*)<sym> = 0xac8564b7313161d9;

    // 0x180c48498: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd33c5630dccea843;

    // 0x180c484b3: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v8806;

    // 0x180c484dc: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v8851;

    // 0x180c484ea: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1ba4366a3a30c697;

    // 0x180c4852e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x116a7988db3ebb6a;

    // 0x180c4853e: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v9071;

    // 0x180c4854a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t634;
    *(uint8_t*)0x7fff001fedee = t635;
    *(uint8_t*)0x7fff001feded = t636;
    *(uint8_t*)0x7fff001fedec = t637;
    *(uint8_t*)0x7fff001fedeb = t638;
    *(uint8_t*)0x7fff001fedea = t639;
    *(uint8_t*)0x7fff001fede9 = t640;
    *(uint64_t*)0x7fff001fede8 = v9084;

    // 0x180c48553: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t641;
    *(uint8_t*)0x7fff001fed36 = t642;
    *(uint8_t*)0x7fff001fed35 = t643;
    *(uint8_t*)0x7fff001fed34 = t644;
    *(uint8_t*)0x7fff001fed33 = t645;
    *(uint8_t*)0x7fff001fed32 = t646;
    *(uint8_t*)0x7fff001fed31 = t647;
    *(uint64_t*)0x7fff001fed30 = v9097;

    // 0x180c4855f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v9110;

    // 0x180c4856b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t648;
    *(uint8_t*)0x7fff001fed8e = t649;
    *(uint8_t*)0x7fff001fed8d = t650;
    *(uint8_t*)0x7fff001fed8c = t651;
    *(uint8_t*)0x7fff001fed8b = t652;
    *(uint8_t*)0x7fff001fed8a = t653;
    *(uint8_t*)0x7fff001fed89 = t654;
    *(uint64_t*)0x7fff001fed88 = v9123;

    // 0x180c4857a: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v9136;

    // 0x180c48589: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t655;
    *(uint8_t*)0x7fff001fed1e = t656;
    *(uint8_t*)0x7fff001fed1d = t657;
    *(uint8_t*)0x7fff001fed1c = t658;
    *(uint8_t*)0x7fff001fed1b = t659;
    *(uint8_t*)0x7fff001fed1a = t660;
    *(uint8_t*)0x7fff001fed19 = t661;
    *(uint64_t*)0x7fff001fed18 = v9149;

    // 0x180c48598: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t662;
    *(uint8_t*)0x7fff001fed26 = t663;
    *(uint8_t*)0x7fff001fed25 = t664;
    *(uint8_t*)0x7fff001fed24 = t665;
    *(uint8_t*)0x7fff001fed23 = t666;
    *(uint8_t*)0x7fff001fed22 = t667;
    *(uint8_t*)0x7fff001fed21 = t668;
    *(uint64_t*)0x7fff001fed20 = v9162;

    // 0x180c485a7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t669;
    *(uint8_t*)0x7fff001fed9e = t670;
    *(uint8_t*)0x7fff001fed9d = t671;
    *(uint8_t*)0x7fff001fed9c = t672;
    *(uint8_t*)0x7fff001fed9b = t673;
    *(uint8_t*)0x7fff001fed9a = t674;
    *(uint8_t*)0x7fff001fed99 = t675;
    *(uint64_t*)0x7fff001fed98 = v9175;

    // 0x180c485b6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t676;
    *(uint8_t*)0x7fff001fedf6 = t677;
    *(uint8_t*)0x7fff001fedf5 = t678;
    *(uint8_t*)0x7fff001fedf4 = t679;
    *(uint8_t*)0x7fff001fedf3 = t680;
    *(uint8_t*)0x7fff001fedf2 = t681;
    *(uint8_t*)0x7fff001fedf1 = t682;
    *(uint64_t*)0x7fff001fedf0 = v9188;

    // 0x180c485c2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9201;

    // 0x180c485ce: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t683;
    *(uint8_t*)0x7fff001fed7e = t684;
    *(uint8_t*)0x7fff001fed7d = t685;
    *(uint8_t*)0x7fff001fed7c = t686;
    *(uint8_t*)0x7fff001fed7b = t687;
    *(uint8_t*)0x7fff001fed7a = t688;
    *(uint8_t*)0x7fff001fed79 = t689;
    *(uint64_t*)0x7fff001fed78 = v9214;

    // 0x180c485dd: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t690;
    *(uint8_t*)0x7fff001fed2e = t691;
    *(uint8_t*)0x7fff001fed2d = t692;
    *(uint8_t*)0x7fff001fed2c = t693;
    *(uint8_t*)0x7fff001fed2b = t694;
    *(uint8_t*)0x7fff001fed2a = t695;
    *(uint8_t*)0x7fff001fed29 = t696;
    *(uint64_t*)0x7fff001fed28 = v9227;

    // 0x180c485ec: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9240;

    // 0x180c485f8: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v9253;

    // 0x180c48611: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001fece7 = t655;
    *(uint8_t*)0x7fff001fece6 = t656;
    *(uint8_t*)0x7fff001fece5 = t657;
    *(uint8_t*)0x7fff001fece4 = t658;
    *(uint8_t*)0x7fff001fece3 = t659;
    *(uint8_t*)0x7fff001fece2 = t660;
    *(uint8_t*)0x7fff001fece1 = t661;
    *(uint64_t*)0x7fff001fece0 = v9149;

    // 0x180c4861e: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v9283;

    // 0x180c4866b: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v9358;

    // 0x180c4867f: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v9381;

    // 0x180c486c6: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t662;
    *(uint8_t*)0x7fff001fece6 = t663;
    *(uint8_t*)0x7fff001fece5 = t664;
    *(uint8_t*)0x7fff001fece4 = t665;
    *(uint8_t*)0x7fff001fece3 = t666;
    *(uint8_t*)0x7fff001fece2 = t667;
    *(uint8_t*)0x7fff001fece1 = t668;
    *(uint64_t*)0x7fff001fece0 = v9162;

    // 0x180c486fe: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t690;
    *(uint8_t*)0x7fff001fece6 = t691;
    *(uint8_t*)0x7fff001fece5 = t692;
    *(uint8_t*)0x7fff001fece4 = t693;
    *(uint8_t*)0x7fff001fece3 = t694;
    *(uint8_t*)0x7fff001fece2 = t695;
    *(uint8_t*)0x7fff001fece1 = t696;
    *(uint64_t*)0x7fff001fece0 = v9227;

    // 0x180c4873a: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v9581;

    // 0x180c48772: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fece7 = t683;
    *(uint8_t*)0x7fff001fece6 = t684;
    *(uint8_t*)0x7fff001fece5 = t685;
    *(uint8_t*)0x7fff001fece4 = t686;
    *(uint8_t*)0x7fff001fece3 = t687;
    *(uint8_t*)0x7fff001fece2 = t688;
    *(uint8_t*)0x7fff001fece1 = t689;
    *(uint64_t*)0x7fff001fece0 = v9214;

    // 0x180c487ae: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t697;
    *(uint8_t*)0x7fff001fece6 = t698;
    *(uint8_t*)0x7fff001fece5 = t699;
    *(uint8_t*)0x7fff001fece4 = t700;
    *(uint8_t*)0x7fff001fece3 = t701;
    *(uint8_t*)0x7fff001fece2 = t702;
    *(uint8_t*)0x7fff001fece1 = t703;
    *(uint64_t*)0x7fff001fece0 = v9707;

    // 0x180c487ea: mov qword ptr [rcx + rax], r14
    *(uint64_t*)0x7fff001fece0 = v9771;

    // 0x180c48826: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t704;
    *(uint8_t*)0x7fff001fece6 = t705;
    *(uint8_t*)0x7fff001fece5 = t706;
    *(uint8_t*)0x7fff001fece4 = t707;
    *(uint8_t*)0x7fff001fece3 = t708;
    *(uint8_t*)0x7fff001fece2 = t709;
    *(uint8_t*)0x7fff001fece1 = t710;
    *(uint64_t*)0x7fff001fece0 = v9835;

    // 0x180c48869: mov qword ptr [rbp - 0x128], r15
    *(uint64_t*)0x7fff001fed08 = v9920;

    // 0x180c48887: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcb0e333847ddf45;

    // 0x180c4889a: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcb0e333847ddf46;

    // 0x180c488a6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9977;

    // 0x180c4891e: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v8457;

    // 0x180c4892f: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v9975;

    // 0x180c48936: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v10134;

    // 0x180c4898c: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v10229;

    // 0x180c489b7: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v10055;

    // 0x180c489c6: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c489cf: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c489ff: cmp si, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a07: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a18: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a42: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v10548;

    // 0x180c48a96: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v10622;

    // 0x180c48ab8: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48abf: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48ae9: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48aef: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48aff: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48b1e: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v10910;

    // 0x180c48b25: mov dword ptr [r15 + r10], edi
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x180c48bd1: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v11111;

    // 0x180c48c64: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v11282;

    // 0x180c48c83: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff027 = t711;
    *(uint8_t*)0x7fff001ff026 = t712;
    *(uint8_t*)0x7fff001ff025 = t713;
    *(uint8_t*)0x7fff001ff024 = t714;
    *(uint8_t*)0x7fff001ff023 = t715;
    *(uint8_t*)0x7fff001ff022 = t716;
    *(uint8_t*)0x7fff001ff021 = t717;
    *(uint64_t*)0x7fff001ff020 = v11314;

    // 0x180c48de6: cmp rbx, rax
    *(bytes<0>*)<sym> = t718;

    // 0x180c48e26: and esi, edx
    *(bytes<0>*)<sym> = t719;

    // 0x180c48e28: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t720;
    *(uint8_t*)0x7fff001fee16 = t721;
    *(uint8_t*)0x7fff001fee15 = t722;
    *(uint8_t*)0x7fff001fee14 = t723;
    *(uint8_t*)0x7fff001fee13 = t724;
    *(uint8_t*)0x7fff001fee12 = t725;
    *(uint8_t*)0x7fff001fee11 = t726;
    *(uint64_t*)0x7fff001fee10 = v11800;

    // 0x180c48f0e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc8b86eacb0ee0c6e;

    // 0x180c48f22: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v12084;

    // 0x180c48f52: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v12153;

    // 0x180c4903c: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v12421;

    // 0x180c49089: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaf0618daab23551a;

    // 0x180c490cc: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v12590;

    // 0x180c49137: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v12537;

    // 0x180c4916a: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v12791;

    // 0x180c49199: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v12705;

    // 0x180c491a3: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t727;
    *(uint8_t*)0x7fff001fedb6 = t728;
    *(uint8_t*)0x7fff001fedb5 = t729;
    *(uint8_t*)0x7fff001fedb4 = t730;
    *(uint8_t*)0x7fff001fedb3 = t731;
    *(uint8_t*)0x7fff001fedb2 = t732;
    *(uint8_t*)0x7fff001fedb1 = t733;
    *(uint64_t*)0x7fff001fedb0 = v12869;

    // 0x180c491b9: mov edx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t734;

    // 0x180c491cf: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t735;
    *(uint8_t*)0x7fff001fedc6 = t736;
    *(uint8_t*)0x7fff001fedc5 = t737;
    *(uint8_t*)0x7fff001fedc4 = t738;
    *(uint8_t*)0x7fff001fedc3 = t652;
    *(uint8_t*)0x7fff001fedc2 = t653;
    *(uint8_t*)0x7fff001fedc1 = t654;
    *(uint64_t*)0x7fff001fedc0 = v12897;

    // 0x180c491ed: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v12980;

    // 0x180c491fe: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v13009;

    // 0x180c49257: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x3dfd9ddfac;

    // 0x180c4925f: cmp r8, r12
    *(bytes<0>*)<sym> = 0xffffffc5e9f79a2e;

    // 0x180c49269: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t727;
    *(uint8_t*)0x7fff001fee46 = t728;
    *(uint8_t*)0x7fff001fee45 = t729;
    *(uint8_t*)0x7fff001fee44 = t730;
    *(uint8_t*)0x7fff001fee43 = t731;
    *(uint8_t*)0x7fff001fee42 = t732;
    *(uint8_t*)0x7fff001fee41 = t733;
    *(uint64_t*)0x7fff001fee40 = v12869;

    // 0x180c49270: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t739;
    *(uint8_t*)0x7fff001fee4e = t740;
    *(uint8_t*)0x7fff001fee4d = t741;
    *(uint8_t*)0x7fff001fee4c = t742;
    *(uint8_t*)0x7fff001fee4b = t743;
    *(uint8_t*)0x7fff001fee4a = t744;
    *(uint8_t*)0x7fff001fee49 = t745;
    *(uint64_t*)0x7fff001fee48 = v13031;

    // 0x180c492cb: mov qword ptr [r13 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t746;
    *(uint8_t*)0x7fff001fee7e = t747;
    *(uint8_t*)0x7fff001fee7d = t748;
    *(uint8_t*)0x7fff001fee7c = t749;
    *(uint8_t*)0x7fff001fee7b = t750;
    *(uint8_t*)0x7fff001fee7a = t751;
    *(uint8_t*)0x7fff001fee79 = t752;
    *(uint64_t*)0x7fff001fee78 = v13330;

    // 0x180c492f0: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c492fd: cmp r8, rsi
    *(bytes<0>*)<sym> = v13373;

    // 0x180c49352: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v13324;

    // 0x180c4935c: mov qword ptr [r13 + 0x78], rdx
    *(uint64_t*)0x7fff001feeb8 = v13563;

    // 0x180c493f2: mov qword ptr [r13 + 0x80], rax
    *(uint64_t*)0x7fff001feec0 = v13755;

    // 0x180c49423: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v13810;

    // 0x180c4942a: mov qword ptr [r13 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t753;
    *(uint8_t*)0x7fff001feee6 = t754;
    *(uint8_t*)0x7fff001feee5 = t755;
    *(uint8_t*)0x7fff001feee4 = t756;
    *(uint8_t*)0x7fff001feee3 = t757;
    *(uint8_t*)0x7fff001feee2 = t758;
    *(uint8_t*)0x7fff001feee1 = t759;
    *(uint64_t*)0x7fff001feee0 = v13832;

    // 0x180c4947d: mov qword ptr [r13 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t760;
    *(uint8_t*)0x7fff001feefe = t761;
    *(uint8_t*)0x7fff001feefd = t762;
    *(uint8_t*)0x7fff001feefc = t763;
    *(uint8_t*)0x7fff001feefb = t764;
    *(uint8_t*)0x7fff001feefa = t765;
    *(uint8_t*)0x7fff001feef9 = t766;
    *(uint64_t*)0x7fff001feef8 = v13924;

    // 0x180c494c3: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v13991;

    // 0x180c4954d: mov qword ptr [rsi + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t767;
    *(uint8_t*)0x7fff001fef0e = t768;
    *(uint8_t*)0x7fff001fef0d = t769;
    *(uint8_t*)0x7fff001fef0c = t770;
    *(uint8_t*)0x7fff001fef0b = t771;
    *(uint8_t*)0x7fff001fef0a = t772;
    *(uint8_t*)0x7fff001fef09 = t773;
    *(uint64_t*)0x7fff001fef08 = v14160;

    // 0x180c495e0: mov qword ptr [rsi + 0x120], rdi
    *(uint64_t*)0x7fff001fef60 = v14323;

    // 0x180c495fc: mov qword ptr [rsi + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v14374;

    // 0x180c49623: mov qword ptr [r12 + 0x178], rdx
    *(uint64_t*)0x7fff001fefb8 = v14427;

    // 0x180c49651: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v14469;

    // 0x180c49659: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v14450;

    // 0x180c496ae: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v14565;

    // 0x180c496c0: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v14584;

    // 0x180c496d2: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14597;

    // 0x180c496de: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v14610;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t774;
    *(uint8_t*)0x7fff001feff6 = t775;
    *(uint8_t*)0x7fff001feff5 = t776;
    *(uint8_t*)0x7fff001feff4 = t777;
    *(uint8_t*)0x7fff001feff3 = t778;
    *(uint8_t*)0x7fff001feff2 = t779;
    *(uint8_t*)0x7fff001feff1 = t780;
    *(uint64_t*)0x7fff001feff0 = v14815;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t781;
    *(uint8_t*)0x7fff001fefee = t782;
    *(uint8_t*)0x7fff001fefed = t783;
    *(uint8_t*)0x7fff001fefec = t784;
    *(uint8_t*)0x7fff001fefeb = t785;
    *(uint8_t*)0x7fff001fefea = t786;
    *(uint8_t*)0x7fff001fefe9 = t787;
    *(uint64_t*)0x7fff001fefe8 = v14819;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t788;
    *(uint8_t*)0x7fff001fefe6 = t789;
    *(uint8_t*)0x7fff001fefe5 = t790;
    *(uint8_t*)0x7fff001fefe4 = t791;
    *(uint8_t*)0x7fff001fefe3 = t792;
    *(uint8_t*)0x7fff001fefe2 = t793;
    *(uint8_t*)0x7fff001fefe1 = t794;
    *(uint64_t*)0x7fff001fefe0 = v14839;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v14829;

    // 0x180019c48: push rsi
    *(uint64_t*)0x7fff001fefd0 = v14835;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t795;
    *(uint8_t*)0x7fff001fefce = t796;
    *(uint8_t*)0x7fff001fefcd = t797;
    *(uint8_t*)0x7fff001fefcc = t798;
    *(uint8_t*)0x7fff001fefcb = t799;
    *(uint8_t*)0x7fff001fefca = t800;
    *(uint8_t*)0x7fff001fefc9 = t801;
    *(uint64_t*)0x7fff001fefc8 = v14793;

    // 0x180019c4a: push rbp
    *(uint64_t*)0x7fff001fefc0 = v14849;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t802;
    *(uint8_t*)0x7fff001fefbe = t803;
    *(uint8_t*)0x7fff001fefbd = t804;
    *(uint8_t*)0x7fff001fefbc = t805;
    *(uint8_t*)0x7fff001fefbb = t806;
    *(uint8_t*)0x7fff001fefba = t807;
    *(uint8_t*)0x7fff001fefb9 = t808;
    *(uint64_t*)0x7fff001fefb8 = v14827;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v14981;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t809;
    *(uint8_t*)0x7fff001fee4e = t810;
    *(uint8_t*)0x7fff001fee4d = t811;
    *(uint8_t*)0x7fff001fee4c = t812;
    *(uint8_t*)0x7fff001fee4b = t813;
    *(uint8_t*)0x7fff001fee4a = t814;
    *(uint8_t*)0x7fff001fee49 = t815;
    *(uint64_t*)0x7fff001fee48 = v15039;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v14847;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v15108;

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
    *(uint8_t*)0x7fff001fee7f = t816;
    *(uint8_t*)0x7fff001fee7e = t817;
    *(uint8_t*)0x7fff001fee7d = t818;
    *(uint8_t*)0x7fff001fee7c = t819;
    *(uint8_t*)0x7fff001fee7b = t820;
    *(uint8_t*)0x7fff001fee7a = t821;
    *(uint8_t*)0x7fff001fee79 = t822;
    *(uint64_t*)0x7fff001fee78 = v15009;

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
    *(uint64_t*)0x7fff001fee28 = v15122;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t823;
    *(uint8_t*)0x7fff001fee26 = t824;
    *(uint8_t*)0x7fff001fee25 = t825;
    *(uint8_t*)0x7fff001fee24 = t826;
    *(uint8_t*)0x7fff001fee23 = t827;
    *(uint8_t*)0x7fff001fee22 = t828;
    *(uint8_t*)0x7fff001fee21 = t829;
    *(uint64_t*)0x7fff001fee20 = v15033;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v15233;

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
    *(uint8_t*)0x7fff001feebf = t830;
    *(uint8_t*)0x7fff001feebe = t831;
    *(uint8_t*)0x7fff001feebd = t832;
    *(uint8_t*)0x7fff001feebc = t833;
    *(uint8_t*)0x7fff001feebb = t834;
    *(uint8_t*)0x7fff001feeba = t835;
    *(uint8_t*)0x7fff001feeb9 = t836;
    *(uint64_t*)0x7fff001feeb8 = v15002;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v14983;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v14811;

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
    *(uint8_t*)0x7fff001feee7 = t837;
    *(uint8_t*)0x7fff001feee6 = t838;
    *(uint8_t*)0x7fff001feee5 = t839;
    *(uint8_t*)0x7fff001feee4 = t840;
    *(uint8_t*)0x7fff001feee3 = t841;
    *(uint8_t*)0x7fff001feee2 = t842;
    *(uint8_t*)0x7fff001feee1 = t843;
    *(uint64_t*)0x7fff001feee0 = v15054;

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
    *(uint8_t*)0x7fff001feeff = t844;
    *(uint8_t*)0x7fff001feefe = t845;
    *(uint8_t*)0x7fff001feefd = t846;
    *(uint8_t*)0x7fff001feefc = t847;
    *(uint8_t*)0x7fff001feefb = t848;
    *(uint8_t*)0x7fff001feefa = t849;
    *(uint8_t*)0x7fff001feef9 = t850;
    *(uint64_t*)0x7fff001feef8 = v15051;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v15249;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v15397;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t851;
    *(uint8_t*)0x7fff001fef0e = t852;
    *(uint8_t*)0x7fff001fef0d = t853;
    *(uint8_t*)0x7fff001fef0c = t854;
    *(uint8_t*)0x7fff001fef0b = t855;
    *(uint8_t*)0x7fff001fef0a = t856;
    *(uint8_t*)0x7fff001fef09 = t857;
    *(uint64_t*)0x7fff001fef08 = v14821;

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
    *(uint8_t*)0x7fff001fef37 = t858;
    *(uint8_t*)0x7fff001fef36 = t859;
    *(uint8_t*)0x7fff001fef35 = t860;
    *(uint8_t*)0x7fff001fef34 = t861;
    *(uint8_t*)0x7fff001fef33 = t862;
    *(uint8_t*)0x7fff001fef32 = t863;
    *(uint8_t*)0x7fff001fef31 = t864;
    *(uint64_t*)0x7fff001fef30 = v15246;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v15045;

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
    *(uint64_t*)0x7fff001fef60 = v15042;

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
    *(uint8_t*)0x7fff001fef7f = t865;
    *(uint8_t*)0x7fff001fef7e = t866;
    *(uint8_t*)0x7fff001fef7d = t867;
    *(uint8_t*)0x7fff001fef7c = t868;
    *(uint8_t*)0x7fff001fef7b = t869;
    *(uint8_t*)0x7fff001fef7a = t870;
    *(uint8_t*)0x7fff001fef79 = t871;
    *(uint64_t*)0x7fff001fef78 = v15048;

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
    *(uint64_t*)0x7fff001fefb0 = v15410;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint64_t*)0x7fff001fefb8 = v15036;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v14853;

    // 0x1803a6e85: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v15676;

    // 0x180cf55b3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v15709;

    // 0x180cf55c4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15730;

    // 0x180c48372: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x7f;
    *(uint8_t*)0x7fff001fee34 = 0xff;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x1f;
    *(uint8_t*)0x7fff001fee31 = 0xf0;
    *(uint64_t*)0x7fff001fee30 = v15036;

    // 0x180c4839c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1bb920b85b6b8379;

    // 0x180c483af: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1bb920b85b6b837a;

    // 0x180c483b8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v15833;

    // 0x180c483c4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v15848;

    // 0x180c483d2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15863;

    // 0x180c483fc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x97352fbe31308d3c;

    // 0x180c48402: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v15937;

    // 0x180c48418: cmp r9, rax
    *(bytes<0>*)<sym> = 0x97352fbe31308d3b;

    // 0x180c48485: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x6a;

    // 0x180c48498: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd33c5630dccea843;

    // 0x180c4849f: mov dword ptr [rbp - 0x70], r14d
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180c484b3: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v16021;

    // 0x180c484dc: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v16066;

    // 0x180c484ea: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1ba4366a3a30c697;

    // 0x180c4852e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x116a7988db3ebb6a;

    // 0x180c4853e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x90;
    *(uint8_t*)0x7fff001fed76 = 0xc8;
    *(uint8_t*)0x7fff001fed75 = 0xd3;
    *(uint8_t*)0x7fff001fed74 = 0x44;
    *(uint8_t*)0x7fff001fed73 = 0xc7;
    *(uint8_t*)0x7fff001fed72 = 0x7a;
    *(uint8_t*)0x7fff001fed71 = 0x8b;
    *(uint64_t*)0x7fff001fed70 = v16286;

    // 0x180c4854a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t872;
    *(uint8_t*)0x7fff001fedee = t873;
    *(uint8_t*)0x7fff001feded = t874;
    *(uint8_t*)0x7fff001fedec = t875;
    *(uint8_t*)0x7fff001fedeb = t876;
    *(uint8_t*)0x7fff001fedea = t877;
    *(uint8_t*)0x7fff001fede9 = t878;
    *(uint64_t*)0x7fff001fede8 = v16299;

    // 0x180c48553: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t879;
    *(uint8_t*)0x7fff001fed36 = t880;
    *(uint8_t*)0x7fff001fed35 = t881;
    *(uint8_t*)0x7fff001fed34 = t882;
    *(uint8_t*)0x7fff001fed33 = t883;
    *(uint8_t*)0x7fff001fed32 = t884;
    *(uint8_t*)0x7fff001fed31 = t885;
    *(uint64_t*)0x7fff001fed30 = v16312;

    // 0x180c4855f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v16325;

    // 0x180c4856b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t886;
    *(uint8_t*)0x7fff001fed8e = t887;
    *(uint8_t*)0x7fff001fed8d = t888;
    *(uint8_t*)0x7fff001fed8c = t889;
    *(uint8_t*)0x7fff001fed8b = t890;
    *(uint8_t*)0x7fff001fed8a = t891;
    *(uint8_t*)0x7fff001fed89 = t892;
    *(uint64_t*)0x7fff001fed88 = v16338;

    // 0x180c4857a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x94;
    *(uint8_t*)0x7fff001feda6 = 0xd0;
    *(uint8_t*)0x7fff001feda5 = 0x49;
    *(uint8_t*)0x7fff001feda4 = 0xbb;
    *(uint8_t*)0x7fff001feda3 = 0x13;
    *(uint8_t*)0x7fff001feda2 = 0x31;
    *(uint8_t*)0x7fff001feda1 = 0x11;
    *(uint64_t*)0x7fff001feda0 = v16351;

    // 0x180c48589: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t893;
    *(uint8_t*)0x7fff001fed1e = t894;
    *(uint8_t*)0x7fff001fed1d = t895;
    *(uint8_t*)0x7fff001fed1c = t896;
    *(uint8_t*)0x7fff001fed1b = t897;
    *(uint8_t*)0x7fff001fed1a = t898;
    *(uint8_t*)0x7fff001fed19 = t899;
    *(uint64_t*)0x7fff001fed18 = v16364;

    // 0x180c48598: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t900;
    *(uint8_t*)0x7fff001fed26 = t901;
    *(uint8_t*)0x7fff001fed25 = t902;
    *(uint8_t*)0x7fff001fed24 = t903;
    *(uint8_t*)0x7fff001fed23 = t904;
    *(uint8_t*)0x7fff001fed22 = t905;
    *(uint8_t*)0x7fff001fed21 = t906;
    *(uint64_t*)0x7fff001fed20 = v16377;

    // 0x180c485a7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t907;
    *(uint8_t*)0x7fff001fed9e = t908;
    *(uint8_t*)0x7fff001fed9d = t909;
    *(uint8_t*)0x7fff001fed9c = t910;
    *(uint8_t*)0x7fff001fed9b = t911;
    *(uint8_t*)0x7fff001fed9a = t912;
    *(uint8_t*)0x7fff001fed99 = t913;
    *(uint64_t*)0x7fff001fed98 = v16390;

    // 0x180c485b6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t914;
    *(uint8_t*)0x7fff001fedf6 = t915;
    *(uint8_t*)0x7fff001fedf5 = t916;
    *(uint8_t*)0x7fff001fedf4 = t917;
    *(uint8_t*)0x7fff001fedf3 = t918;
    *(uint8_t*)0x7fff001fedf2 = t919;
    *(uint8_t*)0x7fff001fedf1 = t920;
    *(uint64_t*)0x7fff001fedf0 = v16403;

    // 0x180c485c2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v16416;

    // 0x180c485ce: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16429;

    // 0x180c485dd: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t921;
    *(uint8_t*)0x7fff001fed2e = t922;
    *(uint8_t*)0x7fff001fed2d = t923;
    *(uint8_t*)0x7fff001fed2c = t924;
    *(uint8_t*)0x7fff001fed2b = t925;
    *(uint8_t*)0x7fff001fed2a = t926;
    *(uint8_t*)0x7fff001fed29 = t927;
    *(uint64_t*)0x7fff001fed28 = v16442;

    // 0x180c485ec: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v16455;

    // 0x180c485f8: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v16468;

    // 0x180c48611: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001fece7 = t893;
    *(uint8_t*)0x7fff001fece6 = t894;
    *(uint8_t*)0x7fff001fece5 = t895;
    *(uint8_t*)0x7fff001fece4 = t896;
    *(uint8_t*)0x7fff001fece3 = t897;
    *(uint8_t*)0x7fff001fece2 = t898;
    *(uint8_t*)0x7fff001fece1 = t899;
    *(uint64_t*)0x7fff001fece0 = v16364;

    // 0x180c4861e: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v16498;

    // 0x180c4866b: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v16573;

    // 0x180c4867f: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v16596;

    // 0x180c486c6: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t900;
    *(uint8_t*)0x7fff001fece6 = t901;
    *(uint8_t*)0x7fff001fece5 = t902;
    *(uint8_t*)0x7fff001fece4 = t903;
    *(uint8_t*)0x7fff001fece3 = t904;
    *(uint8_t*)0x7fff001fece2 = t905;
    *(uint8_t*)0x7fff001fece1 = t906;
    *(uint64_t*)0x7fff001fece0 = v16377;

    // 0x180c486fe: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t921;
    *(uint8_t*)0x7fff001fece6 = t922;
    *(uint8_t*)0x7fff001fece5 = t923;
    *(uint8_t*)0x7fff001fece4 = t924;
    *(uint8_t*)0x7fff001fece3 = t925;
    *(uint8_t*)0x7fff001fece2 = t926;
    *(uint8_t*)0x7fff001fece1 = t927;
    *(uint64_t*)0x7fff001fece0 = v16442;

    // 0x180c4873a: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v16796;

    // 0x180c48772: mov qword ptr [rcx + rax], r13
    *(uint64_t*)0x7fff001fece0 = v16429;

    // 0x180c487ae: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t928;
    *(uint8_t*)0x7fff001fece6 = t929;
    *(uint8_t*)0x7fff001fece5 = t930;
    *(uint8_t*)0x7fff001fece4 = t931;
    *(uint8_t*)0x7fff001fece3 = t932;
    *(uint8_t*)0x7fff001fece2 = t933;
    *(uint8_t*)0x7fff001fece1 = t934;
    *(uint64_t*)0x7fff001fece0 = v16922;

    // 0x180c487ea: mov qword ptr [rcx + rax], r14
    *(uint64_t*)0x7fff001fece0 = v16986;

    // 0x180c48826: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t935;
    *(uint8_t*)0x7fff001fece6 = t936;
    *(uint8_t*)0x7fff001fece5 = t937;
    *(uint8_t*)0x7fff001fece4 = t938;
    *(uint8_t*)0x7fff001fece3 = t939;
    *(uint8_t*)0x7fff001fece2 = t940;
    *(uint8_t*)0x7fff001fece1 = t941;
    *(uint64_t*)0x7fff001fece0 = v17050;

    // 0x180c48861: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x180c48869: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v17135;

    // 0x180c48887: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf760ae3a847d0aa7;

    // 0x180c4888a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180c4889a: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf760ae3a847d0aa8;

    // 0x180c488a6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v17192;

    // 0x180c4891e: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v15672;

    // 0x180c4892f: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x4b;
    *(uint8_t*)0x7fff001fede6 = 0x42;
    *(uint8_t*)0x7fff001fede5 = 0xdd;
    *(uint8_t*)0x7fff001fede4 = 0xe5;
    *(uint8_t*)0x7fff001fede3 = 0xf9;
    *(uint8_t*)0x7fff001fede2 = 0xc2;
    *(uint8_t*)0x7fff001fede1 = 0x55;
    *(uint64_t*)0x7fff001fede0 = v17190;

    // 0x180c48936: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v17349;

    // 0x180c4898c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xb7;
    *(uint8_t*)0x7fff001fed3e = 0x9f;
    *(uint8_t*)0x7fff001fed3d = 0xc8;
    *(uint8_t*)0x7fff001fed3c = 0x47;
    *(uint8_t*)0x7fff001fed3b = 0xb6;
    *(uint8_t*)0x7fff001fed3a = 0x5;
    *(uint8_t*)0x7fff001fed39 = 0xec;
    *(uint64_t*)0x7fff001fed38 = v17444;

    // 0x180c489b7: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v17270;

    // 0x180c489c6: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c489cf: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c489ff: cmp si, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a07: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a18: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a42: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17763;

    // 0x180c48a5b: mov dword ptr [rax + rcx], r10d
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint32_t*)0x7fff001ff058 = 0x0;

    // 0x180c48a96: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v17837;

    // 0x180c48ab8: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48abf: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48ae9: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48aef: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48aff: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48b1e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v18125;

    // 0x180c48b25: mov dword ptr [r15 + r10], edi
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint32_t*)0x7fff001ff08c = 0x0;

    // 0x180c48bd1: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18326;

    // 0x180c48c64: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18497;

    // 0x180c48c83: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v18529;

    // 0x180c48de6: cmp rbx, rax
    *(bytes<0>*)<sym> = t942;

    // 0x180c48e26: and esi, edx
    *(bytes<0>*)<sym> = t943;

    // 0x180c48e28: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t944;
    *(uint8_t*)0x7fff001fee16 = t945;
    *(uint8_t*)0x7fff001fee15 = t946;
    *(uint8_t*)0x7fff001fee14 = t947;
    *(uint8_t*)0x7fff001fee13 = t948;
    *(uint8_t*)0x7fff001fee12 = t949;
    *(uint8_t*)0x7fff001fee11 = t950;
    *(uint64_t*)0x7fff001fee10 = v19015;

    // 0x180c48f0e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc8b86eacb0ee0c6e;

    // 0x180c48f22: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19299;

    // 0x180c48f52: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x6f;
    *(uint8_t*)0x7fff001fedd6 = 0x84;
    *(uint8_t*)0x7fff001fedd5 = 0x83;
    *(uint8_t*)0x7fff001fedd4 = 0x3b;
    *(uint8_t*)0x7fff001fedd3 = 0x64;
    *(uint8_t*)0x7fff001fedd2 = 0x7d;
    *(uint8_t*)0x7fff001fedd1 = 0xc6;
    *(uint64_t*)0x7fff001fedd0 = v19368;

    // 0x180c4903c: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v19636;

    // 0x180c49089: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaf0618daab23551a;

    // 0x180c490cc: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x91;
    *(uint8_t*)0x7fff001fee1e = 0xc;
    *(uint8_t*)0x7fff001fee1d = 0x54;
    *(uint8_t*)0x7fff001fee1c = 0x50;
    *(uint8_t*)0x7fff001fee1b = 0x5a;
    *(uint8_t*)0x7fff001fee1a = 0x4e;
    *(uint8_t*)0x7fff001fee19 = 0x2e;
    *(uint64_t*)0x7fff001fee18 = v19805;

    // 0x180c49137: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19752;

    // 0x180c4916a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20006;

    // 0x180c49199: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19920;

    // 0x180c491a3: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t951;
    *(uint8_t*)0x7fff001fedb6 = t952;
    *(uint8_t*)0x7fff001fedb5 = t953;
    *(uint8_t*)0x7fff001fedb4 = t954;
    *(uint8_t*)0x7fff001fedb3 = t955;
    *(uint8_t*)0x7fff001fedb2 = t956;
    *(uint8_t*)0x7fff001fedb1 = t957;
    *(uint64_t*)0x7fff001fedb0 = v20084;

    // 0x180c491b9: mov edx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t958;

    // 0x180c491cf: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t959;
    *(uint8_t*)0x7fff001fedc6 = t960;
    *(uint8_t*)0x7fff001fedc5 = t961;
    *(uint8_t*)0x7fff001fedc4 = t962;
    *(uint8_t*)0x7fff001fedc3 = t890;
    *(uint8_t*)0x7fff001fedc2 = t891;
    *(uint8_t*)0x7fff001fedc1 = t892;
    *(uint64_t*)0x7fff001fedc0 = v20112;

    // 0x180c491ed: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v20195;

    // 0x180c491fe: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v20224;

    // 0x180c49257: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x3dfd9ddfac;

    // 0x180c4925f: cmp r8, r12
    *(bytes<0>*)<sym> = 0xffffffc5e9f79a2e;

    // 0x180c49269: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t951;
    *(uint8_t*)0x7fff001fee46 = t952;
    *(uint8_t*)0x7fff001fee45 = t953;
    *(uint8_t*)0x7fff001fee44 = t954;
    *(uint8_t*)0x7fff001fee43 = t955;
    *(uint8_t*)0x7fff001fee42 = t956;
    *(uint8_t*)0x7fff001fee41 = t957;
    *(uint64_t*)0x7fff001fee40 = v20084;

    // 0x180c49270: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t963;
    *(uint8_t*)0x7fff001fee4e = t964;
    *(uint8_t*)0x7fff001fee4d = t965;
    *(uint8_t*)0x7fff001fee4c = t966;
    *(uint8_t*)0x7fff001fee4b = t967;
    *(uint8_t*)0x7fff001fee4a = t968;
    *(uint8_t*)0x7fff001fee49 = t969;
    *(uint64_t*)0x7fff001fee48 = v20246;

    // 0x180c492cb: mov qword ptr [r13 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t970;
    *(uint8_t*)0x7fff001fee7e = t971;
    *(uint8_t*)0x7fff001fee7d = t972;
    *(uint8_t*)0x7fff001fee7c = t973;
    *(uint8_t*)0x7fff001fee7b = t974;
    *(uint8_t*)0x7fff001fee7a = t975;
    *(uint8_t*)0x7fff001fee79 = t976;
    *(uint64_t*)0x7fff001fee78 = v20545;

    // 0x180c492f0: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c492fd: cmp r8, rsi
    *(bytes<0>*)<sym> = v20588;

    // 0x180c49352: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v20539;

    // 0x180c4935c: mov qword ptr [r13 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v20778;

    // 0x180c493f2: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v20970;

    // 0x180c49423: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v21025;

    // 0x180c4942a: mov qword ptr [r13 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v21047;

    // 0x180c4947d: mov qword ptr [r13 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v21139;

    // 0x180c494c3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x6b;
    *(uint8_t*)0x7fff001fedfe = 0x30;
    *(uint8_t*)0x7fff001fedfd = 0x36;
    *(uint8_t*)0x7fff001fedfc = 0x43;
    *(uint8_t*)0x7fff001fedfb = 0xec;
    *(uint8_t*)0x7fff001fedfa = 0xee;
    *(uint8_t*)0x7fff001fedf9 = 0xde;
    *(uint64_t*)0x7fff001fedf8 = v21206;

    // 0x180c4954d: mov qword ptr [rsi + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t977;
    *(uint8_t*)0x7fff001fef0e = t978;
    *(uint8_t*)0x7fff001fef0d = t979;
    *(uint8_t*)0x7fff001fef0c = t980;
    *(uint8_t*)0x7fff001fef0b = t981;
    *(uint8_t*)0x7fff001fef0a = t982;
    *(uint8_t*)0x7fff001fef09 = t983;
    *(uint64_t*)0x7fff001fef08 = v21375;

    // 0x180c495e0: mov qword ptr [rsi + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v21538;

    // 0x180c495fc: mov qword ptr [rsi + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v21589;

    // 0x180c49623: mov qword ptr [r12 + 0x178], rdx
    *(uint64_t*)0x7fff001fefb8 = v21642;

    // 0x180c49651: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v21684;

    // 0x180c49659: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v21665;

    // 0x180c496ae: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v21780;

    // 0x180c496c0: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v21799;

    // 0x180c496d2: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v21812;

    // 0x180c496de: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v21825;

    // 0x18040b6bf: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x18040b6c4;

    // 0x18040b6cc: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x18040b6d1;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v22030;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v22034;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t984;
    *(uint8_t*)0x7fff001fefe6 = t985;
    *(uint8_t*)0x7fff001fefe5 = t986;
    *(uint8_t*)0x7fff001fefe4 = t987;
    *(uint8_t*)0x7fff001fefe3 = t988;
    *(uint8_t*)0x7fff001fefe2 = t989;
    *(uint8_t*)0x7fff001fefe1 = t990;
    *(uint64_t*)0x7fff001fefe0 = v22054;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v22044;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v22050;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t991;
    *(uint8_t*)0x7fff001fefce = t992;
    *(uint8_t*)0x7fff001fefcd = t993;
    *(uint8_t*)0x7fff001fefcc = t994;
    *(uint8_t*)0x7fff001fefcb = t995;
    *(uint8_t*)0x7fff001fefca = t996;
    *(uint8_t*)0x7fff001fefc9 = t997;
    *(uint64_t*)0x7fff001fefc8 = v22008;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xf0;
    *(uint64_t*)0x7fff001fefc0 = v22064;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t998;
    *(uint8_t*)0x7fff001fefbe = t999;
    *(uint8_t*)0x7fff001fefbd = t1000;
    *(uint8_t*)0x7fff001fefbc = t1001;
    *(uint8_t*)0x7fff001fefbb = t1002;
    *(uint8_t*)0x7fff001fefba = t1003;
    *(uint8_t*)0x7fff001fefb9 = t1004;
    *(uint64_t*)0x7fff001fefb8 = v22042;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v22196;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v22196;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t1005;
    *(uint8_t*)0x7fff001fefb6 = t1006;
    *(uint8_t*)0x7fff001fefb5 = t1007;
    *(uint8_t*)0x7fff001fefb4 = t1008;
    *(uint8_t*)0x7fff001fefb3 = t1009;
    *(uint8_t*)0x7fff001fefb2 = t1010;
    *(uint8_t*)0x7fff001fefb1 = t1011;
    *(uint64_t*)0x7fff001fefb0 = v22190;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v22295;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v22192;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t1012;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v22314;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t1013;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t1014;
    *(uint8_t*)0x7fff001fefa6 = t1015;
    *(uint8_t*)0x7fff001fefa5 = t1016;
    *(uint8_t*)0x7fff001fefa4 = t1017;
    *(uint8_t*)0x7fff001fefa3 = t1018;
    *(uint8_t*)0x7fff001fefa2 = t1019;
    *(uint8_t*)0x7fff001fefa1 = t1020;
    *(uint64_t*)0x7fff001fefa0 = v22036;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;
```
