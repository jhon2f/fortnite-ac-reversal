# Devirtualized pseudocode — chain driver_1403a0f1d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a0f1d` |
| seed | `0x3a315f5ac81f2ca7` |
| insns_emulated | `3255` |
| expected_insns | `3194` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14044822f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2883 |
| raw mem_writes | 3045 |
| stmts after lifting | 5928 |
| constant-only writes before fold | 4128 |
| constant-only writes after fold  | 4128 |
| byte-stores coalesced | 342 |
| stmts killed by DCE | 3191 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0e0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v4499 - v4501)
    t3 = (v6665 - v6642)
    t4 = (v6675 + v6642)
    t5 = (v6711 - v6709)
    t6 = (v6721 + v6709)
    t7 = concat(extract<63:8>(v6725), 0x0)
    t8 = (v7032 - v7034)
    t9 = (v7044 + v7034)
   t10 = (v7067 - v7069)
   t11 = (v7079 + v7069)
   t12 = (v7102 - v7011)
   t13 = (v7112 + v7011)
   t14 = (v7357 - v7359)
   t15 = (v7369 + v7359)
   t16 = (v7392 - v7069)
   t17 = (v7406 + v7394)
   t18 = (v7429 - v7431)
   t19 = (v7441 + v7431)
   t20 = (v7464 - v7466)
   t21 = (v7466 + v7485)
   t22 = -(v7485)
   t23 = (v7468 - v7485)
   t24 = (v7570 - v7572)
   t25 = (v7582 + v7572)
   t26 = (v7605 - v7607)
   t27 = (v7617 + v7607)
   t28 = (v9631 - v9633)
   t29 = concat(extract<63:8>(v11857), 0x0)
   t30 = zext<?>(v13119)
   t31 = zext<?>(v13330)
   t32 = zext<?>(v13391)
   t33 = zext<?>(v13722)
   t34 = zext<?>(v13813)
   t35 = (v18032 - v18003)
   t36 = (v18003 + v18075)
   t37 = (v18083 - v18075)
   t38 = (v18073 - v18075)
   t39 = (v18194 - v18206)
   t40 = (v18218 + v18210)
   t41 = (v18175 - v18206)
   t42 = (v18583 - v18576)
   t43 = (v18723 + v18576)
   t44 = (v18911 - v18907)
   t45 = (v18927 + v18919)
   t46 = (v18899 - v18907)
   t47 = extract<63:56>(v2048)
   t48 = extract<55:48>(v2048)
   t49 = extract<47:40>(v2048)
   t50 = extract<39:32>(v2048)
   t51 = extract<31:24>(v2048)
   t52 = extract<23:16>(v2048)
   t53 = extract<15:8>(v2048)
   t54 = extract<63:56>(v2050)
   t55 = extract<55:48>(v2050)
   t56 = extract<47:40>(v2050)
   t57 = extract<39:32>(v2050)
   t58 = extract<31:24>(v2050)
   t59 = extract<23:16>(v2050)
   t60 = extract<15:8>(v2050)
   t61 = extract<63:56>(v2054)
   t62 = extract<55:48>(v2054)
   t63 = extract<47:40>(v2054)
   t64 = extract<39:32>(v2054)
   t65 = extract<31:24>(v2054)
   t66 = extract<23:16>(v2054)
   t67 = extract<15:8>(v2054)
   t68 = extract<63:56>(v2058)
   t69 = extract<55:48>(v2058)
   t70 = extract<47:40>(v2058)
   t71 = extract<39:32>(v2058)
   t72 = extract<31:24>(v2058)
   t73 = extract<23:16>(v2058)
   t74 = extract<15:8>(v2058)
   t75 = extract<63:56>(v2056)
   t76 = extract<55:48>(v2056)
   t77 = extract<47:40>(v2056)
   t78 = extract<39:32>(v2056)
   t79 = extract<31:24>(v2056)
   t80 = extract<23:16>(v2056)
   t81 = extract<15:8>(v2056)
   t82 = extract<63:56>(v2051)
   t83 = extract<55:48>(v2051)
   t84 = extract<47:40>(v2051)
   t85 = extract<39:32>(v2051)
   t86 = extract<31:24>(v2051)
   t87 = extract<23:16>(v2051)
   t88 = extract<15:8>(v2051)
   t89 = extract<63:56>(v2053)
   t90 = extract<55:48>(v2053)
   t91 = extract<47:40>(v2053)
   t92 = extract<39:32>(v2053)
   t93 = extract<31:24>(v2053)
   t94 = extract<23:16>(v2053)
   t95 = extract<15:8>(v2053)
   t96 = extract<63:56>(v2055)
   t97 = extract<55:48>(v2055)
   t98 = extract<47:40>(v2055)
   t99 = extract<39:32>(v2055)
  t100 = extract<31:24>(v2055)
  t101 = extract<23:16>(v2055)
  t102 = extract<15:8>(v2055)
  t103 = extract<63:56>(v2057)
  t104 = extract<55:48>(v2057)
  t105 = extract<47:40>(v2057)
  t106 = extract<39:32>(v2057)
  t107 = extract<31:24>(v2057)
  t108 = extract<23:16>(v2057)
  t109 = extract<15:8>(v2057)
  t110 = extract<63:56>(v2403)
  t111 = extract<55:48>(v2403)
  t112 = extract<47:40>(v2403)
  t113 = extract<39:32>(v2403)
  t114 = extract<31:24>(v2403)
  t115 = extract<23:16>(v2403)
  t116 = extract<15:8>(v2403)
  t117 = extract<63:56>(v2059)
  t118 = extract<55:48>(v2059)
  t119 = extract<47:40>(v2059)
  t120 = extract<39:32>(v2059)
  t121 = extract<31:24>(v2059)
  t122 = extract<23:16>(v2059)
  t123 = extract<15:8>(v2059)
  t124 = extract<63:56>(v2049)
  t125 = extract<55:48>(v2049)
  t126 = extract<47:40>(v2049)
  t127 = extract<39:32>(v2049)
  t128 = extract<31:24>(v2049)
  t129 = extract<23:16>(v2049)
  t130 = extract<15:8>(v2049)
  t131 = extract<63:56>(v2974)
  t132 = extract<55:48>(v2974)
  t133 = extract<47:40>(v2974)
  t134 = extract<39:32>(v2974)
  t135 = extract<31:24>(v2974)
  t136 = extract<23:16>(v2974)
  t137 = extract<15:8>(v2974)
  t138 = extract<63:56>(v2987)
  t139 = extract<55:48>(v2987)
  t140 = extract<47:40>(v2987)
  t141 = extract<39:32>(v2987)
  t142 = extract<31:24>(v2987)
  t143 = extract<23:16>(v2987)
  t144 = extract<15:8>(v2987)
  t145 = extract<63:56>(v3013)
  t146 = extract<55:48>(v3013)
  t147 = extract<47:40>(v3013)
  t148 = extract<39:32>(v3013)
  t149 = extract<31:24>(v3013)
  t150 = extract<23:16>(v3013)
  t151 = extract<15:8>(v3013)
  t152 = extract<63:56>(v3026)
  t153 = extract<55:48>(v3026)
  t154 = extract<47:40>(v3026)
  t155 = extract<39:32>(v3026)
  t156 = extract<31:24>(v3026)
  t157 = extract<23:16>(v3026)
  t158 = extract<15:8>(v3026)
  t159 = extract<63:56>(v3052)
  t160 = extract<55:48>(v3052)
  t161 = extract<47:40>(v3052)
  t162 = extract<39:32>(v3052)
  t163 = extract<31:24>(v3052)
  t164 = extract<23:16>(v3052)
  t165 = extract<15:8>(v3052)
  t166 = extract<63:56>(v3078)
  t167 = extract<55:48>(v3078)
  t168 = extract<47:40>(v3078)
  t169 = extract<39:32>(v3078)
  t170 = extract<31:24>(v3078)
  t171 = extract<23:16>(v3078)
  t172 = extract<15:8>(v3078)
  t173 = extract<63:56>(v3091)
  t174 = extract<55:48>(v3091)
  t175 = extract<47:40>(v3091)
  t176 = extract<39:32>(v3091)
  t177 = extract<31:24>(v3091)
  t178 = extract<23:16>(v3091)
  t179 = extract<15:8>(v3091)
  t180 = extract<63:56>(v3104)
  t181 = extract<55:48>(v3104)
  t182 = extract<47:40>(v3104)
  t183 = extract<39:32>(v3104)
  t184 = extract<31:24>(v3104)
  t185 = extract<23:16>(v3104)
  t186 = extract<15:8>(v3104)
  t187 = extract<63:56>(v3117)
  t188 = extract<55:48>(v3117)
  t189 = extract<47:40>(v3117)
  t190 = extract<39:32>(v3117)
  t191 = extract<31:24>(v3117)
  t192 = extract<23:16>(v3117)
  t193 = extract<15:8>(v3117)
  t194 = extract<63:56>(v3130)
  t195 = extract<55:48>(v3130)
  t196 = extract<47:40>(v3130)
  t197 = extract<39:32>(v3130)
  t198 = extract<31:24>(v3130)
  t199 = extract<23:16>(v3130)
  t200 = extract<15:8>(v3130)
  t201 = extract<63:56>(v3143)
  t202 = extract<55:48>(v3143)
  t203 = extract<47:40>(v3143)
  t204 = extract<39:32>(v3143)
  t205 = extract<31:24>(v3143)
  t206 = extract<23:16>(v3143)
  t207 = extract<15:8>(v3143)
  t208 = extract<63:56>(v4270)
  t209 = extract<55:48>(v4270)
  t210 = extract<47:40>(v4270)
  t211 = extract<39:32>(v4270)
  t212 = extract<31:24>(v4270)
  t213 = extract<23:16>(v4270)
  t214 = extract<15:8>(v4270)
  t215 = extract<63:56>(v6733)
  t216 = extract<55:48>(v6733)
  t217 = extract<47:40>(v6733)
  t218 = extract<39:32>(v6733)
  t219 = extract<31:24>(v6733)
  t220 = extract<23:16>(v6733)
  t221 = extract<15:8>(v6733)
  t222 = extract<63:56>(v6698)
  t223 = extract<55:48>(v6698)
  t224 = extract<47:40>(v6698)
  t225 = extract<39:32>(v6698)
  t226 = extract<31:24>(v6698)
  t227 = extract<23:16>(v6698)
  t228 = extract<15:8>(v6698)
  t229 = extract<63:56>(v7048)
  t230 = extract<55:48>(v7048)
  t231 = extract<47:40>(v7048)
  t232 = extract<39:32>(v7048)
  t233 = extract<31:24>(v7048)
  t234 = extract<23:16>(v7048)
  t235 = extract<15:8>(v7048)
  t236 = extract<63:56>(v7083)
  t237 = extract<55:48>(v7083)
  t238 = extract<47:40>(v7083)
  t239 = extract<39:32>(v7083)
  t240 = extract<31:24>(v7083)
  t241 = extract<23:16>(v7083)
  t242 = extract<15:8>(v7083)
  t243 = extract<63:56>(v7116)
  t244 = extract<55:48>(v7116)
  t245 = extract<47:40>(v7116)
  t246 = extract<39:32>(v7116)
  t247 = extract<31:24>(v7116)
  t248 = extract<23:16>(v7116)
  t249 = extract<15:8>(v7116)
  t250 = extract<63:56>(v7373)
  t251 = extract<55:48>(v7373)
  t252 = extract<47:40>(v7373)
  t253 = extract<39:32>(v7373)
  t254 = extract<31:24>(v7373)
  t255 = extract<23:16>(v7373)
  t256 = extract<15:8>(v7373)
  t257 = extract<63:56>(v7410)
  t258 = extract<55:48>(v7410)
  t259 = extract<47:40>(v7410)
  t260 = extract<39:32>(v7410)
  t261 = extract<31:24>(v7410)
  t262 = extract<23:16>(v7410)
  t263 = extract<15:8>(v7410)
  t264 = extract<63:56>(v7445)
  t265 = extract<55:48>(v7445)
  t266 = extract<47:40>(v7445)
  t267 = extract<39:32>(v7445)
  t268 = extract<31:24>(v7445)
  t269 = extract<23:16>(v7445)
  t270 = extract<15:8>(v7445)
  t271 = extract<63:56>(v7551)
  t272 = extract<55:48>(v7551)
  t273 = extract<47:40>(v7551)
  t274 = extract<39:32>(v7551)
  t275 = extract<31:24>(v7551)
  t276 = extract<23:16>(v7551)
  t277 = extract<15:8>(v7551)
  t278 = extract<63:56>(v7586)
  t279 = extract<55:48>(v7586)
  t280 = extract<47:40>(v7586)
  t281 = extract<39:32>(v7586)
  t282 = extract<31:24>(v7586)
  t283 = extract<23:16>(v7586)
  t284 = extract<15:8>(v7586)
  t285 = extract<63:56>(v7621)
  t286 = extract<55:48>(v7621)
  t287 = extract<47:40>(v7621)
  t288 = extract<39:32>(v7621)
  t289 = extract<31:24>(v7621)
  t290 = extract<23:16>(v7621)
  t291 = extract<15:8>(v7621)
  t292 = extract<63:56>(v7897)
  t293 = extract<55:48>(v7897)
  t294 = extract<47:40>(v7897)
  t295 = extract<39:32>(v7897)
  t296 = extract<31:24>(v7897)
  t297 = extract<23:16>(v7897)
  t298 = extract<15:8>(v7897)
  t299 = extract<63:56>(v8106)
  t300 = extract<55:48>(v8106)
  t301 = extract<47:40>(v8106)
  t302 = extract<39:32>(v8106)
  t303 = extract<31:24>(v8106)
  t304 = extract<23:16>(v8106)
  t305 = extract<15:8>(v8106)
  t306 = extract<63:56>(v8119)
  t307 = extract<55:48>(v8119)
  t308 = extract<47:40>(v8119)
  t309 = extract<39:32>(v8119)
  t310 = extract<31:24>(v8119)
  t311 = extract<23:16>(v8119)
  t312 = extract<15:8>(v8119)
  t313 = extract<63:56>(v8145)
  t314 = extract<55:48>(v8145)
  t315 = extract<47:40>(v8145)
  t316 = extract<39:32>(v8145)
  t317 = extract<31:24>(v8145)
  t318 = extract<23:16>(v8145)
  t319 = extract<15:8>(v8145)
  t320 = extract<63:56>(v8158)
  t321 = extract<55:48>(v8158)
  t322 = extract<47:40>(v8158)
  t323 = extract<39:32>(v8158)
  t324 = extract<31:24>(v8158)
  t325 = extract<23:16>(v8158)
  t326 = extract<15:8>(v8158)
  t327 = extract<63:56>(v8184)
  t328 = extract<55:48>(v8184)
  t329 = extract<47:40>(v8184)
  t330 = extract<39:32>(v8184)
  t331 = extract<31:24>(v8184)
  t332 = extract<23:16>(v8184)
  t333 = extract<15:8>(v8184)
  t334 = extract<63:56>(v8210)
  t335 = extract<55:48>(v8210)
  t336 = extract<47:40>(v8210)
  t337 = extract<39:32>(v8210)
  t338 = extract<31:24>(v8210)
  t339 = extract<23:16>(v8210)
  t340 = extract<15:8>(v8210)
  t341 = extract<63:56>(v8223)
  t342 = extract<55:48>(v8223)
  t343 = extract<47:40>(v8223)
  t344 = extract<39:32>(v8223)
  t345 = extract<31:24>(v8223)
  t346 = extract<23:16>(v8223)
  t347 = extract<15:8>(v8223)
  t348 = extract<63:56>(v8236)
  t349 = extract<55:48>(v8236)
  t350 = extract<47:40>(v8236)
  t351 = extract<39:32>(v8236)
  t352 = extract<31:24>(v8236)
  t353 = extract<23:16>(v8236)
  t354 = extract<15:8>(v8236)
  t355 = extract<63:56>(v8249)
  t356 = extract<55:48>(v8249)
  t357 = extract<47:40>(v8249)
  t358 = extract<39:32>(v8249)
  t359 = extract<31:24>(v8249)
  t360 = extract<23:16>(v8249)
  t361 = extract<15:8>(v8249)
  t362 = extract<63:56>(v8262)
  t363 = extract<55:48>(v8262)
  t364 = extract<47:40>(v8262)
  t365 = extract<39:32>(v8262)
  t366 = extract<31:24>(v8262)
  t367 = extract<23:16>(v8262)
  t368 = extract<15:8>(v8262)
  t369 = extract<63:56>(v8275)
  t370 = extract<55:48>(v8275)
  t371 = extract<47:40>(v8275)
  t372 = extract<39:32>(v8275)
  t373 = extract<31:24>(v8275)
  t374 = extract<23:16>(v8275)
  t375 = extract<15:8>(v8275)
  t376 = extract<63:56>(v9402)
  t377 = extract<55:48>(v9402)
  t378 = extract<47:40>(v9402)
  t379 = extract<39:32>(v9402)
  t380 = extract<31:24>(v9402)
  t381 = extract<23:16>(v9402)
  t382 = extract<15:8>(v9402)
  t383 = extract<63:56>(v11865)
  t384 = extract<55:48>(v11865)
  t385 = extract<47:40>(v11865)
  t386 = extract<39:32>(v11865)
  t387 = extract<31:24>(v11865)
  t388 = extract<23:16>(v11865)
  t389 = extract<15:8>(v11865)
  t390 = extract<63:56>(v11830)
  t391 = extract<55:48>(v11830)
  t392 = extract<47:40>(v11830)
  t393 = extract<39:32>(v11830)
  t394 = extract<31:24>(v11830)
  t395 = extract<23:16>(v11830)
  t396 = extract<15:8>(v11830)
  t397 = extract<63:56>(v12248)
  t398 = extract<55:48>(v12248)
  t399 = extract<47:40>(v12248)
  t400 = extract<39:32>(v12248)
  t401 = extract<31:24>(v12248)
  t402 = extract<23:16>(v12248)
  t403 = extract<15:8>(v12248)
  t404 = extract<63:56>(v12542)
  t405 = extract<55:48>(v12542)
  t406 = extract<47:40>(v12542)
  t407 = extract<39:32>(v12542)
  t408 = extract<31:24>(v12542)
  t409 = extract<23:16>(v12542)
  t410 = extract<15:8>(v12542)
  t411 = extract<63:56>(v12753)
  t412 = extract<55:48>(v12753)
  t413 = extract<47:40>(v12753)
  t414 = extract<39:32>(v12753)
  t415 = extract<31:24>(v12753)
  t416 = extract<23:16>(v12753)
  t417 = extract<15:8>(v12753)
  t418 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v12762, v12763, v12764, v12765, v12766, v12767, v12768, v12769)
  t419 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v12551, v12552, v12553, v12554, v12555, v12556, v12557, v12558)
  t420 = concat(v12257, v12258, v12259, v12260, v12261, v12262, v12263, v12264, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t421 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v11931, v11932, v11933, v11934, v11935, v11936, v11937, v11938)
  t422 = concat(v11920, v11921, v11922, v11923, v11924, v11925, v11926, v11927, v11909, v11910, v11911, v11912, v11913, v11914, v11915, v11916)
  t423 = extract<63:56>(v13029)
  t424 = extract<55:48>(v13029)
  t425 = extract<47:40>(v13029)
  t426 = extract<39:32>(v13029)
  t427 = extract<31:24>(v13029)
  t428 = extract<23:16>(v13029)
  t429 = extract<15:8>(v13029)
  t430 = extract<63:56>(v14495)
  t431 = extract<55:48>(v14495)
  t432 = extract<47:40>(v14495)
  t433 = extract<39:32>(v14495)
  t434 = extract<31:24>(v14495)
  t435 = extract<23:16>(v14495)
  t436 = extract<15:8>(v14495)
  t437 = extract<63:56>(v14508)
  t438 = extract<55:48>(v14508)
  t439 = extract<47:40>(v14508)
  t440 = extract<39:32>(v14508)
  t441 = extract<31:24>(v14508)
  t442 = extract<23:16>(v14508)
  t443 = extract<15:8>(v14508)
  t444 = extract<63:56>(v14560)
  t445 = extract<55:48>(v14560)
  t446 = extract<47:40>(v14560)
  t447 = extract<39:32>(v14560)
  t448 = extract<31:24>(v14560)
  t449 = extract<23:16>(v14560)
  t450 = extract<15:8>(v14560)
  t451 = extract<63:56>(v14586)
  t452 = extract<55:48>(v14586)
  t453 = extract<47:40>(v14586)
  t454 = extract<39:32>(v14586)
  t455 = extract<31:24>(v14586)
  t456 = extract<23:16>(v14586)
  t457 = extract<15:8>(v14586)
  t458 = extract<63:56>(v14612)
  t459 = extract<55:48>(v14612)
  t460 = extract<47:40>(v14612)
  t461 = extract<39:32>(v14612)
  t462 = extract<31:24>(v14612)
  t463 = extract<23:16>(v14612)
  t464 = extract<15:8>(v14612)
  t465 = extract<63:56>(v18163)
  t466 = extract<55:48>(v18163)
  t467 = extract<47:40>(v18163)
  t468 = extract<39:32>(v18163)
  t469 = extract<31:24>(v18163)
  t470 = extract<23:16>(v18163)
  t471 = extract<15:8>(v18163)
  t472 = extract<63:56>(v18262)
  t473 = extract<55:48>(v18262)
  t474 = extract<47:40>(v18262)
  t475 = extract<39:32>(v18262)
  t476 = extract<31:24>(v18262)
  t477 = extract<23:16>(v18262)
  t478 = extract<15:8>(v18262)
  t479 = extract<63:56>(v18727)
  t480 = extract<55:48>(v18727)
  t481 = extract<47:40>(v18727)
  t482 = extract<39:32>(v18727)
  t483 = extract<31:24>(v18727)
  t484 = extract<23:16>(v18727)
  t485 = extract<15:8>(v18727)
  t486 = extract<63:56>(v18971)
  t487 = extract<55:48>(v18971)
  t488 = extract<47:40>(v18971)
  t489 = extract<39:32>(v18971)
  t490 = extract<31:24>(v18971)
  t491 = extract<23:16>(v18971)
  t492 = extract<15:8>(v18971)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14011a439: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141155bb4: mov rbp, rsp
    rbp = v2770;

    // 0x141155bbe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141155bc9: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141155bd1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141155c04: seta bl
    rbx = t1;

    // 0x141155c40: mov rdx, rcx
    rdx = v2899;

    // 0x141155c43: mov rbx, rcx
    rbx = v2899;

    // 0x141155c49: mov rcx, rdx
    rcx = v2905;

    // 0x141155c4c: mov rsi, rdx
    rsi = v2905;

    // 0x141155c5f: imul rdx, r11
    rdx = v2927;

    // 0x141155c83: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141155c8c: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141155c9e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141155caa: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141155cb6: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141155cc5: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141155cd4: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141155ce0: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141155cef: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141155cfe: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141155d0d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141155d1c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141155d2b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141155d55: mov rcx, rsi
    rcx = v2915;

    // 0x141155d68: imul rdx, r11
    rdx = v3190;

    // 0x141155d7c: mov rax, qword ptr [rcx + rax]
    rax = v2966;

    // 0x141155d94: mov rcx, rsi
    rcx = v2915;

    // 0x141155da7: imul rdx, r11
    rdx = v3254;

    // 0x141155dbb: mov rax, qword ptr [rcx + rax]
    rax = v2966;

    // 0x141155dd3: mov rcx, rsi
    rcx = v2915;

    // 0x141155de6: imul rdx, r11
    rdx = v3318;

    // 0x141155dfa: mov rax, qword ptr [rcx + rax]
    rax = v2966;

    // 0x141155e12: mov rdx, rsi
    rdx = v2915;

    // 0x141155e15: mov rdi, rsi
    rdi = v2915;

    // 0x141155e28: imul rcx, r11
    rcx = v3384;

    // 0x141155e7b: add rax, rsi
    rax = v3472;

    // 0x141155e88: mov rax, qword ptr [rcx + rax]
    rax = v2966;

    // 0x141155ea0: mov rcx, rdi
    rcx = v3372;

    // 0x141155eb3: imul rdx, r11
    rdx = v3528;

    // 0x141155ee1: add rax, rsi
    rax = v3583;

    // 0x141155eee: mov rax, qword ptr [rcx + rax]
    rax = v2966;

    // 0x141155f06: mov rcx, rdi
    rcx = v3372;

    // 0x141155f09: mov r15, rdi
    r15 = v3372;

    // 0x141155f20: imul rdx, r11
    rdx = v3652;

    // 0x141155f52: add rax, rsi
    rax = v3718;

    // 0x141155f5f: mov rdi, qword ptr [rcx + rax]
    rdi = v2966;

    // 0x141155f70: mov rax, r15
    rax = v3629;

    // 0x141155f83: imul rcx, r11
    rcx = v3763;

    // 0x141155fb5: add r9, rdx
    r9 = v3829;

    // 0x141155fbf: mov rcx, r10
    rcx = v2805;

    // 0x14115605a: mov rcx, rdi
    rcx = v3740;

    // 0x1411560d6: mov rdx, qword ptr [rdx + r9]
    rdx = v2966;

    // 0x1411560ec: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3104;

    // 0x1411560f7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3130;

    // 0x14115612e: or rax, rcx
    rax = v4341;

    // 0x141156138: mov rdi, rsi
    rdi = v4251;

    // 0x14115614c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3372;

    // 0x141156160: imul rcx, qword ptr [rbp - 0x58]
    rcx = v4407;

    // 0x14115618c: mov r11, qword ptr [rbp - 0x20]
    r11 = v3427;

    // 0x141156194: add rax, rsi
    rax = v4462;

    // 0x1411561a1: mov rax, qword ptr [rcx + rax]
    rax = v4355;

    // 0x1411561a9: mov rax, rdi
    rax = v4373;

    // 0x1411561ac: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3026;

    // 0x1411561b0: sub rax, rdx
    rax = t2;

    // 0x1411561b9: mov r15, r11
    r15 = v4470;

    // 0x1411561c3: mov r12, r14
    r12 = v2807;

    // 0x1411561f4: mov rsi, rcx
    rsi = v4573;

    // 0x14115620e: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3065;

    // 0x141156212: mov r11, rbx
    r11 = v4594;

    // 0x141156215: xor r11, r8
    r11 = v4592;

    // 0x14115621c: mov rdx, r11
    rdx = v4605;

    // 0x14115622a: mov r10, r11
    r10 = v4605;

    // 0x14115625c: mov r8, rbx
    r8 = v4594;

    // 0x14115625f: xor r8, rdi
    r8 = v4684;

    // 0x141156266: mov rdx, r8
    rdx = v4695;

    // 0x14115626d: mov r11, r8
    r11 = v4695;

    // 0x141156281: mov r14, r11
    r14 = v4735;

    // 0x14115628e: mov r8, rbx
    r8 = v4594;

    // 0x141156291: xor r8, rdi
    r8 = v4741;

    // 0x141156298: mov rdx, r8
    rdx = v4752;

    // 0x14115629f: mov r11, r8
    r11 = v4752;

    // 0x1411562cd: mov r11, rbx
    r11 = v4594;

    // 0x1411562d0: mov r13, rbx
    r13 = v4594;

    // 0x1411562d3: xor r11, r8
    r11 = v4812;

    // 0x1411562da: mov rdx, r11
    rdx = v4825;

    // 0x1411562e1: mov rbx, r11
    rbx = v4825;

    // 0x141156333: mov r11, r13
    r11 = v4816;

    // 0x141156336: xor r11, rdi
    r11 = v4944;

    // 0x14115633d: mov rdx, r11
    rdx = v4955;

    // 0x141156344: mov r14, r11
    r14 = v4955;

    // 0x14115636d: mov r14, rcx
    r14 = v5023;

    // 0x14115637a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3220;

    // 0x141156381: mov r15, rsi
    r15 = v5029;

    // 0x14115638b: mov rdx, r15
    rdx = v5040;

    // 0x14115639d: mov rdi, r15
    rdi = v5040;

    // 0x1411563ad: mov r13, r14
    r13 = v5101;

    // 0x1411563be: mov r14, rsi
    r14 = v5029;

    // 0x1411563c8: mov rdx, r14
    rdx = v5132;

    // 0x1411563cf: mov r10, r14
    r10 = v5132;

    // 0x1411563f7: mov rbx, rsi
    rbx = v5029;

    // 0x141156401: mov rdx, rbx
    rdx = v5205;

    // 0x141156408: mov r14, rbx
    r14 = v5205;

    // 0x141156422: mov rdi, rcx
    rdi = v5240;

    // 0x141156466: sub r11, r8
    r11 = v5324;

    // 0x141156469: imul r11, rcx
    r11 = v5326;

    // 0x14115646d: mov rcx, rdi
    rcx = v5247;

    // 0x141156480: mov r14, rsi
    r14 = v5029;

    // 0x141156483: mov r15, rsi
    r15 = v5029;

    // 0x14115648d: mov rdx, r14
    rdx = v5362;

    // 0x141156494: mov r12, r14
    r12 = v5362;

    // 0x1411564a8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4885;

    // 0x1411564d6: mov r9, rcx
    r9 = v5462;

    // 0x1411564e3: mov rdi, r15
    rdi = v5353;

    // 0x1411564ed: mov rdx, rdi
    rdx = v5477;

    // 0x1411564f4: mov rbx, rdi
    rbx = v5477;

    // 0x141156508: mov r14, r9
    r14 = v5512;

    // 0x14115651d: add r11, r8
    r11 = v5334;

    // 0x141156520: mov rax, rbx
    rax = v5543;

    // 0x14115653d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3065;

    // 0x141156541: mov r9, rsi
    r9 = v5591;

    // 0x141156544: xor r9, r8
    r9 = v5589;

    // 0x14115654b: mov rdx, r9
    rdx = v5602;

    // 0x141156552: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4528;

    // 0x14115655c: mov rdi, r9
    rdi = v5602;

    // 0x14115656d: add r15, r11
    r15 = v5561;

    // 0x141156581: mov r9, rsi
    r9 = v5591;

    // 0x141156584: xor r9, r8
    r9 = v5677;

    // 0x14115658b: mov rdx, r9
    rdx = v5688;

    // 0x141156592: mov r10, r9
    r10 = v5688;

    // 0x1411565c0: mov r10, rsi
    r10 = v5591;

    // 0x1411565c3: mov r14, rsi
    r14 = v5591;

    // 0x1411565c6: xor r10, r9
    r10 = v5748;

    // 0x1411565cd: mov rdx, r10
    rdx = v5761;

    // 0x1411565d4: mov r11, r10
    r11 = v5761;

    // 0x1411565fa: mov r10, rbx
    r10 = v5615;

    // 0x14115661b: imul r13, rdx
    r13 = v5836;

    // 0x14115662f: mov r9, r14
    r9 = v5752;

    // 0x141156632: xor r9, r8
    r9 = v5870;

    // 0x141156639: mov rdx, r9
    rdx = v5881;

    // 0x141156640: mov r11, r9
    r11 = v5881;

    // 0x14115664a: shr r11, cl
    r11 = v5898;

    // 0x141156682: mov r9, r14
    r9 = v5752;

    // 0x141156685: xor r9, r8
    r9 = v5973;

    // 0x14115668c: mov rdx, r9
    rdx = v5984;

    // 0x141156693: mov rsi, r9
    rsi = v5984;

    // 0x1411566b1: mov rdi, rsi
    rdi = v6028;

    // 0x1411566cb: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3000;

    // 0x1411566cf: mov r14, rsi
    r14 = v6077;

    // 0x1411566d9: mov rdx, r14
    rdx = v6088;

    // 0x1411566e3: mov rbx, r10
    rbx = v5823;

    // 0x1411566ea: mov r8, r14
    r8 = v6088;

    // 0x141156715: mov r9, rsi
    r9 = v6077;

    // 0x141156718: mov r10, rsi
    r10 = v6077;

    // 0x141156722: mov rdx, r9
    rdx = v6174;

    // 0x141156729: mov r12, r9
    r12 = v6174;

    // 0x141156757: mov r9, rsi
    r9 = v6077;

    // 0x141156761: mov rdx, r9
    rdx = v6245;

    // 0x141156768: mov r12, r9
    r12 = v6245;

    // 0x141156793: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3427;

    // 0x14115679a: lea rdi, [r11 + r13]
    rdi = v5857;

    // 0x1411567d0: mov rdx, r10
    rdx = v6165;

    // 0x1411567da: mov r12, rdx
    r12 = v6384;

    // 0x1411567e1: mov r13, rdx
    r13 = v6384;

    // 0x141156814: mov r12, rdx
    r12 = v6451;

    // 0x141156821: mov r14, r10
    r14 = v6165;

    // 0x14115682b: mov rdx, r14
    rdx = v6471;

    // 0x141156832: mov r13, r14
    r13 = v6471;

    // 0x14115683c: shr r13, cl
    r13 = v6488;

    // 0x141156853: sub r13, r11
    r13 = v6530;

    // 0x141156856: sub r13, r9
    r13 = v6538;

    // 0x141156866: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x141156870: add rdi, r9
    rdi = v6566;

    // 0x14115687b: add rdi, rax
    rdi = v6574;

    // 0x141156893: mov rax, qword ptr [rbp - 0xa0]
    rax = v3740;

    // 0x1411568a5: or r8, r12
    r8 = v6651;

    // 0x1411568a8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2987;

    // 0x1411568ac: sub rcx, rax
    rcx = t3;

    // 0x1411568af: imul rcx, r8
    rcx = v6667;

    // 0x1411568b7: add rcx, rax
    rcx = t4;

    // 0x1411568ba: mov r9, rcx
    r9 = v6690;

    // 0x1411568bd: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5444;

    // 0x1411568cb: mov rax, qword ptr [rbp - 0x98]
    rax = v3494;

    // 0x1411568d2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2974;

    // 0x1411568d6: sub rcx, rax
    rcx = t5;

    // 0x1411568d9: imul rcx, r8
    rcx = v6713;

    // 0x1411568dd: add rcx, rax
    rcx = t6;

    // 0x1411568e0: mov r8, rcx
    r8 = v6725;

    // 0x1411568ea: mov cl, byte ptr [rbp - 1]
    rcx = t7;

    // 0x14115690d: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x141156926: mov r14, qword ptr [rbp - 0x58]
    r14 = v5306;

    // 0x14115692a: or r14, qword ptr [rbp - 0x40]
    r14 = v6811;

    // 0x141156938: mov r13, qword ptr [rbp - 0x38]
    r13 = v5101;

    // 0x14115694e: add r15, r9
    r15 = v6830;

    // 0x141156951: imul r15, r14
    r15 = v6838;

    // 0x141156955: mov rax, rdx
    rax = v6564;

    // 0x141156958: add r9, rdx
    r9 = v6564;

    // 0x14115695b: mov r8, r9
    r8 = v6852;

    // 0x141156975: mov rbx, qword ptr [rbp - 0x100]
    rbx = v5844;

    // 0x14115697c: imul rdx, rbx
    rdx = v6872;

    // 0x141156997: mov r11, qword ptr [rbp - 0x10]
    r11 = v5955;

    // 0x1411569a3: or r11, rbx
    r11 = v6888;

    // 0x1411569b0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6340;

    // 0x1411569b7: mov rsi, rdx
    rsi = v6980;

    // 0x1411569ba: or rsi, qword ptr [rbp - 0x20]
    rsi = v6458;

    // 0x1411569be: or rsi, r11
    rsi = v6948;

    // 0x1411569c5: or rsi, r11
    rsi = v6991;

    // 0x1411569c8: imul r10, rsi
    r10 = v6735;

    // 0x1411569cc: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3605;

    // 0x1411569db: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3013;

    // 0x1411569e2: mov r10, qword ptr [rbp - 0x110]
    r10 = v4238;

    // 0x1411569e9: sub rcx, r10
    rcx = t8;

    // 0x1411569ec: imul rcx, rsi
    rcx = v7036;

    // 0x1411569f0: add rcx, r10
    rcx = t9;

    // 0x1411569f8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3026;

    // 0x1411569fc: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3494;

    // 0x141156a03: sub rcx, rbx
    rcx = t10;

    // 0x141156a06: imul rcx, rsi
    rcx = v7071;

    // 0x141156a0a: add rcx, rbx
    rcx = t11;

    // 0x141156a15: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3052;

    // 0x141156a1c: sub rcx, rdi
    rcx = t12;

    // 0x141156a1f: imul rcx, qword ptr [rbp - 0x28]
    rcx = v7104;

    // 0x141156a24: add rcx, rdi
    rcx = t13;

    // 0x141156a4f: add r10, rax
    r10 = v6850;

    // 0x141156a62: imul rax, r14
    rax = v7176;

    // 0x141156a74: imul r9, r14
    r9 = v7199;

    // 0x141156a88: imul rax, r14
    rax = v7207;

    // 0x141156a90: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3065;

    // 0x141156ab4: add r13, rcx
    r13 = v7230;

    // 0x141156ac5: add r14, rax
    r14 = v7244;

    // 0x141156ac8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6948;

    // 0x141156ad0: add r13, r14
    r13 = v7272;

    // 0x141156ad3: sub rax, r14
    rax = v7244;

    // 0x141156ad6: mov r14, rax
    r14 = v7284;

    // 0x141156ad9: sub r14, rcx
    r14 = v7292;

    // 0x141156adc: add r14, qword ptr [rbp - 0x118]
    r14 = v4355;

    // 0x141156ae3: mov r8, rdx
    r8 = v6980;

    // 0x141156aea: add r13, r14
    r13 = v7312;

    // 0x141156aed: sub rax, r14
    rax = v7284;

    // 0x141156af0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6458;

    // 0x141156af8: add rax, r13
    rax = v7316;

    // 0x141156b03: mov rax, qword ptr [rbp - 0x140]
    rax = v3078;

    // 0x141156b0a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3740;

    // 0x141156b11: sub rax, rcx
    rax = t14;

    // 0x141156b14: imul rax, rsi
    rax = v7361;

    // 0x141156b18: add rax, rcx
    rax = t15;

    // 0x141156b23: mov rax, qword ptr [rbp - 0x148]
    rax = v3091;

    // 0x141156b2a: mov rcx, rbx
    rcx = v7069;

    // 0x141156b2d: sub rax, rbx
    rax = t16;

    // 0x141156b30: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6658;

    // 0x141156b34: imul rax, rbx
    rax = v7396;

    // 0x141156b38: add rax, rcx
    rax = t17;

    // 0x141156b43: mov rax, qword ptr [rbp - 0xb0]
    rax = v3104;

    // 0x141156b4a: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3284;

    // 0x141156b51: sub rax, rcx
    rax = t18;

    // 0x141156b54: imul rax, rsi
    rax = v7433;

    // 0x141156b58: add rax, rcx
    rax = t19;

    // 0x141156b63: mov r14, qword ptr [rbp - 0x150]
    r14 = v3117;

    // 0x141156b6a: mov rax, qword ptr [rbp - 0x90]
    rax = v3220;

    // 0x141156b71: sub r14, rax
    r14 = t20;

    // 0x141156b74: or r11, rdi
    r11 = v7270;

    // 0x141156b77: mov r13, rdi
    r13 = v7270;

    // 0x141156b7a: imul r11, r14
    r11 = v7468;

    // 0x141156b7e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3605;

    // 0x141156b88: add rax, r11
    rax = t21;

    // 0x141156b8b: sub rcx, r11
    rcx = t22;

    // 0x141156b8e: sub r14, r11
    r14 = t23;

    // 0x141156b91: mov rdi, r8
    rdi = v7310;

    // 0x141156b98: add rax, rcx
    rax = v7499;

    // 0x141156b9b: sub r14, rcx
    r14 = v7515;

    // 0x141156ba2: mov r11, rdx
    r11 = v7332;

    // 0x141156ba5: add r14, rax
    r14 = v7529;

    // 0x141156bb0: mov rax, qword ptr [rbp - 0xb8]
    rax = v3130;

    // 0x141156bb7: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3348;

    // 0x141156bbe: sub rax, rcx
    rax = t24;

    // 0x141156bc1: imul rax, rsi
    rax = v7574;

    // 0x141156bc5: add rax, rcx
    rax = t25;

    // 0x141156bd0: mov rax, qword ptr [rbp - 0x158]
    rax = v3143;

    // 0x141156bd7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4486;

    // 0x141156bdb: sub rax, rcx
    rax = t26;

    // 0x141156bde: imul rax, rbx
    rax = v7609;

    // 0x141156be2: add rax, rcx
    rax = t27;

    // 0x141156bfc: add r15, rax
    r15 = v6846;

    // 0x141156c10: add rax, qword ptr [rbp - 0x68]
    rax = v7664;

    // 0x141156c48: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x141156c4f: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3039;

    // 0x141156c66: add rcx, rax
    rcx = v7748;

    // 0x141156c71: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7215;

    // 0x141156c82: imul rax, r13
    rax = v7779;

    // 0x141156c89: mov r8, rax
    r8 = v7787;

    // 0x141156c9d: sub rcx, rax
    rcx = v7791;

    // 0x141156ca0: mov rdx, rcx
    rdx = v7815;

    // 0x141156cba: add r9, rax
    r9 = v7847;

    // 0x141156cbd: add r9, rcx
    r9 = v7855;

    // 0x141156cd8: pop rbp
    rbp = v2057;

    // 0x141155bb4: mov rbp, rsp
    rbp = v7902;

    // 0x141155bbe: mov rax, qword ptr [r12]
    rax = v6761;

    // 0x141155bc9: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141155bd1: mov r14, qword ptr [r12 + 0x198]
    r14 = v7672;

    // 0x141155c40: mov rdx, rcx
    rdx = v8031;

    // 0x141155c43: mov rbx, rcx
    rbx = v8031;

    // 0x141155c49: mov rcx, rdx
    rcx = v8037;

    // 0x141155c4c: mov rsi, rdx
    rsi = v8037;

    // 0x141155c66: add rax, rdx
    rax = v8071;

    // 0x141155c83: mov rcx, qword ptr [r12 + 8]
    rcx = v6733;

    // 0x141155c8c: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6698;

    // 0x141155c95: mov rcx, qword ptr [r12 + 0x48]
    rcx = v7013;

    // 0x141155c9e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7048;

    // 0x141155caa: mov rcx, qword ptr [r12 + 0x88]
    rcx = v7083;

    // 0x141155cb6: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141155cc5: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7116;

    // 0x141155cd4: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7338;

    // 0x141155ce0: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7373;

    // 0x141155cef: mov rcx, qword ptr [r12 + 0x100]
    rcx = v7410;

    // 0x141155cfe: mov rcx, qword ptr [r12 + 0x120]
    rcx = v7445;

    // 0x141155d0d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v7551;

    // 0x141155d1c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v7586;

    // 0x141155d2b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7621;

    // 0x141155d55: mov rcx, rsi
    rcx = v8047;

    // 0x141155d6f: add rax, rdx
    rax = v8334;

    // 0x141155d94: mov rcx, rsi
    rcx = v8047;

    // 0x141155dae: add rax, rdx
    rax = v8398;

    // 0x141155dd3: mov rcx, rsi
    rcx = v8047;

    // 0x141155ded: add rax, rdx
    rax = v8462;

    // 0x141155e12: mov rdx, rsi
    rdx = v8047;

    // 0x141155e15: mov rdi, rsi
    rdi = v8047;

    // 0x141155e61: sub rdx, rcx
    rdx = v8570;

    // 0x141155e74: add rax, rcx
    rax = v8596;

    // 0x141155e7b: add rax, rsi
    rax = v8604;

    // 0x141155ea0: mov rcx, rdi
    rcx = v8504;

    // 0x141155ec7: sub rcx, rdx
    rcx = v8681;

    // 0x141155eda: add rax, rdx
    rax = v8707;

    // 0x141155ee1: add rax, rsi
    rax = v8715;

    // 0x141155f06: mov rcx, rdi
    rcx = v8504;

    // 0x141155f09: mov r15, rdi
    r15 = v8504;

    // 0x141155f38: sub rcx, rdx
    rcx = v8816;

    // 0x141155f4b: add rax, rdx
    rax = v8842;

    // 0x141155f52: add rax, rsi
    rax = v8850;

    // 0x141155f70: mov rax, r15
    rax = v8761;

    // 0x141155f97: sub rax, rcx
    rax = v8916;

    // 0x141155fae: add r9, rcx
    r9 = v8953;

    // 0x141155fb5: add r9, rdx
    r9 = v8961;

    // 0x141155fbf: mov rcx, r10
    rcx = v7937;

    // 0x14115605a: mov rcx, rdi
    rcx = v8872;

    // 0x1411560a7: or rdi, rax
    rdi = v9283;

    // 0x1411560ec: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8236;

    // 0x1411560f7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8262;

    // 0x14115612e: or rax, rcx
    rax = v9480;

    // 0x141156138: mov rdi, rsi
    rdi = v9383;

    // 0x14115614c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8504;

    // 0x141156175: sub rdx, rcx
    rdx = v9560;

    // 0x141156189: add rax, rcx
    rax = v9586;

    // 0x14115618c: mov r11, qword ptr [rbp - 0x20]
    r11 = v8559;

    // 0x141156194: add rax, rsi
    rax = v9594;

    // 0x1411561a9: mov rax, rdi
    rax = v9505;

    // 0x1411561ac: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8158;

    // 0x1411561b0: sub rax, rdx
    rax = t28;

    // 0x1411561b9: mov r15, r11
    r15 = v9602;

    // 0x1411561bf: imul rcx, rax
    rcx = v9635;

    // 0x1411561c3: mov r12, r14
    r12 = v7939;

    // 0x1411561f4: mov rsi, rcx
    rsi = v9705;

    // 0x14115620e: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8197;

    // 0x141156212: mov r11, rbx
    r11 = v9726;

    // 0x141156215: xor r11, r8
    r11 = v9724;

    // 0x14115621c: mov rdx, r11
    rdx = v9737;

    // 0x14115622a: mov r10, r11
    r10 = v9737;

    // 0x14115625c: mov r8, rbx
    r8 = v9726;

    // 0x14115625f: xor r8, rdi
    r8 = v9816;

    // 0x141156266: mov rdx, r8
    rdx = v9827;

    // 0x14115626d: mov r11, r8
    r11 = v9827;

    // 0x14115627a: xor r11, r8
    r11 = v9827;

    // 0x141156281: mov r14, r11
    r14 = v9867;

    // 0x14115628e: mov r8, rbx
    r8 = v9726;

    // 0x141156291: xor r8, rdi
    r8 = v9873;

    // 0x141156298: mov rdx, r8
    rdx = v9884;

    // 0x14115629f: mov r11, r8
    r11 = v9884;

    // 0x1411562cd: mov r11, rbx
    r11 = v9726;

    // 0x1411562d0: mov r13, rbx
    r13 = v9726;

    // 0x1411562d3: xor r11, r8
    r11 = v9944;

    // 0x1411562da: mov rdx, r11
    rdx = v9957;

    // 0x1411562e1: mov rbx, r11
    rbx = v9957;

    // 0x1411562ee: xor rbx, r11
    rbx = v9957;

    // 0x141156333: mov r11, r13
    r11 = v9948;

    // 0x141156336: xor r11, rdi
    r11 = v10076;

    // 0x14115633d: mov rdx, r11
    rdx = v10087;

    // 0x141156344: mov r14, r11
    r14 = v10087;

    // 0x14115636d: mov r14, rcx
    r14 = v10155;

    // 0x14115637a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8352;

    // 0x141156381: mov r15, rsi
    r15 = v10161;

    // 0x141156384: xor r15, r11
    r15 = v10159;

    // 0x14115638b: mov rdx, r15
    rdx = v10172;

    // 0x14115639d: mov rdi, r15
    rdi = v10172;

    // 0x1411563ad: mov r13, r14
    r13 = v10233;

    // 0x1411563be: mov r14, rsi
    r14 = v10161;

    // 0x1411563c1: xor r14, rbx
    r14 = v10253;

    // 0x1411563c8: mov rdx, r14
    rdx = v10264;

    // 0x1411563cf: mov r10, r14
    r10 = v10264;

    // 0x1411563f7: mov rbx, rsi
    rbx = v10161;

    // 0x1411563fa: xor rbx, r11
    rbx = v10326;

    // 0x141156401: mov rdx, rbx
    rdx = v10337;

    // 0x141156408: mov r14, rbx
    r14 = v10337;

    // 0x141156412: shr r14, cl
    r14 = v10354;

    // 0x141156422: mov rdi, rcx
    rdi = v10372;

    // 0x141156466: sub r11, r8
    r11 = v10456;

    // 0x141156469: imul r11, rcx
    r11 = v10458;

    // 0x14115646d: mov rcx, rdi
    rcx = v10379;

    // 0x141156480: mov r14, rsi
    r14 = v10161;

    // 0x141156483: mov r15, rsi
    r15 = v10161;

    // 0x141156486: xor r14, rdi
    r14 = v10481;

    // 0x14115648d: mov rdx, r14
    rdx = v10494;

    // 0x141156494: mov r12, r14
    r12 = v10494;

    // 0x14115649e: shr r12, cl
    r12 = v10511;

    // 0x1411564a8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10017;

    // 0x1411564d6: mov r9, rcx
    r9 = v10594;

    // 0x1411564e3: mov rdi, r15
    rdi = v10485;

    // 0x1411564e6: xor rdi, rsi
    rdi = v10598;

    // 0x1411564ed: mov rdx, rdi
    rdx = v10609;

    // 0x1411564f4: mov rbx, rdi
    rbx = v10609;

    // 0x141156508: mov r14, r9
    r14 = v10644;

    // 0x14115651d: add r11, r8
    r11 = v10466;

    // 0x141156520: mov rax, rbx
    rax = v10675;

    // 0x14115653d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8197;

    // 0x141156541: mov r9, rsi
    r9 = v10723;

    // 0x141156544: xor r9, r8
    r9 = v10721;

    // 0x14115654b: mov rdx, r9
    rdx = v10734;

    // 0x141156552: mov rbx, qword ptr [rbp - 0x30]
    rbx = v9660;

    // 0x14115655c: mov rdi, r9
    rdi = v10734;

    // 0x14115656d: add r15, r11
    r15 = v10693;

    // 0x141156581: mov r9, rsi
    r9 = v10723;

    // 0x141156584: xor r9, r8
    r9 = v10809;

    // 0x14115658b: mov rdx, r9
    rdx = v10820;

    // 0x141156592: mov r10, r9
    r10 = v10820;

    // 0x1411565c0: mov r10, rsi
    r10 = v10723;

    // 0x1411565c3: mov r14, rsi
    r14 = v10723;

    // 0x1411565c6: xor r10, r9
    r10 = v10880;

    // 0x1411565cd: mov rdx, r10
    rdx = v10893;

    // 0x1411565d4: mov r11, r10
    r11 = v10893;

    // 0x1411565fa: mov r10, rbx
    r10 = v10747;

    // 0x14115662f: mov r9, r14
    r9 = v10884;

    // 0x141156632: xor r9, r8
    r9 = v11002;

    // 0x141156639: mov rdx, r9
    rdx = v11013;

    // 0x141156640: mov r11, r9
    r11 = v11013;

    // 0x14115664a: shr r11, cl
    r11 = v11030;

    // 0x141156682: mov r9, r14
    r9 = v10884;

    // 0x141156685: xor r9, r8
    r9 = v11105;

    // 0x14115668c: mov rdx, r9
    rdx = v11116;

    // 0x141156693: mov rsi, r9
    rsi = v11116;

    // 0x1411566b1: mov rdi, rsi
    rdi = v11160;

    // 0x1411566b7: sub rdi, r13
    rdi = v11180;

    // 0x1411566cb: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8132;

    // 0x1411566cf: mov r14, rsi
    r14 = v11209;

    // 0x1411566d9: mov rdx, r14
    rdx = v11220;

    // 0x1411566e3: mov rbx, r10
    rbx = v10955;

    // 0x1411566ea: mov r8, r14
    r8 = v11220;

    // 0x141156715: mov r9, rsi
    r9 = v11209;

    // 0x141156718: mov r10, rsi
    r10 = v11209;

    // 0x141156722: mov rdx, r9
    rdx = v11306;

    // 0x141156729: mov r12, r9
    r12 = v11306;

    // 0x141156757: mov r9, rsi
    r9 = v11209;

    // 0x141156761: mov rdx, r9
    rdx = v11377;

    // 0x141156768: mov r12, r9
    r12 = v11377;

    // 0x141156793: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8559;

    // 0x14115679e: add rdi, r15
    rdi = v10790;

    // 0x1411567d0: mov rdx, r10
    rdx = v11297;

    // 0x1411567da: mov r12, rdx
    r12 = v11516;

    // 0x1411567e1: mov r13, rdx
    r13 = v11516;

    // 0x141156814: mov r12, rdx
    r12 = v11583;

    // 0x141156821: mov r14, r10
    r14 = v11297;

    // 0x14115682b: mov rdx, r14
    rdx = v11603;

    // 0x141156832: mov r13, r14
    r13 = v11603;

    // 0x14115683c: shr r13, cl
    r13 = v11620;

    // 0x14115684c: sub r13, qword ptr [rbp - 0xd0]
    r13 = v11654;

    // 0x141156853: sub r13, r11
    r13 = v11662;

    // 0x141156856: sub r13, r9
    r13 = v11670;

    // 0x141156866: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7924;

    // 0x141156870: add rdi, r9
    rdi = v11698;

    // 0x14115687b: add rdi, rax
    rdi = v11706;

    // 0x141156893: mov rax, qword ptr [rbp - 0xa0]
    rax = v8872;

    // 0x1411568a5: or r8, r12
    r8 = v11783;

    // 0x1411568a8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8119;

    // 0x1411568ac: sub rcx, rax
    rcx = v11797;

    // 0x1411568af: imul rcx, r8
    rcx = v11799;

    // 0x1411568b7: add rcx, rax
    rcx = v11807;

    // 0x1411568ba: mov r9, rcx
    r9 = v11822;

    // 0x1411568bd: mov r11, qword ptr [rbp - 0xe8]
    r11 = v10576;

    // 0x1411568cb: mov rax, qword ptr [rbp - 0x98]
    rax = v8626;

    // 0x1411568d2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8106;

    // 0x1411568d6: sub rcx, rax
    rcx = v11843;

    // 0x1411568d9: imul rcx, r8
    rcx = v11845;

    // 0x1411568dd: add rcx, rax
    rcx = v11853;

    // 0x1411568e0: mov r8, rcx
    r8 = v11857;

    // 0x1411568e3: sub r10, qword ptr [rbp - 0x88]
    r10 = v11297;

    // 0x1411568ea: mov cl, byte ptr [rbp - 1]
    rcx = t29;

    // 0x14115690d: mov r12, qword ptr [rbp - 0x108]
    r12 = v6774;

    // 0x141156926: mov r14, qword ptr [rbp - 0x58]
    r14 = v10438;

    // 0x14115692a: or r14, qword ptr [rbp - 0x40]
    r14 = v11943;

    // 0x141156938: mov r13, qword ptr [rbp - 0x38]
    r13 = v10233;

    // 0x14115694a: add r15, qword ptr [rbp - 0x50]
    r15 = v11960;

    // 0x14115694e: add r15, r9
    r15 = v11962;

    // 0x141156951: imul r15, r14
    r15 = v11970;

    // 0x141156955: mov rax, rdx
    rax = v11696;

    // 0x141156958: add r9, rdx
    r9 = v11696;

    // 0x14115695b: mov r8, r9
    r8 = v11984;

    // 0x141156975: mov rbx, qword ptr [rbp - 0x100]
    rbx = v10976;

    // 0x141156987: sub r9, rdx
    r9 = v12037;

    // 0x141156997: mov r11, qword ptr [rbp - 0x10]
    r11 = v11087;

    // 0x1411569a3: or r11, rbx
    r11 = v12020;

    // 0x1411569b0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v11472;

    // 0x1411569b7: mov rsi, rdx
    rsi = v12112;

    // 0x1411569ba: or rsi, qword ptr [rbp - 0x20]
    rsi = v11590;

    // 0x1411569be: or rsi, r11
    rsi = v12080;

    // 0x1411569c5: or rsi, r11
    rsi = v12130;

    // 0x1411569cc: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8737;

    // 0x1411569d3: add r10, rdi
    r10 = v12143;

    // 0x1411569db: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8145;

    // 0x1411569e2: mov r10, qword ptr [rbp - 0x110]
    r10 = v9370;

    // 0x1411569e9: sub rcx, r10
    rcx = v12164;

    // 0x1411569f0: add rcx, r10
    rcx = v12166;

    // 0x1411569f8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8158;

    // 0x1411569fc: mov rbx, qword ptr [rbp - 0x98]
    rbx = v8626;

    // 0x141156a03: sub rcx, rbx
    rcx = v12199;

    // 0x141156a0a: add rcx, rbx
    rcx = v12201;

    // 0x141156a15: mov rcx, qword ptr [rbp - 0x128]
    rcx = v8184;

    // 0x141156a1c: sub rcx, rdi
    rcx = v12234;

    // 0x141156a1f: imul rcx, qword ptr [rbp - 0x28]
    rcx = v12236;

    // 0x141156a24: add rcx, rdi
    rcx = v12244;

    // 0x141156a4f: add r10, rax
    r10 = v11982;

    // 0x141156a62: imul rax, r14
    rax = v12308;

    // 0x141156a74: imul r9, r14
    r9 = v12331;

    // 0x141156a88: imul rax, r14
    rax = v12339;

    // 0x141156a90: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8197;

    // 0x141156ab4: add r13, rcx
    r13 = v12362;

    // 0x141156ac5: add r14, rax
    r14 = v12376;

    // 0x141156ac8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12080;

    // 0x141156ad0: add r13, r14
    r13 = v12404;

    // 0x141156ad3: sub rax, r14
    rax = v12376;

    // 0x141156ad6: mov r14, rax
    r14 = v12416;

    // 0x141156ad9: sub r14, rcx
    r14 = v12424;

    // 0x141156adc: add r14, qword ptr [rbp - 0x118]
    r14 = v9487;

    // 0x141156ae3: mov r8, rdx
    r8 = v12112;

    // 0x141156aea: add r13, r14
    r13 = v12444;

    // 0x141156aed: sub rax, r14
    rax = v12416;

    // 0x141156af0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11590;

    // 0x141156af8: add rax, r13
    rax = v12448;

    // 0x141156b03: mov rax, qword ptr [rbp - 0x140]
    rax = v8210;

    // 0x141156b0a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8872;

    // 0x141156b11: sub rax, rcx
    rax = v12489;

    // 0x141156b18: add rax, rcx
    rax = v12491;

    // 0x141156b23: mov rax, qword ptr [rbp - 0x148]
    rax = v8223;

    // 0x141156b2a: mov rcx, rbx
    rcx = v12201;

    // 0x141156b2d: sub rax, rbx
    rax = v12524;

    // 0x141156b30: mov rbx, qword ptr [rbp - 0x28]
    rbx = v11790;

    // 0x141156b34: imul rax, rbx
    rax = v12528;

    // 0x141156b38: add rax, rcx
    rax = v12538;

    // 0x141156b43: mov rax, qword ptr [rbp - 0xb0]
    rax = v8236;

    // 0x141156b4a: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8416;

    // 0x141156b51: sub rax, rcx
    rax = v12561;

    // 0x141156b58: add rax, rcx
    rax = v12563;

    // 0x141156b63: mov r14, qword ptr [rbp - 0x150]
    r14 = v8249;

    // 0x141156b6a: mov rax, qword ptr [rbp - 0x90]
    rax = v8352;

    // 0x141156b71: sub r14, rax
    r14 = v12596;

    // 0x141156b74: or r11, rdi
    r11 = v12402;

    // 0x141156b77: mov r13, rdi
    r13 = v12402;

    // 0x141156b7e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8737;

    // 0x141156b85: sub rcx, rax
    rcx = v12621;

    // 0x141156b88: add rax, r11
    rax = v12617;

    // 0x141156b8b: sub rcx, r11
    rcx = v12623;

    // 0x141156b8e: sub r14, r11
    r14 = v12600;

    // 0x141156b91: mov rdi, r8
    rdi = v12442;

    // 0x141156b98: add rax, rcx
    rax = v12657;

    // 0x141156b9b: sub r14, rcx
    r14 = v12647;

    // 0x141156ba2: mov r11, rdx
    r11 = v12464;

    // 0x141156ba5: add r14, rax
    r14 = v12661;

    // 0x141156bb0: mov rax, qword ptr [rbp - 0xb8]
    rax = v8262;

    // 0x141156bb7: mov rcx, qword ptr [rbp - 0x138]
    rcx = v8480;

    // 0x141156bbe: sub rax, rcx
    rax = v12702;

    // 0x141156bc5: add rax, rcx
    rax = v12704;

    // 0x141156bd0: mov rax, qword ptr [rbp - 0x158]
    rax = v8275;

    // 0x141156bd7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9618;

    // 0x141156bdb: sub rax, rcx
    rax = v12737;

    // 0x141156bde: imul rax, rbx
    rax = v12741;

    // 0x141156be2: add rax, rcx
    rax = v12749;

    // 0x141156bfc: add r15, rax
    r15 = v11978;

    // 0x141156bff: add r15, qword ptr [rbp - 0x70]
    r15 = v12778;

    // 0x141156c10: add rax, qword ptr [rbp - 0x68]
    rax = v12065;

    // 0x141156c48: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7924;

    // 0x141156c4f: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8171;

    // 0x141156c66: add rcx, rax
    rcx = v12880;

    // 0x141156c71: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12347;

    // 0x141156c86: sub rcx, rax
    rcx = v12907;

    // 0x141156c89: mov r8, rax
    r8 = v12919;

    // 0x141156c9d: sub rcx, rax
    rcx = v12923;

    // 0x141156ca0: mov rdx, rcx
    rdx = v12947;

    // 0x141156cb7: add r9, r8
    r9 = v12971;

    // 0x141156cba: add r9, rax
    r9 = v12979;

    // 0x141156cbd: add r9, rcx
    r9 = v12987;

    // 0x141156cd8: pop rbp
    rbp = v7897;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v12833;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v12888;

    // 0x14038d65a: mov rsp, r12
    rsp = v11906;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t30;
    zmm0 = t31;
    zmm0 = t32;
    zmm0 = t33;
    zmm0 = t34;

    // 0x14038d691: mov r12, rsp
    r12 = v13836;

    // 0x141407385: mov rbp, rsp
    rbp = v13928;

    // 0x1414073a0: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v13889;

    // 0x1414073b3: sub rdi, rsi
    rdi = v13956;

    // 0x1414073c0: mov rax, rcx
    rax = v13952;

    // 0x1414073c3: mov r11, rcx
    r11 = v13952;

    // 0x1414073c6: xor rax, r9
    rax = v13977;

    // 0x1414073cd: mov rdx, rax
    rdx = v13990;

    // 0x1414073df: mov r8, rax
    r8 = v13990;

    // 0x1414073fa: mov r10, r11
    r10 = v13981;

    // 0x1414073fd: mov r14, r11
    r14 = v13981;

    // 0x141407400: xor r10, rax
    r10 = v14047;

    // 0x141407407: mov rdx, r10
    rdx = v14060;

    // 0x14140740e: mov r11, r10
    r11 = v14060;

    // 0x14140742a: mov r15, r11
    r15 = v14104;

    // 0x141407437: mov r9, r14
    r9 = v14051;

    // 0x14140743e: xor r9, rax
    r9 = v14117;

    // 0x141407445: mov rdx, r9
    rdx = v14139;

    // 0x14140744c: mov r10, r9
    r10 = v14139;

    // 0x141407496: mov r9, r14
    r9 = v14051;

    // 0x141407499: xor r9, rax
    r9 = v14235;

    // 0x1414074a0: mov rdx, r9
    rdx = v14246;

    // 0x1414074a7: mov r10, r9
    r10 = v14246;

    // 0x1414074f1: mov rdx, rcx
    rdx = v14350;

    // 0x14140751d: mov r8, rbx
    r8 = v13954;

    // 0x141407527: mov rbx, rcx
    rbx = v14425;

    // 0x141407538: sub rax, rsi
    rax = v14440;

    // 0x14140753f: sub rax, rdi
    rax = v14442;

    // 0x141407542: or rbx, rdx
    rbx = v14427;

    // 0x141407549: imul rax, rbx
    rax = v14452;

    // 0x14140754d: mov rdx, qword ptr [r12]
    rdx = v13868;

    // 0x141407558: mov rdx, qword ptr [r12 + 8]
    rdx = v11865;

    // 0x141407564: mov rdx, qword ptr [r12 + 0x30]
    rdx = v11830;

    // 0x141407594: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v12248;

    // 0x1414075af: mov rdx, qword ptr [r12 + 0x100]
    rdx = v12542;

    // 0x1414075ca: mov rdx, qword ptr [r12 + 0x170]
    rdx = v12753;

    // 0x14140768f: mov rdx, rdi
    rdx = v14638;

    // 0x141407692: xor rdx, r12
    rdx = v14884;

    // 0x141407699: mov rax, rdx
    rax = v14895;

    // 0x1414076a0: mov r14, rdx
    r14 = v14895;

    // 0x1414076be: mov rax, rdi
    rax = v14638;

    // 0x1414076c1: xor rax, r15
    rax = v14937;

    // 0x1414076c8: mov rsi, rax
    rsi = v14948;

    // 0x1414076cf: mov r13, rax
    r13 = v14948;

    // 0x1414076d9: shr r13, cl
    r13 = v14965;

    // 0x1414076f7: mov r12, rdi
    r12 = v14638;

    // 0x1414076fa: xor r12, rsi
    r12 = v15010;

    // 0x141407701: mov rdx, r12
    rdx = v15021;

    // 0x141407708: mov r15, r12
    r15 = v15021;

    // 0x141407739: xor rdi, rsi
    rdi = v15085;

    // 0x141407740: mov rdx, rdi
    rdx = v15094;

    // 0x141407747: mov r12, rdi
    r12 = v15094;

    // 0x141407796: or r9, qword ptr [rbp - 0x38]
    r9 = v14311;

    // 0x1414077ad: mov rcx, rdi
    rcx = v15235;

    // 0x1414077b0: mov r10, qword ptr [rbp - 0x10]
    r10 = v14534;

    // 0x1414077ba: sub r8, rax
    r8 = v15249;

    // 0x1414077bd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v14642;

    // 0x1414077c4: add rdx, rax
    rdx = v15267;

    // 0x1414077c7: mov r11, qword ptr [rbp - 0x20]
    r11 = v14460;

    // 0x1414077cb: imul r8, r11
    r8 = v15257;

    // 0x1414077e0: mov r8, qword ptr [rbp - 0x60]
    r8 = v13954;

    // 0x1414077ff: sub rax, rdx
    rax = v15331;

    // 0x141407802: imul rax, r11
    rax = v15343;

    // 0x141407809: add rsi, rdx
    rsi = v15355;

    // 0x141407820: mov rsi, r8
    rsi = v15310;

    // 0x14140782a: mov rcx, r12
    rcx = v15227;

    // 0x14140783d: mov rcx, r10
    rcx = v15239;

    // 0x14140785b: add r8, rdx
    r8 = v15463;

    // 0x14140786b: mov rcx, rsi
    rcx = v15392;

    // 0x14140786e: mov rax, r12
    rax = v15227;

    // 0x141407890: mov r11, r13
    r11 = v15514;

    // 0x141407893: xor r11, rdx
    r11 = v15516;

    // 0x14140789a: mov rsi, r11
    rsi = v15527;

    // 0x1414078ab: mov rax, r11
    rax = v15527;

    // 0x1414078c9: mov r11, r13
    r11 = v15514;

    // 0x1414078cc: xor r11, rdx
    r11 = v15588;

    // 0x1414078d3: mov rsi, r11
    rsi = v15599;

    // 0x1414078da: mov rbx, r11
    rbx = v15599;

    // 0x1414078f1: mov r15, rbx
    r15 = v15639;

    // 0x14140790b: mov r11, r13
    r11 = v15514;

    // 0x141407915: xor r11, rax
    r11 = v15661;

    // 0x14140791c: mov rsi, r11
    rsi = v15683;

    // 0x141407923: mov rbx, r11
    rbx = v15683;

    // 0x141407952: mov r12, qword ptr [rbp - 0x40]
    r12 = v14382;

    // 0x14140796c: xor r13, rdx
    r13 = v15780;

    // 0x141407973: mov rsi, r13
    rsi = v15789;

    // 0x14140797a: mov rbx, r13
    rbx = v15789;

    // 0x1414079ac: mov r11, rcx
    r11 = v15854;

    // 0x1414079b3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v15434;

    // 0x1414079ba: add r14, r10
    r14 = v15880;

    // 0x1414079bd: sub r14, r8
    r14 = v15888;

    // 0x1414079d7: mov r10, qword ptr [rbp - 0x60]
    r10 = v13954;

    // 0x1414079de: mov rsi, qword ptr [rbp - 8]
    rsi = v15227;

    // 0x1414079e2: mov rcx, rsi
    rcx = v15925;

    // 0x141407a09: add rcx, rdx
    rcx = v15961;

    // 0x141407a30: add rax, rdx
    rax = v16004;

    // 0x141407a3a: lea rsi, [r8 + rdx]
    rsi = v16024;

    // 0x141407a49: add rdx, rcx
    rdx = v16024;

    // 0x141407a50: sub rax, rcx
    rax = v16016;

    // 0x141407a6a: mov r12, r10
    r12 = v15916;

    // 0x141407aa1: mov r9, rdx
    r9 = v16128;

    // 0x141407aae: mov r14, qword ptr [rbp - 0x70]
    r14 = v14599;

    // 0x141407ab2: mov r8, r14
    r8 = v16140;

    // 0x141407ab5: xor r8, rdx
    r8 = v16138;

    // 0x141407abc: mov rsi, r8
    rsi = v16151;

    // 0x141407acc: mov rdi, r8
    rdi = v16151;

    // 0x141407ad9: mov r11, qword ptr [rbp - 0x50]
    r11 = v14350;

    // 0x141407ae1: add r9, rax
    r9 = v16136;

    // 0x141407afc: mov rdx, r14
    rdx = v16140;

    // 0x141407aff: xor rdx, rax
    rdx = v16237;

    // 0x141407b06: mov rsi, rdx
    rsi = v16248;

    // 0x141407b0d: mov r8, rdx
    r8 = v16248;

    // 0x141407b3b: mov rdx, r14
    rdx = v16140;

    // 0x141407b3e: xor rdx, rax
    rdx = v16309;

    // 0x141407b45: mov rsi, rdx
    rsi = v16320;

    // 0x141407b4c: mov r8, rdx
    r8 = v16320;

    // 0x141407b7a: mov r8, r14
    r8 = v16140;

    // 0x141407b7d: xor r8, rax
    r8 = v16380;

    // 0x141407b84: mov rsi, r8
    rsi = v16391;

    // 0x141407b8b: mov r10, r8
    r10 = v16391;

    // 0x141407bd7: mov rcx, r14
    rcx = v16140;

    // 0x141407bda: xor rcx, rdx
    rcx = v16497;

    // 0x141407be1: mov rsi, rcx
    rsi = v16508;

    // 0x141407be8: mov r10, rcx
    r10 = v16508;

    // 0x141407beb: mov r8, rcx
    r8 = v16508;

    // 0x141407c27: mov r10, qword ptr [rbp - 0x30]
    r10 = v14573;

    // 0x141407c2b: mov rdi, r10
    rdi = v16593;

    // 0x141407c2e: xor rdi, rdx
    rdi = v16591;

    // 0x141407c35: mov rsi, rdi
    rsi = v16604;

    // 0x141407c3c: mov rax, rdi
    rax = v16604;

    // 0x141407c5f: mov r9, r10
    r9 = v16593;

    // 0x141407c62: xor r9, rdx
    r9 = v16650;

    // 0x141407c69: mov rsi, r9
    rsi = v16661;

    // 0x141407c70: mov rdi, r9
    rdi = v16661;

    // 0x141407c9f: mov rdx, r10
    rdx = v16593;

    // 0x141407ca2: mov r11, r10
    r11 = v16593;

    // 0x141407ca5: xor rdx, rax
    rdx = v16721;

    // 0x141407cac: mov rsi, rdx
    rsi = v16734;

    // 0x141407cb3: mov r10, rdx
    r10 = v16734;

    // 0x141407ce2: mov r10, r11
    r10 = v16725;

    // 0x141407ce5: xor r10, rax
    r10 = v16794;

    // 0x141407cec: mov rsi, r10
    rsi = v16805;

    // 0x141407cf3: mov r11, r10
    r11 = v16805;

    // 0x141407d1b: mov r11, r12
    r11 = v16082;

    // 0x141407d21: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14382;

    // 0x141407d35: sub rbx, r8
    rbx = v16896;

    // 0x141407d42: add rbx, r8
    rbx = v16587;

    // 0x141407d45: mov rdx, qword ptr [rbp - 0x78]
    rdx = v15207;

    // 0x141407d50: mov r10, rax
    r10 = v16938;

    // 0x141407d57: mov r8, rcx
    r8 = v16876;

    // 0x141407d64: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14051;

    // 0x141407d68: xor rcx, rax
    rcx = v16960;

    // 0x141407d6f: mov rsi, rcx
    rsi = v16971;

    // 0x141407d76: mov r9, rcx
    r9 = v16971;

    // 0x141407d79: mov rdi, rcx
    rdi = v16971;

    // 0x141407d87: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14311;

    // 0x141407dab: sub r14, rbx
    r14 = v17055;

    // 0x141407db2: mov rax, r9
    rax = v17037;

    // 0x141407db5: sub rax, rbx
    rax = v17069;

    // 0x141407db8: sub rax, r14
    rax = v17071;

    // 0x141407dd2: mov r13, qword ptr [rbp - 0x58]
    r13 = v14521;

    // 0x141407dd6: mov r8, r13
    r8 = v17099;

    // 0x141407dd9: xor r8, rsi
    r8 = v17097;

    // 0x141407de0: mov rax, r8
    rax = v17110;

    // 0x141407de7: mov rdi, r8
    rdi = v17110;

    // 0x141407e0a: mov r8, r13
    r8 = v17099;

    // 0x141407e0d: xor r8, rsi
    r8 = v17156;

    // 0x141407e14: mov rax, r8
    rax = v17167;

    // 0x141407e1b: mov r9, r8
    r9 = v17167;

    // 0x141407e4a: mov r8, r13
    r8 = v17099;

    // 0x141407e4d: xor r8, rdi
    r8 = v17227;

    // 0x141407e54: mov rax, r8
    rax = v17238;

    // 0x141407e5b: mov r10, r8
    r10 = v17238;

    // 0x141407e66: shr r10, cl
    r10 = v17255;

    // 0x141407e8b: mov r8, qword ptr [rbp - 0x50]
    r8 = v14350;

    // 0x141407e96: add r12, rbx
    r12 = v16919;

    // 0x141407ea3: sub r10, r12
    r10 = v17334;

    // 0x141407ebe: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15289;

    // 0x141407ed4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v15371;

    // 0x141407ee3: mov rax, qword ptr [rbp - 0xc8]
    rax = v16026;

    // 0x141407eea: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v16451;

    // 0x141407f07: mov rdx, r13
    rdx = v17099;

    // 0x141407f0a: xor rdx, rdi
    rdx = v17421;

    // 0x141407f11: mov rsi, rdx
    rsi = v17432;

    // 0x141407f18: mov rax, rdx
    rax = v17432;

    // 0x141407f27: shr rax, cl
    rax = v17451;

    // 0x141407f2a: mov rcx, qword ptr [rbp - 8]
    rcx = v16043;

    // 0x141407f2e: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v16207;

    // 0x141407f35: mov r15, qword ptr [rbp - 0xb8]
    r15 = v16466;

    // 0x141407f4a: mov r15, r8
    r15 = v17315;

    // 0x141407f6c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v14521;

    // 0x141407f70: xor rcx, r8
    rcx = v17530;

    // 0x141407f77: mov rax, rcx
    rax = v17541;

    // 0x141407f7e: mov rsi, rcx
    rsi = v17541;

    // 0x141407f81: mov rdi, rcx
    rdi = v17541;

    // 0x141407fa3: sub rsi, rbx
    rsi = v17607;

    // 0x141407fa6: sub rsi, r14
    rsi = v17614;

    // 0x141407fa9: mov r9, qword ptr [rbp - 0x18]
    r9 = v17298;

    // 0x141407fad: sub rsi, r9
    rsi = v17622;

    // 0x141407fb0: sub rsi, r10
    rsi = v17632;

    // 0x141407fca: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v15514;

    // 0x141407fd1: xor rcx, rdx
    rcx = v17658;

    // 0x141407fd8: mov rax, rcx
    rax = v17669;

    // 0x141407fdf: mov r8, rcx
    r8 = v17669;

    // 0x141407fe2: mov rdi, rcx
    rdi = v17669;

    // 0x141407ff0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15854;

    // 0x141408009: mov rax, r8
    rax = v17724;

    // 0x14140800c: sub rax, rbx
    rax = v17742;

    // 0x14140800f: sub rax, r14
    rax = v17744;

    // 0x141408012: sub rax, r9
    rax = v17752;

    // 0x141408015: mov r8, qword ptr [rbp - 8]
    r8 = v17578;

    // 0x14140801d: sub rax, r10
    rax = v17760;

    // 0x141408020: sub rax, r11
    rax = v17774;

    // 0x141408030: add r12, qword ptr [rbp - 0x98]
    r12 = v14482;

    // 0x141408037: add r12, r10
    r12 = v17800;

    // 0x14140803a: add r12, r11
    r12 = v17808;

    // 0x14140804e: mov r9, rsi
    r9 = v17706;

    // 0x141408055: add rax, rcx
    rax = v17826;

    // 0x141408058: mov r14, rax
    r14 = v17851;

    // 0x14140805f: mov r15, qword ptr [rbp - 0x68]
    r15 = v17372;

    // 0x14140806b: add rax, rax
    rax = v17876;

    // 0x141408071: sub rcx, rax
    rcx = v17891;

    // 0x141408079: add rdi, rcx
    rdi = v17901;

    // 0x141408089: mov rdx, rax
    rdx = v17913;

    // 0x141408090: mov rsi, rdi
    rsi = v17903;

    // 0x1414080bb: or rax, rdi
    rax = v17973;

    // 0x1414080be: mov r11, qword ptr [rbp - 0x60]
    r11 = v13954;

    // 0x1414080cf: or r13, qword ptr [rbp - 0xf0]
    r13 = v14425;

    // 0x1414080d6: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v14495;

    // 0x1414080dd: sub rsi, rax
    rsi = t35;

    // 0x1414080e0: mov r12, qword ptr [rbp - 0x78]
    r12 = v16938;

    // 0x1414080e4: mov rdx, r12
    rdx = v18042;

    // 0x1414080e7: or rdx, qword ptr [rbp - 0x38]
    rdx = v17008;

    // 0x1414080ef: or r13, rdx
    r13 = v18025;

    // 0x1414080f2: mov rdx, rsi
    rdx = v18034;

    // 0x1414080f5: mov rdi, rsi
    rdi = v18034;

    // 0x1414080f8: imul rdx, r13
    rdx = v18071;

    // 0x1414080fc: mov rbx, qword ptr [rbp - 0x80]
    rbx = v17406;

    // 0x141408100: mov rsi, rbx
    rsi = v18079;

    // 0x141408106: add rax, rdx
    rax = t36;

    // 0x141408109: sub rsi, rdx
    rsi = t37;

    // 0x14140810c: sub rdi, rdx
    rdi = t38;

    // 0x14140810f: mov r10, qword ptr [rbp - 0x10]
    r10 = v17344;

    // 0x141408117: add rax, rsi
    rax = v18091;

    // 0x14140811a: sub rdi, rsi
    rdi = v18107;

    // 0x14140811d: mov rdx, r9
    rdx = v17838;

    // 0x141408120: or rdx, r8
    rdx = v17768;

    // 0x141408127: mov r8, rdx
    r8 = v18139;

    // 0x14140812e: add rdi, rax
    rdi = v18121;

    // 0x141408131: mov r9, qword ptr [rbp - 0xf8]
    r9 = v14508;

    // 0x141408138: mov rdx, rbx
    rdx = v18079;

    // 0x14140813b: sub r9, rbx
    r9 = v18171;

    // 0x14140814b: mov rbx, r11
    rbx = v18010;

    // 0x14140814e: sub rax, rdx
    rax = v18185;

    // 0x141408151: mov r11, rdx
    r11 = v18173;

    // 0x141408154: mov rdx, r13
    rdx = v18064;

    // 0x141408157: imul rdx, r9
    rdx = v18175;

    // 0x14140815b: sub rax, rdx
    rax = t39;

    // 0x141408168: add rsi, rax
    rsi = t40;

    // 0x14140816b: lea rax, [rdx + r11]
    rax = v18206;

    // 0x14140816f: sub r9, rdx
    r9 = t41;

    // 0x141408176: add rax, rsi
    rax = v18228;

    // 0x141408179: sub r9, rsi
    r9 = v18230;

    // 0x141408180: add r9, rax
    r9 = v18242;

    // 0x14140818d: mov rdx, r15
    rdx = v17872;

    // 0x141408193: add rdx, rdx
    rdx = v18274;

    // 0x141408196: add r11, r15
    r11 = v18270;

    // 0x141408199: mov rax, r11
    rax = v18289;

    // 0x14140819c: sub r11, rdx
    r11 = v18289;

    // 0x14140819f: mov rdx, r15
    rdx = v17872;

    // 0x1414081b3: mov r8, r15
    r8 = v17872;

    // 0x1414081d4: mov rax, qword ptr [rbp - 0x90]
    rax = v13845;

    // 0x141408208: mov r9, qword ptr [rbp - 0x30]
    r9 = v14573;

    // 0x14140820c: sub rax, r9
    rax = v18477;

    // 0x14140821c: mov rax, qword ptr [rbp - 0x100]
    rax = v14829;

    // 0x14140822c: mov rdx, rax
    rdx = v18513;

    // 0x141408241: mov rdx, qword ptr [rbp - 0x70]
    rdx = v16878;

    // 0x141408254: sub r14, rdi
    r14 = v18527;

    // 0x141408270: mov rbx, qword ptr [rbp - 0x108]
    rbx = v14560;

    // 0x141408277: sub rbx, r8
    rbx = t42;

    // 0x14140827a: mov rax, qword ptr [rbp - 0x10]
    rax = v17344;

    // 0x14140827e: or rax, qword ptr [rbp - 8]
    rax = v17578;

    // 0x141408282: add rsi, r14
    rsi = v18558;

    // 0x141408285: sub r9, rsi
    r9 = v18562;

    // 0x14140828c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v17008;

    // 0x141408298: add rsi, rcx
    rsi = v18635;

    // 0x1414082b3: mov r9, rdx
    r9 = v18531;

    // 0x1414082c4: lea r15, [rdi + rdx]
    r15 = v18675;

    // 0x1414082c8: mov r10, qword ptr [rbp - 0x50]
    r10 = v18046;

    // 0x1414082d0: sub rdi, r15
    rdi = v18671;

    // 0x1414082dd: add r12, rdi
    r12 = v18693;

    // 0x1414082e4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v17706;

    // 0x1414082e8: or rax, rdx
    rax = v18707;

    // 0x1414082eb: or rax, r13
    rax = v18064;

    // 0x1414082ee: imul rax, rbx
    rax = v18585;

    // 0x1414082f2: add rax, r8
    rax = t43;

    // 0x1414082f5: mov rbx, qword ptr [rbp - 0x90]
    rbx = v13845;

    // 0x141408303: add r14, qword ptr [rbp - 0x88]
    r14 = v18537;

    // 0x14140830a: mov rax, qword ptr [rbp - 0x30]
    rax = v18610;

    // 0x14140830e: sub rax, rcx
    rax = v18756;

    // 0x141408311: add r14, rcx
    r14 = v18635;

    // 0x141408314: sub rax, rsi
    rax = v18758;

    // 0x141408317: add r14, rsi
    r14 = v18655;

    // 0x14140831e: add r14, rax
    r14 = v18790;

    // 0x141408336: mov rax, r9
    rax = v18669;

    // 0x141408339: mov r9, qword ptr [rbp - 0x10]
    r9 = v17344;

    // 0x14140833d: or rax, r9
    rax = v18821;

    // 0x141408340: or rax, qword ptr [rbp - 8]
    rax = v17578;

    // 0x141408344: or rax, rdx
    rax = v18707;

    // 0x141408347: or rax, r10
    rax = v18679;

    // 0x14140834a: mov rcx, qword ptr [rbp - 0x118]
    rcx = v14586;

    // 0x141408351: mov r8, qword ptr [rbp - 0x110]
    r8 = v14625;

    // 0x141408358: sub rcx, r8
    rcx = v18851;

    // 0x14140835f: add rax, r8
    rax = v18853;

    // 0x141408377: mov r8, qword ptr [rbp - 0x120]
    r8 = v14612;

    // 0x14140837e: mov r10, qword ptr [rbp - 0x28]
    r10 = v17389;

    // 0x141408382: sub r8, r10
    r8 = v18895;

    // 0x141408385: imul r13, r8
    r13 = v18899;

    // 0x141408389: sub rax, r10
    rax = v18888;

    // 0x14140838c: sub rax, r13
    rax = t44;

    // 0x141408399: add rcx, rax
    rcx = t45;

    // 0x1414083a0: lea rax, [r10 + r13]
    rax = v18907;

    // 0x1414083a4: sub r8, r13
    r8 = t46;

    // 0x1414083a7: add rax, rcx
    rax = v18941;

    // 0x1414083aa: sub r8, rcx
    r8 = v18943;

    // 0x1414083b2: add r8, rax
    r8 = v18951;

    // 0x1414083bc: mov rcx, qword ptr [rbp - 0x58]
    rcx = v17724;

    // 0x1414083c0: sub rcx, r11
    rcx = v18990;

    // 0x1414083d0: add r11, qword ptr [rbp - 0x98]
    r11 = v14482;

    // 0x1414083e8: add rcx, rax
    rcx = v19020;

    // 0x1414083f2: sub rdi, r12
    rdi = v18685;

    // 0x1414083ff: add rdi, rax
    rdi = v19059;

    // 0x141408406: add rsi, qword ptr [rbp - 0xa0]
    rsi = v14547;

    // 0x14140840d: add rsi, r15
    rsi = v19073;

    // 0x141408410: add rsi, r12
    rsi = v19081;

    // 0x141408413: add rsi, rdi
    rsi = v19089;

    // 0x141408427: mov r12, rbx
    r12 = v18735;

    // 0x141408431: pop rbp
    rbp = v13029;

    // 0x14044821f: mov rsp, r12
    rsp = v19123;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v18163;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v18262;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v18727;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v18794;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v18867;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v18971;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044822f: ret
    rsp = 0x7fff001ff0e0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t47;
    *(uint8_t*)0x7fff001fee4e = t48;
    *(uint8_t*)0x7fff001fee4d = t49;
    *(uint8_t*)0x7fff001fee4c = t50;
    *(uint8_t*)0x7fff001fee4b = t51;
    *(uint8_t*)0x7fff001fee4a = t52;
    *(uint8_t*)0x7fff001fee49 = t53;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t54;
    *(uint8_t*)0x7fff001fee76 = t55;
    *(uint8_t*)0x7fff001fee75 = t56;
    *(uint8_t*)0x7fff001fee74 = t57;
    *(uint8_t*)0x7fff001fee73 = t58;
    *(uint8_t*)0x7fff001fee72 = t59;
    *(uint8_t*)0x7fff001fee71 = t60;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t61;
    *(uint8_t*)0x7fff001fee96 = t62;
    *(uint8_t*)0x7fff001fee95 = t63;
    *(uint8_t*)0x7fff001fee94 = t64;
    *(uint8_t*)0x7fff001fee93 = t65;
    *(uint8_t*)0x7fff001fee92 = t66;
    *(uint8_t*)0x7fff001fee91 = t67;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t68;
    *(uint8_t*)0x7fff001feece = t69;
    *(uint8_t*)0x7fff001feecd = t70;
    *(uint8_t*)0x7fff001feecc = t71;
    *(uint8_t*)0x7fff001feecb = t72;
    *(uint8_t*)0x7fff001feeca = t73;
    *(uint8_t*)0x7fff001feec9 = t74;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t75;
    *(uint8_t*)0x7fff001fee26 = t76;
    *(uint8_t*)0x7fff001fee25 = t77;
    *(uint8_t*)0x7fff001fee24 = t78;
    *(uint8_t*)0x7fff001fee23 = t79;
    *(uint8_t*)0x7fff001fee22 = t80;
    *(uint8_t*)0x7fff001fee21 = t81;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t82;
    *(uint8_t*)0x7fff001fef2e = t83;
    *(uint8_t*)0x7fff001fef2d = t84;
    *(uint8_t*)0x7fff001fef2c = t85;
    *(uint8_t*)0x7fff001fef2b = t86;
    *(uint8_t*)0x7fff001fef2a = t87;
    *(uint8_t*)0x7fff001fef29 = t88;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t89;
    *(uint8_t*)0x7fff001fef3e = t90;
    *(uint8_t*)0x7fff001fef3d = t91;
    *(uint8_t*)0x7fff001fef3c = t92;
    *(uint8_t*)0x7fff001fef3b = t93;
    *(uint8_t*)0x7fff001fef3a = t94;
    *(uint8_t*)0x7fff001fef39 = t95;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t96;
    *(uint8_t*)0x7fff001fef46 = t97;
    *(uint8_t*)0x7fff001fef45 = t98;
    *(uint8_t*)0x7fff001fef44 = t99;
    *(uint8_t*)0x7fff001fef43 = t100;
    *(uint8_t*)0x7fff001fef42 = t101;
    *(uint8_t*)0x7fff001fef41 = t102;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t103;
    *(uint8_t*)0x7fff001fef66 = t104;
    *(uint8_t*)0x7fff001fef65 = t105;
    *(uint8_t*)0x7fff001fef64 = t106;
    *(uint8_t*)0x7fff001fef63 = t107;
    *(uint8_t*)0x7fff001fef62 = t108;
    *(uint8_t*)0x7fff001fef61 = t109;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t110;
    *(uint8_t*)0x7fff001fef96 = t111;
    *(uint8_t*)0x7fff001fef95 = t112;
    *(uint8_t*)0x7fff001fef94 = t113;
    *(uint8_t*)0x7fff001fef93 = t114;
    *(uint8_t*)0x7fff001fef92 = t115;
    *(uint8_t*)0x7fff001fef91 = t116;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t117;
    *(uint8_t*)0x7fff001fef9e = t118;
    *(uint8_t*)0x7fff001fef9d = t119;
    *(uint8_t*)0x7fff001fef9c = t120;
    *(uint8_t*)0x7fff001fef9b = t121;
    *(uint8_t*)0x7fff001fef9a = t122;
    *(uint8_t*)0x7fff001fef99 = t123;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t124;
    *(uint8_t*)0x7fff001fefb6 = t125;
    *(uint8_t*)0x7fff001fefb5 = t126;
    *(uint8_t*)0x7fff001fefb4 = t127;
    *(uint8_t*)0x7fff001fefb3 = t128;
    *(uint8_t*)0x7fff001fefb2 = t129;
    *(uint8_t*)0x7fff001fefb1 = t130;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403a0f34: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14011a44a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14011a45b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141155bb3: push rbp
    *(uint8_t*)0x7fff001fee37 = t103;
    *(uint8_t*)0x7fff001fee36 = t104;
    *(uint8_t*)0x7fff001fee35 = t105;
    *(uint8_t*)0x7fff001fee34 = t106;
    *(uint8_t*)0x7fff001fee33 = t107;
    *(uint8_t*)0x7fff001fee32 = t108;
    *(uint8_t*)0x7fff001fee31 = t109;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141155bc2: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x141155bf0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2940906f2d86f49;

    // 0x141155c01: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2940906f2d86f4a;

    // 0x141155c16: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x18683a7827d414fa;

    // 0x141155c2a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x18683a7827d414f9;

    // 0x141155c88: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t131;
    *(uint8_t*)0x7fff001fedbe = t132;
    *(uint8_t*)0x7fff001fedbd = t133;
    *(uint8_t*)0x7fff001fedbc = t134;
    *(uint8_t*)0x7fff001fedbb = t135;
    *(uint8_t*)0x7fff001fedba = t136;
    *(uint8_t*)0x7fff001fedb9 = t137;
    *(uint64_t*)0x7fff001fedb8 = v2974;

    // 0x141155c91: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t138;
    *(uint8_t*)0x7fff001fedc6 = t139;
    *(uint8_t*)0x7fff001fedc5 = t140;
    *(uint8_t*)0x7fff001fedc4 = t141;
    *(uint8_t*)0x7fff001fedc3 = t142;
    *(uint8_t*)0x7fff001fedc2 = t143;
    *(uint8_t*)0x7fff001fedc1 = t144;
    *(uint64_t*)0x7fff001fedc0 = v2987;

    // 0x141155c9a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3000;

    // 0x141155ca3: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t145;
    *(uint8_t*)0x7fff001fed16 = t146;
    *(uint8_t*)0x7fff001fed15 = t147;
    *(uint8_t*)0x7fff001fed14 = t148;
    *(uint8_t*)0x7fff001fed13 = t149;
    *(uint8_t*)0x7fff001fed12 = t150;
    *(uint8_t*)0x7fff001fed11 = t151;
    *(uint64_t*)0x7fff001fed10 = v3013;

    // 0x141155cb2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t152;
    *(uint8_t*)0x7fff001fedee = t153;
    *(uint8_t*)0x7fff001feded = t154;
    *(uint8_t*)0x7fff001fedec = t155;
    *(uint8_t*)0x7fff001fedeb = t156;
    *(uint8_t*)0x7fff001fedea = t157;
    *(uint8_t*)0x7fff001fede9 = t158;
    *(uint64_t*)0x7fff001fede8 = v3026;

    // 0x141155cbe: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3039;

    // 0x141155ccd: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t159;
    *(uint8_t*)0x7fff001fed0e = t160;
    *(uint8_t*)0x7fff001fed0d = t161;
    *(uint8_t*)0x7fff001fed0c = t162;
    *(uint8_t*)0x7fff001fed0b = t163;
    *(uint8_t*)0x7fff001fed0a = t164;
    *(uint8_t*)0x7fff001fed09 = t165;
    *(uint64_t*)0x7fff001fed08 = v3052;

    // 0x141155cdc: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3065;

    // 0x141155ce8: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t166;
    *(uint8_t*)0x7fff001fecf6 = t167;
    *(uint8_t*)0x7fff001fecf5 = t168;
    *(uint8_t*)0x7fff001fecf4 = t169;
    *(uint8_t*)0x7fff001fecf3 = t170;
    *(uint8_t*)0x7fff001fecf2 = t171;
    *(uint8_t*)0x7fff001fecf1 = t172;
    *(uint64_t*)0x7fff001fecf0 = v3078;

    // 0x141155cf7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t173;
    *(uint8_t*)0x7fff001fecee = t174;
    *(uint8_t*)0x7fff001feced = t175;
    *(uint8_t*)0x7fff001fecec = t176;
    *(uint8_t*)0x7fff001feceb = t177;
    *(uint8_t*)0x7fff001fecea = t178;
    *(uint8_t*)0x7fff001fece9 = t179;
    *(uint64_t*)0x7fff001fece8 = v3091;

    // 0x141155d06: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t180;
    *(uint8_t*)0x7fff001fed86 = t181;
    *(uint8_t*)0x7fff001fed85 = t182;
    *(uint8_t*)0x7fff001fed84 = t183;
    *(uint8_t*)0x7fff001fed83 = t184;
    *(uint8_t*)0x7fff001fed82 = t185;
    *(uint8_t*)0x7fff001fed81 = t186;
    *(uint64_t*)0x7fff001fed80 = v3104;

    // 0x141155d15: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t187;
    *(uint8_t*)0x7fff001fece6 = t188;
    *(uint8_t*)0x7fff001fece5 = t189;
    *(uint8_t*)0x7fff001fece4 = t190;
    *(uint8_t*)0x7fff001fece3 = t191;
    *(uint8_t*)0x7fff001fece2 = t192;
    *(uint8_t*)0x7fff001fece1 = t193;
    *(uint64_t*)0x7fff001fece0 = v3117;

    // 0x141155d24: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t194;
    *(uint8_t*)0x7fff001fed7e = t195;
    *(uint8_t*)0x7fff001fed7d = t196;
    *(uint8_t*)0x7fff001fed7c = t197;
    *(uint8_t*)0x7fff001fed7b = t198;
    *(uint8_t*)0x7fff001fed7a = t199;
    *(uint8_t*)0x7fff001fed79 = t200;
    *(uint64_t*)0x7fff001fed78 = v3130;

    // 0x141155d33: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t201;
    *(uint8_t*)0x7fff001fecde = t202;
    *(uint8_t*)0x7fff001fecdd = t203;
    *(uint8_t*)0x7fff001fecdc = t204;
    *(uint8_t*)0x7fff001fecdb = t205;
    *(uint8_t*)0x7fff001fecda = t206;
    *(uint8_t*)0x7fff001fecd9 = t207;
    *(uint64_t*)0x7fff001fecd8 = v3143;

    // 0x141155d44: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed68 = v2966;

    // 0x141155d80: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3220;

    // 0x141155dbf: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3284;

    // 0x141155dfe: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3348;

    // 0x141155e36: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xd6a711cd12c88569;

    // 0x141155e4a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xd6a711cd12c8856a;

    // 0x141155e8c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3494;

    // 0x141155ef2: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3605;

    // 0x141155f0c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3372;

    // 0x141155f24: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v2897;

    // 0x141155fa7: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141155fb8: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x14115600f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3862;

    // 0x14115603d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3427;

    // 0x14115606d: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3740;

    // 0x141156079: cmp esi, edx
    *(bytes<0>*)<sym> = 0xffd32e3c;

    // 0x141156082: cmp eax, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1411560ac: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x4cd453;

    // 0x1411560c0: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xffccd453;

    // 0x1411560ca: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411560da: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v4238;

    // 0x1411560e8: mov qword ptr [r11 + rsi], rdx
    *(uint64_t*)0x7fff001fed68 = v4238;

    // 0x1411560fe: mov qword ptr [r13 + rsi], rdx
    *(uint8_t*)0x7fff001fed6f = t208;
    *(uint8_t*)0x7fff001fed6e = t209;
    *(uint8_t*)0x7fff001fed6d = t210;
    *(uint8_t*)0x7fff001fed6c = t211;
    *(uint8_t*)0x7fff001fed6b = t212;
    *(uint8_t*)0x7fff001fed6a = t213;
    *(uint8_t*)0x7fff001fed69 = t214;
    *(uint64_t*)0x7fff001fed68 = v4270;

    // 0x14115610d: test ebx, 0x400001
    *(bytes<0>*)<sym> = 0x0;

    // 0x141156131: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4355;

    // 0x14115613b: mov qword ptr [r12 + rsi], rax
    *(uint64_t*)0x7fff001fed68 = v4355;

    // 0x1411561a5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4486;

    // 0x1411561d3: mov dword ptr [rcx + rdx], eax
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x4;
    *(uint32_t*)0x0 = 0x4;

    // 0x141156309: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4885;

    // 0x141156310: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4900;

    // 0x141156367: cmp r14, rax
    *(bytes<0>*)<sym> = 0x53586651d801c2c2;

    // 0x141156392: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v4528;

    // 0x1411563b0: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v5101;

    // 0x141156425: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v5240;

    // 0x141156443: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v5280;

    // 0x141156458: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5306;

    // 0x1411564ac: mov qword ptr [rdx + rcx], r9
    *(uint64_t*)0x7fff001fed68 = v4665;

    // 0x1411564cc: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5444;

    // 0x14115650b: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v5512;

    // 0x141156519: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5543;

    // 0x141156614: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v5844;

    // 0x141156664: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9ec149456089350f;

    // 0x141156674: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5955;

    // 0x1411566aa: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v6028;

    // 0x1411566ba: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v5857;

    // 0x1411567b1: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v6340;

    // 0x141156803: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4ee71e0bd10c1a88;

    // 0x141156873: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v6458;

    // 0x1411568b3: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6658;

    // 0x141156909: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6761;

    // 0x141156914: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6761;

    // 0x141156918: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
    *(uint64_t*)0x7fff001fee48 = v6733;

    // 0x14115691d: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t222;
    *(uint8_t*)0x7fff001fee76 = t223;
    *(uint8_t*)0x7fff001fee75 = t224;
    *(uint8_t*)0x7fff001fee74 = t225;
    *(uint8_t*)0x7fff001fee73 = t226;
    *(uint8_t*)0x7fff001fee72 = t227;
    *(uint8_t*)0x7fff001fee71 = t228;
    *(uint64_t*)0x7fff001fee70 = v6698;

    // 0x141156980: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6890;

    // 0x14115699f: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v6933;

    // 0x1411569a6: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6948;

    // 0x1411569d6: mov qword ptr [r12 + 0x48], r10
    *(uint64_t*)0x7fff001fee88 = v7013;

    // 0x1411569f3: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t229;
    *(uint8_t*)0x7fff001fee96 = t230;
    *(uint8_t*)0x7fff001fee95 = t231;
    *(uint8_t*)0x7fff001fee94 = t232;
    *(uint8_t*)0x7fff001fee93 = t233;
    *(uint8_t*)0x7fff001fee92 = t234;
    *(uint8_t*)0x7fff001fee91 = t235;
    *(uint64_t*)0x7fff001fee90 = v7048;

    // 0x141156a0d: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t236;
    *(uint8_t*)0x7fff001feece = t237;
    *(uint8_t*)0x7fff001feecd = t238;
    *(uint8_t*)0x7fff001feecc = t239;
    *(uint8_t*)0x7fff001feecb = t240;
    *(uint8_t*)0x7fff001feeca = t241;
    *(uint8_t*)0x7fff001feec9 = t242;
    *(uint64_t*)0x7fff001feec8 = v7083;

    // 0x141156a27: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t243;
    *(uint8_t*)0x7fff001fef2e = t244;
    *(uint8_t*)0x7fff001fef2d = t245;
    *(uint8_t*)0x7fff001fef2c = t246;
    *(uint8_t*)0x7fff001fef2b = t247;
    *(uint8_t*)0x7fff001fef2a = t248;
    *(uint8_t*)0x7fff001fef29 = t249;
    *(uint64_t*)0x7fff001fef28 = v7116;

    // 0x141156a66: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7184;

    // 0x141156a8c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7215;

    // 0x141156afb: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7338;

    // 0x141156b1b: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t250;
    *(uint8_t*)0x7fff001fef3e = t251;
    *(uint8_t*)0x7fff001fef3d = t252;
    *(uint8_t*)0x7fff001fef3c = t253;
    *(uint8_t*)0x7fff001fef3b = t254;
    *(uint8_t*)0x7fff001fef3a = t255;
    *(uint8_t*)0x7fff001fef39 = t256;
    *(uint64_t*)0x7fff001fef38 = v7373;

    // 0x141156b3b: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t257;
    *(uint8_t*)0x7fff001fef46 = t258;
    *(uint8_t*)0x7fff001fef45 = t259;
    *(uint8_t*)0x7fff001fef44 = t260;
    *(uint8_t*)0x7fff001fef43 = t261;
    *(uint8_t*)0x7fff001fef42 = t262;
    *(uint8_t*)0x7fff001fef41 = t263;
    *(uint64_t*)0x7fff001fef40 = v7410;

    // 0x141156b5b: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t264;
    *(uint8_t*)0x7fff001fef66 = t265;
    *(uint8_t*)0x7fff001fef65 = t266;
    *(uint8_t*)0x7fff001fef64 = t267;
    *(uint8_t*)0x7fff001fef63 = t268;
    *(uint8_t*)0x7fff001fef62 = t269;
    *(uint8_t*)0x7fff001fef61 = t270;
    *(uint64_t*)0x7fff001fef60 = v7445;

    // 0x141156ba8: mov qword ptr [r12 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t271;
    *(uint8_t*)0x7fff001fef96 = t272;
    *(uint8_t*)0x7fff001fef95 = t273;
    *(uint8_t*)0x7fff001fef94 = t274;
    *(uint8_t*)0x7fff001fef93 = t275;
    *(uint8_t*)0x7fff001fef92 = t276;
    *(uint8_t*)0x7fff001fef91 = t277;
    *(uint64_t*)0x7fff001fef90 = v7551;

    // 0x141156bc8: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t278;
    *(uint8_t*)0x7fff001fef9e = t279;
    *(uint8_t*)0x7fff001fef9d = t280;
    *(uint8_t*)0x7fff001fef9c = t281;
    *(uint8_t*)0x7fff001fef9b = t282;
    *(uint8_t*)0x7fff001fef9a = t283;
    *(uint8_t*)0x7fff001fef99 = t284;
    *(uint64_t*)0x7fff001fef98 = v7586;

    // 0x141156be5: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t285;
    *(uint8_t*)0x7fff001fefb6 = t286;
    *(uint8_t*)0x7fff001fefb5 = t287;
    *(uint8_t*)0x7fff001fefb4 = t288;
    *(uint8_t*)0x7fff001fefb3 = t289;
    *(uint8_t*)0x7fff001fefb2 = t290;
    *(uint8_t*)0x7fff001fefb1 = t291;
    *(uint64_t*)0x7fff001fefb0 = v7621;

    // 0x141156c14: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7672;

    // 0x141156c2d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7701;

    // 0x141156c69: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7756;

    // 0x141155bb3: push rbp
    *(uint8_t*)0x7fff001fee37 = t292;
    *(uint8_t*)0x7fff001fee36 = t293;
    *(uint8_t*)0x7fff001fee35 = t294;
    *(uint8_t*)0x7fff001fee34 = t295;
    *(uint8_t*)0x7fff001fee33 = t296;
    *(uint8_t*)0x7fff001fee32 = t297;
    *(uint8_t*)0x7fff001fee31 = t298;
    *(uint64_t*)0x7fff001fee30 = v7897;

    // 0x141155bc2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x58;
    *(uint8_t*)0x7fff001fed8e = 0xe3;
    *(uint8_t*)0x7fff001fed8d = 0xff;
    *(uint8_t*)0x7fff001fed8c = 0x74;
    *(uint8_t*)0x7fff001fed8b = 0x94;
    *(uint8_t*)0x7fff001fed8a = 0x33;
    *(uint8_t*)0x7fff001fed89 = 0xfe;
    *(uint64_t*)0x7fff001fed88 = v7924;

    // 0x141155bf0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf8a1ef74d865457d;

    // 0x141155c01: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf8a1ef74d865457e;

    // 0x141155c16: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe7620e60d60eb2e;

    // 0x141155c1d: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x141155c2a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe7620e60d60eb2d;

    // 0x141155c88: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t299;
    *(uint8_t*)0x7fff001fedbe = t300;
    *(uint8_t*)0x7fff001fedbd = t301;
    *(uint8_t*)0x7fff001fedbc = t302;
    *(uint8_t*)0x7fff001fedbb = t303;
    *(uint8_t*)0x7fff001fedba = t304;
    *(uint8_t*)0x7fff001fedb9 = t305;
    *(uint64_t*)0x7fff001fedb8 = v8106;

    // 0x141155c91: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t306;
    *(uint8_t*)0x7fff001fedc6 = t307;
    *(uint8_t*)0x7fff001fedc5 = t308;
    *(uint8_t*)0x7fff001fedc4 = t309;
    *(uint8_t*)0x7fff001fedc3 = t310;
    *(uint8_t*)0x7fff001fedc2 = t311;
    *(uint8_t*)0x7fff001fedc1 = t312;
    *(uint64_t*)0x7fff001fedc0 = v8119;

    // 0x141155c9a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8132;

    // 0x141155ca3: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t313;
    *(uint8_t*)0x7fff001fed16 = t314;
    *(uint8_t*)0x7fff001fed15 = t315;
    *(uint8_t*)0x7fff001fed14 = t316;
    *(uint8_t*)0x7fff001fed13 = t317;
    *(uint8_t*)0x7fff001fed12 = t318;
    *(uint8_t*)0x7fff001fed11 = t319;
    *(uint64_t*)0x7fff001fed10 = v8145;

    // 0x141155cb2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t320;
    *(uint8_t*)0x7fff001fedee = t321;
    *(uint8_t*)0x7fff001feded = t322;
    *(uint8_t*)0x7fff001fedec = t323;
    *(uint8_t*)0x7fff001fedeb = t324;
    *(uint8_t*)0x7fff001fedea = t325;
    *(uint8_t*)0x7fff001fede9 = t326;
    *(uint64_t*)0x7fff001fede8 = v8158;

    // 0x141155cbe: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v8171;

    // 0x141155ccd: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t327;
    *(uint8_t*)0x7fff001fed0e = t328;
    *(uint8_t*)0x7fff001fed0d = t329;
    *(uint8_t*)0x7fff001fed0c = t330;
    *(uint8_t*)0x7fff001fed0b = t331;
    *(uint8_t*)0x7fff001fed0a = t332;
    *(uint8_t*)0x7fff001fed09 = t333;
    *(uint64_t*)0x7fff001fed08 = v8184;

    // 0x141155cdc: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8197;

    // 0x141155ce8: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t334;
    *(uint8_t*)0x7fff001fecf6 = t335;
    *(uint8_t*)0x7fff001fecf5 = t336;
    *(uint8_t*)0x7fff001fecf4 = t337;
    *(uint8_t*)0x7fff001fecf3 = t338;
    *(uint8_t*)0x7fff001fecf2 = t339;
    *(uint8_t*)0x7fff001fecf1 = t340;
    *(uint64_t*)0x7fff001fecf0 = v8210;

    // 0x141155cf7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t341;
    *(uint8_t*)0x7fff001fecee = t342;
    *(uint8_t*)0x7fff001feced = t343;
    *(uint8_t*)0x7fff001fecec = t344;
    *(uint8_t*)0x7fff001feceb = t345;
    *(uint8_t*)0x7fff001fecea = t346;
    *(uint8_t*)0x7fff001fece9 = t347;
    *(uint64_t*)0x7fff001fece8 = v8223;

    // 0x141155d06: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t348;
    *(uint8_t*)0x7fff001fed86 = t349;
    *(uint8_t*)0x7fff001fed85 = t350;
    *(uint8_t*)0x7fff001fed84 = t351;
    *(uint8_t*)0x7fff001fed83 = t352;
    *(uint8_t*)0x7fff001fed82 = t353;
    *(uint8_t*)0x7fff001fed81 = t354;
    *(uint64_t*)0x7fff001fed80 = v8236;

    // 0x141155d15: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t355;
    *(uint8_t*)0x7fff001fece6 = t356;
    *(uint8_t*)0x7fff001fece5 = t357;
    *(uint8_t*)0x7fff001fece4 = t358;
    *(uint8_t*)0x7fff001fece3 = t359;
    *(uint8_t*)0x7fff001fece2 = t360;
    *(uint8_t*)0x7fff001fece1 = t361;
    *(uint64_t*)0x7fff001fece0 = v8249;

    // 0x141155d24: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t362;
    *(uint8_t*)0x7fff001fed7e = t363;
    *(uint8_t*)0x7fff001fed7d = t364;
    *(uint8_t*)0x7fff001fed7c = t365;
    *(uint8_t*)0x7fff001fed7b = t366;
    *(uint8_t*)0x7fff001fed7a = t367;
    *(uint8_t*)0x7fff001fed79 = t368;
    *(uint64_t*)0x7fff001fed78 = v8262;

    // 0x141155d33: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t369;
    *(uint8_t*)0x7fff001fecde = t370;
    *(uint8_t*)0x7fff001fecdd = t371;
    *(uint8_t*)0x7fff001fecdc = t372;
    *(uint8_t*)0x7fff001fecdb = t373;
    *(uint8_t*)0x7fff001fecda = t374;
    *(uint8_t*)0x7fff001fecd9 = t375;
    *(uint64_t*)0x7fff001fecd8 = v8275;

    // 0x141155d44: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001ff090 = v8098;

    // 0x141155d80: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8352;

    // 0x141155dbf: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8416;

    // 0x141155dfe: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8480;

    // 0x141155e36: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xccb4f83af8555b9d;

    // 0x141155e4a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xccb4f83af8555b9e;

    // 0x141155e8c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8626;

    // 0x141155ef2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8737;

    // 0x141155f0c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v8504;

    // 0x141155f24: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v8029;

    // 0x141155fa7: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v7937;

    // 0x141155fb8: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v6774;

    // 0x14115600f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8994;

    // 0x14115603d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v8559;

    // 0x14115606d: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8872;

    // 0x141156079: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141156082: cmp eax, esi
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x1411560ac: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411560c0: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411560ca: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1411560da: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9370;

    // 0x1411560e8: mov qword ptr [r11 + rsi], rdx
    *(uint64_t*)0x7fff001fed68 = v9370;

    // 0x1411560fe: mov qword ptr [r13 + rsi], rdx
    *(uint8_t*)0x7fff001fed6f = t376;
    *(uint8_t*)0x7fff001fed6e = t377;
    *(uint8_t*)0x7fff001fed6d = t378;
    *(uint8_t*)0x7fff001fed6c = t379;
    *(uint8_t*)0x7fff001fed6b = t380;
    *(uint8_t*)0x7fff001fed6a = t381;
    *(uint8_t*)0x7fff001fed69 = t382;
    *(uint64_t*)0x7fff001fed68 = v9402;

    // 0x14115610d: test ebx, 0x400001
    *(bytes<0>*)<sym> = 0x400001;

    // 0x141156131: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9487;

    // 0x14115613b: mov qword ptr [r12 + rsi], rax
    *(uint64_t*)0x7fff001fed68 = v9487;

    // 0x1411561a5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9618;

    // 0x1411561d3: mov dword ptr [rcx + rdx], eax
    *(uint32_t*)0x7fff001fed68 = 0x1a74edb8;

    // 0x141156309: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10017;

    // 0x141156310: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x40;
    *(uint8_t*)0x7fff001fedd6 = 0x8;
    *(uint8_t*)0x7fff001fedd5 = 0x61;
    *(uint8_t*)0x7fff001fedd4 = 0x25;
    *(uint8_t*)0x7fff001fedd3 = 0x55;
    *(uint8_t*)0x7fff001fedd2 = 0x80;
    *(uint8_t*)0x7fff001fedd1 = 0x34;
    *(uint64_t*)0x7fff001fedd0 = v10032;

    // 0x141156367: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc08ba1c6a1597dad;

    // 0x141156392: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v9660;

    // 0x1411563b0: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v10233;

    // 0x141156425: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x87;
    *(uint8_t*)0x7fff001fed46 = 0x3b;
    *(uint8_t*)0x7fff001fed45 = 0x5a;
    *(uint8_t*)0x7fff001fed44 = 0xc3;
    *(uint8_t*)0x7fff001fed43 = 0xf8;
    *(uint8_t*)0x7fff001fed42 = 0xf9;
    *(uint8_t*)0x7fff001fed41 = 0x4e;
    *(uint64_t*)0x7fff001fed40 = v10372;

    // 0x141156443: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xdf;
    *(uint8_t*)0x7fff001fed3e = 0x70;
    *(uint8_t*)0x7fff001fed3d = 0x14;
    *(uint8_t*)0x7fff001fed3c = 0x6a;
    *(uint8_t*)0x7fff001fed3b = 0x15;
    *(uint8_t*)0x7fff001fed3a = 0x5e;
    *(uint8_t*)0x7fff001fed39 = 0x3c;
    *(uint64_t*)0x7fff001fed38 = v10412;

    // 0x141156458: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10438;

    // 0x1411564ac: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001fed6f = 0x3f;
    *(uint8_t*)0x7fff001fed6e = 0xdd;
    *(uint8_t*)0x7fff001fed6d = 0x24;
    *(uint8_t*)0x7fff001fed6c = 0x83;
    *(uint8_t*)0x7fff001fed6b = 0x77;
    *(uint8_t*)0x7fff001fed6a = 0x65;
    *(uint8_t*)0x7fff001fed69 = 0xd9;
    *(uint64_t*)0x7fff001fed68 = v9797;

    // 0x1411564cc: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x41;
    *(uint8_t*)0x7fff001fed4e = 0x2;
    *(uint8_t*)0x7fff001fed4d = 0x55;
    *(uint8_t*)0x7fff001fed4c = 0x4f;
    *(uint8_t*)0x7fff001fed4b = 0x98;
    *(uint8_t*)0x7fff001fed4a = 0x8f;
    *(uint8_t*)0x7fff001fed49 = 0x7d;
    *(uint64_t*)0x7fff001fed48 = v10576;

    // 0x14115650b: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v10644;

    // 0x141156519: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v10675;

    // 0x141156614: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10976;

    // 0x141156664: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x239c11a2935e7a8b;

    // 0x141156674: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v11087;

    // 0x1411566aa: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x1b;
    *(uint8_t*)0x7fff001fed5e = 0xe5;
    *(uint8_t*)0x7fff001fed5d = 0x57;
    *(uint8_t*)0x7fff001fed5c = 0xb9;
    *(uint8_t*)0x7fff001fed5b = 0x68;
    *(uint8_t*)0x7fff001fed5a = 0x88;
    *(uint8_t*)0x7fff001fed59 = 0xf1;
    *(uint64_t*)0x7fff001fed58 = v11160;

    // 0x1411566ba: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10989;

    // 0x1411567b1: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11472;

    // 0x141156803: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd6cc6ce2ce013c29;

    // 0x141156873: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v11590;

    // 0x1411568b3: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v11790;

    // 0x141156909: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x21;
    *(uint8_t*)0x7fff001fedbe = 0x98;
    *(uint8_t*)0x7fff001fedbd = 0x66;
    *(uint8_t*)0x7fff001fedbc = 0x67;
    *(uint8_t*)0x7fff001fedbb = 0x9f;
    *(uint8_t*)0x7fff001fedba = 0x5;
    *(uint8_t*)0x7fff001fedb9 = 0x6f;
    *(uint64_t*)0x7fff001fedb8 = v11893;

    // 0x141156914: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v11893;

    // 0x141156918: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t383;
    *(uint8_t*)0x7fff001fee4e = t384;
    *(uint8_t*)0x7fff001fee4d = t385;
    *(uint8_t*)0x7fff001fee4c = t386;
    *(uint8_t*)0x7fff001fee4b = t387;
    *(uint8_t*)0x7fff001fee4a = t388;
    *(uint8_t*)0x7fff001fee49 = t389;
    *(uint64_t*)0x7fff001fee48 = v11865;

    // 0x14115691d: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t390;
    *(uint8_t*)0x7fff001fee76 = t391;
    *(uint8_t*)0x7fff001fee75 = t392;
    *(uint8_t*)0x7fff001fee74 = t393;
    *(uint8_t*)0x7fff001fee73 = t394;
    *(uint8_t*)0x7fff001fee72 = t395;
    *(uint8_t*)0x7fff001fee71 = t396;
    *(uint64_t*)0x7fff001fee70 = v11830;

    // 0x141156980: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12022;

    // 0x14115699f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12065;

    // 0x1411569a6: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v12080;

    // 0x1411569d6: mov qword ptr [r12 + 0x48], r10
    *(uint64_t*)0x7fff001fee88 = v12145;

    // 0x1411569f3: mov qword ptr [r12 + 0x50], rcx
    *(uint64_t*)0x7fff001fee90 = v12180;

    // 0x141156a0d: mov qword ptr [r12 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v12215;

    // 0x141156a27: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t397;
    *(uint8_t*)0x7fff001fef2e = t398;
    *(uint8_t*)0x7fff001fef2d = t399;
    *(uint8_t*)0x7fff001fef2c = t400;
    *(uint8_t*)0x7fff001fef2b = t401;
    *(uint8_t*)0x7fff001fef2a = t402;
    *(uint8_t*)0x7fff001fef29 = t403;
    *(uint64_t*)0x7fff001fef28 = v12248;

    // 0x141156a66: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v12316;

    // 0x141156a8c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v12347;

    // 0x141156afb: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v12470;

    // 0x141156b1b: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v12505;

    // 0x141156b3b: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t404;
    *(uint8_t*)0x7fff001fef46 = t405;
    *(uint8_t*)0x7fff001fef45 = t406;
    *(uint8_t*)0x7fff001fef44 = t407;
    *(uint8_t*)0x7fff001fef43 = t408;
    *(uint8_t*)0x7fff001fef42 = t409;
    *(uint8_t*)0x7fff001fef41 = t410;
    *(uint64_t*)0x7fff001fef40 = v12542;

    // 0x141156b5b: mov qword ptr [r12 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v12577;

    // 0x141156ba8: mov qword ptr [r12 + 0x150], r14
    *(uint64_t*)0x7fff001fef90 = v12683;

    // 0x141156bc8: mov qword ptr [r12 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v12718;

    // 0x141156be5: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
    *(uint64_t*)0x7fff001fefb0 = v12753;

    // 0x141156c14: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12804;

    // 0x141156c2d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12833;

    // 0x141156c69: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v12888;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v13033;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t418;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v2644;
    *(uint8_t*)0x7fff001ff096 = v2645;
    *(uint8_t*)0x7fff001ff095 = v2646;
    *(uint8_t*)0x7fff001ff094 = v2647;
    *(uint8_t*)0x7fff001ff093 = v2648;
    *(uint8_t*)0x7fff001ff092 = v2649;
    *(uint8_t*)0x7fff001ff091 = v2650;
    *(uint8_t*)0x7fff001ff08f = v12762;
    *(uint8_t*)0x7fff001ff08e = v12763;
    *(uint8_t*)0x7fff001ff08d = v12764;
    *(uint8_t*)0x7fff001ff08c = v12765;
    *(uint8_t*)0x7fff001ff08b = v12766;
    *(uint8_t*)0x7fff001ff08a = v12767;
    *(uint8_t*)0x7fff001ff089 = v12768;
    *(uint128_t*)0x7fff001ff088 = v13119;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t419;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2494;
    *(uint8_t*)0x7fff001ff026 = v2495;
    *(uint8_t*)0x7fff001ff025 = v2496;
    *(uint8_t*)0x7fff001ff024 = v2497;
    *(uint8_t*)0x7fff001ff023 = v2498;
    *(uint8_t*)0x7fff001ff022 = v2499;
    *(uint8_t*)0x7fff001ff021 = v2500;
    *(uint8_t*)0x7fff001ff020 = v2501;
    *(uint8_t*)0x7fff001ff01f = v12551;
    *(uint8_t*)0x7fff001ff01e = v12552;
    *(uint8_t*)0x7fff001ff01d = v12553;
    *(uint8_t*)0x7fff001ff01c = v12554;
    *(uint8_t*)0x7fff001ff01b = v12555;
    *(uint8_t*)0x7fff001ff01a = v12556;
    *(uint8_t*)0x7fff001ff019 = v12557;
    *(uint128_t*)0x7fff001ff018 = v13330;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t420;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v12257;
    *(uint8_t*)0x7fff001ff006 = v12258;
    *(uint8_t*)0x7fff001ff005 = v12259;
    *(uint8_t*)0x7fff001ff004 = v12260;
    *(uint8_t*)0x7fff001ff003 = v12261;
    *(uint8_t*)0x7fff001ff002 = v12262;
    *(uint8_t*)0x7fff001ff001 = v12263;
    *(uint8_t*)0x7fff001fefff = v2431;
    *(uint8_t*)0x7fff001feffe = v2432;
    *(uint8_t*)0x7fff001feffd = v2433;
    *(uint8_t*)0x7fff001feffc = v2434;
    *(uint8_t*)0x7fff001feffb = v2435;
    *(uint8_t*)0x7fff001feffa = v2436;
    *(uint8_t*)0x7fff001feff9 = v2437;
    *(uint128_t*)0x7fff001feff8 = v13391;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x3d;
    *(uint128_t*)0x7fff001fefd8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xf0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x2;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t421;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2143;
    *(uint8_t*)0x7fff001fef56 = v2144;
    *(uint8_t*)0x7fff001fef55 = v2145;
    *(uint8_t*)0x7fff001fef54 = v2146;
    *(uint8_t*)0x7fff001fef53 = v2147;
    *(uint8_t*)0x7fff001fef52 = v2148;
    *(uint8_t*)0x7fff001fef51 = v2149;
    *(uint8_t*)0x7fff001fef4f = v11931;
    *(uint8_t*)0x7fff001fef4e = v11932;
    *(uint8_t*)0x7fff001fef4d = v11933;
    *(uint8_t*)0x7fff001fef4c = v11934;
    *(uint8_t*)0x7fff001fef4b = v11935;
    *(uint8_t*)0x7fff001fef4a = v11936;
    *(uint8_t*)0x7fff001fef49 = v11937;
    *(uint128_t*)0x7fff001fef48 = v13722;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t422;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v11920;
    *(uint8_t*)0x7fff001fef26 = v11921;
    *(uint8_t*)0x7fff001fef25 = v11922;
    *(uint8_t*)0x7fff001fef24 = v11923;
    *(uint8_t*)0x7fff001fef23 = v11924;
    *(uint8_t*)0x7fff001fef22 = v11925;
    *(uint8_t*)0x7fff001fef21 = v11926;
    *(uint8_t*)0x7fff001fef1f = v11909;
    *(uint8_t*)0x7fff001fef1e = v11910;
    *(uint8_t*)0x7fff001fef1d = v11911;
    *(uint8_t*)0x7fff001fef1c = v11912;
    *(uint8_t*)0x7fff001fef1b = v11913;
    *(uint8_t*)0x7fff001fef1a = v11914;
    *(uint8_t*)0x7fff001fef19 = v11915;
    *(uint128_t*)0x7fff001fef18 = v13813;

    // 0x14007d78b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef18 = v13868;

    // 0x14007d79c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0bf = 0x71;
    *(uint8_t*)0x7fff001ff0be = 0xd1;
    *(uint8_t*)0x7fff001ff0bd = 0xe3;
    *(uint8_t*)0x7fff001ff0bc = 0xb7;
    *(uint8_t*)0x7fff001ff0bb = 0x65;
    *(uint8_t*)0x7fff001ff0ba = 0x62;
    *(uint8_t*)0x7fff001ff0b9 = 0xa;
    *(uint64_t*)0x7fff001ff0b8 = v13889;

    // 0x141407384: push rbp
    *(uint8_t*)0x7fff001fef07 = t423;
    *(uint8_t*)0x7fff001fef06 = t424;
    *(uint8_t*)0x7fff001fef05 = t425;
    *(uint8_t*)0x7fff001fef04 = t426;
    *(uint8_t*)0x7fff001fef03 = t427;
    *(uint8_t*)0x7fff001fef02 = t428;
    *(uint8_t*)0x7fff001fef01 = t429;
    *(uint64_t*)0x7fff001fef00 = v13029;

    // 0x1414073af: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001feef8 = v13956;

    // 0x14140743a: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fee80 = v14051;

    // 0x14140746e: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001feee8 = v14115;

    // 0x1414074c9: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc40eb014de51e02d;

    // 0x1414074d7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001feec8 = v14311;

    // 0x1414074eb: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb9e22e12282a3236;

    // 0x1414074f4: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001feeb0 = v14350;

    // 0x141407504: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf9970afa64fda6b6;

    // 0x14140750a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001feec0 = v14382;

    // 0x14140751a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf9970afa64fda6b5;

    // 0x141407520: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001feea7 = 0x71;
    *(uint8_t*)0x7fff001feea6 = 0xd1;
    *(uint8_t*)0x7fff001feea5 = 0xe3;
    *(uint8_t*)0x7fff001feea4 = 0xb7;
    *(uint8_t*)0x7fff001feea3 = 0x65;
    *(uint8_t*)0x7fff001feea2 = 0x62;
    *(uint8_t*)0x7fff001feea1 = 0xa;
    *(uint64_t*)0x7fff001feea0 = v13954;

    // 0x14140752a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14425;

    // 0x141407545: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001feee0 = v14460;

    // 0x141407551: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fee6f = 0xdc;
    *(uint8_t*)0x7fff001fee6e = 0x43;
    *(uint8_t*)0x7fff001fee6d = 0x59;
    *(uint8_t*)0x7fff001fee6c = 0xb9;
    *(uint8_t*)0x7fff001fee6b = 0xa7;
    *(uint8_t*)0x7fff001fee6a = 0x3c;
    *(uint8_t*)0x7fff001fee69 = 0xea;
    *(uint64_t*)0x7fff001fee68 = v14482;

    // 0x14140755d: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fee1f = t430;
    *(uint8_t*)0x7fff001fee1e = t431;
    *(uint8_t*)0x7fff001fee1d = t432;
    *(uint8_t*)0x7fff001fee1c = t433;
    *(uint8_t*)0x7fff001fee1b = t434;
    *(uint8_t*)0x7fff001fee1a = t435;
    *(uint8_t*)0x7fff001fee19 = t436;
    *(uint64_t*)0x7fff001fee18 = v14495;

    // 0x141407569: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fee0f = t437;
    *(uint8_t*)0x7fff001fee0e = t438;
    *(uint8_t*)0x7fff001fee0d = t439;
    *(uint8_t*)0x7fff001fee0c = t440;
    *(uint8_t*)0x7fff001fee0b = t441;
    *(uint8_t*)0x7fff001fee0a = t442;
    *(uint8_t*)0x7fff001fee09 = t443;
    *(uint64_t*)0x7fff001fee08 = v14508;

    // 0x141407575: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001feea8 = v14521;

    // 0x141407581: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001feef0 = v14534;

    // 0x14140758d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x1;
    *(uint8_t*)0x7fff001fee63 = 0x40;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x3d;
    *(uint64_t*)0x7fff001fee60 = v14547;

    // 0x14140759c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fedff = t444;
    *(uint8_t*)0x7fff001fedfe = t445;
    *(uint8_t*)0x7fff001fedfd = t446;
    *(uint8_t*)0x7fff001fedfc = t447;
    *(uint8_t*)0x7fff001fedfb = t448;
    *(uint8_t*)0x7fff001fedfa = t449;
    *(uint8_t*)0x7fff001fedf9 = t450;
    *(uint64_t*)0x7fff001fedf8 = v14560;

    // 0x1414075ab: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001feed0 = v14573;

    // 0x1414075b7: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fedef = t451;
    *(uint8_t*)0x7fff001fedee = t452;
    *(uint8_t*)0x7fff001feded = t453;
    *(uint8_t*)0x7fff001fedec = t454;
    *(uint8_t*)0x7fff001fedeb = t455;
    *(uint8_t*)0x7fff001fedea = t456;
    *(uint8_t*)0x7fff001fede9 = t457;
    *(uint64_t*)0x7fff001fede8 = v14586;

    // 0x1414075c6: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fee90 = v14599;

    // 0x1414075d2: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fede7 = t458;
    *(uint8_t*)0x7fff001fede6 = t459;
    *(uint8_t*)0x7fff001fede5 = t460;
    *(uint8_t*)0x7fff001fede4 = t461;
    *(uint8_t*)0x7fff001fede3 = t462;
    *(uint8_t*)0x7fff001fede2 = t463;
    *(uint8_t*)0x7fff001fede1 = t464;
    *(uint64_t*)0x7fff001fede0 = v14612;

    // 0x1414075e1: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14625;

    // 0x1414075f8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001feed8 = v14642;

    // 0x14140762d: cmp edx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141407638: cmp r10d, 5
    *(bytes<0>*)<sym> = 0x0;

    // 0x141407649: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001fee78 = 0x1fffe;

    // 0x14140765a: cmp edx, eax
    *(bytes<0>*)<sym> = 0x1fffe;

    // 0x141407666: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x7f;
    *(uint64_t*)0x7fff001fee00 = v14829;

    // 0x14140767e: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v13845;

    // 0x141407792: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fee88 = v15207;

    // 0x1414077d2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001feed8 = v15289;

    // 0x14140780f: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fee27 = 0x16;
    *(uint8_t*)0x7fff001fee26 = 0x2e;
    *(uint8_t*)0x7fff001fee25 = 0x6;
    *(uint8_t*)0x7fff001fee24 = 0xe0;
    *(uint8_t*)0x7fff001fee23 = 0xa3;
    *(uint8_t*)0x7fff001fee22 = 0xe5;
    *(uint8_t*)0x7fff001fee21 = 0x3a;
    *(uint64_t*)0x7fff001fee20 = v15371;

    // 0x141407826: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001feef8 = v15227;

    // 0x141407843: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001feef0 = v15434;

    // 0x14140790e: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v15514;

    // 0x14140793e: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fee2f = 0x77;
    *(uint8_t*)0x7fff001fee2e = 0xde;
    *(uint8_t*)0x7fff001fee2d = 0x59;
    *(uint8_t*)0x7fff001fee2c = 0x3a;
    *(uint8_t*)0x7fff001fee2b = 0xa5;
    *(uint8_t*)0x7fff001fee2a = 0x62;
    *(uint8_t*)0x7fff001fee29 = 0xfd;
    *(uint64_t*)0x7fff001fee28 = v15650;

    // 0x14140799b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5a2c7b874143ffd9;

    // 0x1414079af: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001feee0 = v15854;

    // 0x141407a3e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x7f;
    *(uint8_t*)0x7fff001fee3c = 0xff;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x1f;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = v16026;

    // 0x141407a4c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001feef8 = v16043;

    // 0x141407ae4: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fee47 = 0x6f;
    *(uint8_t*)0x7fff001fee46 = 0xcf;
    *(uint8_t*)0x7fff001fee45 = 0xa;
    *(uint8_t*)0x7fff001fee44 = 0x2d;
    *(uint8_t*)0x7fff001fee43 = 0x96;
    *(uint8_t*)0x7fff001fee42 = 0xd9;
    *(uint8_t*)0x7fff001fee41 = 0xa6;
    *(uint64_t*)0x7fff001fee40 = v16207;

    // 0x141407bb3: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v16451;

    // 0x141407bbe: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v16466;

    // 0x141407c0f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3a171e787b43f538;

    // 0x141407d27: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v16878;

    // 0x141407d53: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v16938;

    // 0x141407d8e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v17008;

    // 0x141407d9d: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001feec7 = 0x17;
    *(uint8_t*)0x7fff001feec6 = 0x93;
    *(uint8_t*)0x7fff001feec5 = 0xe6;
    *(uint8_t*)0x7fff001feec4 = 0x4c;
    *(uint8_t*)0x7fff001feec3 = 0x2b;
    *(uint8_t*)0x7fff001feec2 = 0xa9;
    *(uint8_t*)0x7fff001feec1 = 0xdd;
    *(uint64_t*)0x7fff001feec0 = v17037;

    // 0x141407e84: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001feee8 = v17298;

    // 0x141407ea9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v17344;

    // 0x141407ec6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v17372;

    // 0x141407edf: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v17389;

    // 0x141407ef5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v17406;

    // 0x141407f3c: mov qword ptr [r15 + rcx], rsi
    *(uint8_t*)0x7fff001fee5f = 0x6f;
    *(uint8_t*)0x7fff001fee5e = 0xcf;
    *(uint8_t*)0x7fff001fee5d = 0xa;
    *(uint8_t*)0x7fff001fee5c = 0x2d;
    *(uint8_t*)0x7fff001fee5b = 0x96;
    *(uint8_t*)0x7fff001fee5a = 0xd9;
    *(uint8_t*)0x7fff001fee59 = 0xa6;
    *(uint64_t*)0x7fff001fee58 = v17469;

    // 0x141407f5c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xadcb9781ee7fc8a3;

    // 0x141407f95: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v17578;

    // 0x141408005: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feeaf = 0xc9;
    *(uint8_t*)0x7fff001feeae = 0xb0;
    *(uint8_t*)0x7fff001feead = 0x2a;
    *(uint8_t*)0x7fff001feeac = 0x48;
    *(uint8_t*)0x7fff001feeab = 0xeb;
    *(uint8_t*)0x7fff001feeaa = 0x45;
    *(uint8_t*)0x7fff001feea9 = 0x74;
    *(uint64_t*)0x7fff001feea8 = v17724;

    // 0x141408051: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v17706;

    // 0x14140805b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001feeef = 0xc;
    *(uint8_t*)0x7fff001feeee = 0x55;
    *(uint8_t*)0x7fff001feeed = 0x3a;
    *(uint8_t*)0x7fff001feeec = 0xf1;
    *(uint8_t*)0x7fff001feeeb = 0x9e;
    *(uint8_t*)0x7fff001feeea = 0x45;
    *(uint8_t*)0x7fff001feee9 = 0xac;
    *(uint64_t*)0x7fff001feee8 = v17851;

    // 0x1414080a8: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xffffffffffffff81;

    // 0x1414080b1: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xd945c07f;

    // 0x1414080eb: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v18046;

    // 0x14140812a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v18139;

    // 0x1414081c7: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414081d1: cmp rax, rdx
    *(bytes<0>*)<sym> = v18316;

    // 0x1414081db: mov qword ptr [rax], r14
    *(uint8_t*)0x7fff001fef1f = 0xc;
    *(uint8_t*)0x7fff001fef1e = 0x55;
    *(uint8_t*)0x7fff001fef1d = 0x3a;
    *(uint8_t*)0x7fff001fef1c = 0xf1;
    *(uint8_t*)0x7fff001fef1b = 0x9e;
    *(uint8_t*)0x7fff001fef1a = 0x45;
    *(uint8_t*)0x7fff001fef19 = 0xac;
    *(uint64_t*)0x7fff001fef18 = v17859;

    // 0x1414081de: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fef27 = t465;
    *(uint8_t*)0x7fff001fef26 = t466;
    *(uint8_t*)0x7fff001fef25 = t467;
    *(uint8_t*)0x7fff001fef24 = t468;
    *(uint8_t*)0x7fff001fef23 = t469;
    *(uint8_t*)0x7fff001fef22 = t470;
    *(uint8_t*)0x7fff001fef21 = t471;
    *(uint64_t*)0x7fff001fef20 = v18163;

    // 0x1414081e2: mov qword ptr [rax + 0x30], r9
    *(uint8_t*)0x7fff001fef4f = t472;
    *(uint8_t*)0x7fff001fef4e = t473;
    *(uint8_t*)0x7fff001fef4d = t474;
    *(uint8_t*)0x7fff001fef4c = t475;
    *(uint8_t*)0x7fff001fef4b = t476;
    *(uint8_t*)0x7fff001fef4a = t477;
    *(uint8_t*)0x7fff001fef49 = t478;
    *(uint64_t*)0x7fff001fef48 = v18262;

    // 0x14140824d: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v18537;

    // 0x141408288: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v18610;

    // 0x1414082fc: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001ff007 = t479;
    *(uint8_t*)0x7fff001ff006 = t480;
    *(uint8_t*)0x7fff001ff005 = t481;
    *(uint8_t*)0x7fff001ff004 = t482;
    *(uint8_t*)0x7fff001ff003 = t483;
    *(uint8_t*)0x7fff001ff002 = t484;
    *(uint8_t*)0x7fff001ff001 = t485;
    *(uint64_t*)0x7fff001ff000 = v18727;

    // 0x141408321: mov qword ptr [rbx + 0xf0], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v18794;

    // 0x141408362: mov qword ptr [rbx + 0x100], rax
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v18867;

    // 0x1414083b5: mov qword ptr [rbx + 0x170], r8
    *(uint8_t*)0x7fff001ff08f = t486;
    *(uint8_t*)0x7fff001ff08e = t487;
    *(uint8_t*)0x7fff001ff08d = t488;
    *(uint8_t*)0x7fff001ff08c = t489;
    *(uint8_t*)0x7fff001ff08b = t490;
    *(uint8_t*)0x7fff001ff08a = t491;
    *(uint8_t*)0x7fff001ff089 = t492;
    *(uint64_t*)0x7fff001ff088 = v18971;

    // 0x1414083eb: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001ff0b7 = 0xb2;
    *(uint8_t*)0x7fff001ff0b6 = 0xc6;
    *(uint8_t*)0x7fff001ff0b5 = 0xb0;
    *(uint8_t*)0x7fff001ff0b4 = 0xdf;
    *(uint8_t*)0x7fff001ff0b3 = 0xd0;
    *(uint8_t*)0x7fff001ff0b2 = 0x61;
    *(uint8_t*)0x7fff001ff0b1 = 0x12;
    *(uint64_t*)0x7fff001ff0b0 = v19032;

    // 0x140448222: call 0x14038d18e
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x1;
    *(uint8_t*)0x7fff001fef13 = 0x40;
    *(uint8_t*)0x7fff001fef12 = 0x44;
    *(uint8_t*)0x7fff001fef11 = 0x82;
    *(uint64_t*)0x7fff001fef10 = 0x140448227;
```
