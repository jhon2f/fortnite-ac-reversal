# Devirtualized pseudocode — chain bdll_1804027a5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804027a5` |
| seed | `0x6d1eb009c17042ff` |
| insns_emulated | `4000` |
| expected_insns | `1211` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x181570fed` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3625 |
| raw mem_writes | 3355 |
| stmts after lifting | 6980 |
| constant-only writes before fold | 4819 |
| constant-only writes after fold  | 4819 |
| byte-stores coalesced | 339 |
| stmts killed by DCE | 3936 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x4de2c4b2904573f
   rcx = 0xfffffffffffffd30
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x4
   rsp = 0x7fff001fed30
   rip = 0x181570ff0
```

## CSE common sub-expressions

```
    t1 = (v4127 + v3065)
    t2 = zext<?>(v4344)
    t3 = zext<?>(v4353)
    t4 = zext<?>(v4363)
    t5 = zext<?>(v4409)
    t6 = concat(extract<63:16>(v4410), extract<15:0>(v4409))
    t7 = zext<?>(v4433)
    t8 = zext<?>(v4441)
    t9 = (v4451 ^ v4449)
   t10 = (v4453 * v4449)
   t11 = (v4464 >> 0x3c)
   t12 = (v4473 >> 0x20)
   t13 = (v4475 >> (zext<64>(extract<7:0>(v4466)) & 0x3f))
   t14 = (v4482 ^ v4460)
   t15 = (v4489 * v4449)
   t16 = (v4502 ^ v4500)
   t17 = (v4504 * v4500)
   t18 = (v4515 >> 0x3c)
   t19 = (v4524 >> 0x20)
   t20 = (v4526 >> (zext<64>(extract<7:0>(v4517)) & 0x3f))
   t21 = (v4533 ^ v4511)
   t22 = (v4540 * v4500)
   t23 = (v4496 ^ v4547)
   t24 = (v4560 ^ v4558)
   t25 = (v4562 * v4558)
   t26 = (v4573 >> 0x3c)
   t27 = (v4582 >> 0x20)
   t28 = (v4584 >> (zext<64>(extract<7:0>(v4575)) & 0x3f))
   t29 = (v4598 ^ v4551)
   t30 = (v4591 ^ v4569)
   t31 = (v4607 * v4558)
   t32 = (v4614 ^ v4547)
   t33 = (v4625 ^ v4618)
   t34 = (v4627 | v4600)
   t35 = concat(0x0, ((v4646 == 1) ? 0x1 : 0x0))
   t36 = (v4442 ^ v4650)
   t37 = (v4652 * v4650)
   t38 = (v4663 >> 0x3c)
   t39 = (v4672 >> 0x20)
   t40 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t41 = (v4681 ^ v4659)
   t42 = (v4688 * v4650)
   t43 = (v4695 ^ v4547)
   t44 = concat(0x0, ((v4721 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4725)
   t46 = (v4733 * v4726)
   t47 = (v4741 - v4735)
   t48 = (v4735 + v4771)
   t49 = zext<?>(v5190)
   t50 = (v4890 * v5191)
   t51 = (v5208 + v5216)
   t52 = (v7262 - v7242)
   t53 = -(v7242)
   t54 = (v7515 * v7517)
   t55 = (v7629 - v7631)
   t56 = (v7664 - v7645)
   t57 = (v7666 + v7657)
   t58 = (v7682 * v7684)
   t59 = (v7684 - v7645)
   t60 = (v7710 + v7702)
   t61 = (v7686 - v7645)
   t62 = (v7948 - v7946)
   t63 = -(v7964)
   t64 = (v8026 - v8018)
   t65 = (v8028 + v8036)
   t66 = -(v8149)
   t67 = -(v8219)
   t68 = -(v8258)
   t69 = -(v8514)
   t70 = -(v11352)
   t71 = (v11832 + v11840)
   t72 = (v12404 + v11832)
   t73 = (v12412 - v11844)
   t74 = (v12467 + v12475)
   t75 = (v11844 + v12499)
   t76 = (v12533 >> 0x2a)
   t77 = zext<?>(v12542)
   t78 = (v12499 & v12555)
   t79 = (v12564 + 0x8)
   t80 = (v12572 & v12555)
   t81 = zext<?>(v12595)
   t82 = (v12596 << 0x2a)
   t83 = (v12604 | v12580)
   t84 = (v12627 - v12611)
   t85 = (v12643 + v12635)
   t86 = (v12665 - v12657)
   t87 = (v12850 - v12657)
   t88 = (v13405 + v13401)
   t89 = (v13413 - v12675)
   t90 = (v12657 + v12675)
   t91 = (v14789 - v14805)
   t92 = (v15496 - v15492)
   t93 = (v16345 - v16305)
   t94 = (v16305 + v16355)
   t95 = (v16482 - v16359)
   t96 = (v16514 - v16359)
   t97 = (v16552 - v16544)
   t98 = (v17115 - v17125)
   t99 = (v17196 * v17190)
  t100 = (v17202 + v17210)
  t101 = (v17218 + v17214)
  t102 = (v17230 * v17216)
  t103 = (v17280 - v17296)
  t104 = (v17288 + v17296)
  t105 = (v17343 + v17351)
  t106 = (v22554 + v22570)
  t107 = (v22562 + v22574)
  t108 = (v22629 * v22570)
  t109 = (v22631 + v22554)
  t110 = (v22621 - v22574)
  t111 = (v22635 - v22574)
  t112 = (v22658 - v22574)
  t113 = (v23176 * v18163)
  t114 = extract<63:56>(v2059)
  t115 = extract<55:48>(v2059)
  t116 = extract<47:40>(v2059)
  t117 = extract<39:32>(v2059)
  t118 = extract<31:24>(v2059)
  t119 = extract<23:16>(v2059)
  t120 = extract<15:8>(v2059)
  t121 = extract<63:56>(v2050)
  t122 = extract<55:48>(v2050)
  t123 = extract<47:40>(v2050)
  t124 = extract<39:32>(v2050)
  t125 = extract<31:24>(v2050)
  t126 = extract<23:16>(v2050)
  t127 = extract<15:8>(v2050)
  t128 = extract<63:56>(v2056)
  t129 = extract<55:48>(v2056)
  t130 = extract<47:40>(v2056)
  t131 = extract<39:32>(v2056)
  t132 = extract<31:24>(v2056)
  t133 = extract<23:16>(v2056)
  t134 = extract<15:8>(v2056)
  t135 = extract<63:56>(v2048)
  t136 = extract<55:48>(v2048)
  t137 = extract<47:40>(v2048)
  t138 = extract<39:32>(v2048)
  t139 = extract<31:24>(v2048)
  t140 = extract<23:16>(v2048)
  t141 = extract<15:8>(v2048)
  t142 = extract<63:56>(v2049)
  t143 = extract<55:48>(v2049)
  t144 = extract<47:40>(v2049)
  t145 = extract<39:32>(v2049)
  t146 = extract<31:24>(v2049)
  t147 = extract<23:16>(v2049)
  t148 = extract<15:8>(v2049)
  t149 = extract<63:56>(v2055)
  t150 = extract<55:48>(v2055)
  t151 = extract<47:40>(v2055)
  t152 = extract<39:32>(v2055)
  t153 = extract<31:24>(v2055)
  t154 = extract<23:16>(v2055)
  t155 = extract<15:8>(v2055)
  t156 = extract<63:56>(v2054)
  t157 = extract<55:48>(v2054)
  t158 = extract<47:40>(v2054)
  t159 = extract<39:32>(v2054)
  t160 = extract<31:24>(v2054)
  t161 = extract<23:16>(v2054)
  t162 = extract<15:8>(v2054)
  t163 = extract<63:56>(v2051)
  t164 = extract<55:48>(v2051)
  t165 = extract<47:40>(v2051)
  t166 = extract<39:32>(v2051)
  t167 = extract<31:24>(v2051)
  t168 = extract<23:16>(v2051)
  t169 = extract<15:8>(v2051)
  t170 = extract<63:56>(v2247)
  t171 = extract<55:48>(v2247)
  t172 = extract<47:40>(v2247)
  t173 = extract<39:32>(v2247)
  t174 = extract<31:24>(v2247)
  t175 = extract<23:16>(v2247)
  t176 = extract<15:8>(v2247)
  t177 = extract<63:56>(v2058)
  t178 = extract<55:48>(v2058)
  t179 = extract<47:40>(v2058)
  t180 = extract<39:32>(v2058)
  t181 = extract<31:24>(v2058)
  t182 = extract<23:16>(v2058)
  t183 = extract<15:8>(v2058)
  t184 = extract<63:56>(v2053)
  t185 = extract<55:48>(v2053)
  t186 = extract<47:40>(v2053)
  t187 = extract<39:32>(v2053)
  t188 = extract<31:24>(v2053)
  t189 = extract<23:16>(v2053)
  t190 = extract<15:8>(v2053)
  t191 = extract<63:56>(v2057)
  t192 = extract<55:48>(v2057)
  t193 = extract<47:40>(v2057)
  t194 = extract<39:32>(v2057)
  t195 = extract<31:24>(v2057)
  t196 = extract<23:16>(v2057)
  t197 = extract<15:8>(v2057)
  t198 = extract<63:56>(v2805)
  t199 = extract<55:48>(v2805)
  t200 = extract<47:40>(v2805)
  t201 = extract<39:32>(v2805)
  t202 = extract<31:24>(v2805)
  t203 = extract<23:16>(v2805)
  t204 = extract<15:8>(v2805)
  t205 = extract<63:56>(v2974)
  t206 = extract<55:48>(v2974)
  t207 = extract<47:40>(v2974)
  t208 = extract<39:32>(v2974)
  t209 = extract<31:24>(v2974)
  t210 = extract<23:16>(v2974)
  t211 = extract<15:8>(v2974)
  t212 = extract<63:56>(v3000)
  t213 = extract<55:48>(v3000)
  t214 = extract<47:40>(v3000)
  t215 = extract<39:32>(v3000)
  t216 = extract<31:24>(v3000)
  t217 = extract<23:16>(v3000)
  t218 = extract<15:8>(v3000)
  t219 = extract<63:56>(v3013)
  t220 = extract<55:48>(v3013)
  t221 = extract<47:40>(v3013)
  t222 = extract<39:32>(v3013)
  t223 = extract<31:24>(v3013)
  t224 = extract<23:16>(v3013)
  t225 = extract<15:8>(v3013)
  t226 = extract<63:56>(v3026)
  t227 = extract<55:48>(v3026)
  t228 = extract<47:40>(v3026)
  t229 = extract<39:32>(v3026)
  t230 = extract<31:24>(v3026)
  t231 = extract<23:16>(v3026)
  t232 = extract<15:8>(v3026)
  t233 = extract<63:56>(v3039)
  t234 = extract<55:48>(v3039)
  t235 = extract<47:40>(v3039)
  t236 = extract<39:32>(v3039)
  t237 = extract<31:24>(v3039)
  t238 = extract<23:16>(v3039)
  t239 = extract<15:8>(v3039)
  t240 = extract<63:56>(v3052)
  t241 = extract<55:48>(v3052)
  t242 = extract<47:40>(v3052)
  t243 = extract<39:32>(v3052)
  t244 = extract<31:24>(v3052)
  t245 = extract<23:16>(v3052)
  t246 = extract<15:8>(v3052)
  t247 = extract<63:56>(v3065)
  t248 = extract<55:48>(v3065)
  t249 = extract<47:40>(v3065)
  t250 = extract<39:32>(v3065)
  t251 = extract<31:24>(v3065)
  t252 = extract<23:16>(v3065)
  t253 = extract<15:8>(v3065)
  t254 = extract<63:56>(v3091)
  t255 = extract<55:48>(v3091)
  t256 = extract<47:40>(v3091)
  t257 = extract<39:32>(v3091)
  t258 = extract<31:24>(v3091)
  t259 = extract<23:16>(v3091)
  t260 = extract<15:8>(v3091)
  t261 = extract<63:56>(v3104)
  t262 = extract<55:48>(v3104)
  t263 = extract<47:40>(v3104)
  t264 = extract<39:32>(v3104)
  t265 = extract<31:24>(v3104)
  t266 = extract<23:16>(v3104)
  t267 = extract<15:8>(v3104)
  t268 = extract<63:56>(v3145)
  t269 = extract<55:48>(v3145)
  t270 = extract<47:40>(v3145)
  t271 = extract<39:32>(v3145)
  t272 = extract<31:24>(v3145)
  t273 = extract<23:16>(v3145)
  t274 = extract<15:8>(v3145)
  t275 = (0x1a31c18b * extract<31:0>(v3104))
  t276 = (v4344 & 0x7ffff)
  t277 = (v4344 >> 0x13)
  t278 = (extract<31:0>(v4425) << 0x13)
  t279 = (v4433 | v4363)
  t280 = (v4699 - v4706)
  t281 = (extract<31:0>(v4723) & extract<31:0>(v4648))
  t282 = (0x1 | v4725)
  t283 = extract<63:56>(v7361)
  t284 = extract<55:48>(v7361)
  t285 = extract<47:40>(v7361)
  t286 = extract<39:32>(v7361)
  t287 = extract<31:24>(v7361)
  t288 = extract<23:16>(v7361)
  t289 = extract<15:8>(v7361)
  t290 = extract<63:56>(v7792)
  t291 = extract<55:48>(v7792)
  t292 = extract<47:40>(v7792)
  t293 = extract<39:32>(v7792)
  t294 = extract<31:24>(v7792)
  t295 = extract<23:16>(v7792)
  t296 = extract<15:8>(v7792)
  t297 = extract<63:56>(v7931)
  t298 = extract<55:48>(v7931)
  t299 = extract<47:40>(v7931)
  t300 = extract<39:32>(v7931)
  t301 = extract<31:24>(v7931)
  t302 = extract<23:16>(v7931)
  t303 = extract<15:8>(v7931)
  t304 = extract<63:56>(v7988)
  t305 = extract<55:48>(v7988)
  t306 = extract<47:40>(v7988)
  t307 = extract<39:32>(v7988)
  t308 = extract<31:24>(v7988)
  t309 = extract<23:16>(v7988)
  t310 = extract<15:8>(v7988)
  t311 = extract<63:56>(v8165)
  t312 = extract<55:48>(v8165)
  t313 = extract<47:40>(v8165)
  t314 = extract<39:32>(v8165)
  t315 = extract<31:24>(v8165)
  t316 = extract<23:16>(v8165)
  t317 = extract<15:8>(v8165)
  t318 = extract<63:56>(v8235)
  t319 = extract<55:48>(v8235)
  t320 = extract<47:40>(v8235)
  t321 = extract<39:32>(v8235)
  t322 = extract<31:24>(v8235)
  t323 = extract<23:16>(v8235)
  t324 = extract<15:8>(v8235)
  t325 = extract<63:56>(v8306)
  t326 = extract<55:48>(v8306)
  t327 = extract<47:40>(v8306)
  t328 = extract<39:32>(v8306)
  t329 = extract<31:24>(v8306)
  t330 = extract<23:16>(v8306)
  t331 = extract<15:8>(v8306)
  t332 = extract<63:56>(v8530)
  t333 = extract<55:48>(v8530)
  t334 = extract<47:40>(v8530)
  t335 = extract<39:32>(v8530)
  t336 = extract<31:24>(v8530)
  t337 = extract<23:16>(v8530)
  t338 = extract<15:8>(v8530)
  t339 = extract<63:56>(v8998)
  t340 = extract<55:48>(v8998)
  t341 = extract<47:40>(v8998)
  t342 = extract<39:32>(v8998)
  t343 = extract<31:24>(v8998)
  t344 = extract<23:16>(v8998)
  t345 = extract<15:8>(v8998)
  t346 = extract<63:56>(v9002)
  t347 = extract<55:48>(v9002)
  t348 = extract<47:40>(v9002)
  t349 = extract<39:32>(v9002)
  t350 = extract<31:24>(v9002)
  t351 = extract<23:16>(v9002)
  t352 = extract<15:8>(v9002)
  t353 = extract<63:56>(v9022)
  t354 = extract<55:48>(v9022)
  t355 = extract<47:40>(v9022)
  t356 = extract<39:32>(v9022)
  t357 = extract<31:24>(v9022)
  t358 = extract<23:16>(v9022)
  t359 = extract<15:8>(v9022)
  t360 = extract<63:56>(v9018)
  t361 = extract<55:48>(v9018)
  t362 = extract<47:40>(v9018)
  t363 = extract<39:32>(v9018)
  t364 = extract<31:24>(v9018)
  t365 = extract<23:16>(v9018)
  t366 = extract<15:8>(v9018)
  t367 = extract<63:56>(v8976)
  t368 = extract<55:48>(v8976)
  t369 = extract<47:40>(v8976)
  t370 = extract<39:32>(v8976)
  t371 = extract<31:24>(v8976)
  t372 = extract<23:16>(v8976)
  t373 = extract<15:8>(v8976)
  t374 = extract<63:56>(v9032)
  t375 = extract<55:48>(v9032)
  t376 = extract<47:40>(v9032)
  t377 = extract<39:32>(v9032)
  t378 = extract<31:24>(v9032)
  t379 = extract<23:16>(v9032)
  t380 = extract<15:8>(v9032)
  t381 = extract<63:56>(v9010)
  t382 = extract<55:48>(v9010)
  t383 = extract<47:40>(v9010)
  t384 = extract<39:32>(v9010)
  t385 = extract<31:24>(v9010)
  t386 = extract<23:16>(v9010)
  t387 = extract<15:8>(v9010)
  t388 = extract<63:56>(v9322)
  t389 = extract<55:48>(v9322)
  t390 = extract<47:40>(v9322)
  t391 = extract<39:32>(v9322)
  t392 = extract<31:24>(v9322)
  t393 = extract<23:16>(v9322)
  t394 = extract<15:8>(v9322)
  t395 = extract<63:56>(v9316)
  t396 = extract<55:48>(v9316)
  t397 = extract<47:40>(v9316)
  t398 = extract<39:32>(v9316)
  t399 = extract<31:24>(v9316)
  t400 = extract<23:16>(v9316)
  t401 = extract<15:8>(v9316)
  t402 = extract<63:56>(v8992)
  t403 = extract<55:48>(v8992)
  t404 = extract<47:40>(v8992)
  t405 = extract<39:32>(v8992)
  t406 = extract<31:24>(v8992)
  t407 = extract<23:16>(v8992)
  t408 = extract<15:8>(v8992)
  t409 = extract<63:56>(v9337)
  t410 = extract<55:48>(v9337)
  t411 = extract<47:40>(v9337)
  t412 = extract<39:32>(v9337)
  t413 = extract<31:24>(v9337)
  t414 = extract<23:16>(v9337)
  t415 = extract<15:8>(v9337)
  t416 = extract<63:56>(v9334)
  t417 = extract<55:48>(v9334)
  t418 = extract<47:40>(v9334)
  t419 = extract<39:32>(v9334)
  t420 = extract<31:24>(v9334)
  t421 = extract<23:16>(v9334)
  t422 = extract<15:8>(v9334)
  t423 = extract<63:56>(v9529)
  t424 = extract<55:48>(v9529)
  t425 = extract<47:40>(v9529)
  t426 = extract<39:32>(v9529)
  t427 = extract<31:24>(v9529)
  t428 = extract<23:16>(v9529)
  t429 = extract<15:8>(v9529)
  t430 = extract<63:56>(v9325)
  t431 = extract<55:48>(v9325)
  t432 = extract<47:40>(v9325)
  t433 = extract<39:32>(v9325)
  t434 = extract<31:24>(v9325)
  t435 = extract<23:16>(v9325)
  t436 = extract<15:8>(v9325)
  t437 = extract<63:56>(v9331)
  t438 = extract<55:48>(v9331)
  t439 = extract<47:40>(v9331)
  t440 = extract<39:32>(v9331)
  t441 = extract<31:24>(v9331)
  t442 = extract<23:16>(v9331)
  t443 = extract<15:8>(v9331)
  t444 = extract<63:56>(v9319)
  t445 = extract<55:48>(v9319)
  t446 = extract<47:40>(v9319)
  t447 = extract<39:32>(v9319)
  t448 = extract<31:24>(v9319)
  t449 = extract<23:16>(v9319)
  t450 = extract<15:8>(v9319)
  t451 = extract<63:56>(v10087)
  t452 = extract<55:48>(v10087)
  t453 = extract<47:40>(v10087)
  t454 = extract<39:32>(v10087)
  t455 = extract<31:24>(v10087)
  t456 = extract<23:16>(v10087)
  t457 = extract<15:8>(v10087)
  t458 = extract<63:56>(v10214)
  t459 = extract<55:48>(v10214)
  t460 = extract<47:40>(v10214)
  t461 = extract<39:32>(v10214)
  t462 = extract<31:24>(v10214)
  t463 = extract<23:16>(v10214)
  t464 = extract<15:8>(v10214)
  t465 = extract<63:56>(v10247)
  t466 = extract<55:48>(v10247)
  t467 = extract<47:40>(v10247)
  t468 = extract<39:32>(v10247)
  t469 = extract<31:24>(v10247)
  t470 = extract<23:16>(v10247)
  t471 = extract<15:8>(v10247)
  t472 = extract<63:56>(v10273)
  t473 = extract<55:48>(v10273)
  t474 = extract<47:40>(v10273)
  t475 = extract<39:32>(v10273)
  t476 = extract<31:24>(v10273)
  t477 = extract<23:16>(v10273)
  t478 = extract<15:8>(v10273)
  t479 = extract<63:56>(v10299)
  t480 = extract<55:48>(v10299)
  t481 = extract<47:40>(v10299)
  t482 = extract<39:32>(v10299)
  t483 = extract<31:24>(v10299)
  t484 = extract<23:16>(v10299)
  t485 = extract<15:8>(v10299)
  t486 = extract<63:56>(v11352)
  t487 = extract<55:48>(v11352)
  t488 = extract<47:40>(v11352)
  t489 = extract<39:32>(v11352)
  t490 = extract<31:24>(v11352)
  t491 = extract<23:16>(v11352)
  t492 = extract<15:8>(v11352)
  t493 = extract<63:56>(v12499)
  t494 = extract<55:48>(v12499)
  t495 = extract<47:40>(v12499)
  t496 = extract<39:32>(v12499)
  t497 = extract<31:24>(v12499)
  t498 = extract<23:16>(v12499)
  t499 = extract<15:8>(v12499)
  t500 = extract<31:0>(v12535)
  t501 = (v12580 - v12557)
  t502 = (v12542 + zext<?>(v12589))
  t503 = extract<63:56>(v16586)
  t504 = extract<55:48>(v16586)
  t505 = extract<47:40>(v16586)
  t506 = extract<39:32>(v16586)
  t507 = extract<31:24>(v16586)
  t508 = extract<23:16>(v16586)
  t509 = extract<15:8>(v16586)
  t510 = extract<63:56>(v17322)
  t511 = extract<55:48>(v17322)
  t512 = extract<47:40>(v17322)
  t513 = extract<39:32>(v17322)
  t514 = extract<31:24>(v17322)
  t515 = extract<23:16>(v17322)
  t516 = extract<15:8>(v17322)
  t517 = extract<63:56>(v17917)
  t518 = extract<55:48>(v17917)
  t519 = extract<47:40>(v17917)
  t520 = extract<39:32>(v17917)
  t521 = extract<31:24>(v17917)
  t522 = extract<23:16>(v17917)
  t523 = extract<15:8>(v17917)
  t524 = extract<63:56>(v18009)
  t525 = extract<55:48>(v18009)
  t526 = extract<47:40>(v18009)
  t527 = extract<39:32>(v18009)
  t528 = extract<31:24>(v18009)
  t529 = extract<23:16>(v18009)
  t530 = extract<15:8>(v18009)
  t531 = extract<63:56>(v18163)
  t532 = extract<55:48>(v18163)
  t533 = extract<47:40>(v18163)
  t534 = extract<39:32>(v18163)
  t535 = extract<31:24>(v18163)
  t536 = extract<23:16>(v18163)
  t537 = extract<15:8>(v18163)
  t538 = extract<63:56>(v22776)
  t539 = extract<55:48>(v22776)
  t540 = extract<47:40>(v22776)
  t541 = extract<39:32>(v22776)
  t542 = extract<31:24>(v22776)
  t543 = extract<23:16>(v22776)
  t544 = extract<15:8>(v22776)
  t545 = extract<63:56>(v23184)
  t546 = extract<55:48>(v23184)
  t547 = extract<47:40>(v23184)
  t548 = extract<39:32>(v23184)
  t549 = extract<31:24>(v23184)
  t550 = extract<23:16>(v23184)
  t551 = extract<15:8>(v23184)
  t552 = extract<63:56>(v23602)
  t553 = extract<55:48>(v23602)
  t554 = extract<47:40>(v23602)
  t555 = extract<39:32>(v23602)
  t556 = extract<31:24>(v23602)
  t557 = extract<23:16>(v23602)
  t558 = extract<15:8>(v23602)
  t559 = extract<63:56>(v23795)
  t560 = extract<55:48>(v23795)
  t561 = extract<47:40>(v23795)
  t562 = extract<39:32>(v23795)
  t563 = extract<31:24>(v23795)
  t564 = extract<23:16>(v23795)
  t565 = extract<15:8>(v23795)
  t566 = extract<63:56>(v23836)
  t567 = extract<55:48>(v23836)
  t568 = extract<47:40>(v23836)
  t569 = extract<39:32>(v23836)
  t570 = extract<31:24>(v23836)
  t571 = extract<23:16>(v23836)
  t572 = extract<15:8>(v23836)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810fad92: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180aebfc2: mov rbp, rsp
    rbp = v2770;

    // 0x180aebfcc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180aebfd7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180aebfe3: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180aebfeb: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180aec007: mov rbx, rcx
    rbx = v2831;

    // 0x180aec00d: mov rax, rbx
    rax = v2835;

    // 0x180aec084: imul rsi, rax
    rsi = v2855;

    // 0x180aec088: mov rdx, rax
    rdx = v2966;

    // 0x180aec08b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180aec094: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180aec0a0: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180aec0ac: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180aec0bb: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180aec0ca: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180aec0d9: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180aec0e8: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180aec106: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180aec115: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180aec142: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x180aec14a: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180aec16a: mov rsi, rbx
    rsi = v2835;

    // 0x180aec17d: imul rdi, rdx
    rdi = v3198;

    // 0x180aec1bc: mov rdi, rbx
    rdi = v2835;

    // 0x180aec1cf: imul r8, rdx
    r8 = v3279;

    // 0x180aec20e: mov rdi, rbx
    rdi = v2835;

    // 0x180aec221: imul r8, rdx
    r8 = v3360;

    // 0x180aec24a: mov rsi, rbx
    rsi = v2835;

    // 0x180aec274: imul rdi, rdx
    rdi = v3433;

    // 0x180aec2af: mov rdi, rbx
    rdi = v2835;

    // 0x180aec2ca: add rsi, rax
    rsi = v3495;

    // 0x180aec2ea: mov r9, qword ptr [rbp - 0x10]
    r9 = v2901;

    // 0x180aec302: sub rax, rdi
    rax = v3615;

    // 0x180aec315: add rsi, rdi
    rsi = v3641;

    // 0x180aec31c: add rsi, r8
    rsi = v3649;

    // 0x180aec31f: mov rax, r14
    rax = v3318;

    // 0x180aec322: sub rax, r10
    rax = v3669;

    // 0x180aec33d: sub rdi, r10
    rdi = v3696;

    // 0x180aec344: sub rdi, rax
    rdi = v3703;

    // 0x180aec354: add rax, r10
    rax = v3143;

    // 0x180aec35b: add r8, rax
    r8 = v3740;

    // 0x180aec379: mov rsi, r11
    rsi = v2818;

    // 0x180aec4ca: add rsi, qword ptr [rbp - 0xa8]
    rsi = t1;

    // 0x180aec4d1: sub rsi, rcx
    rsi = v4135;

    // 0x180aec4d4: add rcx, rax
    rcx = v4093;

    // 0x180aec4d7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2901;

    // 0x180aec4ef: sub rax, rsi
    rax = v4174;

    // 0x180aec502: add rcx, rsi
    rcx = v4200;

    // 0x180aec509: add rcx, rdi
    rcx = v4208;

    // 0x180aec546: imul rsi, rdi
    rsi = v4262;

    // 0x180aec579: imul r12d, dword ptr [rbp - 0xb0]
    r12 = t2;

    // 0x180aec586: mov ecx, r12d
    rcx = t2;

    // 0x180aec589: and ecx, eax
    rcx = t3;

    // 0x180aec58b: lea esi, [rdx + r12]
    rsi = t2;

    // 0x180aec58f: and esi, eax
    rsi = t4;

    // 0x180aec5ba: shr r12d, 0x13
    r12 = t5;

    // 0x180aec5c0: adc r12w, ax
    r12 = t6;

    // 0x180aec5c4: shl r12d, 0x13
    r12 = t7;

    // 0x180aec5c8: or r12d, esi
    r12 = t8;

    // 0x180aec5d5: mov r8, r12
    r8 = v4442;

    // 0x180aec5d8: xor r8, rax
    r8 = t9;

    // 0x180aec5db: imul r8, rax
    r8 = t10;

    // 0x180aec5df: mov rcx, r8
    rcx = v4460;

    // 0x180aec5e2: shr rcx, 0x3c
    rcx = t11;

    // 0x180aec5e6: mov rsi, r8
    rsi = v4460;

    // 0x180aec5e9: shr rsi, 0x20
    rsi = t12;

    // 0x180aec5ed: shr rsi, cl
    rsi = t13;

    // 0x180aec5f0: xor rsi, r8
    rsi = t14;

    // 0x180aec5f3: imul rsi, rax
    rsi = t15;

    // 0x180aec601: mov r14, r12
    r14 = v4442;

    // 0x180aec604: xor r14, rax
    r14 = t16;

    // 0x180aec607: imul r14, rax
    r14 = t17;

    // 0x180aec60b: mov rcx, r14
    rcx = v4511;

    // 0x180aec60e: shr rcx, 0x3c
    rcx = t18;

    // 0x180aec612: mov r8, r14
    r8 = v4511;

    // 0x180aec615: shr r8, 0x20
    r8 = t19;

    // 0x180aec619: shr r8, cl
    r8 = t20;

    // 0x180aec61c: xor r8, r14
    r8 = t21;

    // 0x180aec61f: imul r8, rax
    r8 = t22;

    // 0x180aec623: xor rsi, r8
    rsi = t23;

    // 0x180aec630: mov r15, r12
    r15 = v4442;

    // 0x180aec633: xor r15, rax
    r15 = t24;

    // 0x180aec636: imul r15, rax
    r15 = t25;

    // 0x180aec63a: mov rcx, r15
    rcx = v4569;

    // 0x180aec63d: shr rcx, 0x3c
    rcx = t26;

    // 0x180aec641: mov r14, r15
    r14 = v4569;

    // 0x180aec644: shr r14, 0x20
    r14 = t27;

    // 0x180aec648: shr r14, cl
    r14 = t28;

    // 0x180aec655: xor rcx, rsi
    rcx = t29;

    // 0x180aec658: xor r14, r15
    r14 = t30;

    // 0x180aec65b: imul r14, rax
    r14 = t31;

    // 0x180aec65f: xor r14, r8
    r14 = t32;

    // 0x180aec66c: xor rsi, r14
    rsi = t33;

    // 0x180aec671: or rsi, rcx
    rsi = t34;

    // 0x180aec674: sete al
    rax = t35;

    // 0x180aec681: xor r12, rsi
    r12 = t36;

    // 0x180aec684: imul r12, rsi
    r12 = t37;

    // 0x180aec688: mov rcx, r12
    rcx = v4659;

    // 0x180aec68b: shr rcx, 0x3c
    rcx = t38;

    // 0x180aec68f: mov r15, r12
    r15 = v4659;

    // 0x180aec692: shr r15, 0x20
    r15 = t39;

    // 0x180aec696: shr r15, cl
    r15 = t40;

    // 0x180aec699: xor r15, r12
    r15 = t41;

    // 0x180aec69c: imul r15, rsi
    r15 = t42;

    // 0x180aec6a0: xor r15, r8
    r15 = t43;

    // 0x180aec6b3: sete r14b
    r14 = t44;

    // 0x180aec6b7: and r14d, eax
    r14 = t45;

    // 0x180aec6be: imul rax, r14
    rax = t46;

    // 0x180aec6c2: mov r8, qword ptr [rbp - 0x28]
    r8 = v2835;

    // 0x180aec6c9: sub r10, rax
    r10 = t47;

    // 0x180aec6cc: imul r10, rdi
    r10 = v4749;

    // 0x180aec6e7: add rax, rdi
    rax = t48;

    // 0x180aec70b: imul rax, qword ptr [rbp - 0x38]
    rax = v4819;

    // 0x180aec713: mov r12, r11
    r12 = v2818;

    // 0x180aec74b: mov r9, r10
    r9 = v4798;

    // 0x180aec74e: xor r9, r8
    r9 = v4898;

    // 0x180aec755: mov rcx, r9
    rcx = v4909;

    // 0x180aec75c: mov rdx, r9
    rdx = v4909;

    // 0x180aec770: mov rbx, r10
    rbx = v4798;

    // 0x180aec773: xor rbx, r11
    rbx = v4938;

    // 0x180aec77a: mov rcx, rbx
    rcx = v4949;

    // 0x180aec781: mov r15, rbx
    r15 = v4949;

    // 0x180aec7b3: mov r11, r10
    r11 = v4798;

    // 0x180aec7b6: xor r11, r8
    r11 = v5016;

    // 0x180aec7bd: mov rcx, r11
    rcx = v5027;

    // 0x180aec7c4: mov rbx, r11
    rbx = v5027;

    // 0x180aec7f5: or rcx, r9
    rcx = v5009;

    // 0x180aec806: xor r10, r9
    r10 = v5108;

    // 0x180aec80d: mov rcx, r10
    rcx = v5117;

    // 0x180aec814: mov r11, r10
    r11 = v5117;

    // 0x180aec83d: or edx, r14d
    rdx = t49;

    // 0x180aec850: imul rdi, rdx
    rdi = t50;

    // 0x180aec854: add rcx, rdi
    rcx = t51;

    // 0x180aec857: mov r11, qword ptr [rbp - 0x30]
    r11 = v3528;

    // 0x180aec869: mov rbx, r13
    rbx = v2820;

    // 0x180aec86f: lea rdi, [r15 + rcx]
    rdi = v5085;

    // 0x180aec893: mov r13, qword ptr [rbp - 0x10]
    r13 = v2901;

    // 0x180aec89b: sub rax, r9
    rax = v5274;

    // 0x180aec8ae: add r15, rcx
    r15 = v5306;

    // 0x180aec8b1: add r15, r9
    r15 = v5314;

    // 0x180aec8b4: mov r12, qword ptr [rbp - 0x78]
    r12 = v2880;

    // 0x180aec8c6: mov r10, qword ptr [rbp - 0x80]
    r10 = v3143;

    // 0x180aec8ca: mov r9, r10
    r9 = v5338;

    // 0x180aec8cd: xor r9, rdi
    r9 = v5336;

    // 0x180aec8d4: mov rcx, r9
    rcx = v5349;

    // 0x180aec8db: mov rax, r9
    rax = v5349;

    // 0x180aec8e5: add r15, r8
    r15 = v5322;

    // 0x180aec8ec: mov r8, r10
    r8 = v5338;

    // 0x180aec8ef: mov r14, r10
    r14 = v5338;

    // 0x180aec8f2: xor r8, rsi
    r8 = v4650;

    // 0x180aec8f9: mov rcx, r8
    rcx = v5408;

    // 0x180aec900: mov r10, r8
    r10 = v5408;

    // 0x180aec932: mov r8, r14
    r8 = v5399;

    // 0x180aec935: xor r8, rsi
    r8 = v5476;

    // 0x180aec93c: mov rcx, r8
    rcx = v5487;

    // 0x180aec943: mov r9, r8
    r9 = v5487;

    // 0x180aec96e: mov r9, r14
    r9 = v5399;

    // 0x180aec971: xor r9, rsi
    r9 = v5543;

    // 0x180aec978: mov rcx, r9
    rcx = v5554;

    // 0x180aec97f: mov r10, r9
    r10 = v5554;

    // 0x180aec9b3: mov r9, r14
    r9 = v5399;

    // 0x180aec9b6: xor r9, r8
    r9 = v5626;

    // 0x180aec9bd: mov rcx, r9
    rcx = v5637;

    // 0x180aec9c4: mov r10, r9
    r10 = v5637;

    // 0x180aec9fc: mov rsi, r11
    rsi = v5228;

    // 0x180aeca0f: sub r11, rdi
    r11 = v5742;

    // 0x180aeca16: add r11, rdi
    r11 = v5716;

    // 0x180aeca23: mov r15, qword ptr [rbp - 0x18]
    r15 = v4303;

    // 0x180aeca27: mov r8, r15
    r8 = v5766;

    // 0x180aeca2a: xor r8, rdi
    r8 = v5764;

    // 0x180aeca31: mov rcx, r8
    rcx = v5777;

    // 0x180aeca38: mov rax, r8
    rax = v5777;

    // 0x180aeca4f: mov r10, r15
    r10 = v5766;

    // 0x180aeca52: xor r10, r9
    r10 = v5813;

    // 0x180aeca59: mov rcx, r10
    rcx = v5824;

    // 0x180aeca60: mov r8, r10
    r8 = v5824;

    // 0x180aeca82: mov r9, r15
    r9 = v5766;

    // 0x180aeca85: xor r9, rdi
    r9 = v5875;

    // 0x180aeca8c: mov rcx, r9
    rcx = v5886;

    // 0x180aeca93: mov r10, r9
    r10 = v5886;

    // 0x180aecace: mov r10, r15
    r10 = v5766;

    // 0x180aecad1: xor r10, r8
    r10 = v5958;

    // 0x180aecad8: mov rcx, r10
    rcx = v5969;

    // 0x180aecadf: mov r9, r10
    r9 = v5969;

    // 0x180aecb0a: sub r10, r11
    r10 = v6025;

    // 0x180aecb18: or eax, edx
    rax = t49;

    // 0x180aecb1c: mov rsi, rax
    rsi = v6053;

    // 0x180aecb2d: mov rdi, r14
    rdi = v5399;

    // 0x180aecb30: xor rdi, rax
    rdi = v6073;

    // 0x180aecb37: mov rcx, rdi
    rcx = v6084;

    // 0x180aecb3e: mov rdx, rdi
    rdx = v6084;

    // 0x180aecb55: mov r9, r14
    r9 = v5399;

    // 0x180aecb58: xor r9, r8
    r9 = v6120;

    // 0x180aecb5f: mov rcx, r9
    rcx = v6131;

    // 0x180aecb66: mov rdi, r9
    rdi = v6131;

    // 0x180aecb88: mov r8, r14
    r8 = v5399;

    // 0x180aecb8b: xor r8, rax
    r8 = v6182;

    // 0x180aecb92: mov rcx, r8
    rcx = v6193;

    // 0x180aecb99: mov r9, r8
    r9 = v6193;

    // 0x180aecbb0: mov rdi, rcx
    rdi = v6224;

    // 0x180aecbd1: mov r8, rax
    r8 = v6264;

    // 0x180aecbe1: mov rsi, r13
    rsi = v5282;

    // 0x180aecbeb: mov r15, r10
    r15 = v6284;

    // 0x180aecbfc: sub r13, rax
    r13 = v6314;

    // 0x180aecc0d: mov rcx, rdi
    rcx = v6231;

    // 0x180aecc24: mov r9, r14
    r9 = v5399;

    // 0x180aecc27: xor r9, r8
    r9 = v6367;

    // 0x180aecc2e: mov rcx, r9
    rcx = v6378;

    // 0x180aecc35: mov r10, r9
    r10 = v6378;

    // 0x180aecc62: mov rsi, rcx
    rsi = v6452;

    // 0x180aecc6f: mov r9, r14
    r9 = v5399;

    // 0x180aecc72: xor r9, r8
    r9 = v6456;

    // 0x180aecc79: mov rcx, r9
    rcx = v6467;

    // 0x180aecc80: mov r10, r9
    r10 = v6467;

    // 0x180aecca5: mov rcx, r10
    rcx = v6527;

    // 0x180aecca8: sub rcx, r11
    rcx = v6545;

    // 0x180aeccab: sub rcx, r15
    rcx = v6547;

    // 0x180aeccae: sub rcx, r13
    rcx = v6555;

    // 0x180aeccca: sub rax, rcx
    rax = v6324;

    // 0x180aeccd7: add r8, rax
    r8 = v6606;

    // 0x180aecce4: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4050;

    // 0x180aecceb: mov rax, rsi
    rax = v6618;

    // 0x180aeccee: xor rax, r9
    rax = v6616;

    // 0x180aeccf5: mov rcx, rax
    rcx = v6629;

    // 0x180aeccfc: mov rdx, rax
    rdx = v6629;

    // 0x180aecd13: mov r15, rsi
    r15 = v6618;

    // 0x180aecd16: mov r10, rsi
    r10 = v6618;

    // 0x180aecd19: xor r15, r14
    r15 = v6665;

    // 0x180aecd20: mov rcx, r15
    rcx = v6678;

    // 0x180aecd27: mov rax, r15
    rax = v6678;

    // 0x180aecd3c: mov rsi, r12
    rsi = v5330;

    // 0x180aecd69: mov rbx, r9
    rbx = v6785;

    // 0x180aecd7d: mov r14, r10
    r14 = v6669;

    // 0x180aecd80: xor r14, rdx
    r14 = v6800;

    // 0x180aecd87: mov rcx, r14
    rcx = v6811;

    // 0x180aecd8e: mov r15, r14
    r15 = v6811;

    // 0x180aecda2: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3451;

    // 0x180aecda9: mov r9, qword ptr [rbp - 0x20]
    r9 = v4852;

    // 0x180aecdda: mov r12, r10
    r12 = v6669;

    // 0x180aecddd: mov r14, r10
    r14 = v6669;

    // 0x180aecde0: xor r14, rdx
    r14 = v6891;

    // 0x180aecde7: mov rcx, r14
    rcx = v6904;

    // 0x180aecdee: mov r15, r14
    r15 = v6904;

    // 0x180aece23: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5378;

    // 0x180aece3f: xor r12, r15
    r12 = v7010;

    // 0x180aece46: mov rcx, r12
    rcx = v7019;

    // 0x180aece4d: mov rsi, r12
    rsi = v7019;

    // 0x180aece68: mov rax, rsi
    rax = v7059;

    // 0x180aece6b: sub rax, r11
    rax = v7077;

    // 0x180aece6e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6284;

    // 0x180aece72: sub rax, rsi
    rax = v7079;

    // 0x180aece75: sub rax, r13
    rax = v7089;

    // 0x180aece78: sub rax, rdi
    rax = v7097;

    // 0x180aece7b: sub rax, r8
    rax = v7105;

    // 0x180aece8b: add r11, qword ptr [rbp - 0xb8]
    r11 = v2792;

    // 0x180aece92: add r11, rsi
    r11 = v7131;

    // 0x180aece95: add r11, qword ptr [rbp - 0x10]
    r11 = v7139;

    // 0x180aece99: add r11, r8
    r11 = v7147;

    // 0x180aeceb2: mov rsi, rdx
    rsi = v7175;

    // 0x180aeceb9: add rax, rcx
    rax = v7165;

    // 0x180aecec0: mov r15, qword ptr [rbp - 0x28]
    r15 = v6053;

    // 0x180aecec4: mov rcx, r15
    rcx = v7218;

    // 0x180aecec7: mov r13, qword ptr [rbp - 0x38]
    r13 = v5724;

    // 0x180aececb: or rcx, r13
    rcx = v7222;

    // 0x180aeced2: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2805;

    // 0x180aecef9: mov r12, qword ptr [rbp - 0x110]
    r12 = v2947;

    // 0x180aecf00: mov rcx, r12
    rcx = v7260;

    // 0x180aecf03: sub rcx, rdi
    rcx = t52;

    // 0x180aecf06: add rcx, r9
    rcx = v7264;

    // 0x180aecf09: sub r9, rdi
    r9 = t53;

    // 0x180aecf0c: add r9, qword ptr [rbp - 0x50]
    r9 = v7280;

    // 0x180aecf10: add rdx, rdi
    rdx = v7242;

    // 0x180aecf13: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6498;

    // 0x180aecf17: mov r10, qword ptr [rbp - 0x70]
    r10 = v6332;

    // 0x180aecf1b: or rdi, r10
    rdi = v7306;

    // 0x180aecf22: mov rbx, rdi
    rbx = v7308;

    // 0x180aecf29: add rdx, rcx
    rdx = v7296;

    // 0x180aecf2c: sub r9, rcx
    r9 = v7288;

    // 0x180aecf2f: mov rcx, rsi
    rcx = v7186;

    // 0x180aecf32: or rcx, qword ptr [rbp - 0x18]
    rcx = v6744;

    // 0x180aecf3a: add r9, rdx
    r9 = v7332;

    // 0x180aecf4b: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2818;

    // 0x180aecf55: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4230;

    // 0x180aecf5c: sub rsi, rdi
    rsi = v7380;

    // 0x180aecf70: add rdx, rdi
    rdx = v7388;

    // 0x180aecf73: mov r8, qword ptr [rbp - 0x58]
    r8 = v2974;

    // 0x180aecf77: sub r8, rdx
    r8 = v7420;

    // 0x180aecf7a: mov rsi, r15
    rsi = v7218;

    // 0x180aecf81: mov r11, qword ptr [rbp - 0x20]
    r11 = v6988;

    // 0x180aecf85: mov rdi, r11
    rdi = v7436;

    // 0x180aecf88: sub rdi, rdx
    rdi = v7438;

    // 0x180aecf8b: add rdx, rsi
    rdx = v7432;

    // 0x180aecf8e: sub rdi, rsi
    rdi = v7440;

    // 0x180aecf91: sub r8, rsi
    r8 = v7422;

    // 0x180aecf98: add rdx, rdi
    rdx = v7472;

    // 0x180aecf9b: sub r8, rdi
    r8 = v7464;

    // 0x180aecfa2: add r8, rdx
    r8 = v7476;

    // 0x180aecfb3: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3000;

    // 0x180aecfba: imul rdx, rsi
    rdx = t54;

    // 0x180aecfbe: sub rsi, r11
    rsi = v7517;

    // 0x180aecfc1: mov rdi, r15
    rdi = v7218;

    // 0x180aecfc8: sub r12, r11
    r12 = v7260;

    // 0x180aecfcb: sub r12, rdi
    r12 = v7537;

    // 0x180aecfd2: mov rbx, r10
    rbx = v7306;

    // 0x180aecfd9: add rdi, r12
    rdi = v7553;

    // 0x180aecfdc: sub rsi, rdi
    rsi = v7523;

    // 0x180aecfdf: sub rdx, r8
    rdx = v7519;

    // 0x180aecfe6: sub rdx, r12
    rdx = v7577;

    // 0x180aecfe9: mov r10, qword ptr [rbp - 0x30]
    r10 = v6498;

    // 0x180aecff1: add rdi, rsi
    rdi = v7597;

    // 0x180aecff4: sub rdx, rsi
    rdx = v7587;

    // 0x180aecffb: add rdx, rdi
    rdx = v7601;

    // 0x180aecffe: mov rax, qword ptr [rbp - 0xf8]
    rax = v4771;

    // 0x180aed005: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2805;

    // 0x180aed00c: sub rax, rsi
    rax = t55;

    // 0x180aed013: add rax, rsi
    rax = v7631;

    // 0x180aed020: mov r11, qword ptr [rbp - 0x68]
    r11 = v5236;

    // 0x180aed027: mov rdi, r14
    rdi = v7378;

    // 0x180aed02a: sub rdi, rax
    rdi = t56;

    // 0x180aed02d: add rdi, rsi
    rdi = t57;

    // 0x180aed03a: mov r8, qword ptr [rbp - 0x140]
    r8 = v3013;

    // 0x180aed041: imul rsi, r8
    rsi = t58;

    // 0x180aed045: sub r8, rax
    r8 = t59;

    // 0x180aed04c: sub rdi, r15
    rdi = v7674;

    // 0x180aed059: add r12, rdi
    r12 = t60;

    // 0x180aed064: sub r8, rdi
    r8 = v7690;

    // 0x180aed067: add rdi, rax
    rdi = v7645;

    // 0x180aed06a: sub rsi, rax
    rsi = t61;

    // 0x180aed06d: sub rsi, r15
    rsi = v7742;

    // 0x180aed070: sub rsi, r12
    rsi = v7750;

    // 0x180aed077: mov rbx, r10
    rbx = v7595;

    // 0x180aed07a: add rdi, r8
    rdi = v7734;

    // 0x180aed07d: sub rsi, r8
    rsi = v7758;

    // 0x180aed084: add rsi, rdi
    rsi = v7772;

    // 0x180aed087: mov rax, qword ptr [rbp - 0xd0]
    rax = v6434;

    // 0x180aed0a9: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x180aed0b0: mov rax, qword ptr [rbp - 0x10]
    rax = v7199;

    // 0x180aed0bd: mov rax, qword ptr [rbp - 0x58]
    rax = v7496;

    // 0x180aed0df: or rax, rcx
    rax = v7906;

    // 0x180aed0ec: imul rdx, rax
    rdx = v7915;

    // 0x180aed0fd: imul rax, qword ptr [rbp - 0x150]
    rax = v3026;

    // 0x180aed10d: mov rax, qword ptr [rbp - 0x158]
    rax = v3039;

    // 0x180aed114: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3451;

    // 0x180aed11b: sub rdx, rax
    rdx = t62;

    // 0x180aed11e: mov r9, qword ptr [rbp - 0x50]
    r9 = v7308;

    // 0x180aed126: add rdx, rax
    rdx = v7946;

    // 0x180aed129: mov r8, qword ptr [rbp - 0x90]
    r8 = v4230;

    // 0x180aed130: mov rax, r8
    rax = v7972;

    // 0x180aed133: sub rax, rdx
    rax = t63;

    // 0x180aed13a: add rax, rdx
    rax = v7964;

    // 0x180aed152: mov r15, r11
    r15 = v7655;

    // 0x180aed158: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3052;

    // 0x180aed15f: sub rdi, rax
    rdi = t64;

    // 0x180aed16c: add rdi, rdx
    rdi = t65;

    // 0x180aed16f: mov r11, qword ptr [rbp - 0x40]
    r11 = v7224;

    // 0x180aed173: mov rsi, r11
    rsi = v8046;

    // 0x180aed17d: sub r8, rsi
    r8 = v8054;

    // 0x180aed183: sub rdi, rsi
    rdi = v8038;

    // 0x180aed186: add rsi, rax
    rsi = v8018;

    // 0x180aed189: mov rax, r8
    rax = v8070;

    // 0x180aed190: sub rdi, rax
    rdi = v8078;

    // 0x180aed193: add rsi, rax
    rsi = v8086;

    // 0x180aed1a7: add rax, rdi
    rax = v8118;

    // 0x180aed1b2: mov rax, qword ptr [rbp - 0xa8]
    rax = v3065;

    // 0x180aed1b9: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3982;

    // 0x180aed1c0: sub rdx, rax
    rdx = t66;

    // 0x180aed1c7: add rdx, rax
    rdx = v8149;

    // 0x180aed1d2: mov rax, qword ptr [rbp - 0x168]
    rax = v3078;

    // 0x180aed1d9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4050;

    // 0x180aed1e7: add rdx, rax
    rdx = v8184;

    // 0x180aed1f2: mov rax, qword ptr [rbp - 0x170]
    rax = v3091;

    // 0x180aed1f9: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4033;

    // 0x180aed200: sub rdx, rax
    rdx = t67;

    // 0x180aed207: add rdx, rax
    rdx = v8219;

    // 0x180aed212: mov rax, r9
    rax = v7958;

    // 0x180aed215: mov r14, r9
    r14 = v7958;

    // 0x180aed218: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3104;

    // 0x180aed231: add rdx, rsi
    rdx = v8258;

    // 0x180aed234: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4078;

    // 0x180aed23b: sub rdi, rsi
    rdi = t68;

    // 0x180aed24c: add rsi, rdi
    rsi = v8280;

    // 0x180aed253: add rsi, rdx
    rsi = v8270;

    // 0x180aed268: mov r8, qword ptr [rbp - 0x178]
    r8 = v3117;

    // 0x180aed26f: sub rax, r8
    rax = v8327;

    // 0x180aed277: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3130;

    // 0x180aed27e: sbb rdx, rdi
    rdx = v8339;

    // 0x180aed290: mov r10, qword ptr [rbp - 0xc8]
    r10 = v6785;

    // 0x180aed29a: mov r9, qword ptr [rbp - 0x18]
    r9 = v6744;

    // 0x180aed29e: or r10, r9
    r10 = v8378;

    // 0x180aed2a9: add r10, r8
    r10 = v8329;

    // 0x180aed2bf: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3143;

    // 0x180aed2c3: mov rsi, r11
    rsi = v8046;

    // 0x180aed2d8: add rax, rdx
    rax = v8433;

    // 0x180aed2e9: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3671;

    // 0x180aed2f0: add rsi, rdx
    rsi = v8461;

    // 0x180aed2f7: add rax, rsi
    rax = v8471;

    // 0x180aed2fa: sub rdx, rsi
    rdx = v8457;

    // 0x180aed301: add rdx, rax
    rdx = v8475;

    // 0x180aed30c: mov rax, qword ptr [rbp - 0x188]
    rax = v3145;

    // 0x180aed313: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3999;

    // 0x180aed31a: sub rdx, rax
    rdx = t69;

    // 0x180aed321: add rdx, rax
    rdx = v8514;

    // 0x180aed336: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2792;

    // 0x180aed34b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6988;

    // 0x180aed34f: sub rsi, rax
    rsi = v8573;

    // 0x180aed35c: add rdx, rsi
    rdx = v8583;

    // 0x180aed369: add rsi, rax
    rsi = v8593;

    // 0x180aed370: add rsi, rdx
    rsi = v8595;

    // 0x180aed3a3: add rax, rdx
    rax = v8649;

    // 0x180aed3ae: mov r11, qword ptr [rbp - 0x190]
    r11 = v2987;

    // 0x180aed3ca: sub rax, rdx
    rax = v8672;

    // 0x180aed3f0: add rax, rdx
    rax = v8718;

    // 0x180aed3f3: add rax, rsi
    rax = v8720;

    // 0x180aed41d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5698;

    // 0x180aed440: add rdx, rsi
    rdx = v8782;

    // 0x180aed448: sub rsi, rdx
    rsi = v8778;

    // 0x180aed455: add rdi, rsi
    rdi = v8804;

    // 0x180aed45d: sub rsi, rdi
    rsi = v8796;

    // 0x180aed46a: add r8, rsi
    r8 = v8826;

    // 0x180aed472: sub rsi, r8
    rsi = v8818;

    // 0x180aed47f: add r9, rsi
    r9 = v8848;

    // 0x180aed486: sub rsi, r9
    rsi = v8840;

    // 0x180aed493: add r10, rsi
    r10 = v8870;

    // 0x180aed49a: add rax, r11
    rax = v8670;

    // 0x180aed49d: add rax, rdx
    rax = v8884;

    // 0x180aed4a0: add rax, rdi
    rax = v8892;

    // 0x180aed4a3: add rax, r8
    rax = v8900;

    // 0x180aed4a6: add rax, r9
    rax = v8908;

    // 0x180aed4a9: add rax, r10
    rax = v8916;

    // 0x180aed4c4: pop rbp
    rbp = v2057;

    // 0x1803c4f51: mov rsp, r12
    rsp = v7829;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7361;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7855;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7621;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7792;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7931;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7988;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8130;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8165;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8200;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8235;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8306;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8495;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8530;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180002790: mov rbx, r8
    rbx = v8982;

    // 0x180002793: mov rdi, rcx
    rdi = v8990;

    // 0x1800027a0: mov r8, rcx
    r8 = v8990;

    // 0x1800027a7: mov r13, r8
    r13 = v9166;

    // 0x1800027ae: mov rcx, r8
    rcx = v9166;

    // 0x1800027b8: xor r13, r8
    r13 = v9188;

    // 0x1800027bf: xor r13, rdi
    r13 = v9202;

    // 0x1800027de: xor r15, rax
    r15 = v9221;

    // 0x180002965: mov rdi, r9
    rdi = v9004;

    // 0x180002974: mov rcx, rdi
    rcx = v9239;

    // 0x180002977: mov r8, rbx
    r8 = v9158;

    // 0x180291f30: mov rax, rcx
    rax = v9261;

    // 0x180002987: pop rbx
    rbx = v9010;

    // 0x180002988: pop rbp
    rbp = v9032;

    // 0x180002989: pop rdi
    rdi = v8976;

    // 0x18000298a: pop rsi
    rsi = v9018;

    // 0x18000298b: pop r12
    r12 = v9012;

    // 0x18000298d: pop r13
    r13 = v9022;

    // 0x18000298f: pop r14
    r14 = v9002;

    // 0x180002991: pop r15
    r15 = v8998;

    // 0x180390143: pop rax
    rax = v9277;

    // 0x18039025e: pop rbx
    rbx = v9316;

    // 0x18039025f: pop rax
    rax = v9405;

    // 0x1803901b4: pop rax
    rax = v9532;

    // 0x18093fa46: mov rax, qword ptr [r12]
    rax = v9959;

    // 0x180dd6431: mov rbp, rsp
    rbp = v10052;

    // 0x180dd643b: mov rax, qword ptr [r12]
    rax = v9992;

    // 0x180dd6446: mov rax, qword ptr [r12 + 8]
    rax = v9322;

    // 0x180dd644f: mov rax, qword ptr [r12 + 0x38]
    rax = v9263;

    // 0x180dd6458: mov rax, qword ptr [r12 + 0x50]
    rax = v9516;

    // 0x180dd6464: mov rax, qword ptr [r12 + 0x78]
    rax = v9261;

    // 0x180dd646d: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v9680;

    // 0x180dd6475: mov r13, qword ptr [r12 + 0x198]
    r13 = v10013;

    // 0x180dd649d: mov rdx, rsi
    rdx = v10169;

    // 0x180dd64ae: mov rcx, r8
    rcx = v10186;

    // 0x180dd64c1: mov rcx, qword ptr [r12 + 0x80]
    rcx = v8992;

    // 0x180dd64d7: add rax, rsi
    rax = v10231;

    // 0x180dd64da: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v9334;

    // 0x180dd64e9: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v9293;

    // 0x180dd64f8: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9529;

    // 0x180dd6507: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v9328;

    // 0x180dd6516: mov rcx, qword ptr [r12 + 0x120]
    rcx = v9325;

    // 0x180dd6525: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9693;

    // 0x180dd654c: mov rsi, rdx
    rsi = v10327;

    // 0x180dd654f: xor rsi, rax
    rsi = v10329;

    // 0x180dd6556: mov rcx, rsi
    rcx = v10340;

    // 0x180dd655d: mov rdi, rsi
    rdi = v10340;

    // 0x180dd6578: mov rsi, rdx
    rsi = v10327;

    // 0x180dd657b: mov r9, rdx
    r9 = v10327;

    // 0x180dd657e: xor r9, rax
    r9 = v10380;

    // 0x180dd6585: mov rcx, r9
    rcx = v10393;

    // 0x180dd658c: mov rdx, r9
    rdx = v10393;

    // 0x180dd65aa: mov r9, rsi
    r9 = v10382;

    // 0x180dd65ad: mov r15, rsi
    r15 = v10382;

    // 0x180dd65b4: xor r9, rax
    r9 = v10440;

    // 0x180dd65bb: mov rcx, r9
    rcx = v10464;

    // 0x180dd65c2: mov r10, r9
    r10 = v10464;

    // 0x180dd65c9: shr r10, cl
    r10 = v10479;

    // 0x180dd6608: mov rsi, rbx
    rsi = v10139;

    // 0x180dd661d: or r14, rcx
    r14 = v10495;

    // 0x180dd662d: xor r15, r14
    r15 = v10587;

    // 0x180dd6634: mov rcx, r15
    rcx = v10596;

    // 0x180dd6642: mov r12, r15
    r12 = v10596;

    // 0x180dd6674: imul rcx, rdx
    rcx = v10675;

    // 0x180dd667f: mov rbx, rsi
    rbx = v10551;

    // 0x180dd668c: mov r9, qword ptr [rbp - 8]
    r9 = v10169;

    // 0x180dd6694: add r10, r11
    r10 = v10729;

    // 0x180dd66a1: mov rsi, qword ptr [rcx + r10]
    rsi = v4230;

    // 0x180dd66b6: mov r8, rdi
    r8 = v10553;

    // 0x180dd66c9: imul r10, rdx
    r10 = v10787;

    // 0x180dd66f7: add rcx, r11
    rcx = v10842;

    // 0x180dd6704: mov rdx, qword ptr [r8 + rcx]
    rdx = v4230;

    // 0x180dd6712: mov r11, rdx
    r11 = v10864;

    // 0x180dd6715: xor r11, r10
    r11 = v10866;

    // 0x180dd671c: mov rcx, r11
    rcx = v10877;

    // 0x180dd6723: mov r8, r11
    r8 = v10877;

    // 0x180dd673a: mov r14, rdx
    r14 = v10864;

    // 0x180dd673d: xor r14, rbx
    r14 = v10913;

    // 0x180dd6744: mov rcx, r14
    rcx = v10924;

    // 0x180dd674b: mov r11, r14
    r11 = v10924;

    // 0x180dd6763: mov r10, rdx
    r10 = v10864;

    // 0x180dd6766: xor r10, rax
    r10 = v10440;

    // 0x180dd676d: mov rcx, r10
    rcx = v10984;

    // 0x180dd6774: mov rbx, r10
    rbx = v10984;

    // 0x180dd677b: shr rbx, cl
    rbx = v10999;

    // 0x180dd67af: mov r11, rdx
    r11 = v10864;

    // 0x180dd67b2: xor r11, r10
    r11 = v11056;

    // 0x180dd67b9: mov rcx, r11
    rcx = v11067;

    // 0x180dd67c0: mov rbx, r11
    rbx = v11067;

    // 0x180dd67c7: shr rbx, cl
    rbx = v11082;

    // 0x180dd67e5: mov r8, rsi
    r8 = v10753;

    // 0x180dd67f2: mov r9, qword ptr [rbp - 0x88]
    r9 = v10247;

    // 0x180dd67f9: sub r9, rsi
    r9 = v11155;

    // 0x180dd6802: mov rcx, rdx
    rcx = v10864;

    // 0x180dd6809: mov r8, rdx
    r8 = v10864;

    // 0x180dd6829: sub r10, rdx
    r10 = v11213;

    // 0x180dd6844: mov r11, rdx
    r11 = v10864;

    // 0x180dd6865: imul r9, rax
    r9 = v11157;

    // 0x180dd6870: mov rax, qword ptr [rbp - 0x10]
    rax = v10382;

    // 0x180dd6874: mov rcx, rax
    rcx = v11367;

    // 0x180dd687b: mov rsi, rcx
    rsi = v11371;

    // 0x180dd6882: mov r8, rax
    r8 = v11367;

    // 0x180dd6899: add rcx, rax
    rcx = v11411;

    // 0x180dd68b1: mov rcx, rax
    rcx = v11367;

    // 0x180dd68c9: mov r15, rcx
    r15 = v11460;

    // 0x180dd68cc: mov rsi, rcx
    rsi = v11460;

    // 0x180dd68cf: xor r15, r14
    r15 = v11485;

    // 0x180dd68d6: mov rcx, r15
    rcx = v11498;

    // 0x180dd68dd: mov r8, r15
    r8 = v11498;

    // 0x180dd68fb: mov r14, rsi
    r14 = v11489;

    // 0x180dd68fe: xor r14, r10
    r14 = v11545;

    // 0x180dd6905: mov rcx, r14
    rcx = v11556;

    // 0x180dd690c: mov r15, r14
    r15 = v11556;

    // 0x180dd6937: mov r12, rsi
    r12 = v11489;

    // 0x180dd693a: xor r12, r15
    r12 = v11612;

    // 0x180dd6941: mov rcx, r12
    rcx = v11623;

    // 0x180dd6948: mov r14, r12
    r14 = v11623;

    // 0x180dd6966: mov r12, rsi
    r12 = v11489;

    // 0x180dd6969: xor r12, r15
    r12 = v11670;

    // 0x180dd6970: mov rcx, r12
    rcx = v11681;

    // 0x180dd6977: mov r13, r12
    r13 = v11681;

    // 0x180dd69c9: or rcx, qword ptr [rbp - 0x38]
    rcx = v10668;

    // 0x180dd69cd: mov r15, qword ptr [rbp - 0xe0]
    r15 = v11136;

    // 0x180dd69d4: sub r15, r9
    r15 = t70;

    // 0x180dd69de: lea r8, [r15 + rax]
    r8 = t71;

    // 0x180dd69e2: imul r8, rcx
    r8 = v11842;

    // 0x180dd6a0e: mov r12, rdx
    r12 = v10864;

    // 0x180dd6a11: xor r12, r10
    r12 = v11875;

    // 0x180dd6a18: mov rcx, r12
    rcx = v11886;

    // 0x180dd6a1f: mov rdi, r12
    rdi = v11886;

    // 0x180dd6a36: mov rax, rdx
    rax = v10864;

    // 0x180dd6a39: xor rax, r13
    rax = v11922;

    // 0x180dd6a40: mov rcx, rax
    rcx = v11933;

    // 0x180dd6a47: mov r12, rax
    r12 = v11933;

    // 0x180dd6a69: mov r10, rdx
    r10 = v10864;

    // 0x180dd6a6c: xor r10, rax
    r10 = v11984;

    // 0x180dd6a73: mov rcx, r10
    rcx = v11995;

    // 0x180dd6a7a: mov r13, r10
    r13 = v11995;

    // 0x180dd6ab5: mov r12, rdx
    r12 = v10864;

    // 0x180dd6ab8: xor r12, r10
    r12 = v12067;

    // 0x180dd6abf: mov rcx, r12
    rcx = v12078;

    // 0x180dd6ac6: mov r13, r12
    r13 = v12078;

    // 0x180dd6aee: mov rdi, rdx
    rdi = v10864;

    // 0x180dd6af1: mov rax, rdx
    rax = v10864;

    // 0x180dd6af8: mov r9, rax
    r9 = v12147;

    // 0x180dd6b02: mov rax, rdx
    rax = v10864;

    // 0x180dd6b09: mov rcx, rax
    rcx = v12169;

    // 0x180dd6b7d: mov r12, qword ptr [rbp - 0x28]
    r12 = v10551;

    // 0x180dd6b84: add rbx, r15
    rbx = t72;

    // 0x180dd6b9b: imul r14, rax
    r14 = v11867;

    // 0x180dd6bac: sub rbx, r8
    rbx = t73;

    // 0x180dd6baf: add rax, rbx
    rax = t74;

    // 0x180dd6bb7: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v11352;

    // 0x180dd6bbe: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10753;

    // 0x180dd6bc2: lea rdx, [rcx + rsi]
    rdx = v12495;

    // 0x180dd6bc6: add r8, rdx
    r8 = t75;

    // 0x180dd6bd0: mov r10, qword ptr [rax + r8]
    r10 = v4230;

    // 0x180dd6bd4: mov rax, rcx
    rax = v12497;

    // 0x180dd6bd7: mov r8, rcx
    r8 = v12497;

    // 0x180dd6bde: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10247;

    // 0x180dd6be5: shr rcx, 0x2a
    rcx = t76;

    // 0x180dd6be9: sub ecx, eax
    rcx = t77;

    // 0x180dd6beb: imul ecx, dword ptr [rbp - 0x18]
    rcx = t77;

    // 0x180dd6bf9: and rdx, r9
    rdx = t78;

    // 0x180dd6bfc: add r8, rsi
    r8 = v12495;

    // 0x180dd6bff: add r8, 8
    r8 = t79;

    // 0x180dd6c03: and r8, r9
    r8 = t80;

    // 0x180dd6c09: adc ecx, eax
    rcx = t81;

    // 0x180dd6c0b: shl rcx, 0x2a
    rcx = t82;

    // 0x180dd6c0f: or rcx, r8
    rcx = t83;

    // 0x180dd6c23: sub rax, rcx
    rax = t84;

    // 0x180dd6c30: add r8, rax
    r8 = t85;

    // 0x180dd6c38: add r8, rcx
    r8 = v12611;

    // 0x180dd6c42: sub r14, r8
    r14 = t86;

    // 0x180dd6c45: imul r14, qword ptr [rbp - 0x38]
    r14 = v12667;

    // 0x180dd6c5c: mov rsi, r10
    rsi = v12520;

    // 0x180dd6c5f: mov r9, r10
    r9 = v12520;

    // 0x180dd6c82: mov r11, r10
    r11 = v12744;

    // 0x180dd6c8c: mov r11, r9
    r11 = v12694;

    // 0x180dd6cd4: mov rbx, rdi
    rbx = v12143;

    // 0x180dd6cd7: xor rbx, r10
    rbx = v12857;

    // 0x180dd6cde: mov rcx, rbx
    rcx = v12868;

    // 0x180dd6ce5: mov r11, rbx
    r11 = v12868;

    // 0x180dd6cf9: mov r12, rdi
    r12 = v12143;

    // 0x180dd6cfc: xor r12, r15
    r12 = v12897;

    // 0x180dd6d03: mov rcx, r12
    rcx = v12908;

    // 0x180dd6d0a: mov rdx, r12
    rdx = v12908;

    // 0x180dd6d3c: mov rbx, rdi
    rbx = v12143;

    // 0x180dd6d3f: xor rbx, r11
    rbx = v12975;

    // 0x180dd6d46: mov rcx, rbx
    rcx = v12986;

    // 0x180dd6d4d: mov r15, rbx
    r15 = v12986;

    // 0x180dd6d78: mov r15, rdi
    r15 = v12143;

    // 0x180dd6d7b: xor r15, rbx
    r15 = v13042;

    // 0x180dd6d82: mov rcx, r15
    rcx = v13053;

    // 0x180dd6d89: mov r12, r15
    r12 = v13053;

    // 0x180dd6d90: shr r12, cl
    r12 = v13068;

    // 0x180dd6e0f: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v12169;

    // 0x180dd6e5f: imul rcx, r15
    rcx = v13118;

    // 0x180dd6e63: sub rax, r8
    rax = t87;

    // 0x180dd6e66: add rax, rcx
    rax = t88;

    // 0x180dd6e73: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10753;

    // 0x180dd6e77: mov rdi, rsi
    rdi = v13423;

    // 0x180dd6e7a: xor rdi, r9
    rdi = v13421;

    // 0x180dd6e81: mov rcx, rdi
    rcx = v13434;

    // 0x180dd6e88: mov rdx, rdi
    rdx = v13434;

    // 0x180dd6e9f: mov rbx, rsi
    rbx = v13423;

    // 0x180dd6ea2: xor rbx, r10
    rbx = v13470;

    // 0x180dd6ea9: mov rcx, rbx
    rcx = v13481;

    // 0x180dd6eb0: mov rdi, rbx
    rdi = v13481;

    // 0x180dd6ed2: mov r10, rsi
    r10 = v13423;

    // 0x180dd6ed5: xor r10, r9
    r10 = v13532;

    // 0x180dd6edc: mov rcx, r10
    rcx = v13543;

    // 0x180dd6ee3: mov rbx, r10
    rbx = v13543;

    // 0x180dd6f11: sub rax, r14
    rax = t89;

    // 0x180dd6f23: mov r13, qword ptr [rbp - 0x30]
    r13 = v11810;

    // 0x180dd6f3d: mov r10, rsi
    r10 = v13423;

    // 0x180dd6f40: xor r10, r9
    r10 = v13644;

    // 0x180dd6f47: mov rcx, r10
    rcx = v13655;

    // 0x180dd6f4e: mov r15, r10
    r15 = v13655;

    // 0x180dd6f71: lea rcx, [r8 + r14]
    rcx = t90;

    // 0x180dd6f75: mov r12, qword ptr [rax + rcx]
    r12 = v4230;

    // 0x180dd6f7c: mov r9, rdx
    r9 = v13723;

    // 0x180dd6f89: mov r8, rsi
    r8 = v13423;

    // 0x180dd6f8c: xor r8, rax
    r8 = v13727;

    // 0x180dd6f93: mov rcx, r8
    rcx = v13738;

    // 0x180dd6f9a: mov rdx, r8
    rdx = v13738;

    // 0x180dd6fa7: mov r11, r9
    r11 = v13767;

    // 0x180dd6fb8: mov r10, rdx
    r10 = v13798;

    // 0x180dd6fcc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10382;

    // 0x180dd6fd0: xor rdi, rax
    rdi = v13818;

    // 0x180dd6fd7: mov rcx, rdi
    rcx = v13829;

    // 0x180dd6fde: mov rdx, rdi
    rdx = v13829;

    // 0x180dd6ff3: mov rax, rdx
    rax = v13869;

    // 0x180dd7007: mov rdi, r12
    rdi = v13721;

    // 0x180dd700a: xor rdi, rsi
    rdi = v13889;

    // 0x180dd7011: mov rcx, rdi
    rcx = v13900;

    // 0x180dd7018: mov rdx, rdi
    rdx = v13900;

    // 0x180dd702f: mov r9, r12
    r9 = v13721;

    // 0x180dd7032: xor r9, r8
    r9 = v13936;

    // 0x180dd7039: mov rcx, r9
    rcx = v13947;

    // 0x180dd7040: mov rdi, r9
    rdi = v13947;

    // 0x180dd7062: mov r8, r12
    r8 = v13721;

    // 0x180dd7065: xor r8, rsi
    r8 = v13998;

    // 0x180dd706c: mov rcx, r8
    rcx = v14009;

    // 0x180dd7073: mov r9, r8
    r9 = v14009;

    // 0x180dd70c6: add rsi, rdi
    rsi = v14101;

    // 0x180dd70d0: sub rdi, rsi
    rdi = v14097;

    // 0x180dd70e1: add r11, rdi
    r11 = v14123;

    // 0x180dd70e9: mov rax, qword ptr [rbp - 0x60]
    rax = v10141;

    // 0x180dd70ed: mov r15, qword ptr [rbp - 8]
    r15 = v10169;

    // 0x180dd70fb: sub rdi, r11
    rdi = v14123;

    // 0x180dd7108: lea r14, [rdi + rbx]
    r14 = v14177;

    // 0x180dd7121: mov rax, r12
    rax = v13721;

    // 0x180dd7124: mov r9, r12
    r9 = v13721;

    // 0x180dd712b: xor rax, r10
    rax = v14194;

    // 0x180dd7132: mov rcx, rax
    rcx = v14218;

    // 0x180dd7139: mov r12, rax
    r12 = v14218;

    // 0x180dd7178: xor r9, rax
    r9 = v14295;

    // 0x180dd717f: mov rcx, r9
    rcx = v14304;

    // 0x180dd7186: mov r10, r9
    r10 = v14304;

    // 0x180dd719a: add r10, rdi
    r10 = v14344;

    // 0x180dd719d: sub r10, r14
    r10 = v14351;

    // 0x180dd71b4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12448;

    // 0x180dd71ca: sub rdi, r14
    rdi = v14169;

    // 0x180dd71cd: sub rdi, rax
    rdi = v14412;

    // 0x180dd71d0: add rbx, rdi
    rbx = v14177;

    // 0x180dd71d7: mov r15, rcx
    r15 = v14410;

    // 0x180dd71da: sub rdi, rbx
    rdi = v14420;

    // 0x180dd71e7: add rcx, rdi
    rcx = v14450;

    // 0x180dd71ea: add r13, qword ptr [rbp - 0xf0]
    r13 = v10074;

    // 0x180dd71f1: add r13, rsi
    r13 = v14460;

    // 0x180dd71f4: add r13, r11
    r13 = v14468;

    // 0x180dd71f7: add r13, r14
    r13 = v14476;

    // 0x180dd71fa: add r13, rax
    r13 = v14484;

    // 0x180dd71fd: add r13, rbx
    r13 = v14492;

    // 0x180dd7214: mov rbx, rdx
    rbx = v14518;

    // 0x180dd721b: add rax, rcx
    rax = v14510;

    // 0x180dd722f: mov rax, qword ptr [rbp - 0x10]
    rax = v10382;

    // 0x180dd7233: mov rcx, rax
    rcx = v14558;

    // 0x180dd723a: mov r8, qword ptr [rbp - 0x30]
    r8 = v11810;

    // 0x180dd7242: mov r9, rax
    r9 = v14558;

    // 0x180dd7257: add rax, rcx
    rax = v14562;

    // 0x180dd7262: mov rcx, r9
    rcx = v14572;

    // 0x180dd7273: mov r10, rcx
    r10 = v14596;

    // 0x180dd7276: mov r11, rcx
    r11 = v14596;

    // 0x180dd7279: xor r10, r9
    r10 = v14602;

    // 0x180dd7280: mov rcx, r10
    rcx = v14615;

    // 0x180dd7287: mov r8, r10
    r8 = v14615;

    // 0x180dd7291: add rsi, rdi
    rsi = v14598;

    // 0x180dd72a5: mov r9, r11
    r9 = v14606;

    // 0x180dd72a8: xor r9, rdi
    r9 = v14663;

    // 0x180dd72af: mov rcx, r9
    rcx = v14674;

    // 0x180dd72b6: mov r10, r9
    r10 = v14674;

    // 0x180dd72e2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10087;

    // 0x180dd72e6: add rdx, rsi
    rdx = v14745;

    // 0x180dd72e9: add rcx, rsi
    rcx = v14741;

    // 0x180dd72ec: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13767;

    // 0x180dd72f4: mov rsi, rdx
    rsi = v14747;

    // 0x180dd72f7: sub rcx, rdi
    rcx = v14755;

    // 0x180dd7307: sub rsi, rdi
    rsi = v14769;

    // 0x180dd730a: add rdi, rax
    rdi = v14582;

    // 0x180dd730d: imul rdx, qword ptr [rbp - 0x38]
    rdx = v14781;

    // 0x180dd7312: sub rsi, rdx
    rsi = t91;

    // 0x180dd7315: add rdi, rdx
    rdi = v14805;

    // 0x180dd7318: or r12, qword ptr [rbp - 0xb0]
    r12 = v14151;

    // 0x180dd731f: mov r11, r15
    r11 = v14440;

    // 0x180dd7326: mov rax, r15
    rax = v14440;

    // 0x180dd7329: or rax, r12
    rax = v14825;

    // 0x180dd7330: mov rcx, rax
    rcx = v14847;

    // 0x180dd7333: or rcx, rbx
    rcx = v14524;

    // 0x180dd733e: add rdi, rsi
    rdi = v14817;

    // 0x180dd7348: mov r13, qword ptr [rbp - 0x40]
    r13 = v13721;

    // 0x180dd7389: mov r9, r8
    r9 = v15008;

    // 0x180dd7390: or rcx, r9
    rcx = v15018;

    // 0x180dd73d3: mov r14, qword ptr [rbp - 0x50]
    r14 = v10100;

    // 0x180dd73d7: sub rcx, r14
    rcx = v15132;

    // 0x180dd73da: add rcx, r8
    rcx = v15123;

    // 0x180dd73e1: mov rdi, qword ptr [rbp - 0x98]
    rdi = v12520;

    // 0x180dd741e: mov r9, r8
    r9 = v15244;

    // 0x180dd7425: or r10, r9
    r10 = v15254;

    // 0x180dd7428: mov rsi, qword ptr [rbp - 0x100]
    rsi = v12707;

    // 0x180dd7460: mov rsi, r14
    rsi = v15139;

    // 0x180dd7463: sub r10, r14
    r10 = v15361;

    // 0x180dd7466: add r10, rdx
    r10 = v15354;

    // 0x180dd7469: sub r10, rcx
    r10 = v15378;

    // 0x180dd7470: add r10, rcx
    r10 = v15157;

    // 0x180dd7473: add rsi, r10
    rsi = v15398;

    // 0x180dd7479: mov r8, qword ptr [rbp - 8]
    r8 = v14518;

    // 0x180dd7481: add r10, rsi
    r10 = v15406;

    // 0x180dd7484: mov r9, r13
    r9 = v14908;

    // 0x180dd7487: mov rsi, qword ptr [rbp - 0x78]
    rsi = v12143;

    // 0x180dd748b: sub r9, rsi
    r9 = v15436;

    // 0x180dd7493: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13767;

    // 0x180dd7497: or rcx, qword ptr [rbp - 0x38]
    rcx = v10668;

    // 0x180dd749f: mov rdi, qword ptr [rbp - 0x140]
    rdi = v11185;

    // 0x180dd74a6: sub rdi, r9
    rdi = v15472;

    // 0x180dd74a9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10126;

    // 0x180dd74ad: add rdx, rdi
    rdx = v15482;

    // 0x180dd74b0: imul rcx, rdx
    rcx = v15484;

    // 0x180dd74b4: add rdi, qword ptr [rbp - 0xe8]
    rdi = v10299;

    // 0x180dd74bb: sub rdi, rcx
    rdi = t92;

    // 0x180dd74c5: add r9, rsi
    r9 = v15438;

    // 0x180dd74c8: add r9, rcx
    r9 = v15492;

    // 0x180dd74cb: sub rdx, rdi
    rdx = v15516;

    // 0x180dd74ce: add r9, rdi
    r9 = v15532;

    // 0x180dd74d5: add r9, rdx
    r9 = v15548;

    // 0x180dd74d8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10382;

    // 0x180dd74ed: mov r12, rcx
    r12 = v15568;

    // 0x180dd74f3: sub r8, rcx
    r8 = v15572;

    // 0x180dd74f6: mov rax, r8
    rax = v15590;

    // 0x180dd7514: mov rdx, rcx
    rdx = v15617;

    // 0x180dd7517: mov rsi, qword ptr [rbp - 0x80]
    rsi = v11371;

    // 0x180dd7555: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11462;

    // 0x180dd7580: mov r14, r15
    r14 = v15798;

    // 0x180dd758a: mov rcx, r14
    rcx = v15817;

    // 0x180dd7591: mov rsi, r14
    rsi = v15817;

    // 0x180dd7598: shr rsi, cl
    rsi = v15832;

    // 0x180dd75a5: mov rdx, r15
    rdx = v15798;

    // 0x180dd75af: mov rcx, rdx
    rcx = v15857;

    // 0x180dd75b6: mov rax, rdx
    rax = v15857;

    // 0x180dd75e8: mov rax, r15
    rax = v15798;

    // 0x180dd75ef: mov r11, r15
    r11 = v15798;

    // 0x180dd75f9: mov rcx, r11
    rcx = v15948;

    // 0x180dd7600: mov r13, r11
    r13 = v15948;

    // 0x180dd7632: mov rcx, rax
    rcx = v16013;

    // 0x180dd7639: mov r13, rax
    r13 = v16013;

    // 0x180dd7660: mov r13, qword ptr [rbp - 0xd8]
    r13 = v9955;

    // 0x180dd7667: mov rax, qword ptr [rbp - 0xa8]
    rax = v14537;

    // 0x180dd7672: mov rax, qword ptr [rbp - 0xf8]
    rax = v14889;

    // 0x180dd7685: mov r10, r13
    r10 = v16083;

    // 0x180dd768f: mov r9, qword ptr [rbp - 0xc8]
    r9 = v11462;

    // 0x180dd76a4: imul rax, rcx
    rax = v16166;

    // 0x180dd76a8: add r12, rax
    r12 = v16168;

    // 0x180dd76c3: mov r11, qword ptr [rbp - 0x70]
    r11 = v15770;

    // 0x180dd76d0: lea rax, [r8 + r12]
    rax = v16172;

    // 0x180dd76d8: lea rdx, [r8 + r12]
    rdx = v16172;

    // 0x180dd7704: or rdi, rax
    rdi = v16263;

    // 0x180dd7707: mov rax, qword ptr [rbp - 0x78]
    rax = v12143;

    // 0x180dd7717: mov r14, qword ptr [rbp - 0x30]
    r14 = v11810;

    // 0x180dd7727: mov r8, qword ptr [rbp - 0x150]
    r8 = v10214;

    // 0x180dd772e: sub r8, rdi
    r8 = t93;

    // 0x180dd7731: imul rax, r8
    rax = v16347;

    // 0x180dd7735: add rdi, rax
    rdi = t94;

    // 0x180dd7741: mov r11, qword ptr [rbp - 0xc0]
    r11 = v12169;

    // 0x180dd774b: mov rsi, r11
    rsi = v16386;

    // 0x180dd7752: or r13, rsi
    r13 = v16318;

    // 0x180dd777b: or r13, rsi
    r13 = v16450;

    // 0x180dd777e: mov r11, qword ptr [rbp - 0x110]
    r11 = v13270;

    // 0x180dd7789: mov rsi, qword ptr [rbp - 0x120]
    rsi = v13248;

    // 0x180dd7790: or rsi, r11
    rsi = v16473;

    // 0x180dd7796: mov rdx, qword ptr [rbp - 0x118]
    rdx = v13306;

    // 0x180dd77a1: sub rsi, rdi
    rsi = t95;

    // 0x180dd77a4: add rsi, rdx
    rsi = v16498;

    // 0x180dd77a7: mov rdx, r13
    rdx = v16457;

    // 0x180dd77aa: sub rdx, rdi
    rdx = t96;

    // 0x180dd77b2: add rdi, rdx
    rdi = v16359;

    // 0x180dd77b5: sub rsi, rdx
    rsi = v16506;

    // 0x180dd77b8: add rdx, rax
    rdx = v16355;

    // 0x180dd77bb: mov rax, r8
    rax = v16347;

    // 0x180dd77be: sub rax, rdx
    rax = t97;

    // 0x180dd77c6: add rdi, rsi
    rdi = v16528;

    // 0x180dd77c9: sub rax, rsi
    rax = v16554;

    // 0x180dd77d1: add rax, rdi
    rax = v16566;

    // 0x180dd77e5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13721;

    // 0x180dd77e9: mov rdi, rdx
    rdi = v16607;

    // 0x180dd7813: mov r12, qword ptr [rbp - 0x88]
    r12 = v10247;

    // 0x180dd781a: add r12, rax
    r12 = v16634;

    // 0x180dd781d: add r11, rax
    r11 = v16624;

    // 0x180dd782a: mov r8, qword ptr [rbp - 0x60]
    r8 = v10141;

    // 0x180dd7831: mov rsi, qword ptr [rbp - 0x10]
    rsi = v15798;

    // 0x180dd7845: imul rdx, rcx
    rdx = v16675;

    // 0x180dd7863: mov rcx, r10
    rcx = v16698;

    // 0x180dd7880: add rdx, rcx
    rdx = v16738;

    // 0x180dd78ab: sub r10, qword ptr [rbp - 0x58]
    r10 = v16698;

    // 0x180dd78b3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14076;

    // 0x180dd78c7: or r14, qword ptr [rbp - 0x28]
    r14 = v13767;

    // 0x180dd78cb: mov rcx, r14
    rcx = v16822;

    // 0x180dd78d2: sub r11, rcx
    r11 = v16644;

    // 0x180dd78e2: add rdi, rcx
    rdi = v16831;

    // 0x180dd78e5: sub r12, rcx
    r12 = v16636;

    // 0x180dd78e8: mov r9, qword ptr [rbp - 0x38]
    r9 = v10668;

    // 0x180dd78f0: add rdi, rsi
    rdi = v16871;

    // 0x180dd78f3: sub r12, rsi
    r12 = v16861;

    // 0x180dd78f9: mov r8, qword ptr [rbp - 0x68]
    r8 = v14867;

    // 0x180dd7907: mov r11, qword ptr [rbp - 0x40]
    r11 = v13721;

    // 0x180dd790e: add r12, rdi
    r12 = v16875;

    // 0x180dd7911: mov rax, qword ptr [rbp - 0xd8]
    rax = v9955;

    // 0x180dd791f: mov rdi, qword ptr [rbp - 0x158]
    rdi = v10260;

    // 0x180dd7929: mov r15, qword ptr [rbp - 0x98]
    r15 = v12520;

    // 0x180dd7930: mov rsi, r15
    rsi = v16954;

    // 0x180dd793e: sub rsi, r11
    rsi = v16969;

    // 0x180dd7946: add rsi, r11
    rsi = v16965;

    // 0x180dd7949: add rdi, rsi
    rdi = v16944;

    // 0x180dd7954: add rsi, rdi
    rsi = v16997;

    // 0x180dd795e: mov r12, rax
    r12 = v16931;

    // 0x180dd796b: mov rsi, r15
    rsi = v16954;

    // 0x180dd798a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v14714;

    // 0x180dd7998: mov rdi, qword ptr [rbp - 0x160]
    rdi = v10273;

    // 0x180dd799f: add rdi, rcx
    rdi = v17067;

    // 0x180dd79a2: add r11, rcx
    r11 = v17063;

    // 0x180dd79a9: sub r11, r14
    r11 = v17077;

    // 0x180dd79b9: add rsi, r14
    rsi = v17085;

    // 0x180dd79bc: sub rdi, r14
    rdi = v17069;

    // 0x180dd79bf: mov r11, r9
    r11 = v16869;

    // 0x180dd79c2: imul rcx, r9
    rcx = v17099;

    // 0x180dd79c6: add rsi, rcx
    rsi = v17125;

    // 0x180dd79c9: sub rdi, rcx
    rdi = t98;

    // 0x180dd79cc: mov rax, r8
    rax = v16893;

    // 0x180dd79d3: add rdi, rsi
    rdi = v17129;

    // 0x180dd79de: mov r14, qword ptr [rbp - 0xe0]
    r14 = v11136;

    // 0x180dd79e5: sub r14, r10
    r14 = v17170;

    // 0x180dd79e8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10753;

    // 0x180dd79ec: add r10, rcx
    r10 = v17180;

    // 0x180dd79fd: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v11352;

    // 0x180dd7a04: imul rsi, rdi
    rsi = t99;

    // 0x180dd7a08: add rsi, rcx
    rsi = v17198;

    // 0x180dd7a0b: mov rdi, qword ptr [rbp - 0x168]
    rdi = v10286;

    // 0x180dd7a12: lea rcx, [rsi + rdi]
    rcx = t100;

    // 0x180dd7a16: mov r8, rsi
    r8 = v17202;

    // 0x180dd7a27: add rdi, r8
    rdi = t101;

    // 0x180dd7a2a: mov r8, qword ptr [rbp - 0x148]
    r8 = v12499;

    // 0x180dd7a35: imul r8, rsi
    r8 = t102;

    // 0x180dd7a39: sub rcx, rbx
    rcx = v17212;

    // 0x180dd7a3c: sub rdi, rbx
    rdi = v17222;

    // 0x180dd7a3f: add r8, rbx
    r8 = v17236;

    // 0x180dd7a42: mov rsi, rcx
    rsi = v17240;

    // 0x180dd7a45: mov r9, qword ptr [rbp - 0x28]
    r9 = v13767;

    // 0x180dd7a4d: sub rdi, rsi
    rdi = v17248;

    // 0x180dd7a50: sub rcx, rsi
    rcx = v17240;

    // 0x180dd7a53: add r8, rsi
    r8 = v17256;

    // 0x180dd7a56: imul rdi, r11
    rdi = v17272;

    // 0x180dd7a5a: sub rcx, rdi
    rcx = t103;

    // 0x180dd7a5d: add r8, rdi
    r8 = t104;

    // 0x180dd7a60: mov rbx, rax
    rbx = v17145;

    // 0x180dd7a67: add r8, rcx
    r8 = v17308;

    // 0x180dd7a72: mov r8, qword ptr [rbp - 0xe8]
    r8 = v10299;

    // 0x180dd7a79: sub r8, rdx
    r8 = v17341;

    // 0x180dd7a86: add r8, rax
    r8 = t105;

    // 0x180dd7aa4: mov rcx, r8
    rcx = v17353;

    // 0x180dd7aab: sub rsi, rdx
    rsi = v17372;

    // 0x180dd7aae: sub rsi, rcx
    rsi = v17382;

    // 0x180dd7ac2: mov rsi, r11
    rsi = v17123;

    // 0x180dd7ac5: sub r8, rcx
    r8 = v17353;

    // 0x180dd7ac8: sub r8, rdi
    r8 = v17414;

    // 0x180dd7acf: add rcx, rdx
    rcx = v16774;

    // 0x180dd7ad2: add rcx, rdi
    rcx = v17408;

    // 0x180dd7adf: add rdx, rcx
    rdx = v17450;

    // 0x180dd7ae2: add rdx, r8
    rdx = v17452;

    // 0x180dd7aed: mov rdx, qword ptr [rbp - 0x170]
    rdx = v10312;

    // 0x180dd7af4: mov rdi, r14
    rdi = v17172;

    // 0x180dd7af7: add rdx, r14
    rdx = v17479;

    // 0x180dd7afa: mov r8, qword ptr [rbp - 0x50]
    r8 = v15454;

    // 0x180dd7afe: imul r8, rdx
    r8 = v17483;

    // 0x180dd7b02: add r13, r14
    r13 = v16457;

    // 0x180dd7b0d: add rdi, qword ptr [rbp - 0x78]
    rdi = v12143;

    // 0x180dd7b14: sub rdx, r13
    rdx = v17525;

    // 0x180dd7b1a: add r10, r8
    r10 = v17493;

    // 0x180dd7b1d: sub rdi, r13
    rdi = v17541;

    // 0x180dd7b20: add r10, r13
    r10 = v17549;

    // 0x180dd7b23: mov r11, qword ptr [rbp - 0x18]
    r11 = v14440;

    // 0x180dd7b2b: sub rdx, rdi
    rdx = v17533;

    // 0x180dd7b2e: add r10, rdi
    r10 = v17565;

    // 0x180dd7b31: mov rbx, qword ptr [rbp - 8]
    rbx = v14518;

    // 0x180dd7b39: add r10, rdx
    r10 = v17587;

    // 0x180dd7b59: mov rcx, qword ptr [rbp - 0x128]
    rcx = v13869;

    // 0x180dd7b60: sub rcx, rax
    rcx = v17634;

    // 0x180dd7b74: add rcx, rax
    rcx = v17630;

    // 0x180dd7b81: sub rax, rcx
    rax = v17666;

    // 0x180dd7b84: add rcx, qword ptr [rbp - 0xf0]
    rcx = v10074;

    // 0x180dd7b8b: mov rdx, rcx
    rdx = v17676;

    // 0x180dd7b9f: add rcx, rax
    rcx = v17688;

    // 0x180dd7baa: mov r10, qword ptr [rbp - 0x48]
    r10 = v16792;

    // 0x180dd7bae: add r10, qword ptr [rbp - 0x178]
    r10 = v10113;

    // 0x180dd7bbf: mov rdi, qword ptr [rbp - 0x10]
    rdi = v16807;

    // 0x180dd7bc3: add rax, rdi
    rax = v17729;

    // 0x180dd7bca: sub rdi, rax
    rdi = v17731;

    // 0x180dd7bcd: mov rcx, rsi
    rcx = v17412;

    // 0x180dd7bd4: sub rdi, rcx
    rdi = v17745;

    // 0x180dd7bd7: mov r8, rcx
    r8 = v17755;

    // 0x180dd7be4: lea rdx, [rdi + rcx]
    rdx = v17769;

    // 0x180dd7bf0: sub rdi, rdx
    rdi = v17759;

    // 0x180dd7bfd: add rsi, rdi
    rsi = v17785;

    // 0x180dd7c08: sub rdi, rsi
    rdi = v17777;

    // 0x180dd7c0b: add rcx, rdi
    rcx = v17769;

    // 0x180dd7c12: sub rdi, rcx
    rdi = v17799;

    // 0x180dd7c15: mov r9, rdi
    r9 = v17819;

    // 0x180dd7c22: add rdi, r9
    rdi = v17829;

    // 0x180dd7c29: add rax, r10
    rax = v17721;

    // 0x180dd7c2c: add rax, r8
    rax = v17843;

    // 0x180dd7c2f: add rax, rdx
    rax = v17851;

    // 0x180dd7c32: add rax, rsi
    rax = v17859;

    // 0x180dd7c35: add rax, rcx
    rax = v17867;

    // 0x180dd7c38: add rax, rdi
    rax = v17875;

    // 0x180dd7c56: pop rbp
    rbp = v9319;

    // 0x1809a8ecb: mov rbp, rsp
    rbp = v17922;

    // 0x1809a8ed5: mov rax, qword ptr [r12]
    rax = v16085;

    // 0x1809a8ee0: mov rax, qword ptr [r12 + 8]
    rax = v16098;

    // 0x1809a8ee9: mov rax, qword ptr [r12 + 0x38]
    rax = v15428;

    // 0x1809a8ef5: mov rax, qword ptr [r12 + 0x50]
    rax = v9516;

    // 0x1809a8f01: mov rax, qword ptr [r12 + 0x78]
    rax = v15560;

    // 0x1809a8f0a: mov rax, qword ptr [r12 + 0x80]
    rax = v16586;

    // 0x1809a8f19: mov r13, qword ptr [r12 + 0xc0]
    r13 = v9680;

    // 0x1809a8f21: mov rdi, qword ptr [r12 + 0x198]
    rdi = v17700;

    // 0x1809a8f6b: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v16923;

    // 0x1809a8f81: add rax, rdx
    rax = v18121;

    // 0x1809a8f84: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v17017;

    // 0x1809a8f93: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v17151;

    // 0x1809a8fa2: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v17322;

    // 0x1809a8fb1: mov rcx, qword ptr [r12 + 0x120]
    rcx = v17460;

    // 0x1809a8fc0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v17601;

    // 0x1809a9010: mov rax, rcx
    rax = v18204;

    // 0x1809a9025: mov rdi, rcx
    rdi = v18204;

    // 0x1809a9032: mov r10, rcx
    r10 = v18204;

    // 0x1809a9035: mov r15, rcx
    r15 = v18204;

    // 0x1809a904c: sub rax, rcx
    rax = v18355;

    // 0x1809a9063: mov r9, rcx
    r9 = v18204;

    // 0x1809a9074: mov r14, rcx
    r14 = v18204;

    // 0x1809a9077: xor r14, rdx
    r14 = v18421;

    // 0x1809a907e: mov rcx, r14
    rcx = v18432;

    // 0x1809a9085: mov r11, r14
    r11 = v18432;

    // 0x1809a90a7: mov r14, r15
    r14 = v18320;

    // 0x1809a90aa: xor r14, rdx
    r14 = v18488;

    // 0x1809a90b1: mov rcx, r14
    rcx = v18499;

    // 0x1809a90b8: mov rax, r14
    rax = v18499;

    // 0x1809a90d6: mov r14, r15
    r14 = v18320;

    // 0x1809a90d9: xor r14, rdx
    r14 = v18546;

    // 0x1809a90e0: mov rcx, r14
    rcx = v18557;

    // 0x1809a90ee: mov r12, r14
    r12 = v18557;

    // 0x1809a9129: mov r14, r15
    r14 = v18320;

    // 0x1809a912c: xor r14, rdx
    r14 = v18640;

    // 0x1809a9133: mov rcx, r14
    rcx = v18651;

    // 0x1809a913a: mov r12, r14
    r12 = v18651;

    // 0x1809a9174: imul r8, rax
    r8 = v18268;

    // 0x1809a9182: mov r14, qword ptr [rbp - 0x40]
    r14 = v18024;

    // 0x1809a91a7: add rsi, rcx
    rsi = v18806;

    // 0x1809a91b4: mov rcx, qword ptr [rax + rsi]
    rcx = v13798;

    // 0x1809a91b8: mov rsi, rcx
    rsi = v18828;

    // 0x1809a91c3: mov r12, rcx
    r12 = v18828;

    // 0x1809a91f4: mov rdx, r15
    rdx = v18320;

    // 0x1809a91f7: xor rdx, rax
    rdx = v18884;

    // 0x1809a91fe: mov rcx, rdx
    rcx = v18895;

    // 0x1809a9205: mov r8, rdx
    r8 = v18895;

    // 0x1809a921c: mov r11, r15
    r11 = v18320;

    // 0x1809a921f: xor r11, rdx
    r11 = v18931;

    // 0x1809a9226: mov rcx, r11
    rcx = v18942;

    // 0x1809a922d: mov r9, r11
    r9 = v18942;

    // 0x1809a924f: mov rdx, r15
    rdx = v18320;

    // 0x1809a9252: xor rdx, rax
    rdx = v18993;

    // 0x1809a9259: mov rcx, rdx
    rcx = v19004;

    // 0x1809a9260: mov r11, rdx
    r11 = v19004;

    // 0x1809a929b: mov r9, r15
    r9 = v18320;

    // 0x1809a929e: xor r9, rdx
    r9 = v19076;

    // 0x1809a92a5: mov rcx, r9
    rcx = v19087;

    // 0x1809a92ac: mov r11, r9
    r11 = v19087;

    // 0x1809a92e6: sub rax, r15
    rax = v19162;

    // 0x1809a930c: mov rax, qword ptr [rbp - 0x48]
    rax = v18278;

    // 0x1809a933b: mov rax, qword ptr [rbp - 8]
    rax = v18228;

    // 0x1809a934c: mov r10, r12
    r10 = v18841;

    // 0x1809a9356: mov rcx, r10
    rcx = v19339;

    // 0x1809a935d: mov r14, r10
    r14 = v19339;

    // 0x1809a9385: mov rdx, r12
    rdx = v18841;

    // 0x1809a9388: mov r15, r12
    r15 = v18841;

    // 0x1809a9392: mov rcx, rdx
    rcx = v19402;

    // 0x1809a9399: mov r10, rdx
    r10 = v19402;

    // 0x1809a93cb: mov rcx, r12
    rcx = v19467;

    // 0x1809a93d2: mov r14, r12
    r14 = v19467;

    // 0x1809a940c: mov r14, qword ptr [rbp - 0x38]
    r14 = v18744;

    // 0x1809a941a: imul r11, rdx
    r11 = v19145;

    // 0x1809a9430: mov rdx, r15
    rdx = v19393;

    // 0x1809a9433: mov r12, r15
    r12 = v19393;

    // 0x1809a943d: mov rcx, rdx
    rcx = v19628;

    // 0x1809a9444: mov r8, rdx
    r8 = v19628;

    // 0x1809a947e: add rdi, r9
    rdi = v19719;

    // 0x1809a949a: mov rdx, qword ptr [rcx + rax]
    rdx = v13798;

    // 0x1809a94b9: mov rax, qword ptr [rbp - 8]
    rax = v18228;

    // 0x1809a94c0: imul rax, r14
    rax = v19782;

    // 0x1809a94d2: mov r8, r12
    r8 = v19619;

    // 0x1809a94e8: mov rdi, r12
    rdi = v19619;

    // 0x1809a9503: mov rax, rdx
    rax = v19759;

    // 0x1809a9506: mov r13, rdx
    r13 = v19759;

    // 0x1809a9513: mov r9, rdi
    r9 = v19833;

    // 0x1809a9519: mov r14, rax
    r14 = v19891;

    // 0x1809a9520: mov rcx, r9
    rcx = v19919;

    // 0x1809a9559: mov rdx, rdi
    rdx = v19833;

    // 0x1809a956c: mov rdi, r14
    rdi = v20066;

    // 0x1809a9596: or rax, rcx
    rax = v19942;

    // 0x1809a95b4: mov r12, rax
    r12 = v20163;

    // 0x1809a95b7: xor r12, r13
    r12 = v20195;

    // 0x1809a95be: mov rcx, r12
    rcx = v20206;

    // 0x1809a95c5: mov rdx, r12
    rdx = v20206;

    // 0x1809a95e3: mov r11, rax
    r11 = v20163;

    // 0x1809a95e6: xor r11, r13
    r11 = v20253;

    // 0x1809a95ed: mov rcx, r11
    rcx = v20264;

    // 0x1809a95f4: mov r12, r11
    r12 = v20264;

    // 0x1809a961f: mov r13, rax
    r13 = v20163;

    // 0x1809a9622: xor r13, rdi
    r13 = v20320;

    // 0x1809a9629: mov rcx, r13
    rcx = v20331;

    // 0x1809a9630: mov r12, r13
    r12 = v20331;

    // 0x1809a9637: shr r12, cl
    r12 = v20346;

    // 0x1809a965b: xor rax, rdi
    rax = v20387;

    // 0x1809a9662: mov rcx, rax
    rcx = v20396;

    // 0x1809a9669: mov r12, rax
    r12 = v20396;

    // 0x1809a96a3: mov rax, rcx
    rax = v20491;

    // 0x1809a96a6: mov r14, rcx
    r14 = v20491;

    // 0x1809a96a9: or rax, qword ptr [rbp - 0x30]
    rax = v20493;

    // 0x1809a96b2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v18022;

    // 0x1809a96bc: mov rdx, qword ptr [rbp - 8]
    rdx = v19790;

    // 0x1809a96cc: mov r12, qword ptr [rbp - 0x10]
    r12 = v18063;

    // 0x1809a96d4: add r15, rsi
    r15 = v20552;

    // 0x1809a96e1: mov r9, qword ptr [rbp - 0x70]
    r9 = v17996;

    // 0x1809a96e5: mov rsi, r9
    rsi = v20576;

    // 0x1809a96ef: mov rcx, rsi
    rcx = v20587;

    // 0x1809a96f6: mov rax, rsi
    rax = v20587;

    // 0x1809a970a: mov r8, r9
    r8 = v20576;

    // 0x1809a970d: mov r10, r9
    r10 = v20576;

    // 0x1809a9717: mov rcx, r8
    rcx = v20629;

    // 0x1809a971e: mov r9, r8
    r9 = v20629;

    // 0x1809a9750: mov r9, r10
    r9 = v20620;

    // 0x1809a9753: mov rdi, r10
    rdi = v20620;

    // 0x1809a975d: mov rcx, rdi
    rcx = v20709;

    // 0x1809a9764: mov r8, rdi
    r8 = v20709;

    // 0x1809a9798: mov r10, qword ptr [rbp - 0x38]
    r10 = v18744;

    // 0x1809a979c: imul r13, r10
    r13 = v20769;

    // 0x1809a97b2: mov rdi, r9
    rdi = v20698;

    // 0x1809a97b5: mov r11, r9
    r11 = v20698;

    // 0x1809a97bf: mov rcx, rdi
    rcx = v20806;

    // 0x1809a97c6: mov r8, rdi
    r8 = v20806;

    // 0x1809a97f3: mov rbx, qword ptr [rcx + r15]
    rbx = v13798;

    // 0x1809a97fb: mov r9, rsi
    r9 = v20874;

    // 0x1809a9808: mov r8, r11
    r8 = v20797;

    // 0x1809a9812: mov rcx, r8
    rcx = v20889;

    // 0x1809a9819: mov rsi, r8
    rsi = v20889;

    // 0x1809a9826: mov r11, r9
    r11 = v20918;

    // 0x1809a9841: mov rdx, rbx
    rdx = v20872;

    // 0x1809a984b: mov rcx, rdx
    rcx = v20967;

    // 0x1809a9852: mov r9, rdx
    r9 = v20967;

    // 0x1809a987a: mov rsi, rbx
    rsi = v20872;

    // 0x1809a9884: mov rcx, rsi
    rcx = v21028;

    // 0x1809a988b: mov rax, rsi
    rax = v21028;

    // 0x1809a98a9: mov rsi, rbx
    rsi = v20872;

    // 0x1809a98b3: mov rcx, rsi
    rcx = v21086;

    // 0x1809a98ba: mov r8, rsi
    r8 = v21086;

    // 0x1809a98f2: mov rdi, r10
    rdi = v20771;

    // 0x1809a98f5: imul rdi, rsi
    rdi = v21151;

    // 0x1809a9904: mov rsi, qword ptr [rbp - 0x40]
    rsi = v18024;

    // 0x1809a990a: mov r8, r12
    r8 = v20560;

    // 0x1809a9914: sub rdi, r15
    rdi = v21155;

    // 0x1809a9924: mov r11, rsi
    r11 = v21216;

    // 0x1809a993b: mov rax, rbx
    rax = v20872;

    // 0x1809a9949: mov rcx, rbx
    rcx = v21261;

    // 0x1809a9950: mov r12, rbx
    r12 = v21261;

    // 0x1809a9961: mov rbx, r8
    rbx = v21186;

    // 0x1809a9990: mov r10, rax
    r10 = v21241;

    // 0x1809a999a: mov rcx, r10
    rcx = v21351;

    // 0x1809a99a1: mov r15, r10
    r15 = v21351;

    // 0x1809a99c0: sub rcx, r11
    rcx = v21409;

    // 0x1809a99d0: mov r9, r14
    r9 = v20495;

    // 0x1809a99e0: mov r14, qword ptr [rbp - 0x60]
    r14 = v19833;

    // 0x1809a99e4: mov rax, r14
    rax = v21440;

    // 0x1809a99ee: mov rcx, rax
    rcx = v21451;

    // 0x1809a99f5: mov r12, rax
    r12 = v21451;

    // 0x1809a99ff: mov r15, qword ptr [rbp - 0x30]
    r15 = v19689;

    // 0x1809a9a27: sub rsi, r11
    rsi = v21216;

    // 0x1809a9a2a: sub rsi, rdx
    rsi = v21535;

    // 0x1809a9a38: sub rdi, r11
    rdi = v21566;

    // 0x1809a9a3b: sub rdi, rdx
    rdi = v21574;

    // 0x1809a9a3e: sub rdi, rsi
    rdi = v21582;

    // 0x1809a9a55: add r13, qword ptr [rbp - 0x50]
    r13 = v21608;

    // 0x1809a9a59: add r13, r11
    r13 = v21616;

    // 0x1809a9a5c: add r13, rdx
    r13 = v21624;

    // 0x1809a9a5f: add r13, rsi
    r13 = v21632;

    // 0x1809a9a77: add rdx, rcx
    rdx = v21650;

    // 0x1809a9a7a: mov rdi, rdx
    rdi = v21673;

    // 0x1809a9a81: or r10, qword ptr [rbp - 0x20]
    r10 = v21188;

    // 0x1809a9a85: or r10, r8
    r10 = v21333;

    // 0x1809a9a88: mov rdx, r10
    rdx = v21701;

    // 0x1809a9a8b: or rdx, r15
    rdx = v21482;

    // 0x1809a9aaa: add rax, rcx
    rax = v21734;

    // 0x1809a9aba: mov rsi, rcx
    rsi = v21748;

    // 0x1809a9af4: or r9, r15
    r9 = v21823;

    // 0x1809a9afa: mov rcx, r8
    rcx = v21837;

    // 0x1809a9b1c: mov rbx, qword ptr [rbp - 0x88]
    rbx = v17036;

    // 0x1809a9b2d: mov rax, rsi
    rax = v21918;

    // 0x1809a9b34: mov r8, rcx
    r8 = v21864;

    // 0x1809a9b3a: or r8, rax
    r8 = v21948;

    // 0x1809a9b45: add r8, r9
    r8 = v21830;

    // 0x1809a9b48: mov r11, qword ptr [rbp - 0x38]
    r11 = v18744;

    // 0x1809a9b4c: or r11, qword ptr [rbp - 8]
    r11 = v21982;

    // 0x1809a9b50: mov rax, qword ptr [rbp - 0xe8]
    rax = v17970;

    // 0x1809a9b5a: mov r9, rax
    r9 = v21993;

    // 0x1809a9b5d: imul r9, r11
    r9 = v22001;

    // 0x1809a9b61: mov r14, qword ptr [rbp - 0x18]
    r14 = v20872;

    // 0x1809a9b68: mov r12, r15
    r12 = v22009;

    // 0x1809a9ba4: add r13, r12
    r13 = v22079;

    // 0x1809a9baa: mov rdi, qword ptr [rbp - 0x20]
    rdi = v21188;

    // 0x1809a9bb2: lea rdx, [r9 + r13]
    rdx = v22003;

    // 0x1809a9bc6: add rcx, rsi
    rcx = v22158;

    // 0x1809a9bcc: sub rcx, r13
    rcx = v22173;

    // 0x1809a9bcf: mov rsi, rax
    rsi = v22127;

    // 0x1809a9bd2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v21333;

    // 0x1809a9bdd: add rdx, rsi
    rdx = v22193;

    // 0x1809a9be0: sub rcx, rsi
    rcx = v22181;

    // 0x1809a9be3: sub rax, rsi
    rax = v22127;

    // 0x1809a9be6: mov r12, qword ptr [rbp - 0x28]
    r12 = v21533;

    // 0x1809a9bee: add rdx, rcx
    rdx = v22223;

    // 0x1809a9bf1: mov rsi, rax
    rsi = v22213;

    // 0x1809a9bf4: sub rsi, rcx
    rsi = v22235;

    // 0x1809a9bf7: mov r13, qword ptr [rbp - 0x30]
    r13 = v21482;

    // 0x1809a9bff: add rsi, rdx
    rsi = v22227;

    // 0x1809a9c06: mov r8, qword ptr [rbp - 0x70]
    r8 = v17996;

    // 0x1809a9c0d: mov rdx, r11
    rdx = v21984;

    // 0x1809a9c14: imul rdx, r8
    rdx = v22272;

    // 0x1809a9c18: mov rcx, qword ptr [rbp - 0x90]
    rcx = v18176;

    // 0x1809a9c2b: mov rsi, rcx
    rsi = v22307;

    // 0x1809a9c32: mov r14, rdi
    r14 = v22119;

    // 0x1809a9c35: add rdx, rsi
    rdx = v22323;

    // 0x1809a9c38: sub r8, rsi
    r8 = v22315;

    // 0x1809a9c3b: sub rcx, rsi
    rcx = v22307;

    // 0x1809a9c3e: mov rsi, r8
    rsi = v22347;

    // 0x1809a9c45: add rdx, rsi
    rdx = v22339;

    // 0x1809a9c48: sub rcx, rsi
    rcx = v22355;

    // 0x1809a9c4b: sub r8, rsi
    r8 = v22347;

    // 0x1809a9c52: add rdx, rcx
    rdx = v22369;

    // 0x1809a9c55: mov rsi, r8
    rsi = v22385;

    // 0x1809a9c58: sub rsi, rcx
    rsi = v22405;

    // 0x1809a9c5f: add rsi, rdx
    rsi = v22397;

    // 0x1809a9c66: mov rax, qword ptr [rbp - 0x80]
    rax = v18320;

    // 0x1809a9c82: mov r8, qword ptr [rbp - 0x48]
    r8 = v18278;

    // 0x1809a9c8e: or r8, rcx
    r8 = v22444;

    // 0x1809a9c95: mov rax, qword ptr [rbp - 0xd0]
    rax = v19258;

    // 0x1809a9ca0: add rax, qword ptr [rbp - 0xd8]
    rax = v19230;

    // 0x1809a9ca7: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v20066;

    // 0x1809a9cb5: mov r15, r8
    r15 = v22476;

    // 0x1809a9cbe: mov rbx, qword ptr [rbp - 0x68]
    rbx = v19562;

    // 0x1809a9cc2: imul rax, rbx
    rax = v22538;

    // 0x1809a9cc6: mov rcx, r15
    rcx = v22530;

    // 0x1809a9ccf: mov r12, qword ptr [rbp - 0xf8]
    r12 = v18009;

    // 0x1809a9cd6: lea rsi, [rcx + r12]
    rsi = t106;

    // 0x1809a9cda: imul rsi, r11
    rsi = v22572;

    // 0x1809a9cde: add rax, rsi
    rax = t107;

    // 0x1809a9ce5: mov r11, qword ptr [rbp - 0xb8]
    r11 = v20137;

    // 0x1809a9cf9: add rdi, rdx
    rdi = v22613;

    // 0x1809a9d06: imul rdx, r12
    rdx = t108;

    // 0x1809a9d0a: add rdx, rcx
    rdx = t109;

    // 0x1809a9d0d: add rcx, qword ptr [rbp - 0xc8]
    rcx = v22554;

    // 0x1809a9d18: add rcx, r11
    rcx = v22643;

    // 0x1809a9d1b: sub rdi, rsi
    rdi = t110;

    // 0x1809a9d1e: sub rdx, rsi
    rdx = t111;

    // 0x1809a9d21: sub rcx, rsi
    rcx = t112;

    // 0x1809a9d28: add rax, rdi
    rax = v22578;

    // 0x1809a9d2b: sub rdx, rdi
    rdx = v22674;

    // 0x1809a9d2e: sub rcx, rdi
    rcx = v22682;

    // 0x1809a9d31: mov rsi, rdx
    rsi = v22702;

    // 0x1809a9d34: mov r8, r9
    r8 = v22191;

    // 0x1809a9d3b: add rax, rsi
    rax = v22694;

    // 0x1809a9d3e: sub rcx, rsi
    rcx = v22710;

    // 0x1809a9d41: sub rdx, rsi
    rdx = v22702;

    // 0x1809a9d44: mov r9, qword ptr [rbp - 0x28]
    r9 = v21533;

    // 0x1809a9d4c: add rax, rcx
    rax = v22726;

    // 0x1809a9d4f: sub rdx, rcx
    rdx = v22742;

    // 0x1809a9d56: add rdx, rax
    rdx = v22756;

    // 0x1809a9d59: mov r12, qword ptr [rbp - 0x88]
    r12 = v17036;

    // 0x1809a9d81: add rdx, rcx
    rdx = v22803;

    // 0x1809a9d84: mov rsi, qword ptr [rbp - 0x40]
    rsi = v18024;

    // 0x1809a9d90: mov rax, qword ptr [rbp - 0x78]
    rax = v19891;

    // 0x1809a9da7: mov r11, qword ptr [rbp - 0x60]
    r11 = v19833;

    // 0x1809a9dab: mov rdx, r11
    rdx = v22856;

    // 0x1809a9db8: add rdx, rax
    rdx = v22834;

    // 0x1809a9dbb: mov rcx, rsi
    rcx = v22813;

    // 0x1809a9dc4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v20872;

    // 0x1809a9dcb: mov rsi, qword ptr [rbp - 0x108]
    rsi = v18137;

    // 0x1809a9dd5: imul rsi, qword ptr [rbp - 0x58]
    rsi = v22915;

    // 0x1809a9ddd: mov rax, r11
    rax = v22856;

    // 0x1809a9df3: mov rdx, r11
    rdx = v22952;

    // 0x1809a9dfd: mov rbx, r14
    rbx = v22337;

    // 0x1809a9e00: add rcx, rdi
    rcx = v22960;

    // 0x1809a9e03: sub rax, rdi
    rax = v22970;

    // 0x1809a9e06: sub rdx, rdi
    rdx = v22980;

    // 0x1809a9e09: mov rsi, rdx
    rsi = v23010;

    // 0x1809a9e0c: mov rdx, rax
    rdx = v23002;

    // 0x1809a9e13: add rcx, rdx
    rcx = v22994;

    // 0x1809a9e16: sub rsi, rdx
    rsi = v23018;

    // 0x1809a9e19: sub rax, rdx
    rax = v23002;

    // 0x1809a9e1c: mov rdx, rsi
    rdx = v23034;

    // 0x1809a9e1f: mov r14, r9
    r14 = v22750;

    // 0x1809a9e26: add rcx, rdx
    rcx = v23026;

    // 0x1809a9e29: sub rax, rdx
    rax = v23042;

    // 0x1809a9e30: add rax, rcx
    rax = v23058;

    // 0x1809a9e49: mov rsi, qword ptr [rbp - 0x110]
    rsi = v18150;

    // 0x1809a9e66: add rdx, rcx
    rdx = v23103;

    // 0x1809a9e7b: add r10, rcx
    r10 = v23127;

    // 0x1809a9e82: add r10, rdx
    r10 = v23117;

    // 0x1809a9e97: mov rdi, qword ptr [rbp - 0x10]
    rdi = v21710;

    // 0x1809a9ea9: add rcx, rax
    rcx = v23174;

    // 0x1809a9eac: imul rcx, qword ptr [rbp - 0x118]
    rcx = t113;

    // 0x1809a9ed4: add rcx, rax
    rcx = v23205;

    // 0x1809a9ee7: mov rax, qword ptr [rbp - 0x80]
    rax = v18320;

    // 0x1809a9eeb: mov r9, qword ptr [rbp - 0x48]
    r9 = v22476;

    // 0x1809a9ef2: imul rax, qword ptr [rbp - 0xe0]
    rax = v23234;

    // 0x1809a9efa: sub r15, rax
    r15 = 0x0;

    // 0x1809a9efd: mov rdx, rax
    rdx = v23242;

    // 0x1809a9f0a: mov rcx, qword ptr [rbp - 0x120]
    rcx = v18189;

    // 0x1809a9f15: add rcx, r15
    rcx = v23258;

    // 0x1809a9f18: add rax, r15
    rax = v23260;

    // 0x1809a9f1b: mov rsi, qword ptr [rbp - 8]
    rsi = v20918;

    // 0x1809a9f23: sub rax, rcx
    rax = v23272;

    // 0x1809a9f2d: add rdx, rcx
    rdx = v23282;

    // 0x1809a9f30: add rdx, rax
    rdx = v23294;

    // 0x1809a9f50: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v21500;

    // 0x1809a9f57: sub rdx, rax
    rdx = v23347;

    // 0x1809a9f67: add rax, qword ptr [rbp - 0x98]
    rax = v17944;

    // 0x1809a9f7f: add rdx, rcx
    rdx = v23377;

    // 0x1809a9f9c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v18744;

    // 0x1809a9fa0: imul r9, rdi
    r9 = v23412;

    // 0x1809a9fb5: imul rdi, rax
    rdi = v23434;

    // 0x1809a9fca: sub rdi, rax
    rdi = v23436;

    // 0x1809a9fdf: sub rdi, rdx
    rdi = v23454;

    // 0x1809a9ff3: sub rdi, rsi
    rdi = v23470;

    // 0x1809a9ffd: sub rdi, rcx
    rdi = v23492;

    // 0x1809aa000: mov r8, rdi
    r8 = v23512;

    // 0x1809aa014: add rax, r9
    rax = v23426;

    // 0x1809aa017: add rax, rdx
    rax = v23536;

    // 0x1809aa01a: add rax, rsi
    rax = v23544;

    // 0x1809aa01d: add rax, rcx
    rax = v23552;

    // 0x1809aa02e: add rcx, rdi
    rcx = v23576;

    // 0x1809aa03b: pop rbp
    rbp = v17917;

    // 0x181570eca: mov rbp, rsp
    rbp = v23607;

    // 0x181570ecd: sub rsp, 0x100
    rsp = 0x7fff001fed30;

    // 0x181570ed4: mov rax, qword ptr [r12]
    rax = v21681;

    // 0x181570edc: mov r13, qword ptr [r12 + 8]
    r13 = v21744;

    // 0x181570ee1: mov rax, qword ptr [r12 + 0x38]
    rax = v22251;

    // 0x181570eea: mov rax, qword ptr [r12 + 0x50]
    rax = v9516;

    // 0x181570ef6: mov r10, qword ptr [r12 + 0xc0]
    r10 = v9680;

    // 0x181570efe: mov r9, qword ptr [r12 + 0x198]
    r9 = v23389;

    // 0x181570f38: seta dl
    rdx = 0x0;

    // 0x181570f42: sub rcx, r10
    rcx = 0xfffffffffffffd30;

    // 0x181570f45: mov rsi, rcx
    rsi = v23734;

    // 0x181570f58: mov rsi, qword ptr [r12 + 0x78]
    rsi = v22419;

    // 0x181570f68: add rax, rdi
    rax = v23779;

    // 0x181570f6b: mov rsi, qword ptr [r12 + 0x80]
    rsi = v22776;

    // 0x181570f77: mov r11, qword ptr [r12 + 0xb8]
    r11 = v22841;

    // 0x181570f83: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v23147;

    // 0x181570f8b: mov r8, qword ptr [r12 + 0x120]
    r8 = v23215;

    // 0x181570f9a: mov rdi, qword ptr [r12 + 0x138]
    rdi = v9331;

    // 0x181570fa9: mov rdi, qword ptr [r12 + 0x170]
    rdi = v23314;

    // 0x181570fd3: mov rsi, rcx
    rsi = v23734;

    // 0x181570fd6: sub rsi, rax
    rsi = 0xfb2253b3d71b95f1;

    // 0x181570fe6: imul rdi, rdx
    rdi = 0x0;

    // 0x181570fed: add rax, rdi
    rax = v23908;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t114;
    *(uint8_t*)0x7fff001fee4e = t115;
    *(uint8_t*)0x7fff001fee4d = t116;
    *(uint8_t*)0x7fff001fee4c = t117;
    *(uint8_t*)0x7fff001fee4b = t118;
    *(uint8_t*)0x7fff001fee4a = t119;
    *(uint8_t*)0x7fff001fee49 = t120;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t121;
    *(uint8_t*)0x7fff001fee7e = t122;
    *(uint8_t*)0x7fff001fee7d = t123;
    *(uint8_t*)0x7fff001fee7c = t124;
    *(uint8_t*)0x7fff001fee7b = t125;
    *(uint8_t*)0x7fff001fee7a = t126;
    *(uint8_t*)0x7fff001fee79 = t127;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t128;
    *(uint8_t*)0x7fff001fee26 = t129;
    *(uint8_t*)0x7fff001fee25 = t130;
    *(uint8_t*)0x7fff001fee24 = t131;
    *(uint8_t*)0x7fff001fee23 = t132;
    *(uint8_t*)0x7fff001fee22 = t133;
    *(uint8_t*)0x7fff001fee21 = t134;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t135;
    *(uint8_t*)0x7fff001feebe = t136;
    *(uint8_t*)0x7fff001feebd = t137;
    *(uint8_t*)0x7fff001feebc = t138;
    *(uint8_t*)0x7fff001feebb = t139;
    *(uint8_t*)0x7fff001feeba = t140;
    *(uint8_t*)0x7fff001feeb9 = t141;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t142;
    *(uint8_t*)0x7fff001feec6 = t143;
    *(uint8_t*)0x7fff001feec5 = t144;
    *(uint8_t*)0x7fff001feec4 = t145;
    *(uint8_t*)0x7fff001feec3 = t146;
    *(uint8_t*)0x7fff001feec2 = t147;
    *(uint8_t*)0x7fff001feec1 = t148;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t149;
    *(uint8_t*)0x7fff001feee6 = t150;
    *(uint8_t*)0x7fff001feee5 = t151;
    *(uint8_t*)0x7fff001feee4 = t152;
    *(uint8_t*)0x7fff001feee3 = t153;
    *(uint8_t*)0x7fff001feee2 = t154;
    *(uint8_t*)0x7fff001feee1 = t155;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t156;
    *(uint8_t*)0x7fff001feefe = t157;
    *(uint8_t*)0x7fff001feefd = t158;
    *(uint8_t*)0x7fff001feefc = t159;
    *(uint8_t*)0x7fff001feefb = t160;
    *(uint8_t*)0x7fff001feefa = t161;
    *(uint8_t*)0x7fff001feef9 = t162;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t163;
    *(uint8_t*)0x7fff001fef0e = t164;
    *(uint8_t*)0x7fff001fef0d = t165;
    *(uint8_t*)0x7fff001fef0c = t166;
    *(uint8_t*)0x7fff001fef0b = t167;
    *(uint8_t*)0x7fff001fef0a = t168;
    *(uint8_t*)0x7fff001fef09 = t169;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t170;
    *(uint8_t*)0x7fff001fef36 = t171;
    *(uint8_t*)0x7fff001fef35 = t172;
    *(uint8_t*)0x7fff001fef34 = t173;
    *(uint8_t*)0x7fff001fef33 = t174;
    *(uint8_t*)0x7fff001fef32 = t175;
    *(uint8_t*)0x7fff001fef31 = t176;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t177;
    *(uint8_t*)0x7fff001fef66 = t178;
    *(uint8_t*)0x7fff001fef65 = t179;
    *(uint8_t*)0x7fff001fef64 = t180;
    *(uint8_t*)0x7fff001fef63 = t181;
    *(uint8_t*)0x7fff001fef62 = t182;
    *(uint8_t*)0x7fff001fef61 = t183;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t184;
    *(uint8_t*)0x7fff001fef7e = t185;
    *(uint8_t*)0x7fff001fef7d = t186;
    *(uint8_t*)0x7fff001fef7c = t187;
    *(uint8_t*)0x7fff001fef7b = t188;
    *(uint8_t*)0x7fff001fef7a = t189;
    *(uint8_t*)0x7fff001fef79 = t190;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t191;
    *(uint8_t*)0x7fff001fefbe = t192;
    *(uint8_t*)0x7fff001fefbd = t193;
    *(uint8_t*)0x7fff001fefbc = t194;
    *(uint8_t*)0x7fff001fefbb = t195;
    *(uint8_t*)0x7fff001fefba = t196;
    *(uint8_t*)0x7fff001fefb9 = t197;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1804027bc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810fada3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810fadb4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180aebfc1: push rbp
    *(uint8_t*)0x7fff001fee37 = t191;
    *(uint8_t*)0x7fff001fee36 = t192;
    *(uint8_t*)0x7fff001fee35 = t193;
    *(uint8_t*)0x7fff001fee34 = t194;
    *(uint8_t*)0x7fff001fee33 = t195;
    *(uint8_t*)0x7fff001fee32 = t196;
    *(uint8_t*)0x7fff001fee31 = t197;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180aebfd0: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x180aebfdc: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t198;
    *(uint8_t*)0x7fff001fed9e = t199;
    *(uint8_t*)0x7fff001fed9d = t200;
    *(uint8_t*)0x7fff001fed9c = t201;
    *(uint8_t*)0x7fff001fed9b = t202;
    *(uint8_t*)0x7fff001fed9a = t203;
    *(uint8_t*)0x7fff001fed99 = t204;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x180aec02d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3ca4561dc6e6ca4c;

    // 0x180aec049: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb3fda9ac0c5af9ee;

    // 0x180aec050: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2901;

    // 0x180aec05e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb3fda9ac0c5af9ed;

    // 0x180aec07a: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v2947;

    // 0x180aec090: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t205;
    *(uint8_t*)0x7fff001fedde = t206;
    *(uint8_t*)0x7fff001feddd = t207;
    *(uint8_t*)0x7fff001feddc = t208;
    *(uint8_t*)0x7fff001feddb = t209;
    *(uint8_t*)0x7fff001fedda = t210;
    *(uint8_t*)0x7fff001fedd9 = t211;
    *(uint64_t*)0x7fff001fedd8 = v2974;

    // 0x180aec099: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v2987;

    // 0x180aec0a5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t212;
    *(uint8_t*)0x7fff001fed06 = t213;
    *(uint8_t*)0x7fff001fed05 = t214;
    *(uint8_t*)0x7fff001fed04 = t215;
    *(uint8_t*)0x7fff001fed03 = t216;
    *(uint8_t*)0x7fff001fed02 = t217;
    *(uint8_t*)0x7fff001fed01 = t218;
    *(uint64_t*)0x7fff001fed00 = v3000;

    // 0x180aec0b4: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t219;
    *(uint8_t*)0x7fff001fecf6 = t220;
    *(uint8_t*)0x7fff001fecf5 = t221;
    *(uint8_t*)0x7fff001fecf4 = t222;
    *(uint8_t*)0x7fff001fecf3 = t223;
    *(uint8_t*)0x7fff001fecf2 = t224;
    *(uint8_t*)0x7fff001fecf1 = t225;
    *(uint64_t*)0x7fff001fecf0 = v3013;

    // 0x180aec0c3: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t226;
    *(uint8_t*)0x7fff001fece6 = t227;
    *(uint8_t*)0x7fff001fece5 = t228;
    *(uint8_t*)0x7fff001fece4 = t229;
    *(uint8_t*)0x7fff001fece3 = t230;
    *(uint8_t*)0x7fff001fece2 = t231;
    *(uint8_t*)0x7fff001fece1 = t232;
    *(uint64_t*)0x7fff001fece0 = v3026;

    // 0x180aec0d2: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t233;
    *(uint8_t*)0x7fff001fecde = t234;
    *(uint8_t*)0x7fff001fecdd = t235;
    *(uint8_t*)0x7fff001fecdc = t236;
    *(uint8_t*)0x7fff001fecdb = t237;
    *(uint8_t*)0x7fff001fecda = t238;
    *(uint8_t*)0x7fff001fecd9 = t239;
    *(uint64_t*)0x7fff001fecd8 = v3039;

    // 0x180aec0e1: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t240;
    *(uint8_t*)0x7fff001fecd6 = t241;
    *(uint8_t*)0x7fff001fecd5 = t242;
    *(uint8_t*)0x7fff001fecd4 = t243;
    *(uint8_t*)0x7fff001fecd3 = t244;
    *(uint8_t*)0x7fff001fecd2 = t245;
    *(uint8_t*)0x7fff001fecd1 = t246;
    *(uint64_t*)0x7fff001fecd0 = v3052;

    // 0x180aec0f0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t247;
    *(uint8_t*)0x7fff001fed8e = t248;
    *(uint8_t*)0x7fff001fed8d = t249;
    *(uint8_t*)0x7fff001fed8c = t250;
    *(uint8_t*)0x7fff001fed8b = t251;
    *(uint8_t*)0x7fff001fed8a = t252;
    *(uint8_t*)0x7fff001fed89 = t253;
    *(uint64_t*)0x7fff001fed88 = v3065;

    // 0x180aec0ff: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v3078;

    // 0x180aec10e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t254;
    *(uint8_t*)0x7fff001fecc6 = t255;
    *(uint8_t*)0x7fff001fecc5 = t256;
    *(uint8_t*)0x7fff001fecc4 = t257;
    *(uint8_t*)0x7fff001fecc3 = t258;
    *(uint8_t*)0x7fff001fecc2 = t259;
    *(uint8_t*)0x7fff001fecc1 = t260;
    *(uint64_t*)0x7fff001fecc0 = v3091;

    // 0x180aec11d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t261;
    *(uint8_t*)0x7fff001fed86 = t262;
    *(uint8_t*)0x7fff001fed85 = t263;
    *(uint8_t*)0x7fff001fed84 = t264;
    *(uint8_t*)0x7fff001fed83 = t265;
    *(uint8_t*)0x7fff001fed82 = t266;
    *(uint8_t*)0x7fff001fed81 = t267;
    *(uint64_t*)0x7fff001fed80 = v3104;

    // 0x180aec12c: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v3117;

    // 0x180aec13b: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3130;

    // 0x180aec152: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t268;
    *(uint8_t*)0x7fff001fecae = t269;
    *(uint8_t*)0x7fff001fecad = t270;
    *(uint8_t*)0x7fff001fecac = t271;
    *(uint8_t*)0x7fff001fecab = t272;
    *(uint8_t*)0x7fff001fecaa = t273;
    *(uint8_t*)0x7fff001feca9 = t274;
    *(uint64_t*)0x7fff001feca8 = v3145;

    // 0x180aec1ab: mov qword ptr [rdi + rax], rsi
    *(uint64_t*)0x7fff001fec80 = v3237;

    // 0x180aec1fd: mov qword ptr [rdi + rax], r14
    *(uint64_t*)0x7fff001fec80 = v3318;

    // 0x180aec225: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2972;

    // 0x180aec239: mov qword ptr [rdi + rax], rsi
    *(uint64_t*)0x7fff001fec80 = v3237;

    // 0x180aec26d: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3451;

    // 0x180aec278: movups xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x180aec293: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xf6988cd29cc3b3e9;

    // 0x180aec2a4: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xf6988cd29cc3b3ea;

    // 0x180aec2c6: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3528;

    // 0x180aec325: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3671;

    // 0x180aec340: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3143;

    // 0x180aec368: mov qword ptr [rax + rsi], r8
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint64_t*)0x7fff001ff1e8 = v3752;

    // 0x180aec44e: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3982;

    // 0x180aec45d: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3999;

    // 0x180aec46c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4016;

    // 0x180aec478: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v4033;

    // 0x180aec487: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4050;

    // 0x180aec492: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v2880;

    // 0x180aec49a: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v4078;

    // 0x180aec4bb: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x180aec51a: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4230;

    // 0x180aec55d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4303;

    // 0x180aec561: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x180aec579: imul r12d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t275;

    // 0x180aec589: and ecx, eax
    *(bytes<0>*)<sym> = t276;

    // 0x180aec58f: and esi, eax
    *(bytes<0>*)<sym> = t276;

    // 0x180aec5ba: shr r12d, 0x13
    *(bytes<0>*)<sym> = t277;

    // 0x180aec5be: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aec5c4: shl r12d, 0x13
    *(bytes<0>*)<sym> = t278;

    // 0x180aec5c8: or r12d, esi
    *(bytes<0>*)<sym> = t279;

    // 0x180aec6b0: cmp r15, rcx
    *(bytes<0>*)<sym> = t280;

    // 0x180aec6b7: and r14d, eax
    *(bytes<0>*)<sym> = t281;

    // 0x180aec6e0: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v4771;

    // 0x180aec716: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x180aec720: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4852;

    // 0x180aec834: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aec83d: or edx, r14d
    *(bytes<0>*)<sym> = t282;

    // 0x180aec8e8: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v5378;

    // 0x180aec9e2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf8f2af73b49dc78f;

    // 0x180aec9ef: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5698;

    // 0x180aeca01: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5724;

    // 0x180aecb1f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6053;

    // 0x180aecbb3: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v6224;

    // 0x180aecbd4: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v6264;

    // 0x180aecbee: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v6284;

    // 0x180aecc05: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6332;

    // 0x180aecc58: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v6434;

    // 0x180aecc90: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6498;

    // 0x180aecc9e: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v6527;

    // 0x180aeccc6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6585;

    // 0x180aecd41: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v5236;

    // 0x180aecd4a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6744;

    // 0x180aecd62: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x100183d76dd2eb15;

    // 0x180aecd6c: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v6785;

    // 0x180aecdad: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x7fff001fec87 = 0xa1;
    *(uint8_t*)0x7fff001fec86 = 0x1e;
    *(uint8_t*)0x7fff001fec85 = 0x6;
    *(uint8_t*)0x7fff001fec84 = 0x6c;
    *(uint8_t*)0x7fff001fec83 = 0xdd;
    *(uint8_t*)0x7fff001fec82 = 0xb9;
    *(uint8_t*)0x7fff001fec81 = 0x7c;
    *(uint64_t*)0x7fff001fec80 = v6842;

    // 0x180aecdc5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x543928bdc496c4ec;

    // 0x180aece16: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcfdc7be7687faea9;

    // 0x180aece2b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6988;

    // 0x180aece32: mov dword ptr [rbp - 0x5c], ebx
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x180aece61: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v7059;

    // 0x180aeceb5: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v7175;

    // 0x180aecebc: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7199;

    // 0x180aecece: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7224;

    // 0x180aecf25: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v7308;

    // 0x180aecfa5: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v7496;

    // 0x180aed0b4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7831;

    // 0x180aed0b8: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t283;
    *(uint8_t*)0x7fff001fee4e = t284;
    *(uint8_t*)0x7fff001fee4d = t285;
    *(uint8_t*)0x7fff001fee4c = t286;
    *(uint8_t*)0x7fff001fee4b = t287;
    *(uint8_t*)0x7fff001fee4a = t288;
    *(uint8_t*)0x7fff001fee49 = t289;
    *(uint64_t*)0x7fff001fee48 = v7361;

    // 0x180aed0c1: mov qword ptr [r12 + 0x38], rax
    *(uint64_t*)0x7fff001fee78 = v7855;

    // 0x180aed0c6: mov qword ptr [r12 + 0x78], rdx
    *(uint64_t*)0x7fff001feeb8 = v7621;

    // 0x180aed0cb: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t290;
    *(uint8_t*)0x7fff001feec6 = t291;
    *(uint8_t*)0x7fff001feec5 = t292;
    *(uint8_t*)0x7fff001feec4 = t293;
    *(uint8_t*)0x7fff001feec3 = t294;
    *(uint8_t*)0x7fff001feec2 = t295;
    *(uint8_t*)0x7fff001feec1 = t296;
    *(uint64_t*)0x7fff001feec0 = v7792;

    // 0x180aed105: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t297;
    *(uint8_t*)0x7fff001feee6 = t298;
    *(uint8_t*)0x7fff001feee5 = t299;
    *(uint8_t*)0x7fff001feee4 = t300;
    *(uint8_t*)0x7fff001feee3 = t301;
    *(uint8_t*)0x7fff001feee2 = t302;
    *(uint8_t*)0x7fff001feee1 = t303;
    *(uint64_t*)0x7fff001feee0 = v7931;

    // 0x180aed13d: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t304;
    *(uint8_t*)0x7fff001feefe = t305;
    *(uint8_t*)0x7fff001feefd = t306;
    *(uint8_t*)0x7fff001feefc = t307;
    *(uint8_t*)0x7fff001feefb = t308;
    *(uint8_t*)0x7fff001feefa = t309;
    *(uint8_t*)0x7fff001feef9 = t310;
    *(uint64_t*)0x7fff001feef8 = v7988;

    // 0x180aed1aa: mov qword ptr [r12 + 0xc8], rax
    *(uint64_t*)0x7fff001fef08 = v8130;

    // 0x180aed1ca: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t311;
    *(uint8_t*)0x7fff001fef36 = t312;
    *(uint8_t*)0x7fff001fef35 = t313;
    *(uint8_t*)0x7fff001fef34 = t314;
    *(uint8_t*)0x7fff001fef33 = t315;
    *(uint8_t*)0x7fff001fef32 = t316;
    *(uint8_t*)0x7fff001fef31 = t317;
    *(uint64_t*)0x7fff001fef30 = v8165;

    // 0x180aed1ea: mov qword ptr [r12 + 0xf8], rdx
    *(uint64_t*)0x7fff001fef38 = v8200;

    // 0x180aed20a: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t318;
    *(uint8_t*)0x7fff001fef66 = t319;
    *(uint8_t*)0x7fff001fef65 = t320;
    *(uint8_t*)0x7fff001fef64 = t321;
    *(uint8_t*)0x7fff001fef63 = t322;
    *(uint8_t*)0x7fff001fef62 = t323;
    *(uint8_t*)0x7fff001fef61 = t324;
    *(uint64_t*)0x7fff001fef60 = v8235;

    // 0x180aed256: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t325;
    *(uint8_t*)0x7fff001fef7e = t326;
    *(uint8_t*)0x7fff001fef7d = t327;
    *(uint8_t*)0x7fff001fef7c = t328;
    *(uint8_t*)0x7fff001fef7b = t329;
    *(uint8_t*)0x7fff001fef7a = t330;
    *(uint8_t*)0x7fff001fef79 = t331;
    *(uint64_t*)0x7fff001fef78 = v8306;

    // 0x180aed2af: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v8403;

    // 0x180aed2b7: mov qword ptr [r12 + 0x150], r10
    *(uint64_t*)0x7fff001fef90 = v8395;

    // 0x180aed304: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8495;

    // 0x180aed324: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t332;
    *(uint8_t*)0x7fff001fefbe = t333;
    *(uint8_t*)0x7fff001fefbd = t334;
    *(uint8_t*)0x7fff001fefbc = t335;
    *(uint8_t*)0x7fff001fefbb = t336;
    *(uint8_t*)0x7fff001fefba = t337;
    *(uint8_t*)0x7fff001fefb9 = t338;
    *(uint64_t*)0x7fff001fefb8 = v8530;

    // 0x180aed373: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8607;

    // 0x180aed3a6: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8651;

    // 0x180aed3f6: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8728;

    // 0x180aed40b: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8749;

    // 0x1803c4f61: call 0x180002780
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x4f;
    *(uint64_t*)0x7fff001feff8 = 0x1803c4f66;

    // 0x180002780: push r15
    *(uint8_t*)0x7fff001feff7 = t339;
    *(uint8_t*)0x7fff001feff6 = t340;
    *(uint8_t*)0x7fff001feff5 = t341;
    *(uint8_t*)0x7fff001feff4 = t342;
    *(uint8_t*)0x7fff001feff3 = t343;
    *(uint8_t*)0x7fff001feff2 = t344;
    *(uint8_t*)0x7fff001feff1 = t345;
    *(uint64_t*)0x7fff001feff0 = v8998;

    // 0x180002782: push r14
    *(uint8_t*)0x7fff001fefef = t346;
    *(uint8_t*)0x7fff001fefee = t347;
    *(uint8_t*)0x7fff001fefed = t348;
    *(uint8_t*)0x7fff001fefec = t349;
    *(uint8_t*)0x7fff001fefeb = t350;
    *(uint8_t*)0x7fff001fefea = t351;
    *(uint8_t*)0x7fff001fefe9 = t352;
    *(uint64_t*)0x7fff001fefe8 = v9002;

    // 0x180002784: push r13
    *(uint8_t*)0x7fff001fefe7 = t353;
    *(uint8_t*)0x7fff001fefe6 = t354;
    *(uint8_t*)0x7fff001fefe5 = t355;
    *(uint8_t*)0x7fff001fefe4 = t356;
    *(uint8_t*)0x7fff001fefe3 = t357;
    *(uint8_t*)0x7fff001fefe2 = t358;
    *(uint8_t*)0x7fff001fefe1 = t359;
    *(uint64_t*)0x7fff001fefe0 = v9022;

    // 0x180002786: push r12
    *(uint64_t*)0x7fff001fefd8 = v9012;

    // 0x180002788: push rsi
    *(uint8_t*)0x7fff001fefd7 = t360;
    *(uint8_t*)0x7fff001fefd6 = t361;
    *(uint8_t*)0x7fff001fefd5 = t362;
    *(uint8_t*)0x7fff001fefd4 = t363;
    *(uint8_t*)0x7fff001fefd3 = t364;
    *(uint8_t*)0x7fff001fefd2 = t365;
    *(uint8_t*)0x7fff001fefd1 = t366;
    *(uint64_t*)0x7fff001fefd0 = v9018;

    // 0x180002789: push rdi
    *(uint8_t*)0x7fff001fefcf = t367;
    *(uint8_t*)0x7fff001fefce = t368;
    *(uint8_t*)0x7fff001fefcd = t369;
    *(uint8_t*)0x7fff001fefcc = t370;
    *(uint8_t*)0x7fff001fefcb = t371;
    *(uint8_t*)0x7fff001fefca = t372;
    *(uint8_t*)0x7fff001fefc9 = t373;
    *(uint64_t*)0x7fff001fefc8 = v8976;

    // 0x18000278a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t374;
    *(uint8_t*)0x7fff001fefc6 = t375;
    *(uint8_t*)0x7fff001fefc5 = t376;
    *(uint8_t*)0x7fff001fefc4 = t377;
    *(uint8_t*)0x7fff001fefc3 = t378;
    *(uint8_t*)0x7fff001fefc2 = t379;
    *(uint8_t*)0x7fff001fefc1 = t380;
    *(uint64_t*)0x7fff001fefc0 = v9032;

    // 0x18000278b: push rbx
    *(uint8_t*)0x7fff001fefbf = t381;
    *(uint8_t*)0x7fff001fefbe = t382;
    *(uint8_t*)0x7fff001fefbd = t383;
    *(uint8_t*)0x7fff001fefbc = t384;
    *(uint8_t*)0x7fff001fefbb = t385;
    *(uint8_t*)0x7fff001fefba = t386;
    *(uint8_t*)0x7fff001fefb9 = t387;
    *(uint64_t*)0x7fff001fefb8 = v9010;

    // 0x1800027e1: cmp rbx, rbp
    *(bytes<0>*)<sym> = v9158;

    // 0x180002968: cmp rbp, r15
    *(bytes<0>*)<sym> = 0xb8316039a473545;

    // 0x180002970: mov qword ptr [r9 + 0x10], rbx
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint64_t*)0x7fff001ff200 = v9158;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x18000297f: mov byte ptr [rdi + rbx], 0
    *(uint8_t*)0x7fff001ff1f0 = 0x0;

    // 0x1803c4f6e: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x4f;
    *(uint64_t*)0x7fff001fee38 = 0x1803c4f73;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t388;
    *(uint8_t*)0x7fff001fee4e = t389;
    *(uint8_t*)0x7fff001fee4d = t390;
    *(uint8_t*)0x7fff001fee4c = t391;
    *(uint8_t*)0x7fff001fee4b = t392;
    *(uint8_t*)0x7fff001fee4a = t393;
    *(uint8_t*)0x7fff001fee49 = t394;
    *(uint64_t*)0x7fff001fee48 = v9322;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v9277;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9391;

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
    *(uint64_t*)0x7fff001fee78 = v9263;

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
    *(uint64_t*)0x7fff001fee28 = v9405;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t395;
    *(uint8_t*)0x7fff001fee26 = t396;
    *(uint8_t*)0x7fff001fee25 = t397;
    *(uint8_t*)0x7fff001fee24 = t398;
    *(uint8_t*)0x7fff001fee23 = t399;
    *(uint8_t*)0x7fff001fee22 = t400;
    *(uint8_t*)0x7fff001fee21 = t401;
    *(uint64_t*)0x7fff001fee20 = v9316;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9516;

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
    *(uint64_t*)0x7fff001feeb8 = v9261;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t402;
    *(uint8_t*)0x7fff001feec6 = t403;
    *(uint8_t*)0x7fff001feec5 = t404;
    *(uint8_t*)0x7fff001feec4 = t405;
    *(uint8_t*)0x7fff001feec3 = t406;
    *(uint8_t*)0x7fff001feec2 = t407;
    *(uint8_t*)0x7fff001feec1 = t408;
    *(uint64_t*)0x7fff001feec0 = v8992;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8994;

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
    *(uint8_t*)0x7fff001feee7 = t409;
    *(uint8_t*)0x7fff001feee6 = t410;
    *(uint8_t*)0x7fff001feee5 = t411;
    *(uint8_t*)0x7fff001feee4 = t412;
    *(uint8_t*)0x7fff001feee3 = t413;
    *(uint8_t*)0x7fff001feee2 = t414;
    *(uint8_t*)0x7fff001feee1 = t415;
    *(uint64_t*)0x7fff001feee0 = v9337;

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
    *(uint8_t*)0x7fff001feeff = t416;
    *(uint8_t*)0x7fff001feefe = t417;
    *(uint8_t*)0x7fff001feefd = t418;
    *(uint8_t*)0x7fff001feefc = t419;
    *(uint8_t*)0x7fff001feefb = t420;
    *(uint8_t*)0x7fff001feefa = t421;
    *(uint8_t*)0x7fff001feef9 = t422;
    *(uint64_t*)0x7fff001feef8 = v9334;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9532;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9680;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v9293;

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
    *(uint8_t*)0x7fff001fef37 = t423;
    *(uint8_t*)0x7fff001fef36 = t424;
    *(uint8_t*)0x7fff001fef35 = t425;
    *(uint8_t*)0x7fff001fef34 = t426;
    *(uint8_t*)0x7fff001fef33 = t427;
    *(uint8_t*)0x7fff001fef32 = t428;
    *(uint8_t*)0x7fff001fef31 = t429;
    *(uint64_t*)0x7fff001fef30 = v9529;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v9328;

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
    *(uint8_t*)0x7fff001fef67 = t430;
    *(uint8_t*)0x7fff001fef66 = t431;
    *(uint8_t*)0x7fff001fef65 = t432;
    *(uint8_t*)0x7fff001fef64 = t433;
    *(uint8_t*)0x7fff001fef63 = t434;
    *(uint8_t*)0x7fff001fef62 = t435;
    *(uint8_t*)0x7fff001fef61 = t436;
    *(uint64_t*)0x7fff001fef60 = v9325;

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
    *(uint8_t*)0x7fff001fef7f = t437;
    *(uint8_t*)0x7fff001fef7e = t438;
    *(uint8_t*)0x7fff001fef7d = t439;
    *(uint8_t*)0x7fff001fef7c = t440;
    *(uint8_t*)0x7fff001fef7b = t441;
    *(uint8_t*)0x7fff001fef7a = t442;
    *(uint8_t*)0x7fff001fef79 = t443;
    *(uint64_t*)0x7fff001fef78 = v9331;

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
    *(uint64_t*)0x7fff001fefb0 = v9693;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t444;
    *(uint8_t*)0x7fff001fefbe = t445;
    *(uint8_t*)0x7fff001fefbd = t446;
    *(uint8_t*)0x7fff001fefbc = t447;
    *(uint8_t*)0x7fff001fefbb = t448;
    *(uint8_t*)0x7fff001fefba = t449;
    *(uint8_t*)0x7fff001fefb9 = t450;
    *(uint64_t*)0x7fff001fefb8 = v9319;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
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
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v9279;

    // 0x1803c4f7d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9959;

    // 0x18093fa57: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9992;

    // 0x18093fa68: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10013;

    // 0x180dd6430: push rbp
    *(uint8_t*)0x7fff001fee37 = t444;
    *(uint8_t*)0x7fff001fee36 = t445;
    *(uint8_t*)0x7fff001fee35 = t446;
    *(uint8_t*)0x7fff001fee34 = t447;
    *(uint8_t*)0x7fff001fee33 = t448;
    *(uint8_t*)0x7fff001fee32 = t449;
    *(uint8_t*)0x7fff001fee31 = t450;
    *(uint64_t*)0x7fff001fee30 = v9319;

    // 0x180dd643f: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v10074;

    // 0x180dd644b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t451;
    *(uint8_t*)0x7fff001fedce = t452;
    *(uint8_t*)0x7fff001fedcd = t453;
    *(uint8_t*)0x7fff001fedcc = t454;
    *(uint8_t*)0x7fff001fedcb = t455;
    *(uint8_t*)0x7fff001fedca = t456;
    *(uint8_t*)0x7fff001fedc9 = t457;
    *(uint64_t*)0x7fff001fedc8 = v10087;

    // 0x180dd6454: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v10100;

    // 0x180dd645d: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v10113;

    // 0x180dd6469: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10126;

    // 0x180dd6496: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfbceca244ad58bb6;

    // 0x180dd64a0: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v10169;

    // 0x180dd64c9: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t458;
    *(uint8_t*)0x7fff001fece6 = t459;
    *(uint8_t*)0x7fff001fece5 = t460;
    *(uint8_t*)0x7fff001fece4 = t461;
    *(uint8_t*)0x7fff001fece3 = t462;
    *(uint8_t*)0x7fff001fece2 = t463;
    *(uint8_t*)0x7fff001fece1 = t464;
    *(uint64_t*)0x7fff001fece0 = v10214;

    // 0x180dd64e2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t465;
    *(uint8_t*)0x7fff001fedae = t466;
    *(uint8_t*)0x7fff001fedad = t467;
    *(uint8_t*)0x7fff001fedac = t468;
    *(uint8_t*)0x7fff001fedab = t469;
    *(uint8_t*)0x7fff001fedaa = t470;
    *(uint8_t*)0x7fff001feda9 = t471;
    *(uint64_t*)0x7fff001feda8 = v10247;

    // 0x180dd64f1: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x80;
    *(uint8_t*)0x7fff001fecda = 0x29;
    *(uint8_t*)0x7fff001fecd9 = 0x1f;
    *(uint64_t*)0x7fff001fecd8 = v10260;

    // 0x180dd6500: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t472;
    *(uint8_t*)0x7fff001fecd6 = t473;
    *(uint8_t*)0x7fff001fecd5 = t474;
    *(uint8_t*)0x7fff001fecd4 = t475;
    *(uint8_t*)0x7fff001fecd3 = t476;
    *(uint8_t*)0x7fff001fecd2 = t477;
    *(uint8_t*)0x7fff001fecd1 = t478;
    *(uint64_t*)0x7fff001fecd0 = v10273;

    // 0x180dd650f: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v10286;

    // 0x180dd651e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t479;
    *(uint8_t*)0x7fff001fed4e = t480;
    *(uint8_t*)0x7fff001fed4d = t481;
    *(uint8_t*)0x7fff001fed4c = t482;
    *(uint8_t*)0x7fff001fed4b = t483;
    *(uint8_t*)0x7fff001fed4a = t484;
    *(uint8_t*)0x7fff001fed49 = t485;
    *(uint64_t*)0x7fff001fed48 = v10299;

    // 0x180dd652d: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf1;
    *(uint64_t*)0x7fff001fecc0 = v10312;

    // 0x180dd65b0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10382;

    // 0x180dd65e0: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v10429;

    // 0x180dd663b: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v9955;

    // 0x180dd6660: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6678: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v10668;

    // 0x180dd6682: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v10551;

    // 0x180dd66af: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v10141;

    // 0x180dd67e1: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v10753;

    // 0x180dd67eb: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v11136;

    // 0x180dd680f: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11185;

    // 0x180dd682f: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180dd6836: cmp r10, r8
    *(bytes<0>*)<sym> = v11223;

    // 0x180dd6861: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11339;

    // 0x180dd6869: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t486;
    *(uint8_t*)0x7fff001fed66 = t487;
    *(uint8_t*)0x7fff001fed65 = t488;
    *(uint8_t*)0x7fff001fed64 = t489;
    *(uint8_t*)0x7fff001fed63 = t490;
    *(uint8_t*)0x7fff001fed62 = t491;
    *(uint8_t*)0x7fff001fed61 = t492;
    *(uint64_t*)0x7fff001fed60 = v11352;

    // 0x180dd687e: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v11371;

    // 0x180dd6888: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v11393;

    // 0x180dd689f: cmp rcx, r8
    *(bytes<0>*)<sym> = v11421;

    // 0x180dd69b3: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v11462;

    // 0x180dd69c5: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11810;

    // 0x180dd6afb: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v12147;

    // 0x180dd6b0c: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v12169;

    // 0x180dd6b2b: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180dd6b40: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x10;

    // 0x180dd6b51: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6b64: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6b97: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12448;

    // 0x180dd6bc9: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t493;
    *(uint8_t*)0x7fff001fecee = t494;
    *(uint8_t*)0x7fff001feced = t495;
    *(uint8_t*)0x7fff001fecec = t496;
    *(uint8_t*)0x7fff001feceb = t497;
    *(uint8_t*)0x7fff001fecea = t498;
    *(uint8_t*)0x7fff001fece9 = t499;
    *(uint64_t*)0x7fff001fece8 = v12499;

    // 0x180dd6be9: sub ecx, eax
    *(bytes<0>*)<sym> = t500;

    // 0x180dd6c06: cmp r8, rdx
    *(bytes<0>*)<sym> = t501;

    // 0x180dd6c09: adc ecx, eax
    *(bytes<0>*)<sym> = t502;

    // 0x180dd6c62: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v12520;

    // 0x180dd6c6d: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v12707;

    // 0x180dd6c76: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6c95: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6ca5: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6dc2: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v12143;

    // 0x180dd6dd9: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6de7: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6e04: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v13248;

    // 0x180dd6e1a: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v13270;

    // 0x180dd6e23: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd6e36: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v13306;

    // 0x180dd6e54: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x180dd6f6e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf22ebcc0c5d07096;

    // 0x180dd6faa: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v13767;

    // 0x180dd6fbb: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xee;
    *(uint8_t*)0x7fff001fed06 = 0x26;
    *(uint8_t*)0x7fff001fed05 = 0xfd;
    *(uint8_t*)0x7fff001fed04 = 0x19;
    *(uint8_t*)0x7fff001fed03 = 0xb9;
    *(uint8_t*)0x7fff001fed02 = 0xe2;
    *(uint8_t*)0x7fff001fed01 = 0xbb;
    *(uint64_t*)0x7fff001fed00 = v13798;

    // 0x180dd6ff6: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v13869;

    // 0x180dd70b0: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v14076;

    // 0x180dd70f4: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v14151;

    // 0x180dd7127: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v13721;

    // 0x180dd715a: cmp r12, rax
    *(bytes<0>*)<sym> = 0x9f20fccc3231bf85;

    // 0x180dd71bf: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v14288;

    // 0x180dd7217: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v14518;

    // 0x180dd721e: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v14537;

    // 0x180dd72ca: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v14714;

    // 0x180dd7322: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v14440;

    // 0x180dd732c: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v14825;

    // 0x180dd7336: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v14867;

    // 0x180dd7341: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v14889;

    // 0x180dd7375: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dd737d: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dd739e: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd73b8: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd740a: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd7412: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180dd7440: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd749b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v15454;

    // 0x180dd750d: cmp rcx, qword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = v15617;

    // 0x180dd7525: cmp rcx, 0x17
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x180dd752b: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v15636;

    // 0x180dd7534: cmp rax, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x180dd7544: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd7566: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v15770;

    // 0x180dd75eb: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v15798;

    // 0x180dd766e: mov qword ptr [r13], rax
    *(uint64_t*)0x7fff001fee40 = v16085;

    // 0x180dd7679: mov qword ptr [r13 + 8], rax
    *(uint64_t*)0x7fff001fee48 = v16098;

    // 0x180dd767d: mov qword ptr [r13 + 0x38], r10
    *(uint64_t*)0x7fff001fee78 = v15428;

    // 0x180dd7681: mov qword ptr [r13 + 0x78], r9
    *(uint64_t*)0x7fff001feeb8 = v15560;

    // 0x180dd76fa: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x1;

    // 0x180dd773a: cmp r13d, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd7757: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dd77d4: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t503;
    *(uint8_t*)0x7fff001feec6 = t504;
    *(uint8_t*)0x7fff001feec5 = t505;
    *(uint8_t*)0x7fff001feec4 = t506;
    *(uint8_t*)0x7fff001feec3 = t507;
    *(uint8_t*)0x7fff001feec2 = t508;
    *(uint8_t*)0x7fff001feec1 = t509;
    *(uint64_t*)0x7fff001feec0 = v16586;

    // 0x180dd78bb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v16792;

    // 0x180dd78c3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16807;

    // 0x180dd7918: mov qword ptr [rax + 0xb8], r12
    *(uint64_t*)0x7fff001feef8 = v16923;

    // 0x180dd7957: mov qword ptr [rax + 0xc8], rsi
    *(uint64_t*)0x7fff001fef08 = v17017;

    // 0x180dd79d6: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v17151;

    // 0x180dd7a6a: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t510;
    *(uint8_t*)0x7fff001fef3e = t511;
    *(uint8_t*)0x7fff001fef3d = t512;
    *(uint8_t*)0x7fff001fef3c = t513;
    *(uint8_t*)0x7fff001fef3b = t514;
    *(uint8_t*)0x7fff001fef3a = t515;
    *(uint8_t*)0x7fff001fef39 = t516;
    *(uint64_t*)0x7fff001fef38 = v17322;

    // 0x180dd7ae5: mov qword ptr [r12 + 0x120], rdx
    *(uint64_t*)0x7fff001fef60 = v17460;

    // 0x180dd7b3c: mov qword ptr [r12 + 0x170], r10
    *(uint64_t*)0x7fff001fefb0 = v17601;

    // 0x180dd7ba2: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v17700;

    // 0x1809a8eca: push rbp
    *(uint8_t*)0x7fff001fee37 = t517;
    *(uint8_t*)0x7fff001fee36 = t518;
    *(uint8_t*)0x7fff001fee35 = t519;
    *(uint8_t*)0x7fff001fee34 = t520;
    *(uint8_t*)0x7fff001fee33 = t521;
    *(uint8_t*)0x7fff001fee32 = t522;
    *(uint8_t*)0x7fff001fee31 = t523;
    *(uint64_t*)0x7fff001fee30 = v17917;

    // 0x1809a8ed9: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v17944;

    // 0x1809a8ee5: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v17957;

    // 0x1809a8eee: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17970;

    // 0x1809a8efa: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v17983;

    // 0x1809a8f06: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf1;
    *(uint64_t*)0x7fff001fedc0 = v17996;

    // 0x1809a8f12: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t524;
    *(uint8_t*)0x7fff001fed3e = t525;
    *(uint8_t*)0x7fff001fed3d = t526;
    *(uint8_t*)0x7fff001fed3c = t527;
    *(uint8_t*)0x7fff001fed3b = t528;
    *(uint8_t*)0x7fff001fed3a = t529;
    *(uint8_t*)0x7fff001fed39 = t530;
    *(uint64_t*)0x7fff001fed38 = v18009;

    // 0x1809a8f42: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfef0bcaeaa9ba172;

    // 0x1809a8f45: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xa1;
    *(uint8_t*)0x7fff001fedf6 = 0x73;
    *(uint8_t*)0x7fff001fedf5 = 0xee;
    *(uint8_t*)0x7fff001fedf4 = 0xb;
    *(uint8_t*)0x7fff001fedf3 = 0x60;
    *(uint8_t*)0x7fff001fedf2 = 0xc2;
    *(uint8_t*)0x7fff001fedf1 = 0x5;
    *(uint64_t*)0x7fff001fedf0 = v18024;

    // 0x1809a8f4d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v18063;

    // 0x1809a8f73: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v18104;

    // 0x1809a8f8c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x80;
    *(uint8_t*)0x7fff001fed2a = 0x29;
    *(uint8_t*)0x7fff001fed29 = 0x1f;
    *(uint64_t*)0x7fff001fed28 = v18137;

    // 0x1809a8f9b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xeb;
    *(uint8_t*)0x7fff001fed26 = 0x31;
    *(uint8_t*)0x7fff001fed25 = 0x37;
    *(uint8_t*)0x7fff001fed24 = 0xbb;
    *(uint8_t*)0x7fff001fed23 = 0x73;
    *(uint8_t*)0x7fff001fed22 = 0x8d;
    *(uint8_t*)0x7fff001fed21 = 0x70;
    *(uint64_t*)0x7fff001fed20 = v18150;

    // 0x1809a8faa: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t531;
    *(uint8_t*)0x7fff001fed1e = t532;
    *(uint8_t*)0x7fff001fed1d = t533;
    *(uint8_t*)0x7fff001fed1c = t534;
    *(uint8_t*)0x7fff001fed1b = t535;
    *(uint8_t*)0x7fff001fed1a = t536;
    *(uint8_t*)0x7fff001fed19 = t537;
    *(uint64_t*)0x7fff001fed18 = v18163;

    // 0x1809a8fb9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x1a;
    *(uint8_t*)0x7fff001feda6 = 0xd4;
    *(uint8_t*)0x7fff001feda5 = 0xcc;
    *(uint8_t*)0x7fff001feda4 = 0x73;
    *(uint8_t*)0x7fff001feda3 = 0xf0;
    *(uint8_t*)0x7fff001feda2 = 0xbe;
    *(uint8_t*)0x7fff001feda1 = 0xfe;
    *(uint64_t*)0x7fff001feda0 = v18176;

    // 0x1809a8fc8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf1;
    *(uint64_t*)0x7fff001fed10 = v18189;

    // 0x1809a8ff1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v18215;

    // 0x1809a8ff8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v18228;

    // 0x1809a8ffc: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v18022;

    // 0x1809a9017: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v18278;

    // 0x1809a902b: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v18300;

    // 0x1809a903e: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1809a9052: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a90e7: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v17036;

    // 0x1809a9170: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v18744;

    // 0x1809a91dd: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xffffff19b9e2bbb7;

    // 0x1809a92e2: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v18320;

    // 0x1809a92ec: cmp rax, r10
    *(bytes<0>*)<sym> = v19183;

    // 0x1809a9301: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19230;

    // 0x1809a9308: cmp rax, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a9313: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v19258;

    // 0x1809a93e3: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v19438;

    // 0x1809a9408: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19562;

    // 0x1809a9413: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v19577;

    // 0x1809a9462: cmp r8, rax
    *(bytes<0>*)<sym> = 0x713025d186ac5833;

    // 0x1809a946f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v19689;

    // 0x1809a94c4: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v19790;

    // 0x1809a94ef: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x1809a951c: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v19891;

    // 0x1809a9526: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xfffffee6461d4449;

    // 0x1809a952f: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xe6461d4448;

    // 0x1809a9543: cmp r9, rcx
    *(bytes<0>*)<sym> = v19999;

    // 0x1809a9555: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v19833;

    // 0x1809a9565: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20066;

    // 0x1809a9572: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v20087;

    // 0x1809a9579: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xffffff19b9e2bbb7;

    // 0x1809a9580: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xe6461d4448;

    // 0x1809a958b: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20137;

    // 0x1809a97e6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5065ebc119f38200;

    // 0x1809a9829: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v20918;

    // 0x1809a9900: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v21167;

    // 0x1809a9910: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21188;

    // 0x1809a993e: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0xee;
    *(uint8_t*)0x7fff001fee1e = 0x26;
    *(uint8_t*)0x7fff001fee1d = 0xfd;
    *(uint8_t*)0x7fff001fee1c = 0x19;
    *(uint8_t*)0x7fff001fee1b = 0xb9;
    *(uint8_t*)0x7fff001fee1a = 0xe2;
    *(uint8_t*)0x7fff001fee19 = 0xbb;
    *(uint64_t*)0x7fff001fee18 = v20872;

    // 0x1809a9973: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc1b2f3be27debbdf;

    // 0x1809a99b5: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v21391;

    // 0x1809a9a11: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0xc2;
    *(uint8_t*)0x7fff001fed8e = 0xe9;
    *(uint8_t*)0x7fff001fed8d = 0x4d;
    *(uint8_t*)0x7fff001fed8c = 0x2b;
    *(uint8_t*)0x7fff001fed8b = 0x60;
    *(uint8_t*)0x7fff001fed8a = 0x18;
    *(uint8_t*)0x7fff001fed89 = 0x97;
    *(uint64_t*)0x7fff001fed88 = v21500;

    // 0x1809a9a18: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v21333;

    // 0x1809a9a31: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21533;

    // 0x1809a9a6f: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v21482;

    // 0x1809a9a7d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xd1;
    *(uint8_t*)0x7fff001fede6 = 0xa3;
    *(uint8_t*)0x7fff001fede5 = 0x98;
    *(uint8_t*)0x7fff001fede4 = 0x5;
    *(uint8_t*)0x7fff001fede3 = 0x78;
    *(uint8_t*)0x7fff001fede2 = 0x7;
    *(uint8_t*)0x7fff001fede1 = 0xec;
    *(uint64_t*)0x7fff001fede0 = v21673;

    // 0x1809a9a8e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21710;

    // 0x1809a9aca: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1809a9adc: cmp r8, r9
    *(bytes<0>*)<sym> = 0xb9e2bbff;

    // 0x1809a9b12: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xb9e2bbb7;

    // 0x1809a9b19: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb9e2bbff;

    // 0x1809a9b23: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = 0xd1;
    *(uint8_t*)0x7fff001fee46 = 0xa3;
    *(uint8_t*)0x7fff001fee45 = 0x98;
    *(uint8_t*)0x7fff001fee44 = 0x5;
    *(uint8_t*)0x7fff001fee43 = 0x78;
    *(uint8_t*)0x7fff001fee42 = 0x7;
    *(uint8_t*)0x7fff001fee41 = 0xec;
    *(uint64_t*)0x7fff001fee40 = v21681;

    // 0x1809a9b29: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v21744;

    // 0x1809a9b82: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1809a9b89: cmp rdx, r13
    *(bytes<0>*)<sym> = 0xb9e2bbff;

    // 0x1809a9c02: mov qword ptr [rbx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v22251;

    // 0x1809a9c10: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21984;

    // 0x1809a9c62: mov qword ptr [rbx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf1;
    *(uint64_t*)0x7fff001feeb8 = v22419;

    // 0x1809a9c7b: cmp rcx, qword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = v22444;

    // 0x1809a9c91: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v22476;

    // 0x1809a9ce1: cmp rdi, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a9d60: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t538;
    *(uint8_t*)0x7fff001feec6 = t539;
    *(uint8_t*)0x7fff001feec5 = t540;
    *(uint8_t*)0x7fff001feec4 = t541;
    *(uint8_t*)0x7fff001feec3 = t542;
    *(uint8_t*)0x7fff001feec2 = t543;
    *(uint8_t*)0x7fff001feec1 = t544;
    *(uint64_t*)0x7fff001feec0 = v22776;

    // 0x1809a9d9f: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v22841;

    // 0x1809a9e33: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x1f;
    *(uint64_t*)0x7fff001fef08 = v23078;

    // 0x1809a9e85: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x6e;
    *(uint8_t*)0x7fff001fef32 = 0x6b;
    *(uint8_t*)0x7fff001fef31 = 0x75;
    *(uint64_t*)0x7fff001fef30 = v23147;

    // 0x1809a9eb4: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t545;
    *(uint8_t*)0x7fff001fef3e = t546;
    *(uint8_t*)0x7fff001fef3d = t547;
    *(uint8_t*)0x7fff001fef3c = t548;
    *(uint8_t*)0x7fff001fef3b = t549;
    *(uint8_t*)0x7fff001fef3a = t550;
    *(uint8_t*)0x7fff001fef39 = t551;
    *(uint64_t*)0x7fff001fef38 = v23184;

    // 0x1809a9edf: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v23215;

    // 0x1809a9f33: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v23314;

    // 0x1809a9f82: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xa1;
    *(uint8_t*)0x7fff001fefde = 0xe;
    *(uint8_t*)0x7fff001fefdd = 0x78;
    *(uint8_t*)0x7fff001fefdc = 0xde;
    *(uint8_t*)0x7fff001fefdb = 0x20;
    *(uint8_t*)0x7fff001fefda = 0x64;
    *(uint8_t*)0x7fff001fefd9 = 0xb8;
    *(uint64_t*)0x7fff001fefd8 = v23389;

    // 0x181570ec9: push rbp
    *(uint8_t*)0x7fff001fee37 = t552;
    *(uint8_t*)0x7fff001fee36 = t553;
    *(uint8_t*)0x7fff001fee35 = t554;
    *(uint8_t*)0x7fff001fee34 = t555;
    *(uint8_t*)0x7fff001fee33 = t556;
    *(uint8_t*)0x7fff001fee32 = t557;
    *(uint8_t*)0x7fff001fee31 = t558;
    *(uint64_t*)0x7fff001fee30 = v23602;

    // 0x181570ed8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xd1;
    *(uint8_t*)0x7fff001fedb6 = 0xa3;
    *(uint8_t*)0x7fff001fedb5 = 0x98;
    *(uint8_t*)0x7fff001fedb4 = 0x5;
    *(uint8_t*)0x7fff001fedb3 = 0x78;
    *(uint8_t*)0x7fff001fedb2 = 0x7;
    *(uint8_t*)0x7fff001fedb1 = 0xec;
    *(uint64_t*)0x7fff001fedb0 = v23629;

    // 0x181570ee6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v23644;

    // 0x181570eef: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v23657;

    // 0x181570f1f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xed5582873502ae2f;

    // 0x181570f25: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23700;

    // 0x181570f35: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xed5582873502ae30;

    // 0x181570f5d: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf1;
    *(uint64_t*)0x7fff001fee00 = v23762;

    // 0x181570f73: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t559;
    *(uint8_t*)0x7fff001fedd6 = t560;
    *(uint8_t*)0x7fff001fedd5 = t561;
    *(uint8_t*)0x7fff001fedd4 = t562;
    *(uint8_t*)0x7fff001fedd3 = t563;
    *(uint8_t*)0x7fff001fedd2 = t564;
    *(uint8_t*)0x7fff001fedd1 = t565;
    *(uint64_t*)0x7fff001fedd0 = v23795;

    // 0x181570f7f: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v23808;

    // 0x181570f93: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v23823;

    // 0x181570fa2: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t566;
    *(uint8_t*)0x7fff001fed9e = t567;
    *(uint8_t*)0x7fff001fed9d = t568;
    *(uint8_t*)0x7fff001fed9c = t569;
    *(uint8_t*)0x7fff001fed9b = t570;
    *(uint8_t*)0x7fff001fed9a = t571;
    *(uint8_t*)0x7fff001fed99 = t572;
    *(uint64_t*)0x7fff001fed98 = v23836;

    // 0x181570fb1: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v23849;

    // 0x181570fc2: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x6e;
    *(uint8_t*)0x7fff001ff212 = 0x6b;
    *(uint8_t*)0x7fff001ff211 = 0x75;
    *(uint64_t*)0x7fff001ff210 = v23821;
```
