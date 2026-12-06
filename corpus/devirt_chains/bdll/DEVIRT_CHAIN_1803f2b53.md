# Devirtualized pseudocode — chain bdll_1803f2b53

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f2b53` |
| seed | `0x5048a9762318dfea` |
| insns_emulated | `3732` |
| expected_insns | `1019` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa6a4345530c8f8a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 992 |
| raw mem_writes | 6555 |
| stmts after lifting | 2407 |
| constant-only writes before fold | 1387 |
| constant-only writes after fold  | 1387 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 767 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x7989b04cd49af994
   rcx = 0x0
   rdx = 0x7fff001feeb0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fede8
   rip = 0xa6a4345530c8f8c
```

## CSE common sub-expressions

```
    t1 = (v2898 ^ v2896)
    t2 = (v2900 * v2896)
    t3 = (v2911 >> 0x3c)
    t4 = (v2920 >> 0x20)
    t5 = (v2922 >> (zext<64>(extract<7:0>(v2913)) & 0x3f))
    t6 = (v2929 ^ v2907)
    t7 = (v2944 * v2896)
    t8 = (v2957 ^ v2955)
    t9 = (v2959 * v2955)
   t10 = (v2970 >> 0x3c)
   t11 = (v2979 >> 0x20)
   t12 = (v2981 >> (zext<64>(extract<7:0>(v2972)) & 0x3f))
   t13 = (v2988 ^ v2966)
   t14 = (v2995 * v2955)
   t15 = (v3002 ^ v2951)
   t16 = (v3013 ^ v3006)
   t17 = (v3024 ^ v3022)
   t18 = (v3037 * v3022)
   t19 = (v3048 >> 0x3c)
   t20 = (v3057 >> 0x20)
   t21 = (v3059 >> (zext<64>(extract<7:0>(v3050)) & 0x3f))
   t22 = (v3066 ^ v3044)
   t23 = (v3073 * v3022)
   t24 = (v3080 ^ v2951)
   t25 = (v3091 ^ v3084)
   t26 = (v3093 | v3015)
   t27 = concat(0x0, ((v3112 == 1) ? 0x1 : 0x0))
   t28 = (v3118 ^ v3116)
   t29 = (v3120 * v3116)
   t30 = (v3131 >> 0x3c)
   t31 = (v3140 >> 0x20)
   t32 = (v3142 >> (zext<64>(extract<7:0>(v3133)) & 0x3f))
   t33 = (v3149 ^ v3127)
   t34 = (v3156 * v3116)
   t35 = (v3163 ^ v2951)
   t36 = concat(0x0, ((v3182 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3214)
   t38 = (v3233 * v3215)
   t39 = (v3235 + v2234)
   t40 = zext<?>(v3595)
   t41 = zext<?>(v3602)
   t42 = zext<?>(v3610)
   t43 = zext<?>(v3637)
   t44 = zext<?>(v3645)
   t45 = zext<?>(v3690)
   t46 = zext<?>(v3714)
   t47 = zext<?>(v3739)
   t48 = zext<?>(v3794)
   t49 = zext<?>(v3802)
   t50 = zext<?>(v3810)
   t51 = zext<?>(v3866)
   t52 = zext<?>(v3876)
   t53 = zext<?>(v3945)
   t54 = zext<?>(v3969)
   t55 = zext<?>(v3977)
   t56 = zext<?>(v3985)
   t57 = zext<?>(v4004)
   t58 = concat(extract<63:8>(v3877), 0x0)
   t59 = concat(extract<63:8>(v3970), 0x0)
   t60 = concat(extract<63:8>(v3946), 0x1)
   t61 = concat(extract<63:8>(v4005), extract<7:0>(v4004))
   t62 = zext<?>(v4142)
   t63 = zext<?>(v4145)
   t64 = zext<?>(v4153)
   t65 = zext<?>(v4161)
   t66 = (v4534 ^ v4532)
   t67 = (v4536 * v4532)
   t68 = (v4547 >> 0x3c)
   t69 = (v4556 >> 0x20)
   t70 = (v4558 >> (zext<64>(extract<7:0>(v4549)) & 0x3f))
   t71 = (v4565 ^ v4543)
   t72 = (v4584 * v4532)
   t73 = (v4591 ^ v2951)
   t74 = (v4602 + v4595)
   t75 = (v4604 * v3215)
   t76 = (v4995 - v4814)
   t77 = (v5005 + v4997)
   t78 = (v5015 + v4814)
   t79 = (v5155 - v5061)
   t80 = (v5507 - v5061)
   t81 = (v5509 - v5165)
   t82 = (v5525 + v5517)
   t83 = (v5539 + v5061)
   t84 = (v5573 - v5565)
   t85 = (v5634 - v5061)
   t86 = (v5669 - v5165)
   t87 = (v5703 + v5695)
   t88 = concat(v3315, v3316, v3317, v3318, v5348, v5349, v5350, v5351)
   t89 = (v6118 - v5061)
   t90 = (v6183 - v5165)
   t91 = (v6223 + v6215)
   t92 = (v5061 + v6154)
   t93 = (v6233 + v5539)
   t94 = (v6400 * v6308)
   t95 = (v6406 + v6402)
   t96 = (v6351 | v6308)
   t97 = (v6448 * v3740)
   t98 = (v6420 * v6454)
   t99 = (v6462 * v6454)
  t100 = (v6440 ^ v3297)
  t101 = (v6456 * v6475)
  t102 = (v6468 + v6464)
  t103 = (v6483 + v6479)
  t104 = (v6479 - v6501)
  t105 = (v6464 + v6505)
  t106 = (v6450 + v6513)
  t107 = (v6531 + v6513)
  t108 = (v6477 * v6460)
  t109 = (v6460 * v6454)
  t110 = (v6561 + v6505)
  t111 = (v6611 + v6603)
  t112 = (v6632 * v6565)
  t113 = (v6634 + v6505)
  t114 = (v6402 - v6416)
  t115 = (v6845 + v6837)
  t116 = (v6872 + v6870)
  t117 = (v6874 + 0x1797a)
  t118 = (v6837 - v6855)
  t119 = (v6909 + v6901)
  t120 = (v6870 + v6934)
  t121 = (v6975 + v6967)
  t122 = (v7010 + v7002)
  t123 = (v7172 - v7174)
  t124 = (v7188 - v7174)
  t125 = (v7368 * v3258)
  t126 = (v7374 + v7370)
  t127 = (v6501 + v7376)
  t128 = (v6416 + v3239)
  t129 = (v7907 + v6855)
  t130 = (v7955 + v7947)
  t131 = (v7957 + v6882)
  t132 = (v8189 * v8187)
  t133 = (v8195 >> 0x20)
  t134 = (v8204 >> 0x3c)
  t135 = (v8197 >> (zext<64>(extract<7:0>(v8206)) & 0x3f))
  t136 = (v8213 ^ v8191)
  t137 = (v8220 * v8187)
  t138 = (v8227 ^ v8185)
  t139 = (v8238 * v8231)
  t140 = (v8244 ^ v8185)
  t141 = (v8246 ^ v8240)
  t142 = (v8260 * v8231)
  t143 = (v8266 ^ v8262)
  t144 = (v8275 * v8231)
  t145 = (v8281 - v8277)
  t146 = extract<63:56>(v2059)
  t147 = extract<55:48>(v2059)
  t148 = extract<47:40>(v2059)
  t149 = extract<39:32>(v2059)
  t150 = extract<31:24>(v2059)
  t151 = extract<23:16>(v2059)
  t152 = extract<15:8>(v2059)
  t153 = extract<63:56>(v2050)
  t154 = extract<55:48>(v2050)
  t155 = extract<47:40>(v2050)
  t156 = extract<39:32>(v2050)
  t157 = extract<31:24>(v2050)
  t158 = extract<23:16>(v2050)
  t159 = extract<15:8>(v2050)
  t160 = extract<63:56>(v2056)
  t161 = extract<55:48>(v2056)
  t162 = extract<47:40>(v2056)
  t163 = extract<39:32>(v2056)
  t164 = extract<31:24>(v2056)
  t165 = extract<23:16>(v2056)
  t166 = extract<15:8>(v2056)
  t167 = extract<63:56>(v2048)
  t168 = extract<55:48>(v2048)
  t169 = extract<47:40>(v2048)
  t170 = extract<39:32>(v2048)
  t171 = extract<31:24>(v2048)
  t172 = extract<23:16>(v2048)
  t173 = extract<15:8>(v2048)
  t174 = extract<63:56>(v2049)
  t175 = extract<55:48>(v2049)
  t176 = extract<47:40>(v2049)
  t177 = extract<39:32>(v2049)
  t178 = extract<31:24>(v2049)
  t179 = extract<23:16>(v2049)
  t180 = extract<15:8>(v2049)
  t181 = extract<63:56>(v2055)
  t182 = extract<55:48>(v2055)
  t183 = extract<47:40>(v2055)
  t184 = extract<39:32>(v2055)
  t185 = extract<31:24>(v2055)
  t186 = extract<23:16>(v2055)
  t187 = extract<15:8>(v2055)
  t188 = extract<63:56>(v2054)
  t189 = extract<55:48>(v2054)
  t190 = extract<47:40>(v2054)
  t191 = extract<39:32>(v2054)
  t192 = extract<31:24>(v2054)
  t193 = extract<23:16>(v2054)
  t194 = extract<15:8>(v2054)
  t195 = extract<63:56>(v2051)
  t196 = extract<55:48>(v2051)
  t197 = extract<47:40>(v2051)
  t198 = extract<39:32>(v2051)
  t199 = extract<31:24>(v2051)
  t200 = extract<23:16>(v2051)
  t201 = extract<15:8>(v2051)
  t202 = extract<63:56>(v2247)
  t203 = extract<55:48>(v2247)
  t204 = extract<47:40>(v2247)
  t205 = extract<39:32>(v2247)
  t206 = extract<31:24>(v2247)
  t207 = extract<23:16>(v2247)
  t208 = extract<15:8>(v2247)
  t209 = extract<63:56>(v2058)
  t210 = extract<55:48>(v2058)
  t211 = extract<47:40>(v2058)
  t212 = extract<39:32>(v2058)
  t213 = extract<31:24>(v2058)
  t214 = extract<23:16>(v2058)
  t215 = extract<15:8>(v2058)
  t216 = extract<63:56>(v2053)
  t217 = extract<55:48>(v2053)
  t218 = extract<47:40>(v2053)
  t219 = extract<39:32>(v2053)
  t220 = extract<31:24>(v2053)
  t221 = extract<23:16>(v2053)
  t222 = extract<15:8>(v2053)
  t223 = extract<63:56>(v2057)
  t224 = extract<55:48>(v2057)
  t225 = extract<47:40>(v2057)
  t226 = extract<39:32>(v2057)
  t227 = extract<31:24>(v2057)
  t228 = extract<23:16>(v2057)
  t229 = extract<15:8>(v2057)
  t230 = extract<63:56>(v2849)
  t231 = extract<55:48>(v2849)
  t232 = extract<47:40>(v2849)
  t233 = extract<39:32>(v2849)
  t234 = extract<31:24>(v2849)
  t235 = extract<23:16>(v2849)
  t236 = extract<15:8>(v2849)
  t237 = (v3167 - v3174)
  t238 = extract<63:56>(v3197)
  t239 = extract<55:48>(v3197)
  t240 = extract<47:40>(v3197)
  t241 = extract<39:32>(v3197)
  t242 = extract<31:24>(v3197)
  t243 = extract<23:16>(v3197)
  t244 = extract<15:8>(v3197)
  t245 = (extract<31:0>(v3212) & extract<31:0>(v3114))
  t246 = extract<63:56>(v3215)
  t247 = extract<55:48>(v3215)
  t248 = extract<47:40>(v3215)
  t249 = extract<39:32>(v3215)
  t250 = extract<31:24>(v3214)
  t251 = extract<23:16>(v3214)
  t252 = extract<15:8>(v3214)
  t253 = extract<63:56>(v3239)
  t254 = extract<55:48>(v3239)
  t255 = extract<47:40>(v3239)
  t256 = extract<39:32>(v3239)
  t257 = extract<31:24>(v3239)
  t258 = extract<23:16>(v3239)
  t259 = extract<15:8>(v3239)
  t260 = extract<63:56>(v3258)
  t261 = extract<55:48>(v3258)
  t262 = extract<47:40>(v3258)
  t263 = extract<39:32>(v3258)
  t264 = extract<31:24>(v3258)
  t265 = extract<23:16>(v3258)
  t266 = extract<15:8>(v3258)
  t267 = extract<63:56>(v3271)
  t268 = extract<55:48>(v3271)
  t269 = extract<47:40>(v3271)
  t270 = extract<39:32>(v3271)
  t271 = extract<31:24>(v3271)
  t272 = extract<23:16>(v3271)
  t273 = extract<15:8>(v3271)
  t274 = extract<63:56>(v3284)
  t275 = extract<55:48>(v3284)
  t276 = extract<47:40>(v3284)
  t277 = extract<39:32>(v3284)
  t278 = extract<31:24>(v3284)
  t279 = extract<23:16>(v3284)
  t280 = extract<15:8>(v3284)
  t281 = extract<63:56>(v3297)
  t282 = extract<55:48>(v3297)
  t283 = extract<47:40>(v3297)
  t284 = extract<39:32>(v3297)
  t285 = extract<31:24>(v3297)
  t286 = extract<23:16>(v3297)
  t287 = extract<15:8>(v3297)
  t288 = (extract<31:0>(v3258) * 0x323ceb17)
  t289 = (v3595 << 0x1d)
  t290 = (v3602 ^ v3595)
  t291 = (v3610 >> 0x1)
  t292 = (v3637 ^ v3610)
  t293 = (v3645 << 0x15)
  t294 = (v3690 ^ v3645)
  t295 = (v3714 * 0x7d887c2f)
  t296 = (v3739 & 0x1fff)
  t297 = extract<63:56>(v3740)
  t298 = extract<55:48>(v3740)
  t299 = extract<47:40>(v3740)
  t300 = extract<39:32>(v3740)
  t301 = extract<31:24>(v3739)
  t302 = extract<23:16>(v3739)
  t303 = extract<15:8>(v3739)
  t304 = (v3739 >> 0xd)
  t305 = (v3866 & 0x1fff)
  t306 = (0x1fff & v3866)
  t307 = (v3866 << 0xd)
  t308 = (v3977 | v3810)
  t309 = (v3739 >> 0x1a)
  t310 = extract<7:0>(v4004)
  t311 = zext<?>(v4141)
  t312 = (v4142 << 0x1a)
  t313 = (v3985 & 0x3ffffff)
  t314 = (v4153 | v4145)
  t315 = extract<31:24>(v4161)
  t316 = extract<23:16>(v4161)
  t317 = extract<15:8>(v4161)
  t318 = extract<63:56>(v5539)
  t319 = extract<55:48>(v5539)
  t320 = extract<47:40>(v5539)
  t321 = extract<39:32>(v5539)
  t322 = extract<31:24>(v5539)
  t323 = extract<23:16>(v5539)
  t324 = extract<15:8>(v5539)
  t325 = extract<63:56>(v5165)
  t326 = extract<55:48>(v5165)
  t327 = extract<47:40>(v5165)
  t328 = extract<39:32>(v5165)
  t329 = extract<31:24>(v5165)
  t330 = extract<23:16>(v5165)
  t331 = extract<15:8>(v5165)
  t332 = extract<63:56>(v6269)
  t333 = extract<55:48>(v6269)
  t334 = extract<47:40>(v6269)
  t335 = extract<39:32>(v6269)
  t336 = extract<31:24>(v6269)
  t337 = extract<23:16>(v6269)
  t338 = extract<15:8>(v6269)
  t339 = extract<63:56>(v6546)
  t340 = extract<55:48>(v6546)
  t341 = extract<47:40>(v6546)
  t342 = extract<39:32>(v6546)
  t343 = extract<31:24>(v6546)
  t344 = extract<23:16>(v6546)
  t345 = extract<15:8>(v6546)
  t346 = extract<63:56>(v6613)
  t347 = extract<55:48>(v6613)
  t348 = extract<47:40>(v6613)
  t349 = extract<39:32>(v6613)
  t350 = extract<31:24>(v6613)
  t351 = extract<23:16>(v6613)
  t352 = extract<15:8>(v6613)
  t353 = extract<63:56>(v6855)
  t354 = extract<55:48>(v6855)
  t355 = extract<47:40>(v6855)
  t356 = extract<39:32>(v6855)
  t357 = extract<31:24>(v6855)
  t358 = extract<23:16>(v6855)
  t359 = extract<15:8>(v6855)
  t360 = extract<63:56>(v6882)
  t361 = extract<55:48>(v6882)
  t362 = extract<47:40>(v6882)
  t363 = extract<39:32>(v6882)
  t364 = extract<31:24>(v6882)
  t365 = extract<23:16>(v6882)
  t366 = extract<15:8>(v6882)
  t367 = extract<63:56>(v7012)
  t368 = extract<55:48>(v7012)
  t369 = extract<47:40>(v7012)
  t370 = extract<39:32>(v7012)
  t371 = extract<31:24>(v7012)
  t372 = extract<23:16>(v7012)
  t373 = extract<15:8>(v7012)
  t374 = extract<63:56>(v7342)
  t375 = extract<55:48>(v7342)
  t376 = extract<47:40>(v7342)
  t377 = extract<39:32>(v7342)
  t378 = extract<31:24>(v7342)
  t379 = extract<23:16>(v7342)
  t380 = extract<15:8>(v7342)
  t381 = extract<63:56>(v7416)
  t382 = extract<55:48>(v7416)
  t383 = extract<47:40>(v7416)
  t384 = extract<39:32>(v7416)
  t385 = extract<31:24>(v7416)
  t386 = extract<23:16>(v7416)
  t387 = extract<15:8>(v7416)
  t388 = extract<63:56>(v7453)
  t389 = extract<55:48>(v7453)
  t390 = extract<47:40>(v7453)
  t391 = extract<39:32>(v7453)
  t392 = extract<31:24>(v7453)
  t393 = extract<23:16>(v7453)
  t394 = extract<15:8>(v7453)
  t395 = extract<63:56>(v7513)
  t396 = extract<55:48>(v7513)
  t397 = extract<47:40>(v7513)
  t398 = extract<39:32>(v7513)
  t399 = extract<31:24>(v7513)
  t400 = extract<23:16>(v7513)
  t401 = extract<15:8>(v7513)
  t402 = extract<63:56>(v8021)
  t403 = extract<55:48>(v8021)
  t404 = extract<47:40>(v8021)
  t405 = extract<39:32>(v8021)
  t406 = extract<31:24>(v8021)
  t407 = extract<23:16>(v8021)
  t408 = extract<15:8>(v8021)
  t409 = extract<63:56>(v8025)
  t410 = extract<55:48>(v8025)
  t411 = extract<47:40>(v8025)
  t412 = extract<39:32>(v8025)
  t413 = extract<31:24>(v8025)
  t414 = extract<23:16>(v8025)
  t415 = extract<15:8>(v8025)
  t416 = extract<63:56>(v8045)
  t417 = extract<55:48>(v8045)
  t418 = extract<47:40>(v8045)
  t419 = extract<39:32>(v8045)
  t420 = extract<31:24>(v8045)
  t421 = extract<23:16>(v8045)
  t422 = extract<15:8>(v8045)
  t423 = extract<63:56>(v8041)
  t424 = extract<55:48>(v8041)
  t425 = extract<47:40>(v8041)
  t426 = extract<39:32>(v8041)
  t427 = extract<31:24>(v8041)
  t428 = extract<23:16>(v8041)
  t429 = extract<15:8>(v8041)
  t430 = extract<63:56>(v7999)
  t431 = extract<55:48>(v7999)
  t432 = extract<47:40>(v7999)
  t433 = extract<39:32>(v7999)
  t434 = extract<31:24>(v7999)
  t435 = extract<23:16>(v7999)
  t436 = extract<15:8>(v7999)
  t437 = extract<63:56>(v8055)
  t438 = extract<55:48>(v8055)
  t439 = extract<47:40>(v8055)
  t440 = extract<39:32>(v8055)
  t441 = extract<31:24>(v8055)
  t442 = extract<23:16>(v8055)
  t443 = extract<15:8>(v8055)
  t444 = extract<63:56>(v8033)
  t445 = extract<55:48>(v8033)
  t446 = extract<47:40>(v8033)
  t447 = extract<39:32>(v8033)
  t448 = extract<31:24>(v8033)
  t449 = extract<23:16>(v8033)
  t450 = extract<15:8>(v8033)
  t451 = extract<7:0>(v8277)
  t452 = (0x2 * extract<7:0>(v8277))
  t453 = (0x3 * extract<7:0>(v8277))
  t454 = (0x4 * extract<7:0>(v8277))
  t455 = (0x5 * extract<7:0>(v8277))
  t456 = (0x6 * extract<7:0>(v8277))
  t457 = (0x7 * extract<7:0>(v8277))
  t458 = (0x8 * extract<7:0>(v8277))
  t459 = (0x9 * extract<7:0>(v8277))
  t460 = (0xa * extract<7:0>(v8277))
  t461 = (0xb * extract<7:0>(v8277))
  t462 = (0xc * extract<7:0>(v8277))
  t463 = (0xd * extract<7:0>(v8277))
  t464 = (0xe * extract<7:0>(v8277))
  t465 = (0xf * extract<7:0>(v8277))
  t466 = (0x10 * extract<7:0>(v8277))
  t467 = (0x11 * extract<7:0>(v8277))
  t468 = (0x12 * extract<7:0>(v8277))
  t469 = (0x13 * extract<7:0>(v8277))
  t470 = (0x14 * extract<7:0>(v8277))
  t471 = (0x15 * extract<7:0>(v8277))
  t472 = (0x16 * extract<7:0>(v8277))
  t473 = (0x17 * extract<7:0>(v8277))
  t474 = (0x18 * extract<7:0>(v8277))
  t475 = (0x19 * extract<7:0>(v8277))
  t476 = (0x1a * extract<7:0>(v8277))
  t477 = (0x1b * extract<7:0>(v8277))
  t478 = (0x1c * extract<7:0>(v8277))
  t479 = (0x1d * extract<7:0>(v8277))
  t480 = (0x1e * extract<7:0>(v8277))
  t481 = (0x1f * extract<7:0>(v8277))
  t482 = (0x20 * extract<7:0>(v8277))
  t483 = (0x21 * extract<7:0>(v8277))
  t484 = (0x22 * extract<7:0>(v8277))
  t485 = (0x23 * extract<7:0>(v8277))
  t486 = (0x24 * extract<7:0>(v8277))
  t487 = (0x25 * extract<7:0>(v8277))
  t488 = (0x26 * extract<7:0>(v8277))
  t489 = (0x27 * extract<7:0>(v8277))
  t490 = (0x28 * extract<7:0>(v8277))
  t491 = (0x29 * extract<7:0>(v8277))
  t492 = (0x2a * extract<7:0>(v8277))
  t493 = (0x2b * extract<7:0>(v8277))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18129cad7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181192bfd: mov rbp, rsp
    rbp = v2770;

    // 0x181192c07: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x181192c0f: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x181192c4c: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x181192c65: mov rax, r13
    rax = v2870;

    // 0x181192c78: imul rdx, rdi
    rdx = v2884;

    // 0x181192c86: mov rdi, r8
    rdi = v2849;

    // 0x181192c89: xor rdi, rax
    rdi = t1;

    // 0x181192c8c: imul rdi, rax
    rdi = t2;

    // 0x181192c90: mov rcx, rdi
    rcx = v2907;

    // 0x181192c93: shr rcx, 0x3c
    rcx = t3;

    // 0x181192c97: mov r10, rdi
    r10 = v2907;

    // 0x181192c9a: shr r10, 0x20
    r10 = t4;

    // 0x181192c9e: shr r10, cl
    r10 = t5;

    // 0x181192ca4: xor r10, rdi
    r10 = t6;

    // 0x181192ca7: imul r10, rax
    r10 = t7;

    // 0x181192cb5: mov rsi, r8
    rsi = v2849;

    // 0x181192cb8: xor rsi, rax
    rsi = t8;

    // 0x181192cbb: imul rsi, rax
    rsi = t9;

    // 0x181192cbf: mov rcx, rsi
    rcx = v2966;

    // 0x181192cc2: shr rcx, 0x3c
    rcx = t10;

    // 0x181192cc6: mov rdi, rsi
    rdi = v2966;

    // 0x181192cc9: shr rdi, 0x20
    rdi = t11;

    // 0x181192ccd: shr rdi, cl
    rdi = t12;

    // 0x181192cd0: xor rdi, rsi
    rdi = t13;

    // 0x181192cd3: imul rdi, rax
    rdi = t14;

    // 0x181192cd7: xor rdi, r10
    rdi = t15;

    // 0x181192ce4: xor rsi, rdi
    rsi = t16;

    // 0x181192cf1: mov rdi, r8
    rdi = v2849;

    // 0x181192cf8: xor rdi, rax
    rdi = t17;

    // 0x181192cfb: imul rdi, rax
    rdi = t18;

    // 0x181192cff: mov rcx, rdi
    rcx = v3044;

    // 0x181192d02: shr rcx, 0x3c
    rcx = t19;

    // 0x181192d06: mov r9, rdi
    r9 = v3044;

    // 0x181192d09: shr r9, 0x20
    r9 = t20;

    // 0x181192d0d: shr r9, cl
    r9 = t21;

    // 0x181192d10: xor r9, rdi
    r9 = t22;

    // 0x181192d13: imul r9, rax
    r9 = t23;

    // 0x181192d17: xor r9, r10
    r9 = t24;

    // 0x181192d24: xor rcx, r9
    rcx = t25;

    // 0x181192d29: or rcx, rsi
    rcx = t26;

    // 0x181192d2c: sete al
    rax = t27;

    // 0x181192d39: mov rdi, r8
    rdi = v2849;

    // 0x181192d3c: xor rdi, rsi
    rdi = t28;

    // 0x181192d3f: imul rdi, rsi
    rdi = t29;

    // 0x181192d43: mov rcx, rdi
    rcx = v3127;

    // 0x181192d46: shr rcx, 0x3c
    rcx = t30;

    // 0x181192d4a: mov r9, rdi
    r9 = v3127;

    // 0x181192d4d: shr r9, 0x20
    r9 = t31;

    // 0x181192d51: shr r9, cl
    r9 = t32;

    // 0x181192d54: xor r9, rdi
    r9 = t33;

    // 0x181192d57: imul r9, rsi
    r9 = t34;

    // 0x181192d5b: xor r9, r10
    r9 = t35;

    // 0x181192d6b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181192d76: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181192d87: sete cl
    rcx = t36;

    // 0x181192d8a: and ecx, eax
    rcx = t37;

    // 0x181192d9a: imul rax, rcx
    rax = t38;

    // 0x181192d9e: add rax, qword ptr [r12 + 0x50]
    rax = t39;

    // 0x181192daa: mov r15, qword ptr [r12 + 0x78]
    r15 = v2048;

    // 0x181192db6: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181192dc5: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x181192dd4: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181192de3: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x181192e1d: mov rdx, r11
    rdx = v2792;

    // 0x181192e37: mov rsi, qword ptr [rcx + r13]
    rsi = v3310;

    // 0x181192e45: mov rbx, rsi
    rbx = v3396;

    // 0x181192e71: mov r11, rcx
    r11 = v3411;

    // 0x181192e85: add rax, rsi
    rax = v3472;

    // 0x181192eb5: mov rdx, qword ptr [rdx + r13]
    rdx = v3310;

    // 0x181192eb9: add rcx, rdx
    rcx = v3536;

    // 0x181192ec6: mov r8, rcx
    r8 = v3546;

    // 0x181192ed5: imul eax, r15d, 0x323ceb17
    rax = t40;

    // 0x181192edc: mov esi, eax
    rsi = t40;

    // 0x181192ede: shl esi, cl
    rsi = t41;

    // 0x181192ee0: xor esi, eax
    rsi = t42;

    // 0x181192eeb: mov eax, esi
    rax = t42;

    // 0x181192eed: shr eax, cl
    rax = t43;

    // 0x181192eef: xor eax, esi
    rax = t44;

    // 0x181192f02: mov r11d, eax
    r11 = t44;

    // 0x181192f05: shl r11d, cl
    r11 = t45;

    // 0x181192f0b: add r8, rdx
    r8 = v3698;

    // 0x181192f0e: xor r11d, eax
    r11 = t46;

    // 0x181192f1e: imul r11d, eax
    r11 = t47;

    // 0x181192f22: mov ecx, r11d
    rcx = t47;

    // 0x181192f27: lea r15d, [r11 + rbx]
    r15 = t47;

    // 0x181192f2b: mov rsi, rbx
    rsi = v3519;

    // 0x181192f2e: mov eax, r15d
    rax = t47;

    // 0x181192f31: sub r15d, ecx
    r15 = t47;

    // 0x181192f34: sub r15d, ecx
    r15 = t47;

    // 0x181192f44: mov r9d, r11d
    r9 = t47;

    // 0x181192f47: and r9d, ebx
    r9 = t48;

    // 0x181192f4a: and eax, ebx
    rax = t49;

    // 0x181192f4c: and r15d, ebx
    r15 = t50;

    // 0x181192f59: mov r8, rsi
    r8 = v3755;

    // 0x181192f64: mov edi, r11d
    rdi = t47;

    // 0x181192f67: mov rsi, r11
    rsi = v3740;

    // 0x181192f6e: shr edi, 0xd
    rdi = t51;

    // 0x181192f71: mov r13d, edi
    r13 = t51;

    // 0x181192f74: and r13d, ebx
    r13 = t52;

    // 0x181192f77: add edi, r12d
    rdi = t51;

    // 0x181192f95: add edi, edx
    rdi = t51;

    // 0x181192f97: mov r11d, edi
    r11 = t51;

    // 0x181192f9a: and r11d, ebx
    r11 = t53;

    // 0x181192f9d: sub edi, r14d
    rdi = t51;

    // 0x181192fa0: sub edi, r9d
    rdi = t51;

    // 0x181192fa3: and ebx, edi
    rbx = t54;

    // 0x181192fa5: shl edi, 0xd
    rdi = t55;

    // 0x181192fa8: or edi, r15d
    rdi = t56;

    // 0x181192fb1: mov r15d, esi
    r15 = t47;

    // 0x181192fb4: shr r15d, 0x1a
    r15 = t57;

    // 0x181192fbf: seta r13b
    r13 = t58;

    // 0x181192fdb: seta bl
    rbx = t59;

    // 0x181192feb: sete r11b
    r11 = t60;

    // 0x181192ff8: add r15b, al
    r15 = t61;

    // 0x181192ffb: add r15b, dl
    r15 = t61;

    // 0x181192ffe: sub r15b, r9b
    r15 = t61;

    // 0x181193001: movzx eax, r15b
    rax = t62;

    // 0x181193005: shl eax, 0x1a
    rax = t63;

    // 0x181193008: and edi, 0x3ffffff
    rdi = t64;

    // 0x18119300e: or edi, eax
    rdi = t65;

    // 0x181193025: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2792;

    // 0x181193058: mov rbx, rax
    rbx = v4210;

    // 0x18119305b: mov r12, rax
    r12 = v4210;

    // 0x18119305e: xor rbx, r11
    rbx = v4214;

    // 0x181193065: mov rcx, rbx
    rcx = v4227;

    // 0x18119306c: mov rax, rbx
    rax = v4227;

    // 0x181193080: mov r15, r12
    r15 = v4218;

    // 0x181193083: mov r13, r12
    r13 = v4218;

    // 0x181193086: xor r15, r14
    r15 = v4256;

    // 0x18119308d: mov rcx, r15
    rcx = v4269;

    // 0x181193094: mov r12, r15
    r12 = v4269;

    // 0x1811930cd: mov rbx, r13
    rbx = v4260;

    // 0x1811930d0: xor rbx, rax
    rbx = v4336;

    // 0x1811930d7: mov rcx, rbx
    rcx = v4358;

    // 0x1811930de: mov r14, rbx
    r14 = v4358;

    // 0x18119311b: mov rbx, r13
    rbx = v4260;

    // 0x18119311e: xor rbx, r11
    rbx = v4440;

    // 0x181193125: mov rcx, rbx
    rcx = v4451;

    // 0x18119312c: mov r14, rbx
    r14 = v4451;

    // 0x181193157: mov r8, rcx
    r8 = v4512;

    // 0x18119316b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2849;

    // 0x18119316f: xor rsi, rax
    rsi = t66;

    // 0x181193172: imul rsi, rax
    rsi = t67;

    // 0x181193176: mov rcx, rsi
    rcx = v4543;

    // 0x181193179: shr rcx, 0x3c
    rcx = t68;

    // 0x18119317d: mov r11, rsi
    r11 = v4543;

    // 0x181193180: shr r11, 0x20
    r11 = t69;

    // 0x181193184: shr r11, cl
    r11 = t70;

    // 0x18119318b: add rdx, r9
    rdx = v4416;

    // 0x18119318e: xor r11, rsi
    r11 = t71;

    // 0x181193191: imul r11, rax
    r11 = t72;

    // 0x181193195: xor r11, r10
    r11 = t73;

    // 0x1811931a2: add rax, r11
    rax = t74;

    // 0x1811931af: mov r14, qword ptr [rbp - 0x48]
    r14 = v3310;

    // 0x1811931b3: mov r9, r14
    r9 = v4614;

    // 0x1811931b6: xor r9, r8
    r9 = v4612;

    // 0x1811931bd: mov rcx, r9
    rcx = v4625;

    // 0x1811931c4: mov rbx, r9
    rbx = v4625;

    // 0x1811931db: mov r11, r14
    r11 = v4614;

    // 0x1811931de: xor r11, r10
    r11 = v4661;

    // 0x1811931e5: mov rcx, r11
    rcx = v4672;

    // 0x1811931ec: mov r9, r11
    r9 = v4672;

    // 0x18119320e: mov r10, r14
    r10 = v4614;

    // 0x181193211: xor r10, r8
    r10 = v4723;

    // 0x181193218: mov rcx, r10
    rcx = v4734;

    // 0x18119321f: mov r11, r10
    r11 = v4734;

    // 0x181193256: imul rax, qword ptr [rbp - 0x20]
    rax = t75;

    // 0x18119325e: or r9, rcx
    r9 = v4765;

    // 0x18119326f: mov r10, r14
    r10 = v4614;

    // 0x181193272: xor r10, r9
    r10 = v4834;

    // 0x181193279: mov rcx, r10
    rcx = v4845;

    // 0x181193280: mov r11, r10
    r11 = v4845;

    // 0x1811932ac: mov rdx, rcx
    rdx = v4906;

    // 0x1811932bd: mov r11, r14
    r11 = v4614;

    // 0x1811932c0: xor r11, r10
    r11 = v4926;

    // 0x1811932c7: mov rcx, r11
    rcx = v4937;

    // 0x1811932ce: mov rsi, r11
    rsi = v4937;

    // 0x1811932e6: mov rcx, rsi
    rcx = v4977;

    // 0x1811932e9: sub rcx, rax
    rcx = t76;

    // 0x1811932f6: add r13, rcx
    r13 = t77;

    // 0x1811932f9: imul r13, rdx
    r13 = v5007;

    // 0x181193307: mov rdx, r14
    rdx = v4614;

    // 0x18119330a: mov r11, r14
    r11 = v4614;

    // 0x18119330d: xor r11, r10
    r11 = v5019;

    // 0x181193314: mov rcx, r11
    rcx = v5032;

    // 0x18119331b: mov rbx, r11
    rbx = v5032;

    // 0x181193325: add r13, rax
    r13 = t78;

    // 0x181193339: mov r10, r14
    r10 = v4614;

    // 0x18119333c: xor r10, rax
    r10 = v5080;

    // 0x181193343: mov rcx, r10
    rcx = v5091;

    // 0x18119334a: mov r11, r10
    r11 = v5091;

    // 0x18119335b: mov r9, qword ptr [rbp - 0x30]
    r9 = v2794;

    // 0x181193362: mov r8, qword ptr [rbp - 0x18]
    r8 = v2836;

    // 0x181193377: sub r15, r13
    r15 = t79;

    // 0x18119337a: imul r15, rax
    r15 = v5157;

    // 0x1811933a4: mov r11, r14
    r11 = v4614;

    // 0x1811933a7: xor r11, r10
    r11 = v5205;

    // 0x1811933ae: mov rcx, r11
    rcx = v5216;

    // 0x1811933b5: mov r14, r11
    r14 = v5216;

    // 0x1811933f4: mov r11, rdx
    r11 = v5021;

    // 0x1811933f7: mov rax, rdx
    rax = v5021;

    // 0x1811933fa: xor r11, r10
    r11 = v5301;

    // 0x181193401: mov rcx, r11
    rcx = v5314;

    // 0x181193408: mov r14, r11
    r14 = v5314;

    // 0x181193419: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3775;

    // 0x181193427: mov r10, r8
    r10 = v5135;

    // 0x181193458: xor rax, r8
    rax = v5420;

    // 0x18119345f: mov rcx, rax
    rcx = v5429;

    // 0x181193466: mov rdi, rax
    rdi = v5429;

    // 0x18119348b: mov rax, rdi
    rax = v5489;

    // 0x18119348e: sub rax, r13
    rax = t80;

    // 0x181193491: sub rax, r15
    rax = t81;

    // 0x18119349e: add rcx, rax
    rcx = t82;

    // 0x1811934a5: lea rax, [r15 + rcx]
    rax = v5165;

    // 0x1811934ad: mov r8, rcx
    r8 = v5535;

    // 0x1811934b4: add rax, r13
    rax = t83;

    // 0x1811934c1: sub rdi, rax
    rdi = t84;

    // 0x1811934ce: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4260;

    // 0x1811934d5: xor rsi, rax
    rsi = v5583;

    // 0x1811934dc: mov rcx, rsi
    rcx = v5594;

    // 0x1811934e3: mov r10, rsi
    r10 = v5594;

    // 0x1811934f7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3353;

    // 0x18119350e: sub r10, r13
    r10 = t85;

    // 0x181193511: sub r10, r15
    r10 = t86;

    // 0x181193514: sub r10, r8
    r10 = v5677;

    // 0x181193517: mov r15, r8
    r15 = v5552;

    // 0x18119351a: sub r10, rdi
    r10 = v5685;

    // 0x181193527: add r9, r10
    r9 = t87;

    // 0x181193534: mov r8, qword ptr [rbp - 0x40]
    r8 = v3755;

    // 0x181193538: mov r11, r8
    r11 = v5715;

    // 0x18119353b: xor r11, rsi
    r11 = v5713;

    // 0x181193542: mov rcx, r11
    rcx = v5726;

    // 0x181193549: mov r10, r11
    r10 = v5726;

    // 0x18119355d: mov r14, r8
    r14 = v5715;

    // 0x181193560: xor r14, rbx
    r14 = v5755;

    // 0x181193567: mov rcx, r14
    rcx = v5766;

    // 0x18119356e: mov rax, r14
    rax = v5766;

    // 0x181193586: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4512;

    // 0x1811935bb: mov r10, r8
    r10 = v5715;

    // 0x1811935be: xor r10, rsi
    r10 = v5874;

    // 0x1811935c5: mov rcx, r10
    rcx = v5885;

    // 0x1811935cc: mov r11, r10
    r11 = v5885;

    // 0x1811935fd: mov r11, r8
    r11 = v5715;

    // 0x181193600: xor r11, r10
    r11 = v5951;

    // 0x181193607: mov rcx, r11
    rcx = v5962;

    // 0x18119360e: mov r14, r11
    r14 = v5962;

    // 0x181193636: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4799;

    // 0x18119363a: mov rcx, qword ptr [rdx + rcx]
    rcx = t88;

    // 0x18119364e: mov r11, rcx
    r11 = v6047;

    // 0x181193662: mov r10, r8
    r10 = v5715;

    // 0x181193665: xor r10, rdx
    r10 = v6067;

    // 0x18119366c: mov rcx, r10
    rcx = v6078;

    // 0x181193673: mov rsi, r10
    rsi = v6078;

    // 0x181193691: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4906;

    // 0x181193695: imul r14, rdx
    r14 = v6125;

    // 0x1811936aa: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3184;

    // 0x1811936bb: sub rsi, r13
    rsi = t89;

    // 0x1811936be: sub rsi, qword ptr [rbp - 0x80]
    rsi = t90;

    // 0x1811936c2: sub rsi, r15
    rsi = v6191;

    // 0x1811936c5: sub rsi, rdi
    rsi = v6199;

    // 0x1811936c8: sub rsi, r9
    rsi = v6207;

    // 0x1811936d5: add rax, rsi
    rax = t91;

    // 0x1811936d8: add r13, rcx
    r13 = t92;

    // 0x1811936db: add r13, qword ptr [rbp - 0x18]
    r13 = t93;

    // 0x1811936df: add r13, rdi
    r13 = v6241;

    // 0x1811936e2: add r13, r9
    r13 = v6249;

    // 0x1811936e9: add r13, rax
    r13 = v6257;

    // 0x181193701: mov rsi, rax
    rsi = v6298;

    // 0x181193704: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3215;

    // 0x181193708: mov rdi, rcx
    rdi = v6308;

    // 0x18119370b: mov rax, qword ptr [rbp - 0x48]
    rax = v3310;

    // 0x18119372b: mov r12, rdi
    r12 = v6314;

    // 0x181193736: add r8, rdi
    r8 = v6328;

    // 0x181193739: mov r9, rdx
    r9 = v6127;

    // 0x18119374e: imul rax, rdx
    rax = v6368;

    // 0x181193756: imul rsi, rdx
    rsi = v6306;

    // 0x181193768: imul rax, rcx
    rax = t94;

    // 0x181193776: add r13, rax
    r13 = t95;

    // 0x181193779: imul r13, rdx
    r13 = v6408;

    // 0x18119377d: or r9, rcx
    r9 = t96;

    // 0x18119378a: mov r11, qword ptr [rbp - 0x30]
    r11 = v2794;

    // 0x1811937a8: imul r15, qword ptr [rbp - 0x38]
    r15 = t97;

    // 0x1811937ad: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3258;

    // 0x1811937b4: imul r9, r8
    r9 = t98;

    // 0x1811937c6: imul rdx, r8
    rdx = t99;

    // 0x1811937ca: xor rcx, qword ptr [rbp - 0xc8]
    rcx = t100;

    // 0x1811937db: mov rsi, r9
    rsi = v6456;

    // 0x1811937de: imul r9, r10
    r9 = t101;

    // 0x1811937e2: add rcx, rdx
    rcx = t102;

    // 0x1811937e5: add rcx, r9
    rcx = t103;

    // 0x1811937e8: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5137;

    // 0x1811937ec: imul rcx, rbx
    rcx = v6491;

    // 0x1811937f0: sub r9, rcx
    r9 = t104;

    // 0x1811937f3: add rdx, r9
    rdx = t105;

    // 0x1811937f6: add r15, rdx
    r15 = t106;

    // 0x181193806: add r10, rdx
    r10 = t107;

    // 0x181193809: imul rsi, rdi
    rsi = t108;

    // 0x181193814: imul rdi, r8
    rdi = t109;

    // 0x181193818: mov rsi, r8
    rsi = v6454;

    // 0x18119381b: add rdi, r9
    rdi = t110;

    // 0x18119381e: mov r11, qword ptr [rbp - 0x60]
    r11 = v5460;

    // 0x181193826: sub r15, rdi
    r15 = v6521;

    // 0x181193829: mov r8, qword ptr [rbp - 0x108]
    r8 = v5652;

    // 0x181193834: sub r10, rdi
    r10 = v6538;

    // 0x181193837: sub r10, r15
    r10 = v6595;

    // 0x181193844: add rdx, r10
    rdx = t111;

    // 0x181193855: imul rdx, rsi
    rdx = t112;

    // 0x181193859: add rdx, r9
    rdx = t113;

    // 0x181193871: mov r10, r11
    r10 = v6575;

    // 0x181193874: mov r12, r11
    r12 = v6575;

    // 0x181193877: or r12, rbx
    r12 = v6499;

    // 0x18119387a: mov rsi, rbx
    rsi = v6499;

    // 0x181193882: mov r11, qword ptr [rbp - 0x18]
    r11 = v6328;

    // 0x181193886: sub r11, qword ptr [rbp - 0x58]
    r11 = v6680;

    // 0x18119388e: add r9, r11
    r9 = v6682;

    // 0x18119389c: sub r9, r12
    r9 = v6701;

    // 0x1811938a9: add r11, r9
    r11 = v6732;

    // 0x1811938ac: mov rbx, r11
    rbx = v6734;

    // 0x1811938af: mov r12, qword ptr [rbp - 0x40]
    r12 = v6135;

    // 0x1811938bb: mov r11, r10
    r11 = v6663;

    // 0x1811938be: mov r9, qword ptr [rbp - 0x70]
    r9 = v6156;

    // 0x1811938c2: sub r9, r12
    r9 = v6763;

    // 0x1811938dd: mov r9, r8
    r9 = v6589;

    // 0x1811938e0: sub r14, r12
    r14 = v6175;

    // 0x1811938e3: sub r14, r10
    r14 = v6800;

    // 0x1811938f7: sub rax, r13
    rax = t114;

    // 0x181193904: add r8, rax
    r8 = t115;

    // 0x181193907: imul r8, rsi
    r8 = v6847;

    // 0x181193919: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6269;

    // 0x18119391d: add rsi, r10
    rsi = t116;

    // 0x181193920: add rsi, 0x1797a
    rsi = t117;

    // 0x18119392b: sub rax, r8
    rax = t118;

    // 0x181193938: add rsi, rax
    rsi = t119;

    // 0x181193943: sub rax, rsi
    rax = v6901;

    // 0x181193946: add r10, rax
    r10 = t120;

    // 0x181193949: mov rsi, r9
    rsi = v6798;

    // 0x181193957: sub rax, r10
    rax = v6934;

    // 0x181193964: add r9, rax
    r9 = t121;

    // 0x181193967: mov r8, qword ptr [rbp - 0x88]
    r8 = v5819;

    // 0x181193979: sub rax, r9
    rax = v6967;

    // 0x181193986: add r9, rax
    r9 = t122;

    // 0x181193997: mov rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x1811939bd: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3197;

    // 0x1811939c4: mov r14, qword ptr [rbp - 0x48]
    r14 = v3310;

    // 0x1811939c8: sub rsi, r14
    rsi = v7093;

    // 0x1811939d2: or rax, r11
    rax = v6761;

    // 0x1811939d9: mov r10, qword ptr [rbp - 0x10]
    r10 = v6613;

    // 0x1811939e5: sub rdx, rdi
    rdx = v6638;

    // 0x1811939e8: sub rdx, r15
    rdx = v7142;

    // 0x1811939eb: sub rdx, r10
    rdx = v7150;

    // 0x1811939ee: mov r12, qword ptr [rbp - 0x100]
    r12 = v6047;

    // 0x1811939f9: mov r10, qword ptr [rbp - 0x130]
    r10 = v3271;

    // 0x181193a00: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3284;

    // 0x181193a07: sub r10, rbx
    r10 = t123;

    // 0x181193a0e: mov r11, qword ptr [rbp - 0x28]
    r11 = v6023;

    // 0x181193a12: sub r11, rbx
    r11 = t124;

    // 0x181193a15: sub r11, rax
    r11 = v7190;

    // 0x181193a20: sub r10, rax
    r10 = v7176;

    // 0x181193a23: sub r10, r11
    r10 = v7221;

    // 0x181193a26: mov rbx, r12
    rbx = v7166;

    // 0x181193a2d: mov r11, qword ptr [rbp - 0x20]
    r11 = v6818;

    // 0x181193a39: mov r11, qword ptr [rbp - 0x38]
    r11 = v7012;

    // 0x181193a45: or rbx, r8
    rbx = v6985;

    // 0x181193a48: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2792;

    // 0x181193a4f: sub r12, r14
    r12 = v7284;

    // 0x181193a55: sub r12, rsi
    r12 = v7294;

    // 0x181193a65: add rsi, r14
    rsi = v7095;

    // 0x181193a6c: add r9, rsi
    r9 = v7320;

    // 0x181193a6f: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x181193a76: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6882;

    // 0x181193a91: imul r9, qword ptr [rbp - 0xa8]
    r9 = t125;

    // 0x181193a99: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6546;

    // 0x181193aa0: add rsi, r9
    rsi = t126;

    // 0x181193aa3: add rcx, rsi
    rcx = t127;

    // 0x181193aa6: add rcx, rdi
    rcx = v7384;

    // 0x181193aa9: add rcx, r15
    rcx = v7392;

    // 0x181193aac: add rcx, qword ptr [rbp - 0x10]
    rcx = v7400;

    // 0x181193ab0: add rcx, rdx
    rcx = v7408;

    // 0x181193ab8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3284;

    // 0x181193abf: add rax, rcx
    rax = v7435;

    // 0x181193ac2: add rax, qword ptr [rbp - 0x28]
    rax = v7437;

    // 0x181193ac6: add r10, rax
    r10 = v7445;

    // 0x181193ad1: mov rax, qword ptr [rbp - 0x118]
    rax = v5279;

    // 0x181193adf: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5405;

    // 0x181193ae9: or rcx, rbx
    rcx = v7483;

    // 0x181193af6: imul rax, rcx
    rax = v7497;

    // 0x181193b07: imul rcx, qword ptr [rbp - 0xc8]
    rcx = v3297;

    // 0x181193b28: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6648;

    // 0x181193b2f: add r10, rax
    r10 = v7537;

    // 0x181193b32: add r10, qword ptr [rbp - 0x58]
    r10 = v6353;

    // 0x181193b40: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4260;

    // 0x181193b47: mov rdx, r8
    rdx = v7561;

    // 0x181193b4a: xor rdx, rax
    rdx = v7559;

    // 0x181193b51: mov rcx, rdx
    rcx = v7572;

    // 0x181193b58: mov rsi, rdx
    rsi = v7572;

    // 0x181193b7a: xor r8, r9
    r8 = v7607;

    // 0x181193b81: mov rcx, r8
    rcx = v7616;

    // 0x181193b88: mov r11, r8
    r11 = v7616;

    // 0x181193bb0: add rax, rdi
    rax = v7676;

    // 0x181193bb3: add rax, qword ptr [rbp - 0x18]
    rax = v7683;

    // 0x181193bb7: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6709;

    // 0x181193bbe: add r10, rcx
    r10 = v7699;

    // 0x181193bc1: sub rax, rcx
    rax = v7691;

    // 0x181193bc4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7042;

    // 0x181193bc8: add r10, rcx
    r10 = v7717;

    // 0x181193bcb: sub rax, rcx
    rax = v7709;

    // 0x181193bdf: add rcx, r10
    rcx = v7719;

    // 0x181193bea: mov rax, qword ptr [rbp - 0x40]
    rax = v6746;

    // 0x181193bee: add rax, qword ptr [rbp - 0x78]
    rax = v6370;

    // 0x181193bf2: add rax, qword ptr [rbp - 0xf0]
    rax = v7770;

    // 0x181193bf9: mov rcx, rax
    rcx = v7778;

    // 0x181193c09: add rax, qword ptr [rbp - 0x20]
    rax = v7790;

    // 0x181193c1f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6385;

    // 0x181193c33: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5460;

    // 0x181193c3b: add rcx, rax
    rcx = v7831;

    // 0x181193c6c: add rcx, rax
    rcx = v7880;

    // 0x181193c77: add r13, qword ptr [rbp - 0x140]
    r13 = t128;

    // 0x181193c7e: add r13, qword ptr [rbp - 0x70]
    r13 = t129;

    // 0x181193c82: add r13, qword ptr [rbp - 0x68]
    r13 = v7915;

    // 0x181193c86: add r13, qword ptr [rbp - 0xf8]
    r13 = v7923;

    // 0x181193c8d: add r13, qword ptr [rbp - 0xe0]
    r13 = v7931;

    // 0x181193c94: add r13, qword ptr [rbp - 0x38]
    r13 = v7939;

    // 0x181193ca2: add rax, r13
    rax = t130;

    // 0x181193ca5: add rax, qword ptr [rbp - 0x50]
    rax = t131;

    // 0x181193cb0: pop rbp
    rbp = v2057;

    // 0x1803ad697: mov rsp, r12
    rsp = v7340;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7332;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7416;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7453;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7513;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7749;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fd39: mov rbx, r8
    rbx = v8005;

    // 0x18000fd3c: mov rdi, rdx
    rdi = v8015;

    // 0x18000fd3f: mov rsi, rcx
    rsi = v8013;

    // 0x18000fd4c: mov rdx, rcx
    rdx = v8013;

    // 0x18000fd4f: imul rdx, rax
    rdx = t132;

    // 0x18000fd53: mov r14, rdx
    r14 = v8191;

    // 0x18000fd56: shr r14, 0x20
    r14 = t133;

    // 0x18000fd5a: mov rcx, rdx
    rcx = v8191;

    // 0x18000fd5d: shr rcx, 0x3c
    rcx = t134;

    // 0x18000fd61: shr r14, cl
    r14 = t135;

    // 0x18000fd64: xor r14, rdx
    r14 = t136;

    // 0x18000fd67: imul r14, rax
    r14 = t137;

    // 0x18000fd6b: xor r14, rsi
    r14 = t138;

    // 0x18000fd78: imul rax, r14
    rax = t139;

    // 0x18000fd86: xor r9, rsi
    r9 = t140;

    // 0x18000fd89: xor r9, rax
    r9 = t141;

    // 0x18000fd96: imul rax, r14
    rax = t142;

    // 0x18000fda4: xor r8, rax
    r8 = t143;

    // 0x18000fdb1: imul rax, r14
    rax = t144;

    // 0x18000fdbc: sub r10, rax
    r10 = t145;

    // 0x18000fdbf: lea rdx, [rsp + 0xc0]
    rdx = 0x7fff001feeb0;

    // 0x18000fdc7: mov rcx, rbx
    rcx = v8181;

    // 0x18000fdca: call r10
    rsp = 0x7fff001fede8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t146;
    *(uint8_t*)0x7fff001fee4e = t147;
    *(uint8_t*)0x7fff001fee4d = t148;
    *(uint8_t*)0x7fff001fee4c = t149;
    *(uint8_t*)0x7fff001fee4b = t150;
    *(uint8_t*)0x7fff001fee4a = t151;
    *(uint8_t*)0x7fff001fee49 = t152;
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
    *(uint8_t*)0x7fff001fee7f = t153;
    *(uint8_t*)0x7fff001fee7e = t154;
    *(uint8_t*)0x7fff001fee7d = t155;
    *(uint8_t*)0x7fff001fee7c = t156;
    *(uint8_t*)0x7fff001fee7b = t157;
    *(uint8_t*)0x7fff001fee7a = t158;
    *(uint8_t*)0x7fff001fee79 = t159;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t160;
    *(uint8_t*)0x7fff001fee26 = t161;
    *(uint8_t*)0x7fff001fee25 = t162;
    *(uint8_t*)0x7fff001fee24 = t163;
    *(uint8_t*)0x7fff001fee23 = t164;
    *(uint8_t*)0x7fff001fee22 = t165;
    *(uint8_t*)0x7fff001fee21 = t166;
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
    *(uint8_t*)0x7fff001feebf = t167;
    *(uint8_t*)0x7fff001feebe = t168;
    *(uint8_t*)0x7fff001feebd = t169;
    *(uint8_t*)0x7fff001feebc = t170;
    *(uint8_t*)0x7fff001feebb = t171;
    *(uint8_t*)0x7fff001feeba = t172;
    *(uint8_t*)0x7fff001feeb9 = t173;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t174;
    *(uint8_t*)0x7fff001feec6 = t175;
    *(uint8_t*)0x7fff001feec5 = t176;
    *(uint8_t*)0x7fff001feec4 = t177;
    *(uint8_t*)0x7fff001feec3 = t178;
    *(uint8_t*)0x7fff001feec2 = t179;
    *(uint8_t*)0x7fff001feec1 = t180;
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
    *(uint8_t*)0x7fff001feee7 = t181;
    *(uint8_t*)0x7fff001feee6 = t182;
    *(uint8_t*)0x7fff001feee5 = t183;
    *(uint8_t*)0x7fff001feee4 = t184;
    *(uint8_t*)0x7fff001feee3 = t185;
    *(uint8_t*)0x7fff001feee2 = t186;
    *(uint8_t*)0x7fff001feee1 = t187;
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
    *(uint8_t*)0x7fff001feeff = t188;
    *(uint8_t*)0x7fff001feefe = t189;
    *(uint8_t*)0x7fff001feefd = t190;
    *(uint8_t*)0x7fff001feefc = t191;
    *(uint8_t*)0x7fff001feefb = t192;
    *(uint8_t*)0x7fff001feefa = t193;
    *(uint8_t*)0x7fff001feef9 = t194;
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
    *(uint8_t*)0x7fff001fef0f = t195;
    *(uint8_t*)0x7fff001fef0e = t196;
    *(uint8_t*)0x7fff001fef0d = t197;
    *(uint8_t*)0x7fff001fef0c = t198;
    *(uint8_t*)0x7fff001fef0b = t199;
    *(uint8_t*)0x7fff001fef0a = t200;
    *(uint8_t*)0x7fff001fef09 = t201;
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
    *(uint8_t*)0x7fff001fef37 = t202;
    *(uint8_t*)0x7fff001fef36 = t203;
    *(uint8_t*)0x7fff001fef35 = t204;
    *(uint8_t*)0x7fff001fef34 = t205;
    *(uint8_t*)0x7fff001fef33 = t206;
    *(uint8_t*)0x7fff001fef32 = t207;
    *(uint8_t*)0x7fff001fef31 = t208;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef7f = t216;
    *(uint8_t*)0x7fff001fef7e = t217;
    *(uint8_t*)0x7fff001fef7d = t218;
    *(uint8_t*)0x7fff001fef7c = t219;
    *(uint8_t*)0x7fff001fef7b = t220;
    *(uint8_t*)0x7fff001fef7a = t221;
    *(uint8_t*)0x7fff001fef79 = t222;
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
    *(uint8_t*)0x7fff001fefbf = t223;
    *(uint8_t*)0x7fff001fefbe = t224;
    *(uint8_t*)0x7fff001fefbd = t225;
    *(uint8_t*)0x7fff001fefbc = t226;
    *(uint8_t*)0x7fff001fefbb = t227;
    *(uint8_t*)0x7fff001fefba = t228;
    *(uint8_t*)0x7fff001fefb9 = t229;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f2b6a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18129cae8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18129caf9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181192bfc: push rbp
    *(uint8_t*)0x7fff001fee37 = t223;
    *(uint8_t*)0x7fff001fee36 = t224;
    *(uint8_t*)0x7fff001fee35 = t225;
    *(uint8_t*)0x7fff001fee34 = t226;
    *(uint8_t*)0x7fff001fee33 = t227;
    *(uint8_t*)0x7fff001fee32 = t228;
    *(uint8_t*)0x7fff001fee31 = t229;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181192c2e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb7b58aa1cb6972f;

    // 0x181192c31: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181192c41: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb7b58aa1cb69730;

    // 0x181192c48: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2836;

    // 0x181192c57: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x181192cf4: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t230;
    *(uint8_t*)0x7fff001fee26 = t231;
    *(uint8_t*)0x7fff001fee25 = t232;
    *(uint8_t*)0x7fff001fee24 = t233;
    *(uint8_t*)0x7fff001fee23 = t234;
    *(uint8_t*)0x7fff001fee22 = t235;
    *(uint8_t*)0x7fff001fee21 = t236;
    *(uint64_t*)0x7fff001fee20 = v2849;

    // 0x181192d68: cmp r9, rcx
    *(bytes<0>*)<sym> = t237;

    // 0x181192d6f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x90;
    *(uint8_t*)0x7fff001fed86 = 0xa;
    *(uint8_t*)0x7fff001fed85 = 0x89;
    *(uint8_t*)0x7fff001fed84 = 0xd0;
    *(uint8_t*)0x7fff001fed83 = 0xfc;
    *(uint8_t*)0x7fff001fed82 = 0x35;
    *(uint8_t*)0x7fff001fed81 = 0x6a;
    *(uint64_t*)0x7fff001fed80 = v3184;

    // 0x181192d7b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t238;
    *(uint8_t*)0x7fff001fecfe = t239;
    *(uint8_t*)0x7fff001fecfd = t240;
    *(uint8_t*)0x7fff001fecfc = t241;
    *(uint8_t*)0x7fff001fecfb = t242;
    *(uint8_t*)0x7fff001fecfa = t243;
    *(uint8_t*)0x7fff001fecf9 = t244;
    *(uint64_t*)0x7fff001fecf8 = v3197;

    // 0x181192d8a: and ecx, eax
    *(bytes<0>*)<sym> = t245;

    // 0x181192d8c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t246;
    *(uint8_t*)0x7fff001fee16 = t247;
    *(uint8_t*)0x7fff001fee15 = t248;
    *(uint8_t*)0x7fff001fee14 = t249;
    *(uint8_t*)0x7fff001fee13 = t250;
    *(uint8_t*)0x7fff001fee12 = t251;
    *(uint8_t*)0x7fff001fee11 = t252;
    *(uint64_t*)0x7fff001fee10 = v3215;

    // 0x181192da3: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t253;
    *(uint8_t*)0x7fff001fecf6 = t254;
    *(uint8_t*)0x7fff001fecf5 = t255;
    *(uint8_t*)0x7fff001fecf4 = t256;
    *(uint8_t*)0x7fff001fecf3 = t257;
    *(uint8_t*)0x7fff001fecf2 = t258;
    *(uint8_t*)0x7fff001fecf1 = t259;
    *(uint64_t*)0x7fff001fecf0 = v3239;

    // 0x181192daf: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t260;
    *(uint8_t*)0x7fff001fed8e = t261;
    *(uint8_t*)0x7fff001fed8d = t262;
    *(uint8_t*)0x7fff001fed8c = t263;
    *(uint8_t*)0x7fff001fed8b = t264;
    *(uint8_t*)0x7fff001fed8a = t265;
    *(uint8_t*)0x7fff001fed89 = t266;
    *(uint64_t*)0x7fff001fed88 = v3258;

    // 0x181192dbe: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t267;
    *(uint8_t*)0x7fff001fed06 = t268;
    *(uint8_t*)0x7fff001fed05 = t269;
    *(uint8_t*)0x7fff001fed04 = t270;
    *(uint8_t*)0x7fff001fed03 = t271;
    *(uint8_t*)0x7fff001fed02 = t272;
    *(uint8_t*)0x7fff001fed01 = t273;
    *(uint64_t*)0x7fff001fed00 = v3271;

    // 0x181192dcd: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t274;
    *(uint8_t*)0x7fff001fed76 = t275;
    *(uint8_t*)0x7fff001fed75 = t276;
    *(uint8_t*)0x7fff001fed74 = t277;
    *(uint8_t*)0x7fff001fed73 = t278;
    *(uint8_t*)0x7fff001fed72 = t279;
    *(uint8_t*)0x7fff001fed71 = t280;
    *(uint64_t*)0x7fff001fed70 = v3284;

    // 0x181192ddc: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t281;
    *(uint8_t*)0x7fff001fed6e = t282;
    *(uint8_t*)0x7fff001fed6d = t283;
    *(uint8_t*)0x7fff001fed6c = t284;
    *(uint8_t*)0x7fff001fed6b = t285;
    *(uint8_t*)0x7fff001fed6a = t286;
    *(uint8_t*)0x7fff001fed69 = t287;
    *(uint64_t*)0x7fff001fed68 = v3297;

    // 0x181192df5: mov qword ptr [rax + rdx], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3310;

    // 0x181192df9: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3310;

    // 0x181192e09: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfba770800de9cd90;

    // 0x181192e78: cmp rax, rbx
    *(bytes<0>*)<sym> = v3426;

    // 0x181192eb1: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3353;

    // 0x181192ec3: cmp rcx, r9
    *(bytes<0>*)<sym> = v3546;

    // 0x181192ed5: imul eax, r15d, 0x323ceb17
    *(bytes<0>*)<sym> = t288;

    // 0x181192ede: shl esi, cl
    *(bytes<0>*)<sym> = t289;

    // 0x181192ee0: xor esi, eax
    *(bytes<0>*)<sym> = t290;

    // 0x181192eed: shr eax, cl
    *(bytes<0>*)<sym> = t291;

    // 0x181192eef: xor eax, esi
    *(bytes<0>*)<sym> = t292;

    // 0x181192ef5: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x181192f05: shl r11d, cl
    *(bytes<0>*)<sym> = t293;

    // 0x181192f0e: xor r11d, eax
    *(bytes<0>*)<sym> = t294;

    // 0x181192f1e: imul r11d, eax
    *(bytes<0>*)<sym> = t295;

    // 0x181192f3b: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3775;

    // 0x181192f47: and r9d, ebx
    *(bytes<0>*)<sym> = t296;

    // 0x181192f4a: and eax, ebx
    *(bytes<0>*)<sym> = t296;

    // 0x181192f4c: and r15d, ebx
    *(bytes<0>*)<sym> = t296;

    // 0x181192f4f: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x181192f5c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3755;

    // 0x181192f6a: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t297;
    *(uint8_t*)0x7fff001fedfe = t298;
    *(uint8_t*)0x7fff001fedfd = t299;
    *(uint8_t*)0x7fff001fedfc = t300;
    *(uint8_t*)0x7fff001fedfb = t301;
    *(uint8_t*)0x7fff001fedfa = t302;
    *(uint8_t*)0x7fff001fedf9 = t303;
    *(uint64_t*)0x7fff001fedf8 = v3740;

    // 0x181192f6e: shr edi, 0xd
    *(bytes<0>*)<sym> = t304;

    // 0x181192f74: and r13d, ebx
    *(bytes<0>*)<sym> = t305;

    // 0x181192f83: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181192f8d: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181192f9a: and r11d, ebx
    *(bytes<0>*)<sym> = t305;

    // 0x181192fa3: and ebx, edi
    *(bytes<0>*)<sym> = t306;

    // 0x181192fa5: shl edi, 0xd
    *(bytes<0>*)<sym> = t307;

    // 0x181192fa8: or edi, r15d
    *(bytes<0>*)<sym> = t308;

    // 0x181192fb4: shr r15d, 0x1a
    *(bytes<0>*)<sym> = t309;

    // 0x181192fbb: cmp r13w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181192fc6: test r12d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181192fd7: cmp bx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181192fe4: test r14d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181193001: movzx eax, r15b
    *(bytes<0>*)<sym> = t310;
    *(bytes<0>*)<sym> = t311;

    // 0x181193005: shl eax, 0x1a
    *(bytes<0>*)<sym> = t312;

    // 0x181193008: and edi, 0x3ffffff
    *(bytes<0>*)<sym> = t313;

    // 0x18119300e: or edi, eax
    *(bytes<0>*)<sym> = t314;

    // 0x1811930c6: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4260;

    // 0x18119314a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xefcbd1c343691d68;

    // 0x18119315a: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4512;

    // 0x181193252: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4799;

    // 0x18119329e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811932af: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4906;

    // 0x1811932e2: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4977;

    // 0x181193369: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5137;

    // 0x181193393: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5192;

    // 0x1811933dc: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5279;

    // 0x18119341d: mov dword ptr [rdx + rcx], edi
    *(uint8_t*)0x7fff001feda3 = t315;
    *(uint8_t*)0x7fff001feda2 = t316;
    *(uint8_t*)0x7fff001feda1 = t317;
    *(uint32_t*)0x7fff001feda0 = v4161;

    // 0x18119343e: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x94c4afdc05159e4c;

    // 0x181193444: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5405;

    // 0x181193476: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5460;

    // 0x181193484: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x27;
    *(uint8_t*)0x7fff001fed16 = 0x58;
    *(uint8_t*)0x7fff001fed15 = 0x85;
    *(uint8_t*)0x7fff001fed14 = 0xbc;
    *(uint8_t*)0x7fff001fed13 = 0x73;
    *(uint8_t*)0x7fff001fed12 = 0xcc;
    *(uint8_t*)0x7fff001fed11 = 0x1c;
    *(uint64_t*)0x7fff001fed10 = v5489;

    // 0x1811934a9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t318;
    *(uint8_t*)0x7fff001fee1e = t319;
    *(uint8_t*)0x7fff001fee1d = t320;
    *(uint8_t*)0x7fff001fee1c = t321;
    *(uint8_t*)0x7fff001fee1b = t322;
    *(uint8_t*)0x7fff001fee1a = t323;
    *(uint8_t*)0x7fff001fee19 = t324;
    *(uint64_t*)0x7fff001fee18 = v5539;

    // 0x1811934b0: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t325;
    *(uint8_t*)0x7fff001fedb6 = t326;
    *(uint8_t*)0x7fff001fedb5 = t327;
    *(uint8_t*)0x7fff001fedb4 = t328;
    *(uint8_t*)0x7fff001fedb3 = t329;
    *(uint8_t*)0x7fff001fedb2 = t330;
    *(uint8_t*)0x7fff001fedb1 = t331;
    *(uint64_t*)0x7fff001fedb0 = v5165;

    // 0x181193503: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5652;

    // 0x18119358f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5819;

    // 0x1811935a9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7fbfc10a4c587d0b;

    // 0x1811935ec: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9763bcd724afd9fe;

    // 0x18119362c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x29613f61b875d0c5;

    // 0x18119363e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = v3315;
    *(uint8_t*)0x7fff001fee0e = v3316;
    *(uint8_t*)0x7fff001fee0d = v3317;
    *(uint8_t*)0x7fff001fee0c = v3318;
    *(uint8_t*)0x7fff001fee0b = v5348;
    *(uint8_t*)0x7fff001fee0a = v5349;
    *(uint8_t*)0x7fff001fee09 = v5350;
    *(uint64_t*)0x7fff001fee08 = v6023;

    // 0x181193651: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6047;

    // 0x1811936a6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6135;

    // 0x1811936b4: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v6156;

    // 0x1811936ec: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t332;
    *(uint8_t*)0x7fff001fedce = t333;
    *(uint8_t*)0x7fff001fedcd = t334;
    *(uint8_t*)0x7fff001fedcc = t335;
    *(uint8_t*)0x7fff001fedcb = t336;
    *(uint8_t*)0x7fff001fedca = t337;
    *(uint8_t*)0x7fff001fedc9 = t338;
    *(uint64_t*)0x7fff001fedc8 = v6269;

    // 0x181193732: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6328;

    // 0x181193740: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6353;

    // 0x181193752: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xfc;
    *(uint8_t*)0x7fff001fedbe = 0x83;
    *(uint8_t*)0x7fff001fedbd = 0xcd;
    *(uint8_t*)0x7fff001fedbc = 0xa7;
    *(uint8_t*)0x7fff001fedbb = 0xaf;
    *(uint8_t*)0x7fff001fedba = 0xf8;
    *(uint8_t*)0x7fff001fedb9 = 0x65;
    *(uint64_t*)0x7fff001fedb8 = v6370;

    // 0x18119375a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x3;
    *(uint8_t*)0x7fff001fedb6 = 0x19;
    *(uint8_t*)0x7fff001fedb5 = 0x1;
    *(uint8_t*)0x7fff001fedb4 = 0x1a;
    *(uint8_t*)0x7fff001fedb3 = 0x2d;
    *(uint8_t*)0x7fff001fedb2 = 0xea;
    *(uint8_t*)0x7fff001fedb1 = 0x74;
    *(uint64_t*)0x7fff001fedb0 = v6385;

    // 0x18119380d: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t339;
    *(uint8_t*)0x7fff001fed66 = t340;
    *(uint8_t*)0x7fff001fed65 = t341;
    *(uint8_t*)0x7fff001fed64 = t342;
    *(uint8_t*)0x7fff001fed63 = t343;
    *(uint8_t*)0x7fff001fed62 = t344;
    *(uint8_t*)0x7fff001fed61 = t345;
    *(uint64_t*)0x7fff001fed60 = v6546;

    // 0x181193847: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t346;
    *(uint8_t*)0x7fff001fee26 = t347;
    *(uint8_t*)0x7fff001fee25 = t348;
    *(uint8_t*)0x7fff001fee24 = t349;
    *(uint8_t*)0x7fff001fee23 = t350;
    *(uint8_t*)0x7fff001fee22 = t351;
    *(uint8_t*)0x7fff001fee21 = t352;
    *(uint64_t*)0x7fff001fee20 = v6613;

    // 0x18119386a: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6648;

    // 0x18119388a: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6682;

    // 0x181193895: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6709;

    // 0x1811938b7: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6746;

    // 0x1811938d6: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6783;

    // 0x1811938f3: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6818;

    // 0x18119390b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t353;
    *(uint8_t*)0x7fff001fedc6 = t354;
    *(uint8_t*)0x7fff001fedc5 = t355;
    *(uint8_t*)0x7fff001fedc4 = t356;
    *(uint8_t*)0x7fff001fedc3 = t357;
    *(uint8_t*)0x7fff001fedc2 = t358;
    *(uint8_t*)0x7fff001fedc1 = t359;
    *(uint64_t*)0x7fff001fedc0 = v6855;

    // 0x181193927: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t360;
    *(uint8_t*)0x7fff001fede6 = t361;
    *(uint8_t*)0x7fff001fede5 = t362;
    *(uint8_t*)0x7fff001fede4 = t363;
    *(uint8_t*)0x7fff001fede3 = t364;
    *(uint8_t*)0x7fff001fede2 = t365;
    *(uint8_t*)0x7fff001fede1 = t366;
    *(uint64_t*)0x7fff001fede0 = v6882;

    // 0x18119393f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6919;

    // 0x181193950: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6952;

    // 0x181193972: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6987;

    // 0x181193989: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t367;
    *(uint8_t*)0x7fff001fedfe = t368;
    *(uint8_t*)0x7fff001fedfd = t369;
    *(uint8_t*)0x7fff001fedfc = t370;
    *(uint8_t*)0x7fff001fedfb = t371;
    *(uint8_t*)0x7fff001fedfa = t372;
    *(uint8_t*)0x7fff001fedf9 = t373;
    *(uint64_t*)0x7fff001fedf8 = v7012;

    // 0x1811939a2: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7042;

    // 0x1811939b1: or qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5192;

    // 0x1811939e1: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7127;

    // 0x181193a1c: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7206;

    // 0x181193a35: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7245;

    // 0x181193a41: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7262;

    // 0x181193a7a: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t374;
    *(uint8_t*)0x7fff001fee46 = t375;
    *(uint8_t*)0x7fff001fee45 = t376;
    *(uint8_t*)0x7fff001fee44 = t377;
    *(uint8_t*)0x7fff001fee43 = t378;
    *(uint8_t*)0x7fff001fee42 = t379;
    *(uint8_t*)0x7fff001fee41 = t380;
    *(uint64_t*)0x7fff001fee40 = v7342;

    // 0x181193a7e: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7332;

    // 0x181193ab3: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t381;
    *(uint8_t*)0x7fff001feebe = t382;
    *(uint8_t*)0x7fff001feebd = t383;
    *(uint8_t*)0x7fff001feebc = t384;
    *(uint8_t*)0x7fff001feebb = t385;
    *(uint8_t*)0x7fff001feeba = t386;
    *(uint8_t*)0x7fff001feeb9 = t387;
    *(uint64_t*)0x7fff001feeb8 = v7416;

    // 0x181193ac9: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t388;
    *(uint8_t*)0x7fff001feec6 = t389;
    *(uint8_t*)0x7fff001feec5 = t390;
    *(uint8_t*)0x7fff001feec4 = t391;
    *(uint8_t*)0x7fff001feec3 = t392;
    *(uint8_t*)0x7fff001feec2 = t393;
    *(uint8_t*)0x7fff001feec1 = t394;
    *(uint64_t*)0x7fff001feec0 = v7453;

    // 0x181193b0f: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t395;
    *(uint8_t*)0x7fff001fef36 = t396;
    *(uint8_t*)0x7fff001fef35 = t397;
    *(uint8_t*)0x7fff001fef34 = t398;
    *(uint8_t*)0x7fff001fef33 = t399;
    *(uint8_t*)0x7fff001fef32 = t400;
    *(uint8_t*)0x7fff001fef31 = t401;
    *(uint64_t*)0x7fff001fef30 = v7513;

    // 0x181193be2: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7749;

    // 0x181193c0d: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7798;

    // 0x181193c3e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7845;

    // 0x181193c6f: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7888;

    // 0x1803ad69a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = 0x1803ad69f;

    // 0x1803ad6a7: call 0x18000fd26
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd6;
    *(uint64_t*)0x7fff001feff8 = 0x1803ad6ac;

    // 0x18000fd26: push r15
    *(uint8_t*)0x7fff001feff7 = t402;
    *(uint8_t*)0x7fff001feff6 = t403;
    *(uint8_t*)0x7fff001feff5 = t404;
    *(uint8_t*)0x7fff001feff4 = t405;
    *(uint8_t*)0x7fff001feff3 = t406;
    *(uint8_t*)0x7fff001feff2 = t407;
    *(uint8_t*)0x7fff001feff1 = t408;
    *(uint64_t*)0x7fff001feff0 = v8021;

    // 0x18000fd28: push r14
    *(uint8_t*)0x7fff001fefef = t409;
    *(uint8_t*)0x7fff001fefee = t410;
    *(uint8_t*)0x7fff001fefed = t411;
    *(uint8_t*)0x7fff001fefec = t412;
    *(uint8_t*)0x7fff001fefeb = t413;
    *(uint8_t*)0x7fff001fefea = t414;
    *(uint8_t*)0x7fff001fefe9 = t415;
    *(uint64_t*)0x7fff001fefe8 = v8025;

    // 0x18000fd2a: push r13
    *(uint8_t*)0x7fff001fefe7 = t416;
    *(uint8_t*)0x7fff001fefe6 = t417;
    *(uint8_t*)0x7fff001fefe5 = t418;
    *(uint8_t*)0x7fff001fefe4 = t419;
    *(uint8_t*)0x7fff001fefe3 = t420;
    *(uint8_t*)0x7fff001fefe2 = t421;
    *(uint8_t*)0x7fff001fefe1 = t422;
    *(uint64_t*)0x7fff001fefe0 = v8045;

    // 0x18000fd2c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8035;

    // 0x18000fd2e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t423;
    *(uint8_t*)0x7fff001fefd6 = t424;
    *(uint8_t*)0x7fff001fefd5 = t425;
    *(uint8_t*)0x7fff001fefd4 = t426;
    *(uint8_t*)0x7fff001fefd3 = t427;
    *(uint8_t*)0x7fff001fefd2 = t428;
    *(uint8_t*)0x7fff001fefd1 = t429;
    *(uint64_t*)0x7fff001fefd0 = v8041;

    // 0x18000fd2f: push rdi
    *(uint8_t*)0x7fff001fefcf = t430;
    *(uint8_t*)0x7fff001fefce = t431;
    *(uint8_t*)0x7fff001fefcd = t432;
    *(uint8_t*)0x7fff001fefcc = t433;
    *(uint8_t*)0x7fff001fefcb = t434;
    *(uint8_t*)0x7fff001fefca = t435;
    *(uint8_t*)0x7fff001fefc9 = t436;
    *(uint64_t*)0x7fff001fefc8 = v7999;

    // 0x18000fd30: push rbp
    *(uint8_t*)0x7fff001fefc7 = t437;
    *(uint8_t*)0x7fff001fefc6 = t438;
    *(uint8_t*)0x7fff001fefc5 = t439;
    *(uint8_t*)0x7fff001fefc4 = t440;
    *(uint8_t*)0x7fff001fefc3 = t441;
    *(uint8_t*)0x7fff001fefc2 = t442;
    *(uint8_t*)0x7fff001fefc1 = t443;
    *(uint64_t*)0x7fff001fefc0 = v8055;

    // 0x18000fd31: push rbx
    *(uint8_t*)0x7fff001fefbf = t444;
    *(uint8_t*)0x7fff001fefbe = t445;
    *(uint8_t*)0x7fff001fefbd = t446;
    *(uint8_t*)0x7fff001fefbc = t447;
    *(uint8_t*)0x7fff001fefbb = t448;
    *(uint8_t*)0x7fff001fefba = t449;
    *(uint8_t*)0x7fff001fefb9 = t450;
    *(uint64_t*)0x7fff001fefb8 = v8033;

    // 0x18000fdca: call r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x80;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0xfd;
    *(uint64_t*)0x7fff001fede8 = 0x18000fdcd;

    // 0xa6a4345530c7b22: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t451;
    *(uint8_t*)0x7989b04cd49af994 = t451;

    // 0xa6a4345530c7b24: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t452;
    *(uint8_t*)0x7989b04cd49af994 = t452;

    // 0xa6a4345530c7b26: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t453;
    *(uint8_t*)0x7989b04cd49af994 = t453;

    // 0xa6a4345530c7b28: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t454;
    *(uint8_t*)0x7989b04cd49af994 = t454;

    // 0xa6a4345530c7b2a: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t455;
    *(uint8_t*)0x7989b04cd49af994 = t455;

    // 0xa6a4345530c7b2c: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t456;
    *(uint8_t*)0x7989b04cd49af994 = t456;

    // 0xa6a4345530c7b2e: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t457;
    *(uint8_t*)0x7989b04cd49af994 = t457;

    // 0xa6a4345530c7b30: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t458;
    *(uint8_t*)0x7989b04cd49af994 = t458;

    // 0xa6a4345530c7b32: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t459;
    *(uint8_t*)0x7989b04cd49af994 = t459;

    // 0xa6a4345530c7b34: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t460;
    *(uint8_t*)0x7989b04cd49af994 = t460;

    // 0xa6a4345530c7b36: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t461;
    *(uint8_t*)0x7989b04cd49af994 = t461;

    // 0xa6a4345530c7b38: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t462;
    *(uint8_t*)0x7989b04cd49af994 = t462;

    // 0xa6a4345530c7b3a: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t463;
    *(uint8_t*)0x7989b04cd49af994 = t463;

    // 0xa6a4345530c7b3c: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t464;
    *(uint8_t*)0x7989b04cd49af994 = t464;

    // 0xa6a4345530c7b3e: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t465;
    *(uint8_t*)0x7989b04cd49af994 = t465;

    // 0xa6a4345530c7b40: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t466;
    *(uint8_t*)0x7989b04cd49af994 = t466;

    // 0xa6a4345530c7b42: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t467;
    *(uint8_t*)0x7989b04cd49af994 = t467;

    // 0xa6a4345530c7b44: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t468;
    *(uint8_t*)0x7989b04cd49af994 = t468;

    // 0xa6a4345530c7b46: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t469;
    *(uint8_t*)0x7989b04cd49af994 = t469;

    // 0xa6a4345530c7b48: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t470;
    *(uint8_t*)0x7989b04cd49af994 = t470;

    // 0xa6a4345530c7b4a: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t471;
    *(uint8_t*)0x7989b04cd49af994 = t471;

    // 0xa6a4345530c7b4c: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t472;
    *(uint8_t*)0x7989b04cd49af994 = t472;

    // 0xa6a4345530c7b4e: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t473;
    *(uint8_t*)0x7989b04cd49af994 = t473;

    // 0xa6a4345530c7b50: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t474;
    *(uint8_t*)0x7989b04cd49af994 = t474;

    // 0xa6a4345530c7b52: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t475;
    *(uint8_t*)0x7989b04cd49af994 = t475;

    // 0xa6a4345530c7b54: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t476;
    *(uint8_t*)0x7989b04cd49af994 = t476;

    // 0xa6a4345530c7b56: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t477;
    *(uint8_t*)0x7989b04cd49af994 = t477;

    // 0xa6a4345530c7b58: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t478;
    *(uint8_t*)0x7989b04cd49af994 = t478;

    // 0xa6a4345530c7b5a: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t479;
    *(uint8_t*)0x7989b04cd49af994 = t479;

    // 0xa6a4345530c7b5c: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t480;
    *(uint8_t*)0x7989b04cd49af994 = t480;

    // 0xa6a4345530c7b5e: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t481;
    *(uint8_t*)0x7989b04cd49af994 = t481;

    // 0xa6a4345530c7b60: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t482;
    *(uint8_t*)0x7989b04cd49af994 = t482;

    // 0xa6a4345530c7b62: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t483;
    *(uint8_t*)0x7989b04cd49af994 = t483;

    // 0xa6a4345530c7b64: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t484;
    *(uint8_t*)0x7989b04cd49af994 = t484;

    // 0xa6a4345530c7b66: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t485;
    *(uint8_t*)0x7989b04cd49af994 = t485;

    // 0xa6a4345530c7b68: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t486;
    *(uint8_t*)0x7989b04cd49af994 = t486;

    // 0xa6a4345530c7b6a: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t487;
    *(uint8_t*)0x7989b04cd49af994 = t487;

    // 0xa6a4345530c7b6c: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t488;
    *(uint8_t*)0x7989b04cd49af994 = t488;

    // 0xa6a4345530c7b6e: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t489;
    *(uint8_t*)0x7989b04cd49af994 = t489;

    // 0xa6a4345530c7b70: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t490;
    *(uint8_t*)0x7989b04cd49af994 = t490;

    // 0xa6a4345530c7b72: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t491;
    *(uint8_t*)0x7989b04cd49af994 = t491;

    // 0xa6a4345530c7b74: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t492;
    *(uint8_t*)0x7989b04cd49af994 = t492;

    // 0xa6a4345530c7b76: add byte ptr [rax], al
    *(uint8_t*)0x7989b04cd49af994 = t493;
    *(uint8_t*)0x7989b04cd49af994 = t493;
```
