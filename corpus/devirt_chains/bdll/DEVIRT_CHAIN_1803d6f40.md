# Devirtualized pseudocode — chain bdll_1803d6f40

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d6f40` |
| seed | `0x682177472038847e` |
| insns_emulated | `4000` |
| expected_insns | `1199` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd9594a7e9659ab45` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2192 |
| raw mem_writes | 5065 |
| stmts after lifting | 4187 |
| constant-only writes before fold | 2489 |
| constant-only writes after fold  | 2489 |
| byte-stores coalesced | 194 |
| stmts killed by DCE | 1812 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.20 |

## Final register state (meta.final_regs)

```
   rax = 0xeec33eb11e2423e3
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xd9594a7e9659ab47
```

## CSE common sub-expressions

```
    t1 = (0x38 + v2794)
    t2 = (v2794 >> 0x23)
    t3 = (v2862 & v2882)
    t4 = zext<?>(v2899)
    t5 = zext<?>(v2902)
    t6 = (v2903 << 0x23)
    t7 = (v2918 - v2792)
    t8 = (v2884 + v2920)
    t9 = (v2939 + v2911)
   t10 = (v2947 - v2800)
   t11 = (v2920 + v2999)
   t12 = (v3001 - v2800)
   t13 = (v2800 + v2792)
   t14 = (0x20 + v3919)
   t15 = (v3921 & v3923)
   t16 = zext<?>(v3953)
   t17 = (v3954 << 0x23)
   t18 = (v3973 | v3925)
   t19 = (v3900 - v3980)
   t20 = (v3532 + v3980)
   t21 = (v4463 + v4459)
   t22 = (v4471 - v4479)
   t23 = (v5291 + 0x30)
   t24 = (v5293 & v5301)
   t25 = zext<?>(v5320)
   t26 = (v5321 << 0x23)
   t27 = (v5303 - v5329)
   t28 = (v5344 + v5337)
   t29 = zext<?>(v5736)
   t30 = zext<?>(v5744)
   t31 = zext<?>(v5753)
   t32 = zext<?>(v5762)
   t33 = (v5763 << 0x23)
   t34 = (v5771 + v3925)
   t35 = (v7024 * v2792)
   t36 = (v7549 * v7551)
   t37 = (v7582 - v7567)
   t38 = (v7598 + v7590)
   t39 = (v7608 - v7567)
   t40 = (v7682 ^ v3222)
   t41 = (v7691 - v7684)
   t42 = (v7735 >> 0x25)
   t43 = (v7684 + v7731)
   t44 = -(v7744)
   t45 = (v7737 - v7744)
   t46 = (v7693 - v7731)
   t47 = (v7810 + v7731)
   t48 = (v8067 + v8051)
   t49 = (v8059 + v8081)
   t50 = (v8095 * v8097)
   t51 = (v8051 + v8099)
   t52 = (v8103 - v8081)
   t53 = (v8069 - v8081)
   t54 = concat(extract<63:8>(v8131), 0x8)
   t55 = concat(extract<63:8>(v8131), 0x9)
   t56 = concat(extract<63:8>(v7674), 0x1)
   t57 = (v8287 * v8097)
   t58 = (v8300 + v8099)
   t59 = (v8412 - v6068)
   t60 = (v8422 + v8414)
   t61 = (v8432 + v8436)
   t62 = (v8470 * v8472)
   t63 = (v8462 - v8486)
   t64 = (v8490 - v8486)
   t65 = (v8629 - v8631)
   t66 = (v8641 + v8631)
   t67 = (v9830 + v9917)
   t68 = (v9982 & v9658)
   t69 = (v9991 + v9789)
   t70 = (v9993 & v9658)
   t71 = (v9969 >> 0x25)
   t72 = zext<?>(v10023)
   t73 = (v10024 << 0x25)
   t74 = (v10032 | v10001)
   t75 = (v10048 - v10039)
   t76 = (v10039 + v10537)
   t77 = zext<?>(v11014)
   t78 = (v12800 * v12802)
   t79 = (v12808 + v12802)
   t80 = zext<?>(v12922)
   t81 = (v12925 | v12833)
   t82 = -(v12927)
   t83 = (v12934 + v12923)
   t84 = (v12942 + 0x1ff)
   t85 = (v12923 + v12833)
   t86 = concat(0x0, ((v12975 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v12991)
   t88 = (v12950 & v12906)
   t89 = (v12992 << 0x25)
   t90 = (v13000 | v13007)
   t91 = (v13041 * v13043)
   t92 = (v13049 * v13043)
   t93 = (v13045 - v13033)
   t94 = (v13051 - v13033)
   t95 = (v13087 - v13083)
   t96 = -(v13033)
   t97 = (v13209 - v13083)
   t98 = (v13217 - v13105)
   t99 = (v13033 + v13083)
  t100 = (v13237 + v13239)
  t101 = (v13095 - v13239)
  t102 = (v13324 - v13083)
  t103 = (v13332 - v13105)
  t104 = zext<?>(v13397)
  t105 = zext<?>(v13402)
  t106 = (v13403 * 0x2)
  t107 = (v13395 + v13400)
  t108 = (v13421 - v13419)
  t109 = (v13387 ^ v13395)
  t110 = (v13440 >> 0x20)
  t111 = (v13395 >> 0x20)
  t112 = zext<?>(v13458)
  t113 = (v13433 - v13486)
  t114 = (v13506 & v13508)
  t115 = (v13423 & v13508)
  t116 = (v13400 >> 0x21)
  t117 = (v13449 >> 0x21)
  t118 = zext<?>(v13546)
  t119 = (v13425 & v13508)
  t120 = zext<?>(v13572)
  t121 = (v13573 << 0x21)
  t122 = (v13581 | v13555)
  t123 = (v13486 + v13502)
  t124 = (v13502 + v13482)
  t125 = (v13470 - v13603)
  t126 = (v13619 - v13595)
  t127 = (v13710 - v13695)
  t128 = (v13726 + v13718)
  t129 = (v13695 + v13749)
  t130 = (v13757 + v13759)
  t131 = (v13810 + v13695)
  t132 = -(v13812)
  t133 = (v13830 - v13759)
  t134 = -(v13695)
  t135 = (v13822 - v13749)
  t136 = (v13865 - v13749)
  t137 = (v13588 - v13966)
  t138 = (v14111 >> 0x3d)
  t139 = (v14077 + v13966)
  t140 = (v14163 * v14109)
  t141 = (v14109 - v14155)
  t142 = (v14165 - v14155)
  t143 = (v14181 - v14177)
  t144 = -(v14155)
  t145 = (v14229 - v14177)
  t146 = (v14237 - v14199)
  t147 = (v14155 + v14177)
  t148 = (v14257 + v14259)
  t149 = (v14189 - v14259)
  t150 = (v14286 - v14177)
  t151 = (v14294 - v14199)
  t152 = (v14453 * v14455)
  t153 = (v14455 * v14483)
  t154 = (v14499 + v9791)
  t155 = (v14525 + v14491)
  t156 = (v15171 * v15169)
  t157 = (v15177 >> 0x20)
  t158 = (v15186 >> 0x3c)
  t159 = (v15179 >> (zext<64>(extract<7:0>(v15188)) & 0x3f))
  t160 = (v15195 ^ v15173)
  t161 = (v15202 * v15169)
  t162 = (v15209 ^ v15167)
  t163 = (v15220 * v15213)
  t164 = -(v15222)
  t165 = (v15238 * v15213)
  t166 = -(v15240)
  t167 = (v15256 * v15213)
  t168 = -(v15258)
  t169 = (v15274 * v15213)
  t170 = -(v15276)
  t171 = (v15292 * v15213)
  t172 = (v15298 ^ v15167)
  t173 = (v15300 ^ v15294)
  t174 = (v15314 * v15213)
  t175 = (v15320 - v15316)
  t176 = extract<63:56>(v2059)
  t177 = extract<55:48>(v2059)
  t178 = extract<47:40>(v2059)
  t179 = extract<39:32>(v2059)
  t180 = extract<31:24>(v2059)
  t181 = extract<23:16>(v2059)
  t182 = extract<15:8>(v2059)
  t183 = extract<63:56>(v2050)
  t184 = extract<55:48>(v2050)
  t185 = extract<47:40>(v2050)
  t186 = extract<39:32>(v2050)
  t187 = extract<31:24>(v2050)
  t188 = extract<23:16>(v2050)
  t189 = extract<15:8>(v2050)
  t190 = extract<63:56>(v2056)
  t191 = extract<55:48>(v2056)
  t192 = extract<47:40>(v2056)
  t193 = extract<39:32>(v2056)
  t194 = extract<31:24>(v2056)
  t195 = extract<23:16>(v2056)
  t196 = extract<15:8>(v2056)
  t197 = extract<63:56>(v2048)
  t198 = extract<55:48>(v2048)
  t199 = extract<47:40>(v2048)
  t200 = extract<39:32>(v2048)
  t201 = extract<31:24>(v2048)
  t202 = extract<23:16>(v2048)
  t203 = extract<15:8>(v2048)
  t204 = extract<63:56>(v2049)
  t205 = extract<55:48>(v2049)
  t206 = extract<47:40>(v2049)
  t207 = extract<39:32>(v2049)
  t208 = extract<31:24>(v2049)
  t209 = extract<23:16>(v2049)
  t210 = extract<15:8>(v2049)
  t211 = extract<63:56>(v2055)
  t212 = extract<55:48>(v2055)
  t213 = extract<47:40>(v2055)
  t214 = extract<39:32>(v2055)
  t215 = extract<31:24>(v2055)
  t216 = extract<23:16>(v2055)
  t217 = extract<15:8>(v2055)
  t218 = extract<63:56>(v2054)
  t219 = extract<55:48>(v2054)
  t220 = extract<47:40>(v2054)
  t221 = extract<39:32>(v2054)
  t222 = extract<31:24>(v2054)
  t223 = extract<23:16>(v2054)
  t224 = extract<15:8>(v2054)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2247)
  t233 = extract<55:48>(v2247)
  t234 = extract<47:40>(v2247)
  t235 = extract<39:32>(v2247)
  t236 = extract<31:24>(v2247)
  t237 = extract<23:16>(v2247)
  t238 = extract<15:8>(v2247)
  t239 = extract<63:56>(v2058)
  t240 = extract<55:48>(v2058)
  t241 = extract<47:40>(v2058)
  t242 = extract<39:32>(v2058)
  t243 = extract<31:24>(v2058)
  t244 = extract<23:16>(v2058)
  t245 = extract<15:8>(v2058)
  t246 = extract<63:56>(v2053)
  t247 = extract<55:48>(v2053)
  t248 = extract<47:40>(v2053)
  t249 = extract<39:32>(v2053)
  t250 = extract<31:24>(v2053)
  t251 = extract<23:16>(v2053)
  t252 = extract<15:8>(v2053)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2794)
  t261 = extract<55:48>(v2794)
  t262 = extract<47:40>(v2794)
  t263 = extract<39:32>(v2794)
  t264 = extract<31:24>(v2794)
  t265 = extract<23:16>(v2794)
  t266 = extract<15:8>(v2794)
  t267 = extract<63:56>(v2864)
  t268 = extract<55:48>(v2864)
  t269 = extract<47:40>(v2864)
  t270 = extract<39:32>(v2864)
  t271 = extract<31:24>(v2864)
  t272 = extract<23:16>(v2864)
  t273 = extract<15:8>(v2864)
  t274 = (v2884 - 0x38)
  t275 = extract<31:0>(v2864)
  t276 = (v2899 + zext<?>(v2893))
  t277 = extract<63:56>(v2792)
  t278 = extract<55:48>(v2792)
  t279 = extract<47:40>(v2792)
  t280 = extract<39:32>(v2792)
  t281 = extract<31:24>(v2792)
  t282 = extract<23:16>(v2792)
  t283 = extract<15:8>(v2792)
  t284 = extract<63:56>(v3066)
  t285 = extract<55:48>(v3066)
  t286 = extract<47:40>(v3066)
  t287 = extract<39:32>(v3066)
  t288 = extract<31:24>(v3066)
  t289 = extract<23:16>(v3066)
  t290 = extract<15:8>(v3066)
  t291 = extract<63:56>(v3092)
  t292 = extract<55:48>(v3092)
  t293 = extract<47:40>(v3092)
  t294 = extract<39:32>(v3092)
  t295 = extract<31:24>(v3092)
  t296 = extract<23:16>(v3092)
  t297 = extract<15:8>(v3092)
  t298 = extract<63:56>(v3105)
  t299 = extract<55:48>(v3105)
  t300 = extract<47:40>(v3105)
  t301 = extract<39:32>(v3105)
  t302 = extract<31:24>(v3105)
  t303 = extract<23:16>(v3105)
  t304 = extract<15:8>(v3105)
  t305 = extract<63:56>(v3118)
  t306 = extract<55:48>(v3118)
  t307 = extract<47:40>(v3118)
  t308 = extract<39:32>(v3118)
  t309 = extract<31:24>(v3118)
  t310 = extract<23:16>(v3118)
  t311 = extract<15:8>(v3118)
  t312 = extract<63:56>(v3144)
  t313 = extract<55:48>(v3144)
  t314 = extract<47:40>(v3144)
  t315 = extract<39:32>(v3144)
  t316 = extract<31:24>(v3144)
  t317 = extract<23:16>(v3144)
  t318 = extract<15:8>(v3144)
  t319 = extract<63:56>(v3157)
  t320 = extract<55:48>(v3157)
  t321 = extract<47:40>(v3157)
  t322 = extract<39:32>(v3157)
  t323 = extract<31:24>(v3157)
  t324 = extract<23:16>(v3157)
  t325 = extract<15:8>(v3157)
  t326 = extract<63:56>(v3183)
  t327 = extract<55:48>(v3183)
  t328 = extract<47:40>(v3183)
  t329 = extract<39:32>(v3183)
  t330 = extract<31:24>(v3183)
  t331 = extract<23:16>(v3183)
  t332 = extract<15:8>(v3183)
  t333 = extract<63:56>(v3196)
  t334 = extract<55:48>(v3196)
  t335 = extract<47:40>(v3196)
  t336 = extract<39:32>(v3196)
  t337 = extract<31:24>(v3196)
  t338 = extract<23:16>(v3196)
  t339 = extract<15:8>(v3196)
  t340 = extract<63:56>(v3222)
  t341 = extract<55:48>(v3222)
  t342 = extract<47:40>(v3222)
  t343 = extract<39:32>(v3222)
  t344 = extract<31:24>(v3222)
  t345 = extract<23:16>(v3222)
  t346 = extract<15:8>(v3222)
  t347 = extract<63:56>(v3925)
  t348 = extract<55:48>(v3925)
  t349 = extract<47:40>(v3925)
  t350 = extract<39:32>(v3925)
  t351 = extract<31:24>(v3925)
  t352 = extract<23:16>(v3925)
  t353 = extract<15:8>(v3925)
  t354 = (v3925 - 0x20)
  t355 = (extract<31:0>(v3951) + zext<?>(v3945))
  t356 = extract<63:56>(v3954)
  t357 = extract<55:48>(v3954)
  t358 = extract<47:40>(v3954)
  t359 = extract<39:32>(v3954)
  t360 = extract<31:24>(v3953)
  t361 = extract<23:16>(v3953)
  t362 = extract<15:8>(v3953)
  t363 = extract<63:56>(v3980)
  t364 = extract<55:48>(v3980)
  t365 = extract<47:40>(v3980)
  t366 = extract<39:32>(v3980)
  t367 = extract<31:24>(v3980)
  t368 = extract<23:16>(v3980)
  t369 = extract<15:8>(v3980)
  t370 = (v5303 - 0x30)
  t371 = (extract<31:0>(v5318) + zext<?>(v5312))
  t372 = (v3953 | 0x3)
  t373 = -(v5736)
  t374 = (v5744 + v3953)
  t375 = (v5753 + 0x3)
  t376 = extract<63:56>(v5800)
  t377 = extract<55:48>(v5800)
  t378 = extract<47:40>(v5800)
  t379 = extract<39:32>(v5800)
  t380 = extract<31:24>(v5800)
  t381 = extract<23:16>(v5800)
  t382 = extract<15:8>(v5800)
  t383 = extract<63:56>(v7032)
  t384 = extract<55:48>(v7032)
  t385 = extract<47:40>(v7032)
  t386 = extract<39:32>(v7032)
  t387 = extract<31:24>(v7032)
  t388 = extract<23:16>(v7032)
  t389 = extract<15:8>(v7032)
  t390 = extract<63:56>(v7262)
  t391 = extract<55:48>(v7262)
  t392 = extract<47:40>(v7262)
  t393 = extract<39:32>(v7262)
  t394 = extract<31:24>(v7262)
  t395 = extract<23:16>(v7262)
  t396 = extract<15:8>(v7262)
  t397 = extract<63:56>(v8198)
  t398 = extract<55:48>(v8198)
  t399 = extract<47:40>(v8198)
  t400 = extract<39:32>(v8198)
  t401 = extract<31:24>(v8198)
  t402 = extract<23:16>(v8198)
  t403 = extract<15:8>(v8198)
  t404 = extract<63:56>(v7674)
  t405 = extract<55:48>(v7674)
  t406 = extract<47:40>(v7674)
  t407 = extract<39:32>(v7674)
  t408 = extract<31:24>(v7674)
  t409 = extract<23:16>(v7674)
  t410 = extract<15:8>(v7674)
  t411 = extract<63:56>(v7870)
  t412 = extract<55:48>(v7870)
  t413 = extract<47:40>(v7870)
  t414 = extract<39:32>(v7870)
  t415 = extract<31:24>(v7870)
  t416 = extract<23:16>(v7870)
  t417 = extract<15:8>(v7870)
  t418 = extract<63:56>(v8155)
  t419 = extract<55:48>(v8155)
  t420 = extract<47:40>(v8155)
  t421 = extract<39:32>(v8155)
  t422 = extract<31:24>(v8155)
  t423 = extract<23:16>(v8155)
  t424 = extract<15:8>(v8155)
  t425 = extract<63:56>(v8304)
  t426 = extract<55:48>(v8304)
  t427 = extract<47:40>(v8304)
  t428 = extract<39:32>(v8304)
  t429 = extract<31:24>(v8304)
  t430 = extract<23:16>(v8304)
  t431 = extract<15:8>(v8304)
  t432 = extract<63:56>(v8548)
  t433 = extract<55:48>(v8548)
  t434 = extract<47:40>(v8548)
  t435 = extract<39:32>(v8548)
  t436 = extract<31:24>(v8548)
  t437 = extract<23:16>(v8548)
  t438 = extract<15:8>(v8548)
  t439 = extract<63:56>(v8583)
  t440 = extract<55:48>(v8583)
  t441 = extract<47:40>(v8583)
  t442 = extract<39:32>(v8583)
  t443 = extract<31:24>(v8583)
  t444 = extract<23:16>(v8583)
  t445 = extract<15:8>(v8583)
  t446 = extract<63:56>(v8645)
  t447 = extract<55:48>(v8645)
  t448 = extract<47:40>(v8645)
  t449 = extract<39:32>(v8645)
  t450 = extract<31:24>(v8645)
  t451 = extract<23:16>(v8645)
  t452 = extract<15:8>(v8645)
  t453 = extract<63:56>(v8438)
  t454 = extract<55:48>(v8438)
  t455 = extract<47:40>(v8438)
  t456 = extract<39:32>(v8438)
  t457 = extract<31:24>(v8438)
  t458 = extract<23:16>(v8438)
  t459 = extract<15:8>(v8438)
  t460 = extract<63:56>(v8794)
  t461 = extract<55:48>(v8794)
  t462 = extract<47:40>(v8794)
  t463 = extract<39:32>(v8794)
  t464 = extract<31:24>(v8794)
  t465 = extract<23:16>(v8794)
  t466 = extract<15:8>(v8794)
  t467 = extract<63:56>(v9004)
  t468 = extract<55:48>(v9004)
  t469 = extract<47:40>(v9004)
  t470 = extract<39:32>(v9004)
  t471 = extract<31:24>(v9004)
  t472 = extract<23:16>(v9004)
  t473 = extract<15:8>(v9004)
  t474 = extract<63:56>(v9724)
  t475 = extract<55:48>(v9724)
  t476 = extract<47:40>(v9724)
  t477 = extract<39:32>(v9724)
  t478 = extract<31:24>(v9724)
  t479 = extract<23:16>(v9724)
  t480 = extract<15:8>(v9724)
  t481 = extract<63:56>(v9737)
  t482 = extract<55:48>(v9737)
  t483 = extract<47:40>(v9737)
  t484 = extract<39:32>(v9737)
  t485 = extract<31:24>(v9737)
  t486 = extract<23:16>(v9737)
  t487 = extract<15:8>(v9737)
  t488 = extract<63:56>(v9763)
  t489 = extract<55:48>(v9763)
  t490 = extract<47:40>(v9763)
  t491 = extract<39:32>(v9763)
  t492 = extract<31:24>(v9763)
  t493 = extract<23:16>(v9763)
  t494 = extract<15:8>(v9763)
  t495 = extract<63:56>(v9776)
  t496 = extract<55:48>(v9776)
  t497 = extract<47:40>(v9776)
  t498 = extract<39:32>(v9776)
  t499 = extract<31:24>(v9776)
  t500 = extract<23:16>(v9776)
  t501 = extract<15:8>(v9776)
  t502 = extract<63:56>(v9791)
  t503 = extract<55:48>(v9791)
  t504 = extract<47:40>(v9791)
  t505 = extract<39:32>(v9791)
  t506 = extract<31:24>(v9791)
  t507 = extract<23:16>(v9791)
  t508 = extract<15:8>(v9791)
  t509 = extract<63:56>(v9804)
  t510 = extract<55:48>(v9804)
  t511 = extract<47:40>(v9804)
  t512 = extract<39:32>(v9804)
  t513 = extract<31:24>(v9804)
  t514 = extract<23:16>(v9804)
  t515 = extract<15:8>(v9804)
  t516 = extract<63:56>(v9817)
  t517 = extract<55:48>(v9817)
  t518 = extract<47:40>(v9817)
  t519 = extract<39:32>(v9817)
  t520 = extract<31:24>(v9817)
  t521 = extract<23:16>(v9817)
  t522 = extract<15:8>(v9817)
  t523 = extract<63:56>(v9936)
  t524 = extract<55:48>(v9936)
  t525 = extract<47:40>(v9936)
  t526 = extract<39:32>(v9936)
  t527 = extract<31:24>(v9936)
  t528 = extract<23:16>(v9936)
  t529 = extract<15:8>(v9936)
  t530 = extract<63:56>(v9789)
  t531 = extract<55:48>(v9789)
  t532 = extract<47:40>(v9789)
  t533 = extract<39:32>(v9789)
  t534 = extract<31:24>(v9789)
  t535 = extract<23:16>(v9789)
  t536 = extract<15:8>(v9789)
  t537 = (v10001 - v9984)
  t538 = ((extract<31:0>(v10008) + 0xffffffff) + zext<?>(v10017))
  t539 = extract<63:56>(v10052)
  t540 = extract<55:48>(v10052)
  t541 = extract<47:40>(v10052)
  t542 = extract<39:32>(v10052)
  t543 = extract<31:24>(v10052)
  t544 = extract<23:16>(v10052)
  t545 = extract<15:8>(v10052)
  t546 = extract<63:32>(v3092)
  t547 = extract<63:56>(v11015)
  t548 = extract<55:48>(v11015)
  t549 = extract<47:40>(v11015)
  t550 = extract<39:32>(v11015)
  t551 = extract<63:56>(v12812)
  t552 = extract<55:48>(v12812)
  t553 = extract<47:40>(v12812)
  t554 = extract<39:32>(v12812)
  t555 = extract<31:24>(v12812)
  t556 = extract<23:16>(v12812)
  t557 = extract<15:8>(v12812)
  t558 = extract<31:0>(v9789)
  t559 = (v12958 - v12833)
  t560 = (v12958 - v12950)
  t561 = (extract<31:0>(v12981) - zext<?>(v12985))
  t562 = extract<31:0>(v13395)
  t563 = (v13397 & extract<31:0>(v13400))
  t564 = (extract<31:0>(v13451) & extract<31:0>(v13442))
  t565 = (v13517 - v13510)
  t566 = ((extract<31:0>(v13531) + extract<31:0>(v13524)) + zext<?>(v13540))
  t567 = (v13517 - v13555)
  t568 = (v13546 - (v13458 + zext<?>(v13566)))
  t569 = extract<63:56>(v13998)
  t570 = extract<55:48>(v13998)
  t571 = extract<47:40>(v13998)
  t572 = extract<39:32>(v13998)
  t573 = extract<31:24>(v13998)
  t574 = extract<23:16>(v13998)
  t575 = extract<15:8>(v13998)
  t576 = extract<63:56>(v13368)
  t577 = extract<55:48>(v13368)
  t578 = extract<47:40>(v13368)
  t579 = extract<39:32>(v13368)
  t580 = extract<31:24>(v13368)
  t581 = extract<23:16>(v13368)
  t582 = extract<15:8>(v13368)
  t583 = extract<63:56>(v13683)
  t584 = extract<55:48>(v13683)
  t585 = extract<47:40>(v13683)
  t586 = extract<39:32>(v13683)
  t587 = extract<31:24>(v13683)
  t588 = extract<23:16>(v13683)
  t589 = extract<15:8>(v13683)
  t590 = extract<63:56>(v13949)
  t591 = extract<55:48>(v13949)
  t592 = extract<47:40>(v13949)
  t593 = extract<39:32>(v13949)
  t594 = extract<31:24>(v13949)
  t595 = extract<23:16>(v13949)
  t596 = extract<15:8>(v13949)
  t597 = extract<63:56>(v14120)
  t598 = extract<55:48>(v14120)
  t599 = extract<47:40>(v14120)
  t600 = extract<39:32>(v14120)
  t601 = extract<31:24>(v14120)
  t602 = extract<23:16>(v14120)
  t603 = extract<15:8>(v14120)
  t604 = extract<63:56>(v14342)
  t605 = extract<55:48>(v14342)
  t606 = extract<47:40>(v14342)
  t607 = extract<39:32>(v14342)
  t608 = extract<31:24>(v14342)
  t609 = extract<23:16>(v14342)
  t610 = extract<15:8>(v14342)
  t611 = extract<63:56>(v14529)
  t612 = extract<55:48>(v14529)
  t613 = extract<47:40>(v14529)
  t614 = extract<39:32>(v14529)
  t615 = extract<31:24>(v14529)
  t616 = extract<23:16>(v14529)
  t617 = extract<15:8>(v14529)
  t618 = extract<63:56>(v14564)
  t619 = extract<55:48>(v14564)
  t620 = extract<47:40>(v14564)
  t621 = extract<39:32>(v14564)
  t622 = extract<31:24>(v14564)
  t623 = extract<23:16>(v14564)
  t624 = extract<15:8>(v14564)
  t625 = extract<63:56>(v15029)
  t626 = extract<55:48>(v15029)
  t627 = extract<47:40>(v15029)
  t628 = extract<39:32>(v15029)
  t629 = extract<31:24>(v15029)
  t630 = extract<23:16>(v15029)
  t631 = extract<15:8>(v15029)
  t632 = extract<63:56>(v15033)
  t633 = extract<55:48>(v15033)
  t634 = extract<47:40>(v15033)
  t635 = extract<39:32>(v15033)
  t636 = extract<31:24>(v15033)
  t637 = extract<23:16>(v15033)
  t638 = extract<15:8>(v15033)
  t639 = extract<63:56>(v15049)
  t640 = extract<55:48>(v15049)
  t641 = extract<47:40>(v15049)
  t642 = extract<39:32>(v15049)
  t643 = extract<31:24>(v15049)
  t644 = extract<23:16>(v15049)
  t645 = extract<15:8>(v15049)
  t646 = extract<63:56>(v15007)
  t647 = extract<55:48>(v15007)
  t648 = extract<47:40>(v15007)
  t649 = extract<39:32>(v15007)
  t650 = extract<31:24>(v15007)
  t651 = extract<23:16>(v15007)
  t652 = extract<15:8>(v15007)
  t653 = extract<63:56>(v15041)
  t654 = extract<55:48>(v15041)
  t655 = extract<47:40>(v15041)
  t656 = extract<39:32>(v15041)
  t657 = extract<31:24>(v15041)
  t658 = extract<23:16>(v15041)
  t659 = extract<15:8>(v15041)
  t660 = extract<7:0>(v15316)
  t661 = (0x2 * extract<7:0>(v15316))
  t662 = (0x3 * extract<7:0>(v15316))
  t663 = (0x4 * extract<7:0>(v15316))
  t664 = (0x5 * extract<7:0>(v15316))
  t665 = (0x6 * extract<7:0>(v15316))
  t666 = (0x7 * extract<7:0>(v15316))
  t667 = (0x8 * extract<7:0>(v15316))
  t668 = (0x9 * extract<7:0>(v15316))
  t669 = (0xa * extract<7:0>(v15316))
  t670 = (0xb * extract<7:0>(v15316))
  t671 = (0xc * extract<7:0>(v15316))
  t672 = (0xd * extract<7:0>(v15316))
  t673 = (0xe * extract<7:0>(v15316))
  t674 = (0xf * extract<7:0>(v15316))
  t675 = (0x10 * extract<7:0>(v15316))
  t676 = (0x11 * extract<7:0>(v15316))
  t677 = (0x12 * extract<7:0>(v15316))
  t678 = (0x13 * extract<7:0>(v15316))
  t679 = (0x14 * extract<7:0>(v15316))
  t680 = (0x15 * extract<7:0>(v15316))
  t681 = (0x16 * extract<7:0>(v15316))
  t682 = (0x17 * extract<7:0>(v15316))
  t683 = (0x18 * extract<7:0>(v15316))
  t684 = (0x19 * extract<7:0>(v15316))
  t685 = (0x1a * extract<7:0>(v15316))
  t686 = (0x1b * extract<7:0>(v15316))
  t687 = (0x1c * extract<7:0>(v15316))
  t688 = (0x1d * extract<7:0>(v15316))
  t689 = (0x1e * extract<7:0>(v15316))
  t690 = (0x1f * extract<7:0>(v15316))
  t691 = (0x20 * extract<7:0>(v15316))
  t692 = (0x21 * extract<7:0>(v15316))
  t693 = (0x22 * extract<7:0>(v15316))
  t694 = (0x23 * extract<7:0>(v15316))
  t695 = (0x24 * extract<7:0>(v15316))
  t696 = (0x25 * extract<7:0>(v15316))
  t697 = (0x26 * extract<7:0>(v15316))
  t698 = (0x27 * extract<7:0>(v15316))
  t699 = (0x28 * extract<7:0>(v15316))
  t700 = (0x29 * extract<7:0>(v15316))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812ae0ef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f9bab3: mov rbp, rsp
    rbp = v2770;

    // 0x180f9babd: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x180f9bac2: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x180f9baca: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180f9bb0c: lea rcx, [r10 + 0x38]
    rcx = t1;

    // 0x180f9bb10: shr r10, 0x23
    r10 = t2;

    // 0x180f9bb22: and rcx, rdx
    rcx = t3;

    // 0x180f9bb29: mov esi, r10d
    rsi = t4;

    // 0x180f9bb2c: adc esi, 0
    rsi = t5;

    // 0x180f9bb2f: shl rsi, 0x23
    rsi = t6;

    // 0x180f9bb3d: sub rdx, rdi
    rdx = t7;

    // 0x180f9bb44: add rcx, rdx
    rcx = t8;

    // 0x180f9bb47: add rcx, rsi
    rcx = t9;

    // 0x180f9bb4a: sub rcx, rax
    rcx = t10;

    // 0x180f9bb61: mov r10, r9
    r10 = v2796;

    // 0x180f9bb73: add rdx, rsi
    rdx = t11;

    // 0x180f9bb76: sub rdx, rax
    rdx = t12;

    // 0x180f9bb79: sub rdx, rcx
    rdx = v3009;

    // 0x180f9bb7c: add rax, rdi
    rax = t13;

    // 0x180f9bb7f: add rax, rcx
    rax = v3025;

    // 0x180f9bb82: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180f9bb91: add rax, rdx
    rax = v3033;

    // 0x180f9bb94: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180f9bba0: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180f9bbac: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180f9bbb8: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180f9bbc7: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180f9bbd6: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180f9bbe2: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180f9bbf1: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180f9bc0f: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180f9bc1e: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180f9bc2d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180f9bc3c: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180f9bc63: mov rsi, r9
    rsi = v3237;

    // 0x180f9bc66: xor rsi, rdx
    rsi = v3239;

    // 0x180f9bc6d: mov rcx, rsi
    rcx = v3250;

    // 0x180f9bc74: mov rax, rsi
    rax = v3250;

    // 0x180f9bc7b: shr rax, cl
    rax = v3265;

    // 0x180f9bc8f: mov rdi, r9
    rdi = v3237;

    // 0x180f9bc92: xor rdi, rsi
    rdi = v3290;

    // 0x180f9bc99: mov rcx, rdi
    rcx = v3301;

    // 0x180f9bca0: mov rdx, rdi
    rdx = v3301;

    // 0x180f9bcbe: mov rdi, r9
    rdi = v3237;

    // 0x180f9bcc1: xor rdi, rsi
    rdi = v3348;

    // 0x180f9bcc8: mov rcx, rdi
    rcx = v3359;

    // 0x180f9bccf: mov r8, rdi
    r8 = v3359;

    // 0x180f9bd0a: mov rsi, r9
    rsi = v3237;

    // 0x180f9bd0d: xor rsi, rdx
    rsi = v3431;

    // 0x180f9bd14: mov rcx, rsi
    rcx = v3442;

    // 0x180f9bd1b: mov r8, rsi
    r8 = v3442;

    // 0x180f9bd49: mov rsi, r10
    rsi = v2984;

    // 0x180f9bd5d: mov r10, r14
    r10 = v3522;

    // 0x180f9bd6a: mov rax, r9
    rax = v3237;

    // 0x180f9bd6d: mov rcx, r9
    rcx = v3237;

    // 0x180f9bd74: mov r8, rcx
    r8 = v3553;

    // 0x180f9bd7e: mov rdx, r9
    rdx = v3237;

    // 0x180f9bd8c: mov r13, rdx
    r13 = v3575;

    // 0x180f9be07: mov r8, rax
    r8 = v3549;

    // 0x180f9be0a: mov r13, rax
    r13 = v3549;

    // 0x180f9be3e: imul rsi, rax
    rsi = v3902;

    // 0x180f9be46: mov rax, qword ptr [rbp - 0x80]
    rax = v2794;

    // 0x180f9be4a: lea rcx, [rax + 0x20]
    rcx = t14;

    // 0x180f9be58: and rcx, rdi
    rcx = t15;

    // 0x180f9be63: mov rax, qword ptr [rbp - 0x28]
    rax = v2864;

    // 0x180f9be67: adc eax, 0
    rax = t16;

    // 0x180f9be6e: shl rax, 0x23
    rax = t17;

    // 0x180f9be72: or rax, rcx
    rax = t18;

    // 0x180f9be7c: sub r11, rax
    r11 = t19;

    // 0x180f9be7f: mov rax, r8
    rax = v3812;

    // 0x180f9be86: mov rcx, r8
    rcx = v3812;

    // 0x180f9be94: sub rdx, r8
    rdx = v4032;

    // 0x180f9bec8: mov rsi, r8
    rsi = v3812;

    // 0x180f9becb: xor rsi, r12
    rsi = v4130;

    // 0x180f9bed2: mov rcx, rsi
    rcx = v4141;

    // 0x180f9bed9: mov rdi, rsi
    rdi = v4141;

    // 0x180f9beed: mov rdx, r8
    rdx = v3812;

    // 0x180f9bef0: xor rdx, r9
    rdx = v4170;

    // 0x180f9bef7: mov rcx, rdx
    rcx = v4181;

    // 0x180f9befe: mov rax, rdx
    rax = v4181;

    // 0x180f9bf30: mov rdx, r8
    rdx = v3812;

    // 0x180f9bf37: xor rdx, rax
    rdx = v4248;

    // 0x180f9bf3e: mov rcx, rdx
    rcx = v4270;

    // 0x180f9bf45: mov rsi, rdx
    rsi = v4270;

    // 0x180f9bf70: xor r8, rax
    r8 = v4326;

    // 0x180f9bf77: mov rcx, r8
    rcx = v4335;

    // 0x180f9bf7e: mov r9, r8
    r9 = v4335;

    // 0x180f9bfc5: imul r11, rax
    r11 = v3998;

    // 0x180f9bfc9: add r10, qword ptr [rbp - 0x88]
    r10 = t20;

    // 0x180f9bfd0: add r10, r11
    r10 = t21;

    // 0x180f9bfd3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3904;

    // 0x180f9bfd7: sub r10, rcx
    r10 = t22;

    // 0x180f9bfe1: mov rax, qword ptr [rbp - 0x30]
    rax = v3131;

    // 0x180f9bff4: mov r11, qword ptr [rbp - 0x20]
    r11 = v2838;

    // 0x180f9bffc: sub r14, r10
    r14 = v4509;

    // 0x180f9bfff: add r15, r10
    r15 = v4525;

    // 0x180f9c007: add r15, r14
    r15 = v4547;

    // 0x180f9c029: mov rsi, rdx
    rsi = v4569;

    // 0x180f9c02c: mov r14, rdx
    r14 = v4569;

    // 0x180f9c035: mov r8, rsi
    r8 = v4595;

    // 0x180f9c05f: mov rcx, r14
    rcx = v4593;

    // 0x180f9c094: mov r10, qword ptr [rbp - 0x78]
    r10 = v3812;

    // 0x180f9c098: mov rdx, r10
    rdx = v4744;

    // 0x180f9c09b: xor rdx, rdi
    rdx = v4742;

    // 0x180f9c0a2: mov rcx, rdx
    rcx = v4755;

    // 0x180f9c0a9: mov rsi, rdx
    rsi = v4755;

    // 0x180f9c0c0: mov r9, r10
    r9 = v4744;

    // 0x180f9c0c3: xor r9, r8
    r9 = v4791;

    // 0x180f9c0ca: mov rcx, r9
    rcx = v4802;

    // 0x180f9c0d1: mov rdx, r9
    rdx = v4802;

    // 0x180f9c0f3: mov r8, r10
    r8 = v4744;

    // 0x180f9c0f6: xor r8, rdi
    r8 = v4853;

    // 0x180f9c0fd: mov rcx, r8
    rcx = v4864;

    // 0x180f9c104: mov r9, r8
    r9 = v4864;

    // 0x180f9c13f: mov r8, r10
    r8 = v4744;

    // 0x180f9c142: xor r8, rdi
    r8 = v4936;

    // 0x180f9c149: mov rcx, r8
    rcx = v4947;

    // 0x180f9c150: mov r9, r8
    r9 = v4947;

    // 0x180f9c1c8: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3575;

    // 0x180f9c1de: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3553;

    // 0x180f9c211: or rcx, qword ptr [rbp - 0x60]
    rcx = v5267;

    // 0x180f9c215: imul rcx, r8
    rcx = v5005;

    // 0x180f9c219: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2794;

    // 0x180f9c21d: add rdx, 0x30
    rdx = t23;

    // 0x180f9c22b: and rdx, r10
    rdx = t24;

    // 0x180f9c232: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2864;

    // 0x180f9c236: adc esi, 0
    rsi = t25;

    // 0x180f9c23c: shl rsi, 0x23
    rsi = t26;

    // 0x180f9c240: sub rdx, rcx
    rdx = t27;

    // 0x180f9c243: add rdx, rsi
    rdx = t28;

    // 0x180f9c254: sub rax, rdx
    rax = v5366;

    // 0x180f9c257: add rdx, rcx
    rdx = v5329;

    // 0x180f9c25a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2986;

    // 0x180f9c270: mov r15, qword ptr [rbp - 0x70]
    r15 = v2984;

    // 0x180f9c277: mov rax, r13
    rax = v4493;

    // 0x180f9c293: imul rdx, rax
    rdx = v5421;

    // 0x180f9c297: mov r11, qword ptr [rbp - 0x30]
    r11 = v3131;

    // 0x180f9c2dd: mov rdx, r13
    rdx = v4493;

    // 0x180f9c2f0: imul rsi, rax
    rsi = v5523;

    // 0x180f9c307: mov rdx, r13
    rdx = v4493;

    // 0x180f9c31a: imul rsi, rax
    rsi = v5572;

    // 0x180f9c32b: mov rsi, r14
    rsi = v4593;

    // 0x180f9c33f: and r8, r10
    r8 = v5301;

    // 0x180f9c369: or rdx, r10
    rdx = v5674;

    // 0x180f9c36c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3954;

    // 0x180f9c370: mov ecx, esi
    rcx = t16;

    // 0x180f9c372: or ecx, 3
    rcx = t29;

    // 0x180f9c375: neg ecx
    rcx = t30;

    // 0x180f9c377: add ecx, esi
    rcx = t31;

    // 0x180f9c379: add ecx, 3
    rcx = t32;

    // 0x180f9c37c: shl rcx, 0x23
    rcx = t33;

    // 0x180f9c380: add rcx, qword ptr [rbp - 0x18]
    rcx = t34;

    // 0x180f9c384: sub rcx, rdx
    rcx = v5778;

    // 0x180f9c387: mov r10, qword ptr [rbp - 0x90]
    r10 = v4446;

    // 0x180f9c38e: imul rcx, r10
    rcx = v5786;

    // 0x180f9c392: add rcx, rdx
    rcx = v5796;

    // 0x180f9c3b9: imul rdx, rax
    rdx = v5838;

    // 0x180f9c3c0: mov r8, rcx
    r8 = v5850;

    // 0x180f9c3cd: mov rsi, r12
    rsi = v5396;

    // 0x180f9c3d0: xor rsi, rax
    rsi = v5860;

    // 0x180f9c3d7: mov rcx, rsi
    rcx = v5871;

    // 0x180f9c3de: mov rdi, rsi
    rdi = v5871;

    // 0x180f9c403: mov rsi, r12
    rsi = v5396;

    // 0x180f9c406: xor rsi, rdx
    rsi = v5930;

    // 0x180f9c40d: mov rcx, rsi
    rcx = v5941;

    // 0x180f9c414: mov rax, rsi
    rax = v5941;

    // 0x180f9c43f: mov rdi, r12
    rdi = v5396;

    // 0x180f9c442: xor rdi, rdx
    rdi = v5997;

    // 0x180f9c449: mov rcx, rdi
    rcx = v6008;

    // 0x180f9c450: mov r8, rdi
    r8 = v6008;

    // 0x180f9c471: mov r14, rcx
    r14 = v6057;

    // 0x180f9c4a3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3887;

    // 0x180f9c4a7: mov r11, rdx
    r11 = v6109;

    // 0x180f9c4aa: imul r11, rsi
    r11 = v6107;

    // 0x180f9c4ae: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2838;

    // 0x180f9c4bb: mov rdi, rsi
    rdi = v6117;

    // 0x180f9c4c9: or r8, r15
    r8 = v6119;

    // 0x180f9c4e3: imul r9, rdx
    r9 = v6172;

    // 0x180f9c4f8: mov r10, rcx
    r10 = v6188;

    // 0x180f9c516: mov r14, r12
    r14 = v5396;

    // 0x180f9c51d: mov rbx, r12
    rbx = v5396;

    // 0x180f9c520: xor rbx, r8
    rbx = v6225;

    // 0x180f9c527: mov rcx, rbx
    rcx = v6249;

    // 0x180f9c52e: mov r12, rbx
    r12 = v6249;

    // 0x180f9c55e: mov rsi, rcx
    rsi = v6330;

    // 0x180f9c56b: mov rbx, r14
    rbx = v6227;

    // 0x180f9c56e: xor rbx, r8
    rbx = v6334;

    // 0x180f9c575: mov rcx, rbx
    rcx = v6345;

    // 0x180f9c57c: mov r12, rbx
    r12 = v6345;

    // 0x180f9c599: sub r9, r10
    r9 = v6174;

    // 0x180f9c5b0: mov rbx, r9
    rbx = v6412;

    // 0x180f9c5b3: sub rbx, rdi
    rbx = v6442;

    // 0x180f9c5c0: mov r8, qword ptr [rbp - 0x98]
    r8 = v3209;

    // 0x180f9c5c7: mov rax, r8
    rax = v6454;

    // 0x180f9c5ca: xor rax, r12
    rax = v6452;

    // 0x180f9c5d1: mov rcx, rax
    rcx = v6465;

    // 0x180f9c5d8: mov rdx, rax
    rdx = v6465;

    // 0x180f9c600: mov r12, r8
    r12 = v6454;

    // 0x180f9c603: mov r13, r8
    r13 = v6454;

    // 0x180f9c606: xor r12, rax
    r12 = v6515;

    // 0x180f9c60d: mov rcx, r12
    rcx = v6528;

    // 0x180f9c614: mov rbx, r12
    rbx = v6528;

    // 0x180f9c632: mov rax, r13
    rax = v6519;

    // 0x180f9c635: xor rax, r8
    rax = v6575;

    // 0x180f9c63c: mov rcx, rax
    rcx = v6586;

    // 0x180f9c643: mov r12, rax
    r12 = v6586;

    // 0x180f9c671: mov r8, qword ptr [rbp - 0x70]
    r8 = v2984;

    // 0x180f9c678: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2986;

    // 0x180f9c69e: mov r8, r13
    r8 = v6519;

    // 0x180f9c6a1: xor r8, rax
    r8 = v6690;

    // 0x180f9c6a8: mov rcx, r8
    rcx = v6701;

    // 0x180f9c6af: mov r12, r8
    r12 = v6701;

    // 0x180f9c6d8: mov r12, rcx
    r12 = v6772;

    // 0x180f9c6e5: mov r8, r13
    r8 = v6519;

    // 0x180f9c6e8: xor r8, rax
    r8 = v6776;

    // 0x180f9c6ef: mov rcx, r8
    rcx = v6787;

    // 0x180f9c6f6: mov rsi, r8
    rsi = v6787;

    // 0x180f9c71a: sub r9, rdi
    r9 = v6854;

    // 0x180f9c71d: sub r9, r10
    r9 = v6862;

    // 0x180f9c734: add r11, qword ptr [rbp - 0x18]
    r11 = v6888;

    // 0x180f9c738: add r11, rdi
    r11 = v6896;

    // 0x180f9c73b: add r11, r10
    r11 = v6904;

    // 0x180f9c756: add rcx, rax
    rcx = v6922;

    // 0x180f9c75d: mov rax, qword ptr [rbp - 0x60]
    rax = v3887;

    // 0x180f9c763: or r14, r12
    r14 = v6818;

    // 0x180f9c76a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6150;

    // 0x180f9c76e: or rcx, r14
    rcx = v6973;

    // 0x180f9c774: or rcx, rax
    rcx = v7000;

    // 0x180f9c777: or rcx, qword ptr [rbp - 0x20]
    rcx = v6376;

    // 0x180f9c793: add rcx, rax
    rcx = v7022;

    // 0x180f9c796: imul rcx, qword ptr [rbp - 0x68]
    rcx = t35;

    // 0x180f9c79f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5396;

    // 0x180f9c7c3: mov r9, rdx
    r9 = v7047;

    // 0x180f9c7e3: mov r10, r8
    r10 = v7151;

    // 0x180f9c7ea: or rax, r10
    rax = v7161;

    // 0x180f9c822: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5592;

    // 0x180f9c829: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5800;

    // 0x180f9c848: or rax, r8
    rax = v7283;

    // 0x180f9c84b: mov r13, qword ptr [rbp - 0x58]
    r13 = v4593;

    // 0x180f9c880: mov r11, r10
    r11 = v7393;

    // 0x180f9c887: or rdx, r11
    rdx = v7403;

    // 0x180f9c88a: mov r11, qword ptr [rbp - 0x120]
    r11 = v4595;

    // 0x180f9c8c2: or rdx, rcx
    rdx = v7508;

    // 0x180f9c8c5: sub rdx, rax
    rdx = v7522;

    // 0x180f9c8cd: add rdx, rax
    rdx = v7299;

    // 0x180f9c8da: mov rbx, qword ptr [rbp - 0x148]
    rbx = v3066;

    // 0x180f9c8e1: imul rax, rbx
    rax = t36;

    // 0x180f9c8e5: sub rax, rdx
    rax = v7553;

    // 0x180f9c8e8: mov r8, qword ptr [rbp - 0x60]
    r8 = v3887;

    // 0x180f9c8ec: imul rax, r8
    rax = v7557;

    // 0x180f9c8fa: mov r9, qword ptr [rbp - 0x70]
    r9 = v2984;

    // 0x180f9c901: sub rcx, rdx
    rcx = v7575;

    // 0x180f9c904: sub rcx, rax
    rcx = t37;

    // 0x180f9c911: add rsi, rcx
    rsi = t38;

    // 0x180f9c914: sub rbx, rdx
    rbx = v7551;

    // 0x180f9c917: lea rcx, [rdx + rax]
    rcx = v7567;

    // 0x180f9c91b: sub rbx, rax
    rbx = t39;

    // 0x180f9c91e: mov rax, qword ptr [rbp - 0x28]
    rax = v6150;

    // 0x180f9c922: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6376;

    // 0x180f9c926: or rax, rdi
    rax = v7628;

    // 0x180f9c931: add rcx, rsi
    rcx = v7616;

    // 0x180f9c934: sub rbx, rsi
    rbx = v7618;

    // 0x180f9c937: mov r14, qword ptr [rbp - 0x48]
    r14 = v6973;

    // 0x180f9c93f: add rbx, rcx
    rbx = v7652;

    // 0x180f9c942: mov r10, qword ptr [rbp - 0x80]
    r10 = v2794;

    // 0x180f9c946: xor r10, qword ptr [rbp - 0xb0]
    r10 = t40;

    // 0x180f9c94d: mov r11, qword ptr [rbp - 0x150]
    r11 = v3092;

    // 0x180f9c954: sub r11, r10
    r11 = t41;

    // 0x180f9c960: mov rdx, r13
    rdx = v7306;

    // 0x180f9c966: mov rsi, r8
    rsi = v7565;

    // 0x180f9c969: mov r13, r8
    r13 = v7565;

    // 0x180f9c96c: imul rsi, r11
    rsi = v7693;

    // 0x180f9c970: mov r8, qword ptr [rbp - 0x88]
    r8 = v3980;

    // 0x180f9c977: shr r8, cl
    r8 = t42;

    // 0x180f9c97a: lea rcx, [r10 + rsi]
    rcx = t43;

    // 0x180f9c97e: sub rdx, rcx
    rdx = t44;

    // 0x180f9c981: sub r8, rcx
    r8 = t45;

    // 0x180f9c988: sub r8, r15
    r8 = v7754;

    // 0x180f9c993: sub rdx, r15
    rdx = v7746;

    // 0x180f9c996: sub rdx, r8
    rdx = v7778;

    // 0x180f9c999: sub r11, rsi
    r11 = t46;

    // 0x180f9c99c: sub r11, r15
    r11 = v7794;

    // 0x180f9c99f: add r15, r10
    r15 = v7684;

    // 0x180f9c9a2: add r15, rsi
    r15 = t47;

    // 0x180f9c9a9: mov rcx, r11
    rcx = v7802;

    // 0x180f9c9ac: sub rcx, rdx
    rcx = v7830;

    // 0x180f9c9af: sub rcx, r8
    rcx = v7832;

    // 0x180f9c9b2: add r15, r8
    r15 = v7818;

    // 0x180f9c9b5: add r15, rdx
    r15 = v7848;

    // 0x180f9c9bc: mov rdi, r14
    rdi = v7668;

    // 0x180f9c9bf: add r15, rcx
    r15 = v7856;

    // 0x180f9c9c2: mov rax, qword ptr [rbp - 0x78]
    rax = v3812;

    // 0x180f9c9d1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3575;

    // 0x180f9c9e5: mov rax, qword ptr [rbp - 0x30]
    rax = v6088;

    // 0x180f9c9e9: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5900;

    // 0x180f9c9fb: or r8, rdx
    r8 = v7882;

    // 0x180f9ca02: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3553;

    // 0x180f9ca1d: or r8, rcx
    r8 = v7972;

    // 0x180f9ca20: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5145;

    // 0x180f9ca2b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5117;

    // 0x180f9ca32: or rcx, rdx
    rcx = v7995;

    // 0x180f9ca38: mov rax, qword ptr [rbp - 0x130]
    rax = v5181;

    // 0x180f9ca43: or rcx, rax
    rcx = v8004;

    // 0x180f9ca46: mov r11, r8
    r11 = v7979;

    // 0x180f9ca4f: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8037;

    // 0x180f9ca54: mov rdx, r11
    rdx = v8029;

    // 0x180f9ca5d: mov r12, qword ptr [rbp - 0x158]
    r12 = v3105;

    // 0x180f9ca64: add r12, rdx
    r12 = t48;

    // 0x180f9ca67: mov rsi, r13
    rsi = v7729;

    // 0x180f9ca6a: mov r14, r13
    r14 = v7729;

    // 0x180f9ca6d: imul rsi, r12
    rsi = v8069;

    // 0x180f9ca71: add rcx, rsi
    rcx = t49;

    // 0x180f9ca74: mov rax, rcx
    rax = v8085;

    // 0x180f9ca81: mov r10, qword ptr [rbp - 0x160]
    r10 = v3118;

    // 0x180f9ca88: imul rcx, r10
    rcx = t50;

    // 0x180f9ca8c: add rdx, rcx
    rdx = t51;

    // 0x180f9ca8f: sub rdx, rsi
    rdx = t52;

    // 0x180f9ca92: sub r12, rsi
    r12 = t53;

    // 0x180f9ca9a: add rax, rdx
    rax = v8093;

    // 0x180f9ca9d: mov rsi, r12
    rsi = v8119;

    // 0x180f9caa0: sub rsi, rdx
    rsi = v8139;

    // 0x180f9caa3: mov r13, rdi
    r13 = v7868;

    // 0x180f9caaa: add rsi, rax
    rsi = v8131;

    // 0x180f9cab0: mov al, byte ptr [rbp - 1]
    rax = t54;

    // 0x180f9cab3: or al, dl
    rax = t55;

    // 0x180f9cab5: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v6312;

    // 0x180f9cac3: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x180f9caca: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6945;

    // 0x180f9cad2: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7032;

    // 0x180f9caed: setne bl
    rbx = t56;

    // 0x180f9caf0: or bl, dl
    rbx = t56;

    // 0x180f9caf2: and bl, al
    rbx = t56;

    // 0x180f9caf4: mov rax, qword ptr [rbp - 0x90]
    rax = v4446;

    // 0x180f9cb11: imul rsi, r10
    rsi = t57;

    // 0x180f9cb15: or rdx, r13
    rdx = v8280;

    // 0x180f9cb18: imul rsi, rdx
    rsi = v8289;

    // 0x180f9cb1c: add rsi, rcx
    rsi = t58;

    // 0x180f9cb27: mov rcx, r9
    rcx = v8319;

    // 0x180f9cb2a: mov r13, qword ptr [rbp - 0x78]
    r13 = v3812;

    // 0x180f9cb31: mov r10, qword ptr [rbp - 0x38]
    r10 = v5267;

    // 0x180f9cb35: imul r13, r10
    r13 = v8331;

    // 0x180f9cb3c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3209;

    // 0x180f9cb43: add rdi, r11
    rdi = v8345;

    // 0x180f9cb46: mov r9, qword ptr [rbp - 0x50]
    r9 = v5396;

    // 0x180f9cb4a: add r11, r9
    r11 = v8363;

    // 0x180f9cb50: mov rax, qword ptr [rbp - 0x58]
    rax = v4593;

    // 0x180f9cb5f: sub rax, r9
    rax = v8382;

    // 0x180f9cb66: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3196;

    // 0x180f9cb6d: sub rsi, qword ptr [rbp - 0x118]
    rsi = t59;

    // 0x180f9cb7e: add rcx, rsi
    rcx = t60;

    // 0x180f9cb81: imul rcx, rdx
    rcx = v8424;

    // 0x180f9cb85: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6088;

    // 0x180f9cb89: add rcx, rsi
    rcx = t61;

    // 0x180f9cb8c: sub rsi, r9
    rsi = v8436;

    // 0x180f9cb8f: add r9, rax
    r9 = v8408;

    // 0x180f9cb92: sub rsi, rax
    rsi = v8446;

    // 0x180f9cb9f: mov rbx, qword ptr [rbp - 0x170]
    rbx = v3144;

    // 0x180f9cba6: imul r10, rbx
    r10 = t62;

    // 0x180f9cbaa: sub r10, r9
    r10 = v8474;

    // 0x180f9cbad: imul r10, r14
    r10 = v8478;

    // 0x180f9cbb1: sub rbx, r9
    rbx = v8472;

    // 0x180f9cbb4: add r9, r10
    r9 = v8486;

    // 0x180f9cbb7: sub rsi, r10
    rsi = t63;

    // 0x180f9cbba: sub rbx, r10
    rbx = t64;

    // 0x180f9cbc2: add r9, rsi
    r9 = v8498;

    // 0x180f9cbc5: sub rbx, rsi
    rbx = v8514;

    // 0x180f9cbc8: mov r15, qword ptr [rbp - 0x48]
    r15 = v6973;

    // 0x180f9cbd0: add rbx, r9
    rbx = v8526;

    // 0x180f9cbe5: imul rsi, rdx
    rsi = v8567;

    // 0x180f9cbf6: imul r9, qword ptr [rbp - 0x178]
    r9 = v3157;

    // 0x180f9cc10: imul rsi, rdx
    rsi = v8598;

    // 0x180f9cc21: imul r9, qword ptr [rbp - 0x180]
    r9 = v3170;

    // 0x180f9cc31: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3183;

    // 0x180f9cc38: mov r9, qword ptr [rbp - 0x88]
    r9 = v3980;

    // 0x180f9cc3f: sub rsi, r9
    rsi = t65;

    // 0x180f9cc42: imul rsi, rdx
    rsi = v8633;

    // 0x180f9cc46: add rsi, r9
    rsi = t66;

    // 0x180f9cc78: imul r9, r14
    r9 = v8695;

    // 0x180f9cc7c: imul r10, r14
    r10 = v8687;

    // 0x180f9cc80: mov rsi, rdi
    rsi = v8355;

    // 0x180f9cc87: sub r11, r14
    r11 = v8365;

    // 0x180f9cc8f: add r8, r14
    r8 = v8707;

    // 0x180f9cc92: sub rsi, r14
    rsi = v8705;

    // 0x180f9cc95: add r8, r11
    r8 = v8719;

    // 0x180f9cc98: sub rsi, r11
    rsi = v8731;

    // 0x180f9cc9f: add rsi, r8
    rsi = v8739;

    // 0x180f9ccb4: imul rax, rdx
    rax = v8778;

    // 0x180f9ccc5: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v3222;

    // 0x180f9ccdf: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6664;

    // 0x180f9cd02: add rdx, rcx
    rdx = v8823;

    // 0x180f9cd14: add rax, qword ptr [rbp - 0xb8]
    rax = v3041;

    // 0x180f9cd28: add rcx, rdx
    rcx = v8855;

    // 0x180f9cd3d: mov rdx, r10
    rdx = v8701;

    // 0x180f9cd48: sub rdx, rax
    rdx = v8884;

    // 0x180f9cd5d: sub rdx, rcx
    rdx = v8898;

    // 0x180f9cd60: mov rsi, rdx
    rsi = v8920;

    // 0x180f9cd74: mov rsi, r9
    rsi = v8697;

    // 0x180f9cd7e: add rsi, rax
    rsi = v8946;

    // 0x180f9cd81: add rsi, rcx
    rsi = v8954;

    // 0x180f9cd84: add rsi, rdx
    rsi = v8962;

    // 0x180f9cd9f: pop rbp
    rbp = v2057;

    // 0x180e90567: mov rbp, rsp
    rbp = v9009;

    // 0x180e90571: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180e9057d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8759;

    // 0x180e90585: mov rcx, qword ptr [r12 + 0x198]
    rcx = v8863;

    // 0x180e905e3: imul rcx, rdi
    rcx = v9131;

    // 0x180e905ed: mov r14, rdx
    r14 = v9044;

    // 0x180e905fe: mov rdi, rdx
    rdi = v9044;

    // 0x180e90604: mov r11, rdx
    r11 = v9044;

    // 0x180e90607: mov r15, rdx
    r15 = v9044;

    // 0x180e90624: mov r8, rdx
    r8 = v9044;

    // 0x180e90627: xor r8, rax
    r8 = v9216;

    // 0x180e9062e: mov rcx, r8
    rcx = v9227;

    // 0x180e90635: mov rdx, r8
    rdx = v9227;

    // 0x180e9064c: mov r10, r15
    r10 = v9181;

    // 0x180e9064f: xor r10, r9
    r10 = v9263;

    // 0x180e90656: mov rcx, r10
    rcx = v9274;

    // 0x180e9065d: mov r8, r10
    r8 = v9274;

    // 0x180e9067f: mov r9, r15
    r9 = v9181;

    // 0x180e90682: xor r9, rax
    r9 = v9325;

    // 0x180e90689: mov rcx, r9
    rcx = v9336;

    // 0x180e90690: mov r10, r9
    r10 = v9336;

    // 0x180e906cb: mov r9, r15
    r9 = v9181;

    // 0x180e906ce: xor r9, r8
    r9 = v9408;

    // 0x180e906d5: mov rcx, r9
    rcx = v9419;

    // 0x180e906dc: mov r10, r9
    r10 = v9419;

    // 0x180e90708: sub rax, r15
    rax = v9484;

    // 0x180e9073f: mov r10, rdx
    r10 = v9564;

    // 0x180e90758: mov rax, qword ptr [rbp - 0x18]
    rax = v9046;

    // 0x180e90771: mov r9, r13
    r9 = v9494;

    // 0x180e90783: or r14, rax
    r14 = v9660;

    // 0x180e9078a: or r10, r8
    r10 = v9547;

    // 0x180e9078d: mov rax, qword ptr [r12]
    rax = v8185;

    // 0x180e90798: mov rax, qword ptr [r12 + 8]
    rax = v8198;

    // 0x180e907a1: mov rax, qword ptr [r12 + 0x38]
    rax = v7674;

    // 0x180e907aa: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180e907b6: mov rax, qword ptr [r12 + 0x78]
    rax = v7870;

    // 0x180e907c2: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180e907d1: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v8548;

    // 0x180e907d9: mov rax, qword ptr [r12 + 0x120]
    rax = v8645;

    // 0x180e907e8: mov rax, qword ptr [r12 + 0x138]
    rax = v8438;

    // 0x180e907f7: mov rax, qword ptr [r12 + 0x178]
    rax = v8794;

    // 0x180e90806: mov r8, qword ptr [r12 + 0x80]
    r8 = v8155;

    // 0x180e90824: mov rax, r14
    rax = v9690;

    // 0x180e90837: imul r10, rcx
    r10 = v9879;

    // 0x180e90842: mov r13, rcx
    r13 = v9887;

    // 0x180e90853: add r8, rax
    r8 = t67;

    // 0x180e90864: sub r10, rdx
    r10 = v9955;

    // 0x180e90867: imul r10, qword ptr [rbp - 0x10]
    r10 = v9957;

    // 0x180e9086c: mov r8, rdi
    r8 = v9789;

    // 0x180e90876: mov rax, rdi
    rax = v9789;

    // 0x180e90879: and rax, r9
    rax = t68;

    // 0x180e90886: add rcx, rdi
    rcx = t69;

    // 0x180e90889: and rcx, r9
    rcx = t70;

    // 0x180e9088c: shr r8, 0x25
    r8 = t71;

    // 0x180e90893: adc r8d, -1
    r8 = t72;

    // 0x180e90897: shl r8, 0x25
    r8 = t73;

    // 0x180e9089b: or r8, rcx
    r8 = t74;

    // 0x180e908a5: mov rdx, rax
    rdx = v10046;

    // 0x180e908a8: mov rdi, rax
    rdi = v10046;

    // 0x180e908ab: sub rdx, r8
    rdx = t75;

    // 0x180e908b7: sub rax, r15
    rax = v10071;

    // 0x180e908cb: mov r11, r15
    r11 = v9181;

    // 0x180e908dc: mov rsi, r15
    rsi = v9181;

    // 0x180e908df: xor r15, rax
    r15 = v10135;

    // 0x180e908e6: mov rcx, r15
    rcx = v10146;

    // 0x180e908ed: mov r14, r15
    r14 = v10146;

    // 0x180e90911: mov r15, rsi
    r15 = v10137;

    // 0x180e90914: xor r15, rbx
    r15 = v10202;

    // 0x180e9091b: mov rcx, r15
    rcx = v10213;

    // 0x180e90922: mov rax, r15
    rax = v10213;

    // 0x180e90940: mov r15, rsi
    r15 = v10137;

    // 0x180e9094a: xor r15, rbx
    r15 = v10260;

    // 0x180e90951: mov rcx, r15
    rcx = v10282;

    // 0x180e9095f: mov r12, r15
    r12 = v10282;

    // 0x180e90966: shr r12, cl
    r12 = v10308;

    // 0x180e9099a: mov r15, rsi
    r15 = v10137;

    // 0x180e9099d: xor r15, rbx
    r15 = v10365;

    // 0x180e909a4: mov rcx, r15
    rcx = v10376;

    // 0x180e909ab: mov r12, r15
    r12 = v10376;

    // 0x180e909ef: mov r11, qword ptr [rbp - 0x20]
    r11 = v9031;

    // 0x180e90a0f: mov r15, r13
    r15 = v9904;

    // 0x180e90a15: imul r15, rdx
    r15 = v10052;

    // 0x180e90a19: add r8, r15
    r8 = t76;

    // 0x180e90a1c: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9834;

    // 0x180e90a20: mov rax, rbx
    rax = v10549;

    // 0x180e90a27: mov rsi, rax
    rsi = v10553;

    // 0x180e90a38: mov rdx, rbx
    rdx = v10549;

    // 0x180e90a4c: add rax, rbx
    rax = v10595;

    // 0x180e90a64: mov r11, rbx
    r11 = v10549;

    // 0x180e90a7e: mov rdx, rbx
    rdx = v10549;

    // 0x180e90a81: xor rdx, r13
    rdx = v10669;

    // 0x180e90a88: mov rcx, rdx
    rcx = v10680;

    // 0x180e90a8f: mov rax, rdx
    rax = v10680;

    // 0x180e90aad: mov r13, rbx
    r13 = v10549;

    // 0x180e90ab0: xor r13, rdx
    r13 = v10727;

    // 0x180e90ab7: mov rcx, r13
    rcx = v10738;

    // 0x180e90abe: mov r9, r13
    r9 = v10738;

    // 0x180e90ae9: mov rdx, rbx
    rdx = v10549;

    // 0x180e90aec: xor rdx, rsi
    rdx = v10794;

    // 0x180e90af3: mov rcx, rdx
    rcx = v10805;

    // 0x180e90afa: mov rax, rdx
    rax = v10805;

    // 0x180e90b18: mov rdx, rbx
    rdx = v10549;

    // 0x180e90b1b: xor rdx, rdi
    rdx = v10852;

    // 0x180e90b22: mov rcx, rdx
    rcx = v10863;

    // 0x180e90b29: mov rsi, rdx
    rsi = v10863;

    // 0x180e90b7d: add r14, qword ptr [rbp - 0x30]
    r14 = v10052;

    // 0x180e90b84: mov eax, dword ptr [r10 + rbx]
    rax = t77;

    // 0x180e90b94: mov r15, qword ptr [r14 + r8]
    r15 = v3575;

    // 0x180e90bc8: imul rax, qword ptr [rbp - 0x50]
    rax = v11074;

    // 0x180e90bd7: add r8, r15
    r8 = v11086;

    // 0x180e90beb: mov rcx, r8
    rcx = v11105;

    // 0x180e90c0a: mov rsi, rbx
    rsi = v10549;

    // 0x180e90c0d: xor rsi, rdx
    rsi = v11144;

    // 0x180e90c14: mov rcx, rsi
    rcx = v11155;

    // 0x180e90c1b: mov r10, rsi
    r10 = v11155;

    // 0x180e90c39: mov rsi, rbx
    rsi = v10549;

    // 0x180e90c3c: xor rsi, rdx
    rsi = v11202;

    // 0x180e90c43: mov rcx, rsi
    rcx = v11213;

    // 0x180e90c4a: mov r8, rsi
    r8 = v11213;

    // 0x180e90c75: mov rsi, rbx
    rsi = v10549;

    // 0x180e90c78: xor rsi, rdx
    rsi = v11269;

    // 0x180e90c7f: mov rcx, rsi
    rcx = v11280;

    // 0x180e90c86: mov r10, rsi
    r10 = v11280;

    // 0x180e90ca4: mov rsi, rbx
    rsi = v10549;

    // 0x180e90ca7: xor rsi, rdx
    rsi = v11327;

    // 0x180e90cae: mov rcx, rsi
    rcx = v11338;

    // 0x180e90cb5: mov r11, rsi
    r11 = v11338;

    // 0x180e90cf6: mov rdx, rbx
    rdx = v10549;

    // 0x180e90d05: sub r8, rbx
    r8 = v11446;

    // 0x180e90d0b: mov r10, r8
    r10 = v11456;

    // 0x180e90d12: mov r8, qword ptr [rbp - 0x78]
    r8 = v10553;

    // 0x180e90d79: imul rcx, r11
    rcx = v11412;

    // 0x180e90d89: mov r8, qword ptr [rbp - 0x10]
    r8 = v9099;

    // 0x180e90d91: add rax, r15
    rax = v11689;

    // 0x180e90d9e: mov rcx, qword ptr [rcx + rax]
    rcx = v3575;

    // 0x180e90dac: mov rsi, rcx
    rsi = v11713;

    // 0x180e90daf: mov r9, rcx
    r9 = v11713;

    // 0x180e90db2: xor rsi, rax
    rsi = v11715;

    // 0x180e90db9: mov rcx, rsi
    rcx = v11728;

    // 0x180e90dc0: mov rdx, rsi
    rdx = v11728;

    // 0x180e90ddb: mov rdi, r9
    rdi = v11719;

    // 0x180e90dde: xor rdi, rsi
    rdi = v11768;

    // 0x180e90de5: mov rcx, rdi
    rcx = v11779;

    // 0x180e90dec: mov rax, rdi
    rax = v11779;

    // 0x180e90e0a: mov rdi, r9
    rdi = v11719;

    // 0x180e90e0d: mov r10, r9
    r10 = v11719;

    // 0x180e90e10: xor rdi, rsi
    rdi = v11826;

    // 0x180e90e17: mov rcx, rdi
    rcx = v11839;

    // 0x180e90e1e: mov r9, rdi
    r9 = v11839;

    // 0x180e90e56: mov r11, qword ptr [rbp - 0x50]
    r11 = v10515;

    // 0x180e90e5a: mov r14, r11
    r14 = v11906;

    // 0x180e90e5d: imul r14, rsi
    r14 = v11904;

    // 0x180e90e74: mov r9, r10
    r9 = v11830;

    // 0x180e90e77: mov rdx, r10
    rdx = v11830;

    // 0x180e90e7a: xor r9, rdi
    r9 = v11930;

    // 0x180e90e81: mov rcx, r9
    rcx = v11943;

    // 0x180e90e88: mov r10, r9
    r10 = v11943;

    // 0x180e90eb3: mov r10, rcx
    r10 = v12004;

    // 0x180e90ec4: mov rdi, rdx
    rdi = v11934;

    // 0x180e90ec7: xor rdi, rsi
    rdi = v12024;

    // 0x180e90ece: mov rcx, rdi
    rcx = v12035;

    // 0x180e90ed5: mov r9, rdi
    r9 = v12035;

    // 0x180e90efc: imul r12, r11
    r12 = v12086;

    // 0x180e90f14: mov rax, qword ptr [rbp - 0x18]
    rax = v9046;

    // 0x180e90f1f: sub r12, rsi
    r12 = v12088;

    // 0x180e90f2f: imul r15, rax
    r15 = v12144;

    // 0x180e90f33: mov rdi, r12
    rdi = v12134;

    // 0x180e90f43: mov r10, rdx
    r10 = v11934;

    // 0x180e90f46: xor r10, r9
    r10 = v12166;

    // 0x180e90f4d: mov rcx, r10
    rcx = v12177;

    // 0x180e90f54: mov rax, r10
    rax = v12177;

    // 0x180e90f7c: mov r9, rdx
    r9 = v11934;

    // 0x180e90f7f: xor r9, rdi
    r9 = v12227;

    // 0x180e90f86: mov rcx, r9
    rcx = v12238;

    // 0x180e90f8d: mov r10, r9
    r10 = v12238;

    // 0x180e90fbf: mov r9, rdx
    r9 = v11934;

    // 0x180e90fc2: xor r9, rdi
    r9 = v12305;

    // 0x180e90fc9: mov rcx, r9
    rcx = v12316;

    // 0x180e90fd0: mov r10, r9
    r10 = v12316;

    // 0x180e90ff8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10981;

    // 0x180e91006: mov rbx, r13
    rbx = v12208;

    // 0x180e9101e: mov r11, rdx
    r11 = v11934;

    // 0x180e91025: xor r11, r9
    r11 = v12420;

    // 0x180e9102c: mov rcx, r11
    rcx = v12442;

    // 0x180e91033: mov r10, r11
    r10 = v12442;

    // 0x180e91079: xor rdx, rdi
    rdx = v12529;

    // 0x180e91080: mov rcx, rdx
    rcx = v12538;

    // 0x180e91087: mov r10, rdx
    r10 = v12538;

    // 0x180e910a8: sub r12, rbx
    r12 = v12604;

    // 0x180e910bf: add r14, rsi
    r14 = v12630;

    // 0x180e910c5: sub r13, rbx
    r13 = v12208;

    // 0x180e910c8: add r14, rbx
    r14 = v12646;

    // 0x180e910cb: mov r12, r8
    r12 = v12522;

    // 0x180e910d2: sub r13, rax
    r13 = v12654;

    // 0x180e910d5: add r14, rax
    r14 = v12662;

    // 0x180e910e9: mov rax, qword ptr [rbp - 0x20]
    rax = v12392;

    // 0x180e910f7: add rcx, r13
    rcx = v12694;

    // 0x180e910fe: mov rcx, rax
    rcx = v12704;

    // 0x180e91101: mov r14, rax
    r14 = v12704;

    // 0x180e91104: mov r11, qword ptr [rbp - 0x28]
    r11 = v12116;

    // 0x180e91108: or rcx, r11
    rcx = v12751;

    // 0x180e91112: or rcx, r8
    rcx = v12753;

    // 0x180e9112a: mov rax, qword ptr [rbp - 0x60]
    rax = v9724;

    // 0x180e9112e: imul rdx, rax
    rdx = t78;

    // 0x180e91132: imul rdx, rcx
    rdx = v12804;

    // 0x180e91136: add rdx, rax
    rdx = t79;

    // 0x180e9114a: lea rbx, [r8 + r13]
    rbx = v12833;

    // 0x180e91156: mov rax, r13
    rax = v12831;

    // 0x180e91159: or rax, r8
    rax = v12833;

    // 0x180e9115f: lea r10, [rax + r13]
    r10 = v12863;

    // 0x180e91174: mov rax, r10
    rax = v12873;

    // 0x180e91184: or rax, rcx
    rax = v12897;

    // 0x180e91187: mov ecx, dword ptr [rbp - 0x98]
    rcx = t80;

    // 0x180e9118d: mov rsi, rcx
    rsi = v12923;

    // 0x180e91190: or rsi, r8
    rsi = t81;

    // 0x180e91193: neg rsi
    rsi = t82;

    // 0x180e91196: add rsi, rcx
    rsi = t83;

    // 0x180e91199: add rsi, 0x1ff
    rsi = t84;

    // 0x180e911a0: add rcx, r8
    rcx = t85;

    // 0x180e911a8: setb dil
    rdi = t86;

    // 0x180e911af: sbb edi, 0
    rdi = t87;

    // 0x180e911b2: and rsi, rdx
    rsi = t88;

    // 0x180e911b5: shl rdi, 0x25
    rdi = t89;

    // 0x180e911b9: or rsi, rdi
    rsi = t90;

    // 0x180e911bc: sub rsi, rax
    rsi = v13014;

    // 0x180e911bf: imul rsi, qword ptr [rbp - 0x58]
    rsi = v13021;

    // 0x180e911c4: add rsi, rax
    rsi = v13029;

    // 0x180e911d1: mov rax, qword ptr [rbp - 0x40]
    rax = v9737;

    // 0x180e911d5: imul rdx, rax
    rdx = t91;

    // 0x180e911e3: imul rdi, rax
    rdi = t92;

    // 0x180e911e7: mov rax, qword ptr [rbp - 0x50]
    rax = v10515;

    // 0x180e911eb: or rax, qword ptr [rbp - 0x80]
    rax = v13055;

    // 0x180e911f3: sub rdx, rsi
    rdx = t93;

    // 0x180e911f6: imul rdx, rax
    rdx = v13075;

    // 0x180e911fa: sub rdi, rsi
    rdi = t94;

    // 0x180e911fd: sub rdi, rdx
    rdi = t95;

    // 0x180e91200: mov r9, rdi
    r9 = v13095;

    // 0x180e91203: imul r9, r11
    r9 = v13103;

    // 0x180e9120b: mov rax, r11
    rax = v13109;

    // 0x180e9120e: or rax, r8
    rax = v12833;

    // 0x180e91211: add r8, r11
    r8 = v12833;

    // 0x180e91217: add rax, r11
    rax = v13128;

    // 0x180e9123f: sub rax, rsi
    rax = t96;

    // 0x180e91242: add rax, rcx
    rax = v13201;

    // 0x180e91245: sub rax, rdx
    rax = t97;

    // 0x180e91248: sub rax, r9
    rax = t98;

    // 0x180e9124f: lea rcx, [rsi + rdx]
    rcx = t99;

    // 0x180e91253: lea r8, [r9 + rax]
    r8 = v13105;

    // 0x180e91257: add rcx, r8
    rcx = t100;

    // 0x180e9125a: sub rdi, r8
    rdi = t101;

    // 0x180e91261: add rcx, rdi
    rcx = v13241;

    // 0x180e91278: sub r10, rsi
    r10 = t96;

    // 0x180e9127f: add r10, r8
    r10 = v13309;

    // 0x180e91282: sub r10, rdx
    r10 = t102;

    // 0x180e91285: sub r10, r9
    r10 = t103;

    // 0x180e91288: sub r10, rax
    r10 = v13340;

    // 0x180e9128b: sub r10, rdi
    r10 = v13348;

    // 0x180e91293: add r10, rcx
    r10 = v13261;

    // 0x180e912b1: mov r15, qword ptr [rbp - 0xf0]
    r15 = v9817;

    // 0x180e912b8: mov ecx, r15d
    rcx = t104;

    // 0x180e912bb: mov r12, qword ptr [rbp - 0x90]
    r12 = v9776;

    // 0x180e912c2: and ecx, r12d
    rcx = t105;

    // 0x180e912cc: lea rcx, [rdx + rcx*2]
    rcx = t106;

    // 0x180e912d0: lea rdx, [r15 + r12]
    rdx = t107;

    // 0x180e912d4: mov rsi, rdx
    rsi = v13421;

    // 0x180e912d7: sub rdx, rcx
    rdx = t108;

    // 0x180e912da: xor rax, r15
    rax = t109;

    // 0x180e912dd: mov rcx, r12
    rcx = v13400;

    // 0x180e912e0: shr rcx, 0x20
    rcx = t110;

    // 0x180e912e4: mov r13, r15
    r13 = v13395;

    // 0x180e912e7: shr r15, 0x20
    r15 = t111;

    // 0x180e912eb: and r15d, ecx
    r15 = t112;

    // 0x180e912ee: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v9763;

    // 0x180e912f5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11934;

    // 0x180e912f9: sub rbx, rcx
    rbx = v13466;

    // 0x180e912fc: mov r11, qword ptr [rbp - 0x40]
    r11 = v13057;

    // 0x180e91300: mov rdi, r11
    rdi = v13478;

    // 0x180e91303: imul rdi, rbx
    rdi = v13470;

    // 0x180e91307: add rcx, rdi
    rcx = v13482;

    // 0x180e9130a: sub rax, rcx
    rax = t113;

    // 0x180e9130d: imul rax, qword ptr [rbp - 0x28]
    rax = v13494;

    // 0x180e91312: mov r8, r12
    r8 = v13400;

    // 0x180e9131f: and r8, r14
    r8 = t114;

    // 0x180e91322: and rsi, r14
    rsi = t115;

    // 0x180e91325: shr r12, 0x21
    r12 = t116;

    // 0x180e91329: shr r13, 0x21
    r13 = t117;

    // 0x180e91330: adc r13d, r12d
    r13 = t118;

    // 0x180e91333: and rdx, r14
    rdx = t119;

    // 0x180e91336: mov r8, r14
    r8 = v13508;

    // 0x180e9133c: sbb r13d, r15d
    r13 = t120;

    // 0x180e9133f: shl r13, 0x21
    r13 = t121;

    // 0x180e91343: or r13, rdx
    r13 = t122;

    // 0x180e91346: add rcx, rax
    rcx = t123;

    // 0x180e91349: add rax, rdi
    rax = t124;

    // 0x180e9134c: sub rbx, rax
    rbx = t125;

    // 0x180e9134f: mov rax, r13
    rax = v13588;

    // 0x180e91352: sub rax, rcx
    rax = t126;

    // 0x180e91355: mov rsi, rax
    rsi = v13621;

    // 0x180e9135d: sub rbx, rsi
    rbx = v13611;

    // 0x180e91360: sub rax, rsi
    rax = v13621;

    // 0x180e91363: add rsi, rcx
    rsi = v13595;

    // 0x180e9136b: sub rax, rbx
    rax = v13643;

    // 0x180e9136e: add rsi, rbx
    rsi = v13651;

    // 0x180e91376: add rsi, rax
    rsi = v13671;

    // 0x180e91379: mov rax, r11
    rax = v13478;

    // 0x180e9137c: mov rbx, qword ptr [rbp - 0x110]
    rbx = v9936;

    // 0x180e91383: imul rax, rbx
    rax = v13693;

    // 0x180e91395: mov r14, qword ptr [rbp - 0x118]
    r14 = v9917;

    // 0x180e9139f: sub rcx, rax
    rcx = t127;

    // 0x180e913ac: add rdi, rcx
    rdi = t128;

    // 0x180e913af: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9834;

    // 0x180e913ba: mov r15, qword ptr [rbp - 0x28]
    r15 = v12116;

    // 0x180e913be: imul rdi, r15
    rdi = v13728;

    // 0x180e913c2: mov r11, qword ptr [rbp - 0x70]
    r11 = v9690;

    // 0x180e913c6: mov r8, qword ptr [rbp - 0x120]
    r8 = v9889;

    // 0x180e913d1: lea r9, [rax + rdi]
    r9 = t129;

    // 0x180e913d5: add rcx, r9
    rcx = t130;

    // 0x180e913dc: mov r12, qword ptr [rbp - 0x78]
    r12 = v10553;

    // 0x180e913eb: add rdx, r12
    rdx = v13787;

    // 0x180e913ee: mov r11, r8
    r11 = v13755;

    // 0x180e913f1: add r11, rax
    r11 = t131;

    // 0x180e913f4: mov r8, rdx
    r8 = v13802;

    // 0x180e913f7: sub r8, r11
    r8 = t132;

    // 0x180e913fa: mov r11, rbx
    r11 = v13693;

    // 0x180e913fd: sub r11, r9
    r11 = t133;

    // 0x180e91400: mov r9, qword ptr [rbp - 0xe0]
    r9 = v11553;

    // 0x180e9140b: add r9, qword ptr [rbp - 0xe8]
    r9 = v11525;

    // 0x180e91415: sub r9, rax
    r9 = t134;

    // 0x180e91418: sub r8, rdi
    r8 = t135;

    // 0x180e9141b: sub r9, rdi
    r9 = t136;

    // 0x180e9141e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12392;

    // 0x180e91426: add rcx, r8
    rcx = v13761;

    // 0x180e91429: mov rax, r11
    rax = v13832;

    // 0x180e9142c: sub rax, r8
    rax = v13903;

    // 0x180e9142f: sub r9, r8
    r9 = v13881;

    // 0x180e91432: mov r12, qword ptr [rbp - 0x38]
    r12 = v12522;

    // 0x180e9143a: add rcx, rax
    rcx = v13895;

    // 0x180e9143d: sub r9, rax
    r9 = v13913;

    // 0x180e91440: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12706;

    // 0x180e91448: add r9, rcx
    r9 = v13927;

    // 0x180e9144b: mov rax, qword ptr [rbp - 0xb8]
    rax = v12498;

    // 0x180e91459: mov r11, qword ptr [rbp - 0x90]
    r11 = v9776;

    // 0x180e91460: sub r13, r11
    r13 = t137;

    // 0x180e9146a: mov rax, qword ptr [rbp - 0x100]
    rax = v8183;

    // 0x180e91471: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12728;

    // 0x180e91478: mov rcx, qword ptr [rbp - 0x60]
    rcx = v12812;

    // 0x180e9148f: mov r10, rax
    r10 = v13983;

    // 0x180e9149b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12753;

    // 0x180e914a6: imul rcx, r13
    rcx = v13968;

    // 0x180e914aa: mov r8, rcx
    r8 = v14073;

    // 0x180e914ad: mov r9, qword ptr [rbp - 0x18]
    r9 = v9046;

    // 0x180e914ba: mov r14, qword ptr [rbp - 0x88]
    r14 = v11032;

    // 0x180e914c1: mov rsi, r14
    rsi = v14098;

    // 0x180e914c7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9789;

    // 0x180e914ce: mov rax, rdi
    rax = v14109;

    // 0x180e914d1: shr rax, cl
    rax = t138;

    // 0x180e914d4: add r8, r11
    r8 = t139;

    // 0x180e914de: mov r11, r10
    r11 = v14044;

    // 0x180e914e1: sub rax, rsi
    rax = v14113;

    // 0x180e914e4: mov r13, qword ptr [rbp - 0x58]
    r13 = v9887;

    // 0x180e914e8: imul rax, r13
    rax = v14141;

    // 0x180e914ec: add rax, rsi
    rax = v14151;

    // 0x180e914f9: imul rsi, rdi
    rsi = t140;

    // 0x180e914fd: sub rdi, rax
    rdi = t141;

    // 0x180e91500: imul rdi, qword ptr [rbp - 0x40]
    rdi = v14169;

    // 0x180e91505: sub rsi, rax
    rsi = t142;

    // 0x180e91508: sub rsi, rdi
    rsi = t143;

    // 0x180e9150b: mov r8, rsi
    r8 = v14189;

    // 0x180e9150e: imul r8, r15
    r8 = v14197;

    // 0x180e91512: mov rcx, r9
    rcx = v14079;

    // 0x180e9151b: mov r15, qword ptr [rbp - 0x30]
    r15 = v11934;

    // 0x180e91522: sub r15, rax
    r15 = t144;

    // 0x180e91525: sub r15, rdi
    r15 = t145;

    // 0x180e91528: sub r15, r8
    r15 = t146;

    // 0x180e9152f: lea r9, [rax + rdi]
    r9 = t147;

    // 0x180e91533: lea r10, [r8 + r15]
    r10 = v14199;

    // 0x180e91537: add r9, r10
    r9 = t148;

    // 0x180e9153a: sub rsi, r10
    rsi = t149;

    // 0x180e9153d: mov r10, r14
    r10 = v14098;

    // 0x180e91543: sub r10, rax
    r10 = t144;

    // 0x180e91546: sub r10, rdi
    r10 = t150;

    // 0x180e91549: sub r10, r8
    r10 = t151;

    // 0x180e9154c: sub r10, r15
    r10 = v14302;

    // 0x180e91553: add r9, rsi
    r9 = v14261;

    // 0x180e91556: sub r10, rsi
    r10 = v14310;

    // 0x180e9155e: add r10, r9
    r10 = v14322;

    // 0x180e91572: mov rax, qword ptr [rbp - 0x128]
    rax = v10137;

    // 0x180e91581: mov rsi, r13
    rsi = v14149;

    // 0x180e91584: imul rsi, rax
    rsi = v14369;

    // 0x180e9158c: mov rbx, qword ptr [rbp - 0x130]
    rbx = v9860;

    // 0x180e91596: add rbx, rcx
    rbx = v14365;

    // 0x180e915ab: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10515;

    // 0x180e915bd: imul r13, rcx
    r13 = v14430;

    // 0x180e915c1: imul rsi, rcx
    rsi = v14416;

    // 0x180e915d7: mov r14, qword ptr [rbp - 0x108]
    r14 = v11015;

    // 0x180e915de: imul rdi, r14
    rdi = t152;

    // 0x180e915e8: mov r15, qword ptr [rbp - 0x80]
    r15 = v12004;

    // 0x180e915ec: or rcx, r15
    rcx = v14470;

    // 0x180e91605: add r9, rdi
    r9 = v14457;

    // 0x180e91608: imul r14, r8
    r14 = t153;

    // 0x180e9160c: add r14, qword ptr [rbp - 0x138]
    r14 = t154;

    // 0x180e91617: add rcx, r14
    rcx = v14503;

    // 0x180e9161a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v12771;

    // 0x180e91621: imul rcx, rsi
    rcx = v14515;

    // 0x180e91625: add rcx, r9
    rcx = t155;

    // 0x180e91639: imul rcx, rsi
    rcx = v14548;

    // 0x180e9164a: imul rsi, qword ptr [rbp - 0x140]
    rsi = v9804;

    // 0x180e91659: add rbx, qword ptr [rbp - 0x58]
    rbx = v14379;

    // 0x180e9165d: mov r9, qword ptr [rbp - 0x68]
    r9 = v9834;

    // 0x180e91664: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9690;

    // 0x180e91674: mov rsi, rax
    rsi = v14615;

    // 0x180e9167b: add rcx, rsi
    rcx = v14633;

    // 0x180e9167e: sub r9, rsi
    r9 = v14599;

    // 0x180e91681: mov rdi, r9
    rdi = v14645;

    // 0x180e91684: mov rbx, qword ptr [rbp - 0x28]
    rbx = v12116;

    // 0x180e9168c: sub rdx, rsi
    rdx = v14623;

    // 0x180e9168f: sub rdx, rdi
    rdx = v14661;

    // 0x180e91692: mov r12, qword ptr [rbp - 0x20]
    r12 = v12392;

    // 0x180e9169e: add rdi, rsi
    rdi = v14633;

    // 0x180e916a1: sub rax, rdi
    rax = v14615;

    // 0x180e916a4: sub rax, rdx
    rax = v14693;

    // 0x180e916a7: add rcx, r8
    rcx = v14683;

    // 0x180e916aa: sub r9, r8
    r9 = v14645;

    // 0x180e916ad: mov r14, qword ptr [rbp - 0x38]
    r14 = v12522;

    // 0x180e916b5: add rcx, rax
    rcx = v14727;

    // 0x180e916b8: sub r9, rax
    r9 = v14717;

    // 0x180e916bb: mov r10, qword ptr [rbp - 0x10]
    r10 = v12706;

    // 0x180e916c3: add r9, rcx
    r9 = v14731;

    // 0x180e916f3: add rcx, rax
    rcx = v14784;

    // 0x180e916fd: mov r9, r13
    r9 = v14432;

    // 0x180e91711: mov r8, qword ptr [rbp - 0x18]
    r8 = v14436;

    // 0x180e9171c: sub r8, rax
    r8 = v14827;

    // 0x180e9172c: imul rcx, rbx
    rcx = v14851;

    // 0x180e91745: sub r8, rsi
    r8 = v14863;

    // 0x180e91759: sub r8, rdi
    r8 = v14879;

    // 0x180e91763: add rax, r9
    rax = v14817;

    // 0x180e91769: add rax, rsi
    rax = v14929;

    // 0x180e9176c: add rax, rdi
    rax = v14937;

    // 0x180e9177d: add rcx, r8
    rcx = v14961;

    // 0x180e91783: mov r12, r11
    r12 = v14139;

    // 0x180e9178d: pop rbp
    rbp = v9004;

    // 0x1803c35b5: mov rsp, r12
    rsp = v14979;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13998;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13368;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13683;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13949;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8304;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14120;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14342;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8583;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8614;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14529;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14564;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14753;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8794;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v15023;

    // 0x180185aa0: mov rbx, rcx
    rbx = v15021;

    // 0x180185aad: mov rdx, rcx
    rdx = v15021;

    // 0x180185ab0: imul rdx, rax
    rdx = t156;

    // 0x180185ab4: mov r15, rdx
    r15 = v15173;

    // 0x180185ab7: shr r15, 0x20
    r15 = t157;

    // 0x180185abb: mov rcx, rdx
    rcx = v15173;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t158;

    // 0x180185ac2: shr r15, cl
    r15 = t159;

    // 0x180185ac5: xor r15, rdx
    r15 = t160;

    // 0x180185ac8: imul r15, rax
    r15 = t161;

    // 0x180185acc: xor r15, rbx
    r15 = t162;

    // 0x180185ad9: imul rax, r15
    rax = t163;

    // 0x180185ae4: neg rax
    rax = t164;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t165;

    // 0x180185b00: neg rax
    rax = t166;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t167;

    // 0x180185b1c: neg rax
    rax = t168;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t169;

    // 0x180185b38: neg rax
    rax = t170;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t171;

    // 0x180185b57: xor r8, rbx
    r8 = t172;

    // 0x180185b5a: xor r8, rax
    r8 = t173;

    // 0x180185b67: imul rax, r15
    rax = t174;

    // 0x180185b72: sub r9, rax
    r9 = t175;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t176;
    *(uint8_t*)0x7fff001fee4e = t177;
    *(uint8_t*)0x7fff001fee4d = t178;
    *(uint8_t*)0x7fff001fee4c = t179;
    *(uint8_t*)0x7fff001fee4b = t180;
    *(uint8_t*)0x7fff001fee4a = t181;
    *(uint8_t*)0x7fff001fee49 = t182;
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
    *(uint8_t*)0x7fff001fee7f = t183;
    *(uint8_t*)0x7fff001fee7e = t184;
    *(uint8_t*)0x7fff001fee7d = t185;
    *(uint8_t*)0x7fff001fee7c = t186;
    *(uint8_t*)0x7fff001fee7b = t187;
    *(uint8_t*)0x7fff001fee7a = t188;
    *(uint8_t*)0x7fff001fee79 = t189;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t190;
    *(uint8_t*)0x7fff001fee26 = t191;
    *(uint8_t*)0x7fff001fee25 = t192;
    *(uint8_t*)0x7fff001fee24 = t193;
    *(uint8_t*)0x7fff001fee23 = t194;
    *(uint8_t*)0x7fff001fee22 = t195;
    *(uint8_t*)0x7fff001fee21 = t196;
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
    *(uint8_t*)0x7fff001feebf = t197;
    *(uint8_t*)0x7fff001feebe = t198;
    *(uint8_t*)0x7fff001feebd = t199;
    *(uint8_t*)0x7fff001feebc = t200;
    *(uint8_t*)0x7fff001feebb = t201;
    *(uint8_t*)0x7fff001feeba = t202;
    *(uint8_t*)0x7fff001feeb9 = t203;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t204;
    *(uint8_t*)0x7fff001feec6 = t205;
    *(uint8_t*)0x7fff001feec5 = t206;
    *(uint8_t*)0x7fff001feec4 = t207;
    *(uint8_t*)0x7fff001feec3 = t208;
    *(uint8_t*)0x7fff001feec2 = t209;
    *(uint8_t*)0x7fff001feec1 = t210;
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
    *(uint8_t*)0x7fff001feee7 = t211;
    *(uint8_t*)0x7fff001feee6 = t212;
    *(uint8_t*)0x7fff001feee5 = t213;
    *(uint8_t*)0x7fff001feee4 = t214;
    *(uint8_t*)0x7fff001feee3 = t215;
    *(uint8_t*)0x7fff001feee2 = t216;
    *(uint8_t*)0x7fff001feee1 = t217;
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
    *(uint8_t*)0x7fff001feeff = t218;
    *(uint8_t*)0x7fff001feefe = t219;
    *(uint8_t*)0x7fff001feefd = t220;
    *(uint8_t*)0x7fff001feefc = t221;
    *(uint8_t*)0x7fff001feefb = t222;
    *(uint8_t*)0x7fff001feefa = t223;
    *(uint8_t*)0x7fff001feef9 = t224;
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
    *(uint8_t*)0x7fff001fef0f = t225;
    *(uint8_t*)0x7fff001fef0e = t226;
    *(uint8_t*)0x7fff001fef0d = t227;
    *(uint8_t*)0x7fff001fef0c = t228;
    *(uint8_t*)0x7fff001fef0b = t229;
    *(uint8_t*)0x7fff001fef0a = t230;
    *(uint8_t*)0x7fff001fef09 = t231;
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
    *(uint8_t*)0x7fff001fef37 = t232;
    *(uint8_t*)0x7fff001fef36 = t233;
    *(uint8_t*)0x7fff001fef35 = t234;
    *(uint8_t*)0x7fff001fef34 = t235;
    *(uint8_t*)0x7fff001fef33 = t236;
    *(uint8_t*)0x7fff001fef32 = t237;
    *(uint8_t*)0x7fff001fef31 = t238;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t239;
    *(uint8_t*)0x7fff001fef66 = t240;
    *(uint8_t*)0x7fff001fef65 = t241;
    *(uint8_t*)0x7fff001fef64 = t242;
    *(uint8_t*)0x7fff001fef63 = t243;
    *(uint8_t*)0x7fff001fef62 = t244;
    *(uint8_t*)0x7fff001fef61 = t245;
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
    *(uint8_t*)0x7fff001fef7f = t246;
    *(uint8_t*)0x7fff001fef7e = t247;
    *(uint8_t*)0x7fff001fef7d = t248;
    *(uint8_t*)0x7fff001fef7c = t249;
    *(uint8_t*)0x7fff001fef7b = t250;
    *(uint8_t*)0x7fff001fef7a = t251;
    *(uint8_t*)0x7fff001fef79 = t252;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t253;
    *(uint8_t*)0x7fff001fefbe = t254;
    *(uint8_t*)0x7fff001fefbd = t255;
    *(uint8_t*)0x7fff001fefbc = t256;
    *(uint8_t*)0x7fff001fefbb = t257;
    *(uint8_t*)0x7fff001fefba = t258;
    *(uint8_t*)0x7fff001fefb9 = t259;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d6f57: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812ae100: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812ae111: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f9bab2: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f9bae9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe9ee5e07c938d821;

    // 0x180f9bafd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe9ee5e07c938d822;

    // 0x180f9bb04: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2838;

    // 0x180f9bb08: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t260;
    *(uint8_t*)0x7fff001fedb6 = t261;
    *(uint8_t*)0x7fff001fedb5 = t262;
    *(uint8_t*)0x7fff001fedb4 = t263;
    *(uint8_t*)0x7fff001fedb3 = t264;
    *(uint8_t*)0x7fff001fedb2 = t265;
    *(uint8_t*)0x7fff001fedb1 = t266;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x180f9bb14: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t267;
    *(uint8_t*)0x7fff001fee0e = t268;
    *(uint8_t*)0x7fff001fee0d = t269;
    *(uint8_t*)0x7fff001fee0c = t270;
    *(uint8_t*)0x7fff001fee0b = t271;
    *(uint8_t*)0x7fff001fee0a = t272;
    *(uint8_t*)0x7fff001fee09 = t273;
    *(uint64_t*)0x7fff001fee08 = v2864;

    // 0x180f9bb25: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t274;

    // 0x180f9bb29: mov esi, r10d
    *(bytes<0>*)<sym> = t275;

    // 0x180f9bb2c: adc esi, 0
    *(bytes<0>*)<sym> = t276;

    // 0x180f9bb40: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t277;
    *(uint8_t*)0x7fff001fedce = t278;
    *(uint8_t*)0x7fff001fedcd = t279;
    *(uint8_t*)0x7fff001fedcc = t280;
    *(uint8_t*)0x7fff001fedcb = t281;
    *(uint8_t*)0x7fff001fedca = t282;
    *(uint8_t*)0x7fff001fedc9 = t283;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x180f9bb5e: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x7f23878ddd22b554;

    // 0x180f9bb68: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2986;

    // 0x180f9bb86: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3041;

    // 0x180f9bb99: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t284;
    *(uint8_t*)0x7fff001fecee = t285;
    *(uint8_t*)0x7fff001feced = t286;
    *(uint8_t*)0x7fff001fecec = t287;
    *(uint8_t*)0x7fff001feceb = t288;
    *(uint8_t*)0x7fff001fecea = t289;
    *(uint8_t*)0x7fff001fece9 = t290;
    *(uint64_t*)0x7fff001fece8 = v3066;

    // 0x180f9bba5: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3079;

    // 0x180f9bbb1: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t291;
    *(uint8_t*)0x7fff001fece6 = t292;
    *(uint8_t*)0x7fff001fece5 = t293;
    *(uint8_t*)0x7fff001fece4 = t294;
    *(uint8_t*)0x7fff001fece3 = t295;
    *(uint8_t*)0x7fff001fece2 = t296;
    *(uint8_t*)0x7fff001fece1 = t297;
    *(uint64_t*)0x7fff001fece0 = v3092;

    // 0x180f9bbc0: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t298;
    *(uint8_t*)0x7fff001fecde = t299;
    *(uint8_t*)0x7fff001fecdd = t300;
    *(uint8_t*)0x7fff001fecdc = t301;
    *(uint8_t*)0x7fff001fecdb = t302;
    *(uint8_t*)0x7fff001fecda = t303;
    *(uint8_t*)0x7fff001fecd9 = t304;
    *(uint64_t*)0x7fff001fecd8 = v3105;

    // 0x180f9bbcf: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t305;
    *(uint8_t*)0x7fff001fecd6 = t306;
    *(uint8_t*)0x7fff001fecd5 = t307;
    *(uint8_t*)0x7fff001fecd4 = t308;
    *(uint8_t*)0x7fff001fecd3 = t309;
    *(uint8_t*)0x7fff001fecd2 = t310;
    *(uint8_t*)0x7fff001fecd1 = t311;
    *(uint64_t*)0x7fff001fecd0 = v3118;

    // 0x180f9bbde: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3131;

    // 0x180f9bbea: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t312;
    *(uint8_t*)0x7fff001fecc6 = t313;
    *(uint8_t*)0x7fff001fecc5 = t314;
    *(uint8_t*)0x7fff001fecc4 = t315;
    *(uint8_t*)0x7fff001fecc3 = t316;
    *(uint8_t*)0x7fff001fecc2 = t317;
    *(uint8_t*)0x7fff001fecc1 = t318;
    *(uint64_t*)0x7fff001fecc0 = v3144;

    // 0x180f9bbf9: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t319;
    *(uint8_t*)0x7fff001fecbe = t320;
    *(uint8_t*)0x7fff001fecbd = t321;
    *(uint8_t*)0x7fff001fecbc = t322;
    *(uint8_t*)0x7fff001fecbb = t323;
    *(uint8_t*)0x7fff001fecba = t324;
    *(uint8_t*)0x7fff001fecb9 = t325;
    *(uint64_t*)0x7fff001fecb8 = v3157;

    // 0x180f9bc08: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v3170;

    // 0x180f9bc17: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t326;
    *(uint8_t*)0x7fff001fecae = t327;
    *(uint8_t*)0x7fff001fecad = t328;
    *(uint8_t*)0x7fff001fecac = t329;
    *(uint8_t*)0x7fff001fecab = t330;
    *(uint8_t*)0x7fff001fecaa = t331;
    *(uint8_t*)0x7fff001feca9 = t332;
    *(uint64_t*)0x7fff001feca8 = v3183;

    // 0x180f9bc26: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t333;
    *(uint8_t*)0x7fff001fecce = t334;
    *(uint8_t*)0x7fff001feccd = t335;
    *(uint8_t*)0x7fff001feccc = t336;
    *(uint8_t*)0x7fff001feccb = t337;
    *(uint8_t*)0x7fff001fecca = t338;
    *(uint8_t*)0x7fff001fecc9 = t339;
    *(uint64_t*)0x7fff001fecc8 = v3196;

    // 0x180f9bc35: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3209;

    // 0x180f9bc44: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t340;
    *(uint8_t*)0x7fff001fed86 = t341;
    *(uint8_t*)0x7fff001fed85 = t342;
    *(uint8_t*)0x7fff001fed84 = t343;
    *(uint8_t*)0x7fff001fed83 = t344;
    *(uint8_t*)0x7fff001fed82 = t345;
    *(uint8_t*)0x7fff001fed81 = t346;
    *(uint64_t*)0x7fff001fed80 = v3222;

    // 0x180f9bd4c: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v2984;

    // 0x180f9bd77: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3553;

    // 0x180f9bd8f: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3575;

    // 0x180f9bd98: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180f9bd9f: mov dword ptr [rbp - 0x3c], ecx
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x180f9bdb1: cmp edx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9bdb9: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9bdc7: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x180f9bdd6: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9bde4: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9bdfc: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180f9be2f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3887;

    // 0x180f9be42: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3904;

    // 0x180f9be5b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t347;
    *(uint8_t*)0x7fff001fee1e = t348;
    *(uint8_t*)0x7fff001fee1d = t349;
    *(uint8_t*)0x7fff001fee1c = t350;
    *(uint8_t*)0x7fff001fee1b = t351;
    *(uint8_t*)0x7fff001fee1a = t352;
    *(uint8_t*)0x7fff001fee19 = t353;
    *(uint64_t*)0x7fff001fee18 = v3925;

    // 0x180f9be5f: cmp rcx, 0x20
    *(bytes<0>*)<sym> = t354;

    // 0x180f9be67: adc eax, 0
    *(bytes<0>*)<sym> = t355;

    // 0x180f9be6a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t356;
    *(uint8_t*)0x7fff001fedee = t357;
    *(uint8_t*)0x7fff001feded = t358;
    *(uint8_t*)0x7fff001fedec = t359;
    *(uint8_t*)0x7fff001fedeb = t360;
    *(uint8_t*)0x7fff001fedea = t361;
    *(uint8_t*)0x7fff001fede9 = t362;
    *(uint64_t*)0x7fff001fede8 = v3954;

    // 0x180f9be75: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t363;
    *(uint8_t*)0x7fff001fedae = t364;
    *(uint8_t*)0x7fff001fedad = t365;
    *(uint8_t*)0x7fff001fedac = t366;
    *(uint8_t*)0x7fff001fedab = t367;
    *(uint8_t*)0x7fff001fedaa = t368;
    *(uint8_t*)0x7fff001feda9 = t369;
    *(uint64_t*)0x7fff001feda8 = v3980;

    // 0x180f9be9a: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180f9bea1: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9beb7: mov qword ptr [rbp - 0x140], r12
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x180f9bf33: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3812;

    // 0x180f9bfbe: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4446;

    // 0x180f9c038: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v4595;

    // 0x180f9c043: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xff800008;

    // 0x180f9c066: cmp edx, edi
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x180f9c192: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9c19f: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9c1be: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v5117;

    // 0x180f9c1c5: cmp esi, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = 0x1;

    // 0x180f9c1d2: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v5145;

    // 0x180f9c1db: cmp esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9c1e8: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v5181;

    // 0x180f9c20d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5267;

    // 0x180f9c22e: cmp rdx, 0x30
    *(bytes<0>*)<sym> = t370;

    // 0x180f9c236: adc esi, 0
    *(bytes<0>*)<sym> = t371;

    // 0x180f9c2cc: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fed68 = v5481;

    // 0x180f9c324: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v5592;

    // 0x180f9c33b: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v4593;

    // 0x180f9c344: cmp r8, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9c34f: cmp r8, r10
    *(bytes<0>*)<sym> = v5642;

    // 0x180f9c35e: mov qword ptr [rsi + rcx], r12
    *(uint64_t*)0x7fff001fed68 = v5396;

    // 0x180f9c372: or ecx, 3
    *(bytes<0>*)<sym> = t372;

    // 0x180f9c375: neg ecx
    *(bytes<0>*)<sym> = t373;

    // 0x180f9c377: add ecx, esi
    *(bytes<0>*)<sym> = t374;

    // 0x180f9c379: add ecx, 3
    *(bytes<0>*)<sym> = t375;

    // 0x180f9c395: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t376;
    *(uint8_t*)0x7fff001fed5e = t377;
    *(uint8_t*)0x7fff001fed5d = t378;
    *(uint8_t*)0x7fff001fed5c = t379;
    *(uint8_t*)0x7fff001fed5b = t380;
    *(uint8_t*)0x7fff001fed5a = t381;
    *(uint8_t*)0x7fff001fed59 = t382;
    *(uint64_t*)0x7fff001fed58 = v5800;

    // 0x180f9c3eb: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v5900;

    // 0x180f9c481: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v6068;

    // 0x180f9c495: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6088;

    // 0x180f9c4c2: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v6137;

    // 0x180f9c4cc: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6150;

    // 0x180f9c4fb: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6188;

    // 0x180f9c502: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v6205;

    // 0x180f9c519: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v5396;

    // 0x180f9c554: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v6312;

    // 0x180f9c58b: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6376;

    // 0x180f9c687: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v6664;

    // 0x180f9c6d2: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcc984ecf926f99b6;

    // 0x180f9c710: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v6836;

    // 0x180f9c74b: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v6818;

    // 0x180f9c759: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6945;

    // 0x180f9c766: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v6973;

    // 0x180f9c79b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t383;
    *(uint8_t*)0x7fff001fedce = t384;
    *(uint8_t*)0x7fff001fedcd = t385;
    *(uint8_t*)0x7fff001fedcc = t386;
    *(uint8_t*)0x7fff001fedcb = t387;
    *(uint8_t*)0x7fff001fedca = t388;
    *(uint8_t*)0x7fff001fedc9 = t389;
    *(uint64_t*)0x7fff001fedc8 = v7032;

    // 0x180f9c7d0: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180f9c7d7: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180f9c7f8: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9c812: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9c830: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001fed6f = t390;
    *(uint8_t*)0x7fff001fed6e = t391;
    *(uint8_t*)0x7fff001fed6d = t392;
    *(uint8_t*)0x7fff001fed6c = t393;
    *(uint8_t*)0x7fff001fed6b = t394;
    *(uint8_t*)0x7fff001fed6a = t395;
    *(uint8_t*)0x7fff001fed69 = t396;
    *(uint64_t*)0x7fff001fed68 = v7262;

    // 0x180f9c86c: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9c874: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180f9c8a5: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9c929: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7630;

    // 0x180f9c9cd: cmp r8d, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = 0x28;

    // 0x180f9c9f0: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001fed68 = v7909;

    // 0x180f9c9fe: cmp r12d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9cace: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v8185;

    // 0x180f9cad6: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t397;
    *(uint8_t*)0x7fff001fee4e = t398;
    *(uint8_t*)0x7fff001fee4d = t399;
    *(uint8_t*)0x7fff001fee4c = t400;
    *(uint8_t*)0x7fff001fee4b = t401;
    *(uint8_t*)0x7fff001fee4a = t402;
    *(uint8_t*)0x7fff001fee49 = t403;
    *(uint64_t*)0x7fff001fee48 = v8198;

    // 0x180f9cadb: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t404;
    *(uint8_t*)0x7fff001fee7e = t405;
    *(uint8_t*)0x7fff001fee7d = t406;
    *(uint8_t*)0x7fff001fee7c = t407;
    *(uint8_t*)0x7fff001fee7b = t408;
    *(uint8_t*)0x7fff001fee7a = t409;
    *(uint8_t*)0x7fff001fee79 = t410;
    *(uint64_t*)0x7fff001fee78 = v7674;

    // 0x180f9cae0: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t411;
    *(uint8_t*)0x7fff001feebe = t412;
    *(uint8_t*)0x7fff001feebd = t413;
    *(uint8_t*)0x7fff001feebc = t414;
    *(uint8_t*)0x7fff001feebb = t415;
    *(uint8_t*)0x7fff001feeba = t416;
    *(uint8_t*)0x7fff001feeb9 = t417;
    *(uint64_t*)0x7fff001feeb8 = v7870;

    // 0x180f9cae5: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t418;
    *(uint8_t*)0x7fff001feec6 = t419;
    *(uint8_t*)0x7fff001feec5 = t420;
    *(uint8_t*)0x7fff001feec4 = t421;
    *(uint8_t*)0x7fff001feec3 = t422;
    *(uint8_t*)0x7fff001feec2 = t423;
    *(uint8_t*)0x7fff001feec1 = t424;
    *(uint64_t*)0x7fff001feec0 = v8155;

    // 0x180f9cb57: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t425;
    *(uint8_t*)0x7fff001feee6 = t426;
    *(uint8_t*)0x7fff001feee5 = t427;
    *(uint8_t*)0x7fff001feee4 = t428;
    *(uint8_t*)0x7fff001feee3 = t429;
    *(uint8_t*)0x7fff001feee2 = t430;
    *(uint8_t*)0x7fff001feee1 = t431;
    *(uint64_t*)0x7fff001feee0 = v8304;

    // 0x180f9cbd3: mov qword ptr [r12 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t432;
    *(uint8_t*)0x7fff001fef0e = t433;
    *(uint8_t*)0x7fff001fef0d = t434;
    *(uint8_t*)0x7fff001fef0c = t435;
    *(uint8_t*)0x7fff001fef0b = t436;
    *(uint8_t*)0x7fff001fef0a = t437;
    *(uint8_t*)0x7fff001fef09 = t438;
    *(uint64_t*)0x7fff001fef08 = v8548;

    // 0x180f9cbfe: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t439;
    *(uint8_t*)0x7fff001fef36 = t440;
    *(uint8_t*)0x7fff001fef35 = t441;
    *(uint8_t*)0x7fff001fef34 = t442;
    *(uint8_t*)0x7fff001fef33 = t443;
    *(uint8_t*)0x7fff001fef32 = t444;
    *(uint8_t*)0x7fff001fef31 = t445;
    *(uint64_t*)0x7fff001fef30 = v8583;

    // 0x180f9cc29: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8614;

    // 0x180f9cc49: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t446;
    *(uint8_t*)0x7fff001fef66 = t447;
    *(uint8_t*)0x7fff001fef65 = t448;
    *(uint8_t*)0x7fff001fef64 = t449;
    *(uint8_t*)0x7fff001fef63 = t450;
    *(uint8_t*)0x7fff001fef62 = t451;
    *(uint8_t*)0x7fff001fef61 = t452;
    *(uint64_t*)0x7fff001fef60 = v8645;

    // 0x180f9cc51: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t453;
    *(uint8_t*)0x7fff001fef7e = t454;
    *(uint8_t*)0x7fff001fef7d = t455;
    *(uint8_t*)0x7fff001fef7c = t456;
    *(uint8_t*)0x7fff001fef7b = t457;
    *(uint8_t*)0x7fff001fef7a = t458;
    *(uint8_t*)0x7fff001fef79 = t459;
    *(uint64_t*)0x7fff001fef78 = v8438;

    // 0x180f9cca2: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v8759;

    // 0x180f9cccd: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t460;
    *(uint8_t*)0x7fff001fefbe = t461;
    *(uint8_t*)0x7fff001fefbd = t462;
    *(uint8_t*)0x7fff001fefbc = t463;
    *(uint8_t*)0x7fff001fefbb = t464;
    *(uint8_t*)0x7fff001fefba = t465;
    *(uint8_t*)0x7fff001fefb9 = t466;
    *(uint64_t*)0x7fff001fefb8 = v8794;

    // 0x180f9cd2b: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8863;

    // 0x180e90566: push rbp
    *(uint8_t*)0x7fff001fee37 = t467;
    *(uint8_t*)0x7fff001fee36 = t468;
    *(uint8_t*)0x7fff001fee35 = t469;
    *(uint8_t*)0x7fff001fee34 = t470;
    *(uint8_t*)0x7fff001fee33 = t471;
    *(uint8_t*)0x7fff001fee32 = t472;
    *(uint8_t*)0x7fff001fee31 = t473;
    *(uint64_t*)0x7fff001fee30 = v9004;

    // 0x180e90579: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v9031;

    // 0x180e9058d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9046;

    // 0x180e905a8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x39e48a78cf2a3437;

    // 0x180e905ab: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180e905bb: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x39e48a78cf2a3438;

    // 0x180e905c2: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v9099;

    // 0x180e90610: cmp r11, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180e9071d: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e90734: cmp r8, rdi
    *(bytes<0>*)<sym> = v9547;

    // 0x180e90761: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xda;

    // 0x180e90777: cmp rax, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e90791: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x49;
    *(uint8_t*)0x7fff001fed96 = 0xc4;
    *(uint8_t*)0x7fff001fed95 = 0xf0;
    *(uint8_t*)0x7fff001fed94 = 0xb2;
    *(uint8_t*)0x7fff001fed93 = 0x8c;
    *(uint8_t*)0x7fff001fed92 = 0xe2;
    *(uint8_t*)0x7fff001fed91 = 0xe1;
    *(uint64_t*)0x7fff001fed90 = v9711;

    // 0x180e9079d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t474;
    *(uint8_t*)0x7fff001fedd6 = t475;
    *(uint8_t*)0x7fff001fedd5 = t476;
    *(uint8_t*)0x7fff001fedd4 = t477;
    *(uint8_t*)0x7fff001fedd3 = t478;
    *(uint8_t*)0x7fff001fedd2 = t479;
    *(uint8_t*)0x7fff001fedd1 = t480;
    *(uint64_t*)0x7fff001fedd0 = v9724;

    // 0x180e907a6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t481;
    *(uint8_t*)0x7fff001fedf6 = t482;
    *(uint8_t*)0x7fff001fedf5 = t483;
    *(uint8_t*)0x7fff001fedf4 = t484;
    *(uint8_t*)0x7fff001fedf3 = t485;
    *(uint8_t*)0x7fff001fedf2 = t486;
    *(uint8_t*)0x7fff001fedf1 = t487;
    *(uint64_t*)0x7fff001fedf0 = v9737;

    // 0x180e907af: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v9750;

    // 0x180e907bb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t488;
    *(uint8_t*)0x7fff001fed3e = t489;
    *(uint8_t*)0x7fff001fed3d = t490;
    *(uint8_t*)0x7fff001fed3c = t491;
    *(uint8_t*)0x7fff001fed3b = t492;
    *(uint8_t*)0x7fff001fed3a = t493;
    *(uint8_t*)0x7fff001fed39 = t494;
    *(uint64_t*)0x7fff001fed38 = v9763;

    // 0x180e907ca: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t495;
    *(uint8_t*)0x7fff001feda6 = t496;
    *(uint8_t*)0x7fff001feda5 = t497;
    *(uint8_t*)0x7fff001feda4 = t498;
    *(uint8_t*)0x7fff001feda3 = t499;
    *(uint8_t*)0x7fff001feda2 = t500;
    *(uint8_t*)0x7fff001feda1 = t501;
    *(uint64_t*)0x7fff001feda0 = v9776;

    // 0x180e907e1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t502;
    *(uint8_t*)0x7fff001fecfe = t503;
    *(uint8_t*)0x7fff001fecfd = t504;
    *(uint8_t*)0x7fff001fecfc = t505;
    *(uint8_t*)0x7fff001fecfb = t506;
    *(uint8_t*)0x7fff001fecfa = t507;
    *(uint8_t*)0x7fff001fecf9 = t508;
    *(uint64_t*)0x7fff001fecf8 = v9791;

    // 0x180e907f0: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t509;
    *(uint8_t*)0x7fff001fecf6 = t510;
    *(uint8_t*)0x7fff001fecf5 = t511;
    *(uint8_t*)0x7fff001fecf4 = t512;
    *(uint8_t*)0x7fff001fecf3 = t513;
    *(uint8_t*)0x7fff001fecf2 = t514;
    *(uint8_t*)0x7fff001fecf1 = t515;
    *(uint64_t*)0x7fff001fecf0 = v9804;

    // 0x180e907ff: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t516;
    *(uint8_t*)0x7fff001fed46 = t517;
    *(uint8_t*)0x7fff001fed45 = t518;
    *(uint8_t*)0x7fff001fed44 = t519;
    *(uint8_t*)0x7fff001fed43 = t520;
    *(uint8_t*)0x7fff001fed42 = t521;
    *(uint8_t*)0x7fff001fed41 = t522;
    *(uint64_t*)0x7fff001fed40 = v9817;

    // 0x180e9081c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9834;

    // 0x180e90820: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9690;

    // 0x180e9082a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0xff;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v9860;

    // 0x180e9083b: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0xff;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v9889;

    // 0x180e90845: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9887;

    // 0x180e9084c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v9917;

    // 0x180e90856: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t523;
    *(uint8_t*)0x7fff001fed26 = t524;
    *(uint8_t*)0x7fff001fed25 = t525;
    *(uint8_t*)0x7fff001fed24 = t526;
    *(uint8_t*)0x7fff001fed23 = t527;
    *(uint8_t*)0x7fff001fed22 = t528;
    *(uint8_t*)0x7fff001fed21 = t529;
    *(uint64_t*)0x7fff001fed20 = v9936;

    // 0x180e9086f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t530;
    *(uint8_t*)0x7fff001fed9e = t531;
    *(uint8_t*)0x7fff001fed9d = t532;
    *(uint8_t*)0x7fff001fed9c = t533;
    *(uint8_t*)0x7fff001fed9b = t534;
    *(uint8_t*)0x7fff001fed9a = t535;
    *(uint8_t*)0x7fff001fed99 = t536;
    *(uint64_t*)0x7fff001fed98 = v9789;

    // 0x180e90890: cmp rcx, rax
    *(bytes<0>*)<sym> = t537;

    // 0x180e90893: adc r8d, -1
    *(bytes<0>*)<sym> = t538;

    // 0x180e908ae: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t539;
    *(uint8_t*)0x7fff001fee06 = t540;
    *(uint8_t*)0x7fff001fee05 = t541;
    *(uint8_t*)0x7fff001fee04 = t542;
    *(uint8_t*)0x7fff001fee03 = t543;
    *(uint8_t*)0x7fff001fee02 = t544;
    *(uint8_t*)0x7fff001fee01 = t545;
    *(uint64_t*)0x7fff001fee00 = v10052;

    // 0x180e908bd: cmp rax, r11
    *(bytes<0>*)<sym> = v10081;

    // 0x180e90943: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10137;

    // 0x180e90958: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v8183;

    // 0x180e90a0b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10515;

    // 0x180e90a2a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10553;

    // 0x180e90a3e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v10577;

    // 0x180e90a52: cmp rax, rdx
    *(bytes<0>*)<sym> = v10605;

    // 0x180e90b79: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v10981;

    // 0x180e90b84: mov eax, dword ptr [r10 + rbx]
    *(bytes<0>*)<sym> = t546;

    // 0x180e90b88: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t547;
    *(uint8_t*)0x7fff001fed2e = t548;
    *(uint8_t*)0x7fff001fed2d = t549;
    *(uint8_t*)0x7fff001fed2c = t550;
    *(uint8_t*)0x7fff001fed2b = t291;
    *(uint8_t*)0x7fff001fed2a = t292;
    *(uint8_t*)0x7fff001fed29 = t293;
    *(uint64_t*)0x7fff001fed28 = v11015;

    // 0x180e90b98: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11032;

    // 0x180e90bf2: cmp ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e90d0e: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180e90d1c: cmp r10, rdx
    *(bytes<0>*)<sym> = v11463;

    // 0x180e90d31: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11525;

    // 0x180e90d38: cmp rdx, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v11525;

    // 0x180e90d42: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11553;

    // 0x180e90ea6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeb9119feabc676cb;

    // 0x180e90eb6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12004;

    // 0x180e90f1b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12116;

    // 0x180e90fae: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x9b;
    *(uint8_t*)0x7fff001fed76 = 0x3c;
    *(uint8_t*)0x7fff001fed75 = 0x96;
    *(uint8_t*)0x7fff001fed74 = 0x2d;
    *(uint8_t*)0x7fff001fed73 = 0x9f;
    *(uint8_t*)0x7fff001fed72 = 0xf1;
    *(uint8_t*)0x7fff001fed71 = 0x51;
    *(uint64_t*)0x7fff001fed70 = v12287;

    // 0x180e90ff1: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x15;
    *(uint8_t*)0x7fff001fed6e = 0x9b;
    *(uint8_t*)0x7fff001fed6d = 0xde;
    *(uint8_t*)0x7fff001fed6c = 0x26;
    *(uint8_t*)0x7fff001fed6b = 0x2c;
    *(uint8_t*)0x7fff001fed6a = 0x3;
    *(uint8_t*)0x7fff001fed69 = 0xa;
    *(uint64_t*)0x7fff001fed68 = v12365;

    // 0x180e91002: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12392;

    // 0x180e91021: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11934;

    // 0x180e91057: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x3b;
    *(uint8_t*)0x7fff001fed7e = 0xa7;
    *(uint8_t*)0x7fff001fed7d = 0xe9;
    *(uint8_t*)0x7fff001fed7c = 0xef;
    *(uint8_t*)0x7fff001fed7b = 0xe4;
    *(uint8_t*)0x7fff001fed7a = 0x40;
    *(uint8_t*)0x7fff001fed79 = 0x14;
    *(uint64_t*)0x7fff001fed78 = v12498;

    // 0x180e9109b: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0xe6;
    *(uint8_t*)0x7fff001fed5e = 0x92;
    *(uint8_t*)0x7fff001fed5d = 0x17;
    *(uint8_t*)0x7fff001fed5c = 0x6;
    *(uint8_t*)0x7fff001fed5b = 0xfa;
    *(uint8_t*)0x7fff001fed5a = 0xa9;
    *(uint8_t*)0x7fff001fed59 = 0x44;
    *(uint64_t*)0x7fff001fed58 = v12578;

    // 0x180e910ef: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12706;

    // 0x180e910fa: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x2e;
    *(uint8_t*)0x7fff001fedee = 0x13;
    *(uint8_t*)0x7fff001feded = 0x1d;
    *(uint8_t*)0x7fff001fedec = 0xbb;
    *(uint8_t*)0x7fff001fedeb = 0xed;
    *(uint8_t*)0x7fff001fedea = 0xaa;
    *(uint8_t*)0x7fff001fede9 = 0x85;
    *(uint64_t*)0x7fff001fede8 = v12728;

    // 0x180e9110b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12753;

    // 0x180e91115: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12771;

    // 0x180e9111c: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12522;

    // 0x180e91139: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t551;
    *(uint8_t*)0x7fff001fedd6 = t552;
    *(uint8_t*)0x7fff001fedd5 = t553;
    *(uint8_t*)0x7fff001fedd4 = t554;
    *(uint8_t*)0x7fff001fedd3 = t555;
    *(uint8_t*)0x7fff001fedd2 = t556;
    *(uint8_t*)0x7fff001fedd1 = t557;
    *(uint64_t*)0x7fff001fedd0 = v12812;

    // 0x180e91150: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e9116a: cmp rbx, r10
    *(bytes<0>*)<sym> = v12835;

    // 0x180e91187: mov ecx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t558;

    // 0x180e911a5: cmp rcx, r8
    *(bytes<0>*)<sym> = t559;

    // 0x180e911ac: cmp rcx, rsi
    *(bytes<0>*)<sym> = t560;

    // 0x180e911af: sbb edi, 0
    *(bytes<0>*)<sym> = t561;

    // 0x180e911ef: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13057;

    // 0x180e91222: cmp r11, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180e91235: cmp r8, rax
    *(bytes<0>*)<sym> = v13120;

    // 0x180e91267: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180e91271: cmp rbx, r10
    *(bytes<0>*)<sym> = v12835;

    // 0x180e912b8: mov ecx, r15d
    *(bytes<0>*)<sym> = t562;

    // 0x180e912c2: and ecx, r12d
    *(bytes<0>*)<sym> = t563;

    // 0x180e912eb: and r15d, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x180e9132d: cmp rsi, r8
    *(bytes<0>*)<sym> = t565;

    // 0x180e91330: adc r13d, r12d
    *(bytes<0>*)<sym> = t566;

    // 0x180e91339: cmp rsi, rdx
    *(bytes<0>*)<sym> = t567;

    // 0x180e9133c: sbb r13d, r15d
    *(bytes<0>*)<sym> = t568;

    // 0x180e913d8: cmp rdx, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e91475: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0x2e;
    *(uint8_t*)0x7fff001fee46 = 0x13;
    *(uint8_t*)0x7fff001fee45 = 0x1d;
    *(uint8_t*)0x7fff001fee44 = 0xbb;
    *(uint8_t*)0x7fff001fee43 = 0xed;
    *(uint8_t*)0x7fff001fee42 = 0xaa;
    *(uint8_t*)0x7fff001fee41 = 0x85;
    *(uint64_t*)0x7fff001fee40 = v13985;

    // 0x180e9147c: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t569;
    *(uint8_t*)0x7fff001fee4e = t570;
    *(uint8_t*)0x7fff001fee4d = t571;
    *(uint8_t*)0x7fff001fee4c = t572;
    *(uint8_t*)0x7fff001fee4b = t573;
    *(uint8_t*)0x7fff001fee4a = t574;
    *(uint8_t*)0x7fff001fee49 = t575;
    *(uint64_t*)0x7fff001fee48 = v13998;

    // 0x180e91480: mov qword ptr [rax + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t576;
    *(uint8_t*)0x7fff001fee7e = t577;
    *(uint8_t*)0x7fff001fee7d = t578;
    *(uint8_t*)0x7fff001fee7c = t579;
    *(uint8_t*)0x7fff001fee7b = t580;
    *(uint8_t*)0x7fff001fee7a = t581;
    *(uint8_t*)0x7fff001fee79 = t582;
    *(uint64_t*)0x7fff001fee78 = v13368;

    // 0x180e91484: mov qword ptr [rax + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t583;
    *(uint8_t*)0x7fff001feebe = t584;
    *(uint8_t*)0x7fff001feebd = t585;
    *(uint8_t*)0x7fff001feebc = t586;
    *(uint8_t*)0x7fff001feebb = t587;
    *(uint8_t*)0x7fff001feeba = t588;
    *(uint8_t*)0x7fff001feeb9 = t589;
    *(uint64_t*)0x7fff001feeb8 = v13683;

    // 0x180e91488: mov qword ptr [rax + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t590;
    *(uint8_t*)0x7fff001feec6 = t591;
    *(uint8_t*)0x7fff001feec5 = t592;
    *(uint8_t*)0x7fff001feec4 = t593;
    *(uint8_t*)0x7fff001feec3 = t594;
    *(uint8_t*)0x7fff001feec2 = t595;
    *(uint8_t*)0x7fff001feec1 = t596;
    *(uint64_t*)0x7fff001feec0 = v13949;

    // 0x180e914d7: mov qword ptr [r10 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t597;
    *(uint8_t*)0x7fff001feefe = t598;
    *(uint8_t*)0x7fff001feefd = t599;
    *(uint8_t*)0x7fff001feefc = t600;
    *(uint8_t*)0x7fff001feefb = t601;
    *(uint8_t*)0x7fff001feefa = t602;
    *(uint8_t*)0x7fff001feef9 = t603;
    *(uint64_t*)0x7fff001feef8 = v14120;

    // 0x180e91561: mov qword ptr [r11 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t604;
    *(uint8_t*)0x7fff001fef0e = t605;
    *(uint8_t*)0x7fff001fef0d = t606;
    *(uint8_t*)0x7fff001fef0c = t607;
    *(uint8_t*)0x7fff001fef0b = t608;
    *(uint8_t*)0x7fff001fef0a = t609;
    *(uint8_t*)0x7fff001fef09 = t610;
    *(uint64_t*)0x7fff001fef08 = v14342;

    // 0x180e91588: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v14379;

    // 0x180e915c5: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0xfc;
    *(uint8_t*)0x7fff001fee1e = 0x2c;
    *(uint8_t*)0x7fff001fee1d = 0x76;
    *(uint8_t*)0x7fff001fee1c = 0x15;
    *(uint8_t*)0x7fff001fee1b = 0x82;
    *(uint8_t*)0x7fff001fee1a = 0xed;
    *(uint8_t*)0x7fff001fee19 = 0xe0;
    *(uint64_t*)0x7fff001fee18 = v14436;

    // 0x180e91628: mov qword ptr [r11 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t611;
    *(uint8_t*)0x7fff001fef66 = t612;
    *(uint8_t*)0x7fff001fef65 = t613;
    *(uint8_t*)0x7fff001fef64 = t614;
    *(uint8_t*)0x7fff001fef63 = t615;
    *(uint8_t*)0x7fff001fef62 = t616;
    *(uint8_t*)0x7fff001fef61 = t617;
    *(uint64_t*)0x7fff001fef60 = v14529;

    // 0x180e91652: mov qword ptr [r11 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t618;
    *(uint8_t*)0x7fff001fef7e = t619;
    *(uint8_t*)0x7fff001fef7d = t620;
    *(uint8_t*)0x7fff001fef7c = t621;
    *(uint8_t*)0x7fff001fef7b = t622;
    *(uint8_t*)0x7fff001fef7a = t623;
    *(uint8_t*)0x7fff001fef79 = t624;
    *(uint64_t*)0x7fff001fef78 = v14564;

    // 0x180e916c6: mov qword ptr [r11 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14753;

    // 0x180e916f6: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14796;

    // 0x1803c35b8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x1803c35bd;

    // 0x1803c35c5: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x1803c35ca;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t625;
    *(uint8_t*)0x7fff001feff6 = t626;
    *(uint8_t*)0x7fff001feff5 = t627;
    *(uint8_t*)0x7fff001feff4 = t628;
    *(uint8_t*)0x7fff001feff3 = t629;
    *(uint8_t*)0x7fff001feff2 = t630;
    *(uint8_t*)0x7fff001feff1 = t631;
    *(uint64_t*)0x7fff001feff0 = v15029;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t632;
    *(uint8_t*)0x7fff001fefee = t633;
    *(uint8_t*)0x7fff001fefed = t634;
    *(uint8_t*)0x7fff001fefec = t635;
    *(uint8_t*)0x7fff001fefeb = t636;
    *(uint8_t*)0x7fff001fefea = t637;
    *(uint8_t*)0x7fff001fefe9 = t638;
    *(uint64_t*)0x7fff001fefe8 = v15033;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v15043;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t639;
    *(uint8_t*)0x7fff001fefde = t640;
    *(uint8_t*)0x7fff001fefdd = t641;
    *(uint8_t*)0x7fff001fefdc = t642;
    *(uint8_t*)0x7fff001fefdb = t643;
    *(uint8_t*)0x7fff001fefda = t644;
    *(uint8_t*)0x7fff001fefd9 = t645;
    *(uint64_t*)0x7fff001fefd8 = v15049;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t646;
    *(uint8_t*)0x7fff001fefd6 = t647;
    *(uint8_t*)0x7fff001fefd5 = t648;
    *(uint8_t*)0x7fff001fefd4 = t649;
    *(uint8_t*)0x7fff001fefd3 = t650;
    *(uint8_t*)0x7fff001fefd2 = t651;
    *(uint8_t*)0x7fff001fefd1 = t652;
    *(uint64_t*)0x7fff001fefd0 = v15007;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t653;
    *(uint8_t*)0x7fff001fefce = t654;
    *(uint8_t*)0x7fff001fefcd = t655;
    *(uint8_t*)0x7fff001fefcc = t656;
    *(uint8_t*)0x7fff001fefcb = t657;
    *(uint8_t*)0x7fff001fefca = t658;
    *(uint8_t*)0x7fff001fefc9 = t659;
    *(uint64_t*)0x7fff001fefc8 = v15041;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xd9594a7e96599ef7: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t660;
    *(uint8_t*)0xeec33eb11e2423e3 = t660;

    // 0xd9594a7e96599ef9: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t661;
    *(uint8_t*)0xeec33eb11e2423e3 = t661;

    // 0xd9594a7e96599efb: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t662;
    *(uint8_t*)0xeec33eb11e2423e3 = t662;

    // 0xd9594a7e96599efd: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t663;
    *(uint8_t*)0xeec33eb11e2423e3 = t663;

    // 0xd9594a7e96599eff: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t664;
    *(uint8_t*)0xeec33eb11e2423e3 = t664;

    // 0xd9594a7e96599f01: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t665;
    *(uint8_t*)0xeec33eb11e2423e3 = t665;

    // 0xd9594a7e96599f03: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t666;
    *(uint8_t*)0xeec33eb11e2423e3 = t666;

    // 0xd9594a7e96599f05: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t667;
    *(uint8_t*)0xeec33eb11e2423e3 = t667;

    // 0xd9594a7e96599f07: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t668;
    *(uint8_t*)0xeec33eb11e2423e3 = t668;

    // 0xd9594a7e96599f09: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t669;
    *(uint8_t*)0xeec33eb11e2423e3 = t669;

    // 0xd9594a7e96599f0b: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t670;
    *(uint8_t*)0xeec33eb11e2423e3 = t670;

    // 0xd9594a7e96599f0d: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t671;
    *(uint8_t*)0xeec33eb11e2423e3 = t671;

    // 0xd9594a7e96599f0f: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t672;
    *(uint8_t*)0xeec33eb11e2423e3 = t672;

    // 0xd9594a7e96599f11: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t673;
    *(uint8_t*)0xeec33eb11e2423e3 = t673;

    // 0xd9594a7e96599f13: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t674;
    *(uint8_t*)0xeec33eb11e2423e3 = t674;

    // 0xd9594a7e96599f15: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t675;
    *(uint8_t*)0xeec33eb11e2423e3 = t675;

    // 0xd9594a7e96599f17: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t676;
    *(uint8_t*)0xeec33eb11e2423e3 = t676;

    // 0xd9594a7e96599f19: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t677;
    *(uint8_t*)0xeec33eb11e2423e3 = t677;

    // 0xd9594a7e96599f1b: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t678;
    *(uint8_t*)0xeec33eb11e2423e3 = t678;

    // 0xd9594a7e96599f1d: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t679;
    *(uint8_t*)0xeec33eb11e2423e3 = t679;

    // 0xd9594a7e96599f1f: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t680;
    *(uint8_t*)0xeec33eb11e2423e3 = t680;

    // 0xd9594a7e96599f21: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t681;
    *(uint8_t*)0xeec33eb11e2423e3 = t681;

    // 0xd9594a7e96599f23: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t682;
    *(uint8_t*)0xeec33eb11e2423e3 = t682;

    // 0xd9594a7e96599f25: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t683;
    *(uint8_t*)0xeec33eb11e2423e3 = t683;

    // 0xd9594a7e96599f27: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t684;
    *(uint8_t*)0xeec33eb11e2423e3 = t684;

    // 0xd9594a7e96599f29: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t685;
    *(uint8_t*)0xeec33eb11e2423e3 = t685;

    // 0xd9594a7e96599f2b: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t686;
    *(uint8_t*)0xeec33eb11e2423e3 = t686;

    // 0xd9594a7e96599f2d: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t687;
    *(uint8_t*)0xeec33eb11e2423e3 = t687;

    // 0xd9594a7e96599f2f: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t688;
    *(uint8_t*)0xeec33eb11e2423e3 = t688;

    // 0xd9594a7e96599f31: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t689;
    *(uint8_t*)0xeec33eb11e2423e3 = t689;

    // 0xd9594a7e96599f33: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t690;
    *(uint8_t*)0xeec33eb11e2423e3 = t690;

    // 0xd9594a7e96599f35: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t691;
    *(uint8_t*)0xeec33eb11e2423e3 = t691;

    // 0xd9594a7e96599f37: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t692;
    *(uint8_t*)0xeec33eb11e2423e3 = t692;

    // 0xd9594a7e96599f39: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t693;
    *(uint8_t*)0xeec33eb11e2423e3 = t693;

    // 0xd9594a7e96599f3b: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t694;
    *(uint8_t*)0xeec33eb11e2423e3 = t694;

    // 0xd9594a7e96599f3d: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t695;
    *(uint8_t*)0xeec33eb11e2423e3 = t695;

    // 0xd9594a7e96599f3f: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t696;
    *(uint8_t*)0xeec33eb11e2423e3 = t696;

    // 0xd9594a7e96599f41: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t697;
    *(uint8_t*)0xeec33eb11e2423e3 = t697;

    // 0xd9594a7e96599f43: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t698;
    *(uint8_t*)0xeec33eb11e2423e3 = t698;

    // 0xd9594a7e96599f45: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t699;
    *(uint8_t*)0xeec33eb11e2423e3 = t699;

    // 0xd9594a7e96599f47: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t700;
    *(uint8_t*)0xeec33eb11e2423e3 = t700;
```
