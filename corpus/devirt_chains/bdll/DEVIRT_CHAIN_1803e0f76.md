# Devirtualized pseudocode — chain bdll_1803e0f76

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e0f76` |
| seed | `0x230c94461c358004` |
| insns_emulated | `4000` |
| expected_insns | `1402` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x181230a2d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3590 |
| raw mem_writes | 2886 |
| stmts after lifting | 6476 |
| constant-only writes before fold | 4516 |
| constant-only writes after fold  | 4516 |
| byte-stores coalesced | 298 |
| stmts killed by DCE | 3700 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x3c0acad08f7ea14f
   rcx = 0xb35d63acd0ef59dd
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x7fff001fee40
   rsp = 0x7fff001fecd8
   rip = 0x181230a30
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2888)
    t2 = (v2890 + v2870)
    t3 = (v2906 + v2898)
    t4 = (v3228 ^ v2935)
    t5 = -(v8580)
    t6 = (v8843 - v8598)
    t7 = (v8861 + v8598)
    t8 = (v8833 + v8865)
    t9 = -(v8865)
   t10 = (v8911 + v8873)
   t11 = concat(extract<63:8>(v8915), 0x0)
   t12 = (v8982 - v8980)
   t13 = (v9010 + v8980)
   t14 = (v9129 - v9145)
   t15 = (v9183 - v9145)
   t16 = (v9207 - v9217)
   t17 = (v9229 + v9217)
   t18 = (v9145 + v9233)
   t19 = -(v9233)
   t20 = (v9271 + v9255)
   t21 = -(v9320)
   t22 = (v9343 - v9330)
   t23 = (v9359 + v9330)
   t24 = (v9320 + v9363)
   t25 = -(v9363)
   t26 = (v9387 + v9371)
   t27 = (v10335 ^ v10941)
   t28 = -(v16157)
   t29 = (v16147 - v16647)
   t30 = (v16714 - v16716)
   t31 = (v16734 - v16716)
   t32 = (v16716 + v16730)
   t33 = (v16736 - v16730)
   t34 = (v16718 - v16730)
   t35 = (v16914 - v16892)
   t36 = (v17112 - v16928)
   t37 = -(v16928)
   t38 = (v16926 - v17148)
   t39 = (v17148 + v16892)
   t40 = -(v17304)
   t41 = (v17397 - v17389)
   t42 = (v17591 * v17593)
   t43 = (v21002 ^ v20998)
   t44 = (v21004 * v20998)
   t45 = (v21015 >> 0x3c)
   t46 = (v21024 >> 0x20)
   t47 = (v21026 >> (zext<64>(extract<7:0>(v21017)) & 0x3f))
   t48 = (v21033 ^ v21011)
   t49 = (v21062 * v20998)
   t50 = (v21075 ^ v21073)
   t51 = (v21077 * v21073)
   t52 = (v21088 >> 0x3c)
   t53 = (v21097 >> 0x20)
   t54 = (v21099 >> (zext<64>(extract<7:0>(v21090)) & 0x3f))
   t55 = (v21106 ^ v21084)
   t56 = (v21113 * v21073)
   t57 = (v21069 ^ v21120)
   t58 = (v21133 ^ v21131)
   t59 = (v21135 * v21131)
   t60 = (v21146 >> 0x3c)
   t61 = (v21155 >> 0x20)
   t62 = (v21157 >> (zext<64>(extract<7:0>(v21148)) & 0x3f))
   t63 = (v21171 ^ v21124)
   t64 = (v21164 ^ v21142)
   t65 = (v21180 * v21131)
   t66 = (v21187 ^ v21120)
   t67 = (v21198 ^ v21191)
   t68 = (v21200 | v21173)
   t69 = concat(0x0, ((v21233 == 1) ? 0x1 : 0x0))
   t70 = (v21241 ^ v21237)
   t71 = (v21243 * v21237)
   t72 = (v21254 >> 0x3c)
   t73 = (v21263 >> 0x20)
   t74 = (v21265 >> (zext<64>(extract<7:0>(v21256)) & 0x3f))
   t75 = (v21272 ^ v21250)
   t76 = (v21279 * v21237)
   t77 = (v21286 ^ v21120)
   t78 = (v21297 ^ v21290)
   t79 = concat(0x0, ((v21304 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v21310)
   t81 = (v21333 ^ v21331)
   t82 = (v21335 * v21331)
   t83 = (v21346 >> 0x3c)
   t84 = (v21355 >> 0x20)
   t85 = (v21357 >> (zext<64>(extract<7:0>(v21348)) & 0x3f))
   t86 = (v21364 ^ v21342)
   t87 = (v21371 * v21331)
   t88 = (v21378 ^ v21120)
   t89 = (v21397 + v21389)
   t90 = (v21399 * v21318)
   t91 = (v21632 - v21411)
   t92 = (v21807 - v21411)
   t93 = (v21814 - v21642)
   t94 = (v21830 + v21822)
   t95 = (v21642 + v21411)
   t96 = (v21630 - v21854)
   t97 = (v21890 + v21854)
   t98 = (v21915 - v21907)
   t99 = (v21907 + v18423)
  t100 = (v21933 + v21925)
  t101 = (v21935 + v21945)
  t102 = (v21299 | v21228)
  t103 = concat(0x0, ((v22005 == 0) ? 0x1 : 0x0))
  t104 = (v22322 - v22314)
  t105 = (v22346 * v21311)
  t106 = -(v22386)
  t107 = (v22324 - v22410)
  t108 = (v22412 - v22406)
  t109 = (v22314 + v22410)
  t110 = (v22550 - v22406)
  t111 = (v22558 + v22406)
  t112 = (v22590 - v22608)
  t113 = (v22598 + v22608)
  t114 = (v22620 + v22630)
  t115 = (v22655 & v22657)
  t116 = (v22659 + v22659)
  t117 = (v22674 + v22657)
  t118 = (v22676 - v22666)
  t119 = (v22694 & v22163)
  t120 = (v22684 & v22163)
  t121 = (v22712 >> 0x28)
  t122 = (v22721 >> 0x27)
  t123 = zext<?>(v22730)
  t124 = zext<?>(v22746)
  t125 = (v22686 & v22163)
  t126 = zext<?>(v22770)
  t127 = zext<?>(v22779)
  t128 = (v22780 << 0x28)
  t129 = (v22755 - v22795)
  t130 = (v22797 + v22788)
  t131 = (v22852 | v22854)
  t132 = (v22805 * v22856)
  t133 = (v22657 ^ v22844)
  t134 = (v22878 - v22795)
  t135 = (v22887 - v22874)
  t136 = (v22874 + v22907)
  t137 = (v22895 - v22907)
  t138 = (v22885 + v22911)
  t139 = -(v22911)
  t140 = (v22951 + v22975)
  t141 = (v22967 - v22975)
  t142 = (v22995 + v22979)
  t143 = (v23108 - v23100)
  t144 = (v23132 * v22854)
  t145 = (v23241 - v23169)
  t146 = (v23257 - v23169)
  t147 = (v23110 - v23265)
  t148 = (v23100 + v23265)
  t149 = (v23283 - v23299)
  t150 = (v23281 - v23299)
  t151 = (v23291 + v23299)
  t152 = (v23341 - v23359)
  t153 = (v23349 + v23359)
  t154 = (v23371 + v23379)
  t155 = (v23854 * v22856)
  t156 = (v22844 - v23866)
  t157 = -(v23866)
  t158 = (v23890 - v23884)
  t159 = (v23874 - v23884)
  t160 = (v23884 + v23866)
  t161 = (v23930 * v23534)
  t162 = -(v23938)
  t163 = (v23942 + v23950)
  t164 = (v23942 - v23954)
  t165 = (v23966 + v23958)
  t166 = (v23992 - v24010)
  t167 = (v24000 + v24010)
  t168 = (v24022 + v24030)
  t169 = (v23950 + v24110)
  t170 = extract<63:56>(v2059)
  t171 = extract<55:48>(v2059)
  t172 = extract<47:40>(v2059)
  t173 = extract<39:32>(v2059)
  t174 = extract<31:24>(v2059)
  t175 = extract<23:16>(v2059)
  t176 = extract<15:8>(v2059)
  t177 = extract<63:56>(v2050)
  t178 = extract<55:48>(v2050)
  t179 = extract<47:40>(v2050)
  t180 = extract<39:32>(v2050)
  t181 = extract<31:24>(v2050)
  t182 = extract<23:16>(v2050)
  t183 = extract<15:8>(v2050)
  t184 = extract<63:56>(v2056)
  t185 = extract<55:48>(v2056)
  t186 = extract<47:40>(v2056)
  t187 = extract<39:32>(v2056)
  t188 = extract<31:24>(v2056)
  t189 = extract<23:16>(v2056)
  t190 = extract<15:8>(v2056)
  t191 = extract<63:56>(v2048)
  t192 = extract<55:48>(v2048)
  t193 = extract<47:40>(v2048)
  t194 = extract<39:32>(v2048)
  t195 = extract<31:24>(v2048)
  t196 = extract<23:16>(v2048)
  t197 = extract<15:8>(v2048)
  t198 = extract<63:56>(v2049)
  t199 = extract<55:48>(v2049)
  t200 = extract<47:40>(v2049)
  t201 = extract<39:32>(v2049)
  t202 = extract<31:24>(v2049)
  t203 = extract<23:16>(v2049)
  t204 = extract<15:8>(v2049)
  t205 = extract<63:56>(v2055)
  t206 = extract<55:48>(v2055)
  t207 = extract<47:40>(v2055)
  t208 = extract<39:32>(v2055)
  t209 = extract<31:24>(v2055)
  t210 = extract<23:16>(v2055)
  t211 = extract<15:8>(v2055)
  t212 = extract<63:56>(v2054)
  t213 = extract<55:48>(v2054)
  t214 = extract<47:40>(v2054)
  t215 = extract<39:32>(v2054)
  t216 = extract<31:24>(v2054)
  t217 = extract<23:16>(v2054)
  t218 = extract<15:8>(v2054)
  t219 = extract<63:56>(v2051)
  t220 = extract<55:48>(v2051)
  t221 = extract<47:40>(v2051)
  t222 = extract<39:32>(v2051)
  t223 = extract<31:24>(v2051)
  t224 = extract<23:16>(v2051)
  t225 = extract<15:8>(v2051)
  t226 = extract<63:56>(v2247)
  t227 = extract<55:48>(v2247)
  t228 = extract<47:40>(v2247)
  t229 = extract<39:32>(v2247)
  t230 = extract<31:24>(v2247)
  t231 = extract<23:16>(v2247)
  t232 = extract<15:8>(v2247)
  t233 = extract<63:56>(v2058)
  t234 = extract<55:48>(v2058)
  t235 = extract<47:40>(v2058)
  t236 = extract<39:32>(v2058)
  t237 = extract<31:24>(v2058)
  t238 = extract<23:16>(v2058)
  t239 = extract<15:8>(v2058)
  t240 = extract<63:56>(v2053)
  t241 = extract<55:48>(v2053)
  t242 = extract<47:40>(v2053)
  t243 = extract<39:32>(v2053)
  t244 = extract<31:24>(v2053)
  t245 = extract<23:16>(v2053)
  t246 = extract<15:8>(v2053)
  t247 = extract<63:56>(v2057)
  t248 = extract<55:48>(v2057)
  t249 = extract<47:40>(v2057)
  t250 = extract<39:32>(v2057)
  t251 = extract<31:24>(v2057)
  t252 = extract<23:16>(v2057)
  t253 = extract<15:8>(v2057)
  t254 = extract<63:56>(v3230)
  t255 = extract<55:48>(v3230)
  t256 = extract<47:40>(v3230)
  t257 = extract<39:32>(v3230)
  t258 = extract<31:24>(v3230)
  t259 = extract<23:16>(v3230)
  t260 = extract<15:8>(v3230)
  t261 = extract<63:56>(v3396)
  t262 = extract<55:48>(v3396)
  t263 = extract<47:40>(v3396)
  t264 = extract<39:32>(v3396)
  t265 = extract<31:24>(v3396)
  t266 = extract<23:16>(v3396)
  t267 = extract<15:8>(v3396)
  t268 = extract<63:56>(v3422)
  t269 = extract<55:48>(v3422)
  t270 = extract<47:40>(v3422)
  t271 = extract<39:32>(v3422)
  t272 = extract<31:24>(v3422)
  t273 = extract<23:16>(v3422)
  t274 = extract<15:8>(v3422)
  t275 = extract<63:56>(v3435)
  t276 = extract<55:48>(v3435)
  t277 = extract<47:40>(v3435)
  t278 = extract<39:32>(v3435)
  t279 = extract<31:24>(v3435)
  t280 = extract<23:16>(v3435)
  t281 = extract<15:8>(v3435)
  t282 = extract<63:56>(v3448)
  t283 = extract<55:48>(v3448)
  t284 = extract<47:40>(v3448)
  t285 = extract<39:32>(v3448)
  t286 = extract<31:24>(v3448)
  t287 = extract<23:16>(v3448)
  t288 = extract<15:8>(v3448)
  t289 = extract<63:56>(v3461)
  t290 = extract<55:48>(v3461)
  t291 = extract<47:40>(v3461)
  t292 = extract<39:32>(v3461)
  t293 = extract<31:24>(v3461)
  t294 = extract<23:16>(v3461)
  t295 = extract<15:8>(v3461)
  t296 = extract<63:56>(v8915)
  t297 = extract<55:48>(v8915)
  t298 = extract<47:40>(v8915)
  t299 = extract<39:32>(v8915)
  t300 = extract<31:24>(v8915)
  t301 = extract<23:16>(v8915)
  t302 = extract<15:8>(v8915)
  t303 = extract<63:56>(v9014)
  t304 = extract<55:48>(v9014)
  t305 = extract<47:40>(v9014)
  t306 = extract<39:32>(v9014)
  t307 = extract<31:24>(v9014)
  t308 = extract<23:16>(v9014)
  t309 = extract<15:8>(v9014)
  t310 = extract<63:56>(v9301)
  t311 = extract<55:48>(v9301)
  t312 = extract<47:40>(v9301)
  t313 = extract<39:32>(v9301)
  t314 = extract<31:24>(v9301)
  t315 = extract<23:16>(v9301)
  t316 = extract<15:8>(v9301)
  t317 = extract<63:56>(v9391)
  t318 = extract<55:48>(v9391)
  t319 = extract<47:40>(v9391)
  t320 = extract<39:32>(v9391)
  t321 = extract<31:24>(v9391)
  t322 = extract<23:16>(v9391)
  t323 = extract<15:8>(v9391)
  t324 = extract<63:56>(v10075)
  t325 = extract<55:48>(v10075)
  t326 = extract<47:40>(v10075)
  t327 = extract<39:32>(v10075)
  t328 = extract<31:24>(v10075)
  t329 = extract<23:16>(v10075)
  t330 = extract<15:8>(v10075)
  t331 = extract<63:56>(v10115)
  t332 = extract<55:48>(v10115)
  t333 = extract<47:40>(v10115)
  t334 = extract<39:32>(v10115)
  t335 = extract<31:24>(v10115)
  t336 = extract<23:16>(v10115)
  t337 = extract<15:8>(v10115)
  t338 = extract<63:56>(v10141)
  t339 = extract<55:48>(v10141)
  t340 = extract<47:40>(v10141)
  t341 = extract<39:32>(v10141)
  t342 = extract<31:24>(v10141)
  t343 = extract<23:16>(v10141)
  t344 = extract<15:8>(v10141)
  t345 = extract<63:56>(v10154)
  t346 = extract<55:48>(v10154)
  t347 = extract<47:40>(v10154)
  t348 = extract<39:32>(v10154)
  t349 = extract<31:24>(v10154)
  t350 = extract<23:16>(v10154)
  t351 = extract<15:8>(v10154)
  t352 = extract<63:56>(v10270)
  t353 = extract<55:48>(v10270)
  t354 = extract<47:40>(v10270)
  t355 = extract<39:32>(v10270)
  t356 = extract<31:24>(v10270)
  t357 = extract<23:16>(v10270)
  t358 = extract<15:8>(v10270)
  t359 = extract<63:56>(v10283)
  t360 = extract<55:48>(v10283)
  t361 = extract<47:40>(v10283)
  t362 = extract<39:32>(v10283)
  t363 = extract<31:24>(v10283)
  t364 = extract<23:16>(v10283)
  t365 = extract<15:8>(v10283)
  t366 = extract<63:56>(v10309)
  t367 = extract<55:48>(v10309)
  t368 = extract<47:40>(v10309)
  t369 = extract<39:32>(v10309)
  t370 = extract<31:24>(v10309)
  t371 = extract<23:16>(v10309)
  t372 = extract<15:8>(v10309)
  t373 = extract<63:56>(v10960)
  t374 = extract<55:48>(v10960)
  t375 = extract<47:40>(v10960)
  t376 = extract<39:32>(v10960)
  t377 = extract<31:24>(v10960)
  t378 = extract<23:16>(v10960)
  t379 = extract<15:8>(v10960)
  t380 = extract<63:56>(v16706)
  t381 = extract<55:48>(v16706)
  t382 = extract<47:40>(v16706)
  t383 = extract<39:32>(v16706)
  t384 = extract<31:24>(v16706)
  t385 = extract<23:16>(v16706)
  t386 = extract<15:8>(v16706)
  t387 = extract<63:56>(v16792)
  t388 = extract<55:48>(v16792)
  t389 = extract<47:40>(v16792)
  t390 = extract<39:32>(v16792)
  t391 = extract<31:24>(v16792)
  t392 = extract<23:16>(v16792)
  t393 = extract<15:8>(v16792)
  t394 = extract<63:56>(v17196)
  t395 = extract<55:48>(v17196)
  t396 = extract<47:40>(v17196)
  t397 = extract<39:32>(v17196)
  t398 = extract<31:24>(v17196)
  t399 = extract<23:16>(v17196)
  t400 = extract<15:8>(v17196)
  t401 = extract<63:56>(v17441)
  t402 = extract<55:48>(v17441)
  t403 = extract<47:40>(v17441)
  t404 = extract<39:32>(v17441)
  t405 = extract<31:24>(v17441)
  t406 = extract<23:16>(v17441)
  t407 = extract<15:8>(v17441)
  t408 = extract<63:56>(v17603)
  t409 = extract<55:48>(v17603)
  t410 = extract<47:40>(v17603)
  t411 = extract<39:32>(v17603)
  t412 = extract<31:24>(v17603)
  t413 = extract<23:16>(v17603)
  t414 = extract<15:8>(v17603)
  t415 = extract<63:56>(v17906)
  t416 = extract<55:48>(v17906)
  t417 = extract<47:40>(v17906)
  t418 = extract<39:32>(v17906)
  t419 = extract<31:24>(v17906)
  t420 = extract<23:16>(v17906)
  t421 = extract<15:8>(v17906)
  t422 = extract<63:56>(v18436)
  t423 = extract<55:48>(v18436)
  t424 = extract<47:40>(v18436)
  t425 = extract<39:32>(v18436)
  t426 = extract<31:24>(v18436)
  t427 = extract<23:16>(v18436)
  t428 = extract<15:8>(v18436)
  t429 = extract<63:56>(v18449)
  t430 = extract<55:48>(v18449)
  t431 = extract<47:40>(v18449)
  t432 = extract<39:32>(v18449)
  t433 = extract<31:24>(v18449)
  t434 = extract<23:16>(v18449)
  t435 = extract<15:8>(v18449)
  t436 = extract<63:56>(v18462)
  t437 = extract<55:48>(v18462)
  t438 = extract<47:40>(v18462)
  t439 = extract<39:32>(v18462)
  t440 = extract<31:24>(v18462)
  t441 = extract<23:16>(v18462)
  t442 = extract<15:8>(v18462)
  t443 = extract<63:56>(v18475)
  t444 = extract<55:48>(v18475)
  t445 = extract<47:40>(v18475)
  t446 = extract<39:32>(v18475)
  t447 = extract<31:24>(v18475)
  t448 = extract<23:16>(v18475)
  t449 = extract<15:8>(v18475)
  t450 = extract<63:56>(v18501)
  t451 = extract<55:48>(v18501)
  t452 = extract<47:40>(v18501)
  t453 = extract<39:32>(v18501)
  t454 = extract<31:24>(v18501)
  t455 = extract<23:16>(v18501)
  t456 = extract<15:8>(v18501)
  t457 = extract<63:56>(v18514)
  t458 = extract<55:48>(v18514)
  t459 = extract<47:40>(v18514)
  t460 = extract<39:32>(v18514)
  t461 = extract<31:24>(v18514)
  t462 = extract<23:16>(v18514)
  t463 = extract<15:8>(v18514)
  t464 = extract<63:56>(v18527)
  t465 = extract<55:48>(v18527)
  t466 = extract<47:40>(v18527)
  t467 = extract<39:32>(v18527)
  t468 = extract<31:24>(v18527)
  t469 = extract<23:16>(v18527)
  t470 = extract<15:8>(v18527)
  t471 = (extract<31:0>(v21308) & extract<31:0>(v21235))
  t472 = extract<63:56>(v21311)
  t473 = extract<55:48>(v21311)
  t474 = extract<47:40>(v21311)
  t475 = extract<39:32>(v21311)
  t476 = extract<31:24>(v21310)
  t477 = extract<23:16>(v21310)
  t478 = extract<15:8>(v21310)
  t479 = extract<63:56>(v21960)
  t480 = extract<55:48>(v21960)
  t481 = extract<47:40>(v21960)
  t482 = extract<39:32>(v21960)
  t483 = extract<31:24>(v21960)
  t484 = extract<23:16>(v21960)
  t485 = extract<15:8>(v21960)
  t486 = extract<63:56>(v21968)
  t487 = extract<55:48>(v21968)
  t488 = extract<47:40>(v21968)
  t489 = extract<39:32>(v21968)
  t490 = extract<31:24>(v21968)
  t491 = extract<23:16>(v21968)
  t492 = extract<15:8>(v21968)
  t493 = extract<63:56>(v22078)
  t494 = extract<55:48>(v22078)
  t495 = extract<47:40>(v22078)
  t496 = extract<39:32>(v22078)
  t497 = extract<31:24>(v22078)
  t498 = extract<23:16>(v22078)
  t499 = extract<15:8>(v22078)
  t500 = extract<63:56>(v22634)
  t501 = extract<55:48>(v22634)
  t502 = extract<47:40>(v22634)
  t503 = extract<39:32>(v22634)
  t504 = extract<31:24>(v22634)
  t505 = extract<23:16>(v22634)
  t506 = extract<15:8>(v22634)
  t507 = (extract<31:0>(v22723) & 0x4e33fd)
  t508 = (v22703 - v22696)
  t509 = (extract<31:0>(v22714) + zext<?>(v22740))
  t510 = (v22703 - v22755)
  t511 = (v22746 - (v22730 + zext<?>(v22764)))
  t512 = (v22770 + 0xffa719fe)
  t513 = extract<63:56>(v22856)
  t514 = extract<55:48>(v22856)
  t515 = extract<47:40>(v22856)
  t516 = extract<39:32>(v22856)
  t517 = extract<31:24>(v22856)
  t518 = extract<23:16>(v22856)
  t519 = extract<15:8>(v22856)
  t520 = extract<63:56>(v22999)
  t521 = extract<55:48>(v22999)
  t522 = extract<47:40>(v22999)
  t523 = extract<39:32>(v22999)
  t524 = extract<31:24>(v22999)
  t525 = extract<23:16>(v22999)
  t526 = extract<15:8>(v22999)
  t527 = extract<63:56>(v23411)
  t528 = extract<55:48>(v23411)
  t529 = extract<47:40>(v23411)
  t530 = extract<39:32>(v23411)
  t531 = extract<31:24>(v23411)
  t532 = extract<23:16>(v23411)
  t533 = extract<15:8>(v23411)
  t534 = extract<63:56>(v23705)
  t535 = extract<55:48>(v23705)
  t536 = extract<47:40>(v23705)
  t537 = extract<39:32>(v23705)
  t538 = extract<31:24>(v23705)
  t539 = extract<23:16>(v23705)
  t540 = extract<15:8>(v23705)
  t541 = extract<63:56>(v23827)
  t542 = extract<55:48>(v23827)
  t543 = extract<47:40>(v23827)
  t544 = extract<39:32>(v23827)
  t545 = extract<31:24>(v23827)
  t546 = extract<23:16>(v23827)
  t547 = extract<15:8>(v23827)
  t548 = extract<63:56>(v24034)
  t549 = extract<55:48>(v24034)
  t550 = extract<47:40>(v24034)
  t551 = extract<39:32>(v24034)
  t552 = extract<31:24>(v24034)
  t553 = extract<23:16>(v24034)
  t554 = extract<15:8>(v24034)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f30129: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18074bc5e: mov rbp, rsp
    rbp = v2770;

    // 0x18074bc68: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18074bc6d: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18074bc79: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x18074bca4: mov r13, rdx
    r13 = v2840;

    // 0x18074bcab: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18074bcd2: sub rax, r8
    rax = t1;

    // 0x18074bcd5: add rax, rcx
    rax = t2;

    // 0x18074bce2: add r8, rax
    r8 = t3;

    // 0x18074bcff: mov r11, rcx
    r11 = v2927;

    // 0x18074bd24: mov rdi, rcx
    rdi = v2970;

    // 0x18074bd27: mov rax, rcx
    rax = v2970;

    // 0x18074bd3e: mov r10, rcx
    r10 = v3001;

    // 0x18074bd41: mov rbx, rcx
    rbx = v3001;

    // 0x18074bd44: xor r10, r9
    r10 = v3003;

    // 0x18074bd4b: mov rcx, r10
    rcx = v3016;

    // 0x18074bd52: mov rsi, r10
    rsi = v3016;

    // 0x18074bd7a: mov r9, rbx
    r9 = v3007;

    // 0x18074bd7d: xor r9, rdi
    r9 = v3066;

    // 0x18074bd84: mov rcx, r9
    rcx = v3077;

    // 0x18074bd8b: mov r10, r9
    r10 = v3077;

    // 0x18074bd9f: mov r14, r10
    r14 = v3113;

    // 0x18074bdac: mov r9, rbx
    r9 = v3007;

    // 0x18074bdb6: xor r9, rdi
    r9 = v3126;

    // 0x18074bdbd: mov rcx, r9
    rcx = v3148;

    // 0x18074bdc4: mov r10, r9
    r10 = v3148;

    // 0x18074bdf9: imul r8, r13
    r8 = v2908;

    // 0x18074bdfd: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x18074be05: xor rsi, r11
    rsi = t4;

    // 0x18074be11: or rdi, rcx
    rdi = v3179;

    // 0x18074be22: mov r9, rbx
    r9 = v3007;

    // 0x18074be25: xor r9, rdi
    r9 = v3264;

    // 0x18074be2c: mov rcx, r9
    rcx = v3275;

    // 0x18074be33: mov r10, r9
    r10 = v3275;

    // 0x18074be6f: mov rcx, rax
    rcx = v2980;

    // 0x18074be89: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18074be94: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18074bea0: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18074beac: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18074beb8: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18074bec7: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18074bed6: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18074befa: mov r10, rax
    r10 = v3476;

    // 0x18074befd: xor r10, r9
    r10 = v3478;

    // 0x18074bf04: mov rcx, r10
    rcx = v3489;

    // 0x18074bf0b: mov r8, r10
    r8 = v3489;

    // 0x18074bf22: mov rbx, rax
    rbx = v3476;

    // 0x18074bf25: xor rbx, r11
    rbx = v3525;

    // 0x18074bf2c: mov rcx, rbx
    rcx = v3536;

    // 0x18074bf33: mov r10, rbx
    r10 = v3536;

    // 0x18074bf55: mov r11, rax
    r11 = v3476;

    // 0x18074bf58: xor r11, r9
    r11 = v3587;

    // 0x18074bf5f: mov rcx, r11
    rcx = v3598;

    // 0x18074bf66: mov rbx, r11
    rbx = v3598;

    // 0x18074bfa1: mov r11, rax
    r11 = v3476;

    // 0x18074bfa4: xor r11, r10
    r11 = v3670;

    // 0x18074bfab: mov rcx, r11
    rcx = v3681;

    // 0x18074bfb2: mov rbx, r11
    rbx = v3681;

    // 0x18074bfd3: imul rdx, r13
    rdx = v3047;

    // 0x18074bfde: mov r8, rax
    r8 = v3476;

    // 0x18074bfe5: mov r9, rax
    r9 = v3476;

    // 0x18074c081: imul rsi, rcx
    rsi = v3364;

    // 0x18074c088: mov r11, qword ptr [rbp - 0x28]
    r11 = v2794;

    // 0x18074c092: mov r9, qword ptr [rbp - 0x40]
    r9 = v2840;

    // 0x18074c09a: add r15, r10
    r15 = v4063;

    // 0x18074c0b5: mov r8, qword ptr [rbp - 0x18]
    r8 = v2807;

    // 0x18074c0c9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2970;

    // 0x18074c0d1: mov r15, r13
    r15 = v3336;

    // 0x18074c0d4: imul rdx, r13
    rdx = v4112;

    // 0x18074c0df: mov r13, r11
    r13 = v4053;

    // 0x18074c0f1: imul rcx, r9
    rcx = v4140;

    // 0x18074c0f5: mov r10, r9
    r10 = v4071;

    // 0x18074c116: mov r9, rdi
    r9 = v4110;

    // 0x18074c129: mov rdx, rsi
    rdx = v4124;

    // 0x18074c12c: mov r11, rsi
    r11 = v4124;

    // 0x18074c149: mov r14, r13
    r14 = v4122;

    // 0x18074c14f: mov rcx, r15
    rcx = v4114;

    // 0x18074c159: imul rcx, r9
    rcx = v4212;

    // 0x18074c15d: mov r13, rdx
    r13 = v4243;

    // 0x18074c163: imul rdx, r10
    rdx = v4290;

    // 0x18074c178: mov rdi, rcx
    rdi = v4310;

    // 0x18074c17b: mov r10, rcx
    r10 = v4310;

    // 0x18074c17e: xor rdi, rsi
    rdi = v4312;

    // 0x18074c185: mov rcx, rdi
    rcx = v4325;

    // 0x18074c18c: mov rdx, rdi
    rdx = v4325;

    // 0x18074c1a3: mov r8, r10
    r8 = v4316;

    // 0x18074c1a6: xor r8, rdi
    r8 = v4361;

    // 0x18074c1ad: mov rcx, r8
    rcx = v4372;

    // 0x18074c1b4: mov rbx, r8
    rbx = v4372;

    // 0x18074c1ec: mov rdi, r10
    rdi = v4316;

    // 0x18074c1f3: xor rdi, rdx
    rdi = v4452;

    // 0x18074c1fa: mov rcx, rdi
    rcx = v4474;

    // 0x18074c201: mov r8, rdi
    r8 = v4474;

    // 0x18074c234: or rcx, rsi
    rcx = v4432;

    // 0x18074c244: mov rdi, r10
    rdi = v4316;

    // 0x18074c247: xor rdi, rsi
    rdi = v4577;

    // 0x18074c24e: mov rcx, rdi
    rcx = v4588;

    // 0x18074c255: mov r8, rdi
    r8 = v4588;

    // 0x18074c294: imul r9, rcx
    r9 = v4212;

    // 0x18074c298: mov rdx, rcx
    rdx = v4687;

    // 0x18074c29b: mov rdi, r13
    rdi = v4288;

    // 0x18074c2b5: mov r13, qword ptr [rbp - 0x18]
    r13 = v2807;

    // 0x18074c2c9: mov r8, qword ptr [rbp - 0x10]
    r8 = v2970;

    // 0x18074c2d1: imul rcx, rdx
    rcx = v4752;

    // 0x18074c2e1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2840;

    // 0x18074c2e5: imul rax, rcx
    rax = v4766;

    // 0x18074c2f3: imul rdi, rcx
    rdi = v4702;

    // 0x18074c326: mov rax, r8
    rax = v4750;

    // 0x18074c330: imul rdx, rax
    rdx = v4873;

    // 0x18074c338: mov r9, r12
    r9 = v4087;

    // 0x18074c35b: mov rdx, r12
    rdx = v4087;

    // 0x18074c37d: mov rsi, rdx
    rsi = v4990;

    // 0x18074c387: mov rsi, r12
    rsi = v4087;

    // 0x18074c3c9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3476;

    // 0x18074c3d0: mov rsi, rcx
    rsi = v5102;

    // 0x18074c402: mov r8, rax
    r8 = v5159;

    // 0x18074c41a: mov rax, rcx
    rax = v5102;

    // 0x18074c43f: mov rax, rcx
    rax = v5102;

    // 0x18074c468: mov rax, rsi
    rax = v5128;

    // 0x18074c472: mov r9, rcx
    r9 = v5366;

    // 0x18074c530: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5327;

    // 0x18074c554: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5117;

    // 0x18074c5b1: mov r14, qword ptr [rbp - 0x128]
    r14 = v5517;

    // 0x18074c614: mov r11, qword ptr [rbp - 0x138]
    r11 = v5623;

    // 0x18074c632: mov rax, qword ptr [rbp - 0x98]
    rax = v4710;

    // 0x18074c639: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4815;

    // 0x18074c640: movups xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x18074c67d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5137;

    // 0x18074c687: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5208;

    // 0x18074c68e: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5166;

    // 0x18074c695: mov r8, qword ptr [rbp - 0x140]
    r8 = v5362;

    // 0x18074c6c0: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5285;

    // 0x18074c6ce: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5327;

    // 0x18074c6d5: mov r10, qword ptr [rbp - 0x20]
    r10 = v5117;

    // 0x18074c717: mov rdi, rsi
    rdi = v6442;

    // 0x18074c776: or r15, r13
    r15 = v6609;

    // 0x18074c78a: or rdx, r11
    rdx = v6632;

    // 0x18074c797: mov r9, rdx
    r9 = v6639;

    // 0x18074c79a: xor r9, r8
    r9 = v6646;

    // 0x18074c7a1: mov rcx, r9
    rcx = v6657;

    // 0x18074c7a8: mov rdi, r9
    rdi = v6657;

    // 0x18074c7af: shr rdi, cl
    rdi = v6672;

    // 0x18074c7bc: mov r11, rdx
    r11 = v6639;

    // 0x18074c7bf: xor r11, r10
    r11 = v6686;

    // 0x18074c7c6: mov rcx, r11
    rcx = v6697;

    // 0x18074c7cd: mov rsi, r11
    rsi = v6697;

    // 0x18074c7ff: mov r9, rdx
    r9 = v6639;

    // 0x18074c802: xor r9, rdi
    r9 = v6764;

    // 0x18074c809: mov rcx, r9
    rcx = v6775;

    // 0x18074c810: mov r10, r9
    r10 = v6775;

    // 0x18074c83e: xor rdx, r8
    rdx = v6838;

    // 0x18074c845: mov rcx, rdx
    rcx = v6847;

    // 0x18074c84c: mov r9, rdx
    r9 = v6847;

    // 0x18074c88c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4852;

    // 0x18074c893: mov r12, rdx
    r12 = v6954;

    // 0x18074c896: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2794;

    // 0x18074c8a4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4892;

    // 0x18074c8c2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4439;

    // 0x18074c8c6: or rdi, qword ptr [rbp - 0x58]
    rdi = v4652;

    // 0x18074c8ca: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4114;

    // 0x18074c8d1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4548;

    // 0x18074c8d8: or rcx, rbx
    rcx = v7021;

    // 0x18074c8db: or rcx, rdi
    rcx = v7025;

    // 0x18074c8de: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4873;

    // 0x18074c8f4: mov r13, rdx
    r13 = v7070;

    // 0x18074c92a: mov r10, qword ptr [rbp - 0x60]
    r10 = v4316;

    // 0x18074c92e: mov rdx, r10
    rdx = v7131;

    // 0x18074c931: xor rdx, rax
    rdx = v7129;

    // 0x18074c938: mov rcx, rdx
    rcx = v7142;

    // 0x18074c93f: mov rsi, rdx
    rsi = v7142;

    // 0x18074c96b: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3007;

    // 0x18074c972: xor rdx, rax
    rdx = v7199;

    // 0x18074c979: mov rcx, rdx
    rcx = v7210;

    // 0x18074c980: mov rsi, rdx
    rsi = v7210;

    // 0x18074c9a4: mov rax, rsi
    rax = v7250;

    // 0x18074c9a7: sub rax, rdi
    rax = v7272;

    // 0x18074c9aa: mov r14, rdi
    r14 = v7268;

    // 0x18074c9c4: mov rsi, r10
    rsi = v7131;

    // 0x18074c9c7: mov rdx, r10
    rdx = v7131;

    // 0x18074c9ca: xor rdx, r8
    rdx = v7294;

    // 0x18074c9d1: mov rcx, rdx
    rcx = v7307;

    // 0x18074c9d8: mov rax, rdx
    rax = v7307;

    // 0x18074c9ec: mov r11, rsi
    r11 = v7296;

    // 0x18074c9ef: xor r11, r10
    r11 = v7336;

    // 0x18074c9f6: mov rcx, r11
    rcx = v7347;

    // 0x18074c9fd: mov rdi, r11
    rdi = v7347;

    // 0x18074ca2f: mov rdx, rsi
    rdx = v7296;

    // 0x18074ca32: xor rdx, rax
    rdx = v7414;

    // 0x18074ca39: mov rcx, rdx
    rcx = v7425;

    // 0x18074ca40: mov r10, rdx
    r10 = v7425;

    // 0x18074ca61: mov r15, qword ptr [rbp - 0x40]
    r15 = v2840;

    // 0x18074ca69: imul r13, r15
    r13 = v7078;

    // 0x18074ca78: mov rax, r14
    rax = v7282;

    // 0x18074ca7e: mov r13, rax
    r13 = v7515;

    // 0x18074ca85: imul r9, rbx
    r9 = v7286;

    // 0x18074ca9b: mov r8, rsi
    r8 = v7296;

    // 0x18074ca9e: xor r8, rdx
    r8 = v7556;

    // 0x18074caa5: mov rcx, r8
    rcx = v7567;

    // 0x18074caac: mov r10, r8
    r10 = v7567;

    // 0x18074cad7: mov rbx, rcx
    rbx = v7628;

    // 0x18074cae8: mov rdx, rsi
    rdx = v7296;

    // 0x18074caeb: xor rdx, rax
    rdx = v7648;

    // 0x18074caf2: mov rcx, rdx
    rcx = v7659;

    // 0x18074caf9: mov rsi, rdx
    rsi = v7659;

    // 0x18074cb0d: sub rsi, r14
    rsi = v7699;

    // 0x18074cb17: mov rax, rsi
    rax = v7706;

    // 0x18074cb34: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3476;

    // 0x18074cb3b: mov rdx, r10
    rdx = v7747;

    // 0x18074cb3e: xor rdx, rdi
    rdx = v7745;

    // 0x18074cb45: mov rcx, rdx
    rcx = v7758;

    // 0x18074cb4c: mov rax, rdx
    rax = v7758;

    // 0x18074cb63: mov r14, r10
    r14 = v7747;

    // 0x18074cb66: xor r14, rdx
    r14 = v7794;

    // 0x18074cb6d: mov rcx, r14
    rcx = v7805;

    // 0x18074cb74: mov r8, r14
    r8 = v7805;

    // 0x18074cb96: mov rdi, r10
    rdi = v7747;

    // 0x18074cb99: xor rdi, rdx
    rdi = v7856;

    // 0x18074cba0: mov rcx, rdi
    rcx = v7867;

    // 0x18074cba7: mov r14, rdi
    r14 = v7867;

    // 0x18074cbd9: mov rsi, r13
    rsi = v7523;

    // 0x18074cbdf: sub rsi, r11
    rsi = v7938;

    // 0x18074cbef: mov r14, qword ptr [rbp - 0x18]
    r14 = v2807;

    // 0x18074cc09: or rax, r14
    rax = v7993;

    // 0x18074cc10: imul r13, rax
    r13 = v7956;

    // 0x18074cc24: mov rdx, r10
    rdx = v7747;

    // 0x18074cc27: xor rdx, rdi
    rdx = v8037;

    // 0x18074cc2e: mov rcx, rdx
    rcx = v8048;

    // 0x18074cc35: mov rax, rdx
    rax = v8048;

    // 0x18074cc49: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4796;

    // 0x18074cc71: mov rax, qword ptr [rbp - 0x38]
    rax = v7051;

    // 0x18074cc81: mov r14, rdx
    r14 = v8150;

    // 0x18074cc8e: xor r10, rax
    r10 = v8159;

    // 0x18074cc95: mov rcx, r10
    rcx = v8168;

    // 0x18074cc9c: mov rdx, r10
    rdx = v8168;

    // 0x18074ccbd: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4028;

    // 0x18074ccce: mov r12, r14
    r12 = v8157;

    // 0x18074ccd1: sub rsi, rcx
    rsi = v8234;

    // 0x18074cce1: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3383;

    // 0x18074cce8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7282;

    // 0x18074ccec: add rdx, rsi
    rdx = v8274;

    // 0x18074ccf6: add r9, r11
    r9 = v8297;

    // 0x18074ccfc: add r9, rcx
    r9 = v8313;

    // 0x18074cd0f: imul rax, rdx
    rax = v8266;

    // 0x18074cd13: mov r8, rdx
    r8 = v8339;

    // 0x18074cd26: mov r14, rdi
    r14 = v8144;

    // 0x18074cd58: mov r10, r9
    r10 = v8468;

    // 0x18074cd5f: or rax, r10
    rax = v8478;

    // 0x18074cd9e: mov r15, qword ptr [rbp - 0x170]
    r15 = v3396;

    // 0x18074cda5: sub rax, r15
    rax = t5;

    // 0x18074cda8: add rax, rdx
    rax = v8582;

    // 0x18074cdab: imul rax, qword ptr [rbp - 0x28]
    rax = v8590;

    // 0x18074cdb0: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4087;

    // 0x18074cde5: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7080;

    // 0x18074cdec: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7487;

    // 0x18074cdf3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7110;

    // 0x18074ce00: mov r9, rcx
    r9 = v8714;

    // 0x18074ce07: or rdx, r9
    rdx = v8724;

    // 0x18074ce0a: mov r9, qword ptr [rbp - 0x168]
    r9 = v4953;

    // 0x18074ce41: mov r9, r13
    r9 = v8571;

    // 0x18074ce44: mov rsi, r15
    rsi = v8580;

    // 0x18074ce47: sub rdx, r15
    rdx = t5;

    // 0x18074ce4a: add rdx, rcx
    rdx = v8835;

    // 0x18074ce4d: sub rdx, rax
    rdx = t6;

    // 0x18074ce50: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7993;

    // 0x18074ce54: imul rdx, rdi
    rdx = v8851;

    // 0x18074ce58: add rdx, rax
    rdx = t7;

    // 0x18074ce5b: add rsi, rdx
    rsi = t8;

    // 0x18074ce5e: mov rax, r8
    rax = v8345;

    // 0x18074ce61: mov r8, r12
    r8 = v8254;

    // 0x18074ce6b: or rax, r12
    rax = v8881;

    // 0x18074ce6e: neg rdx
    rdx = t9;

    // 0x18074ce71: imul rdx, rax
    rdx = v8903;

    // 0x18074ce75: add rdx, rsi
    rdx = t10;

    // 0x18074ce78: mov r15, qword ptr [rbp - 0x160]
    r15 = v2673;

    // 0x18074ce86: mov r13, qword ptr [rbp - 0x18]
    r13 = v2807;

    // 0x18074ce8f: mov dl, byte ptr [rbp - 1]
    rdx = t11;

    // 0x18074ce9d: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3230;

    // 0x18074cea4: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3422;

    // 0x18074ceab: sub rsi, rdx
    rsi = t12;

    // 0x18074ceb6: mov rcx, r10
    rcx = v8994;

    // 0x18074ceb9: or rcx, rax
    rcx = v8896;

    // 0x18074cebc: imul rcx, rsi
    rcx = v8984;

    // 0x18074cec0: add rcx, rdx
    rcx = t13;

    // 0x18074cec7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6344;

    // 0x18074cecb: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6405;

    // 0x18074cee6: mov r11, qword ptr [rbp - 0x78]
    r11 = v6478;

    // 0x18074ceed: mov rsi, r11
    rsi = v9081;

    // 0x18074cef4: or rcx, rsi
    rcx = v9055;

    // 0x18074cf13: mov r9, qword ptr [rbp - 0x180]
    r9 = v3435;

    // 0x18074cf1a: sub rcx, r9
    rcx = t14;

    // 0x18074cf1d: add rcx, rdx
    rcx = v9147;

    // 0x18074cf20: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6531;

    // 0x18074cf2b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6442;

    // 0x18074cf32: or rsi, rdx
    rsi = v9172;

    // 0x18074cf4a: sub rdx, r9
    rdx = t15;

    // 0x18074cf4d: add rdx, rsi
    rdx = v9199;

    // 0x18074cf50: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7966;

    // 0x18074cf54: imul rcx, rbx
    rcx = v9155;

    // 0x18074cf58: sub rdx, rcx
    rdx = t16;

    // 0x18074cf5b: imul rdx, rdi
    rdx = v9221;

    // 0x18074cf5f: add rdx, rcx
    rdx = t17;

    // 0x18074cf62: mov r12, qword ptr [rbp - 0x30]
    r12 = v7110;

    // 0x18074cf66: sub r12, r14
    r12 = v9241;

    // 0x18074cf69: imul r12, qword ptr [rbp - 0x110]
    r12 = v9243;

    // 0x18074cf71: add r9, rdx
    r9 = t18;

    // 0x18074cf74: neg rdx
    rdx = t19;

    // 0x18074cf77: imul rdx, rax
    rdx = v9263;

    // 0x18074cf7b: mov rsi, r13
    rsi = v8947;

    // 0x18074cf82: add r12, r14
    r12 = v9251;

    // 0x18074cf8a: add rdx, r9
    rdx = t20;

    // 0x18074cf94: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3448;

    // 0x18074cf9b: sub r14, rdx
    r14 = t21;

    // 0x18074cf9e: imul r14, rbx
    r14 = v9322;

    // 0x18074cfa2: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4087;

    // 0x18074cfac: sub rsi, rdx
    rsi = t21;

    // 0x18074cfaf: sub rsi, r14
    rsi = t22;

    // 0x18074cfb2: imul rsi, rdi
    rsi = v9351;

    // 0x18074cfb6: add rsi, r14
    rsi = t23;

    // 0x18074cfb9: add rdx, rsi
    rdx = t24;

    // 0x18074cfbc: neg rsi
    rsi = t25;

    // 0x18074cfbf: imul rsi, rax
    rsi = v9379;

    // 0x18074cfc3: add rsi, rdx
    rsi = t26;

    // 0x18074cfcd: mov rbx, qword ptr [rbp - 0x1a0]
    rbx = v2855;

    // 0x18074cfd6: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3461;

    // 0x18074cfdd: sub rdx, rcx
    rdx = v9414;

    // 0x18074cfe0: or r10, r8
    r10 = v8883;

    // 0x18074cff5: add rcx, r10
    rcx = v9431;

    // 0x18074cff8: sub rdx, r10
    rdx = v9437;

    // 0x18074cffb: mov r8, qword ptr [rbp - 0x50]
    r8 = v8339;

    // 0x18074d003: add rdx, rcx
    rdx = v9441;

    // 0x18074d017: mov r10, qword ptr [rbp - 0x118]
    r10 = v3007;

    // 0x18074d01e: mov rdi, r10
    rdi = v9484;

    // 0x18074d021: xor rdi, rdx
    rdi = v9482;

    // 0x18074d028: mov rcx, rdi
    rcx = v9495;

    // 0x18074d02f: mov rsi, rdi
    rsi = v9495;

    // 0x18074d046: xor r10, rdi
    r10 = v9531;

    // 0x18074d04d: mov rcx, r10
    rcx = v9540;

    // 0x18074d054: mov r9, r10
    r9 = v9540;

    // 0x18074d079: mov r14, qword ptr [rbp - 0x120]
    r14 = v3383;

    // 0x18074d083: sub rcx, qword ptr [rbp - 0x10]
    rcx = v9602;

    // 0x18074d09e: mov r10, rbx
    r10 = v9410;

    // 0x18074d0a8: mov r9, qword ptr [rbp - 0x100]
    r9 = v4114;

    // 0x18074d0af: imul rdx, r9
    rdx = v9620;

    // 0x18074d0bd: imul rcx, r9
    rcx = v9650;

    // 0x18074d0cb: imul rsi, r9
    rsi = v9656;

    // 0x18074d0cf: imul r9, r10
    r9 = v9636;

    // 0x18074d0d9: mov r11, qword ptr [rbp - 0x68]
    r11 = v7628;

    // 0x18074d0e1: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v2927;

    // 0x18074d0ee: sub rbx, rdi
    rbx = v9698;

    // 0x18074d0f1: add rdi, r9
    rdi = v9662;

    // 0x18074d0f4: mov r13, qword ptr [rbp - 0x60]
    r13 = v8006;

    // 0x18074d0f8: imul rbx, r13
    rbx = v9706;

    // 0x18074d102: imul r10, rax
    r10 = v9736;

    // 0x18074d109: add rdi, rbx
    rdi = v9724;

    // 0x18074d116: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7706;

    // 0x18074d131: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7515;

    // 0x18074d138: sub rdi, rax
    rdi = v9809;

    // 0x18074d13b: mov r9, rdi
    r9 = v9817;

    // 0x18074d14f: add rdx, rax
    rdx = v9837;

    // 0x18074d15f: imul rdi, r8
    rdi = v9829;

    // 0x18074d16d: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v3409;

    // 0x18074d174: mov rdx, r14
    rdx = v9600;

    // 0x18074d1a3: sub rsi, rax
    rsi = v9658;

    // 0x18074d1b3: imul rdx, r13
    rdx = v9951;

    // 0x18074d1cf: sub rsi, rdi
    rsi = v9963;

    // 0x18074d1df: imul r9, r8
    r9 = v9995;

    // 0x18074d1e6: add rcx, rax
    rcx = v10007;

    // 0x18074d1ec: add rcx, rdi
    rcx = v10023;

    // 0x18074d203: mov r12, r15
    r12 = v8923;

    // 0x18074d20d: pop rbp
    rbp = v2057;

    // 0x1812a5968: mov rbp, rsp
    rbp = v10080;

    // 0x1812a5972: mov rax, qword ptr [r12]
    rax = v8358;

    // 0x1812a597d: mov rax, qword ptr [r12 + 0x38]
    rax = v8915;

    // 0x1812a5989: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1812a5995: mov rax, qword ptr [r12 + 0x78]
    rax = v9014;

    // 0x1812a59a1: mov rax, qword ptr [r12 + 0x80]
    rax = v9301;

    // 0x1812a59b0: mov r8, qword ptr [r12 + 0x198]
    r8 = v9867;

    // 0x1812a59d7: mov r9, rdx
    r9 = v10195;

    // 0x1812a59da: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1812a59ec: mov rsi, rax
    rsi = v10203;

    // 0x1812a5a06: add rcx, rdi
    rcx = v10235;

    // 0x1812a5a23: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1812a5a32: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v9391;

    // 0x1812a5a41: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v9463;

    // 0x1812a5a50: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1812a5a5f: mov rdx, qword ptr [r12 + 0x170]
    rdx = v9764;

    // 0x1812a5a6e: mov r15, qword ptr [r12 + 0x138]
    r15 = v2053;

    // 0x1812a5a91: mov rsi, rax
    rsi = v10203;

    // 0x1812a5aab: add rcx, rdi
    rcx = v10383;

    // 0x1812a5afe: add rcx, rsi
    rcx = v10473;

    // 0x1812a5b51: add rax, rsi
    rax = v10564;

    // 0x1812a5b6f: mov r14, r8
    r14 = v10167;

    // 0x1812a5b80: mov rax, rdi
    rax = v10608;

    // 0x1812a5ba1: mov rax, rdx
    rax = v10582;

    // 0x1812a5ba4: xor rax, r10
    rax = v10647;

    // 0x1812a5bab: mov rcx, rax
    rcx = v10658;

    // 0x1812a5bb2: mov r8, rax
    r8 = v10658;

    // 0x1812a5bc9: mov rbx, rdx
    rbx = v10582;

    // 0x1812a5bcc: xor rbx, r11
    rbx = v10694;

    // 0x1812a5bd3: mov rcx, rbx
    rcx = v10705;

    // 0x1812a5bda: mov rax, rbx
    rax = v10705;

    // 0x1812a5bfc: mov r11, rdx
    r11 = v10582;

    // 0x1812a5bff: xor r11, r10
    r11 = v10756;

    // 0x1812a5c06: mov rcx, r11
    rcx = v10767;

    // 0x1812a5c0d: mov rbx, r11
    rbx = v10767;

    // 0x1812a5c48: mov r11, rdx
    r11 = v10582;

    // 0x1812a5c4b: xor r11, r10
    r11 = v10839;

    // 0x1812a5c52: mov rcx, r11
    rcx = v10850;

    // 0x1812a5c59: mov rbx, r11
    rbx = v10850;

    // 0x1812a5c84: mov r13, r14
    r13 = v10593;

    // 0x1812a5cac: xor r15, rcx
    r15 = t27;

    // 0x1812a5cbc: mov rsi, rdx
    rsi = v10582;

    // 0x1812a5cbf: mov rax, rdx
    rax = v10582;

    // 0x1812a5cc6: mov r10, rax
    r10 = v10991;

    // 0x1812a5cd7: mov rax, rdx
    rax = v10582;

    // 0x1812a5ce1: mov rax, rdx
    rax = v10582;

    // 0x1812a5cef: sub rcx, rdx
    rcx = v11050;

    // 0x1812a5d0e: mov r11, rdx
    r11 = v10582;

    // 0x1812a5d4c: mov r13, rdx
    r13 = v10582;

    // 0x1812a5d4f: xor r13, r12
    r13 = v11186;

    // 0x1812a5d56: mov rcx, r13
    rcx = v11197;

    // 0x1812a5d5d: mov rdi, r13
    rdi = v11197;

    // 0x1812a5d74: mov rax, rsi
    rax = v10987;

    // 0x1812a5d77: xor rax, rdx
    rax = v11233;

    // 0x1812a5d7e: mov rcx, rax
    rcx = v11244;

    // 0x1812a5d85: mov r13, rax
    r13 = v11244;

    // 0x1812a5da7: mov r12, rsi
    r12 = v10987;

    // 0x1812a5daa: xor r12, rax
    r12 = v11295;

    // 0x1812a5db1: mov rcx, r12
    rcx = v11306;

    // 0x1812a5db8: mov rdx, r12
    rdx = v11306;

    // 0x1812a5df3: mov rdx, rsi
    rdx = v10987;

    // 0x1812a5df6: xor rdx, rax
    rdx = v11378;

    // 0x1812a5dfd: mov rcx, rdx
    rcx = v11389;

    // 0x1812a5e04: mov r13, rdx
    r13 = v11389;

    // 0x1812a5e3f: mov r13, qword ptr [rbp - 0x30]
    r13 = v10628;

    // 0x1812a5e43: imul r13, rcx
    r13 = v11488;

    // 0x1812a5e4d: mov rax, rsi
    rax = v10987;

    // 0x1812a5e54: mov r10, rax
    r10 = v11505;

    // 0x1812a5e5e: mov rdx, rsi
    rdx = v10987;

    // 0x1812a5f00: imul r8, rax
    r8 = v11167;

    // 0x1812a5f26: add r9, rax
    r9 = v11866;

    // 0x1812a5f45: add rax, rdx
    rax = v11901;

    // 0x1812a5f59: mov rcx, rax
    rcx = v11920;

    // 0x1812a5f70: mov rcx, rdx
    rcx = v11959;

    // 0x1812a5f7a: mov rdx, rsi
    rdx = v10987;

    // 0x1812a5f8a: mov r9, rsi
    r9 = v11992;

    // 0x1812a5f91: mov r15, r9
    r15 = v12001;

    // 0x1812a5f94: sub r15, rsi
    r15 = v12008;

    // 0x1812a5f97: sub r15, rsi
    r15 = v12010;

    // 0x1812a5f9a: mov r10, qword ptr [rbp - 0x28]
    r10 = v11015;

    // 0x1812a5faf: mov r14, rbx
    r14 = v12037;

    // 0x1812a5fb2: sub r14, r10
    r14 = v12044;

    // 0x1812a5fb5: sub r14, r10
    r14 = v12046;

    // 0x1812a5fb8: sub r9, rsi
    r9 = v12001;

    // 0x1812a5fbb: mov rax, r9
    rax = v12062;

    // 0x1812a5fc2: mov rdi, r14
    rdi = v12054;

    // 0x1812a5fc9: add rdi, r15
    rdi = v12018;

    // 0x1812a5fcc: mov r11, rdi
    r11 = v12088;

    // 0x1812a5fcf: add rdi, rax
    rdi = v12072;

    // 0x1812a5fed: mov r12, rdi
    r12 = v12098;

    // 0x1812a5ff8: add rdi, rcx
    rdi = v12145;

    // 0x1812a5ffe: sub rbx, r10
    rbx = v12037;

    // 0x1812a6001: mov r8, rbx
    r8 = v12162;

    // 0x1812a6008: mov rax, r9
    rax = v12062;

    // 0x1812a600f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10991;

    // 0x1812a602e: add rbx, r9
    rbx = v12062;

    // 0x1812a6031: add rbx, rcx
    rbx = v12204;

    // 0x1812a6034: add rax, r8
    rax = v12172;

    // 0x1812a6037: add rax, rbx
    rax = v12233;

    // 0x1812a603a: add rax, r14
    rax = v12197;

    // 0x1812a603d: mov r14, qword ptr [rbp - 0xb8]
    r14 = v10987;

    // 0x1812a6044: mov rcx, r14
    rcx = v12265;

    // 0x1812a6051: sub rax, rcx
    rax = v12257;

    // 0x1812a6054: mov r8, rcx
    r8 = v12276;

    // 0x1812a605a: sub rax, rcx
    rax = v12283;

    // 0x1812a6070: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11015;

    // 0x1812a608b: mov rdx, rsi
    rdx = v11992;

    // 0x1812a60ee: or rax, r12
    rax = v12138;

    // 0x1812a6108: mov r8, rax
    r8 = v12531;

    // 0x1812a610b: xor r8, rsi
    r8 = v12563;

    // 0x1812a6112: mov rcx, r8
    rcx = v12574;

    // 0x1812a6119: mov r9, r8
    r9 = v12574;

    // 0x1812a6137: mov r8, rax
    r8 = v12531;

    // 0x1812a613a: xor r8, rsi
    r8 = v12621;

    // 0x1812a6141: mov rcx, r8
    rcx = v12632;

    // 0x1812a6148: mov rdi, r8
    rdi = v12632;

    // 0x1812a6173: mov r9, rax
    r9 = v12531;

    // 0x1812a6176: xor r9, rsi
    r9 = v12688;

    // 0x1812a617d: mov rcx, r9
    rcx = v12699;

    // 0x1812a6184: mov r10, r9
    r10 = v12699;

    // 0x1812a61af: xor rax, rsi
    rax = v12755;

    // 0x1812a61b6: mov rcx, rax
    rcx = v12764;

    // 0x1812a61bd: mov r10, rax
    r10 = v12764;

    // 0x1812a61f9: or rax, qword ptr [rbp - 0xa0]
    rax = v12859;

    // 0x1812a6200: imul rax, qword ptr [rbp - 0x18]
    rax = v12108;

    // 0x1812a6205: mov r8, rax
    r8 = v12879;

    // 0x1812a6214: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11888;

    // 0x1812a6224: mov rdx, rcx
    rdx = v12898;

    // 0x1812a6227: mov rdi, rcx
    rdi = v12898;

    // 0x1812a6243: mov rsi, rdx
    rsi = v12952;

    // 0x1812a624d: mov rsi, rdi
    rsi = v12913;

    // 0x1812a6288: mov rax, qword ptr [rbp - 0x30]
    rax = v11569;

    // 0x1812a628f: mov rdi, rax
    rdi = v13067;

    // 0x1812a6297: mov rsi, r14
    rsi = v12265;

    // 0x1812a62a0: mov r10, rdi
    r10 = v13074;

    // 0x1812a62ab: mov rdi, qword ptr [rbp - 8]
    rdi = v11527;

    // 0x1812a62b7: mov rax, qword ptr [rbp - 0x38]
    rax = v11549;

    // 0x1812a62f2: mov r8, rcx
    r8 = v13122;

    // 0x1812a6303: mov r9, r8
    r9 = v13254;

    // 0x1812a6362: mov r14, rsi
    r14 = v13427;

    // 0x1812a63e4: mov rbx, qword ptr [rbp - 0x68]
    rbx = v13294;

    // 0x1812a63e8: mov r11, qword ptr [rbp - 0x60]
    r11 = v13231;

    // 0x1812a6441: mov rdi, qword ptr [rbp - 8]
    rdi = v13124;

    // 0x1812a6450: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13322;

    // 0x1812a6470: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13407;

    // 0x1812a649c: mov rsi, qword ptr [rbp - 0x108]
    rsi = v13427;

    // 0x1812a6505: mov r15, qword ptr [rbp - 0x90]
    r15 = v11505;

    // 0x1812a6519: mov rsi, qword ptr [rbp - 0x18]
    rsi = v13790;

    // 0x1812a6546: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11569;

    // 0x1812a654d: mov rbx, qword ptr [rbp - 0x88]
    rbx = v13144;

    // 0x1812a6557: mov rax, qword ptr [rbp - 0x28]
    rax = v13074;

    // 0x1812a655e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v13315;

    // 0x1812a6565: mov r11, rax
    r11 = v14205;

    // 0x1812a6585: mov rax, qword ptr [rbp - 0x110]
    rax = v13254;

    // 0x1812a6593: mov rbx, rdi
    rbx = v14266;

    // 0x1812a65e3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11549;

    // 0x1812a6625: or r12, r8
    r12 = v14545;

    // 0x1812a6639: or r12, r9
    r12 = v14559;

    // 0x1812a6646: mov r8, r12
    r8 = v14575;

    // 0x1812a6649: xor r8, rsi
    r8 = v14582;

    // 0x1812a6650: mov rcx, r8
    rcx = v14593;

    // 0x1812a6657: mov rdx, r8
    rdx = v14593;

    // 0x1812a666b: mov rbx, r12
    rbx = v14575;

    // 0x1812a666e: xor rbx, r9
    rbx = v14622;

    // 0x1812a6675: mov rcx, rbx
    rcx = v14633;

    // 0x1812a667c: mov r14, rbx
    r14 = v14633;

    // 0x1812a66ae: mov r9, r12
    r9 = v14575;

    // 0x1812a66b1: xor r9, r8
    r9 = v14700;

    // 0x1812a66b8: mov rcx, r9
    rcx = v14711;

    // 0x1812a66bf: mov rbx, r9
    rbx = v14711;

    // 0x1812a66ed: xor r12, rsi
    r12 = v14774;

    // 0x1812a66f4: mov rcx, r12
    rcx = v14783;

    // 0x1812a66fb: mov r9, r12
    r9 = v14783;

    // 0x1812a6740: mov rdx, rax
    rdx = v14886;

    // 0x1812a674d: mov rax, qword ptr [rbp - 0xb8]
    rax = v10987;

    // 0x1812a6754: mov r9, rax
    r9 = v14898;

    // 0x1812a6757: xor r9, r8
    r9 = v14896;

    // 0x1812a675e: mov rcx, r9
    rcx = v14909;

    // 0x1812a6765: mov rsi, r9
    rsi = v14909;

    // 0x1812a6779: mov rbx, rax
    rbx = v14898;

    // 0x1812a677c: mov r11, rax
    r11 = v14898;

    // 0x1812a677f: xor rbx, r10
    rbx = v14938;

    // 0x1812a6786: mov rcx, rbx
    rcx = v14951;

    // 0x1812a678d: mov rax, rbx
    rax = v14951;

    // 0x1812a67bf: mov r8, r11
    r8 = v14942;

    // 0x1812a67c2: xor r8, rsi
    r8 = v15018;

    // 0x1812a67c9: mov rcx, r8
    rcx = v15029;

    // 0x1812a67d0: mov r10, r8
    r10 = v15029;

    // 0x1812a67f1: mov r12, qword ptr [rbp - 0x50]
    r12 = v10197;

    // 0x1812a6810: mov r13, qword ptr [rbp - 0xa0]
    r13 = v11475;

    // 0x1812a6817: imul r8, r13
    r8 = v15106;

    // 0x1812a682e: mov r10, r11
    r10 = v14942;

    // 0x1812a6831: mov rdx, r11
    rdx = v14942;

    // 0x1812a6834: xor r10, r9
    r10 = v15136;

    // 0x1812a683b: mov rcx, r10
    rcx = v15149;

    // 0x1812a6842: mov rbx, r10
    rbx = v15149;

    // 0x1812a686a: mov r11, r9
    r11 = v15213;

    // 0x1812a6877: mov r10, rdx
    r10 = v15140;

    // 0x1812a687a: xor r10, r9
    r10 = v15217;

    // 0x1812a6881: mov rcx, r10
    rcx = v15228;

    // 0x1812a6888: mov rbx, r10
    rbx = v15228;

    // 0x1812a68b6: mov rax, rdx
    rax = v15140;

    // 0x1812a68b9: xor rax, r10
    rax = v15292;

    // 0x1812a68c0: mov rcx, rax
    rcx = v15303;

    // 0x1812a68c7: mov r9, rax
    r9 = v15303;

    // 0x1812a68de: mov r14, rdx
    r14 = v15140;

    // 0x1812a68e1: xor r14, rbx
    r14 = v15339;

    // 0x1812a68e8: mov rcx, r14
    rcx = v15350;

    // 0x1812a68ef: mov rax, r14
    rax = v15350;

    // 0x1812a6911: mov rbx, rdx
    rbx = v15140;

    // 0x1812a6914: xor rbx, r10
    rbx = v15401;

    // 0x1812a691b: mov rcx, rbx
    rcx = v15412;

    // 0x1812a6922: mov r14, rbx
    r14 = v15412;

    // 0x1812a695a: imul r13, r9
    r13 = v15477;

    // 0x1812a696c: sub r13, rsi
    r13 = v15479;

    // 0x1812a697c: mov r9, qword ptr [rbp - 0xf8]
    r9 = v10593;

    // 0x1812a6986: mov r9, r12
    r9 = v15085;

    // 0x1812a699b: or rdi, rbx
    rdi = v15530;

    // 0x1812a69b6: mov r15, rdx
    r15 = v15140;

    // 0x1812a69b9: xor r15, rdi
    r15 = v15599;

    // 0x1812a69c0: mov rcx, r15
    rcx = v15610;

    // 0x1812a69c7: mov r10, r15
    r10 = v15610;

    // 0x1812a69ee: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11959;

    // 0x1812a69f5: mov rdi, qword ptr [rbp - 0x118]
    rdi = v12879;

    // 0x1812a6a00: mov rdi, qword ptr [rbp - 0x10]
    rdi = v15087;

    // 0x1812a6a16: mov rdi, rdx
    rdi = v15140;

    // 0x1812a6a19: xor rdi, r10
    rdi = v15693;

    // 0x1812a6a20: mov rcx, rdi
    rcx = v15704;

    // 0x1812a6a27: mov rdx, rdi
    rdx = v15704;

    // 0x1812a6a45: mov rcx, rdx
    rcx = v15764;

    // 0x1812a6a4f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11807;

    // 0x1812a6a56: sub r13, r14
    r13 = v15506;

    // 0x1812a6a6d: sub r13, rax
    r13 = v15793;

    // 0x1812a6a84: add r8, rsi
    r8 = v15841;

    // 0x1812a6a87: add r8, r14
    r8 = v15849;

    // 0x1812a6a8a: add r8, rax
    r8 = v15857;

    // 0x1812a6aa5: add rax, rcx
    rax = v15875;

    // 0x1812a6ab4: mov rcx, rax
    rcx = v15919;

    // 0x1812a6ab7: or rcx, rsi
    rcx = v15921;

    // 0x1812a6abd: lea rdi, [rax + rcx]
    rdi = v15932;

    // 0x1812a6ac8: add rax, rsi
    rax = v15921;

    // 0x1812a6aea: or rcx, rdi
    rcx = v15977;

    // 0x1812a6af0: mov rax, rdi
    rax = v16014;

    // 0x1812a6af3: or rax, rsi
    rax = v15921;

    // 0x1812a6af6: add rsi, rdi
    rsi = v15921;

    // 0x1812a6afc: lea r8, [rdi + rax]
    r8 = v16033;

    // 0x1812a6b1f: or r9, r8
    r9 = v16068;

    // 0x1812a6b22: sub r9, rcx
    r9 = v16098;

    // 0x1812a6b2d: add r9, rcx
    r9 = v16007;

    // 0x1812a6b30: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11475;

    // 0x1812a6b37: or rcx, r11
    rcx = v16125;

    // 0x1812a6b3e: mov r11, qword ptr [rbp - 0x160]
    r11 = v10115;

    // 0x1812a6b45: sub r11, r9
    r11 = v16145;

    // 0x1812a6b48: mov r12, r11
    r12 = v16147;

    // 0x1812a6b4b: imul r12, rcx
    r12 = v16155;

    // 0x1812a6b8f: mov r13, rdi
    r13 = v16246;

    // 0x1812a6b96: or r8, r13
    r8 = v16256;

    // 0x1812a6bd9: sub r8, r9
    r8 = v16370;

    // 0x1812a6bdc: add r8, r13
    r8 = v16361;

    // 0x1812a6bdf: sub r8, r12
    r8 = t28;

    // 0x1812a6be7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11888;

    // 0x1812a6c17: mov rdi, rcx
    rdi = v16486;

    // 0x1812a6c1e: or r14, rdi
    r14 = v16496;

    // 0x1812a6c21: mov rsi, qword ptr [rbp - 0x120]
    rsi = v12915;

    // 0x1812a6c58: sub r14, r9
    r14 = v16608;

    // 0x1812a6c5b: add r14, r13
    r14 = v16601;

    // 0x1812a6c5e: sub r14, r12
    r14 = t28;

    // 0x1812a6c61: sub r14, r8
    r14 = v16631;

    // 0x1812a6c64: add r8, r12
    r8 = v16157;

    // 0x1812a6c67: sub r11, r8
    r11 = t29;

    // 0x1812a6c6a: add r8, r9
    r8 = v16647;

    // 0x1812a6c6d: mov r13, qword ptr [rbp - 0x38]
    r13 = v15555;

    // 0x1812a6c75: sub r11, r14
    r11 = v16655;

    // 0x1812a6c78: add r8, r14
    r8 = v16663;

    // 0x1812a6c7b: mov r12, qword ptr [rbp - 0x50]
    r12 = v15883;

    // 0x1812a6c7f: or r12, qword ptr [rbp - 0x48]
    r12 = v15735;

    // 0x1812a6c87: add r8, r11
    r8 = v16685;

    // 0x1812a6c8a: mov r9, qword ptr [rbp - 0x178]
    r9 = v10141;

    // 0x1812a6c91: mov rcx, qword ptr [rbp - 0x158]
    rcx = v10960;

    // 0x1812a6c98: sub r9, rcx
    r9 = t30;

    // 0x1812a6c9b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v16127;

    // 0x1812a6c9f: mov rax, rdx
    rax = v16726;

    // 0x1812a6ca2: imul rax, r9
    rax = v16718;

    // 0x1812a6ca6: mov rsi, qword ptr [rbp - 0x168]
    rsi = v10270;

    // 0x1812a6cad: sub rsi, rcx
    rsi = t31;

    // 0x1812a6cb0: add rcx, rax
    rcx = t32;

    // 0x1812a6cb3: sub rsi, rax
    rsi = t33;

    // 0x1812a6cb6: sub r9, rax
    r9 = t34;

    // 0x1812a6cbe: add rcx, rsi
    rcx = v16744;

    // 0x1812a6cc1: sub r9, rsi
    r9 = v16760;

    // 0x1812a6cc8: add r9, rcx
    r9 = v16772;

    // 0x1812a6ccb: mov rax, qword ptr [rbp - 0x140]
    rax = v12403;

    // 0x1812a6cd2: mov rcx, qword ptr [rbp - 0x138]
    rcx = v12384;

    // 0x1812a6cd9: add rax, rcx
    rax = v16802;

    // 0x1812a6cf4: mov rcx, qword ptr [rbp - 0x130]
    rcx = v12350;

    // 0x1812a6d05: or rcx, rax
    rcx = v16822;

    // 0x1812a6d08: mov rsi, qword ptr [rbp - 0x128]
    rsi = v12505;

    // 0x1812a6d13: add rsi, qword ptr [rbp - 0x150]
    rsi = v12477;

    // 0x1812a6d1d: mov r14, qword ptr [rbp - 0xe8]
    r14 = v12859;

    // 0x1812a6d24: imul rsi, r14
    rsi = v16878;

    // 0x1812a6d2b: mov rax, qword ptr [rbp - 0x28]
    rax = v14205;

    // 0x1812a6d2f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v13315;

    // 0x1812a6d39: mov rcx, qword ptr [rbp - 0x180]
    rcx = v10154;

    // 0x1812a6d40: sub rcx, rsi
    rcx = t35;

    // 0x1812a6d43: mov rbx, rcx
    rbx = v16916;

    // 0x1812a6d46: mov rdi, rcx
    rdi = v16916;

    // 0x1812a6d49: imul rbx, rdx
    rbx = v16924;

    // 0x1812a6d5a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14281;

    // 0x1812a6d67: or rax, rcx
    rax = v16934;

    // 0x1812a6d6d: mov r10, qword ptr [rbp - 0xf0]
    r10 = v10065;

    // 0x1812a6d74: mov rcx, qword ptr [rbp - 0x10]
    rcx = v15900;

    // 0x1812a6d83: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v14441;

    // 0x1812a6d9e: or rax, rcx
    rax = v17037;

    // 0x1812a6da1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14373;

    // 0x1812a6da9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14316;

    // 0x1812a6db0: or rdx, rcx
    rdx = v17067;

    // 0x1812a6dc0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v14496;

    // 0x1812a6dcb: add rdx, rcx
    rdx = v17087;

    // 0x1812a6dce: mov rcx, rax
    rcx = v17051;

    // 0x1812a6dd4: sub rcx, rbx
    rcx = t36;

    // 0x1812a6ddc: sub rdx, rbx
    rdx = t37;

    // 0x1812a6ddf: sub rdx, rcx
    rdx = v17132;

    // 0x1812a6de2: add rcx, rbx
    rcx = v16928;

    // 0x1812a6de5: sub rdi, rcx
    rdi = t38;

    // 0x1812a6de8: add rcx, rsi
    rcx = t39;

    // 0x1812a6def: sub rdi, rdx
    rdi = v17156;

    // 0x1812a6df2: add rcx, rdx
    rcx = v17164;

    // 0x1812a6df9: add rcx, rdi
    rcx = v17184;

    // 0x1812a6e03: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v10593;

    // 0x1812a6e12: mov rdx, r15
    rdx = v15689;

    // 0x1812a6e18: mov r11, qword ptr [rbp - 0x20]
    r11 = v11888;

    // 0x1812a6e1f: sub r11, rdx
    r11 = v17245;

    // 0x1812a6e26: add r11, rdx
    r11 = v17236;

    // 0x1812a6e29: mov r9, qword ptr [rbp - 0x190]
    r9 = v10283;

    // 0x1812a6e30: sub r9, r11
    r9 = v17272;

    // 0x1812a6e33: mov r10, qword ptr [rbp - 0x198]
    r10 = v10322;

    // 0x1812a6e3a: mov r13, qword ptr [rbp - 0x170]
    r13 = v10921;

    // 0x1812a6e52: mov r8, qword ptr [rbp - 0x40]
    r8 = v16127;

    // 0x1812a6e56: imul r14, r8
    r14 = v17296;

    // 0x1812a6e5a: imul r8, r9
    r8 = v17274;

    // 0x1812a6e5e: mov rdx, rsi
    rdx = v17215;

    // 0x1812a6e6c: sub r15, r11
    r15 = v17327;

    // 0x1812a6e6f: sub r15, r8
    r15 = t40;

    // 0x1812a6e72: mov rdi, qword ptr [rbp - 8]
    rdi = v15530;

    // 0x1812a6e7a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11888;

    // 0x1812a6e81: sub rdx, r11
    rdx = v17358;

    // 0x1812a6e84: sub rdx, r8
    rdx = t40;

    // 0x1812a6e87: sub rdx, r15
    rdx = v17373;

    // 0x1812a6e8a: add r15, r8
    r15 = v17304;

    // 0x1812a6e8d: mov rcx, r9
    rcx = v17274;

    // 0x1812a6e90: sub rcx, r15
    rcx = t41;

    // 0x1812a6e93: add r15, r11
    r15 = v17389;

    // 0x1812a6e96: mov rsi, qword ptr [rbp - 0x38]
    rsi = v15555;

    // 0x1812a6e9e: sub rcx, rdx
    rcx = v17399;

    // 0x1812a6ea1: add r15, rdx
    r15 = v17407;

    // 0x1812a6ea8: add r15, rcx
    r15 = v17429;

    // 0x1812a6eab: mov r8, qword ptr [rbp - 0xf0]
    r8 = v10065;

    // 0x1812a6ebc: mov rcx, rbx
    rcx = v17462;

    // 0x1812a6ec2: add rax, rcx
    rax = v17051;

    // 0x1812a6ec5: add rcx, qword ptr [rbp - 0xb8]
    rcx = v10987;

    // 0x1812a6ed3: sub rcx, rax
    rcx = v17488;

    // 0x1812a6ed6: mov rdx, rsi
    rdx = v17415;

    // 0x1812a6edd: sub rbx, rax
    rbx = v17496;

    // 0x1812a6ee0: sub rbx, rcx
    rbx = v17522;

    // 0x1812a6ee7: mov rsi, r12
    rsi = v16695;

    // 0x1812a6eea: or rsi, rdi
    rsi = v17350;

    // 0x1812a6eed: or rsi, rdx
    rsi = v17516;

    // 0x1812a6f08: add rdi, rdx
    rdi = v17564;

    // 0x1812a6f1a: mov r12, r8
    r12 = v17449;

    // 0x1812a6f27: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v10309;

    // 0x1812a6f2e: imul rdx, rdi
    rdx = t42;

    // 0x1812a6f36: add rdx, rdi
    rdx = v17593;

    // 0x1812a6f47: add r14, rax
    r14 = v17504;

    // 0x1812a6f4a: add r14, rcx
    r14 = v17518;

    // 0x1812a6f4d: add r14, rbx
    r14 = v17538;

    // 0x1812a6f68: mov rdi, qword ptr [rbp - 0x48]
    rdi = v15735;

    // 0x1812a6f7a: sub rcx, rax
    rcx = v17681;

    // 0x1812a6f7d: add rax, qword ptr [rbp - 0x100]
    rax = v10102;

    // 0x1812a6f91: mov r9, qword ptr [rbp - 0x50]
    r9 = v15883;

    // 0x1812a6f99: add rdx, rcx
    rdx = v17701;

    // 0x1812a6fb5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v11475;

    // 0x1812a6fbc: imul r8, rsi
    r8 = v17738;

    // 0x1812a6fd1: imul rsi, rax
    rsi = v17760;

    // 0x1812a6fea: sub rsi, rax
    rsi = v17762;

    // 0x1812a6fff: sub rsi, rcx
    rsi = v17780;

    // 0x1812a7013: sub rsi, rdx
    rsi = v17802;

    // 0x1812a7016: mov rdi, rsi
    rdi = v17824;

    // 0x1812a702a: add rax, r8
    rax = v17752;

    // 0x1812a702d: add rax, rcx
    rax = v17848;

    // 0x1812a7030: add rax, rdx
    rax = v17856;

    // 0x1812a7033: add rax, rsi
    rax = v17864;

    // 0x1812a704e: pop rbp
    rbp = v10075;

    // 0x18122f807: mov rbp, rsp
    rbp = v17911;

    // 0x18122f80a: sub rsp, 0x158
    rsp = 0x7fff001fecd8;

    // 0x18122f811: mov rax, r12
    rax = v17589;

    // 0x18122f818: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x18122f820: mov r13, qword ptr [r12 + 0x198]
    r13 = v17715;

    // 0x18122f83b: mov r15, rsi
    r15 = v17967;

    // 0x18122f865: mov rdi, rbx
    rdi = v17946;

    // 0x18122f882: mov r9, r14
    r9 = v17982;

    // 0x18122f88c: mov rcx, r9
    rcx = v18037;

    // 0x18122f893: mov r10, r9
    r10 = v18037;

    // 0x18122f8a7: mov r12, r10
    r12 = v18081;

    // 0x18122f8b4: mov r8, r14
    r8 = v17982;

    // 0x18122f8be: mov rcx, r8
    rcx = v18098;

    // 0x18122f8c5: mov rdi, r8
    rdi = v18098;

    // 0x18122f8dc: mov r11, r14
    r11 = v17982;

    // 0x18122f8e6: mov rcx, r11
    rcx = v18145;

    // 0x18122f8ed: mov r8, r11
    r8 = v18145;

    // 0x18122f8f7: imul rsi, r15
    rsi = v18066;

    // 0x18122f910: mov r10, r14
    r10 = v17982;

    // 0x18122f91a: mov rcx, r10
    rcx = v18204;

    // 0x18122f921: mov r11, r10
    r11 = v18204;

    // 0x18122f9ae: mov r12, r9
    r12 = v18389;

    // 0x18122f9b1: add rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x18122f9bc: mov rcx, qword ptr [rax]
    rcx = v16990;

    // 0x18122f9c6: mov rcx, qword ptr [rax + 8]
    rcx = v2059;

    // 0x18122f9ce: mov rcx, qword ptr [rax + 0x38]
    rcx = v16706;

    // 0x18122f9d9: mov rcx, qword ptr [rax + 0x78]
    rcx = v16792;

    // 0x18122f9e4: mov rcx, qword ptr [rax + 0x80]
    rcx = v17196;

    // 0x18122fa00: mov rcx, qword ptr [rax + 0xc8]
    rcx = v17441;

    // 0x18122fa0e: mov rcx, qword ptr [rax + 0x120]
    rcx = v17603;

    // 0x18122fa1c: mov rcx, qword ptr [rax + 0x138]
    rcx = v2053;

    // 0x18122fa2a: mov rcx, qword ptr [rax + 0x170]
    rcx = v17646;

    // 0x18122fa46: mov rcx, rbx
    rcx = v17946;

    // 0x18122fa56: mov rsi, rbx
    rsi = v17946;

    // 0x18122fa81: mov rdx, rax
    rdx = v18631;

    // 0x18122fa84: mov rbx, rax
    rbx = v18631;

    // 0x18122fa94: mov r10, r15
    r10 = v18553;

    // 0x18122fa97: xor r10, r9
    r10 = v18645;

    // 0x18122fa9e: mov rcx, r10
    rcx = v18656;

    // 0x18122faa5: mov r8, r10
    r8 = v18656;

    // 0x18122facd: mov r10, r15
    r10 = v18553;

    // 0x18122fad0: xor r10, r9
    r10 = v18706;

    // 0x18122fad7: mov rcx, r10
    rcx = v18717;

    // 0x18122fade: mov rdx, r10
    rdx = v18717;

    // 0x18122fafc: mov r10, r15
    r10 = v18553;

    // 0x18122faff: xor r10, r9
    r10 = v18764;

    // 0x18122fb06: mov rcx, r10
    rcx = v18775;

    // 0x18122fb0d: mov r11, r10
    r11 = v18775;

    // 0x18122fb48: mov r10, r15
    r10 = v18553;

    // 0x18122fb4b: xor r10, r9
    r10 = v18847;

    // 0x18122fb52: mov rcx, r10
    rcx = v18858;

    // 0x18122fb59: mov r11, r10
    r11 = v18858;

    // 0x18122fb7a: mov r10, rbx
    r10 = v18635;

    // 0x18122fb81: mov rcx, rbx
    rcx = v18635;

    // 0x18122fb95: mov rdx, r15
    rdx = v18553;

    // 0x18122fb9c: mov r11, rdx
    r11 = v18963;

    // 0x18122fbad: mov rdx, r15
    rdx = v18553;

    // 0x18122fbb7: mov rdx, r15
    rdx = v18553;

    // 0x18122fbc6: sub r8, r15
    r8 = v19022;

    // 0x18122fbf0: mov rdx, r15
    rdx = v18553;

    // 0x18122fc03: add rsi, rcx
    rsi = v18607;

    // 0x18122fc06: sub rdi, rcx
    rdi = v19131;

    // 0x18122fc2a: imul rax, rcx
    rax = v18687;

    // 0x18122fc31: imul r9, qword ptr [rbp - 8]
    r9 = v19210;

    // 0x18122fc36: mov rax, r14
    rax = v17982;

    // 0x18122fc4d: mov rcx, r14
    rcx = v17982;

    // 0x18122fc60: mov r15, qword ptr [r9 + rsi]
    r15 = v12477;

    // 0x18122fc6f: mov rsi, r10
    rsi = v18914;

    // 0x18122fc75: mov r10, r15
    r10 = v19280;

    // 0x18122fc7c: mov rdx, r15
    rdx = v19280;

    // 0x18122fc82: mov rdi, r15
    rdi = v19280;

    // 0x18122fc8b: mov r8, r14
    r8 = v17982;

    // 0x18122fc91: mov r9, r8
    r9 = v19354;

    // 0x18122fcc1: mov r8, r14
    r8 = v17982;

    // 0x18122fcca: mov r11, r15
    r11 = v19280;

    // 0x18122fd2f: mov rdi, rax
    rdi = v19631;

    // 0x18122fd39: mov rcx, rdi
    rcx = v19649;

    // 0x18122fd40: mov r9, rdi
    r9 = v19649;

    // 0x18122fd57: mov r11, rax
    r11 = v19631;

    // 0x18122fd61: mov rcx, r11
    rcx = v19696;

    // 0x18122fd68: mov rdi, r11
    rdi = v19696;

    // 0x18122fd8a: mov r10, rax
    r10 = v19631;

    // 0x18122fd94: mov rcx, r10
    rcx = v19758;

    // 0x18122fd9b: mov r11, r10
    r11 = v19758;

    // 0x18122fddd: mov rcx, rax
    rcx = v19839;

    // 0x18122fde4: mov r10, rax
    r10 = v19839;

    // 0x18122fe1f: or rax, r12
    rax = v18402;

    // 0x18122fe26: mov r8, rax
    r8 = v19947;

    // 0x18122fe34: mov rsi, r15
    rsi = v19280;

    // 0x18122fe63: mov r13, qword ptr [rbp - 0xa0]
    r13 = v18553;

    // 0x18122fe74: mov r9, r11
    r9 = v20031;

    // 0x18122fe7b: mov rdi, r9
    rdi = v20040;

    // 0x18122fe7e: sub rdi, r11
    rdi = v20047;

    // 0x18122fe81: sub rdi, r11
    rdi = v20049;

    // 0x18122fe84: mov rax, qword ptr [rbp - 0x28]
    rax = v18987;

    // 0x18122fe9d: mov r14, rax
    r14 = v20067;

    // 0x18122fea4: mov rax, rbx
    rax = v20076;

    // 0x18122fea7: sub rax, rcx
    rax = v20098;

    // 0x18122feb2: sub rsi, r8
    rsi = v20125;

    // 0x18122feb9: mov rsi, rax
    rsi = v20100;

    // 0x18122fec0: add rsi, rdi
    rsi = v20057;

    // 0x18122fec3: sub r9, r11
    r9 = v20040;

    // 0x18122fec6: mov rcx, r9
    rcx = v20169;

    // 0x18122feef: sub rbx, r14
    rbx = v20076;

    // 0x18122fef2: mov rcx, rbx
    rcx = v20221;

    // 0x18122fef9: mov r10, r9
    r10 = v20169;

    // 0x18122ff04: mov r8, qword ptr [rbp - 0x48]
    r8 = v18963;

    // 0x18122ff1e: add rbx, r9
    rbx = v20169;

    // 0x18122ff21: add rbx, r14
    rbx = v20263;

    // 0x18122ff24: add r10, rcx
    r10 = v20231;

    // 0x18122ff27: add r10, rbx
    r10 = v20292;

    // 0x18122ff2a: add r10, rax
    r10 = v20247;

    // 0x18122ff38: sub r10, r13
    r10 = v20316;

    // 0x18122ff3b: mov rdi, r13
    rdi = v20331;

    // 0x18122ff42: sub r10, rax
    r10 = v20338;

    // 0x18122ff57: mov r14, qword ptr [rbp - 0x68]
    r14 = v20067;

    // 0x18122ff86: mov rdx, rcx
    rdx = v20452;

    // 0x18122ff8d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v18987;

    // 0x18122ffde: or r10, r15
    r10 = v20207;

    // 0x18122ffeb: mov rdi, r10
    rdi = v20618;

    // 0x18122ffee: xor rdi, rax
    rdi = v20625;

    // 0x18122fff5: mov rcx, rdi
    rcx = v20636;

    // 0x18122fffc: mov rsi, rdi
    rsi = v20636;

    // 0x181230010: mov r11, r10
    r11 = v20618;

    // 0x181230013: xor r11, r8
    r11 = v20665;

    // 0x18123001a: mov rcx, r11
    rcx = v20676;

    // 0x181230021: mov rbx, r11
    rbx = v20676;

    // 0x181230053: mov r8, r10
    r8 = v20618;

    // 0x181230056: xor r8, rdi
    r8 = v20743;

    // 0x18123005d: mov rcx, r8
    rcx = v20754;

    // 0x181230064: mov r11, r8
    r11 = v20754;

    // 0x181230092: xor r10, rax
    r10 = v20817;

    // 0x181230099: mov rcx, r10
    rcx = v20826;

    // 0x1812300a0: mov r8, r10
    r8 = v20826;

    // 0x1812300c4: mov rax, qword ptr [rbp - 0x18]
    rax = v19289;

    // 0x1812300c8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v19947;

    // 0x1812300cc: lea rax, [rcx + rax]
    rax = v20889;

    // 0x1812300ef: imul rcx, qword ptr [rbp - 8]
    rcx = v20935;

    // 0x1812300f4: mov r14, qword ptr [rcx + rax]
    r14 = v12477;

    // 0x181230102: mov rdx, qword ptr [rbp - 0x70]
    rdx = v17982;

    // 0x18123010d: mov rcx, rdx
    rcx = v20960;

    // 0x181230114: mov rsi, rdx
    rsi = v20960;

    // 0x181230121: mov r9, rsi
    r9 = v20989;

    // 0x18123012e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v18462;

    // 0x181230135: mov r8, rdi
    r8 = v21000;

    // 0x181230138: xor r8, rsi
    r8 = t43;

    // 0x18123013b: imul r8, rsi
    r8 = t44;

    // 0x18123013f: mov rcx, r8
    rcx = v21011;

    // 0x181230142: shr rcx, 0x3c
    rcx = t45;

    // 0x181230146: mov rdx, r8
    rdx = v21011;

    // 0x181230149: shr rdx, 0x20
    rdx = t46;

    // 0x18123014d: shr rdx, cl
    rdx = t47;

    // 0x18123015c: xor rdx, r8
    rdx = t48;

    // 0x18123015f: imul rdx, rsi
    rdx = t49;

    // 0x18123016d: mov r8, rdi
    r8 = v21000;

    // 0x181230170: xor r8, rsi
    r8 = t50;

    // 0x181230173: imul r8, rsi
    r8 = t51;

    // 0x181230177: mov rcx, r8
    rcx = v21084;

    // 0x18123017a: shr rcx, 0x3c
    rcx = t52;

    // 0x18123017e: mov rax, r8
    rax = v21084;

    // 0x181230181: shr rax, 0x20
    rax = t53;

    // 0x181230185: shr rax, cl
    rax = t54;

    // 0x181230188: xor rax, r8
    rax = t55;

    // 0x18123018b: imul rax, rsi
    rax = t56;

    // 0x18123018f: xor rdx, rax
    rdx = t57;

    // 0x18123019c: mov r8, rdi
    r8 = v21000;

    // 0x18123019f: xor r8, rsi
    r8 = t58;

    // 0x1812301a2: imul r8, rsi
    r8 = t59;

    // 0x1812301a6: mov rcx, r8
    rcx = v21142;

    // 0x1812301a9: shr rcx, 0x3c
    rcx = t60;

    // 0x1812301ad: mov r10, r8
    r10 = v21142;

    // 0x1812301b0: shr r10, 0x20
    r10 = t61;

    // 0x1812301b4: shr r10, cl
    r10 = t62;

    // 0x1812301c1: xor rcx, rdx
    rcx = t63;

    // 0x1812301c4: xor r10, r8
    r10 = t64;

    // 0x1812301c7: imul r10, rsi
    r10 = t65;

    // 0x1812301cb: xor r10, rax
    r10 = t66;

    // 0x1812301d8: xor r12, r10
    r12 = t67;

    // 0x1812301ef: or r12, rcx
    r12 = t68;

    // 0x1812301f2: sete sil
    rsi = t69;

    // 0x181230200: mov r8, rdi
    r8 = v21000;

    // 0x181230203: mov r11, rdi
    r11 = v21000;

    // 0x181230206: xor r11, r10
    r11 = t70;

    // 0x181230209: imul r11, r10
    r11 = t71;

    // 0x18123020d: mov rcx, r11
    rcx = v21250;

    // 0x181230210: shr rcx, 0x3c
    rcx = t72;

    // 0x181230214: mov rbx, r11
    rbx = v21250;

    // 0x181230217: shr rbx, 0x20
    rbx = t73;

    // 0x18123021b: shr rbx, cl
    rbx = t74;

    // 0x18123021e: xor rbx, r11
    rbx = t75;

    // 0x181230221: imul rbx, r10
    rbx = t76;

    // 0x181230225: xor rbx, rax
    rbx = t77;

    // 0x181230232: xor r10, rbx
    r10 = t78;

    // 0x18123023a: sete cl
    rcx = t79;

    // 0x18123023d: and ecx, esi
    rcx = t80;

    // 0x18123023f: mov rdi, rcx
    rdi = v21311;

    // 0x181230250: mov r11, r8
    r11 = v21239;

    // 0x181230253: xor r11, rsi
    r11 = t81;

    // 0x181230256: imul r11, rsi
    r11 = t82;

    // 0x18123025a: mov rcx, r11
    rcx = v21342;

    // 0x18123025d: shr rcx, 0x3c
    rcx = t83;

    // 0x181230261: mov rbx, r11
    rbx = v21342;

    // 0x181230264: shr rbx, 0x20
    rbx = t84;

    // 0x181230268: shr rbx, cl
    rbx = t85;

    // 0x18123026b: xor rbx, r11
    rbx = t86;

    // 0x18123026e: imul rbx, rsi
    rbx = t87;

    // 0x181230272: xor rbx, rax
    rbx = t88;

    // 0x181230275: sub rbx, rdx
    rbx = v21382;

    // 0x181230282: add r15, rbx
    r15 = t89;

    // 0x181230285: imul r15, rdi
    r15 = t90;

    // 0x181230289: add r15, rdx
    r15 = v21407;

    // 0x181230296: mov r8, r14
    r8 = v20947;

    // 0x181230299: mov rdx, r14
    rdx = v20947;

    // 0x1812302a3: mov rcx, rdx
    rcx = v21432;

    // 0x1812302aa: mov rsi, rdx
    rsi = v21432;

    // 0x1812302be: mov rbx, r14
    rbx = v20947;

    // 0x1812302c8: mov rcx, rbx
    rcx = v21472;

    // 0x1812302cf: mov r14, rbx
    r14 = v21472;

    // 0x181230301: mov rdx, r8
    rdx = v21421;

    // 0x18123030b: mov rcx, rdx
    rcx = v21550;

    // 0x181230312: mov rbx, rdx
    rbx = v21550;

    // 0x181230333: mov rax, qword ptr [rbp - 0xa8]
    rax = v17948;

    // 0x18123033c: mov r9, qword ptr [rbp - 8]
    r9 = v17967;

    // 0x181230351: mov rax, rdx
    rax = v21630;

    // 0x181230354: sub rax, r15
    rax = t91;

    // 0x181230357: imul rax, rdi
    rax = v21634;

    // 0x18123036c: mov rdi, r8
    rdi = v21421;

    // 0x181230376: mov rcx, rdi
    rcx = v21666;

    // 0x18123037d: mov r14, rdi
    r14 = v21666;

    // 0x1812303b0: mov rbx, rdi
    rbx = v21736;

    // 0x1812303bd: mov r11, r8
    r11 = v21421;

    // 0x1812303cb: mov rcx, r11
    rcx = v21767;

    // 0x1812303d2: mov r14, r11
    r14 = v21767;

    // 0x1812303e6: sub r14, r15
    r14 = t92;

    // 0x1812303e9: sub r14, rax
    r14 = t93;

    // 0x1812303f6: add rcx, r14
    rcx = t94;

    // 0x1812303f9: add rax, r15
    rax = t95;

    // 0x181230400: mov rdi, rbx
    rdi = v21743;

    // 0x181230403: add rax, rcx
    rax = v21840;

    // 0x181230406: mov rcx, r9
    rcx = v21610;

    // 0x18123040c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v19193;

    // 0x181230413: sub rdx, rax
    rdx = t96;

    // 0x18123041a: imul rdx, rcx
    rdx = v21880;

    // 0x18123041e: mov r9, rcx
    r9 = v21888;

    // 0x181230425: add rdx, rax
    rdx = t97;

    // 0x181230432: sub rax, rdx
    rax = t98;

    // 0x181230435: add rdx, qword ptr [rbp - 0xb0]
    rdx = t99;

    // 0x181230446: add rcx, rdx
    rcx = t100;

    // 0x18123044d: imul rax, rdx
    rax = v21917;

    // 0x181230455: add rcx, rax
    rcx = t101;

    // 0x181230458: mov rbx, rcx
    rbx = v21960;

    // 0x18123045f: mov rax, qword ptr [rbp - 0x58]
    rax = v18436;

    // 0x181230463: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v18488;

    // 0x18123046a: sub rax, rcx
    rax = v21981;

    // 0x181230470: or r10, r12
    r10 = t102;

    // 0x181230473: setne r15b
    r15 = t103;

    // 0x181230477: mov r10, qword ptr [rbp - 0x30]
    r10 = v18402;

    // 0x18123047e: mov rsi, rdx
    rsi = v21943;

    // 0x181230481: mov r12, qword ptr [rbp - 0x18]
    r12 = v21612;

    // 0x181230485: or rsi, r12
    rsi = v22018;

    // 0x18123048b: or rsi, rdi
    rsi = v22029;

    // 0x181230492: mov r14, rdi
    r14 = v21852;

    // 0x181230499: or r15, rsi
    r15 = v22036;

    // 0x18123049c: imul r15, rax
    r15 = v21985;

    // 0x1812304a0: add r15, rcx
    r15 = v22074;

    // 0x1812304ac: mov rax, rcx
    rax = v22086;

    // 0x1812304d5: mov rsi, r8
    rsi = v22144;

    // 0x1812304dc: mov rcx, rdx
    rcx = v22109;

    // 0x1812304ec: or rcx, rsi
    rcx = v22165;

    // 0x1812304f2: mov rsi, rdi
    rsi = v22179;

    // 0x181230515: mov rax, qword ptr [rbp - 0x60]
    rax = v17589;

    // 0x18123052b: or rsi, r11
    rsi = v22279;

    // 0x181230531: mov rdi, qword ptr [rbp - 0x88]
    rdi = v19927;

    // 0x18123053c: add rcx, rdi
    rcx = v22172;

    // 0x18123053f: mov rax, qword ptr [rbp - 0x108]
    rax = v18449;

    // 0x181230546: sub rax, rcx
    rax = t104;

    // 0x181230549: mov r15, rax
    r15 = v22324;

    // 0x181230550: add rdi, r15
    rdi = v22334;

    // 0x181230553: sub rsi, rdi
    rsi = v22300;

    // 0x18123056a: add rdx, r8
    rdx = v22354;

    // 0x18123056d: imul rsi, qword ptr [rbp - 0x20]
    rsi = t105;

    // 0x181230572: sub rdx, r15
    rdx = v22378;

    // 0x181230575: sub rdx, rsi
    rdx = t106;

    // 0x181230578: imul rdx, r12
    rdx = v22398;

    // 0x18123057c: lea r11, [r15 + rsi]
    r11 = v22386;

    // 0x181230580: sub rax, r11
    rax = t107;

    // 0x181230583: sub rax, rdx
    rax = t108;

    // 0x181230586: mov r8, rax
    r8 = v22420;

    // 0x181230589: mov r10, rax
    r10 = v22420;

    // 0x181230596: mov r14, rdi
    r14 = v22436;

    // 0x1812305c4: add r14, rax
    r14 = v22512;

    // 0x1812305c7: sub r14, r15
    r14 = v22534;

    // 0x1812305ca: sub r14, rsi
    r14 = t106;

    // 0x1812305cd: add rcx, r11
    rcx = t109;

    // 0x1812305d0: sub r14, rdx
    r14 = t110;

    // 0x1812305d3: add rcx, rdx
    rcx = t111;

    // 0x1812305d6: sub r14, r8
    r14 = v22566;

    // 0x1812305d9: sub r10, r8
    r10 = v22430;

    // 0x1812305dc: add rcx, r8
    rcx = v22574;

    // 0x1812305df: mov rbx, qword ptr [rbp - 0x10]
    rbx = v21888;

    // 0x1812305e3: imul r14, rbx
    r14 = v22582;

    // 0x1812305e7: sub r10, r14
    r10 = t112;

    // 0x1812305ea: add rcx, r14
    rcx = t113;

    // 0x1812305ed: mov r11, qword ptr [rbp - 8]
    r11 = v21943;

    // 0x1812305f1: imul r10, r11
    r10 = v22612;

    // 0x1812305f5: add rcx, r10
    rcx = t114;

    // 0x1812305f8: mov r15, qword ptr [rbp - 0x60]
    r15 = v17589;

    // 0x18123060a: mov r9, qword ptr [rbp - 0x110]
    r9 = v18527;

    // 0x181230611: and rax, r9
    rax = t115;

    // 0x181230614: add rax, rax
    rax = t116;

    // 0x181230621: add rcx, r9
    rcx = t117;

    // 0x181230624: mov rdx, rcx
    rdx = v22676;

    // 0x181230627: sub rcx, rax
    rcx = t118;

    // 0x18123062a: mov rax, r9
    rax = v22657;

    // 0x18123062d: and rax, r13
    rax = t119;

    // 0x181230630: and rdx, r13
    rdx = t120;

    // 0x181230633: mov r8, r13
    r8 = v22163;

    // 0x181230636: mov rsi, r9
    rsi = v22657;

    // 0x181230639: shr rsi, 0x28
    rsi = t121;

    // 0x18123063d: mov rdi, r9
    rdi = v22657;

    // 0x181230640: shr rdi, 0x27
    rdi = t122;

    // 0x181230644: and edi, 0x4e33fd
    rdi = t123;

    // 0x18123064d: adc esi, 0
    rsi = t124;

    // 0x181230650: and rcx, r13
    rcx = t125;

    // 0x181230656: sbb esi, edi
    rsi = t126;

    // 0x181230658: add esi, 0xffa719fe
    rsi = t127;

    // 0x18123065e: shl rsi, 0x28
    rsi = t128;

    // 0x181230662: mov rdi, qword ptr [rbp - 0x90]
    rdi = v18462;

    // 0x181230669: sub rcx, rdi
    rcx = t129;

    // 0x18123066c: add rcx, rsi
    rcx = t130;

    // 0x18123066f: mov rax, qword ptr [rbp - 0x118]
    rax = v18331;

    // 0x18123067d: mov r14, qword ptr [rbp - 0x78]
    r14 = v18360;

    // 0x18123068e: mov r13, qword ptr [rbp - 0xa8]
    r13 = v17948;

    // 0x1812306a5: mov rax, r14
    rax = v22824;

    // 0x1812306a8: mov r10, qword ptr [rbp - 0x20]
    r10 = v21311;

    // 0x1812306ac: or rax, r10
    rax = t131;

    // 0x1812306b3: imul rcx, rax
    rcx = t132;

    // 0x1812306b7: xor r9, r12
    r9 = t133;

    // 0x1812306ba: mov rsi, rdi
    rsi = v22795;

    // 0x1812306bd: sub r9, rdi
    r9 = t134;

    // 0x1812306c0: sub r9, rcx
    r9 = t135;

    // 0x1812306c3: mov rdx, r9
    rdx = v22895;

    // 0x1812306c6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v21612;

    // 0x1812306ca: imul rdx, rdi
    rdx = v22903;

    // 0x1812306ce: add rcx, rdx
    rcx = t136;

    // 0x1812306d1: sub r9, rdx
    r9 = t137;

    // 0x1812306d4: add rsi, rcx
    rsi = t138;

    // 0x1812306d7: neg rcx
    rcx = t139;

    // 0x1812306da: mov rdx, rcx
    rdx = v22935;

    // 0x1812306dd: mov r14, qword ptr [rbp - 0x28]
    r14 = v21852;

    // 0x1812306e5: add rsi, rdx
    rsi = v22927;

    // 0x1812306e8: sub r9, rdx
    r9 = v22919;

    // 0x1812306eb: sub rcx, rdx
    rcx = v22935;

    // 0x1812306ee: imul r9, rbx
    r9 = v22959;

    // 0x1812306f2: add rsi, r9
    rsi = t140;

    // 0x1812306f5: sub rcx, r9
    rcx = t141;

    // 0x1812306f8: imul rcx, r11
    rcx = v22987;

    // 0x1812306fc: add rcx, rsi
    rcx = t142;

    // 0x181230703: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v19479;

    // 0x181230715: mov r9, qword ptr [rbp - 0xe0]
    r9 = v19560;

    // 0x18123072a: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v19579;

    // 0x18123073f: mov r11, qword ptr [rbp - 0x88]
    r11 = v19927;

    // 0x181230746: mov rcx, r11
    rcx = v23092;

    // 0x18123074d: add r9, rcx
    r9 = v23060;

    // 0x181230750: mov r8, qword ptr [rbp - 0x128]
    r8 = v18475;

    // 0x181230757: sub r8, r9
    r8 = t143;

    // 0x18123075a: mov rdx, r8
    rdx = v23110;

    // 0x181230762: add rcx, rdx
    rcx = v23120;

    // 0x181230765: sub rsi, rcx
    rsi = v23084;

    // 0x181230768: mov rax, qword ptr [rbp - 0x68]
    rax = v20402;

    // 0x18123076c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v20392;

    // 0x181230773: add rcx, rax
    rcx = v23140;

    // 0x181230787: imul rsi, r10
    rsi = t144;

    // 0x181230792: mov r10, qword ptr [rbp - 0xc0]
    r10 = v20483;

    // 0x1812307a4: add rcx, r10
    rcx = v23198;

    // 0x1812307a7: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v20560;

    // 0x1812307b2: mov r10, qword ptr [rbp - 0x48]
    r10 = v20452;

    // 0x1812307b9: add r10, rbx
    r10 = v23225;

    // 0x1812307bc: sub rcx, rdx
    rcx = v23206;

    // 0x1812307bf: sub rcx, rsi
    rcx = t145;

    // 0x1812307c2: sub r10, rdx
    r10 = v23233;

    // 0x1812307c5: add rdx, rsi
    rdx = v23169;

    // 0x1812307c8: sub r10, rsi
    r10 = t146;

    // 0x1812307cb: mov rsi, r10
    rsi = v23273;

    // 0x1812307ce: sub r8, rdx
    r8 = t147;

    // 0x1812307d1: add r9, rdx
    r9 = t148;

    // 0x1812307d4: imul rcx, rdi
    rcx = v23249;

    // 0x1812307d8: sub r8, rcx
    r8 = t149;

    // 0x1812307db: sub rsi, rcx
    rsi = t150;

    // 0x1812307de: add r9, rcx
    r9 = t151;

    // 0x1812307e1: mov rcx, r8
    rcx = v23303;

    // 0x1812307e8: sub rsi, rcx
    rsi = v23311;

    // 0x1812307eb: sub r8, rcx
    r8 = v23303;

    // 0x1812307ee: add r9, rcx
    r9 = v23319;

    // 0x1812307f1: mov r14, qword ptr [rbp - 0x10]
    r14 = v21888;

    // 0x1812307f5: imul rsi, r14
    rsi = v23333;

    // 0x1812307f9: sub r8, rsi
    r8 = t152;

    // 0x1812307fc: add r9, rsi
    r9 = t153;

    // 0x1812307ff: imul r8, qword ptr [rbp - 8]
    r8 = v23363;

    // 0x18123080d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v21421;

    // 0x181230811: mov rsi, rbx
    rsi = v23400;

    // 0x181230817: add r9, r8
    r9 = t154;

    // 0x181230821: mov r10, qword ptr [rbp - 0x70]
    r10 = v17982;

    // 0x181230825: mov r8, r10
    r8 = v23430;

    // 0x18123082b: sub r8, rsi
    r8 = v23434;

    // 0x18123082e: mov rcx, r11
    rcx = v23092;

    // 0x181230835: add rsi, rcx
    rsi = v23451;

    // 0x181230838: sub r8, rcx
    r8 = v23441;

    // 0x18123084b: mov r9, qword ptr [rbp - 0x130]
    r9 = v18501;

    // 0x181230852: sub r9, rsi
    r9 = v23482;

    // 0x181230855: mov rdi, r9
    rdi = v23484;

    // 0x181230858: mov r15, r9
    r15 = v23484;

    // 0x18123085b: mov rax, qword ptr [rbp - 0x30]
    rax = v18402;

    // 0x18123086c: mov r9, r8
    r9 = v23463;

    // 0x18123086f: sub r9, rdi
    r9 = v23524;

    // 0x181230872: mov r11, qword ptr [rbp - 0x20]
    r11 = v21311;

    // 0x18123087a: sub rbx, rsi
    rbx = v23517;

    // 0x18123087d: sub rbx, rdi
    rbx = v23540;

    // 0x181230880: mov r13, qword ptr [rbp - 0x98]
    r13 = v19280;

    // 0x18123088a: sub r13, rsi
    r13 = v23558;

    // 0x18123088d: sub r13, rdi
    r13 = v23565;

    // 0x181230894: sub rbx, r9
    rbx = v23548;

    // 0x181230897: sub r13, r9
    r13 = v23573;

    // 0x18123089a: mov r9, r15
    r9 = v23494;

    // 0x18123089d: sub r9, rcx
    r9 = v23599;

    // 0x1812308a0: add rcx, rsi
    rcx = v23455;

    // 0x1812308a3: mov r15, qword ptr [rbp - 0x18]
    r15 = v21612;

    // 0x1812308ab: add rcx, rbx
    rcx = v23619;

    // 0x1812308ae: sub r9, rbx
    r9 = v23601;

    // 0x1812308b1: sub r13, rbx
    r13 = v23591;

    // 0x1812308b4: mov rdi, r9
    rdi = v23631;

    // 0x1812308b7: mov rbx, qword ptr [rbp - 0x28]
    rbx = v21852;

    // 0x1812308bf: add rcx, rdi
    rcx = v23651;

    // 0x1812308c2: sub r13, rdi
    r13 = v23639;

    // 0x1812308c5: sub r9, rdi
    r9 = v23631;

    // 0x1812308cc: add rcx, r13
    rcx = v23679;

    // 0x1812308cf: sub r9, r13
    r9 = v23671;

    // 0x1812308d2: mov r14, qword ptr [rbp - 8]
    r14 = v21943;

    // 0x1812308d6: imul r9, r14
    r9 = v23691;

    // 0x1812308da: add r9, rcx
    r9 = v23701;

    // 0x1812308dd: mov r13, qword ptr [rbp - 0x60]
    r13 = v17589;

    // 0x1812308e8: sub r10, rsi
    r10 = v23430;

    // 0x1812308eb: mov rcx, r10
    rcx = v23726;

    // 0x1812308f2: mov r9, rax
    r9 = v23496;

    // 0x1812308f5: add rsi, rcx
    rsi = v23736;

    // 0x1812308f8: sub r8, rcx
    r8 = v23463;

    // 0x1812308fb: sub r10, rcx
    r10 = v23726;

    // 0x181230902: add rsi, r8
    rsi = v23766;

    // 0x181230905: sub r10, r8
    r10 = v23758;

    // 0x181230908: mov rax, qword ptr [rbp - 0x58]
    rax = v22036;

    // 0x18123090c: imul r10, rax
    r10 = v23778;

    // 0x181230910: add r10, rsi
    r10 = v23788;

    // 0x181230924: imul rcx, rax
    rcx = v23811;

    // 0x181230935: imul rsi, qword ptr [rbp - 0x138]
    rsi = v18514;

    // 0x181230944: mov rcx, qword ptr [rbp - 0x140]
    rcx = v18540;

    // 0x18123094b: sub rdx, rcx
    rdx = v23473;

    // 0x18123095b: imul rsi, qword ptr [rbp - 0x78]
    rsi = t155;

    // 0x181230960: add rsi, rcx
    rsi = v23862;

    // 0x181230963: sub r12, rsi
    r12 = t156;

    // 0x181230966: mov rcx, r12
    rcx = v23874;

    // 0x181230969: imul rcx, r15
    rcx = v23882;

    // 0x18123096d: mov r10, qword ptr [rbp - 0xa0]
    r10 = v18553;

    // 0x181230974: sub r10, rsi
    r10 = t157;

    // 0x181230977: sub r10, rcx
    r10 = t158;

    // 0x18123097a: sub r12, rcx
    r12 = t159;

    // 0x18123097d: add rcx, rsi
    rcx = t160;

    // 0x181230998: add rdx, rsi
    rdx = v23928;

    // 0x18123099b: imul rdx, r11
    rdx = t161;

    // 0x18123099f: sub rsi, rdx
    rsi = t162;

    // 0x1812309ac: lea r8, [rsi + rdi]
    r8 = t163;

    // 0x1812309b0: imul r8, r15
    r8 = v23952;

    // 0x1812309b4: sub rsi, r8
    rsi = t164;

    // 0x1812309c1: add r9, rsi
    r9 = t165;

    // 0x1812309c4: imul r9, rbx
    r9 = 0x0;

    // 0x1812309c8: imul rbx, r10
    rbx = 0x0;

    // 0x1812309cc: sub r12, rbx
    r12 = v23906;

    // 0x1812309cf: sub r10, rbx
    r10 = v23898;

    // 0x1812309d2: add rcx, rbx
    rcx = v23914;

    // 0x1812309d5: mov r11, qword ptr [rbp - 0x10]
    r11 = v21888;

    // 0x1812309d9: imul r12, r11
    r12 = v23984;

    // 0x1812309dd: sub r10, r12
    r10 = t166;

    // 0x1812309e0: add rcx, r12
    rcx = t167;

    // 0x1812309e3: imul r10, r14
    r10 = v24014;

    // 0x1812309e7: add rcx, r10
    rcx = t168;

    // 0x1812309ea: mov r12, r13
    r12 = v23713;

    // 0x1812309fe: mov rcx, qword ptr [rbp - 0x50]
    rcx = v21044;

    // 0x181230a0c: mov r10, rcx
    r10 = v24067;

    // 0x181230a1c: imul rax, r14
    rax = v24059;

    // 0x181230a20: add rcx, rax
    rcx = 0xb35d63acd0ef59dd;

    // 0x181230a2a: sub rsi, r9
    rsi = v23958;

    // 0x181230a2d: add rdi, rsi
    rdi = t169;

    // 0x1803e0f7e: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x1803e0f83;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t170;
    *(uint8_t*)0x7fff001fee4e = t171;
    *(uint8_t*)0x7fff001fee4d = t172;
    *(uint8_t*)0x7fff001fee4c = t173;
    *(uint8_t*)0x7fff001fee4b = t174;
    *(uint8_t*)0x7fff001fee4a = t175;
    *(uint8_t*)0x7fff001fee49 = t176;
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
    *(uint8_t*)0x7fff001fee7f = t177;
    *(uint8_t*)0x7fff001fee7e = t178;
    *(uint8_t*)0x7fff001fee7d = t179;
    *(uint8_t*)0x7fff001fee7c = t180;
    *(uint8_t*)0x7fff001fee7b = t181;
    *(uint8_t*)0x7fff001fee7a = t182;
    *(uint8_t*)0x7fff001fee79 = t183;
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
    *(uint8_t*)0x7fff001fee27 = t184;
    *(uint8_t*)0x7fff001fee26 = t185;
    *(uint8_t*)0x7fff001fee25 = t186;
    *(uint8_t*)0x7fff001fee24 = t187;
    *(uint8_t*)0x7fff001fee23 = t188;
    *(uint8_t*)0x7fff001fee22 = t189;
    *(uint8_t*)0x7fff001fee21 = t190;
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
    *(uint8_t*)0x7fff001feebf = t191;
    *(uint8_t*)0x7fff001feebe = t192;
    *(uint8_t*)0x7fff001feebd = t193;
    *(uint8_t*)0x7fff001feebc = t194;
    *(uint8_t*)0x7fff001feebb = t195;
    *(uint8_t*)0x7fff001feeba = t196;
    *(uint8_t*)0x7fff001feeb9 = t197;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t198;
    *(uint8_t*)0x7fff001feec6 = t199;
    *(uint8_t*)0x7fff001feec5 = t200;
    *(uint8_t*)0x7fff001feec4 = t201;
    *(uint8_t*)0x7fff001feec3 = t202;
    *(uint8_t*)0x7fff001feec2 = t203;
    *(uint8_t*)0x7fff001feec1 = t204;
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
    *(uint8_t*)0x7fff001feee7 = t205;
    *(uint8_t*)0x7fff001feee6 = t206;
    *(uint8_t*)0x7fff001feee5 = t207;
    *(uint8_t*)0x7fff001feee4 = t208;
    *(uint8_t*)0x7fff001feee3 = t209;
    *(uint8_t*)0x7fff001feee2 = t210;
    *(uint8_t*)0x7fff001feee1 = t211;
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
    *(uint8_t*)0x7fff001feeff = t212;
    *(uint8_t*)0x7fff001feefe = t213;
    *(uint8_t*)0x7fff001feefd = t214;
    *(uint8_t*)0x7fff001feefc = t215;
    *(uint8_t*)0x7fff001feefb = t216;
    *(uint8_t*)0x7fff001feefa = t217;
    *(uint8_t*)0x7fff001feef9 = t218;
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
    *(uint8_t*)0x7fff001fef0f = t219;
    *(uint8_t*)0x7fff001fef0e = t220;
    *(uint8_t*)0x7fff001fef0d = t221;
    *(uint8_t*)0x7fff001fef0c = t222;
    *(uint8_t*)0x7fff001fef0b = t223;
    *(uint8_t*)0x7fff001fef0a = t224;
    *(uint8_t*)0x7fff001fef09 = t225;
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
    *(uint8_t*)0x7fff001fef37 = t226;
    *(uint8_t*)0x7fff001fef36 = t227;
    *(uint8_t*)0x7fff001fef35 = t228;
    *(uint8_t*)0x7fff001fef34 = t229;
    *(uint8_t*)0x7fff001fef33 = t230;
    *(uint8_t*)0x7fff001fef32 = t231;
    *(uint8_t*)0x7fff001fef31 = t232;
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
    *(uint8_t*)0x7fff001fef67 = t233;
    *(uint8_t*)0x7fff001fef66 = t234;
    *(uint8_t*)0x7fff001fef65 = t235;
    *(uint8_t*)0x7fff001fef64 = t236;
    *(uint8_t*)0x7fff001fef63 = t237;
    *(uint8_t*)0x7fff001fef62 = t238;
    *(uint8_t*)0x7fff001fef61 = t239;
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
    *(uint8_t*)0x7fff001fef7f = t240;
    *(uint8_t*)0x7fff001fef7e = t241;
    *(uint8_t*)0x7fff001fef7d = t242;
    *(uint8_t*)0x7fff001fef7c = t243;
    *(uint8_t*)0x7fff001fef7b = t244;
    *(uint8_t*)0x7fff001fef7a = t245;
    *(uint8_t*)0x7fff001fef79 = t246;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t247;
    *(uint8_t*)0x7fff001fefbe = t248;
    *(uint8_t*)0x7fff001fefbd = t249;
    *(uint8_t*)0x7fff001fefbc = t250;
    *(uint8_t*)0x7fff001fefbb = t251;
    *(uint8_t*)0x7fff001fefba = t252;
    *(uint8_t*)0x7fff001fefb9 = t253;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e0f8d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f3013a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f3014b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18074bc5d: push rbp
    *(uint8_t*)0x7fff001fee37 = t247;
    *(uint8_t*)0x7fff001fee36 = t248;
    *(uint8_t*)0x7fff001fee35 = t249;
    *(uint8_t*)0x7fff001fee34 = t250;
    *(uint8_t*)0x7fff001fee33 = t251;
    *(uint8_t*)0x7fff001fee32 = t252;
    *(uint8_t*)0x7fff001fee31 = t253;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18074bc75: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x18074bc8b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x23a42feb7fb16313;

    // 0x18074bc9e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x23a42feb7fb16314;

    // 0x18074bca7: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2840;

    // 0x18074bcb3: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v2855;

    // 0x18074bcc7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x18074bd02: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v2927;

    // 0x18074bd1d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2957;

    // 0x18074bd2a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2970;

    // 0x18074bdaf: mov qword ptr [rbp - 0x118], rbx
    *(uint64_t*)0x7fff001fed18 = v3007;

    // 0x18074bde5: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v3124;

    // 0x18074be08: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t254;
    *(uint8_t*)0x7fff001fecae = t255;
    *(uint8_t*)0x7fff001fecad = t256;
    *(uint8_t*)0x7fff001fecac = t257;
    *(uint8_t*)0x7fff001fecab = t258;
    *(uint8_t*)0x7fff001fecaa = t259;
    *(uint8_t*)0x7fff001feca9 = t260;
    *(uint64_t*)0x7fff001feca8 = v3230;

    // 0x18074be51: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074be82: mov qword ptr [rbp - 0x160], r12
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x18074be8d: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3383;

    // 0x18074be99: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t261;
    *(uint8_t*)0x7fff001fecc6 = t262;
    *(uint8_t*)0x7fff001fecc5 = t263;
    *(uint8_t*)0x7fff001fecc4 = t264;
    *(uint8_t*)0x7fff001fecc3 = t265;
    *(uint8_t*)0x7fff001fecc2 = t266;
    *(uint8_t*)0x7fff001fecc1 = t267;
    *(uint64_t*)0x7fff001fecc0 = v3396;

    // 0x18074bea5: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec88 = v3409;

    // 0x18074beb1: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t268;
    *(uint8_t*)0x7fff001fecbe = t269;
    *(uint8_t*)0x7fff001fecbd = t270;
    *(uint8_t*)0x7fff001fecbc = t271;
    *(uint8_t*)0x7fff001fecbb = t272;
    *(uint8_t*)0x7fff001fecba = t273;
    *(uint8_t*)0x7fff001fecb9 = t274;
    *(uint64_t*)0x7fff001fecb8 = v3422;

    // 0x18074bec0: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t275;
    *(uint8_t*)0x7fff001fecb6 = t276;
    *(uint8_t*)0x7fff001fecb5 = t277;
    *(uint8_t*)0x7fff001fecb4 = t278;
    *(uint8_t*)0x7fff001fecb3 = t279;
    *(uint8_t*)0x7fff001fecb2 = t280;
    *(uint8_t*)0x7fff001fecb1 = t281;
    *(uint64_t*)0x7fff001fecb0 = v3435;

    // 0x18074becf: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t282;
    *(uint8_t*)0x7fff001feca6 = t283;
    *(uint8_t*)0x7fff001feca5 = t284;
    *(uint8_t*)0x7fff001feca4 = t285;
    *(uint8_t*)0x7fff001feca3 = t286;
    *(uint8_t*)0x7fff001feca2 = t287;
    *(uint8_t*)0x7fff001feca1 = t288;
    *(uint64_t*)0x7fff001feca0 = v3448;

    // 0x18074bede: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t289;
    *(uint8_t*)0x7fff001fec9e = t290;
    *(uint8_t*)0x7fff001fec9d = t291;
    *(uint8_t*)0x7fff001fec9c = t292;
    *(uint8_t*)0x7fff001fec9b = t293;
    *(uint8_t*)0x7fff001fec9a = t294;
    *(uint8_t*)0x7fff001fec99 = t295;
    *(uint64_t*)0x7fff001fec98 = v3461;

    // 0x18074c014: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3476;

    // 0x18074c01e: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x8;

    // 0x18074c02b: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c03f: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c07d: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4028;

    // 0x18074c105: mov qword ptr [rcx + rax], r12
    *(uint64_t*)0x7fff001fec70 = v4087;

    // 0x18074c12f: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v4124;

    // 0x18074c152: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v4114;

    // 0x18074c1de: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4439;

    // 0x18074c1ef: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v4316;

    // 0x18074c215: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v4412;

    // 0x18074c22b: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4548;

    // 0x18074c275: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c27c: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4652;

    // 0x18074c28a: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4669;

    // 0x18074c2a4: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4710;

    // 0x18074c2ec: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4796;

    // 0x18074c2f7: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4815;

    // 0x18074c30b: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v4832;

    // 0x18074c31f: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4852;

    // 0x18074c32c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4873;

    // 0x18074c334: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4892;

    // 0x18074c345: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x18074c35e: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v4087;

    // 0x18074c369: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v4953;

    // 0x18074c372: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c390: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c399: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c3c2: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v5084;

    // 0x18074c3f5: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5137;

    // 0x18074c413: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5166;

    // 0x18074c421: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5208;

    // 0x18074c438: mov dword ptr [rbp - 0xe4], r9d
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x18074c444: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5285;

    // 0x18074c45b: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5327;

    // 0x18074c477: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v5362;

    // 0x18074c494: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18074c4a6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5117;

    // 0x18074c4c8: mov dword ptr [rbp - 0xec], edx
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x18074c4d1: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v5517;

    // 0x18074c4f5: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v5571;

    // 0x18074c509: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c50e: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v5623;

    // 0x18074c524: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c55a: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18074c576: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c583: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c5a1: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c611: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c624: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c62d: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c663: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c674: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c6b6: cmp dword ptr [rbp - 0xec], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c6df: cmp edi, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c6e5: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v6344;

    // 0x18074c6f5: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c701: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v6405;

    // 0x18074c71a: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v6442;

    // 0x18074c72e: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v6478;

    // 0x18074c745: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x2;

    // 0x18074c74d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v6531;

    // 0x18074c756: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c8ed: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7051;

    // 0x18074c8fa: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v7080;

    // 0x18074c91c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7110;

    // 0x18074c998: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v7250;

    // 0x18074ca6d: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v7487;

    // 0x18074ca74: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v7282;

    // 0x18074ca81: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7515;

    // 0x18074caca: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa050fee9bee36c13;

    // 0x18074cada: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7628;

    // 0x18074cb10: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v7706;

    // 0x18074cbf6: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v7966;

    // 0x18074cc05: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7993;

    // 0x18074cc0c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8006;

    // 0x18074cc50: movups xmmword ptr [rcx + r14], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x18074cc6e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xba5d36147b235b9;

    // 0x18074ccef: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8278;

    // 0x18074cd16: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v8339;

    // 0x18074cd1d: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v8358;

    // 0x18074cd45: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074cd4c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18074cd75: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074cdd3: cmp dword ptr [rbp - 0xf0], ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18074cddf: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18074cdf7: mov qword ptr [r9 + rcx], rdi
    *(uint8_t*)0x7fff001fec77 = 0x7b;
    *(uint8_t*)0x7fff001fec76 = 0x1f;
    *(uint8_t*)0x7fff001fec75 = 0xa3;
    *(uint8_t*)0x7fff001fec74 = 0xb6;
    *(uint8_t*)0x7fff001fec73 = 0x4a;
    *(uint8_t*)0x7fff001fec72 = 0xd8;
    *(uint8_t*)0x7fff001fec71 = 0x48;
    *(uint64_t*)0x7fff001fec70 = v8699;

    // 0x18074ce18: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074ce2c: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074ce64: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v8254;

    // 0x18074ce7f: mov qword ptr [r15], r11
    *(uint64_t*)0x7fff001fee40 = v8358;

    // 0x18074ce82: mov qword ptr [r15 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t296;
    *(uint8_t*)0x7fff001fee7e = t297;
    *(uint8_t*)0x7fff001fee7d = t298;
    *(uint8_t*)0x7fff001fee7c = t299;
    *(uint8_t*)0x7fff001fee7b = t300;
    *(uint8_t*)0x7fff001fee7a = t301;
    *(uint8_t*)0x7fff001fee79 = t302;
    *(uint64_t*)0x7fff001fee78 = v8915;

    // 0x18074cec3: mov qword ptr [r15 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t303;
    *(uint8_t*)0x7fff001feebe = t304;
    *(uint8_t*)0x7fff001feebd = t305;
    *(uint8_t*)0x7fff001feebc = t306;
    *(uint8_t*)0x7fff001feebb = t307;
    *(uint8_t*)0x7fff001feeba = t308;
    *(uint8_t*)0x7fff001feeb9 = t309;
    *(uint64_t*)0x7fff001feeb8 = v9014;

    // 0x18074cee0: cmp ecx, 0x29
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074cef7: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074cf8d: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t310;
    *(uint8_t*)0x7fff001feec6 = t311;
    *(uint8_t*)0x7fff001feec5 = t312;
    *(uint8_t*)0x7fff001feec4 = t313;
    *(uint8_t*)0x7fff001feec3 = t314;
    *(uint8_t*)0x7fff001feec2 = t315;
    *(uint8_t*)0x7fff001feec1 = t316;
    *(uint64_t*)0x7fff001feec0 = v9301;

    // 0x18074cfc6: mov qword ptr [r15 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t317;
    *(uint8_t*)0x7fff001fef0e = t318;
    *(uint8_t*)0x7fff001fef0d = t319;
    *(uint8_t*)0x7fff001fef0c = t320;
    *(uint8_t*)0x7fff001fef0b = t321;
    *(uint8_t*)0x7fff001fef0a = t322;
    *(uint8_t*)0x7fff001fef09 = t323;
    *(uint64_t*)0x7fff001fef08 = v9391;

    // 0x18074d006: mov qword ptr [r15 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v9463;

    // 0x18074d10f: mov qword ptr [r15 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v9764;

    // 0x18074d166: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9867;

    // 0x18074d18b: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x39;
    *(uint8_t*)0x7fff001fefe1 = 0x5b;
    *(uint64_t*)0x7fff001fefe0 = v9908;

    // 0x1812a5967: push rbp
    *(uint8_t*)0x7fff001fee37 = t324;
    *(uint8_t*)0x7fff001fee36 = t325;
    *(uint8_t*)0x7fff001fee35 = t326;
    *(uint8_t*)0x7fff001fee34 = t327;
    *(uint8_t*)0x7fff001fee33 = t328;
    *(uint8_t*)0x7fff001fee32 = t329;
    *(uint8_t*)0x7fff001fee31 = t330;
    *(uint64_t*)0x7fff001fee30 = v10075;

    // 0x1812a5976: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v10102;

    // 0x1812a5982: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t331;
    *(uint8_t*)0x7fff001fecd6 = t332;
    *(uint8_t*)0x7fff001fecd5 = t333;
    *(uint8_t*)0x7fff001fecd4 = t334;
    *(uint8_t*)0x7fff001fecd3 = t335;
    *(uint8_t*)0x7fff001fecd2 = t336;
    *(uint8_t*)0x7fff001fecd1 = t337;
    *(uint64_t*)0x7fff001fecd0 = v10115;

    // 0x1812a598e: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint8_t*)0x7fff001fec83 = 0x7f;
    *(uint8_t*)0x7fff001fec82 = 0xff;
    *(uint8_t*)0x7fff001fec81 = 0xb6;
    *(uint64_t*)0x7fff001fec80 = v10128;

    // 0x1812a599a: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t338;
    *(uint8_t*)0x7fff001fecbe = t339;
    *(uint8_t*)0x7fff001fecbd = t340;
    *(uint8_t*)0x7fff001fecbc = t341;
    *(uint8_t*)0x7fff001fecbb = t342;
    *(uint8_t*)0x7fff001fecba = t343;
    *(uint8_t*)0x7fff001fecb9 = t344;
    *(uint64_t*)0x7fff001fecb8 = v10141;

    // 0x1812a59a9: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t345;
    *(uint8_t*)0x7fff001fecb6 = t346;
    *(uint8_t*)0x7fff001fecb5 = t347;
    *(uint8_t*)0x7fff001fecb4 = t348;
    *(uint8_t*)0x7fff001fecb3 = t349;
    *(uint8_t*)0x7fff001fecb2 = t350;
    *(uint8_t*)0x7fff001fecb1 = t351;
    *(uint64_t*)0x7fff001fecb0 = v10154;

    // 0x1812a59d1: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb19effe02b60cf82;

    // 0x1812a5a2b: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t352;
    *(uint8_t*)0x7fff001fecce = t353;
    *(uint8_t*)0x7fff001feccd = t354;
    *(uint8_t*)0x7fff001feccc = t355;
    *(uint8_t*)0x7fff001feccb = t356;
    *(uint8_t*)0x7fff001fecca = t357;
    *(uint8_t*)0x7fff001fecc9 = t358;
    *(uint64_t*)0x7fff001fecc8 = v10270;

    // 0x1812a5a3a: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t359;
    *(uint8_t*)0x7fff001feca6 = t360;
    *(uint8_t*)0x7fff001feca5 = t361;
    *(uint8_t*)0x7fff001feca4 = t362;
    *(uint8_t*)0x7fff001feca3 = t363;
    *(uint8_t*)0x7fff001feca2 = t364;
    *(uint8_t*)0x7fff001feca1 = t365;
    *(uint64_t*)0x7fff001feca0 = v10283;

    // 0x1812a5a49: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v10296;

    // 0x1812a5a58: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t366;
    *(uint8_t*)0x7fff001fec8e = t367;
    *(uint8_t*)0x7fff001fec8d = t368;
    *(uint8_t*)0x7fff001fec8c = t369;
    *(uint8_t*)0x7fff001fec8b = t370;
    *(uint8_t*)0x7fff001fec8a = t371;
    *(uint8_t*)0x7fff001fec89 = t372;
    *(uint64_t*)0x7fff001fec88 = v10309;

    // 0x1812a5a67: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v10322;

    // 0x1812a5a80: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint64_t*)0x7fff001ff130 = v10262;

    // 0x1812a5ad2: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint64_t*)0x7fff001ff138 = v10410;

    // 0x1812a5af7: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v10197;

    // 0x1812a5b18: mov word ptr [rsi + rcx], ax
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint16_t*)0x7fff001ff120 = 0x0;

    // 0x1812a5b4a: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v10199;

    // 0x1812a5b79: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v10595;

    // 0x1812a5b93: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10628;

    // 0x1812a5c87: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v10593;

    // 0x1812a5c91: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x35;
    *(uint8_t*)0x7fff001fecc6 = 0x2d;
    *(uint8_t*)0x7fff001fecc5 = 0xd0;
    *(uint8_t*)0x7fff001fecc4 = 0x7c;
    *(uint8_t*)0x7fff001fecc3 = 0xb9;
    *(uint8_t*)0x7fff001fecc2 = 0xeb;
    *(uint8_t*)0x7fff001fecc1 = 0x2a;
    *(uint64_t*)0x7fff001fecc0 = v10921;

    // 0x1812a5ca5: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xa7;
    *(uint8_t*)0x7fff001fecae = 0x19;
    *(uint8_t*)0x7fff001fecad = 0xfe;
    *(uint8_t*)0x7fff001fecac = 0xed;
    *(uint8_t*)0x7fff001fecab = 0x99;
    *(uint8_t*)0x7fff001fecaa = 0x91;
    *(uint8_t*)0x7fff001feca9 = 0x93;
    *(uint64_t*)0x7fff001feca8 = v10941;

    // 0x1812a5caf: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = t373;
    *(uint8_t*)0x7fff001fecde = t374;
    *(uint8_t*)0x7fff001fecdd = t375;
    *(uint8_t*)0x7fff001fecdc = t376;
    *(uint8_t*)0x7fff001fecdb = t377;
    *(uint8_t*)0x7fff001fecda = t378;
    *(uint8_t*)0x7fff001fecd9 = t379;
    *(uint64_t*)0x7fff001fecd8 = v10960;

    // 0x1812a5cc9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10991;

    // 0x1812a5cdd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v11015;

    // 0x1812a5cf5: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1812a5cff: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a5d3b: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v10065;

    // 0x1812a5e38: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v11475;

    // 0x1812a5e57: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v11505;

    // 0x1812a5e6c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v11527;

    // 0x1812a5e72: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v11549;

    // 0x1812a5e80: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11569;

    // 0x1812a5e8a: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a5ea7: cmp ebx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a5eb6: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a5ec8: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a5efc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v11807;

    // 0x1812a5f37: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11888;

    // 0x1812a5f60: cmp ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a5f73: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v11959;

    // 0x1812a5f7d: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v10987;

    // 0x1812a5fdc: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v12108;

    // 0x1812a6027: cmp r15, r11
    *(bytes<0>*)<sym> = v12018;

    // 0x1812a605d: cmp r12, r11
    *(bytes<0>*)<sym> = v12138;

    // 0x1812a6068: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a607e: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v12350;

    // 0x1812a6090: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v12384;

    // 0x1812a609b: mov qword ptr [rbp - 0x140], r10
    *(uint64_t*)0x7fff001fecf0 = v12403;

    // 0x1812a60b3: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v12425;

    // 0x1812a60bc: cmp rdx, rcx
    *(bytes<0>*)<sym> = v12384;

    // 0x1812a60c2: mov dword ptr [rbp - 0xdc], ebx
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1812a60d3: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12477;

    // 0x1812a60da: cmp rcx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a60e3: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v12505;

    // 0x1812a61f2: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v12859;

    // 0x1812a6208: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v12879;

    // 0x1812a622e: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v12915;

    // 0x1812a6237: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6256: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6265: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a62a3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v13074;

    // 0x1812a62b3: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v13124;

    // 0x1812a62be: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v13144;

    // 0x1812a62df: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v13212;

    // 0x1812a62e9: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v13231;

    // 0x1812a6306: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v13254;

    // 0x1812a630d: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1812a6318: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v13294;

    // 0x1812a6325: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13322;

    // 0x1812a6334: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v13315;

    // 0x1812a633f: mov dword ptr [rbp - 0xd0], r15d
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1812a634e: mov dword ptr [rbp - 0x80], r11d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1812a6358: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13407;

    // 0x1812a6365: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v13427;

    // 0x1812a6375: mov dword ptr [rbp - 0xcc], esi
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1812a6385: mov dword ptr [rbp - 0xd8], ebx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1812a63a3: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a63a9: mov dword ptr [rbp - 0xc4], r9d
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1812a63bd: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a63c4: mov dword ptr [rbp - 0xc0], esi
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1812a63d8: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1812a6403: mov dword ptr [rbp - 0x78], edi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1812a6411: mov dword ptr [rbp - 0xd4], esi
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1812a6428: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6435: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a645a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v13790;

    // 0x1812a646c: shr dword ptr [rbp - 0x70], 0xb
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1812a6484: mov dword ptr [rbp - 8], esi
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1812a648e: mov dword ptr [rbp - 0xbc], esi
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1812a6496: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a64ac: cmp r13d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a64d4: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6524: cmp ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6529: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6535: cmp eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6568: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v14205;

    // 0x1812a6577: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1812a657f: cmp dword ptr [rbp - 0xd8], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6596: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v14266;

    // 0x1812a659c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v14281;

    // 0x1812a65ad: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v14316;

    // 0x1812a65c4: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1812a65c9: cmp edi, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a65d1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14373;

    // 0x1812a65d7: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a65f0: cmp eax, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a65f9: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v14441;

    // 0x1812a6602: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6607: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v14475;

    // 0x1812a660f: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v14496;

    // 0x1812a67f9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v15087;

    // 0x1812a6863: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x364d813bf472761c;

    // 0x1812a6965: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v15257;

    // 0x1812a698c: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v15530;

    // 0x1812a6997: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v15555;

    // 0x1812a699e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v15568;

    // 0x1812a69eb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd2fc1b949e78f0e8;

    // 0x1812a6a37: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v15735;

    // 0x1812a6a48: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v15764;

    // 0x1812a6a9d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v15883;

    // 0x1812a6aa8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v15900;

    // 0x1812a6acd: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6ae0: cmp rax, rdi
    *(bytes<0>*)<sym> = v15950;

    // 0x1812a6b0a: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1812a6b14: cmp rsi, r8
    *(bytes<0>*)<sym> = v16025;

    // 0x1812a6b3a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v16127;

    // 0x1812a6b7b: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6b83: cmp r8d, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1812a6bb1: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6c06: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6c0d: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1812a6c3e: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6ced: cmp rax, qword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = v16822;

    // 0x1812a6d54: cmp eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x29;

    // 0x1812a6d6a: cmp edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6d78: mov qword ptr [r10], rcx
    *(uint64_t*)0x7fff001fee40 = v16990;

    // 0x1812a6d7b: mov qword ptr [r10 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t380;
    *(uint8_t*)0x7fff001fee7e = t381;
    *(uint8_t*)0x7fff001fee7d = t382;
    *(uint8_t*)0x7fff001fee7c = t383;
    *(uint8_t*)0x7fff001fee7b = t384;
    *(uint8_t*)0x7fff001fee7a = t385;
    *(uint8_t*)0x7fff001fee79 = t386;
    *(uint64_t*)0x7fff001fee78 = v16706;

    // 0x1812a6d7f: mov qword ptr [r10 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t387;
    *(uint8_t*)0x7fff001feebe = t388;
    *(uint8_t*)0x7fff001feebd = t389;
    *(uint8_t*)0x7fff001feebc = t390;
    *(uint8_t*)0x7fff001feebb = t391;
    *(uint8_t*)0x7fff001feeba = t392;
    *(uint8_t*)0x7fff001feeb9 = t393;
    *(uint64_t*)0x7fff001feeb8 = v16792;

    // 0x1812a6dfc: mov qword ptr [r10 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t394;
    *(uint8_t*)0x7fff001feec6 = t395;
    *(uint8_t*)0x7fff001feec5 = t396;
    *(uint8_t*)0x7fff001feec4 = t397;
    *(uint8_t*)0x7fff001feec3 = t398;
    *(uint8_t*)0x7fff001feec2 = t399;
    *(uint8_t*)0x7fff001feec1 = t400;
    *(uint64_t*)0x7fff001feec0 = v17196;

    // 0x1812a6eb2: mov qword ptr [r8 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t401;
    *(uint8_t*)0x7fff001fef0e = t402;
    *(uint8_t*)0x7fff001fef0d = t403;
    *(uint8_t*)0x7fff001fef0c = t404;
    *(uint8_t*)0x7fff001fef0b = t405;
    *(uint8_t*)0x7fff001fef0a = t406;
    *(uint8_t*)0x7fff001fef09 = t407;
    *(uint64_t*)0x7fff001fef08 = v17441;

    // 0x1812a6f13: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v17574;

    // 0x1812a6f39: mov qword ptr [r8 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t408;
    *(uint8_t*)0x7fff001fef66 = t409;
    *(uint8_t*)0x7fff001fef65 = t410;
    *(uint8_t*)0x7fff001fef64 = t411;
    *(uint8_t*)0x7fff001fef63 = t412;
    *(uint8_t*)0x7fff001fef62 = t413;
    *(uint8_t*)0x7fff001fef61 = t414;
    *(uint64_t*)0x7fff001fef60 = v17603;

    // 0x1812a6f50: mov qword ptr [r8 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v17646;

    // 0x1812a6f9c: mov qword ptr [r8 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v17715;

    // 0x18122f806: push rbp
    *(uint8_t*)0x7fff001fee37 = t415;
    *(uint8_t*)0x7fff001fee36 = t416;
    *(uint8_t*)0x7fff001fee35 = t417;
    *(uint8_t*)0x7fff001fee34 = t418;
    *(uint8_t*)0x7fff001fee33 = t419;
    *(uint8_t*)0x7fff001fee32 = t420;
    *(uint8_t*)0x7fff001fee31 = t421;
    *(uint64_t*)0x7fff001fee30 = v17906;

    // 0x18122f814: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v17589;

    // 0x18122f834: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3b7be6e9b08ea6c0;

    // 0x18122f83e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v17967;

    // 0x18122f857: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x98;
    *(uint8_t*)0x7fff001fed8e = 0x2d;
    *(uint8_t*)0x7fff001fed8d = 0x2c;
    *(uint8_t*)0x7fff001fed8c = 0xb7;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0xc7;
    *(uint8_t*)0x7fff001fed89 = 0x72;
    *(uint64_t*)0x7fff001fed88 = v17948;

    // 0x18122f92b: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v18085;

    // 0x18122f94f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3209f504ebf975c5;

    // 0x18122f956: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v18300;

    // 0x18122f975: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v18331;

    // 0x18122f990: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v18360;

    // 0x18122f9b5: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v18404;

    // 0x18122f9bf: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xc5;
    *(uint8_t*)0x7fff001fed86 = 0x9a;
    *(uint8_t*)0x7fff001fed85 = 0x9d;
    *(uint8_t*)0x7fff001fed84 = 0xa5;
    *(uint8_t*)0x7fff001fed83 = 0x7d;
    *(uint8_t*)0x7fff001fed82 = 0x5b;
    *(uint8_t*)0x7fff001fed81 = 0xdb;
    *(uint64_t*)0x7fff001fed80 = v18423;

    // 0x18122f9ca: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t422;
    *(uint8_t*)0x7fff001fedde = t423;
    *(uint8_t*)0x7fff001feddd = t424;
    *(uint8_t*)0x7fff001feddc = t425;
    *(uint8_t*)0x7fff001feddb = t426;
    *(uint8_t*)0x7fff001fedda = t427;
    *(uint8_t*)0x7fff001fedd9 = t428;
    *(uint64_t*)0x7fff001fedd8 = v18436;

    // 0x18122f9d2: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t429;
    *(uint8_t*)0x7fff001fed2e = t430;
    *(uint8_t*)0x7fff001fed2d = t431;
    *(uint8_t*)0x7fff001fed2c = t432;
    *(uint8_t*)0x7fff001fed2b = t433;
    *(uint8_t*)0x7fff001fed2a = t434;
    *(uint8_t*)0x7fff001fed29 = t435;
    *(uint64_t*)0x7fff001fed28 = v18449;

    // 0x18122f9dd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t436;
    *(uint8_t*)0x7fff001feda6 = t437;
    *(uint8_t*)0x7fff001feda5 = t438;
    *(uint8_t*)0x7fff001feda4 = t439;
    *(uint8_t*)0x7fff001feda3 = t440;
    *(uint8_t*)0x7fff001feda2 = t441;
    *(uint8_t*)0x7fff001feda1 = t442;
    *(uint64_t*)0x7fff001feda0 = v18462;

    // 0x18122f9eb: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t443;
    *(uint8_t*)0x7fff001fed0e = t444;
    *(uint8_t*)0x7fff001fed0d = t445;
    *(uint8_t*)0x7fff001fed0c = t446;
    *(uint8_t*)0x7fff001fed0b = t447;
    *(uint8_t*)0x7fff001fed0a = t448;
    *(uint8_t*)0x7fff001fed09 = t449;
    *(uint64_t*)0x7fff001fed08 = v18475;

    // 0x18122f9f9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18488;

    // 0x18122fa07: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t450;
    *(uint8_t*)0x7fff001fed06 = t451;
    *(uint8_t*)0x7fff001fed05 = t452;
    *(uint8_t*)0x7fff001fed04 = t453;
    *(uint8_t*)0x7fff001fed03 = t454;
    *(uint8_t*)0x7fff001fed02 = t455;
    *(uint8_t*)0x7fff001fed01 = t456;
    *(uint64_t*)0x7fff001fed00 = v18501;

    // 0x18122fa15: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t457;
    *(uint8_t*)0x7fff001fecfe = t458;
    *(uint8_t*)0x7fff001fecfd = t459;
    *(uint8_t*)0x7fff001fecfc = t460;
    *(uint8_t*)0x7fff001fecfb = t461;
    *(uint8_t*)0x7fff001fecfa = t462;
    *(uint8_t*)0x7fff001fecf9 = t463;
    *(uint64_t*)0x7fff001fecf8 = v18514;

    // 0x18122fa23: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t464;
    *(uint8_t*)0x7fff001fed26 = t465;
    *(uint8_t*)0x7fff001fed25 = t466;
    *(uint8_t*)0x7fff001fed24 = t467;
    *(uint8_t*)0x7fff001fed23 = t468;
    *(uint8_t*)0x7fff001fed22 = t469;
    *(uint8_t*)0x7fff001fed21 = t470;
    *(uint64_t*)0x7fff001fed20 = v18527;

    // 0x18122fa31: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v18540;

    // 0x18122fa5d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x130;

    // 0x18122fb7d: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v18635;

    // 0x18122fb8b: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18402;

    // 0x18122fb9f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v18963;

    // 0x18122fbb3: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v18987;

    // 0x18122fbc9: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v18553;

    // 0x18122fbd3: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18122fbde: cmp r8, rdx
    *(bytes<0>*)<sym> = v19043;

    // 0x18122fc26: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v19193;

    // 0x18122fc50: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v17982;

    // 0x18122fc58: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x18122fc6b: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v19289;

    // 0x18122fc97: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x18122fc9f: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xfffffffffd;

    // 0x18122fcb3: cmp r8, r9
    *(bytes<0>*)<sym> = 0x1000;

    // 0x18122fcd0: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0x9f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xfc;
    *(uint64_t*)0x7fff001fed38 = v19479;

    // 0x18122fcda: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xfc;
    *(uint64_t*)0x7fff001fed30 = v19498;

    // 0x18122fce3: cmp rdx, r11
    *(bytes<0>*)<sym> = 0xffffff0000000400;

    // 0x18122fce9: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v19531;

    // 0x18122fcf0: cmp r8, 1
    *(bytes<0>*)<sym> = 0xfffffffbff;

    // 0x18122fcfb: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v19560;

    // 0x18122fd06: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v19579;

    // 0x18122fe18: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19927;

    // 0x18122fe29: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v19947;

    // 0x18122fe2d: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v19280;

    // 0x18122fe56: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x2;

    // 0x18122fea0: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v20067;

    // 0x18122feb5: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v20133;

    // 0x18122ff18: cmp rdi, rsi
    *(bytes<0>*)<sym> = v20057;

    // 0x18122ff45: cmp r15, rsi
    *(bytes<0>*)<sym> = v20207;

    // 0x18122ff4b: cmp r12, r15
    *(bytes<0>*)<sym> = v20214;

    // 0x18122ff5f: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v20402;

    // 0x18122ff7c: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20392;

    // 0x18122ff89: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v20452;

    // 0x18122ff9b: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20483;

    // 0x18122ffaa: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v20424;

    // 0x18122ffb1: cmp r11, rsi
    *(bytes<0>*)<sym> = v20392;

    // 0x18122ffb7: mov dword ptr [rbp - 0x7c], ebx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x18122ffba: cmp rdx, rsi
    *(bytes<0>*)<sym> = v20459;

    // 0x18122ffc1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v20560;

    // 0x181230158: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x82;
    *(uint8_t*)0x7fff001fede6 = 0x58;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x25;
    *(uint8_t*)0x7fff001fede3 = 0x28;
    *(uint8_t*)0x7fff001fede2 = 0xf1;
    *(uint8_t*)0x7fff001fede1 = 0x8f;
    *(uint64_t*)0x7fff001fede0 = v21044;

    // 0x18123023d: and ecx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x181230242: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t472;
    *(uint8_t*)0x7fff001fee16 = t473;
    *(uint8_t*)0x7fff001fee15 = t474;
    *(uint8_t*)0x7fff001fee14 = t475;
    *(uint8_t*)0x7fff001fee13 = t476;
    *(uint8_t*)0x7fff001fee12 = t477;
    *(uint8_t*)0x7fff001fee11 = t478;
    *(uint64_t*)0x7fff001fee10 = v21311;

    // 0x181230343: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21612;

    // 0x18123039e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x273076f4b1a53b1a;

    // 0x1812303c0: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21421;

    // 0x181230421: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21888;

    // 0x181230451: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v21943;

    // 0x18123045b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t479;
    *(uint8_t*)0x7fff001fedf6 = t480;
    *(uint8_t*)0x7fff001fedf5 = t481;
    *(uint8_t*)0x7fff001fedf4 = t482;
    *(uint8_t*)0x7fff001fedf3 = t483;
    *(uint8_t*)0x7fff001fedf2 = t484;
    *(uint8_t*)0x7fff001fedf1 = t485;
    *(uint64_t*)0x7fff001fedf0 = v21960;

    // 0x18123048e: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22036;

    // 0x181230495: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21852;

    // 0x1812304c7: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1812304ce: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x1ff;

    // 0x18123050b: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x400;

    // 0x181230512: cmp rdi, rsi
    *(bytes<0>*)<sym> = v22214;

    // 0x181230519: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t486;
    *(uint8_t*)0x7fff001fee46 = t487;
    *(uint8_t*)0x7fff001fee45 = t488;
    *(uint8_t*)0x7fff001fee44 = t489;
    *(uint8_t*)0x7fff001fee43 = t490;
    *(uint8_t*)0x7fff001fee42 = t491;
    *(uint8_t*)0x7fff001fee41 = t492;
    *(uint64_t*)0x7fff001fee40 = v21968;

    // 0x181230520: mov qword ptr [rax + 8], r15
    *(uint8_t*)0x7fff001fee4f = t493;
    *(uint8_t*)0x7fff001fee4e = t494;
    *(uint8_t*)0x7fff001fee4d = t495;
    *(uint8_t*)0x7fff001fee4c = t496;
    *(uint8_t*)0x7fff001fee4b = t497;
    *(uint8_t*)0x7fff001fee4a = t498;
    *(uint8_t*)0x7fff001fee49 = t499;
    *(uint64_t*)0x7fff001fee48 = v22078;

    // 0x1812305ae: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x2;

    // 0x1812305b4: cmp rdi, r14
    *(bytes<0>*)<sym> = 0x1ff;

    // 0x1812305fc: mov qword ptr [r15 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t500;
    *(uint8_t*)0x7fff001fee7e = t501;
    *(uint8_t*)0x7fff001fee7d = t502;
    *(uint8_t*)0x7fff001fee7c = t503;
    *(uint8_t*)0x7fff001fee7b = t504;
    *(uint8_t*)0x7fff001fee7a = t505;
    *(uint8_t*)0x7fff001fee79 = t506;
    *(uint64_t*)0x7fff001fee78 = v22634;

    // 0x181230644: and edi, 0x4e33fd
    *(bytes<0>*)<sym> = t507;

    // 0x18123064a: cmp rdx, rax
    *(bytes<0>*)<sym> = t508;

    // 0x18123064d: adc esi, 0
    *(bytes<0>*)<sym> = t509;

    // 0x181230653: cmp rdx, rcx
    *(bytes<0>*)<sym> = t510;

    // 0x181230656: sbb esi, edi
    *(bytes<0>*)<sym> = t511;

    // 0x181230658: add esi, 0xffa719fe
    *(bytes<0>*)<sym> = t512;

    // 0x1812306af: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t513;
    *(uint8_t*)0x7fff001fedbe = t514;
    *(uint8_t*)0x7fff001fedbd = t515;
    *(uint8_t*)0x7fff001fedbc = t516;
    *(uint8_t*)0x7fff001fedbb = t517;
    *(uint8_t*)0x7fff001fedba = t518;
    *(uint8_t*)0x7fff001fedb9 = t519;
    *(uint64_t*)0x7fff001fedb8 = v22856;

    // 0x1812306ff: mov qword ptr [r15 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t520;
    *(uint8_t*)0x7fff001feebe = t521;
    *(uint8_t*)0x7fff001feebd = t522;
    *(uint8_t*)0x7fff001feebc = t523;
    *(uint8_t*)0x7fff001feebb = t524;
    *(uint8_t*)0x7fff001feeba = t525;
    *(uint8_t*)0x7fff001feeb9 = t526;
    *(uint64_t*)0x7fff001feeb8 = v22999;

    // 0x181230711: cmp rcx, 0x27
    *(bytes<0>*)<sym> = 0xfffffffc02;

    // 0x18123078b: cmp rcx, qword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = v23162;

    // 0x18123081a: mov qword ptr [r15 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t527;
    *(uint8_t*)0x7fff001feec6 = t528;
    *(uint8_t*)0x7fff001feec5 = t529;
    *(uint8_t*)0x7fff001feec4 = t530;
    *(uint8_t*)0x7fff001feec3 = t531;
    *(uint8_t*)0x7fff001feec2 = t532;
    *(uint8_t*)0x7fff001feec1 = t533;
    *(uint64_t*)0x7fff001feec0 = v23411;

    // 0x1812308e1: mov qword ptr [r13 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t534;
    *(uint8_t*)0x7fff001fef0e = t535;
    *(uint8_t*)0x7fff001fef0d = t536;
    *(uint8_t*)0x7fff001fef0c = t537;
    *(uint8_t*)0x7fff001fef0b = t538;
    *(uint8_t*)0x7fff001fef0a = t539;
    *(uint8_t*)0x7fff001fef09 = t540;
    *(uint64_t*)0x7fff001fef08 = v23705;

    // 0x181230913: mov qword ptr [r13 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v23792;

    // 0x18123093d: mov qword ptr [r13 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t541;
    *(uint8_t*)0x7fff001fef66 = t542;
    *(uint8_t*)0x7fff001fef65 = t543;
    *(uint8_t*)0x7fff001fef64 = t544;
    *(uint8_t*)0x7fff001fef63 = t545;
    *(uint8_t*)0x7fff001fef62 = t546;
    *(uint8_t*)0x7fff001fef61 = t547;
    *(uint64_t*)0x7fff001fef60 = v23827;

    // 0x1812309ed: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t548;
    *(uint8_t*)0x7fff001fefb6 = t549;
    *(uint8_t*)0x7fff001fefb5 = t550;
    *(uint8_t*)0x7fff001fefb4 = t551;
    *(uint8_t*)0x7fff001fefb3 = t552;
    *(uint8_t*)0x7fff001fefb2 = t553;
    *(uint8_t*)0x7fff001fefb1 = t554;
    *(uint64_t*)0x7fff001fefb0 = v24034;

    // 0x181230a23: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xb3;
    *(uint8_t*)0x7fff001fefde = 0x5d;
    *(uint8_t*)0x7fff001fefdd = 0x63;
    *(uint8_t*)0x7fff001fefdc = 0xac;
    *(uint8_t*)0x7fff001fefdb = 0xd0;
    *(uint8_t*)0x7fff001fefda = 0xef;
    *(uint8_t*)0x7fff001fefd9 = 0x59;
    *(uint64_t*)0x7fff001fefd8 = v24091;
```
