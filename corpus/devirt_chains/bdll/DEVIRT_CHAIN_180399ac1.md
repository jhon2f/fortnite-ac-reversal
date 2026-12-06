# Devirtualized pseudocode — chain bdll_180399ac1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180399ac1` |
| seed | `0x855103e6b60bd8ea` |
| insns_emulated | `3437` |
| expected_insns | `973` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xae873dac349f50d5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 950 |
| raw mem_writes | 6003 |
| stmts after lifting | 2323 |
| constant-only writes before fold | 1393 |
| constant-only writes after fold  | 1393 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 733 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x500d6018a3009cc8
   rcx = 0xb5789ef8914421b7
   rdx = 0x80000
   r12 = 0x5030e3c5859f2be9
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xae873dac349f50d7
```

## CSE common sub-expressions

```
    t1 = (v2994 ^ v2992)
    t2 = (v2996 * v2992)
    t3 = (v3007 >> 0x3c)
    t4 = (v3016 >> 0x20)
    t5 = (v3018 >> (zext<64>(extract<7:0>(v3009)) & 0x3f))
    t6 = (v3034 ^ v3032)
    t7 = (v3036 * v3032)
    t8 = (v3047 >> 0x3c)
    t9 = (v3056 >> 0x20)
   t10 = (v3058 >> (zext<64>(extract<7:0>(v3049)) & 0x3f))
   t11 = (v3025 ^ v3003)
   t12 = (v3072 * v2992)
   t13 = (v3065 ^ v3043)
   t14 = (v3083 * v3032)
   t15 = (v3090 ^ v3079)
   t16 = (v3101 ^ v3094)
   t17 = (v3112 ^ v3110)
   t18 = (v3114 * v3110)
   t19 = (v3125 >> 0x3c)
   t20 = (v3134 >> 0x20)
   t21 = (v3136 >> (zext<64>(extract<7:0>(v3127)) & 0x3f))
   t22 = (v3143 ^ v3121)
   t23 = (v3150 * v3110)
   t24 = (v3157 ^ v3079)
   t25 = (v3168 ^ v3161)
   t26 = (v3170 | v3103)
   t27 = concat(0x0, ((v3189 == 1) ? 0x1 : 0x0))
   t28 = (v3195 ^ v3193)
   t29 = (v3197 * v3193)
   t30 = (v3208 >> 0x3c)
   t31 = (v3217 >> 0x20)
   t32 = (v3219 >> (zext<64>(extract<7:0>(v3210)) & 0x3f))
   t33 = (v3226 ^ v3204)
   t34 = (v3233 * v3193)
   t35 = (v3240 ^ v3079)
   t36 = concat(0x0, ((v3259 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3265)
   t38 = (v3284 * v3266)
   t39 = (v3286 + v2234)
   t40 = (v3672 - v2794)
   t41 = (v3682 - v3665)
   t42 = (v3692 + v3684)
   t43 = (v3665 + v2794)
   t44 = (v3744 - v3737)
   t45 = (v3754 + v3746)
   t46 = (v3766 + v2794)
   t47 = (v3813 - v3625)
   t48 = (v3857 - v3823)
   t49 = (v3873 + v3865)
   t50 = (v3823 + v3625)
   t51 = (v4093 - v4086)
   t52 = (v4103 + v4095)
   t53 = (v4086 + v4117)
   t54 = (v4176 - v4169)
   t55 = (v4186 + v4178)
   t56 = (v4169 + v4117)
   t57 = (v3674 - v4259)
   t58 = (v4274 + v4266)
   t59 = (v4259 + v4117)
   t60 = (v4482 ^ v3514)
   t61 = (v4499 - v4490)
   t62 = (v4529 ^ v4527)
   t63 = (v4531 * v4527)
   t64 = (v4542 >> 0x3c)
   t65 = (v4551 >> 0x20)
   t66 = (v4553 >> (zext<64>(extract<7:0>(v4544)) & 0x3f))
   t67 = (v4567 + v4506)
   t68 = (v4560 ^ v4538)
   t69 = (v4577 * v4527)
   t70 = (v4584 ^ v3079)
   t71 = (v4595 + v4588)
   t72 = (v4597 * v3266)
   t73 = (v4912 - v4860)
   t74 = (v4922 + v4860)
   t75 = (v5098 - v5105)
   t76 = (v5121 + v5113)
   t77 = (v5260 - v5179)
   t78 = (v5601 - v5270)
   t79 = (v5603 - v5289)
   t80 = (v5643 + v5635)
   t81 = (v5790 + v5270)
   t82 = (v5800 - v5792)
   t83 = (v6132 - v5270)
   t84 = (v6134 - v5289)
   t85 = (v6166 + v6158)
   t86 = (v5792 + v3447)
   t87 = (v6192 + v6184)
   t88 = (v6249 * v6251)
   t89 = (v6257 | v3266)
   t90 = (v6273 * v6251)
   t91 = (v6281 * v6279)
   t92 = (v6283 + v6253)
   t93 = (v6295 * v6251)
   t94 = (v6297 + v4490)
   t95 = (v6275 * v6247)
   t96 = (v6251 * v6279)
   t97 = (v6301 + v6309)
   t98 = (v6313 + v6309)
   t99 = (v6287 + v6335)
  t100 = (v6325 - v6335)
  t101 = (v6443 * v6445)
  t102 = (v6451 * v6445)
  t103 = (v6459 * v6457)
  t104 = (v6461 + v6447)
  t105 = (v6473 * v6445)
  t106 = (v6475 + v2794)
  t107 = (v6453 * v6441)
  t108 = (v6445 * v6457)
  t109 = (v6479 + v6487)
  t110 = (v6491 + v6487)
  t111 = (v6465 + v6511)
  t112 = (v6503 - v6511)
  t113 = (v6556 * v6558)
  t114 = (v6266 * v6558)
  t115 = (v6570 * v6568)
  t116 = (v6572 + v6560)
  t117 = (v6564 * v6554)
  t118 = (v6588 * v6558)
  t119 = (v6590 + v3766)
  t120 = (v6558 * v6568)
  t121 = (v6594 + v6584)
  t122 = (v6602 + v6584)
  t123 = (v6576 + v6622)
  t124 = (v6614 - v6622)
  t125 = (v7466 * v3266)
  t126 = (v7472 + v7468)
  t127 = (v7468 - v7482)
  t128 = (v7494 + v7486)
  t129 = (v7516 + v7508)
  t130 = (v7508 - v7526)
  t131 = (v7538 + v7530)
  t132 = (v7560 + v7552)
  t133 = (v7582 + v7574)
  t134 = (v7482 + v3290)
  t135 = (v7604 + v7526)
  t136 = (v7644 + v7636)
  t137 = (v7646 + v6226)
  t138 = (v7856 * v7854)
  t139 = (v7862 >> 0x20)
  t140 = (v7871 >> 0x3c)
  t141 = (v7864 >> (zext<64>(extract<7:0>(v7873)) & 0x3f))
  t142 = (v7880 ^ v7858)
  t143 = (v7887 * v7854)
  t144 = (v7894 ^ v7694)
  t145 = (v7919 * v7898)
  t146 = (v7925 ^ v7921)
  t147 = (v7850 << (zext<64>(extract<7:0>(v7927)) & 0x3f))
  t148 = (v7957 * v7898)
  t149 = (v7963 ^ v7848)
  t150 = (v7965 ^ v7959)
  t151 = (v7979 * v7898)
  t152 = (v7985 - v7981)
  t153 = extract<63:56>(v2059)
  t154 = extract<55:48>(v2059)
  t155 = extract<47:40>(v2059)
  t156 = extract<39:32>(v2059)
  t157 = extract<31:24>(v2059)
  t158 = extract<23:16>(v2059)
  t159 = extract<15:8>(v2059)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2056)
  t168 = extract<55:48>(v2056)
  t169 = extract<47:40>(v2056)
  t170 = extract<39:32>(v2056)
  t171 = extract<31:24>(v2056)
  t172 = extract<23:16>(v2056)
  t173 = extract<15:8>(v2056)
  t174 = extract<63:56>(v2048)
  t175 = extract<55:48>(v2048)
  t176 = extract<47:40>(v2048)
  t177 = extract<39:32>(v2048)
  t178 = extract<31:24>(v2048)
  t179 = extract<23:16>(v2048)
  t180 = extract<15:8>(v2048)
  t181 = extract<63:56>(v2049)
  t182 = extract<55:48>(v2049)
  t183 = extract<47:40>(v2049)
  t184 = extract<39:32>(v2049)
  t185 = extract<31:24>(v2049)
  t186 = extract<23:16>(v2049)
  t187 = extract<15:8>(v2049)
  t188 = extract<63:56>(v2055)
  t189 = extract<55:48>(v2055)
  t190 = extract<47:40>(v2055)
  t191 = extract<39:32>(v2055)
  t192 = extract<31:24>(v2055)
  t193 = extract<23:16>(v2055)
  t194 = extract<15:8>(v2055)
  t195 = extract<63:56>(v2054)
  t196 = extract<55:48>(v2054)
  t197 = extract<47:40>(v2054)
  t198 = extract<39:32>(v2054)
  t199 = extract<31:24>(v2054)
  t200 = extract<23:16>(v2054)
  t201 = extract<15:8>(v2054)
  t202 = extract<63:56>(v2051)
  t203 = extract<55:48>(v2051)
  t204 = extract<47:40>(v2051)
  t205 = extract<39:32>(v2051)
  t206 = extract<31:24>(v2051)
  t207 = extract<23:16>(v2051)
  t208 = extract<15:8>(v2051)
  t209 = extract<63:56>(v2247)
  t210 = extract<55:48>(v2247)
  t211 = extract<47:40>(v2247)
  t212 = extract<39:32>(v2247)
  t213 = extract<31:24>(v2247)
  t214 = extract<23:16>(v2247)
  t215 = extract<15:8>(v2247)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2053)
  t224 = extract<55:48>(v2053)
  t225 = extract<47:40>(v2053)
  t226 = extract<39:32>(v2053)
  t227 = extract<31:24>(v2053)
  t228 = extract<23:16>(v2053)
  t229 = extract<15:8>(v2053)
  t230 = extract<63:56>(v2057)
  t231 = extract<55:48>(v2057)
  t232 = extract<47:40>(v2057)
  t233 = extract<39:32>(v2057)
  t234 = extract<31:24>(v2057)
  t235 = extract<23:16>(v2057)
  t236 = extract<15:8>(v2057)
  t237 = (v3244 - v3251)
  t238 = (extract<31:0>(v3263) & extract<31:0>(v3191))
  t239 = extract<63:56>(v3266)
  t240 = extract<55:48>(v3266)
  t241 = extract<47:40>(v3266)
  t242 = extract<39:32>(v3266)
  t243 = extract<31:24>(v3265)
  t244 = extract<23:16>(v3265)
  t245 = extract<15:8>(v3265)
  t246 = extract<63:56>(v3290)
  t247 = extract<55:48>(v3290)
  t248 = extract<47:40>(v3290)
  t249 = extract<39:32>(v3290)
  t250 = extract<31:24>(v3290)
  t251 = extract<23:16>(v3290)
  t252 = extract<15:8>(v3290)
  t253 = extract<63:56>(v3460)
  t254 = extract<55:48>(v3460)
  t255 = extract<47:40>(v3460)
  t256 = extract<39:32>(v3460)
  t257 = extract<31:24>(v3460)
  t258 = extract<23:16>(v3460)
  t259 = extract<15:8>(v3460)
  t260 = extract<63:56>(v3473)
  t261 = extract<55:48>(v3473)
  t262 = extract<47:40>(v3473)
  t263 = extract<39:32>(v3473)
  t264 = extract<31:24>(v3473)
  t265 = extract<23:16>(v3473)
  t266 = extract<15:8>(v3473)
  t267 = extract<63:56>(v3486)
  t268 = extract<55:48>(v3486)
  t269 = extract<47:40>(v3486)
  t270 = extract<39:32>(v3486)
  t271 = extract<31:24>(v3486)
  t272 = extract<23:16>(v3486)
  t273 = extract<15:8>(v3486)
  t274 = extract<63:56>(v3499)
  t275 = extract<55:48>(v3499)
  t276 = extract<47:40>(v3499)
  t277 = extract<39:32>(v3499)
  t278 = extract<31:24>(v3499)
  t279 = extract<23:16>(v3499)
  t280 = extract<15:8>(v3499)
  t281 = extract<63:56>(v3514)
  t282 = extract<55:48>(v3514)
  t283 = extract<47:40>(v3514)
  t284 = extract<39:32>(v3514)
  t285 = extract<31:24>(v3514)
  t286 = extract<23:16>(v3514)
  t287 = extract<15:8>(v3514)
  t288 = extract<63:56>(v2794)
  t289 = extract<55:48>(v2794)
  t290 = extract<47:40>(v2794)
  t291 = extract<39:32>(v2794)
  t292 = extract<31:24>(v2794)
  t293 = extract<23:16>(v2794)
  t294 = extract<15:8>(v2794)
  t295 = extract<63:56>(v3512)
  t296 = extract<55:48>(v3512)
  t297 = extract<47:40>(v3512)
  t298 = extract<39:32>(v3512)
  t299 = extract<31:24>(v3512)
  t300 = extract<23:16>(v3512)
  t301 = extract<15:8>(v3512)
  t302 = extract<63:56>(v4208)
  t303 = extract<55:48>(v4208)
  t304 = extract<47:40>(v4208)
  t305 = extract<39:32>(v4208)
  t306 = extract<31:24>(v4208)
  t307 = extract<23:16>(v4208)
  t308 = extract<15:8>(v4208)
  t309 = extract<63:56>(v4298)
  t310 = extract<55:48>(v4298)
  t311 = extract<47:40>(v4298)
  t312 = extract<39:32>(v4298)
  t313 = extract<31:24>(v4298)
  t314 = extract<23:16>(v4298)
  t315 = extract<15:8>(v4298)
  t316 = extract<63:56>(v4490)
  t317 = extract<55:48>(v4490)
  t318 = extract<47:40>(v4490)
  t319 = extract<39:32>(v4490)
  t320 = extract<31:24>(v4490)
  t321 = extract<23:16>(v4490)
  t322 = extract<15:8>(v4490)
  t323 = extract<63:56>(v4841)
  t324 = extract<55:48>(v4841)
  t325 = extract<47:40>(v4841)
  t326 = extract<39:32>(v4841)
  t327 = extract<31:24>(v4841)
  t328 = extract<23:16>(v4841)
  t329 = extract<15:8>(v4841)
  t330 = extract<63:56>(v5270)
  t331 = extract<55:48>(v5270)
  t332 = extract<47:40>(v5270)
  t333 = extract<39:32>(v5270)
  t334 = extract<31:24>(v5270)
  t335 = extract<23:16>(v5270)
  t336 = extract<15:8>(v5270)
  t337 = extract<63:56>(v5289)
  t338 = extract<55:48>(v5289)
  t339 = extract<47:40>(v5289)
  t340 = extract<39:32>(v5289)
  t341 = extract<31:24>(v5289)
  t342 = extract<23:16>(v5289)
  t343 = extract<15:8>(v5289)
  t344 = extract<63:56>(v5894)
  t345 = extract<55:48>(v5894)
  t346 = extract<47:40>(v5894)
  t347 = extract<39:32>(v5894)
  t348 = extract<31:24>(v5894)
  t349 = extract<23:16>(v5894)
  t350 = extract<15:8>(v5894)
  t351 = extract<63:56>(v6003)
  t352 = extract<55:48>(v6003)
  t353 = extract<47:40>(v6003)
  t354 = extract<39:32>(v6003)
  t355 = extract<31:24>(v6003)
  t356 = extract<23:16>(v6003)
  t357 = extract<15:8>(v6003)
  t358 = extract<63:56>(v6226)
  t359 = extract<55:48>(v6226)
  t360 = extract<47:40>(v6226)
  t361 = extract<39:32>(v6226)
  t362 = extract<31:24>(v6226)
  t363 = extract<23:16>(v6226)
  t364 = extract<15:8>(v6226)
  t365 = extract<63:56>(v6234)
  t366 = extract<55:48>(v6234)
  t367 = extract<47:40>(v6234)
  t368 = extract<39:32>(v6234)
  t369 = extract<31:24>(v6234)
  t370 = extract<23:16>(v6234)
  t371 = extract<15:8>(v6234)
  t372 = extract<63:56>(v6409)
  t373 = extract<55:48>(v6409)
  t374 = extract<47:40>(v6409)
  t375 = extract<39:32>(v6409)
  t376 = extract<31:24>(v6409)
  t377 = extract<23:16>(v6409)
  t378 = extract<15:8>(v6409)
  t379 = extract<63:56>(v6535)
  t380 = extract<55:48>(v6535)
  t381 = extract<47:40>(v6535)
  t382 = extract<39:32>(v6535)
  t383 = extract<31:24>(v6535)
  t384 = extract<23:16>(v6535)
  t385 = extract<15:8>(v6535)
  t386 = extract<63:56>(v6648)
  t387 = extract<55:48>(v6648)
  t388 = extract<47:40>(v6648)
  t389 = extract<39:32>(v6648)
  t390 = extract<31:24>(v6648)
  t391 = extract<23:16>(v6648)
  t392 = extract<15:8>(v6648)
  t393 = extract<63:56>(v7710)
  t394 = extract<55:48>(v7710)
  t395 = extract<47:40>(v7710)
  t396 = extract<39:32>(v7710)
  t397 = extract<31:24>(v7710)
  t398 = extract<23:16>(v7710)
  t399 = extract<15:8>(v7710)
  t400 = extract<63:56>(v7714)
  t401 = extract<55:48>(v7714)
  t402 = extract<47:40>(v7714)
  t403 = extract<39:32>(v7714)
  t404 = extract<31:24>(v7714)
  t405 = extract<23:16>(v7714)
  t406 = extract<15:8>(v7714)
  t407 = extract<63:56>(v7730)
  t408 = extract<55:48>(v7730)
  t409 = extract<47:40>(v7730)
  t410 = extract<39:32>(v7730)
  t411 = extract<31:24>(v7730)
  t412 = extract<23:16>(v7730)
  t413 = extract<15:8>(v7730)
  t414 = extract<63:56>(v7688)
  t415 = extract<55:48>(v7688)
  t416 = extract<47:40>(v7688)
  t417 = extract<39:32>(v7688)
  t418 = extract<31:24>(v7688)
  t419 = extract<23:16>(v7688)
  t420 = extract<15:8>(v7688)
  t421 = extract<63:56>(v7722)
  t422 = extract<55:48>(v7722)
  t423 = extract<47:40>(v7722)
  t424 = extract<39:32>(v7722)
  t425 = extract<31:24>(v7722)
  t426 = extract<23:16>(v7722)
  t427 = extract<15:8>(v7722)
  t428 = -(v7850)
  t429 = extract<7:0>(v7981)
  t430 = (0x2 * extract<7:0>(v7981))
  t431 = (0x3 * extract<7:0>(v7981))
  t432 = (0x4 * extract<7:0>(v7981))
  t433 = (0x5 * extract<7:0>(v7981))
  t434 = (0x6 * extract<7:0>(v7981))
  t435 = (0x7 * extract<7:0>(v7981))
  t436 = (0x8 * extract<7:0>(v7981))
  t437 = (0x9 * extract<7:0>(v7981))
  t438 = (0xa * extract<7:0>(v7981))
  t439 = (0xb * extract<7:0>(v7981))
  t440 = (0xc * extract<7:0>(v7981))
  t441 = (0xd * extract<7:0>(v7981))
  t442 = (0xe * extract<7:0>(v7981))
  t443 = (0xf * extract<7:0>(v7981))
  t444 = (0x10 * extract<7:0>(v7981))
  t445 = (0x11 * extract<7:0>(v7981))
  t446 = (0x12 * extract<7:0>(v7981))
  t447 = (0x13 * extract<7:0>(v7981))
  t448 = (0x14 * extract<7:0>(v7981))
  t449 = (0x15 * extract<7:0>(v7981))
  t450 = (0x16 * extract<7:0>(v7981))
  t451 = (0x17 * extract<7:0>(v7981))
  t452 = (0x18 * extract<7:0>(v7981))
  t453 = (0x19 * extract<7:0>(v7981))
  t454 = (0x1a * extract<7:0>(v7981))
  t455 = (0x1b * extract<7:0>(v7981))
  t456 = (0x1c * extract<7:0>(v7981))
  t457 = (0x1d * extract<7:0>(v7981))
  t458 = (0x1e * extract<7:0>(v7981))
  t459 = (0x1f * extract<7:0>(v7981))
  t460 = (0x20 * extract<7:0>(v7981))
  t461 = (0x21 * extract<7:0>(v7981))
  t462 = (0x22 * extract<7:0>(v7981))
  t463 = (0x23 * extract<7:0>(v7981))
  t464 = (0x24 * extract<7:0>(v7981))
  t465 = (0x25 * extract<7:0>(v7981))
  t466 = (0x26 * extract<7:0>(v7981))
  t467 = (0x27 * extract<7:0>(v7981))
  t468 = (0x28 * extract<7:0>(v7981))
  t469 = (0x29 * extract<7:0>(v7981))
  t470 = (0x2a * extract<7:0>(v7981))
  t471 = (0x2b * extract<7:0>(v7981))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180afde15: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18095a8a0: mov rbp, rsp
    rbp = v2770;

    // 0x18095a8aa: mov r13, r12
    r13 = v2673;

    // 0x18095a8ad: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x18095a8b2: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18095a8d9: mov rbx, rdx
    rbx = v2824;

    // 0x18095a90f: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x18095a937: mov rcx, rdx
    rcx = v2929;

    // 0x18095a93a: mov r14, rdx
    r14 = v2929;

    // 0x18095a954: imul rdx, rax
    rdx = v2964;

    // 0x18095a968: mov rdx, r10
    rdx = v2794;

    // 0x18095a96b: xor rdx, rax
    rdx = t1;

    // 0x18095a96e: imul rdx, rax
    rdx = t2;

    // 0x18095a972: mov rcx, rdx
    rcx = v3003;

    // 0x18095a975: shr rcx, 0x3c
    rcx = t3;

    // 0x18095a979: mov r12, rdx
    r12 = v3003;

    // 0x18095a97c: shr r12, 0x20
    r12 = t4;

    // 0x18095a980: shr r12, cl
    r12 = t5;

    // 0x18095a98d: mov r9, r10
    r9 = v2794;

    // 0x18095a990: xor r9, r8
    r9 = t6;

    // 0x18095a993: imul r9, r8
    r9 = t7;

    // 0x18095a997: mov rcx, r9
    rcx = v3043;

    // 0x18095a99a: shr rcx, 0x3c
    rcx = t8;

    // 0x18095a99e: mov r11, r9
    r11 = v3043;

    // 0x18095a9a1: shr r11, 0x20
    r11 = t9;

    // 0x18095a9a5: shr r11, cl
    r11 = t10;

    // 0x18095a9a8: xor r12, rdx
    r12 = t11;

    // 0x18095a9ab: imul r12, rax
    r12 = t12;

    // 0x18095a9af: xor r11, r9
    r11 = t13;

    // 0x18095a9b2: imul r11, r8
    r11 = t14;

    // 0x18095a9b6: xor r11, r12
    r11 = t15;

    // 0x18095a9c3: xor rdx, r11
    rdx = t16;

    // 0x18095a9d0: mov r8, r10
    r8 = v2794;

    // 0x18095a9d3: xor r8, rax
    r8 = t17;

    // 0x18095a9d6: imul r8, rax
    r8 = t18;

    // 0x18095a9da: mov rcx, r8
    rcx = v3121;

    // 0x18095a9dd: shr rcx, 0x3c
    rcx = t19;

    // 0x18095a9e1: mov r9, r8
    r9 = v3121;

    // 0x18095a9e4: shr r9, 0x20
    r9 = t20;

    // 0x18095a9e8: shr r9, cl
    r9 = t21;

    // 0x18095a9eb: xor r9, r8
    r9 = t22;

    // 0x18095a9ee: imul r9, rax
    r9 = t23;

    // 0x18095a9f2: xor r9, r12
    r9 = t24;

    // 0x18095a9ff: xor rcx, r9
    rcx = t25;

    // 0x18095aa04: or rcx, rdx
    rcx = t26;

    // 0x18095aa07: sete al
    rax = t27;

    // 0x18095aa14: mov r8, r10
    r8 = v2794;

    // 0x18095aa17: xor r8, rdx
    r8 = t28;

    // 0x18095aa1a: imul r8, rdx
    r8 = t29;

    // 0x18095aa1e: mov rcx, r8
    rcx = v3204;

    // 0x18095aa21: shr rcx, 0x3c
    rcx = t30;

    // 0x18095aa25: mov r9, r8
    r9 = v3204;

    // 0x18095aa28: shr r9, 0x20
    r9 = t31;

    // 0x18095aa2c: shr r9, cl
    r9 = t32;

    // 0x18095aa2f: xor r9, r8
    r9 = t33;

    // 0x18095aa32: imul r9, rdx
    r9 = t34;

    // 0x18095aa36: xor r9, r12
    r9 = t35;

    // 0x18095aa4b: sete cl
    rcx = t36;

    // 0x18095aa4e: and ecx, eax
    rcx = t37;

    // 0x18095aa5e: imul rax, rcx
    rax = t38;

    // 0x18095aa62: add rax, qword ptr [r13 + 0x50]
    rax = t39;

    // 0x18095aa6d: mov r11, qword ptr [r13 + 0x170]
    r11 = v2411;

    // 0x18095aa74: mov rdx, r14
    rdx = v2933;

    // 0x18095aa77: sub rdx, r11
    rdx = v3311;

    // 0x18095aa8e: mov rsi, rbx
    rsi = v2826;

    // 0x18095aa91: or rsi, r14
    rsi = v3338;

    // 0x18095aaa9: mov r9, r11
    r9 = v3309;

    // 0x18095aaac: mov rax, r11
    rax = v3309;

    // 0x18095aac7: or r8, r9
    r8 = v3366;

    // 0x18095aaca: mov r9, rax
    r9 = v3375;

    // 0x18095aad4: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x18095aadf: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x18095aaea: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x18095aaf5: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x18095ab03: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v2051;

    // 0x18095ab11: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2058;

    // 0x18095ab18: mov r11, qword ptr [r13 + 0x178]
    r11 = v2057;

    // 0x18095ab7c: or rdx, rdi
    rdx = v3602;

    // 0x18095ab86: mov rdi, r11
    rdi = v3625;

    // 0x18095aba5: mov rdx, r11
    rdx = v3625;

    // 0x18095aba8: sub rdx, r10
    rdx = t40;

    // 0x18095abab: mov r8, rdx
    r8 = v3674;

    // 0x18095abae: sub r8, rdi
    r8 = t41;

    // 0x18095abbb: add r9, r8
    r9 = t42;

    // 0x18095abc2: add rdi, r10
    rdi = t43;

    // 0x18095abc5: add rdi, r9
    rdi = v3706;

    // 0x18095abe3: mov r8, rdx
    r8 = v3674;

    // 0x18095abe6: sub r8, rdi
    r8 = t44;

    // 0x18095abf3: add r9, r8
    r9 = t45;

    // 0x18095ac15: lea rdi, [rax + r10]
    rdi = t46;

    // 0x18095ac1d: mov rdi, r10
    rdi = v2794;

    // 0x18095ac20: sub rdi, r11
    rdi = t47;

    // 0x18095ac23: imul rdi, qword ptr [rbp - 0x48]
    rdi = v3815;

    // 0x18095ac28: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2895;

    // 0x18095ac43: sub r9, rdi
    r9 = t48;

    // 0x18095ac50: add r8, r9
    r8 = t49;

    // 0x18095ac53: add rdi, r11
    rdi = t50;

    // 0x18095acc1: mov r11, r10
    r11 = v3946;

    // 0x18095acea: add r11, r9
    r11 = v4005;

    // 0x18095ad11: mov r8, rdx
    r8 = v3674;

    // 0x18095ad14: sub r8, rdi
    r8 = t51;

    // 0x18095ad21: add r9, r8
    r9 = t52;

    // 0x18095ad28: mov rax, qword ptr [rbp - 0xa0]
    rax = v2794;

    // 0x18095ad2f: add rdi, rax
    rdi = t53;

    // 0x18095ad32: add rdi, r9
    rdi = v4119;

    // 0x18095ad6a: mov r8, rdx
    r8 = v3674;

    // 0x18095ad6d: sub r8, rcx
    r8 = t54;

    // 0x18095ad7a: add r9, r8
    r9 = t55;

    // 0x18095ad81: add rcx, rax
    rcx = t56;

    // 0x18095ad84: add rcx, r9
    rcx = v4200;

    // 0x18095adb6: sub rdx, rdi
    rdx = t57;

    // 0x18095adc3: add r8, rdx
    r8 = t58;

    // 0x18095adca: add rdi, rax
    rdi = t59;

    // 0x18095adcd: mov rcx, rax
    rcx = v4117;

    // 0x18095add0: add rdi, r8
    rdi = v4288;

    // 0x18095ade4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2935;

    // 0x18095ae00: add rax, rdx
    rax = v4350;

    // 0x18095ae34: imul rdx, qword ptr [rbp - 0x48]
    rdx = v4396;

    // 0x18095ae6b: xor rdx, qword ptr [rbp - 0x40]
    rdx = t60;

    // 0x18095ae7c: sub rax, rdx
    rax = t61;

    // 0x18095ae7f: mov rbx, rdx
    rbx = v4490;

    // 0x18095ae93: mov r8, rcx
    r8 = v4296;

    // 0x18095ae96: xor r8, rdx
    r8 = t62;

    // 0x18095ae99: imul r8, rdx
    r8 = t63;

    // 0x18095ae9d: mov rcx, r8
    rcx = v4538;

    // 0x18095aea0: shr rcx, 0x3c
    rcx = t64;

    // 0x18095aea4: mov r9, r8
    r9 = v4538;

    // 0x18095aea7: shr r9, 0x20
    r9 = t65;

    // 0x18095aeab: shr r9, cl
    r9 = t66;

    // 0x18095aeb8: add rdi, rax
    rdi = t67;

    // 0x18095aebb: xor r9, r8
    r9 = t68;

    // 0x18095aebe: imul r9, rdx
    r9 = t69;

    // 0x18095aec2: xor r9, r12
    r9 = t70;

    // 0x18095aecf: add rdx, r9
    rdx = t71;

    // 0x18095aedc: mov r11, qword ptr [rbp - 0x30]
    r11 = v3553;

    // 0x18095aee0: mov r8, r11
    r8 = v4607;

    // 0x18095aee3: xor r8, rax
    r8 = v4605;

    // 0x18095aeea: mov rcx, r8
    rcx = v4618;

    // 0x18095aef1: mov rsi, r8
    rsi = v4618;

    // 0x18095af08: mov r10, r11
    r10 = v4607;

    // 0x18095af0b: xor r10, r9
    r10 = v4654;

    // 0x18095af12: mov rcx, r10
    rcx = v4665;

    // 0x18095af19: mov r8, r10
    r8 = v4665;

    // 0x18095af3b: mov r9, r11
    r9 = v4607;

    // 0x18095af3e: xor r9, rax
    r9 = v4716;

    // 0x18095af45: mov rcx, r9
    rcx = v4727;

    // 0x18095af4c: mov r10, r9
    r10 = v4727;

    // 0x18095af8b: mov r10, qword ptr [rbp - 0x10]
    r10 = v4452;

    // 0x18095af9b: add rdi, rbx
    rdi = v4514;

    // 0x18095afa5: imul rdx, qword ptr [rbp - 0x50]
    rdx = t72;

    // 0x18095afbd: mov r10, r9
    r10 = v4877;

    // 0x18095afd8: sub r9, rdx
    r9 = t73;

    // 0x18095afdb: imul r9, r10
    r9 = v4914;

    // 0x18095aff0: mov rbx, r11
    rbx = v4607;

    // 0x18095aff3: xor rbx, r10
    rbx = v4935;

    // 0x18095affa: mov rcx, rbx
    rcx = v4946;

    // 0x18095b008: mov r12, rbx
    r12 = v4946;

    // 0x18095b03f: mov r14, r8
    r14 = v5029;

    // 0x18095b050: xor r11, r8
    r11 = v5049;

    // 0x18095b057: mov rcx, r11
    rcx = v5058;

    // 0x18095b05e: mov rbx, r11
    rbx = v5058;

    // 0x18095b072: add r9, rdx
    r9 = t74;

    // 0x18095b075: sub rbx, r9
    rbx = t75;

    // 0x18095b082: add rcx, rbx
    rcx = t76;

    // 0x18095b089: mov rdi, rcx
    rdi = v5131;

    // 0x18095b096: mov r13, qword ptr [rbp - 0x78]
    r13 = v3375;

    // 0x18095b09a: mov r8, r13
    r8 = v5139;

    // 0x18095b09d: xor r8, rdx
    r8 = v5137;

    // 0x18095b0a4: mov rcx, r8
    rcx = v5150;

    // 0x18095b0ab: mov rsi, r8
    rsi = v5150;

    // 0x18095b0b5: add rdi, r9
    rdi = v5105;

    // 0x18095b0c9: mov r9, r13
    r9 = v5139;

    // 0x18095b0cc: xor r9, r8
    r9 = v5198;

    // 0x18095b0d3: mov rcx, r9
    rcx = v5209;

    // 0x18095b0da: mov rdx, r9
    rdx = v5209;

    // 0x18095b0ee: mov r9, qword ptr [rbp - 0x48]
    r9 = v2856;

    // 0x18095b0ff: sub r8, rdi
    r8 = t77;

    // 0x18095b102: mov rbx, rdi
    rbx = v5179;

    // 0x18095b10c: imul r8, rcx
    r8 = v5262;

    // 0x18095b110: mov r10, r8
    r10 = v5285;

    // 0x18095b12a: mov r15, r8
    r15 = v5315;

    // 0x18095b13e: mov r8, r13
    r8 = v5139;

    // 0x18095b141: xor r8, rsi
    r8 = v5330;

    // 0x18095b148: mov rcx, r8
    rcx = v5341;

    // 0x18095b14f: mov r14, r8
    r14 = v5341;

    // 0x18095b163: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4208;

    // 0x18095b167: mov r11, qword ptr [rbp - 0x60]
    r11 = v4238;

    // 0x18095b198: mov rdi, r13
    rdi = v5139;

    // 0x18095b19b: xor rdi, rsi
    rdi = v5421;

    // 0x18095b1a2: mov rcx, rdi
    rcx = v5432;

    // 0x18095b1a9: mov r8, rdi
    r8 = v5432;

    // 0x18095b1bd: mov r11, qword ptr [rbp - 0x28]
    r11 = v4298;

    // 0x18095b1fa: mov rdi, r13
    rdi = v5139;

    // 0x18095b1fd: xor rdi, rax
    rdi = v5532;

    // 0x18095b204: mov rcx, rdi
    rcx = v5543;

    // 0x18095b20b: mov r8, rdi
    r8 = v5543;

    // 0x18095b223: mov rax, r8
    rax = v5583;

    // 0x18095b226: sub rax, rbx
    rax = t78;

    // 0x18095b230: mov r8, r10
    r8 = v5289;

    // 0x18095b23a: sub rax, r10
    rax = t79;

    // 0x18095b247: add r10, rax
    r10 = t80;

    // 0x18095b254: mov rdi, r13
    rdi = v5139;

    // 0x18095b257: xor rdi, rdx
    rdi = v5653;

    // 0x18095b25e: mov rcx, rdi
    rcx = v5664;

    // 0x18095b265: mov rax, rdi
    rax = v5664;

    // 0x18095b279: mov r14, r13
    r14 = v5139;

    // 0x18095b27c: xor r14, r11
    r14 = v5693;

    // 0x18095b283: mov rcx, r14
    rcx = v5704;

    // 0x18095b28a: mov r12, r14
    r12 = v5704;

    // 0x18095b2b1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2796;

    // 0x18095b2b8: mov r9, qword ptr [rbp - 0x80]
    r9 = v3338;

    // 0x18095b2bf: lea rsi, [r8 + r10]
    rsi = v5622;

    // 0x18095b2c3: add rsi, rbx
    rsi = t81;

    // 0x18095b2d0: sub rdi, rsi
    rdi = t82;

    // 0x18095b300: mov r11, r13
    r11 = v5139;

    // 0x18095b303: mov r8, r13
    r8 = v5139;

    // 0x18095b306: xor r11, rdx
    r11 = v5850;

    // 0x18095b30d: mov rcx, r11
    rcx = v5863;

    // 0x18095b314: mov r12, r11
    r12 = v5863;

    // 0x18095b328: mov r14, qword ptr [rbp - 0x40]
    r14 = v3514;

    // 0x18095b32c: mov r13, qword ptr [rbp - 0x58]
    r13 = v4358;

    // 0x18095b350: mov r13, rdx
    r13 = v5944;

    // 0x18095b361: mov r12, r8
    r12 = v5854;

    // 0x18095b364: xor r12, rdx
    r12 = v5959;

    // 0x18095b36b: mov rcx, r12
    rcx = v5970;

    // 0x18095b372: mov r11, r12
    r11 = v5970;

    // 0x18095b380: mov r14, qword ptr [rbp - 0x10]
    r14 = v4822;

    // 0x18095b384: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4841;

    // 0x18095b3c1: xor r8, r9
    r8 = v6076;

    // 0x18095b3c8: mov rcx, r8
    rcx = v6085;

    // 0x18095b3cf: mov r14, r8
    r14 = v6085;

    // 0x18095b3e3: mov rax, r14
    rax = v6125;

    // 0x18095b3e6: sub rax, qword ptr [rbp - 0xb8]
    rax = t83;

    // 0x18095b3ed: sub rax, qword ptr [rbp - 0xc0]
    rax = t84;

    // 0x18095b3f4: sub rax, r10
    rax = v6142;

    // 0x18095b3f7: sub rax, rdi
    rax = v6150;

    // 0x18095b404: add r8, rax
    r8 = t85;

    // 0x18095b407: add rsi, qword ptr [rbp - 0xb0]
    rsi = t86;

    // 0x18095b40e: add rsi, rdi
    rsi = v6176;

    // 0x18095b41b: add rax, rsi
    rax = t87;

    // 0x18095b42d: add rax, r8
    rax = v6194;

    // 0x18095b430: mov r10, rax
    r10 = v6226;

    // 0x18095b445: mov rax, qword ptr [rbp - 0xe0]
    rax = v3460;

    // 0x18095b44c: imul rdi, rax
    rdi = t88;

    // 0x18095b450: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4894;

    // 0x18095b457: or rcx, qword ptr [rbp - 0x50]
    rcx = t89;

    // 0x18095b45b: or rcx, qword ptr [rbp - 0x18]
    rcx = v6259;

    // 0x18095b45f: mov r8, rcx
    r8 = v6266;

    // 0x18095b462: imul r8, rax
    r8 = t90;

    // 0x18095b470: mov rdx, r8
    rdx = v6275;

    // 0x18095b473: imul rdx, r9
    rdx = t91;

    // 0x18095b477: add rdx, rdi
    rdx = t92;

    // 0x18095b47e: imul rdi, rax
    rdi = t93;

    // 0x18095b482: add rdi, qword ptr [rbp - 0xd0]
    rdi = t94;

    // 0x18095b489: imul r8, rsi
    r8 = t95;

    // 0x18095b48d: imul rax, r9
    rax = t96;

    // 0x18095b491: add rdi, r8
    rdi = t97;

    // 0x18095b494: add rax, r8
    rax = t98;

    // 0x18095b497: mov r13, qword ptr [rbp - 0x30]
    r13 = v5272;

    // 0x18095b49b: imul rdi, r13
    rdi = v6317;

    // 0x18095b49f: add rdx, rdi
    rdx = t99;

    // 0x18095b4a2: sub rax, rdi
    rax = t100;

    // 0x18095b4a5: mov rdi, r15
    rdi = v6204;

    // 0x18095b4a8: or rdi, qword ptr [rbp - 0x28]
    rdi = v5810;

    // 0x18095b4b8: or r8, qword ptr [rbp - 0xa8]
    r8 = v2824;

    // 0x18095b4bf: mov r15, qword ptr [rbp - 0x20]
    r15 = v5757;

    // 0x18095b4c3: or r8, r15
    r8 = v6382;

    // 0x18095b4c6: or r8, rdi
    r8 = v6357;

    // 0x18095b4c9: or rdi, r15
    rdi = v6382;

    // 0x18095b4d0: add rax, rdx
    rax = v6339;

    // 0x18095b4d3: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2792;

    // 0x18095b4ef: mov rax, qword ptr [rbp - 0xf0]
    rax = v3473;

    // 0x18095b4f6: imul r9, rax
    r9 = t101;

    // 0x18095b4fa: mov r10, rcx
    r10 = v6266;

    // 0x18095b4fd: imul r10, rax
    r10 = t102;

    // 0x18095b50b: mov rbx, r10
    rbx = v6453;

    // 0x18095b50e: imul rbx, r11
    rbx = t103;

    // 0x18095b512: add rbx, r9
    rbx = t104;

    // 0x18095b519: imul r9, rax
    r9 = t105;

    // 0x18095b51d: add r9, qword ptr [rbp - 0xa0]
    r9 = t106;

    // 0x18095b524: imul r10, rdx
    r10 = t107;

    // 0x18095b528: imul rax, r11
    rax = t108;

    // 0x18095b52c: add r9, r10
    r9 = t109;

    // 0x18095b52f: add rax, r10
    rax = t110;

    // 0x18095b532: imul r9, r13
    r9 = v6495;

    // 0x18095b536: add rbx, r9
    rbx = t111;

    // 0x18095b539: sub rax, r9
    rax = t112;

    // 0x18095b540: add rax, rbx
    rax = v6515;

    // 0x18095b555: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3486;

    // 0x18095b55c: imul r9, rbx
    r9 = t113;

    // 0x18095b560: imul rcx, rbx
    rcx = t114;

    // 0x18095b56e: mov r11, rcx
    r11 = v6564;

    // 0x18095b571: imul r11, rax
    r11 = t115;

    // 0x18095b575: add r11, r9
    r11 = t116;

    // 0x18095b578: imul rcx, rdx
    rcx = t117;

    // 0x18095b580: imul rdx, rbx
    rdx = t118;

    // 0x18095b584: add rdx, qword ptr [rbp - 0xe8]
    rdx = t119;

    // 0x18095b58b: imul rbx, rax
    rbx = t120;

    // 0x18095b58f: add rdx, rcx
    rdx = t121;

    // 0x18095b592: add rbx, rcx
    rbx = t122;

    // 0x18095b595: imul rdx, r13
    rdx = v6606;

    // 0x18095b599: mov rcx, r13
    rcx = v6333;

    // 0x18095b59c: add r11, rdx
    r11 = t123;

    // 0x18095b59f: sub rbx, rdx
    rbx = t124;

    // 0x18095b5a6: add rbx, r11
    rbx = v6628;

    // 0x18095b5b0: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3375;

    // 0x18095b5b4: mov rax, qword ptr [rbp - 0x100]
    rax = v3499;

    // 0x18095b5bb: sub rax, rbx
    rax = v6669;

    // 0x18095b5c2: add r8, rbx
    r8 = v6667;

    // 0x18095b5de: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3266;

    // 0x18095b5f0: mov rax, rdx
    rax = v6712;

    // 0x18095b5f7: add rax, rdi
    rax = v6706;

    // 0x18095b5fa: mov r13, qword ptr [rbp - 0x108]
    r13 = v3568;

    // 0x18095b62a: or r13, r10
    r13 = v6738;

    // 0x18095b62d: mov r10, r13
    r10 = v6781;

    // 0x18095b642: imul r8, r13
    r8 = v6798;

    // 0x18095b646: add rdi, rdx
    rdi = v6790;

    // 0x18095b649: add r8, rdi
    r8 = v6800;

    // 0x18095b64c: mov r11, qword ptr [rbp - 0x98]
    r11 = v4894;

    // 0x18095b653: imul r8, r11
    r8 = v6812;

    // 0x18095b65a: add rdx, rbx
    rdx = v6826;

    // 0x18095b65d: add r10, rdi
    r10 = v6788;

    // 0x18095b668: or r15, rcx
    r15 = v6626;

    // 0x18095b66b: sub rdx, r10
    rdx = v6834;

    // 0x18095b66e: mov r13, r10
    r13 = v6858;

    // 0x18095b671: imul rdx, r15
    rdx = v6869;

    // 0x18095b67f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2895;

    // 0x18095b687: add r9, rdi
    r9 = v6887;

    // 0x18095b68d: sub r9, r10
    r9 = v6899;

    // 0x18095b6ae: add r9, rdi
    r9 = v6935;

    // 0x18095b6b1: add rax, r8
    rax = v6822;

    // 0x18095b6b7: add rax, r13
    rax = v6947;

    // 0x18095b6ba: sub r9, r13
    r9 = v6955;

    // 0x18095b6c3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5810;

    // 0x18095b6cb: add rax, r10
    rax = v6997;

    // 0x18095b6ce: sub r9, r10
    r9 = v6987;

    // 0x18095b6de: mov r15, qword ptr [rbp - 0x38]
    r15 = v6204;

    // 0x18095b6e6: add rdx, rax
    rdx = v7001;

    // 0x18095b6e9: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3540;

    // 0x18095b6f7: mov r8, qword ptr [rbp - 0x140]
    r8 = v3527;

    // 0x18095b731: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5315;

    // 0x18095b742: or r9, rsi
    r9 = v7117;

    // 0x18095b74d: mov rdi, r9
    rdi = v7135;

    // 0x18095b756: mov rax, qword ptr [rbp - 0x80]
    rax = v3338;

    // 0x18095b765: mov r9, qword ptr [rbp - 0x40]
    r9 = v5944;

    // 0x18095b76f: mov rax, qword ptr [rbp - 0x128]
    rax = v3946;

    // 0x18095b776: sub rax, rdi
    rax = v7184;

    // 0x18095b779: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3967;

    // 0x18095b780: sbb rsi, r8
    rsi = v7194;

    // 0x18095b78b: add rdi, qword ptr [rbp - 0x118]
    rdi = v4005;

    // 0x18095b799: mov r12, qword ptr [rbp - 0x88]
    r12 = v2792;

    // 0x18095b7a8: add rdi, rax
    rdi = v7208;

    // 0x18095b7c8: imul rax, r11
    rax = v7279;

    // 0x18095b7cc: mov rdx, rax
    rdx = v7281;

    // 0x18095b7cf: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3447;

    // 0x18095b7e6: mov r9, qword ptr [rbp - 0x20]
    r9 = v5757;

    // 0x18095b7ee: sub rax, rsi
    rax = v7281;

    // 0x18095b805: sub rax, rdx
    rax = v7331;

    // 0x18095b81f: imul rax, r11
    rax = v7361;

    // 0x18095b826: add rax, rsi
    rax = v7367;

    // 0x18095b829: add rax, rdx
    rax = v7375;

    // 0x18095b83d: add rdx, rdi
    rdx = v7393;

    // 0x18095b87d: imul rdx, qword ptr [rbp - 0x50]
    rdx = t125;

    // 0x18095b88c: add rax, rdx
    rax = t126;

    // 0x18095b88f: imul rax, r11
    rax = v7474;

    // 0x18095b893: sub rdx, rax
    rdx = t127;

    // 0x18095b8a0: add rsi, rdx
    rsi = t128;

    // 0x18095b8a8: sub rdx, rsi
    rdx = v7486;

    // 0x18095b8b5: add rdi, rdx
    rdi = t129;

    // 0x18095b8b8: imul rdi, qword ptr [rbp - 0x30]
    rdi = v7518;

    // 0x18095b8bd: sub rdx, rdi
    rdx = t130;

    // 0x18095b8ca: add r8, rdx
    r8 = t131;

    // 0x18095b8d1: sub rdx, r8
    rdx = v7530;

    // 0x18095b8de: add r9, rdx
    r9 = t132;

    // 0x18095b8e5: sub rdx, r9
    rdx = v7552;

    // 0x18095b8f2: add r10, rdx
    r10 = t133;

    // 0x18095b8f9: add rax, qword ptr [rbp - 0x148]
    rax = t134;

    // 0x18095b900: add rax, rsi
    rax = v7596;

    // 0x18095b903: add rax, rdi
    rax = t135;

    // 0x18095b906: add rax, r8
    rax = v7612;

    // 0x18095b909: add rax, r9
    rax = v7620;

    // 0x18095b90c: add rax, r10
    rax = v7628;

    // 0x18095b919: add rcx, rax
    rcx = t136;

    // 0x18095b91c: add rcx, qword ptr [rbp - 0x10]
    rcx = t137;

    // 0x18095b927: pop rbp
    rbp = v2057;

    // 0x1803b1de7: mov rsp, r12
    rsp = v7228;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6409;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6535;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6648;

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
    r9 = v6683;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v7033;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18017b537: mov rsi, r9
    rsi = v7716;

    // 0x18017b53a: mov r14, r8
    r14 = v7694;

    // 0x18017b53d: mov rdi, rdx
    rdi = v7704;

    // 0x18017b540: mov rbx, rcx
    rbx = v7702;

    // 0x18017b54d: mov rdx, r8
    rdx = v7694;

    // 0x18017b550: imul rdx, rax
    rdx = t138;

    // 0x18017b554: mov r12, rdx
    r12 = v7858;

    // 0x18017b557: shr r12, 0x20
    r12 = t139;

    // 0x18017b55b: mov rcx, rdx
    rcx = v7858;

    // 0x18017b55e: shr rcx, 0x3c
    rcx = t140;

    // 0x18017b562: shr r12, cl
    r12 = t141;

    // 0x18017b565: xor r12, rdx
    r12 = t142;

    // 0x18017b568: imul r12, rax
    r12 = t143;

    // 0x18017b56c: xor r12, r8
    r12 = t144;

    // 0x18017b576: mov r8, rdx
    r8 = v7907;

    // 0x18017b579: sub r8, rax
    r8 = v7909;

    // 0x18017b586: imul r9, r12
    r9 = t145;

    // 0x18017b594: xor rcx, r9
    rcx = t146;

    // 0x18017b5a3: shl rdi, cl
    rdi = t147;

    // 0x18017b5b0: imul rax, r12
    rax = t148;

    // 0x18017b5be: xor rcx, r14
    rcx = t149;

    // 0x18017b5c1: xor rcx, rax
    rcx = t150;

    // 0x18017b5ce: imul rax, r12
    rax = t151;

    // 0x18017b5d9: sub r8, rax
    r8 = t152;

    // 0x18017b5dc: mov rdx, rdi
    rdx = v7950;

    // 0x18017b5df: call r8
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee7f = t160;
    *(uint8_t*)0x7fff001fee7e = t161;
    *(uint8_t*)0x7fff001fee7d = t162;
    *(uint8_t*)0x7fff001fee7c = t163;
    *(uint8_t*)0x7fff001fee7b = t164;
    *(uint8_t*)0x7fff001fee7a = t165;
    *(uint8_t*)0x7fff001fee79 = t166;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t167;
    *(uint8_t*)0x7fff001fee26 = t168;
    *(uint8_t*)0x7fff001fee25 = t169;
    *(uint8_t*)0x7fff001fee24 = t170;
    *(uint8_t*)0x7fff001fee23 = t171;
    *(uint8_t*)0x7fff001fee22 = t172;
    *(uint8_t*)0x7fff001fee21 = t173;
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
    *(uint8_t*)0x7fff001feebf = t174;
    *(uint8_t*)0x7fff001feebe = t175;
    *(uint8_t*)0x7fff001feebd = t176;
    *(uint8_t*)0x7fff001feebc = t177;
    *(uint8_t*)0x7fff001feebb = t178;
    *(uint8_t*)0x7fff001feeba = t179;
    *(uint8_t*)0x7fff001feeb9 = t180;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t181;
    *(uint8_t*)0x7fff001feec6 = t182;
    *(uint8_t*)0x7fff001feec5 = t183;
    *(uint8_t*)0x7fff001feec4 = t184;
    *(uint8_t*)0x7fff001feec3 = t185;
    *(uint8_t*)0x7fff001feec2 = t186;
    *(uint8_t*)0x7fff001feec1 = t187;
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
    *(uint8_t*)0x7fff001feee7 = t188;
    *(uint8_t*)0x7fff001feee6 = t189;
    *(uint8_t*)0x7fff001feee5 = t190;
    *(uint8_t*)0x7fff001feee4 = t191;
    *(uint8_t*)0x7fff001feee3 = t192;
    *(uint8_t*)0x7fff001feee2 = t193;
    *(uint8_t*)0x7fff001feee1 = t194;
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
    *(uint8_t*)0x7fff001feeff = t195;
    *(uint8_t*)0x7fff001feefe = t196;
    *(uint8_t*)0x7fff001feefd = t197;
    *(uint8_t*)0x7fff001feefc = t198;
    *(uint8_t*)0x7fff001feefb = t199;
    *(uint8_t*)0x7fff001feefa = t200;
    *(uint8_t*)0x7fff001feef9 = t201;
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
    *(uint8_t*)0x7fff001fef0f = t202;
    *(uint8_t*)0x7fff001fef0e = t203;
    *(uint8_t*)0x7fff001fef0d = t204;
    *(uint8_t*)0x7fff001fef0c = t205;
    *(uint8_t*)0x7fff001fef0b = t206;
    *(uint8_t*)0x7fff001fef0a = t207;
    *(uint8_t*)0x7fff001fef09 = t208;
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
    *(uint8_t*)0x7fff001fef37 = t209;
    *(uint8_t*)0x7fff001fef36 = t210;
    *(uint8_t*)0x7fff001fef35 = t211;
    *(uint8_t*)0x7fff001fef34 = t212;
    *(uint8_t*)0x7fff001fef33 = t213;
    *(uint8_t*)0x7fff001fef32 = t214;
    *(uint8_t*)0x7fff001fef31 = t215;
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
    *(uint8_t*)0x7fff001fef67 = t216;
    *(uint8_t*)0x7fff001fef66 = t217;
    *(uint8_t*)0x7fff001fef65 = t218;
    *(uint8_t*)0x7fff001fef64 = t219;
    *(uint8_t*)0x7fff001fef63 = t220;
    *(uint8_t*)0x7fff001fef62 = t221;
    *(uint8_t*)0x7fff001fef61 = t222;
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
    *(uint8_t*)0x7fff001fef7f = t223;
    *(uint8_t*)0x7fff001fef7e = t224;
    *(uint8_t*)0x7fff001fef7d = t225;
    *(uint8_t*)0x7fff001fef7c = t226;
    *(uint8_t*)0x7fff001fef7b = t227;
    *(uint8_t*)0x7fff001fef7a = t228;
    *(uint8_t*)0x7fff001fef79 = t229;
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
    *(uint8_t*)0x7fff001fefbf = t230;
    *(uint8_t*)0x7fff001fefbe = t231;
    *(uint8_t*)0x7fff001fefbd = t232;
    *(uint8_t*)0x7fff001fefbc = t233;
    *(uint8_t*)0x7fff001fefbb = t234;
    *(uint8_t*)0x7fff001fefba = t235;
    *(uint8_t*)0x7fff001fefb9 = t236;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180399ad8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180afde26: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180afde37: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18095a89f: push rbp
    *(uint8_t*)0x7fff001fee37 = t230;
    *(uint8_t*)0x7fff001fee36 = t231;
    *(uint8_t*)0x7fff001fee35 = t232;
    *(uint8_t*)0x7fff001fee34 = t233;
    *(uint8_t*)0x7fff001fee33 = t234;
    *(uint8_t*)0x7fff001fee32 = t235;
    *(uint8_t*)0x7fff001fee31 = t236;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18095a8d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2976eef8cadcc6d;

    // 0x18095a8dc: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2824;

    // 0x18095a8ef: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2976eef8cadcc6e;

    // 0x18095a8f5: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2856;

    // 0x18095a905: cmp r15, rax
    *(bytes<0>*)<sym> = 0x205a8f0e83a22c16;

    // 0x18095a90c: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x18095a917: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2895;

    // 0x18095a925: cmp r15, rax
    *(bytes<0>*)<sym> = 0x205a8f0e83a22c15;

    // 0x18095a940: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2935;

    // 0x18095aa43: cmp r9, rcx
    *(bytes<0>*)<sym> = t237;

    // 0x18095aa4e: and ecx, eax
    *(bytes<0>*)<sym> = t238;

    // 0x18095aa50: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t239;
    *(uint8_t*)0x7fff001fede6 = t240;
    *(uint8_t*)0x7fff001fede5 = t241;
    *(uint8_t*)0x7fff001fede4 = t242;
    *(uint8_t*)0x7fff001fede3 = t243;
    *(uint8_t*)0x7fff001fede2 = t244;
    *(uint8_t*)0x7fff001fede1 = t245;
    *(uint64_t*)0x7fff001fede0 = v3266;

    // 0x18095aa66: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t246;
    *(uint8_t*)0x7fff001fecee = t247;
    *(uint8_t*)0x7fff001feced = t248;
    *(uint8_t*)0x7fff001fecec = t249;
    *(uint8_t*)0x7fff001feceb = t250;
    *(uint8_t*)0x7fff001fecea = t251;
    *(uint8_t*)0x7fff001fece9 = t252;
    *(uint64_t*)0x7fff001fece8 = v3290;

    // 0x18095aa87: cmp r15, rax
    *(bytes<0>*)<sym> = 0x811a0a06b3c12b1c;

    // 0x18095aab9: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18095aad1: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18095aad8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x66;
    *(uint8_t*)0x7fff001fed86 = 0x47;
    *(uint8_t*)0x7fff001fed85 = 0xbf;
    *(uint8_t*)0x7fff001fed84 = 0xc3;
    *(uint8_t*)0x7fff001fed83 = 0xdc;
    *(uint8_t*)0x7fff001fed82 = 0xba;
    *(uint8_t*)0x7fff001fed81 = 0x21;
    *(uint64_t*)0x7fff001fed80 = v3447;

    // 0x18095aae3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t253;
    *(uint8_t*)0x7fff001fed56 = t254;
    *(uint8_t*)0x7fff001fed55 = t255;
    *(uint8_t*)0x7fff001fed54 = t256;
    *(uint8_t*)0x7fff001fed53 = t257;
    *(uint8_t*)0x7fff001fed52 = t258;
    *(uint8_t*)0x7fff001fed51 = t259;
    *(uint64_t*)0x7fff001fed50 = v3460;

    // 0x18095aaee: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t260;
    *(uint8_t*)0x7fff001fed46 = t261;
    *(uint8_t*)0x7fff001fed45 = t262;
    *(uint8_t*)0x7fff001fed44 = t263;
    *(uint8_t*)0x7fff001fed43 = t264;
    *(uint8_t*)0x7fff001fed42 = t265;
    *(uint8_t*)0x7fff001fed41 = t266;
    *(uint64_t*)0x7fff001fed40 = v3473;

    // 0x18095aafc: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t267;
    *(uint8_t*)0x7fff001fed3e = t268;
    *(uint8_t*)0x7fff001fed3d = t269;
    *(uint8_t*)0x7fff001fed3c = t270;
    *(uint8_t*)0x7fff001fed3b = t271;
    *(uint8_t*)0x7fff001fed3a = t272;
    *(uint8_t*)0x7fff001fed39 = t273;
    *(uint64_t*)0x7fff001fed38 = v3486;

    // 0x18095ab0a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t274;
    *(uint8_t*)0x7fff001fed36 = t275;
    *(uint8_t*)0x7fff001fed35 = t276;
    *(uint8_t*)0x7fff001fed34 = t277;
    *(uint8_t*)0x7fff001fed33 = t278;
    *(uint8_t*)0x7fff001fed32 = t279;
    *(uint8_t*)0x7fff001fed31 = t280;
    *(uint64_t*)0x7fff001fed30 = v3499;

    // 0x18095ab1f: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t281;
    *(uint8_t*)0x7fff001fedf6 = t282;
    *(uint8_t*)0x7fff001fedf5 = t283;
    *(uint8_t*)0x7fff001fedf4 = t284;
    *(uint8_t*)0x7fff001fedf3 = t285;
    *(uint8_t*)0x7fff001fedf2 = t286;
    *(uint8_t*)0x7fff001fedf1 = t287;
    *(uint64_t*)0x7fff001fedf0 = v3514;

    // 0x18095ab2a: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3527;

    // 0x18095ab38: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3540;

    // 0x18095ab46: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3553;

    // 0x18095ab58: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3568;

    // 0x18095ab5f: mov qword ptr [rdx + rax], rax
    *(uint64_t*)0x0 = v3375;

    // 0x18095ab90: mov qword ptr [rdi + rdx], rax
    *(uint64_t*)0x8 = v3375;

    // 0x18095ab94: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3375;

    // 0x18095abd2: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0xfffffffffffffff7 = 0x0;
    *(uint8_t*)0xfffffffffffffff6 = 0x0;
    *(uint8_t*)0xfffffffffffffff5 = 0x0;
    *(uint8_t*)0xfffffffffffffff4 = 0x0;
    *(uint8_t*)0xfffffffffffffff3 = 0x0;
    *(uint8_t*)0xfffffffffffffff2 = 0x0;
    *(uint8_t*)0xfffffffffffffff1 = 0x0;
    *(uint64_t*)0xfffffffffffffff0 = v3375;

    // 0x18095ac03: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3766;

    // 0x18095ac0e: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t288;
    *(uint8_t*)0x7fff001fed96 = t289;
    *(uint8_t*)0x7fff001fed95 = t290;
    *(uint8_t*)0x7fff001fed94 = t291;
    *(uint8_t*)0x7fff001fed93 = t292;
    *(uint8_t*)0x7fff001fed92 = t293;
    *(uint8_t*)0x7fff001fed91 = t294;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x18095ac19: mov qword ptr [r9 + rdi], rcx
    *(uint8_t*)0x17 = t295;
    *(uint8_t*)0x16 = t296;
    *(uint8_t*)0x15 = t297;
    *(uint8_t*)0x14 = t298;
    *(uint8_t*)0x13 = t299;
    *(uint8_t*)0x12 = t300;
    *(uint8_t*)0x11 = t301;
    *(uint64_t*)0x10 = v3512;

    // 0x18095ac2f: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3625;

    // 0x18095ac77: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x8;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0x98;
    *(uint8_t*)0x7fff001fed24 = 0x8b;
    *(uint8_t*)0x7fff001fed23 = 0x7e;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0xc7;
    *(uint64_t*)0x7fff001fed20 = v3897;

    // 0x18095aca2: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x7e;
    *(uint8_t*)0x7fff001fed0e = 0xfa;
    *(uint8_t*)0x7fff001fed0d = 0x6d;
    *(uint8_t*)0x7fff001fed0c = 0xc8;
    *(uint8_t*)0x7fff001fed0b = 0x76;
    *(uint8_t*)0x7fff001fed0a = 0x32;
    *(uint8_t*)0x7fff001fed09 = 0x3c;
    *(uint64_t*)0x7fff001fed08 = v3946;

    // 0x18095acb6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0xff;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v3967;

    // 0x18095acd8: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4005;

    // 0x18095ace3: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4024;

    // 0x18095acfe: movdqu xmmword ptr [r8 + rdi], xmm1
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x18095ad59: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint64_t*)0x18 = v4146;

    // 0x18095ad87: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t302;
    *(uint8_t*)0x7fff001fee16 = t303;
    *(uint8_t*)0x7fff001fee15 = t304;
    *(uint8_t*)0x7fff001fee14 = t305;
    *(uint8_t*)0x7fff001fee13 = t306;
    *(uint8_t*)0x7fff001fee12 = t307;
    *(uint8_t*)0x7fff001fee11 = t308;
    *(uint64_t*)0x7fff001fee10 = v4208;

    // 0x18095ada5: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4238;

    // 0x18095add3: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t309;
    *(uint8_t*)0x7fff001fee0e = t310;
    *(uint8_t*)0x7fff001fee0d = t311;
    *(uint8_t*)0x7fff001fee0c = t312;
    *(uint8_t*)0x7fff001fee0b = t313;
    *(uint8_t*)0x7fff001fee0a = t314;
    *(uint8_t*)0x7fff001fee09 = t315;
    *(uint64_t*)0x7fff001fee08 = v4298;

    // 0x18095ae03: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xa2;
    *(uint8_t*)0x7fff001fedde = 0xd8;
    *(uint8_t*)0x7fff001feddd = 0x38;
    *(uint8_t*)0x7fff001feddc = 0xaf;
    *(uint64_t*)0x7fff001fedd8 = v4358;

    // 0x18095ae4d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4452;

    // 0x18095ae82: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t316;
    *(uint8_t*)0x7fff001fed66 = t317;
    *(uint8_t*)0x7fff001fed65 = t318;
    *(uint8_t*)0x7fff001fed64 = t319;
    *(uint8_t*)0x7fff001fed63 = t320;
    *(uint8_t*)0x7fff001fed62 = t321;
    *(uint8_t*)0x7fff001fed61 = t322;
    *(uint64_t*)0x7fff001fed60 = v4490;

    // 0x18095af87: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3338;

    // 0x18095af93: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4822;

    // 0x18095af9e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t323;
    *(uint8_t*)0x7fff001fed6e = t324;
    *(uint8_t*)0x7fff001fed6d = t325;
    *(uint8_t*)0x7fff001fed6c = t326;
    *(uint8_t*)0x7fff001fed6b = t327;
    *(uint8_t*)0x7fff001fed6a = t328;
    *(uint8_t*)0x7fff001fed69 = t329;
    *(uint64_t*)0x7fff001fed68 = v4841;

    // 0x18095afb0: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x24;

    // 0x18095afb6: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x4c;
    *(uint8_t*)0x7fff001feda6 = 0xc9;
    *(uint8_t*)0x7fff001feda5 = 0x2;
    *(uint8_t*)0x7fff001feda4 = 0x60;
    *(uint8_t*)0x7fff001feda3 = 0x94;
    *(uint8_t*)0x7fff001feda2 = 0x56;
    *(uint8_t*)0x7fff001feda1 = 0x2b;
    *(uint64_t*)0x7fff001feda0 = v2796;

    // 0x18095afc7: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4894;

    // 0x18095b001: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x18095b02c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x66d08cc8d36bcb91;

    // 0x18095b042: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5029;

    // 0x18095b108: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5272;

    // 0x18095b123: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x54ef60e99944e9de;

    // 0x18095b12d: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5315;

    // 0x18095b16b: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint64_t*)0x20 = v5374;

    // 0x18095b183: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9498ce042c04bbfa;

    // 0x18095b18a: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18095b1c1: mov dword ptr [rcx + r11], eax
    *(uint8_t*)0xffffffffffffffeb = 0x3f;
    *(uint8_t*)0xffffffffffffffea = 0x80;
    *(uint8_t*)0xffffffffffffffe9 = 0x0;
    *(uint8_t*)0xffffffffffffffe8 = 0x0;
    *(uint32_t*)0xffffffffffffffe8 = 0x3f800000;

    // 0x18095b1e5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2ddf25018ab84820;

    // 0x18095b1ec: mov dword ptr [rbp - 0x6c], r15d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x18095b21f: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x7a;
    *(uint8_t*)0x7fff001fedd6 = 0xd9;
    *(uint8_t*)0x7fff001fedd5 = 0xcc;
    *(uint8_t*)0x7fff001fedd4 = 0xa5;
    *(uint8_t*)0x7fff001fedd3 = 0x1b;
    *(uint8_t*)0x7fff001fedd2 = 0xe2;
    *(uint8_t*)0x7fff001fedd1 = 0xda;
    *(uint64_t*)0x7fff001fedd0 = v5583;

    // 0x18095b229: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t330;
    *(uint8_t*)0x7fff001fed7e = t331;
    *(uint8_t*)0x7fff001fed7d = t332;
    *(uint8_t*)0x7fff001fed7c = t333;
    *(uint8_t*)0x7fff001fed7b = t334;
    *(uint8_t*)0x7fff001fed7a = t335;
    *(uint8_t*)0x7fff001fed79 = t336;
    *(uint64_t*)0x7fff001fed78 = v5270;

    // 0x18095b233: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t337;
    *(uint8_t*)0x7fff001fed76 = t338;
    *(uint8_t*)0x7fff001fed75 = t339;
    *(uint8_t*)0x7fff001fed74 = t340;
    *(uint8_t*)0x7fff001fed73 = t341;
    *(uint8_t*)0x7fff001fed72 = t342;
    *(uint8_t*)0x7fff001fed71 = t343;
    *(uint64_t*)0x7fff001fed70 = v5289;

    // 0x18095b2a9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5757;

    // 0x18095b2d6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5810;

    // 0x18095b2eb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4cbf28ef7d52a179;

    // 0x18095b2f2: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18095b330: mov qword ptr [rcx + r13], r14
    *(uint8_t*)0x7fff001ff177 = t344;
    *(uint8_t*)0x7fff001ff176 = t345;
    *(uint8_t*)0x7fff001ff175 = t346;
    *(uint8_t*)0x7fff001ff174 = t347;
    *(uint8_t*)0x7fff001ff173 = t348;
    *(uint8_t*)0x7fff001ff172 = t349;
    *(uint8_t*)0x7fff001ff171 = t350;
    *(uint64_t*)0x7fff001ff170 = v5894;

    // 0x18095b34a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb8187162e36c2ced;

    // 0x18095b353: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5944;

    // 0x18095b38b: mov qword ptr [r14 + rcx], rbx
    *(uint8_t*)0x7fff001ff18f = t351;
    *(uint8_t*)0x7fff001ff18e = t352;
    *(uint8_t*)0x7fff001ff18d = t353;
    *(uint8_t*)0x7fff001ff18c = t354;
    *(uint8_t*)0x7fff001ff18b = t355;
    *(uint8_t*)0x7fff001ff18a = t356;
    *(uint8_t*)0x7fff001ff189 = t357;
    *(uint64_t*)0x7fff001ff188 = v6003;

    // 0x18095b3ae: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x62ebff7ddda2c600;

    // 0x18095b3b4: mov dword ptr [rbp - 0x58], ebx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18095b429: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6204;

    // 0x18095b433: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t358;
    *(uint8_t*)0x7fff001fee26 = t359;
    *(uint8_t*)0x7fff001fee25 = t360;
    *(uint8_t*)0x7fff001fee24 = t361;
    *(uint8_t*)0x7fff001fee23 = t362;
    *(uint8_t*)0x7fff001fee22 = t363;
    *(uint8_t*)0x7fff001fee21 = t364;
    *(uint64_t*)0x7fff001fee20 = v6226;

    // 0x18095b4da: mov qword ptr [rsi], r10
    *(uint8_t*)0x7fff001fee47 = t365;
    *(uint8_t*)0x7fff001fee46 = t366;
    *(uint8_t*)0x7fff001fee45 = t367;
    *(uint8_t*)0x7fff001fee44 = t368;
    *(uint8_t*)0x7fff001fee43 = t369;
    *(uint8_t*)0x7fff001fee42 = t370;
    *(uint8_t*)0x7fff001fee41 = t371;
    *(uint64_t*)0x7fff001fee40 = v6234;

    // 0x18095b4dd: mov qword ptr [rsi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t372;
    *(uint8_t*)0x7fff001fee7e = t373;
    *(uint8_t*)0x7fff001fee7d = t374;
    *(uint8_t*)0x7fff001fee7c = t375;
    *(uint8_t*)0x7fff001fee7b = t376;
    *(uint8_t*)0x7fff001fee7a = t377;
    *(uint8_t*)0x7fff001fee79 = t378;
    *(uint64_t*)0x7fff001fee78 = v6409;

    // 0x18095b543: mov qword ptr [rsi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t379;
    *(uint8_t*)0x7fff001feebe = t380;
    *(uint8_t*)0x7fff001feebd = t381;
    *(uint8_t*)0x7fff001feebc = t382;
    *(uint8_t*)0x7fff001feebb = t383;
    *(uint8_t*)0x7fff001feeba = t384;
    *(uint8_t*)0x7fff001feeb9 = t385;
    *(uint64_t*)0x7fff001feeb8 = v6535;

    // 0x18095b5a9: mov qword ptr [rsi + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t386;
    *(uint8_t*)0x7fff001feec6 = t387;
    *(uint8_t*)0x7fff001feec5 = t388;
    *(uint8_t*)0x7fff001feec4 = t389;
    *(uint8_t*)0x7fff001feec3 = t390;
    *(uint8_t*)0x7fff001feec2 = t391;
    *(uint8_t*)0x7fff001feec1 = t392;
    *(uint64_t*)0x7fff001feec0 = v6648;

    // 0x18095b5c5: mov qword ptr [rsi + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v6683;

    // 0x18095b61e: cmp r10, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18095b7a0: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7033;

    // 0x18095b7ae: mov qword ptr [r12 + 0x188], r8
    *(uint64_t*)0x7fff001fefc8 = v7249;

    // 0x18095b7b6: mov qword ptr [r12 + 0x180], rdi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7241;

    // 0x18095b840: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7405;

    // 0x18095b852: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7424;

    // 0x18095b86b: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7447;

    // 0x1803b1dea: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x1d;
    *(uint64_t*)0x7fff001fee38 = 0x1803b1def;

    // 0x1803b1df7: call 0x18017b52a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x1d;
    *(uint64_t*)0x7fff001feff8 = 0x1803b1dfc;

    // 0x18017b52a: push r15
    *(uint8_t*)0x7fff001feff7 = t393;
    *(uint8_t*)0x7fff001feff6 = t394;
    *(uint8_t*)0x7fff001feff5 = t395;
    *(uint8_t*)0x7fff001feff4 = t396;
    *(uint8_t*)0x7fff001feff3 = t397;
    *(uint8_t*)0x7fff001feff2 = t398;
    *(uint8_t*)0x7fff001feff1 = t399;
    *(uint64_t*)0x7fff001feff0 = v7710;

    // 0x18017b52c: push r14
    *(uint8_t*)0x7fff001fefef = t400;
    *(uint8_t*)0x7fff001fefee = t401;
    *(uint8_t*)0x7fff001fefed = t402;
    *(uint8_t*)0x7fff001fefec = t403;
    *(uint8_t*)0x7fff001fefeb = t404;
    *(uint8_t*)0x7fff001fefea = t405;
    *(uint8_t*)0x7fff001fefe9 = t406;
    *(uint64_t*)0x7fff001fefe8 = v7714;

    // 0x18017b52e: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7724;

    // 0x18017b530: push rsi
    *(uint8_t*)0x7fff001fefdf = t407;
    *(uint8_t*)0x7fff001fefde = t408;
    *(uint8_t*)0x7fff001fefdd = t409;
    *(uint8_t*)0x7fff001fefdc = t410;
    *(uint8_t*)0x7fff001fefdb = t411;
    *(uint8_t*)0x7fff001fefda = t412;
    *(uint8_t*)0x7fff001fefd9 = t413;
    *(uint64_t*)0x7fff001fefd8 = v7730;

    // 0x18017b531: push rdi
    *(uint8_t*)0x7fff001fefd7 = t414;
    *(uint8_t*)0x7fff001fefd6 = t415;
    *(uint8_t*)0x7fff001fefd5 = t416;
    *(uint8_t*)0x7fff001fefd4 = t417;
    *(uint8_t*)0x7fff001fefd3 = t418;
    *(uint8_t*)0x7fff001fefd2 = t419;
    *(uint8_t*)0x7fff001fefd1 = t420;
    *(uint64_t*)0x7fff001fefd0 = v7688;

    // 0x18017b532: push rbx
    *(uint8_t*)0x7fff001fefcf = t421;
    *(uint8_t*)0x7fff001fefce = t422;
    *(uint8_t*)0x7fff001fefcd = t423;
    *(uint8_t*)0x7fff001fefcc = t424;
    *(uint8_t*)0x7fff001fefcb = t425;
    *(uint8_t*)0x7fff001fefca = t426;
    *(uint8_t*)0x7fff001fefc9 = t427;
    *(uint64_t*)0x7fff001fefc8 = v7722;

    // 0x18017b59a: cmp r8, rdi
    *(bytes<0>*)<sym> = t428;

    // 0x18017b5df: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x17;
    *(uint8_t*)0x7fff001fef99 = 0xb5;
    *(uint64_t*)0x7fff001fef98 = 0x18017b5e2;

    // 0xae873dac349f3e6b: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t429;
    *(uint8_t*)0x500d6018a3009cc8 = t429;

    // 0xae873dac349f3e6d: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t430;
    *(uint8_t*)0x500d6018a3009cc8 = t430;

    // 0xae873dac349f3e6f: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t431;
    *(uint8_t*)0x500d6018a3009cc8 = t431;

    // 0xae873dac349f3e71: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t432;
    *(uint8_t*)0x500d6018a3009cc8 = t432;

    // 0xae873dac349f3e73: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t433;
    *(uint8_t*)0x500d6018a3009cc8 = t433;

    // 0xae873dac349f3e75: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t434;
    *(uint8_t*)0x500d6018a3009cc8 = t434;

    // 0xae873dac349f3e77: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t435;
    *(uint8_t*)0x500d6018a3009cc8 = t435;

    // 0xae873dac349f3e79: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t436;
    *(uint8_t*)0x500d6018a3009cc8 = t436;

    // 0xae873dac349f3e7b: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t437;
    *(uint8_t*)0x500d6018a3009cc8 = t437;

    // 0xae873dac349f3e7d: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t438;
    *(uint8_t*)0x500d6018a3009cc8 = t438;

    // 0xae873dac349f3e7f: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t439;
    *(uint8_t*)0x500d6018a3009cc8 = t439;

    // 0xae873dac349f3e81: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t440;
    *(uint8_t*)0x500d6018a3009cc8 = t440;

    // 0xae873dac349f3e83: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t441;
    *(uint8_t*)0x500d6018a3009cc8 = t441;

    // 0xae873dac349f3e85: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t442;
    *(uint8_t*)0x500d6018a3009cc8 = t442;

    // 0xae873dac349f3e87: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t443;
    *(uint8_t*)0x500d6018a3009cc8 = t443;

    // 0xae873dac349f3e89: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t444;
    *(uint8_t*)0x500d6018a3009cc8 = t444;

    // 0xae873dac349f3e8b: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t445;
    *(uint8_t*)0x500d6018a3009cc8 = t445;

    // 0xae873dac349f3e8d: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t446;
    *(uint8_t*)0x500d6018a3009cc8 = t446;

    // 0xae873dac349f3e8f: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t447;
    *(uint8_t*)0x500d6018a3009cc8 = t447;

    // 0xae873dac349f3e91: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t448;
    *(uint8_t*)0x500d6018a3009cc8 = t448;

    // 0xae873dac349f3e93: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t449;
    *(uint8_t*)0x500d6018a3009cc8 = t449;

    // 0xae873dac349f3e95: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t450;
    *(uint8_t*)0x500d6018a3009cc8 = t450;

    // 0xae873dac349f3e97: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t451;
    *(uint8_t*)0x500d6018a3009cc8 = t451;

    // 0xae873dac349f3e99: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t452;
    *(uint8_t*)0x500d6018a3009cc8 = t452;

    // 0xae873dac349f3e9b: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t453;
    *(uint8_t*)0x500d6018a3009cc8 = t453;

    // 0xae873dac349f3e9d: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t454;
    *(uint8_t*)0x500d6018a3009cc8 = t454;

    // 0xae873dac349f3e9f: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t455;
    *(uint8_t*)0x500d6018a3009cc8 = t455;

    // 0xae873dac349f3ea1: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t456;
    *(uint8_t*)0x500d6018a3009cc8 = t456;

    // 0xae873dac349f3ea3: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t457;
    *(uint8_t*)0x500d6018a3009cc8 = t457;

    // 0xae873dac349f3ea5: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t458;
    *(uint8_t*)0x500d6018a3009cc8 = t458;

    // 0xae873dac349f3ea7: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t459;
    *(uint8_t*)0x500d6018a3009cc8 = t459;

    // 0xae873dac349f3ea9: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t460;
    *(uint8_t*)0x500d6018a3009cc8 = t460;

    // 0xae873dac349f3eab: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t461;
    *(uint8_t*)0x500d6018a3009cc8 = t461;

    // 0xae873dac349f3ead: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t462;
    *(uint8_t*)0x500d6018a3009cc8 = t462;

    // 0xae873dac349f3eaf: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t463;
    *(uint8_t*)0x500d6018a3009cc8 = t463;

    // 0xae873dac349f3eb1: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t464;
    *(uint8_t*)0x500d6018a3009cc8 = t464;

    // 0xae873dac349f3eb3: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t465;
    *(uint8_t*)0x500d6018a3009cc8 = t465;

    // 0xae873dac349f3eb5: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t466;
    *(uint8_t*)0x500d6018a3009cc8 = t466;

    // 0xae873dac349f3eb7: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t467;
    *(uint8_t*)0x500d6018a3009cc8 = t467;

    // 0xae873dac349f3eb9: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t468;
    *(uint8_t*)0x500d6018a3009cc8 = t468;

    // 0xae873dac349f3ebb: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t469;
    *(uint8_t*)0x500d6018a3009cc8 = t469;

    // 0xae873dac349f3ebd: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t470;
    *(uint8_t*)0x500d6018a3009cc8 = t470;

    // 0xae873dac349f3ebf: add byte ptr [rax], al
    *(uint8_t*)0x500d6018a3009cc8 = t471;
    *(uint8_t*)0x500d6018a3009cc8 = t471;
```
