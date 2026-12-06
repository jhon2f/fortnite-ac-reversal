# Devirtualized pseudocode — chain driver_14046c189

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046c189` |
| seed | `0x7aa2f2e2edfc7ef6` |
| insns_emulated | `2602` |
| expected_insns | `2541` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404275f1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2280 |
| raw mem_writes | 2842 |
| stmts after lifting | 5122 |
| constant-only writes before fold | 3243 |
| constant-only writes after fold  | 3243 |
| byte-stores coalesced | 306 |
| stmts killed by DCE | 2453 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x3990b42622230098
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0b0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2848 - v2844)
    t2 = (v3241 - v2846)
    t3 = (v3243 - v3226)
    t4 = (v3384 - v3377)
    t5 = (v3037 - v3469)
    t6 = (v3496 + v3489)
    t7 = (v3504 - v3512)
    t8 = (v3524 + v3516)
    t9 = (v3654 - v3656)
   t10 = (v3676 >> 0x25)
   t11 = (v3656 + 0x10)
   t12 = (v3685 & v3437)
   t13 = zext<?>(v3710)
   t14 = (v3711 << 0x25)
   t15 = (v3719 | v3695)
   t16 = (v3733 - v3726)
   t17 = (v2996 + v4087)
   t18 = (v2996 >> 0x25)
   t19 = (v4089 & v3693)
   t20 = zext<?>(v4113)
   t21 = (v4114 << 0x25)
   t22 = (v4122 | v4098)
   t23 = (v4155 - v4129)
   t24 = (v4147 + v4157)
   t25 = (v5549 ^ v5545)
   t26 = (v5551 * v5545)
   t27 = (v5562 >> 0x3c)
   t28 = (v5571 >> 0x20)
   t29 = (v5573 >> (zext<64>(extract<7:0>(v5564)) & 0x3f))
   t30 = (v5580 ^ v5558)
   t31 = (v5597 * v5545)
   t32 = (v5610 ^ v5608)
   t33 = (v5612 * v5608)
   t34 = (v5623 >> 0x3c)
   t35 = (v5632 >> 0x20)
   t36 = (v5634 >> (zext<64>(extract<7:0>(v5625)) & 0x3f))
   t37 = (v5641 ^ v5619)
   t38 = (v5648 * v5608)
   t39 = (v5604 ^ v5655)
   t40 = (v5666 ^ v5659)
   t41 = (v5677 ^ v5675)
   t42 = (v5679 * v5675)
   t43 = (v5690 >> 0x3c)
   t44 = (v5699 >> 0x20)
   t45 = (v5701 >> (zext<64>(extract<7:0>(v5692)) & 0x3f))
   t46 = (v5708 ^ v5686)
   t47 = (v5715 * v5675)
   t48 = (v5722 ^ v5655)
   t49 = (v5735 ^ v5733)
   t50 = (v5737 * v5733)
   t51 = (v5748 >> 0x3c)
   t52 = (v5757 >> 0x20)
   t53 = (v5759 >> (zext<64>(extract<7:0>(v5750)) & 0x3f))
   t54 = (v5773 ^ v5726)
   t55 = (v5775 | v5668)
   t56 = (v5766 ^ v5744)
   t57 = (v5789 * v5733)
   t58 = (v5796 ^ v5655)
   t59 = (v5807 ^ v5800)
   t60 = concat(extract<63:8>(v5668), 0x0)
   t61 = (v5809 | v5782)
   t62 = concat(0x0, ((v5918 == 1) ? 0x1 : 0x0))
   t63 = (v5924 ^ v5922)
   t64 = (v5926 * v5922)
   t65 = (v5937 >> 0x3c)
   t66 = (v5933 >> 0x20)
   t67 = (v5948 >> (zext<64>(extract<7:0>(v5941)) & 0x3f))
   t68 = (v5955 ^ v5939)
   t69 = (v5962 * v5922)
   t70 = (v5969 ^ v5655)
   t71 = (v5973 - v5191)
   t72 = (v6012 + v6004)
   t73 = (v6082 - v6084)
   t74 = (v6100 * v6084)
   t75 = (v6102 - v6096)
   t76 = (v6096 + v6084)
   t77 = -(v6120)
   t78 = (v6136 - v6084)
   t79 = (v6138 + v3052)
   t80 = concat(extract<63:8>(v6226), 0x1)
   t81 = concat(extract<63:8>(v6226), 0x0)
   t82 = (v6665 - v6667)
   t83 = (v6691 + v6667)
   t84 = (v7029 - v7022)
   t85 = (v7039 + v7031)
   t86 = (v7080 + v7074)
   t87 = (v8466 ^ v6695)
   t88 = (v9539 * v9541)
   t89 = (v9541 - v9547)
   t90 = (v9543 - v9547)
   t91 = (v9594 + v9586)
   t92 = -(v9776)
   t93 = (v9786 + v9776)
   t94 = -(v9809)
   t95 = (v9819 + v9809)
   t96 = -(v9898)
   t97 = (v9910 + v9898)
   t98 = -(v9933)
   t99 = (v9945 + v9933)
  t100 = (v9968 - v9547)
  t101 = -(v9547)
  t102 = (v10006 + v9547)
  t103 = -(v10033)
  t104 = (v10045 + v10033)
  t105 = (v10164 - v10157)
  t106 = (v10174 + v10166)
  t107 = (v10199 + v10193)
  t108 = zext<?>(v10625)
  t109 = zext<?>(v10686)
  t110 = zext<?>(v10777)
  t111 = zext<?>(v10838)
  t112 = zext<?>(v10869)
  t113 = zext<?>(v10900)
  t114 = zext<?>(v11081)
  t115 = zext<?>(v11172)
  t116 = zext<?>(v11233)
  t117 = zext<?>(v11324)
  t118 = (v11504 - v11500)
  t119 = (v11812 >> 0x25)
  t120 = (0x40 + v11799)
  t121 = (v11832 & v11834)
  t122 = zext<?>(v11851)
  t123 = (v11852 << 0x25)
  t124 = (v11836 - v11502)
  t125 = (v11867 + v11860)
  t126 = (v11898 - v11502)
  t127 = (v12041 - v12034)
  t128 = (v11693 - v12126)
  t129 = (v12153 + v12146)
  t130 = (v12181 + v12173)
  t131 = (v12311 - v12313)
  t132 = (v12333 >> 0x25)
  t133 = (v12313 + 0x10)
  t134 = (v12342 & v12094)
  t135 = zext<?>(v12367)
  t136 = (v12368 << 0x25)
  t137 = (v12376 | v12352)
  t138 = (v12390 - v12383)
  t139 = (v11652 + v12744)
  t140 = (v11652 >> 0x25)
  t141 = (v12746 & v12350)
  t142 = zext<?>(v12770)
  t143 = (v12771 << 0x25)
  t144 = (v12779 | v12755)
  t145 = (v12812 - v12786)
  t146 = (v12804 + v12814)
  t147 = (v12866 & v12350)
  t148 = (0x100 + v12853)
  t149 = (v12875 & v12350)
  t150 = (v12853 >> 0x25)
  t151 = zext<?>(v12899)
  t152 = (v12900 << 0x25)
  t153 = (v12908 | v12877)
  t154 = (v12964 - v12915)
  t155 = (v13319 ^ v13315)
  t156 = (v13321 * v13315)
  t157 = (v13332 >> 0x3c)
  t158 = (v13341 >> 0x20)
  t159 = (v13343 >> (zext<64>(extract<7:0>(v13334)) & 0x3f))
  t160 = (v13350 ^ v13328)
  t161 = (v13361 * v13315)
  t162 = (v13374 ^ v13372)
  t163 = (v13376 * v13372)
  t164 = (v13387 >> 0x3c)
  t165 = (v13396 >> 0x20)
  t166 = (v13398 >> (zext<64>(extract<7:0>(v13389)) & 0x3f))
  t167 = (v13405 ^ v13383)
  t168 = (v13412 * v13372)
  t169 = (v13368 ^ v13419)
  t170 = (v13430 ^ v13423)
  t171 = (v13454 ^ v13452)
  t172 = (v13456 * v13452)
  t173 = (v13467 >> 0x3c)
  t174 = (v13476 >> 0x20)
  t175 = (v13478 >> (zext<64>(extract<7:0>(v13469)) & 0x3f))
  t176 = (v13485 ^ v13463)
  t177 = (v13492 * v13452)
  t178 = (v13499 ^ v13419)
  t179 = (v13510 ^ v13503)
  t180 = (v13581 | v13519)
  t181 = concat(extract<63:8>(v13583), ((v13588 == 1) ? 0x1 : 0x0))
  t182 = (v13594 ^ v13592)
  t183 = (v13596 * v13592)
  t184 = (v13607 >> 0x3c)
  t185 = (v13616 >> 0x20)
  t186 = (v13618 >> (zext<64>(extract<7:0>(v13609)) & 0x3f))
  t187 = (v13625 ^ v13603)
  t188 = (v13632 * v13592)
  t189 = (v13639 ^ v13419)
  t190 = (v13657 ^ v13650)
  t191 = concat(0x0, ((v13671 == 1) ? 0x1 : 0x0))
  t192 = (v13317 ^ v13688)
  t193 = (v13690 * v13688)
  t194 = (v13701 >> 0x3c)
  t195 = (v13710 >> 0x20)
  t196 = (v13712 >> (zext<64>(extract<7:0>(v13703)) & 0x3f))
  t197 = (v13719 ^ v13697)
  t198 = (v13726 * v13688)
  t199 = (v13733 ^ v13419)
  t200 = (v13773 + v13765)
  t201 = (v14207 ^ v14203)
  t202 = (v14209 * v14203)
  t203 = (v14220 >> 0x3c)
  t204 = (v14229 >> 0x20)
  t205 = (v14231 >> (zext<64>(extract<7:0>(v14222)) & 0x3f))
  t206 = (v14238 ^ v14216)
  t207 = (v14255 * v14203)
  t208 = (v14268 ^ v14266)
  t209 = (v14270 * v14266)
  t210 = (v14281 >> 0x3c)
  t211 = (v14290 >> 0x20)
  t212 = (v14292 >> (zext<64>(extract<7:0>(v14283)) & 0x3f))
  t213 = (v14299 ^ v14277)
  t214 = (v14306 * v14266)
  t215 = (v14262 ^ v14313)
  t216 = (v14324 ^ v14317)
  t217 = (v14335 ^ v14333)
  t218 = (v14337 * v14333)
  t219 = (v14348 >> 0x3c)
  t220 = (v14357 >> 0x20)
  t221 = (v14359 >> (zext<64>(extract<7:0>(v14350)) & 0x3f))
  t222 = (v14366 ^ v14344)
  t223 = (v14373 * v14333)
  t224 = (v14380 ^ v14313)
  t225 = (v14393 ^ v14391)
  t226 = (v14395 * v14391)
  t227 = (v14406 >> 0x3c)
  t228 = (v14415 >> 0x20)
  t229 = (v14417 >> (zext<64>(extract<7:0>(v14408)) & 0x3f))
  t230 = (v14431 ^ v14384)
  t231 = (v14433 | v14326)
  t232 = (v14424 ^ v14402)
  t233 = (v14447 * v14391)
  t234 = (v14454 ^ v14313)
  t235 = (v14465 ^ v14458)
  t236 = concat(extract<63:8>(v14326), 0x0)
  t237 = (v14467 | v14440)
  t238 = concat(0x0, ((v14576 == 1) ? 0x1 : 0x0))
  t239 = (v14582 ^ v14580)
  t240 = (v14584 * v14580)
  t241 = (v14595 >> 0x3c)
  t242 = (v14591 >> 0x20)
  t243 = (v14606 >> (zext<64>(extract<7:0>(v14599)) & 0x3f))
  t244 = (v14613 ^ v14597)
  t245 = (v14620 * v14580)
  t246 = (v14627 ^ v14313)
  t247 = (v14670 + v14662)
  t248 = (v14740 - v14742)
  t249 = (v14758 * v14742)
  t250 = -(v14742)
  t251 = (v14796 + v11708)
  t252 = (v14942 | v13432)
  t253 = (v14944 | v13512)
  t254 = concat(extract<63:8>(v14884), ((v14985 == 0) ? 0x1 : 0x0))
  t255 = concat(extract<63:8>(v14884), (((v14985 == 0) ? 0x1 : 0x0) | 0x1))
  t256 = concat(extract<63:8>(v14884), ((((v14985 == 0) ? 0x1 : 0x0) | 0x1) & 0x9b))
  t257 = zext<?>(v15028)
  t258 = (v15040 * v15033)
  t259 = (v15033 * v15046)
  t260 = extract<127:64>((zext<?>(v15033) * 0xdc77553f25baf2e0))
  t261 = (v15049 + v15042)
  t262 = (v15048 + v15061)
  t263 = ((v15071 + v15053) + zext<?>(v15065))
  t264 = (v15155 & 0xffffffffffffff00)
  t265 = (v15164 | v15157)
  t266 = (v15175 * v15166)
  t267 = (v15177 - v15181)
  t268 = (v15289 * v15282)
  t269 = (v15295 + v15291)
  t270 = (v15297 * v11654)
  t271 = (v15689 - v15682)
  t272 = (v15699 + v15691)
  t273 = (v15740 + v15734)
  t274 = (v16030 + v13737)
  t275 = extract<63:56>(v2048)
  t276 = extract<55:48>(v2048)
  t277 = extract<47:40>(v2048)
  t278 = extract<39:32>(v2048)
  t279 = extract<31:24>(v2048)
  t280 = extract<23:16>(v2048)
  t281 = extract<15:8>(v2048)
  t282 = extract<63:56>(v2050)
  t283 = extract<55:48>(v2050)
  t284 = extract<47:40>(v2050)
  t285 = extract<39:32>(v2050)
  t286 = extract<31:24>(v2050)
  t287 = extract<23:16>(v2050)
  t288 = extract<15:8>(v2050)
  t289 = extract<63:56>(v2054)
  t290 = extract<55:48>(v2054)
  t291 = extract<47:40>(v2054)
  t292 = extract<39:32>(v2054)
  t293 = extract<31:24>(v2054)
  t294 = extract<23:16>(v2054)
  t295 = extract<15:8>(v2054)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2056)
  t304 = extract<55:48>(v2056)
  t305 = extract<47:40>(v2056)
  t306 = extract<39:32>(v2056)
  t307 = extract<31:24>(v2056)
  t308 = extract<23:16>(v2056)
  t309 = extract<15:8>(v2056)
  t310 = extract<63:56>(v2051)
  t311 = extract<55:48>(v2051)
  t312 = extract<47:40>(v2051)
  t313 = extract<39:32>(v2051)
  t314 = extract<31:24>(v2051)
  t315 = extract<23:16>(v2051)
  t316 = extract<15:8>(v2051)
  t317 = extract<63:56>(v2053)
  t318 = extract<55:48>(v2053)
  t319 = extract<47:40>(v2053)
  t320 = extract<39:32>(v2053)
  t321 = extract<31:24>(v2053)
  t322 = extract<23:16>(v2053)
  t323 = extract<15:8>(v2053)
  t324 = extract<63:56>(v2055)
  t325 = extract<55:48>(v2055)
  t326 = extract<47:40>(v2055)
  t327 = extract<39:32>(v2055)
  t328 = extract<31:24>(v2055)
  t329 = extract<23:16>(v2055)
  t330 = extract<15:8>(v2055)
  t331 = extract<63:56>(v2057)
  t332 = extract<55:48>(v2057)
  t333 = extract<47:40>(v2057)
  t334 = extract<39:32>(v2057)
  t335 = extract<31:24>(v2057)
  t336 = extract<23:16>(v2057)
  t337 = extract<15:8>(v2057)
  t338 = extract<63:56>(v2403)
  t339 = extract<55:48>(v2403)
  t340 = extract<47:40>(v2403)
  t341 = extract<39:32>(v2403)
  t342 = extract<31:24>(v2403)
  t343 = extract<23:16>(v2403)
  t344 = extract<15:8>(v2403)
  t345 = extract<63:56>(v2059)
  t346 = extract<55:48>(v2059)
  t347 = extract<47:40>(v2059)
  t348 = extract<39:32>(v2059)
  t349 = extract<31:24>(v2059)
  t350 = extract<23:16>(v2059)
  t351 = extract<15:8>(v2059)
  t352 = extract<63:56>(v2049)
  t353 = extract<55:48>(v2049)
  t354 = extract<47:40>(v2049)
  t355 = extract<39:32>(v2049)
  t356 = extract<31:24>(v2049)
  t357 = extract<23:16>(v2049)
  t358 = extract<15:8>(v2049)
  t359 = extract<63:56>(v2818)
  t360 = extract<55:48>(v2818)
  t361 = extract<47:40>(v2818)
  t362 = extract<39:32>(v2818)
  t363 = extract<31:24>(v2818)
  t364 = extract<23:16>(v2818)
  t365 = extract<15:8>(v2818)
  t366 = extract<63:56>(v2983)
  t367 = extract<55:48>(v2983)
  t368 = extract<47:40>(v2983)
  t369 = extract<39:32>(v2983)
  t370 = extract<31:24>(v2983)
  t371 = extract<23:16>(v2983)
  t372 = extract<15:8>(v2983)
  t373 = extract<63:56>(v3039)
  t374 = extract<55:48>(v3039)
  t375 = extract<47:40>(v3039)
  t376 = extract<39:32>(v3039)
  t377 = extract<31:24>(v3039)
  t378 = extract<23:16>(v3039)
  t379 = extract<15:8>(v3039)
  t380 = extract<63:56>(v3052)
  t381 = extract<55:48>(v3052)
  t382 = extract<47:40>(v3052)
  t383 = extract<39:32>(v3052)
  t384 = extract<31:24>(v3052)
  t385 = extract<23:16>(v3052)
  t386 = extract<15:8>(v3052)
  t387 = extract<63:56>(v3091)
  t388 = extract<55:48>(v3091)
  t389 = extract<47:40>(v3091)
  t390 = extract<39:32>(v3091)
  t391 = extract<31:24>(v3091)
  t392 = extract<23:16>(v3091)
  t393 = extract<15:8>(v3091)
  t394 = (v3695 - 0x10)
  t395 = (extract<31:0>(v3678) + zext<?>(v3704))
  t396 = (v4098 - v4087)
  t397 = ((extract<31:0>(v4091) + 0x1cc85a1) + zext<?>(v4107))
  t398 = extract<63:56>(v4177)
  t399 = extract<55:48>(v4177)
  t400 = extract<47:40>(v4177)
  t401 = extract<39:32>(v4177)
  t402 = extract<31:24>(v4177)
  t403 = extract<23:16>(v4177)
  t404 = extract<15:8>(v4177)
  t405 = extract<63:56>(v6226)
  t406 = extract<55:48>(v6226)
  t407 = extract<47:40>(v6226)
  t408 = extract<39:32>(v6226)
  t409 = extract<31:24>(v6226)
  t410 = extract<23:16>(v6226)
  t411 = extract<15:8>(v6226)
  t412 = extract<63:56>(v6695)
  t413 = extract<55:48>(v6695)
  t414 = extract<47:40>(v6695)
  t415 = extract<39:32>(v6695)
  t416 = extract<31:24>(v6695)
  t417 = extract<23:16>(v6695)
  t418 = extract<15:8>(v6695)
  t419 = extract<63:56>(v7088)
  t420 = extract<55:48>(v7088)
  t421 = extract<47:40>(v7088)
  t422 = extract<39:32>(v7088)
  t423 = extract<31:24>(v7088)
  t424 = extract<23:16>(v7088)
  t425 = extract<15:8>(v7088)
  t426 = extract<63:56>(v7612)
  t427 = extract<55:48>(v7612)
  t428 = extract<47:40>(v7612)
  t429 = extract<39:32>(v7612)
  t430 = extract<31:24>(v7612)
  t431 = extract<23:16>(v7612)
  t432 = extract<15:8>(v7612)
  t433 = extract<63:56>(v8468)
  t434 = extract<55:48>(v8468)
  t435 = extract<47:40>(v8468)
  t436 = extract<39:32>(v8468)
  t437 = extract<31:24>(v8468)
  t438 = extract<23:16>(v8468)
  t439 = extract<15:8>(v8468)
  t440 = extract<63:56>(v8682)
  t441 = extract<55:48>(v8682)
  t442 = extract<47:40>(v8682)
  t443 = extract<39:32>(v8682)
  t444 = extract<31:24>(v8682)
  t445 = extract<23:16>(v8682)
  t446 = extract<15:8>(v8682)
  t447 = extract<63:56>(v8734)
  t448 = extract<55:48>(v8734)
  t449 = extract<47:40>(v8734)
  t450 = extract<39:32>(v8734)
  t451 = extract<31:24>(v8734)
  t452 = extract<23:16>(v8734)
  t453 = extract<15:8>(v8734)
  t454 = extract<63:56>(v8747)
  t455 = extract<55:48>(v8747)
  t456 = extract<47:40>(v8747)
  t457 = extract<39:32>(v8747)
  t458 = extract<31:24>(v8747)
  t459 = extract<23:16>(v8747)
  t460 = extract<15:8>(v8747)
  t461 = extract<63:56>(v8760)
  t462 = extract<55:48>(v8760)
  t463 = extract<47:40>(v8760)
  t464 = extract<39:32>(v8760)
  t465 = extract<31:24>(v8760)
  t466 = extract<23:16>(v8760)
  t467 = extract<15:8>(v8760)
  t468 = extract<63:56>(v8773)
  t469 = extract<55:48>(v8773)
  t470 = extract<47:40>(v8773)
  t471 = extract<39:32>(v8773)
  t472 = extract<31:24>(v8773)
  t473 = extract<23:16>(v8773)
  t474 = extract<15:8>(v8773)
  t475 = extract<63:56>(v8786)
  t476 = extract<55:48>(v8786)
  t477 = extract<47:40>(v8786)
  t478 = extract<39:32>(v8786)
  t479 = extract<31:24>(v8786)
  t480 = extract<23:16>(v8786)
  t481 = extract<15:8>(v8786)
  t482 = extract<63:56>(v8799)
  t483 = extract<55:48>(v8799)
  t484 = extract<47:40>(v8799)
  t485 = extract<39:32>(v8799)
  t486 = extract<31:24>(v8799)
  t487 = extract<23:16>(v8799)
  t488 = extract<15:8>(v8799)
  t489 = extract<63:56>(v8838)
  t490 = extract<55:48>(v8838)
  t491 = extract<47:40>(v8838)
  t492 = extract<39:32>(v8838)
  t493 = extract<31:24>(v8838)
  t494 = extract<23:16>(v8838)
  t495 = extract<15:8>(v8838)
  t496 = extract<63:56>(v9598)
  t497 = extract<55:48>(v9598)
  t498 = extract<47:40>(v9598)
  t499 = extract<39:32>(v9598)
  t500 = extract<31:24>(v9598)
  t501 = extract<23:16>(v9598)
  t502 = extract<15:8>(v9598)
  t503 = extract<63:56>(v9790)
  t504 = extract<55:48>(v9790)
  t505 = extract<47:40>(v9790)
  t506 = extract<39:32>(v9790)
  t507 = extract<31:24>(v9790)
  t508 = extract<23:16>(v9790)
  t509 = extract<15:8>(v9790)
  t510 = extract<63:56>(v9823)
  t511 = extract<55:48>(v9823)
  t512 = extract<47:40>(v9823)
  t513 = extract<39:32>(v9823)
  t514 = extract<31:24>(v9823)
  t515 = extract<23:16>(v9823)
  t516 = extract<15:8>(v9823)
  t517 = extract<63:56>(v9914)
  t518 = extract<55:48>(v9914)
  t519 = extract<47:40>(v9914)
  t520 = extract<39:32>(v9914)
  t521 = extract<31:24>(v9914)
  t522 = extract<23:16>(v9914)
  t523 = extract<15:8>(v9914)
  t524 = extract<63:56>(v9949)
  t525 = extract<55:48>(v9949)
  t526 = extract<47:40>(v9949)
  t527 = extract<39:32>(v9949)
  t528 = extract<31:24>(v9949)
  t529 = extract<23:16>(v9949)
  t530 = extract<15:8>(v9949)
  t531 = extract<63:56>(v10014)
  t532 = extract<55:48>(v10014)
  t533 = extract<47:40>(v10014)
  t534 = extract<39:32>(v10014)
  t535 = extract<31:24>(v10014)
  t536 = extract<23:16>(v10014)
  t537 = extract<15:8>(v10014)
  t538 = extract<63:56>(v10049)
  t539 = extract<55:48>(v10049)
  t540 = extract<47:40>(v10049)
  t541 = extract<39:32>(v10049)
  t542 = extract<31:24>(v10049)
  t543 = extract<23:16>(v10049)
  t544 = extract<15:8>(v10049)
  t545 = extract<63:56>(v10207)
  t546 = extract<55:48>(v10207)
  t547 = extract<47:40>(v10207)
  t548 = extract<39:32>(v10207)
  t549 = extract<31:24>(v10207)
  t550 = extract<23:16>(v10207)
  t551 = extract<15:8>(v10207)
  t552 = concat(v10292, v10293, v10294, v10295, v10296, v10297, v10298, v10299, v10216, v10217, v10218, v10219, v10220, v10221, v10222, v10223)
  t553 = concat(v10058, v10059, v10060, v10061, v10062, v10063, v10064, v10065, v10023, v10024, v10025, v10026, v10027, v10028, v10029, v10030)
  t554 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v9958, v9959, v9960, v9961, v9962, v9963, v9964, v9965)
  t555 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v6972, v6973, v6974, v6975, v6976, v6977, v6978, v6979)
  t556 = concat(v9923, v9924, v9925, v9926, v9927, v9928, v9929, v9930, v9888, v9889, v9890, v9891, v9892, v9893, v9894, v9895)
  t557 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t558 = concat(v9832, v9833, v9834, v9835, v9836, v9837, v9838, v9839, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t559 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v9799, v9800, v9801, v9802, v9803, v9804, v9805, v9806)
  t560 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t561 = concat(v9618, v9619, v9620, v9621, v9622, v9623, v9624, v9625, v9607, v9608, v9609, v9610, v9611, v9612, v9613, v9614)
  t562 = extract<63:56>(v10535)
  t563 = extract<55:48>(v10535)
  t564 = extract<47:40>(v10535)
  t565 = extract<39:32>(v10535)
  t566 = extract<31:24>(v10535)
  t567 = extract<23:16>(v10535)
  t568 = extract<15:8>(v10535)
  t569 = extract<63:56>(v11474)
  t570 = extract<55:48>(v11474)
  t571 = extract<47:40>(v11474)
  t572 = extract<39:32>(v11474)
  t573 = extract<31:24>(v11474)
  t574 = extract<23:16>(v11474)
  t575 = extract<15:8>(v11474)
  t576 = extract<63:56>(v11639)
  t577 = extract<55:48>(v11639)
  t578 = extract<47:40>(v11639)
  t579 = extract<39:32>(v11639)
  t580 = extract<31:24>(v11639)
  t581 = extract<23:16>(v11639)
  t582 = extract<15:8>(v11639)
  t583 = extract<63:56>(v11695)
  t584 = extract<55:48>(v11695)
  t585 = extract<47:40>(v11695)
  t586 = extract<39:32>(v11695)
  t587 = extract<31:24>(v11695)
  t588 = extract<23:16>(v11695)
  t589 = extract<15:8>(v11695)
  t590 = extract<63:56>(v11708)
  t591 = extract<55:48>(v11708)
  t592 = extract<47:40>(v11708)
  t593 = extract<39:32>(v11708)
  t594 = extract<31:24>(v11708)
  t595 = extract<23:16>(v11708)
  t596 = extract<15:8>(v11708)
  t597 = extract<63:56>(v11747)
  t598 = extract<55:48>(v11747)
  t599 = extract<47:40>(v11747)
  t600 = extract<39:32>(v11747)
  t601 = extract<31:24>(v11747)
  t602 = extract<23:16>(v11747)
  t603 = extract<15:8>(v11747)
  t604 = extract<63:56>(v11799)
  t605 = extract<55:48>(v11799)
  t606 = extract<47:40>(v11799)
  t607 = extract<39:32>(v11799)
  t608 = extract<31:24>(v11799)
  t609 = extract<23:16>(v11799)
  t610 = extract<15:8>(v11799)
  t611 = (v11836 - 0x40)
  t612 = (extract<31:0>(v11814) + zext<?>(v11845))
  t613 = (v12352 - 0x10)
  t614 = (extract<31:0>(v12335) + zext<?>(v12361))
  t615 = (v12755 - v12744)
  t616 = ((extract<31:0>(v12748) + 0x1cc85a1) + zext<?>(v12764))
  t617 = extract<63:56>(v12834)
  t618 = extract<55:48>(v12834)
  t619 = extract<47:40>(v12834)
  t620 = extract<39:32>(v12834)
  t621 = extract<31:24>(v12834)
  t622 = extract<23:16>(v12834)
  t623 = extract<15:8>(v12834)
  t624 = extract<63:56>(v12853)
  t625 = extract<55:48>(v12853)
  t626 = extract<47:40>(v12853)
  t627 = extract<39:32>(v12853)
  t628 = extract<31:24>(v12853)
  t629 = extract<23:16>(v12853)
  t630 = extract<15:8>(v12853)
  t631 = (v12877 - v12868)
  t632 = (extract<31:0>(v12884) + zext<?>(v12893))
  t633 = extract<63:56>(v13432)
  t634 = extract<55:48>(v13432)
  t635 = extract<47:40>(v13432)
  t636 = extract<39:32>(v13432)
  t637 = extract<31:24>(v13432)
  t638 = extract<23:16>(v13432)
  t639 = extract<15:8>(v13432)
  t640 = extract<63:56>(v13512)
  t641 = extract<55:48>(v13512)
  t642 = extract<47:40>(v13512)
  t643 = extract<39:32>(v13512)
  t644 = extract<31:24>(v13512)
  t645 = extract<23:16>(v13512)
  t646 = extract<15:8>(v13512)
  t647 = extract<63:56>(v13666)
  t648 = extract<55:48>(v13666)
  t649 = extract<47:40>(v13666)
  t650 = extract<39:32>(v13666)
  t651 = extract<31:24>(v13666)
  t652 = extract<23:16>(v13666)
  t653 = extract<15:8>(v13666)
  t654 = extract<63:56>(v13737)
  t655 = extract<55:48>(v13737)
  t656 = extract<47:40>(v13737)
  t657 = extract<39:32>(v13737)
  t658 = extract<31:24>(v13737)
  t659 = extract<23:16>(v13737)
  t660 = extract<15:8>(v13737)
  t661 = extract<63:56>(v14884)
  t662 = extract<55:48>(v14884)
  t663 = extract<47:40>(v14884)
  t664 = extract<39:32>(v14884)
  t665 = extract<31:24>(v14884)
  t666 = extract<23:16>(v14884)
  t667 = extract<15:8>(v14884)
  t668 = ((((v14985 == 0) ? 0x1 : 0x0) | 0x1) & 0x9b)
  t669 = zext<?>(v15027)
  t670 = extract<63:56>(v15305)
  t671 = extract<55:48>(v15305)
  t672 = extract<47:40>(v15305)
  t673 = extract<39:32>(v15305)
  t674 = extract<31:24>(v15305)
  t675 = extract<23:16>(v15305)
  t676 = extract<15:8>(v15305)
  t677 = extract<63:56>(v15748)
  t678 = extract<55:48>(v15748)
  t679 = extract<47:40>(v15748)
  t680 = extract<39:32>(v15748)
  t681 = extract<31:24>(v15748)
  t682 = extract<23:16>(v15748)
  t683 = extract<15:8>(v15748)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421483ee: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141784e8c: mov rbp, rsp
    rbp = v2783;

    // 0x141784e96: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141784ea1: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141784eb6: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x141784ec5: mov r9, r13
    r9 = v2846;

    // 0x141784ec8: sub r9, r14
    r9 = t1;

    // 0x141784ecb: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x141784f45: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141784f4e: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141784f56: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141784f62: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141784f6e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141784f7a: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x141784f82: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141784f91: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141784fbe: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141784feb: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141785002: mov r15, rax
    r15 = v3143;

    // 0x14178502d: add r12, r15
    r12 = v3210;

    // 0x141785030: imul r12, r8
    r12 = v3218;

    // 0x141785038: mov r15, r14
    r15 = v2844;

    // 0x14178503b: sub r15, r13
    r15 = t2;

    // 0x14178503e: sub r15, r12
    r15 = t3;

    // 0x141785045: add r15, r12
    r15 = v3226;

    // 0x141785074: mov r13, rdx
    r13 = v2981;

    // 0x14178509d: mov rax, rbx
    rax = v3037;

    // 0x1417850a0: sub rax, r13
    rax = t4;

    // 0x1417850a7: add rax, r13
    rax = v3377;

    // 0x1417850b2: mov rcx, rax
    rcx = v3417;

    // 0x1417850bf: mov rdx, r11
    rdx = v3178;

    // 0x1417850da: add r15, rax
    r15 = v3471;

    // 0x1417850ea: sub rbx, r11
    rbx = t5;

    // 0x1417850ed: add rbx, rax
    rbx = t6;

    // 0x1417850f0: imul r15, r8
    r15 = v3479;

    // 0x1417850f4: sub rbx, r15
    rbx = t7;

    // 0x141785101: add r12, rbx
    r12 = t8;

    // 0x141785108: add r12, r15
    r12 = v3512;

    // 0x141785125: mov r8, r10
    r8 = v2858;

    // 0x141785150: mov r13, rdi
    r13 = v2907;

    // 0x141785153: add rcx, rbx
    rcx = v3597;

    // 0x141785163: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3288;

    // 0x14178516f: mov rax, r11
    rax = v3469;

    // 0x141785172: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2983;

    // 0x141785176: sub rax, rcx
    rax = t9;

    // 0x141785179: mov r15, qword ptr [rbp - 0x18]
    r15 = v2951;

    // 0x14178518a: mov rax, rcx
    rax = v3656;

    // 0x14178518d: shr rax, 0x25
    rax = t10;

    // 0x141785191: add rcx, 0x10
    rcx = t11;

    // 0x141785195: mov r10, rdx
    r10 = v3437;

    // 0x141785198: and rcx, rdx
    rcx = t12;

    // 0x14178519f: adc eax, 0
    rax = t13;

    // 0x1417851a2: shl rax, 0x25
    rax = t14;

    // 0x1417851a6: or rax, rcx
    rax = t15;

    // 0x1417851a9: mov rcx, r11
    rcx = v3469;

    // 0x1417851ac: sub rcx, rax
    rcx = t16;

    // 0x1417851b3: mov rdx, r15
    rdx = v3666;

    // 0x1417851bb: mov rax, rbx
    rax = v3672;

    // 0x1417851c1: mov r15, rbx
    r15 = v3672;

    // 0x1417851cd: lea r12, [rbx + rcx]
    r12 = v3769;

    // 0x1417851e1: or rcx, r12
    rcx = v3773;

    // 0x1417851e4: mov r12, r11
    r12 = v3469;

    // 0x141785209: or r15, rbx
    r15 = v3853;

    // 0x14178520c: mov rax, r11
    rax = v3469;

    // 0x141785216: mov r12, rdx
    r12 = v3747;

    // 0x14178523c: add r15, rax
    r15 = v3966;

    // 0x141785250: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2998;

    // 0x14178525a: imul r15, qword ptr [rbp - 0x10]
    r15 = v3974;

    // 0x141785277: add rbx, r15
    rbx = v4020;

    // 0x141785296: lea rcx, [rsi + rax]
    rcx = t17;

    // 0x14178529a: shr rsi, 0x25
    rsi = t18;

    // 0x14178529e: and rcx, r10
    rcx = t19;

    // 0x1417852a4: adc esi, 0x1cc85a1
    rsi = t20;

    // 0x1417852aa: shl rsi, 0x25
    rsi = t21;

    // 0x1417852ae: or rsi, rcx
    rsi = t22;

    // 0x1417852cb: mov rax, qword ptr [rbp - 0x80]
    rax = v3011;

    // 0x1417852cf: sub rax, rsi
    rax = t23;

    // 0x1417852d2: add rcx, rax
    rcx = t24;

    // 0x1417852d9: add rcx, rsi
    rcx = v4129;

    // 0x1417852eb: mov rax, r13
    rax = v4196;

    // 0x14178530a: or r13, rcx
    r13 = v4220;

    // 0x141785317: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2981;

    // 0x14178531b: mov rdx, rsi
    rdx = v4266;

    // 0x141785325: mov rcx, rdx
    rcx = v4277;

    // 0x14178532c: mov r9, rdx
    r9 = v4277;

    // 0x141785336: mov r14, r11
    r14 = v3469;

    // 0x141785351: mov rdi, rsi
    rdi = v4266;

    // 0x14178535b: mov rcx, rdi
    rcx = v4342;

    // 0x141785362: mov rdx, rdi
    rdx = v4342;

    // 0x141785380: mov rdi, rsi
    rdi = v4266;

    // 0x14178538a: mov rcx, rdi
    rcx = v4400;

    // 0x141785391: mov r11, rdi
    r11 = v4400;

    // 0x1417853bc: mov rdi, rsi
    rdi = v4266;

    // 0x1417853c6: mov rcx, rdi
    rcx = v4468;

    // 0x1417853cd: mov r9, rdi
    r9 = v4468;

    // 0x1417853fb: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3564;

    // 0x14178542b: mov rcx, rsi
    rcx = v4584;

    // 0x141785432: mov rdi, rsi
    rdi = v4584;

    // 0x141785465: mov r10, qword ptr [rbp - 0x28]
    r10 = v3143;

    // 0x141785469: mov rsi, r10
    rsi = v4659;

    // 0x14178546c: xor rsi, rax
    rsi = v4657;

    // 0x141785473: mov rcx, rsi
    rcx = v4670;

    // 0x14178547a: mov r9, rsi
    r9 = v4670;

    // 0x141785499: mov rdi, r10
    rdi = v4659;

    // 0x14178549c: xor rdi, rax
    rdi = v4714;

    // 0x1417854a3: mov rcx, rdi
    rcx = v4725;

    // 0x1417854aa: mov rsi, rdi
    rsi = v4725;

    // 0x1417854cb: mov r11, rax
    r11 = v4774;

    // 0x1417854df: mov rdi, r10
    rdi = v4659;

    // 0x1417854e2: xor rdi, rax
    rdi = v4794;

    // 0x1417854e9: mov rcx, rdi
    rcx = v4805;

    // 0x1417854f0: mov r8, rdi
    r8 = v4805;

    // 0x141785511: mov rdi, rax
    rdi = v4854;

    // 0x141785525: mov r15, qword ptr [rbp - 0x10]
    r15 = v2926;

    // 0x14178553a: sub r9, rdx
    r9 = v4909;

    // 0x14178553d: imul r9, rcx
    r9 = v4911;

    // 0x141785541: mov rax, r11
    rax = v4781;

    // 0x141785554: mov r8, r10
    r8 = v4659;

    // 0x141785557: xor r8, rdi
    r8 = v4934;

    // 0x14178555e: mov rcx, r8
    rcx = v4945;

    // 0x141785565: mov r11, r8
    r11 = v4945;

    // 0x141785595: mov r8, rax
    r8 = v5026;

    // 0x1417855a2: xor r10, rax
    r10 = v5030;

    // 0x1417855a9: mov rcx, r10
    rcx = v5039;

    // 0x1417855b0: mov rdi, r10
    rdi = v5039;

    // 0x1417855cb: add r9, rdx
    r9 = v4919;

    // 0x1417855ce: mov rax, rdi
    rax = v5079;

    // 0x1417855f6: mov r12, qword ptr [rbp - 0x70]
    r12 = v3024;

    // 0x1417855fa: mov rdi, r12
    rdi = v5147;

    // 0x1417855fd: xor rdi, rax
    rdi = v5145;

    // 0x141785604: mov rcx, rdi
    rcx = v5158;

    // 0x14178560b: mov rdx, rdi
    rdx = v5158;

    // 0x141785619: add rsi, r9
    rsi = v5097;

    // 0x14178562d: mov rdi, r12
    rdi = v5147;

    // 0x141785630: xor rdi, rax
    rdi = v5210;

    // 0x141785637: mov rcx, rdi
    rcx = v5221;

    // 0x14178563e: mov r9, rdi
    r9 = v5221;

    // 0x141785651: mov r8, qword ptr [rbp - 0x60]
    r8 = v3609;

    // 0x14178568e: mov rdi, r12
    rdi = v5147;

    // 0x141785691: xor rdi, rdx
    rdi = v5320;

    // 0x141785698: mov rcx, rdi
    rcx = v5331;

    // 0x14178569f: mov r10, rdi
    r10 = v5331;

    // 0x1417856ce: mov rdi, r12
    rdi = v5147;

    // 0x1417856d1: mov r11, r12
    r11 = v5147;

    // 0x1417856d4: xor rdi, rdx
    rdi = v5392;

    // 0x1417856db: mov rcx, rdi
    rcx = v5405;

    // 0x1417856e2: mov r10, rdi
    r10 = v5405;

    // 0x141785711: xor r11, rdi
    r11 = v5464;

    // 0x141785718: mov rcx, r11
    rcx = v5473;

    // 0x14178571f: mov r10, r11
    r10 = v5473;

    // 0x141785726: shr r10, cl
    r10 = v5488;

    // 0x14178573d: sub r10, rax
    r10 = v5529;

    // 0x14178574a: mov r13, qword ptr [rbp - 0x20]
    r13 = v2983;

    // 0x14178574e: mov rbx, r13
    rbx = v5547;

    // 0x141785751: xor rbx, r9
    rbx = t25;

    // 0x141785754: imul rbx, r9
    rbx = t26;

    // 0x141785758: mov rcx, rbx
    rcx = v5558;

    // 0x14178575b: shr rcx, 0x3c
    rcx = t27;

    // 0x14178575f: mov r11, rbx
    r11 = v5558;

    // 0x141785762: shr r11, 0x20
    r11 = t28;

    // 0x141785766: shr r11, cl
    r11 = t29;

    // 0x141785776: xor r11, rbx
    r11 = t30;

    // 0x141785779: imul r11, r9
    r11 = t31;

    // 0x141785787: mov r10, r13
    r10 = v5547;

    // 0x14178578a: xor r10, r9
    r10 = t32;

    // 0x14178578d: imul r10, r9
    r10 = t33;

    // 0x141785791: mov rcx, r10
    rcx = v5619;

    // 0x141785794: shr rcx, 0x3c
    rcx = t34;

    // 0x141785798: mov rbx, r10
    rbx = v5619;

    // 0x14178579b: shr rbx, 0x20
    rbx = t35;

    // 0x14178579f: shr rbx, cl
    rbx = t36;

    // 0x1417857a2: xor rbx, r10
    rbx = t37;

    // 0x1417857a5: imul rbx, r9
    rbx = t38;

    // 0x1417857a9: xor r11, rbx
    r11 = t39;

    // 0x1417857b6: xor r9, r11
    r9 = t40;

    // 0x1417857c3: mov r14, r13
    r14 = v5547;

    // 0x1417857c6: xor r14, r11
    r14 = t41;

    // 0x1417857c9: imul r14, r11
    r14 = t42;

    // 0x1417857cd: mov rcx, r14
    rcx = v5686;

    // 0x1417857d0: shr rcx, 0x3c
    rcx = t43;

    // 0x1417857d4: mov r10, r14
    r10 = v5686;

    // 0x1417857d7: shr r10, 0x20
    r10 = t44;

    // 0x1417857db: shr r10, cl
    r10 = t45;

    // 0x1417857de: xor r10, r14
    r10 = t46;

    // 0x1417857e1: imul r10, r11
    r10 = t47;

    // 0x1417857e5: xor r10, rbx
    r10 = t48;

    // 0x1417857f2: mov r14, r13
    r14 = v5547;

    // 0x1417857f5: xor r14, r11
    r14 = t49;

    // 0x1417857f8: imul r14, r11
    r14 = t50;

    // 0x1417857fc: mov rcx, r14
    rcx = v5744;

    // 0x1417857ff: shr rcx, 0x3c
    rcx = t51;

    // 0x141785803: mov r15, r14
    r15 = v5744;

    // 0x141785806: shr r15, 0x20
    r15 = t52;

    // 0x14178580a: shr r15, cl
    r15 = t53;

    // 0x141785817: xor rcx, r10
    rcx = t54;

    // 0x14178581a: or rcx, r9
    rcx = t55;

    // 0x14178581d: xor r15, r14
    r15 = t56;

    // 0x141785820: imul r15, r11
    r15 = t57;

    // 0x141785824: xor r15, rbx
    r15 = t58;

    // 0x141785831: xor r11, r15
    r11 = t59;

    // 0x141785834: mov r9b, byte ptr [rbp - 1]
    r9 = t60;

    // 0x141785838: and r9b, byte ptr [rbp - 0x28]
    r9 = t60;

    // 0x14178583c: and r9b, r12b
    r9 = t60;

    // 0x14178584e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3564;

    // 0x141785855: mov r15, qword ptr [rbp - 0x38]
    r15 = v3288;

    // 0x141785860: add r9, rsi
    r9 = v5191;

    // 0x141785881: or r11, rcx
    r11 = t61;

    // 0x141785884: sete dl
    rdx = t62;

    // 0x141785891: mov r14, r13
    r14 = v5547;

    // 0x141785894: xor r14, r11
    r14 = t63;

    // 0x141785897: imul r14, r11
    r14 = t64;

    // 0x14178589b: mov rcx, r14
    rcx = v5933;

    // 0x14178589e: mov r13, r14
    r13 = v5933;

    // 0x1417858a1: shr rcx, 0x3c
    rcx = t65;

    // 0x1417858a5: shr r14, 0x20
    r14 = t66;

    // 0x1417858a9: shr r14, cl
    r14 = t67;

    // 0x1417858ac: xor r14, r13
    r14 = t68;

    // 0x1417858af: imul r14, r11
    r14 = t69;

    // 0x1417858b3: xor r14, rbx
    r14 = t70;

    // 0x1417858b6: sub r14, rsi
    r14 = t71;

    // 0x1417858b9: sub r14, rax
    r14 = v5980;

    // 0x1417858bc: sub r14, rdi
    r14 = v5988;

    // 0x1417858bf: sub r14, r10
    r14 = v5996;

    // 0x1417858cc: add rax, r14
    rax = t72;

    // 0x1417858d6: add r9, r10
    r9 = v6022;

    // 0x1417858e9: mov r10, r15
    r10 = v5860;

    // 0x1417858f0: add rcx, rax
    rcx = v6040;

    // 0x1417858f3: mov r14, rcx
    r14 = v6061;

    // 0x141785907: mov r9, qword ptr [rbp - 0x48]
    r9 = v2818;

    // 0x14178590b: sub rcx, r9
    rcx = t73;

    // 0x14178590e: mov r15, qword ptr [rbp - 0x68]
    r15 = v4891;

    // 0x141785912: imul rcx, r15
    rcx = v6086;

    // 0x141785920: imul rax, r9
    rax = t74;

    // 0x141785924: sub rax, rcx
    rax = t75;

    // 0x14178592c: lea rsi, [rcx + r9]
    rsi = t76;

    // 0x141785930: add rcx, rax
    rcx = v6096;

    // 0x141785933: neg rcx
    rcx = t77;

    // 0x141785936: mov rdi, rcx
    rdi = v6128;

    // 0x141785939: sub rdi, r9
    rdi = t78;

    // 0x14178593c: add rdi, qword ptr [rbp - 0xe8]
    rdi = t79;

    // 0x141785943: add rax, rsi
    rax = v6118;

    // 0x141785946: mov r11, qword ptr [rbp - 0x58]
    r11 = v5282;

    // 0x14178594e: sub rcx, rdi
    rcx = v6128;

    // 0x141785951: add rax, rdi
    rax = v6154;

    // 0x14178595b: mov rbx, rdx
    rbx = v6048;

    // 0x14178595e: or rbx, r8
    rbx = v5889;

    // 0x141785965: or rbx, qword ptr [rbp - 0x18]
    rbx = v5834;

    // 0x14178596d: add rax, rcx
    rax = v6176;

    // 0x14178597c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3609;

    // 0x141785988: mov r9, qword ptr [rbp - 0x40]
    r9 = v3564;

    // 0x141785991: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5008;

    // 0x1417859b4: mov r13, qword ptr [rbp - 0x50]
    r13 = v2673;

    // 0x1417859c0: setne al
    rax = t80;

    // 0x1417859c3: or al, dl
    rax = t80;

    // 0x1417859c5: and al, cl
    rax = t81;

    // 0x1417859eb: add rdx, rcx
    rdx = v6382;

    // 0x1417859f8: add rax, rcx
    rax = v6401;

    // 0x141785a05: adc rsi, rdx
    rsi = v6411;

    // 0x141785a08: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2968;

    // 0x141785a13: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2831;

    // 0x141785a25: add rdx, rdi
    rdx = v6429;

    // 0x141785a28: add rdx, rsi
    rdx = v6423;

    // 0x141785a2f: mov rcx, r13
    rcx = v6329;

    // 0x141785a39: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4196;

    // 0x141785a4a: or rax, rdx
    rax = v6504;

    // 0x141785a5b: imul rdx, rax
    rdx = v6515;

    // 0x141785a5f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3024;

    // 0x141785a63: sub rdx, rsi
    rdx = v6517;

    // 0x141785a66: imul rdx, r15
    rdx = v6523;

    // 0x141785a71: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5127;

    // 0x141785a79: add r14, rdx
    r14 = v6531;

    // 0x141785a7c: lea rax, [r14 + rsi]
    rax = v6553;

    // 0x141785a83: mov rdx, r14
    rdx = v6563;

    // 0x141785a86: sub rdx, rsi
    rdx = v6571;

    // 0x141785aa1: sub r14, rsi
    r14 = v6563;

    // 0x141785aa8: or rbx, r11
    rbx = v6162;

    // 0x141785aab: or r8, rbx
    r8 = v6615;

    // 0x141785ac6: add r11, rdx
    r11 = v6635;

    // 0x141785ace: add rax, rsi
    rax = v6561;

    // 0x141785ad1: add r14, rax
    r14 = v6649;

    // 0x141785ad4: mov rax, qword ptr [rbp - 0x110]
    rax = v3039;

    // 0x141785adb: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3130;

    // 0x141785ae2: sub rax, rdx
    rax = t82;

    // 0x141785ae5: or rbx, r15
    rbx = v6094;

    // 0x141785ae8: or rbx, rdi
    rbx = v6677;

    // 0x141785aeb: imul rbx, rax
    rbx = v6669;

    // 0x141785aef: add rbx, rdx
    rbx = t83;

    // 0x141785b01: mov rsi, rax
    rsi = v6703;

    // 0x141785b15: mov r8, rax
    r8 = v6715;

    // 0x141785b18: add rdx, rsi
    rdx = v6709;

    // 0x141785b29: add rdi, rdx
    rdi = v6722;

    // 0x141785b35: mov rax, qword ptr [rbp - 0x118]
    rax = v3078;

    // 0x141785b3c: sub r8, rax
    r8 = v6720;

    // 0x141785b3f: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3065;

    // 0x141785b46: sbb rdi, rsi
    rdi = v6738;

    // 0x141785b49: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6433;

    // 0x141785b59: mov r10, r8
    r10 = v6792;

    // 0x141785b5c: add r10, rax
    r10 = v6755;

    // 0x141785b5f: mov r9, rdi
    r9 = v6788;

    // 0x141785b6f: mov rcx, rax
    rcx = v6755;

    // 0x141785b79: add rdx, r12
    rdx = v6825;

    // 0x141785b80: add rsi, rdx
    rsi = v6829;

    // 0x141785b86: mov rdx, r8
    rdx = v6792;

    // 0x141785b91: sbb rcx, rdi
    rcx = v6866;

    // 0x141785b94: sub rax, r8
    rax = v6820;

    // 0x141785b97: sbb rsi, rdi
    rsi = v6841;

    // 0x141785b9a: mov rdi, rsi
    rdi = v6884;

    // 0x141785b9d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5127;

    // 0x141785ba9: add r10, rax
    r10 = v6900;

    // 0x141785baf: mov r8, qword ptr [rbp - 0x50]
    r8 = v2673;

    // 0x141785bba: sub rdx, rax
    rdx = v6858;

    // 0x141785bbd: sbb rcx, rdi
    rcx = v6868;

    // 0x141785bc7: mov rax, rdx
    rax = v6933;

    // 0x141785bca: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6293;

    // 0x141785bd1: mov r14, rax
    r14 = v6964;

    // 0x141785bdf: or rcx, rdx
    rcx = v6965;

    // 0x141785be2: add r14, r10
    r14 = v6904;

    // 0x141785bfd: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3091;

    // 0x141785c04: sub rdx, rax
    rdx = t84;

    // 0x141785c11: add rcx, rdx
    rcx = t85;

    // 0x141785c14: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2877;

    // 0x141785c1b: or rdx, r13
    rdx = v7049;

    // 0x141785c1e: mov r13, qword ptr [rbp - 0x18]
    r13 = v5834;

    // 0x141785c22: or rdx, r13
    rdx = v7051;

    // 0x141785c25: or rdx, qword ptr [rbp - 0x48]
    rdx = v7060;

    // 0x141785c29: imul rdx, rcx
    rdx = v7041;

    // 0x141785c3a: add r8, rdx
    r8 = t86;

    // 0x141785c42: mov rsi, rax
    rsi = v7096;

    // 0x141785c52: mov rdi, rax
    rdi = v7102;

    // 0x141785c63: add rdx, rsi
    rdx = v7111;

    // 0x141785c74: add r11, rdx
    r11 = v7115;

    // 0x141785c77: mov rax, qword ptr [rbp - 0x138]
    rax = v3117;

    // 0x141785c7e: sub rdi, rax
    rdi = v7107;

    // 0x141785c81: mov r15, qword ptr [rbp - 0x140]
    r15 = v3104;

    // 0x141785c88: sbb r11, r15
    r11 = v7131;

    // 0x141785c8b: mov r10, qword ptr [rbp - 0x68]
    r10 = v4891;

    // 0x141785c97: mov rsi, rdi
    rsi = v7165;

    // 0x141785c9a: add rsi, rax
    rsi = v7139;

    // 0x141785c9d: mov r9, r11
    r9 = v7161;

    // 0x141785cb4: add rdx, rcx
    rdx = v7189;

    // 0x141785cbb: add r15, rdx
    r15 = v7200;

    // 0x141785cbe: mov rcx, rdi
    rcx = v7165;

    // 0x141785cc4: sbb r12, r11
    r12 = v6849;

    // 0x141785cc7: sub rax, rdi
    rax = v7195;

    // 0x141785cca: sbb r15, r11
    r15 = v7212;

    // 0x141785ccd: mov r11, qword ptr [rbp - 0x10]
    r11 = v5127;

    // 0x141785cd9: add rsi, rax
    rsi = v7260;

    // 0x141785cdf: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2673;

    // 0x141785cea: sub rcx, rax
    rcx = v7222;

    // 0x141785ced: sbb r12, r15
    r12 = v7230;

    // 0x141785cf7: mov rax, qword ptr [rbp - 0x20]
    rax = v6293;

    // 0x141785d03: add rcx, rsi
    rcx = v7264;

    // 0x141785d17: mov r12, rdx
    r12 = v7280;

    // 0x141785d39: sub rcx, rax
    rcx = v7384;

    // 0x141785d3c: add rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x141785d50: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5889;

    // 0x141785d5b: add rdx, rcx
    rdx = v7404;

    // 0x141785d66: or r11, r10
    r11 = v7159;

    // 0x141785d73: imul rax, r11
    rax = v7444;

    // 0x141785d88: imul rdi, r11
    rdi = v7452;

    // 0x141785d9e: sub rdi, rcx
    rdi = v7460;

    // 0x141785db2: sub rdi, rdx
    rdi = v7478;

    // 0x141785dc6: sub rdi, rsi
    rdi = v7500;

    // 0x141785dc9: mov r8, rdi
    r8 = v7522;

    // 0x141785de5: add rax, rcx
    rax = v7546;

    // 0x141785de8: add rax, rdx
    rax = v7554;

    // 0x141785deb: add rax, rsi
    rax = v7562;

    // 0x141785dee: add rax, rdi
    rax = v7570;

    // 0x141785e0c: pop rbp
    rbp = v2057;

    // 0x140076066: mov rbp, rsp
    rbp = v7617;

    // 0x140076070: mov r8, qword ptr [r12 + 0xa8]
    r8 = v6645;

    // 0x140076078: mov rsi, qword ptr [r12 + 0x198]
    rsi = v7418;

    // 0x14007609f: mov r10, rdx
    r10 = v7669;

    // 0x1400760a2: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1400760bb: mov rcx, r8
    rcx = v7639;

    // 0x1400760e9: imul rcx, r10
    rcx = v7732;

    // 0x1400760ed: mov r11, r10
    r11 = v7671;

    // 0x1400760f7: mov r10, r8
    r10 = v7639;

    // 0x140076135: imul rdx, r11
    rdx = v7833;

    // 0x140076157: mov rcx, rsi
    rcx = v7641;

    // 0x1400761f4: mov rdi, rsi
    rdi = v8004;

    // 0x140076211: mov r11, rsi
    r11 = v8025;

    // 0x14007622e: mov r13, rsi
    r13 = v8046;

    // 0x14007624b: mov rsi, rcx
    rsi = v8067;

    // 0x14007627d: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v6657;

    // 0x14007628f: mov rdx, rdi
    rdx = v8179;

    // 0x140076299: mov rcx, rdx
    rcx = v8192;

    // 0x1400762a0: mov r10, rdx
    r10 = v8192;

    // 0x1400762c9: mov r11, rdi
    r11 = v8179;

    // 0x1400762d3: mov rcx, r11
    rcx = v8281;

    // 0x1400762da: mov rdx, r11
    rdx = v8281;

    // 0x1400762ee: mov rbx, rdi
    rbx = v8179;

    // 0x1400762f8: mov rcx, rbx
    rcx = v8321;

    // 0x1400762ff: mov r13, rbx
    r13 = v8321;

    // 0x140076331: mov r9, rdi
    r9 = v8179;

    // 0x140076342: mov rcx, r9
    rcx = v8410;

    // 0x140076349: mov rbx, r9
    rbx = v8410;

    // 0x14007636a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7898;

    // 0x14007636e: xor rcx, qword ptr [r12 + 0x100]
    rcx = t87;

    // 0x14007637a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7671;

    // 0x14007637e: imul r14, rcx
    r14 = v8098;

    // 0x140076382: imul r15, rcx
    r15 = v8106;

    // 0x140076386: imul r8, rcx
    r8 = v8114;

    // 0x14007638a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8122;

    // 0x14007638e: imul rsi, rcx
    rsi = v8500;

    // 0x140076396: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8141;

    // 0x14007639a: imul rsi, rcx
    rsi = v8517;

    // 0x1400763a2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8160;

    // 0x1400763a6: imul rsi, rcx
    rsi = v8534;

    // 0x1400763ae: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8221;

    // 0x1400763b2: imul rsi, rcx
    rsi = v8551;

    // 0x1400763ba: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8240;

    // 0x1400763be: imul rsi, rcx
    rsi = v8568;

    // 0x1400763f1: mov rax, rdi
    rax = v8179;

    // 0x1400763fb: mov rcx, rax
    rcx = v8640;

    // 0x140076402: mov rbx, rax
    rbx = v8640;

    // 0x140076409: shr rbx, cl
    rbx = v8655;

    // 0x14007640c: mov rcx, qword ptr [r12]
    rcx = v6069;

    // 0x140076414: mov rcx, qword ptr [r12 + 8]
    rcx = v6226;

    // 0x14007641d: mov rcx, qword ptr [r12 + 0x10]
    rcx = v6775;

    // 0x140076429: mov rcx, qword ptr [r12 + 0x18]
    rcx = v6457;

    // 0x140076441: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14007644d: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14007645c: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14007646b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14007647a: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140076489: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140076498: mov rcx, qword ptr [r12 + 0x160]
    rcx = v6993;

    // 0x1400764a7: mov rcx, qword ptr [r12 + 0x168]
    rcx = v7001;

    // 0x1400764b6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7088;

    // 0x1400764c5: mov rcx, qword ptr [r12 + 0x178]
    rcx = v7330;

    // 0x1400764d4: mov rcx, qword ptr [r12 + 0x180]
    rcx = v7338;

    // 0x1400764ed: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7778;

    // 0x1400764f1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7855;

    // 0x140076533: mov rdi, rcx
    rdi = v8959;

    // 0x140076540: mov rdx, r14
    rdx = v8957;

    // 0x140076543: xor rdx, rax
    rdx = v8963;

    // 0x14007654a: mov rcx, rdx
    rcx = v8974;

    // 0x140076551: mov rsi, rdx
    rsi = v8974;

    // 0x14007655e: mov r8, rdi
    r8 = v9003;

    // 0x140076576: mov rdi, r14
    rdi = v8957;

    // 0x140076579: xor rdi, rdx
    rdi = v9034;

    // 0x140076580: mov rcx, rdi
    rcx = v9045;

    // 0x140076587: mov rax, rdi
    rax = v9045;

    // 0x1400765a0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7641;

    // 0x1400765a4: mov r9, qword ptr [rbp - 0x40]
    r9 = v7671;

    // 0x1400765b9: sub rdx, r13
    rdx = v9122;

    // 0x1400765bc: imul rdx, rcx
    rdx = v9124;

    // 0x1400765e0: mov rdi, r14
    rdi = v8957;

    // 0x1400765e3: xor rdi, rsi
    rdi = v9159;

    // 0x1400765ea: mov rcx, rdi
    rcx = v9170;

    // 0x1400765f1: mov r8, rdi
    r8 = v9170;

    // 0x140076623: mov rdi, r14
    rdi = v8957;

    // 0x14007662a: xor rdi, rsi
    rdi = v9236;

    // 0x140076631: mov rcx, rdi
    rcx = v9258;

    // 0x140076638: mov r8, rdi
    r8 = v9258;

    // 0x140076661: mov rcx, r11
    rcx = v8929;

    // 0x140076664: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8502;

    // 0x14007666c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8519;

    // 0x140076674: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8536;

    // 0x140076680: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8553;

    // 0x140076696: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8570;

    // 0x14007669a: add r9, qword ptr [rdi + rcx]
    r9 = v9367;

    // 0x1400766ac: xor r14, rdi
    r14 = v9390;

    // 0x1400766b3: mov rcx, r14
    rcx = v9399;

    // 0x1400766ba: mov r9, r14
    r9 = v9399;

    // 0x1400766ce: add rdx, qword ptr [rbp - 0x68]
    rdx = v9132;

    // 0x1400766d2: mov rax, r9
    rax = v9439;

    // 0x1400766ff: mov r13, rdx
    r13 = v9494;

    // 0x140076706: add rax, rcx
    rax = v9484;

    // 0x140076709: mov rdx, rax
    rdx = v9518;

    // 0x14007671a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8682;

    // 0x14007671e: imul rax, rcx
    rax = t88;

    // 0x140076722: mov r14, qword ptr [rbp - 0x50]
    r14 = v8468;

    // 0x140076726: sub rcx, r14
    rcx = t89;

    // 0x14007672e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v9104;

    // 0x140076732: or r13, rbx
    r13 = v9561;

    // 0x140076735: sub rax, r14
    rax = t90;

    // 0x140076738: sub rax, rcx
    rax = v9570;

    // 0x14007673b: add rcx, r14
    rcx = v9547;

    // 0x14007673e: imul rax, r13
    rax = v9578;

    // 0x140076742: add rax, rcx
    rax = t91;

    // 0x140076760: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8695;

    // 0x140076767: mov rax, rdi
    rax = v9658;

    // 0x140076789: mov rbx, qword ptr [rbp - 0x90]
    rbx = v8708;

    // 0x140076798: add rsi, rdx
    rsi = v9675;

    // 0x14007679b: add rsi, rcx
    rsi = v9668;

    // 0x14007679e: add rax, rdi
    rax = v9658;

    // 0x1400767ae: mov rax, qword ptr [rbp - 0x98]
    rax = v8721;

    // 0x1400767b8: imul r8, r13
    r8 = v9745;

    // 0x1400767c4: mov rax, qword ptr [rbp - 0xa0]
    rax = v8734;

    // 0x1400767cb: sub r10, rax
    r10 = t92;

    // 0x1400767ce: imul r10, r13
    r10 = v9778;

    // 0x1400767d2: add r10, rax
    r10 = t93;

    // 0x1400767da: mov rax, qword ptr [rbp - 0xa8]
    rax = v8747;

    // 0x1400767e1: sub r11, rax
    r11 = t94;

    // 0x1400767e4: imul r11, r13
    r11 = v9811;

    // 0x1400767e8: add r11, rax
    r11 = t95;

    // 0x1400767f3: mov rax, qword ptr [rbp - 0x118]
    rax = v7690;

    // 0x1400767fa: imul rax, r13
    rax = v9842;

    // 0x140076817: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8179;

    // 0x140076822: imul rax, r13
    rax = v9871;

    // 0x140076831: mov rax, qword ptr [rbp - 0xb8]
    rax = v8760;

    // 0x140076838: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9348;

    // 0x14007683c: sub rcx, rax
    rcx = t96;

    // 0x14007683f: imul rcx, r13
    rcx = v9902;

    // 0x140076843: add rcx, rax
    rcx = t97;

    // 0x14007684e: mov rax, qword ptr [rbp - 0xc0]
    rax = v8773;

    // 0x140076855: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8944;

    // 0x14007685c: sub rcx, rax
    rcx = t98;

    // 0x14007685f: imul rcx, r13
    rcx = v9937;

    // 0x140076863: add rcx, rax
    rcx = t99;

    // 0x14007686e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8786;

    // 0x140076875: sub rcx, r14
    rcx = t100;

    // 0x140076878: mov r11, qword ptr [rbp - 0x30]
    r11 = v9003;

    // 0x140076880: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8931;

    // 0x140076884: sub rdx, r14
    rdx = t101;

    // 0x140076887: sub rdx, rcx
    rdx = v9986;

    // 0x14007688a: imul rdx, r13
    rdx = v9994;

    // 0x14007688e: add rdx, rcx
    rdx = v10002;

    // 0x140076891: add rdx, r14
    rdx = t102;

    // 0x14007689c: mov rax, qword ptr [rbp - 0xd8]
    rax = v8799;

    // 0x1400768a3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8957;

    // 0x1400768a7: sub rcx, rax
    rcx = t103;

    // 0x1400768aa: imul rcx, r13
    rcx = v10037;

    // 0x1400768ae: add rcx, rax
    rcx = t104;

    // 0x1400768b9: mov r8, qword ptr [rbp - 0xe0]
    r8 = v8812;

    // 0x1400768c0: mov rax, r8
    rax = v10068;

    // 0x1400768e2: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v8825;

    // 0x1400768f1: add rsi, rdx
    rsi = v10085;

    // 0x1400768f4: add rsi, rcx
    rsi = v10078;

    // 0x1400768f7: add rax, r8
    rax = v10068;

    // 0x140076917: mov r8, qword ptr [rbp - 0x60]
    r8 = v7641;

    // 0x14007691e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8838;

    // 0x140076925: sub rdx, rax
    rdx = t105;

    // 0x140076932: add rcx, rdx
    rcx = t106;

    // 0x140076935: mov rdx, r13
    rdx = v9563;

    // 0x140076938: or rdx, r11
    rdx = v10184;

    // 0x14007693b: imul rdx, rcx
    rdx = v10176;

    // 0x14007694c: add rcx, rdx
    rcx = t107;

    // 0x140076957: mov r10, qword ptr [rbp - 0xf8]
    r10 = v8851;

    // 0x14007695e: mov rcx, r10
    rcx = v10226;

    // 0x14007696f: mov rax, rcx
    rax = v10230;

    // 0x140076983: mov rcx, qword ptr [rbp - 0x100]
    rcx = v8864;

    // 0x140076992: add rsi, rdx
    rsi = v10239;

    // 0x140076995: add rsi, rdi
    rsi = v10245;

    // 0x140076998: add rax, r10
    rax = v10226;

    // 0x1400769ae: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9371;

    // 0x1400769b2: imul rcx, r13
    rcx = v10313;

    // 0x1400769d8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v8585;

    // 0x1400769df: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8669;

    // 0x1400769e9: mov rdx, rcx
    rdx = v10353;

    // 0x140076a06: imul rcx, r13
    rcx = v10373;

    // 0x140076a27: mov rsi, qword ptr [rbp - 0x120]
    rsi = v7673;

    // 0x140076a3e: add rcx, rax
    rcx = v10440;

    // 0x140076a6f: add rdx, rcx
    rdx = v10479;

    // 0x140076a72: imul rdx, r13
    rdx = v10481;

    // 0x140076a76: add rax, rsi
    rax = v10428;

    // 0x140076a94: pop rbp
    rbp = v7612;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10395;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v10448;

    // 0x14038d65a: mov rsp, r12
    rsp = v7368;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t108;
    zmm0 = t109;
    zmm0 = t110;
    zmm0 = t111;
    zmm0 = t112;
    zmm0 = t113;
    zmm0 = t114;
    zmm0 = t115;
    zmm0 = t116;
    zmm0 = t117;

    // 0x14038d691: mov r12, rsp
    r12 = v11347;

    // 0x141784e8c: mov rbp, rsp
    rbp = v11439;

    // 0x141784e96: mov rax, qword ptr [r12]
    rax = v11379;

    // 0x141784ea1: mov rax, qword ptr [r12 + 8]
    rax = v9598;

    // 0x141784eb6: mov r14, qword ptr [r12 + 0x158]
    r14 = v10049;

    // 0x141784ec5: mov r9, r13
    r9 = v11502;

    // 0x141784ec8: sub r9, r14
    r9 = t118;

    // 0x141784ecb: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v11400;

    // 0x141784f30: imul r9, rax
    r9 = v11506;

    // 0x141784f45: mov rax, qword ptr [r12 + 0x50]
    rax = v9790;

    // 0x141784f4e: mov rsi, qword ptr [r12 + 0x88]
    rsi = v9823;

    // 0x141784f7a: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v9914;

    // 0x141784f82: mov rax, qword ptr [r12 + 0x100]
    rax = v6695;

    // 0x141784f91: mov rax, qword ptr [r12 + 0x150]
    rax = v10014;

    // 0x141784fbe: mov rax, qword ptr [r12 + 0x170]
    rax = v10207;

    // 0x141784ffa: mov rax, qword ptr [r9 + r14]
    rax = v7612;

    // 0x141785002: mov r15, rax
    r15 = v11799;

    // 0x141785005: shr r15, 0x25
    r15 = t119;

    // 0x14178500d: lea r12, [rax + 0x40]
    r12 = t120;

    // 0x14178501b: and r12, r11
    r12 = t121;

    // 0x141785022: adc r15d, 0
    r15 = t122;

    // 0x141785026: shl r15, 0x25
    r15 = t123;

    // 0x14178502a: sub r12, r13
    r12 = t124;

    // 0x14178502d: add r12, r15
    r12 = t125;

    // 0x141785038: mov r15, r14
    r15 = v11500;

    // 0x14178503b: sub r15, r13
    r15 = t126;

    // 0x14178503e: sub r15, r12
    r15 = v11900;

    // 0x141785045: add r15, r12
    r15 = v11883;

    // 0x14178505e: lea r12, [r15 + rbp]
    r12 = v11451;

    // 0x141785074: mov r13, rdx
    r13 = v11637;

    // 0x141785085: lea rax, [rdx + rcx]
    rax = v12000;

    // 0x14178509d: mov rax, rbx
    rax = v11693;

    // 0x1417850a0: sub rax, r13
    rax = t127;

    // 0x1417850a7: add rax, r13
    rax = v12034;

    // 0x1417850ae: mov rax, qword ptr [r9 + r14]
    rax = v12055;

    // 0x1417850b2: mov rcx, rax
    rcx = v12074;

    // 0x1417850bf: mov rdx, r11
    rdx = v11834;

    // 0x1417850ea: sub rbx, r11
    rbx = t128;

    // 0x1417850ed: add rbx, rax
    rbx = t129;

    // 0x1417850f4: sub rbx, r15
    rbx = v12161;

    // 0x141785101: add r12, rbx
    r12 = t130;

    // 0x141785108: add r12, r15
    r12 = v12169;

    // 0x141785125: mov r8, r10
    r8 = v11514;

    // 0x141785150: mov r13, rdi
    r13 = v11563;

    // 0x141785153: add rcx, rbx
    rcx = v12254;

    // 0x141785156: lea rax, [r12 + rbp]
    rax = v11451;

    // 0x141785163: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11945;

    // 0x14178516f: mov rax, r11
    rax = v12126;

    // 0x141785172: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11639;

    // 0x141785176: sub rax, rcx
    rax = t131;

    // 0x141785179: mov r15, qword ptr [rbp - 0x18]
    r15 = v11607;

    // 0x14178517d: imul rax, r15
    rax = v12315;

    // 0x141785181: mov rbx, qword ptr [r9 + r14]
    rbx = v12268;

    // 0x14178518a: mov rax, rcx
    rax = v12313;

    // 0x14178518d: shr rax, 0x25
    rax = t132;

    // 0x141785191: add rcx, 0x10
    rcx = t133;

    // 0x141785195: mov r10, rdx
    r10 = v12094;

    // 0x141785198: and rcx, rdx
    rcx = t134;

    // 0x14178519f: adc eax, 0
    rax = t135;

    // 0x1417851a2: shl rax, 0x25
    rax = t136;

    // 0x1417851a6: or rax, rcx
    rax = t137;

    // 0x1417851a9: mov rcx, r11
    rcx = v12126;

    // 0x1417851ac: sub rcx, rax
    rcx = t138;

    // 0x1417851af: imul rcx, r15
    rcx = v12392;

    // 0x1417851b3: mov rdx, r15
    rdx = v12323;

    // 0x1417851bb: mov rax, rbx
    rax = v12329;

    // 0x1417851c1: mov r15, rbx
    r15 = v12329;

    // 0x1417851e4: mov r12, r11
    r12 = v12126;

    // 0x1417851ea: imul r12, rdx
    r12 = v12471;

    // 0x14178520c: mov rax, r11
    rax = v12126;

    // 0x141785212: imul rax, rdx
    rax = v12549;

    // 0x141785216: mov r12, rdx
    r12 = v12404;

    // 0x141785250: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11654;

    // 0x14178525f: sub rcx, r15
    rcx = v12669;

    // 0x141785277: add rbx, r15
    rbx = v12677;

    // 0x14178527a: lea r15, [rbx + rbp]
    r15 = v11451;

    // 0x141785296: lea rcx, [rsi + rax]
    rcx = t139;

    // 0x14178529a: shr rsi, 0x25
    rsi = t140;

    // 0x14178529e: and rcx, r10
    rcx = t141;

    // 0x1417852a4: adc esi, 0x1cc85a1
    rsi = t142;

    // 0x1417852aa: shl rsi, 0x25
    rsi = t143;

    // 0x1417852ae: or rsi, rcx
    rsi = t144;

    // 0x1417852cb: mov rax, qword ptr [rbp - 0x80]
    rax = v11667;

    // 0x1417852cf: sub rax, rsi
    rax = t145;

    // 0x1417852d2: add rcx, rax
    rcx = t146;

    // 0x1417852d9: add rcx, rsi
    rcx = v12786;

    // 0x1417852e0: mov r13, qword ptr [r9 + r14]
    r13 = v12834;

    // 0x1417852eb: mov rax, r13
    rax = v12853;

    // 0x1417852ee: and rax, r10
    rax = t147;

    // 0x1417852f1: lea rcx, [r13 + 0x100]
    rcx = t148;

    // 0x1417852f8: and rcx, r10
    rcx = t149;

    // 0x1417852fb: shr r13, 0x25
    r13 = t150;

    // 0x141785302: adc r13d, 0
    r13 = t151;

    // 0x141785306: shl r13, 0x25
    r13 = t152;

    // 0x14178530a: or r13, rcx
    r13 = t153;

    // 0x141785317: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11637;

    // 0x14178531b: mov rdx, rsi
    rdx = v12924;

    // 0x14178531e: xor rdx, rax
    rdx = v12922;

    // 0x141785325: mov rcx, rdx
    rcx = v12935;

    // 0x14178532c: mov r9, rdx
    r9 = v12935;

    // 0x141785336: mov r14, r11
    r14 = v12126;

    // 0x141785339: sub r14, r13
    r14 = t154;

    // 0x14178533c: imul r14, r12
    r14 = v12966;

    // 0x141785351: mov rdi, rsi
    rdi = v12924;

    // 0x141785354: xor rdi, rax
    rdi = v12989;

    // 0x14178535b: mov rcx, rdi
    rcx = v13000;

    // 0x141785362: mov rdx, rdi
    rdx = v13000;

    // 0x141785380: mov rdi, rsi
    rdi = v12924;

    // 0x141785383: xor rdi, rax
    rdi = v13047;

    // 0x14178538a: mov rcx, rdi
    rcx = v13058;

    // 0x141785391: mov r11, rdi
    r11 = v13058;

    // 0x1417853bc: mov rdi, rsi
    rdi = v12924;

    // 0x1417853bf: xor rdi, rax
    rdi = v13115;

    // 0x1417853c6: mov rcx, rdi
    rcx = v13126;

    // 0x1417853cd: mov r9, rdi
    r9 = v13126;

    // 0x1417853fb: mov rbx, qword ptr [rbp - 0x40]
    rbx = v12221;

    // 0x141785424: xor rsi, rax
    rsi = v13233;

    // 0x14178542b: mov rcx, rsi
    rcx = v13242;

    // 0x141785432: mov rdi, rsi
    rdi = v13242;

    // 0x141785465: mov r10, qword ptr [rbp - 0x28]
    r10 = v11799;

    // 0x141785469: mov rsi, r10
    rsi = v13317;

    // 0x14178546c: xor rsi, rax
    rsi = t155;

    // 0x14178546f: imul rsi, rax
    rsi = t156;

    // 0x141785473: mov rcx, rsi
    rcx = v13328;

    // 0x141785476: shr rcx, 0x3c
    rcx = t157;

    // 0x14178547a: mov r9, rsi
    r9 = v13328;

    // 0x14178547d: shr r9, 0x20
    r9 = t158;

    // 0x141785481: shr r9, cl
    r9 = t159;

    // 0x141785488: xor r9, rsi
    r9 = t160;

    // 0x14178548b: imul r9, rax
    r9 = t161;

    // 0x141785499: mov rdi, r10
    rdi = v13317;

    // 0x14178549c: xor rdi, rax
    rdi = t162;

    // 0x14178549f: imul rdi, rax
    rdi = t163;

    // 0x1417854a3: mov rcx, rdi
    rcx = v13383;

    // 0x1417854a6: shr rcx, 0x3c
    rcx = t164;

    // 0x1417854aa: mov rsi, rdi
    rsi = v13383;

    // 0x1417854ad: shr rsi, 0x20
    rsi = t165;

    // 0x1417854b1: shr rsi, cl
    rsi = t166;

    // 0x1417854b4: xor rsi, rdi
    rsi = t167;

    // 0x1417854b7: imul rsi, rax
    rsi = t168;

    // 0x1417854bb: xor r9, rsi
    r9 = t169;

    // 0x1417854c8: xor rax, r9
    rax = t170;

    // 0x1417854cb: mov r11, rax
    r11 = v13432;

    // 0x1417854df: mov rdi, r10
    rdi = v13317;

    // 0x1417854e2: xor rdi, rax
    rdi = t171;

    // 0x1417854e5: imul rdi, rax
    rdi = t172;

    // 0x1417854e9: mov rcx, rdi
    rcx = v13463;

    // 0x1417854ec: shr rcx, 0x3c
    rcx = t173;

    // 0x1417854f0: mov r8, rdi
    r8 = v13463;

    // 0x1417854f3: shr r8, 0x20
    r8 = t174;

    // 0x1417854f7: shr r8, cl
    r8 = t175;

    // 0x1417854fa: xor r8, rdi
    r8 = t176;

    // 0x1417854fd: imul r8, rax
    r8 = t177;

    // 0x141785501: xor r8, rsi
    r8 = t178;

    // 0x14178550e: xor rax, r8
    rax = t179;

    // 0x141785511: mov rdi, rax
    rdi = v13512;

    // 0x141785525: mov r15, qword ptr [rbp - 0x10]
    r15 = v11582;

    // 0x14178553a: sub r9, rdx
    r9 = v13567;

    // 0x141785541: mov rax, r11
    rax = v13439;

    // 0x141785544: or rax, rdi
    rax = t180;

    // 0x141785547: sete al
    rax = t181;

    // 0x141785554: mov r8, r10
    r8 = v13317;

    // 0x141785557: xor r8, rdi
    r8 = t182;

    // 0x14178555a: imul r8, rdi
    r8 = t183;

    // 0x14178555e: mov rcx, r8
    rcx = v13603;

    // 0x141785561: shr rcx, 0x3c
    rcx = t184;

    // 0x141785565: mov r11, r8
    r11 = v13603;

    // 0x141785568: shr r11, 0x20
    r11 = t185;

    // 0x14178556c: shr r11, cl
    r11 = t186;

    // 0x14178556f: xor r11, r8
    r11 = t187;

    // 0x141785572: imul r11, rdi
    r11 = t188;

    // 0x141785579: xor r11, rsi
    r11 = t189;

    // 0x141785588: xor rcx, r11
    rcx = t190;

    // 0x141785592: sete al
    rax = t191;

    // 0x141785595: mov r8, rax
    r8 = v13684;

    // 0x1417855a2: xor r10, rax
    r10 = t192;

    // 0x1417855a5: imul r10, rax
    r10 = t193;

    // 0x1417855a9: mov rcx, r10
    rcx = v13697;

    // 0x1417855ac: shr rcx, 0x3c
    rcx = t194;

    // 0x1417855b0: mov rdi, r10
    rdi = v13697;

    // 0x1417855b3: shr rdi, 0x20
    rdi = t195;

    // 0x1417855b7: shr rdi, cl
    rdi = t196;

    // 0x1417855ba: xor rdi, r10
    rdi = t197;

    // 0x1417855bd: imul rdi, rax
    rdi = t198;

    // 0x1417855c1: xor rdi, rsi
    rdi = t199;

    // 0x1417855cb: add r9, rdx
    r9 = v13357;

    // 0x1417855ce: mov rax, rdi
    rax = v13737;

    // 0x1417855d1: sub rax, r9
    rax = v13763;

    // 0x1417855de: add rsi, rax
    rsi = t200;

    // 0x1417855f6: mov r12, qword ptr [rbp - 0x70]
    r12 = v11680;

    // 0x1417855fa: mov rdi, r12
    rdi = v13805;

    // 0x141785604: mov rcx, rdi
    rcx = v13816;

    // 0x14178560b: mov rdx, rdi
    rdx = v13816;

    // 0x141785619: add rsi, r9
    rsi = v13755;

    // 0x14178562d: mov rdi, r12
    rdi = v13805;

    // 0x141785637: mov rcx, rdi
    rcx = v13879;

    // 0x14178563e: mov r9, rdi
    r9 = v13879;

    // 0x141785651: mov r8, qword ptr [rbp - 0x60]
    r8 = v12266;

    // 0x141785662: sub rax, rsi
    rax = v13930;

    // 0x14178568e: mov rdi, r12
    rdi = v13805;

    // 0x141785698: mov rcx, rdi
    rcx = v13989;

    // 0x14178569f: mov r10, rdi
    r10 = v13989;

    // 0x1417856ce: mov rdi, r12
    rdi = v13805;

    // 0x1417856d1: mov r11, r12
    r11 = v13805;

    // 0x1417856db: mov rcx, rdi
    rcx = v14063;

    // 0x1417856e2: mov r10, rdi
    r10 = v14063;

    // 0x141785718: mov rcx, r11
    rcx = v14131;

    // 0x14178571f: mov r10, r11
    r10 = v14131;

    // 0x14178573a: sub r10, rsi
    r10 = v14180;

    // 0x14178573d: sub r10, rax
    r10 = v14187;

    // 0x14178574a: mov r13, qword ptr [rbp - 0x20]
    r13 = v11639;

    // 0x14178574e: mov rbx, r13
    rbx = v14205;

    // 0x141785751: xor rbx, r9
    rbx = t201;

    // 0x141785754: imul rbx, r9
    rbx = t202;

    // 0x141785758: mov rcx, rbx
    rcx = v14216;

    // 0x14178575b: shr rcx, 0x3c
    rcx = t203;

    // 0x14178575f: mov r11, rbx
    r11 = v14216;

    // 0x141785762: shr r11, 0x20
    r11 = t204;

    // 0x141785766: shr r11, cl
    r11 = t205;

    // 0x141785776: xor r11, rbx
    r11 = t206;

    // 0x141785779: imul r11, r9
    r11 = t207;

    // 0x141785787: mov r10, r13
    r10 = v14205;

    // 0x14178578a: xor r10, r9
    r10 = t208;

    // 0x14178578d: imul r10, r9
    r10 = t209;

    // 0x141785791: mov rcx, r10
    rcx = v14277;

    // 0x141785794: shr rcx, 0x3c
    rcx = t210;

    // 0x141785798: mov rbx, r10
    rbx = v14277;

    // 0x14178579b: shr rbx, 0x20
    rbx = t211;

    // 0x14178579f: shr rbx, cl
    rbx = t212;

    // 0x1417857a2: xor rbx, r10
    rbx = t213;

    // 0x1417857a5: imul rbx, r9
    rbx = t214;

    // 0x1417857a9: xor r11, rbx
    r11 = t215;

    // 0x1417857b6: xor r9, r11
    r9 = t216;

    // 0x1417857c3: mov r14, r13
    r14 = v14205;

    // 0x1417857c6: xor r14, r11
    r14 = t217;

    // 0x1417857c9: imul r14, r11
    r14 = t218;

    // 0x1417857cd: mov rcx, r14
    rcx = v14344;

    // 0x1417857d0: shr rcx, 0x3c
    rcx = t219;

    // 0x1417857d4: mov r10, r14
    r10 = v14344;

    // 0x1417857d7: shr r10, 0x20
    r10 = t220;

    // 0x1417857db: shr r10, cl
    r10 = t221;

    // 0x1417857de: xor r10, r14
    r10 = t222;

    // 0x1417857e1: imul r10, r11
    r10 = t223;

    // 0x1417857e5: xor r10, rbx
    r10 = t224;

    // 0x1417857f2: mov r14, r13
    r14 = v14205;

    // 0x1417857f5: xor r14, r11
    r14 = t225;

    // 0x1417857f8: imul r14, r11
    r14 = t226;

    // 0x1417857fc: mov rcx, r14
    rcx = v14402;

    // 0x1417857ff: shr rcx, 0x3c
    rcx = t227;

    // 0x141785803: mov r15, r14
    r15 = v14402;

    // 0x141785806: shr r15, 0x20
    r15 = t228;

    // 0x14178580a: shr r15, cl
    r15 = t229;

    // 0x141785817: xor rcx, r10
    rcx = t230;

    // 0x14178581a: or rcx, r9
    rcx = t231;

    // 0x14178581d: xor r15, r14
    r15 = t232;

    // 0x141785820: imul r15, r11
    r15 = t233;

    // 0x141785824: xor r15, rbx
    r15 = t234;

    // 0x141785831: xor r11, r15
    r11 = t235;

    // 0x141785834: mov r9b, byte ptr [rbp - 1]
    r9 = t236;

    // 0x141785838: and r9b, byte ptr [rbp - 0x28]
    r9 = t236;

    // 0x14178583c: and r9b, r12b
    r9 = t236;

    // 0x14178584e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12221;

    // 0x141785855: mov r15, qword ptr [rbp - 0x38]
    r15 = v11945;

    // 0x141785860: add r9, rsi
    r9 = v13849;

    // 0x14178586d: sub r10, r9
    r10 = v14537;

    // 0x141785881: or r11, rcx
    r11 = t237;

    // 0x141785884: sete dl
    rdx = t238;

    // 0x141785891: mov r14, r13
    r14 = v14205;

    // 0x141785894: xor r14, r11
    r14 = t239;

    // 0x141785897: imul r14, r11
    r14 = t240;

    // 0x14178589b: mov rcx, r14
    rcx = v14591;

    // 0x14178589e: mov r13, r14
    r13 = v14591;

    // 0x1417858a1: shr rcx, 0x3c
    rcx = t241;

    // 0x1417858a5: shr r14, 0x20
    r14 = t242;

    // 0x1417858a9: shr r14, cl
    r14 = t243;

    // 0x1417858ac: xor r14, r13
    r14 = t244;

    // 0x1417858af: imul r14, r11
    r14 = t245;

    // 0x1417858b3: xor r14, rbx
    r14 = t246;

    // 0x1417858b6: sub r14, rsi
    r14 = v14631;

    // 0x1417858b9: sub r14, rax
    r14 = v14638;

    // 0x1417858bc: sub r14, rdi
    r14 = v14646;

    // 0x1417858bf: sub r14, r10
    r14 = v14654;

    // 0x1417858cc: add rax, r14
    rax = t247;

    // 0x1417858cf: add r9, qword ptr [rbp - 0x88]
    r9 = v11461;

    // 0x1417858d6: add r9, r10
    r9 = v14680;

    // 0x1417858e9: mov r10, r15
    r10 = v14518;

    // 0x1417858f0: add rcx, rax
    rcx = v14698;

    // 0x1417858f3: mov r14, rcx
    r14 = v14719;

    // 0x141785907: mov r9, qword ptr [rbp - 0x48]
    r9 = v11474;

    // 0x14178590b: sub rcx, r9
    rcx = t248;

    // 0x14178590e: mov r15, qword ptr [rbp - 0x68]
    r15 = v13549;

    // 0x141785920: imul rax, r9
    rax = t249;

    // 0x141785924: sub rax, rcx
    rax = v14760;

    // 0x14178592c: lea rsi, [rcx + r9]
    rsi = v14742;

    // 0x141785930: add rcx, rax
    rcx = v14772;

    // 0x141785936: mov rdi, rcx
    rdi = v14786;

    // 0x141785939: sub rdi, r9
    rdi = t250;

    // 0x14178593c: add rdi, qword ptr [rbp - 0xe8]
    rdi = t251;

    // 0x141785943: add rax, rsi
    rax = v14776;

    // 0x141785946: mov r11, qword ptr [rbp - 0x58]
    r11 = v13940;

    // 0x14178594e: sub rcx, rdi
    rcx = v14786;

    // 0x141785951: add rax, rdi
    rax = v14812;

    // 0x14178595b: mov rbx, rdx
    rbx = v14706;

    // 0x14178595e: or rbx, r8
    rbx = v14547;

    // 0x141785965: or rbx, qword ptr [rbp - 0x18]
    rbx = v14492;

    // 0x14178596d: add rax, rcx
    rax = v14834;

    // 0x14178597c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v12266;

    // 0x141785988: mov r9, qword ptr [rbp - 0x40]
    r9 = v12221;

    // 0x141785991: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v13666;

    // 0x141785998: or rsi, qword ptr [rbp - 0xc8]
    rsi = t252;

    // 0x1417859ad: or rsi, qword ptr [rbp - 0xd0]
    rsi = t253;

    // 0x1417859b4: mov r13, qword ptr [rbp - 0x50]
    r13 = v11356;

    // 0x1417859c0: setne al
    rax = t254;

    // 0x1417859c3: or al, dl
    rax = t255;

    // 0x1417859c5: and al, cl
    rax = t256;

    // 0x1417859c7: movzx r8d, al
    r8 = t257;

    // 0x1417859cd: or eax, r8d
    rax = t257;

    // 0x1417859da: imul rcx, rax
    rcx = t258;

    // 0x1417859e8: mul rdx
    rax = t259;
    rdx = t260;

    // 0x1417859eb: add rdx, rcx
    rdx = t261;

    // 0x1417859f8: add rax, rcx
    rax = t262;

    // 0x141785a05: adc rsi, rdx
    rsi = t263;

    // 0x141785a08: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v11624;

    // 0x141785a13: mov rdi, qword ptr [rbp - 0x100]
    rdi = v11487;

    // 0x141785a25: add rdx, rdi
    rdx = v15089;

    // 0x141785a28: add rdx, rsi
    rdx = v15083;

    // 0x141785a2f: mov rcx, r13
    rcx = v14987;

    // 0x141785a39: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v12853;

    // 0x141785a40: and rdx, 0xffffffffffffff00
    rdx = t264;

    // 0x141785a4a: or rax, rdx
    rax = t265;

    // 0x141785a5b: imul rdx, rax
    rdx = t266;

    // 0x141785a5f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v11680;

    // 0x141785a63: sub rdx, rsi
    rdx = t267;

    // 0x141785a6a: imul r14, rsi
    r14 = v15173;

    // 0x141785a6e: sub r14, rdx
    r14 = v15195;

    // 0x141785a71: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13785;

    // 0x141785a79: add r14, rdx
    r14 = v15191;

    // 0x141785a83: mov rdx, r14
    rdx = v15223;

    // 0x141785aa1: sub r14, rsi
    r14 = v15223;

    // 0x141785aa8: or rbx, r11
    rbx = v14820;

    // 0x141785aab: or r8, rbx
    r8 = v15029;

    // 0x141785ab8: imul rdx, r8
    rdx = t268;

    // 0x141785ac6: add r11, rdx
    r11 = t269;

    // 0x141785ac9: imul r11, qword ptr [rbp - 0x78]
    r11 = t270;

    // 0x141785ace: add rax, rsi
    rax = v15221;

    // 0x141785ad1: add r14, rax
    r14 = v15309;

    // 0x141785ad4: mov rax, qword ptr [rbp - 0x110]
    rax = v11695;

    // 0x141785adb: mov rdx, qword ptr [rbp - 0x108]
    rdx = v11786;

    // 0x141785ae2: sub rax, rdx
    rax = v15325;

    // 0x141785ae5: or rbx, r15
    rbx = v14752;

    // 0x141785ae8: or rbx, rdi
    rbx = v15207;

    // 0x141785aef: add rbx, rdx
    rbx = v15327;

    // 0x141785b01: mov rsi, rax
    rsi = v15363;

    // 0x141785b15: mov r8, rax
    r8 = v15375;

    // 0x141785b35: mov rax, qword ptr [rbp - 0x118]
    rax = v11734;

    // 0x141785b3c: sub r8, rax
    r8 = v15380;

    // 0x141785b3f: mov rsi, qword ptr [rbp - 0x120]
    rsi = v11721;

    // 0x141785b46: sbb rdi, rsi
    rdi = v15398;

    // 0x141785b49: mov rdx, qword ptr [rbp - 0x38]
    rdx = v15093;

    // 0x141785b59: mov r10, r8
    r10 = v15452;

    // 0x141785b5c: add r10, rax
    r10 = v15415;

    // 0x141785b5f: mov r9, rdi
    r9 = v15448;

    // 0x141785b6f: mov rcx, rax
    rcx = v15415;

    // 0x141785b79: add rdx, r12
    rdx = v15485;

    // 0x141785b80: add rsi, rdx
    rsi = v15489;

    // 0x141785b86: mov rdx, r8
    rdx = v15452;

    // 0x141785b91: sbb rcx, rdi
    rcx = v15526;

    // 0x141785b94: sub rax, r8
    rax = v15480;

    // 0x141785b97: sbb rsi, rdi
    rsi = v15501;

    // 0x141785b9a: mov rdi, rsi
    rdi = v15544;

    // 0x141785b9d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13785;

    // 0x141785ba9: add r10, rax
    r10 = v15560;

    // 0x141785baf: mov r8, qword ptr [rbp - 0x50]
    r8 = v11356;

    // 0x141785bba: sub rdx, rax
    rdx = v15518;

    // 0x141785bbd: sbb rcx, rdi
    rcx = v15528;

    // 0x141785bc7: mov rax, rdx
    rax = v15593;

    // 0x141785bca: mov rsi, qword ptr [rbp - 0x20]
    rsi = v14951;

    // 0x141785bd1: mov r14, rax
    r14 = v15624;

    // 0x141785bdf: or rcx, rdx
    rcx = v15625;

    // 0x141785be2: add r14, r10
    r14 = v15564;

    // 0x141785bfd: mov rdx, qword ptr [rbp - 0x128]
    rdx = v11747;

    // 0x141785c04: sub rdx, rax
    rdx = t271;

    // 0x141785c11: add rcx, rdx
    rcx = t272;

    // 0x141785c14: mov rdx, qword ptr [rbp - 0x130]
    rdx = v11533;

    // 0x141785c1b: or rdx, r13
    rdx = v15709;

    // 0x141785c1e: mov r13, qword ptr [rbp - 0x18]
    r13 = v14492;

    // 0x141785c22: or rdx, r13
    rdx = v15711;

    // 0x141785c25: or rdx, qword ptr [rbp - 0x48]
    rdx = v15720;

    // 0x141785c29: imul rdx, rcx
    rdx = v15701;

    // 0x141785c3a: add r8, rdx
    r8 = t273;

    // 0x141785c42: mov rsi, rax
    rsi = v15756;

    // 0x141785c52: mov rdi, rax
    rdi = v15762;

    // 0x141785c77: mov rax, qword ptr [rbp - 0x138]
    rax = v11773;

    // 0x141785c7e: sub rdi, rax
    rdi = v15767;

    // 0x141785c81: mov r15, qword ptr [rbp - 0x140]
    r15 = v11760;

    // 0x141785c88: sbb r11, r15
    r11 = v15791;

    // 0x141785c8b: mov r10, qword ptr [rbp - 0x68]
    r10 = v13549;

    // 0x141785c97: mov rsi, rdi
    rsi = v15825;

    // 0x141785c9a: add rsi, rax
    rsi = v15799;

    // 0x141785c9d: mov r9, r11
    r9 = v15821;

    // 0x141785cb4: add rdx, rcx
    rdx = v15849;

    // 0x141785cbb: add r15, rdx
    r15 = v15860;

    // 0x141785cbe: mov rcx, rdi
    rcx = v15825;

    // 0x141785cc4: sbb r12, r11
    r12 = v15509;

    // 0x141785cc7: sub rax, rdi
    rax = v15855;

    // 0x141785cca: sbb r15, r11
    r15 = v15872;

    // 0x141785ccd: mov r11, qword ptr [rbp - 0x10]
    r11 = v13785;

    // 0x141785cd9: add rsi, rax
    rsi = v15920;

    // 0x141785cdf: mov rdx, qword ptr [rbp - 0x50]
    rdx = v11356;

    // 0x141785cea: sub rcx, rax
    rcx = v15882;

    // 0x141785ced: sbb r12, r15
    r12 = v15890;

    // 0x141785cf7: mov rax, qword ptr [rbp - 0x20]
    rax = v14951;

    // 0x141785d03: add rcx, rsi
    rcx = v15924;

    // 0x141785d17: mov r12, rdx
    r12 = v15940;

    // 0x141785d24: add rax, qword ptr [rbp - 0xd8]
    rax = t274;

    // 0x141785d39: sub rcx, rax
    rcx = v16044;

    // 0x141785d3c: add rax, qword ptr [rbp - 0x88]
    rax = v11461;

    // 0x141785d50: mov r8, qword ptr [rbp - 0xa8]
    r8 = v14547;

    // 0x141785d5b: add rdx, rcx
    rdx = v16064;

    // 0x141785d66: or r11, r10
    r11 = v15819;

    // 0x141785d96: add rcx, rdi
    rcx = v16124;

    // 0x141785d9e: sub rdi, rcx
    rdi = v16120;

    // 0x141785dab: add rdx, rdi
    rdx = v16146;

    // 0x141785db2: sub rdi, rdx
    rdi = v16138;

    // 0x141785dbf: add rsi, rdi
    rsi = v16168;

    // 0x141785dc6: sub rdi, rsi
    rdi = v16160;

    // 0x141785dc9: mov r8, rdi
    r8 = v16182;

    // 0x141785dd6: add rdi, r8
    rdi = v16192;

    // 0x141785de1: add rax, qword ptr [rbp - 0x80]
    rax = v11667;

    // 0x141785de5: add rax, rcx
    rax = v16206;

    // 0x141785de8: add rax, rdx
    rax = v16214;

    // 0x141785deb: add rax, rsi
    rax = v16222;

    // 0x141785dee: add rax, rdi
    rax = v16230;

    // 0x141785e0c: pop rbp
    rbp = v10535;

    // 0x1404275e1: mov rsp, r12
    rsp = v16028;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14884;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9790;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9823;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15317;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9914;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15355;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9949;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10014;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10049;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15748;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404275f1: ret
    rsp = 0x7fff001ff0b0;

    // 0x14046c191: call 0x14038d063
    *(uint64_t*)0x7fff001fee38 = 0x14046c196;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t282;
    *(uint8_t*)0x7fff001fee76 = t283;
    *(uint8_t*)0x7fff001fee75 = t284;
    *(uint8_t*)0x7fff001fee74 = t285;
    *(uint8_t*)0x7fff001fee73 = t286;
    *(uint8_t*)0x7fff001fee72 = t287;
    *(uint8_t*)0x7fff001fee71 = t288;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t289;
    *(uint8_t*)0x7fff001fee96 = t290;
    *(uint8_t*)0x7fff001fee95 = t291;
    *(uint8_t*)0x7fff001fee94 = t292;
    *(uint8_t*)0x7fff001fee93 = t293;
    *(uint8_t*)0x7fff001fee92 = t294;
    *(uint8_t*)0x7fff001fee91 = t295;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t296;
    *(uint8_t*)0x7fff001feece = t297;
    *(uint8_t*)0x7fff001feecd = t298;
    *(uint8_t*)0x7fff001feecc = t299;
    *(uint8_t*)0x7fff001feecb = t300;
    *(uint8_t*)0x7fff001feeca = t301;
    *(uint8_t*)0x7fff001feec9 = t302;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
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
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t310;
    *(uint8_t*)0x7fff001fef2e = t311;
    *(uint8_t*)0x7fff001fef2d = t312;
    *(uint8_t*)0x7fff001fef2c = t313;
    *(uint8_t*)0x7fff001fef2b = t314;
    *(uint8_t*)0x7fff001fef2a = t315;
    *(uint8_t*)0x7fff001fef29 = t316;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t317;
    *(uint8_t*)0x7fff001fef3e = t318;
    *(uint8_t*)0x7fff001fef3d = t319;
    *(uint8_t*)0x7fff001fef3c = t320;
    *(uint8_t*)0x7fff001fef3b = t321;
    *(uint8_t*)0x7fff001fef3a = t322;
    *(uint8_t*)0x7fff001fef39 = t323;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t324;
    *(uint8_t*)0x7fff001fef46 = t325;
    *(uint8_t*)0x7fff001fef45 = t326;
    *(uint8_t*)0x7fff001fef44 = t327;
    *(uint8_t*)0x7fff001fef43 = t328;
    *(uint8_t*)0x7fff001fef42 = t329;
    *(uint8_t*)0x7fff001fef41 = t330;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t338;
    *(uint8_t*)0x7fff001fef96 = t339;
    *(uint8_t*)0x7fff001fef95 = t340;
    *(uint8_t*)0x7fff001fef94 = t341;
    *(uint8_t*)0x7fff001fef93 = t342;
    *(uint8_t*)0x7fff001fef92 = t343;
    *(uint8_t*)0x7fff001fef91 = t344;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t345;
    *(uint8_t*)0x7fff001fef9e = t346;
    *(uint8_t*)0x7fff001fef9d = t347;
    *(uint8_t*)0x7fff001fef9c = t348;
    *(uint8_t*)0x7fff001fef9b = t349;
    *(uint8_t*)0x7fff001fef9a = t350;
    *(uint8_t*)0x7fff001fef99 = t351;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t352;
    *(uint8_t*)0x7fff001fefb6 = t353;
    *(uint8_t*)0x7fff001fefb5 = t354;
    *(uint8_t*)0x7fff001fefb4 = t355;
    *(uint8_t*)0x7fff001fefb3 = t356;
    *(uint8_t*)0x7fff001fefb2 = t357;
    *(uint8_t*)0x7fff001fefb1 = t358;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14046c1a0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421483ff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14214840d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142148422: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141784e8b: push rbp
    *(uint8_t*)0x7fff001fee37 = t331;
    *(uint8_t*)0x7fff001fee36 = t332;
    *(uint8_t*)0x7fff001fee35 = t333;
    *(uint8_t*)0x7fff001fee34 = t334;
    *(uint8_t*)0x7fff001fee33 = t335;
    *(uint8_t*)0x7fff001fee32 = t336;
    *(uint8_t*)0x7fff001fee31 = t337;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141784e9a: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x141784ea6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t359;
    *(uint8_t*)0x7fff001fedee = t360;
    *(uint8_t*)0x7fff001feded = t361;
    *(uint8_t*)0x7fff001fedec = t362;
    *(uint8_t*)0x7fff001fedeb = t363;
    *(uint8_t*)0x7fff001fedea = t364;
    *(uint8_t*)0x7fff001fede9 = t365;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x141784eaf: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v2831;

    // 0x141784edf: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf9560ddcebe7bcab;

    // 0x141784ee5: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2877;

    // 0x141784ef8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf9560ddcebe7bcac;

    // 0x141784f0c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xa846b61e5acab92;

    // 0x141784f1d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xa846b61e5acab91;

    // 0x141784f2c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2951;

    // 0x141784f39: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v2968;

    // 0x141784f4a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t366;
    *(uint8_t*)0x7fff001fee16 = t367;
    *(uint8_t*)0x7fff001fee15 = t368;
    *(uint8_t*)0x7fff001fee14 = t369;
    *(uint8_t*)0x7fff001fee13 = t370;
    *(uint8_t*)0x7fff001fee12 = t371;
    *(uint8_t*)0x7fff001fee11 = t372;
    *(uint64_t*)0x7fff001fee10 = v2983;

    // 0x141784f5e: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2998;

    // 0x141784f6a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3011;

    // 0x141784f76: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3024;

    // 0x141784f8a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t373;
    *(uint8_t*)0x7fff001fed26 = t374;
    *(uint8_t*)0x7fff001fed25 = t375;
    *(uint8_t*)0x7fff001fed24 = t376;
    *(uint8_t*)0x7fff001fed23 = t377;
    *(uint8_t*)0x7fff001fed22 = t378;
    *(uint8_t*)0x7fff001fed21 = t379;
    *(uint64_t*)0x7fff001fed20 = v3039;

    // 0x141784f99: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t380;
    *(uint8_t*)0x7fff001fed4e = t381;
    *(uint8_t*)0x7fff001fed4d = t382;
    *(uint8_t*)0x7fff001fed4c = t383;
    *(uint8_t*)0x7fff001fed4b = t384;
    *(uint8_t*)0x7fff001fed4a = t385;
    *(uint8_t*)0x7fff001fed49 = t386;
    *(uint64_t*)0x7fff001fed48 = v3052;

    // 0x141784fa8: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3065;

    // 0x141784fb7: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3078;

    // 0x141784fc6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t387;
    *(uint8_t*)0x7fff001fed0e = t388;
    *(uint8_t*)0x7fff001fed0d = t389;
    *(uint8_t*)0x7fff001fed0c = t390;
    *(uint8_t*)0x7fff001fed0b = t391;
    *(uint8_t*)0x7fff001fed0a = t392;
    *(uint8_t*)0x7fff001fed09 = t393;
    *(uint64_t*)0x7fff001fed08 = v3091;

    // 0x141784fd5: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3104;

    // 0x141784fe4: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3117;

    // 0x141784ff3: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3130;

    // 0x141784ffe: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3143;

    // 0x141785009: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x14178501e: cmp r12, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x141785034: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2926;

    // 0x141785054: cmp r10, r12
    *(bytes<0>*)<sym> = 0xada85620295704b0;

    // 0x14178505a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3288;

    // 0x141785070: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2981;

    // 0x14178508c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x400;

    // 0x1417850aa: mov qword ptr [r15 + r12], rax
    *(uint8_t*)0x47 = 0x1a;
    *(uint8_t*)0x46 = 0x12;
    *(uint8_t*)0x45 = 0x70;
    *(uint8_t*)0x44 = 0x27;
    *(uint8_t*)0x43 = 0xc4;
    *(uint8_t*)0x42 = 0x1c;
    *(uint8_t*)0x41 = 0x98;
    *(uint64_t*)0x40 = v3398;

    // 0x1417850c6: cmp r15, rcx
    *(bytes<0>*)<sym> = v3430;

    // 0x141785128: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3557;

    // 0x14178516b: mov qword ptr [r12 + rax], rcx
    *(uint8_t*)0x7f = 0x16;
    *(uint8_t*)0x7e = 0xfc;
    *(uint8_t*)0x7d = 0x30;
    *(uint8_t*)0x7c = 0x9d;
    *(uint8_t*)0x7b = 0x51;
    *(uint8_t*)0x7a = 0xbc;
    *(uint8_t*)0x79 = 0xc3;
    *(uint64_t*)0x78 = v3611;

    // 0x14178519b: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t394;

    // 0x14178519f: adc eax, 0
    *(bytes<0>*)<sym> = t395;

    // 0x1417851d4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417851ee: movdqu xmmword ptr [r12 + rcx], xmm1
    *(uint8_t*)0xaf = 0x0;
    *(uint8_t*)0xae = 0x0;
    *(uint8_t*)0xad = 0x0;
    *(uint8_t*)0xac = 0x0;
    *(uint8_t*)0xab = 0x0;
    *(uint8_t*)0xaa = 0x0;
    *(uint8_t*)0xa9 = 0x0;
    *(uint8_t*)0xa8 = 0x0;
    *(uint8_t*)0xa7 = 0x0;
    *(uint8_t*)0xa6 = 0x0;
    *(uint8_t*)0xa5 = 0x0;
    *(uint8_t*)0xa4 = 0x0;
    *(uint8_t*)0xa3 = 0x0;
    *(uint8_t*)0xa2 = 0x0;
    *(uint8_t*)0xa1 = 0x0;
    *(uint128_t*)0xa0 = 0x0;

    // 0x1417851fe: cmp rbx, rax
    *(bytes<0>*)<sym> = v3853;

    // 0x141785219: movdqu xmmword ptr [rax + r15], xmm0
    *(uint8_t*)0xbf = 0x0;
    *(uint8_t*)0xbe = 0x0;
    *(uint8_t*)0xbd = 0x0;
    *(uint8_t*)0xbc = 0x0;
    *(uint8_t*)0xbb = 0x0;
    *(uint8_t*)0xba = 0x0;
    *(uint8_t*)0xb9 = 0x0;
    *(uint8_t*)0xb8 = 0x0;
    *(uint8_t*)0xb7 = 0x0;
    *(uint8_t*)0xb6 = 0x0;
    *(uint8_t*)0xb5 = 0x0;
    *(uint8_t*)0xb4 = 0x0;
    *(uint8_t*)0xb3 = 0x0;
    *(uint8_t*)0xb2 = 0x0;
    *(uint8_t*)0xb1 = 0x0;
    *(uint128_t*)0xb0 = 0x0;

    // 0x14178522e: cmp r15, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x141785249: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3564;

    // 0x14178526f: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v3609;

    // 0x1417852a1: cmp rcx, rax
    *(bytes<0>*)<sym> = t396;

    // 0x1417852a4: adc esi, 0x1cc85a1
    *(bytes<0>*)<sym> = t397;

    // 0x1417852dc: mov qword ptr [rbx + r15], rcx
    *(uint8_t*)0x37 = t398;
    *(uint8_t*)0x36 = t399;
    *(uint8_t*)0x35 = t400;
    *(uint8_t*)0x34 = t401;
    *(uint8_t*)0x33 = t402;
    *(uint8_t*)0x32 = t403;
    *(uint8_t*)0x31 = t404;
    *(uint64_t*)0x30 = v4177;

    // 0x1417852e4: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v4196;

    // 0x1417852ff: cmp rcx, rax
    *(bytes<0>*)<sym> = v4220;

    // 0x14178540d: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x4aa1c6f;

    // 0x141785452: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb810fadb2dad2551;

    // 0x1417854ce: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4774;

    // 0x141785514: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4854;

    // 0x14178552c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4891;

    // 0x14178558b: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5008;

    // 0x1417855c4: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v5079;

    // 0x1417855e8: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5127;

    // 0x141785668: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5282;

    // 0x14178567d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7c83a05dc65bef50;

    // 0x1417856bd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x35b6c411587c81d9;

    // 0x141785700: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xefb8deec757a28bf;

    // 0x14178572c: mov dword ptr [r14 + r13], ecx
    *(uint8_t*)0x103 = 0x4;
    *(uint8_t*)0x102 = 0xaa;
    *(uint8_t*)0x101 = 0x1c;
    *(uint8_t*)0x100 = 0x6f;
    *(uint32_t*)0x100 = 0x4aa1c6f;

    // 0x141785846: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5834;

    // 0x141785878: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v5889;

    // 0x1417858f6: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v6061;

    // 0x141785954: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v6048;

    // 0x141785961: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v6197;

    // 0x1417859a1: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6293;

    // 0x1417859b8: mov qword ptr [r13], r14
    *(uint64_t*)0x7fff001fee40 = v6069;

    // 0x1417859bc: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t405;
    *(uint8_t*)0x7fff001fee4e = t406;
    *(uint8_t*)0x7fff001fee4d = t407;
    *(uint8_t*)0x7fff001fee4c = t408;
    *(uint8_t*)0x7fff001fee4b = t409;
    *(uint8_t*)0x7fff001fee4a = t410;
    *(uint8_t*)0x7fff001fee49 = t411;
    *(uint64_t*)0x7fff001fee48 = v6226;

    // 0x141785a21: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6433;

    // 0x141785a2b: mov qword ptr [r13 + 0x18], rdx
    *(uint64_t*)0x7fff001fee58 = v6457;

    // 0x141785b4d: mov qword ptr [rcx + 0x10], rdx
    *(uint64_t*)0x7fff001fee50 = v6775;

    // 0x141785bb3: mov qword ptr [r8 + 0xa8], r11
    *(uint64_t*)0x7fff001feee8 = v6645;

    // 0x141785bc0: mov qword ptr [r8 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v6657;

    // 0x141785bd4: mov qword ptr [r8 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t412;
    *(uint8_t*)0x7fff001fef46 = t413;
    *(uint8_t*)0x7fff001fef45 = t414;
    *(uint8_t*)0x7fff001fef44 = t415;
    *(uint8_t*)0x7fff001fef43 = t416;
    *(uint8_t*)0x7fff001fef42 = t417;
    *(uint8_t*)0x7fff001fef41 = t418;
    *(uint64_t*)0x7fff001fef40 = v6695;

    // 0x141785be8: mov qword ptr [r8 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v7001;

    // 0x141785ce3: mov qword ptr [rdx + 0x160], r14
    *(uint64_t*)0x7fff001fefa0 = v6993;

    // 0x141785cf0: mov qword ptr [rdx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
    *(uint64_t*)0x7fff001fefb0 = v7088;

    // 0x141785d09: mov qword ptr [rdx + 0x180], r12
    *(uint64_t*)0x7fff001fefc0 = v7338;

    // 0x141785d10: mov qword ptr [rdx + 0x178], rcx
    *(uint64_t*)0x7fff001fefb8 = v7330;

    // 0x141785d5e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7418;

    // 0x140076065: push rbp
    *(uint8_t*)0x7fff001fee37 = t426;
    *(uint8_t*)0x7fff001fee36 = t427;
    *(uint8_t*)0x7fff001fee35 = t428;
    *(uint8_t*)0x7fff001fee34 = t429;
    *(uint8_t*)0x7fff001fee33 = t430;
    *(uint8_t*)0x7fff001fee32 = t431;
    *(uint8_t*)0x7fff001fee31 = t432;
    *(uint64_t*)0x7fff001fee30 = v7612;

    // 0x140076099: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x45675ef7b5391650;

    // 0x1400760aa: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v7673;

    // 0x1400760c2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xc8;
    *(uint8_t*)0x7fff001fed1e = 0xe1;
    *(uint8_t*)0x7fff001fed1d = 0x47;
    *(uint8_t*)0x7fff001fed1c = 0x87;
    *(uint8_t*)0x7fff001fed1b = 0xaf;
    *(uint8_t*)0x7fff001fed1a = 0x31;
    *(uint8_t*)0x7fff001fed19 = 0x60;
    *(uint64_t*)0x7fff001fed18 = v7690;

    // 0x1400760f0: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v7671;

    // 0x1400760fa: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x37;
    *(uint8_t*)0x7fff001fed2e = 0x1f;
    *(uint8_t*)0x7fff001fed2d = 0x38;
    *(uint8_t*)0x7fff001fed2c = 0x77;
    *(uint8_t*)0x7fff001fed2b = 0x50;
    *(uint8_t*)0x7fff001fed2a = 0xee;
    *(uint8_t*)0x7fff001fed29 = 0x90;
    *(uint64_t*)0x7fff001fed28 = v7639;

    // 0x140076104: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v7778;

    // 0x140076149: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7855;

    // 0x14007615a: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v7641;

    // 0x14007616e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7898;

    // 0x14007626b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8122;

    // 0x140076272: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v8141;

    // 0x140076279: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v8160;

    // 0x1400762ad: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v8221;

    // 0x1400762b4: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8240;

    // 0x140076334: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x41;
    *(uint8_t*)0x7fff001fed6e = 0xd7;
    *(uint8_t*)0x7fff001fed6d = 0x6;
    *(uint8_t*)0x7fff001fed6c = 0xfa;
    *(uint8_t*)0x7fff001fed6b = 0x68;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0x49;
    *(uint64_t*)0x7fff001fed68 = v8179;

    // 0x140076376: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t433;
    *(uint8_t*)0x7fff001fede6 = t434;
    *(uint8_t*)0x7fff001fede5 = t435;
    *(uint8_t*)0x7fff001fede4 = t436;
    *(uint8_t*)0x7fff001fede3 = t437;
    *(uint8_t*)0x7fff001fede2 = t438;
    *(uint8_t*)0x7fff001fede1 = t439;
    *(uint64_t*)0x7fff001fede0 = v8468;

    // 0x140076392: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8502;

    // 0x14007639e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8519;

    // 0x1400763aa: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8536;

    // 0x1400763b6: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v8553;

    // 0x1400763c2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8570;

    // 0x1400763c9: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x41;
    *(uint8_t*)0x7fff001fed26 = 0xdd;
    *(uint8_t*)0x7fff001fed25 = 0x15;
    *(uint8_t*)0x7fff001fed24 = 0x1a;
    *(uint8_t*)0x7fff001fed23 = 0xe4;
    *(uint8_t*)0x7fff001fed22 = 0xf9;
    *(uint8_t*)0x7fff001fed21 = 0x7f;
    *(uint64_t*)0x7fff001fed20 = v8585;

    // 0x140076410: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8669;

    // 0x140076419: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t440;
    *(uint8_t*)0x7fff001fedb6 = t441;
    *(uint8_t*)0x7fff001fedb5 = t442;
    *(uint8_t*)0x7fff001fedb4 = t443;
    *(uint8_t*)0x7fff001fedb3 = t444;
    *(uint8_t*)0x7fff001fedb2 = t445;
    *(uint8_t*)0x7fff001fedb1 = t446;
    *(uint64_t*)0x7fff001fedb0 = v8682;

    // 0x140076422: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v8695;

    // 0x14007642e: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v8708;

    // 0x14007643a: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v8721;

    // 0x140076446: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t447;
    *(uint8_t*)0x7fff001fed96 = t448;
    *(uint8_t*)0x7fff001fed95 = t449;
    *(uint8_t*)0x7fff001fed94 = t450;
    *(uint8_t*)0x7fff001fed93 = t451;
    *(uint8_t*)0x7fff001fed92 = t452;
    *(uint8_t*)0x7fff001fed91 = t453;
    *(uint64_t*)0x7fff001fed90 = v8734;

    // 0x140076455: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t454;
    *(uint8_t*)0x7fff001fed8e = t455;
    *(uint8_t*)0x7fff001fed8d = t456;
    *(uint8_t*)0x7fff001fed8c = t457;
    *(uint8_t*)0x7fff001fed8b = t458;
    *(uint8_t*)0x7fff001fed8a = t459;
    *(uint8_t*)0x7fff001fed89 = t460;
    *(uint64_t*)0x7fff001fed88 = v8747;

    // 0x140076464: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t461;
    *(uint8_t*)0x7fff001fed7e = t462;
    *(uint8_t*)0x7fff001fed7d = t463;
    *(uint8_t*)0x7fff001fed7c = t464;
    *(uint8_t*)0x7fff001fed7b = t465;
    *(uint8_t*)0x7fff001fed7a = t466;
    *(uint8_t*)0x7fff001fed79 = t467;
    *(uint64_t*)0x7fff001fed78 = v8760;

    // 0x140076473: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t468;
    *(uint8_t*)0x7fff001fed76 = t469;
    *(uint8_t*)0x7fff001fed75 = t470;
    *(uint8_t*)0x7fff001fed74 = t471;
    *(uint8_t*)0x7fff001fed73 = t472;
    *(uint8_t*)0x7fff001fed72 = t473;
    *(uint8_t*)0x7fff001fed71 = t474;
    *(uint64_t*)0x7fff001fed70 = v8773;

    // 0x140076482: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t475;
    *(uint8_t*)0x7fff001fed66 = t476;
    *(uint8_t*)0x7fff001fed65 = t477;
    *(uint8_t*)0x7fff001fed64 = t478;
    *(uint8_t*)0x7fff001fed63 = t479;
    *(uint8_t*)0x7fff001fed62 = t480;
    *(uint8_t*)0x7fff001fed61 = t481;
    *(uint64_t*)0x7fff001fed60 = v8786;

    // 0x140076491: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t482;
    *(uint8_t*)0x7fff001fed5e = t483;
    *(uint8_t*)0x7fff001fed5d = t484;
    *(uint8_t*)0x7fff001fed5c = t485;
    *(uint8_t*)0x7fff001fed5b = t486;
    *(uint8_t*)0x7fff001fed5a = t487;
    *(uint8_t*)0x7fff001fed59 = t488;
    *(uint64_t*)0x7fff001fed58 = v8799;

    // 0x1400764a0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8812;

    // 0x1400764af: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8825;

    // 0x1400764be: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t489;
    *(uint8_t*)0x7fff001fed46 = t490;
    *(uint8_t*)0x7fff001fed45 = t491;
    *(uint8_t*)0x7fff001fed44 = t492;
    *(uint8_t*)0x7fff001fed43 = t493;
    *(uint8_t*)0x7fff001fed42 = t494;
    *(uint8_t*)0x7fff001fed41 = t495;
    *(uint64_t*)0x7fff001fed40 = v8838;

    // 0x1400764cd: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8851;

    // 0x1400764dc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8864;

    // 0x1400764f5: mov qword ptr [rcx + rsi], rdi
    *(uint64_t*)0x7fff001ff060 = v8881;

    // 0x14007650f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf138954b938bd1c;

    // 0x14007651d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8931;

    // 0x140076525: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8944;

    // 0x140076561: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v9003;

    // 0x14007659c: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v9085;

    // 0x1400765ab: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v9104;

    // 0x1400765cd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2400de02d9c5b9e2;

    // 0x140076612: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x975f051a35bb214c;

    // 0x140076626: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v8957;

    // 0x14007665e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x550911ae49149192;

    // 0x14007667c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v9348;

    // 0x14007669e: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v9371;

    // 0x140076702: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9494;

    // 0x14007670c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9518;

    // 0x140076745: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x4f;
    *(uint8_t*)0x7fff001fee46 = 0x88;
    *(uint8_t*)0x7fff001fee45 = 0x2;
    *(uint8_t*)0x7fff001fee44 = 0x8c;
    *(uint8_t*)0x7fff001fee43 = 0x5a;
    *(uint8_t*)0x7fff001fee42 = 0x88;
    *(uint8_t*)0x7fff001fee41 = 0xf4;
    *(uint64_t*)0x7fff001fee40 = v9526;

    // 0x140076749: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t496;
    *(uint8_t*)0x7fff001fee4e = t497;
    *(uint8_t*)0x7fff001fee4d = t498;
    *(uint8_t*)0x7fff001fee4c = t499;
    *(uint8_t*)0x7fff001fee4b = t500;
    *(uint8_t*)0x7fff001fee4a = t501;
    *(uint8_t*)0x7fff001fee49 = t502;
    *(uint64_t*)0x7fff001fee48 = v9598;

    // 0x1400767a4: mov qword ptr [r12 + 0x10], rax
    *(uint64_t*)0x7fff001fee50 = v9705;

    // 0x1400767a9: mov qword ptr [r12 + 0x18], rsi
    *(uint64_t*)0x7fff001fee58 = v9713;

    // 0x1400767bf: mov qword ptr [r12 + 0x48], r8
    *(uint64_t*)0x7fff001fee88 = v9757;

    // 0x1400767d5: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t503;
    *(uint8_t*)0x7fff001fee96 = t504;
    *(uint8_t*)0x7fff001fee95 = t505;
    *(uint8_t*)0x7fff001fee94 = t506;
    *(uint8_t*)0x7fff001fee93 = t507;
    *(uint8_t*)0x7fff001fee92 = t508;
    *(uint8_t*)0x7fff001fee91 = t509;
    *(uint64_t*)0x7fff001fee90 = v9790;

    // 0x1400767eb: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t510;
    *(uint8_t*)0x7fff001feece = t511;
    *(uint8_t*)0x7fff001feecd = t512;
    *(uint8_t*)0x7fff001feecc = t513;
    *(uint8_t*)0x7fff001feecb = t514;
    *(uint8_t*)0x7fff001feeca = t515;
    *(uint8_t*)0x7fff001feec9 = t516;
    *(uint64_t*)0x7fff001feec8 = v9823;

    // 0x140076805: mov qword ptr [r12 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v9848;

    // 0x140076829: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v9879;

    // 0x140076846: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t517;
    *(uint8_t*)0x7fff001fef3e = t518;
    *(uint8_t*)0x7fff001fef3d = t519;
    *(uint8_t*)0x7fff001fef3c = t520;
    *(uint8_t*)0x7fff001fef3b = t521;
    *(uint8_t*)0x7fff001fef3a = t522;
    *(uint8_t*)0x7fff001fef39 = t523;
    *(uint64_t*)0x7fff001fef38 = v9914;

    // 0x140076866: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t524;
    *(uint8_t*)0x7fff001fef66 = t525;
    *(uint8_t*)0x7fff001fef65 = t526;
    *(uint8_t*)0x7fff001fef64 = t527;
    *(uint8_t*)0x7fff001fef63 = t528;
    *(uint8_t*)0x7fff001fef62 = t529;
    *(uint8_t*)0x7fff001fef61 = t530;
    *(uint64_t*)0x7fff001fef60 = v9949;

    // 0x140076894: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t531;
    *(uint8_t*)0x7fff001fef96 = t532;
    *(uint8_t*)0x7fff001fef95 = t533;
    *(uint8_t*)0x7fff001fef94 = t534;
    *(uint8_t*)0x7fff001fef93 = t535;
    *(uint8_t*)0x7fff001fef92 = t536;
    *(uint8_t*)0x7fff001fef91 = t537;
    *(uint64_t*)0x7fff001fef90 = v10014;

    // 0x1400768b1: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t538;
    *(uint8_t*)0x7fff001fef9e = t539;
    *(uint8_t*)0x7fff001fef9d = t540;
    *(uint8_t*)0x7fff001fef9c = t541;
    *(uint8_t*)0x7fff001fef9b = t542;
    *(uint8_t*)0x7fff001fef9a = t543;
    *(uint8_t*)0x7fff001fef99 = t544;
    *(uint64_t*)0x7fff001fef98 = v10049;

    // 0x1400768fd: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v10115;

    // 0x140076905: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v10123;

    // 0x14007694f: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t545;
    *(uint8_t*)0x7fff001fefb6 = t546;
    *(uint8_t*)0x7fff001fefb5 = t547;
    *(uint8_t*)0x7fff001fefb4 = t548;
    *(uint8_t*)0x7fff001fefb3 = t549;
    *(uint8_t*)0x7fff001fefb2 = t550;
    *(uint8_t*)0x7fff001fefb1 = t551;
    *(uint64_t*)0x7fff001fefb0 = v10207;

    // 0x14007699e: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v10275;

    // 0x1400769a6: mov qword ptr [r12 + 0x180], rsi
    *(uint64_t*)0x7fff001fefc0 = v10283;

    // 0x1400769c3: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10321;

    // 0x140076a0d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10395;

    // 0x140076a41: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10448;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v10539;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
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
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t552;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v10292;
    *(uint8_t*)0x7fff001ff066 = v10293;
    *(uint8_t*)0x7fff001ff065 = v10294;
    *(uint8_t*)0x7fff001ff064 = v10295;
    *(uint8_t*)0x7fff001ff063 = v10296;
    *(uint8_t*)0x7fff001ff062 = v10297;
    *(uint8_t*)0x7fff001ff061 = v10298;
    *(uint8_t*)0x7fff001ff05f = v10216;
    *(uint8_t*)0x7fff001ff05e = v10217;
    *(uint8_t*)0x7fff001ff05d = v10218;
    *(uint8_t*)0x7fff001ff05c = v10219;
    *(uint8_t*)0x7fff001ff05b = v10220;
    *(uint8_t*)0x7fff001ff05a = v10221;
    *(uint8_t*)0x7fff001ff059 = v10222;
    *(uint128_t*)0x7fff001ff058 = v10625;
    *(uint128_t*)0x7fff001ff048 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t553;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v10058;
    *(uint8_t*)0x7fff001ff046 = v10059;
    *(uint8_t*)0x7fff001ff045 = v10060;
    *(uint8_t*)0x7fff001ff044 = v10061;
    *(uint8_t*)0x7fff001ff043 = v10062;
    *(uint8_t*)0x7fff001ff042 = v10063;
    *(uint8_t*)0x7fff001ff041 = v10064;
    *(uint8_t*)0x7fff001ff040 = v10065;
    *(uint8_t*)0x7fff001ff03f = v10023;
    *(uint8_t*)0x7fff001ff03e = v10024;
    *(uint8_t*)0x7fff001ff03d = v10025;
    *(uint8_t*)0x7fff001ff03c = v10026;
    *(uint8_t*)0x7fff001ff03b = v10027;
    *(uint8_t*)0x7fff001ff03a = v10028;
    *(uint8_t*)0x7fff001ff039 = v10029;
    *(uint128_t*)0x7fff001ff038 = v10686;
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
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t554;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2535;
    *(uint8_t*)0x7fff001ff016 = v2536;
    *(uint8_t*)0x7fff001ff015 = v2537;
    *(uint8_t*)0x7fff001ff014 = v2538;
    *(uint8_t*)0x7fff001ff013 = v2539;
    *(uint8_t*)0x7fff001ff012 = v2540;
    *(uint8_t*)0x7fff001ff011 = v2541;
    *(uint8_t*)0x7fff001ff010 = v2542;
    *(uint8_t*)0x7fff001ff00f = v9958;
    *(uint8_t*)0x7fff001ff00e = v9959;
    *(uint8_t*)0x7fff001ff00d = v9960;
    *(uint8_t*)0x7fff001ff00c = v9961;
    *(uint8_t*)0x7fff001ff00b = v9962;
    *(uint8_t*)0x7fff001ff00a = v9963;
    *(uint8_t*)0x7fff001ff009 = v9964;
    *(uint128_t*)0x7fff001ff008 = v10777;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t555;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2494;
    *(uint8_t*)0x7fff001feff6 = v2495;
    *(uint8_t*)0x7fff001feff5 = v2496;
    *(uint8_t*)0x7fff001feff4 = v2497;
    *(uint8_t*)0x7fff001feff3 = v2498;
    *(uint8_t*)0x7fff001feff2 = v2499;
    *(uint8_t*)0x7fff001feff1 = v2500;
    *(uint8_t*)0x7fff001feff0 = v2501;
    *(uint8_t*)0x7fff001fefef = v6972;
    *(uint8_t*)0x7fff001fefee = v6973;
    *(uint8_t*)0x7fff001fefed = v6974;
    *(uint8_t*)0x7fff001fefec = v6975;
    *(uint8_t*)0x7fff001fefeb = v6976;
    *(uint8_t*)0x7fff001fefea = v6977;
    *(uint8_t*)0x7fff001fefe9 = v6978;
    *(uint128_t*)0x7fff001fefe8 = v10838;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t556;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v9923;
    *(uint8_t*)0x7fff001fefe6 = v9924;
    *(uint8_t*)0x7fff001fefe5 = v9925;
    *(uint8_t*)0x7fff001fefe4 = v9926;
    *(uint8_t*)0x7fff001fefe3 = v9927;
    *(uint8_t*)0x7fff001fefe2 = v9928;
    *(uint8_t*)0x7fff001fefe1 = v9929;
    *(uint8_t*)0x7fff001fefdf = v9888;
    *(uint8_t*)0x7fff001fefde = v9889;
    *(uint8_t*)0x7fff001fefdd = v9890;
    *(uint8_t*)0x7fff001fefdc = v9891;
    *(uint8_t*)0x7fff001fefdb = v9892;
    *(uint8_t*)0x7fff001fefda = v9893;
    *(uint8_t*)0x7fff001fefd9 = v9894;
    *(uint128_t*)0x7fff001fefd8 = v10869;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t557;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2450;
    *(uint8_t*)0x7fff001fefd6 = v2451;
    *(uint8_t*)0x7fff001fefd5 = v2452;
    *(uint8_t*)0x7fff001fefd4 = v2453;
    *(uint8_t*)0x7fff001fefd3 = v2454;
    *(uint8_t*)0x7fff001fefd2 = v2455;
    *(uint8_t*)0x7fff001fefd1 = v2456;
    *(uint8_t*)0x7fff001fefd0 = v2457;
    *(uint8_t*)0x7fff001fefcf = v2431;
    *(uint8_t*)0x7fff001fefce = v2432;
    *(uint8_t*)0x7fff001fefcd = v2433;
    *(uint8_t*)0x7fff001fefcc = v2434;
    *(uint8_t*)0x7fff001fefcb = v2435;
    *(uint8_t*)0x7fff001fefca = v2436;
    *(uint8_t*)0x7fff001fefc9 = v2437;
    *(uint128_t*)0x7fff001fefc8 = v10900;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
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
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x3d;
    *(uint128_t*)0x7fff001fefa8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef78 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t558;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v9832;
    *(uint8_t*)0x7fff001fef76 = v9833;
    *(uint8_t*)0x7fff001fef75 = v9834;
    *(uint8_t*)0x7fff001fef74 = v9835;
    *(uint8_t*)0x7fff001fef73 = v9836;
    *(uint8_t*)0x7fff001fef72 = v9837;
    *(uint8_t*)0x7fff001fef71 = v9838;
    *(uint8_t*)0x7fff001fef6f = v2214;
    *(uint8_t*)0x7fff001fef6e = v2215;
    *(uint8_t*)0x7fff001fef6d = v2216;
    *(uint8_t*)0x7fff001fef6c = v2217;
    *(uint8_t*)0x7fff001fef6b = v2218;
    *(uint8_t*)0x7fff001fef6a = v2219;
    *(uint8_t*)0x7fff001fef69 = v2220;
    *(uint128_t*)0x7fff001fef68 = v11081;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t559;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2184;
    *(uint8_t*)0x7fff001fef46 = v2185;
    *(uint8_t*)0x7fff001fef45 = v2186;
    *(uint8_t*)0x7fff001fef44 = v2187;
    *(uint8_t*)0x7fff001fef43 = v2188;
    *(uint8_t*)0x7fff001fef42 = v2189;
    *(uint8_t*)0x7fff001fef41 = v2190;
    *(uint8_t*)0x7fff001fef3f = v9799;
    *(uint8_t*)0x7fff001fef3e = v9800;
    *(uint8_t*)0x7fff001fef3d = v9801;
    *(uint8_t*)0x7fff001fef3c = v9802;
    *(uint8_t*)0x7fff001fef3b = v9803;
    *(uint8_t*)0x7fff001fef3a = v9804;
    *(uint8_t*)0x7fff001fef39 = v9805;
    *(uint128_t*)0x7fff001fef38 = v11172;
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
    *(bytes<0>*)<sym> = t560;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2143;
    *(uint8_t*)0x7fff001fef26 = v2144;
    *(uint8_t*)0x7fff001fef25 = v2145;
    *(uint8_t*)0x7fff001fef24 = v2146;
    *(uint8_t*)0x7fff001fef23 = v2147;
    *(uint8_t*)0x7fff001fef22 = v2148;
    *(uint8_t*)0x7fff001fef21 = v2149;
    *(uint8_t*)0x7fff001fef20 = v2150;
    *(uint8_t*)0x7fff001fef1f = v2124;
    *(uint8_t*)0x7fff001fef1e = v2125;
    *(uint8_t*)0x7fff001fef1d = v2126;
    *(uint8_t*)0x7fff001fef1c = v2127;
    *(uint8_t*)0x7fff001fef1b = v2128;
    *(uint8_t*)0x7fff001fef1a = v2129;
    *(uint8_t*)0x7fff001fef19 = v2130;
    *(uint128_t*)0x7fff001fef18 = v11233;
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
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t561;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v9618;
    *(uint8_t*)0x7fff001feef6 = v9619;
    *(uint8_t*)0x7fff001feef5 = v9620;
    *(uint8_t*)0x7fff001feef4 = v9621;
    *(uint8_t*)0x7fff001feef3 = v9622;
    *(uint8_t*)0x7fff001feef2 = v9623;
    *(uint8_t*)0x7fff001feef1 = v9624;
    *(uint8_t*)0x7fff001feeef = v9607;
    *(uint8_t*)0x7fff001feeee = v9608;
    *(uint8_t*)0x7fff001feeed = v9609;
    *(uint8_t*)0x7fff001feeec = v9610;
    *(uint8_t*)0x7fff001feeeb = v9611;
    *(uint8_t*)0x7fff001feeea = v9612;
    *(uint8_t*)0x7fff001feee9 = v9613;
    *(uint128_t*)0x7fff001feee8 = v11324;

    // 0x1418234a9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feee8 = v11379;

    // 0x1418234ba: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff08f = 0x5f;
    *(uint8_t*)0x7fff001ff08e = 0x26;
    *(uint8_t*)0x7fff001ff08d = 0x8;
    *(uint8_t*)0x7fff001ff08c = 0x5a;
    *(uint8_t*)0x7fff001ff08b = 0xc1;
    *(uint8_t*)0x7fff001ff08a = 0x51;
    *(uint8_t*)0x7fff001ff089 = 0x4d;
    *(uint64_t*)0x7fff001ff088 = v11400;

    // 0x141784e8b: push rbp
    *(uint8_t*)0x7fff001feed7 = t562;
    *(uint8_t*)0x7fff001feed6 = t563;
    *(uint8_t*)0x7fff001feed5 = t564;
    *(uint8_t*)0x7fff001feed4 = t565;
    *(uint8_t*)0x7fff001feed3 = t566;
    *(uint8_t*)0x7fff001feed2 = t567;
    *(uint8_t*)0x7fff001feed1 = t568;
    *(uint64_t*)0x7fff001feed0 = v10535;

    // 0x141784e9a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fee4f = 0x9;
    *(uint8_t*)0x7fff001fee4e = 0xc3;
    *(uint8_t*)0x7fff001fee4d = 0x8e;
    *(uint8_t*)0x7fff001fee4c = 0x8e;
    *(uint8_t*)0x7fff001fee4b = 0xc;
    *(uint8_t*)0x7fff001fee4a = 0x72;
    *(uint8_t*)0x7fff001fee49 = 0x40;
    *(uint64_t*)0x7fff001fee48 = v11461;

    // 0x141784ea6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t569;
    *(uint8_t*)0x7fff001fee8e = t570;
    *(uint8_t*)0x7fff001fee8d = t571;
    *(uint8_t*)0x7fff001fee8c = t572;
    *(uint8_t*)0x7fff001fee8b = t573;
    *(uint8_t*)0x7fff001fee8a = t574;
    *(uint8_t*)0x7fff001fee89 = t575;
    *(uint64_t*)0x7fff001fee88 = v11474;

    // 0x141784eaf: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11487;

    // 0x141784edf: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb022325ea55fddff;

    // 0x141784ee5: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11533;

    // 0x141784ef8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb022325ea55fde00;

    // 0x141784f0c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xc1508fe39f24cce6;

    // 0x141784f1d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xc1508fe39f24cce5;

    // 0x141784f23: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001feece = 0x1;

    // 0x141784f2c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001feeb8 = v11607;

    // 0x141784f39: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11624;

    // 0x141784f4a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001feeb7 = t576;
    *(uint8_t*)0x7fff001feeb6 = t577;
    *(uint8_t*)0x7fff001feeb5 = t578;
    *(uint8_t*)0x7fff001feeb4 = t579;
    *(uint8_t*)0x7fff001feeb3 = t580;
    *(uint8_t*)0x7fff001feeb2 = t581;
    *(uint8_t*)0x7fff001feeb1 = t582;
    *(uint64_t*)0x7fff001feeb0 = v11639;

    // 0x141784f5e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xf0;
    *(uint64_t*)0x7fff001fee58 = v11654;

    // 0x141784f6a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x1;
    *(uint8_t*)0x7fff001fee53 = 0x40;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x3d;
    *(uint64_t*)0x7fff001fee50 = v11667;

    // 0x141784f76: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v11680;

    // 0x141784f8a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fedc7 = t583;
    *(uint8_t*)0x7fff001fedc6 = t584;
    *(uint8_t*)0x7fff001fedc5 = t585;
    *(uint8_t*)0x7fff001fedc4 = t586;
    *(uint8_t*)0x7fff001fedc3 = t587;
    *(uint8_t*)0x7fff001fedc2 = t588;
    *(uint8_t*)0x7fff001fedc1 = t589;
    *(uint64_t*)0x7fff001fedc0 = v11695;

    // 0x141784f99: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fedef = t590;
    *(uint8_t*)0x7fff001fedee = t591;
    *(uint8_t*)0x7fff001feded = t592;
    *(uint8_t*)0x7fff001fedec = t593;
    *(uint8_t*)0x7fff001fedeb = t594;
    *(uint8_t*)0x7fff001fedea = t595;
    *(uint8_t*)0x7fff001fede9 = t596;
    *(uint64_t*)0x7fff001fede8 = v11708;

    // 0x141784fa8: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11721;

    // 0x141784fb7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11734;

    // 0x141784fc6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fedaf = t597;
    *(uint8_t*)0x7fff001fedae = t598;
    *(uint8_t*)0x7fff001fedad = t599;
    *(uint8_t*)0x7fff001fedac = t600;
    *(uint8_t*)0x7fff001fedab = t601;
    *(uint8_t*)0x7fff001fedaa = t602;
    *(uint8_t*)0x7fff001feda9 = t603;
    *(uint64_t*)0x7fff001feda8 = v11747;

    // 0x141784fd5: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11760;

    // 0x141784fe4: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11773;

    // 0x141784ff3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11786;

    // 0x141784ffe: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001feeaf = t604;
    *(uint8_t*)0x7fff001feeae = t605;
    *(uint8_t*)0x7fff001feead = t606;
    *(uint8_t*)0x7fff001feeac = t607;
    *(uint8_t*)0x7fff001feeab = t608;
    *(uint8_t*)0x7fff001feeaa = t609;
    *(uint8_t*)0x7fff001feea9 = t610;
    *(uint64_t*)0x7fff001feea8 = v11799;

    // 0x141785009: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x7f;
    *(uint8_t*)0x7fff001fee84 = 0xff;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x1f;
    *(uint8_t*)0x7fff001fee81 = 0xee;
    *(uint64_t*)0x7fff001fee80 = v11356;

    // 0x14178501e: cmp r12, 0x40
    *(bytes<0>*)<sym> = t611;

    // 0x141785022: adc r15d, 0
    *(bytes<0>*)<sym> = t612;

    // 0x141785034: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001feec0 = v11582;

    // 0x141785054: cmp r10, r12
    *(bytes<0>*)<sym> = 0x64747aa1e2cf2604;

    // 0x14178505a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fee98 = v11945;

    // 0x141785070: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v11637;

    // 0x14178508c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417850aa: mov qword ptr [r15 + r12], rax
    *(uint64_t*)0x7fff001fee30 = v12055;

    // 0x1417850c6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x78;

    // 0x141785128: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fede7 = 0x86;
    *(uint8_t*)0x7fff001fede6 = 0xd;
    *(uint8_t*)0x7fff001fede5 = 0x8d;
    *(uint8_t*)0x7fff001fede4 = 0x93;
    *(uint8_t*)0x7fff001fede3 = 0x9;
    *(uint8_t*)0x7fff001fede2 = 0xd2;
    *(uint8_t*)0x7fff001fede1 = 0x76;
    *(uint64_t*)0x7fff001fede0 = v12214;

    // 0x14178516b: mov qword ptr [r12 + rax], rcx
    *(uint64_t*)0x7fff001fee30 = v12268;

    // 0x14178519b: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t613;

    // 0x14178519f: adc eax, 0
    *(bytes<0>*)<sym> = t614;

    // 0x1417851d4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8f44e22e;

    // 0x1417851fe: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb0;

    // 0x141785219: movdqu xmmword ptr [rax + r15], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xc1;
    *(uint128_t*)0x7fff001fee30 = 0x14046c196e4315b208f44e22e;

    // 0x14178522e: cmp r15, 0x30
    *(bytes<0>*)<sym> = 0x8f44e22e;

    // 0x141785249: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fee97 = 0x5f;
    *(uint8_t*)0x7fff001fee96 = 0x26;
    *(uint8_t*)0x7fff001fee95 = 0x8;
    *(uint8_t*)0x7fff001fee94 = 0x5a;
    *(uint8_t*)0x7fff001fee93 = 0xc1;
    *(uint8_t*)0x7fff001fee92 = 0x51;
    *(uint8_t*)0x7fff001fee91 = 0x4d;
    *(uint64_t*)0x7fff001fee90 = v12221;

    // 0x14178526f: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v12266;

    // 0x1417852a1: cmp rcx, rax
    *(bytes<0>*)<sym> = t615;

    // 0x1417852a4: adc esi, 0x1cc85a1
    *(bytes<0>*)<sym> = t616;

    // 0x1417852dc: mov qword ptr [rbx + r15], rcx
    *(uint8_t*)0x7fff001fee37 = t617;
    *(uint8_t*)0x7fff001fee36 = t618;
    *(uint8_t*)0x7fff001fee35 = t619;
    *(uint8_t*)0x7fff001fee34 = t620;
    *(uint8_t*)0x7fff001fee33 = t621;
    *(uint8_t*)0x7fff001fee32 = t622;
    *(uint8_t*)0x7fff001fee31 = t623;
    *(uint64_t*)0x7fff001fee30 = v12834;

    // 0x1417852e4: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fedf7 = t624;
    *(uint8_t*)0x7fff001fedf6 = t625;
    *(uint8_t*)0x7fff001fedf5 = t626;
    *(uint8_t*)0x7fff001fedf4 = t627;
    *(uint8_t*)0x7fff001fedf3 = t628;
    *(uint8_t*)0x7fff001fedf2 = t629;
    *(uint8_t*)0x7fff001fedf1 = t630;
    *(uint64_t*)0x7fff001fedf0 = v12853;

    // 0x1417852ff: cmp rcx, rax
    *(bytes<0>*)<sym> = t631;

    // 0x141785302: adc r13d, 0
    *(bytes<0>*)<sym> = t632;

    // 0x14178540d: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001feeb8 = 0xcb21fe2b;

    // 0x141785452: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xca91ff8c28fe5f7f;

    // 0x1417854ce: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fee0f = t633;
    *(uint8_t*)0x7fff001fee0e = t634;
    *(uint8_t*)0x7fff001fee0d = t635;
    *(uint8_t*)0x7fff001fee0c = t636;
    *(uint8_t*)0x7fff001fee0b = t637;
    *(uint8_t*)0x7fff001fee0a = t638;
    *(uint8_t*)0x7fff001fee09 = t639;
    *(uint64_t*)0x7fff001fee08 = v13432;

    // 0x141785514: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fee07 = t640;
    *(uint8_t*)0x7fff001fee06 = t641;
    *(uint8_t*)0x7fff001fee05 = t642;
    *(uint8_t*)0x7fff001fee04 = t643;
    *(uint8_t*)0x7fff001fee03 = t644;
    *(uint8_t*)0x7fff001fee02 = t645;
    *(uint8_t*)0x7fff001fee01 = t646;
    *(uint64_t*)0x7fff001fee00 = v13512;

    // 0x14178552c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v13549;

    // 0x14178558b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fee17 = t647;
    *(uint8_t*)0x7fff001fee16 = t648;
    *(uint8_t*)0x7fff001fee15 = t649;
    *(uint8_t*)0x7fff001fee14 = t650;
    *(uint8_t*)0x7fff001fee13 = t651;
    *(uint8_t*)0x7fff001fee12 = t652;
    *(uint8_t*)0x7fff001fee11 = t653;
    *(uint64_t*)0x7fff001fee10 = v13666;

    // 0x1417855c4: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fedff = t654;
    *(uint8_t*)0x7fff001fedfe = t655;
    *(uint8_t*)0x7fff001fedfd = t656;
    *(uint8_t*)0x7fff001fedfc = t657;
    *(uint8_t*)0x7fff001fedfb = t658;
    *(uint8_t*)0x7fff001fedfa = t659;
    *(uint8_t*)0x7fff001fedf9 = t660;
    *(uint64_t*)0x7fff001fedf8 = v13737;

    // 0x1417855e8: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v13785;

    // 0x141785668: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v13940;

    // 0x14178567d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8a219945e70b785e;

    // 0x1417856bd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbacea62a425c5318;

    // 0x1417856c0: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001feecf = 0x0;

    // 0x141785700: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc9666ed005ed98e5;

    // 0x14178572c: mov dword ptr [r14 + r13], ecx
    *(uint8_t*)0x7fff001fee33 = 0xcb;
    *(uint8_t*)0x7fff001fee32 = 0x21;
    *(uint8_t*)0x7fff001fee31 = 0xfe;
    *(uint32_t*)0x7fff001fee30 = 0xcb21fe2b;

    // 0x141785846: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v14492;

    // 0x141785878: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v14547;

    // 0x1417858f6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fee1f = 0x97;
    *(uint8_t*)0x7fff001fee1e = 0x74;
    *(uint8_t*)0x7fff001fee1d = 0x47;
    *(uint8_t*)0x7fff001fee1c = 0x4a;
    *(uint8_t*)0x7fff001fee1b = 0x47;
    *(uint8_t*)0x7fff001fee1a = 0xf0;
    *(uint8_t*)0x7fff001fee19 = 0x3e;
    *(uint64_t*)0x7fff001fee18 = v14719;

    // 0x141785954: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14706;

    // 0x141785961: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v14855;

    // 0x1417859a1: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v14951;

    // 0x1417859b8: mov qword ptr [r13], r14
    *(uint8_t*)0x7fff001feeef = 0x97;
    *(uint8_t*)0x7fff001feeee = 0x74;
    *(uint8_t*)0x7fff001feeed = 0x47;
    *(uint8_t*)0x7fff001feeec = 0x4a;
    *(uint8_t*)0x7fff001feeeb = 0x47;
    *(uint8_t*)0x7fff001feeea = 0xf0;
    *(uint8_t*)0x7fff001feee9 = 0x3e;
    *(uint64_t*)0x7fff001feee8 = v14727;

    // 0x1417859bc: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001feef7 = t661;
    *(uint8_t*)0x7fff001feef6 = t662;
    *(uint8_t*)0x7fff001feef5 = t663;
    *(uint8_t*)0x7fff001feef4 = t664;
    *(uint8_t*)0x7fff001feef3 = t665;
    *(uint8_t*)0x7fff001feef2 = t666;
    *(uint8_t*)0x7fff001feef1 = t667;
    *(uint64_t*)0x7fff001feef0 = v14884;

    // 0x1417859c7: movzx r8d, al
    *(bytes<0>*)<sym> = t668;
    *(bytes<0>*)<sym> = t669;

    // 0x141785a21: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v15093;

    // 0x141785a2b: mov qword ptr [r13 + 0x18], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v15117;

    // 0x141785b4d: mov qword ptr [rcx + 0x10], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v15435;

    // 0x141785bb3: mov qword ptr [r8 + 0xa8], r11
    *(uint8_t*)0x7fff001fef97 = t670;
    *(uint8_t*)0x7fff001fef96 = t671;
    *(uint8_t*)0x7fff001fef95 = t672;
    *(uint8_t*)0x7fff001fef94 = t673;
    *(uint8_t*)0x7fff001fef93 = t674;
    *(uint8_t*)0x7fff001fef92 = t675;
    *(uint8_t*)0x7fff001fef91 = t676;
    *(uint64_t*)0x7fff001fef90 = v15305;

    // 0x141785bc0: mov qword ptr [r8 + 0xf0], r14
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v15317;

    // 0x141785bd4: mov qword ptr [r8 + 0x100], rbx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v15355;

    // 0x141785be8: mov qword ptr [r8 + 0x168], rcx
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v15661;

    // 0x141785ce3: mov qword ptr [rdx + 0x160], r14
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v15653;

    // 0x141785cf0: mov qword ptr [rdx + 0x170], r8
    *(uint8_t*)0x7fff001ff05f = t677;
    *(uint8_t*)0x7fff001ff05e = t678;
    *(uint8_t*)0x7fff001ff05d = t679;
    *(uint8_t*)0x7fff001ff05c = t680;
    *(uint8_t*)0x7fff001ff05b = t681;
    *(uint8_t*)0x7fff001ff05a = t682;
    *(uint8_t*)0x7fff001ff059 = t683;
    *(uint64_t*)0x7fff001ff058 = v15748;

    // 0x141785d09: mov qword ptr [rdx + 0x180], r12
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v15998;

    // 0x141785d10: mov qword ptr [rdx + 0x178], rcx
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v15990;

    // 0x141785d5e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff087 = 0xf0;
    *(uint8_t*)0x7fff001ff086 = 0xb4;
    *(uint8_t*)0x7fff001ff085 = 0x54;
    *(uint8_t*)0x7fff001ff084 = 0x9a;
    *(uint8_t*)0x7fff001ff083 = 0x1a;
    *(uint8_t*)0x7fff001ff082 = 0x7e;
    *(uint8_t*)0x7fff001ff081 = 0xeb;
    *(uint64_t*)0x7fff001ff080 = v16078;

    // 0x1404275e4: call 0x14038d18e
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x1;
    *(uint8_t*)0x7fff001feee3 = 0x40;
    *(uint8_t*)0x7fff001feee2 = 0x42;
    *(uint8_t*)0x7fff001feee1 = 0x75;
    *(uint64_t*)0x7fff001feee0 = 0x1404275e9;
```
