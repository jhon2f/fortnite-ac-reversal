# Devirtualized pseudocode — chain bdll_1803f2b16

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f2b16` |
| seed | `0x7fd64435c000c376` |
| insns_emulated | `951` |
| expected_insns | `857` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 829 |
| raw mem_writes | 1291 |
| stmts after lifting | 2120 |
| constant-only writes before fold | 1058 |
| constant-only writes after fold  | 1058 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 541 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xec5c8f694bd3cc85
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3112 + v3198)
    t2 = (v3114 + v3198)
    t3 = (v3384 ^ v3380)
    t4 = (v3386 * v3380)
    t5 = (v3397 >> 0x3c)
    t6 = (v3406 >> 0x20)
    t7 = (v3408 >> (zext<64>(extract<7:0>(v3399)) & 0x3f))
    t8 = (v3415 ^ v3393)
    t9 = (v3434 * v3380)
   t10 = (v3447 ^ v3445)
   t11 = (v3451 * v3445)
   t12 = (v3462 >> 0x3c)
   t13 = (v3471 >> 0x20)
   t14 = (v3473 >> (zext<64>(extract<7:0>(v3464)) & 0x3f))
   t15 = (v3480 ^ v3458)
   t16 = (v3496 ^ v3494)
   t17 = (v3498 * v3494)
   t18 = (v3509 >> 0x3c)
   t19 = (v3518 >> 0x20)
   t20 = (v3520 >> (zext<64>(extract<7:0>(v3511)) & 0x3f))
   t21 = (v3487 * v3445)
   t22 = (v3527 ^ v3505)
   t23 = (v3538 * v3494)
   t24 = (v3545 ^ v3534)
   t25 = (v3558 ^ v3556)
   t26 = (v3560 * v3556)
   t27 = (v3571 >> 0x3c)
   t28 = (v3580 >> 0x20)
   t29 = (v3582 >> (zext<64>(extract<7:0>(v3573)) & 0x3f))
   t30 = (v3596 ^ v3549)
   t31 = (v3589 ^ v3567)
   t32 = (v3605 * v3556)
   t33 = (v3612 ^ v3534)
   t34 = (v3623 ^ v3616)
   t35 = (v3441 ^ v3534)
   t36 = (v3706 + v3688)
   t37 = (v3625 | v3598)
   t38 = concat(0x0, ((v3728 == 1) ? 0x1 : 0x0))
   t39 = (v3734 ^ v3732)
   t40 = (v3738 * v3732)
   t41 = (v3749 >> 0x3c)
   t42 = (v3758 >> 0x20)
   t43 = (v3760 >> (zext<64>(extract<7:0>(v3751)) & 0x3f))
   t44 = (v3767 ^ v3745)
   t45 = (v3774 * v3732)
   t46 = (v3781 ^ v3534)
   t47 = concat(0x0, ((v3800 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3806)
   t49 = (v3708 * v3807)
   t50 = (v3970 - v3940)
   t51 = (v3980 + v3940)
   t52 = (v4318 - v4310)
   t53 = (v4328 + v4320)
   t54 = (v4344 ^ v4342)
   t55 = (v4346 * v4342)
   t56 = (v4357 >> 0x3c)
   t57 = (v4366 >> 0x20)
   t58 = (v4368 >> (zext<64>(extract<7:0>(v4359)) & 0x3f))
   t59 = (v4375 ^ v4353)
   t60 = (v4390 * v4342)
   t61 = (v4403 ^ v4401)
   t62 = (v4405 * v4401)
   t63 = (v4416 >> 0x3c)
   t64 = (v4425 >> 0x20)
   t65 = (v4427 >> (zext<64>(extract<7:0>(v4418)) & 0x3f))
   t66 = (v4434 ^ v4412)
   t67 = (v4441 * v4401)
   t68 = (v4397 ^ v4448)
   t69 = (v4459 ^ v4452)
   t70 = (v4470 ^ v4468)
   t71 = (v4472 * v4468)
   t72 = (v4483 >> 0x3c)
   t73 = (v4492 >> 0x20)
   t74 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t75 = (v4501 ^ v4479)
   t76 = (v4508 * v4468)
   t77 = (v4515 ^ v4448)
   t78 = (v4528 ^ v4526)
   t79 = (v4532 * v4526)
   t80 = (v4543 >> 0x3c)
   t81 = (v4552 >> 0x20)
   t82 = (v4554 >> (zext<64>(extract<7:0>(v4545)) & 0x3f))
   t83 = (v4568 ^ v4519)
   t84 = (v4570 | v4461)
   t85 = (v4561 ^ v4539)
   t86 = (v4584 * v4526)
   t87 = (v4591 ^ v4448)
   t88 = (v4602 ^ v4595)
   t89 = (v4624 - v4382)
   t90 = (v4604 | v4577)
   t91 = concat(0x0, ((v4663 == 1) ? 0x1 : 0x0))
   t92 = (v4669 ^ v4667)
   t93 = (v4671 * v4667)
   t94 = (v4682 >> 0x3c)
   t95 = (v4691 >> 0x20)
   t96 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t97 = zext<?>(v4707)
   t98 = (v4700 ^ v4678)
   t99 = (v4726 * v4667)
  t100 = (v4733 ^ v4448)
  t101 = (v4761 - v4382)
  t102 = (v4763 - v4647)
  t103 = (v4821 + v4771)
  t104 = (v4823 * v4708)
  t105 = (v4647 + v4978)
  t106 = (v5006 + v4382)
  t107 = (v5016 - v5008)
  t108 = (v5220 - v4382)
  t109 = (v5227 - v4647)
  t110 = (v5235 - v4978)
  t111 = (v5243 - v5039)
  t112 = (v5259 + v5251)
  t113 = (v5008 + v5269)
  t114 = (v5271 + v5039)
  t115 = (v5287 + v5279)
  t116 = (v5341 * v3034)
  t117 = (v5347 + v5343)
  t118 = (v5359 + v3688)
  t119 = (v5361 * v5369)
  t120 = (v4303 - v5371)
  t121 = (v5394 + v5386)
  t122 = (v5421 + v5269)
  t123 = (v5448 - v5440)
  t124 = (v5460 | v5462)
  t125 = (v5501 * v5369)
  t126 = (v5507 + v5503)
  t127 = (v5503 - v5519)
  t128 = (v5542 + v5534)
  t129 = (v5575 + v5567)
  t130 = (v5609 | v5458)
  t131 = (v5613 | v5620)
  t132 = (v5622 | v5629)
  t133 = (v5658 * v5660)
  t134 = (v5688 * v5686)
  t135 = (v5690 + v5662)
  t136 = (v5682 * v5656)
  t137 = (v5730 ^ v5759)
  t138 = (v5761 + v5738)
  t139 = (v5787 ^ v5759)
  t140 = (v5818 * v5811)
  t141 = (v5811 - v5824)
  t142 = (v5840 * v5369)
  t143 = (v5369 | v5834)
  t144 = (v5894 + v5836)
  t145 = (v5820 - v5896)
  t146 = -(v5927)
  t147 = (v5943 * v5464)
  t148 = (v5967 | v5969)
  t149 = (v5846 | v5969)
  t150 = (v5994 | v5992)
  t151 = (v5567 - v5585)
  t152 = (v6025 + v6017)
  t153 = (v6027 * v4708)
  t154 = (v6017 - v6035)
  t155 = (v6058 + v6050)
  t156 = (v6050 - v6068)
  t157 = (v6091 + v6083)
  t158 = concat(extract<63:8>(v6083), 0xe)
  t159 = (v5887 * v6121)
  t160 = (v5768 - v6123)
  t161 = (v6121 - v6123)
  t162 = (v6139 - v6135)
  t163 = -(v5896)
  t164 = (v6182 - v6190)
  t165 = (v5935 - v6190)
  t166 = (v6215 - v6200)
  t167 = (v5985 * v6235)
  t168 = (v6241 - v6237)
  t169 = (v6235 - v6237)
  t170 = (v6266 - v6251)
  t171 = (v6355 * v6357)
  t172 = (v6357 * v6363)
  t173 = (v6359 + v5713)
  t174 = (v6365 + v5713)
  t175 = (v6369 * v4708)
  t176 = (v6389 + v6385)
  t177 = (v6377 - v6385)
  t178 = (v6407 + v6391)
  t179 = (v6123 + v6447)
  t180 = (v6455 + v6135)
  t181 = (v6492 + v5945)
  t182 = (v6500 + v6200)
  t183 = (v6237 + v6447)
  t184 = (v6535 + v6251)
  t185 = (v6570 | v4215)
  t186 = (v6572 | v6348)
  t187 = (v6586 * v6579)
  t188 = (v6592 + v6588)
  t189 = (v6594 * v3008)
  t190 = (v6299 * v6621)
  t191 = (v6652 * v6654)
  t192 = (v6656 - v6660)
  t193 = (v6670 + v6662)
  t194 = (v6672 * v6680)
  t195 = (v6682 + v6660)
  t196 = (v6654 + v6686)
  t197 = -(v6686)
  t198 = (v6710 + v6694)
  t199 = (v6733 * v6579)
  t200 = (v6739 + v6735)
  t201 = (v6741 * v3047)
  t202 = (v6799 * v6579)
  t203 = (v6805 + v6801)
  t204 = (v6807 * v3073)
  t205 = (v6830 * v6322)
  t206 = (v6836 + v6832)
  t207 = (v6861 * v6579)
  t208 = (v6867 + v6863)
  t209 = (v6869 * v3099)
  t210 = (v6892 - v5421)
  t211 = (v6894 - v6902)
  t212 = (v6914 + v6912)
  t213 = (v6916 * v6680)
  t214 = (v6930 + v6928)
  t215 = (v6940 + v6902)
  t216 = (v6958 + v6956)
  t217 = (v6960 + v6924)
  t218 = (v5842 + v2982)
  t219 = (v7008 + v5519)
  t220 = (v7024 + v5585)
  t221 = (v7032 + v6035)
  t222 = (v7040 + v6068)
  t223 = (v7064 + v7056)
  t224 = (v7066 + v5301)
  t225 = (v7230 * v7228)
  t226 = (v7236 >> 0x20)
  t227 = (v7245 >> 0x3c)
  t228 = (v7238 >> (zext<64>(extract<7:0>(v7247)) & 0x3f))
  t229 = (v7254 ^ v7232)
  t230 = (v7261 * v7228)
  t231 = (v7268 ^ v7116)
  t232 = (v7279 * v7272)
  t233 = (v7285 ^ v7281)
  t234 = (v7294 * v7272)
  t235 = (v7300 ^ v7296)
  t236 = (v7309 * v7272)
  t237 = (v7315 ^ v7311)
  t238 = (v7334 * v7226)
  t239 = extract<127:64>((zext<?>(v7334) * zext<?>(v7226)))
  t240 = extract<63:0>(bvudiv(concat(v7337, v7336), zext<?>(v7224)))
  t241 = extract<63:0>(bvurem(concat(v7337, v7336), zext<?>(v7224)))
  t242 = extract<63:56>(v2059)
  t243 = extract<55:48>(v2059)
  t244 = extract<47:40>(v2059)
  t245 = extract<39:32>(v2059)
  t246 = extract<31:24>(v2059)
  t247 = extract<23:16>(v2059)
  t248 = extract<15:8>(v2059)
  t249 = extract<63:56>(v2050)
  t250 = extract<55:48>(v2050)
  t251 = extract<47:40>(v2050)
  t252 = extract<39:32>(v2050)
  t253 = extract<31:24>(v2050)
  t254 = extract<23:16>(v2050)
  t255 = extract<15:8>(v2050)
  t256 = extract<63:56>(v2056)
  t257 = extract<55:48>(v2056)
  t258 = extract<47:40>(v2056)
  t259 = extract<39:32>(v2056)
  t260 = extract<31:24>(v2056)
  t261 = extract<23:16>(v2056)
  t262 = extract<15:8>(v2056)
  t263 = extract<63:56>(v2048)
  t264 = extract<55:48>(v2048)
  t265 = extract<47:40>(v2048)
  t266 = extract<39:32>(v2048)
  t267 = extract<31:24>(v2048)
  t268 = extract<23:16>(v2048)
  t269 = extract<15:8>(v2048)
  t270 = extract<63:56>(v2049)
  t271 = extract<55:48>(v2049)
  t272 = extract<47:40>(v2049)
  t273 = extract<39:32>(v2049)
  t274 = extract<31:24>(v2049)
  t275 = extract<23:16>(v2049)
  t276 = extract<15:8>(v2049)
  t277 = extract<63:56>(v2055)
  t278 = extract<55:48>(v2055)
  t279 = extract<47:40>(v2055)
  t280 = extract<39:32>(v2055)
  t281 = extract<31:24>(v2055)
  t282 = extract<23:16>(v2055)
  t283 = extract<15:8>(v2055)
  t284 = extract<63:56>(v2054)
  t285 = extract<55:48>(v2054)
  t286 = extract<47:40>(v2054)
  t287 = extract<39:32>(v2054)
  t288 = extract<31:24>(v2054)
  t289 = extract<23:16>(v2054)
  t290 = extract<15:8>(v2054)
  t291 = extract<63:56>(v2051)
  t292 = extract<55:48>(v2051)
  t293 = extract<47:40>(v2051)
  t294 = extract<39:32>(v2051)
  t295 = extract<31:24>(v2051)
  t296 = extract<23:16>(v2051)
  t297 = extract<15:8>(v2051)
  t298 = extract<63:56>(v2247)
  t299 = extract<55:48>(v2247)
  t300 = extract<47:40>(v2247)
  t301 = extract<39:32>(v2247)
  t302 = extract<31:24>(v2247)
  t303 = extract<23:16>(v2247)
  t304 = extract<15:8>(v2247)
  t305 = extract<63:56>(v2058)
  t306 = extract<55:48>(v2058)
  t307 = extract<47:40>(v2058)
  t308 = extract<39:32>(v2058)
  t309 = extract<31:24>(v2058)
  t310 = extract<23:16>(v2058)
  t311 = extract<15:8>(v2058)
  t312 = extract<63:56>(v2053)
  t313 = extract<55:48>(v2053)
  t314 = extract<47:40>(v2053)
  t315 = extract<39:32>(v2053)
  t316 = extract<31:24>(v2053)
  t317 = extract<23:16>(v2053)
  t318 = extract<15:8>(v2053)
  t319 = extract<63:56>(v2057)
  t320 = extract<55:48>(v2057)
  t321 = extract<47:40>(v2057)
  t322 = extract<39:32>(v2057)
  t323 = extract<31:24>(v2057)
  t324 = extract<23:16>(v2057)
  t325 = extract<15:8>(v2057)
  t326 = extract<63:56>(v2805)
  t327 = extract<55:48>(v2805)
  t328 = extract<47:40>(v2805)
  t329 = extract<39:32>(v2805)
  t330 = extract<31:24>(v2805)
  t331 = extract<23:16>(v2805)
  t332 = extract<15:8>(v2805)
  t333 = extract<63:56>(v2995)
  t334 = extract<55:48>(v2995)
  t335 = extract<47:40>(v2995)
  t336 = extract<39:32>(v2995)
  t337 = extract<31:24>(v2995)
  t338 = extract<23:16>(v2995)
  t339 = extract<15:8>(v2995)
  t340 = extract<63:56>(v3008)
  t341 = extract<55:48>(v3008)
  t342 = extract<47:40>(v3008)
  t343 = extract<39:32>(v3008)
  t344 = extract<31:24>(v3008)
  t345 = extract<23:16>(v3008)
  t346 = extract<15:8>(v3008)
  t347 = extract<63:56>(v3021)
  t348 = extract<55:48>(v3021)
  t349 = extract<47:40>(v3021)
  t350 = extract<39:32>(v3021)
  t351 = extract<31:24>(v3021)
  t352 = extract<23:16>(v3021)
  t353 = extract<15:8>(v3021)
  t354 = extract<63:56>(v3034)
  t355 = extract<55:48>(v3034)
  t356 = extract<47:40>(v3034)
  t357 = extract<39:32>(v3034)
  t358 = extract<31:24>(v3034)
  t359 = extract<23:16>(v3034)
  t360 = extract<15:8>(v3034)
  t361 = extract<63:56>(v3060)
  t362 = extract<55:48>(v3060)
  t363 = extract<47:40>(v3060)
  t364 = extract<39:32>(v3060)
  t365 = extract<31:24>(v3060)
  t366 = extract<23:16>(v3060)
  t367 = extract<15:8>(v3060)
  t368 = extract<63:56>(v3073)
  t369 = extract<55:48>(v3073)
  t370 = extract<47:40>(v3073)
  t371 = extract<39:32>(v3073)
  t372 = extract<31:24>(v3073)
  t373 = extract<23:16>(v3073)
  t374 = extract<15:8>(v3073)
  t375 = extract<63:56>(v3099)
  t376 = extract<55:48>(v3099)
  t377 = extract<47:40>(v3099)
  t378 = extract<39:32>(v3099)
  t379 = extract<31:24>(v3099)
  t380 = extract<23:16>(v3099)
  t381 = extract<15:8>(v3099)
  t382 = extract<63:56>(v3217)
  t383 = extract<55:48>(v3217)
  t384 = extract<47:40>(v3217)
  t385 = extract<39:32>(v3217)
  t386 = extract<31:24>(v3217)
  t387 = extract<23:16>(v3217)
  t388 = extract<15:8>(v3217)
  t389 = extract<63:56>(v3236)
  t390 = extract<55:48>(v3236)
  t391 = extract<47:40>(v3236)
  t392 = extract<39:32>(v3236)
  t393 = extract<31:24>(v3236)
  t394 = extract<23:16>(v3236)
  t395 = extract<15:8>(v3236)
  t396 = extract<63:56>(v3688)
  t397 = extract<55:48>(v3688)
  t398 = extract<47:40>(v3688)
  t399 = extract<39:32>(v3688)
  t400 = extract<31:24>(v3688)
  t401 = extract<23:16>(v3688)
  t402 = extract<15:8>(v3688)
  t403 = (v3785 - v3792)
  t404 = (extract<31:0>(v3804) & extract<31:0>(v3730))
  t405 = extract<63:56>(v3807)
  t406 = extract<55:48>(v3807)
  t407 = extract<47:40>(v3807)
  t408 = extract<39:32>(v3807)
  t409 = extract<31:24>(v3806)
  t410 = extract<23:16>(v3806)
  t411 = extract<15:8>(v3806)
  t412 = extract<63:56>(v4062)
  t413 = extract<55:48>(v4062)
  t414 = extract<47:40>(v4062)
  t415 = extract<39:32>(v4062)
  t416 = extract<31:24>(v4062)
  t417 = extract<23:16>(v4062)
  t418 = extract<15:8>(v4062)
  t419 = (0x1 & extract<31:0>(v4665))
  t420 = extract<63:56>(v4708)
  t421 = extract<55:48>(v4708)
  t422 = extract<47:40>(v4708)
  t423 = extract<39:32>(v4708)
  t424 = extract<31:24>(v4707)
  t425 = extract<23:16>(v4707)
  t426 = extract<15:8>(v4707)
  t427 = extract<63:56>(v4737)
  t428 = extract<55:48>(v4737)
  t429 = extract<47:40>(v4737)
  t430 = extract<39:32>(v4737)
  t431 = extract<31:24>(v4737)
  t432 = extract<23:16>(v4737)
  t433 = extract<15:8>(v4737)
  t434 = extract<63:56>(v5301)
  t435 = extract<55:48>(v5301)
  t436 = extract<47:40>(v5301)
  t437 = extract<39:32>(v5301)
  t438 = extract<31:24>(v5301)
  t439 = extract<23:16>(v5301)
  t440 = extract<15:8>(v5301)
  t441 = extract<63:56>(v5371)
  t442 = extract<55:48>(v5371)
  t443 = extract<47:40>(v5371)
  t444 = extract<39:32>(v5371)
  t445 = extract<31:24>(v5371)
  t446 = extract<23:16>(v5371)
  t447 = extract<15:8>(v5371)
  t448 = extract<63:56>(v5421)
  t449 = extract<55:48>(v5421)
  t450 = extract<47:40>(v5421)
  t451 = extract<39:32>(v5421)
  t452 = extract<31:24>(v5421)
  t453 = extract<23:16>(v5421)
  t454 = extract<15:8>(v5421)
  t455 = extract<63:56>(v5471)
  t456 = extract<55:48>(v5471)
  t457 = extract<47:40>(v5471)
  t458 = extract<39:32>(v5471)
  t459 = extract<31:24>(v5471)
  t460 = extract<23:16>(v5471)
  t461 = extract<15:8>(v5471)
  t462 = extract<63:56>(v5486)
  t463 = extract<55:48>(v5486)
  t464 = extract<47:40>(v5486)
  t465 = extract<39:32>(v5486)
  t466 = extract<31:24>(v5486)
  t467 = extract<23:16>(v5486)
  t468 = extract<15:8>(v5486)
  t469 = extract<63:56>(v5519)
  t470 = extract<55:48>(v5519)
  t471 = extract<47:40>(v5519)
  t472 = extract<39:32>(v5519)
  t473 = extract<31:24>(v5519)
  t474 = extract<23:16>(v5519)
  t475 = extract<15:8>(v5519)
  t476 = extract<63:56>(v5585)
  t477 = extract<55:48>(v5585)
  t478 = extract<47:40>(v5585)
  t479 = extract<39:32>(v5585)
  t480 = extract<31:24>(v5585)
  t481 = extract<23:16>(v5585)
  t482 = extract<15:8>(v5585)
  t483 = extract<63:56>(v5631)
  t484 = extract<55:48>(v5631)
  t485 = extract<47:40>(v5631)
  t486 = extract<39:32>(v5631)
  t487 = extract<31:24>(v5631)
  t488 = extract<23:16>(v5631)
  t489 = extract<15:8>(v5631)
  t490 = extract<63:56>(v5694)
  t491 = extract<55:48>(v5694)
  t492 = extract<47:40>(v5694)
  t493 = extract<39:32>(v5694)
  t494 = extract<31:24>(v5694)
  t495 = extract<23:16>(v5694)
  t496 = extract<15:8>(v5694)
  t497 = extract<63:56>(v5896)
  t498 = extract<55:48>(v5896)
  t499 = extract<47:40>(v5896)
  t500 = extract<39:32>(v5896)
  t501 = extract<31:24>(v5896)
  t502 = extract<23:16>(v5896)
  t503 = extract<15:8>(v5896)
  t504 = extract<63:56>(v5945)
  t505 = extract<55:48>(v5945)
  t506 = extract<47:40>(v5945)
  t507 = extract<39:32>(v5945)
  t508 = extract<31:24>(v5945)
  t509 = extract<23:16>(v5945)
  t510 = extract<15:8>(v5945)
  t511 = extract<63:56>(v6035)
  t512 = extract<55:48>(v6035)
  t513 = extract<47:40>(v6035)
  t514 = extract<39:32>(v6035)
  t515 = extract<31:24>(v6035)
  t516 = extract<23:16>(v6035)
  t517 = extract<15:8>(v6035)
  t518 = extract<63:56>(v6068)
  t519 = extract<55:48>(v6068)
  t520 = extract<47:40>(v6068)
  t521 = extract<39:32>(v6068)
  t522 = extract<31:24>(v6068)
  t523 = extract<23:16>(v6068)
  t524 = extract<15:8>(v6068)
  t525 = extract<63:56>(v6093)
  t526 = extract<55:48>(v6093)
  t527 = extract<47:40>(v6093)
  t528 = extract<39:32>(v6093)
  t529 = extract<31:24>(v6093)
  t530 = extract<23:16>(v6093)
  t531 = extract<15:8>(v6093)
  t532 = extract<63:56>(v6200)
  t533 = extract<55:48>(v6200)
  t534 = extract<47:40>(v6200)
  t535 = extract<39:32>(v6200)
  t536 = extract<31:24>(v6200)
  t537 = extract<23:16>(v6200)
  t538 = extract<15:8>(v6200)
  t539 = extract<63:56>(v6251)
  t540 = extract<55:48>(v6251)
  t541 = extract<47:40>(v6251)
  t542 = extract<39:32>(v6251)
  t543 = extract<31:24>(v6251)
  t544 = extract<23:16>(v6251)
  t545 = extract<15:8>(v6251)
  t546 = extract<63:56>(v6421)
  t547 = extract<55:48>(v6421)
  t548 = extract<47:40>(v6421)
  t549 = extract<39:32>(v6421)
  t550 = extract<31:24>(v6421)
  t551 = extract<23:16>(v6421)
  t552 = extract<15:8>(v6421)
  t553 = extract<63:56>(v6411)
  t554 = extract<55:48>(v6411)
  t555 = extract<47:40>(v6411)
  t556 = extract<39:32>(v6411)
  t557 = extract<31:24>(v6411)
  t558 = extract<23:16>(v6411)
  t559 = extract<15:8>(v6411)
  t560 = extract<63:56>(v6471)
  t561 = extract<55:48>(v6471)
  t562 = extract<47:40>(v6471)
  t563 = extract<39:32>(v6471)
  t564 = extract<31:24>(v6471)
  t565 = extract<23:16>(v6471)
  t566 = extract<15:8>(v6471)
  t567 = extract<63:56>(v6516)
  t568 = extract<55:48>(v6516)
  t569 = extract<47:40>(v6516)
  t570 = extract<39:32>(v6516)
  t571 = extract<31:24>(v6516)
  t572 = extract<23:16>(v6516)
  t573 = extract<15:8>(v6516)
  t574 = extract<63:56>(v6551)
  t575 = extract<55:48>(v6551)
  t576 = extract<47:40>(v6551)
  t577 = extract<39:32>(v6551)
  t578 = extract<31:24>(v6551)
  t579 = extract<23:16>(v6551)
  t580 = extract<15:8>(v6551)
  t581 = extract<63:56>(v6602)
  t582 = extract<55:48>(v6602)
  t583 = extract<47:40>(v6602)
  t584 = extract<39:32>(v6602)
  t585 = extract<31:24>(v6602)
  t586 = extract<23:16>(v6602)
  t587 = extract<15:8>(v6602)
  t588 = extract<63:56>(v6633)
  t589 = extract<55:48>(v6633)
  t590 = extract<47:40>(v6633)
  t591 = extract<39:32>(v6633)
  t592 = extract<31:24>(v6633)
  t593 = extract<23:16>(v6633)
  t594 = extract<15:8>(v6633)
  t595 = extract<63:56>(v6714)
  t596 = extract<55:48>(v6714)
  t597 = extract<47:40>(v6714)
  t598 = extract<39:32>(v6714)
  t599 = extract<31:24>(v6714)
  t600 = extract<23:16>(v6714)
  t601 = extract<15:8>(v6714)
  t602 = extract<63:56>(v6749)
  t603 = extract<55:48>(v6749)
  t604 = extract<47:40>(v6749)
  t605 = extract<39:32>(v6749)
  t606 = extract<31:24>(v6749)
  t607 = extract<23:16>(v6749)
  t608 = extract<15:8>(v6749)
  t609 = extract<63:56>(v6815)
  t610 = extract<55:48>(v6815)
  t611 = extract<47:40>(v6815)
  t612 = extract<39:32>(v6815)
  t613 = extract<31:24>(v6815)
  t614 = extract<23:16>(v6815)
  t615 = extract<15:8>(v6815)
  t616 = extract<63:56>(v6877)
  t617 = extract<55:48>(v6877)
  t618 = extract<47:40>(v6877)
  t619 = extract<39:32>(v6877)
  t620 = extract<31:24>(v6877)
  t621 = extract<23:16>(v6877)
  t622 = extract<15:8>(v6877)
  t623 = extract<63:56>(v6968)
  t624 = extract<55:48>(v6968)
  t625 = extract<47:40>(v6968)
  t626 = extract<39:32>(v6968)
  t627 = extract<31:24>(v6968)
  t628 = extract<23:16>(v6968)
  t629 = extract<15:8>(v6968)
  t630 = extract<63:56>(v7110)
  t631 = extract<55:48>(v7110)
  t632 = extract<47:40>(v7110)
  t633 = extract<39:32>(v7110)
  t634 = extract<31:24>(v7110)
  t635 = extract<23:16>(v7110)
  t636 = extract<15:8>(v7110)
  t637 = extract<63:56>(v7144)
  t638 = extract<55:48>(v7144)
  t639 = extract<47:40>(v7144)
  t640 = extract<39:32>(v7144)
  t641 = extract<31:24>(v7144)
  t642 = extract<23:16>(v7144)
  t643 = extract<15:8>(v7144)
  t644 = (v7302 & v7287)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811fca12: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d61732: mov rbp, rsp
    rbp = v2770;

    // 0x180d6173c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d61747: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180d61753: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180d6175b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180d617bb: mov rdx, rdi
    rdx = v2917;

    // 0x180d617be: mov r14, rdi
    r14 = v2917;

    // 0x180d617c4: mov rdi, rdx
    rdi = v2923;

    // 0x180d617e1: imul r9, r8
    r9 = v2943;

    // 0x180d617eb: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x180d617f7: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x180d61800: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x180d6180f: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x180d6181e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180d6183c: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x180d6184b: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x180d6185a: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180d61869: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x180d61878: mov rbx, qword ptr [r12 + 0x38]
    rbx = v2050;

    // 0x180d6187d: mov r11, qword ptr [r12 + 0x80]
    r11 = v2049;

    // 0x180d618b0: imul rcx, r8
    rcx = v3148;

    // 0x180d618df: add rbx, rcx
    rbx = t1;

    // 0x180d618e9: add r11, rcx
    r11 = t2;

    // 0x180d6191b: mov rcx, r9
    rcx = v2982;

    // 0x180d61975: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2805;

    // 0x180d6197c: mov r11, rbx
    r11 = v3382;

    // 0x180d6197f: xor r11, r10
    r11 = t3;

    // 0x180d61982: imul r11, r10
    r11 = t4;

    // 0x180d61986: mov rcx, r11
    rcx = v3393;

    // 0x180d61989: shr rcx, 0x3c
    rcx = t5;

    // 0x180d6198d: mov r9, r11
    r9 = v3393;

    // 0x180d61990: shr r9, 0x20
    r9 = t6;

    // 0x180d61994: shr r9, cl
    r9 = t7;

    // 0x180d619a4: mov rdx, rcx
    rdx = v3424;

    // 0x180d619a7: xor r9, r11
    r9 = t8;

    // 0x180d619aa: imul r9, r10
    r9 = t9;

    // 0x180d619b8: mov r11, rbx
    r11 = v3382;

    // 0x180d619bb: mov r15, rbx
    r15 = v3382;

    // 0x180d619be: xor r11, r8
    r11 = t10;

    // 0x180d619c1: imul r11, r8
    r11 = t11;

    // 0x180d619c5: mov rcx, r11
    rcx = v3458;

    // 0x180d619c8: shr rcx, 0x3c
    rcx = t12;

    // 0x180d619cc: mov r10, r11
    r10 = v3458;

    // 0x180d619cf: shr r10, 0x20
    r10 = t13;

    // 0x180d619d3: shr r10, cl
    r10 = t14;

    // 0x180d619d6: xor r10, r11
    r10 = t15;

    // 0x180d619e3: mov r14, r15
    r14 = v3449;

    // 0x180d619e6: xor r14, rbx
    r14 = t16;

    // 0x180d619e9: imul r14, rbx
    r14 = t17;

    // 0x180d619ed: mov rcx, r14
    rcx = v3505;

    // 0x180d619f0: shr rcx, 0x3c
    rcx = t18;

    // 0x180d619f4: mov r11, r14
    r11 = v3505;

    // 0x180d619f7: shr r11, 0x20
    r11 = t19;

    // 0x180d619fb: shr r11, cl
    r11 = t20;

    // 0x180d619fe: imul r10, r8
    r10 = t21;

    // 0x180d61a02: xor r11, r14
    r11 = t22;

    // 0x180d61a05: imul r11, rbx
    r11 = t23;

    // 0x180d61a09: xor r11, r10
    r11 = t24;

    // 0x180d61a16: mov rbx, r15
    rbx = v3449;

    // 0x180d61a19: xor rbx, r8
    rbx = t25;

    // 0x180d61a1c: imul rbx, r8
    rbx = t26;

    // 0x180d61a20: mov rcx, rbx
    rcx = v3567;

    // 0x180d61a23: shr rcx, 0x3c
    rcx = t27;

    // 0x180d61a27: mov r14, rbx
    r14 = v3567;

    // 0x180d61a2a: shr r14, 0x20
    r14 = t28;

    // 0x180d61a2e: shr r14, cl
    r14 = t29;

    // 0x180d61a3b: xor rcx, r11
    rcx = t30;

    // 0x180d61a3e: xor r14, rbx
    r14 = t31;

    // 0x180d61a41: imul r14, r8
    r14 = t32;

    // 0x180d61a45: xor r14, r10
    r14 = t33;

    // 0x180d61a52: xor r11, r14
    r11 = t34;

    // 0x180d61a59: imul r13, rsi
    r13 = v3328;

    // 0x180d61a61: imul rax, rsi
    rax = v3355;

    // 0x180d61a69: imul rdx, rsi
    rdx = v3432;

    // 0x180d61a71: xor r9, r10
    r9 = t35;

    // 0x180d61a82: add r8, r9
    r8 = t36;

    // 0x180d61a87: or r11, rcx
    r11 = t37;

    // 0x180d61a8a: sete bl
    rbx = t38;

    // 0x180d61a97: mov r14, r15
    r14 = v3449;

    // 0x180d61a9a: mov r13, r15
    r13 = v3449;

    // 0x180d61a9d: xor r14, r11
    r14 = t39;

    // 0x180d61aa0: imul r14, r11
    r14 = t40;

    // 0x180d61aa4: mov rcx, r14
    rcx = v3745;

    // 0x180d61aa7: shr rcx, 0x3c
    rcx = t41;

    // 0x180d61aab: mov r15, r14
    r15 = v3745;

    // 0x180d61aae: shr r15, 0x20
    r15 = t42;

    // 0x180d61ab2: shr r15, cl
    r15 = t43;

    // 0x180d61ab5: xor r15, r14
    r15 = t44;

    // 0x180d61ab8: imul r15, r11
    r15 = t45;

    // 0x180d61abc: xor r15, r10
    r15 = t46;

    // 0x180d61ad1: sete al
    rax = t47;

    // 0x180d61ad4: and eax, ebx
    rax = t48;

    // 0x180d61ae7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3086;

    // 0x180d61aee: mov r14, rdx
    r14 = v3827;

    // 0x180d61af1: xor r14, r10
    r14 = v3825;

    // 0x180d61af8: mov rcx, r14
    rcx = v3838;

    // 0x180d61aff: mov rbx, r14
    rbx = v3838;

    // 0x180d61b1a: mov r12, rdx
    r12 = v3827;

    // 0x180d61b1d: xor r12, r15
    r12 = v3867;

    // 0x180d61b24: mov rcx, r12
    rcx = v3889;

    // 0x180d61b2b: mov r11, r12
    r11 = v3889;

    // 0x180d61b43: imul r8, rax
    r8 = t49;

    // 0x180d61b47: mov rax, qword ptr [rbp - 0x10]
    rax = v2820;

    // 0x180d61b66: sub r10, r8
    r10 = t50;

    // 0x180d61b69: imul r10, rax
    r10 = v3972;

    // 0x180d61b90: mov r15, rdx
    r15 = v3827;

    // 0x180d61b93: xor r15, rbx
    r15 = v4020;

    // 0x180d61b9a: mov rcx, r15
    rcx = v4031;

    // 0x180d61ba1: mov r12, r15
    r12 = v4031;

    // 0x180d61bb5: mov rax, qword ptr [rbp - 0x90]
    rax = v3034;

    // 0x180d61bf0: mov rax, rdx
    rax = v3827;

    // 0x180d61bf3: mov r14, rdx
    r14 = v3827;

    // 0x180d61bf6: xor r14, rdi
    r14 = v4131;

    // 0x180d61bfd: mov rcx, r14
    rcx = v4144;

    // 0x180d61c04: mov r15, r14
    r15 = v4144;

    // 0x180d61c4d: mov rbx, rax
    rbx = v4133;

    // 0x180d61c50: xor rbx, rsi
    rbx = v4252;

    // 0x180d61c57: mov rcx, rbx
    rcx = v4263;

    // 0x180d61c5e: mov r9, rbx
    r9 = v4263;

    // 0x180d61c72: add r10, r8
    r10 = t51;

    // 0x180d61c75: mov rcx, r9
    rcx = v4303;

    // 0x180d61c78: sub rcx, r10
    rcx = t52;

    // 0x180d61c85: add r8, rcx
    r8 = t53;

    // 0x180d61c96: mov rbx, r13
    rbx = v3736;

    // 0x180d61c99: xor rbx, rsi
    rbx = t54;

    // 0x180d61c9c: imul rbx, rsi
    rbx = t55;

    // 0x180d61ca0: mov rcx, rbx
    rcx = v4353;

    // 0x180d61ca3: shr rcx, 0x3c
    rcx = t56;

    // 0x180d61ca7: mov r11, rbx
    r11 = v4353;

    // 0x180d61caa: shr r11, 0x20
    r11 = t57;

    // 0x180d61cae: shr r11, cl
    r11 = t58;

    // 0x180d61cb1: add r8, r10
    r8 = v4310;

    // 0x180d61cb4: xor r11, rbx
    r11 = t59;

    // 0x180d61cb7: imul r11, rsi
    r11 = t60;

    // 0x180d61cc5: mov rbx, r13
    rbx = v3736;

    // 0x180d61cc8: xor rbx, rsi
    rbx = t61;

    // 0x180d61ccb: imul rbx, rsi
    rbx = t62;

    // 0x180d61ccf: mov rcx, rbx
    rcx = v4412;

    // 0x180d61cd2: shr rcx, 0x3c
    rcx = t63;

    // 0x180d61cd6: mov r10, rbx
    r10 = v4412;

    // 0x180d61cd9: shr r10, 0x20
    r10 = t64;

    // 0x180d61cdd: shr r10, cl
    r10 = t65;

    // 0x180d61ce0: xor r10, rbx
    r10 = t66;

    // 0x180d61ce3: imul r10, rsi
    r10 = t67;

    // 0x180d61ce7: xor r11, r10
    r11 = t68;

    // 0x180d61cf4: xor rsi, r11
    rsi = t69;

    // 0x180d61d01: mov r14, r13
    r14 = v3736;

    // 0x180d61d04: xor r14, rbx
    r14 = t70;

    // 0x180d61d07: imul r14, rbx
    r14 = t71;

    // 0x180d61d0b: mov rcx, r14
    rcx = v4479;

    // 0x180d61d0e: shr rcx, 0x3c
    rcx = t72;

    // 0x180d61d12: mov r11, r14
    r11 = v4479;

    // 0x180d61d15: shr r11, 0x20
    r11 = t73;

    // 0x180d61d19: shr r11, cl
    r11 = t74;

    // 0x180d61d1c: xor r11, r14
    r11 = t75;

    // 0x180d61d1f: imul r11, rbx
    r11 = t76;

    // 0x180d61d23: xor r11, r10
    r11 = t77;

    // 0x180d61d30: mov r14, r13
    r14 = v3736;

    // 0x180d61d33: mov rax, r13
    rax = v3736;

    // 0x180d61d36: xor r14, rbx
    r14 = t78;

    // 0x180d61d39: imul r14, rbx
    r14 = t79;

    // 0x180d61d3d: mov rcx, r14
    rcx = v4539;

    // 0x180d61d40: shr rcx, 0x3c
    rcx = t80;

    // 0x180d61d44: mov r15, r14
    r15 = v4539;

    // 0x180d61d47: shr r15, 0x20
    r15 = t81;

    // 0x180d61d4b: shr r15, cl
    r15 = t82;

    // 0x180d61d58: xor rcx, r11
    rcx = t83;

    // 0x180d61d5b: or rcx, rsi
    rcx = t84;

    // 0x180d61d5e: xor r15, r14
    r15 = t85;

    // 0x180d61d61: imul r15, rbx
    r15 = t86;

    // 0x180d61d65: xor r15, r10
    r15 = t87;

    // 0x180d61d72: xor r11, r15
    r11 = t88;

    // 0x180d61d75: mov r13, qword ptr [rbp - 0x18]
    r13 = v2848;

    // 0x180d61d7c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2820;

    // 0x180d61d8d: sub rdi, r8
    rdi = t89;

    // 0x180d61d97: imul rdi, rdx
    rdi = v4626;

    // 0x180d61d9d: or r11, rcx
    r11 = t90;

    // 0x180d61da0: sete bl
    rbx = t91;

    // 0x180d61dad: mov r14, rax
    r14 = v4530;

    // 0x180d61db0: xor r14, r11
    r14 = t92;

    // 0x180d61db3: imul r14, r11
    r14 = t93;

    // 0x180d61db7: mov rcx, r14
    rcx = v4678;

    // 0x180d61dba: shr rcx, 0x3c
    rcx = t94;

    // 0x180d61dbe: mov rax, r14
    rax = v4678;

    // 0x180d61dc1: shr rax, 0x20
    rax = t95;

    // 0x180d61dc5: shr rax, cl
    rax = t96;

    // 0x180d61dc8: and r13d, ebx
    r13 = t97;

    // 0x180d61dcf: xor rax, r14
    rax = t98;

    // 0x180d61dd2: imul rax, r11
    rax = t99;

    // 0x180d61dd6: xor rax, r10
    rax = t100;

    // 0x180d61de7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3643;

    // 0x180d61def: mov r10, rax
    r10 = v4737;

    // 0x180d61df2: sub r10, r8
    r10 = t101;

    // 0x180d61df5: sub r10, rdi
    r10 = t102;

    // 0x180d61e02: mov rax, rcx
    rax = v4759;

    // 0x180d61e05: mov r14, rcx
    r14 = v4759;

    // 0x180d61e08: xor r14, rbx
    r14 = v4779;

    // 0x180d61e0f: mov rcx, r14
    rcx = v4792;

    // 0x180d61e16: mov r11, r14
    r11 = v4792;

    // 0x180d61e2a: add rdx, r10
    rdx = t103;

    // 0x180d61e3e: mov r14, rax
    r14 = v4781;

    // 0x180d61e41: xor r14, rbx
    r14 = v4842;

    // 0x180d61e48: mov rcx, r14
    rcx = v4853;

    // 0x180d61e4f: mov r10, r14
    r10 = v4853;

    // 0x180d61e6d: mov r14, rax
    r14 = v4781;

    // 0x180d61e70: mov r12, rax
    r12 = v4781;

    // 0x180d61e73: xor r14, rbx
    r14 = v4900;

    // 0x180d61e7a: mov rcx, r14
    rcx = v4913;

    // 0x180d61e81: mov r15, r14
    r15 = v4913;

    // 0x180d61eaf: imul rdx, r13
    rdx = t104;

    // 0x180d61ebd: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3297;

    // 0x180d61ec4: lea r11, [rdi + rdx]
    r11 = t105;

    // 0x180d61ec8: add r11, r8
    r11 = t106;

    // 0x180d61ed5: sub rbx, r11
    rbx = t107;

    // 0x180d61ee3: imul rbx, rax
    rbx = v5018;

    // 0x180d61efb: mov r15, r12
    r15 = v4904;

    // 0x180d61efe: mov r13, r12
    r13 = v4904;

    // 0x180d61f05: xor r15, rax
    r15 = v5059;

    // 0x180d61f0c: mov rcx, r15
    rcx = v5083;

    // 0x180d61f13: mov r12, r15
    r12 = v5083;

    // 0x180d61f44: mov r15, r13
    r15 = v5063;

    // 0x180d61f47: xor r15, rax
    r15 = v5149;

    // 0x180d61f4e: mov rcx, r15
    rcx = v5160;

    // 0x180d61f55: mov r12, r15
    r12 = v5160;

    // 0x180d61f76: sub r12, r8
    r12 = t108;

    // 0x180d61f79: sub r12, rdi
    r12 = t109;

    // 0x180d61f7c: sub r12, rdx
    r12 = t110;

    // 0x180d61f7f: sub r12, rbx
    r12 = t111;

    // 0x180d61f8c: add rax, r12
    rax = t112;

    // 0x180d61f8f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2792;

    // 0x180d61f96: add r11, rdi
    r11 = t113;

    // 0x180d61f99: add r11, rbx
    r11 = t114;

    // 0x180d61fa6: add rcx, r11
    rcx = t115;

    // 0x180d61fad: add rcx, rax
    rcx = v5289;

    // 0x180d61fbb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3658;

    // 0x180d61fc7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3673;

    // 0x180d61fd9: imul rax, qword ptr [rbp - 0x90]
    rax = t116;

    // 0x180d61feb: add rcx, rax
    rcx = t117;

    // 0x180d61fee: mov rsi, rcx
    rsi = v5349;

    // 0x180d61ffb: add rax, qword ptr [rbp - 0x38]
    rax = t118;

    // 0x180d61fff: mov r12, qword ptr [rbp - 0x108]
    r12 = v3807;

    // 0x180d62006: imul rax, r12
    rax = t119;

    // 0x180d62011: sub r9, rax
    r9 = t120;

    // 0x180d6201e: add rdx, r9
    rdx = t121;

    // 0x180d62021: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4234;

    // 0x180d6202d: add rax, rdx
    rax = v5371;

    // 0x180d62037: add rax, rdi
    rax = t122;

    // 0x180d62044: sub rdi, rax
    rdi = t123;

    // 0x180d62047: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4708;

    // 0x180d6204b: mov r14, rdx
    r14 = v5458;

    // 0x180d6204e: mov rax, qword ptr [rbp - 0x68]
    rax = v4634;

    // 0x180d62052: or r14, rax
    r14 = t124;

    // 0x180d62055: imul rsi, rax
    rsi = v5357;

    // 0x180d62060: imul rdi, rax
    rdi = v5450;

    // 0x180d62075: imul rbx, r12
    rbx = t125;

    // 0x180d62083: add rsi, rbx
    rsi = t126;

    // 0x180d62086: mov r10, qword ptr [rbp - 0x118]
    r10 = v3957;

    // 0x180d6208d: imul rsi, r10
    rsi = v5509;

    // 0x180d62098: sub rbx, rsi
    rbx = t127;

    // 0x180d620a5: add rsi, rbx
    rsi = t128;

    // 0x180d620b3: sub rbx, rsi
    rbx = v5534;

    // 0x180d620c0: add rcx, rbx
    rcx = t129;

    // 0x180d620c3: imul rcx, rax
    rcx = v5577;

    // 0x180d620cb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2904;

    // 0x180d620d5: mov r13, rsi
    r13 = v5609;

    // 0x180d620d8: or rsi, rdx
    rsi = t130;

    // 0x180d620db: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4109;

    // 0x180d620df: or rsi, rcx
    rsi = t131;

    // 0x180d620e2: mov rax, qword ptr [rbp - 0x20]
    rax = v4007;

    // 0x180d620e6: or rsi, rax
    rsi = t132;

    // 0x180d620ed: or rax, rcx
    rax = v5629;

    // 0x180d620fe: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2805;

    // 0x180d62105: imul rsi, rdx
    rsi = t133;

    // 0x180d62109: mov r8, qword ptr [rbp - 0x50]
    r8 = v4215;

    // 0x180d6210d: or r13, r8
    r13 = v5611;

    // 0x180d62110: or r13, rax
    r13 = v5668;

    // 0x180d62113: imul r13, rdx
    r13 = v5660;

    // 0x180d62121: mov rdx, r13
    rdx = v5682;

    // 0x180d62124: imul rdx, r9
    rdx = t134;

    // 0x180d62128: add rdx, rsi
    rdx = t135;

    // 0x180d6212f: imul r13, rcx
    r13 = t136;

    // 0x180d6213d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2820;

    // 0x180d62151: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3198;

    // 0x180d62155: add r11, rcx
    r11 = v5738;

    // 0x180d6215c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3073;

    // 0x180d62163: xor r9, rdx
    r9 = t137;

    // 0x180d62166: add r9, rcx
    r9 = t138;

    // 0x180d6218b: xor rsi, rdx
    rsi = t139;

    // 0x180d62198: imul r15, rsi
    r15 = t140;

    // 0x180d6219c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2995;

    // 0x180d621a0: sub rsi, rcx
    rsi = t141;

    // 0x180d621a3: mov rax, r10
    rax = v5517;

    // 0x180d621a6: imul rsi, r10
    rsi = v5826;

    // 0x180d621b4: imul r10, r12
    r10 = t142;

    // 0x180d621b8: or r12, rax
    r12 = t143;

    // 0x180d621ca: mov r8, qword ptr [rbp - 0x48]
    r8 = v4234;

    // 0x180d621ce: or rdx, r8
    rdx = v5878;

    // 0x180d621d1: or rdx, r14
    rdx = v5464;

    // 0x180d621d4: mov rax, rcx
    rax = v5824;

    // 0x180d621d7: add rax, rsi
    rax = t144;

    // 0x180d621de: sub r15, rax
    r15 = t145;

    // 0x180d621e5: add rsi, r15
    rsi = v5836;

    // 0x180d621e8: neg rsi
    rsi = t146;

    // 0x180d621eb: mov rax, rsi
    rax = v5935;

    // 0x180d621ee: imul rax, r14
    rax = t147;

    // 0x180d621f9: mov r11, r14
    r11 = v5464;

    // 0x180d621fc: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5026;

    // 0x180d62203: or r11, rcx
    r11 = t148;

    // 0x180d62206: or r11, rdi
    r11 = v5971;

    // 0x180d62209: or rdi, r14
    rdi = v5464;

    // 0x180d6220c: mov rax, r14
    rax = v5464;

    // 0x180d6220f: or r12, rcx
    r12 = t149;

    // 0x180d62212: mov r14, rcx
    r14 = v5969;

    // 0x180d62215: or r12, rax
    r12 = t150;

    // 0x180d62218: or r12, r8
    r12 = v6003;

    // 0x180d6221b: sub rbx, qword ptr [rbp - 0x38]
    rbx = t151;

    // 0x180d62229: add rax, rbx
    rax = t152;

    // 0x180d6222c: imul rax, qword ptr [rbp - 0x18]
    rax = t153;

    // 0x180d62235: sub rbx, rax
    rbx = t154;

    // 0x180d62242: add rax, rbx
    rax = t155;

    // 0x180d62245: imul rax, rcx
    rax = v6060;

    // 0x180d6224d: sub rbx, rax
    rbx = t156;

    // 0x180d6225a: add rax, rbx
    rax = t157;

    // 0x180d62261: mov bl, byte ptr [rbp - 1]
    rbx = t158;

    // 0x180d62264: or bl, byte ptr [rbp - 2]
    rbx = t158;

    // 0x180d62267: mov rax, qword ptr [rbp - 0x98]
    rax = v3217;

    // 0x180d6226e: imul rdx, rax
    rdx = t159;

    // 0x180d62272: sub r9, rdx
    r9 = t160;

    // 0x180d62275: imul r9, rcx
    r9 = v6127;

    // 0x180d62279: sub rax, rdx
    rax = t161;

    // 0x180d6227c: sub rax, r9
    rax = t162;

    // 0x180d6227f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5191;

    // 0x180d62291: mov rax, qword ptr [rbp - 0x28]
    rax = v4904;

    // 0x180d62295: sub rax, qword ptr [rbp - 0x58]
    rax = t163;

    // 0x180d62299: sub rax, r15
    rax = v6174;

    // 0x180d6229c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5945;

    // 0x180d622a0: sub rax, rcx
    rax = t164;

    // 0x180d622a3: imul rax, r14
    rax = v6192;

    // 0x180d622ab: sub rsi, rcx
    rsi = t165;

    // 0x180d622ae: sub rsi, rax
    rsi = t166;

    // 0x180d622b5: mov rax, qword ptr [rbp - 0xa0]
    rax = v3236;

    // 0x180d622bc: imul rdi, rax
    rdi = t167;

    // 0x180d622c0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5740;

    // 0x180d622c4: sub rcx, rdi
    rcx = t168;

    // 0x180d622c7: imul rcx, r14
    rcx = v6243;

    // 0x180d622cf: sub rax, rdi
    rax = t169;

    // 0x180d622d2: sub rax, rcx
    rax = t170;

    // 0x180d622e0: mov rax, r8
    rax = v6155;

    // 0x180d622e3: or r11, r8
    r11 = v5978;

    // 0x180d622ee: or r8, rax
    r8 = v6297;

    // 0x180d622f1: or r12, rax
    r12 = v6010;

    // 0x180d622f4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6093;

    // 0x180d62300: mov rbx, rax
    rbx = v6297;

    // 0x180d62303: or rbx, r14
    rbx = v6001;

    // 0x180d62310: mov rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x180d62317: imul rcx, rax
    rcx = t171;

    // 0x180d62325: imul rax, r14
    rax = t172;

    // 0x180d62329: add rcx, r13
    rcx = t173;

    // 0x180d6232c: add rax, r13
    rax = t174;

    // 0x180d6232f: imul rcx, qword ptr [rbp - 0x18]
    rcx = t175;

    // 0x180d62334: mov r14, qword ptr [rbp - 0x78]
    r14 = v5694;

    // 0x180d62338: add r14, rcx
    r14 = t176;

    // 0x180d6233b: sub rax, rcx
    rax = t177;

    // 0x180d6233e: imul rax, rbx
    rax = v6399;

    // 0x180d62342: add rax, r14
    rax = t178;

    // 0x180d62345: mov r13, qword ptr [rbp - 0x120]
    r13 = v2673;

    // 0x180d6234c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5301;

    // 0x180d62369: add rdx, rax
    rdx = t179;

    // 0x180d6236c: add rdx, r9
    rdx = t180;

    // 0x180d6236f: add rdx, qword ptr [rbp - 0x98]
    rdx = v6463;

    // 0x180d6237a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5896;

    // 0x180d6237e: add rcx, r15
    rcx = v6490;

    // 0x180d62381: add rcx, qword ptr [rbp - 0x30]
    rcx = t181;

    // 0x180d62385: add rcx, qword ptr [rbp - 0x28]
    rcx = t182;

    // 0x180d62389: add rsi, rcx
    rsi = v6508;

    // 0x180d62390: add rdi, rax
    rdi = t183;

    // 0x180d62393: add rdi, qword ptr [rbp - 0x20]
    rdi = t184;

    // 0x180d62397: add rdi, qword ptr [rbp - 0xa0]
    rdi = v6543;

    // 0x180d623a5: mov r14, qword ptr [rbp - 0x68]
    r14 = v5631;

    // 0x180d623a9: or r14, qword ptr [rbp - 0x50]
    r14 = t185;

    // 0x180d623ad: or r14, rbx
    r14 = t186;

    // 0x180d623ba: imul rax, r14
    rax = t187;

    // 0x180d623c8: add rcx, rax
    rcx = t188;

    // 0x180d623cb: imul rcx, qword ptr [rbp - 0x130]
    rcx = t189;

    // 0x180d623da: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3086;

    // 0x180d623e1: mov rax, qword ptr [rbp - 0x138]
    rax = v3021;

    // 0x180d623e8: sub rax, rsi
    rax = v6619;

    // 0x180d623eb: imul r11, rax
    r11 = t190;

    // 0x180d623ef: add r11, rsi
    r11 = v6629;

    // 0x180d62403: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3034;

    // 0x180d6240a: imul rax, rdx
    rax = t191;

    // 0x180d6240e: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5471;

    // 0x180d62415: sub rax, r11
    rax = t192;

    // 0x180d62422: add rcx, rax
    rcx = t193;

    // 0x180d62425: mov r9, qword ptr [rbp - 0x18]
    r9 = v4708;

    // 0x180d62429: imul rcx, r9
    rcx = t194;

    // 0x180d6242d: add rcx, r11
    rcx = t195;

    // 0x180d62430: add rdx, rcx
    rdx = t196;

    // 0x180d62433: neg rcx
    rcx = t197;

    // 0x180d62436: imul rcx, rbx
    rcx = v6702;

    // 0x180d6243a: add rcx, rdx
    rcx = t198;

    // 0x180d6244e: imul rax, r14
    rax = t199;

    // 0x180d6245c: add rcx, rax
    rcx = t200;

    // 0x180d6245f: imul rcx, qword ptr [rbp - 0x150]
    rcx = t201;

    // 0x180d6246e: mov rax, qword ptr [rbp - 0x140]
    rax = v3060;

    // 0x180d62475: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5324;

    // 0x180d62479: sub rax, rcx
    rax = v6764;

    // 0x180d62480: add r8, rcx
    r8 = v6766;

    // 0x180d62494: imul rax, r14
    rax = t202;

    // 0x180d624a2: add rcx, rax
    rcx = t203;

    // 0x180d624a5: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t204;

    // 0x180d624be: imul rax, r12
    rax = t205;

    // 0x180d624cc: add rcx, rax
    rcx = t206;

    // 0x180d624e4: imul rax, r14
    rax = t207;

    // 0x180d624f2: add rcx, rax
    rcx = t208;

    // 0x180d624f5: imul rcx, qword ptr [rbp - 0x158]
    rcx = t209;

    // 0x180d62504: mov rax, qword ptr [rbp - 0x110]
    rax = v4737;

    // 0x180d6250b: sub rax, qword ptr [rbp - 0xe8]
    rax = t210;

    // 0x180d62512: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5486;

    // 0x180d62519: sub rax, rsi
    rax = t211;

    // 0x180d6251c: mov rcx, rax
    rcx = v6904;

    // 0x180d62529: add rax, rcx
    rax = t212;

    // 0x180d6252c: imul rax, r9
    rax = t213;

    // 0x180d62530: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x180d62537: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5371;

    // 0x180d6253e: add rcx, rdx
    rcx = t214;

    // 0x180d62541: add rcx, qword ptr [rbp - 0x60]
    rcx = v6932;

    // 0x180d62545: add rcx, rsi
    rcx = t215;

    // 0x180d62548: mov rsi, rcx
    rsi = v6948;

    // 0x180d62555: add rcx, rsi
    rcx = t216;

    // 0x180d62558: add rcx, rax
    rcx = t217;

    // 0x180d62576: add r10, qword ptr [rbp - 0x148]
    r10 = t218;

    // 0x180d6257d: add r10, qword ptr [rbp - 0xd8]
    r10 = t219;

    // 0x180d62584: add r10, qword ptr [rbp - 0xd0]
    r10 = v7016;

    // 0x180d6258b: add r10, qword ptr [rbp - 0x38]
    r10 = t220;

    // 0x180d6258f: add r10, qword ptr [rbp - 0x48]
    r10 = t221;

    // 0x180d62593: add r10, qword ptr [rbp - 0x80]
    r10 = t222;

    // 0x180d62597: add r10, qword ptr [rbp - 0x10]
    r10 = v7048;

    // 0x180d625a5: add rax, r10
    rax = t223;

    // 0x180d625a8: add rax, qword ptr [rbp - 0x40]
    rax = t224;

    // 0x180d625ac: mov r12, r13
    r12 = v6419;

    // 0x180d625b6: pop rbp
    rbp = v2057;

    // 0x180391ffe: mov rsp, r12
    rsp = v7082;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6411;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6471;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6516;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6551;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6602;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6633;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6714;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6749;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6780;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6815;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6846;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6877;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v7126;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7124;

    // 0x18000fb89: mov rdx, r8
    rdx = v7116;

    // 0x18000fb8c: imul rdx, rax
    rdx = t225;

    // 0x18000fb90: mov r10, rdx
    r10 = v7232;

    // 0x18000fb93: shr r10, 0x20
    r10 = t226;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7232;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t227;

    // 0x18000fb9e: shr r10, cl
    r10 = t228;

    // 0x18000fba1: xor r10, rdx
    r10 = t229;

    // 0x18000fba4: imul r10, rax
    r10 = t230;

    // 0x18000fba8: xor r10, r8
    r10 = t231;

    // 0x18000fbb5: imul rax, r10
    rax = t232;

    // 0x18000fbc3: xor rcx, rax
    rcx = t233;

    // 0x18000fbd0: imul rax, r10
    rax = t234;

    // 0x18000fbde: xor r8, rax
    r8 = t235;

    // 0x18000fbeb: imul rax, r10
    rax = t236;

    // 0x18000fbf9: xor rsi, rax
    rsi = t237;

    // 0x18000fbfc: mov r10, rcx
    r10 = v7287;

    // 0x18000fc04: mov rax, r10
    rax = v7324;

    // 0x18000fc07: mul r9
    rax = t238;
    rdx = t239;

    // 0x18000fc0a: div r11
    rax = t240;
    rdx = t241;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t242;
    *(uint8_t*)0x7fff001fee4e = t243;
    *(uint8_t*)0x7fff001fee4d = t244;
    *(uint8_t*)0x7fff001fee4c = t245;
    *(uint8_t*)0x7fff001fee4b = t246;
    *(uint8_t*)0x7fff001fee4a = t247;
    *(uint8_t*)0x7fff001fee49 = t248;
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
    *(uint8_t*)0x7fff001fee7f = t249;
    *(uint8_t*)0x7fff001fee7e = t250;
    *(uint8_t*)0x7fff001fee7d = t251;
    *(uint8_t*)0x7fff001fee7c = t252;
    *(uint8_t*)0x7fff001fee7b = t253;
    *(uint8_t*)0x7fff001fee7a = t254;
    *(uint8_t*)0x7fff001fee79 = t255;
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
    *(uint8_t*)0x7fff001fee27 = t256;
    *(uint8_t*)0x7fff001fee26 = t257;
    *(uint8_t*)0x7fff001fee25 = t258;
    *(uint8_t*)0x7fff001fee24 = t259;
    *(uint8_t*)0x7fff001fee23 = t260;
    *(uint8_t*)0x7fff001fee22 = t261;
    *(uint8_t*)0x7fff001fee21 = t262;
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
    *(uint8_t*)0x7fff001feebf = t263;
    *(uint8_t*)0x7fff001feebe = t264;
    *(uint8_t*)0x7fff001feebd = t265;
    *(uint8_t*)0x7fff001feebc = t266;
    *(uint8_t*)0x7fff001feebb = t267;
    *(uint8_t*)0x7fff001feeba = t268;
    *(uint8_t*)0x7fff001feeb9 = t269;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t270;
    *(uint8_t*)0x7fff001feec6 = t271;
    *(uint8_t*)0x7fff001feec5 = t272;
    *(uint8_t*)0x7fff001feec4 = t273;
    *(uint8_t*)0x7fff001feec3 = t274;
    *(uint8_t*)0x7fff001feec2 = t275;
    *(uint8_t*)0x7fff001feec1 = t276;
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
    *(uint8_t*)0x7fff001feee7 = t277;
    *(uint8_t*)0x7fff001feee6 = t278;
    *(uint8_t*)0x7fff001feee5 = t279;
    *(uint8_t*)0x7fff001feee4 = t280;
    *(uint8_t*)0x7fff001feee3 = t281;
    *(uint8_t*)0x7fff001feee2 = t282;
    *(uint8_t*)0x7fff001feee1 = t283;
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
    *(uint8_t*)0x7fff001feeff = t284;
    *(uint8_t*)0x7fff001feefe = t285;
    *(uint8_t*)0x7fff001feefd = t286;
    *(uint8_t*)0x7fff001feefc = t287;
    *(uint8_t*)0x7fff001feefb = t288;
    *(uint8_t*)0x7fff001feefa = t289;
    *(uint8_t*)0x7fff001feef9 = t290;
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
    *(uint8_t*)0x7fff001fef0f = t291;
    *(uint8_t*)0x7fff001fef0e = t292;
    *(uint8_t*)0x7fff001fef0d = t293;
    *(uint8_t*)0x7fff001fef0c = t294;
    *(uint8_t*)0x7fff001fef0b = t295;
    *(uint8_t*)0x7fff001fef0a = t296;
    *(uint8_t*)0x7fff001fef09 = t297;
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
    *(uint8_t*)0x7fff001fef37 = t298;
    *(uint8_t*)0x7fff001fef36 = t299;
    *(uint8_t*)0x7fff001fef35 = t300;
    *(uint8_t*)0x7fff001fef34 = t301;
    *(uint8_t*)0x7fff001fef33 = t302;
    *(uint8_t*)0x7fff001fef32 = t303;
    *(uint8_t*)0x7fff001fef31 = t304;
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
    *(uint8_t*)0x7fff001fef67 = t305;
    *(uint8_t*)0x7fff001fef66 = t306;
    *(uint8_t*)0x7fff001fef65 = t307;
    *(uint8_t*)0x7fff001fef64 = t308;
    *(uint8_t*)0x7fff001fef63 = t309;
    *(uint8_t*)0x7fff001fef62 = t310;
    *(uint8_t*)0x7fff001fef61 = t311;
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
    *(uint8_t*)0x7fff001fef7f = t312;
    *(uint8_t*)0x7fff001fef7e = t313;
    *(uint8_t*)0x7fff001fef7d = t314;
    *(uint8_t*)0x7fff001fef7c = t315;
    *(uint8_t*)0x7fff001fef7b = t316;
    *(uint8_t*)0x7fff001fef7a = t317;
    *(uint8_t*)0x7fff001fef79 = t318;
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
    *(uint8_t*)0x7fff001fefbf = t319;
    *(uint8_t*)0x7fff001fefbe = t320;
    *(uint8_t*)0x7fff001fefbd = t321;
    *(uint8_t*)0x7fff001fefbc = t322;
    *(uint8_t*)0x7fff001fefbb = t323;
    *(uint8_t*)0x7fff001fefba = t324;
    *(uint8_t*)0x7fff001fefb9 = t325;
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

    // 0x1803f2b2d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811fca23: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811fca34: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d61731: push rbp
    *(uint8_t*)0x7fff001fee37 = t319;
    *(uint8_t*)0x7fff001fee36 = t320;
    *(uint8_t*)0x7fff001fee35 = t321;
    *(uint8_t*)0x7fff001fee34 = t322;
    *(uint8_t*)0x7fff001fee33 = t323;
    *(uint8_t*)0x7fff001fee32 = t324;
    *(uint8_t*)0x7fff001fee31 = t325;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d61740: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xac;
    *(uint8_t*)0x7fff001fed8e = 0xd9;
    *(uint8_t*)0x7fff001fed8d = 0x37;
    *(uint8_t*)0x7fff001fed8c = 0x1b;
    *(uint8_t*)0x7fff001fed8b = 0x43;
    *(uint8_t*)0x7fff001fed8a = 0xfc;
    *(uint8_t*)0x7fff001fed89 = 0xe8;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x180d6174c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t326;
    *(uint8_t*)0x7fff001fedae = t327;
    *(uint8_t*)0x7fff001fedad = t328;
    *(uint8_t*)0x7fff001fedac = t329;
    *(uint8_t*)0x7fff001fedab = t330;
    *(uint8_t*)0x7fff001fedaa = t331;
    *(uint8_t*)0x7fff001feda9 = t332;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x180d6177c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x395b0129e7638782;

    // 0x180d61783: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2848;

    // 0x180d61793: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5026a71b41314fb4;

    // 0x180d61799: mov dword ptr [rbp - 0x50], ebx
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x180d617a9: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5026a71b41314fb3;

    // 0x180d617b0: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2904;

    // 0x180d617f0: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v2982;

    // 0x180d617fc: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t333;
    *(uint8_t*)0x7fff001fedde = t334;
    *(uint8_t*)0x7fff001feddd = t335;
    *(uint8_t*)0x7fff001feddc = t336;
    *(uint8_t*)0x7fff001feddb = t337;
    *(uint8_t*)0x7fff001fedda = t338;
    *(uint8_t*)0x7fff001fedd9 = t339;
    *(uint64_t*)0x7fff001fedd8 = v2995;

    // 0x180d61808: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t340;
    *(uint8_t*)0x7fff001fed06 = t341;
    *(uint8_t*)0x7fff001fed05 = t342;
    *(uint8_t*)0x7fff001fed04 = t343;
    *(uint8_t*)0x7fff001fed03 = t344;
    *(uint8_t*)0x7fff001fed02 = t345;
    *(uint8_t*)0x7fff001fed01 = t346;
    *(uint64_t*)0x7fff001fed00 = v3008;

    // 0x180d61817: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t347;
    *(uint8_t*)0x7fff001fecfe = t348;
    *(uint8_t*)0x7fff001fecfd = t349;
    *(uint8_t*)0x7fff001fecfc = t350;
    *(uint8_t*)0x7fff001fecfb = t351;
    *(uint8_t*)0x7fff001fecfa = t352;
    *(uint8_t*)0x7fff001fecf9 = t353;
    *(uint64_t*)0x7fff001fecf8 = v3021;

    // 0x180d61826: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t354;
    *(uint8_t*)0x7fff001feda6 = t355;
    *(uint8_t*)0x7fff001feda5 = t356;
    *(uint8_t*)0x7fff001feda4 = t357;
    *(uint8_t*)0x7fff001feda3 = t358;
    *(uint8_t*)0x7fff001feda2 = t359;
    *(uint8_t*)0x7fff001feda1 = t360;
    *(uint64_t*)0x7fff001feda0 = v3034;

    // 0x180d61835: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v3047;

    // 0x180d61844: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t361;
    *(uint8_t*)0x7fff001fecf6 = t362;
    *(uint8_t*)0x7fff001fecf5 = t363;
    *(uint8_t*)0x7fff001fecf4 = t364;
    *(uint8_t*)0x7fff001fecf3 = t365;
    *(uint8_t*)0x7fff001fecf2 = t366;
    *(uint8_t*)0x7fff001fecf1 = t367;
    *(uint64_t*)0x7fff001fecf0 = v3060;

    // 0x180d61853: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t368;
    *(uint8_t*)0x7fff001fed7e = t369;
    *(uint8_t*)0x7fff001fed7d = t370;
    *(uint8_t*)0x7fff001fed7c = t371;
    *(uint8_t*)0x7fff001fed7b = t372;
    *(uint8_t*)0x7fff001fed7a = t373;
    *(uint8_t*)0x7fff001fed79 = t374;
    *(uint64_t*)0x7fff001fed78 = v3073;

    // 0x180d61862: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3086;

    // 0x180d61871: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t375;
    *(uint8_t*)0x7fff001fecde = t376;
    *(uint8_t*)0x7fff001fecdd = t377;
    *(uint8_t*)0x7fff001fecdc = t378;
    *(uint8_t*)0x7fff001fecdb = t379;
    *(uint8_t*)0x7fff001fecda = t380;
    *(uint8_t*)0x7fff001fecd9 = t381;
    *(uint64_t*)0x7fff001fecd8 = v3099;

    // 0x180d6188f: mov qword ptr [rdi + rcx], r10
    *(uint8_t*)0x7fff001fed77 = t361;
    *(uint8_t*)0x7fff001fed76 = t362;
    *(uint8_t*)0x7fff001fed75 = t363;
    *(uint8_t*)0x7fff001fed74 = t364;
    *(uint8_t*)0x7fff001fed73 = t365;
    *(uint8_t*)0x7fff001fed72 = t366;
    *(uint8_t*)0x7fff001fed71 = t367;
    *(uint64_t*)0x7fff001fed70 = v3060;

    // 0x180d618c7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x71;
    *(uint8_t*)0x7fff001fed0e = 0x72;
    *(uint8_t*)0x7fff001fed0d = 0x4f;
    *(uint8_t*)0x7fff001fed0c = 0xdc;
    *(uint8_t*)0x7fff001fed0b = 0xb;
    *(uint8_t*)0x7fff001fed0a = 0x93;
    *(uint8_t*)0x7fff001fed09 = 0x69;
    *(uint64_t*)0x7fff001fed08 = v3178;

    // 0x180d618db: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3198;

    // 0x180d618e2: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t382;
    *(uint8_t*)0x7fff001fed9e = t383;
    *(uint8_t*)0x7fff001fed9d = t384;
    *(uint8_t*)0x7fff001fed9c = t385;
    *(uint8_t*)0x7fff001fed9b = t386;
    *(uint8_t*)0x7fff001fed9a = t387;
    *(uint8_t*)0x7fff001fed99 = t388;
    *(uint64_t*)0x7fff001fed98 = v3217;

    // 0x180d618ec: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t389;
    *(uint8_t*)0x7fff001fed96 = t390;
    *(uint8_t*)0x7fff001fed95 = t391;
    *(uint8_t*)0x7fff001fed94 = t392;
    *(uint8_t*)0x7fff001fed93 = t393;
    *(uint8_t*)0x7fff001fed92 = t394;
    *(uint8_t*)0x7fff001fed91 = t395;
    *(uint64_t*)0x7fff001fed90 = v3236;

    // 0x180d618fd: cmp r15, rax
    *(bytes<0>*)<sym> = 0x212b10b248707d4f;

    // 0x180d61900: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180d61910: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x212b10b248707d50;

    // 0x180d61913: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x180d61a55: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3297;

    // 0x180d61a5d: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3643;

    // 0x180d61a65: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3658;

    // 0x180d61a6d: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3673;

    // 0x180d61a74: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t396;
    *(uint8_t*)0x7fff001fedfe = t397;
    *(uint8_t*)0x7fff001fedfd = t398;
    *(uint8_t*)0x7fff001fedfc = t399;
    *(uint8_t*)0x7fff001fedfb = t400;
    *(uint8_t*)0x7fff001fedfa = t401;
    *(uint8_t*)0x7fff001fedf9 = t402;
    *(uint64_t*)0x7fff001fedf8 = v3688;

    // 0x180d61ac9: cmp r15, rcx
    *(bytes<0>*)<sym> = t403;

    // 0x180d61ad4: and eax, ebx
    *(bytes<0>*)<sym> = t404;

    // 0x180d61ad6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t405;
    *(uint8_t*)0x7fff001fed2e = t406;
    *(uint8_t*)0x7fff001fed2d = t407;
    *(uint8_t*)0x7fff001fed2c = t408;
    *(uint8_t*)0x7fff001fed2b = t409;
    *(uint8_t*)0x7fff001fed2a = t410;
    *(uint8_t*)0x7fff001fed29 = t411;
    *(uint64_t*)0x7fff001fed28 = v3807;

    // 0x180d61b13: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x180d61b55: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3957;

    // 0x180d61b82: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4007;

    // 0x180d61bbc: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001fed77 = t412;
    *(uint8_t*)0x7fff001fed76 = t413;
    *(uint8_t*)0x7fff001fed75 = t414;
    *(uint8_t*)0x7fff001fed74 = t415;
    *(uint8_t*)0x7fff001fed73 = t416;
    *(uint8_t*)0x7fff001fed72 = t417;
    *(uint8_t*)0x7fff001fed71 = t418;
    *(uint64_t*)0x7fff001fed70 = v4062;

    // 0x180d61bdc: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4109;

    // 0x180d61c27: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1a743c5579a34b07;

    // 0x180d61c2d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4215;

    // 0x180d61c3f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4234;

    // 0x180d61d93: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4634;

    // 0x180d61dc8: and r13d, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x180d61dcb: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t420;
    *(uint8_t*)0x7fff001fee1e = t421;
    *(uint8_t*)0x7fff001fee1d = t422;
    *(uint8_t*)0x7fff001fee1c = t423;
    *(uint8_t*)0x7fff001fee1b = t424;
    *(uint8_t*)0x7fff001fee1a = t425;
    *(uint8_t*)0x7fff001fee19 = t426;
    *(uint64_t*)0x7fff001fee18 = v4708;

    // 0x180d61dd9: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t427;
    *(uint8_t*)0x7fff001fed26 = t428;
    *(uint8_t*)0x7fff001fed25 = t429;
    *(uint8_t*)0x7fff001fed24 = t430;
    *(uint8_t*)0x7fff001fed23 = t431;
    *(uint8_t*)0x7fff001fed22 = t432;
    *(uint8_t*)0x7fff001fed21 = t433;
    *(uint64_t*)0x7fff001fed20 = v4737;

    // 0x180d61eb7: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xe;

    // 0x180d61edc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5026;

    // 0x180d61f01: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v4904;

    // 0x180d61f33: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2ec314ebe2e1fcc7;

    // 0x180d61f65: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5191;

    // 0x180d61fb0: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t434;
    *(uint8_t*)0x7fff001fedf6 = t435;
    *(uint8_t*)0x7fff001fedf5 = t436;
    *(uint8_t*)0x7fff001fedf4 = t437;
    *(uint8_t*)0x7fff001fedf3 = t438;
    *(uint8_t*)0x7fff001fedf2 = t439;
    *(uint8_t*)0x7fff001fedf1 = t440;
    *(uint64_t*)0x7fff001fedf0 = v5301;

    // 0x180d61fc3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5324;

    // 0x180d6200a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t441;
    *(uint8_t*)0x7fff001fed46 = t442;
    *(uint8_t*)0x7fff001fed45 = t443;
    *(uint8_t*)0x7fff001fed44 = t444;
    *(uint8_t*)0x7fff001fed43 = t445;
    *(uint8_t*)0x7fff001fed42 = t446;
    *(uint8_t*)0x7fff001fed41 = t447;
    *(uint64_t*)0x7fff001fed40 = v5371;

    // 0x180d62029: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5406;

    // 0x180d62030: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t448;
    *(uint8_t*)0x7fff001fed4e = t449;
    *(uint8_t*)0x7fff001fed4d = t450;
    *(uint8_t*)0x7fff001fed4c = t451;
    *(uint8_t*)0x7fff001fed4b = t452;
    *(uint8_t*)0x7fff001fed4a = t453;
    *(uint8_t*)0x7fff001fed49 = t454;
    *(uint64_t*)0x7fff001fed48 = v5421;

    // 0x180d62059: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t455;
    *(uint8_t*)0x7fff001fed6e = t456;
    *(uint8_t*)0x7fff001fed6d = t457;
    *(uint8_t*)0x7fff001fed6c = t458;
    *(uint8_t*)0x7fff001fed6b = t459;
    *(uint8_t*)0x7fff001fed6a = t460;
    *(uint8_t*)0x7fff001fed69 = t461;
    *(uint64_t*)0x7fff001fed68 = v5471;

    // 0x180d62064: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t462;
    *(uint8_t*)0x7fff001fed56 = t463;
    *(uint8_t*)0x7fff001fed55 = t464;
    *(uint8_t*)0x7fff001fed54 = t465;
    *(uint8_t*)0x7fff001fed53 = t466;
    *(uint8_t*)0x7fff001fed52 = t467;
    *(uint8_t*)0x7fff001fed51 = t468;
    *(uint64_t*)0x7fff001fed50 = v5486;

    // 0x180d62091: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t469;
    *(uint8_t*)0x7fff001fed5e = t470;
    *(uint8_t*)0x7fff001fed5d = t471;
    *(uint8_t*)0x7fff001fed5c = t472;
    *(uint8_t*)0x7fff001fed5b = t473;
    *(uint8_t*)0x7fff001fed5a = t474;
    *(uint8_t*)0x7fff001fed59 = t475;
    *(uint64_t*)0x7fff001fed58 = v5519;

    // 0x180d620ac: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5552;

    // 0x180d620c7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t476;
    *(uint8_t*)0x7fff001fedfe = t477;
    *(uint8_t*)0x7fff001fedfd = t478;
    *(uint8_t*)0x7fff001fedfc = t479;
    *(uint8_t*)0x7fff001fedfb = t480;
    *(uint8_t*)0x7fff001fedfa = t481;
    *(uint8_t*)0x7fff001fedf9 = t482;
    *(uint64_t*)0x7fff001fedf8 = v5585;

    // 0x180d620e9: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t483;
    *(uint8_t*)0x7fff001fedce = t484;
    *(uint8_t*)0x7fff001fedcd = t485;
    *(uint8_t*)0x7fff001fedcc = t486;
    *(uint8_t*)0x7fff001fedcb = t487;
    *(uint8_t*)0x7fff001fedca = t488;
    *(uint8_t*)0x7fff001fedc9 = t489;
    *(uint64_t*)0x7fff001fedc8 = v5631;

    // 0x180d6212b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t490;
    *(uint8_t*)0x7fff001fedbe = t491;
    *(uint8_t*)0x7fff001fedbd = t492;
    *(uint8_t*)0x7fff001fedbc = t493;
    *(uint8_t*)0x7fff001fedbb = t494;
    *(uint8_t*)0x7fff001fedba = t495;
    *(uint8_t*)0x7fff001fedb9 = t496;
    *(uint64_t*)0x7fff001fedb8 = v5694;

    // 0x180d62158: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v5740;

    // 0x180d621da: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t497;
    *(uint8_t*)0x7fff001fedde = t498;
    *(uint8_t*)0x7fff001feddd = t499;
    *(uint8_t*)0x7fff001feddc = t500;
    *(uint8_t*)0x7fff001feddb = t501;
    *(uint8_t*)0x7fff001fedda = t502;
    *(uint8_t*)0x7fff001fedd9 = t503;
    *(uint64_t*)0x7fff001fedd8 = v5896;

    // 0x180d621f2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t504;
    *(uint8_t*)0x7fff001fee06 = t505;
    *(uint8_t*)0x7fff001fee05 = t506;
    *(uint8_t*)0x7fff001fee04 = t507;
    *(uint8_t*)0x7fff001fee03 = t508;
    *(uint8_t*)0x7fff001fee02 = t509;
    *(uint8_t*)0x7fff001fee01 = t510;
    *(uint64_t*)0x7fff001fee00 = v5945;

    // 0x180d62231: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t511;
    *(uint8_t*)0x7fff001fedee = t512;
    *(uint8_t*)0x7fff001feded = t513;
    *(uint8_t*)0x7fff001fedec = t514;
    *(uint8_t*)0x7fff001fedeb = t515;
    *(uint8_t*)0x7fff001fedea = t516;
    *(uint8_t*)0x7fff001fede9 = t517;
    *(uint64_t*)0x7fff001fede8 = v6035;

    // 0x180d62249: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t518;
    *(uint8_t*)0x7fff001fedb6 = t519;
    *(uint8_t*)0x7fff001fedb5 = t520;
    *(uint8_t*)0x7fff001fedb4 = t521;
    *(uint8_t*)0x7fff001fedb3 = t522;
    *(uint8_t*)0x7fff001fedb2 = t523;
    *(uint8_t*)0x7fff001fedb1 = t524;
    *(uint64_t*)0x7fff001fedb0 = v6068;

    // 0x180d6225d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t525;
    *(uint8_t*)0x7fff001fee26 = t526;
    *(uint8_t*)0x7fff001fee25 = t527;
    *(uint8_t*)0x7fff001fee24 = t528;
    *(uint8_t*)0x7fff001fee23 = t529;
    *(uint8_t*)0x7fff001fee22 = t530;
    *(uint8_t*)0x7fff001fee21 = t531;
    *(uint64_t*)0x7fff001fee20 = v6093;

    // 0x180d6228a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6157;

    // 0x180d622a7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t532;
    *(uint8_t*)0x7fff001fee0e = t533;
    *(uint8_t*)0x7fff001fee0d = t534;
    *(uint8_t*)0x7fff001fee0c = t535;
    *(uint8_t*)0x7fff001fee0b = t536;
    *(uint8_t*)0x7fff001fee0a = t537;
    *(uint8_t*)0x7fff001fee09 = t538;
    *(uint64_t*)0x7fff001fee08 = v6200;

    // 0x180d622cb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t539;
    *(uint8_t*)0x7fff001fee16 = t540;
    *(uint8_t*)0x7fff001fee15 = t541;
    *(uint8_t*)0x7fff001fee14 = t542;
    *(uint8_t*)0x7fff001fee13 = t543;
    *(uint8_t*)0x7fff001fee12 = t544;
    *(uint8_t*)0x7fff001fee11 = t545;
    *(uint64_t*)0x7fff001fee10 = v6251;

    // 0x180d622d9: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6282;

    // 0x180d622fc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6331;

    // 0x180d62350: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t546;
    *(uint8_t*)0x7fff001fee46 = t547;
    *(uint8_t*)0x7fff001fee45 = t548;
    *(uint8_t*)0x7fff001fee44 = t549;
    *(uint8_t*)0x7fff001fee43 = t550;
    *(uint8_t*)0x7fff001fee42 = t551;
    *(uint8_t*)0x7fff001fee41 = t552;
    *(uint64_t*)0x7fff001fee40 = v6421;

    // 0x180d62354: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t553;
    *(uint8_t*)0x7fff001fee4e = t554;
    *(uint8_t*)0x7fff001fee4d = t555;
    *(uint8_t*)0x7fff001fee4c = t556;
    *(uint8_t*)0x7fff001fee4b = t557;
    *(uint8_t*)0x7fff001fee4a = t558;
    *(uint8_t*)0x7fff001fee49 = t559;
    *(uint64_t*)0x7fff001fee48 = v6411;

    // 0x180d62376: mov qword ptr [r13 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t560;
    *(uint8_t*)0x7fff001fee7e = t561;
    *(uint8_t*)0x7fff001fee7d = t562;
    *(uint8_t*)0x7fff001fee7c = t563;
    *(uint8_t*)0x7fff001fee7b = t564;
    *(uint8_t*)0x7fff001fee7a = t565;
    *(uint8_t*)0x7fff001fee79 = t566;
    *(uint64_t*)0x7fff001fee78 = v6471;

    // 0x180d6238c: mov qword ptr [r13 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t567;
    *(uint8_t*)0x7fff001feebe = t568;
    *(uint8_t*)0x7fff001feebd = t569;
    *(uint8_t*)0x7fff001feebc = t570;
    *(uint8_t*)0x7fff001feebb = t571;
    *(uint8_t*)0x7fff001feeba = t572;
    *(uint8_t*)0x7fff001feeb9 = t573;
    *(uint64_t*)0x7fff001feeb8 = v6516;

    // 0x180d6239e: mov qword ptr [r13 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t574;
    *(uint8_t*)0x7fff001feec6 = t575;
    *(uint8_t*)0x7fff001feec5 = t576;
    *(uint8_t*)0x7fff001feec4 = t577;
    *(uint8_t*)0x7fff001feec3 = t578;
    *(uint8_t*)0x7fff001feec2 = t579;
    *(uint8_t*)0x7fff001feec1 = t580;
    *(uint64_t*)0x7fff001feec0 = v6551;

    // 0x180d623d3: mov qword ptr [r13 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t581;
    *(uint8_t*)0x7fff001feee6 = t582;
    *(uint8_t*)0x7fff001feee5 = t583;
    *(uint8_t*)0x7fff001feee4 = t584;
    *(uint8_t*)0x7fff001feee3 = t585;
    *(uint8_t*)0x7fff001feee2 = t586;
    *(uint8_t*)0x7fff001feee1 = t587;
    *(uint64_t*)0x7fff001feee0 = v6602;

    // 0x180d623f2: mov qword ptr [r13 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t588;
    *(uint8_t*)0x7fff001fef0e = t589;
    *(uint8_t*)0x7fff001fef0d = t590;
    *(uint8_t*)0x7fff001fef0c = t591;
    *(uint8_t*)0x7fff001fef0b = t592;
    *(uint8_t*)0x7fff001fef0a = t593;
    *(uint8_t*)0x7fff001fef09 = t594;
    *(uint64_t*)0x7fff001fef08 = v6633;

    // 0x180d6243d: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t595;
    *(uint8_t*)0x7fff001fef36 = t596;
    *(uint8_t*)0x7fff001fef35 = t597;
    *(uint8_t*)0x7fff001fef34 = t598;
    *(uint8_t*)0x7fff001fef33 = t599;
    *(uint8_t*)0x7fff001fef32 = t600;
    *(uint8_t*)0x7fff001fef31 = t601;
    *(uint64_t*)0x7fff001fef30 = v6714;

    // 0x180d62467: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t602;
    *(uint8_t*)0x7fff001fef3e = t603;
    *(uint8_t*)0x7fff001fef3d = t604;
    *(uint8_t*)0x7fff001fef3c = t605;
    *(uint8_t*)0x7fff001fef3b = t606;
    *(uint8_t*)0x7fff001fef3a = t607;
    *(uint8_t*)0x7fff001fef39 = t608;
    *(uint64_t*)0x7fff001fef38 = v6749;

    // 0x180d62483: mov qword ptr [r13 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v6780;

    // 0x180d624ad: mov qword ptr [r13 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t609;
    *(uint8_t*)0x7fff001fef7e = t610;
    *(uint8_t*)0x7fff001fef7d = t611;
    *(uint8_t*)0x7fff001fef7c = t612;
    *(uint8_t*)0x7fff001fef7b = t613;
    *(uint8_t*)0x7fff001fef7a = t614;
    *(uint8_t*)0x7fff001fef79 = t615;
    *(uint64_t*)0x7fff001fef78 = v6815;

    // 0x180d624d3: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6846;

    // 0x180d624fd: mov qword ptr [r13 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t616;
    *(uint8_t*)0x7fff001fefbe = t617;
    *(uint8_t*)0x7fff001fefbd = t618;
    *(uint8_t*)0x7fff001fefbc = t619;
    *(uint8_t*)0x7fff001fefbb = t620;
    *(uint8_t*)0x7fff001fefba = t621;
    *(uint8_t*)0x7fff001fefb9 = t622;
    *(uint64_t*)0x7fff001fefb8 = v6877;

    // 0x180d6255b: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t623;
    *(uint8_t*)0x7fff001fefde = t624;
    *(uint8_t*)0x7fff001fefdd = t625;
    *(uint8_t*)0x7fff001fefdc = t626;
    *(uint8_t*)0x7fff001fefdb = t627;
    *(uint8_t*)0x7fff001fefda = t628;
    *(uint8_t*)0x7fff001fefd9 = t629;
    *(uint64_t*)0x7fff001fefd8 = v6968;

    // 0x180d6256f: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6989;

    // 0x180392001: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x180392006;

    // 0x18039200e: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x180392013;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v7152;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t630;
    *(uint8_t*)0x7fff001fefee = t631;
    *(uint8_t*)0x7fff001fefed = t632;
    *(uint8_t*)0x7fff001fefec = t633;
    *(uint8_t*)0x7fff001fefeb = t634;
    *(uint8_t*)0x7fff001fefea = t635;
    *(uint8_t*)0x7fff001fefe9 = t636;
    *(uint64_t*)0x7fff001fefe8 = v7110;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t637;
    *(uint8_t*)0x7fff001fefe6 = t638;
    *(uint8_t*)0x7fff001fefe5 = t639;
    *(uint8_t*)0x7fff001fefe4 = t640;
    *(uint8_t*)0x7fff001fefe3 = t641;
    *(uint8_t*)0x7fff001fefe2 = t642;
    *(uint8_t*)0x7fff001fefe1 = t643;
    *(uint64_t*)0x7fff001fefe0 = v7144;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t644;
```
