# Devirtualized pseudocode — chain driver_1403e647f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e647f` |
| seed | `0xe199a8fc5d03476f` |
| insns_emulated | `4000` |
| expected_insns | `3063` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2f32310a1eadfed8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2660 |
| raw mem_writes | 4816 |
| stmts after lifting | 7476 |
| constant-only writes before fold | 5840 |
| constant-only writes after fold  | 5840 |
| byte-stores coalesced | 354 |
| stmts killed by DCE | 4580 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xe800c6c7e62b8858
   rdx = 0x0
   r12 = 0x7b62480e54b014fe
   r13 = 0xffffffffffff
   rsp = 0x7fff001fefa8
   rip = 0x2f32310a1eadfeda
```

## CSE common sub-expressions

```
    t1 = (v2796 & v2794)
    t2 = (0x108 + v2792)
    t3 = (v2805 & v2794)
    t4 = (v2814 >> 0x25)
    t5 = zext<?>(v2844)
    t6 = zext<?>(v2858)
    t7 = (v2859 << 0x25)
    t8 = (v2867 | v2807)
    t9 = (v2934 - v2874)
   t10 = (v3041 + v2057)
   t11 = (v3296 - v3222)
   t12 = (v3330 + v3298)
   t13 = (v3402 - v3222)
   t14 = (v3404 + v3224)
   t15 = (v3430 + v3222)
   t16 = (0x10c + v2792)
   t17 = (v3471 & v2794)
   t18 = zext<?>(v3488)
   t19 = zext<?>(v3491)
   t20 = (v3492 << 0x25)
   t21 = (v3500 | v3473)
   t22 = (v3514 - v3507)
   t23 = zext<?>(v3530)
   t24 = zext<?>(v3533)
   t25 = zext<?>(v3550)
   t26 = zext<?>(v3553)
   t27 = (v3561 >> 0x17)
   t28 = zext<?>(v3581)
   t29 = zext<?>(v3584)
   t30 = zext<?>(v3607)
   t31 = zext<?>(v3610)
   t32 = (v3611 << 0x17)
   t33 = (v3554 | v3621)
   t34 = zext<?>(v3635)
   t35 = (v3643 >> 0x2e)
   t36 = zext<?>(v3660)
   t37 = zext<?>(v3663)
   t38 = (v3664 << 0x2e)
   t39 = (v3628 & v3679)
   t40 = (v3681 - v3507)
   t41 = (v3688 + v3672)
   t42 = zext<?>(v3853)
   t43 = zext<?>(v3858)
   t44 = zext<?>(v3873)
   t45 = zext<?>(v3876)
   t46 = (v3884 >> 0x17)
   t47 = zext<?>(v3893)
   t48 = zext<?>(v3907)
   t49 = zext<?>(v3932)
   t50 = zext<?>(v3935)
   t51 = (v3936 << 0x17)
   t52 = (v3877 | v3948)
   t53 = zext<?>(v3962)
   t54 = (v3970 >> 0x2e)
   t55 = zext<?>(v4000)
   t56 = (v4001 << 0x2e)
   t57 = (v3955 & v4035)
   t58 = (v4037 - v4044)
   t59 = (v4046 + v4028)
   t60 = zext<?>(v4090)
   t61 = zext<?>(v4093)
   t62 = zext<?>(v4109)
   t63 = (v4110 << 0x17)
   t64 = (v4094 | v4120)
   t65 = zext<?>(v4134)
   t66 = zext<?>(v4150)
   t67 = (v4151 << 0x2e)
   t68 = (v4127 & v4035)
   t69 = (v4166 | v4159)
   t70 = (v4191 - v4044)
   t71 = (v5186 + v5178)
   t72 = zext<?>(v5217)
   t73 = zext<?>(v5222)
   t74 = zext<?>(v5240)
   t75 = (v5241 << 0x17)
   t76 = (v5223 | v5251)
   t77 = zext<?>(v5265)
   t78 = zext<?>(v5283)
   t79 = (v5284 << 0x2e)
   t80 = (v5258 & v5301)
   t81 = (v5303 | v5299)
   t82 = (v5349 - v5351)
   t83 = (v5353 + v5310)
   t84 = (v5351 + v5330)
   t85 = (v5403 + v5401)
   t86 = (v5405 & v5413)
   t87 = zext<?>(v5432)
   t88 = (v5433 << 0x25)
   t89 = (v5441 | v5415)
   t90 = (v5156 - v5448)
   t91 = (v5489 - v5448)
   t92 = (v6632 - v6634)
   t93 = (v6665 + v6663)
   t94 = (v6667 & v6675)
   t95 = zext<?>(v6694)
   t96 = (v6695 << 0x25)
   t97 = (v6703 | v6677)
   t98 = (v6634 - v6710)
   t99 = (v6830 - v6710)
  t100 = (v8119 - v8121)
  t101 = (v8131 + v8123)
  t102 = (v8147 + v8121)
  t103 = (0x264 + v8159)
  t104 = (v8161 & v8163)
  t105 = zext<?>(v8184)
  t106 = zext<?>(v8187)
  t107 = (v8188 << 0x25)
  t108 = (v8196 | v8165)
  t109 = (v8210 - v8203)
  t110 = (v8123 + v8243)
  t111 = (v8243 - v8121)
  t112 = (v8253 + v5310)
  t113 = (v8281 + v8121)
  t114 = (0x274 + v8159)
  t115 = (v8316 & v8163)
  t116 = zext<?>(v8335)
  t117 = (v8336 << 0x25)
  t118 = (v8344 | v8318)
  t119 = (v8117 - v8358)
  t120 = (v8477 - v8358)
  t121 = (v9454 & v9456)
  t122 = (0x58 + v9452)
  t123 = (v9465 & v9456)
  t124 = (v9452 >> 0x25)
  t125 = zext<?>(v9489)
  t126 = (v9490 << 0x25)
  t127 = (v9510 | v9467)
  t128 = (v9557 - v9517)
  t129 = (v10939 & v10574)
  t130 = (0x15c + v10937)
  t131 = (v10959 & v10574)
  t132 = (v10968 >> 0x24)
  t133 = zext<?>(v10996)
  t134 = zext<?>(v10999)
  t135 = (v11000 << 0x24)
  t136 = (v11008 | v10961)
  t137 = (v9704 - v11015)
  t138 = (v11015 - v11030)
  t139 = (v11040 + v11032)
  t140 = (v12181 ^ v12177)
  t141 = (v12183 * v12177)
  t142 = (v12194 >> 0x3c)
  t143 = (v12203 >> 0x20)
  t144 = (v12205 >> (zext<64>(extract<7:0>(v12196)) & 0x3f))
  t145 = (v12212 ^ v12190)
  t146 = (v12231 * v12177)
  t147 = (v12246 ^ v12244)
  t148 = (v12250 * v12244)
  t149 = (v12261 >> 0x3c)
  t150 = (v12270 >> 0x20)
  t151 = (v12272 >> (zext<64>(extract<7:0>(v12263)) & 0x3f))
  t152 = (v12279 ^ v12257)
  t153 = (v12179 ^ v12293)
  t154 = (v12295 * v12293)
  t155 = (v12306 >> 0x3c)
  t156 = (v12315 >> 0x20)
  t157 = (v12317 >> (zext<64>(extract<7:0>(v12308)) & 0x3f))
  t158 = (v12286 * v12244)
  t159 = (v12324 ^ v12302)
  t160 = (v12335 * v12293)
  t161 = (v12342 ^ v12331)
  t162 = (v12355 ^ v12353)
  t163 = (v12357 * v12353)
  t164 = (v12368 >> 0x3c)
  t165 = (v12377 >> 0x20)
  t166 = (v12379 >> (zext<64>(extract<7:0>(v12370)) & 0x3f))
  t167 = (v12393 ^ v12346)
  t168 = (v12386 ^ v12364)
  t169 = (v12402 * v12353)
  t170 = (v12409 ^ v12331)
  t171 = (v12420 ^ v12413)
  t172 = (v12242 ^ v12331)
  t173 = (v12474 + v12456)
  t174 = (v12422 | v12395)
  t175 = concat(0x0, ((v12496 == 1) ? 0x1 : 0x0))
  t176 = (v12502 ^ v12500)
  t177 = (v12504 * v12500)
  t178 = (v12515 >> 0x3c)
  t179 = (v12524 >> 0x20)
  t180 = (v12526 >> (zext<64>(extract<7:0>(v12517)) & 0x3f))
  t181 = (v12533 ^ v12511)
  t182 = (v12540 * v12500)
  t183 = (v12547 ^ v12331)
  t184 = concat(0x0, ((v12566 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v12572)
  t186 = (v12476 * v12580)
  t187 = (v12677 - v12662)
  t188 = (v12712 - v12704)
  t189 = (v12722 + v12714)
  t190 = (v13177 - v13169)
  t191 = (v13187 + v13179)
  t192 = (v13201 - v13169)
  t193 = (v13671 - v13169)
  t194 = (v13697 + v13689)
  t195 = (v14114 - v13169)
  t196 = (v14148 + v14140)
  t197 = (v13169 + v3068)
  t198 = (v14190 + v14182)
  t199 = (v14256 ^ v14288)
  t200 = (v14643 + 0x8)
  t201 = (v14645 & v14653)
  t202 = (v14635 ^ v14288)
  t203 = zext<?>(v14679)
  t204 = (v14680 << 0x24)
  t205 = (v14688 | v14655)
  t206 = (v14695 - v14662)
  t207 = (v14716 - v14662)
  t208 = (v14290 - v14662)
  t209 = (v14850 - v14662)
  t210 = -(v14976)
  t211 = (v18480 - v18473)
  t212 = (v18490 + v18482)
  t213 = (v18600 * v3049)
  t214 = (v18607 + v9536)
  t215 = (v18631 - v18623)
  t216 = (v18633 + v18641)
  t217 = (v18661 * v18598)
  t218 = (v18653 - v18663)
  t219 = (v18643 - v18663)
  t220 = (v18663 + v10206)
  t221 = (v19151 - v19149)
  t222 = (v19161 + v19153)
  t223 = (v19185 - v19177)
  t224 = (v19195 + v19187)
  t225 = (v19211 - v19209)
  t226 = (v19225 - v19177)
  t227 = (v19253 + v19251)
  t228 = (v19267 - v19177)
  t229 = (v19301 + v19293)
  t230 = (v19209 + v3068)
  t231 = (v19335 + v19327)
  t232 = (v19372 * v19380)
  t233 = (v19386 + v19382)
  t234 = (v19400 + v19408)
  t235 = (v19380 * v19416)
  t236 = (v19416 + v19422)
  t237 = (v19442 + v19408)
  t238 = (v19418 + v3133)
  t239 = (v19486 + v14224)
  t240 = (v19510 + v19502)
  t241 = (v19686 * v19684)
  t242 = (v19692 >> 0x20)
  t243 = (v19701 >> 0x3c)
  t244 = (v19694 >> (zext<64>(extract<7:0>(v19703)) & 0x3f))
  t245 = (v19710 ^ v19688)
  t246 = (v19719 * v19684)
  t247 = (v19726 ^ v19680)
  t248 = (v19751 * v19730)
  t249 = -(v19753)
  t250 = (v19769 * v19730)
  t251 = (v19775 ^ v19680)
  t252 = (v19777 ^ v19771)
  t253 = (v19791 * v19730)
  t254 = (v19797 - v19793)
  t255 = extract<63:56>(v2048)
  t256 = extract<55:48>(v2048)
  t257 = extract<47:40>(v2048)
  t258 = extract<39:32>(v2048)
  t259 = extract<31:24>(v2048)
  t260 = extract<23:16>(v2048)
  t261 = extract<15:8>(v2048)
  t262 = extract<63:56>(v2050)
  t263 = extract<55:48>(v2050)
  t264 = extract<47:40>(v2050)
  t265 = extract<39:32>(v2050)
  t266 = extract<31:24>(v2050)
  t267 = extract<23:16>(v2050)
  t268 = extract<15:8>(v2050)
  t269 = extract<63:56>(v2054)
  t270 = extract<55:48>(v2054)
  t271 = extract<47:40>(v2054)
  t272 = extract<39:32>(v2054)
  t273 = extract<31:24>(v2054)
  t274 = extract<23:16>(v2054)
  t275 = extract<15:8>(v2054)
  t276 = extract<63:56>(v2058)
  t277 = extract<55:48>(v2058)
  t278 = extract<47:40>(v2058)
  t279 = extract<39:32>(v2058)
  t280 = extract<31:24>(v2058)
  t281 = extract<23:16>(v2058)
  t282 = extract<15:8>(v2058)
  t283 = extract<63:56>(v2056)
  t284 = extract<55:48>(v2056)
  t285 = extract<47:40>(v2056)
  t286 = extract<39:32>(v2056)
  t287 = extract<31:24>(v2056)
  t288 = extract<23:16>(v2056)
  t289 = extract<15:8>(v2056)
  t290 = extract<63:56>(v2051)
  t291 = extract<55:48>(v2051)
  t292 = extract<47:40>(v2051)
  t293 = extract<39:32>(v2051)
  t294 = extract<31:24>(v2051)
  t295 = extract<23:16>(v2051)
  t296 = extract<15:8>(v2051)
  t297 = extract<63:56>(v2053)
  t298 = extract<55:48>(v2053)
  t299 = extract<47:40>(v2053)
  t300 = extract<39:32>(v2053)
  t301 = extract<31:24>(v2053)
  t302 = extract<23:16>(v2053)
  t303 = extract<15:8>(v2053)
  t304 = extract<63:56>(v2055)
  t305 = extract<55:48>(v2055)
  t306 = extract<47:40>(v2055)
  t307 = extract<39:32>(v2055)
  t308 = extract<31:24>(v2055)
  t309 = extract<23:16>(v2055)
  t310 = extract<15:8>(v2055)
  t311 = extract<63:56>(v2057)
  t312 = extract<55:48>(v2057)
  t313 = extract<47:40>(v2057)
  t314 = extract<39:32>(v2057)
  t315 = extract<31:24>(v2057)
  t316 = extract<23:16>(v2057)
  t317 = extract<15:8>(v2057)
  t318 = extract<63:56>(v2403)
  t319 = extract<55:48>(v2403)
  t320 = extract<47:40>(v2403)
  t321 = extract<39:32>(v2403)
  t322 = extract<31:24>(v2403)
  t323 = extract<23:16>(v2403)
  t324 = extract<15:8>(v2403)
  t325 = extract<63:56>(v2059)
  t326 = extract<55:48>(v2059)
  t327 = extract<47:40>(v2059)
  t328 = extract<39:32>(v2059)
  t329 = extract<31:24>(v2059)
  t330 = extract<23:16>(v2059)
  t331 = extract<15:8>(v2059)
  t332 = extract<63:56>(v2049)
  t333 = extract<55:48>(v2049)
  t334 = extract<47:40>(v2049)
  t335 = extract<39:32>(v2049)
  t336 = extract<31:24>(v2049)
  t337 = extract<23:16>(v2049)
  t338 = extract<15:8>(v2049)
  t339 = (v2807 - v2798)
  t340 = extract<63:56>(v2798)
  t341 = extract<55:48>(v2798)
  t342 = extract<47:40>(v2798)
  t343 = extract<39:32>(v2798)
  t344 = extract<31:24>(v2798)
  t345 = extract<23:16>(v2798)
  t346 = extract<15:8>(v2798)
  t347 = extract<31:0>(v2816)
  t348 = extract<63:56>(v2816)
  t349 = extract<55:48>(v2816)
  t350 = extract<47:40>(v2816)
  t351 = extract<39:32>(v2816)
  t352 = extract<31:24>(v2816)
  t353 = extract<23:16>(v2816)
  t354 = extract<15:8>(v2816)
  t355 = (v2844 + zext<?>(v2825))
  t356 = extract<63:56>(v3049)
  t357 = extract<55:48>(v3049)
  t358 = extract<47:40>(v3049)
  t359 = extract<39:32>(v3049)
  t360 = extract<31:24>(v3049)
  t361 = extract<23:16>(v3049)
  t362 = extract<15:8>(v3049)
  t363 = extract<63:56>(v3081)
  t364 = extract<55:48>(v3081)
  t365 = extract<47:40>(v3081)
  t366 = extract<39:32>(v3081)
  t367 = extract<31:24>(v3081)
  t368 = extract<23:16>(v3081)
  t369 = extract<15:8>(v3081)
  t370 = extract<63:56>(v3094)
  t371 = extract<55:48>(v3094)
  t372 = extract<47:40>(v3094)
  t373 = extract<39:32>(v3094)
  t374 = extract<31:24>(v3094)
  t375 = extract<23:16>(v3094)
  t376 = extract<15:8>(v3094)
  t377 = extract<63:56>(v3120)
  t378 = extract<55:48>(v3120)
  t379 = extract<47:40>(v3120)
  t380 = extract<39:32>(v3120)
  t381 = extract<31:24>(v3120)
  t382 = extract<23:16>(v3120)
  t383 = extract<15:8>(v3120)
  t384 = extract<63:56>(v3172)
  t385 = extract<55:48>(v3172)
  t386 = extract<47:40>(v3172)
  t387 = extract<39:32>(v3172)
  t388 = extract<31:24>(v3172)
  t389 = extract<23:16>(v3172)
  t390 = extract<15:8>(v3172)
  t391 = extract<63:56>(v3198)
  t392 = extract<55:48>(v3198)
  t393 = extract<47:40>(v3198)
  t394 = extract<39:32>(v3198)
  t395 = extract<31:24>(v3198)
  t396 = extract<23:16>(v3198)
  t397 = extract<15:8>(v3198)
  t398 = extract<63:56>(v3224)
  t399 = extract<55:48>(v3224)
  t400 = extract<47:40>(v3224)
  t401 = extract<39:32>(v3224)
  t402 = extract<31:24>(v3224)
  t403 = extract<23:16>(v3224)
  t404 = extract<15:8>(v3224)
  t405 = extract<63:56>(v3263)
  t406 = extract<55:48>(v3263)
  t407 = extract<47:40>(v3263)
  t408 = extract<39:32>(v3263)
  t409 = extract<31:24>(v3263)
  t410 = extract<23:16>(v3263)
  t411 = extract<15:8>(v3263)
  t412 = extract<63:56>(v3298)
  t413 = extract<55:48>(v3298)
  t414 = extract<47:40>(v3298)
  t415 = extract<39:32>(v3298)
  t416 = extract<31:24>(v3298)
  t417 = extract<23:16>(v3298)
  t418 = extract<15:8>(v3298)
  t419 = extract<63:56>(v3222)
  t420 = extract<55:48>(v3222)
  t421 = extract<47:40>(v3222)
  t422 = extract<39:32>(v3222)
  t423 = extract<31:24>(v3222)
  t424 = extract<23:16>(v3222)
  t425 = extract<15:8>(v3222)
  t426 = (v3473 - v2831)
  t427 = (v3488 + zext<?>(v3482))
  t428 = extract<31:0>(v2792)
  t429 = (v3530 & 0x7fffff)
  t430 = extract<31:24>(v3533)
  t431 = extract<23:16>(v3533)
  t432 = extract<15:8>(v3533)
  t433 = extract<31:0>((0x2b4 + v2792))
  t434 = (v3550 & 0x7fffff)
  t435 = extract<63:56>(v2792)
  t436 = extract<55:48>(v2792)
  t437 = extract<47:40>(v2792)
  t438 = extract<39:32>(v2792)
  t439 = extract<31:24>(v2792)
  t440 = extract<23:16>(v2792)
  t441 = extract<15:8>(v2792)
  t442 = extract<31:0>(v3574)
  t443 = (v3581 & 0x7fffff)
  t444 = extract<31:24>(v3584)
  t445 = extract<23:16>(v3584)
  t446 = extract<15:8>(v3584)
  t447 = (v3553 - v3533)
  t448 = (v3607 + zext<?>(v3601))
  t449 = (v3610 & 0x7fffff)
  t450 = (v3635 - v3584)
  t451 = extract<31:0>(v3645)
  t452 = (v3660 + zext<?>(v3654))
  t453 = extract<31:0>(v3851)
  t454 = (v3853 & 0x7fffff)
  t455 = extract<31:24>(v3858)
  t456 = extract<23:16>(v3858)
  t457 = extract<15:8>(v3858)
  t458 = extract<31:0>((0x68 + v3851))
  t459 = (v3873 & 0x7fffff)
  t460 = extract<31:0>(v3886)
  t461 = extract<63:56>(v3886)
  t462 = extract<55:48>(v3886)
  t463 = extract<47:40>(v3886)
  t464 = extract<39:32>(v3886)
  t465 = extract<31:24>(v3886)
  t466 = extract<23:16>(v3886)
  t467 = extract<15:8>(v3886)
  t468 = (v3893 & 0x7fffff)
  t469 = extract<31:24>(v3907)
  t470 = extract<23:16>(v3907)
  t471 = extract<15:8>(v3907)
  t472 = extract<7:0>(v3907)
  t473 = (v3876 - v3858)
  t474 = (v3932 + zext<?>(v3926))
  t475 = (v3935 & 0x7fffff)
  t476 = extract<63:56>(v3972)
  t477 = extract<55:48>(v3972)
  t478 = extract<47:40>(v3972)
  t479 = extract<39:32>(v3972)
  t480 = extract<31:24>(v3972)
  t481 = extract<23:16>(v3972)
  t482 = extract<15:8>(v3972)
  t483 = (v3962 - v3907)
  t484 = (extract<31:0>(v3972) + zext<?>(v3992))
  t485 = extract<31:0>((0x2c4 + v4088))
  t486 = (v4090 & 0x7fffff)
  t487 = (v4093 - v3533)
  t488 = (extract<31:0>(v3574) + zext<?>(v4103))
  t489 = (v4109 & 0x7fffff)
  t490 = (v4134 - v3584)
  t491 = (extract<31:0>(v3645) + zext<?>(v4144))
  t492 = extract<63:56>(v4173)
  t493 = extract<55:48>(v4173)
  t494 = extract<47:40>(v4173)
  t495 = extract<39:32>(v4173)
  t496 = extract<31:24>(v4173)
  t497 = extract<23:16>(v4173)
  t498 = extract<15:8>(v4173)
  t499 = extract<63:56>(v4193)
  t500 = extract<55:48>(v4193)
  t501 = extract<47:40>(v4193)
  t502 = extract<39:32>(v4193)
  t503 = extract<31:24>(v4193)
  t504 = extract<23:16>(v4193)
  t505 = extract<15:8>(v4193)
  t506 = extract<31:0>((0x64 + v5215))
  t507 = (v5217 & 0x7fffff)
  t508 = (v5222 - v3858)
  t509 = (extract<31:0>(v5238) + zext<?>(v5232))
  t510 = (v5240 & 0x7fffff)
  t511 = (v5265 - v3907)
  t512 = (extract<31:0>(v5281) + zext<?>(v5275))
  t513 = extract<63:56>(v5310)
  t514 = extract<55:48>(v5310)
  t515 = extract<47:40>(v5310)
  t516 = extract<39:32>(v5310)
  t517 = extract<31:24>(v5310)
  t518 = extract<23:16>(v5310)
  t519 = extract<15:8>(v5310)
  t520 = (v5415 - v5401)
  t521 = (extract<31:0>(v5430) + zext<?>(v5424))
  t522 = extract<63:56>(v5448)
  t523 = extract<55:48>(v5448)
  t524 = extract<47:40>(v5448)
  t525 = extract<39:32>(v5448)
  t526 = extract<31:24>(v5448)
  t527 = extract<23:16>(v5448)
  t528 = extract<15:8>(v5448)
  t529 = extract<63:56>(v6636)
  t530 = extract<55:48>(v6636)
  t531 = extract<47:40>(v6636)
  t532 = extract<39:32>(v6636)
  t533 = extract<31:24>(v6636)
  t534 = extract<23:16>(v6636)
  t535 = extract<15:8>(v6636)
  t536 = (v6677 - v6663)
  t537 = (extract<31:0>(v6692) + zext<?>(v6686))
  t538 = extract<63:56>(v6710)
  t539 = extract<55:48>(v6710)
  t540 = extract<47:40>(v6710)
  t541 = extract<39:32>(v6710)
  t542 = extract<31:24>(v6710)
  t543 = extract<23:16>(v6710)
  t544 = extract<15:8>(v6710)
  t545 = (v8165 - v8172)
  t546 = extract<31:0>(v8182)
  t547 = (v8184 + zext<?>(v8176))
  t548 = (v8318 - v8172)
  t549 = (extract<31:0>(v8333) + zext<?>(v8327))
  t550 = extract<63:56>(v8358)
  t551 = extract<55:48>(v8358)
  t552 = extract<47:40>(v8358)
  t553 = extract<39:32>(v8358)
  t554 = extract<31:24>(v8358)
  t555 = extract<23:16>(v8358)
  t556 = extract<15:8>(v8358)
  t557 = (v9467 - v9458)
  t558 = (extract<31:0>(v9474) + zext<?>(v9483))
  t559 = extract<63:56>(v10941)
  t560 = extract<55:48>(v10941)
  t561 = extract<47:40>(v10941)
  t562 = extract<39:32>(v10941)
  t563 = extract<31:24>(v10941)
  t564 = extract<23:16>(v10941)
  t565 = extract<15:8>(v10941)
  t566 = extract<63:56>(v10970)
  t567 = extract<55:48>(v10970)
  t568 = extract<47:40>(v10970)
  t569 = extract<39:32>(v10970)
  t570 = extract<31:24>(v10970)
  t571 = extract<23:16>(v10970)
  t572 = extract<15:8>(v10970)
  t573 = (v10961 - v10941)
  t574 = extract<31:0>(v10970)
  t575 = (v10996 + zext<?>(v10990))
  t576 = extract<63:56>(v12456)
  t577 = extract<55:48>(v12456)
  t578 = extract<47:40>(v12456)
  t579 = extract<39:32>(v12456)
  t580 = extract<31:24>(v12456)
  t581 = extract<23:16>(v12456)
  t582 = extract<15:8>(v12456)
  t583 = (v12551 - v12558)
  t584 = (extract<31:0>(v12570) & extract<31:0>(v12498))
  t585 = extract<63:56>(v12573)
  t586 = extract<55:48>(v12573)
  t587 = extract<47:40>(v12573)
  t588 = extract<39:32>(v12573)
  t589 = extract<31:24>(v12572)
  t590 = extract<23:16>(v12572)
  t591 = extract<15:8>(v12572)
  t592 = extract<63:56>(v14224)
  t593 = extract<55:48>(v14224)
  t594 = extract<47:40>(v14224)
  t595 = extract<39:32>(v14224)
  t596 = extract<31:24>(v14224)
  t597 = extract<23:16>(v14224)
  t598 = extract<15:8>(v14224)
  t599 = (v14655 - v10941)
  t600 = (extract<31:0>(v14677) + zext<?>(v14671))
  t601 = extract<63:56>(v14819)
  t602 = extract<55:48>(v14819)
  t603 = extract<47:40>(v14819)
  t604 = extract<39:32>(v14819)
  t605 = extract<31:24>(v14819)
  t606 = extract<23:16>(v14819)
  t607 = extract<15:8>(v14819)
  t608 = extract<63:56>(v14891)
  t609 = extract<55:48>(v14891)
  t610 = extract<47:40>(v14891)
  t611 = extract<39:32>(v14891)
  t612 = extract<31:24>(v14891)
  t613 = extract<23:16>(v14891)
  t614 = extract<15:8>(v14891)
  t615 = extract<63:56>(v15012)
  t616 = extract<55:48>(v15012)
  t617 = extract<47:40>(v15012)
  t618 = extract<39:32>(v15012)
  t619 = extract<31:24>(v15012)
  t620 = extract<23:16>(v15012)
  t621 = extract<15:8>(v15012)
  t622 = extract<63:56>(v18205)
  t623 = extract<55:48>(v18205)
  t624 = extract<47:40>(v18205)
  t625 = extract<39:32>(v18205)
  t626 = extract<31:24>(v18205)
  t627 = extract<23:16>(v18205)
  t628 = extract<15:8>(v18205)
  t629 = extract<63:56>(v18231)
  t630 = extract<55:48>(v18231)
  t631 = extract<47:40>(v18231)
  t632 = extract<39:32>(v18231)
  t633 = extract<31:24>(v18231)
  t634 = extract<23:16>(v18231)
  t635 = extract<15:8>(v18231)
  t636 = extract<63:56>(v18244)
  t637 = extract<55:48>(v18244)
  t638 = extract<47:40>(v18244)
  t639 = extract<39:32>(v18244)
  t640 = extract<31:24>(v18244)
  t641 = extract<23:16>(v18244)
  t642 = extract<15:8>(v18244)
  t643 = extract<63:56>(v18257)
  t644 = extract<55:48>(v18257)
  t645 = extract<47:40>(v18257)
  t646 = extract<39:32>(v18257)
  t647 = extract<31:24>(v18257)
  t648 = extract<23:16>(v18257)
  t649 = extract<15:8>(v18257)
  t650 = extract<63:56>(v18579)
  t651 = extract<55:48>(v18579)
  t652 = extract<47:40>(v18579)
  t653 = extract<39:32>(v18579)
  t654 = extract<31:24>(v18579)
  t655 = extract<23:16>(v18579)
  t656 = extract<15:8>(v18579)
  t657 = extract<63:56>(v18944)
  t658 = extract<55:48>(v18944)
  t659 = extract<47:40>(v18944)
  t660 = extract<39:32>(v18944)
  t661 = extract<31:24>(v18944)
  t662 = extract<23:16>(v18944)
  t663 = extract<15:8>(v18944)
  t664 = extract<63:56>(v18611)
  t665 = extract<55:48>(v18611)
  t666 = extract<47:40>(v18611)
  t667 = extract<39:32>(v18611)
  t668 = extract<31:24>(v18611)
  t669 = extract<23:16>(v18611)
  t670 = extract<15:8>(v18611)
  t671 = extract<63:56>(v18723)
  t672 = extract<55:48>(v18723)
  t673 = extract<47:40>(v18723)
  t674 = extract<39:32>(v18723)
  t675 = extract<31:24>(v18723)
  t676 = extract<23:16>(v18723)
  t677 = extract<15:8>(v18723)
  t678 = extract<63:56>(v19351)
  t679 = extract<55:48>(v19351)
  t680 = extract<47:40>(v19351)
  t681 = extract<39:32>(v19351)
  t682 = extract<31:24>(v19351)
  t683 = extract<23:16>(v19351)
  t684 = extract<15:8>(v19351)
  t685 = extract<63:56>(v19558)
  t686 = extract<55:48>(v19558)
  t687 = extract<47:40>(v19558)
  t688 = extract<39:32>(v19558)
  t689 = extract<31:24>(v19558)
  t690 = extract<23:16>(v19558)
  t691 = extract<15:8>(v19558)
  t692 = extract<63:56>(v19566)
  t693 = extract<55:48>(v19566)
  t694 = extract<47:40>(v19566)
  t695 = extract<39:32>(v19566)
  t696 = extract<31:24>(v19566)
  t697 = extract<23:16>(v19566)
  t698 = extract<15:8>(v19566)
  t699 = extract<63:56>(v19598)
  t700 = extract<55:48>(v19598)
  t701 = extract<47:40>(v19598)
  t702 = extract<39:32>(v19598)
  t703 = extract<31:24>(v19598)
  t704 = extract<23:16>(v19598)
  t705 = extract<15:8>(v19598)
  t706 = extract<63:56>(v19596)
  t707 = extract<55:48>(v19596)
  t708 = extract<47:40>(v19596)
  t709 = extract<39:32>(v19596)
  t710 = extract<31:24>(v19596)
  t711 = extract<23:16>(v19596)
  t712 = extract<15:8>(v19596)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b4229b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b2445b: mov rbp, rsp
    rbp = v2770;

    // 0x140b24465: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x140b24474: mov rdx, r11
    rdx = v2792;

    // 0x140b24477: and rdx, r15
    rdx = t1;

    // 0x140b2447a: lea rcx, [r11 + 0x108]
    rcx = t2;

    // 0x140b24481: and rcx, r15
    rcx = t3;

    // 0x140b24484: mov r10, r11
    r10 = v2792;

    // 0x140b24487: shr r10, 0x25
    r10 = t4;

    // 0x140b2448e: mov rbx, rdx
    rbx = v2798;

    // 0x140b24498: mov eax, r10d
    rax = t5;

    // 0x140b2449f: adc eax, 0
    rax = t6;

    // 0x140b244a2: shl rax, 0x25
    rax = t7;

    // 0x140b244a6: or rax, rcx
    rax = t8;

    // 0x140b244a9: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140b244e3: mov rcx, rdi
    rcx = v2932;

    // 0x140b244e6: sub rcx, rax
    rcx = t9;

    // 0x140b244ed: mov r13, rdx
    r13 = v2930;

    // 0x140b244f8: mov r14, rdx
    r14 = v2952;

    // 0x140b24516: mov r8, rsi
    r8 = v2881;

    // 0x140b24534: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140b24543: mov rdx, rsi
    rdx = v3007;

    // 0x140b24549: add rdx, qword ptr [r12 + 0x120]
    rdx = t10;

    // 0x140b24558: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140b24563: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140b2456f: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140b24587: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140b24596: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140b245c3: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140b245d2: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140b245e1: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140b245f7: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140b245ff: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x140b2462c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140b24652: mov r12, rdi
    r12 = v2932;

    // 0x140b24655: mov rdx, rdi
    rdx = v2932;

    // 0x140b24658: sub rdx, rsi
    rdx = t11;

    // 0x140b24676: mov rdi, rax
    rdi = v3287;

    // 0x140b24680: lea rax, [rcx + rdx]
    rax = t12;

    // 0x140b24684: mov rdx, rcx
    rdx = v3330;

    // 0x140b2468e: mov r14, r13
    r14 = v2948;

    // 0x140b246ad: mov rcx, rdx
    rcx = v3353;

    // 0x140b246b0: sub rcx, rsi
    rcx = t13;

    // 0x140b246b3: add rcx, r9
    rcx = t14;

    // 0x140b246b6: sub rcx, rax
    rcx = v3412;

    // 0x140b246cd: add rdx, rsi
    rdx = t15;

    // 0x140b246d0: add rax, rdx
    rax = v3449;

    // 0x140b246dc: lea rcx, [r11 + 0x10c]
    rcx = t16;

    // 0x140b246e3: and rcx, r15
    rcx = t17;

    // 0x140b246e9: mov eax, r10d
    rax = t18;

    // 0x140b246ec: adc eax, 0
    rax = t19;

    // 0x140b246ef: shl rax, 0x25
    rax = t20;

    // 0x140b246f3: or rax, rcx
    rax = t21;

    // 0x140b246f6: mov r9, r12
    r9 = v3294;

    // 0x140b246f9: sub r9, rax
    r9 = t22;

    // 0x140b24706: mov edx, r11d
    rdx = t23;

    // 0x140b24709: and edx, r10d
    rdx = t24;

    // 0x140b2470c: mov edi, edx
    rdi = t24;

    // 0x140b24711: lea edx, [r11 + 0x2b4]
    rdx = t25;

    // 0x140b24718: and edx, r10d
    rdx = t26;

    // 0x140b2471b: mov r12, r11
    r12 = v2792;

    // 0x140b24725: shr r12, 0x17
    r12 = t27;

    // 0x140b24729: mov ecx, r12d
    rcx = t28;

    // 0x140b2472c: and ecx, r10d
    rcx = t29;

    // 0x140b24734: mov r8d, r12d
    r8 = t30;

    // 0x140b24737: adc r8d, 0
    r8 = t31;

    // 0x140b2473b: mov ebx, r8d
    rbx = t31;

    // 0x140b2473e: shl r8, 0x17
    r8 = t32;

    // 0x140b24742: or rdx, r8
    rdx = t33;

    // 0x140b24745: and ebx, r10d
    rbx = t34;

    // 0x140b24748: mov r8, r11
    r8 = v2792;

    // 0x140b2474b: shr r8, 0x2e
    r8 = t35;

    // 0x140b24751: mov r10d, r8d
    r10 = t36;

    // 0x140b24754: adc r10d, 0
    r10 = t37;

    // 0x140b24758: shl r10, 0x2e
    r10 = t38;

    // 0x140b24766: and rdx, rcx
    rdx = t39;

    // 0x140b24769: sub rdx, rax
    rdx = t40;

    // 0x140b2476c: add rdx, r10
    rdx = t41;

    // 0x140b2476f: lea r10, [r9 + rax]
    r10 = v3507;

    // 0x140b24773: sub rdx, r9
    rdx = v3696;

    // 0x140b24780: mov r9, rax
    r9 = v3716;

    // 0x140b2479c: or r9, r11
    r9 = v3729;

    // 0x140b2479f: mov r11, rbx
    r11 = v3736;

    // 0x140b247b3: or r14, r9
    r14 = v3740;

    // 0x140b247bd: mov r11, rax
    r11 = v3716;

    // 0x140b247d0: mov r9, r14
    r9 = v3765;

    // 0x140b247d3: sub r9, rbx
    r9 = v3807;

    // 0x140b247d6: sbb r11, rax
    r11 = v3785;

    // 0x140b247e1: add r9, rbx
    r9 = v3736;

    // 0x140b247ec: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3120;

    // 0x140b247f3: mov ecx, r15d
    rcx = t42;

    // 0x140b247fb: and ecx, eax
    rcx = t43;

    // 0x140b24800: lea r14d, [r15 + 0x68]
    r14 = t44;

    // 0x140b24804: and r14d, eax
    r14 = t45;

    // 0x140b24807: mov rsi, r15
    rsi = v3851;

    // 0x140b2480a: shr rsi, 0x17
    rsi = t46;

    // 0x140b2480e: mov edi, esi
    rdi = t47;

    // 0x140b24817: and edi, eax
    rdi = t48;

    // 0x140b24825: mov eax, esi
    rax = t49;

    // 0x140b24827: adc eax, 0
    rax = t50;

    // 0x140b2482f: mov ebx, eax
    rbx = t50;

    // 0x140b24831: shl rax, 0x17
    rax = t51;

    // 0x140b24835: or r14, rax
    r14 = t52;

    // 0x140b24838: and ebx, r11d
    rbx = t53;

    // 0x140b2483b: mov rax, r15
    rax = v3851;

    // 0x140b2483e: shr rax, 0x2e
    rax = t54;

    // 0x140b2484c: adc eax, 0
    rax = t55;

    // 0x140b24855: shl rax, 0x2e
    rax = t56;

    // 0x140b24863: and r14, r15
    r14 = t57;

    // 0x140b2486d: sub r14, rsi
    r14 = t58;

    // 0x140b24870: add r14, rax
    r14 = t59;

    // 0x140b24885: mov rax, qword ptr [rbp - 0x100]
    rax = v2792;

    // 0x140b2488c: lea edx, [rax + 0x2c4]
    rdx = t60;

    // 0x140b24892: and edx, r11d
    rdx = t61;

    // 0x140b24898: adc r12d, 0
    r12 = t62;

    // 0x140b2489c: mov eax, r12d
    rax = t62;

    // 0x140b2489f: shl r12, 0x17
    r12 = t63;

    // 0x140b248a3: or rdx, r12
    rdx = t64;

    // 0x140b248a6: and eax, r11d
    rax = t65;

    // 0x140b248ac: adc r8d, 0
    r8 = t66;

    // 0x140b248b0: shl r8, 0x2e
    r8 = t67;

    // 0x140b248b4: and rdx, r15
    rdx = t68;

    // 0x140b248b7: or rdx, r8
    rdx = t69;

    // 0x140b248c1: mov rcx, rdx
    rcx = v4173;

    // 0x140b248c4: sub rcx, rsi
    rcx = t70;

    // 0x140b248ea: mov rsi, rcx
    rsi = v4229;

    // 0x140b248fa: mov rdi, rcx
    rdi = v4248;

    // 0x140b24921: mov r9, rsi
    r9 = v4235;

    // 0x140b24934: mov r8, rdx
    r8 = v4227;

    // 0x140b249ab: mov r9, rsi
    r9 = v4491;

    // 0x140b249b5: mov rsi, r8
    rsi = v4525;

    // 0x140b249f8: mov rbx, rdx
    rbx = v4640;

    // 0x140b24a6b: mov rdx, qword ptr [rbp - 0x190]
    rdx = v4235;

    // 0x140b24a9a: mov r9, r10
    r9 = v4889;

    // 0x140b24ae8: mov rdi, rcx
    rdi = v5008;

    // 0x140b24b13: mov r15, qword ptr [rbp - 0x118]
    r15 = v4747;

    // 0x140b24b4f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4212;

    // 0x140b24b78: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3298;

    // 0x140b24b7f: add rbx, rcx
    rbx = t71;

    // 0x140b24b82: mov r8, rcx
    r8 = v5178;

    // 0x140b24b8c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2948;

    // 0x140b24b94: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3120;

    // 0x140b24b9b: lea edi, [rcx + 0x64]
    rdi = t72;

    // 0x140b24ba3: and edi, edx
    rdi = t73;

    // 0x140b24ba8: mov r9, qword ptr [rbp - 0x138]
    r9 = v3886;

    // 0x140b24baf: adc r9d, 0
    r9 = t74;

    // 0x140b24bb3: mov ecx, r9d
    rcx = t74;

    // 0x140b24bb6: shl r9, 0x17
    r9 = t75;

    // 0x140b24bba: or rdi, r9
    rdi = t76;

    // 0x140b24bbd: and ecx, edx
    rcx = t77;

    // 0x140b24bc2: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3972;

    // 0x140b24bc6: adc ecx, 0
    rcx = t78;

    // 0x140b24bc9: shl rcx, 0x2e
    rcx = t79;

    // 0x140b24bcd: mov rdx, rcx
    rdx = v5292;

    // 0x140b24bda: and rdi, rcx
    rdi = t80;

    // 0x140b24bdd: or rdi, rdx
    rdi = t81;

    // 0x140b24bfb: mov rax, r8
    rax = v5196;

    // 0x140b24bfe: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v3222;

    // 0x140b24c05: sub rax, rcx
    rax = t82;

    // 0x140b24c08: add rax, rdi
    rax = t83;

    // 0x140b24c0b: sub rax, rbx
    rax = v5361;

    // 0x140b24c0e: add rcx, rdx
    rcx = t84;

    // 0x140b24c11: add rbx, rcx
    rbx = v5377;

    // 0x140b24c14: mov r9, qword ptr [rbp - 0x90]
    r9 = v3400;

    // 0x140b24c27: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2792;

    // 0x140b24c2e: add rcx, rax
    rcx = t85;

    // 0x140b24c3b: and rcx, rdi
    rcx = t86;

    // 0x140b24c41: mov r8, qword ptr [rbp - 0x60]
    r8 = v2816;

    // 0x140b24c45: adc r8d, 0
    r8 = t87;

    // 0x140b24c49: shl r8, 0x25
    r8 = t88;

    // 0x140b24c4d: or r8, rcx
    r8 = t89;

    // 0x140b24c54: sub r10, r8
    r10 = t90;

    // 0x140b24c62: mov rax, qword ptr [rbp - 0xc0]
    rax = v4173;

    // 0x140b24c69: sub rax, r8
    rax = t91;

    // 0x140b24c6c: sub rax, r10
    rax = v5491;

    // 0x140b24c8e: mov rcx, rdx
    rcx = v5399;

    // 0x140b24cb3: mov rbx, rcx
    rbx = v5543;

    // 0x140b24ce4: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4410;

    // 0x140b24d34: mov r11, qword ptr [rbp - 0x20]
    r11 = v4525;

    // 0x140b24da9: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4762;

    // 0x140b24e01: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4889;

    // 0x140b24e39: mov rax, qword ptr [rbp - 0x30]
    rax = v5008;

    // 0x140b24e56: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4762;

    // 0x140b24eee: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5448;

    // 0x140b24ef2: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5474;

    // 0x140b24ef9: lea rdx, [rdi + rdx]
    rdx = v6501;

    // 0x140b24f00: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6026;

    // 0x140b24f04: mov r8, qword ptr [rbp - 0x78]
    r8 = v6076;

    // 0x140b24f37: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v5543;

    // 0x140b24f42: mov r8, qword ptr [rbp - 0x90]
    r8 = v3400;

    // 0x140b24f4f: mov rax, qword ptr [rbp - 0x120]
    rax = v5507;

    // 0x140b24f59: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5310;

    // 0x140b24f67: sub rcx, r9
    rcx = t92;

    // 0x140b24f71: mov rax, r8
    rax = v6609;

    // 0x140b24f74: mov r11, r8
    r11 = v6609;

    // 0x140b24f80: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2792;

    // 0x140b24f87: add rdx, rcx
    rdx = t93;

    // 0x140b24f94: and rdx, r8
    rdx = t94;

    // 0x140b24f9a: mov r13, qword ptr [rbp - 0x60]
    r13 = v2816;

    // 0x140b24f9e: adc r13d, 0
    r13 = t95;

    // 0x140b24fa2: shl r13, 0x25
    r13 = t96;

    // 0x140b24fa6: or r13, rdx
    r13 = t97;

    // 0x140b24ff0: sub r9, r13
    r9 = t98;

    // 0x140b24fff: mov rax, qword ptr [rbp - 0xc0]
    rax = v4173;

    // 0x140b25006: sub rax, r13
    rax = t99;

    // 0x140b25009: sub rax, r9
    rax = v6832;

    // 0x140b25032: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4295;

    // 0x140b25085: mov r9, qword ptr [rbp - 0x88]
    r9 = v5713;

    // 0x140b250e2: mov r8, qword ptr [rbp - 0x20]
    r8 = v5775;

    // 0x140b25126: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4611;

    // 0x140b25200: mov r12, qword ptr [rbp - 0x40]
    r12 = v6169;

    // 0x140b25223: mov r9, r10
    r9 = v7192;

    // 0x140b2528b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5008;

    // 0x140b25309: mov rdx, qword ptr [rbp - 0x198]
    rdx = v6710;

    // 0x140b25310: mov rsi, qword ptr [rbp - 0x208]
    rsi = v6815;

    // 0x140b25317: add rdx, rsi
    rdx = v7984;

    // 0x140b25328: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7499;

    // 0x140b2534f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2952;

    // 0x140b25361: mov r8, qword ptr [rbp - 0x90]
    r8 = v3400;

    // 0x140b25373: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v6848;

    // 0x140b25384: mov rax, r11
    rax = v8117;

    // 0x140b25387: mov rsi, qword ptr [rbp - 0x298]
    rsi = v3224;

    // 0x140b2538e: sub rax, rsi
    rax = t100;

    // 0x140b25391: mov rcx, qword ptr [rbp - 0x280]
    rcx = v3330;

    // 0x140b25398: add rcx, rax
    rcx = t101;

    // 0x140b2539b: mov r9, qword ptr [rbp - 0x38]
    r9 = v2948;

    // 0x140b253a3: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v3430;

    // 0x140b253aa: add rdx, rsi
    rdx = t102;

    // 0x140b253b2: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2792;

    // 0x140b253b9: lea rcx, [rdi + 0x264]
    rcx = t103;

    // 0x140b253ca: and rcx, r10
    rcx = t104;

    // 0x140b253cd: mov r12, qword ptr [rbp - 0x220]
    r12 = v2798;

    // 0x140b253d7: mov r14, qword ptr [rbp - 0x60]
    r14 = v2816;

    // 0x140b253db: mov edx, r14d
    rdx = t105;

    // 0x140b253de: adc edx, 0
    rdx = t106;

    // 0x140b253e1: shl rdx, 0x25
    rdx = t107;

    // 0x140b253e5: or rdx, rcx
    rdx = t108;

    // 0x140b253e8: mov rcx, r11
    rcx = v8117;

    // 0x140b253eb: sub rcx, rdx
    rcx = t109;

    // 0x140b253f7: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v5178;

    // 0x140b253fe: add rax, rcx
    rax = t110;

    // 0x140b25401: sub rcx, rsi
    rcx = t111;

    // 0x140b25404: add rcx, qword ptr [rbp - 0x168]
    rcx = t112;

    // 0x140b2540f: sub rcx, rax
    rcx = v8261;

    // 0x140b25412: mov rdx, qword ptr [rbp - 0x210]
    rdx = v5330;

    // 0x140b25419: add rdx, rsi
    rdx = t113;

    // 0x140b2541c: add rdx, rax
    rdx = v8283;

    // 0x140b2541f: mov rax, rdx
    rax = v8291;

    // 0x140b25422: mov rdx, r8
    rdx = v8086;

    // 0x140b25432: lea rax, [rdi + 0x274]
    rax = t114;

    // 0x140b25439: and rax, r10
    rax = t115;

    // 0x140b2543f: mov rcx, r14
    rcx = v8182;

    // 0x140b25442: adc ecx, 0
    rcx = t116;

    // 0x140b25445: shl rcx, 0x25
    rcx = t117;

    // 0x140b25449: or rcx, rax
    rcx = t118;

    // 0x140b2544c: mov r8, rcx
    r8 = v8351;

    // 0x140b25454: mov rax, qword ptr [rbp - 0x140]
    rax = v6908;

    // 0x140b2548d: sub r11, r8
    r11 = t119;

    // 0x140b2549b: mov rax, qword ptr [rbp - 0xc0]
    rax = v4173;

    // 0x140b254a2: sub rax, r8
    rax = t120;

    // 0x140b254a5: sub rax, r11
    rax = v8479;

    // 0x140b254e5: mov rax, qword ptr [rbp - 0xe0]
    rax = v7072;

    // 0x140b2553e: mov r15, qword ptr [rbp - 0x20]
    r15 = v7141;

    // 0x140b2557a: mov rcx, r15
    rcx = v8699;

    // 0x140b25616: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7608;

    // 0x140b25667: mov r10, rcx
    r10 = v9086;

    // 0x140b256cd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9001;

    // 0x140b2570b: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3120;

    // 0x140b25712: mov rax, r15
    rax = v9452;

    // 0x140b2571f: and rax, rdx
    rax = t121;

    // 0x140b25722: lea rcx, [r15 + 0x58]
    rcx = t122;

    // 0x140b25726: and rcx, rdx
    rcx = t123;

    // 0x140b25729: shr r15, 0x25
    r15 = t124;

    // 0x140b25730: adc r15d, 0
    r15 = t125;

    // 0x140b25734: mov rax, qword ptr [rbp - 0x60]
    rax = v8358;

    // 0x140b25738: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8462;

    // 0x140b2573f: add rax, rdx
    rax = v9498;

    // 0x140b25742: shl r15, 0x25
    r15 = t126;

    // 0x140b25746: or r15, rcx
    r15 = t127;

    // 0x140b25753: mov r8, qword ptr [rbp - 0x1f0]
    r8 = v3026;

    // 0x140b25772: mov r11, rsi
    r11 = v9555;

    // 0x140b25775: sub r11, r15
    r11 = t128;

    // 0x140b25778: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2948;

    // 0x140b25787: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3007;

    // 0x140b257a6: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2881;

    // 0x140b257d5: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8495;

    // 0x140b257f4: mov rcx, r13
    rcx = v9704;

    // 0x140b25820: mov rsi, r8
    rsi = v9745;

    // 0x140b25823: xor rsi, rdx
    rsi = v9747;

    // 0x140b2582a: mov rcx, rsi
    rcx = v9758;

    // 0x140b25831: mov rdi, rsi
    rdi = v9758;

    // 0x140b25838: shr rdi, cl
    rdi = v9773;

    // 0x140b2583e: mov r14, rdi
    r14 = v9787;

    // 0x140b2584b: mov rdi, r8
    rdi = v9745;

    // 0x140b2584e: xor rdi, rsi
    rdi = v9796;

    // 0x140b25855: mov rcx, rdi
    rcx = v9807;

    // 0x140b2585c: mov r9, rdi
    r9 = v9807;

    // 0x140b25899: mov rsi, r8
    rsi = v9745;

    // 0x140b258a3: xor rsi, rdx
    rsi = v9886;

    // 0x140b258aa: mov rcx, rsi
    rcx = v9908;

    // 0x140b258b1: mov rdi, rsi
    rdi = v9908;

    // 0x140b258c2: mov rax, r14
    rax = v9836;

    // 0x140b258e1: mov r14, rdx
    r14 = v9985;

    // 0x140b258f5: xor r8, rdx
    r8 = v10000;

    // 0x140b258fc: mov rcx, r8
    rcx = v10009;

    // 0x140b25903: mov rdi, r8
    rdi = v10009;

    // 0x140b25942: mov rcx, qword ptr [rbp - 0x188]
    rcx = v9536;

    // 0x140b25949: mov rax, qword ptr [rbp - 0x130]
    rax = v9602;

    // 0x140b25972: mov rbx, r14
    rbx = v10049;

    // 0x140b25977: imul r10, rbx
    r10 = v9737;

    // 0x140b2597e: mov r12, qword ptr [rbp - 0x38]
    r12 = v2948;

    // 0x140b25986: mov rax, qword ptr [rbp - 0x280]
    rax = v3330;

    // 0x140b2598d: mov r9, qword ptr [rbp - 0x50]
    r9 = v9573;

    // 0x140b25994: sub rax, rcx
    rax = v10180;

    // 0x140b25997: mov r15, qword ptr [rbp - 0x90]
    r15 = v3400;

    // 0x140b259a2: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v3430;

    // 0x140b259a9: mov r11, qword ptr [rbp - 0x1f0]
    r11 = v3026;

    // 0x140b259ba: add rcx, rdx
    rcx = v10206;

    // 0x140b259bd: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3120;

    // 0x140b259c4: sub rdx, rdi
    rdx = v10233;

    // 0x140b259cb: add rdx, rdi
    rdx = v10080;

    // 0x140b259dc: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2881;

    // 0x140b259f3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9708;

    // 0x140b259fa: imul rdx, rbx
    rdx = v10289;

    // 0x140b259fe: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2900;

    // 0x140b25a05: or rsi, r15
    rsi = v10301;

    // 0x140b25a0e: imul rcx, rsi
    rcx = v10318;

    // 0x140b25a40: mov rdx, rdi
    rdx = v10356;

    // 0x140b25a4d: mov rax, rdi
    rax = v10356;

    // 0x140b25a50: mov r11, rdi
    r11 = v10356;

    // 0x140b25a63: or rdi, rcx
    rdi = v10380;

    // 0x140b25a66: mov rcx, r13
    rcx = v9704;

    // 0x140b25a79: mov r9, r8
    r9 = v10442;

    // 0x140b25a7c: mov r10, qword ptr [rbp - 0x250]
    r10 = v3133;

    // 0x140b25a89: imul rcx, rbx
    rcx = v10432;

    // 0x140b25a9b: mov rcx, r14
    rcx = v10486;

    // 0x140b25aa4: sub r8, r9
    r8 = v10498;

    // 0x140b25aaa: add rsi, r9
    rsi = v10514;

    // 0x140b25aad: mov r9, r15
    r9 = v10196;

    // 0x140b25ab4: add rsi, r8
    rsi = v10522;

    // 0x140b25acc: mov r8, r11
    r8 = v10389;

    // 0x140b25af0: or rdx, rsi
    rdx = v10576;

    // 0x140b25af3: mov rsi, r13
    rsi = v9704;

    // 0x140b25af9: mov rdi, r14
    rdi = v10486;

    // 0x140b25aff: mov r14, rbx
    r14 = v10151;

    // 0x140b25b02: imul rsi, rbx
    rsi = v10617;

    // 0x140b25b0d: mov rdx, qword ptr [rbp - 0x218]
    rdx = v6636;

    // 0x140b25b14: sub rdx, rsi
    rdx = v10653;

    // 0x140b25b17: add rsi, rdi
    rsi = v10625;

    // 0x140b25b32: lea rdx, [rsi + r11]
    rdx = v10574;

    // 0x140b25b36: mov rbx, rsi
    rbx = v10675;

    // 0x140b25b55: lea rdi, [rdx + r8]
    rdi = v10724;

    // 0x140b25b62: lea rdi, [r8 + rdx]
    rdi = v10724;

    // 0x140b25b82: or r8, rdi
    r8 = v10761;

    // 0x140b25b85: mov rax, r13
    rax = v9704;

    // 0x140b25b98: mov rsi, rdx
    rsi = v10827;

    // 0x140b25ba5: imul rax, r14
    rax = v10817;

    // 0x140b25bb3: sub rdx, rsi
    rdx = v10876;

    // 0x140b25bb9: add r15, rsi
    r15 = v10896;

    // 0x140b25bc0: mov r12, r9
    r12 = v10530;

    // 0x140b25bc3: add r15, rdx
    r15 = v10904;

    // 0x140b25bcd: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2792;

    // 0x140b25bd4: mov rdx, rcx
    rdx = v10937;

    // 0x140b25bd7: and rdx, r11
    rdx = t129;

    // 0x140b25be1: lea rax, [rcx + 0x15c]
    rax = t130;

    // 0x140b25be8: and rax, r11
    rax = t131;

    // 0x140b25beb: mov rsi, rcx
    rsi = v10937;

    // 0x140b25bee: shr rsi, 0x24
    rsi = t132;

    // 0x140b25bfc: mov ecx, esi
    rcx = t133;

    // 0x140b25bfe: adc ecx, 0
    rcx = t134;

    // 0x140b25c01: shl rcx, 0x24
    rcx = t135;

    // 0x140b25c05: or rcx, rax
    rcx = t136;

    // 0x140b25c08: sub r13, rcx
    r13 = t137;

    // 0x140b25c12: sub rcx, r10
    rcx = t138;

    // 0x140b25c15: imul r13, r14
    r13 = v11022;

    // 0x140b25c19: add r13, rcx
    r13 = t139;

    // 0x140b25c2b: mov rdx, rax
    rdx = v11054;

    // 0x140b25c60: mov r14, qword ptr [rbp - 0x148]
    r14 = v8634;

    // 0x140b25c7e: mov r8, rdx
    r8 = v11073;

    // 0x140b25c9e: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4193;

    // 0x140b25ca5: sub rdx, r13
    rdx = v11233;

    // 0x140b25ca8: add r13, r10
    r13 = v11030;

    // 0x140b25d0e: mov r13, qword ptr [rbp - 0x20]
    r13 = v8849;

    // 0x140b25d61: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v9022;

    // 0x140b25e20: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9329;

    // 0x140b25e45: mov r12, qword ptr [rbp - 0xc0]
    r12 = v10675;

    // 0x140b25e5c: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2881;

    // 0x140b25e66: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9708;

    // 0x140b25e97: imul rcx, qword ptr [rbp - 0x60]
    rcx = v11954;

    // 0x140b25e9f: mov r8, qword ptr [rbp - 0x38]
    r8 = v2948;

    // 0x140b25ea7: mov rax, qword ptr [rbp - 0x50]
    rax = v9573;

    // 0x140b25eae: sub rax, rdx
    rax = v12009;

    // 0x140b25eb1: mov rcx, rax
    rcx = v12017;

    // 0x140b25ec1: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v3026;

    // 0x140b25ecb: add r15, rdx
    r15 = v12039;

    // 0x140b25ece: mov r11, qword ptr [rbp - 0x90]
    r11 = v3400;

    // 0x140b25ed9: add r15, rax
    r15 = v12047;

    // 0x140b25f1e: add rcx, rdx
    rcx = v12115;

    // 0x140b25f32: mov r14, rdi
    r14 = v11933;

    // 0x140b25f35: mov rdx, rsi
    rdx = v12037;

    // 0x140b25f4f: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3120;

    // 0x140b25f56: mov rsi, r8
    rsi = v12179;

    // 0x140b25f59: xor rsi, rax
    rsi = t140;

    // 0x140b25f5c: imul rsi, rax
    rsi = t141;

    // 0x140b25f60: mov rcx, rsi
    rcx = v12190;

    // 0x140b25f63: shr rcx, 0x3c
    rcx = t142;

    // 0x140b25f67: mov rdi, rsi
    rdi = v12190;

    // 0x140b25f6a: shr rdi, 0x20
    rdi = t143;

    // 0x140b25f6e: shr rdi, cl
    rdi = t144;

    // 0x140b25f7e: mov r9, rcx
    r9 = v12221;

    // 0x140b25f81: xor rdi, rsi
    rdi = t145;

    // 0x140b25f84: imul rdi, rax
    rdi = t146;

    // 0x140b25f88: mov r10, rdi
    r10 = v12238;

    // 0x140b25f95: mov rsi, r8
    rsi = v12179;

    // 0x140b25f98: mov rbx, r8
    rbx = v12179;

    // 0x140b25f9b: xor rsi, rdx
    rsi = t147;

    // 0x140b25f9e: imul rsi, rdx
    rsi = t148;

    // 0x140b25fa2: mov rcx, rsi
    rcx = v12257;

    // 0x140b25fa5: shr rcx, 0x3c
    rcx = t149;

    // 0x140b25fa9: mov rax, rsi
    rax = v12257;

    // 0x140b25fac: shr rax, 0x20
    rax = t150;

    // 0x140b25fb0: shr rax, cl
    rax = t151;

    // 0x140b25fb3: xor rax, rsi
    rax = t152;

    // 0x140b25fc0: xor r8, rdi
    r8 = t153;

    // 0x140b25fc3: imul r8, rdi
    r8 = t154;

    // 0x140b25fc7: mov rcx, r8
    rcx = v12302;

    // 0x140b25fca: shr rcx, 0x3c
    rcx = t155;

    // 0x140b25fce: mov rsi, r8
    rsi = v12302;

    // 0x140b25fd1: shr rsi, 0x20
    rsi = t156;

    // 0x140b25fd5: shr rsi, cl
    rsi = t157;

    // 0x140b25fd8: imul rax, rdx
    rax = t158;

    // 0x140b25fdc: xor rsi, r8
    rsi = t159;

    // 0x140b25fdf: imul rsi, rdi
    rsi = t160;

    // 0x140b25fe3: xor rsi, rax
    rsi = t161;

    // 0x140b25ff0: mov rdi, rbx
    rdi = v12248;

    // 0x140b25ff3: xor rdi, rdx
    rdi = t162;

    // 0x140b25ff6: imul rdi, rdx
    rdi = t163;

    // 0x140b25ffa: mov rcx, rdi
    rcx = v12364;

    // 0x140b25ffd: shr rcx, 0x3c
    rcx = t164;

    // 0x140b26001: mov r8, rdi
    r8 = v12364;

    // 0x140b26004: shr r8, 0x20
    r8 = t165;

    // 0x140b26008: shr r8, cl
    r8 = t166;

    // 0x140b26015: xor rcx, rsi
    rcx = t167;

    // 0x140b26018: xor r8, rdi
    r8 = t168;

    // 0x140b2601b: imul r8, rdx
    r8 = t169;

    // 0x140b2601f: xor r8, rax
    r8 = t170;

    // 0x140b2602c: xor rdi, r8
    rdi = t171;

    // 0x140b2603e: xor r10, rax
    r10 = t172;

    // 0x140b26052: add rdx, r10
    rdx = t173;

    // 0x140b26057: or rdi, rcx
    rdi = t174;

    // 0x140b2605a: sete sil
    rsi = t175;

    // 0x140b26068: mov r8, rbx
    r8 = v12248;

    // 0x140b2606b: xor r8, rdi
    r8 = t176;

    // 0x140b2606e: imul r8, rdi
    r8 = t177;

    // 0x140b26072: mov rcx, r8
    rcx = v12511;

    // 0x140b26075: shr rcx, 0x3c
    rcx = t178;

    // 0x140b26079: mov r10, r8
    r10 = v12511;

    // 0x140b2607c: shr r10, 0x20
    r10 = t179;

    // 0x140b26080: shr r10, cl
    r10 = t180;

    // 0x140b26083: xor r10, r8
    r10 = t181;

    // 0x140b26086: imul r10, rdi
    r10 = t182;

    // 0x140b2608a: xor r10, rax
    r10 = t183;

    // 0x140b2609f: sete al
    rax = t184;

    // 0x140b260a2: and eax, esi
    rax = t185;

    // 0x140b260a4: mov rdi, rax
    rdi = v12573;

    // 0x140b260b5: mov r8, qword ptr [rbp - 0x110]
    r8 = v9745;

    // 0x140b260bc: xor r8, rax
    r8 = v12593;

    // 0x140b260c3: mov rcx, r8
    rcx = v12604;

    // 0x140b260ca: mov rsi, r8
    rsi = v12604;

    // 0x140b260e9: imul rdx, rdi
    rdx = t186;

    // 0x140b260ed: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2948;

    // 0x140b26100: sub rax, rdx
    rax = t187;

    // 0x140b2610e: add rax, rdx
    rax = v12662;

    // 0x140b26111: mov rcx, rsi
    rcx = v12644;

    // 0x140b26114: sub rcx, rax
    rcx = t188;

    // 0x140b26121: add rdi, rcx
    rdi = t189;

    // 0x140b2612e: mov r9, qword ptr [rbp - 0x48]
    r9 = v10389;

    // 0x140b26132: mov r8, r9
    r8 = v12734;

    // 0x140b26135: xor r8, rsi
    r8 = v12732;

    // 0x140b2613c: mov rcx, r8
    rcx = v12745;

    // 0x140b26143: mov rdx, r8
    rdx = v12745;

    // 0x140b2615a: mov r10, r9
    r10 = v12734;

    // 0x140b2615d: xor r10, r14
    r10 = v12781;

    // 0x140b26164: mov rcx, r10
    rcx = v12792;

    // 0x140b2616b: mov r11, r10
    r11 = v12792;

    // 0x140b26180: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10635;

    // 0x140b2618a: mov r14, rbx
    r14 = v12666;

    // 0x140b261ad: mov r10, qword ptr [rbp - 0x130]
    r10 = v10918;

    // 0x140b261cd: mov r10, r9
    r10 = v12734;

    // 0x140b261d0: xor r10, rbx
    r10 = v12905;

    // 0x140b261d7: mov rcx, r10
    rcx = v12916;

    // 0x140b261de: mov r11, r10
    r11 = v12916;

    // 0x140b261e5: shr r11, cl
    r11 = v12931;

    // 0x140b261e8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v11243;

    // 0x140b261ef: mov r8, qword ptr [rbp - 0x170]
    r8 = v11262;

    // 0x140b26220: mov r10, r9
    r10 = v12734;

    // 0x140b26223: xor r10, r8
    r10 = v12993;

    // 0x140b2622a: mov rcx, r10
    rcx = v13004;

    // 0x140b26231: mov r11, r10
    r11 = v13004;

    // 0x140b26266: xor r9, r8
    r9 = v13077;

    // 0x140b2626d: mov rcx, r9
    rcx = v13086;

    // 0x140b26274: mov r11, r9
    r11 = v13086;

    // 0x140b26299: add rdi, rax
    rdi = v12704;

    // 0x140b2629c: mov rax, r11
    rax = v13151;

    // 0x140b2629f: sub rax, rdi
    rax = t190;

    // 0x140b262ac: add rsi, rax
    rsi = t191;

    // 0x140b262bd: sub r8, rdi
    r8 = t192;

    // 0x140b262c0: sub r8, rsi
    r8 = v13203;

    // 0x140b262cd: mov rax, r12
    rax = v11913;

    // 0x140b262d0: xor rax, rdx
    rax = v13219;

    // 0x140b262d7: mov rcx, rax
    rcx = v13230;

    // 0x140b262de: mov r10, rax
    r10 = v13230;

    // 0x140b262f5: mov rbx, r12
    rbx = v11913;

    // 0x140b262f8: mov r13, r12
    r13 = v11913;

    // 0x140b262fb: xor rbx, r11
    rbx = v13266;

    // 0x140b26302: mov rcx, rbx
    rcx = v13279;

    // 0x140b26309: mov rax, rbx
    rax = v13279;

    // 0x140b2631e: mov r12, qword ptr [rbp - 0x90]
    r12 = v3400;

    // 0x140b2635e: mov r11, r13
    r11 = v13270;

    // 0x140b26361: xor r11, r10
    r11 = v13386;

    // 0x140b26368: mov rcx, r11
    rcx = v13397;

    // 0x140b2636f: mov r14, r11
    r14 = v13397;

    // 0x140b26383: mov rdx, qword ptr [rbp - 0x28]
    rdx = v12127;

    // 0x140b263b7: mov r11, r13
    r11 = v13270;

    // 0x140b263ba: xor r11, r10
    r11 = v13492;

    // 0x140b263c1: mov rcx, r11
    rcx = v13503;

    // 0x140b263c8: mov r14, r11
    r14 = v13503;

    // 0x140b263fc: mov rdx, rcx
    rdx = v13573;

    // 0x140b26409: mov r14, r13
    r14 = v13270;

    // 0x140b2640c: xor r14, r11
    r14 = v13582;

    // 0x140b26413: mov rcx, r14
    rcx = v13593;

    // 0x140b2641a: mov r15, r14
    r15 = v13593;

    // 0x140b26427: mov rbx, rdx
    rbx = v13622;

    // 0x140b26442: mov rax, r15
    rax = v13653;

    // 0x140b26445: sub rax, rdi
    rax = t193;

    // 0x140b26448: sub rax, rsi
    rax = v13673;

    // 0x140b2644b: sub rax, r8
    rax = v13681;

    // 0x140b26458: add r9, rax
    r9 = t194;

    // 0x140b2645b: mov rax, qword ptr [rbp - 0x228]
    rax = v4073;

    // 0x140b26478: mov r14, rax
    r14 = v13711;

    // 0x140b2647b: xor r14, rdx
    r14 = v13713;

    // 0x140b26482: mov rcx, r14
    rcx = v13724;

    // 0x140b26489: mov r13, r14
    r13 = v13724;

    // 0x140b264a0: mov r11, rax
    r11 = v13711;

    // 0x140b264a3: xor r11, r14
    r11 = v13760;

    // 0x140b264aa: mov rcx, r11
    rcx = v13771;

    // 0x140b264b1: mov r15, r11
    r15 = v13771;

    // 0x140b264ed: mov r11, rax
    r11 = v13711;

    // 0x140b264f0: xor r11, rdx
    r11 = v13842;

    // 0x140b264f7: mov rcx, r11
    rcx = v13853;

    // 0x140b264fe: mov r14, r11
    r14 = v13853;

    // 0x140b26535: mov r11, rax
    r11 = v13711;

    // 0x140b26538: xor r11, r14
    r11 = v13930;

    // 0x140b2653f: mov rcx, r11
    rcx = v13941;

    // 0x140b26546: mov r15, r11
    r15 = v13941;

    // 0x140b26572: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12441;

    // 0x140b26593: xor rax, rdx
    rax = v14047;

    // 0x140b2659a: mov rcx, rax
    rcx = v14056;

    // 0x140b265a1: mov r15, rax
    r15 = v14056;

    // 0x140b265bc: mov rax, r15
    rax = v14096;

    // 0x140b265bf: sub rax, rdi
    rax = t195;

    // 0x140b265c2: sub rax, rsi
    rax = v14116;

    // 0x140b265c5: sub rax, r8
    rax = v14124;

    // 0x140b265c8: sub rax, r9
    rax = v14132;

    // 0x140b265d5: add rcx, rax
    rcx = t196;

    // 0x140b265d8: add rdi, qword ptr [rbp - 0x2b8]
    rdi = t197;

    // 0x140b265df: add rdi, rsi
    rdi = v14158;

    // 0x140b265e2: add rdi, r8
    rdi = v14166;

    // 0x140b265e5: add rdi, r9
    rdi = v14174;

    // 0x140b265f2: add rax, rdi
    rax = t198;

    // 0x140b26603: add rax, rcx
    rax = v14192;

    // 0x140b26617: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2881;

    // 0x140b26634: mov rax, qword ptr [rbp - 0xb0]
    rax = v10546;

    // 0x140b2663e: mov r12, qword ptr [rbp - 0x2a0]
    r12 = v3198;

    // 0x140b26645: xor r8, r12
    r8 = t199;

    // 0x140b26648: mov rcx, r8
    rcx = v14290;

    // 0x140b2664b: sub rcx, rax
    rcx = v14297;

    // 0x140b26653: add rcx, rax
    rcx = v14281;

    // 0x140b26656: mov rbx, qword ptr [rbp - 0x258]
    rbx = v3081;

    // 0x140b2665d: sub rbx, rcx
    rbx = v14319;

    // 0x140b26660: mov r13, qword ptr [rbp - 0x50]
    r13 = v13122;

    // 0x140b26664: mov r10, r13
    r10 = v14329;

    // 0x140b26667: or r10, qword ptr [rbp - 0x60]
    r10 = v12838;

    // 0x140b26676: add rcx, r10
    rcx = v14351;

    // 0x140b26679: mov r14, qword ptr [rbp - 0xe0]
    r14 = v13622;

    // 0x140b26680: mov r11, r14
    r11 = v14363;

    // 0x140b26683: or r11, qword ptr [rbp - 0x20]
    r11 = v13334;

    // 0x140b266bd: mov rax, rdx
    rax = v14439;

    // 0x140b266c0: mov rsi, rdx
    rsi = v14439;

    // 0x140b266da: or rdx, rax
    rdx = v14462;

    // 0x140b26704: or rdx, rax
    rdx = v14530;

    // 0x140b26715: mov rdx, rbx
    rdx = v14321;

    // 0x140b26718: sub rdx, r10
    rdx = v14559;

    // 0x140b2671b: sub rax, rcx
    rax = v14555;

    // 0x140b26722: add rcx, rax
    rcx = v14577;

    // 0x140b26725: sub rdx, rax
    rdx = v14561;

    // 0x140b26728: mov rbx, qword ptr [rbp - 0x30]
    rbx = v14202;

    // 0x140b26730: add rdx, rcx
    rdx = v14581;

    // 0x140b26744: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2881;

    // 0x140b2675b: mov rax, qword ptr [rbp - 0x100]
    rax = v2792;

    // 0x140b26762: add rax, 8
    rax = t200;

    // 0x140b26770: and rax, rdx
    rax = t201;

    // 0x140b26773: xor rcx, r12
    rcx = t202;

    // 0x140b2677d: mov rdx, qword ptr [rbp - 0x158]
    rdx = v10970;

    // 0x140b26784: adc edx, 0
    rdx = t203;

    // 0x140b26787: shl rdx, 0x24
    rdx = t204;

    // 0x140b2678b: or rdx, rax
    rdx = t205;

    // 0x140b2678e: sub rdx, rcx
    rdx = t206;

    // 0x140b26791: mov r11, qword ptr [rbp - 0x40]
    r11 = v12687;

    // 0x140b26799: mov rax, qword ptr [rbp - 0x260]
    rax = v3094;

    // 0x140b267a0: sub rax, rcx
    rax = t207;

    // 0x140b267a3: sub rax, rdx
    rax = v14718;

    // 0x140b267a6: add rdx, rcx
    rdx = v14662;

    // 0x140b267a9: mov r9, rdx
    r9 = v14734;

    // 0x140b267ac: or r14, r13
    r14 = v14329;

    // 0x140b267af: mov rdx, r14
    rdx = v14744;

    // 0x140b267b2: mov r12, r14
    r12 = v14744;

    // 0x140b267bc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13334;

    // 0x140b267c0: or rdx, rdi
    rdx = v14766;

    // 0x140b267ca: mov r14, rbx
    r14 = v14597;

    // 0x140b267cd: mov rsi, qword ptr [rbp - 0x60]
    rsi = v12838;

    // 0x140b267d1: or r14, rsi
    r14 = v14788;

    // 0x140b267db: or r14, rdx
    r14 = v14768;

    // 0x140b267e2: add rax, r9
    rax = v14742;

    // 0x140b267ec: sub r8, rcx
    r8 = t208;

    // 0x140b267f3: mov rdx, qword ptr [rbp - 0x268]
    rdx = v3107;

    // 0x140b267fa: sub rdx, rcx
    rdx = t209;

    // 0x140b267fd: sub rdx, r8
    rdx = v14852;

    // 0x140b2680b: add rdx, r8
    rdx = v14846;

    // 0x140b2680e: add rdx, rcx
    rdx = v14662;

    // 0x140b2681b: mov r9, r10
    r9 = v14624;

    // 0x140b26826: or rax, qword ptr [rbp - 0x128]
    rax = v2900;

    // 0x140b2682d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3120;

    // 0x140b26834: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10389;

    // 0x140b26838: sub rcx, rdx
    rcx = v14932;

    // 0x140b2683b: or rax, rdi
    rax = v14925;

    // 0x140b2683e: or rax, r12
    rax = v14944;

    // 0x140b26848: or rax, rsi
    rax = v14951;

    // 0x140b2684b: imul rax, rcx
    rax = v14936;

    // 0x140b2684f: mov rcx, rdx
    rcx = v14934;

    // 0x140b26852: mov rdx, qword ptr [rbp - 0x28]
    rdx = v14023;

    // 0x140b26856: sub rdx, rcx
    rdx = v14982;

    // 0x140b26859: add rcx, rax
    rcx = v14976;

    // 0x140b2685c: sub rdx, rax
    rdx = t210;

    // 0x140b26863: add rdx, rcx
    rdx = v14992;

    // 0x140b2686a: mov rcx, qword ptr [rbp - 0x238]
    rcx = v3159;

    // 0x140b26882: mov rdi, qword ptr [rbp - 0x240]
    rdi = v3146;

    // 0x140b2689c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3400;

    // 0x140b268b3: mov r10, rax
    r10 = v15093;

    // 0x140b268ce: mov r8, qword ptr [rbp - 0x88]
    r8 = v13917;

    // 0x140b268e2: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2948;

    // 0x140b268f0: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9985;

    // 0x140b26917: or rcx, rax
    rcx = v15196;

    // 0x140b2691a: or rcx, r8
    rcx = v15133;

    // 0x140b2691d: or rcx, r10
    rcx = v15100;

    // 0x140b26920: mov rax, rcx
    rax = v15246;

    // 0x140b2692a: add rdx, rdi
    rdx = v15260;

    // 0x140b2692d: add rax, qword ptr [rbp - 0x78]
    rax = v9648;

    // 0x140b26946: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v10546;

    // 0x140b2694d: mov rax, rdi
    rax = v15310;

    // 0x140b26961: mov r9, rdi
    r9 = v15310;

    // 0x140b2696e: and rsi, r8
    rsi = v15336;

    // 0x140b2698a: or rdi, r8
    rdi = v15370;

    // 0x140b2698d: mov rax, r9
    rax = v15334;

    // 0x140b26990: sub rax, rdi
    rax = v15415;

    // 0x140b26997: mov rdx, qword ptr [rbp - 0x270]
    rdx = v3172;

    // 0x140b2699e: sub rdx, rdi
    rdx = v15429;

    // 0x140b269a1: sub rdx, rax
    rdx = v15431;

    // 0x140b269a8: add rdx, rax
    rdx = v15425;

    // 0x140b269ab: add rdx, rdi
    rdx = v15408;

    // 0x140b269b5: mov rax, qword ptr [rbp - 0xc0]
    rax = v10675;

    // 0x140b269bc: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v10080;

    // 0x140b269c3: sub rax, rcx
    rax = v15478;

    // 0x140b269ca: add rax, rcx
    rax = v15480;

    // 0x140b269cd: mov r9, rax
    r9 = v15494;

    // 0x140b269d5: mov rdx, qword ptr [rbp - 0x190]
    rdx = v4235;

    // 0x140b269f3: mov rax, qword ptr [rbp - 0xf8]
    rax = v4295;

    // 0x140b26a19: mov r8, qword ptr [rbp - 0xf0]
    r8 = v6889;

    // 0x140b26a23: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6908;

    // 0x140b26b18: mov rax, rsi
    rax = v15997;

    // 0x140b26b22: mov r8, rax
    r8 = v16044;

    // 0x140b26b25: mov rax, qword ptr [rbp - 0x200]
    rax = v3185;

    // 0x140b26b2c: sub rax, r9
    rax = v16054;

    // 0x140b26b36: mov rcx, qword ptr [rbp - 0x170]
    rcx = v14333;

    // 0x140b26b48: add r9, rcx
    r9 = v16077;

    // 0x140b26b57: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v5543;

    // 0x140b26be0: mov r13, qword ptr [rbp - 0x190]
    r13 = v4235;

    // 0x140b26c1e: mov r8, qword ptr [rbp - 0x2c0]
    r8 = v6956;

    // 0x140b26c57: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v15547;

    // 0x140b26ccf: mov r8, qword ptr [rbp - 0xf0]
    r8 = v15687;

    // 0x140b26cea: mov r11, r8
    r11 = v16717;

    // 0x140b26dbf: mov r14, qword ptr [rbp - 0x248]
    r14 = v16452;

    // 0x140b26e23: mov rdi, r14
    rdi = v17043;

    // 0x140b26e2b: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v16850;

    // 0x140b26eb8: mov rdi, qword ptr [rbp - 0x138]
    rdi = v17188;

    // 0x140b26efb: mov r15, qword ptr [rbp - 0x70]
    r15 = v17160;

    // 0x140b26f5b: mov rdi, r15
    rdi = v17531;

    // 0x140b26f62: mov r10, qword ptr [rbp - 0x138]
    r10 = v17188;

    // 0x140b26fda: mov r13, qword ptr [rbp - 0x140]
    r13 = v16348;

    // 0x140b27002: mov r12, qword ptr [rbp - 0xd8]
    r12 = v14439;

    // 0x140b27019: or r13, rdx
    r13 = v17990;

    // 0x140b27077: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v14511;

    // 0x140b27086: mov rcx, qword ptr [rbp - 0x278]
    rcx = v2673;

    // 0x140b2708d: mov r8, qword ptr [rbp - 0xe8]
    r8 = v14224;

    // 0x140b27097: mov r8, qword ptr [rbp - 0x258]
    r8 = v14603;

    // 0x140b270a2: mov r8, qword ptr [rbp - 0x260]
    r8 = v14819;

    // 0x140b270ad: mov r8, qword ptr [rbp - 0x268]
    r8 = v14891;

    // 0x140b270b8: mov r8, qword ptr [rbp - 0x28]
    r8 = v15012;

    // 0x140b270c3: mov r8, qword ptr [rbp - 0x238]
    r8 = v15272;

    // 0x140b270d1: mov r8, qword ptr [rbp - 0x160]
    r8 = v15291;

    // 0x140b270df: mov r8, qword ptr [rbp - 0x270]
    r8 = v15459;

    // 0x140b270ed: mov r8, rcx
    r8 = v18203;

    // 0x140b2711d: mov rcx, r13
    rcx = v17997;

    // 0x140b27127: or rcx, r10
    rcx = v18386;

    // 0x140b27138: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v16092;

    // 0x140b2713f: sub rax, rdx
    rax = v18402;

    // 0x140b2714a: mov rcx, qword ptr [rbp - 0x200]
    rcx = v16056;

    // 0x140b27151: sub rcx, qword ptr [rbp - 0x170]
    rcx = v18420;

    // 0x140b27158: add rdx, rax
    rdx = v18416;

    // 0x140b2715b: sub rcx, rax
    rcx = v18422;

    // 0x140b2715e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v14202;

    // 0x140b27166: add rcx, rdx
    rcx = v18430;

    // 0x140b27181: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v3198;

    // 0x140b27188: sub rdx, rax
    rdx = t211;

    // 0x140b27195: add rcx, rdx
    rcx = t212;

    // 0x140b27198: mov r10, qword ptr [rbp - 0x40]
    r10 = v12687;

    // 0x140b2719c: mov rsi, r10
    rsi = v18500;

    // 0x140b2719f: or rsi, qword ptr [rbp - 0x20]
    rsi = v13334;

    // 0x140b271a3: or rsi, qword ptr [rbp - 0x60]
    rsi = v12838;

    // 0x140b271a7: or rsi, rdi
    rsi = v18446;

    // 0x140b271aa: or rsi, qword ptr [rbp - 0x1a0]
    rsi = v14744;

    // 0x140b271c2: add r9, rcx
    r9 = v18534;

    // 0x140b271c5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v14951;

    // 0x140b271cc: or rcx, qword ptr [rbp - 0x150]
    rcx = v18554;

    // 0x140b271d3: mov rax, qword ptr [rbp - 0x2a8]
    rax = v3222;

    // 0x140b271da: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10546;

    // 0x140b271e1: sub rax, rdx
    rax = v18563;

    // 0x140b271e4: imul rcx, rax
    rcx = v18567;

    // 0x140b271e8: add rcx, rdx
    rcx = v18575;

    // 0x140b271f2: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12573;

    // 0x140b271f6: or rsi, rdi
    rsi = v18598;

    // 0x140b271f9: imul rsi, qword ptr [rbp - 0x2d8]
    rsi = t213;

    // 0x140b27201: add rsi, qword ptr [rbp - 0x188]
    rsi = t214;

    // 0x140b27208: mov rcx, qword ptr [rbp - 0x2b0]
    rcx = v3287;

    // 0x140b2720f: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3026;

    // 0x140b27219: mov rax, qword ptr [rbp - 0x298]
    rax = v3224;

    // 0x140b27220: sub rax, rcx
    rax = t215;

    // 0x140b2722d: add rax, rcx
    rax = t216;

    // 0x140b27230: mov rcx, qword ptr [rbp - 0x280]
    rcx = v3330;

    // 0x140b2723a: mov r8, rax
    r8 = v18643;

    // 0x140b2723d: imul r8, rdi
    r8 = t217;

    // 0x140b27241: sub rcx, r8
    rcx = t218;

    // 0x140b27244: sub rax, r8
    rax = t219;

    // 0x140b27247: add r8, qword ptr [rbp - 0x1f8]
    r8 = t220;

    // 0x140b2724e: add rcx, qword ptr [rbp - 0x130]
    rcx = v18667;

    // 0x140b27259: sub rax, rcx
    rax = v18675;

    // 0x140b2725c: add r8, rcx
    r8 = v18683;

    // 0x140b27267: add r8, rax
    r8 = v18711;

    // 0x140b27274: mov rdx, qword ptr [rbp - 0x288]
    rdx = v3250;

    // 0x140b2727b: sub rdx, r15
    rdx = v18735;

    // 0x140b2728a: mov rcx, qword ptr [rbp - 0x290]
    rcx = v3237;

    // 0x140b27291: sbb rcx, r14
    rcx = v18758;

    // 0x140b2729b: mov rax, qword ptr [rbp - 0xb8]
    rax = v15214;

    // 0x140b272a2: mov r10, rax
    r10 = v18779;

    // 0x140b272ac: mov r12, rax
    r12 = v18787;

    // 0x140b272af: mov r11, rdx
    r11 = v18788;

    // 0x140b272b2: or r11, r10
    r11 = v18783;

    // 0x140b272b5: mov r10, rax
    r10 = v18787;

    // 0x140b272b8: add r10, r15
    r10 = v18733;

    // 0x140b272bb: mov rbx, r11
    rbx = v18796;

    // 0x140b272c1: mov rax, qword ptr [rbp - 0x278]
    rax = v2673;

    // 0x140b272cf: mov rdi, qword ptr [rbp - 0x240]
    rdi = v15093;

    // 0x140b272d6: or rdi, qword ptr [rbp - 0xa0]
    rdi = v15196;

    // 0x140b272e7: mov rax, qword ptr [rbp - 0x2c8]
    rax = v3765;

    // 0x140b272ff: mov rcx, rax
    rcx = v18855;

    // 0x140b27302: mov rax, qword ptr [rbp - 0x2d0]
    rax = v3785;

    // 0x140b27317: add rax, rdx
    rax = v18856;

    // 0x140b2731a: add rax, r9
    rax = v18849;

    // 0x140b2731d: sub rcx, r15
    rcx = v18860;

    // 0x140b27320: sbb rax, r14
    rax = v18878;

    // 0x140b27323: sub rcx, r12
    rcx = v18886;

    // 0x140b27326: sbb rax, r11
    rax = v18894;

    // 0x140b27331: add r10, rcx
    r10 = v18922;

    // 0x140b27337: mov rdi, qword ptr [rbp - 0x278]
    rdi = v2673;

    // 0x140b2733e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v18579;

    // 0x140b2734c: mov r9, qword ptr [rbp - 0x288]
    r9 = v18737;

    // 0x140b27353: sub r9, r12
    r9 = v18957;

    // 0x140b27356: mov rdx, qword ptr [rbp - 0x290]
    rdx = v18760;

    // 0x140b2735d: sbb rdx, r11
    rdx = v18967;

    // 0x140b27367: sub r9, rcx
    r9 = v18959;

    // 0x140b2736a: sbb rdx, rax
    rdx = v18969;

    // 0x140b27374: mov rax, qword ptr [rbp - 0x88]
    rax = v15133;

    // 0x140b27383: add r9, r10
    r9 = v18926;

    // 0x140b27397: mov r12, rdi
    r12 = v18942;

    // 0x140b273ab: mov rsi, qword ptr [rbp - 0x130]
    rsi = v12890;

    // 0x140b273b2: sub rax, rsi
    rax = v19067;

    // 0x140b273c2: mov r11, qword ptr [rbp - 0x40]
    r11 = v12687;

    // 0x140b273ca: mov rdx, qword ptr [rbp - 0x2e0]
    rdx = v3263;

    // 0x140b273d1: sub rdx, rsi
    rdx = v19100;

    // 0x140b273d4: sub rdx, rcx
    rdx = v19102;

    // 0x140b273df: add rdx, rcx
    rdx = v19096;

    // 0x140b273e2: add rdx, rsi
    rdx = v19074;

    // 0x140b273ec: mov rax, qword ptr [rbp - 0x120]
    rax = v12456;

    // 0x140b273f3: mov rdx, qword ptr [rbp - 0x110]
    rdx = v12644;

    // 0x140b273fa: sub rdx, rax
    rdx = t221;

    // 0x140b27407: add rcx, rdx
    rcx = t222;

    // 0x140b2740a: mov r9, qword ptr [rbp - 0x60]
    r9 = v12838;

    // 0x140b27412: add rcx, rax
    rcx = v19149;

    // 0x140b27415: mov rax, qword ptr [rbp - 0x108]
    rax = v13151;

    // 0x140b2741c: sub rax, rcx
    rax = t223;

    // 0x140b27429: add rsi, rax
    rsi = t224;

    // 0x140b27431: lea rax, [rcx + rsi]
    rax = v19177;

    // 0x140b2743f: sub rdx, rax
    rdx = t225;

    // 0x140b27447: mov rdi, qword ptr [rbp - 0x218]
    rdi = v13653;

    // 0x140b2744e: sub rdi, rcx
    rdi = t226;

    // 0x140b27451: sub rdi, rsi
    rdi = v19227;

    // 0x140b27454: sub rdi, rdx
    rdi = v19235;

    // 0x140b27457: mov r8, rdi
    r8 = v19243;

    // 0x140b27464: add rdi, r8
    rdi = t227;

    // 0x140b2746f: mov r8, qword ptr [rbp - 0x228]
    r8 = v14096;

    // 0x140b27476: sub r8, rcx
    r8 = t228;

    // 0x140b27479: sub r8, rsi
    r8 = v19269;

    // 0x140b2747c: sub r8, rdx
    r8 = v19277;

    // 0x140b2747f: sub r8, rdi
    r8 = v19285;

    // 0x140b2748c: add rcx, r8
    rcx = t229;

    // 0x140b2748f: add rax, qword ptr [rbp - 0x2b8]
    rax = t230;

    // 0x140b27496: add rax, rdx
    rax = v19311;

    // 0x140b27499: add rax, rdi
    rax = v19319;

    // 0x140b274a6: add rdx, rax
    rdx = t231;

    // 0x140b274a9: mov r10, qword ptr [rbp - 0x30]
    r10 = v14202;

    // 0x140b274b1: add rdx, rcx
    rdx = v19337;

    // 0x140b274cd: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12573;

    // 0x140b274d1: imul r8, rdi
    r8 = t232;

    // 0x140b274df: add rax, r8
    rax = t233;

    // 0x140b274e6: sub r8, rax
    r8 = v19382;

    // 0x140b274f3: lea rdx, [r8 + rcx]
    rdx = t234;

    // 0x140b27505: imul rdi, rsi
    rdi = t235;

    // 0x140b27509: sub r8, rdx
    r8 = v19400;

    // 0x140b2750c: add rsi, r8
    rsi = t236;

    // 0x140b27517: sub r8, rsi
    r8 = v19422;

    // 0x140b2751a: add r8, rcx
    r8 = t237;

    // 0x140b27521: add rdi, qword ptr [rbp - 0x250]
    rdi = t238;

    // 0x140b27528: add rdi, rax
    rdi = v19462;

    // 0x140b2752b: add rdi, rdx
    rdi = v19470;

    // 0x140b2752e: add rdi, rsi
    rdi = v19478;

    // 0x140b27531: add rdi, qword ptr [rbp - 0xe8]
    rdi = t239;

    // 0x140b27538: add rdi, r8
    rdi = v19494;

    // 0x140b27545: add rax, rdi
    rax = t240;

    // 0x140b2754f: pop rbp
    rbp = v2057;

    // 0x14049c9dc: mov rsp, r12
    rsp = v19063;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v18218;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v18231;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v18244;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v18257;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v18296;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v18452;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v18546;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v18944;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v18611;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v18723;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v19130;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v19552;

    // 0x14014ff7b: mov rax, rcx
    rax = v19546;

    // 0x14014ff88: mov r10, rsi
    r10 = v19680;

    // 0x14014ff8b: imul r10, r8
    r10 = t241;

    // 0x14014ff8f: mov rbx, r10
    rbx = v19688;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t242;

    // 0x14014ff96: mov rcx, r10
    rcx = v19688;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t243;

    // 0x14014ff9d: shr rbx, cl
    rbx = t244;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v19602;

    // 0x14014ffa3: xor rbx, r10
    rbx = t245;

    // 0x14014ffa6: imul rbx, r8
    rbx = t246;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t247;

    // 0x14014ffb1: or rax, r9
    rax = v19576;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t248;

    // 0x14014ffc9: neg rcx
    rcx = t249;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t250;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t251;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t252;

    // 0x14014fff8: imul rdx, rbx
    rdx = t253;

    // 0x140150003: sub r9, rdx
    r9 = t254;

    // 0x140150006: mov rdx, rax
    rdx = v19744;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t255;
    *(uint8_t*)0x7fff001fee4e = t256;
    *(uint8_t*)0x7fff001fee4d = t257;
    *(uint8_t*)0x7fff001fee4c = t258;
    *(uint8_t*)0x7fff001fee4b = t259;
    *(uint8_t*)0x7fff001fee4a = t260;
    *(uint8_t*)0x7fff001fee49 = t261;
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
    *(uint8_t*)0x7fff001fee77 = t262;
    *(uint8_t*)0x7fff001fee76 = t263;
    *(uint8_t*)0x7fff001fee75 = t264;
    *(uint8_t*)0x7fff001fee74 = t265;
    *(uint8_t*)0x7fff001fee73 = t266;
    *(uint8_t*)0x7fff001fee72 = t267;
    *(uint8_t*)0x7fff001fee71 = t268;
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
    *(uint8_t*)0x7fff001fee97 = t269;
    *(uint8_t*)0x7fff001fee96 = t270;
    *(uint8_t*)0x7fff001fee95 = t271;
    *(uint8_t*)0x7fff001fee94 = t272;
    *(uint8_t*)0x7fff001fee93 = t273;
    *(uint8_t*)0x7fff001fee92 = t274;
    *(uint8_t*)0x7fff001fee91 = t275;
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
    *(uint8_t*)0x7fff001feecf = t276;
    *(uint8_t*)0x7fff001feece = t277;
    *(uint8_t*)0x7fff001feecd = t278;
    *(uint8_t*)0x7fff001feecc = t279;
    *(uint8_t*)0x7fff001feecb = t280;
    *(uint8_t*)0x7fff001feeca = t281;
    *(uint8_t*)0x7fff001feec9 = t282;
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
    *(uint8_t*)0x7fff001fee27 = t283;
    *(uint8_t*)0x7fff001fee26 = t284;
    *(uint8_t*)0x7fff001fee25 = t285;
    *(uint8_t*)0x7fff001fee24 = t286;
    *(uint8_t*)0x7fff001fee23 = t287;
    *(uint8_t*)0x7fff001fee22 = t288;
    *(uint8_t*)0x7fff001fee21 = t289;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t290;
    *(uint8_t*)0x7fff001fef2e = t291;
    *(uint8_t*)0x7fff001fef2d = t292;
    *(uint8_t*)0x7fff001fef2c = t293;
    *(uint8_t*)0x7fff001fef2b = t294;
    *(uint8_t*)0x7fff001fef2a = t295;
    *(uint8_t*)0x7fff001fef29 = t296;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t297;
    *(uint8_t*)0x7fff001fef3e = t298;
    *(uint8_t*)0x7fff001fef3d = t299;
    *(uint8_t*)0x7fff001fef3c = t300;
    *(uint8_t*)0x7fff001fef3b = t301;
    *(uint8_t*)0x7fff001fef3a = t302;
    *(uint8_t*)0x7fff001fef39 = t303;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t304;
    *(uint8_t*)0x7fff001fef46 = t305;
    *(uint8_t*)0x7fff001fef45 = t306;
    *(uint8_t*)0x7fff001fef44 = t307;
    *(uint8_t*)0x7fff001fef43 = t308;
    *(uint8_t*)0x7fff001fef42 = t309;
    *(uint8_t*)0x7fff001fef41 = t310;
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
    *(uint8_t*)0x7fff001fef67 = t311;
    *(uint8_t*)0x7fff001fef66 = t312;
    *(uint8_t*)0x7fff001fef65 = t313;
    *(uint8_t*)0x7fff001fef64 = t314;
    *(uint8_t*)0x7fff001fef63 = t315;
    *(uint8_t*)0x7fff001fef62 = t316;
    *(uint8_t*)0x7fff001fef61 = t317;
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
    *(uint8_t*)0x7fff001fef97 = t318;
    *(uint8_t*)0x7fff001fef96 = t319;
    *(uint8_t*)0x7fff001fef95 = t320;
    *(uint8_t*)0x7fff001fef94 = t321;
    *(uint8_t*)0x7fff001fef93 = t322;
    *(uint8_t*)0x7fff001fef92 = t323;
    *(uint8_t*)0x7fff001fef91 = t324;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t325;
    *(uint8_t*)0x7fff001fef9e = t326;
    *(uint8_t*)0x7fff001fef9d = t327;
    *(uint8_t*)0x7fff001fef9c = t328;
    *(uint8_t*)0x7fff001fef9b = t329;
    *(uint8_t*)0x7fff001fef9a = t330;
    *(uint8_t*)0x7fff001fef99 = t331;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t332;
    *(uint8_t*)0x7fff001fefb6 = t333;
    *(uint8_t*)0x7fff001fefb5 = t334;
    *(uint8_t*)0x7fff001fefb4 = t335;
    *(uint8_t*)0x7fff001fefb3 = t336;
    *(uint8_t*)0x7fff001fefb2 = t337;
    *(uint8_t*)0x7fff001fefb1 = t338;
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

    // 0x1403e6496: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b422ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b422bd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b2445a: push rbp
    *(uint8_t*)0x7fff001fee37 = t311;
    *(uint8_t*)0x7fff001fee36 = t312;
    *(uint8_t*)0x7fff001fee35 = t313;
    *(uint8_t*)0x7fff001fee34 = t314;
    *(uint8_t*)0x7fff001fee33 = t315;
    *(uint8_t*)0x7fff001fee32 = t316;
    *(uint8_t*)0x7fff001fee31 = t317;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b2448b: cmp rcx, rdx
    *(bytes<0>*)<sym> = t339;

    // 0x140b24491: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = t340;
    *(uint8_t*)0x7fff001fec16 = t341;
    *(uint8_t*)0x7fff001fec15 = t342;
    *(uint8_t*)0x7fff001fec14 = t343;
    *(uint8_t*)0x7fff001fec13 = t344;
    *(uint8_t*)0x7fff001fec12 = t345;
    *(uint8_t*)0x7fff001fec11 = t346;
    *(uint64_t*)0x7fff001fec10 = v2798;

    // 0x140b24498: mov eax, r10d
    *(bytes<0>*)<sym> = t347;

    // 0x140b2449b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t348;
    *(uint8_t*)0x7fff001fedd6 = t349;
    *(uint8_t*)0x7fff001fedd5 = t350;
    *(uint8_t*)0x7fff001fedd4 = t351;
    *(uint8_t*)0x7fff001fedd3 = t352;
    *(uint8_t*)0x7fff001fedd2 = t353;
    *(uint8_t*)0x7fff001fedd1 = t354;
    *(uint64_t*)0x7fff001fedd0 = v2816;

    // 0x140b2449f: adc eax, 0
    *(bytes<0>*)<sym> = t355;

    // 0x140b244bd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfede59b3144e3867;

    // 0x140b244c3: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2900;

    // 0x140b244d6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfede59b3144e3868;

    // 0x140b244fb: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v2952;

    // 0x140b2450f: mov qword ptr [rbp - 0x1c0], rdx
    *(uint64_t*)0x7fff001fec70 = v2974;

    // 0x140b24519: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x9c;
    *(uint8_t*)0x7fff001fed66 = 0x14;
    *(uint8_t*)0x7fff001fed65 = 0xf0;
    *(uint8_t*)0x7fff001fed64 = 0xb4;
    *(uint8_t*)0x7fff001fed63 = 0x2a;
    *(uint8_t*)0x7fff001fed62 = 0xa2;
    *(uint8_t*)0x7fff001fed61 = 0x57;
    *(uint64_t*)0x7fff001fed60 = v2881;

    // 0x140b2452d: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v3007;

    // 0x140b2453c: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xf0;
    *(uint64_t*)0x7fff001fec40 = v3026;

    // 0x140b24551: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = t356;
    *(uint8_t*)0x7fff001feb5e = t357;
    *(uint8_t*)0x7fff001feb5d = t358;
    *(uint8_t*)0x7fff001feb5c = t359;
    *(uint8_t*)0x7fff001feb5b = t360;
    *(uint8_t*)0x7fff001feb5a = t361;
    *(uint8_t*)0x7fff001feb59 = t362;
    *(uint64_t*)0x7fff001feb58 = v3049;

    // 0x140b2455c: mov qword ptr [rbp - 0x2b8], rdx
    *(uint8_t*)0x7fff001feb7f = 0x31;
    *(uint8_t*)0x7fff001feb7e = 0xca;
    *(uint8_t*)0x7fff001feb7d = 0x32;
    *(uint8_t*)0x7fff001feb7c = 0xf4;
    *(uint8_t*)0x7fff001feb7b = 0x7e;
    *(uint8_t*)0x7fff001feb7a = 0xc6;
    *(uint8_t*)0x7fff001feb79 = 0x3b;
    *(uint64_t*)0x7fff001feb78 = v3068;

    // 0x140b24568: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = t363;
    *(uint8_t*)0x7fff001febde = t364;
    *(uint8_t*)0x7fff001febdd = t365;
    *(uint8_t*)0x7fff001febdc = t366;
    *(uint8_t*)0x7fff001febdb = t367;
    *(uint8_t*)0x7fff001febda = t368;
    *(uint8_t*)0x7fff001febd9 = t369;
    *(uint64_t*)0x7fff001febd8 = v3081;

    // 0x140b24574: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = t370;
    *(uint8_t*)0x7fff001febd6 = t371;
    *(uint8_t*)0x7fff001febd5 = t372;
    *(uint8_t*)0x7fff001febd4 = t373;
    *(uint8_t*)0x7fff001febd3 = t374;
    *(uint8_t*)0x7fff001febd2 = t375;
    *(uint8_t*)0x7fff001febd1 = t376;
    *(uint64_t*)0x7fff001febd0 = v3094;

    // 0x140b24580: mov qword ptr [rbp - 0x268], rdx
    *(uint64_t*)0x7fff001febc8 = v3107;

    // 0x140b2458f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t377;
    *(uint8_t*)0x7fff001fed6e = t378;
    *(uint8_t*)0x7fff001fed6d = t379;
    *(uint8_t*)0x7fff001fed6c = t380;
    *(uint8_t*)0x7fff001fed6b = t381;
    *(uint8_t*)0x7fff001fed6a = t382;
    *(uint8_t*)0x7fff001fed69 = t383;
    *(uint64_t*)0x7fff001fed68 = v3120;

    // 0x140b2459e: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x1;
    *(uint8_t*)0x7fff001febe3 = 0x40;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x3d;
    *(uint64_t*)0x7fff001febe0 = v3133;

    // 0x140b245ad: mov qword ptr [rbp - 0x240], rdx
    *(uint64_t*)0x7fff001febf0 = v3146;

    // 0x140b245bc: mov qword ptr [rbp - 0x238], rdx
    *(uint64_t*)0x7fff001febf8 = v3159;

    // 0x140b245cb: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = t384;
    *(uint8_t*)0x7fff001febc6 = t385;
    *(uint8_t*)0x7fff001febc5 = t386;
    *(uint8_t*)0x7fff001febc4 = t387;
    *(uint8_t*)0x7fff001febc3 = t388;
    *(uint8_t*)0x7fff001febc2 = t389;
    *(uint8_t*)0x7fff001febc1 = t390;
    *(uint64_t*)0x7fff001febc0 = v3172;

    // 0x140b245da: mov qword ptr [rbp - 0x200], rdx
    *(uint64_t*)0x7fff001fec30 = v3185;

    // 0x140b245e9: mov qword ptr [rbp - 0x278], r12
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x7f;
    *(uint8_t*)0x7fff001febbc = 0xff;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x1f;
    *(uint8_t*)0x7fff001febb9 = 0xee;
    *(uint64_t*)0x7fff001febb8 = v2673;

    // 0x140b245f0: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = t391;
    *(uint8_t*)0x7fff001feb96 = t392;
    *(uint8_t*)0x7fff001feb95 = t393;
    *(uint8_t*)0x7fff001feb94 = t394;
    *(uint8_t*)0x7fff001feb93 = t395;
    *(uint8_t*)0x7fff001feb92 = t396;
    *(uint8_t*)0x7fff001feb91 = t397;
    *(uint64_t*)0x7fff001feb90 = v3198;

    // 0x140b24607: mov qword ptr [rbp - 0x298], r9
    *(uint8_t*)0x7fff001feb9f = t398;
    *(uint8_t*)0x7fff001feb9e = t399;
    *(uint8_t*)0x7fff001feb9d = t400;
    *(uint8_t*)0x7fff001feb9c = t401;
    *(uint8_t*)0x7fff001feb9b = t402;
    *(uint8_t*)0x7fff001feb9a = t403;
    *(uint8_t*)0x7fff001feb99 = t404;
    *(uint64_t*)0x7fff001feb98 = v3224;

    // 0x140b24616: mov qword ptr [rbp - 0x290], rdx
    *(uint64_t*)0x7fff001feba0 = v3237;

    // 0x140b24625: mov qword ptr [rbp - 0x288], rdx
    *(uint64_t*)0x7fff001feba8 = v3250;

    // 0x140b24634: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = t405;
    *(uint8_t*)0x7fff001feb56 = t406;
    *(uint8_t*)0x7fff001feb55 = t407;
    *(uint8_t*)0x7fff001feb54 = t408;
    *(uint8_t*)0x7fff001feb53 = t409;
    *(uint8_t*)0x7fff001feb52 = t410;
    *(uint8_t*)0x7fff001feb51 = t411;
    *(uint64_t*)0x7fff001feb50 = v3263;

    // 0x140b24642: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x10b = 0x0;
    *(uint8_t*)0x10a = 0x0;
    *(uint8_t*)0x109 = 0x0;
    *(uint8_t*)0x108 = 0x14;
    *(uint32_t*)0x108 = 0x14;

    // 0x140b2465b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t412;
    *(uint8_t*)0x7fff001fedae = t413;
    *(uint8_t*)0x7fff001fedad = t414;
    *(uint8_t*)0x7fff001fedac = t415;
    *(uint8_t*)0x7fff001fedab = t416;
    *(uint8_t*)0x7fff001fedaa = t417;
    *(uint8_t*)0x7fff001feda9 = t418;
    *(uint64_t*)0x7fff001feda8 = v3298;

    // 0x140b24662: mov qword ptr [rbp - 0x2a8], rsi
    *(uint8_t*)0x7fff001feb8f = t419;
    *(uint8_t*)0x7fff001feb8e = t420;
    *(uint8_t*)0x7fff001feb8d = t421;
    *(uint8_t*)0x7fff001feb8c = t422;
    *(uint8_t*)0x7fff001feb8b = t423;
    *(uint8_t*)0x7fff001feb8a = t424;
    *(uint8_t*)0x7fff001feb89 = t425;
    *(uint64_t*)0x7fff001feb88 = v3222;

    // 0x140b24679: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x67;
    *(uint8_t*)0x7fff001feb86 = 0x44;
    *(uint8_t*)0x7fff001feb85 = 0xf6;
    *(uint8_t*)0x7fff001feb84 = 0x33;
    *(uint8_t*)0x7fff001feb83 = 0xd3;
    *(uint8_t*)0x7fff001feb82 = 0xe1;
    *(uint8_t*)0x7fff001feb81 = 0x60;
    *(uint64_t*)0x7fff001feb80 = v3287;

    // 0x140b24687: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0xff;
    *(uint8_t*)0x7fff001febb6 = 0xff;
    *(uint8_t*)0x7fff001febb5 = 0xff;
    *(uint8_t*)0x7fff001febb4 = 0xff;
    *(uint8_t*)0x7fff001febb3 = 0xff;
    *(uint8_t*)0x7fff001febb2 = 0xff;
    *(uint8_t*)0x7fff001febb1 = 0xff;
    *(uint64_t*)0x7fff001febb0 = v3330;

    // 0x140b24691: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2948;

    // 0x140b246a6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb6f7e504af0a39d6;

    // 0x140b246c6: mov qword ptr [rbp - 0x1f8], rdx
    *(uint64_t*)0x7fff001fec38 = v3430;

    // 0x140b246e6: cmp rcx, rbx
    *(bytes<0>*)<sym> = t426;

    // 0x140b246e9: mov eax, r10d
    *(bytes<0>*)<sym> = t347;

    // 0x140b246ec: adc eax, 0
    *(bytes<0>*)<sym> = t427;

    // 0x140b24706: mov edx, r11d
    *(bytes<0>*)<sym> = t428;

    // 0x140b24709: and edx, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x140b2470e: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = t430;
    *(uint8_t*)0x7fff001fee12 = t431;
    *(uint8_t*)0x7fff001fee11 = t432;
    *(uint32_t*)0x7fff001fee10 = v3533;

    // 0x140b24711: lea edx, [r11 + 0x2b4]
    *(bytes<0>*)<sym> = t433;

    // 0x140b24718: and edx, r10d
    *(bytes<0>*)<sym> = t434;

    // 0x140b2471e: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t435;
    *(uint8_t*)0x7fff001fed36 = t436;
    *(uint8_t*)0x7fff001fed35 = t437;
    *(uint8_t*)0x7fff001fed34 = t438;
    *(uint8_t*)0x7fff001fed33 = t439;
    *(uint8_t*)0x7fff001fed32 = t440;
    *(uint8_t*)0x7fff001fed31 = t441;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x140b24729: mov ecx, r12d
    *(bytes<0>*)<sym> = t442;

    // 0x140b2472c: and ecx, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x140b2472f: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = t444;
    *(uint8_t*)0x7fff001fedf2 = t445;
    *(uint8_t*)0x7fff001fedf1 = t446;
    *(uint32_t*)0x7fff001fedf0 = v3584;

    // 0x140b24732: cmp edx, edi
    *(bytes<0>*)<sym> = t447;

    // 0x140b24734: mov r8d, r12d
    *(bytes<0>*)<sym> = t442;

    // 0x140b24737: adc r8d, 0
    *(bytes<0>*)<sym> = t448;

    // 0x140b24745: and ebx, r10d
    *(bytes<0>*)<sym> = t449;

    // 0x140b2474f: cmp ebx, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x140b24751: mov r10d, r8d
    *(bytes<0>*)<sym> = t451;

    // 0x140b24754: adc r10d, 0
    *(bytes<0>*)<sym> = t452;

    // 0x140b247b6: mov qword ptr [rbp - 0x2c8], r14
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v3765;

    // 0x140b247c5: mov qword ptr [rbp - 0x2d0], r11
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v3785;

    // 0x140b247f3: mov ecx, r15d
    *(bytes<0>*)<sym> = t453;

    // 0x140b247fb: and ecx, eax
    *(bytes<0>*)<sym> = t454;

    // 0x140b247fd: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t455;
    *(uint8_t*)0x7fff001fedda = t456;
    *(uint8_t*)0x7fff001fedd9 = t457;
    *(uint32_t*)0x7fff001fedd8 = v3858;

    // 0x140b24800: lea r14d, [r15 + 0x68]
    *(bytes<0>*)<sym> = t458;

    // 0x140b24804: and r14d, eax
    *(bytes<0>*)<sym> = t459;

    // 0x140b2480e: mov edi, esi
    *(bytes<0>*)<sym> = t460;

    // 0x140b24810: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t461;
    *(uint8_t*)0x7fff001fecfe = t462;
    *(uint8_t*)0x7fff001fecfd = t463;
    *(uint8_t*)0x7fff001fecfc = t464;
    *(uint8_t*)0x7fff001fecfb = t465;
    *(uint8_t*)0x7fff001fecfa = t466;
    *(uint8_t*)0x7fff001fecf9 = t467;
    *(uint64_t*)0x7fff001fecf8 = v3886;

    // 0x140b24817: and edi, eax
    *(bytes<0>*)<sym> = t468;

    // 0x140b24819: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001fee27 = t469;
    *(uint8_t*)0x7fff001fee26 = t470;
    *(uint8_t*)0x7fff001fee25 = t471;
    *(uint8_t*)0x7fff001fee24 = t472;
    *(uint32_t*)0x7fff001fee24 = v3907;

    // 0x140b24822: cmp r14d, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x140b24825: mov eax, esi
    *(bytes<0>*)<sym> = t460;

    // 0x140b24827: adc eax, 0
    *(bytes<0>*)<sym> = t474;

    // 0x140b24838: and ebx, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x140b24842: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t476;
    *(uint8_t*)0x7fff001fede6 = t477;
    *(uint8_t*)0x7fff001fede5 = t478;
    *(uint8_t*)0x7fff001fede4 = t479;
    *(uint8_t*)0x7fff001fede3 = t480;
    *(uint8_t*)0x7fff001fede2 = t481;
    *(uint8_t*)0x7fff001fede1 = t482;
    *(uint64_t*)0x7fff001fede0 = v3972;

    // 0x140b24846: cmp ebx, edi
    *(bytes<0>*)<sym> = t483;

    // 0x140b2484c: adc eax, 0
    *(bytes<0>*)<sym> = t484;

    // 0x140b2484f: movdqu xmmword ptr [rdx + r10], xmm1
    *(uint8_t*)0x11b = 0x0;
    *(uint8_t*)0x11a = 0x0;
    *(uint8_t*)0x119 = 0x0;
    *(uint8_t*)0x118 = 0x0;
    *(uint8_t*)0x117 = 0x0;
    *(uint8_t*)0x116 = 0x0;
    *(uint8_t*)0x115 = 0x0;
    *(uint8_t*)0x114 = 0x0;
    *(uint8_t*)0x113 = 0x0;
    *(uint8_t*)0x112 = 0x0;
    *(uint8_t*)0x111 = 0x0;
    *(uint8_t*)0x110 = 0x0;
    *(uint8_t*)0x10f = 0x0;
    *(uint8_t*)0x10e = 0x0;
    *(uint8_t*)0x10d = 0x0;
    *(uint128_t*)0x10c = 0x0;

    // 0x140b24873: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3400;

    // 0x140b2487e: mov qword ptr [rbp - 0x228], r14
    *(uint64_t*)0x7fff001fec08 = v4073;

    // 0x140b2488c: lea edx, [rax + 0x2c4]
    *(bytes<0>*)<sym> = t485;

    // 0x140b24892: and edx, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x140b24895: cmp edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t487;

    // 0x140b24898: adc r12d, 0
    *(bytes<0>*)<sym> = t488;

    // 0x140b248a6: and eax, r11d
    *(bytes<0>*)<sym> = t489;

    // 0x140b248a9: cmp eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t490;

    // 0x140b248ac: adc r8d, 0
    *(bytes<0>*)<sym> = t491;

    // 0x140b248ba: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t492;
    *(uint8_t*)0x7fff001fed76 = t493;
    *(uint8_t*)0x7fff001fed75 = t494;
    *(uint8_t*)0x7fff001fed74 = t495;
    *(uint8_t*)0x7fff001fed73 = t496;
    *(uint8_t*)0x7fff001fed72 = t497;
    *(uint8_t*)0x7fff001fed71 = t498;
    *(uint64_t*)0x7fff001fed70 = v4173;

    // 0x140b248c7: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t499;
    *(uint8_t*)0x7fff001fecc6 = t500;
    *(uint8_t*)0x7fff001fecc5 = t501;
    *(uint8_t*)0x7fff001fecc4 = t502;
    *(uint8_t*)0x7fff001fecc3 = t503;
    *(uint8_t*)0x7fff001fecc2 = t504;
    *(uint8_t*)0x7fff001fecc1 = t505;
    *(uint64_t*)0x7fff001fecc0 = v4193;

    // 0x140b248d2: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4212;

    // 0x140b248fd: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4248;

    // 0x140b2491a: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v4295;

    // 0x140b24924: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4235;

    // 0x140b24937: mov qword ptr [rbp - 0x248], rdx
    *(uint64_t*)0x7fff001febe8 = v4227;

    // 0x140b24961: mov dword ptr [rbp - 0x1c8], esi
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x140b2496d: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4410;

    // 0x140b24995: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x140b249a0: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b249ae: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4491;

    // 0x140b249b8: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4525;

    // 0x140b249bf: cmp dx, cx
    *(bytes<0>*)<sym> = 0x8002;

    // 0x140b249c8: cmp r15w, bx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x140b249dc: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24a2d: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4712;

    // 0x140b24a36: cmp si, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24a3d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4747;

    // 0x140b24a4b: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v4762;

    // 0x140b24a81: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24a86: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24a9d: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4889;

    // 0x140b24aa1: cmp r8w, word ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24ab5: cmp r11w, di
    *(bytes<0>*)<sym> = 0x8001;

    // 0x140b24ac6: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v4611;

    // 0x140b24acd: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24adb: cmp word ptr [rbp - 0xb8], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24aeb: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5008;

    // 0x140b24afe: cmp word ptr [rbp - 0xe8], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24b09: test r13d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24b85: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0xff;
    *(uint8_t*)0x7fff001fec7e = 0xff;
    *(uint8_t*)0x7fff001fec7d = 0xff;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint64_t*)0x7fff001fec78 = v5178;

    // 0x140b24b9b: lea edi, [rcx + 0x64]
    *(bytes<0>*)<sym> = t506;

    // 0x140b24ba3: and edi, edx
    *(bytes<0>*)<sym> = t507;

    // 0x140b24ba5: cmp edi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t508;

    // 0x140b24baf: adc r9d, 0
    *(bytes<0>*)<sym> = t509;

    // 0x140b24bbd: and ecx, edx
    *(bytes<0>*)<sym> = t510;

    // 0x140b24bbf: cmp ecx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t511;

    // 0x140b24bc6: adc ecx, 0
    *(bytes<0>*)<sym> = t512;

    // 0x140b24be0: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t513;
    *(uint8_t*)0x7fff001fecce = t514;
    *(uint8_t*)0x7fff001feccd = t515;
    *(uint8_t*)0x7fff001feccc = t516;
    *(uint8_t*)0x7fff001feccb = t517;
    *(uint8_t*)0x7fff001fecca = t518;
    *(uint8_t*)0x7fff001fecc9 = t519;
    *(uint64_t*)0x7fff001fecc8 = v5310;

    // 0x140b24bf4: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v5330;

    // 0x140b24c3e: cmp rcx, rax
    *(bytes<0>*)<sym> = t520;

    // 0x140b24c45: adc r8d, 0
    *(bytes<0>*)<sym> = t521;

    // 0x140b24c50: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t522;
    *(uint8_t*)0x7fff001fede6 = t523;
    *(uint8_t*)0x7fff001fede5 = t524;
    *(uint8_t*)0x7fff001fede4 = t525;
    *(uint8_t*)0x7fff001fede3 = t526;
    *(uint8_t*)0x7fff001fede2 = t527;
    *(uint8_t*)0x7fff001fede1 = t528;
    *(uint64_t*)0x7fff001fede0 = v5448;

    // 0x140b24c5b: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v5474;

    // 0x140b24c73: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v5507;

    // 0x140b24ca9: mov dword ptr [rbp - 0x140], r12d
    *(uint32_t*)0x7fff001fecf0 = 0x7ffd;

    // 0x140b24cb6: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint64_t*)0x7fff001fec48 = v5543;

    // 0x140b24d06: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v5693;

    // 0x140b24d13: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5713;

    // 0x140b24d2c: cmp si, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24d3b: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v5775;

    // 0x140b24d42: cmp di, si
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x140b24d4c: cmp word ptr [rbp - 0x78], cx
    *(bytes<0>*)<sym> = 0x8003;

    // 0x140b24d5c: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24d6e: cmp dx, cx
    *(bytes<0>*)<sym> = 0x8003;

    // 0x140b24dc3: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6026;

    // 0x140b24dd3: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24dda: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6076;

    // 0x140b24e0d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6169;

    // 0x140b24e11: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24e21: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24e4f: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v5826;

    // 0x140b24e6b: cmp word ptr [rbp - 0xe8], dx
    *(bytes<0>*)<sym> = 0x8001;

    // 0x140b24e86: cmp r11w, dx
    *(bytes<0>*)<sym> = 0x8001;

    // 0x140b24ea8: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24eb9: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24edf: mov dword ptr [rbp - 0xb8], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140b24eea: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24f0d: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24f56: mov dword ptr [rax + rdx], ecx
    *(uint8_t*)0x11f = 0x0;
    *(uint8_t*)0x11e = 0x0;
    *(uint8_t*)0x11d = 0x0;
    *(uint8_t*)0x11c = 0x0;
    *(uint32_t*)0x11c = 0x0;

    // 0x140b24f6a: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t529;
    *(uint8_t*)0x7fff001fec1e = t530;
    *(uint8_t*)0x7fff001fec1d = t531;
    *(uint8_t*)0x7fff001fec1c = t532;
    *(uint8_t*)0x7fff001fec1b = t533;
    *(uint8_t*)0x7fff001fec1a = t534;
    *(uint8_t*)0x7fff001fec19 = t535;
    *(uint64_t*)0x7fff001fec18 = v6636;

    // 0x140b24f97: cmp rdx, rcx
    *(bytes<0>*)<sym> = t536;

    // 0x140b24f9e: adc r13d, 0
    *(bytes<0>*)<sym> = t537;

    // 0x140b24fe3: mov dword ptr [rbp - 0x188], ecx
    *(uint32_t*)0x7fff001feca8 = 0x10002;

    // 0x140b24fe9: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = t538;
    *(uint8_t*)0x7fff001fec9e = t539;
    *(uint8_t*)0x7fff001fec9d = t540;
    *(uint8_t*)0x7fff001fec9c = t541;
    *(uint8_t*)0x7fff001fec9b = t542;
    *(uint8_t*)0x7fff001fec9a = t543;
    *(uint8_t*)0x7fff001fec99 = t544;
    *(uint64_t*)0x7fff001fec98 = v6710;

    // 0x140b24ff8: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v6815;

    // 0x140b25010: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v6848;

    // 0x140b2503b: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v6889;

    // 0x140b25045: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v6908;

    // 0x140b25065: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v6956;

    // 0x140b250aa: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v7052;

    // 0x140b250b7: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v7072;

    // 0x140b250d1: mov dword ptr [rbp - 0x110], r8d
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x140b250db: cmp ax, bx
    *(bytes<0>*)<sym> = 0xfffc;

    // 0x140b250e9: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v7141;

    // 0x140b250f0: cmp cx, bx
    *(bytes<0>*)<sym> = 0xfffc;

    // 0x140b250fa: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25109: cmp cx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25110: mov dword ptr [rbp - 0x108], ebx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x140b25118: cmp di, dx
    *(bytes<0>*)<sym> = 0x8005;

    // 0x140b2514d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7320;

    // 0x140b25165: mov dword ptr [rbp - 0x120], edi
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140b25185: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140b251a6: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v7464;

    // 0x140b251b3: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b251bb: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v7499;

    // 0x140b251f8: cmp ax, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25207: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v7608;

    // 0x140b2520b: cmp cx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25226: mov qword ptr [rbp - 0x1a0], r10
    *(uint64_t*)0x7fff001fec90 = v7192;

    // 0x140b2523a: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25240: test dword ptr [rbp - 0xd8], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2525a: cmp bx, cx
    *(bytes<0>*)<sym> = 0x8001;

    // 0x140b2526f: cmp word ptr [rbp - 0xa0], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25282: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b252d5: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140b252e6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7905;

    // 0x140b25301: cmp word ptr [rbp - 0x48], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2531a: test dword ptr [rbp - 0x118], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2533e: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x140b2537a: mov dword ptr [rcx + rdx], eax
    *(uint8_t*)0x263 = 0x0;
    *(uint8_t*)0x262 = 0x0;
    *(uint8_t*)0x261 = 0x0;
    *(uint8_t*)0x260 = 0x14;
    *(uint32_t*)0x260 = 0x14;

    // 0x140b253d4: cmp rcx, r12
    *(bytes<0>*)<sym> = t545;

    // 0x140b253db: mov edx, r14d
    *(bytes<0>*)<sym> = t546;

    // 0x140b253de: adc edx, 0
    *(bytes<0>*)<sym> = t547;

    // 0x140b253f2: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x273 = 0x0;
    *(uint8_t*)0x272 = 0x0;
    *(uint8_t*)0x271 = 0x0;
    *(uint8_t*)0x270 = 0x0;
    *(uint8_t*)0x26f = 0x0;
    *(uint8_t*)0x26e = 0x0;
    *(uint8_t*)0x26d = 0x0;
    *(uint8_t*)0x26c = 0x0;
    *(uint8_t*)0x26b = 0x0;
    *(uint8_t*)0x26a = 0x0;
    *(uint8_t*)0x269 = 0x0;
    *(uint8_t*)0x268 = 0x0;
    *(uint8_t*)0x267 = 0x0;
    *(uint8_t*)0x266 = 0x0;
    *(uint8_t*)0x265 = 0x0;
    *(uint128_t*)0x264 = 0x0;

    // 0x140b2542c: mov dword ptr [rbp - 0x160], esi
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x140b2543c: cmp rax, r12
    *(bytes<0>*)<sym> = t548;

    // 0x140b25442: adc ecx, 0
    *(bytes<0>*)<sym> = t549;

    // 0x140b25466: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8362;

    // 0x140b25489: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t550;
    *(uint8_t*)0x7fff001fedd6 = t551;
    *(uint8_t*)0x7fff001fedd5 = t552;
    *(uint8_t*)0x7fff001fedd4 = t553;
    *(uint8_t*)0x7fff001fedd3 = t554;
    *(uint8_t*)0x7fff001fedd2 = t555;
    *(uint8_t*)0x7fff001fedd1 = t556;
    *(uint64_t*)0x7fff001fedd0 = v8358;

    // 0x140b25494: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v8462;

    // 0x140b254ac: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v8495;

    // 0x140b254ca: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = 0xfffffff7;

    // 0x140b25506: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v8614;

    // 0x140b25512: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8634;

    // 0x140b25523: mov dword ptr [rbp - 0x1a8], r8d
    *(uint32_t*)0x7fff001fec88 = 0xffff8000;

    // 0x140b25537: cmp dx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25547: cmp cx, dx
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x140b25551: cmp word ptr [rbp - 0x110], r9w
    *(bytes<0>*)<sym> = 0x8009;

    // 0x140b25565: cmp cx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25571: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x8009;

    // 0x140b2559a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8849;

    // 0x140b255dc: mov qword ptr [rbp - 0x1a0], rsi
    *(uint64_t*)0x7fff001fec90 = v8968;

    // 0x140b255e5: cmp r8w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b255ed: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v9001;

    // 0x140b255f5: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v9022;

    // 0x140b2560e: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25620: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8739;

    // 0x140b25631: cmp word ptr [rbp - 0x48], r10w
    *(bytes<0>*)<sym> = 0x8001;

    // 0x140b2563e: cmp r11w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2564c: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25660: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x8001;

    // 0x140b256b9: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v9329;

    // 0x140b256bd: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b256c4: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b256e3: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140b2572d: cmp rcx, rax
    *(bytes<0>*)<sym> = t557;

    // 0x140b25730: adc r15d, 0
    *(bytes<0>*)<sym> = t558;

    // 0x140b25764: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf0;
    *(uint64_t*)0x7fff001feca8 = v9536;

    // 0x140b25783: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v9573;

    // 0x140b25795: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v9602;

    // 0x140b257b0: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v9621;

    // 0x140b257c6: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9648;

    // 0x140b257ce: mov qword ptr [rbp - 0x160], rbx
    *(uint64_t*)0x7fff001fecd0 = v9667;

    // 0x140b257dc: mov dword ptr [rdx + rax], r14d
    *(uint8_t*)0x277 = 0x0;
    *(uint8_t*)0x276 = 0x0;
    *(uint8_t*)0x275 = 0x0;
    *(uint8_t*)0x274 = 0x0;
    *(uint32_t*)0x274 = 0x0;

    // 0x140b257fa: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9708;

    // 0x140b25880: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25889: mov dword ptr [rbp - 0x220], edx
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x1;

    // 0x140b2589c: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v9745;

    // 0x140b258c5: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v9836;

    // 0x140b258db: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b258e4: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v9985;

    // 0x140b25926: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2592d: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v10080;

    // 0x140b25950: movdqu xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint8_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint128_t*)0x7fff001ff0a0 = 0x0;

    // 0x140b25958: mov dword ptr [rbp - 0x210], edx
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x1;

    // 0x140b259b3: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x7f;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x1f;
    *(uint8_t*)0x7fff001fec39 = 0xf0;
    *(uint64_t*)0x7fff001fec38 = v10206;

    // 0x140b259ce: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v10247;

    // 0x140b25a57: cmp rcx, rdx
    *(bytes<0>*)<sym> = v10380;

    // 0x140b25ac5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10546;

    // 0x140b25acf: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10389;

    // 0x140b25ae4: cmp rsi, rdx
    *(bytes<0>*)<sym> = v10576;

    // 0x140b25b39: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v10675;

    // 0x140b25b5c: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25b70: cmp rdi, 0x10
    *(bytes<0>*)<sym> = 0x7fffffff8;

    // 0x140b25b78: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x7ffe00000;

    // 0x140b25ba1: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v10635;

    // 0x140b25bc6: mov qword ptr [rbp - 0x130], r15
    *(uint64_t*)0x7fff001fed00 = v10918;

    // 0x140b25bda: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t559;
    *(uint8_t*)0x7fff001fece6 = t560;
    *(uint8_t*)0x7fff001fece5 = t561;
    *(uint8_t*)0x7fff001fece4 = t562;
    *(uint8_t*)0x7fff001fece3 = t563;
    *(uint8_t*)0x7fff001fece2 = t564;
    *(uint8_t*)0x7fff001fece1 = t565;
    *(uint64_t*)0x7fff001fece0 = v10941;

    // 0x140b25bf2: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t566;
    *(uint8_t*)0x7fff001fecde = t567;
    *(uint8_t*)0x7fff001fecdd = t568;
    *(uint8_t*)0x7fff001fecdc = t569;
    *(uint8_t*)0x7fff001fecdb = t570;
    *(uint8_t*)0x7fff001fecda = t571;
    *(uint8_t*)0x7fff001fecd9 = t572;
    *(uint64_t*)0x7fff001fecd8 = v10970;

    // 0x140b25bf9: cmp rax, rdx
    *(bytes<0>*)<sym> = t573;

    // 0x140b25bfc: mov ecx, esi
    *(bytes<0>*)<sym> = t574;

    // 0x140b25bfe: adc ecx, 0
    *(bytes<0>*)<sym> = t575;

    // 0x140b25c35: mov dword ptr [rbp - 0x1b8], ecx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x10;

    // 0x140b25c81: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11073;

    // 0x140b25cab: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v11243;

    // 0x140b25cb6: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v11262;

    // 0x140b25cdc: cmp r8w, dx
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x140b25ce6: cmp r10w, dx
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x140b25cef: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25cf8: cmp r10w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25d06: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0x8011;

    // 0x140b25d53: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140b25d6b: mov dword ptr [rbp - 0x80], ebx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140b25d7f: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25d9e: cmp r14w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25db9: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25dbf: test dword ptr [rbp - 0x80], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25dd4: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25ddf: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25dee: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x8001;

    // 0x140b25e08: cmp r10w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25e0f: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25f21: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v12127;

    // 0x140b2603a: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v12441;

    // 0x140b26041: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t576;
    *(uint8_t*)0x7fff001fed16 = t577;
    *(uint8_t*)0x7fff001fed15 = t578;
    *(uint8_t*)0x7fff001fed14 = t579;
    *(uint8_t*)0x7fff001fed13 = t580;
    *(uint8_t*)0x7fff001fed12 = t581;
    *(uint8_t*)0x7fff001fed11 = t582;
    *(uint64_t*)0x7fff001fed10 = v12456;

    // 0x140b26097: cmp r10, rax
    *(bytes<0>*)<sym> = t583;

    // 0x140b260a2: and eax, esi
    *(bytes<0>*)<sym> = t584;

    // 0x140b260a7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t585;
    *(uint8_t*)0x7fff001fedb6 = t586;
    *(uint8_t*)0x7fff001fedb5 = t587;
    *(uint8_t*)0x7fff001fedb4 = t588;
    *(uint8_t*)0x7fff001fedb3 = t589;
    *(uint8_t*)0x7fff001fedb2 = t590;
    *(uint8_t*)0x7fff001fedb1 = t591;
    *(uint64_t*)0x7fff001fedb0 = v12573;

    // 0x140b260e2: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x21;
    *(uint8_t*)0x7fff001fed26 = 0xf2;
    *(uint8_t*)0x7fff001fed25 = 0xe8;
    *(uint8_t*)0x7fff001fed24 = 0x2e;
    *(uint8_t*)0x7fff001fed23 = 0x99;
    *(uint8_t*)0x7fff001fed22 = 0x6f;
    *(uint8_t*)0x7fff001fed21 = 0x51;
    *(uint64_t*)0x7fff001fed20 = v12644;

    // 0x140b26106: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12687;

    // 0x140b26186: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12838;

    // 0x140b261a0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4f870c09194e8d6d;

    // 0x140b261b8: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12890;

    // 0x140b261f6: mov dword ptr [r8 + rcx], r13d
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x140b26210: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3b73d99e1d2bc05f;

    // 0x140b26255: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe7e30c5deb6d5275;

    // 0x140b26284: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13122;

    // 0x140b26292: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0xe9;
    *(uint8_t*)0x7fff001fed2e = 0xe3;
    *(uint8_t*)0x7fff001fed2d = 0x1c;
    *(uint8_t*)0x7fff001fed2c = 0x87;
    *(uint8_t*)0x7fff001fed2b = 0xab;
    *(uint8_t*)0x7fff001fed2a = 0xab;
    *(uint8_t*)0x7fff001fed29 = 0x40;
    *(uint64_t*)0x7fff001fed28 = v13151;

    // 0x140b26331: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13334;

    // 0x140b26348: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfb12c717c96c6fcd;

    // 0x140b26387: mov qword ptr [rcx + r15], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v13428;

    // 0x140b263a4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2c5c007b9cca26ad;

    // 0x140b263e6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x835807c556d4a4cd;

    // 0x140b2642a: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13622;

    // 0x140b2643b: mov qword ptr [rbp - 0x218], r15
    *(uint8_t*)0x7fff001fec1f = 0xfe;
    *(uint8_t*)0x7fff001fec1e = 0xa8;
    *(uint8_t*)0x7fff001fec1d = 0x45;
    *(uint8_t*)0x7fff001fec1c = 0x59;
    *(uint8_t*)0x7fff001fec1b = 0x7f;
    *(uint8_t*)0x7fff001fec1a = 0xc9;
    *(uint8_t*)0x7fff001fec19 = 0x1a;
    *(uint64_t*)0x7fff001fec18 = v13653;

    // 0x140b264d7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2651e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26524: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v13917;

    // 0x140b2656f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2657a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v14023;

    // 0x140b26583: mov dword ptr [rbp - 0x174], edx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint32_t*)0x7fff001fecbc = 0x1;

    // 0x140b265b5: mov qword ptr [rbp - 0x228], r15
    *(uint8_t*)0x7fff001fec0f = 0xbd;
    *(uint8_t*)0x7fff001fec0e = 0x4f;
    *(uint8_t*)0x7fff001fec0d = 0x17;
    *(uint8_t*)0x7fff001fec0c = 0x6;
    *(uint8_t*)0x7fff001fec0b = 0x29;
    *(uint8_t*)0x7fff001fec0a = 0x28;
    *(uint8_t*)0x7fff001fec09 = 0x20;
    *(uint64_t*)0x7fff001fec08 = v14096;

    // 0x140b265fb: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14202;

    // 0x140b26606: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t592;
    *(uint8_t*)0x7fff001fed4e = t593;
    *(uint8_t*)0x7fff001fed4d = t594;
    *(uint8_t*)0x7fff001fed4c = t595;
    *(uint8_t*)0x7fff001fed4b = t596;
    *(uint8_t*)0x7fff001fed4a = t597;
    *(uint8_t*)0x7fff001fed49 = t598;
    *(uint64_t*)0x7fff001fed48 = v14224;

    // 0x140b2666b: mov qword ptr [rbp - 0x170], r10
    *(uint64_t*)0x7fff001fecc0 = v14333;

    // 0x140b26687: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v14367;

    // 0x140b26696: cmp dword ptr [rbp - 0x58], eax
    *(bytes<0>*)<sym> = 0xfffffff0;

    // 0x140b266a4: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xfffffff0;

    // 0x140b266ab: mov dword ptr [rbp - 0x198], r9d
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x140b266b4: mov dword ptr [rbp - 0x94], edi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x140b266c3: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v14439;

    // 0x140b266df: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b266e4: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x140b266ec: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v14511;

    // 0x140b26733: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v14603;

    // 0x140b26776: cmp rax, qword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t599;

    // 0x140b26784: adc edx, 0
    *(bytes<0>*)<sym> = t600;

    // 0x140b267b5: mov qword ptr [rbp - 0x1a0], r14
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v14744;

    // 0x140b267c3: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v14768;

    // 0x140b267d4: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v14790;

    // 0x140b267e5: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = t601;
    *(uint8_t*)0x7fff001febd6 = t602;
    *(uint8_t*)0x7fff001febd5 = t603;
    *(uint8_t*)0x7fff001febd4 = t604;
    *(uint8_t*)0x7fff001febd3 = t605;
    *(uint8_t*)0x7fff001febd2 = t606;
    *(uint8_t*)0x7fff001febd1 = t607;
    *(uint64_t*)0x7fff001febd0 = v14819;

    // 0x140b26804: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v14808;

    // 0x140b26811: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = t608;
    *(uint8_t*)0x7fff001febce = t609;
    *(uint8_t*)0x7fff001febcd = t610;
    *(uint8_t*)0x7fff001febcc = t611;
    *(uint8_t*)0x7fff001febcb = t612;
    *(uint8_t*)0x7fff001febca = t613;
    *(uint8_t*)0x7fff001febc9 = t614;
    *(uint64_t*)0x7fff001febc8 = v14891;

    // 0x140b26841: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v14951;

    // 0x140b26866: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t615;
    *(uint8_t*)0x7fff001fee0e = t616;
    *(uint8_t*)0x7fff001fee0d = t617;
    *(uint8_t*)0x7fff001fee0c = t618;
    *(uint8_t*)0x7fff001fee0b = t619;
    *(uint8_t*)0x7fff001fee0a = t620;
    *(uint8_t*)0x7fff001fee09 = t621;
    *(uint64_t*)0x7fff001fee08 = v15012;

    // 0x140b268b6: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v15093;

    // 0x140b268d8: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v15133;

    // 0x140b26906: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15196;

    // 0x140b26910: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v15214;

    // 0x140b26931: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v15272;

    // 0x140b2693f: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v15291;

    // 0x140b26973: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2697f: cmp rsi, r8
    *(bytes<0>*)<sym> = v15338;

    // 0x140b269ae: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v15459;

    // 0x140b269fc: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v15547;

    // 0x140b26a5d: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v15687;

    // 0x140b26aad: mov dword ptr [rbp - 0x178], edx
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x3;
    *(uint32_t*)0x7fff001fecb8 = 0xff000003;

    // 0x140b26b2f: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v16056;

    // 0x140b26b41: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v16077;

    // 0x140b26b4b: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v16092;

    // 0x140b26b69: and dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140b26b7d: mov dword ptr [rbp - 0x138], r13d
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140b26b93: mov dword ptr [rbp - 0x1c0], r12d
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x140b26ba0: mov dword ptr [rbp - 0x17c], r9d
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x140b26ba7: and dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x7f;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint32_t*)0x7fff001fedb8 = 0x7ffff7;

    // 0x140b26bad: mov dword ptr [rbp - 0x230], r14d
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x140b26bb6: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140b26bbb: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x7f;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xef;
    *(uint32_t*)0x7fff001fee1c = 0x7fffef;

    // 0x140b26bc1: mov dword ptr [rbp - 0x1e8], r10d
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x140b26bca: mov dword ptr [rbp - 0x90], ebx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140b26bd3: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v16348;

    // 0x140b26bf1: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26c01: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x140b26c12: cmp dword ptr [rbp - 0x248], eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140b26c25: cmp r8d, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26c2c: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v16452;

    // 0x140b26c3b: cmp dword ptr [rbp - 0x168], esi
    *(bytes<0>*)<sym> = 0xfffffff8;

    // 0x140b26c44: mov dword ptr [rbp - 0x168], ecx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x140b26c4d: cmp dword ptr [rbp - 0x1c8], eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140b26c6b: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26c73: cmp dword ptr [rbp - 0x138], ebx
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x140b26c7f: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xff800002;

    // 0x140b26c88: cmp dword ptr [rbp - 0xc], esi
    *(bytes<0>*)<sym> = 0xfffffff8;

    // 0x140b26c8e: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x140b26c96: cmp dword ptr [rbp - 0x64], r8d
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x140b26c9d: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x140b26ca8: cmp esi, eax
    *(bytes<0>*)<sym> = 0xff800003;

    // 0x140b26cb0: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26cb6: mov dword ptr [rbp - 0xc], r14d
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x140b26ce7: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26cf1: mov dword ptr [rbp - 0x190], r15d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x140b26cfb: cmp edx, eax
    *(bytes<0>*)<sym> = 0xff800003;

    // 0x140b26d01: mov dword ptr [rbp - 0x128], r8d
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x140b26d35: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26d3c: mov qword ptr [rbp - 0x1c8], r15
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v16850;

    // 0x140b26d46: cmp dword ptr [rbp - 0xa8], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26d51: mov dword ptr [rbp - 0xa8], r8d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140b26d6d: mov dword ptr [rbp - 4], r14d
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x80;
    *(uint8_t*)0x7fff001fee2d = 0x1;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint32_t*)0x7fff001fee2c = 0x8001ff;

    // 0x140b26d9d: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26dae: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xff800005;

    // 0x140b26dca: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x7f;
    *(uint8_t*)0x7fff001fee29 = 0xfe;
    *(uint32_t*)0x7fff001fee28 = 0x7ffe01;

    // 0x140b26e0a: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xff800009;

    // 0x140b26e10: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v17160;

    // 0x140b26e16: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26e1c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v17188;

    // 0x140b26e35: mov dword ptr [rbp - 0x180], r8d
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x140b26e42: mov dword ptr [rbp - 0x48], r15d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x1;
    *(uint32_t*)0x7fff001fede8 = 0x1ff;

    // 0x140b26e69: cmp dword ptr [rbp - 0x17c], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26e73: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x140b26e78: cmp dword ptr [rbp - 0x230], r9d
    *(bytes<0>*)<sym> = 0xff800009;

    // 0x140b26e83: mov dword ptr [rbp - 0xf0], edi
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x140b26ed7: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xff800011;

    // 0x140b26ee0: cmp edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26f20: cmp edi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26f2a: mov dword ptr [rbp - 0x38], r11d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x140b26f31: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xff800011;

    // 0x140b26f8c: mov dword ptr [rbp - 0xf8], r8d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x140b26fe1: cmp r13d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b27041: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2704d: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x140b2705d: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x7ffe01;

    // 0x140b2706e: cmp edi, esi
    *(bytes<0>*)<sym> = 0x1ff;

    // 0x140b27083: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b27094: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t622;
    *(uint8_t*)0x7fff001fee46 = t623;
    *(uint8_t*)0x7fff001fee45 = t624;
    *(uint8_t*)0x7fff001fee44 = t625;
    *(uint8_t*)0x7fff001fee43 = t626;
    *(uint8_t*)0x7fff001fee42 = t627;
    *(uint8_t*)0x7fff001fee41 = t628;
    *(uint64_t*)0x7fff001fee40 = v18205;

    // 0x140b2709e: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v18218;

    // 0x140b270a9: mov qword ptr [rcx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t629;
    *(uint8_t*)0x7fff001fee76 = t630;
    *(uint8_t*)0x7fff001fee75 = t631;
    *(uint8_t*)0x7fff001fee74 = t632;
    *(uint8_t*)0x7fff001fee73 = t633;
    *(uint8_t*)0x7fff001fee72 = t634;
    *(uint8_t*)0x7fff001fee71 = t635;
    *(uint64_t*)0x7fff001fee70 = v18231;

    // 0x140b270b4: mov qword ptr [rcx + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t636;
    *(uint8_t*)0x7fff001fee8e = t637;
    *(uint8_t*)0x7fff001fee8d = t638;
    *(uint8_t*)0x7fff001fee8c = t639;
    *(uint8_t*)0x7fff001fee8b = t640;
    *(uint8_t*)0x7fff001fee8a = t641;
    *(uint8_t*)0x7fff001fee89 = t642;
    *(uint64_t*)0x7fff001fee88 = v18244;

    // 0x140b270bc: mov qword ptr [rcx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t643;
    *(uint8_t*)0x7fff001feece = t644;
    *(uint8_t*)0x7fff001feecd = t645;
    *(uint8_t*)0x7fff001feecc = t646;
    *(uint8_t*)0x7fff001feecb = t647;
    *(uint8_t*)0x7fff001feeca = t648;
    *(uint8_t*)0x7fff001feec9 = t649;
    *(uint64_t*)0x7fff001feec8 = v18257;

    // 0x140b270ca: mov qword ptr [rcx + 0xd8], r8
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v18270;

    // 0x140b270d8: mov qword ptr [rcx + 0xe0], r8
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v18283;

    // 0x140b270e6: mov qword ptr [rcx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v18296;

    // 0x140b270f6: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b27169: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v18452;

    // 0x140b271eb: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t650;
    *(uint8_t*)0x7fff001fed6e = t651;
    *(uint8_t*)0x7fff001fed6d = t652;
    *(uint8_t*)0x7fff001fed6c = t653;
    *(uint8_t*)0x7fff001fed6b = t654;
    *(uint8_t*)0x7fff001fed6a = t655;
    *(uint8_t*)0x7fff001fed69 = t656;
    *(uint64_t*)0x7fff001fed68 = v18579;

    // 0x140b2727e: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v18737;

    // 0x140b27294: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v18760;

    // 0x140b272c8: mov qword ptr [rax + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0xff;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0xff;
    *(uint8_t*)0x7fff001fef3a = 0xff;
    *(uint8_t*)0x7fff001fef39 = 0xff;
    *(uint64_t*)0x7fff001fef38 = v18546;

    // 0x140b27345: mov qword ptr [rdi + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t657;
    *(uint8_t*)0x7fff001fef46 = t658;
    *(uint8_t*)0x7fff001fef45 = t659;
    *(uint8_t*)0x7fff001fef44 = t660;
    *(uint8_t*)0x7fff001fef43 = t661;
    *(uint8_t*)0x7fff001fef42 = t662;
    *(uint8_t*)0x7fff001fef41 = t663;
    *(uint64_t*)0x7fff001fef40 = v18944;

    // 0x140b27360: mov qword ptr [rdi + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t664;
    *(uint8_t*)0x7fff001fef66 = t665;
    *(uint8_t*)0x7fff001fef65 = t666;
    *(uint8_t*)0x7fff001fef64 = t667;
    *(uint8_t*)0x7fff001fef63 = t668;
    *(uint8_t*)0x7fff001fef62 = t669;
    *(uint8_t*)0x7fff001fef61 = t670;
    *(uint64_t*)0x7fff001fef60 = v18611;

    // 0x140b2736d: mov qword ptr [rdi + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t671;
    *(uint8_t*)0x7fff001fef9e = t672;
    *(uint8_t*)0x7fff001fef9d = t673;
    *(uint8_t*)0x7fff001fef9c = t674;
    *(uint8_t*)0x7fff001fef9b = t675;
    *(uint8_t*)0x7fff001fef9a = t676;
    *(uint8_t*)0x7fff001fef99 = t677;
    *(uint64_t*)0x7fff001fef98 = v18723;

    // 0x140b27389: mov qword ptr [rdi + 0x160], r9
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v19025;

    // 0x140b27390: mov qword ptr [rdi + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v19033;

    // 0x140b273e5: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v19130;

    // 0x140b274b4: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t678;
    *(uint8_t*)0x7fff001fefde = t679;
    *(uint8_t*)0x7fff001fefdd = t680;
    *(uint8_t*)0x7fff001fefdc = t681;
    *(uint8_t*)0x7fff001fefdb = t682;
    *(uint8_t*)0x7fff001fefda = t683;
    *(uint8_t*)0x7fff001fefd9 = t684;
    *(uint64_t*)0x7fff001fefd8 = v19351;

    // 0x14049c9df: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xc9;
    *(uint64_t*)0x7fff001fee38 = 0x14049c9e4;

    // 0x14049c9ec: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x14049c9f0;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t685;
    *(uint8_t*)0x7fff001feff6 = t686;
    *(uint8_t*)0x7fff001feff5 = t687;
    *(uint8_t*)0x7fff001feff4 = t688;
    *(uint8_t*)0x7fff001feff3 = t689;
    *(uint8_t*)0x7fff001feff2 = t690;
    *(uint8_t*)0x7fff001feff1 = t691;
    *(uint64_t*)0x7fff001feff0 = v19558;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t692;
    *(uint8_t*)0x7fff001fefee = t693;
    *(uint8_t*)0x7fff001fefed = t694;
    *(uint8_t*)0x7fff001fefec = t695;
    *(uint8_t*)0x7fff001fefeb = t696;
    *(uint8_t*)0x7fff001fefea = t697;
    *(uint8_t*)0x7fff001fefe9 = t698;
    *(uint64_t*)0x7fff001fefe8 = v19566;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t699;
    *(uint8_t*)0x7fff001fefe6 = t700;
    *(uint8_t*)0x7fff001fefe5 = t701;
    *(uint8_t*)0x7fff001fefe4 = t702;
    *(uint8_t*)0x7fff001fefe3 = t703;
    *(uint8_t*)0x7fff001fefe2 = t704;
    *(uint8_t*)0x7fff001fefe1 = t705;
    *(uint64_t*)0x7fff001fefe0 = v19598;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t706;
    *(uint8_t*)0x7fff001fefde = t707;
    *(uint8_t*)0x7fff001fefdd = t708;
    *(uint8_t*)0x7fff001fefdc = t709;
    *(uint8_t*)0x7fff001fefdb = t710;
    *(uint8_t*)0x7fff001fefda = t711;
    *(uint8_t*)0x7fff001fefd9 = t712;
    *(uint64_t*)0x7fff001fefd8 = v19596;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x2f32310a1eadfed8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
