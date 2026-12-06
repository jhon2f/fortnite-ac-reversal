# Devirtualized pseudocode — chain driver_1403aea5e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aea5e` |
| seed | `0x341e07a435fc263` |
| insns_emulated | `4000` |
| expected_insns | `3599` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14027c1a6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3335 |
| raw mem_writes | 4777 |
| stmts after lifting | 8112 |
| constant-only writes before fold | 6205 |
| constant-only writes after fold  | 6205 |
| byte-stores coalesced | 404 |
| stmts killed by DCE | 3714 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x9
   rcx = 0x5ffffffffd70
   rdx = 0xfffffffffffffff7
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x14027c1aa
```

## CSE common sub-expressions

```
    t1 = (v2842 - v2794)
    t2 = (v2909 * v2896)
    t3 = (v2917 & v2915)
    t4 = (v2911 + v2792)
    t5 = (v2926 & v2915)
    t6 = (v2935 + 0xffffffffffffffdc)
    t7 = (v2937 & v2915)
    t8 = (v2952 >> 0x28)
    t9 = (v2963 >> 0x28)
   t10 = concat(0x0, (((~(v2992) & ~(v2996)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3000)
   t12 = zext<?>(v3017)
   t13 = zext<?>(v3026)
   t14 = (v3027 << 0x28)
   t15 = (v3034 | v2945)
   t16 = (v3059 - v2869)
   t17 = (v3268 - v2954)
   t18 = (v3319 & v3321)
   t19 = (v2911 + v3306)
   t20 = (v3330 & v3321)
   t21 = (v3306 >> 0x28)
   t22 = zext<?>(v3360)
   t23 = (v3361 << 0x28)
   t24 = (v3338 - v2954)
   t25 = (v3384 + v3369)
   t26 = zext<?>(v6477)
   t27 = zext<?>(v6480)
   t28 = zext<?>(v6495)
   t29 = zext<?>(v6498)
   t30 = (v6506 >> 0x1d)
   t31 = zext<?>(v6515)
   t32 = zext<?>(v6518)
   t33 = concat(0x0, ((v6542 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v6550)
   t35 = (v6553 << 0x1d)
   t36 = (v6499 | v6555)
   t37 = (v6475 >> 0x3a)
   t38 = concat(0xb9ff7f, ((v6592 == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, (((v6542 == 1) ? 0x1 : 0x0) & ((v6592 == 1) ? 0x1 : 0x0)))
   t40 = concat(0x0, ((((v6542 == 1) ? 0x1 : 0x0) & ((v6592 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6569)))
   t41 = zext<?>(v6612)
   t42 = (v6613 << 0x3a)
   t43 = (v6562 & v6622)
   t44 = (v6624 | v6615)
   t45 = (v6638 - v6640)
   t46 = (v6658 - v6640)
   t47 = zext<?>(v6703)
   t48 = zext<?>(v6708)
   t49 = zext<?>(v6723)
   t50 = zext<?>(v6728)
   t51 = (v6736 >> 0x1d)
   t52 = zext<?>(v6756)
   t53 = zext<?>(v6759)
   t54 = zext<?>(v6786)
   t55 = zext<?>(v6789)
   t56 = zext<?>(v6798)
   t57 = (v6790 << 0x1d)
   t58 = (v6729 | v6806)
   t59 = (v6701 >> 0x3a)
   t60 = zext<?>(v6838)
   t61 = zext<?>(v6854)
   t62 = concat(extract<63:8>(v6855), (extract<7:0>(v6820) + zext<?>(v6848)))
   t63 = zext<?>(v6868)
   t64 = (v6869 << 0x3a)
   t65 = (v6813 & v6878)
   t66 = (v6880 | v6871)
   t67 = (v6631 - v6887)
   t68 = (v6954 - v6887)
   t69 = zext<?>(v7116)
   t70 = zext<?>(v7121)
   t71 = zext<?>(v7137)
   t72 = (v7138 << 0x1d)
   t73 = (v7122 | v7155)
   t74 = zext<?>(v7169)
   t75 = concat(extract<63:8>(v7187), (extract<7:0>(v7187) + zext<?>(v7181)))
   t76 = zext<?>(v7198)
   t77 = (v7199 << 0x3a)
   t78 = (v7162 & v7208)
   t79 = (v7210 | v7201)
   t80 = (v7226 + v6660)
   t81 = (v7234 - v7244)
   t82 = (v7246 + v7217)
   t83 = (v7107 + v7244)
   t84 = zext<?>(v7310)
   t85 = zext<?>(v7313)
   t86 = concat(0x0, ((v7330 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v7340)
   t88 = (v7349 << 0x1d)
   t89 = (v7314 | v7351)
   t90 = concat(extract<63:8>(v7341), ((v7370 == 1) ? 0x1 : 0x0))
   t91 = concat(0x0, (((v7330 == 1) ? 0x1 : 0x0) & ((v7370 == 1) ? 0x1 : 0x0)))
   t92 = concat(0x0, ((((v7330 == 1) ? 0x1 : 0x0) & ((v7370 == 1) ? 0x1 : 0x0)) + v6835))
   t93 = zext<?>(v7390)
   t94 = (v7391 << 0x3a)
   t95 = (v7358 & v7208)
   t96 = (v7400 | v7393)
   t97 = zext<?>(v7429)
   t98 = zext<?>(v7458)
   t99 = zext<?>(v7465)
  t100 = zext<?>(v7473)
  t101 = zext<?>(v7481)
  t102 = (v7217 - v7414)
  t103 = (v7525 - v7414)
  t104 = zext<?>(v7571)
  t105 = zext<?>(v7574)
  t106 = concat(extract<63:16>(v7575), extract<15:0>(v7574))
  t107 = zext<?>(v7621)
  t108 = zext<?>(v7630)
  t109 = zext<?>(v7659)
  t110 = (v8541 - v8543)
  t111 = zext<?>(v10307)
  t112 = zext<?>(v10312)
  t113 = zext<?>(v10330)
  t114 = (v10331 << 0x1d)
  t115 = (v10313 | v10341)
  t116 = zext<?>(v10355)
  t117 = concat(extract<63:8>(v10371), (extract<7:0>(v10371) + zext<?>(v10365)))
  t118 = zext<?>(v10388)
  t119 = (v10389 << 0x3a)
  t120 = (v10348 & v10398)
  t121 = (v10400 | v10391)
  t122 = (v10434 * v10441)
  t123 = -(v10407)
  t124 = (v10443 + v10447)
  t125 = zext<?>(v10463)
  t126 = (v10464 + v10447)
  t127 = (v10447 + v10441)
  t128 = (v10601 - v10599)
  t129 = (v20448 - v20452)
  t130 = (v20468 - v20452)
  t131 = (v20553 * v20555)
  t132 = (v20555 - v20510)
  t133 = (v20561 + v20569)
  t134 = (v20557 - v20579)
  t135 = (v20583 - v20510)
  t136 = (v20591 + v20569)
  t137 = (v20571 - v20579)
  t138 = (v20579 + v20510)
  t139 = (v20643 + v20635)
  t140 = concat(extract<63:8>(v20500), 0x1)
  t141 = (v21254 * v21256)
  t142 = (v21256 - v21262)
  t143 = (v21309 - v21290)
  t144 = (v21357 + v21349)
  t145 = (v21258 - v21543)
  t146 = (v21553 + v21539)
  t147 = (v21585 + v21577)
  t148 = (v21595 - v21543)
  t149 = (v21605 + v21530)
  t150 = (v21655 + v21653)
  t151 = (v22138 + v22088)
  t152 = (v22138 - v22082)
  t153 = (v22082 + v22088)
  t154 = zext<?>(v22217)
  t155 = (v22209 - 0x10)
  t156 = (v22220 & 0xfffffffffffffff0)
  t157 = zext<?>(v22253)
  t158 = (v22277 - v22160)
  t159 = (v22287 >> 0x6)
  t160 = (v22279 & 0x3f)
  t161 = zext<?>(v22305)
  t162 = zext<?>(v22308)
  t163 = zext<?>(v22311)
  t164 = zext<?>(v22314)
  t165 = (v22246 - 0x40)
  t166 = (v22289 - 0x1)
  t167 = zext<?>(v22411)
  t168 = zext<?>(v22414)
  t169 = zext<?>(v22417)
  t170 = zext<?>(v22420)
  t171 = (v22336 - 0x40)
  t172 = (v22344 - 0x1)
  t173 = zext<?>(v22517)
  t174 = zext<?>(v22520)
  t175 = zext<?>(v22523)
  t176 = zext<?>(v22526)
  t177 = (v22442 - 0x40)
  t178 = (v22450 - 0x1)
  t179 = zext<?>(v22623)
  t180 = zext<?>(v22626)
  t181 = zext<?>(v22629)
  t182 = zext<?>(v22632)
  t183 = (v22548 - 0x40)
  t184 = (v22556 - 0x1)
  t185 = zext<?>(v22729)
  t186 = zext<?>(v22732)
  t187 = zext<?>(v22735)
  t188 = zext<?>(v22738)
  t189 = (v22654 - 0x40)
  t190 = (v22662 - 0x1)
  t191 = zext<?>(v22835)
  t192 = zext<?>(v22838)
  t193 = zext<?>(v22841)
  t194 = zext<?>(v22844)
  t195 = (v22760 - 0x40)
  t196 = (v22768 - 0x1)
  t197 = zext<?>(v22941)
  t198 = zext<?>(v22944)
  t199 = zext<?>(v22947)
  t200 = zext<?>(v22950)
  t201 = (v22866 - 0x40)
  t202 = (v22874 - 0x1)
  t203 = zext<?>(v23047)
  t204 = zext<?>(v23050)
  t205 = zext<?>(v23053)
  t206 = (v22972 - 0x40)
  t207 = (v22980 - 0x1)
  t208 = (v23077 - 0x40)
  t209 = (v23085 - 0x1)
  t210 = (v23179 - 0x40)
  t211 = (v23187 - 0x1)
  t212 = (v23281 - 0x40)
  t213 = (v23289 - 0x1)
  t214 = (v23383 - 0x40)
  t215 = (v23391 - 0x1)
  t216 = (v23485 - 0x40)
  t217 = (v23493 - 0x1)
  t218 = (v23587 - 0x40)
  t219 = (v23595 - 0x1)
  t220 = (v23689 - 0x40)
  t221 = (v23697 - 0x1)
  t222 = (v23791 - 0x40)
  t223 = (v23799 - 0x1)
  t224 = (v23893 - 0x40)
  t225 = (v23901 - 0x1)
  t226 = (v23995 - 0x40)
  t227 = (v24003 - 0x1)
  t228 = (v24097 - 0x40)
  t229 = (v24105 - 0x1)
  t230 = (v24199 - 0x40)
  t231 = (v24207 - 0x1)
  t232 = (v24301 - 0x40)
  t233 = (v24309 - 0x1)
  t234 = (v24403 - 0x40)
  t235 = (v24411 - 0x1)
  t236 = (v24505 - 0x40)
  t237 = (v24513 - 0x1)
  t238 = (v24607 - 0x40)
  t239 = (v24615 - 0x1)
  t240 = (v24709 - 0x40)
  t241 = (v24717 - 0x1)
  t242 = (v24811 - 0x40)
  t243 = (v24819 - 0x1)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2403)
  t308 = extract<55:48>(v2403)
  t309 = extract<47:40>(v2403)
  t310 = extract<39:32>(v2403)
  t311 = extract<31:24>(v2403)
  t312 = extract<23:16>(v2403)
  t313 = extract<15:8>(v2403)
  t314 = extract<63:56>(v2059)
  t315 = extract<55:48>(v2059)
  t316 = extract<47:40>(v2059)
  t317 = extract<39:32>(v2059)
  t318 = extract<31:24>(v2059)
  t319 = extract<23:16>(v2059)
  t320 = extract<15:8>(v2059)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v2896)
  t329 = extract<55:48>(v2896)
  t330 = extract<47:40>(v2896)
  t331 = extract<39:32>(v2896)
  t332 = extract<31:24>(v2896)
  t333 = extract<23:16>(v2896)
  t334 = extract<15:8>(v2896)
  t335 = extract<63:56>(v2911)
  t336 = extract<55:48>(v2911)
  t337 = extract<47:40>(v2911)
  t338 = extract<39:32>(v2911)
  t339 = extract<31:24>(v2911)
  t340 = extract<23:16>(v2911)
  t341 = extract<15:8>(v2911)
  t342 = (v2919 - v2928)
  t343 = (extract<31:0>(v2956) + extract<31:0>(v2976))
  t344 = (v2945 - v2928)
  t345 = ((v3000 + extract<31:0>(v2998)) + zext<?>(v3011))
  t346 = (v3017 - 0x1)
  t347 = extract<63:56>(v3041)
  t348 = extract<55:48>(v3041)
  t349 = extract<47:40>(v3041)
  t350 = extract<39:32>(v3041)
  t351 = extract<31:24>(v3041)
  t352 = extract<23:16>(v3041)
  t353 = extract<15:8>(v3041)
  t354 = extract<63:56>(v3097)
  t355 = extract<55:48>(v3097)
  t356 = extract<47:40>(v3097)
  t357 = extract<39:32>(v3097)
  t358 = extract<31:24>(v3097)
  t359 = extract<23:16>(v3097)
  t360 = extract<15:8>(v3097)
  t361 = extract<63:56>(v3110)
  t362 = extract<55:48>(v3110)
  t363 = extract<47:40>(v3110)
  t364 = extract<39:32>(v3110)
  t365 = extract<31:24>(v3110)
  t366 = extract<23:16>(v3110)
  t367 = extract<15:8>(v3110)
  t368 = extract<63:56>(v3136)
  t369 = extract<55:48>(v3136)
  t370 = extract<47:40>(v3136)
  t371 = extract<39:32>(v3136)
  t372 = extract<31:24>(v3136)
  t373 = extract<23:16>(v3136)
  t374 = extract<15:8>(v3136)
  t375 = extract<63:56>(v3175)
  t376 = extract<55:48>(v3175)
  t377 = extract<47:40>(v3175)
  t378 = extract<39:32>(v3175)
  t379 = extract<31:24>(v3175)
  t380 = extract<23:16>(v3175)
  t381 = extract<15:8>(v3175)
  t382 = extract<63:56>(v3201)
  t383 = extract<55:48>(v3201)
  t384 = extract<47:40>(v3201)
  t385 = extract<39:32>(v3201)
  t386 = extract<31:24>(v3201)
  t387 = extract<23:16>(v3201)
  t388 = extract<15:8>(v3201)
  t389 = extract<63:56>(v3242)
  t390 = extract<55:48>(v3242)
  t391 = extract<47:40>(v3242)
  t392 = extract<39:32>(v3242)
  t393 = extract<31:24>(v3242)
  t394 = extract<23:16>(v3242)
  t395 = extract<15:8>(v3242)
  t396 = extract<63:56>(v2954)
  t397 = extract<55:48>(v2954)
  t398 = extract<47:40>(v2954)
  t399 = extract<39:32>(v2954)
  t400 = extract<31:24>(v2954)
  t401 = extract<23:16>(v2954)
  t402 = extract<15:8>(v2954)
  t403 = extract<63:56>(v3214)
  t404 = extract<55:48>(v3214)
  t405 = extract<47:40>(v3214)
  t406 = extract<39:32>(v3214)
  t407 = extract<31:24>(v3214)
  t408 = extract<23:16>(v3214)
  t409 = extract<15:8>(v3214)
  t410 = (v3338 - v3323)
  t411 = ((extract<31:0>(v3345) + extract<31:0>(v2976)) + zext<?>(v3354))
  t412 = extract<31:0>(v6475)
  t413 = (v6477 & 0x1fffffff)
  t414 = extract<31:24>(v6480)
  t415 = extract<23:16>(v6480)
  t416 = extract<15:8>(v6480)
  t417 = extract<31:0>((0x1c + v6475))
  t418 = (v6495 & 0x1fffffff)
  t419 = extract<31:0>(v6508)
  t420 = (v6515 & 0x1fffffff)
  t421 = extract<31:24>(v6518)
  t422 = extract<23:16>(v6518)
  t423 = extract<15:8>(v6518)
  t424 = (v6498 - 0x1c)
  t425 = extract<31:0>((v6548 + v6508))
  t426 = extract<63:56>(v6569)
  t427 = extract<55:48>(v6569)
  t428 = extract<47:40>(v6569)
  t429 = extract<39:32>(v6569)
  t430 = extract<31:24>(v6569)
  t431 = extract<23:16>(v6569)
  t432 = extract<15:8>(v6569)
  t433 = (v6550 & 0x1fffffff)
  t434 = ((((v6542 == 1) ? 0x1 : 0x0) & ((v6592 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6569))
  t435 = zext<?>(v6611)
  t436 = extract<63:56>(v6660)
  t437 = extract<55:48>(v6660)
  t438 = extract<47:40>(v6660)
  t439 = extract<39:32>(v6660)
  t440 = extract<31:24>(v6660)
  t441 = extract<23:16>(v6660)
  t442 = extract<15:8>(v6660)
  t443 = extract<31:0>(v6701)
  t444 = (v6703 & 0x1fffffff)
  t445 = extract<31:24>(v6708)
  t446 = extract<23:16>(v6708)
  t447 = extract<15:8>(v6708)
  t448 = extract<7:0>(v6708)
  t449 = extract<31:0>((0x1 + v6701))
  t450 = (v6723 & 0x1fffffff)
  t451 = extract<63:56>(v6738)
  t452 = extract<55:48>(v6738)
  t453 = extract<47:40>(v6738)
  t454 = extract<39:32>(v6738)
  t455 = extract<31:24>(v6738)
  t456 = extract<23:16>(v6738)
  t457 = extract<15:8>(v6738)
  t458 = extract<31:0>(v6738)
  t459 = (v6756 & 0x1fffffff)
  t460 = extract<31:24>(v6759)
  t461 = extract<23:16>(v6759)
  t462 = extract<15:8>(v6759)
  t463 = (v6728 - 0x1)
  t464 = (v6786 + zext<?>(v6780))
  t465 = (v6723 | v6789)
  t466 = extract<63:56>(v6820)
  t467 = extract<55:48>(v6820)
  t468 = extract<47:40>(v6820)
  t469 = extract<39:32>(v6820)
  t470 = extract<31:24>(v6820)
  t471 = extract<23:16>(v6820)
  t472 = extract<15:8>(v6820)
  t473 = (v6798 & 0x1fffffff)
  t474 = (v6838 - 0x1)
  t475 = extract<31:0>(v6820)
  t476 = (extract<7:0>(v6820) + zext<?>(v6848))
  t477 = zext<?>(v6867)
  t478 = extract<31:0>((0x20 + v7114))
  t479 = (v7116 & 0x1fffffff)
  t480 = (v7121 - v6480)
  t481 = (extract<31:0>(v6508) + zext<?>(v7131))
  t482 = (v7137 & 0x1fffffff)
  t483 = (v7169 - v6518)
  t484 = (extract<7:0>(v7187) + zext<?>(v7181))
  t485 = zext<?>(v7197)
  t486 = extract<31:0>((0x5 + v7308))
  t487 = (v7310 & 0x1fffffff)
  t488 = (v7313 - 0x5)
  t489 = (extract<31:0>(v7338) + extract<31:0>(v7336))
  t490 = (v7340 & 0x1fffffff)
  t491 = ((((v7330 == 1) ? 0x1 : 0x0) & ((v7370 == 1) ? 0x1 : 0x0)) + v6835)
  t492 = zext<?>(v7389)
  t493 = extract<31:0>(v7420)
  t494 = (v7458 & 0xfffff)
  t495 = (v7429 & 0xfffff)
  t496 = extract<63:56>(v7414)
  t497 = extract<55:48>(v7414)
  t498 = extract<47:40>(v7414)
  t499 = extract<39:32>(v7414)
  t500 = extract<31:24>(v7414)
  t501 = extract<23:16>(v7414)
  t502 = extract<15:8>(v7414)
  t503 = extract<31:0>(v7461)
  t504 = (v7571 >> 0x14)
  t505 = extract<31:0>(v7613)
  t506 = (v7621 << 0x14)
  t507 = (v7481 + v7630)
  t508 = extract<31:0>((0x9 + v10305))
  t509 = (v10307 & 0x1fffffff)
  t510 = (v10312 - v6708)
  t511 = (extract<31:0>(v10328) + zext<?>(v10322))
  t512 = (v10330 & 0x1fffffff)
  t513 = (v10355 - v6759)
  t514 = (extract<7:0>(v10371) + zext<?>(v10365))
  t515 = zext<?>(v10387)
  t516 = extract<31:0>(v3201)
  t517 = extract<63:56>(v10580)
  t518 = extract<55:48>(v10580)
  t519 = extract<47:40>(v10580)
  t520 = extract<39:32>(v10580)
  t521 = extract<31:24>(v10580)
  t522 = extract<23:16>(v10580)
  t523 = extract<15:8>(v10580)
  t524 = extract<63:56>(v10603)
  t525 = extract<55:48>(v10603)
  t526 = extract<47:40>(v10603)
  t527 = extract<39:32>(v10603)
  t528 = extract<31:24>(v10603)
  t529 = extract<23:16>(v10603)
  t530 = extract<15:8>(v10603)
  t531 = extract<63:56>(v21182)
  t532 = extract<55:48>(v21182)
  t533 = extract<47:40>(v21182)
  t534 = extract<39:32>(v21182)
  t535 = extract<31:24>(v21182)
  t536 = extract<23:16>(v21182)
  t537 = extract<15:8>(v21182)
  t538 = extract<63:56>(v20500)
  t539 = extract<55:48>(v20500)
  t540 = extract<47:40>(v20500)
  t541 = extract<39:32>(v20500)
  t542 = extract<31:24>(v20500)
  t543 = extract<23:16>(v20500)
  t544 = extract<15:8>(v20500)
  t545 = extract<63:56>(v20659)
  t546 = extract<55:48>(v20659)
  t547 = extract<47:40>(v20659)
  t548 = extract<39:32>(v20659)
  t549 = extract<31:24>(v20659)
  t550 = extract<23:16>(v20659)
  t551 = extract<15:8>(v20659)
  t552 = extract<63:56>(v21290)
  t553 = extract<55:48>(v21290)
  t554 = extract<47:40>(v21290)
  t555 = extract<39:32>(v21290)
  t556 = extract<31:24>(v21290)
  t557 = extract<23:16>(v21290)
  t558 = extract<15:8>(v21290)
  t559 = extract<63:56>(v21779)
  t560 = extract<55:48>(v21779)
  t561 = extract<47:40>(v21779)
  t562 = extract<39:32>(v21779)
  t563 = extract<31:24>(v21779)
  t564 = extract<23:16>(v21779)
  t565 = extract<15:8>(v21779)
  t566 = (v22189 - v22082)
  t567 = concat(v1023, v1021, v1019, v1017, v1015, v1013, v1011, v1009, v1007, v1005, v1003, v1001, v999, v997, v995, v993)
  t568 = (extract<7:0>(v22220) & 0xf)
  t569 = concat(v1005, v1003, v1001, v999, v997, v995, v993, v991, v989, v987, v985, v983, v981, v979, v977, v975)
  t570 = concat(v973, v971, v969, v967, v965, v963, v961, v959, v957, v955, v953, v951, v949, v947, v945, v943)
  t571 = concat(v941, v939, v937, v935, v933, v931, v929, v927, v925, v923, v921, v919, v917, v915, v913, v911)
  t572 = concat(v909, v907, v905, v903, v901, v899, v897, v895, v893, v891, v889, v887, v885, v883, v881, v879)
  t573 = concat(v877, v875, v873, v871, v869, v867, v865, v863, v861, v859, v857, v855, v853, v851, v849, v847)
  t574 = concat(v845, v843, v841, v839, v837, v835, v833, v831, v829, v827, v825, v823, v821, v819, v817, v815)
  t575 = concat(v813, v811, v809, v807, v805, v803, v801, v799, v797, v795, v793, v791, v789, v787, v785, v783)
  t576 = concat(v781, v779, v777, v775, v773, v771, v769, v767, v765, v763, v761, v759, v757, v755, v753, v751)
  t577 = concat(v749, v747, v745, v743, v741, v739, v737, v735, v733, v731, v729, v727, v725, v723, v721, v719)
  t578 = concat(v717, v715, v713, v711, v709, v707, v705, v703, v701, v699, v697, v695, v693, v691, v689, v687)
  t579 = concat(v685, v683, v681, v679, v677, v675, v673, v671, v669, v667, v665, v663, v661, v659, v657, v655)
  t580 = concat(v653, v651, v649, v647, v645, v643, v641, v639, v637, v635, v633, v631, v629, v627, v625, v623)
  t581 = concat(v621, v619, v617, v615, v613, v611, v609, v607, v605, v603, v601, v599, v597, v595, v593, v591)
  t582 = concat(v589, v587, v585, v583, v581, v579, v577, v575, v573, v571, v569, v567, v565, v563, v561, v559)
  t583 = concat(v557, v555, v553, v551, v549, v547, v545, v543, v541, v539, v537, v535, v533, v531, v529, v527)
  t584 = concat(v525, v523, v521, v519, v517, v515, v513, v511, v509, v507, v505, v503, v501, v499, v497, v495)
  t585 = concat(v493, v491, v489, v487, v485, v483, v481, v479, v477, v475, v473, v471, v469, v467, v465, v463)
  t586 = concat(v461, v459, v457, v455, v453, v451, v449, v447, v445, v443, v441, v439, v437, v435, v433, v431)
  t587 = concat(v429, v427, v425, v423, v421, v419, v417, v415, v413, v411, v409, v407, v405, v403, v401, v399)
  t588 = concat(v397, v395, v393, v391, v389, v387, v385, v383, v381, v379, v377, v375, v373, v371, v369, v367)
  t589 = concat(v365, v363, v361, v359, v357, v355, v353, v351, v349, v347, v345, v343, v341, v339, v337, v335)
  t590 = concat(v333, v331, v329, v327, v325, v323, v321, v319, v317, v315, v313, v311, v309, v307, v305, v303)
  t591 = concat(v301, v299, v297, v295, v293, v291, v289, v287, v285, v283, v281, v279, v277, v275, v273, v271)
  t592 = concat(v269, v267, v265, v263, v261, v259, v257, v255, v253, v251, v249, v247, v245, v243, v241, v239)
  t593 = concat(v237, v235, v233, v231, v229, v227, v225, v223, v221, v219, v217, v215, v213, v211, v209, v207)
  t594 = concat(v205, v203, v201, v199, v197, v195, v193, v191, v189, v187, v185, v183, v181, v179, v177, v175)
  t595 = concat(v173, v171, v169, v167, v165, v163, v161, v159, v157, v155, v153, v151, v149, v147, v145, v143)
  t596 = concat(v141, v139, v137, v135, v133, v131, v129, v127, v125, v123, v121, v119, v117, v115, v113, v111)
  t597 = concat(v109, v107, v105, v103, v101, v99, v97, v95, v93, v91, v89, v87, v85, v83, v81, v79)
  t598 = concat(v77, v75, v73, v71, v69, v67, v65, v63, v61, v59, v57, v55, v53, v51, v49, v47)
  t599 = concat(v45, v43, v41, v39, v37, v35, v33, v31, v29, v27, v25, v23, v21, v19, v17, v15)
  t600 = concat(v13, v11, v9, v7, v5, v3, v1, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14023df57: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416bc115: mov rbp, rsp
    rbp = v2770;

    // 0x1416bc11f: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x1416bc124: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1416bc12c: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1416bc166: sub rax, rcx
    rax = t1;

    // 0x1416bc16d: mov r15, rsi
    r15 = v2840;

    // 0x1416bc174: add rax, rcx
    rax = v2794;

    // 0x1416bc18b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1416bc1a4: imul r8, rcx
    r8 = t2;

    // 0x1416bc1b2: mov rdx, r8
    rdx = v2911;

    // 0x1416bc1b5: and rdx, rcx
    rdx = t3;

    // 0x1416bc1b8: lea rsi, [r8 + rbx]
    rsi = t4;

    // 0x1416bc1bc: and rsi, rcx
    rsi = t5;

    // 0x1416bc1bf: lea rdi, [r8 + rbx]
    rdi = t4;

    // 0x1416bc1c3: add rdi, -0x24
    rdi = t6;

    // 0x1416bc1c7: and rdi, rcx
    rdi = t7;

    // 0x1416bc1ca: mov r10, rbx
    r10 = v2792;

    // 0x1416bc1cd: mov r13, rbx
    r13 = v2792;

    // 0x1416bc1d0: shr r10, 0x28
    r10 = t8;

    // 0x1416bc1d4: mov rcx, r8
    rcx = v2911;

    // 0x1416bc1de: shr rcx, 0x28
    rcx = t9;

    // 0x1416bc1e7: seta bl
    rbx = t10;

    // 0x1416bc1ea: add r10d, ecx
    r10 = t11;

    // 0x1416bc1f0: adc r10d, ebx
    r10 = t12;

    // 0x1416bc1f3: dec r10d
    r10 = t13;

    // 0x1416bc1f6: shl r10, 0x28
    r10 = t14;

    // 0x1416bc1fa: or r10, rdi
    r10 = t15;

    // 0x1416bc204: mov rdx, r10
    rdx = v3041;

    // 0x1416bc207: sub rdx, rax
    rdx = t16;

    // 0x1416bc212: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1416bc21d: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1416bc229: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1416bc23e: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1416bc24d: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1416bc25c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1416bc26b: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1416bc27a: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1416bc289: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1416bc298: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1416bc2be: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1416bc2e1: sub rax, r13
    rax = t17;

    // 0x1416bc2e8: mov rsi, rax
    rsi = v3289;

    // 0x1416bc2ef: mov rdx, r9
    rdx = v3214;

    // 0x1416bc2f9: mov rax, r9
    rax = v3214;

    // 0x1416bc306: and rax, r9
    rax = t18;

    // 0x1416bc309: add r8, rdx
    r8 = t19;

    // 0x1416bc30c: and r8, r9
    r8 = t20;

    // 0x1416bc30f: shr rdx, 0x28
    rdx = t21;

    // 0x1416bc316: adc edx, ecx
    rdx = t22;

    // 0x1416bc318: shl rdx, 0x28
    rdx = t23;

    // 0x1416bc31c: sub r8, r13
    r8 = t24;

    // 0x1416bc31f: sub r8, rsi
    r8 = v3376;

    // 0x1416bc322: add r8, rdx
    r8 = t25;

    // 0x1416bc325: mov rsi, r8
    rsi = v3392;

    // 0x1416bc328: mov rax, qword ptr [rbp - 0x1b0]
    rax = v2796;

    // 0x1416bc354: mov r8, rax
    r8 = v3423;

    // 0x1416bc3b7: mov r14, r8
    r14 = v3457;

    // 0x1416bc42c: mov r9, qword ptr [rbp - 0x20]
    r9 = v3567;

    // 0x1416bc4a8: add rax, rdx
    rax = v3979;

    // 0x1416bc4bb: mov r9, rax
    r9 = v4007;

    // 0x1416bc4c3: mov rsi, rax
    rsi = v4032;

    // 0x1416bc4dd: mov r13, r9
    r13 = v4028;

    // 0x1416bc59f: mov r9, r13
    r9 = v4070;

    // 0x1416bc633: mov r15, qword ptr [rbp - 0x110]
    r15 = v4287;

    // 0x1416bc63a: mov rax, qword ptr [rbp - 0xc0]
    rax = v4138;

    // 0x1416bc76d: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4287;

    // 0x1416bc832: mov r14, qword ptr [rbp - 0x30]
    r14 = v4887;

    // 0x1416bc886: mov rcx, r14
    rcx = v5400;

    // 0x1416bc8da: mov rsi, rcx
    rsi = v5668;

    // 0x1416bc95f: mov r15, r11
    r15 = v5687;

    // 0x1416bca75: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3255;

    // 0x1416bca7f: mov rdi, rsi
    rdi = v6324;

    // 0x1416bcab0: mov r14, qword ptr [rbp - 0x18]
    r14 = v2954;

    // 0x1416bcab4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3289;

    // 0x1416bcab8: add rcx, r14
    rcx = v6441;

    // 0x1416bcabb: mov r10, qword ptr [rbp - 0x68]
    r10 = v2894;

    // 0x1416bcac5: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3510;

    // 0x1416bcad4: mov rax, qword ptr [rbp - 0x1f0]
    rax = v3214;

    // 0x1416bcadb: mov edx, eax
    rdx = t26;

    // 0x1416bcadd: and edx, ecx
    rdx = t27;

    // 0x1416bcae5: lea esi, [rax + 0x1c]
    rsi = t28;

    // 0x1416bcae8: and esi, ecx
    rsi = t29;

    // 0x1416bcaea: mov rdx, rax
    rdx = v6475;

    // 0x1416bcaed: shr rdx, 0x1d
    rdx = t30;

    // 0x1416bcaf1: mov edi, edx
    rdi = t31;

    // 0x1416bcaf3: and edi, ecx
    rdi = t32;

    // 0x1416bcb01: setb r8b
    r8 = t33;

    // 0x1416bcb05: lea r9d, [r8 + rdx]
    r9 = t34;

    // 0x1416bcb09: mov rdi, r9
    rdi = v6551;

    // 0x1416bcb0c: shl rdi, 0x1d
    rdi = t35;

    // 0x1416bcb10: or rsi, rdi
    rsi = t36;

    // 0x1416bcb13: shr rax, 0x3a
    rax = t37;

    // 0x1416bcb25: sete bl
    rbx = t38;

    // 0x1416bcb28: and r8b, bl
    r8 = t39;

    // 0x1416bcb2b: add r8b, al
    r8 = t40;

    // 0x1416bcb2e: movzx r8d, r8b
    r8 = t41;

    // 0x1416bcb32: shl r8, 0x3a
    r8 = t42;

    // 0x1416bcb40: and rsi, rax
    rsi = t43;

    // 0x1416bcb43: or rsi, r8
    rsi = t44;

    // 0x1416bcb46: mov r11, rsi
    r11 = v6631;

    // 0x1416bcb49: mov rax, qword ptr [rbp - 0xe0]
    rax = v3201;

    // 0x1416bcb50: sub r11, rax
    r11 = t45;

    // 0x1416bcb53: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2840;

    // 0x1416bcb62: mov rbx, r12
    rbx = v6656;

    // 0x1416bcb65: sub rbx, rax
    rbx = t46;

    // 0x1416bcb6f: sub rbx, r11
    rbx = v6660;

    // 0x1416bcb72: add r11, rax
    r11 = v6640;

    // 0x1416bcb79: mov r8, r10
    r8 = v6453;

    // 0x1416bcb7c: mov rcx, r14
    rcx = v6441;

    // 0x1416bcb7f: mov r9d, ecx
    r9 = t47;

    // 0x1416bcb88: and r9d, r14d
    r9 = t48;

    // 0x1416bcb8f: lea r10d, [rcx + 1]
    r10 = t49;

    // 0x1416bcb93: mov r9d, r10d
    r9 = t49;

    // 0x1416bcb96: and r9d, r14d
    r9 = t50;

    // 0x1416bcb99: mov r13, rcx
    r13 = v6701;

    // 0x1416bcb9c: shr r13, 0x1d
    r13 = t51;

    // 0x1416bcba4: mov eax, r13d
    rax = t52;

    // 0x1416bcba7: and eax, r14d
    rax = t53;

    // 0x1416bcbbb: mov r14d, r13d
    r14 = t54;

    // 0x1416bcbbe: adc r14d, 0
    r14 = t55;

    // 0x1416bcbc2: or r10d, r14d
    r10 = t56;

    // 0x1416bcbc5: shl r14, 0x1d
    r14 = t57;

    // 0x1416bcbc9: or r9, r14
    r9 = t58;

    // 0x1416bcbcc: shr rcx, 0x3a
    rcx = t59;

    // 0x1416bcbd4: and r10d, r15d
    r10 = t60;

    // 0x1416bcbda: mov r10d, ecx
    r10 = t61;

    // 0x1416bcbdd: adc r10b, 0
    r10 = t62;

    // 0x1416bcbe5: movzx r10d, r10b
    r10 = t63;

    // 0x1416bcbe9: shl r10, 0x3a
    r10 = t64;

    // 0x1416bcbf7: and r9, rax
    r9 = t65;

    // 0x1416bcbfa: or r9, r10
    r9 = t66;

    // 0x1416bcc29: sub rsi, r9
    rsi = t67;

    // 0x1416bcc30: mov rcx, rdi
    rcx = v6650;

    // 0x1416bcc33: mov r14, r12
    r14 = v6656;

    // 0x1416bcc36: sub r14, r9
    r14 = t68;

    // 0x1416bcc39: sub r14, rsi
    r14 = v6956;

    // 0x1416bcc69: lea r10, [rsi + r9]
    r10 = v6887;

    // 0x1416bcc7c: mov r13, rcx
    r13 = v6952;

    // 0x1416bcc90: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v2796;

    // 0x1416bcc9a: mov rax, qword ptr [rbp - 0x1f0]
    rax = v3214;

    // 0x1416bcca1: lea r11d, [rax + 0x20]
    r11 = t69;

    // 0x1416bccaa: and r11d, ecx
    r11 = t70;

    // 0x1416bccb4: adc edx, 0
    rdx = t71;

    // 0x1416bccbb: mov eax, edx
    rax = t71;

    // 0x1416bccbd: shl rdx, 0x1d
    rdx = t72;

    // 0x1416bccc1: or r11, rdx
    r11 = t73;

    // 0x1416bccc4: and eax, ecx
    rax = t74;

    // 0x1416bccd1: mov rax, qword ptr [rbp - 0x168]
    rax = v6569;

    // 0x1416bccd8: adc al, 0
    rax = t75;

    // 0x1416bccda: movzx eax, al
    rax = t76;

    // 0x1416bccdd: shl rax, 0x3a
    rax = t77;

    // 0x1416bcceb: and r11, rdi
    r11 = t78;

    // 0x1416bccee: or r11, rax
    r11 = t79;

    // 0x1416bccfe: mov rcx, rax
    rcx = v7226;

    // 0x1416bcd01: add rax, qword ptr [rbp - 0x108]
    rax = t80;

    // 0x1416bcd08: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3201;

    // 0x1416bcd0f: sub rcx, rdx
    rcx = t81;

    // 0x1416bcd12: add rcx, r11
    rcx = t82;

    // 0x1416bcd19: sub rax, rcx
    rax = v7236;

    // 0x1416bcd1c: add r9, rdx
    r9 = t83;

    // 0x1416bcd1f: add r9, rcx
    r9 = v7274;

    // 0x1416bcd22: mov r15, r8
    r15 = v6699;

    // 0x1416bcd29: add r9, rax
    r9 = v7282;

    // 0x1416bcd3a: mov rax, qword ptr [rbp - 0x18]
    rax = v2954;

    // 0x1416bcd3e: lea r8d, [rax + 5]
    r8 = t84;

    // 0x1416bcd42: and r8d, ebx
    r8 = t85;

    // 0x1416bcd4b: setb al
    rax = t86;

    // 0x1416bcd4e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6738;

    // 0x1416bcd52: add ecx, eax
    rcx = t87;

    // 0x1416bcd54: mov rdx, rcx
    rdx = v7341;

    // 0x1416bcd57: shl rdx, 0x1d
    rdx = t88;

    // 0x1416bcd5b: or r8, rdx
    r8 = t89;

    // 0x1416bcd64: sete cl
    rcx = t90;

    // 0x1416bcd67: and al, cl
    rax = t91;

    // 0x1416bcd69: add al, byte ptr [rbp - 0x38]
    rax = t92;

    // 0x1416bcd6c: movzx eax, al
    rax = t93;

    // 0x1416bcd6f: shl rax, 0x3a
    rax = t94;

    // 0x1416bcd73: and r8, rdi
    r8 = t95;

    // 0x1416bcd76: or r8, rax
    r8 = t96;

    // 0x1416bcd79: mov rdi, r8
    rdi = v7407;

    // 0x1416bcd7c: mov rcx, rsi
    rcx = v7306;

    // 0x1416bcd81: mov r8, qword ptr [rbp - 0x218]
    r8 = v3175;

    // 0x1416bcd8b: add esi, r8d
    rsi = t97;

    // 0x1416bcd8e: mov r9, rcx
    r9 = v7416;

    // 0x1416bcd91: mov ecx, esi
    rcx = t97;

    // 0x1416bcd93: sub esi, eax
    rsi = t97;

    // 0x1416bcd95: sub esi, eax
    rsi = t97;

    // 0x1416bcd97: mov edx, r8d
    rdx = t98;

    // 0x1416bcd9a: mov r14, r8
    r14 = v7420;

    // 0x1416bcda2: and edx, ebx
    rdx = t99;

    // 0x1416bcda4: and ecx, ebx
    rcx = t100;

    // 0x1416bcda6: and esi, ebx
    rsi = t101;

    // 0x1416bcdaf: sub r11, rdi
    r11 = t102;

    // 0x1416bcdc4: mov rbx, r13
    rbx = v7523;

    // 0x1416bcdc7: sub rbx, rdi
    rbx = t103;

    // 0x1416bcdca: sub rbx, r11
    rbx = v7527;

    // 0x1416bcdcd: mov r8, r15
    r8 = v7290;

    // 0x1416bcddb: mov r11, r9
    r11 = v7438;

    // 0x1416bcde4: mov r9d, r14d
    r9 = t104;

    // 0x1416bcde7: shr r9d, 0x14
    r9 = t105;

    // 0x1416bcdf6: adc r9w, bx
    r9 = t106;

    // 0x1416bcdfa: sub r9d, eax
    r9 = t107;

    // 0x1416bcdfd: shl r9d, 0x14
    r9 = t108;

    // 0x1416bce01: sub esi, r11d
    rsi = t101;

    // 0x1416bce04: mov rbx, r11
    rbx = v7560;

    // 0x1416bce0e: add esi, r9d
    rsi = t109;

    // 0x1416bce1e: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v3149;

    // 0x1416bce28: mov rax, r13
    rax = v7679;

    // 0x1416bce44: imul rcx, rax
    rcx = v7699;

    // 0x1416bce5f: mov rax, qword ptr [rbp - 0x60]
    rax = v3123;

    // 0x1416bce63: mov r10, rax
    r10 = v7751;

    // 0x1416bce6d: mov rcx, r10
    rcx = v7762;

    // 0x1416bce74: mov r9, r10
    r9 = v7762;

    // 0x1416bce88: mov r15, rax
    r15 = v7751;

    // 0x1416bce92: mov rcx, r15
    rcx = v7802;

    // 0x1416bce99: mov rdi, r15
    rdi = v7802;

    // 0x1416bcecb: mov r10, rax
    r10 = v7751;

    // 0x1416bced5: mov rcx, r10
    rcx = v7880;

    // 0x1416bcedc: mov r11, r10
    r11 = v7880;

    // 0x1416bcefd: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2840;

    // 0x1416bcf13: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v2796;

    // 0x1416bcf34: mov rsi, r12
    rsi = v7677;

    // 0x1416bcf4e: mov r14, rax
    r14 = v7751;

    // 0x1416bcf58: mov rcx, r14
    rcx = v8025;

    // 0x1416bcf5f: mov r12, r14
    r12 = v8025;

    // 0x1416bcfa6: sub rcx, r11
    rcx = v8117;

    // 0x1416bcfbc: sub r9, r11
    r9 = v8143;

    // 0x1416bcfbf: add rbx, r11
    rbx = v8151;

    // 0x1416bcfc2: mov r12, rdx
    r12 = v7936;

    // 0x1416bcfc9: sub r9, r10
    r9 = v8159;

    // 0x1416bcfcc: add rbx, r10
    rbx = v8167;

    // 0x1416bcfcf: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2894;

    // 0x1416bcfd7: add rbx, r9
    rbx = v8189;

    // 0x1416bd01f: mov rbx, rdx
    rbx = v8268;

    // 0x1416bd030: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v3188;

    // 0x1416bd037: mov r11, r14
    r11 = v8284;

    // 0x1416bd03a: xor r11, r10
    r11 = v8282;

    // 0x1416bd041: mov rcx, r11
    rcx = v8295;

    // 0x1416bd048: mov rdx, r11
    rdx = v8295;

    // 0x1416bd052: add rbx, r9
    rbx = v8276;

    // 0x1416bd06d: mov r10, r14
    r10 = v8284;

    // 0x1416bd070: mov rbx, r14
    rbx = v8284;

    // 0x1416bd073: xor r10, r9
    r10 = v8354;

    // 0x1416bd07a: mov rcx, r10
    rcx = v8367;

    // 0x1416bd081: mov r11, r10
    r11 = v8367;

    // 0x1416bd08e: mov r15, r11
    r15 = v8396;

    // 0x1416bd09b: xor r14, r10
    r14 = v8405;

    // 0x1416bd0a2: mov rcx, r14
    rcx = v8414;

    // 0x1416bd0a9: mov r11, r14
    r11 = v8414;

    // 0x1416bd0cb: mov r10, rbx
    r10 = v8358;

    // 0x1416bd0ce: xor r10, r9
    r10 = v8465;

    // 0x1416bd0d5: mov rcx, r10
    rcx = v8476;

    // 0x1416bd0dc: mov r14, r10
    r14 = v8476;

    // 0x1416bd10a: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v3041;

    // 0x1416bd118: sub r9, r11
    r9 = t110;

    // 0x1416bd151: mov r14, rbx
    r14 = v8358;

    // 0x1416bd154: xor r14, r10
    r14 = v8612;

    // 0x1416bd15b: mov rcx, r14
    rcx = v8623;

    // 0x1416bd162: mov r15, r14
    r15 = v8623;

    // 0x1416bd18e: mov rbx, rcx
    rbx = v8684;

    // 0x1416bd1a9: mov rcx, rax
    rcx = v8713;

    // 0x1416bd1b0: mov r11, rax
    r11 = v8713;

    // 0x1416bd1cf: mov rax, r11
    rax = v8753;

    // 0x1416bd1d2: sub rax, r9
    rax = v8775;

    // 0x1416bd1ea: add rbx, r9
    rbx = v8771;

    // 0x1416bd1fa: mov r13, qword ptr [rbp - 0x210]
    r13 = v3216;

    // 0x1416bd20f: mov r10, rax
    r10 = v8818;

    // 0x1416bd212: xor r10, r9
    r10 = v8822;

    // 0x1416bd219: mov rcx, r10
    rcx = v8833;

    // 0x1416bd220: mov r11, r10
    r11 = v8833;

    // 0x1416bd234: mov r15, rax
    r15 = v8818;

    // 0x1416bd237: xor r15, r14
    r15 = v8862;

    // 0x1416bd23e: mov rcx, r15
    rcx = v8873;

    // 0x1416bd245: mov rdx, r15
    rdx = v8873;

    // 0x1416bd24c: shr rdx, cl
    rdx = v8888;

    // 0x1416bd27f: sub rcx, rbx
    rcx = v8957;

    // 0x1416bd286: mov rdi, rcx
    rdi = v8967;

    // 0x1416bd2b1: mov r14, rax
    r14 = v8818;

    // 0x1416bd2b4: xor r14, r11
    r14 = v9009;

    // 0x1416bd2bb: mov rcx, r14
    rcx = v9020;

    // 0x1416bd2c2: mov r15, r14
    r15 = v9020;

    // 0x1416bd2fe: mov r15, rax
    r15 = v8818;

    // 0x1416bd301: xor r15, r14
    r15 = v9103;

    // 0x1416bd308: mov rcx, r15
    rcx = v9114;

    // 0x1416bd30f: mov r12, r15
    r12 = v9114;

    // 0x1416bd316: shr r12, cl
    r12 = v9129;

    // 0x1416bd345: mov r12, rcx
    r12 = v9192;

    // 0x1416bd359: xor rax, r9
    rax = v9212;

    // 0x1416bd360: mov rcx, rax
    rcx = v9221;

    // 0x1416bd367: mov r14, rax
    r14 = v9221;

    // 0x1416bd37b: sub r14, rbx
    r14 = v9261;

    // 0x1416bd385: sub r14, rdi
    r14 = v9268;

    // 0x1416bd3b5: add rdx, rax
    rdx = v9307;

    // 0x1416bd3c2: mov r14, rdx
    r14 = v9317;

    // 0x1416bd3c5: xor r14, rax
    r14 = v9325;

    // 0x1416bd3cc: mov rcx, r14
    rcx = v9336;

    // 0x1416bd3d3: mov r15, r14
    r15 = v9336;

    // 0x1416bd3ec: add rcx, rbx
    rcx = v8799;

    // 0x1416bd3f9: sub r10, rcx
    r10 = v9390;

    // 0x1416bd40d: mov r12, rdx
    r12 = v9317;

    // 0x1416bd410: xor r12, rax
    r12 = v9411;

    // 0x1416bd417: mov rcx, r12
    rcx = v9422;

    // 0x1416bd41e: mov r14, r12
    r14 = v9422;

    // 0x1416bd449: mov r13, rdx
    r13 = v9317;

    // 0x1416bd44c: xor r13, r15
    r13 = v9478;

    // 0x1416bd453: mov rcx, r13
    rcx = v9489;

    // 0x1416bd45a: mov r12, r13
    r12 = v9489;

    // 0x1416bd47e: mov r9, rsi
    r9 = v8197;

    // 0x1416bd496: mov rax, qword ptr [rbp - 0x160]
    rax = v7414;

    // 0x1416bd49d: mov rcx, qword ptr [rbp - 0x158]
    rcx = v7508;

    // 0x1416bd4a4: lea rax, [rcx + rax]
    rax = v9580;

    // 0x1416bd4ba: mov r12, rdx
    r12 = v9317;

    // 0x1416bd4bd: xor r12, r15
    r12 = v9588;

    // 0x1416bd4c4: mov rcx, r12
    rcx = v9610;

    // 0x1416bd4cb: mov r13, r12
    r13 = v9610;

    // 0x1416bd4d5: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7545;

    // 0x1416bd50a: mov r12, rcx
    r12 = v9691;

    // 0x1416bd517: xor rdx, rax
    rdx = v9700;

    // 0x1416bd51e: mov rcx, rdx
    rcx = v9709;

    // 0x1416bd525: mov rdi, rdx
    rdi = v9709;

    // 0x1416bd540: mov rax, rdi
    rax = v9749;

    // 0x1416bd543: sub rax, rbx
    rax = v9767;

    // 0x1416bd546: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8971;

    // 0x1416bd54d: sub rax, rdx
    rax = v9769;

    // 0x1416bd550: sub rax, r11
    rax = v9779;

    // 0x1416bd553: sub rax, r10
    rax = v9787;

    // 0x1416bd560: mov r13, qword ptr [rbp - 0x48]
    r13 = v3255;

    // 0x1416bd564: mov r14, r13
    r14 = v9805;

    // 0x1416bd567: xor r14, r8
    r14 = v9803;

    // 0x1416bd56e: mov rcx, r14
    rcx = v9816;

    // 0x1416bd575: mov rdi, r14
    rdi = v9816;

    // 0x1416bd59d: mov r8, r13
    r8 = v9805;

    // 0x1416bd5a0: xor r8, rax
    r8 = v9866;

    // 0x1416bd5a7: mov rcx, r8
    rcx = v9877;

    // 0x1416bd5ae: mov r14, r8
    r14 = v9877;

    // 0x1416bd5d9: mov r14, r13
    r14 = v9805;

    // 0x1416bd5dc: xor r14, r8
    r14 = v9933;

    // 0x1416bd5e3: mov rcx, r14
    rcx = v9944;

    // 0x1416bd5ea: mov r15, r14
    r15 = v9944;

    // 0x1416bd627: mov r14, r13
    r14 = v9805;

    // 0x1416bd62a: xor r14, rax
    r14 = v10024;

    // 0x1416bd631: mov rcx, r14
    rcx = v10035;

    // 0x1416bd638: mov r15, r14
    r15 = v10035;

    // 0x1416bd661: mov r15, rcx
    r15 = v10106;

    // 0x1416bd66e: mov r9, r13
    r9 = v9805;

    // 0x1416bd671: xor r9, rax
    r9 = v10110;

    // 0x1416bd678: mov rcx, r9
    rcx = v10121;

    // 0x1416bd67f: mov r14, r9
    r14 = v10121;

    // 0x1416bd69a: sub r14, rbx
    r14 = v10170;

    // 0x1416bd69d: sub r14, rdx
    r14 = v10177;

    // 0x1416bd6a0: sub r14, r11
    r14 = v10185;

    // 0x1416bd6a3: sub r14, r10
    r14 = v10193;

    // 0x1416bd6a6: sub r14, rsi
    r14 = v10201;

    // 0x1416bd6b6: add rbx, qword ptr [rbp - 0x1f8]
    rbx = v3084;

    // 0x1416bd6bd: add rbx, qword ptr [rbp - 0xa8]
    rbx = v10227;

    // 0x1416bd6c4: add rbx, r10
    rbx = v10235;

    // 0x1416bd6c7: add rbx, rsi
    rbx = v10243;

    // 0x1416bd6ce: mov r10, r15
    r10 = v10152;

    // 0x1416bd6e5: add rbx, rax
    rbx = v10278;

    // 0x1416bd6ef: mov rax, qword ptr [rbp - 0x18]
    rax = v2954;

    // 0x1416bd6f3: lea edx, [rax + 9]
    rdx = t111;

    // 0x1416bd6fb: and edx, esi
    rdx = t112;

    // 0x1416bd700: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6738;

    // 0x1416bd704: adc ecx, 0
    rcx = t113;

    // 0x1416bd707: mov eax, ecx
    rax = t113;

    // 0x1416bd709: shl rcx, 0x1d
    rcx = t114;

    // 0x1416bd70d: or rdx, rcx
    rdx = t115;

    // 0x1416bd710: and eax, esi
    rax = t116;

    // 0x1416bd715: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6820;

    // 0x1416bd719: adc sil, 0
    rsi = t117;

    // 0x1416bd727: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7730;

    // 0x1416bd732: movzx eax, sil
    rax = t118;

    // 0x1416bd736: shl rax, 0x3a
    rax = t119;

    // 0x1416bd744: and rdx, rsi
    rdx = t120;

    // 0x1416bd747: or rdx, rax
    rdx = t121;

    // 0x1416bd74a: mov rax, qword ptr [rbp - 0x1a8]
    rax = v8684;

    // 0x1416bd763: mov r9, rax
    r9 = v10416;

    // 0x1416bd777: mov rax, qword ptr [rbp - 0xb8]
    rax = v3097;

    // 0x1416bd77e: imul rdi, rax
    rdi = t122;

    // 0x1416bd782: sub rsi, rdx
    rsi = t123;

    // 0x1416bd785: add rdi, rsi
    rdi = t124;

    // 0x1416bd788: mov r8d, dword ptr [rbp - 0xe0]
    r8 = t125;

    // 0x1416bd78f: add r8, rsi
    r8 = t126;

    // 0x1416bd792: add rsi, rax
    rsi = t127;

    // 0x1416bd795: add r9, rdx
    r9 = v10407;

    // 0x1416bd798: mov rax, qword ptr [rbp - 0xc0]
    rax = v8086;

    // 0x1416bd7a3: sub r8, rdi
    r8 = v10466;

    // 0x1416bd7a6: sub rsi, rdi
    rsi = v10474;

    // 0x1416bd7a9: add r9, rdi
    r9 = v10482;

    // 0x1416bd7ac: mov r15, qword ptr [rbp - 0x110]
    r15 = v8939;

    // 0x1416bd7b7: sub rsi, r8
    rsi = v10504;

    // 0x1416bd7ba: add r9, r8
    r9 = v10512;

    // 0x1416bd7bd: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9192;

    // 0x1416bd7c4: or rdx, qword ptr [rbp - 0x1a0]
    rdx = v9556;

    // 0x1416bd7d2: or rdx, r12
    rdx = v9698;

    // 0x1416bd7d5: or rdx, r10
    rdx = v10263;

    // 0x1416bd7dc: add r9, rsi
    r9 = v10534;

    // 0x1416bd7e6: mov r12, qword ptr [rbp - 0x60]
    r12 = v3123;

    // 0x1416bd7ea: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3110;

    // 0x1416bd7f1: sub rdi, r12
    rdi = t128;

    // 0x1416bd7fb: mov rsi, rax
    rsi = v10490;

    // 0x1416bd802: add r12, rsi
    r12 = v10599;

    // 0x1416bd82e: mov r8, rcx
    r8 = v10385;

    // 0x1416bd841: mov r10, rcx
    r10 = v10385;

    // 0x1416bd87b: mov r11, rcx
    r11 = v10385;

    // 0x1416bd8c6: mov rax, qword ptr [rbp - 0x138]
    rax = v10603;

    // 0x1416bd8cd: sub rax, rsi
    rax = v10959;

    // 0x1416bd8d4: add r12, rdi
    r12 = v10628;

    // 0x1416bd8d7: sub rax, rdi
    rax = v10961;

    // 0x1416bd8de: add rax, r12
    rax = v10973;

    // 0x1416bd8f2: mov r8, qword ptr [rbp - 0x50]
    r8 = v9317;

    // 0x1416bd8f6: mov rsi, r8
    rsi = v11014;

    // 0x1416bd8f9: xor rsi, rax
    rsi = v11012;

    // 0x1416bd900: mov rcx, rsi
    rcx = v11025;

    // 0x1416bd907: mov rdx, rsi
    rdx = v11025;

    // 0x1416bd91e: xor r8, rsi
    r8 = v11061;

    // 0x1416bd925: mov rcx, r8
    rcx = v11070;

    // 0x1416bd92c: mov rdi, r8
    rdi = v11070;

    // 0x1416bd941: mov rax, rdi
    rax = v11110;

    // 0x1416bd947: mov rsi, rax
    rsi = v11116;

    // 0x1416bd966: mov r11, rcx
    r11 = v11143;

    // 0x1416bd9a3: mov rax, qword ptr [rbp - 0xb0]
    rax = v3429;

    // 0x1416bda05: mov rsi, r10
    rsi = v11186;

    // 0x1416bda48: mov rax, qword ptr [rbp - 0x208]
    rax = v3613;

    // 0x1416bda92: mov rax, qword ptr [rbp - 0x20]
    rax = v3567;

    // 0x1416bdb37: mov rcx, r9
    rcx = v11877;

    // 0x1416bdb46: mov rsi, r10
    rsi = v11186;

    // 0x1416bdb5c: add r9, rsi
    r9 = v11915;

    // 0x1416bdb63: add r9, rcx
    r9 = v11895;

    // 0x1416bdb71: mov rax, qword ptr [rbp - 0xe0]
    rax = v11123;

    // 0x1416bdcd3: mov rdi, rcx
    rdi = v12482;

    // 0x1416bdcfa: mov r8, rsi
    r8 = v12569;

    // 0x1416bdd62: mov rax, qword ptr [rbp - 0x30]
    rax = v12143;

    // 0x1416bdd9b: mov rax, rsi
    rax = v12815;

    // 0x1416bdda5: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v11123;

    // 0x1416bddf0: mov rdi, qword ptr [rbp - 0x68]
    rdi = v12240;

    // 0x1416bdeae: mov r12, qword ptr [rbp - 0x50]
    r12 = v12623;

    // 0x1416bdecf: mov rax, qword ptr [rbp - 0x18]
    rax = v12681;

    // 0x1416bdf55: mov rax, qword ptr [rbp - 0x18]
    rax = v13236;

    // 0x1416bdf76: mov rax, qword ptr [rbp - 0xd8]
    rax = v12492;

    // 0x1416bdfe3: mov rax, qword ptr [rbp - 0x130]
    rax = v12600;

    // 0x1416bdffd: mov r8, rdi
    r8 = v13684;

    // 0x1416be089: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v12887;

    // 0x1416be0a9: mov rsi, r15
    rsi = v13924;

    // 0x1416be18f: mov rax, qword ptr [rbp - 0x68]
    rax = v13406;

    // 0x1416be19f: mov rsi, rax
    rsi = v14272;

    // 0x1416be1bf: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v13311;

    // 0x1416be1eb: mov r15, qword ptr [rbp - 0x90]
    r15 = v13766;

    // 0x1416be208: mov rsi, qword ptr [rbp - 0x50]
    rsi = v13189;

    // 0x1416be280: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14388;

    // 0x1416be2a5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v12492;

    // 0x1416be2b8: mov r13, qword ptr [rbp - 0x38]
    r13 = v14136;

    // 0x1416be2db: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13953;

    // 0x1416be2eb: mov rax, qword ptr [rbp - 0x30]
    rax = v12741;

    // 0x1416be2f4: mov r12, rdx
    r12 = v14812;

    // 0x1416be2f9: mov rcx, rax
    rcx = v14832;

    // 0x1416be300: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v11123;

    // 0x1416be3ed: mov r10, r12
    r10 = v14830;

    // 0x1416be42b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v12815;

    // 0x1416be435: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v13903;

    // 0x1416be4cf: mov rdi, rcx
    rdi = v15547;

    // 0x1416be4e7: mov r8, rcx
    r8 = v15570;

    // 0x1416be6d4: mov rax, qword ptr [rbp - 0x130]
    rax = v13924;

    // 0x1416be6de: mov rdi, qword ptr [rbp - 0x38]
    rdi = v14764;

    // 0x1416be6e5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15203;

    // 0x1416be6f5: mov rax, qword ptr [rbp - 0x90]
    rax = v16055;

    // 0x1416be6fc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v16085;

    // 0x1416be726: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v15472;

    // 0x1416be745: mov r8, qword ptr [rbp - 0xb8]
    r8 = v13903;

    // 0x1416be93e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v16085;

    // 0x1416be974: mov rax, qword ptr [rbp - 0x20]
    rax = v16599;

    // 0x1416bea32: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v15472;

    // 0x1416bea3c: mov rax, qword ptr [rbp - 0x20]
    rax = v16599;

    // 0x1416bea67: mov rax, r8
    rax = v17666;

    // 0x1416bea7a: mov rdx, qword ptr [rbp - 0x190]
    rdx = v11143;

    // 0x1416bea81: mov rcx, rdx
    rcx = v17688;

    // 0x1416beaa1: mov rax, qword ptr [rbp - 0x1d8]
    rax = v11261;

    // 0x1416beb0a: mov r9, rsi
    r9 = v17882;

    // 0x1416beb3b: mov rax, qword ptr [rbp - 0xe0]
    rax = v11123;

    // 0x1416becb9: mov r9, qword ptr [rbp - 0x18]
    r9 = v18002;

    // 0x1416becc4: mov r8, rax
    r8 = v18572;

    // 0x1416bedd9: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v18423;

    // 0x1416bee09: mov rsi, qword ptr [rbp - 0x30]
    rsi = v18443;

    // 0x1416bee36: mov rdx, qword ptr [rbp - 0x60]
    rdx = v18503;

    // 0x1416bee99: mov rcx, qword ptr [rbp - 0x100]
    rcx = v19007;

    // 0x1416beeb5: mov rax, qword ptr [rbp - 0x20]
    rax = v17855;

    // 0x1416beebc: mov rdx, qword ptr [rbp - 0x50]
    rdx = v17933;

    // 0x1416beee2: mov r10, qword ptr [rbp - 0x88]
    r10 = v18482;

    // 0x1416bef34: mov r9, rdx
    r9 = v19432;

    // 0x1416bef65: mov r12, qword ptr [rbp - 0x128]
    r12 = v18670;

    // 0x1416bef6c: mov r9, qword ptr [rbp - 0x180]
    r9 = v18703;

    // 0x1416befb4: mov rax, qword ptr [rbp - 0x18]
    rax = v18002;

    // 0x1416bf051: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v18423;

    // 0x1416bf083: mov rdx, qword ptr [rbp - 0x100]
    rdx = v19007;

    // 0x1416bf08a: mov r9, qword ptr [rbp - 0x178]
    r9 = v18960;

    // 0x1416bf0b4: mov r10, qword ptr [rbp - 0x50]
    r10 = v17933;

    // 0x1416bf0ea: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v19457;

    // 0x1416bf114: mov rax, qword ptr [rbp - 0x30]
    rax = v19027;

    // 0x1416bf154: mov rdx, qword ptr [rbp - 0x268]
    rdx = v8203;

    // 0x1416bf15b: mov r12, qword ptr [rbp - 0x258]
    r12 = v8324;

    // 0x1416bf1b5: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v8553;

    // 0x1416bf1d9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v19622;

    // 0x1416bf208: mov rsi, qword ptr [rbp - 0x2b8]
    rsi = v3136;

    // 0x1416bf20f: sub rcx, rsi
    rcx = t129;

    // 0x1416bf212: mov r12, qword ptr [rbp - 0x158]
    r12 = v9698;

    // 0x1416bf21d: mov rax, r13
    rax = v20439;

    // 0x1416bf220: sub rax, rsi
    rax = t130;

    // 0x1416bf223: add rsi, rcx
    rsi = v20452;

    // 0x1416bf226: sub rax, rcx
    rax = v20470;

    // 0x1416bf229: mov rcx, qword ptr [rbp - 0x160]
    rcx = v10152;

    // 0x1416bf234: add rax, rsi
    rax = v20478;

    // 0x1416bf25a: or r8, qword ptr [rbp - 0x248]
    r8 = v20539;

    // 0x1416bf26b: mov r9, qword ptr [rbp - 0x218]
    r9 = v3175;

    // 0x1416bf272: imul rdi, r9
    rdi = t131;

    // 0x1416bf276: sub r9, rsi
    r9 = t132;

    // 0x1416bf283: add r9, r10
    r9 = t133;

    // 0x1416bf286: imul r8, r9
    r8 = v20571;

    // 0x1416bf28a: sub rdi, r8
    rdi = t134;

    // 0x1416bf28d: sub rdi, rsi
    rdi = t135;

    // 0x1416bf290: add rdi, r10
    rdi = t136;

    // 0x1416bf293: sub r9, r8
    r9 = t137;

    // 0x1416bf296: add r8, rsi
    r8 = t138;

    // 0x1416bf29d: sub r9, rdi
    r9 = v20607;

    // 0x1416bf2a0: add r8, rdi
    r8 = v20615;

    // 0x1416bf2ad: add rdi, r8
    rdi = t139;

    // 0x1416bf2b4: mov rbx, rcx
    rbx = v20494;

    // 0x1416bf2b7: add rdi, r9
    rdi = v20645;

    // 0x1416bf2ba: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v3188;

    // 0x1416bf2c1: mov rsi, qword ptr [rbp - 0x288]
    rsi = v7560;

    // 0x1416bf2c8: sub rcx, rsi
    rcx = v20667;

    // 0x1416bf2cb: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v8684;

    // 0x1416bf2d2: or r11, qword ptr [rbp - 0xc0]
    r11 = v8086;

    // 0x1416bf2dd: add rcx, rsi
    rcx = v20669;

    // 0x1416bf2e0: mov r14, qword ptr [rbp - 0x168]
    r14 = v9192;

    // 0x1416bf2e7: mov rsi, r14
    rsi = v20700;

    // 0x1416bf2ea: or rsi, qword ptr [rbp - 0x110]
    rsi = v8939;

    // 0x1416bf2f1: mov r8, qword ptr [rbp - 0x2a0]
    r8 = v6896;

    // 0x1416bf2f8: sub r8, rcx
    r8 = v20711;

    // 0x1416bf2ff: add r8, rcx
    r8 = v20692;

    // 0x1416bf302: mov r10, r8
    r10 = v20725;

    // 0x1416bf305: mov r9, qword ptr [rbp - 0x2a8]
    r9 = v6293;

    // 0x1416bf30c: add r9, rdx
    r9 = v20735;

    // 0x1416bf30f: mov rcx, qword ptr [rbp - 0x2b0]
    rcx = v5963;

    // 0x1416bf31a: sub r9, rcx
    r9 = v20737;

    // 0x1416bf33b: or r9, r8
    r9 = v20781;

    // 0x1416bf33e: mov r8, r9
    r8 = v20788;

    // 0x1416bf34f: sub r9, r10
    r9 = v20799;

    // 0x1416bf352: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v9556;

    // 0x1416bf35d: add r9, r10
    r9 = v20733;

    // 0x1416bf360: add r13, rdx
    r13 = v20439;

    // 0x1416bf363: mov r8, qword ptr [rbp - 0xf8]
    r8 = v18585;

    // 0x1416bf370: mov r10, r8
    r10 = v20842;

    // 0x1416bf373: mov r8, r13
    r8 = v20825;

    // 0x1416bf376: sub r8, r10
    r8 = v20852;

    // 0x1416bf391: or r8, r10
    r8 = v20895;

    // 0x1416bf3a2: sub rdx, r9
    rdx = v20918;

    // 0x1416bf3a5: mov r13, r12
    r13 = v20462;

    // 0x1416bf3ac: sub r8, r9
    r8 = v20909;

    // 0x1416bf3af: add r9, rdx
    r9 = v20932;

    // 0x1416bf3b2: sub r8, rdx
    r8 = v20936;

    // 0x1416bf3b5: mov r12, rbx
    r12 = v20657;

    // 0x1416bf3bc: add r8, r9
    r8 = v20944;

    // 0x1416bf3bf: mov rcx, qword ptr [rbp - 0x210]
    rcx = v3216;

    // 0x1416bf413: add r10, rsi
    r10 = v21009;

    // 0x1416bf416: add rbx, rcx
    rbx = v20974;

    // 0x1416bf423: add rsi, rdx
    rsi = v21029;

    // 0x1416bf42a: add rbx, rsi
    rbx = v21039;

    // 0x1416bf42d: sub rdx, rsi
    rdx = v20988;

    // 0x1416bf44b: add r10, r9
    r10 = v21000;

    // 0x1416bf44e: add rsi, rdx
    rsi = v21061;

    // 0x1416bf451: add r10, rdx
    r10 = v21075;

    // 0x1416bf458: add rbx, rsi
    rbx = v21099;

    // 0x1416bf45b: sub r10, rsi
    r10 = v21091;

    // 0x1416bf46f: add rdx, rbx
    rdx = v21103;

    // 0x1416bf472: mov r9, qword ptr [rbp - 0x260]
    r9 = v9163;

    // 0x1416bf48e: mov rcx, qword ptr [rbp - 0x228]
    rcx = v3229;

    // 0x1416bf4a0: mov r9, qword ptr [rbp - 0x220]
    r9 = v2673;

    // 0x1416bf4a7: mov r10, qword ptr [rbp - 0x108]
    r10 = v10286;

    // 0x1416bf4b1: mov r10, qword ptr [rbp - 0x250]
    r10 = v10580;

    // 0x1416bf4bc: mov r10, qword ptr [rbp - 0x138]
    r10 = v10993;

    // 0x1416bf4e3: setne al
    rax = t140;

    // 0x1416bf4f0: mov r10, qword ptr [rbp - 0x2c0]
    r10 = v2896;

    // 0x1416bf4f7: imul rdi, r10
    rdi = t141;

    // 0x1416bf4fb: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v3242;

    // 0x1416bf502: sub r10, rbx
    r10 = t142;

    // 0x1416bf521: mov rdx, r11
    rdx = v20681;

    // 0x1416bf528: add rbx, rdx
    rbx = v21262;

    // 0x1416bf532: mov r12, qword ptr [rbp - 0x1f0]
    r12 = v3214;

    // 0x1416bf539: sub r12, rbx
    r12 = t143;

    // 0x1416bf53c: mov r13, qword ptr [rbp - 0x110]
    r13 = v8939;

    // 0x1416bf547: add rdx, r12
    rdx = v21321;

    // 0x1416bf54a: sub r10, rdx
    r10 = v21264;

    // 0x1416bf54d: mov rbx, r10
    rbx = v21333;

    // 0x1416bf550: mov rdx, r14
    rdx = v20700;

    // 0x1416bf557: sub r10, rbx
    r10 = v21333;

    // 0x1416bf564: add r14, r10
    r14 = t144;

    // 0x1416bf571: add r10, r9
    r10 = v21367;

    // 0x1416bf57c: sub r9, r10
    r9 = v21280;

    // 0x1416bf589: lea r13, [r9 + r10]
    r13 = v21400;

    // 0x1416bf598: or al, byte ptr [rbp - 5]
    rax = t140;

    // 0x1416bf59b: mov r10, qword ptr [rbp - 0x18]
    r10 = v20526;

    // 0x1416bf5a2: mov rax, r15
    rax = v20811;

    // 0x1416bf5be: sub r9, r13
    r9 = v21392;

    // 0x1416bf5cb: lea r11, [r9 + rdx]
    r11 = v21463;

    // 0x1416bf5e1: mov rax, rcx
    rax = v21154;

    // 0x1416bf5f6: add rdx, rsi
    rdx = v21156;

    // 0x1416bf615: add r13, rcx
    r13 = v21510;

    // 0x1416bf637: mov rax, qword ptr [rbp - 0x1b8]
    rax = v21290;

    // 0x1416bf63e: sub rdi, rax
    rdi = t145;

    // 0x1416bf641: sub rdi, r12
    rdi = v21545;

    // 0x1416bf644: add rdi, rsi
    rdi = t146;

    // 0x1416bf647: sub rdi, rbx
    rdi = v21561;

    // 0x1416bf64a: sub rdi, r14
    rdi = v21569;

    // 0x1416bf657: add rsi, rdi
    rsi = t147;

    // 0x1416bf65a: mov rdi, qword ptr [rbp - 0x2c8]
    rdi = v2911;

    // 0x1416bf661: sub rdi, rax
    rdi = t148;

    // 0x1416bf664: sub rdi, r12
    rdi = v21597;

    // 0x1416bf667: mov rax, r12
    rax = v21321;

    // 0x1416bf66a: add rdi, rcx
    rdi = t149;

    // 0x1416bf66d: mov r10, qword ptr [rbp - 0x158]
    r10 = v9698;

    // 0x1416bf678: sub rdi, rbx
    rdi = v21615;

    // 0x1416bf67b: sub rdi, r14
    rdi = v21629;

    // 0x1416bf67e: sub rdi, rsi
    rdi = v21637;

    // 0x1416bf681: mov rcx, rdi
    rcx = v21645;

    // 0x1416bf68e: add rdi, rcx
    rdi = t150;

    // 0x1416bf691: sub r9, r11
    r9 = v21455;

    // 0x1416bf69e: add rcx, r9
    rcx = v21673;

    // 0x1416bf6a5: sub r9, rcx
    r9 = v21665;

    // 0x1416bf6b2: add r9, r12
    r9 = v21695;

    // 0x1416bf6b5: mov r12, qword ptr [rbp - 0x160]
    r12 = v10152;

    // 0x1416bf6c4: or r12, r10
    r12 = v21623;

    // 0x1416bf6cb: add r13, rdx
    r13 = v21500;

    // 0x1416bf6ce: mov r12, qword ptr [rbp - 0x220]
    r12 = v2673;

    // 0x1416bf6dd: add rax, qword ptr [rbp - 0x1b8]
    rax = v21290;

    // 0x1416bf6e4: add rax, rbx
    rax = v21747;

    // 0x1416bf6e7: add rax, r14
    rax = v21755;

    // 0x1416bf6ea: add rax, rsi
    rax = v21763;

    // 0x1416bf6ed: add rax, rdi
    rax = v21771;

    // 0x1416bf702: sub rax, r15
    rax = v21798;

    // 0x1416bf70f: add rsi, r15
    rsi = v21808;

    // 0x1416bf716: add rsi, rax
    rsi = v21810;

    // 0x1416bf739: add rsi, rax
    rsi = v21847;

    // 0x1416bf75c: add rsi, rax
    rsi = v21874;

    // 0x1416bf767: mov rdx, qword ptr [rbp - 0x298]
    rdx = v8568;

    // 0x1416bf76e: mov rsi, qword ptr [rbp - 0x290]
    rsi = v8753;

    // 0x1416bf78d: add rax, rdx
    rax = v21895;

    // 0x1416bf790: mov rdx, qword ptr [rbp - 0x280]
    rdx = v9749;

    // 0x1416bf7bf: add rdi, rsi
    rdi = v21963;

    // 0x1416bf7ca: add r8, qword ptr [rbp - 0x230]
    r8 = v3162;

    // 0x1416bf7d1: add r8, qword ptr [rbp - 0x20]
    r8 = v21990;

    // 0x1416bf7d5: add r8, qword ptr [rbp - 0x138]
    r8 = v21998;

    // 0x1416bf7dc: add r8, r11
    r8 = v22006;

    // 0x1416bf7df: add r8, rcx
    r8 = v22014;

    // 0x1416bf7e2: add r8, r9
    r8 = v22022;

    // 0x1416bf800: pop rbp
    rbp = v2057;

    // 0x14038df37: mov rsp, r12
    rsp = v21734;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v21182;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v21195;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v20500;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v20659;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v20966;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v21133;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v21726;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v21779;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038df47: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14027bf40: mov rax, rcx
    rax = v22082;

    // 0x14027bfc0: lea r11, [rdx + r8]
    r11 = t151;

    // 0x14027bfc4: sub rdx, rcx
    rdx = t152;

    // 0x14027c140: add rcx, r8
    rcx = t153;

    // 0x14027c143: movups xmm0, xmmword ptr [rcx + rdx - 0x10]
    zmm0 = t154;

    // 0x14027c148: sub rcx, 0x10
    rcx = t155;

    // 0x14027c155: mov r11, rcx
    r11 = v22220;

    // 0x14027c158: and rcx, 0xfffffffffffffff0
    rcx = t156;

    // 0x14027c15c: movups xmm1, xmmword ptr [rcx + rdx]
    zmm1 = t157;

    // 0x14027c164: movaps xmm0, xmm1
    zmm0 = t157;

    // 0x14027c167: mov r8, rcx
    r8 = v22246;

    // 0x14027c16a: sub r8, rax
    r8 = t158;

    // 0x14027c16d: mov r9, r8
    r9 = v22279;

    // 0x14027c170: shr r9, 6
    r9 = t159;

    // 0x14027c176: and r8, 0x3f
    r8 = t160;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    zmm1 = t161;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    zmm2 = t162;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    zmm3 = t163;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    zmm4 = t164;

    // 0x14027c197: sub rcx, 0x40
    rcx = t165;

    // 0x14027c19b: dec r9
    r9 = t166;

    // 0x14027c1aa: movaps xmm0, xmm4
    zmm0 = t164;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    zmm1 = t167;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    zmm2 = t168;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    zmm3 = t169;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    zmm4 = t170;

    // 0x14027c197: sub rcx, 0x40
    rcx = t171;

    // 0x14027c19b: dec r9
    r9 = t172;

    // 0x14027c1aa: movaps xmm0, xmm4
    zmm0 = t170;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    zmm1 = t173;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    zmm2 = t174;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    zmm3 = t175;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    zmm4 = t176;

    // 0x14027c197: sub rcx, 0x40
    rcx = t177;

    // 0x14027c19b: dec r9
    r9 = t178;

    // 0x14027c1aa: movaps xmm0, xmm4
    zmm0 = t176;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    zmm1 = t179;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    zmm2 = t180;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    zmm3 = t181;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    zmm4 = t182;

    // 0x14027c197: sub rcx, 0x40
    rcx = t183;

    // 0x14027c19b: dec r9
    r9 = t184;

    // 0x14027c1aa: movaps xmm0, xmm4
    zmm0 = t182;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    zmm1 = t185;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    zmm2 = t186;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    zmm3 = t187;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    zmm4 = t188;

    // 0x14027c197: sub rcx, 0x40
    rcx = t189;

    // 0x14027c19b: dec r9
    r9 = t190;

    // 0x14027c1aa: movaps xmm0, xmm4
    zmm0 = t188;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    zmm1 = t191;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    zmm2 = t192;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    zmm3 = t193;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    zmm4 = t194;

    // 0x14027c197: sub rcx, 0x40
    rcx = t195;

    // 0x14027c19b: dec r9
    r9 = t196;

    // 0x14027c1aa: movaps xmm0, xmm4
    zmm0 = t194;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    zmm1 = t197;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    zmm2 = t198;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    zmm3 = t199;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    zmm4 = t200;

    // 0x14027c197: sub rcx, 0x40
    rcx = t201;

    // 0x14027c19b: dec r9
    r9 = t202;

    // 0x14027c1aa: movaps xmm0, xmm4
    zmm0 = t200;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    zmm1 = t203;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    zmm2 = t204;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    zmm3 = t205;

    // 0x14027c197: sub rcx, 0x40
    rcx = t206;

    // 0x14027c19b: dec r9
    r9 = t207;

    // 0x14027c197: sub rcx, 0x40
    rcx = t208;

    // 0x14027c19b: dec r9
    r9 = t209;

    // 0x14027c197: sub rcx, 0x40
    rcx = t210;

    // 0x14027c19b: dec r9
    r9 = t211;

    // 0x14027c197: sub rcx, 0x40
    rcx = t212;

    // 0x14027c19b: dec r9
    r9 = t213;

    // 0x14027c197: sub rcx, 0x40
    rcx = t214;

    // 0x14027c19b: dec r9
    r9 = t215;

    // 0x14027c197: sub rcx, 0x40
    rcx = t216;

    // 0x14027c19b: dec r9
    r9 = t217;

    // 0x14027c197: sub rcx, 0x40
    rcx = t218;

    // 0x14027c19b: dec r9
    r9 = t219;

    // 0x14027c197: sub rcx, 0x40
    rcx = t220;

    // 0x14027c19b: dec r9
    r9 = t221;

    // 0x14027c197: sub rcx, 0x40
    rcx = t222;

    // 0x14027c19b: dec r9
    r9 = t223;

    // 0x14027c197: sub rcx, 0x40
    rcx = t224;

    // 0x14027c19b: dec r9
    r9 = t225;

    // 0x14027c197: sub rcx, 0x40
    rcx = t226;

    // 0x14027c19b: dec r9
    r9 = t227;

    // 0x14027c197: sub rcx, 0x40
    rcx = t228;

    // 0x14027c19b: dec r9
    r9 = t229;

    // 0x14027c197: sub rcx, 0x40
    rcx = t230;

    // 0x14027c19b: dec r9
    r9 = t231;

    // 0x14027c197: sub rcx, 0x40
    rcx = t232;

    // 0x14027c19b: dec r9
    r9 = t233;

    // 0x14027c197: sub rcx, 0x40
    rcx = t234;

    // 0x14027c19b: dec r9
    r9 = t235;

    // 0x14027c197: sub rcx, 0x40
    rcx = t236;

    // 0x14027c19b: dec r9
    r9 = t237;

    // 0x14027c197: sub rcx, 0x40
    rcx = t238;

    // 0x14027c19b: dec r9
    r9 = t239;

    // 0x14027c197: sub rcx, 0x40
    rcx = t240;

    // 0x14027c19b: dec r9
    r9 = t241;

    // 0x14027c1aa: movaps xmm0, xmm4
    zmm0 = 0x0;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    zmm1 = 0x0;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    zmm2 = 0x0;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    zmm3 = 0x0;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    zmm4 = 0x0;

    // 0x14027c197: sub rcx, 0x40
    rcx = t242;

    // 0x14027c19b: dec r9
    r9 = t243;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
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
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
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
    *(uint8_t*)0x7fff001fee97 = t258;
    *(uint8_t*)0x7fff001fee96 = t259;
    *(uint8_t*)0x7fff001fee95 = t260;
    *(uint8_t*)0x7fff001fee94 = t261;
    *(uint8_t*)0x7fff001fee93 = t262;
    *(uint8_t*)0x7fff001fee92 = t263;
    *(uint8_t*)0x7fff001fee91 = t264;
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
    *(uint8_t*)0x7fff001feecf = t265;
    *(uint8_t*)0x7fff001feece = t266;
    *(uint8_t*)0x7fff001feecd = t267;
    *(uint8_t*)0x7fff001feecc = t268;
    *(uint8_t*)0x7fff001feecb = t269;
    *(uint8_t*)0x7fff001feeca = t270;
    *(uint8_t*)0x7fff001feec9 = t271;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001fef2f = t279;
    *(uint8_t*)0x7fff001fef2e = t280;
    *(uint8_t*)0x7fff001fef2d = t281;
    *(uint8_t*)0x7fff001fef2c = t282;
    *(uint8_t*)0x7fff001fef2b = t283;
    *(uint8_t*)0x7fff001fef2a = t284;
    *(uint8_t*)0x7fff001fef29 = t285;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t286;
    *(uint8_t*)0x7fff001fef3e = t287;
    *(uint8_t*)0x7fff001fef3d = t288;
    *(uint8_t*)0x7fff001fef3c = t289;
    *(uint8_t*)0x7fff001fef3b = t290;
    *(uint8_t*)0x7fff001fef3a = t291;
    *(uint8_t*)0x7fff001fef39 = t292;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t293;
    *(uint8_t*)0x7fff001fef46 = t294;
    *(uint8_t*)0x7fff001fef45 = t295;
    *(uint8_t*)0x7fff001fef44 = t296;
    *(uint8_t*)0x7fff001fef43 = t297;
    *(uint8_t*)0x7fff001fef42 = t298;
    *(uint8_t*)0x7fff001fef41 = t299;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t307;
    *(uint8_t*)0x7fff001fef96 = t308;
    *(uint8_t*)0x7fff001fef95 = t309;
    *(uint8_t*)0x7fff001fef94 = t310;
    *(uint8_t*)0x7fff001fef93 = t311;
    *(uint8_t*)0x7fff001fef92 = t312;
    *(uint8_t*)0x7fff001fef91 = t313;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t314;
    *(uint8_t*)0x7fff001fef9e = t315;
    *(uint8_t*)0x7fff001fef9d = t316;
    *(uint8_t*)0x7fff001fef9c = t317;
    *(uint8_t*)0x7fff001fef9b = t318;
    *(uint8_t*)0x7fff001fef9a = t319;
    *(uint8_t*)0x7fff001fef99 = t320;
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
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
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

    // 0x1403aea75: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14023df68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14023df79: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416bc114: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416bc13e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcf5f7e6e8fed5fe7;

    // 0x1416bc141: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1416bc151: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcf5f7e6e8fed5fe8;

    // 0x1416bc154: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x4f;
    *(uint8_t*)0x7fff001fec86 = 0xe2;
    *(uint8_t*)0x7fff001fec85 = 0x1;
    *(uint8_t*)0x7fff001fec84 = 0xa7;
    *(uint8_t*)0x7fff001fec83 = 0x61;
    *(uint8_t*)0x7fff001fec82 = 0xe3;
    *(uint8_t*)0x7fff001fec81 = 0x57;
    *(uint64_t*)0x7fff001fec80 = v2796;

    // 0x1416bc170: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2840;

    // 0x1416bc184: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb79acabfd75596b8;

    // 0x1416bc193: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = t328;
    *(uint8_t*)0x7fff001feb76 = t329;
    *(uint8_t*)0x7fff001feb75 = t330;
    *(uint8_t*)0x7fff001feb74 = t331;
    *(uint8_t*)0x7fff001feb73 = t332;
    *(uint8_t*)0x7fff001feb72 = t333;
    *(uint8_t*)0x7fff001feb71 = t334;
    *(uint64_t*)0x7fff001feb70 = v2896;

    // 0x1416bc1d7: mov qword ptr [rbp - 0x2c8], r8
    *(uint8_t*)0x7fff001feb6f = t335;
    *(uint8_t*)0x7fff001feb6e = t336;
    *(uint8_t*)0x7fff001feb6d = t337;
    *(uint8_t*)0x7fff001feb6c = t338;
    *(uint8_t*)0x7fff001feb6b = t339;
    *(uint8_t*)0x7fff001feb6a = t340;
    *(uint8_t*)0x7fff001feb69 = t341;
    *(uint64_t*)0x7fff001feb68 = v2911;

    // 0x1416bc1e4: cmp rdx, rsi
    *(bytes<0>*)<sym> = t342;

    // 0x1416bc1ea: add r10d, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x1416bc1ed: cmp rdi, rsi
    *(bytes<0>*)<sym> = t344;

    // 0x1416bc1f0: adc r10d, ebx
    *(bytes<0>*)<sym> = t345;

    // 0x1416bc1f3: dec r10d
    *(bytes<0>*)<sym> = t346;

    // 0x1416bc1fd: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = t347;
    *(uint8_t*)0x7fff001fec56 = t348;
    *(uint8_t*)0x7fff001fec55 = t349;
    *(uint8_t*)0x7fff001fec54 = t350;
    *(uint8_t*)0x7fff001fec53 = t351;
    *(uint8_t*)0x7fff001fec52 = t352;
    *(uint8_t*)0x7fff001fec51 = t353;
    *(uint64_t*)0x7fff001fec50 = v3041;

    // 0x1416bc20e: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v2894;

    // 0x1416bc216: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x4b;
    *(uint8_t*)0x7fff001fec3e = 0x93;
    *(uint8_t*)0x7fff001fec3d = 0xe8;
    *(uint8_t*)0x7fff001fec3c = 0x54;
    *(uint8_t*)0x7fff001fec3b = 0x78;
    *(uint8_t*)0x7fff001fec3a = 0xa3;
    *(uint8_t*)0x7fff001fec39 = 0x8a;
    *(uint64_t*)0x7fff001fec38 = v3084;

    // 0x1416bc222: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t354;
    *(uint8_t*)0x7fff001fed7e = t355;
    *(uint8_t*)0x7fff001fed7d = t356;
    *(uint8_t*)0x7fff001fed7c = t357;
    *(uint8_t*)0x7fff001fed7b = t358;
    *(uint8_t*)0x7fff001fed7a = t359;
    *(uint8_t*)0x7fff001fed79 = t360;
    *(uint64_t*)0x7fff001fed78 = v3097;

    // 0x1416bc22e: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t361;
    *(uint8_t*)0x7fff001fecfe = t362;
    *(uint8_t*)0x7fff001fecfd = t363;
    *(uint8_t*)0x7fff001fecfc = t364;
    *(uint8_t*)0x7fff001fecfb = t365;
    *(uint8_t*)0x7fff001fecfa = t366;
    *(uint8_t*)0x7fff001fecf9 = t367;
    *(uint64_t*)0x7fff001fecf8 = v3110;

    // 0x1416bc23a: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3123;

    // 0x1416bc246: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = t368;
    *(uint8_t*)0x7fff001feb7e = t369;
    *(uint8_t*)0x7fff001feb7d = t370;
    *(uint8_t*)0x7fff001feb7c = t371;
    *(uint8_t*)0x7fff001feb7b = t372;
    *(uint8_t*)0x7fff001feb7a = t373;
    *(uint8_t*)0x7fff001feb79 = t374;
    *(uint64_t*)0x7fff001feb78 = v3136;

    // 0x1416bc255: mov qword ptr [rbp - 0x1a8], rsi
    *(uint64_t*)0x7fff001fec88 = v3149;

    // 0x1416bc264: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x1;
    *(uint8_t*)0x7fff001fec03 = 0x40;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x3d;
    *(uint64_t*)0x7fff001fec00 = v3162;

    // 0x1416bc273: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = t375;
    *(uint8_t*)0x7fff001fec1e = t376;
    *(uint8_t*)0x7fff001fec1d = t377;
    *(uint8_t*)0x7fff001fec1c = t378;
    *(uint8_t*)0x7fff001fec1b = t379;
    *(uint8_t*)0x7fff001fec1a = t380;
    *(uint8_t*)0x7fff001fec19 = t381;
    *(uint64_t*)0x7fff001fec18 = v3175;

    // 0x1416bc282: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3188;

    // 0x1416bc291: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t382;
    *(uint8_t*)0x7fff001fed56 = t383;
    *(uint8_t*)0x7fff001fed55 = t384;
    *(uint8_t*)0x7fff001fed54 = t385;
    *(uint8_t*)0x7fff001fed53 = t386;
    *(uint8_t*)0x7fff001fed52 = t387;
    *(uint8_t*)0x7fff001fed51 = t388;
    *(uint64_t*)0x7fff001fed50 = v3201;

    // 0x1416bc2a8: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3216;

    // 0x1416bc2b7: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3229;

    // 0x1416bc2c6: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t389;
    *(uint8_t*)0x7fff001fec7e = t390;
    *(uint8_t*)0x7fff001fec7d = t391;
    *(uint8_t*)0x7fff001fec7c = t392;
    *(uint8_t*)0x7fff001fec7b = t393;
    *(uint8_t*)0x7fff001fec7a = t394;
    *(uint8_t*)0x7fff001fec79 = t395;
    *(uint64_t*)0x7fff001fec78 = v3242;

    // 0x1416bc2d2: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3255;

    // 0x1416bc2dd: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t396;
    *(uint8_t*)0x7fff001fee1e = t397;
    *(uint8_t*)0x7fff001fee1d = t398;
    *(uint8_t*)0x7fff001fee1c = t399;
    *(uint8_t*)0x7fff001fee1b = t400;
    *(uint8_t*)0x7fff001fee1a = t401;
    *(uint8_t*)0x7fff001fee19 = t402;
    *(uint64_t*)0x7fff001fee18 = v2954;

    // 0x1416bc2eb: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3289;

    // 0x1416bc2f2: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = t403;
    *(uint8_t*)0x7fff001fec46 = t404;
    *(uint8_t*)0x7fff001fec45 = t405;
    *(uint8_t*)0x7fff001fec44 = t406;
    *(uint8_t*)0x7fff001fec43 = t407;
    *(uint8_t*)0x7fff001fec42 = t408;
    *(uint8_t*)0x7fff001fec41 = t409;
    *(uint64_t*)0x7fff001fec40 = v3214;

    // 0x1416bc313: cmp r8, rax
    *(bytes<0>*)<sym> = t410;

    // 0x1416bc316: adc edx, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x1416bc348: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3429;

    // 0x1416bc377: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v3510;

    // 0x1416bc3a3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3567;

    // 0x1416bc3d0: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bc3d9: cmp ax, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bc3f8: mov qword ptr [rbp - 0x208], r14
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3613;

    // 0x1416bc424: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bc437: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bc44b: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bc45a: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bc49a: mov qword ptr [rbp - 0x220], r12
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x7f;
    *(uint8_t*)0x7fff001fec14 = 0xff;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x1f;
    *(uint8_t*)0x7fff001fec11 = 0xee;
    *(uint64_t*)0x7fff001fec10 = v2673;

    // 0x1416bc4ec: cmp si, cx
    *(bytes<0>*)<sym> = 0x5c7;

    // 0x1416bc50b: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4138;

    // 0x1416bc541: cmp ax, di
    *(bytes<0>*)<sym> = 0x200;

    // 0x1416bc571: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4287;

    // 0x1416bc5a6: cmp cx, word ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x6bd;

    // 0x1416bc5c1: cmp r14w, r12w
    *(bytes<0>*)<sym> = 0xfd00;

    // 0x1416bc5c9: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0x3;

    // 0x1416bc5ed: cmp di, r15w
    *(bytes<0>*)<sym> = 0x438;

    // 0x1416bc5f8: cmp di, bx
    *(bytes<0>*)<sym> = 0xfebd;

    // 0x1416bc600: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v4534;

    // 0x1416bc698: cmp r9w, di
    *(bytes<0>*)<sym> = 0x239;

    // 0x1416bc6a3: cmp dx, di
    *(bytes<0>*)<sym> = 0xfe74;

    // 0x1416bc6bc: mov dword ptr [rbp - 0x158], eax
    *(uint32_t*)0x7fff001fecd8 = 0xf635a;

    // 0x1416bc6f9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4887;

    // 0x1416bc71e: cmp dx, r10w
    *(bytes<0>*)<sym> = 0xffe0;

    // 0x1416bc728: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bc74d: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x8;

    // 0x1416bc766: cmp r11w, si
    *(bytes<0>*)<sym> = 0xfe5e;

    // 0x1416bc77c: cmp edx, 0x143
    *(bytes<0>*)<sym> = 0x1a2;

    // 0x1416bc7a4: cmp word ptr [rbp - 0x30], si
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1416bc820: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x5a4;

    // 0x1416bc836: cmp r14w, bx
    *(bytes<0>*)<sym> = 0xfa5c;

    // 0x1416bc84a: cmp cx, word ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1416bc85f: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xfcb8;

    // 0x1416bc86f: test r13d, 0x7ff
    *(bytes<0>*)<sym> = 0x4b8;

    // 0x1416bc8f7: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x4a5;

    // 0x1416bc904: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x3ac;

    // 0x1416bc927: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x3ac;

    // 0x1416bc999: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x380;

    // 0x1416bc9b2: mov qword ptr [rbp - 0x2b0], r15
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0xf;
    *(uint8_t*)0x7fff001feb81 = 0x7f;
    *(uint64_t*)0x7fff001feb80 = v5963;

    // 0x1416bc9c1: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0xf860;

    // 0x1416bc9d7: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0xfc80;

    // 0x1416bc9fe: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x3;

    // 0x1416bca2a: cmp si, dx
    *(bytes<0>*)<sym> = 0xfc80;

    // 0x1416bca36: cmp dx, di
    *(bytes<0>*)<sym> = 0xfffd;

    // 0x1416bca47: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x7ef;

    // 0x1416bca61: mov qword ptr [rbp - 0x2a8], r10
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0xb9;
    *(uint8_t*)0x7fff001feb8a = 0xff;
    *(uint8_t*)0x7fff001feb89 = 0x7f;
    *(uint64_t*)0x7fff001feb88 = v6293;

    // 0x1416bca99: cmp bl, byte ptr [rbp - 0x168]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bcaa4: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bcacc: mov byte ptr [rdx + rcx], al
    *(uint8_t*)0x0 = 0x0;

    // 0x1416bcadb: mov edx, eax
    *(bytes<0>*)<sym> = t412;

    // 0x1416bcadd: and edx, ecx
    *(bytes<0>*)<sym> = t413;

    // 0x1416bcadf: mov dword ptr [rbp - 0x110], edx
    *(uint8_t*)0x7fff001fed23 = t414;
    *(uint8_t*)0x7fff001fed22 = t415;
    *(uint8_t*)0x7fff001fed21 = t416;
    *(uint32_t*)0x7fff001fed20 = v6480;

    // 0x1416bcae5: lea esi, [rax + 0x1c]
    *(bytes<0>*)<sym> = t417;

    // 0x1416bcae8: and esi, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x1416bcaf1: mov edi, edx
    *(bytes<0>*)<sym> = t419;

    // 0x1416bcaf3: and edi, ecx
    *(bytes<0>*)<sym> = t420;

    // 0x1416bcaf5: mov dword ptr [rbp - 0xc0], edi
    *(uint8_t*)0x7fff001fed73 = t421;
    *(uint8_t*)0x7fff001fed72 = t422;
    *(uint8_t*)0x7fff001fed71 = t423;
    *(uint32_t*)0x7fff001fed70 = v6518;

    // 0x1416bcafe: cmp esi, 0x1c
    *(bytes<0>*)<sym> = t424;

    // 0x1416bcb05: lea r9d, [r8 + rdx]
    *(bytes<0>*)<sym> = t425;

    // 0x1416bcb17: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t426;
    *(uint8_t*)0x7fff001fecce = t427;
    *(uint8_t*)0x7fff001feccd = t428;
    *(uint8_t*)0x7fff001feccc = t429;
    *(uint8_t*)0x7fff001feccb = t430;
    *(uint8_t*)0x7fff001fecca = t431;
    *(uint8_t*)0x7fff001fecc9 = t432;
    *(uint64_t*)0x7fff001fecc8 = v6569;

    // 0x1416bcb1e: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t433;

    // 0x1416bcb2e: movzx r8d, r8b
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x1416bcb68: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t436;
    *(uint8_t*)0x7fff001fed2e = t437;
    *(uint8_t*)0x7fff001fed2d = t438;
    *(uint8_t*)0x7fff001fed2c = t439;
    *(uint8_t*)0x7fff001fed2b = t440;
    *(uint8_t*)0x7fff001fed2a = t441;
    *(uint8_t*)0x7fff001fed29 = t442;
    *(uint64_t*)0x7fff001fed28 = v6660;

    // 0x1416bcb7f: mov r9d, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x1416bcb88: and r9d, r14d
    *(bytes<0>*)<sym> = t444;

    // 0x1416bcb8b: mov dword ptr [rbp - 0xc], r9d
    *(uint8_t*)0x7fff001fee27 = t445;
    *(uint8_t*)0x7fff001fee26 = t446;
    *(uint8_t*)0x7fff001fee25 = t447;
    *(uint8_t*)0x7fff001fee24 = t448;
    *(uint32_t*)0x7fff001fee24 = v6708;

    // 0x1416bcb8f: lea r10d, [rcx + 1]
    *(bytes<0>*)<sym> = t449;

    // 0x1416bcb96: and r9d, r14d
    *(bytes<0>*)<sym> = t450;

    // 0x1416bcba0: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t451;
    *(uint8_t*)0x7fff001fee06 = t452;
    *(uint8_t*)0x7fff001fee05 = t453;
    *(uint8_t*)0x7fff001fee04 = t454;
    *(uint8_t*)0x7fff001fee03 = t455;
    *(uint8_t*)0x7fff001fee02 = t456;
    *(uint8_t*)0x7fff001fee01 = t457;
    *(uint64_t*)0x7fff001fee00 = v6738;

    // 0x1416bcba4: mov eax, r13d
    *(bytes<0>*)<sym> = t458;

    // 0x1416bcba7: and eax, r14d
    *(bytes<0>*)<sym> = t459;

    // 0x1416bcbaa: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = t460;
    *(uint8_t*)0x7fff001fedb2 = t461;
    *(uint8_t*)0x7fff001fedb1 = t462;
    *(uint32_t*)0x7fff001fedb0 = v6759;

    // 0x1416bcbb8: cmp r9d, eax
    *(bytes<0>*)<sym> = t463;

    // 0x1416bcbbb: mov r14d, r13d
    *(bytes<0>*)<sym> = t458;

    // 0x1416bcbbe: adc r14d, 0
    *(bytes<0>*)<sym> = t464;

    // 0x1416bcbc2: or r10d, r14d
    *(bytes<0>*)<sym> = t465;

    // 0x1416bcbd0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t466;
    *(uint8_t*)0x7fff001fedfe = t467;
    *(uint8_t*)0x7fff001fedfd = t468;
    *(uint8_t*)0x7fff001fedfc = t469;
    *(uint8_t*)0x7fff001fedfb = t470;
    *(uint8_t*)0x7fff001fedfa = t471;
    *(uint8_t*)0x7fff001fedf9 = t472;
    *(uint64_t*)0x7fff001fedf8 = v6820;

    // 0x1416bcbd4: and r10d, r15d
    *(bytes<0>*)<sym> = t473;

    // 0x1416bcbd7: cmp r10d, eax
    *(bytes<0>*)<sym> = t474;

    // 0x1416bcbda: mov r10d, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x1416bcbe5: movzx r10d, r10b
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x1416bcc19: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v6896;

    // 0x1416bcc5e: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bcc66: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bcca1: lea r11d, [rax + 0x20]
    *(bytes<0>*)<sym> = t478;

    // 0x1416bccaa: and r11d, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x1416bccad: cmp r11d, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t480;

    // 0x1416bccb4: adc edx, 0
    *(bytes<0>*)<sym> = t481;

    // 0x1416bccb7: mov dword ptr [r14 + r10], ebx
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint32_t*)0x1 = 0x0;

    // 0x1416bccc4: and eax, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x1416bcccb: cmp eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t483;

    // 0x1416bccda: movzx eax, al
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x1416bcd3e: lea r8d, [rax + 5]
    *(bytes<0>*)<sym> = t486;

    // 0x1416bcd42: and r8d, ebx
    *(bytes<0>*)<sym> = t487;

    // 0x1416bcd47: cmp r8d, 5
    *(bytes<0>*)<sym> = t488;

    // 0x1416bcd52: add ecx, eax
    *(bytes<0>*)<sym> = t489;

    // 0x1416bcd5e: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t490;

    // 0x1416bcd6c: movzx eax, al
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x1416bcd8b: add esi, r8d
    *(bytes<0>*)<sym> = t493;

    // 0x1416bcd97: mov edx, r8d
    *(bytes<0>*)<sym> = t493;

    // 0x1416bcda2: and edx, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x1416bcda4: and ecx, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x1416bcda6: and esi, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x1416bcda8: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t496;
    *(uint8_t*)0x7fff001fecd6 = t497;
    *(uint8_t*)0x7fff001fecd5 = t498;
    *(uint8_t*)0x7fff001fecd4 = t499;
    *(uint8_t*)0x7fff001fecd3 = t500;
    *(uint8_t*)0x7fff001fecd2 = t501;
    *(uint8_t*)0x7fff001fecd1 = t502;
    *(uint64_t*)0x7fff001fecd0 = v7414;

    // 0x1416bcdb6: mov qword ptr [rbp - 0x158], r11
    *(uint64_t*)0x7fff001fecd8 = v7508;

    // 0x1416bcdd4: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v7545;

    // 0x1416bcde4: mov r9d, r14d
    *(bytes<0>*)<sym> = t503;

    // 0x1416bcde7: shr r9d, 0x14
    *(bytes<0>*)<sym> = t504;

    // 0x1416bcdee: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bcdf4: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bcdfa: sub r9d, eax
    *(bytes<0>*)<sym> = t505;

    // 0x1416bcdfd: shl r9d, 0x14
    *(bytes<0>*)<sym> = t506;

    // 0x1416bce07: mov qword ptr [rbp - 0x288], r11
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v7560;

    // 0x1416bce0e: add esi, r9d
    *(bytes<0>*)<sym> = t507;

    // 0x1416bce4e: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v7730;

    // 0x1416bcf7d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x19c5a43bb835edaf;

    // 0x1416bcf8b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8086;

    // 0x1416bcfda: mov qword ptr [rbp - 0x268], rbx
    *(uint8_t*)0x7fff001febcf = 0x57;
    *(uint8_t*)0x7fff001febce = 0x2;
    *(uint8_t*)0x7fff001febcd = 0xab;
    *(uint8_t*)0x7fff001febcc = 0xcb;
    *(uint8_t*)0x7fff001febcb = 0xff;
    *(uint8_t*)0x7fff001febca = 0x3b;
    *(uint8_t*)0x7fff001febc9 = 0x99;
    *(uint64_t*)0x7fff001febc8 = v8203;

    // 0x1416bd055: mov qword ptr [rbp - 0x258], rbx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x1;
    *(uint8_t*)0x7fff001febdb = 0x40;
    *(uint8_t*)0x7fff001febda = 0x27;
    *(uint8_t*)0x7fff001febd9 = 0xbf;
    *(uint64_t*)0x7fff001febd8 = v8324;

    // 0x1416bd11f: mov qword ptr [rbp - 0x1e0], r9
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v8553;

    // 0x1416bd129: mov qword ptr [rbp - 0x298], r15
    *(uint8_t*)0x7fff001feb9f = 0x77;
    *(uint8_t*)0x7fff001feb9e = 0xe5;
    *(uint8_t*)0x7fff001feb9d = 0x7c;
    *(uint8_t*)0x7fff001feb9c = 0xd3;
    *(uint8_t*)0x7fff001feb9b = 0x14;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x22;
    *(uint64_t*)0x7fff001feb98 = v8568;

    // 0x1416bd180: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3356ed4f320e03df;

    // 0x1416bd191: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8684;

    // 0x1416bd1c4: mov qword ptr [rbp - 0x290], r11
    *(uint8_t*)0x7fff001feba7 = 0x41;
    *(uint8_t*)0x7fff001feba6 = 0xd4;
    *(uint8_t*)0x7fff001feba5 = 0x54;
    *(uint8_t*)0x7fff001feba4 = 0xa5;
    *(uint8_t*)0x7fff001feba3 = 0x60;
    *(uint8_t*)0x7fff001feba2 = 0xc0;
    *(uint8_t*)0x7fff001feba1 = 0x55;
    *(uint64_t*)0x7fff001feba0 = v8753;

    // 0x1416bd264: mov byte ptr [rbp - 0x71], r9b
    *(uint8_t*)0x7fff001fedbf = 0x56;

    // 0x1416bd26e: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8939;

    // 0x1416bd29c: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x44;
    *(uint8_t*)0x7fff001febbe = 0x4f;
    *(uint8_t*)0x7fff001febbd = 0x3e;
    *(uint8_t*)0x7fff001febbc = 0x96;
    *(uint8_t*)0x7fff001febbb = 0xdc;
    *(uint8_t*)0x7fff001febba = 0x9a;
    *(uint8_t*)0x7fff001febb9 = 0xc5;
    *(uint64_t*)0x7fff001febb8 = v8989;

    // 0x1416bd2e9: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0xfd;
    *(uint8_t*)0x7fff001febc6 = 0x74;
    *(uint8_t*)0x7fff001febc5 = 0x67;
    *(uint8_t*)0x7fff001febc4 = 0x7c;
    *(uint8_t*)0x7fff001febc3 = 0x2;
    *(uint8_t*)0x7fff001febc2 = 0xd2;
    *(uint8_t*)0x7fff001febc1 = 0x6c;
    *(uint64_t*)0x7fff001febc0 = v9083;

    // 0x1416bd330: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0xe4;
    *(uint8_t*)0x7fff001febd6 = 0xe3;
    *(uint8_t*)0x7fff001febd5 = 0x2a;
    *(uint8_t*)0x7fff001febd4 = 0x3;
    *(uint8_t*)0x7fff001febd3 = 0xd3;
    *(uint8_t*)0x7fff001febd2 = 0x6;
    *(uint8_t*)0x7fff001febd1 = 0xe5;
    *(uint64_t*)0x7fff001febd0 = v9163;

    // 0x1416bd348: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9192;

    // 0x1416bd37e: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8971;

    // 0x1416bd3e5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9369;

    // 0x1416bd488: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9556;

    // 0x1416bd4b6: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9317;

    // 0x1416bd4df: mov dword ptr [rcx + rax], esi
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint32_t*)0x5 = 0x0;

    // 0x1416bd4f9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb17ecc205cee4ff1;

    // 0x1416bd539: mov qword ptr [rbp - 0x280], rdi
    *(uint8_t*)0x7fff001febb7 = 0xef;
    *(uint8_t*)0x7fff001febb6 = 0x6;
    *(uint8_t*)0x7fff001febb5 = 0x9d;
    *(uint8_t*)0x7fff001febb4 = 0x63;
    *(uint8_t*)0x7fff001febb3 = 0x86;
    *(uint8_t*)0x7fff001febb2 = 0x5e;
    *(uint8_t*)0x7fff001febb1 = 0xd9;
    *(uint64_t*)0x7fff001febb0 = v9749;

    // 0x1416bd60f: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9698;

    // 0x1416bd65b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcc2267fe51cf4865;

    // 0x1416bd6d1: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v10152;

    // 0x1416bd6e8: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x87;
    *(uint8_t*)0x7fff001fed2e = 0xe1;
    *(uint8_t*)0x7fff001fed2d = 0x86;
    *(uint8_t*)0x7fff001fed2c = 0x86;
    *(uint8_t*)0x7fff001fed2b = 0xc4;
    *(uint8_t*)0x7fff001fed2a = 0xd3;
    *(uint8_t*)0x7fff001fed29 = 0xa7;
    *(uint64_t*)0x7fff001fed28 = v10286;

    // 0x1416bd6f3: lea edx, [rax + 9]
    *(bytes<0>*)<sym> = t508;

    // 0x1416bd6fb: and edx, esi
    *(bytes<0>*)<sym> = t509;

    // 0x1416bd6fd: cmp edx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t510;

    // 0x1416bd704: adc ecx, 0
    *(bytes<0>*)<sym> = t511;

    // 0x1416bd710: and eax, esi
    *(bytes<0>*)<sym> = t512;

    // 0x1416bd712: cmp eax, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t513;

    // 0x1416bd732: movzx eax, sil
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x1416bd788: mov r8d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t516;

    // 0x1416bd7cb: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v10544;

    // 0x1416bd7df: mov qword ptr [rbp - 0x250], r9
    *(uint8_t*)0x7fff001febe7 = t517;
    *(uint8_t*)0x7fff001febe6 = t518;
    *(uint8_t*)0x7fff001febe5 = t519;
    *(uint8_t*)0x7fff001febe4 = t520;
    *(uint8_t*)0x7fff001febe3 = t521;
    *(uint8_t*)0x7fff001febe2 = t522;
    *(uint8_t*)0x7fff001febe1 = t523;
    *(uint64_t*)0x7fff001febe0 = v10580;

    // 0x1416bd7f4: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t524;
    *(uint8_t*)0x7fff001fecfe = t525;
    *(uint8_t*)0x7fff001fecfd = t526;
    *(uint8_t*)0x7fff001fecfc = t527;
    *(uint8_t*)0x7fff001fecfb = t528;
    *(uint8_t*)0x7fff001fecfa = t529;
    *(uint8_t*)0x7fff001fecf9 = t530;
    *(uint64_t*)0x7fff001fecf8 = v10603;

    // 0x1416bd852: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bd858: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x9353786;

    // 0x1416bd892: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bd89d: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x122a5983;

    // 0x1416bd8e1: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v10993;

    // 0x1416bd969: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xe8;
    *(uint8_t*)0x7fff001feca6 = 0x36;
    *(uint8_t*)0x7fff001feca5 = 0x4f;
    *(uint8_t*)0x7fff001feca4 = 0x7;
    *(uint64_t*)0x7fff001feca0 = v11143;

    // 0x1416bd97a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xe8;
    *(uint8_t*)0x7fff001fed56 = 0x36;
    *(uint8_t*)0x7fff001fed55 = 0x4e;
    *(uint8_t*)0x7fff001fed54 = 0x83;
    *(uint8_t*)0x7fff001fed53 = 0x18;
    *(uint8_t*)0x7fff001fed52 = 0x5e;
    *(uint8_t*)0x7fff001fed51 = 0xbe;
    *(uint64_t*)0x7fff001fed50 = v11123;

    // 0x1416bd9c1: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint64_t*)0x7fff001fec58 = v11261;

    // 0x1416bd9ea: mov qword ptr [rbp - 0x1d0], r11
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v11306;

    // 0x1416bda28: cmp r8b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bda34: cmp r9b, r11b
    *(bytes<0>*)<sym> = 0xee;

    // 0x1416bda3d: cmp r9b, bl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1416bda9c: cmp bx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bdaa6: cmp r8w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bdadc: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bdaea: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bdafc: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bdb0b: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bdbea: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12143;

    // 0x1416bdc21: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v12240;

    // 0x1416bdca0: cmp word ptr [rbp - 0x18], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bdcc2: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v12492;

    // 0x1416bdcf2: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bdcff: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0xff80;

    // 0x1416bdd10: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v12600;

    // 0x1416bdd24: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v12623;

    // 0x1416bdd43: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v12681;

    // 0x1416bdd69: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v12741;

    // 0x1416bdd7e: mov dword ptr [rbp - 0x1c0], edx
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1416bdd89: mov dword ptr [rbp - 0x1fc], esi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x3;
    *(uint8_t*)0x7fff001fec34 = 0xd4;
    *(uint32_t*)0x7fff001fec34 = 0x3d4;

    // 0x1416bdd9e: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v12815;

    // 0x1416bddc0: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0xf95f;

    // 0x1416bddcc: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v12887;

    // 0x1416bddd5: cmp ax, r10w
    *(bytes<0>*)<sym> = 0xff00;

    // 0x1416bde8d: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v13155;

    // 0x1416bdeb6: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v13189;

    // 0x1416bded6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13236;

    // 0x1416bdeea: cmp si, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bdef2: mov qword ptr [rbp - 0x170], r8
    *(uint64_t*)0x7fff001fecc0 = v13285;

    // 0x1416bdf07: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint64_t*)0x7fff001fec68 = v13311;

    // 0x1416bdf17: cmp word ptr [rbp - 0x6c], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bdf31: cmp dx, r15w
    *(bytes<0>*)<sym> = 0xfc80;

    // 0x1416bdf3d: cmp si, word ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bdf44: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13406;

    // 0x1416bdf5c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13453;

    // 0x1416bdf87: cmp word ptr [rbp - 0xa8], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bdf95: test dword ptr [rbp - 0xf8], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bdff5: cmp word ptr [rbp - 0x20], ax
    *(bytes<0>*)<sym> = 0xffac;

    // 0x1416be000: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v13684;

    // 0x1416be024: cmp r15w, di
    *(bytes<0>*)<sym> = 0xffac;

    // 0x1416be02c: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v13738;

    // 0x1416be03a: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v13766;

    // 0x1416be045: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v13785;

    // 0x1416be06e: mov dword ptr [rbp - 0x13c], edx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x3;
    *(uint8_t*)0x7fff001fecf4 = 0xef;
    *(uint32_t*)0x7fff001fecf4 = 0x3ef;

    // 0x1416be096: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13903;

    // 0x1416be0ac: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13924;

    // 0x1416be0bc: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v13953;

    // 0x1416be0c2: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x7bf;

    // 0x1416be0d5: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x41;

    // 0x1416be0e5: cmp si, cx
    *(bytes<0>*)<sym> = 0xf8ac;

    // 0x1416be0ef: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x754;

    // 0x1416be12a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v14136;

    // 0x1416be13d: cmp word ptr [rbp - 0xc], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be1f5: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v14388;

    // 0x1416be201: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be227: cmp r14w, si
    *(bytes<0>*)<sym> = 0xff91;

    // 0x1416be239: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be23f: cmp dx, word ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be24d: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be255: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be275: cmp ax, word ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be287: cmp dx, ax
    *(bytes<0>*)<sym> = 0x380;

    // 0x1416be294: cmp ax, dx
    *(bytes<0>*)<sym> = 0x6f;

    // 0x1416be2cc: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14764;

    // 0x1416be33e: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1416be3c1: mov dword ptr [rbp - 0x100], ecx
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1416be423: cmp r13w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be43f: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v15203;

    // 0x1416be46a: cmp cx, ax
    *(bytes<0>*)<sym> = 0x1df;

    // 0x1416be470: mov dword ptr [rbp - 0x1c8], edx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x1;

    // 0x1416be478: cmp r12w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be48b: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3;
    *(uint8_t*)0x7fff001fece8 = 0xb6;
    *(uint32_t*)0x7fff001fece8 = 0x3b6;

    // 0x1416be49d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v15472;

    // 0x1416be4b2: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0xa;

    // 0x1416be4c8: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be4d2: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v15547;

    // 0x1416be4ea: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v15570;

    // 0x1416be536: mov dword ptr [rbp - 0x140], esi
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1416be53e: mov dword ptr [rbp - 0x144], ebx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x1416be552: cmp cx, ax
    *(bytes<0>*)<sym> = 0xfc83;

    // 0x1416be563: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be569: mov dword ptr [rbp - 0x14c], ecx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x1416be573: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1416be5a4: mov dword ptr [rbp - 0x188], r8d
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1416be5ed: cmp si, word ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be60a: mov dword ptr [rbp - 0x178], esi
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1416be621: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v16055;

    // 0x1416be644: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16085;

    // 0x1416be651: mov dword ptr [rbp - 0x180], edi
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1416be65c: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1416be67e: cmp word ptr [rbp - 0xe8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be6a4: cmp cx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be6b6: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be6c0: mov dword ptr [rbp - 0x170], eax
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1416be6c6: cmp r15w, word ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be6f1: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v16330;

    // 0x1416be717: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1416be73e: cmp word ptr [rbp - 0x6c], bx
    *(bytes<0>*)<sym> = 0xffaa;

    // 0x1416be758: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x56;

    // 0x1416be76a: cmp dx, bx
    *(bytes<0>*)<sym> = 0xff7f;

    // 0x1416be783: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x77f;

    // 0x1416be79d: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v16599;

    // 0x1416be7b2: mov dword ptr [rbp - 0x118], ecx
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1416be7e6: cmp r12w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be848: mov dword ptr [rbp - 0x6c], r15d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x2;
    *(uint8_t*)0x7fff001fedc4 = 0x80;
    *(uint32_t*)0x7fff001fedc4 = 0x280;

    // 0x1416be85f: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x335;

    // 0x1416be878: cmp cx, dx
    *(bytes<0>*)<sym> = 0xfccb;

    // 0x1416be888: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be88e: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be8a2: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1416be8e5: cmp word ptr [rbp - 0x188], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be8fd: cmp di, r10w
    *(bytes<0>*)<sym> = 0x280;

    // 0x1416be94d: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be964: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be9aa: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x280;

    // 0x1416be9b3: cmp word ptr [rbp - 0x118], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416be9f3: cmp r13w, r9w
    *(bytes<0>*)<sym> = 0xfd80;

    // 0x1416be9ff: cmp r9w, word ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bea10: cmp r13w, word ptr [rbp - 4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bea18: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bea22: cmp ax, bx
    *(bytes<0>*)<sym> = 0x280;

    // 0x1416beadd: cmp word ptr [rbp - 0xd0], r13w
    *(bytes<0>*)<sym> = 0xfe9d;

    // 0x1416beafd: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v17855;

    // 0x1416beb0f: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x34e;

    // 0x1416beb17: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x4b2;

    // 0x1416beb2c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0xee;
    *(uint8_t*)0x7fff001fede2 = 0xee;
    *(uint8_t*)0x7fff001fede1 = 0x35;
    *(uint64_t*)0x7fff001fede0 = v17933;

    // 0x1416beb4f: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v18002;

    // 0x1416beb85: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1416bebaf: mov dword ptr [rbp - 0x80], r9d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x1e;

    // 0x1416bebcb: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1416bebd7: mov dword ptr [rbp - 0xb8], r15d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x1c;

    // 0x1416bec17: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1416bec34: cmp r12w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bec4c: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x1e;

    // 0x1416bec52: mov dword ptr [rbp - 0xc], r14d
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x1416bec69: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18423;

    // 0x1416bec77: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v18443;

    // 0x1416bec81: cmp r12w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bec8b: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v18482;

    // 0x1416bec98: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v18503;

    // 0x1416beccd: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x7;
    *(uint8_t*)0x7fff001fed3a = 0x65;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v18585;

    // 0x1416becde: mov dword ptr [rbp - 0x120], eax
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1416bece9: mov dword ptr [rbp - 0xf0], esi
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1416bed08: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v18670;

    // 0x1416bed11: cmp bx, r11w
    *(bytes<0>*)<sym> = 0xf843;

    // 0x1416bed18: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v18703;

    // 0x1416bed21: cmp ax, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bed60: mov dword ptr [rbp - 0x54], r9d
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1416bed67: mov dword ptr [rbp - 0x3c], esi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1416bed72: mov dword ptr [rbp - 0x1d8], esi
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x8;

    // 0x1416bed7e: mov dword ptr [rbp - 0x58], edx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0xe0;
    *(uint32_t*)0x7fff001fedd8 = 0xe0;

    // 0x1416bed8b: mov dword ptr [rbp - 0x1d0], esi
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1416bed9a: mov dword ptr [rbp - 0x130], esi
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x1c;
    *(uint32_t*)0x7fff001fed00 = 0x1c00;

    // 0x1416bedb9: mov dword ptr [rbp - 0x70], ebx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1416bedd2: mov qword ptr [rbp - 0x178], r14
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v18960;

    // 0x1416bedeb: mov dword ptr [rbp - 0x94], r11d
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1416bedf7: mov dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1416bee02: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v19007;

    // 0x1416bee10: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19027;

    // 0x1416bee17: mov dword ptr [rbp - 0xe8], edi
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1416bee27: cmp r10w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bee2f: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v19076;

    // 0x1416bee3d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v19091;

    // 0x1416bee59: cmp word ptr [rbp - 0xd0], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bee63: mov dword ptr [rbp - 0xd0], ebx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1416bee7a: cmp di, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bee83: mov dword ptr [rbp - 0xcc], ecx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1416bee89: cmp r10w, word ptr [rbp - 4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416beed0: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1416bef14: cmp word ptr [rbp - 0xe8], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bef20: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v19404;

    // 0x1416bef29: cmp r13w, word ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bef37: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v19432;

    // 0x1416bef44: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v19457;

    // 0x1416bef4f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v19476;

    // 0x1416bef97: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1416befa0: mov dword ptr [rbp - 0x24], r14d
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x1416befbb: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v19622;

    // 0x1416befc1: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x4bf;

    // 0x1416befd5: cmp dx, di
    *(bytes<0>*)<sym> = 0xfb41;

    // 0x1416befdd: mov dword ptr [rbp - 0x128], ebx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1416befe5: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416befed: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416beffc: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1416bf02c: mov dword ptr [rbp - 0xb0], r14d
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1416bf03c: cmp di, word ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bf069: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bf098: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bf0a0: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0xf7;

    // 0x1416bf0aa: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1416bf0df: shr dword ptr [rbp - 0x88], 5
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1416bf0e6: shr dword ptr [rbp - 4], 5
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x1416bf0ff: cmp si, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bf109: cmp word ptr [rbp - 0xa0], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bf142: cmp r14w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bf162: mov qword ptr [rax + rdx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xbf;
    *(uint64_t*)0x7fff001ff008 = v20197;

    // 0x1416bf178: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bf182: cmp bx, word ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bf189: cmp r14w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bf1a7: cmp dx, word ptr [rbp - 0x190]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bf252: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20526;

    // 0x1416bf37c: cmp rdx, r13
    *(bytes<0>*)<sym> = 0xffffffff389a0043;

    // 0x1416bf383: cmp r13, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bf4ae: mov qword ptr [r9], r10
    *(uint8_t*)0x7fff001fee47 = 0x87;
    *(uint8_t*)0x7fff001fee46 = 0xe1;
    *(uint8_t*)0x7fff001fee45 = 0x86;
    *(uint8_t*)0x7fff001fee44 = 0x86;
    *(uint8_t*)0x7fff001fee43 = 0xc4;
    *(uint8_t*)0x7fff001fee42 = 0xd3;
    *(uint8_t*)0x7fff001fee41 = 0xa7;
    *(uint64_t*)0x7fff001fee40 = v21169;

    // 0x1416bf4b8: mov qword ptr [r9 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t531;
    *(uint8_t*)0x7fff001fee4e = t532;
    *(uint8_t*)0x7fff001fee4d = t533;
    *(uint8_t*)0x7fff001fee4c = t534;
    *(uint8_t*)0x7fff001fee4b = t535;
    *(uint8_t*)0x7fff001fee4a = t536;
    *(uint8_t*)0x7fff001fee49 = t537;
    *(uint64_t*)0x7fff001fee48 = v21182;

    // 0x1416bf4c3: mov qword ptr [r9 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v21195;

    // 0x1416bf4c7: mov qword ptr [r9 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t538;
    *(uint8_t*)0x7fff001feece = t539;
    *(uint8_t*)0x7fff001feecd = t540;
    *(uint8_t*)0x7fff001feecc = t541;
    *(uint8_t*)0x7fff001feecb = t542;
    *(uint8_t*)0x7fff001feeca = t543;
    *(uint8_t*)0x7fff001feec9 = t544;
    *(uint64_t*)0x7fff001feec8 = v20500;

    // 0x1416bf4ce: mov qword ptr [r9 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t545;
    *(uint8_t*)0x7fff001fef2e = t546;
    *(uint8_t*)0x7fff001fef2d = t547;
    *(uint8_t*)0x7fff001fef2c = t548;
    *(uint8_t*)0x7fff001fef2b = t549;
    *(uint8_t*)0x7fff001fef2a = t550;
    *(uint8_t*)0x7fff001fef29 = t551;
    *(uint64_t*)0x7fff001fef28 = v20659;

    // 0x1416bf4d5: mov qword ptr [r9 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v20966;

    // 0x1416bf4dc: mov qword ptr [r9 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v21133;

    // 0x1416bf52b: mov qword ptr [rbp - 0x1b8], rbx
    *(uint8_t*)0x7fff001fec7f = t552;
    *(uint8_t*)0x7fff001fec7e = t553;
    *(uint8_t*)0x7fff001fec7d = t554;
    *(uint8_t*)0x7fff001fec7c = t555;
    *(uint8_t*)0x7fff001fec7b = t556;
    *(uint8_t*)0x7fff001fec7a = t557;
    *(uint8_t*)0x7fff001fec79 = t558;
    *(uint64_t*)0x7fff001fec78 = v21290;

    // 0x1416bf578: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21377;

    // 0x1416bf591: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v21404;

    // 0x1416bf6d5: mov qword ptr [r12 + 0x128], r13
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v21726;

    // 0x1416bf6f0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t559;
    *(uint8_t*)0x7fff001fefb6 = t560;
    *(uint8_t*)0x7fff001fefb5 = t561;
    *(uint8_t*)0x7fff001fefb4 = t562;
    *(uint8_t*)0x7fff001fefb3 = t563;
    *(uint8_t*)0x7fff001fefb2 = t564;
    *(uint8_t*)0x7fff001fefb1 = t565;
    *(uint64_t*)0x7fff001fefb0 = v21779;

    // 0x1416bf719: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x9a;
    *(uint8_t*)0x7fff001fefde = 0xfb;
    *(uint8_t*)0x7fff001fefdd = 0x4d;
    *(uint8_t*)0x7fff001fefdc = 0xce;
    *(uint8_t*)0x7fff001fefdb = 0xad;
    *(uint8_t*)0x7fff001fefda = 0x41;
    *(uint8_t*)0x7fff001fefd9 = 0xfb;
    *(uint64_t*)0x7fff001fefd8 = v21822;

    // 0x1416bf73c: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0xd0;
    *(uint8_t*)0x7fff001fefe6 = 0x44;
    *(uint8_t*)0x7fff001fefe5 = 0xc5;
    *(uint8_t*)0x7fff001fefe4 = 0xca;
    *(uint8_t*)0x7fff001fefe3 = 0x8b;
    *(uint8_t*)0x7fff001fefe2 = 0xb7;
    *(uint8_t*)0x7fff001fefe1 = 0xf;
    *(uint64_t*)0x7fff001fefe0 = v21849;

    // 0x1416bf75f: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0xab;
    *(uint8_t*)0x7fff001fefed = 0xfc;
    *(uint8_t*)0x7fff001fefec = 0xad;
    *(uint8_t*)0x7fff001fefeb = 0xe3;
    *(uint8_t*)0x7fff001fefea = 0x62;
    *(uint8_t*)0x7fff001fefe9 = 0x42;
    *(uint64_t*)0x7fff001fefe8 = v21876;

    // 0x1416bf7c2: mov qword ptr [r12 + 0x1b0], rdi
    *(uint8_t*)0x7fff001feff7 = 0x9a;
    *(uint8_t*)0x7fff001feff6 = 0x8f;
    *(uint8_t*)0x7fff001feff5 = 0xed;
    *(uint8_t*)0x7fff001feff4 = 0xec;
    *(uint8_t*)0x7fff001feff3 = 0x75;
    *(uint8_t*)0x7fff001feff2 = 0x9b;
    *(uint8_t*)0x7fff001feff1 = 0xb5;
    *(uint64_t*)0x7fff001feff0 = v21971;

    // 0x14038df3a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xdf;
    *(uint64_t*)0x7fff001fee38 = 0x14038df3f;

    // 0x14038df47: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xdf;
    *(uint64_t*)0x7fff001feff8 = 0x14038df4b;

    // 0x14027bf43: cmp r8, 8
    *(bytes<0>*)<sym> = 0x6000000003f8;

    // 0x14027bf49: cmp r8, 0x10
    *(bytes<0>*)<sym> = 0x6000000003f0;

    // 0x14027bf60: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0x6000000003e0;

    // 0x14027bfc9: cmp r11, rcx
    *(bytes<0>*)<sym> = t566;

    // 0x14027c143: movups xmm0, xmmword ptr [rcx + rdx - 0x10]
    *(bytes<0>*)<sym> = t567;

    // 0x14027c150: test cl, 0xf
    *(bytes<0>*)<sym> = t568;

    // 0x14027c15c: movups xmm1, xmmword ptr [rcx + rdx]
    *(bytes<0>*)<sym> = t569;

    // 0x14027c160: movups xmmword ptr [r11], xmm0
    *(uint8_t*)0x600000000408 = v1023;
    *(uint8_t*)0x600000000407 = v1021;
    *(uint8_t*)0x600000000406 = v1019;
    *(uint8_t*)0x600000000405 = v1017;
    *(uint8_t*)0x600000000404 = v1015;
    *(uint8_t*)0x600000000403 = v1013;
    *(uint8_t*)0x600000000402 = v1011;
    *(uint8_t*)0x600000000401 = v1009;
    *(uint8_t*)0x600000000400 = v1007;
    *(uint8_t*)0x6000000003ff = v1005;
    *(uint8_t*)0x6000000003fe = v1003;
    *(uint8_t*)0x6000000003fd = v1001;
    *(uint8_t*)0x6000000003fc = v999;
    *(uint8_t*)0x6000000003fb = v997;
    *(uint8_t*)0x6000000003fa = v995;
    *(uint128_t*)0x6000000003f9 = v22217;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    *(bytes<0>*)<sym> = t570;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    *(bytes<0>*)<sym> = t571;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    *(bytes<0>*)<sym> = t572;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    *(bytes<0>*)<sym> = t573;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x6000000003ff = v1005;
    *(uint8_t*)0x6000000003fe = v1003;
    *(uint8_t*)0x6000000003fd = v1001;
    *(uint8_t*)0x6000000003fc = v999;
    *(uint8_t*)0x6000000003fb = v997;
    *(uint8_t*)0x6000000003fa = v995;
    *(uint8_t*)0x6000000003f8 = v991;
    *(uint8_t*)0x6000000003f7 = v989;
    *(uint8_t*)0x6000000003f6 = v987;
    *(uint8_t*)0x6000000003f5 = v985;
    *(uint8_t*)0x6000000003f4 = v983;
    *(uint8_t*)0x6000000003f3 = v981;
    *(uint8_t*)0x6000000003f2 = v979;
    *(uint8_t*)0x6000000003f1 = v977;
    *(uint128_t*)0x6000000003f0 = v22253;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x6000000003ef = v973;
    *(uint8_t*)0x6000000003ee = v971;
    *(uint8_t*)0x6000000003ed = v969;
    *(uint8_t*)0x6000000003ec = v967;
    *(uint8_t*)0x6000000003eb = v965;
    *(uint8_t*)0x6000000003ea = v963;
    *(uint8_t*)0x6000000003e9 = v961;
    *(uint8_t*)0x6000000003e8 = v959;
    *(uint8_t*)0x6000000003e7 = v957;
    *(uint8_t*)0x6000000003e6 = v955;
    *(uint8_t*)0x6000000003e5 = v953;
    *(uint8_t*)0x6000000003e4 = v951;
    *(uint8_t*)0x6000000003e3 = v949;
    *(uint8_t*)0x6000000003e2 = v947;
    *(uint8_t*)0x6000000003e1 = v945;
    *(uint128_t*)0x6000000003e0 = v22305;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x6000000003df = v941;
    *(uint8_t*)0x6000000003de = v939;
    *(uint8_t*)0x6000000003dd = v937;
    *(uint8_t*)0x6000000003dc = v935;
    *(uint8_t*)0x6000000003db = v933;
    *(uint8_t*)0x6000000003da = v931;
    *(uint8_t*)0x6000000003d9 = v929;
    *(uint8_t*)0x6000000003d8 = v927;
    *(uint8_t*)0x6000000003d7 = v925;
    *(uint8_t*)0x6000000003d6 = v923;
    *(uint8_t*)0x6000000003d5 = v921;
    *(uint8_t*)0x6000000003d4 = v919;
    *(uint8_t*)0x6000000003d3 = v917;
    *(uint8_t*)0x6000000003d2 = v915;
    *(uint8_t*)0x6000000003d1 = v913;
    *(uint128_t*)0x6000000003d0 = v22308;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x6000000003cf = v909;
    *(uint8_t*)0x6000000003ce = v907;
    *(uint8_t*)0x6000000003cd = v905;
    *(uint8_t*)0x6000000003cc = v903;
    *(uint8_t*)0x6000000003cb = v901;
    *(uint8_t*)0x6000000003ca = v899;
    *(uint8_t*)0x6000000003c9 = v897;
    *(uint8_t*)0x6000000003c8 = v895;
    *(uint8_t*)0x6000000003c7 = v893;
    *(uint8_t*)0x6000000003c6 = v891;
    *(uint8_t*)0x6000000003c5 = v889;
    *(uint8_t*)0x6000000003c4 = v887;
    *(uint8_t*)0x6000000003c3 = v885;
    *(uint8_t*)0x6000000003c2 = v883;
    *(uint8_t*)0x6000000003c1 = v881;
    *(uint128_t*)0x6000000003c0 = v22311;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    *(bytes<0>*)<sym> = t574;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    *(bytes<0>*)<sym> = t575;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    *(bytes<0>*)<sym> = t576;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    *(bytes<0>*)<sym> = t577;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x6000000003bf = v877;
    *(uint8_t*)0x6000000003be = v875;
    *(uint8_t*)0x6000000003bd = v873;
    *(uint8_t*)0x6000000003bc = v871;
    *(uint8_t*)0x6000000003bb = v869;
    *(uint8_t*)0x6000000003ba = v867;
    *(uint8_t*)0x6000000003b9 = v865;
    *(uint8_t*)0x6000000003b8 = v863;
    *(uint8_t*)0x6000000003b7 = v861;
    *(uint8_t*)0x6000000003b6 = v859;
    *(uint8_t*)0x6000000003b5 = v857;
    *(uint8_t*)0x6000000003b4 = v855;
    *(uint8_t*)0x6000000003b3 = v853;
    *(uint8_t*)0x6000000003b2 = v851;
    *(uint8_t*)0x6000000003b1 = v849;
    *(uint128_t*)0x6000000003b0 = v22314;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x6000000003af = v845;
    *(uint8_t*)0x6000000003ae = v843;
    *(uint8_t*)0x6000000003ad = v841;
    *(uint8_t*)0x6000000003ac = v839;
    *(uint8_t*)0x6000000003ab = v837;
    *(uint8_t*)0x6000000003aa = v835;
    *(uint8_t*)0x6000000003a9 = v833;
    *(uint8_t*)0x6000000003a8 = v831;
    *(uint8_t*)0x6000000003a7 = v829;
    *(uint8_t*)0x6000000003a6 = v827;
    *(uint8_t*)0x6000000003a5 = v825;
    *(uint8_t*)0x6000000003a4 = v823;
    *(uint8_t*)0x6000000003a3 = v821;
    *(uint8_t*)0x6000000003a2 = v819;
    *(uint8_t*)0x6000000003a1 = v817;
    *(uint128_t*)0x6000000003a0 = v22411;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x60000000039f = v813;
    *(uint8_t*)0x60000000039e = v811;
    *(uint8_t*)0x60000000039d = v809;
    *(uint8_t*)0x60000000039c = v807;
    *(uint8_t*)0x60000000039b = v805;
    *(uint8_t*)0x60000000039a = v803;
    *(uint8_t*)0x600000000399 = v801;
    *(uint8_t*)0x600000000398 = v799;
    *(uint8_t*)0x600000000397 = v797;
    *(uint8_t*)0x600000000396 = v795;
    *(uint8_t*)0x600000000395 = v793;
    *(uint8_t*)0x600000000394 = v791;
    *(uint8_t*)0x600000000393 = v789;
    *(uint8_t*)0x600000000392 = v787;
    *(uint8_t*)0x600000000391 = v785;
    *(uint128_t*)0x600000000390 = v22414;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x60000000038f = v781;
    *(uint8_t*)0x60000000038e = v779;
    *(uint8_t*)0x60000000038d = v777;
    *(uint8_t*)0x60000000038c = v775;
    *(uint8_t*)0x60000000038b = v773;
    *(uint8_t*)0x60000000038a = v771;
    *(uint8_t*)0x600000000389 = v769;
    *(uint8_t*)0x600000000388 = v767;
    *(uint8_t*)0x600000000387 = v765;
    *(uint8_t*)0x600000000386 = v763;
    *(uint8_t*)0x600000000385 = v761;
    *(uint8_t*)0x600000000384 = v759;
    *(uint8_t*)0x600000000383 = v757;
    *(uint8_t*)0x600000000382 = v755;
    *(uint8_t*)0x600000000381 = v753;
    *(uint128_t*)0x600000000380 = v22417;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    *(bytes<0>*)<sym> = t578;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    *(bytes<0>*)<sym> = t579;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    *(bytes<0>*)<sym> = t580;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    *(bytes<0>*)<sym> = t581;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x60000000037f = v749;
    *(uint8_t*)0x60000000037e = v747;
    *(uint8_t*)0x60000000037d = v745;
    *(uint8_t*)0x60000000037c = v743;
    *(uint8_t*)0x60000000037b = v741;
    *(uint8_t*)0x60000000037a = v739;
    *(uint8_t*)0x600000000379 = v737;
    *(uint8_t*)0x600000000378 = v735;
    *(uint8_t*)0x600000000377 = v733;
    *(uint8_t*)0x600000000376 = v731;
    *(uint8_t*)0x600000000375 = v729;
    *(uint8_t*)0x600000000374 = v727;
    *(uint8_t*)0x600000000373 = v725;
    *(uint8_t*)0x600000000372 = v723;
    *(uint8_t*)0x600000000371 = v721;
    *(uint128_t*)0x600000000370 = v22420;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x60000000036f = v717;
    *(uint8_t*)0x60000000036e = v715;
    *(uint8_t*)0x60000000036d = v713;
    *(uint8_t*)0x60000000036c = v711;
    *(uint8_t*)0x60000000036b = v709;
    *(uint8_t*)0x60000000036a = v707;
    *(uint8_t*)0x600000000369 = v705;
    *(uint8_t*)0x600000000368 = v703;
    *(uint8_t*)0x600000000367 = v701;
    *(uint8_t*)0x600000000366 = v699;
    *(uint8_t*)0x600000000365 = v697;
    *(uint8_t*)0x600000000364 = v695;
    *(uint8_t*)0x600000000363 = v693;
    *(uint8_t*)0x600000000362 = v691;
    *(uint8_t*)0x600000000361 = v689;
    *(uint128_t*)0x600000000360 = v22517;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x60000000035f = v685;
    *(uint8_t*)0x60000000035e = v683;
    *(uint8_t*)0x60000000035d = v681;
    *(uint8_t*)0x60000000035c = v679;
    *(uint8_t*)0x60000000035b = v677;
    *(uint8_t*)0x60000000035a = v675;
    *(uint8_t*)0x600000000359 = v673;
    *(uint8_t*)0x600000000358 = v671;
    *(uint8_t*)0x600000000357 = v669;
    *(uint8_t*)0x600000000356 = v667;
    *(uint8_t*)0x600000000355 = v665;
    *(uint8_t*)0x600000000354 = v663;
    *(uint8_t*)0x600000000353 = v661;
    *(uint8_t*)0x600000000352 = v659;
    *(uint8_t*)0x600000000351 = v657;
    *(uint128_t*)0x600000000350 = v22520;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x60000000034f = v653;
    *(uint8_t*)0x60000000034e = v651;
    *(uint8_t*)0x60000000034d = v649;
    *(uint8_t*)0x60000000034c = v647;
    *(uint8_t*)0x60000000034b = v645;
    *(uint8_t*)0x60000000034a = v643;
    *(uint8_t*)0x600000000349 = v641;
    *(uint8_t*)0x600000000348 = v639;
    *(uint8_t*)0x600000000347 = v637;
    *(uint8_t*)0x600000000346 = v635;
    *(uint8_t*)0x600000000345 = v633;
    *(uint8_t*)0x600000000344 = v631;
    *(uint8_t*)0x600000000343 = v629;
    *(uint8_t*)0x600000000342 = v627;
    *(uint8_t*)0x600000000341 = v625;
    *(uint128_t*)0x600000000340 = v22523;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    *(bytes<0>*)<sym> = t582;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    *(bytes<0>*)<sym> = t583;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    *(bytes<0>*)<sym> = t584;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    *(bytes<0>*)<sym> = t585;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x60000000033f = v621;
    *(uint8_t*)0x60000000033e = v619;
    *(uint8_t*)0x60000000033d = v617;
    *(uint8_t*)0x60000000033c = v615;
    *(uint8_t*)0x60000000033b = v613;
    *(uint8_t*)0x60000000033a = v611;
    *(uint8_t*)0x600000000339 = v609;
    *(uint8_t*)0x600000000338 = v607;
    *(uint8_t*)0x600000000337 = v605;
    *(uint8_t*)0x600000000336 = v603;
    *(uint8_t*)0x600000000335 = v601;
    *(uint8_t*)0x600000000334 = v599;
    *(uint8_t*)0x600000000333 = v597;
    *(uint8_t*)0x600000000332 = v595;
    *(uint8_t*)0x600000000331 = v593;
    *(uint128_t*)0x600000000330 = v22526;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x60000000032f = v589;
    *(uint8_t*)0x60000000032e = v587;
    *(uint8_t*)0x60000000032d = v585;
    *(uint8_t*)0x60000000032c = v583;
    *(uint8_t*)0x60000000032b = v581;
    *(uint8_t*)0x60000000032a = v579;
    *(uint8_t*)0x600000000329 = v577;
    *(uint8_t*)0x600000000328 = v575;
    *(uint8_t*)0x600000000327 = v573;
    *(uint8_t*)0x600000000326 = v571;
    *(uint8_t*)0x600000000325 = v569;
    *(uint8_t*)0x600000000324 = v567;
    *(uint8_t*)0x600000000323 = v565;
    *(uint8_t*)0x600000000322 = v563;
    *(uint8_t*)0x600000000321 = v561;
    *(uint128_t*)0x600000000320 = v22623;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x60000000031f = v557;
    *(uint8_t*)0x60000000031e = v555;
    *(uint8_t*)0x60000000031d = v553;
    *(uint8_t*)0x60000000031c = v551;
    *(uint8_t*)0x60000000031b = v549;
    *(uint8_t*)0x60000000031a = v547;
    *(uint8_t*)0x600000000319 = v545;
    *(uint8_t*)0x600000000318 = v543;
    *(uint8_t*)0x600000000317 = v541;
    *(uint8_t*)0x600000000316 = v539;
    *(uint8_t*)0x600000000315 = v537;
    *(uint8_t*)0x600000000314 = v535;
    *(uint8_t*)0x600000000313 = v533;
    *(uint8_t*)0x600000000312 = v531;
    *(uint8_t*)0x600000000311 = v529;
    *(uint128_t*)0x600000000310 = v22626;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x60000000030f = v525;
    *(uint8_t*)0x60000000030e = v523;
    *(uint8_t*)0x60000000030d = v521;
    *(uint8_t*)0x60000000030c = v519;
    *(uint8_t*)0x60000000030b = v517;
    *(uint8_t*)0x60000000030a = v515;
    *(uint8_t*)0x600000000309 = v513;
    *(uint8_t*)0x600000000308 = v511;
    *(uint8_t*)0x600000000307 = v509;
    *(uint8_t*)0x600000000306 = v507;
    *(uint8_t*)0x600000000305 = v505;
    *(uint8_t*)0x600000000304 = v503;
    *(uint8_t*)0x600000000303 = v501;
    *(uint8_t*)0x600000000302 = v499;
    *(uint8_t*)0x600000000301 = v497;
    *(uint128_t*)0x600000000300 = v22629;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    *(bytes<0>*)<sym> = t586;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    *(bytes<0>*)<sym> = t587;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    *(bytes<0>*)<sym> = t588;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    *(bytes<0>*)<sym> = t589;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x6000000002ff = v493;
    *(uint8_t*)0x6000000002fe = v491;
    *(uint8_t*)0x6000000002fd = v489;
    *(uint8_t*)0x6000000002fc = v487;
    *(uint8_t*)0x6000000002fb = v485;
    *(uint8_t*)0x6000000002fa = v483;
    *(uint8_t*)0x6000000002f9 = v481;
    *(uint8_t*)0x6000000002f8 = v479;
    *(uint8_t*)0x6000000002f7 = v477;
    *(uint8_t*)0x6000000002f6 = v475;
    *(uint8_t*)0x6000000002f5 = v473;
    *(uint8_t*)0x6000000002f4 = v471;
    *(uint8_t*)0x6000000002f3 = v469;
    *(uint8_t*)0x6000000002f2 = v467;
    *(uint8_t*)0x6000000002f1 = v465;
    *(uint128_t*)0x6000000002f0 = v22632;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x6000000002ef = v461;
    *(uint8_t*)0x6000000002ee = v459;
    *(uint8_t*)0x6000000002ed = v457;
    *(uint8_t*)0x6000000002ec = v455;
    *(uint8_t*)0x6000000002eb = v453;
    *(uint8_t*)0x6000000002ea = v451;
    *(uint8_t*)0x6000000002e9 = v449;
    *(uint8_t*)0x6000000002e8 = v447;
    *(uint8_t*)0x6000000002e7 = v445;
    *(uint8_t*)0x6000000002e6 = v443;
    *(uint8_t*)0x6000000002e5 = v441;
    *(uint8_t*)0x6000000002e4 = v439;
    *(uint8_t*)0x6000000002e3 = v437;
    *(uint8_t*)0x6000000002e2 = v435;
    *(uint8_t*)0x6000000002e1 = v433;
    *(uint128_t*)0x6000000002e0 = v22729;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x6000000002df = v429;
    *(uint8_t*)0x6000000002de = v427;
    *(uint8_t*)0x6000000002dd = v425;
    *(uint8_t*)0x6000000002dc = v423;
    *(uint8_t*)0x6000000002db = v421;
    *(uint8_t*)0x6000000002da = v419;
    *(uint8_t*)0x6000000002d9 = v417;
    *(uint8_t*)0x6000000002d8 = v415;
    *(uint8_t*)0x6000000002d7 = v413;
    *(uint8_t*)0x6000000002d6 = v411;
    *(uint8_t*)0x6000000002d5 = v409;
    *(uint8_t*)0x6000000002d4 = v407;
    *(uint8_t*)0x6000000002d3 = v405;
    *(uint8_t*)0x6000000002d2 = v403;
    *(uint8_t*)0x6000000002d1 = v401;
    *(uint128_t*)0x6000000002d0 = v22732;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x6000000002cf = v397;
    *(uint8_t*)0x6000000002ce = v395;
    *(uint8_t*)0x6000000002cd = v393;
    *(uint8_t*)0x6000000002cc = v391;
    *(uint8_t*)0x6000000002cb = v389;
    *(uint8_t*)0x6000000002ca = v387;
    *(uint8_t*)0x6000000002c9 = v385;
    *(uint8_t*)0x6000000002c8 = v383;
    *(uint8_t*)0x6000000002c7 = v381;
    *(uint8_t*)0x6000000002c6 = v379;
    *(uint8_t*)0x6000000002c5 = v377;
    *(uint8_t*)0x6000000002c4 = v375;
    *(uint8_t*)0x6000000002c3 = v373;
    *(uint8_t*)0x6000000002c2 = v371;
    *(uint8_t*)0x6000000002c1 = v369;
    *(uint128_t*)0x6000000002c0 = v22735;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    *(bytes<0>*)<sym> = t590;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    *(bytes<0>*)<sym> = t591;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    *(bytes<0>*)<sym> = t592;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    *(bytes<0>*)<sym> = t593;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x6000000002bf = v365;
    *(uint8_t*)0x6000000002be = v363;
    *(uint8_t*)0x6000000002bd = v361;
    *(uint8_t*)0x6000000002bc = v359;
    *(uint8_t*)0x6000000002bb = v357;
    *(uint8_t*)0x6000000002ba = v355;
    *(uint8_t*)0x6000000002b9 = v353;
    *(uint8_t*)0x6000000002b8 = v351;
    *(uint8_t*)0x6000000002b7 = v349;
    *(uint8_t*)0x6000000002b6 = v347;
    *(uint8_t*)0x6000000002b5 = v345;
    *(uint8_t*)0x6000000002b4 = v343;
    *(uint8_t*)0x6000000002b3 = v341;
    *(uint8_t*)0x6000000002b2 = v339;
    *(uint8_t*)0x6000000002b1 = v337;
    *(uint128_t*)0x6000000002b0 = v22738;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x6000000002af = v333;
    *(uint8_t*)0x6000000002ae = v331;
    *(uint8_t*)0x6000000002ad = v329;
    *(uint8_t*)0x6000000002ac = v327;
    *(uint8_t*)0x6000000002ab = v325;
    *(uint8_t*)0x6000000002aa = v323;
    *(uint8_t*)0x6000000002a9 = v321;
    *(uint8_t*)0x6000000002a8 = v319;
    *(uint8_t*)0x6000000002a7 = v317;
    *(uint8_t*)0x6000000002a6 = v315;
    *(uint8_t*)0x6000000002a5 = v313;
    *(uint8_t*)0x6000000002a4 = v311;
    *(uint8_t*)0x6000000002a3 = v309;
    *(uint8_t*)0x6000000002a2 = v307;
    *(uint8_t*)0x6000000002a1 = v305;
    *(uint128_t*)0x6000000002a0 = v22835;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x60000000029f = v301;
    *(uint8_t*)0x60000000029e = v299;
    *(uint8_t*)0x60000000029d = v297;
    *(uint8_t*)0x60000000029c = v295;
    *(uint8_t*)0x60000000029b = v293;
    *(uint8_t*)0x60000000029a = v291;
    *(uint8_t*)0x600000000299 = v289;
    *(uint8_t*)0x600000000298 = v287;
    *(uint8_t*)0x600000000297 = v285;
    *(uint8_t*)0x600000000296 = v283;
    *(uint8_t*)0x600000000295 = v281;
    *(uint8_t*)0x600000000294 = v279;
    *(uint8_t*)0x600000000293 = v277;
    *(uint8_t*)0x600000000292 = v275;
    *(uint8_t*)0x600000000291 = v273;
    *(uint128_t*)0x600000000290 = v22838;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x60000000028f = v269;
    *(uint8_t*)0x60000000028e = v267;
    *(uint8_t*)0x60000000028d = v265;
    *(uint8_t*)0x60000000028c = v263;
    *(uint8_t*)0x60000000028b = v261;
    *(uint8_t*)0x60000000028a = v259;
    *(uint8_t*)0x600000000289 = v257;
    *(uint8_t*)0x600000000288 = v255;
    *(uint8_t*)0x600000000287 = v253;
    *(uint8_t*)0x600000000286 = v251;
    *(uint8_t*)0x600000000285 = v249;
    *(uint8_t*)0x600000000284 = v247;
    *(uint8_t*)0x600000000283 = v245;
    *(uint8_t*)0x600000000282 = v243;
    *(uint8_t*)0x600000000281 = v241;
    *(uint128_t*)0x600000000280 = v22841;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    *(bytes<0>*)<sym> = t594;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    *(bytes<0>*)<sym> = t595;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    *(bytes<0>*)<sym> = t596;

    // 0x14027c18f: movups xmm4, xmmword ptr [rcx + rdx - 0x40]
    *(bytes<0>*)<sym> = t597;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x60000000027f = v237;
    *(uint8_t*)0x60000000027e = v235;
    *(uint8_t*)0x60000000027d = v233;
    *(uint8_t*)0x60000000027c = v231;
    *(uint8_t*)0x60000000027b = v229;
    *(uint8_t*)0x60000000027a = v227;
    *(uint8_t*)0x600000000279 = v225;
    *(uint8_t*)0x600000000278 = v223;
    *(uint8_t*)0x600000000277 = v221;
    *(uint8_t*)0x600000000276 = v219;
    *(uint8_t*)0x600000000275 = v217;
    *(uint8_t*)0x600000000274 = v215;
    *(uint8_t*)0x600000000273 = v213;
    *(uint8_t*)0x600000000272 = v211;
    *(uint8_t*)0x600000000271 = v209;
    *(uint128_t*)0x600000000270 = v22844;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x60000000026f = v205;
    *(uint8_t*)0x60000000026e = v203;
    *(uint8_t*)0x60000000026d = v201;
    *(uint8_t*)0x60000000026c = v199;
    *(uint8_t*)0x60000000026b = v197;
    *(uint8_t*)0x60000000026a = v195;
    *(uint8_t*)0x600000000269 = v193;
    *(uint8_t*)0x600000000268 = v191;
    *(uint8_t*)0x600000000267 = v189;
    *(uint8_t*)0x600000000266 = v187;
    *(uint8_t*)0x600000000265 = v185;
    *(uint8_t*)0x600000000264 = v183;
    *(uint8_t*)0x600000000263 = v181;
    *(uint8_t*)0x600000000262 = v179;
    *(uint8_t*)0x600000000261 = v177;
    *(uint128_t*)0x600000000260 = v22941;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x60000000025f = v173;
    *(uint8_t*)0x60000000025e = v171;
    *(uint8_t*)0x60000000025d = v169;
    *(uint8_t*)0x60000000025c = v167;
    *(uint8_t*)0x60000000025b = v165;
    *(uint8_t*)0x60000000025a = v163;
    *(uint8_t*)0x600000000259 = v161;
    *(uint8_t*)0x600000000258 = v159;
    *(uint8_t*)0x600000000257 = v157;
    *(uint8_t*)0x600000000256 = v155;
    *(uint8_t*)0x600000000255 = v153;
    *(uint8_t*)0x600000000254 = v151;
    *(uint8_t*)0x600000000253 = v149;
    *(uint8_t*)0x600000000252 = v147;
    *(uint8_t*)0x600000000251 = v145;
    *(uint128_t*)0x600000000250 = v22944;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x60000000024f = v141;
    *(uint8_t*)0x60000000024e = v139;
    *(uint8_t*)0x60000000024d = v137;
    *(uint8_t*)0x60000000024c = v135;
    *(uint8_t*)0x60000000024b = v133;
    *(uint8_t*)0x60000000024a = v131;
    *(uint8_t*)0x600000000249 = v129;
    *(uint8_t*)0x600000000248 = v127;
    *(uint8_t*)0x600000000247 = v125;
    *(uint8_t*)0x600000000246 = v123;
    *(uint8_t*)0x600000000245 = v121;
    *(uint8_t*)0x600000000244 = v119;
    *(uint8_t*)0x600000000243 = v117;
    *(uint8_t*)0x600000000242 = v115;
    *(uint8_t*)0x600000000241 = v113;
    *(uint128_t*)0x600000000240 = v22947;

    // 0x14027c180: movups xmm1, xmmword ptr [rcx + rdx - 0x10]
    *(bytes<0>*)<sym> = t598;

    // 0x14027c185: movups xmm2, xmmword ptr [rcx + rdx - 0x20]
    *(bytes<0>*)<sym> = t599;

    // 0x14027c18a: movups xmm3, xmmword ptr [rcx + rdx - 0x30]
    *(bytes<0>*)<sym> = t600;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x60000000023f = v109;
    *(uint8_t*)0x60000000023e = v107;
    *(uint8_t*)0x60000000023d = v105;
    *(uint8_t*)0x60000000023c = v103;
    *(uint8_t*)0x60000000023b = v101;
    *(uint8_t*)0x60000000023a = v99;
    *(uint8_t*)0x600000000239 = v97;
    *(uint8_t*)0x600000000238 = v95;
    *(uint8_t*)0x600000000237 = v93;
    *(uint8_t*)0x600000000236 = v91;
    *(uint8_t*)0x600000000235 = v89;
    *(uint8_t*)0x600000000234 = v87;
    *(uint8_t*)0x600000000233 = v85;
    *(uint8_t*)0x600000000232 = v83;
    *(uint8_t*)0x600000000231 = v81;
    *(uint128_t*)0x600000000230 = v22950;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x60000000022f = v77;
    *(uint8_t*)0x60000000022e = v75;
    *(uint8_t*)0x60000000022d = v73;
    *(uint8_t*)0x60000000022c = v71;
    *(uint8_t*)0x60000000022b = v69;
    *(uint8_t*)0x60000000022a = v67;
    *(uint8_t*)0x600000000229 = v65;
    *(uint8_t*)0x600000000228 = v63;
    *(uint8_t*)0x600000000227 = v61;
    *(uint8_t*)0x600000000226 = v59;
    *(uint8_t*)0x600000000225 = v57;
    *(uint8_t*)0x600000000224 = v55;
    *(uint8_t*)0x600000000223 = v53;
    *(uint8_t*)0x600000000222 = v51;
    *(uint8_t*)0x600000000221 = v49;
    *(uint128_t*)0x600000000220 = v23047;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x60000000021f = v45;
    *(uint8_t*)0x60000000021e = v43;
    *(uint8_t*)0x60000000021d = v41;
    *(uint8_t*)0x60000000021c = v39;
    *(uint8_t*)0x60000000021b = v37;
    *(uint8_t*)0x60000000021a = v35;
    *(uint8_t*)0x600000000219 = v33;
    *(uint8_t*)0x600000000218 = v31;
    *(uint8_t*)0x600000000217 = v29;
    *(uint8_t*)0x600000000216 = v27;
    *(uint8_t*)0x600000000215 = v25;
    *(uint8_t*)0x600000000214 = v23;
    *(uint8_t*)0x600000000213 = v21;
    *(uint8_t*)0x600000000212 = v19;
    *(uint8_t*)0x600000000211 = v17;
    *(uint128_t*)0x600000000210 = v23050;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x60000000020f = v13;
    *(uint8_t*)0x60000000020e = v11;
    *(uint8_t*)0x60000000020d = v9;
    *(uint8_t*)0x60000000020c = v7;
    *(uint8_t*)0x60000000020b = v5;
    *(uint8_t*)0x60000000020a = v3;
    *(uint8_t*)0x600000000209 = v1;
    *(uint8_t*)0x600000000208 = 0x0;
    *(uint8_t*)0x600000000207 = 0x0;
    *(uint8_t*)0x600000000206 = 0x0;
    *(uint8_t*)0x600000000205 = 0x0;
    *(uint8_t*)0x600000000204 = 0x0;
    *(uint8_t*)0x600000000203 = 0x0;
    *(uint8_t*)0x600000000202 = 0x0;
    *(uint8_t*)0x600000000201 = 0x0;
    *(uint128_t*)0x600000000200 = v23053;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x6000000001ff = 0x0;
    *(uint8_t*)0x6000000001fe = 0x0;
    *(uint8_t*)0x6000000001fd = 0x0;
    *(uint8_t*)0x6000000001fc = 0x0;
    *(uint8_t*)0x6000000001fb = 0x0;
    *(uint8_t*)0x6000000001fa = 0x0;
    *(uint8_t*)0x6000000001f9 = 0x0;
    *(uint8_t*)0x6000000001f8 = 0x0;
    *(uint8_t*)0x6000000001f7 = 0x0;
    *(uint8_t*)0x6000000001f6 = 0x0;
    *(uint8_t*)0x6000000001f5 = 0x0;
    *(uint8_t*)0x6000000001f4 = 0x0;
    *(uint8_t*)0x6000000001f3 = 0x0;
    *(uint8_t*)0x6000000001f2 = 0x0;
    *(uint8_t*)0x6000000001f1 = 0x0;
    *(uint128_t*)0x6000000001f0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x6000000001ef = 0x0;
    *(uint8_t*)0x6000000001ee = 0x0;
    *(uint8_t*)0x6000000001ed = 0x0;
    *(uint8_t*)0x6000000001ec = 0x0;
    *(uint8_t*)0x6000000001eb = 0x0;
    *(uint8_t*)0x6000000001ea = 0x0;
    *(uint8_t*)0x6000000001e9 = 0x0;
    *(uint8_t*)0x6000000001e8 = 0x0;
    *(uint8_t*)0x6000000001e7 = 0x0;
    *(uint8_t*)0x6000000001e6 = 0x0;
    *(uint8_t*)0x6000000001e5 = 0x0;
    *(uint8_t*)0x6000000001e4 = 0x0;
    *(uint8_t*)0x6000000001e3 = 0x0;
    *(uint8_t*)0x6000000001e2 = 0x0;
    *(uint8_t*)0x6000000001e1 = 0x0;
    *(uint128_t*)0x6000000001e0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x6000000001df = 0x0;
    *(uint8_t*)0x6000000001de = 0x0;
    *(uint8_t*)0x6000000001dd = 0x0;
    *(uint8_t*)0x6000000001dc = 0x0;
    *(uint8_t*)0x6000000001db = 0x0;
    *(uint8_t*)0x6000000001da = 0x0;
    *(uint8_t*)0x6000000001d9 = 0x0;
    *(uint8_t*)0x6000000001d8 = 0x0;
    *(uint8_t*)0x6000000001d7 = 0x0;
    *(uint8_t*)0x6000000001d6 = 0x0;
    *(uint8_t*)0x6000000001d5 = 0x0;
    *(uint8_t*)0x6000000001d4 = 0x0;
    *(uint8_t*)0x6000000001d3 = 0x0;
    *(uint8_t*)0x6000000001d2 = 0x0;
    *(uint8_t*)0x6000000001d1 = 0x0;
    *(uint128_t*)0x6000000001d0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x6000000001cf = 0x0;
    *(uint8_t*)0x6000000001ce = 0x0;
    *(uint8_t*)0x6000000001cd = 0x0;
    *(uint8_t*)0x6000000001cc = 0x0;
    *(uint8_t*)0x6000000001cb = 0x0;
    *(uint8_t*)0x6000000001ca = 0x0;
    *(uint8_t*)0x6000000001c9 = 0x0;
    *(uint8_t*)0x6000000001c8 = 0x0;
    *(uint8_t*)0x6000000001c7 = 0x0;
    *(uint8_t*)0x6000000001c6 = 0x0;
    *(uint8_t*)0x6000000001c5 = 0x0;
    *(uint8_t*)0x6000000001c4 = 0x0;
    *(uint8_t*)0x6000000001c3 = 0x0;
    *(uint8_t*)0x6000000001c2 = 0x0;
    *(uint8_t*)0x6000000001c1 = 0x0;
    *(uint128_t*)0x6000000001c0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x6000000001bf = 0x0;
    *(uint8_t*)0x6000000001be = 0x0;
    *(uint8_t*)0x6000000001bd = 0x0;
    *(uint8_t*)0x6000000001bc = 0x0;
    *(uint8_t*)0x6000000001bb = 0x0;
    *(uint8_t*)0x6000000001ba = 0x0;
    *(uint8_t*)0x6000000001b9 = 0x0;
    *(uint8_t*)0x6000000001b8 = 0x0;
    *(uint8_t*)0x6000000001b7 = 0x0;
    *(uint8_t*)0x6000000001b6 = 0x0;
    *(uint8_t*)0x6000000001b5 = 0x0;
    *(uint8_t*)0x6000000001b4 = 0x0;
    *(uint8_t*)0x6000000001b3 = 0x0;
    *(uint8_t*)0x6000000001b2 = 0x0;
    *(uint8_t*)0x6000000001b1 = 0x0;
    *(uint128_t*)0x6000000001b0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x6000000001af = 0x0;
    *(uint8_t*)0x6000000001ae = 0x0;
    *(uint8_t*)0x6000000001ad = 0x0;
    *(uint8_t*)0x6000000001ac = 0x0;
    *(uint8_t*)0x6000000001ab = 0x0;
    *(uint8_t*)0x6000000001aa = 0x0;
    *(uint8_t*)0x6000000001a9 = 0x0;
    *(uint8_t*)0x6000000001a8 = 0x0;
    *(uint8_t*)0x6000000001a7 = 0x0;
    *(uint8_t*)0x6000000001a6 = 0x0;
    *(uint8_t*)0x6000000001a5 = 0x0;
    *(uint8_t*)0x6000000001a4 = 0x0;
    *(uint8_t*)0x6000000001a3 = 0x0;
    *(uint8_t*)0x6000000001a2 = 0x0;
    *(uint8_t*)0x6000000001a1 = 0x0;
    *(uint128_t*)0x6000000001a0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x60000000019f = 0x0;
    *(uint8_t*)0x60000000019e = 0x0;
    *(uint8_t*)0x60000000019d = 0x0;
    *(uint8_t*)0x60000000019c = 0x0;
    *(uint8_t*)0x60000000019b = 0x0;
    *(uint8_t*)0x60000000019a = 0x0;
    *(uint8_t*)0x600000000199 = 0x0;
    *(uint8_t*)0x600000000198 = 0x0;
    *(uint8_t*)0x600000000197 = 0x0;
    *(uint8_t*)0x600000000196 = 0x0;
    *(uint8_t*)0x600000000195 = 0x0;
    *(uint8_t*)0x600000000194 = 0x0;
    *(uint8_t*)0x600000000193 = 0x0;
    *(uint8_t*)0x600000000192 = 0x0;
    *(uint8_t*)0x600000000191 = 0x0;
    *(uint128_t*)0x600000000190 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x60000000018f = 0x0;
    *(uint8_t*)0x60000000018e = 0x0;
    *(uint8_t*)0x60000000018d = 0x0;
    *(uint8_t*)0x60000000018c = 0x0;
    *(uint8_t*)0x60000000018b = 0x0;
    *(uint8_t*)0x60000000018a = 0x0;
    *(uint8_t*)0x600000000189 = 0x0;
    *(uint8_t*)0x600000000188 = 0x0;
    *(uint8_t*)0x600000000187 = 0x0;
    *(uint8_t*)0x600000000186 = 0x0;
    *(uint8_t*)0x600000000185 = 0x0;
    *(uint8_t*)0x600000000184 = 0x0;
    *(uint8_t*)0x600000000183 = 0x0;
    *(uint8_t*)0x600000000182 = 0x0;
    *(uint8_t*)0x600000000181 = 0x0;
    *(uint128_t*)0x600000000180 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x60000000017f = 0x0;
    *(uint8_t*)0x60000000017e = 0x0;
    *(uint8_t*)0x60000000017d = 0x0;
    *(uint8_t*)0x60000000017c = 0x0;
    *(uint8_t*)0x60000000017b = 0x0;
    *(uint8_t*)0x60000000017a = 0x0;
    *(uint8_t*)0x600000000179 = 0x0;
    *(uint8_t*)0x600000000178 = 0x0;
    *(uint8_t*)0x600000000177 = 0x0;
    *(uint8_t*)0x600000000176 = 0x0;
    *(uint8_t*)0x600000000175 = 0x0;
    *(uint8_t*)0x600000000174 = 0x0;
    *(uint8_t*)0x600000000173 = 0x0;
    *(uint8_t*)0x600000000172 = 0x0;
    *(uint8_t*)0x600000000171 = 0x0;
    *(uint128_t*)0x600000000170 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x60000000016f = 0x0;
    *(uint8_t*)0x60000000016e = 0x0;
    *(uint8_t*)0x60000000016d = 0x0;
    *(uint8_t*)0x60000000016c = 0x0;
    *(uint8_t*)0x60000000016b = 0x0;
    *(uint8_t*)0x60000000016a = 0x0;
    *(uint8_t*)0x600000000169 = 0x0;
    *(uint8_t*)0x600000000168 = 0x0;
    *(uint8_t*)0x600000000167 = 0x0;
    *(uint8_t*)0x600000000166 = 0x0;
    *(uint8_t*)0x600000000165 = 0x0;
    *(uint8_t*)0x600000000164 = 0x0;
    *(uint8_t*)0x600000000163 = 0x0;
    *(uint8_t*)0x600000000162 = 0x0;
    *(uint8_t*)0x600000000161 = 0x0;
    *(uint128_t*)0x600000000160 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x60000000015f = 0x0;
    *(uint8_t*)0x60000000015e = 0x0;
    *(uint8_t*)0x60000000015d = 0x0;
    *(uint8_t*)0x60000000015c = 0x0;
    *(uint8_t*)0x60000000015b = 0x0;
    *(uint8_t*)0x60000000015a = 0x0;
    *(uint8_t*)0x600000000159 = 0x0;
    *(uint8_t*)0x600000000158 = 0x0;
    *(uint8_t*)0x600000000157 = 0x0;
    *(uint8_t*)0x600000000156 = 0x0;
    *(uint8_t*)0x600000000155 = 0x0;
    *(uint8_t*)0x600000000154 = 0x0;
    *(uint8_t*)0x600000000153 = 0x0;
    *(uint8_t*)0x600000000152 = 0x0;
    *(uint8_t*)0x600000000151 = 0x0;
    *(uint128_t*)0x600000000150 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x60000000014f = 0x0;
    *(uint8_t*)0x60000000014e = 0x0;
    *(uint8_t*)0x60000000014d = 0x0;
    *(uint8_t*)0x60000000014c = 0x0;
    *(uint8_t*)0x60000000014b = 0x0;
    *(uint8_t*)0x60000000014a = 0x0;
    *(uint8_t*)0x600000000149 = 0x0;
    *(uint8_t*)0x600000000148 = 0x0;
    *(uint8_t*)0x600000000147 = 0x0;
    *(uint8_t*)0x600000000146 = 0x0;
    *(uint8_t*)0x600000000145 = 0x0;
    *(uint8_t*)0x600000000144 = 0x0;
    *(uint8_t*)0x600000000143 = 0x0;
    *(uint8_t*)0x600000000142 = 0x0;
    *(uint8_t*)0x600000000141 = 0x0;
    *(uint128_t*)0x600000000140 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x60000000013f = 0x0;
    *(uint8_t*)0x60000000013e = 0x0;
    *(uint8_t*)0x60000000013d = 0x0;
    *(uint8_t*)0x60000000013c = 0x0;
    *(uint8_t*)0x60000000013b = 0x0;
    *(uint8_t*)0x60000000013a = 0x0;
    *(uint8_t*)0x600000000139 = 0x0;
    *(uint8_t*)0x600000000138 = 0x0;
    *(uint8_t*)0x600000000137 = 0x0;
    *(uint8_t*)0x600000000136 = 0x0;
    *(uint8_t*)0x600000000135 = 0x0;
    *(uint8_t*)0x600000000134 = 0x0;
    *(uint8_t*)0x600000000133 = 0x0;
    *(uint8_t*)0x600000000132 = 0x0;
    *(uint8_t*)0x600000000131 = 0x0;
    *(uint128_t*)0x600000000130 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x60000000012f = 0x0;
    *(uint8_t*)0x60000000012e = 0x0;
    *(uint8_t*)0x60000000012d = 0x0;
    *(uint8_t*)0x60000000012c = 0x0;
    *(uint8_t*)0x60000000012b = 0x0;
    *(uint8_t*)0x60000000012a = 0x0;
    *(uint8_t*)0x600000000129 = 0x0;
    *(uint8_t*)0x600000000128 = 0x0;
    *(uint8_t*)0x600000000127 = 0x0;
    *(uint8_t*)0x600000000126 = 0x0;
    *(uint8_t*)0x600000000125 = 0x0;
    *(uint8_t*)0x600000000124 = 0x0;
    *(uint8_t*)0x600000000123 = 0x0;
    *(uint8_t*)0x600000000122 = 0x0;
    *(uint8_t*)0x600000000121 = 0x0;
    *(uint128_t*)0x600000000120 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x60000000011f = 0x0;
    *(uint8_t*)0x60000000011e = 0x0;
    *(uint8_t*)0x60000000011d = 0x0;
    *(uint8_t*)0x60000000011c = 0x0;
    *(uint8_t*)0x60000000011b = 0x0;
    *(uint8_t*)0x60000000011a = 0x0;
    *(uint8_t*)0x600000000119 = 0x0;
    *(uint8_t*)0x600000000118 = 0x0;
    *(uint8_t*)0x600000000117 = 0x0;
    *(uint8_t*)0x600000000116 = 0x0;
    *(uint8_t*)0x600000000115 = 0x0;
    *(uint8_t*)0x600000000114 = 0x0;
    *(uint8_t*)0x600000000113 = 0x0;
    *(uint8_t*)0x600000000112 = 0x0;
    *(uint8_t*)0x600000000111 = 0x0;
    *(uint128_t*)0x600000000110 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x60000000010f = 0x0;
    *(uint8_t*)0x60000000010e = 0x0;
    *(uint8_t*)0x60000000010d = 0x0;
    *(uint8_t*)0x60000000010c = 0x0;
    *(uint8_t*)0x60000000010b = 0x0;
    *(uint8_t*)0x60000000010a = 0x0;
    *(uint8_t*)0x600000000109 = 0x0;
    *(uint8_t*)0x600000000108 = 0x0;
    *(uint8_t*)0x600000000107 = 0x0;
    *(uint8_t*)0x600000000106 = 0x0;
    *(uint8_t*)0x600000000105 = 0x0;
    *(uint8_t*)0x600000000104 = 0x0;
    *(uint8_t*)0x600000000103 = 0x0;
    *(uint8_t*)0x600000000102 = 0x0;
    *(uint8_t*)0x600000000101 = 0x0;
    *(uint128_t*)0x600000000100 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x6000000000ff = 0x0;
    *(uint8_t*)0x6000000000fe = 0x0;
    *(uint8_t*)0x6000000000fd = 0x0;
    *(uint8_t*)0x6000000000fc = 0x0;
    *(uint8_t*)0x6000000000fb = 0x0;
    *(uint8_t*)0x6000000000fa = 0x0;
    *(uint8_t*)0x6000000000f9 = 0x0;
    *(uint8_t*)0x6000000000f8 = 0x0;
    *(uint8_t*)0x6000000000f7 = 0x0;
    *(uint8_t*)0x6000000000f6 = 0x0;
    *(uint8_t*)0x6000000000f5 = 0x0;
    *(uint8_t*)0x6000000000f4 = 0x0;
    *(uint8_t*)0x6000000000f3 = 0x0;
    *(uint8_t*)0x6000000000f2 = 0x0;
    *(uint8_t*)0x6000000000f1 = 0x0;
    *(uint128_t*)0x6000000000f0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x6000000000ef = 0x0;
    *(uint8_t*)0x6000000000ee = 0x0;
    *(uint8_t*)0x6000000000ed = 0x0;
    *(uint8_t*)0x6000000000ec = 0x0;
    *(uint8_t*)0x6000000000eb = 0x0;
    *(uint8_t*)0x6000000000ea = 0x0;
    *(uint8_t*)0x6000000000e9 = 0x0;
    *(uint8_t*)0x6000000000e8 = 0x0;
    *(uint8_t*)0x6000000000e7 = 0x0;
    *(uint8_t*)0x6000000000e6 = 0x0;
    *(uint8_t*)0x6000000000e5 = 0x0;
    *(uint8_t*)0x6000000000e4 = 0x0;
    *(uint8_t*)0x6000000000e3 = 0x0;
    *(uint8_t*)0x6000000000e2 = 0x0;
    *(uint8_t*)0x6000000000e1 = 0x0;
    *(uint128_t*)0x6000000000e0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x6000000000df = 0x0;
    *(uint8_t*)0x6000000000de = 0x0;
    *(uint8_t*)0x6000000000dd = 0x0;
    *(uint8_t*)0x6000000000dc = 0x0;
    *(uint8_t*)0x6000000000db = 0x0;
    *(uint8_t*)0x6000000000da = 0x0;
    *(uint8_t*)0x6000000000d9 = 0x0;
    *(uint8_t*)0x6000000000d8 = 0x0;
    *(uint8_t*)0x6000000000d7 = 0x0;
    *(uint8_t*)0x6000000000d6 = 0x0;
    *(uint8_t*)0x6000000000d5 = 0x0;
    *(uint8_t*)0x6000000000d4 = 0x0;
    *(uint8_t*)0x6000000000d3 = 0x0;
    *(uint8_t*)0x6000000000d2 = 0x0;
    *(uint8_t*)0x6000000000d1 = 0x0;
    *(uint128_t*)0x6000000000d0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x6000000000cf = 0x0;
    *(uint8_t*)0x6000000000ce = 0x0;
    *(uint8_t*)0x6000000000cd = 0x0;
    *(uint8_t*)0x6000000000cc = 0x0;
    *(uint8_t*)0x6000000000cb = 0x0;
    *(uint8_t*)0x6000000000ca = 0x0;
    *(uint8_t*)0x6000000000c9 = 0x0;
    *(uint8_t*)0x6000000000c8 = 0x0;
    *(uint8_t*)0x6000000000c7 = 0x0;
    *(uint8_t*)0x6000000000c6 = 0x0;
    *(uint8_t*)0x6000000000c5 = 0x0;
    *(uint8_t*)0x6000000000c4 = 0x0;
    *(uint8_t*)0x6000000000c3 = 0x0;
    *(uint8_t*)0x6000000000c2 = 0x0;
    *(uint8_t*)0x6000000000c1 = 0x0;
    *(uint128_t*)0x6000000000c0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x6000000000bf = 0x0;
    *(uint8_t*)0x6000000000be = 0x0;
    *(uint8_t*)0x6000000000bd = 0x0;
    *(uint8_t*)0x6000000000bc = 0x0;
    *(uint8_t*)0x6000000000bb = 0x0;
    *(uint8_t*)0x6000000000ba = 0x0;
    *(uint8_t*)0x6000000000b9 = 0x0;
    *(uint8_t*)0x6000000000b8 = 0x0;
    *(uint8_t*)0x6000000000b7 = 0x0;
    *(uint8_t*)0x6000000000b6 = 0x0;
    *(uint8_t*)0x6000000000b5 = 0x0;
    *(uint8_t*)0x6000000000b4 = 0x0;
    *(uint8_t*)0x6000000000b3 = 0x0;
    *(uint8_t*)0x6000000000b2 = 0x0;
    *(uint8_t*)0x6000000000b1 = 0x0;
    *(uint128_t*)0x6000000000b0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x6000000000af = 0x0;
    *(uint8_t*)0x6000000000ae = 0x0;
    *(uint8_t*)0x6000000000ad = 0x0;
    *(uint8_t*)0x6000000000ac = 0x0;
    *(uint8_t*)0x6000000000ab = 0x0;
    *(uint8_t*)0x6000000000aa = 0x0;
    *(uint8_t*)0x6000000000a9 = 0x0;
    *(uint8_t*)0x6000000000a8 = 0x0;
    *(uint8_t*)0x6000000000a7 = 0x0;
    *(uint8_t*)0x6000000000a6 = 0x0;
    *(uint8_t*)0x6000000000a5 = 0x0;
    *(uint8_t*)0x6000000000a4 = 0x0;
    *(uint8_t*)0x6000000000a3 = 0x0;
    *(uint8_t*)0x6000000000a2 = 0x0;
    *(uint8_t*)0x6000000000a1 = 0x0;
    *(uint128_t*)0x6000000000a0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x60000000009f = 0x0;
    *(uint8_t*)0x60000000009e = 0x0;
    *(uint8_t*)0x60000000009d = 0x0;
    *(uint8_t*)0x60000000009c = 0x0;
    *(uint8_t*)0x60000000009b = 0x0;
    *(uint8_t*)0x60000000009a = 0x0;
    *(uint8_t*)0x600000000099 = 0x0;
    *(uint8_t*)0x600000000098 = 0x0;
    *(uint8_t*)0x600000000097 = 0x0;
    *(uint8_t*)0x600000000096 = 0x0;
    *(uint8_t*)0x600000000095 = 0x0;
    *(uint8_t*)0x600000000094 = 0x0;
    *(uint8_t*)0x600000000093 = 0x0;
    *(uint8_t*)0x600000000092 = 0x0;
    *(uint8_t*)0x600000000091 = 0x0;
    *(uint128_t*)0x600000000090 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x60000000008f = 0x0;
    *(uint8_t*)0x60000000008e = 0x0;
    *(uint8_t*)0x60000000008d = 0x0;
    *(uint8_t*)0x60000000008c = 0x0;
    *(uint8_t*)0x60000000008b = 0x0;
    *(uint8_t*)0x60000000008a = 0x0;
    *(uint8_t*)0x600000000089 = 0x0;
    *(uint8_t*)0x600000000088 = 0x0;
    *(uint8_t*)0x600000000087 = 0x0;
    *(uint8_t*)0x600000000086 = 0x0;
    *(uint8_t*)0x600000000085 = 0x0;
    *(uint8_t*)0x600000000084 = 0x0;
    *(uint8_t*)0x600000000083 = 0x0;
    *(uint8_t*)0x600000000082 = 0x0;
    *(uint8_t*)0x600000000081 = 0x0;
    *(uint128_t*)0x600000000080 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x60000000007f = 0x0;
    *(uint8_t*)0x60000000007e = 0x0;
    *(uint8_t*)0x60000000007d = 0x0;
    *(uint8_t*)0x60000000007c = 0x0;
    *(uint8_t*)0x60000000007b = 0x0;
    *(uint8_t*)0x60000000007a = 0x0;
    *(uint8_t*)0x600000000079 = 0x0;
    *(uint8_t*)0x600000000078 = 0x0;
    *(uint8_t*)0x600000000077 = 0x0;
    *(uint8_t*)0x600000000076 = 0x0;
    *(uint8_t*)0x600000000075 = 0x0;
    *(uint8_t*)0x600000000074 = 0x0;
    *(uint8_t*)0x600000000073 = 0x0;
    *(uint8_t*)0x600000000072 = 0x0;
    *(uint8_t*)0x600000000071 = 0x0;
    *(uint128_t*)0x600000000070 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x60000000006f = 0x0;
    *(uint8_t*)0x60000000006e = 0x0;
    *(uint8_t*)0x60000000006d = 0x0;
    *(uint8_t*)0x60000000006c = 0x0;
    *(uint8_t*)0x60000000006b = 0x0;
    *(uint8_t*)0x60000000006a = 0x0;
    *(uint8_t*)0x600000000069 = 0x0;
    *(uint8_t*)0x600000000068 = 0x0;
    *(uint8_t*)0x600000000067 = 0x0;
    *(uint8_t*)0x600000000066 = 0x0;
    *(uint8_t*)0x600000000065 = 0x0;
    *(uint8_t*)0x600000000064 = 0x0;
    *(uint8_t*)0x600000000063 = 0x0;
    *(uint8_t*)0x600000000062 = 0x0;
    *(uint8_t*)0x600000000061 = 0x0;
    *(uint128_t*)0x600000000060 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x60000000005f = 0x0;
    *(uint8_t*)0x60000000005e = 0x0;
    *(uint8_t*)0x60000000005d = 0x0;
    *(uint8_t*)0x60000000005c = 0x0;
    *(uint8_t*)0x60000000005b = 0x0;
    *(uint8_t*)0x60000000005a = 0x0;
    *(uint8_t*)0x600000000059 = 0x0;
    *(uint8_t*)0x600000000058 = 0x0;
    *(uint8_t*)0x600000000057 = 0x0;
    *(uint8_t*)0x600000000056 = 0x0;
    *(uint8_t*)0x600000000055 = 0x0;
    *(uint8_t*)0x600000000054 = 0x0;
    *(uint8_t*)0x600000000053 = 0x0;
    *(uint8_t*)0x600000000052 = 0x0;
    *(uint8_t*)0x600000000051 = 0x0;
    *(uint128_t*)0x600000000050 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x60000000004f = 0x0;
    *(uint8_t*)0x60000000004e = 0x0;
    *(uint8_t*)0x60000000004d = 0x0;
    *(uint8_t*)0x60000000004c = 0x0;
    *(uint8_t*)0x60000000004b = 0x0;
    *(uint8_t*)0x60000000004a = 0x0;
    *(uint8_t*)0x600000000049 = 0x0;
    *(uint8_t*)0x600000000048 = 0x0;
    *(uint8_t*)0x600000000047 = 0x0;
    *(uint8_t*)0x600000000046 = 0x0;
    *(uint8_t*)0x600000000045 = 0x0;
    *(uint8_t*)0x600000000044 = 0x0;
    *(uint8_t*)0x600000000043 = 0x0;
    *(uint8_t*)0x600000000042 = 0x0;
    *(uint8_t*)0x600000000041 = 0x0;
    *(uint128_t*)0x600000000040 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x60000000003f = 0x0;
    *(uint8_t*)0x60000000003e = 0x0;
    *(uint8_t*)0x60000000003d = 0x0;
    *(uint8_t*)0x60000000003c = 0x0;
    *(uint8_t*)0x60000000003b = 0x0;
    *(uint8_t*)0x60000000003a = 0x0;
    *(uint8_t*)0x600000000039 = 0x0;
    *(uint8_t*)0x600000000038 = 0x0;
    *(uint8_t*)0x600000000037 = 0x0;
    *(uint8_t*)0x600000000036 = 0x0;
    *(uint8_t*)0x600000000035 = 0x0;
    *(uint8_t*)0x600000000034 = 0x0;
    *(uint8_t*)0x600000000033 = 0x0;
    *(uint8_t*)0x600000000032 = 0x0;
    *(uint8_t*)0x600000000031 = 0x0;
    *(uint128_t*)0x600000000030 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x60000000002f = 0x0;
    *(uint8_t*)0x60000000002e = 0x0;
    *(uint8_t*)0x60000000002d = 0x0;
    *(uint8_t*)0x60000000002c = 0x0;
    *(uint8_t*)0x60000000002b = 0x0;
    *(uint8_t*)0x60000000002a = 0x0;
    *(uint8_t*)0x600000000029 = 0x0;
    *(uint8_t*)0x600000000028 = 0x0;
    *(uint8_t*)0x600000000027 = 0x0;
    *(uint8_t*)0x600000000026 = 0x0;
    *(uint8_t*)0x600000000025 = 0x0;
    *(uint8_t*)0x600000000024 = 0x0;
    *(uint8_t*)0x600000000023 = 0x0;
    *(uint8_t*)0x600000000022 = 0x0;
    *(uint8_t*)0x600000000021 = 0x0;
    *(uint128_t*)0x600000000020 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x60000000001f = 0x0;
    *(uint8_t*)0x60000000001e = 0x0;
    *(uint8_t*)0x60000000001d = 0x0;
    *(uint8_t*)0x60000000001c = 0x0;
    *(uint8_t*)0x60000000001b = 0x0;
    *(uint8_t*)0x60000000001a = 0x0;
    *(uint8_t*)0x600000000019 = 0x0;
    *(uint8_t*)0x600000000018 = 0x0;
    *(uint8_t*)0x600000000017 = 0x0;
    *(uint8_t*)0x600000000016 = 0x0;
    *(uint8_t*)0x600000000015 = 0x0;
    *(uint8_t*)0x600000000014 = 0x0;
    *(uint8_t*)0x600000000013 = 0x0;
    *(uint8_t*)0x600000000012 = 0x0;
    *(uint8_t*)0x600000000011 = 0x0;
    *(uint128_t*)0x600000000010 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x60000000000f = 0x0;
    *(uint8_t*)0x60000000000e = 0x0;
    *(uint8_t*)0x60000000000d = 0x0;
    *(uint8_t*)0x60000000000c = 0x0;
    *(uint8_t*)0x60000000000b = 0x0;
    *(uint8_t*)0x60000000000a = 0x0;
    *(uint8_t*)0x600000000009 = 0x0;
    *(uint8_t*)0x600000000008 = 0x0;
    *(uint8_t*)0x600000000007 = 0x0;
    *(uint8_t*)0x600000000006 = 0x0;
    *(uint8_t*)0x600000000005 = 0x0;
    *(uint8_t*)0x600000000004 = 0x0;
    *(uint8_t*)0x600000000003 = 0x0;
    *(uint8_t*)0x600000000002 = 0x0;
    *(uint8_t*)0x600000000001 = 0x0;
    *(uint128_t*)0x600000000000 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x5fffffffffff = 0x0;
    *(uint8_t*)0x5ffffffffffe = 0x0;
    *(uint8_t*)0x5ffffffffffd = 0x0;
    *(uint8_t*)0x5ffffffffffc = 0x0;
    *(uint8_t*)0x5ffffffffffb = 0x0;
    *(uint8_t*)0x5ffffffffffa = 0x0;
    *(uint8_t*)0x5ffffffffff9 = 0x0;
    *(uint8_t*)0x5ffffffffff8 = 0x0;
    *(uint8_t*)0x5ffffffffff7 = 0x0;
    *(uint8_t*)0x5ffffffffff6 = 0x0;
    *(uint8_t*)0x5ffffffffff5 = 0x0;
    *(uint8_t*)0x5ffffffffff4 = 0x0;
    *(uint8_t*)0x5ffffffffff3 = 0x0;
    *(uint8_t*)0x5ffffffffff2 = 0x0;
    *(uint8_t*)0x5ffffffffff1 = 0x0;
    *(uint128_t*)0x5ffffffffff0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x5fffffffffef = 0x0;
    *(uint8_t*)0x5fffffffffee = 0x0;
    *(uint8_t*)0x5fffffffffed = 0x0;
    *(uint8_t*)0x5fffffffffec = 0x0;
    *(uint8_t*)0x5fffffffffeb = 0x0;
    *(uint8_t*)0x5fffffffffea = 0x0;
    *(uint8_t*)0x5fffffffffe9 = 0x0;
    *(uint8_t*)0x5fffffffffe8 = 0x0;
    *(uint8_t*)0x5fffffffffe7 = 0x0;
    *(uint8_t*)0x5fffffffffe6 = 0x0;
    *(uint8_t*)0x5fffffffffe5 = 0x0;
    *(uint8_t*)0x5fffffffffe4 = 0x0;
    *(uint8_t*)0x5fffffffffe3 = 0x0;
    *(uint8_t*)0x5fffffffffe2 = 0x0;
    *(uint8_t*)0x5fffffffffe1 = 0x0;
    *(uint128_t*)0x5fffffffffe0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x5fffffffffdf = 0x0;
    *(uint8_t*)0x5fffffffffde = 0x0;
    *(uint8_t*)0x5fffffffffdd = 0x0;
    *(uint8_t*)0x5fffffffffdc = 0x0;
    *(uint8_t*)0x5fffffffffdb = 0x0;
    *(uint8_t*)0x5fffffffffda = 0x0;
    *(uint8_t*)0x5fffffffffd9 = 0x0;
    *(uint8_t*)0x5fffffffffd8 = 0x0;
    *(uint8_t*)0x5fffffffffd7 = 0x0;
    *(uint8_t*)0x5fffffffffd6 = 0x0;
    *(uint8_t*)0x5fffffffffd5 = 0x0;
    *(uint8_t*)0x5fffffffffd4 = 0x0;
    *(uint8_t*)0x5fffffffffd3 = 0x0;
    *(uint8_t*)0x5fffffffffd2 = 0x0;
    *(uint8_t*)0x5fffffffffd1 = 0x0;
    *(uint128_t*)0x5fffffffffd0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x5fffffffffcf = 0x0;
    *(uint8_t*)0x5fffffffffce = 0x0;
    *(uint8_t*)0x5fffffffffcd = 0x0;
    *(uint8_t*)0x5fffffffffcc = 0x0;
    *(uint8_t*)0x5fffffffffcb = 0x0;
    *(uint8_t*)0x5fffffffffca = 0x0;
    *(uint8_t*)0x5fffffffffc9 = 0x0;
    *(uint8_t*)0x5fffffffffc8 = 0x0;
    *(uint8_t*)0x5fffffffffc7 = 0x0;
    *(uint8_t*)0x5fffffffffc6 = 0x0;
    *(uint8_t*)0x5fffffffffc5 = 0x0;
    *(uint8_t*)0x5fffffffffc4 = 0x0;
    *(uint8_t*)0x5fffffffffc3 = 0x0;
    *(uint8_t*)0x5fffffffffc2 = 0x0;
    *(uint8_t*)0x5fffffffffc1 = 0x0;
    *(uint128_t*)0x5fffffffffc0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x5fffffffffbf = 0x0;
    *(uint8_t*)0x5fffffffffbe = 0x0;
    *(uint8_t*)0x5fffffffffbd = 0x0;
    *(uint8_t*)0x5fffffffffbc = 0x0;
    *(uint8_t*)0x5fffffffffbb = 0x0;
    *(uint8_t*)0x5fffffffffba = 0x0;
    *(uint8_t*)0x5fffffffffb9 = 0x0;
    *(uint8_t*)0x5fffffffffb8 = 0x0;
    *(uint8_t*)0x5fffffffffb7 = 0x0;
    *(uint8_t*)0x5fffffffffb6 = 0x0;
    *(uint8_t*)0x5fffffffffb5 = 0x0;
    *(uint8_t*)0x5fffffffffb4 = 0x0;
    *(uint8_t*)0x5fffffffffb3 = 0x0;
    *(uint8_t*)0x5fffffffffb2 = 0x0;
    *(uint8_t*)0x5fffffffffb1 = 0x0;
    *(uint128_t*)0x5fffffffffb0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x5fffffffffaf = 0x0;
    *(uint8_t*)0x5fffffffffae = 0x0;
    *(uint8_t*)0x5fffffffffad = 0x0;
    *(uint8_t*)0x5fffffffffac = 0x0;
    *(uint8_t*)0x5fffffffffab = 0x0;
    *(uint8_t*)0x5fffffffffaa = 0x0;
    *(uint8_t*)0x5fffffffffa9 = 0x0;
    *(uint8_t*)0x5fffffffffa8 = 0x0;
    *(uint8_t*)0x5fffffffffa7 = 0x0;
    *(uint8_t*)0x5fffffffffa6 = 0x0;
    *(uint8_t*)0x5fffffffffa5 = 0x0;
    *(uint8_t*)0x5fffffffffa4 = 0x0;
    *(uint8_t*)0x5fffffffffa3 = 0x0;
    *(uint8_t*)0x5fffffffffa2 = 0x0;
    *(uint8_t*)0x5fffffffffa1 = 0x0;
    *(uint128_t*)0x5fffffffffa0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x5fffffffff9f = 0x0;
    *(uint8_t*)0x5fffffffff9e = 0x0;
    *(uint8_t*)0x5fffffffff9d = 0x0;
    *(uint8_t*)0x5fffffffff9c = 0x0;
    *(uint8_t*)0x5fffffffff9b = 0x0;
    *(uint8_t*)0x5fffffffff9a = 0x0;
    *(uint8_t*)0x5fffffffff99 = 0x0;
    *(uint8_t*)0x5fffffffff98 = 0x0;
    *(uint8_t*)0x5fffffffff97 = 0x0;
    *(uint8_t*)0x5fffffffff96 = 0x0;
    *(uint8_t*)0x5fffffffff95 = 0x0;
    *(uint8_t*)0x5fffffffff94 = 0x0;
    *(uint8_t*)0x5fffffffff93 = 0x0;
    *(uint8_t*)0x5fffffffff92 = 0x0;
    *(uint8_t*)0x5fffffffff91 = 0x0;
    *(uint128_t*)0x5fffffffff90 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x5fffffffff8f = 0x0;
    *(uint8_t*)0x5fffffffff8e = 0x0;
    *(uint8_t*)0x5fffffffff8d = 0x0;
    *(uint8_t*)0x5fffffffff8c = 0x0;
    *(uint8_t*)0x5fffffffff8b = 0x0;
    *(uint8_t*)0x5fffffffff8a = 0x0;
    *(uint8_t*)0x5fffffffff89 = 0x0;
    *(uint8_t*)0x5fffffffff88 = 0x0;
    *(uint8_t*)0x5fffffffff87 = 0x0;
    *(uint8_t*)0x5fffffffff86 = 0x0;
    *(uint8_t*)0x5fffffffff85 = 0x0;
    *(uint8_t*)0x5fffffffff84 = 0x0;
    *(uint8_t*)0x5fffffffff83 = 0x0;
    *(uint8_t*)0x5fffffffff82 = 0x0;
    *(uint8_t*)0x5fffffffff81 = 0x0;
    *(uint128_t*)0x5fffffffff80 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x5fffffffff7f = 0x0;
    *(uint8_t*)0x5fffffffff7e = 0x0;
    *(uint8_t*)0x5fffffffff7d = 0x0;
    *(uint8_t*)0x5fffffffff7c = 0x0;
    *(uint8_t*)0x5fffffffff7b = 0x0;
    *(uint8_t*)0x5fffffffff7a = 0x0;
    *(uint8_t*)0x5fffffffff79 = 0x0;
    *(uint8_t*)0x5fffffffff78 = 0x0;
    *(uint8_t*)0x5fffffffff77 = 0x0;
    *(uint8_t*)0x5fffffffff76 = 0x0;
    *(uint8_t*)0x5fffffffff75 = 0x0;
    *(uint8_t*)0x5fffffffff74 = 0x0;
    *(uint8_t*)0x5fffffffff73 = 0x0;
    *(uint8_t*)0x5fffffffff72 = 0x0;
    *(uint8_t*)0x5fffffffff71 = 0x0;
    *(uint128_t*)0x5fffffffff70 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x5fffffffff6f = 0x0;
    *(uint8_t*)0x5fffffffff6e = 0x0;
    *(uint8_t*)0x5fffffffff6d = 0x0;
    *(uint8_t*)0x5fffffffff6c = 0x0;
    *(uint8_t*)0x5fffffffff6b = 0x0;
    *(uint8_t*)0x5fffffffff6a = 0x0;
    *(uint8_t*)0x5fffffffff69 = 0x0;
    *(uint8_t*)0x5fffffffff68 = 0x0;
    *(uint8_t*)0x5fffffffff67 = 0x0;
    *(uint8_t*)0x5fffffffff66 = 0x0;
    *(uint8_t*)0x5fffffffff65 = 0x0;
    *(uint8_t*)0x5fffffffff64 = 0x0;
    *(uint8_t*)0x5fffffffff63 = 0x0;
    *(uint8_t*)0x5fffffffff62 = 0x0;
    *(uint8_t*)0x5fffffffff61 = 0x0;
    *(uint128_t*)0x5fffffffff60 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x5fffffffff5f = 0x0;
    *(uint8_t*)0x5fffffffff5e = 0x0;
    *(uint8_t*)0x5fffffffff5d = 0x0;
    *(uint8_t*)0x5fffffffff5c = 0x0;
    *(uint8_t*)0x5fffffffff5b = 0x0;
    *(uint8_t*)0x5fffffffff5a = 0x0;
    *(uint8_t*)0x5fffffffff59 = 0x0;
    *(uint8_t*)0x5fffffffff58 = 0x0;
    *(uint8_t*)0x5fffffffff57 = 0x0;
    *(uint8_t*)0x5fffffffff56 = 0x0;
    *(uint8_t*)0x5fffffffff55 = 0x0;
    *(uint8_t*)0x5fffffffff54 = 0x0;
    *(uint8_t*)0x5fffffffff53 = 0x0;
    *(uint8_t*)0x5fffffffff52 = 0x0;
    *(uint8_t*)0x5fffffffff51 = 0x0;
    *(uint128_t*)0x5fffffffff50 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x5fffffffff4f = 0x0;
    *(uint8_t*)0x5fffffffff4e = 0x0;
    *(uint8_t*)0x5fffffffff4d = 0x0;
    *(uint8_t*)0x5fffffffff4c = 0x0;
    *(uint8_t*)0x5fffffffff4b = 0x0;
    *(uint8_t*)0x5fffffffff4a = 0x0;
    *(uint8_t*)0x5fffffffff49 = 0x0;
    *(uint8_t*)0x5fffffffff48 = 0x0;
    *(uint8_t*)0x5fffffffff47 = 0x0;
    *(uint8_t*)0x5fffffffff46 = 0x0;
    *(uint8_t*)0x5fffffffff45 = 0x0;
    *(uint8_t*)0x5fffffffff44 = 0x0;
    *(uint8_t*)0x5fffffffff43 = 0x0;
    *(uint8_t*)0x5fffffffff42 = 0x0;
    *(uint8_t*)0x5fffffffff41 = 0x0;
    *(uint128_t*)0x5fffffffff40 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x5fffffffff3f = 0x0;
    *(uint8_t*)0x5fffffffff3e = 0x0;
    *(uint8_t*)0x5fffffffff3d = 0x0;
    *(uint8_t*)0x5fffffffff3c = 0x0;
    *(uint8_t*)0x5fffffffff3b = 0x0;
    *(uint8_t*)0x5fffffffff3a = 0x0;
    *(uint8_t*)0x5fffffffff39 = 0x0;
    *(uint8_t*)0x5fffffffff38 = 0x0;
    *(uint8_t*)0x5fffffffff37 = 0x0;
    *(uint8_t*)0x5fffffffff36 = 0x0;
    *(uint8_t*)0x5fffffffff35 = 0x0;
    *(uint8_t*)0x5fffffffff34 = 0x0;
    *(uint8_t*)0x5fffffffff33 = 0x0;
    *(uint8_t*)0x5fffffffff32 = 0x0;
    *(uint8_t*)0x5fffffffff31 = 0x0;
    *(uint128_t*)0x5fffffffff30 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x5fffffffff2f = 0x0;
    *(uint8_t*)0x5fffffffff2e = 0x0;
    *(uint8_t*)0x5fffffffff2d = 0x0;
    *(uint8_t*)0x5fffffffff2c = 0x0;
    *(uint8_t*)0x5fffffffff2b = 0x0;
    *(uint8_t*)0x5fffffffff2a = 0x0;
    *(uint8_t*)0x5fffffffff29 = 0x0;
    *(uint8_t*)0x5fffffffff28 = 0x0;
    *(uint8_t*)0x5fffffffff27 = 0x0;
    *(uint8_t*)0x5fffffffff26 = 0x0;
    *(uint8_t*)0x5fffffffff25 = 0x0;
    *(uint8_t*)0x5fffffffff24 = 0x0;
    *(uint8_t*)0x5fffffffff23 = 0x0;
    *(uint8_t*)0x5fffffffff22 = 0x0;
    *(uint8_t*)0x5fffffffff21 = 0x0;
    *(uint128_t*)0x5fffffffff20 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x5fffffffff1f = 0x0;
    *(uint8_t*)0x5fffffffff1e = 0x0;
    *(uint8_t*)0x5fffffffff1d = 0x0;
    *(uint8_t*)0x5fffffffff1c = 0x0;
    *(uint8_t*)0x5fffffffff1b = 0x0;
    *(uint8_t*)0x5fffffffff1a = 0x0;
    *(uint8_t*)0x5fffffffff19 = 0x0;
    *(uint8_t*)0x5fffffffff18 = 0x0;
    *(uint8_t*)0x5fffffffff17 = 0x0;
    *(uint8_t*)0x5fffffffff16 = 0x0;
    *(uint8_t*)0x5fffffffff15 = 0x0;
    *(uint8_t*)0x5fffffffff14 = 0x0;
    *(uint8_t*)0x5fffffffff13 = 0x0;
    *(uint8_t*)0x5fffffffff12 = 0x0;
    *(uint8_t*)0x5fffffffff11 = 0x0;
    *(uint128_t*)0x5fffffffff10 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x5fffffffff0f = 0x0;
    *(uint8_t*)0x5fffffffff0e = 0x0;
    *(uint8_t*)0x5fffffffff0d = 0x0;
    *(uint8_t*)0x5fffffffff0c = 0x0;
    *(uint8_t*)0x5fffffffff0b = 0x0;
    *(uint8_t*)0x5fffffffff0a = 0x0;
    *(uint8_t*)0x5fffffffff09 = 0x0;
    *(uint8_t*)0x5fffffffff08 = 0x0;
    *(uint8_t*)0x5fffffffff07 = 0x0;
    *(uint8_t*)0x5fffffffff06 = 0x0;
    *(uint8_t*)0x5fffffffff05 = 0x0;
    *(uint8_t*)0x5fffffffff04 = 0x0;
    *(uint8_t*)0x5fffffffff03 = 0x0;
    *(uint8_t*)0x5fffffffff02 = 0x0;
    *(uint8_t*)0x5fffffffff01 = 0x0;
    *(uint128_t*)0x5fffffffff00 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x5ffffffffeff = 0x0;
    *(uint8_t*)0x5ffffffffefe = 0x0;
    *(uint8_t*)0x5ffffffffefd = 0x0;
    *(uint8_t*)0x5ffffffffefc = 0x0;
    *(uint8_t*)0x5ffffffffefb = 0x0;
    *(uint8_t*)0x5ffffffffefa = 0x0;
    *(uint8_t*)0x5ffffffffef9 = 0x0;
    *(uint8_t*)0x5ffffffffef8 = 0x0;
    *(uint8_t*)0x5ffffffffef7 = 0x0;
    *(uint8_t*)0x5ffffffffef6 = 0x0;
    *(uint8_t*)0x5ffffffffef5 = 0x0;
    *(uint8_t*)0x5ffffffffef4 = 0x0;
    *(uint8_t*)0x5ffffffffef3 = 0x0;
    *(uint8_t*)0x5ffffffffef2 = 0x0;
    *(uint8_t*)0x5ffffffffef1 = 0x0;
    *(uint128_t*)0x5ffffffffef0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x5ffffffffeef = 0x0;
    *(uint8_t*)0x5ffffffffeee = 0x0;
    *(uint8_t*)0x5ffffffffeed = 0x0;
    *(uint8_t*)0x5ffffffffeec = 0x0;
    *(uint8_t*)0x5ffffffffeeb = 0x0;
    *(uint8_t*)0x5ffffffffeea = 0x0;
    *(uint8_t*)0x5ffffffffee9 = 0x0;
    *(uint8_t*)0x5ffffffffee8 = 0x0;
    *(uint8_t*)0x5ffffffffee7 = 0x0;
    *(uint8_t*)0x5ffffffffee6 = 0x0;
    *(uint8_t*)0x5ffffffffee5 = 0x0;
    *(uint8_t*)0x5ffffffffee4 = 0x0;
    *(uint8_t*)0x5ffffffffee3 = 0x0;
    *(uint8_t*)0x5ffffffffee2 = 0x0;
    *(uint8_t*)0x5ffffffffee1 = 0x0;
    *(uint128_t*)0x5ffffffffee0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x5ffffffffedf = 0x0;
    *(uint8_t*)0x5ffffffffede = 0x0;
    *(uint8_t*)0x5ffffffffedd = 0x0;
    *(uint8_t*)0x5ffffffffedc = 0x0;
    *(uint8_t*)0x5ffffffffedb = 0x0;
    *(uint8_t*)0x5ffffffffeda = 0x0;
    *(uint8_t*)0x5ffffffffed9 = 0x0;
    *(uint8_t*)0x5ffffffffed8 = 0x0;
    *(uint8_t*)0x5ffffffffed7 = 0x0;
    *(uint8_t*)0x5ffffffffed6 = 0x0;
    *(uint8_t*)0x5ffffffffed5 = 0x0;
    *(uint8_t*)0x5ffffffffed4 = 0x0;
    *(uint8_t*)0x5ffffffffed3 = 0x0;
    *(uint8_t*)0x5ffffffffed2 = 0x0;
    *(uint8_t*)0x5ffffffffed1 = 0x0;
    *(uint128_t*)0x5ffffffffed0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x5ffffffffecf = 0x0;
    *(uint8_t*)0x5ffffffffece = 0x0;
    *(uint8_t*)0x5ffffffffecd = 0x0;
    *(uint8_t*)0x5ffffffffecc = 0x0;
    *(uint8_t*)0x5ffffffffecb = 0x0;
    *(uint8_t*)0x5ffffffffeca = 0x0;
    *(uint8_t*)0x5ffffffffec9 = 0x0;
    *(uint8_t*)0x5ffffffffec8 = 0x0;
    *(uint8_t*)0x5ffffffffec7 = 0x0;
    *(uint8_t*)0x5ffffffffec6 = 0x0;
    *(uint8_t*)0x5ffffffffec5 = 0x0;
    *(uint8_t*)0x5ffffffffec4 = 0x0;
    *(uint8_t*)0x5ffffffffec3 = 0x0;
    *(uint8_t*)0x5ffffffffec2 = 0x0;
    *(uint8_t*)0x5ffffffffec1 = 0x0;
    *(uint128_t*)0x5ffffffffec0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x5ffffffffebf = 0x0;
    *(uint8_t*)0x5ffffffffebe = 0x0;
    *(uint8_t*)0x5ffffffffebd = 0x0;
    *(uint8_t*)0x5ffffffffebc = 0x0;
    *(uint8_t*)0x5ffffffffebb = 0x0;
    *(uint8_t*)0x5ffffffffeba = 0x0;
    *(uint8_t*)0x5ffffffffeb9 = 0x0;
    *(uint8_t*)0x5ffffffffeb8 = 0x0;
    *(uint8_t*)0x5ffffffffeb7 = 0x0;
    *(uint8_t*)0x5ffffffffeb6 = 0x0;
    *(uint8_t*)0x5ffffffffeb5 = 0x0;
    *(uint8_t*)0x5ffffffffeb4 = 0x0;
    *(uint8_t*)0x5ffffffffeb3 = 0x0;
    *(uint8_t*)0x5ffffffffeb2 = 0x0;
    *(uint8_t*)0x5ffffffffeb1 = 0x0;
    *(uint128_t*)0x5ffffffffeb0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x5ffffffffeaf = 0x0;
    *(uint8_t*)0x5ffffffffeae = 0x0;
    *(uint8_t*)0x5ffffffffead = 0x0;
    *(uint8_t*)0x5ffffffffeac = 0x0;
    *(uint8_t*)0x5ffffffffeab = 0x0;
    *(uint8_t*)0x5ffffffffeaa = 0x0;
    *(uint8_t*)0x5ffffffffea9 = 0x0;
    *(uint8_t*)0x5ffffffffea8 = 0x0;
    *(uint8_t*)0x5ffffffffea7 = 0x0;
    *(uint8_t*)0x5ffffffffea6 = 0x0;
    *(uint8_t*)0x5ffffffffea5 = 0x0;
    *(uint8_t*)0x5ffffffffea4 = 0x0;
    *(uint8_t*)0x5ffffffffea3 = 0x0;
    *(uint8_t*)0x5ffffffffea2 = 0x0;
    *(uint8_t*)0x5ffffffffea1 = 0x0;
    *(uint128_t*)0x5ffffffffea0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x5ffffffffe9f = 0x0;
    *(uint8_t*)0x5ffffffffe9e = 0x0;
    *(uint8_t*)0x5ffffffffe9d = 0x0;
    *(uint8_t*)0x5ffffffffe9c = 0x0;
    *(uint8_t*)0x5ffffffffe9b = 0x0;
    *(uint8_t*)0x5ffffffffe9a = 0x0;
    *(uint8_t*)0x5ffffffffe99 = 0x0;
    *(uint8_t*)0x5ffffffffe98 = 0x0;
    *(uint8_t*)0x5ffffffffe97 = 0x0;
    *(uint8_t*)0x5ffffffffe96 = 0x0;
    *(uint8_t*)0x5ffffffffe95 = 0x0;
    *(uint8_t*)0x5ffffffffe94 = 0x0;
    *(uint8_t*)0x5ffffffffe93 = 0x0;
    *(uint8_t*)0x5ffffffffe92 = 0x0;
    *(uint8_t*)0x5ffffffffe91 = 0x0;
    *(uint128_t*)0x5ffffffffe90 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x5ffffffffe8f = 0x0;
    *(uint8_t*)0x5ffffffffe8e = 0x0;
    *(uint8_t*)0x5ffffffffe8d = 0x0;
    *(uint8_t*)0x5ffffffffe8c = 0x0;
    *(uint8_t*)0x5ffffffffe8b = 0x0;
    *(uint8_t*)0x5ffffffffe8a = 0x0;
    *(uint8_t*)0x5ffffffffe89 = 0x0;
    *(uint8_t*)0x5ffffffffe88 = 0x0;
    *(uint8_t*)0x5ffffffffe87 = 0x0;
    *(uint8_t*)0x5ffffffffe86 = 0x0;
    *(uint8_t*)0x5ffffffffe85 = 0x0;
    *(uint8_t*)0x5ffffffffe84 = 0x0;
    *(uint8_t*)0x5ffffffffe83 = 0x0;
    *(uint8_t*)0x5ffffffffe82 = 0x0;
    *(uint8_t*)0x5ffffffffe81 = 0x0;
    *(uint128_t*)0x5ffffffffe80 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x5ffffffffe7f = 0x0;
    *(uint8_t*)0x5ffffffffe7e = 0x0;
    *(uint8_t*)0x5ffffffffe7d = 0x0;
    *(uint8_t*)0x5ffffffffe7c = 0x0;
    *(uint8_t*)0x5ffffffffe7b = 0x0;
    *(uint8_t*)0x5ffffffffe7a = 0x0;
    *(uint8_t*)0x5ffffffffe79 = 0x0;
    *(uint8_t*)0x5ffffffffe78 = 0x0;
    *(uint8_t*)0x5ffffffffe77 = 0x0;
    *(uint8_t*)0x5ffffffffe76 = 0x0;
    *(uint8_t*)0x5ffffffffe75 = 0x0;
    *(uint8_t*)0x5ffffffffe74 = 0x0;
    *(uint8_t*)0x5ffffffffe73 = 0x0;
    *(uint8_t*)0x5ffffffffe72 = 0x0;
    *(uint8_t*)0x5ffffffffe71 = 0x0;
    *(uint128_t*)0x5ffffffffe70 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x5ffffffffe6f = 0x0;
    *(uint8_t*)0x5ffffffffe6e = 0x0;
    *(uint8_t*)0x5ffffffffe6d = 0x0;
    *(uint8_t*)0x5ffffffffe6c = 0x0;
    *(uint8_t*)0x5ffffffffe6b = 0x0;
    *(uint8_t*)0x5ffffffffe6a = 0x0;
    *(uint8_t*)0x5ffffffffe69 = 0x0;
    *(uint8_t*)0x5ffffffffe68 = 0x0;
    *(uint8_t*)0x5ffffffffe67 = 0x0;
    *(uint8_t*)0x5ffffffffe66 = 0x0;
    *(uint8_t*)0x5ffffffffe65 = 0x0;
    *(uint8_t*)0x5ffffffffe64 = 0x0;
    *(uint8_t*)0x5ffffffffe63 = 0x0;
    *(uint8_t*)0x5ffffffffe62 = 0x0;
    *(uint8_t*)0x5ffffffffe61 = 0x0;
    *(uint128_t*)0x5ffffffffe60 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x5ffffffffe5f = 0x0;
    *(uint8_t*)0x5ffffffffe5e = 0x0;
    *(uint8_t*)0x5ffffffffe5d = 0x0;
    *(uint8_t*)0x5ffffffffe5c = 0x0;
    *(uint8_t*)0x5ffffffffe5b = 0x0;
    *(uint8_t*)0x5ffffffffe5a = 0x0;
    *(uint8_t*)0x5ffffffffe59 = 0x0;
    *(uint8_t*)0x5ffffffffe58 = 0x0;
    *(uint8_t*)0x5ffffffffe57 = 0x0;
    *(uint8_t*)0x5ffffffffe56 = 0x0;
    *(uint8_t*)0x5ffffffffe55 = 0x0;
    *(uint8_t*)0x5ffffffffe54 = 0x0;
    *(uint8_t*)0x5ffffffffe53 = 0x0;
    *(uint8_t*)0x5ffffffffe52 = 0x0;
    *(uint8_t*)0x5ffffffffe51 = 0x0;
    *(uint128_t*)0x5ffffffffe50 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x5ffffffffe4f = 0x0;
    *(uint8_t*)0x5ffffffffe4e = 0x0;
    *(uint8_t*)0x5ffffffffe4d = 0x0;
    *(uint8_t*)0x5ffffffffe4c = 0x0;
    *(uint8_t*)0x5ffffffffe4b = 0x0;
    *(uint8_t*)0x5ffffffffe4a = 0x0;
    *(uint8_t*)0x5ffffffffe49 = 0x0;
    *(uint8_t*)0x5ffffffffe48 = 0x0;
    *(uint8_t*)0x5ffffffffe47 = 0x0;
    *(uint8_t*)0x5ffffffffe46 = 0x0;
    *(uint8_t*)0x5ffffffffe45 = 0x0;
    *(uint8_t*)0x5ffffffffe44 = 0x0;
    *(uint8_t*)0x5ffffffffe43 = 0x0;
    *(uint8_t*)0x5ffffffffe42 = 0x0;
    *(uint8_t*)0x5ffffffffe41 = 0x0;
    *(uint128_t*)0x5ffffffffe40 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x5ffffffffe3f = 0x0;
    *(uint8_t*)0x5ffffffffe3e = 0x0;
    *(uint8_t*)0x5ffffffffe3d = 0x0;
    *(uint8_t*)0x5ffffffffe3c = 0x0;
    *(uint8_t*)0x5ffffffffe3b = 0x0;
    *(uint8_t*)0x5ffffffffe3a = 0x0;
    *(uint8_t*)0x5ffffffffe39 = 0x0;
    *(uint8_t*)0x5ffffffffe38 = 0x0;
    *(uint8_t*)0x5ffffffffe37 = 0x0;
    *(uint8_t*)0x5ffffffffe36 = 0x0;
    *(uint8_t*)0x5ffffffffe35 = 0x0;
    *(uint8_t*)0x5ffffffffe34 = 0x0;
    *(uint8_t*)0x5ffffffffe33 = 0x0;
    *(uint8_t*)0x5ffffffffe32 = 0x0;
    *(uint8_t*)0x5ffffffffe31 = 0x0;
    *(uint128_t*)0x5ffffffffe30 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x5ffffffffe2f = 0x0;
    *(uint8_t*)0x5ffffffffe2e = 0x0;
    *(uint8_t*)0x5ffffffffe2d = 0x0;
    *(uint8_t*)0x5ffffffffe2c = 0x0;
    *(uint8_t*)0x5ffffffffe2b = 0x0;
    *(uint8_t*)0x5ffffffffe2a = 0x0;
    *(uint8_t*)0x5ffffffffe29 = 0x0;
    *(uint8_t*)0x5ffffffffe28 = 0x0;
    *(uint8_t*)0x5ffffffffe27 = 0x0;
    *(uint8_t*)0x5ffffffffe26 = 0x0;
    *(uint8_t*)0x5ffffffffe25 = 0x0;
    *(uint8_t*)0x5ffffffffe24 = 0x0;
    *(uint8_t*)0x5ffffffffe23 = 0x0;
    *(uint8_t*)0x5ffffffffe22 = 0x0;
    *(uint8_t*)0x5ffffffffe21 = 0x0;
    *(uint128_t*)0x5ffffffffe20 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x5ffffffffe1f = 0x0;
    *(uint8_t*)0x5ffffffffe1e = 0x0;
    *(uint8_t*)0x5ffffffffe1d = 0x0;
    *(uint8_t*)0x5ffffffffe1c = 0x0;
    *(uint8_t*)0x5ffffffffe1b = 0x0;
    *(uint8_t*)0x5ffffffffe1a = 0x0;
    *(uint8_t*)0x5ffffffffe19 = 0x0;
    *(uint8_t*)0x5ffffffffe18 = 0x0;
    *(uint8_t*)0x5ffffffffe17 = 0x0;
    *(uint8_t*)0x5ffffffffe16 = 0x0;
    *(uint8_t*)0x5ffffffffe15 = 0x0;
    *(uint8_t*)0x5ffffffffe14 = 0x0;
    *(uint8_t*)0x5ffffffffe13 = 0x0;
    *(uint8_t*)0x5ffffffffe12 = 0x0;
    *(uint8_t*)0x5ffffffffe11 = 0x0;
    *(uint128_t*)0x5ffffffffe10 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x5ffffffffe0f = 0x0;
    *(uint8_t*)0x5ffffffffe0e = 0x0;
    *(uint8_t*)0x5ffffffffe0d = 0x0;
    *(uint8_t*)0x5ffffffffe0c = 0x0;
    *(uint8_t*)0x5ffffffffe0b = 0x0;
    *(uint8_t*)0x5ffffffffe0a = 0x0;
    *(uint8_t*)0x5ffffffffe09 = 0x0;
    *(uint8_t*)0x5ffffffffe08 = 0x0;
    *(uint8_t*)0x5ffffffffe07 = 0x0;
    *(uint8_t*)0x5ffffffffe06 = 0x0;
    *(uint8_t*)0x5ffffffffe05 = 0x0;
    *(uint8_t*)0x5ffffffffe04 = 0x0;
    *(uint8_t*)0x5ffffffffe03 = 0x0;
    *(uint8_t*)0x5ffffffffe02 = 0x0;
    *(uint8_t*)0x5ffffffffe01 = 0x0;
    *(uint128_t*)0x5ffffffffe00 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x5ffffffffdff = 0x0;
    *(uint8_t*)0x5ffffffffdfe = 0x0;
    *(uint8_t*)0x5ffffffffdfd = 0x0;
    *(uint8_t*)0x5ffffffffdfc = 0x0;
    *(uint8_t*)0x5ffffffffdfb = 0x0;
    *(uint8_t*)0x5ffffffffdfa = 0x0;
    *(uint8_t*)0x5ffffffffdf9 = 0x0;
    *(uint8_t*)0x5ffffffffdf8 = 0x0;
    *(uint8_t*)0x5ffffffffdf7 = 0x0;
    *(uint8_t*)0x5ffffffffdf6 = 0x0;
    *(uint8_t*)0x5ffffffffdf5 = 0x0;
    *(uint8_t*)0x5ffffffffdf4 = 0x0;
    *(uint8_t*)0x5ffffffffdf3 = 0x0;
    *(uint8_t*)0x5ffffffffdf2 = 0x0;
    *(uint8_t*)0x5ffffffffdf1 = 0x0;
    *(uint128_t*)0x5ffffffffdf0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x5ffffffffdef = 0x0;
    *(uint8_t*)0x5ffffffffdee = 0x0;
    *(uint8_t*)0x5ffffffffded = 0x0;
    *(uint8_t*)0x5ffffffffdec = 0x0;
    *(uint8_t*)0x5ffffffffdeb = 0x0;
    *(uint8_t*)0x5ffffffffdea = 0x0;
    *(uint8_t*)0x5ffffffffde9 = 0x0;
    *(uint8_t*)0x5ffffffffde8 = 0x0;
    *(uint8_t*)0x5ffffffffde7 = 0x0;
    *(uint8_t*)0x5ffffffffde6 = 0x0;
    *(uint8_t*)0x5ffffffffde5 = 0x0;
    *(uint8_t*)0x5ffffffffde4 = 0x0;
    *(uint8_t*)0x5ffffffffde3 = 0x0;
    *(uint8_t*)0x5ffffffffde2 = 0x0;
    *(uint8_t*)0x5ffffffffde1 = 0x0;
    *(uint128_t*)0x5ffffffffde0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x5ffffffffddf = 0x0;
    *(uint8_t*)0x5ffffffffdde = 0x0;
    *(uint8_t*)0x5ffffffffddd = 0x0;
    *(uint8_t*)0x5ffffffffddc = 0x0;
    *(uint8_t*)0x5ffffffffddb = 0x0;
    *(uint8_t*)0x5ffffffffdda = 0x0;
    *(uint8_t*)0x5ffffffffdd9 = 0x0;
    *(uint8_t*)0x5ffffffffdd8 = 0x0;
    *(uint8_t*)0x5ffffffffdd7 = 0x0;
    *(uint8_t*)0x5ffffffffdd6 = 0x0;
    *(uint8_t*)0x5ffffffffdd5 = 0x0;
    *(uint8_t*)0x5ffffffffdd4 = 0x0;
    *(uint8_t*)0x5ffffffffdd3 = 0x0;
    *(uint8_t*)0x5ffffffffdd2 = 0x0;
    *(uint8_t*)0x5ffffffffdd1 = 0x0;
    *(uint128_t*)0x5ffffffffdd0 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x5ffffffffdcf = 0x0;
    *(uint8_t*)0x5ffffffffdce = 0x0;
    *(uint8_t*)0x5ffffffffdcd = 0x0;
    *(uint8_t*)0x5ffffffffdcc = 0x0;
    *(uint8_t*)0x5ffffffffdcb = 0x0;
    *(uint8_t*)0x5ffffffffdca = 0x0;
    *(uint8_t*)0x5ffffffffdc9 = 0x0;
    *(uint8_t*)0x5ffffffffdc8 = 0x0;
    *(uint8_t*)0x5ffffffffdc7 = 0x0;
    *(uint8_t*)0x5ffffffffdc6 = 0x0;
    *(uint8_t*)0x5ffffffffdc5 = 0x0;
    *(uint8_t*)0x5ffffffffdc4 = 0x0;
    *(uint8_t*)0x5ffffffffdc3 = 0x0;
    *(uint8_t*)0x5ffffffffdc2 = 0x0;
    *(uint8_t*)0x5ffffffffdc1 = 0x0;
    *(uint128_t*)0x5ffffffffdc0 = 0x0;

    // 0x14027c194: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x5ffffffffdbf = 0x0;
    *(uint8_t*)0x5ffffffffdbe = 0x0;
    *(uint8_t*)0x5ffffffffdbd = 0x0;
    *(uint8_t*)0x5ffffffffdbc = 0x0;
    *(uint8_t*)0x5ffffffffdbb = 0x0;
    *(uint8_t*)0x5ffffffffdba = 0x0;
    *(uint8_t*)0x5ffffffffdb9 = 0x0;
    *(uint8_t*)0x5ffffffffdb8 = 0x0;
    *(uint8_t*)0x5ffffffffdb7 = 0x0;
    *(uint8_t*)0x5ffffffffdb6 = 0x0;
    *(uint8_t*)0x5ffffffffdb5 = 0x0;
    *(uint8_t*)0x5ffffffffdb4 = 0x0;
    *(uint8_t*)0x5ffffffffdb3 = 0x0;
    *(uint8_t*)0x5ffffffffdb2 = 0x0;
    *(uint8_t*)0x5ffffffffdb1 = 0x0;
    *(uint128_t*)0x5ffffffffdb0 = 0x0;

    // 0x14027c19e: movaps xmmword ptr [rcx + 0x30], xmm1
    *(uint8_t*)0x5ffffffffdaf = 0x0;
    *(uint8_t*)0x5ffffffffdae = 0x0;
    *(uint8_t*)0x5ffffffffdad = 0x0;
    *(uint8_t*)0x5ffffffffdac = 0x0;
    *(uint8_t*)0x5ffffffffdab = 0x0;
    *(uint8_t*)0x5ffffffffdaa = 0x0;
    *(uint8_t*)0x5ffffffffda9 = 0x0;
    *(uint8_t*)0x5ffffffffda8 = 0x0;
    *(uint8_t*)0x5ffffffffda7 = 0x0;
    *(uint8_t*)0x5ffffffffda6 = 0x0;
    *(uint8_t*)0x5ffffffffda5 = 0x0;
    *(uint8_t*)0x5ffffffffda4 = 0x0;
    *(uint8_t*)0x5ffffffffda3 = 0x0;
    *(uint8_t*)0x5ffffffffda2 = 0x0;
    *(uint8_t*)0x5ffffffffda1 = 0x0;
    *(uint128_t*)0x5ffffffffda0 = 0x0;

    // 0x14027c1a2: movaps xmmword ptr [rcx + 0x20], xmm2
    *(uint8_t*)0x5ffffffffd9f = 0x0;
    *(uint8_t*)0x5ffffffffd9e = 0x0;
    *(uint8_t*)0x5ffffffffd9d = 0x0;
    *(uint8_t*)0x5ffffffffd9c = 0x0;
    *(uint8_t*)0x5ffffffffd9b = 0x0;
    *(uint8_t*)0x5ffffffffd9a = 0x0;
    *(uint8_t*)0x5ffffffffd99 = 0x0;
    *(uint8_t*)0x5ffffffffd98 = 0x0;
    *(uint8_t*)0x5ffffffffd97 = 0x0;
    *(uint8_t*)0x5ffffffffd96 = 0x0;
    *(uint8_t*)0x5ffffffffd95 = 0x0;
    *(uint8_t*)0x5ffffffffd94 = 0x0;
    *(uint8_t*)0x5ffffffffd93 = 0x0;
    *(uint8_t*)0x5ffffffffd92 = 0x0;
    *(uint8_t*)0x5ffffffffd91 = 0x0;
    *(uint128_t*)0x5ffffffffd90 = 0x0;

    // 0x14027c1a6: movaps xmmword ptr [rcx + 0x10], xmm3
    *(uint8_t*)0x5ffffffffd8f = 0x0;
    *(uint8_t*)0x5ffffffffd8e = 0x0;
    *(uint8_t*)0x5ffffffffd8d = 0x0;
    *(uint8_t*)0x5ffffffffd8c = 0x0;
    *(uint8_t*)0x5ffffffffd8b = 0x0;
    *(uint8_t*)0x5ffffffffd8a = 0x0;
    *(uint8_t*)0x5ffffffffd89 = 0x0;
    *(uint8_t*)0x5ffffffffd88 = 0x0;
    *(uint8_t*)0x5ffffffffd87 = 0x0;
    *(uint8_t*)0x5ffffffffd86 = 0x0;
    *(uint8_t*)0x5ffffffffd85 = 0x0;
    *(uint8_t*)0x5ffffffffd84 = 0x0;
    *(uint8_t*)0x5ffffffffd83 = 0x0;
    *(uint8_t*)0x5ffffffffd82 = 0x0;
    *(uint8_t*)0x5ffffffffd81 = 0x0;
    *(uint128_t*)0x5ffffffffd80 = 0x0;
```
