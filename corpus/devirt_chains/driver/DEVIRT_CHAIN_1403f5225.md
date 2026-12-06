# Devirtualized pseudocode — chain driver_1403f5225

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f5225` |
| seed | `0x2c2aba95fc75be7d` |
| insns_emulated | `3618` |
| expected_insns | `1012` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18019e1e3c56de47` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1016 |
| raw mem_writes | 6145 |
| stmts after lifting | 2243 |
| constant-only writes before fold | 1162 |
| constant-only writes after fold  | 1162 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 657 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0x18019e1e3c56cabd
   rcx = 0xe99ef570709fa4c5
   rdx = 0x5eaad70850d48000
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0x18019e1e3c56de49
```

## CSE common sub-expressions

```
    t1 = (v2818 * v2794)
    t2 = zext<?>(v2835)
    t3 = (v2857 * v2836)
    t4 = (v2911 - v2865)
    t5 = (v2927 + v2865)
    t6 = (v2935 + v2945)
    t7 = (v2959 ^ v2957)
    t8 = (v2963 * v2957)
    t9 = (v2974 >> 0x3c)
   t10 = (v2983 >> 0x20)
   t11 = (v2985 >> (zext<64>(extract<7:0>(v2976)) & 0x3f))
   t12 = (v2992 ^ v2970)
   t13 = (v3008 ^ v3006)
   t14 = (v3010 * v3006)
   t15 = (v3021 >> 0x3c)
   t16 = (v3030 >> 0x20)
   t17 = (v3032 >> (zext<64>(extract<7:0>(v3023)) & 0x3f))
   t18 = (v2999 * v2957)
   t19 = (v3039 ^ v3017)
   t20 = (v3050 * v3006)
   t21 = (v3046 ^ v3057)
   t22 = (v3070 ^ v3068)
   t23 = (v3072 * v3068)
   t24 = (v3083 >> 0x3c)
   t25 = (v3094 >> 0x20)
   t26 = (v3096 >> (zext<64>(extract<7:0>(v3085)) & 0x3f))
   t27 = (v3110 + v3061)
   t28 = (v3103 ^ v3079)
   t29 = (v3120 * v3068)
   t30 = (v3127 ^ v3057)
   t31 = (v3138 ^ v3131)
   t32 = (v3173 ^ v3160)
   t33 = (v3175 * v3160)
   t34 = (v3186 >> 0x3c)
   t35 = (v3195 >> 0x20)
   t36 = (v3197 >> (zext<64>(extract<7:0>(v3188)) & 0x3f))
   t37 = (v3204 ^ v3182)
   t38 = (v3211 * v3160)
   t39 = (v3218 ^ v3057)
   t40 = (v3229 ^ v3222)
   t41 = (v3231 | v3147)
   t42 = concat(0x0, ((v3261 == 1) ? 0x1 : 0x0))
   t43 = (v3267 ^ v3265)
   t44 = (v3269 * v3265)
   t45 = (v3280 >> 0x3c)
   t46 = (v3289 >> 0x20)
   t47 = (v3291 >> (zext<64>(extract<7:0>(v3282)) & 0x3f))
   t48 = (v3298 ^ v3276)
   t49 = (v3305 * v3265)
   t50 = (v3312 ^ v3057)
   t51 = (v3323 ^ v3316)
   t52 = concat(0x0, ((v3330 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3347)
   t54 = (v3348 * v3112)
   t55 = (v3500 + v3359)
   t56 = (v3581 * v2836)
   t57 = (v3570 + v3589)
   t58 = (v3597 - v3589)
   t59 = (v3676 * v2836)
   t60 = (v3667 + v3684)
   t61 = (v3690 - v3684)
   t62 = (v5178 - v5185)
   t63 = (v5195 + v5187)
   t64 = -(v5470)
   t65 = (v5525 + v5517)
   t66 = (v5621 - v5468)
   t67 = (v5649 - v5647)
   t68 = (v5659 + v5651)
   t69 = (v5517 - v5673)
   t70 = (v5689 + v5681)
   t71 = (v5701 * v2961)
   t72 = (v5709 ^ v5707)
   t73 = (v5711 * v5707)
   t74 = (v5722 >> 0x3c)
   t75 = (v5731 >> 0x20)
   t76 = (v5733 >> (zext<64>(extract<7:0>(v5724)) & 0x3f))
   t77 = (v5749 ^ v5747)
   t78 = (v5751 * v5747)
   t79 = (v5762 >> 0x3c)
   t80 = (v5771 >> 0x20)
   t81 = (v5773 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
   t82 = (v5740 ^ v5718)
   t83 = (v5787 * v5707)
   t84 = (v5780 ^ v5758)
   t85 = (v5798 * v5747)
   t86 = (v5805 ^ v5794)
   t87 = (v5816 ^ v5809)
   t88 = (v5827 ^ v5825)
   t89 = (v5829 * v5825)
   t90 = (v5840 >> 0x3c)
   t91 = (v5849 >> 0x20)
   t92 = (v5851 >> (zext<64>(extract<7:0>(v5842)) & 0x3f))
   t93 = (v5858 ^ v5836)
   t94 = (v5865 * v5825)
   t95 = (v5872 ^ v5794)
   t96 = (v5883 ^ v5876)
   t97 = (v5894 ^ v5892)
   t98 = (v5896 * v5892)
   t99 = (v5907 >> 0x3c)
  t100 = (v5916 >> 0x20)
  t101 = (v5918 >> (zext<64>(extract<7:0>(v5909)) & 0x3f))
  t102 = (v5885 | v5818)
  t103 = (v5925 ^ v5903)
  t104 = (v5939 * v5892)
  t105 = (v5946 ^ v5794)
  t106 = (v5957 ^ v5950)
  t107 = (v5959 | v5932)
  t108 = concat(0x0, ((v6006 == 1) ? 0x1 : 0x0))
  t109 = (v5703 ^ v6012)
  t110 = (v6014 * v6012)
  t111 = (v6025 >> 0x3c)
  t112 = (v6034 >> 0x20)
  t113 = (v6036 >> (zext<64>(extract<7:0>(v6027)) & 0x3f))
  t114 = (v6043 ^ v6021)
  t115 = (v6050 * v6012)
  t116 = (v6057 ^ v5794)
  t117 = (v6061 - v6146)
  t118 = (v6156 - v5647)
  t119 = (v6146 + v5647)
  t120 = (v6139 - v6166)
  t121 = (v6198 + v6206)
  t122 = (v6249 + v6241)
  t123 = (v6259 + v5673)
  t124 = (v6291 + v6283)
  t125 = (v6399 * v6401)
  t126 = (v6409 * v6407)
  t127 = (v6392 + v6411)
  t128 = (v6503 + v6496)
  t129 = (v6519 * v6401)
  t130 = (v6536 + v6544)
  t131 = (v6554 - v6550)
  t132 = (v6536 - v6550)
  t133 = (v6586 + v6550)
  t134 = (v6652 * v6654)
  t135 = (v6662 * v6660)
  t136 = (v6668 * v6654)
  t137 = (v6664 + v2794)
  t138 = (v6656 + v6687)
  t139 = (v6675 - v6687)
  t140 = (v6739 | v3140)
  t141 = (v6741 | v3231)
  t142 = concat(0x0, ((v6768 == 0) ? 0x1 : 0x0))
  t143 = (v6809 * v4655)
  t144 = (v6752 + v6818)
  t145 = (v6831 - v6818)
  t146 = (v6862 - v6864)
  t147 = (v6866 + v6855)
  t148 = -(v6864)
  t149 = (v6908 + v6906)
  t150 = (v6864 + v6924)
  t151 = (v6884 - v6924)
  t152 = -(v6924)
  t153 = (v6989 + v6835)
  t154 = (v7035 * v7033)
  t155 = (v7064 * v7066)
  t156 = (v7074 * v7072)
  t157 = (v7080 * v7066)
  t158 = (v7076 + v7091)
  t159 = (v7068 + v7101)
  t160 = (v7087 - v7101)
  t161 = (v7309 * v2794)
  t162 = (v7315 + v2820)
  t163 = (v7369 * v7371)
  t164 = (v7415 * v7371)
  t165 = (v7421 * v7371)
  t166 = (v7401 + v7443)
  t167 = (v7435 - v7443)
  t168 = (v7427 - v7443)
  t169 = (v7549 + v5628)
  t170 = (v7575 + v7567)
  t171 = (v7599 + v7607)
  t172 = (v7633 + v7625)
  t173 = (v7808 + v6316)
  t174 = (v8040 * v8038)
  t175 = (v8046 >> 0x20)
  t176 = (v8055 >> 0x3c)
  t177 = (v8048 >> (zext<64>(extract<7:0>(v8057)) & 0x3f))
  t178 = (v8064 ^ v8042)
  t179 = (v8073 * v8038)
  t180 = (v8080 ^ v7880)
  t181 = (v8106 * v8084)
  t182 = (v8112 ^ v8108)
  t183 = (v8114 * v8036)
  t184 = (v8125 * v8084)
  t185 = (v8131 ^ v7880)
  t186 = (v8133 ^ v8127)
  t187 = (v8071 * v8084)
  t188 = (v8151 - v8147)
  t189 = extract<63:56>(v2048)
  t190 = extract<55:48>(v2048)
  t191 = extract<47:40>(v2048)
  t192 = extract<39:32>(v2048)
  t193 = extract<31:24>(v2048)
  t194 = extract<23:16>(v2048)
  t195 = extract<15:8>(v2048)
  t196 = extract<63:56>(v2050)
  t197 = extract<55:48>(v2050)
  t198 = extract<47:40>(v2050)
  t199 = extract<39:32>(v2050)
  t200 = extract<31:24>(v2050)
  t201 = extract<23:16>(v2050)
  t202 = extract<15:8>(v2050)
  t203 = extract<63:56>(v2054)
  t204 = extract<55:48>(v2054)
  t205 = extract<47:40>(v2054)
  t206 = extract<39:32>(v2054)
  t207 = extract<31:24>(v2054)
  t208 = extract<23:16>(v2054)
  t209 = extract<15:8>(v2054)
  t210 = extract<63:56>(v2058)
  t211 = extract<55:48>(v2058)
  t212 = extract<47:40>(v2058)
  t213 = extract<39:32>(v2058)
  t214 = extract<31:24>(v2058)
  t215 = extract<23:16>(v2058)
  t216 = extract<15:8>(v2058)
  t217 = extract<63:56>(v2056)
  t218 = extract<55:48>(v2056)
  t219 = extract<47:40>(v2056)
  t220 = extract<39:32>(v2056)
  t221 = extract<31:24>(v2056)
  t222 = extract<23:16>(v2056)
  t223 = extract<15:8>(v2056)
  t224 = extract<63:56>(v2051)
  t225 = extract<55:48>(v2051)
  t226 = extract<47:40>(v2051)
  t227 = extract<39:32>(v2051)
  t228 = extract<31:24>(v2051)
  t229 = extract<23:16>(v2051)
  t230 = extract<15:8>(v2051)
  t231 = extract<63:56>(v2053)
  t232 = extract<55:48>(v2053)
  t233 = extract<47:40>(v2053)
  t234 = extract<39:32>(v2053)
  t235 = extract<31:24>(v2053)
  t236 = extract<23:16>(v2053)
  t237 = extract<15:8>(v2053)
  t238 = extract<63:56>(v2055)
  t239 = extract<55:48>(v2055)
  t240 = extract<47:40>(v2055)
  t241 = extract<39:32>(v2055)
  t242 = extract<31:24>(v2055)
  t243 = extract<23:16>(v2055)
  t244 = extract<15:8>(v2055)
  t245 = extract<63:56>(v2057)
  t246 = extract<55:48>(v2057)
  t247 = extract<47:40>(v2057)
  t248 = extract<39:32>(v2057)
  t249 = extract<31:24>(v2057)
  t250 = extract<23:16>(v2057)
  t251 = extract<15:8>(v2057)
  t252 = extract<63:56>(v2403)
  t253 = extract<55:48>(v2403)
  t254 = extract<47:40>(v2403)
  t255 = extract<39:32>(v2403)
  t256 = extract<31:24>(v2403)
  t257 = extract<23:16>(v2403)
  t258 = extract<15:8>(v2403)
  t259 = extract<63:56>(v2059)
  t260 = extract<55:48>(v2059)
  t261 = extract<47:40>(v2059)
  t262 = extract<39:32>(v2059)
  t263 = extract<31:24>(v2059)
  t264 = extract<23:16>(v2059)
  t265 = extract<15:8>(v2059)
  t266 = extract<63:56>(v2049)
  t267 = extract<55:48>(v2049)
  t268 = extract<47:40>(v2049)
  t269 = extract<39:32>(v2049)
  t270 = extract<31:24>(v2049)
  t271 = extract<23:16>(v2049)
  t272 = extract<15:8>(v2049)
  t273 = extract<63:56>(v2794)
  t274 = extract<55:48>(v2794)
  t275 = extract<47:40>(v2794)
  t276 = extract<39:32>(v2794)
  t277 = extract<31:24>(v2794)
  t278 = extract<23:16>(v2794)
  t279 = extract<15:8>(v2794)
  t280 = extract<63:56>(v2820)
  t281 = extract<55:48>(v2820)
  t282 = extract<47:40>(v2820)
  t283 = extract<39:32>(v2820)
  t284 = extract<31:24>(v2820)
  t285 = extract<23:16>(v2820)
  t286 = extract<15:8>(v2820)
  t287 = (extract<31:0>(v2820) & 0x1)
  t288 = extract<63:56>(v3140)
  t289 = extract<55:48>(v3140)
  t290 = extract<47:40>(v3140)
  t291 = extract<39:32>(v3140)
  t292 = extract<31:24>(v3140)
  t293 = extract<23:16>(v3140)
  t294 = extract<15:8>(v3140)
  t295 = extract<63:56>(v2961)
  t296 = extract<55:48>(v2961)
  t297 = extract<47:40>(v2961)
  t298 = extract<39:32>(v2961)
  t299 = extract<31:24>(v2961)
  t300 = extract<23:16>(v2961)
  t301 = extract<15:8>(v2961)
  t302 = extract<63:56>(v3231)
  t303 = extract<55:48>(v3231)
  t304 = extract<47:40>(v3231)
  t305 = extract<39:32>(v3231)
  t306 = extract<31:24>(v3231)
  t307 = extract<23:16>(v3231)
  t308 = extract<15:8>(v3231)
  t309 = extract<63:56>(v3325)
  t310 = extract<55:48>(v3325)
  t311 = extract<47:40>(v3325)
  t312 = extract<39:32>(v3325)
  t313 = extract<31:24>(v3325)
  t314 = extract<23:16>(v3325)
  t315 = extract<15:8>(v3325)
  t316 = (extract<31:0>(v3345) & extract<31:0>(v3263))
  t317 = extract<63:56>(v3355)
  t318 = extract<55:48>(v3355)
  t319 = extract<47:40>(v3355)
  t320 = extract<39:32>(v3355)
  t321 = extract<31:24>(v3355)
  t322 = extract<23:16>(v3355)
  t323 = extract<15:8>(v3355)
  t324 = extract<63:56>(v3383)
  t325 = extract<55:48>(v3383)
  t326 = extract<47:40>(v3383)
  t327 = extract<39:32>(v3383)
  t328 = extract<31:24>(v3383)
  t329 = extract<23:16>(v3383)
  t330 = extract<15:8>(v3383)
  t331 = extract<63:56>(v3396)
  t332 = extract<55:48>(v3396)
  t333 = extract<47:40>(v3396)
  t334 = extract<39:32>(v3396)
  t335 = extract<31:24>(v3396)
  t336 = extract<23:16>(v3396)
  t337 = extract<15:8>(v3396)
  t338 = extract<63:56>(v3435)
  t339 = extract<55:48>(v3435)
  t340 = extract<47:40>(v3435)
  t341 = extract<39:32>(v3435)
  t342 = extract<31:24>(v3435)
  t343 = extract<23:16>(v3435)
  t344 = extract<15:8>(v3435)
  t345 = extract<63:56>(v3461)
  t346 = extract<55:48>(v3461)
  t347 = extract<47:40>(v3461)
  t348 = extract<39:32>(v3461)
  t349 = extract<31:24>(v3461)
  t350 = extract<23:16>(v3461)
  t351 = extract<15:8>(v3461)
  t352 = extract<63:56>(v3474)
  t353 = extract<55:48>(v3474)
  t354 = extract<47:40>(v3474)
  t355 = extract<39:32>(v3474)
  t356 = extract<31:24>(v3474)
  t357 = extract<23:16>(v3474)
  t358 = extract<15:8>(v3474)
  t359 = extract<63:56>(v3487)
  t360 = extract<55:48>(v3487)
  t361 = extract<47:40>(v3487)
  t362 = extract<39:32>(v3487)
  t363 = extract<31:24>(v3487)
  t364 = extract<23:16>(v3487)
  t365 = extract<15:8>(v3487)
  t366 = extract<63:56>(v3506)
  t367 = extract<55:48>(v3506)
  t368 = extract<47:40>(v3506)
  t369 = extract<39:32>(v3506)
  t370 = extract<31:24>(v3506)
  t371 = extract<23:16>(v3506)
  t372 = extract<15:8>(v3506)
  t373 = extract<63:56>(v5472)
  t374 = extract<55:48>(v5472)
  t375 = extract<47:40>(v5472)
  t376 = extract<39:32>(v5472)
  t377 = extract<31:24>(v5472)
  t378 = extract<23:16>(v5472)
  t379 = extract<15:8>(v5472)
  t380 = extract<63:56>(v5628)
  t381 = extract<55:48>(v5628)
  t382 = extract<47:40>(v5628)
  t383 = extract<39:32>(v5628)
  t384 = extract<31:24>(v5628)
  t385 = extract<23:16>(v5628)
  t386 = extract<15:8>(v5628)
  t387 = extract<63:56>(v6316)
  t388 = extract<55:48>(v6316)
  t389 = extract<47:40>(v6316)
  t390 = extract<39:32>(v6316)
  t391 = extract<31:24>(v6316)
  t392 = extract<23:16>(v6316)
  t393 = extract<15:8>(v6316)
  t394 = extract<63:56>(v6772)
  t395 = extract<55:48>(v6772)
  t396 = extract<47:40>(v6772)
  t397 = extract<39:32>(v6772)
  t398 = extract<31:24>(v6772)
  t399 = extract<23:16>(v6772)
  t400 = extract<15:8>(v6772)
  t401 = extract<63:56>(v6644)
  t402 = extract<55:48>(v6644)
  t403 = extract<47:40>(v6644)
  t404 = extract<39:32>(v6644)
  t405 = extract<31:24>(v6644)
  t406 = extract<23:16>(v6644)
  t407 = extract<15:8>(v6644)
  t408 = extract<63:56>(v6731)
  t409 = extract<55:48>(v6731)
  t410 = extract<47:40>(v6731)
  t411 = extract<39:32>(v6731)
  t412 = extract<31:24>(v6731)
  t413 = extract<23:16>(v6731)
  t414 = extract<15:8>(v6731)
  t415 = extract<63:56>(v6932)
  t416 = extract<55:48>(v6932)
  t417 = extract<47:40>(v6932)
  t418 = extract<39:32>(v6932)
  t419 = extract<31:24>(v6932)
  t420 = extract<23:16>(v6932)
  t421 = extract<15:8>(v6932)
  t422 = extract<63:56>(v6993)
  t423 = extract<55:48>(v6993)
  t424 = extract<47:40>(v6993)
  t425 = extract<39:32>(v6993)
  t426 = extract<31:24>(v6993)
  t427 = extract<23:16>(v6993)
  t428 = extract<15:8>(v6993)
  t429 = extract<63:56>(v7045)
  t430 = extract<55:48>(v7045)
  t431 = extract<47:40>(v7045)
  t432 = extract<39:32>(v7045)
  t433 = extract<31:24>(v7045)
  t434 = extract<23:16>(v7045)
  t435 = extract<15:8>(v7045)
  t436 = extract<63:56>(v7125)
  t437 = extract<55:48>(v7125)
  t438 = extract<47:40>(v7125)
  t439 = extract<39:32>(v7125)
  t440 = extract<31:24>(v7125)
  t441 = extract<23:16>(v7125)
  t442 = extract<15:8>(v7125)
  t443 = extract<63:56>(v7319)
  t444 = extract<55:48>(v7319)
  t445 = extract<47:40>(v7319)
  t446 = extract<39:32>(v7319)
  t447 = extract<31:24>(v7319)
  t448 = extract<23:16>(v7319)
  t449 = extract<15:8>(v7319)
  t450 = extract<63:56>(v7354)
  t451 = extract<55:48>(v7354)
  t452 = extract<47:40>(v7354)
  t453 = extract<39:32>(v7354)
  t454 = extract<31:24>(v7354)
  t455 = extract<23:16>(v7354)
  t456 = extract<15:8>(v7354)
  t457 = extract<63:56>(v7499)
  t458 = extract<55:48>(v7499)
  t459 = extract<47:40>(v7499)
  t460 = extract<39:32>(v7499)
  t461 = extract<31:24>(v7499)
  t462 = extract<23:16>(v7499)
  t463 = extract<15:8>(v7499)
  t464 = extract<63:56>(v7530)
  t465 = extract<55:48>(v7530)
  t466 = extract<47:40>(v7530)
  t467 = extract<39:32>(v7530)
  t468 = extract<31:24>(v7530)
  t469 = extract<23:16>(v7530)
  t470 = extract<15:8>(v7530)
  t471 = extract<63:56>(v7647)
  t472 = extract<55:48>(v7647)
  t473 = extract<47:40>(v7647)
  t474 = extract<39:32>(v7647)
  t475 = extract<31:24>(v7647)
  t476 = extract<23:16>(v7647)
  t477 = extract<15:8>(v7647)
  t478 = extract<63:56>(v7886)
  t479 = extract<55:48>(v7886)
  t480 = extract<47:40>(v7886)
  t481 = extract<39:32>(v7886)
  t482 = extract<31:24>(v7886)
  t483 = extract<23:16>(v7886)
  t484 = extract<15:8>(v7886)
  t485 = extract<63:56>(v7862)
  t486 = extract<55:48>(v7862)
  t487 = extract<47:40>(v7862)
  t488 = extract<39:32>(v7862)
  t489 = extract<31:24>(v7862)
  t490 = extract<23:16>(v7862)
  t491 = extract<15:8>(v7862)
  t492 = extract<63:56>(v7884)
  t493 = extract<55:48>(v7884)
  t494 = extract<47:40>(v7884)
  t495 = extract<39:32>(v7884)
  t496 = extract<31:24>(v7884)
  t497 = extract<23:16>(v7884)
  t498 = extract<15:8>(v7884)
  t499 = extract<63:56>(v7860)
  t500 = extract<55:48>(v7860)
  t501 = extract<47:40>(v7860)
  t502 = extract<39:32>(v7860)
  t503 = extract<31:24>(v7860)
  t504 = extract<23:16>(v7860)
  t505 = extract<15:8>(v7860)
  t506 = extract<63:56>(v7870)
  t507 = extract<55:48>(v7870)
  t508 = extract<47:40>(v7870)
  t509 = extract<39:32>(v7870)
  t510 = extract<31:24>(v7870)
  t511 = extract<23:16>(v7870)
  t512 = extract<15:8>(v7870)
  t513 = extract<63:56>(v7902)
  t514 = extract<55:48>(v7902)
  t515 = extract<47:40>(v7902)
  t516 = extract<39:32>(v7902)
  t517 = extract<31:24>(v7902)
  t518 = extract<23:16>(v7902)
  t519 = extract<15:8>(v7902)
  t520 = extract<63:56>(v7892)
  t521 = extract<55:48>(v7892)
  t522 = extract<47:40>(v7892)
  t523 = extract<39:32>(v7892)
  t524 = extract<31:24>(v7892)
  t525 = extract<23:16>(v7892)
  t526 = extract<15:8>(v7892)
  t527 = extract<63:56>(v7900)
  t528 = extract<55:48>(v7900)
  t529 = extract<47:40>(v7900)
  t530 = extract<39:32>(v7900)
  t531 = extract<31:24>(v7900)
  t532 = extract<23:16>(v7900)
  t533 = extract<15:8>(v7900)
  t534 = extract<7:0>(v8153)
  t535 = (0x2 * extract<7:0>(v8153))
  t536 = (0x3 * extract<7:0>(v8153))
  t537 = (0x4 * extract<7:0>(v8153))
  t538 = (0x5 * extract<7:0>(v8153))
  t539 = (0x6 * extract<7:0>(v8153))
  t540 = (0x7 * extract<7:0>(v8153))
  t541 = (0x8 * extract<7:0>(v8153))
  t542 = (0x9 * extract<7:0>(v8153))
  t543 = (0xa * extract<7:0>(v8153))
  t544 = (0xb * extract<7:0>(v8153))
  t545 = (0xc * extract<7:0>(v8153))
  t546 = (0xd * extract<7:0>(v8153))
  t547 = (0xe * extract<7:0>(v8153))
  t548 = (0xf * extract<7:0>(v8153))
  t549 = (0x10 * extract<7:0>(v8153))
  t550 = (0x11 * extract<7:0>(v8153))
  t551 = (0x12 * extract<7:0>(v8153))
  t552 = (0x13 * extract<7:0>(v8153))
  t553 = (0x14 * extract<7:0>(v8153))
  t554 = (0x15 * extract<7:0>(v8153))
  t555 = (0x16 * extract<7:0>(v8153))
  t556 = (0x17 * extract<7:0>(v8153))
  t557 = (0x18 * extract<7:0>(v8153))
  t558 = (0x19 * extract<7:0>(v8153))
  t559 = (0x1a * extract<7:0>(v8153))
  t560 = (0x1b * extract<7:0>(v8153))
  t561 = (0x1c * extract<7:0>(v8153))
  t562 = (0x1d * extract<7:0>(v8153))
  t563 = (0x1e * extract<7:0>(v8153))
  t564 = (0x1f * extract<7:0>(v8153))
  t565 = (0x20 * extract<7:0>(v8153))
  t566 = (0x21 * extract<7:0>(v8153))
  t567 = (0x22 * extract<7:0>(v8153))
  t568 = (0x23 * extract<7:0>(v8153))
  t569 = (0x24 * extract<7:0>(v8153))
  t570 = (0x25 * extract<7:0>(v8153))
  t571 = (0x26 * extract<7:0>(v8153))
  t572 = (0x27 * extract<7:0>(v8153))
  t573 = (0x28 * extract<7:0>(v8153))
  t574 = (0x29 * extract<7:0>(v8153))
  t575 = (0x2a * extract<7:0>(v8153))
  t576 = (0x2b * extract<7:0>(v8153))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b072a0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405d0373: mov rbp, rsp
    rbp = v2770;

    // 0x1405d037d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1405d0385: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1405d0391: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1405d03b0: imul rdx, rax
    rdx = t1;

    // 0x1405d03bb: and edx, 1
    rdx = t2;

    // 0x1405d03d9: imul r8, rdx
    r8 = t3;

    // 0x1405d03f0: mov r10, rdi
    r10 = v2886;

    // 0x1405d0404: sub rcx, r8
    rcx = t4;

    // 0x1405d040a: add rsi, r8
    rsi = t5;

    // 0x1405d040d: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1405d0415: imul rcx, r10
    rcx = v2919;

    // 0x1405d0419: add rsi, rcx
    rsi = t6;

    // 0x1405d0426: mov r8, rdi
    r8 = v2943;

    // 0x1405d0429: mov r13, rdi
    r13 = v2943;

    // 0x1405d042c: xor r8, r10
    r8 = t7;

    // 0x1405d042f: imul r8, r10
    r8 = t8;

    // 0x1405d0433: mov rcx, r8
    rcx = v2970;

    // 0x1405d0436: shr rcx, 0x3c
    rcx = t9;

    // 0x1405d043a: mov rbx, r8
    rbx = v2970;

    // 0x1405d043d: shr rbx, 0x20
    rbx = t10;

    // 0x1405d0441: shr rbx, cl
    rbx = t11;

    // 0x1405d0444: xor rbx, r8
    rbx = t12;

    // 0x1405d0451: mov r15, rdi
    r15 = v2943;

    // 0x1405d0454: xor r15, r14
    r15 = t13;

    // 0x1405d0457: imul r15, r14
    r15 = t14;

    // 0x1405d045b: mov rcx, r15
    rcx = v3017;

    // 0x1405d045e: shr rcx, 0x3c
    rcx = t15;

    // 0x1405d0462: mov r8, r15
    r8 = v3017;

    // 0x1405d0465: shr r8, 0x20
    r8 = t16;

    // 0x1405d0469: shr r8, cl
    r8 = t17;

    // 0x1405d046c: imul rbx, r10
    rbx = t18;

    // 0x1405d0470: xor r8, r15
    r8 = t19;

    // 0x1405d0473: imul r8, r14
    r8 = t20;

    // 0x1405d0477: xor rbx, r8
    rbx = t21;

    // 0x1405d0484: mov r15, rdi
    r15 = v2943;

    // 0x1405d0487: xor r15, r14
    r15 = t22;

    // 0x1405d048a: imul r15, r14
    r15 = t23;

    // 0x1405d048e: mov rcx, r15
    rcx = v3079;

    // 0x1405d0491: shr rcx, 0x3c
    rcx = t24;

    // 0x1405d0495: mov rdi, r12
    rdi = v2673;

    // 0x1405d0498: mov r12, r15
    r12 = v3079;

    // 0x1405d049b: shr r12, 0x20
    r12 = t25;

    // 0x1405d049f: shr r12, cl
    r12 = t26;

    // 0x1405d04ac: add r10, rbx
    r10 = t27;

    // 0x1405d04af: xor r12, r15
    r12 = t28;

    // 0x1405d04b2: imul r12, r14
    r12 = t29;

    // 0x1405d04b6: xor r12, r8
    r12 = t30;

    // 0x1405d04c3: xor rcx, r12
    rcx = t31;

    // 0x1405d04c6: mov r12, rcx
    r12 = v3140;

    // 0x1405d04de: mov r14, r13
    r14 = v2961;

    // 0x1405d04e1: xor r14, rbx
    r14 = t32;

    // 0x1405d04e4: imul r14, rbx
    r14 = t33;

    // 0x1405d04e8: mov rcx, r14
    rcx = v3182;

    // 0x1405d04eb: shr rcx, 0x3c
    rcx = t34;

    // 0x1405d04ef: mov r15, r14
    r15 = v3182;

    // 0x1405d04f2: shr r15, 0x20
    r15 = t35;

    // 0x1405d04f6: shr r15, cl
    r15 = t36;

    // 0x1405d04f9: xor r15, r14
    r15 = t37;

    // 0x1405d04fc: imul r15, rbx
    r15 = t38;

    // 0x1405d0500: xor r15, r8
    r15 = t39;

    // 0x1405d050d: xor rcx, r15
    rcx = t40;

    // 0x1405d0519: or rcx, r12
    rcx = t41;

    // 0x1405d051c: sete bl
    rbx = t42;

    // 0x1405d0529: mov r15, r13
    r15 = v2961;

    // 0x1405d052c: xor r15, r14
    r15 = t43;

    // 0x1405d052f: imul r15, r14
    r15 = t44;

    // 0x1405d0533: mov rcx, r15
    rcx = v3276;

    // 0x1405d0536: shr rcx, 0x3c
    rcx = t45;

    // 0x1405d053a: mov r12, r15
    r12 = v3276;

    // 0x1405d053d: shr r12, 0x20
    r12 = t46;

    // 0x1405d0541: shr r12, cl
    r12 = t47;

    // 0x1405d0544: xor r12, r15
    r12 = t48;

    // 0x1405d0547: imul r12, r14
    r12 = t49;

    // 0x1405d054b: xor r12, r8
    r12 = t50;

    // 0x1405d0558: xor rcx, r12
    rcx = t51;

    // 0x1405d0567: sete cl
    rcx = t52;

    // 0x1405d056a: and ecx, ebx
    rcx = t53;

    // 0x1405d056c: imul rcx, r10
    rcx = t54;

    // 0x1405d0570: mov r10, rcx
    r10 = v3355;

    // 0x1405d057b: mov rcx, qword ptr [rdi + 8]
    rcx = v2048;

    // 0x1405d0586: mov rcx, qword ptr [rdi + 0x30]
    rcx = v2050;

    // 0x1405d0599: mov rcx, qword ptr [rdi + 0xc0]
    rcx = v2390;

    // 0x1405d05a4: mov rcx, qword ptr [rdi + 0xe8]
    rcx = v2051;

    // 0x1405d05b2: mov rcx, qword ptr [rdi + 0xf0]
    rcx = v2406;

    // 0x1405d05c0: mov rcx, qword ptr [rdi + 0x150]
    rcx = v2403;

    // 0x1405d05ce: mov rcx, qword ptr [rdi + 0x158]
    rcx = v2059;

    // 0x1405d05dc: mov rcx, qword ptr [rdi + 0x170]
    rcx = v2049;

    // 0x1405d05e7: mov r8, qword ptr [rdi]
    r8 = v2710;

    // 0x1405d05f8: add r8, r10
    r8 = t55;

    // 0x1405d05ff: mov rcx, rsi
    rcx = v3504;

    // 0x1405d0626: or r10, r8
    r10 = v3538;

    // 0x1405d0630: mov r8, r14
    r8 = v3577;

    // 0x1405d0636: imul r8, rdx
    r8 = t56;

    // 0x1405d0641: mov rbx, r15
    rbx = v3593;

    // 0x1405d0647: add r10, r8
    r10 = t57;

    // 0x1405d064a: sub rbx, r8
    rbx = t58;

    // 0x1405d064d: mov r12, qword ptr [rbp - 8]
    r12 = v2886;

    // 0x1405d0651: imul rbx, r12
    rbx = v3613;

    // 0x1405d066b: or rcx, rsi
    rcx = v3637;

    // 0x1405d066e: mov rsi, r14
    rsi = v3577;

    // 0x1405d0674: imul rsi, rdx
    rsi = t59;

    // 0x1405d0678: mov rdx, r15
    rdx = v3593;

    // 0x1405d067e: add rcx, rsi
    rcx = t60;

    // 0x1405d0681: sub rdx, rsi
    rdx = t61;

    // 0x1405d0684: imul rdx, r12
    rdx = v3706;

    // 0x1405d0699: mov rdx, rax
    rdx = v2903;

    // 0x1405d06ac: imul rsi, r12
    rsi = v3750;

    // 0x1405d06d4: mov rbx, r11
    rbx = v2807;

    // 0x1405d06f4: add rcx, r8
    rcx = v3837;

    // 0x1405d070f: mov rsi, rbx
    rsi = v3801;

    // 0x1405d0725: imul rcx, r12
    rcx = v3882;

    // 0x1405d074d: mov r10, r9
    r10 = v3921;

    // 0x1405d075e: mov r15, rdx
    r15 = v3859;

    // 0x1405d0761: xor r15, r14
    r15 = v3970;

    // 0x1405d0768: mov rcx, r15
    rcx = v3981;

    // 0x1405d076f: mov r8, r15
    r8 = v3981;

    // 0x1405d0797: mov r14, rdx
    r14 = v3859;

    // 0x1405d079a: xor r14, rbx
    r14 = v4031;

    // 0x1405d07a1: mov rcx, r14
    rcx = v4042;

    // 0x1405d07a8: mov r15, r14
    r15 = v4042;

    // 0x1405d07d3: mov r15, rdx
    r15 = v3859;

    // 0x1405d07d6: xor r15, rbx
    r15 = v4098;

    // 0x1405d07dd: mov rcx, r15
    rcx = v4109;

    // 0x1405d07e4: mov r12, r15
    r12 = v4109;

    // 0x1405d0817: mov r15, rdx
    r15 = v3859;

    // 0x1405d081a: xor r15, r14
    r15 = v4181;

    // 0x1405d0821: mov rcx, r15
    rcx = v4192;

    // 0x1405d0828: mov r12, r15
    r12 = v4192;

    // 0x1405d0872: mov r13, rdx
    r13 = v3859;

    // 0x1405d0875: xor r13, r12
    r13 = v4288;

    // 0x1405d087c: mov rcx, r13
    rcx = v4299;

    // 0x1405d0883: mov r15, r13
    r15 = v4299;

    // 0x1405d08ab: mov r13, rdx
    r13 = v3859;

    // 0x1405d08ae: xor r13, r12
    r13 = v4349;

    // 0x1405d08b5: mov rcx, r13
    rcx = v4360;

    // 0x1405d08bc: mov rsi, r13
    rsi = v4360;

    // 0x1405d08da: mov r10, rdx
    r10 = v3859;

    // 0x1405d08e1: xor r10, r12
    r10 = v4407;

    // 0x1405d08e8: mov rcx, r10
    rcx = v4429;

    // 0x1405d08ef: mov r13, r10
    r13 = v4429;

    // 0x1405d093d: sub r15, r9
    r15 = v4513;

    // 0x1405d0940: imul r15, qword ptr [rbp - 8]
    r15 = v4532;

    // 0x1405d0945: lea r12, [r9 + rbx]
    r12 = v4509;

    // 0x1405d0960: xor rdx, r10
    rdx = v4570;

    // 0x1405d0967: mov rcx, rdx
    rcx = v4579;

    // 0x1405d096e: mov rax, rdx
    rax = v4579;

    // 0x1405d099e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3409;

    // 0x1405d09b0: add rcx, qword ptr [rax + r11]
    rcx = v4649;

    // 0x1405d09c2: mov rdi, rdx
    rdi = v4674;

    // 0x1405d09c5: sub r14, r9
    r14 = v4681;

    // 0x1405d09cb: mov r9, qword ptr [rbp - 0x58]
    r9 = v3779;

    // 0x1405d09d3: mov rax, qword ptr [r14 + r12]
    rax = v3627;

    // 0x1405d09e8: mov r11, qword ptr [rbp - 0x60]
    r11 = v3863;

    // 0x1405d09ef: mov r15, qword ptr [rbp - 0x18]
    r15 = v3921;

    // 0x1405d0a20: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4253;

    // 0x1405d0a28: mov r10, qword ptr [rbp - 0x28]
    r10 = v4513;

    // 0x1405d0a2c: sub r10, rcx
    r10 = v4786;

    // 0x1405d0a37: sub rdx, rcx
    rdx = v4807;

    // 0x1405d0a3a: lea rax, [rcx + rbx]
    rax = v4509;

    // 0x1405d0a3e: mov r14, qword ptr [rbp - 8]
    r14 = v2886;

    // 0x1405d0a42: imul r10, r14
    r10 = v4788;

    // 0x1405d0a50: mov rax, qword ptr [rdx + rax]
    rax = v3627;

    // 0x1405d0a68: mov rdx, r15
    rdx = v4733;

    // 0x1405d0a7f: mov r15, rsi
    r15 = v4780;

    // 0x1405d0a92: mov r10, rdx
    r10 = v4869;

    // 0x1405d0a95: sub rax, rcx
    rax = v4904;

    // 0x1405d0ac2: add rbx, rcx
    rbx = v4509;

    // 0x1405d0ac9: sub rax, rcx
    rax = v4967;

    // 0x1405d0acc: imul rdx, r14
    rdx = v4924;

    // 0x1405d0b00: imul rsi, r14
    rsi = v5027;

    // 0x1405d0b3c: add rdx, rdi
    rdx = v5092;

    // 0x1405d0b4d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3859;

    // 0x1405d0b51: xor rdi, rsi
    rdi = v5116;

    // 0x1405d0b58: mov rcx, rdi
    rcx = v5127;

    // 0x1405d0b5f: mov r9, rdi
    r9 = v5127;

    // 0x1405d0b77: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3355;

    // 0x1405d0b7b: sub r9, rbx
    r9 = t62;

    // 0x1405d0b88: add rsi, r9
    rsi = t63;

    // 0x1405d0b95: mov r10, qword ptr [rbp - 0x40]
    r10 = v3409;

    // 0x1405d0b99: mov rax, r10
    rax = v5207;

    // 0x1405d0ba3: mov rcx, rax
    rcx = v5218;

    // 0x1405d0baa: mov rdx, rax
    rdx = v5218;

    // 0x1405d0bc1: mov r9, r10
    r9 = v5207;

    // 0x1405d0bcb: mov rcx, r9
    rcx = v5265;

    // 0x1405d0bd2: mov rax, r9
    rax = v5265;

    // 0x1405d0bf4: mov r8, r10
    r8 = v5207;

    // 0x1405d0bfe: mov rcx, r8
    rcx = v5327;

    // 0x1405d0c05: mov r9, r8
    r9 = v5327;

    // 0x1405d0c40: mov rdi, r10
    rdi = v5207;

    // 0x1405d0c43: mov r12, r10
    r12 = v5207;

    // 0x1405d0c4d: mov rcx, rdi
    rcx = v5412;

    // 0x1405d0c54: mov r9, rdi
    r9 = v5412;

    // 0x1405d0c75: mov r10, rbx
    r10 = v5185;

    // 0x1405d0c78: mov rdx, rbx
    rdx = v5185;

    // 0x1405d0c7b: neg rdx
    rdx = t64;

    // 0x1405d0c8c: mov r15, r11
    r15 = v4724;

    // 0x1405d0c96: sub rdx, rsi
    rdx = v5472;

    // 0x1405d0ca3: add rdi, rdx
    rdi = t65;

    // 0x1405d0ca6: imul rdi, r9
    rdi = v5527;

    // 0x1405d0cb8: mov r11, rcx
    r11 = v5550;

    // 0x1405d0cc9: mov r9, r12
    r9 = v5403;

    // 0x1405d0cd3: mov rcx, r9
    rcx = v5581;

    // 0x1405d0cda: mov rbx, r9
    rbx = v5581;

    // 0x1405d0cee: sub rbx, r10
    rbx = t66;

    // 0x1405d0cf8: lea r12, [rsi + rdi]
    r12 = v5535;

    // 0x1405d0cfc: mov rax, rbx
    rax = v5628;

    // 0x1405d0cff: sub rax, r12
    rax = t67;

    // 0x1405d0d0c: add r9, rax
    r9 = t68;

    // 0x1405d0d13: add rdi, r9
    rdi = v5535;

    // 0x1405d0d16: sub rdx, rdi
    rdx = t69;

    // 0x1405d0d23: add r11, rdx
    r11 = t70;

    // 0x1405d0d34: imul r8, qword ptr [rbp - 0x70]
    r8 = t71;

    // 0x1405d0d43: mov r14, r8
    r14 = v5703;

    // 0x1405d0d46: xor r14, rbx
    r14 = t72;

    // 0x1405d0d49: imul r14, rbx
    r14 = t73;

    // 0x1405d0d4d: mov rcx, r14
    rcx = v5718;

    // 0x1405d0d50: shr rcx, 0x3c
    rcx = t74;

    // 0x1405d0d54: mov rax, r14
    rax = v5718;

    // 0x1405d0d57: shr rax, 0x20
    rax = t75;

    // 0x1405d0d5b: shr rax, cl
    rax = t76;

    // 0x1405d0d68: mov rdx, r8
    rdx = v5703;

    // 0x1405d0d6b: xor rdx, r10
    rdx = t77;

    // 0x1405d0d6e: imul rdx, r10
    rdx = t78;

    // 0x1405d0d72: mov rcx, rdx
    rcx = v5758;

    // 0x1405d0d75: shr rcx, 0x3c
    rcx = t79;

    // 0x1405d0d79: mov r13, rdx
    r13 = v5758;

    // 0x1405d0d7c: shr r13, 0x20
    r13 = t80;

    // 0x1405d0d80: shr r13, cl
    r13 = t81;

    // 0x1405d0d83: xor rax, r14
    rax = t82;

    // 0x1405d0d86: imul rax, rbx
    rax = t83;

    // 0x1405d0d8a: xor r13, rdx
    r13 = t84;

    // 0x1405d0d8d: imul r13, r10
    r13 = t85;

    // 0x1405d0d91: xor r13, rax
    r13 = t86;

    // 0x1405d0d9e: xor rdx, r13
    rdx = t87;

    // 0x1405d0dab: mov rbx, r8
    rbx = v5703;

    // 0x1405d0dae: xor rbx, r10
    rbx = t88;

    // 0x1405d0db1: imul rbx, r10
    rbx = t89;

    // 0x1405d0db5: mov rcx, rbx
    rcx = v5836;

    // 0x1405d0db8: shr rcx, 0x3c
    rcx = t90;

    // 0x1405d0dbc: mov r14, rbx
    r14 = v5836;

    // 0x1405d0dbf: shr r14, 0x20
    r14 = t91;

    // 0x1405d0dc3: shr r14, cl
    r14 = t92;

    // 0x1405d0dc6: xor r14, rbx
    r14 = t93;

    // 0x1405d0dc9: imul r14, r10
    r14 = t94;

    // 0x1405d0dcd: xor r14, rax
    r14 = t95;

    // 0x1405d0dda: xor r13, r14
    r13 = t96;

    // 0x1405d0de7: mov rbx, r8
    rbx = v5703;

    // 0x1405d0dea: xor rbx, r10
    rbx = t97;

    // 0x1405d0ded: imul rbx, r10
    rbx = t98;

    // 0x1405d0df1: mov rcx, rbx
    rcx = v5903;

    // 0x1405d0df4: shr rcx, 0x3c
    rcx = t99;

    // 0x1405d0df8: mov r14, rbx
    r14 = v5903;

    // 0x1405d0dfb: shr r14, 0x20
    r14 = t100;

    // 0x1405d0dff: shr r14, cl
    r14 = t101;

    // 0x1405d0e02: or r13, rdx
    r13 = t102;

    // 0x1405d0e05: xor r14, rbx
    r14 = t103;

    // 0x1405d0e08: imul r14, r10
    r14 = t104;

    // 0x1405d0e0c: xor r14, rax
    r14 = t105;

    // 0x1405d0e19: xor rcx, r14
    rcx = t106;

    // 0x1405d0e1c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3779;

    // 0x1405d0e32: or rcx, r13
    rcx = t107;

    // 0x1405d0e35: sete dl
    rdx = t108;

    // 0x1405d0e38: mov r10, rdx
    r10 = v6008;

    // 0x1405d0e45: xor r8, rdx
    r8 = t109;

    // 0x1405d0e48: imul r8, rdx
    r8 = t110;

    // 0x1405d0e4c: mov rcx, r8
    rcx = v6021;

    // 0x1405d0e4f: shr rcx, 0x3c
    rcx = t111;

    // 0x1405d0e53: mov r13, r8
    r13 = v6021;

    // 0x1405d0e56: shr r13, 0x20
    r13 = t112;

    // 0x1405d0e5a: shr r13, cl
    r13 = t113;

    // 0x1405d0e5d: xor r13, r8
    r13 = t114;

    // 0x1405d0e60: imul r13, rdx
    r13 = t115;

    // 0x1405d0e64: xor r13, rax
    r13 = t116;

    // 0x1405d0e67: mov rax, rbx
    rax = v5966;

    // 0x1405d0e6d: mov rbx, r10
    rbx = v6070;

    // 0x1405d0e70: mov r14, qword ptr [rbp - 0x38]
    r14 = v4685;

    // 0x1405d0e81: mov r10, qword ptr [rbp - 0x20]
    r10 = v3859;

    // 0x1405d0e85: xor r10, rdx
    r10 = v6088;

    // 0x1405d0e8c: mov rcx, r10
    rcx = v6099;

    // 0x1405d0e93: mov rax, r10
    rax = v6099;

    // 0x1405d0eab: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3355;

    // 0x1405d0eaf: sub r13, rdx
    r13 = t117;

    // 0x1405d0eb2: mov rcx, r13
    rcx = v6148;

    // 0x1405d0eb5: sub rcx, r12
    rcx = t118;

    // 0x1405d0eb8: add rdx, r12
    rdx = t119;

    // 0x1405d0ebb: sub rax, rdx
    rax = t120;

    // 0x1405d0ebe: sub rcx, r9
    rcx = v6158;

    // 0x1405d0ec1: sub rax, r9
    rax = v6174;

    // 0x1405d0ec4: sub rcx, r11
    rcx = v6182;

    // 0x1405d0ed1: add rcx, rdx
    rcx = t121;

    // 0x1405d0ed8: mov r15, rbx
    r15 = v6077;

    // 0x1405d0ee2: sub rax, r11
    rax = v6190;

    // 0x1405d0ee5: sub rax, rcx
    rax = v6233;

    // 0x1405d0ef2: add rdx, rax
    rdx = t122;

    // 0x1405d0ef5: add rsi, qword ptr [rbp - 0x78]
    rsi = v3506;

    // 0x1405d0ef9: add rsi, rdi
    rsi = t123;

    // 0x1405d0efc: add rsi, r11
    rsi = v6267;

    // 0x1405d0eff: add rsi, rcx
    rsi = v6275;

    // 0x1405d0f0c: add rax, rsi
    rax = t124;

    // 0x1405d0f17: add rax, rdx
    rax = v6293;

    // 0x1405d0f28: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4847;

    // 0x1405d0f2f: mov rax, r10
    rax = v6337;

    // 0x1405d0f35: add rax, rax
    rax = v6341;

    // 0x1405d0f38: add rdi, r10
    rdi = v6335;

    // 0x1405d0f3b: mov r9, rdi
    r9 = v6356;

    // 0x1405d0f3e: sub rdi, rax
    rdi = v6356;

    // 0x1405d0f41: mov r11, r10
    r11 = v6337;

    // 0x1405d0f61: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3383;

    // 0x1405d0f68: imul rsi, rcx
    rsi = t125;

    // 0x1405d0f76: mov rdx, rcx
    rdx = v6401;

    // 0x1405d0f79: imul rdx, rax
    rdx = t126;

    // 0x1405d0f7d: mov r8, r10
    r8 = v6337;

    // 0x1405d0f84: mov rbx, r10
    rbx = v6337;

    // 0x1405d0fb3: add rdi, rdx
    rdi = t127;

    // 0x1405d0fb6: add rdi, r8
    rdi = t128;

    // 0x1405d0fbc: imul rax, rcx
    rax = t129;

    // 0x1405d0fc0: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4253;

    // 0x1405d0fc8: sub rdx, rdi
    rdx = v6411;

    // 0x1405d0fcb: mov r12, qword ptr [rbp - 0x40]
    r12 = v3409;

    // 0x1405d0fcf: lea r8, [rdx + r12]
    r8 = t130;

    // 0x1405d0fd3: mov r11, qword ptr [rbp - 0x18]
    r11 = v5499;

    // 0x1405d0fd7: imul r8, r11
    r8 = v6546;

    // 0x1405d0fdb: sub rax, rdi
    rax = v6526;

    // 0x1405d0fde: sub rax, r8
    rax = t131;

    // 0x1405d0fe1: sub rdx, r8
    rdx = t132;

    // 0x1405d0fe4: add rdx, r10
    rdx = v6570;

    // 0x1405d0fe7: add rdi, rsi
    rdi = v6403;

    // 0x1405d0fea: add rdi, r8
    rdi = t133;

    // 0x1405d0fed: mov r9, qword ptr [rbp - 0x28]
    r9 = v5550;

    // 0x1405d0ff1: or r9, qword ptr [rbp - 8]
    r9 = v5977;

    // 0x1405d0ff9: sub rdx, rax
    rdx = v6578;

    // 0x1405d0ffc: add rdi, rax
    rdi = v6594;

    // 0x1405d0fff: mov rax, r14
    rax = v6081;

    // 0x1405d1002: or rax, r15
    rax = v6220;

    // 0x1405d1009: add rdi, rdx
    rdi = v6623;

    // 0x1405d1016: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3396;

    // 0x1405d101d: imul rdx, rcx
    rdx = t134;

    // 0x1405d102b: mov r8, rcx
    r8 = v6654;

    // 0x1405d102e: imul r8, rsi
    r8 = t135;

    // 0x1405d1035: imul rsi, rcx
    rsi = t136;

    // 0x1405d1039: add r8, qword ptr [rbp - 0x68]
    r8 = t137;

    // 0x1405d103d: imul r8, r11
    r8 = v6679;

    // 0x1405d1041: add rdx, r8
    rdx = t138;

    // 0x1405d1044: sub rsi, r8
    rsi = t139;

    // 0x1405d1047: mov rcx, rax
    rcx = v6633;

    // 0x1405d104a: or rcx, r9
    rcx = v6604;

    // 0x1405d1055: add rsi, rdx
    rsi = v6691;

    // 0x1405d1058: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3325;

    // 0x1405d105f: or rcx, qword ptr [rbp - 0xe8]
    rcx = t140;

    // 0x1405d1070: mov r10, r12
    r10 = v6544;

    // 0x1405d107a: or rcx, qword ptr [rbp - 0xf0]
    rcx = t141;

    // 0x1405d1081: mov r11, qword ptr [rbp - 0x48]
    r11 = v3092;

    // 0x1405d1085: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6316;

    // 0x1405d1094: setne r8b
    r8 = t142;

    // 0x1405d1098: or r8, rbx
    r8 = v6807;

    // 0x1405d109b: mov r12, rbx
    r12 = v6530;

    // 0x1405d109e: imul r8, qword ptr [rbp - 0xb0]
    r8 = t143;

    // 0x1405d10b7: add rdx, r8
    rdx = t144;

    // 0x1405d10ba: sub rbx, r8
    rbx = t145;

    // 0x1405d10c7: mov r15, qword ptr [rbp - 0x60]
    r15 = v3863;

    // 0x1405d10ce: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2792;

    // 0x1405d10d5: mov r11, qword ptr [rbp - 0x50]
    r11 = v3487;

    // 0x1405d10d9: sub rdi, r11
    rdi = t146;

    // 0x1405d10dc: add rdi, rsi
    rdi = t147;

    // 0x1405d10df: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4709;

    // 0x1405d10e6: sub r14, r11
    r14 = t148;

    // 0x1405d10e9: mov rsi, r12
    rsi = v6816;

    // 0x1405d10f0: sub rdi, rsi
    rdi = v6874;

    // 0x1405d10f3: mov r8, rdi
    r8 = v6898;

    // 0x1405d1100: add rdi, r8
    rdi = t149;

    // 0x1405d1103: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5499;

    // 0x1405d1107: imul rdi, rcx
    rdi = v6910;

    // 0x1405d110b: add rdi, rsi
    rdi = v6920;

    // 0x1405d110e: add r11, rdi
    r11 = t150;

    // 0x1405d1115: sub r14, rdi
    r14 = t151;

    // 0x1405d1118: neg rdi
    rdi = t152;

    // 0x1405d111f: or r9, rcx
    r9 = v6918;

    // 0x1405d1122: mov r11, rcx
    r11 = v6918;

    // 0x1405d1125: mov rsi, rax
    rsi = v6633;

    // 0x1405d1128: or rsi, r9
    rsi = v6971;

    // 0x1405d112b: imul rbx, rsi
    rbx = v6843;

    // 0x1405d112f: add rbx, rdx
    rbx = t153;

    // 0x1405d1132: mov r10, qword ptr [rbp - 0x48]
    r10 = v3092;

    // 0x1405d113a: sub r14, rdi
    r14 = v6951;

    // 0x1405d1141: or rax, qword ptr [rbp - 8]
    rax = v5977;

    // 0x1405d1145: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2961;

    // 0x1405d1153: imul rcx, rdx
    rcx = t154;

    // 0x1405d115b: add rcx, rdx
    rcx = v7033;

    // 0x1405d116f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3435;

    // 0x1405d1176: imul rax, rcx
    rax = t155;

    // 0x1405d1184: mov r8, rcx
    r8 = v7066;

    // 0x1405d1187: imul r8, rdx
    r8 = t156;

    // 0x1405d118e: imul rdx, rcx
    rdx = t157;

    // 0x1405d1192: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3461;

    // 0x1405d1199: add r8, rbx
    r8 = t158;

    // 0x1405d119c: imul r8, r11
    r8 = v7093;

    // 0x1405d11a0: add rax, r8
    rax = t159;

    // 0x1405d11a3: sub rdx, r8
    rdx = t160;

    // 0x1405d11ab: add rdx, rax
    rdx = v7105;

    // 0x1405d11d9: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3448;

    // 0x1405d11e0: mov r8, rcx
    r8 = v7165;

    // 0x1405d11e7: add rdx, r8
    rdx = v7155;

    // 0x1405d1211: add r8, rdx
    r8 = v7204;

    // 0x1405d1214: sub rax, rdx
    rax = v7194;

    // 0x1405d1217: sub r11, rdx
    r11 = v7200;

    // 0x1405d121a: mov rdx, rax
    rdx = v7216;

    // 0x1405d1221: add r8, rdx
    r8 = v7234;

    // 0x1405d1224: sub r11, rdx
    r11 = v7224;

    // 0x1405d1227: sub rax, rdx
    rax = v7216;

    // 0x1405d122a: mov r15, qword ptr [rbp - 0x98]
    r15 = v6077;

    // 0x1405d1235: add r8, r11
    r8 = v7264;

    // 0x1405d1238: sub rax, r11
    rax = v7254;

    // 0x1405d123b: mov r12, qword ptr [rbp - 0x38]
    r12 = v6081;

    // 0x1405d1243: add rax, r8
    rax = v7268;

    // 0x1405d1257: imul rax, qword ptr [rbp - 0x68]
    rax = t161;

    // 0x1405d125c: imul rax, rsi
    rax = v7311;

    // 0x1405d1260: add rax, qword ptr [rbp - 0x120]
    rax = t162;

    // 0x1405d1278: imul rax, rsi
    rax = v7338;

    // 0x1405d1289: imul rdx, rbx
    rdx = v7091;

    // 0x1405d129e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3474;

    // 0x1405d12a5: imul rsi, rcx
    rsi = t163;

    // 0x1405d12b3: mov r8, qword ptr [rbp - 0x30]
    r8 = v4253;

    // 0x1405d12db: add r11, rsi
    r11 = v7373;

    // 0x1405d12f6: imul r8, rcx
    r8 = t164;

    // 0x1405d1304: imul rbx, rcx
    rbx = t165;

    // 0x1405d1308: add r8, rsi
    r8 = v7417;

    // 0x1405d130b: add rbx, rsi
    rbx = v7423;

    // 0x1405d130e: imul r9, r8
    r9 = v7427;

    // 0x1405d1312: add r11, r9
    r11 = t166;

    // 0x1405d1315: sub rbx, r9
    rbx = t167;

    // 0x1405d1318: sub r8, r9
    r8 = t168;

    // 0x1405d131b: mov r10, r15
    r10 = v7262;

    // 0x1405d1322: add r11, rbx
    r11 = v7447;

    // 0x1405d1325: sub r8, rbx
    r8 = v7463;

    // 0x1405d1328: mov rbx, r12
    rbx = v7284;

    // 0x1405d132f: add r8, r11
    r8 = v7477;

    // 0x1405d1332: mov r12, qword ptr [rbp - 0x48]
    r12 = v3092;

    // 0x1405d133e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6932;

    // 0x1405d1342: add rcx, rdi
    rcx = v7520;

    // 0x1405d1345: add r14, rcx
    r14 = v7522;

    // 0x1405d135a: add rsi, qword ptr [rbp - 0xb8]
    rsi = t169;

    // 0x1405d1361: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5550;

    // 0x1405d1369: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5472;

    // 0x1405d1370: sub r8, rsi
    r8 = v7565;

    // 0x1405d137d: add rdi, r8
    rdi = t170;

    // 0x1405d1380: mov r9, qword ptr [rbp - 8]
    r9 = v5977;

    // 0x1405d1388: sub r13, rsi
    r13 = v6148;

    // 0x1405d138b: sub r13, rdi
    r13 = v7591;

    // 0x1405d1398: add r13, r8
    r13 = t171;

    // 0x1405d139b: add rsi, qword ptr [rbp - 0x78]
    rsi = v3506;

    // 0x1405d139f: add rsi, rdi
    rsi = v7617;

    // 0x1405d13ac: add rdi, rsi
    rdi = t172;

    // 0x1405d13b3: add rdi, r13
    rdi = v7635;

    // 0x1405d13c8: add rsi, rdx
    rsi = v7666;

    // 0x1405d13cb: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7668;

    // 0x1405d13e4: sub rdx, rdi
    rdx = v7680;

    // 0x1405d13f8: sub rdx, r8
    rdx = v7702;

    // 0x1405d13ff: sub rdx, r10
    rdx = v7724;

    // 0x1405d1413: add rax, qword ptr [rbp - 0x80]
    rax = v3422;

    // 0x1405d141a: add rax, rdi
    rax = v7766;

    // 0x1405d141d: add rax, r8
    rax = v7774;

    // 0x1405d1420: add rax, r10
    rax = v7782;

    // 0x1405d1423: add rax, r9
    rax = v7790;

    // 0x1405d1433: add rdx, qword ptr [rbp - 0x10]
    rdx = t173;

    // 0x1405d143e: pop rbp
    rbp = v2057;

    // 0x140475f43: mov rsp, r12
    rsp = v7507;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6644;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6731;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6993;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7045;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7125;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7290;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7319;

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
    rbx = v7354;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7499;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7530;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003c5bf: mov r14, r8
    r14 = v7856;

    // 0x14003c5c2: mov rsi, rdx
    rsi = v7906;

    // 0x14003c5c5: mov r15, rcx
    r15 = v7850;

    // 0x14003c5d2: mov rdx, r9
    rdx = v7880;

    // 0x14003c5d5: imul rdx, rax
    rdx = t174;

    // 0x14003c5d9: mov rdi, rdx
    rdi = v8042;

    // 0x14003c5dc: shr rdi, 0x20
    rdi = t175;

    // 0x14003c5e0: mov rcx, rdx
    rcx = v8042;

    // 0x14003c5e3: shr rcx, 0x3c
    rcx = t176;

    // 0x14003c5e7: shr rdi, cl
    rdi = t177;

    // 0x14003c5f4: xor rdi, rdx
    rdi = t178;

    // 0x14003c5f7: imul rdi, rax
    rdi = t179;

    // 0x14003c5fb: xor rdi, r9
    rdi = t180;

    // 0x14003c60f: imul rax, rdi
    rax = t181;

    // 0x14003c61d: xor rdx, rax
    rdx = t182;

    // 0x14003c620: imul rdx, r15
    rdx = t183;

    // 0x14003c62e: imul rax, rdi
    rax = t184;

    // 0x14003c63c: xor rbp, r9
    rbp = t185;

    // 0x14003c63f: xor rbp, rax
    rbp = t186;

    // 0x14003c642: imul r12, rdi
    r12 = t187;

    // 0x14003c64d: sub rax, r12
    rax = t188;

    // 0x14003c650: mov rcx, rbp
    rcx = v8140;

    // 0x14003c653: mov r8, rsi
    r8 = v8034;

    // 0x14003c656: call rax
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t189;
    *(uint8_t*)0x7fff001fee4e = t190;
    *(uint8_t*)0x7fff001fee4d = t191;
    *(uint8_t*)0x7fff001fee4c = t192;
    *(uint8_t*)0x7fff001fee4b = t193;
    *(uint8_t*)0x7fff001fee4a = t194;
    *(uint8_t*)0x7fff001fee49 = t195;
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
    *(uint8_t*)0x7fff001fee77 = t196;
    *(uint8_t*)0x7fff001fee76 = t197;
    *(uint8_t*)0x7fff001fee75 = t198;
    *(uint8_t*)0x7fff001fee74 = t199;
    *(uint8_t*)0x7fff001fee73 = t200;
    *(uint8_t*)0x7fff001fee72 = t201;
    *(uint8_t*)0x7fff001fee71 = t202;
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
    *(uint8_t*)0x7fff001fee97 = t203;
    *(uint8_t*)0x7fff001fee96 = t204;
    *(uint8_t*)0x7fff001fee95 = t205;
    *(uint8_t*)0x7fff001fee94 = t206;
    *(uint8_t*)0x7fff001fee93 = t207;
    *(uint8_t*)0x7fff001fee92 = t208;
    *(uint8_t*)0x7fff001fee91 = t209;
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
    *(uint8_t*)0x7fff001feecf = t210;
    *(uint8_t*)0x7fff001feece = t211;
    *(uint8_t*)0x7fff001feecd = t212;
    *(uint8_t*)0x7fff001feecc = t213;
    *(uint8_t*)0x7fff001feecb = t214;
    *(uint8_t*)0x7fff001feeca = t215;
    *(uint8_t*)0x7fff001feec9 = t216;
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
    *(uint8_t*)0x7fff001fee27 = t217;
    *(uint8_t*)0x7fff001fee26 = t218;
    *(uint8_t*)0x7fff001fee25 = t219;
    *(uint8_t*)0x7fff001fee24 = t220;
    *(uint8_t*)0x7fff001fee23 = t221;
    *(uint8_t*)0x7fff001fee22 = t222;
    *(uint8_t*)0x7fff001fee21 = t223;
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
    *(uint8_t*)0x7fff001fef2f = t224;
    *(uint8_t*)0x7fff001fef2e = t225;
    *(uint8_t*)0x7fff001fef2d = t226;
    *(uint8_t*)0x7fff001fef2c = t227;
    *(uint8_t*)0x7fff001fef2b = t228;
    *(uint8_t*)0x7fff001fef2a = t229;
    *(uint8_t*)0x7fff001fef29 = t230;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t231;
    *(uint8_t*)0x7fff001fef3e = t232;
    *(uint8_t*)0x7fff001fef3d = t233;
    *(uint8_t*)0x7fff001fef3c = t234;
    *(uint8_t*)0x7fff001fef3b = t235;
    *(uint8_t*)0x7fff001fef3a = t236;
    *(uint8_t*)0x7fff001fef39 = t237;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t238;
    *(uint8_t*)0x7fff001fef46 = t239;
    *(uint8_t*)0x7fff001fef45 = t240;
    *(uint8_t*)0x7fff001fef44 = t241;
    *(uint8_t*)0x7fff001fef43 = t242;
    *(uint8_t*)0x7fff001fef42 = t243;
    *(uint8_t*)0x7fff001fef41 = t244;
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
    *(uint8_t*)0x7fff001fef67 = t245;
    *(uint8_t*)0x7fff001fef66 = t246;
    *(uint8_t*)0x7fff001fef65 = t247;
    *(uint8_t*)0x7fff001fef64 = t248;
    *(uint8_t*)0x7fff001fef63 = t249;
    *(uint8_t*)0x7fff001fef62 = t250;
    *(uint8_t*)0x7fff001fef61 = t251;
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
    *(uint8_t*)0x7fff001fef97 = t252;
    *(uint8_t*)0x7fff001fef96 = t253;
    *(uint8_t*)0x7fff001fef95 = t254;
    *(uint8_t*)0x7fff001fef94 = t255;
    *(uint8_t*)0x7fff001fef93 = t256;
    *(uint8_t*)0x7fff001fef92 = t257;
    *(uint8_t*)0x7fff001fef91 = t258;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t259;
    *(uint8_t*)0x7fff001fef9e = t260;
    *(uint8_t*)0x7fff001fef9d = t261;
    *(uint8_t*)0x7fff001fef9c = t262;
    *(uint8_t*)0x7fff001fef9b = t263;
    *(uint8_t*)0x7fff001fef9a = t264;
    *(uint8_t*)0x7fff001fef99 = t265;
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
    *(uint8_t*)0x7fff001fefb7 = t266;
    *(uint8_t*)0x7fff001fefb6 = t267;
    *(uint8_t*)0x7fff001fefb5 = t268;
    *(uint8_t*)0x7fff001fefb4 = t269;
    *(uint8_t*)0x7fff001fefb3 = t270;
    *(uint8_t*)0x7fff001fefb2 = t271;
    *(uint8_t*)0x7fff001fefb1 = t272;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f523c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b072b1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b072c2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405d0372: push rbp
    *(uint8_t*)0x7fff001fee37 = t245;
    *(uint8_t*)0x7fff001fee36 = t246;
    *(uint8_t*)0x7fff001fee35 = t247;
    *(uint8_t*)0x7fff001fee34 = t248;
    *(uint8_t*)0x7fff001fee33 = t249;
    *(uint8_t*)0x7fff001fee32 = t250;
    *(uint8_t*)0x7fff001fee31 = t251;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405d038d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t273;
    *(uint8_t*)0x7fff001fedce = t274;
    *(uint8_t*)0x7fff001fedcd = t275;
    *(uint8_t*)0x7fff001fedcc = t276;
    *(uint8_t*)0x7fff001fedcb = t277;
    *(uint8_t*)0x7fff001fedca = t278;
    *(uint8_t*)0x7fff001fedc9 = t279;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1405d03b4: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t280;
    *(uint8_t*)0x7fff001fed16 = t281;
    *(uint8_t*)0x7fff001fed15 = t282;
    *(uint8_t*)0x7fff001fed14 = t283;
    *(uint8_t*)0x7fff001fed13 = t284;
    *(uint8_t*)0x7fff001fed12 = t285;
    *(uint8_t*)0x7fff001fed11 = t286;
    *(uint64_t*)0x7fff001fed10 = v2820;

    // 0x1405d03bb: and edx, 1
    *(bytes<0>*)<sym> = t287;

    // 0x1405d03e9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x87ad51a05e405a2;

    // 0x1405d03f3: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2886;

    // 0x1405d04c9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t288;
    *(uint8_t*)0x7fff001fed4e = t289;
    *(uint8_t*)0x7fff001fed4d = t290;
    *(uint8_t*)0x7fff001fed4c = t291;
    *(uint8_t*)0x7fff001fed4b = t292;
    *(uint8_t*)0x7fff001fed4a = t293;
    *(uint8_t*)0x7fff001fed49 = t294;
    *(uint64_t*)0x7fff001fed48 = v3140;

    // 0x1405d04da: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t295;
    *(uint8_t*)0x7fff001fedc6 = t296;
    *(uint8_t*)0x7fff001fedc5 = t297;
    *(uint8_t*)0x7fff001fedc4 = t298;
    *(uint8_t*)0x7fff001fedc3 = t299;
    *(uint8_t*)0x7fff001fedc2 = t300;
    *(uint8_t*)0x7fff001fedc1 = t301;
    *(uint64_t*)0x7fff001fedc0 = v2961;

    // 0x1405d0510: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t302;
    *(uint8_t*)0x7fff001fed46 = t303;
    *(uint8_t*)0x7fff001fed45 = t304;
    *(uint8_t*)0x7fff001fed44 = t305;
    *(uint8_t*)0x7fff001fed43 = t306;
    *(uint8_t*)0x7fff001fed42 = t307;
    *(uint8_t*)0x7fff001fed41 = t308;
    *(uint64_t*)0x7fff001fed40 = v3231;

    // 0x1405d055b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t309;
    *(uint8_t*)0x7fff001fed56 = t310;
    *(uint8_t*)0x7fff001fed55 = t311;
    *(uint8_t*)0x7fff001fed54 = t312;
    *(uint8_t*)0x7fff001fed53 = t313;
    *(uint8_t*)0x7fff001fed52 = t314;
    *(uint8_t*)0x7fff001fed51 = t315;
    *(uint64_t*)0x7fff001fed50 = v3325;

    // 0x1405d056a: and ecx, ebx
    *(bytes<0>*)<sym> = t316;

    // 0x1405d0573: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t317;
    *(uint8_t*)0x7fff001fee26 = t318;
    *(uint8_t*)0x7fff001fee25 = t319;
    *(uint8_t*)0x7fff001fee24 = t320;
    *(uint8_t*)0x7fff001fee23 = t321;
    *(uint8_t*)0x7fff001fee22 = t322;
    *(uint8_t*)0x7fff001fee21 = t323;
    *(uint64_t*)0x7fff001fee20 = v3355;

    // 0x1405d0577: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v3092;

    // 0x1405d057f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t324;
    *(uint8_t*)0x7fff001fed66 = t325;
    *(uint8_t*)0x7fff001fed65 = t326;
    *(uint8_t*)0x7fff001fed64 = t327;
    *(uint8_t*)0x7fff001fed63 = t328;
    *(uint8_t*)0x7fff001fed62 = t329;
    *(uint8_t*)0x7fff001fed61 = t330;
    *(uint64_t*)0x7fff001fed60 = v3383;

    // 0x1405d058a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t331;
    *(uint8_t*)0x7fff001fed5e = t332;
    *(uint8_t*)0x7fff001fed5d = t333;
    *(uint8_t*)0x7fff001fed5c = t334;
    *(uint8_t*)0x7fff001fed5b = t335;
    *(uint8_t*)0x7fff001fed5a = t336;
    *(uint8_t*)0x7fff001fed59 = t337;
    *(uint64_t*)0x7fff001fed58 = v3396;

    // 0x1405d0595: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v3409;

    // 0x1405d05a0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3422;

    // 0x1405d05ab: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t338;
    *(uint8_t*)0x7fff001fed36 = t339;
    *(uint8_t*)0x7fff001fed35 = t340;
    *(uint8_t*)0x7fff001fed34 = t341;
    *(uint8_t*)0x7fff001fed33 = t342;
    *(uint8_t*)0x7fff001fed32 = t343;
    *(uint8_t*)0x7fff001fed31 = t344;
    *(uint64_t*)0x7fff001fed30 = v3435;

    // 0x1405d05b9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3448;

    // 0x1405d05c7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t345;
    *(uint8_t*)0x7fff001fed2e = t346;
    *(uint8_t*)0x7fff001fed2d = t347;
    *(uint8_t*)0x7fff001fed2c = t348;
    *(uint8_t*)0x7fff001fed2b = t349;
    *(uint8_t*)0x7fff001fed2a = t350;
    *(uint8_t*)0x7fff001fed29 = t351;
    *(uint64_t*)0x7fff001fed28 = v3461;

    // 0x1405d05d5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t352;
    *(uint8_t*)0x7fff001fed1e = t353;
    *(uint8_t*)0x7fff001fed1d = t354;
    *(uint8_t*)0x7fff001fed1c = t355;
    *(uint8_t*)0x7fff001fed1b = t356;
    *(uint8_t*)0x7fff001fed1a = t357;
    *(uint8_t*)0x7fff001fed19 = t358;
    *(uint64_t*)0x7fff001fed18 = v3474;

    // 0x1405d05e3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t359;
    *(uint8_t*)0x7fff001fede6 = t360;
    *(uint8_t*)0x7fff001fede5 = t361;
    *(uint8_t*)0x7fff001fede4 = t362;
    *(uint8_t*)0x7fff001fede3 = t363;
    *(uint8_t*)0x7fff001fede2 = t364;
    *(uint8_t*)0x7fff001fede1 = t365;
    *(uint64_t*)0x7fff001fede0 = v3487;

    // 0x1405d05fb: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t366;
    *(uint8_t*)0x7fff001fedbe = t367;
    *(uint8_t*)0x7fff001fedbd = t368;
    *(uint8_t*)0x7fff001fedbc = t369;
    *(uint8_t*)0x7fff001fedbb = t370;
    *(uint8_t*)0x7fff001fedba = t371;
    *(uint8_t*)0x7fff001fedb9 = t372;
    *(uint64_t*)0x7fff001fedb8 = v3506;

    // 0x1405d0617: cmp r8, 0x50
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d0660: cmp rsi, 0x48
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d0688: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3627;

    // 0x1405d06bc: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x8c50051ff9fba9fa;

    // 0x1405d06c3: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3779;

    // 0x1405d0729: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x1405d0746: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x80;
    *(uint8_t*)0x7fff001fedd6 = 0x27;
    *(uint8_t*)0x7fff001fedd5 = 0x54;
    *(uint8_t*)0x7fff001fedd4 = 0x4a;
    *(uint8_t*)0x7fff001fedd3 = 0x18;
    *(uint8_t*)0x7fff001fedd2 = 0x90;
    *(uint8_t*)0x7fff001fedd1 = 0x2f;
    *(uint64_t*)0x7fff001fedd0 = v3863;

    // 0x1405d0750: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3921;

    // 0x1405d0846: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb4359a118207b70c;

    // 0x1405d0854: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4253;

    // 0x1405d08dd: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3859;

    // 0x1405d0910: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x1f;
    *(uint8_t*)0x7fff001fed8e = 0xe2;
    *(uint8_t*)0x7fff001fed8d = 0xd5;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0xc0;
    *(uint8_t*)0x7fff001fed8a = 0x7a;
    *(uint8_t*)0x7fff001fed89 = 0x47;
    *(uint64_t*)0x7fff001fed88 = v4396;

    // 0x1405d0939: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v4513;

    // 0x1405d098e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc5aefa33a8c64b19;

    // 0x1405d09b4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7c;
    *(uint8_t*)0x7fff001fed86 = 0xed;
    *(uint8_t*)0x7fff001fed85 = 0x22;
    *(uint8_t*)0x7fff001fed84 = 0xbb;
    *(uint8_t*)0x7fff001fed83 = 0x14;
    *(uint8_t*)0x7fff001fed82 = 0x79;
    *(uint8_t*)0x7fff001fed81 = 0x24;
    *(uint64_t*)0x7fff001fed80 = v4655;

    // 0x1405d09d7: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4709;

    // 0x1405d0a2f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4685;

    // 0x1405d0a54: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4847;

    // 0x1405d0b69: mov qword ptr [rax + rbx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v5104;

    // 0x1405d0c7e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t373;
    *(uint8_t*)0x7fff001fed76 = t374;
    *(uint8_t*)0x7fff001fed75 = t375;
    *(uint8_t*)0x7fff001fed74 = t376;
    *(uint8_t*)0x7fff001fed73 = t377;
    *(uint8_t*)0x7fff001fed72 = t378;
    *(uint8_t*)0x7fff001fed71 = t379;
    *(uint64_t*)0x7fff001fed70 = v5472;

    // 0x1405d0c92: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5499;

    // 0x1405d0cbb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5550;

    // 0x1405d0cf1: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t380;
    *(uint8_t*)0x7fff001fed7e = t381;
    *(uint8_t*)0x7fff001fed7d = t382;
    *(uint8_t*)0x7fff001fed7c = t383;
    *(uint8_t*)0x7fff001fed7b = t384;
    *(uint8_t*)0x7fff001fed7a = t385;
    *(uint8_t*)0x7fff001fed79 = t386;
    *(uint64_t*)0x7fff001fed78 = v5628;

    // 0x1405d0e28: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5977;

    // 0x1405d0edb: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6077;

    // 0x1405d0f13: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6081;

    // 0x1405d0f1a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
    *(uint64_t*)0x7fff001fee20 = v6316;

    // 0x1405d0f94: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d0f9e: cmp r9, r11
    *(bytes<0>*)<sym> = v6385;

    // 0x1405d104d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6709;

    // 0x1405d1089: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t394;
    *(uint8_t*)0x7fff001fee46 = t395;
    *(uint8_t*)0x7fff001fee45 = t396;
    *(uint8_t*)0x7fff001fee44 = t397;
    *(uint8_t*)0x7fff001fee43 = t398;
    *(uint8_t*)0x7fff001fee42 = t399;
    *(uint8_t*)0x7fff001fee41 = t400;
    *(uint64_t*)0x7fff001fee40 = v6772;

    // 0x1405d108c: mov qword ptr [r11 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t401;
    *(uint8_t*)0x7fff001fee4e = t402;
    *(uint8_t*)0x7fff001fee4d = t403;
    *(uint8_t*)0x7fff001fee4c = t404;
    *(uint8_t*)0x7fff001fee4b = t405;
    *(uint8_t*)0x7fff001fee4a = t406;
    *(uint8_t*)0x7fff001fee49 = t407;
    *(uint64_t*)0x7fff001fee48 = v6644;

    // 0x1405d1090: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t408;
    *(uint8_t*)0x7fff001fee76 = t409;
    *(uint8_t*)0x7fff001fee75 = t410;
    *(uint8_t*)0x7fff001fee74 = t411;
    *(uint8_t*)0x7fff001fee73 = t412;
    *(uint8_t*)0x7fff001fee72 = t413;
    *(uint8_t*)0x7fff001fee71 = t414;
    *(uint64_t*)0x7fff001fee70 = v6731;

    // 0x1405d1111: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t415;
    *(uint8_t*)0x7fff001fede6 = t416;
    *(uint8_t*)0x7fff001fede5 = t417;
    *(uint8_t*)0x7fff001fede4 = t418;
    *(uint8_t*)0x7fff001fede3 = t419;
    *(uint8_t*)0x7fff001fede2 = t420;
    *(uint8_t*)0x7fff001fede1 = t421;
    *(uint64_t*)0x7fff001fede0 = v6932;

    // 0x1405d1136: mov qword ptr [r10 + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = t422;
    *(uint8_t*)0x7fff001fee8e = t423;
    *(uint8_t*)0x7fff001fee8d = t424;
    *(uint8_t*)0x7fff001fee8c = t425;
    *(uint8_t*)0x7fff001fee8b = t426;
    *(uint8_t*)0x7fff001fee8a = t427;
    *(uint8_t*)0x7fff001fee89 = t428;
    *(uint64_t*)0x7fff001fee88 = v6993;

    // 0x1405d115e: mov qword ptr [r10 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t429;
    *(uint8_t*)0x7fff001feece = t430;
    *(uint8_t*)0x7fff001feecd = t431;
    *(uint8_t*)0x7fff001feecc = t432;
    *(uint8_t*)0x7fff001feecb = t433;
    *(uint8_t*)0x7fff001feeca = t434;
    *(uint8_t*)0x7fff001feec9 = t435;
    *(uint64_t*)0x7fff001feec8 = v7045;

    // 0x1405d11ae: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t436;
    *(uint8_t*)0x7fff001fef2e = t437;
    *(uint8_t*)0x7fff001fef2d = t438;
    *(uint8_t*)0x7fff001fef2c = t439;
    *(uint8_t*)0x7fff001fef2b = t440;
    *(uint8_t*)0x7fff001fef2a = t441;
    *(uint8_t*)0x7fff001fef29 = t442;
    *(uint64_t*)0x7fff001fef28 = v7125;

    // 0x1405d1246: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7290;

    // 0x1405d1267: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t443;
    *(uint8_t*)0x7fff001fef3e = t444;
    *(uint8_t*)0x7fff001fef3d = t445;
    *(uint8_t*)0x7fff001fef3c = t446;
    *(uint8_t*)0x7fff001fef3b = t447;
    *(uint8_t*)0x7fff001fef3a = t448;
    *(uint8_t*)0x7fff001fef39 = t449;
    *(uint64_t*)0x7fff001fef38 = v7319;

    // 0x1405d128d: mov qword ptr [r10 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t450;
    *(uint8_t*)0x7fff001fef96 = t451;
    *(uint8_t*)0x7fff001fef95 = t452;
    *(uint8_t*)0x7fff001fef94 = t453;
    *(uint8_t*)0x7fff001fef93 = t454;
    *(uint8_t*)0x7fff001fef92 = t455;
    *(uint8_t*)0x7fff001fef91 = t456;
    *(uint64_t*)0x7fff001fef90 = v7354;

    // 0x1405d1336: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t457;
    *(uint8_t*)0x7fff001fef9e = t458;
    *(uint8_t*)0x7fff001fef9d = t459;
    *(uint8_t*)0x7fff001fef9c = t460;
    *(uint8_t*)0x7fff001fef9b = t461;
    *(uint8_t*)0x7fff001fef9a = t462;
    *(uint8_t*)0x7fff001fef99 = t463;
    *(uint64_t*)0x7fff001fef98 = v7499;

    // 0x1405d1348: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t464;
    *(uint8_t*)0x7fff001fefb6 = t465;
    *(uint8_t*)0x7fff001fefb5 = t466;
    *(uint8_t*)0x7fff001fefb4 = t467;
    *(uint8_t*)0x7fff001fefb3 = t468;
    *(uint8_t*)0x7fff001fefb2 = t469;
    *(uint8_t*)0x7fff001fefb1 = t470;
    *(uint64_t*)0x7fff001fefb0 = v7530;

    // 0x1405d13b6: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t471;
    *(uint8_t*)0x7fff001fefde = t472;
    *(uint8_t*)0x7fff001fefdd = t473;
    *(uint8_t*)0x7fff001fefdc = t474;
    *(uint8_t*)0x7fff001fefdb = t475;
    *(uint8_t*)0x7fff001fefda = t476;
    *(uint8_t*)0x7fff001fefd9 = t477;
    *(uint64_t*)0x7fff001fefd8 = v7647;

    // 0x140475f46: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x140475f4b;

    // 0x140475f53: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x5f;
    *(uint64_t*)0x7fff001feff8 = 0x140475f57;

    // 0x14003c5af: push r15
    *(uint8_t*)0x7fff001feff7 = t478;
    *(uint8_t*)0x7fff001feff6 = t479;
    *(uint8_t*)0x7fff001feff5 = t480;
    *(uint8_t*)0x7fff001feff4 = t481;
    *(uint8_t*)0x7fff001feff3 = t482;
    *(uint8_t*)0x7fff001feff2 = t483;
    *(uint8_t*)0x7fff001feff1 = t484;
    *(uint64_t*)0x7fff001feff0 = v7886;

    // 0x14003c5b1: push r14
    *(uint8_t*)0x7fff001fefef = t485;
    *(uint8_t*)0x7fff001fefee = t486;
    *(uint8_t*)0x7fff001fefed = t487;
    *(uint8_t*)0x7fff001fefec = t488;
    *(uint8_t*)0x7fff001fefeb = t489;
    *(uint8_t*)0x7fff001fefea = t490;
    *(uint8_t*)0x7fff001fefe9 = t491;
    *(uint64_t*)0x7fff001fefe8 = v7862;

    // 0x14003c5b3: push r13
    *(uint8_t*)0x7fff001fefe7 = t492;
    *(uint8_t*)0x7fff001fefe6 = t493;
    *(uint8_t*)0x7fff001fefe5 = t494;
    *(uint8_t*)0x7fff001fefe4 = t495;
    *(uint8_t*)0x7fff001fefe3 = t496;
    *(uint8_t*)0x7fff001fefe2 = t497;
    *(uint8_t*)0x7fff001fefe1 = t498;
    *(uint64_t*)0x7fff001fefe0 = v7884;

    // 0x14003c5b5: push r12
    *(uint8_t*)0x7fff001fefdf = t499;
    *(uint8_t*)0x7fff001fefde = t500;
    *(uint8_t*)0x7fff001fefdd = t501;
    *(uint8_t*)0x7fff001fefdc = t502;
    *(uint8_t*)0x7fff001fefdb = t503;
    *(uint8_t*)0x7fff001fefda = t504;
    *(uint8_t*)0x7fff001fefd9 = t505;
    *(uint64_t*)0x7fff001fefd8 = v7860;

    // 0x14003c5b7: push rsi
    *(uint8_t*)0x7fff001fefd7 = t506;
    *(uint8_t*)0x7fff001fefd6 = t507;
    *(uint8_t*)0x7fff001fefd5 = t508;
    *(uint8_t*)0x7fff001fefd4 = t509;
    *(uint8_t*)0x7fff001fefd3 = t510;
    *(uint8_t*)0x7fff001fefd2 = t511;
    *(uint8_t*)0x7fff001fefd1 = t512;
    *(uint64_t*)0x7fff001fefd0 = v7870;

    // 0x14003c5b8: push rdi
    *(uint8_t*)0x7fff001fefcf = t513;
    *(uint8_t*)0x7fff001fefce = t514;
    *(uint8_t*)0x7fff001fefcd = t515;
    *(uint8_t*)0x7fff001fefcc = t516;
    *(uint8_t*)0x7fff001fefcb = t517;
    *(uint8_t*)0x7fff001fefca = t518;
    *(uint8_t*)0x7fff001fefc9 = t519;
    *(uint64_t*)0x7fff001fefc8 = v7902;

    // 0x14003c5b9: push rbp
    *(uint8_t*)0x7fff001fefc7 = t520;
    *(uint8_t*)0x7fff001fefc6 = t521;
    *(uint8_t*)0x7fff001fefc5 = t522;
    *(uint8_t*)0x7fff001fefc4 = t523;
    *(uint8_t*)0x7fff001fefc3 = t524;
    *(uint8_t*)0x7fff001fefc2 = t525;
    *(uint8_t*)0x7fff001fefc1 = t526;
    *(uint64_t*)0x7fff001fefc0 = v7892;

    // 0x14003c5ba: push rbx
    *(uint8_t*)0x7fff001fefbf = t527;
    *(uint8_t*)0x7fff001fefbe = t528;
    *(uint8_t*)0x7fff001fefbd = t529;
    *(uint8_t*)0x7fff001fefbc = t530;
    *(uint8_t*)0x7fff001fefbb = t531;
    *(uint8_t*)0x7fff001fefba = t532;
    *(uint8_t*)0x7fff001fefb9 = t533;
    *(uint64_t*)0x7fff001fefb8 = v7900;

    // 0x14003c600: mov byte ptr [rsi], al
    *(uint8_t*)0x7fff001ff120 = 0x0;

    // 0x14003c602: mov byte ptr [rsi + 0x1f], al
    *(uint8_t*)0x7fff001ff13f = 0x0;

    // 0x14003c656: call rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x3;
    *(uint8_t*)0x7fff001fef39 = 0xc6;
    *(uint64_t*)0x7fff001fef38 = 0x14003c658;

    // 0x18019e1e3c56cabd: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t534;
    *(uint8_t*)0x18019e1e3c56cabd = t534;

    // 0x18019e1e3c56cabf: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t535;
    *(uint8_t*)0x18019e1e3c56cabd = t535;

    // 0x18019e1e3c56cac1: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t536;
    *(uint8_t*)0x18019e1e3c56cabd = t536;

    // 0x18019e1e3c56cac3: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t537;
    *(uint8_t*)0x18019e1e3c56cabd = t537;

    // 0x18019e1e3c56cac5: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t538;
    *(uint8_t*)0x18019e1e3c56cabd = t538;

    // 0x18019e1e3c56cac7: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t539;
    *(uint8_t*)0x18019e1e3c56cabd = t539;

    // 0x18019e1e3c56cac9: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t540;
    *(uint8_t*)0x18019e1e3c56cabd = t540;

    // 0x18019e1e3c56cacb: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t541;
    *(uint8_t*)0x18019e1e3c56cabd = t541;

    // 0x18019e1e3c56cacd: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t542;
    *(uint8_t*)0x18019e1e3c56cabd = t542;

    // 0x18019e1e3c56cacf: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t543;
    *(uint8_t*)0x18019e1e3c56cabd = t543;

    // 0x18019e1e3c56cad1: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t544;
    *(uint8_t*)0x18019e1e3c56cabd = t544;

    // 0x18019e1e3c56cad3: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t545;
    *(uint8_t*)0x18019e1e3c56cabd = t545;

    // 0x18019e1e3c56cad5: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t546;
    *(uint8_t*)0x18019e1e3c56cabd = t546;

    // 0x18019e1e3c56cad7: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t547;
    *(uint8_t*)0x18019e1e3c56cabd = t547;

    // 0x18019e1e3c56cad9: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t548;
    *(uint8_t*)0x18019e1e3c56cabd = t548;

    // 0x18019e1e3c56cadb: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t549;
    *(uint8_t*)0x18019e1e3c56cabd = t549;

    // 0x18019e1e3c56cadd: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t550;
    *(uint8_t*)0x18019e1e3c56cabd = t550;

    // 0x18019e1e3c56cadf: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t551;
    *(uint8_t*)0x18019e1e3c56cabd = t551;

    // 0x18019e1e3c56cae1: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t552;
    *(uint8_t*)0x18019e1e3c56cabd = t552;

    // 0x18019e1e3c56cae3: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t553;
    *(uint8_t*)0x18019e1e3c56cabd = t553;

    // 0x18019e1e3c56cae5: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t554;
    *(uint8_t*)0x18019e1e3c56cabd = t554;

    // 0x18019e1e3c56cae7: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t555;
    *(uint8_t*)0x18019e1e3c56cabd = t555;

    // 0x18019e1e3c56cae9: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t556;
    *(uint8_t*)0x18019e1e3c56cabd = t556;

    // 0x18019e1e3c56caeb: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t557;
    *(uint8_t*)0x18019e1e3c56cabd = t557;

    // 0x18019e1e3c56caed: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t558;
    *(uint8_t*)0x18019e1e3c56cabd = t558;

    // 0x18019e1e3c56caef: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t559;
    *(uint8_t*)0x18019e1e3c56cabd = t559;

    // 0x18019e1e3c56caf1: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t560;
    *(uint8_t*)0x18019e1e3c56cabd = t560;

    // 0x18019e1e3c56caf3: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t561;
    *(uint8_t*)0x18019e1e3c56cabd = t561;

    // 0x18019e1e3c56caf5: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t562;
    *(uint8_t*)0x18019e1e3c56cabd = t562;

    // 0x18019e1e3c56caf7: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t563;
    *(uint8_t*)0x18019e1e3c56cabd = t563;

    // 0x18019e1e3c56caf9: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t564;
    *(uint8_t*)0x18019e1e3c56cabd = t564;

    // 0x18019e1e3c56cafb: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t565;
    *(uint8_t*)0x18019e1e3c56cabd = t565;

    // 0x18019e1e3c56cafd: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t566;
    *(uint8_t*)0x18019e1e3c56cabd = t566;

    // 0x18019e1e3c56caff: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t567;
    *(uint8_t*)0x18019e1e3c56cabd = t567;

    // 0x18019e1e3c56cb01: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t568;
    *(uint8_t*)0x18019e1e3c56cabd = t568;

    // 0x18019e1e3c56cb03: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t569;
    *(uint8_t*)0x18019e1e3c56cabd = t569;

    // 0x18019e1e3c56cb05: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t570;
    *(uint8_t*)0x18019e1e3c56cabd = t570;

    // 0x18019e1e3c56cb07: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t571;
    *(uint8_t*)0x18019e1e3c56cabd = t571;

    // 0x18019e1e3c56cb09: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t572;
    *(uint8_t*)0x18019e1e3c56cabd = t572;

    // 0x18019e1e3c56cb0b: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t573;
    *(uint8_t*)0x18019e1e3c56cabd = t573;

    // 0x18019e1e3c56cb0d: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t574;
    *(uint8_t*)0x18019e1e3c56cabd = t574;

    // 0x18019e1e3c56cb0f: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t575;
    *(uint8_t*)0x18019e1e3c56cabd = t575;

    // 0x18019e1e3c56cb11: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t576;
    *(uint8_t*)0x18019e1e3c56cabd = t576;
```
