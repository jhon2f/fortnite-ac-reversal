# Devirtualized pseudocode — chain driver_14040e323

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040e323` |
| seed | `0xcbc5433985a0ad39` |
| insns_emulated | `3595` |
| expected_insns | `964` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x665bb55253f16efb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 916 |
| raw mem_writes | 6181 |
| stmts after lifting | 2043 |
| constant-only writes before fold | 1130 |
| constant-only writes after fold  | 1130 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 613 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x665bb55253f15ae9
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x665bb55253f16efd
```

## CSE common sub-expressions

```
    t1 = (v4596 & v4594)
    t2 = (v4527 & v4594)
    t3 = (v4612 >> 0x29)
    t4 = (v4693 >> 0x28)
    t5 = zext<?>(v4717)
    t6 = (v4529 & v4594)
    t7 = (v4749 << 0x29)
    t8 = (v4774 | v4734)
    t9 = (v4788 & v4508)
   t10 = (v4831 - v4410)
   t11 = (v5077 - v4854)
   t12 = (v5104 + v4854)
   t13 = (v5108 + v4410)
   t14 = (v5188 ^ v5184)
   t15 = (v5190 * v5184)
   t16 = (v5201 >> 0x3c)
   t17 = (v5210 >> 0x20)
   t18 = (v5212 >> (zext<64>(extract<7:0>(v5203)) & 0x3f))
   t19 = (v5219 ^ v5197)
   t20 = (v5250 * v5184)
   t21 = (v5263 ^ v5261)
   t22 = (v5265 * v5261)
   t23 = (v5276 >> 0x3c)
   t24 = (v5285 >> 0x20)
   t25 = (v5287 >> (zext<64>(extract<7:0>(v5278)) & 0x3f))
   t26 = (v5294 ^ v5272)
   t27 = (v5301 * v5261)
   t28 = (v5308 ^ v5257)
   t29 = (v5321 ^ v5319)
   t30 = (v5323 * v5319)
   t31 = (v5334 >> 0x3c)
   t32 = (v5343 >> 0x20)
   t33 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
   t34 = (v5359 ^ v5312)
   t35 = (v5352 ^ v5330)
   t36 = (v5368 * v5319)
   t37 = (v5375 ^ v5257)
   t38 = (v5386 ^ v5379)
   t39 = (v5388 | v5361)
   t40 = (v5404 ^ v5402)
   t41 = (v5408 * v5402)
   t42 = (v5419 >> 0x3c)
   t43 = (v5428 >> 0x20)
   t44 = (v5430 >> (zext<64>(extract<7:0>(v5421)) & 0x3f))
   t45 = (v5437 ^ v5415)
   t46 = (v5444 * v5402)
   t47 = (v5451 ^ v5257)
   t48 = (v5462 ^ v5455)
   t49 = (v5464 | v5395)
   t50 = concat(0x0, ((v5537 == 1) ? 0x1 : 0x0))
   t51 = (v5545 ^ v5543)
   t52 = (v5547 * v5543)
   t53 = (v5558 >> 0x3c)
   t54 = (v5567 >> 0x20)
   t55 = (v5569 >> (zext<64>(extract<7:0>(v5560)) & 0x3f))
   t56 = zext<?>(v5583)
   t57 = (v5576 ^ v5554)
   t58 = (v5602 * v5543)
   t59 = (v5609 ^ v5257)
   t60 = (v5613 - v5620)
   t61 = (v5636 + v5628)
   t62 = (v5650 ^ v5646)
   t63 = (v5652 * v5646)
   t64 = (v5663 >> 0x3c)
   t65 = (v5672 >> 0x20)
   t66 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
   t67 = (v5638 * v5584)
   t68 = (v5688 + v5620)
   t69 = (v5681 ^ v5659)
   t70 = (v5700 * v5646)
   t71 = (v5713 ^ v5711)
   t72 = (v5715 * v5711)
   t73 = (v5726 >> 0x3c)
   t74 = (v5735 >> 0x20)
   t75 = (v5737 >> (zext<64>(extract<7:0>(v5728)) & 0x3f))
   t76 = (v5744 ^ v5722)
   t77 = (v5751 * v5711)
   t78 = (v5758 ^ v5707)
   t79 = (v5771 ^ v5769)
   t80 = (v5773 * v5769)
   t81 = (v5784 >> 0x3c)
   t82 = (v5793 >> 0x20)
   t83 = (v5795 >> (zext<64>(extract<7:0>(v5786)) & 0x3f))
   t84 = (v5809 ^ v5762)
   t85 = (v5802 ^ v5780)
   t86 = (v5818 * v5769)
   t87 = (v5825 ^ v5707)
   t88 = (v5836 ^ v5829)
   t89 = (v5838 | v5811)
   t90 = (v5854 ^ v5852)
   t91 = (v5856 * v5852)
   t92 = (v5867 >> 0x3c)
   t93 = (v5876 >> 0x20)
   t94 = (v5878 >> (zext<64>(extract<7:0>(v5869)) & 0x3f))
   t95 = (v5885 ^ v5863)
   t96 = (v5892 * v5852)
   t97 = (v5899 ^ v5707)
   t98 = (v5910 ^ v5903)
   t99 = (v5932 - v5692)
  t100 = (v5912 | v5845)
  t101 = concat(0x0, ((v5971 == 1) ? 0x1 : 0x0))
  t102 = (v5979 ^ v5977)
  t103 = (v5981 * v5977)
  t104 = (v5992 >> 0x3c)
  t105 = (v6001 >> 0x20)
  t106 = (v6003 >> (zext<64>(extract<7:0>(v5994)) & 0x3f))
  t107 = zext<?>(v6017)
  t108 = (v6010 ^ v5988)
  t109 = (v6038 * v5977)
  t110 = (v6045 ^ v5707)
  t111 = (v6056 - v5692)
  t112 = (v6058 - v5955)
  t113 = (v6116 + v6066)
  t114 = (v6118 * v6025)
  t115 = (v5955 + v6345)
  t116 = (v6360 + v5692)
  t117 = (v6370 - v6362)
  t118 = (v6466 - v5692)
  t119 = (v6473 - v5955)
  t120 = (v6481 - v6345)
  t121 = (v6489 - v6393)
  t122 = (v6505 + v6497)
  t123 = (v6362 + v3326)
  t124 = (v6515 + v6393)
  t125 = (v6531 + v6523)
  t126 = (v6579 - v6076)
  t127 = (v6609 * v6581)
  t128 = (v6617 - v6577)
  t129 = (v6619 - v6611)
  t130 = (v6639 + v6611)
  t131 = (v6615 - v6643)
  t132 = (v6651 * v6659)
  t133 = (v6643 + v6627)
  t134 = (v6665 + v6661)
  t135 = (v6661 + v6643)
  t136 = -(v6675)
  t137 = (v6724 + v6667)
  t138 = (v6756 - v6749)
  t139 = (v6766 + v6758)
  t140 = (v6600 | v6659)
  t141 = (v6802 | v6809)
  t142 = (v6768 * v6816)
  t143 = (v6778 + v6823)
  t144 = (v6866 >> 0x25)
  t145 = (v6868 & v6913)
  t146 = zext<?>(v6939)
  t147 = (v6995 << 0x25)
  t148 = (v7003 | v6924)
  t149 = (v7019 * v7010)
  t150 = (v7010 * v7033)
  t151 = (v7049 + v3365)
  t152 = (v7084 | v6809)
  t153 = (v7091 * v7065)
  t154 = (v7098 + v7041)
  t155 = (v7132 - v7125)
  t156 = (v7142 + v7134)
  t157 = (v7144 * v6816)
  t158 = (v7154 + v7162)
  t159 = (v6602 * v7189)
  t160 = (v7201 - v7197)
  t161 = (v7213 + v7197)
  t162 = (v7187 + v7217)
  t163 = (v7189 - v7217)
  t164 = (v7241 - v7217)
  t165 = (v7233 * v7251)
  t166 = (v7225 + v7253)
  t167 = (v7243 - v7253)
  t168 = (v7273 + v7257)
  t169 = (v7305 - v7298)
  t170 = (v7315 + v7307)
  t171 = (v7317 * v6816)
  t172 = (v7331 + v7325)
  t173 = (v6049 + v7360)
  t174 = (v7398 + v7390)
  t175 = (v7400 * v7251)
  t176 = (v7410 + v7418)
  t177 = (v7492 * v5584)
  t178 = (v7482 - v7500)
  t179 = (v7512 + v7504)
  t180 = (v7504 - v7522)
  t181 = (v7534 + v7526)
  t182 = (v7536 * v7251)
  t183 = (v7526 - v7544)
  t184 = (v7556 + v7548)
  t185 = (v7548 - v7566)
  t186 = (v7578 + v7570)
  t187 = (v7592 + v7500)
  t188 = (v7600 + v7522)
  t189 = (v7608 + v7544)
  t190 = (v7616 + v7566)
  t191 = (v7640 + v7632)
  t192 = (v7642 + v6545)
  t193 = extract<63:56>(v2048)
  t194 = extract<55:48>(v2048)
  t195 = extract<47:40>(v2048)
  t196 = extract<39:32>(v2048)
  t197 = extract<31:24>(v2048)
  t198 = extract<23:16>(v2048)
  t199 = extract<15:8>(v2048)
  t200 = extract<63:56>(v2050)
  t201 = extract<55:48>(v2050)
  t202 = extract<47:40>(v2050)
  t203 = extract<39:32>(v2050)
  t204 = extract<31:24>(v2050)
  t205 = extract<23:16>(v2050)
  t206 = extract<15:8>(v2050)
  t207 = extract<63:56>(v2054)
  t208 = extract<55:48>(v2054)
  t209 = extract<47:40>(v2054)
  t210 = extract<39:32>(v2054)
  t211 = extract<31:24>(v2054)
  t212 = extract<23:16>(v2054)
  t213 = extract<15:8>(v2054)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2056)
  t222 = extract<55:48>(v2056)
  t223 = extract<47:40>(v2056)
  t224 = extract<39:32>(v2056)
  t225 = extract<31:24>(v2056)
  t226 = extract<23:16>(v2056)
  t227 = extract<15:8>(v2056)
  t228 = extract<63:56>(v2051)
  t229 = extract<55:48>(v2051)
  t230 = extract<47:40>(v2051)
  t231 = extract<39:32>(v2051)
  t232 = extract<31:24>(v2051)
  t233 = extract<23:16>(v2051)
  t234 = extract<15:8>(v2051)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2055)
  t243 = extract<55:48>(v2055)
  t244 = extract<47:40>(v2055)
  t245 = extract<39:32>(v2055)
  t246 = extract<31:24>(v2055)
  t247 = extract<23:16>(v2055)
  t248 = extract<15:8>(v2055)
  t249 = extract<63:56>(v2057)
  t250 = extract<55:48>(v2057)
  t251 = extract<47:40>(v2057)
  t252 = extract<39:32>(v2057)
  t253 = extract<31:24>(v2057)
  t254 = extract<23:16>(v2057)
  t255 = extract<15:8>(v2057)
  t256 = extract<63:56>(v2403)
  t257 = extract<55:48>(v2403)
  t258 = extract<47:40>(v2403)
  t259 = extract<39:32>(v2403)
  t260 = extract<31:24>(v2403)
  t261 = extract<23:16>(v2403)
  t262 = extract<15:8>(v2403)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2049)
  t271 = extract<55:48>(v2049)
  t272 = extract<47:40>(v2049)
  t273 = extract<39:32>(v2049)
  t274 = extract<31:24>(v2049)
  t275 = extract<23:16>(v2049)
  t276 = extract<15:8>(v2049)
  t277 = extract<63:56>(v3339)
  t278 = extract<55:48>(v3339)
  t279 = extract<47:40>(v3339)
  t280 = extract<39:32>(v3339)
  t281 = extract<31:24>(v3339)
  t282 = extract<23:16>(v3339)
  t283 = extract<15:8>(v3339)
  t284 = extract<63:56>(v3352)
  t285 = extract<55:48>(v3352)
  t286 = extract<47:40>(v3352)
  t287 = extract<39:32>(v3352)
  t288 = extract<31:24>(v3352)
  t289 = extract<23:16>(v3352)
  t290 = extract<15:8>(v3352)
  t291 = extract<63:56>(v3378)
  t292 = extract<55:48>(v3378)
  t293 = extract<47:40>(v3378)
  t294 = extract<39:32>(v3378)
  t295 = extract<31:24>(v3378)
  t296 = extract<23:16>(v3378)
  t297 = extract<15:8>(v3378)
  t298 = extract<63:56>(v3391)
  t299 = extract<55:48>(v3391)
  t300 = extract<47:40>(v3391)
  t301 = extract<39:32>(v3391)
  t302 = extract<31:24>(v3391)
  t303 = extract<23:16>(v3391)
  t304 = extract<15:8>(v3391)
  t305 = extract<63:56>(v3404)
  t306 = extract<55:48>(v3404)
  t307 = extract<47:40>(v3404)
  t308 = extract<39:32>(v3404)
  t309 = extract<31:24>(v3404)
  t310 = extract<23:16>(v3404)
  t311 = extract<15:8>(v3404)
  t312 = extract<63:56>(v3417)
  t313 = extract<55:48>(v3417)
  t314 = extract<47:40>(v3417)
  t315 = extract<39:32>(v3417)
  t316 = extract<31:24>(v3417)
  t317 = extract<23:16>(v3417)
  t318 = extract<15:8>(v3417)
  t319 = extract<63:56>(v3430)
  t320 = extract<55:48>(v3430)
  t321 = extract<47:40>(v3430)
  t322 = extract<39:32>(v3430)
  t323 = extract<31:24>(v3430)
  t324 = extract<23:16>(v3430)
  t325 = extract<15:8>(v3430)
  t326 = extract<63:56>(v3443)
  t327 = extract<55:48>(v3443)
  t328 = extract<47:40>(v3443)
  t329 = extract<39:32>(v3443)
  t330 = extract<31:24>(v3443)
  t331 = extract<23:16>(v3443)
  t332 = extract<15:8>(v3443)
  t333 = extract<63:56>(v3456)
  t334 = extract<55:48>(v3456)
  t335 = extract<47:40>(v3456)
  t336 = extract<39:32>(v3456)
  t337 = extract<31:24>(v3456)
  t338 = extract<23:16>(v3456)
  t339 = extract<15:8>(v3456)
  t340 = (v4605 - v4598)
  t341 = (extract<31:0>(v4614) + zext<?>(v4711))
  t342 = extract<63:56>(v4759)
  t343 = extract<55:48>(v4759)
  t344 = extract<47:40>(v4759)
  t345 = extract<39:32>(v4759)
  t346 = extract<31:24>(v4759)
  t347 = extract<23:16>(v4759)
  t348 = extract<15:8>(v4759)
  t349 = extract<63:56>(v4833)
  t350 = extract<55:48>(v4833)
  t351 = extract<47:40>(v4833)
  t352 = extract<39:32>(v4833)
  t353 = extract<31:24>(v4833)
  t354 = extract<23:16>(v4833)
  t355 = extract<15:8>(v4833)
  t356 = extract<63:56>(v5116)
  t357 = extract<55:48>(v5116)
  t358 = extract<47:40>(v5116)
  t359 = extract<39:32>(v5116)
  t360 = extract<31:24>(v5116)
  t361 = extract<23:16>(v5116)
  t362 = extract<15:8>(v5116)
  t363 = (extract<31:0>(v5541) & 0x1)
  t364 = extract<63:56>(v5584)
  t365 = extract<55:48>(v5584)
  t366 = extract<47:40>(v5584)
  t367 = extract<39:32>(v5584)
  t368 = extract<31:24>(v5583)
  t369 = extract<23:16>(v5583)
  t370 = extract<15:8>(v5583)
  t371 = (extract<31:0>(v5975) & 0x1)
  t372 = extract<63:56>(v6018)
  t373 = extract<55:48>(v6018)
  t374 = extract<47:40>(v6018)
  t375 = extract<39:32>(v6018)
  t376 = extract<31:24>(v6017)
  t377 = extract<23:16>(v6017)
  t378 = extract<15:8>(v6017)
  t379 = extract<63:56>(v6545)
  t380 = extract<55:48>(v6545)
  t381 = extract<47:40>(v6545)
  t382 = extract<39:32>(v6545)
  t383 = extract<31:24>(v6545)
  t384 = extract<23:16>(v6545)
  t385 = extract<15:8>(v6545)
  t386 = extract<63:56>(v6728)
  t387 = extract<55:48>(v6728)
  t388 = extract<47:40>(v6728)
  t389 = extract<39:32>(v6728)
  t390 = extract<31:24>(v6728)
  t391 = extract<23:16>(v6728)
  t392 = extract<15:8>(v6728)
  t393 = extract<63:56>(v6900)
  t394 = extract<55:48>(v6900)
  t395 = extract<47:40>(v6900)
  t396 = extract<39:32>(v6900)
  t397 = extract<31:24>(v6900)
  t398 = extract<23:16>(v6900)
  t399 = extract<15:8>(v6900)
  t400 = (extract<31:0>(v6877) + zext<?>(v6933))
  t401 = extract<63:56>(v6958)
  t402 = extract<55:48>(v6958)
  t403 = extract<47:40>(v6958)
  t404 = extract<39:32>(v6958)
  t405 = extract<31:24>(v6958)
  t406 = extract<23:16>(v6958)
  t407 = extract<15:8>(v6958)
  t408 = extract<63:56>(v6971)
  t409 = extract<55:48>(v6971)
  t410 = extract<47:40>(v6971)
  t411 = extract<39:32>(v6971)
  t412 = extract<31:24>(v6971)
  t413 = extract<23:16>(v6971)
  t414 = extract<15:8>(v6971)
  t415 = extract<63:56>(v6827)
  t416 = extract<55:48>(v6827)
  t417 = extract<47:40>(v6827)
  t418 = extract<39:32>(v6827)
  t419 = extract<31:24>(v6827)
  t420 = extract<23:16>(v6827)
  t421 = extract<15:8>(v6827)
  t422 = extract<63:56>(v7102)
  t423 = extract<55:48>(v7102)
  t424 = extract<47:40>(v7102)
  t425 = extract<39:32>(v7102)
  t426 = extract<31:24>(v7102)
  t427 = extract<23:16>(v7102)
  t428 = extract<15:8>(v7102)
  t429 = extract<63:56>(v7166)
  t430 = extract<55:48>(v7166)
  t431 = extract<47:40>(v7166)
  t432 = extract<39:32>(v7166)
  t433 = extract<31:24>(v7166)
  t434 = extract<23:16>(v7166)
  t435 = extract<15:8>(v7166)
  t436 = extract<63:56>(v7277)
  t437 = extract<55:48>(v7277)
  t438 = extract<47:40>(v7277)
  t439 = extract<39:32>(v7277)
  t440 = extract<31:24>(v7277)
  t441 = extract<23:16>(v7277)
  t442 = extract<15:8>(v7277)
  t443 = extract<63:56>(v7339)
  t444 = extract<55:48>(v7339)
  t445 = extract<47:40>(v7339)
  t446 = extract<39:32>(v7339)
  t447 = extract<31:24>(v7339)
  t448 = extract<23:16>(v7339)
  t449 = extract<15:8>(v7339)
  t450 = extract<63:56>(v7422)
  t451 = extract<55:48>(v7422)
  t452 = extract<47:40>(v7422)
  t453 = extract<39:32>(v7422)
  t454 = extract<31:24>(v7422)
  t455 = extract<23:16>(v7422)
  t456 = extract<15:8>(v7422)
  t457 = extract<7:0>(v7718)
  t458 = (0x2 * extract<7:0>(v7718))
  t459 = (0x3 * extract<7:0>(v7718))
  t460 = (0x4 * extract<7:0>(v7718))
  t461 = (0x5 * extract<7:0>(v7718))
  t462 = (0x6 * extract<7:0>(v7718))
  t463 = (0x7 * extract<7:0>(v7718))
  t464 = (0x8 * extract<7:0>(v7718))
  t465 = (0x9 * extract<7:0>(v7718))
  t466 = (0xa * extract<7:0>(v7718))
  t467 = (0xb * extract<7:0>(v7718))
  t468 = (0xc * extract<7:0>(v7718))
  t469 = (0xd * extract<7:0>(v7718))
  t470 = (0xe * extract<7:0>(v7718))
  t471 = (0xf * extract<7:0>(v7718))
  t472 = (0x10 * extract<7:0>(v7718))
  t473 = (0x11 * extract<7:0>(v7718))
  t474 = (0x12 * extract<7:0>(v7718))
  t475 = (0x13 * extract<7:0>(v7718))
  t476 = (0x14 * extract<7:0>(v7718))
  t477 = (0x15 * extract<7:0>(v7718))
  t478 = (0x16 * extract<7:0>(v7718))
  t479 = (0x17 * extract<7:0>(v7718))
  t480 = (0x18 * extract<7:0>(v7718))
  t481 = (0x19 * extract<7:0>(v7718))
  t482 = (0x1a * extract<7:0>(v7718))
  t483 = (0x1b * extract<7:0>(v7718))
  t484 = (0x1c * extract<7:0>(v7718))
  t485 = (0x1d * extract<7:0>(v7718))
  t486 = (0x1e * extract<7:0>(v7718))
  t487 = (0x1f * extract<7:0>(v7718))
  t488 = (0x20 * extract<7:0>(v7718))
  t489 = (0x21 * extract<7:0>(v7718))
  t490 = (0x22 * extract<7:0>(v7718))
  t491 = (0x23 * extract<7:0>(v7718))
  t492 = (0x24 * extract<7:0>(v7718))
  t493 = (0x25 * extract<7:0>(v7718))
  t494 = (0x26 * extract<7:0>(v7718))
  t495 = (0x27 * extract<7:0>(v7718))
  t496 = (0x28 * extract<7:0>(v7718))
  t497 = (0x29 * extract<7:0>(v7718))
  t498 = (0x2a * extract<7:0>(v7718))
  t499 = (0x2b * extract<7:0>(v7718))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14298cfa0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fd4572: mov rbp, rsp
    rbp = v2770;

    // 0x140fd457c: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140fd4584: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140fd458c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140fd45ab: mov rax, r15
    rax = v2809;

    // 0x140fd45fa: mov rsi, rdx
    rsi = v2796;

    // 0x140fd460e: imul rcx, r13
    rcx = v2829;

    // 0x140fd463c: mov rax, r11
    rax = v2794;

    // 0x140fd463f: mov r9, r11
    r9 = v2794;

    // 0x140fd4642: xor r9, r8
    r9 = v2974;

    // 0x140fd4649: mov rcx, r9
    rcx = v2987;

    // 0x140fd4650: mov r11, r9
    r11 = v2987;

    // 0x140fd466e: mov r8, rax
    r8 = v2976;

    // 0x140fd4671: mov rdx, rax
    rdx = v2976;

    // 0x140fd4674: xor r8, rsi
    r8 = v3035;

    // 0x140fd467b: mov rcx, r8
    rcx = v3048;

    // 0x140fd4682: mov r9, r8
    r9 = v3048;

    // 0x140fd4696: mov rax, r11
    rax = v3031;

    // 0x140fd46b0: mov r9, rdx
    r9 = v3039;

    // 0x140fd46b3: mov rsi, rdx
    rsi = v3039;

    // 0x140fd46ba: xor r9, rdi
    r9 = v3106;

    // 0x140fd46c1: mov rcx, r9
    rcx = v3130;

    // 0x140fd46c8: mov r11, r9
    r11 = v3130;

    // 0x140fd46ff: xor rsi, r8
    rsi = v3213;

    // 0x140fd4706: mov rcx, rsi
    rcx = v3222;

    // 0x140fd470d: mov r11, rsi
    r11 = v3222;

    // 0x140fd4750: add rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140fd475f: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140fd476a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140fd4773: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140fd478b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140fd4794: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140fd47a0: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140fd47af: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140fd47bb: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140fd47ca: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140fd47d6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140fd47fd: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2796;

    // 0x140fd4804: mov rax, r15
    rax = v2809;

    // 0x140fd4817: imul rcx, r13
    rcx = v3505;

    // 0x140fd4842: imul rax, r13
    rax = v3563;

    // 0x140fd4877: imul rax, qword ptr [rbp - 0x18]
    rax = v3631;

    // 0x140fd48aa: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3670;

    // 0x140fd48cc: mov r8, rdi
    r8 = v3747;

    // 0x140fd48f6: mov rcx, rax
    rcx = v3797;

    // 0x140fd48fe: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3039;

    // 0x140fd4902: mov rbx, rdx
    rbx = v3809;

    // 0x140fd490f: mov r12, rdx
    r12 = v3809;

    // 0x140fd4920: mov rax, r9
    rax = v3847;

    // 0x140fd492e: mov rdi, r14
    rdi = v3860;

    // 0x140fd4940: add rdi, rdx
    rdi = v3873;

    // 0x140fd4943: mov r13, rdi
    r13 = v3888;

    // 0x140fd4946: add rdi, rax
    rdi = v3853;

    // 0x140fd4949: imul rcx, r8
    rcx = v3805;

    // 0x140fd4990: mov rcx, rsi
    rcx = v3930;

    // 0x140fd49eb: mov rax, qword ptr [rbp - 0x28]
    rax = v3039;

    // 0x140fd49ff: mov r9, rsi
    r9 = v3930;

    // 0x140fd4a8e: mov r13, qword ptr [rbp - 0x28]
    r13 = v3039;

    // 0x140fd4a92: mov rcx, r13
    rcx = v4419;

    // 0x140fd4a98: mov r10, r13
    r10 = v4419;

    // 0x140fd4ab0: mov rdi, r8
    rdi = v4450;

    // 0x140fd4ab7: add rdi, rsi
    rdi = v4446;

    // 0x140fd4ac1: mov r11, r9
    r11 = v4471;

    // 0x140fd4ac8: add r11, rdi
    r11 = v4463;

    // 0x140fd4adb: mov r15, qword ptr [rbp - 0x48]
    r15 = v3443;

    // 0x140fd4adf: lea rax, [r11 + r15]
    rax = v4508;

    // 0x140fd4ae6: add r11, r11
    r11 = v4512;

    // 0x140fd4ae9: mov rdx, rax
    rdx = v4510;

    // 0x140fd4aec: sub rax, r11
    rax = v4510;

    // 0x140fd4b05: mov r10, r13
    r10 = v4419;

    // 0x140fd4b23: mov r10, r15
    r10 = v4508;

    // 0x140fd4b26: and r10, r8
    r10 = t1;

    // 0x140fd4b29: and rdx, r8
    rdx = t2;

    // 0x140fd4b2c: mov r11, r15
    r11 = v4508;

    // 0x140fd4b2f: shr r11, 0x29
    r11 = t3;

    // 0x140fd4b33: mov r9, rcx
    r9 = v4501;

    // 0x140fd4b5b: mov rdi, r15
    rdi = v4508;

    // 0x140fd4b5e: shr rdi, 0x28
    rdi = t4;

    // 0x140fd4b67: adc r9d, r11d
    r9 = t5;

    // 0x140fd4b6a: add r9d, esi
    r9 = t5;

    // 0x140fd4b6d: and rax, r8
    rax = t6;

    // 0x140fd4b73: sbb r9d, ecx
    r9 = t5;

    // 0x140fd4b80: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3417;

    // 0x140fd4b84: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3525;

    // 0x140fd4b8c: shl r9, 0x29
    r9 = t7;

    // 0x140fd4b90: or r9, rax
    r9 = t8;

    // 0x140fd4b9d: mov rdx, r13
    rdx = v4419;

    // 0x140fd4ba3: and rax, r15
    rax = t9;

    // 0x140fd4ba6: mov rsi, r13
    rsi = v4419;

    // 0x140fd4bb5: add rsi, rdi
    rsi = v4819;

    // 0x140fd4bb8: mov rcx, r9
    rcx = v4781;

    // 0x140fd4bbb: sub rcx, r12
    rcx = t10;

    // 0x140fd4bc2: mov r9, qword ptr [rbp - 0x10]
    r9 = v2854;

    // 0x140fd4bc6: imul rcx, r9
    rcx = v4833;

    // 0x140fd4bcd: mov r8, rsi
    r8 = v4823;

    // 0x140fd4bd8: add rsi, rax
    rsi = v4858;

    // 0x140fd4be8: lea rax, [rsi + rdi]
    rax = v4895;

    // 0x140fd4bef: add rdi, rdi
    rdi = v4899;

    // 0x140fd4bf2: mov rdx, rax
    rdx = v4897;

    // 0x140fd4bf5: sub rax, rdi
    rax = v4897;

    // 0x140fd4bfc: mov rdi, rsi
    rdi = v4879;

    // 0x140fd4c10: mov r10, rsi
    r10 = v4879;

    // 0x140fd4c40: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3583;

    // 0x140fd4c66: sub rdi, rcx
    rdi = t11;

    // 0x140fd4c69: imul rdi, qword ptr [rbp - 0x20]
    rdi = v5096;

    // 0x140fd4c6e: add rdi, rcx
    rdi = t12;

    // 0x140fd4c71: add rdi, r12
    rdi = t13;

    // 0x140fd4c82: mov rax, r13
    rax = v4419;

    // 0x140fd4c85: xor rax, rdx
    rax = v5135;

    // 0x140fd4c8c: mov rcx, rax
    rcx = v5146;

    // 0x140fd4c93: mov rsi, rax
    rsi = v5146;

    // 0x140fd4ca0: mov r10, rsi
    r10 = v5175;

    // 0x140fd4cad: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3391;

    // 0x140fd4cb1: mov r8, rdi
    r8 = v5186;

    // 0x140fd4cb4: xor r8, rsi
    r8 = t14;

    // 0x140fd4cb7: imul r8, rsi
    r8 = t15;

    // 0x140fd4cbb: mov rcx, r8
    rcx = v5197;

    // 0x140fd4cbe: shr rcx, 0x3c
    rcx = t16;

    // 0x140fd4cc2: mov rax, r8
    rax = v5197;

    // 0x140fd4cc5: shr rax, 0x20
    rax = t17;

    // 0x140fd4cc9: shr rax, cl
    rax = t18;

    // 0x140fd4cd4: mov r11, r10
    r11 = v5230;

    // 0x140fd4cdb: xor rax, r8
    rax = t19;

    // 0x140fd4cde: imul rax, rsi
    rax = t20;

    // 0x140fd4cec: mov r8, rdi
    r8 = v5186;

    // 0x140fd4cef: xor r8, rsi
    r8 = t21;

    // 0x140fd4cf2: imul r8, rsi
    r8 = t22;

    // 0x140fd4cf6: mov rcx, r8
    rcx = v5272;

    // 0x140fd4cf9: shr rcx, 0x3c
    rcx = t23;

    // 0x140fd4cfd: mov rdx, r8
    rdx = v5272;

    // 0x140fd4d00: shr rdx, 0x20
    rdx = t24;

    // 0x140fd4d04: shr rdx, cl
    rdx = t25;

    // 0x140fd4d07: xor rdx, r8
    rdx = t26;

    // 0x140fd4d0a: imul rdx, rsi
    rdx = t27;

    // 0x140fd4d0e: xor rdx, rax
    rdx = t28;

    // 0x140fd4d1b: mov r8, rdi
    r8 = v5186;

    // 0x140fd4d1e: xor r8, rsi
    r8 = t29;

    // 0x140fd4d21: imul r8, rsi
    r8 = t30;

    // 0x140fd4d25: mov rcx, r8
    rcx = v5330;

    // 0x140fd4d28: shr rcx, 0x3c
    rcx = t31;

    // 0x140fd4d2c: mov r10, r8
    r10 = v5330;

    // 0x140fd4d2f: shr r10, 0x20
    r10 = t32;

    // 0x140fd4d33: shr r10, cl
    r10 = t33;

    // 0x140fd4d40: xor rcx, rdx
    rcx = t34;

    // 0x140fd4d43: xor r10, r8
    r10 = t35;

    // 0x140fd4d46: imul r10, rsi
    r10 = t36;

    // 0x140fd4d4a: xor r10, rax
    r10 = t37;

    // 0x140fd4d57: xor r8, r10
    r8 = t38;

    // 0x140fd4d5a: or r8, rcx
    r8 = t39;

    // 0x140fd4d67: mov rsi, rdi
    rsi = v5186;

    // 0x140fd4d6a: mov r15, rdi
    r15 = v5186;

    // 0x140fd4d6d: xor rsi, rdx
    rsi = t40;

    // 0x140fd4d70: imul rsi, rdx
    rsi = t41;

    // 0x140fd4d74: mov rcx, rsi
    rcx = v5415;

    // 0x140fd4d77: shr rcx, 0x3c
    rcx = t42;

    // 0x140fd4d7b: mov r10, rsi
    r10 = v5415;

    // 0x140fd4d7e: shr r10, 0x20
    r10 = t43;

    // 0x140fd4d82: shr r10, cl
    r10 = t44;

    // 0x140fd4d85: xor r10, rsi
    r10 = t45;

    // 0x140fd4d88: imul r10, rdx
    r10 = t46;

    // 0x140fd4d8c: xor r10, rax
    r10 = t47;

    // 0x140fd4d99: xor rcx, r10
    rcx = t48;

    // 0x140fd4db1: mov r14, qword ptr [rbp - 0x18]
    r14 = v2884;

    // 0x140fd4db8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2796;

    // 0x140fd4dc9: sub rdx, rsi
    rdx = v5498;

    // 0x140fd4dd4: imul rdx, r10
    rdx = v5500;

    // 0x140fd4ddb: or rcx, r8
    rcx = t49;

    // 0x140fd4dde: sete r10b
    r10 = t50;

    // 0x140fd4de2: mov rbx, r10
    rbx = v5539;

    // 0x140fd4def: mov r10, r15
    r10 = v5406;

    // 0x140fd4df2: xor r10, r8
    r10 = t51;

    // 0x140fd4df5: imul r10, r8
    r10 = t52;

    // 0x140fd4df9: mov rcx, r10
    rcx = v5554;

    // 0x140fd4dfc: shr rcx, 0x3c
    rcx = t53;

    // 0x140fd4e00: mov r11, r10
    r11 = v5554;

    // 0x140fd4e03: shr r11, 0x20
    r11 = t54;

    // 0x140fd4e07: shr r11, cl
    r11 = t55;

    // 0x140fd4e0a: and ebx, r14d
    rbx = t56;

    // 0x140fd4e11: xor r11, r10
    r11 = t57;

    // 0x140fd4e14: imul r11, r8
    r11 = t58;

    // 0x140fd4e18: xor r11, rax
    r11 = t59;

    // 0x140fd4e1b: add rdx, rsi
    rdx = v5521;

    // 0x140fd4e1e: sub r11, rdx
    r11 = t60;

    // 0x140fd4e2b: add r14, r11
    r14 = t61;

    // 0x140fd4e38: mov r15, qword ptr [rbp - 0x30]
    r15 = v3378;

    // 0x140fd4e3c: mov r10, r15
    r10 = v5648;

    // 0x140fd4e3f: xor r10, rsi
    r10 = t62;

    // 0x140fd4e42: imul r10, rsi
    r10 = t63;

    // 0x140fd4e46: mov rcx, r10
    rcx = v5659;

    // 0x140fd4e49: shr rcx, 0x3c
    rcx = t64;

    // 0x140fd4e4d: mov rax, r10
    rax = v5659;

    // 0x140fd4e50: shr rax, 0x20
    rax = t65;

    // 0x140fd4e54: shr rax, cl
    rax = t66;

    // 0x140fd4e57: imul r14, rbx
    r14 = t67;

    // 0x140fd4e5b: add r14, rdx
    r14 = t68;

    // 0x140fd4e5e: xor rax, r10
    rax = t69;

    // 0x140fd4e61: imul rax, rsi
    rax = t70;

    // 0x140fd4e6f: mov r10, r15
    r10 = v5648;

    // 0x140fd4e72: xor r10, rsi
    r10 = t71;

    // 0x140fd4e75: imul r10, rsi
    r10 = t72;

    // 0x140fd4e79: mov rcx, r10
    rcx = v5722;

    // 0x140fd4e7c: shr rcx, 0x3c
    rcx = t73;

    // 0x140fd4e80: mov rdx, r10
    rdx = v5722;

    // 0x140fd4e83: shr rdx, 0x20
    rdx = t74;

    // 0x140fd4e87: shr rdx, cl
    rdx = t75;

    // 0x140fd4e8a: xor rdx, r10
    rdx = t76;

    // 0x140fd4e8d: imul rdx, rsi
    rdx = t77;

    // 0x140fd4e91: xor rdx, rax
    rdx = t78;

    // 0x140fd4e9e: mov r10, r15
    r10 = v5648;

    // 0x140fd4ea1: xor r10, rsi
    r10 = t79;

    // 0x140fd4ea4: imul r10, rsi
    r10 = t80;

    // 0x140fd4ea8: mov rcx, r10
    rcx = v5780;

    // 0x140fd4eab: shr rcx, 0x3c
    rcx = t81;

    // 0x140fd4eaf: mov r11, r10
    r11 = v5780;

    // 0x140fd4eb2: shr r11, 0x20
    r11 = t82;

    // 0x140fd4eb6: shr r11, cl
    r11 = t83;

    // 0x140fd4ec3: xor rcx, rdx
    rcx = t84;

    // 0x140fd4ec6: xor r11, r10
    r11 = t85;

    // 0x140fd4ec9: imul r11, rsi
    r11 = t86;

    // 0x140fd4ecd: xor r11, rax
    r11 = t87;

    // 0x140fd4eda: xor rdx, r11
    rdx = t88;

    // 0x140fd4edd: or rdx, rcx
    rdx = t89;

    // 0x140fd4eea: mov r10, r15
    r10 = v5648;

    // 0x140fd4eed: xor r10, rsi
    r10 = t90;

    // 0x140fd4ef0: imul r10, rsi
    r10 = t91;

    // 0x140fd4ef4: mov rcx, r10
    rcx = v5863;

    // 0x140fd4ef7: shr rcx, 0x3c
    rcx = t92;

    // 0x140fd4efb: mov r11, r10
    r11 = v5863;

    // 0x140fd4efe: shr r11, 0x20
    r11 = t93;

    // 0x140fd4f02: shr r11, cl
    r11 = t94;

    // 0x140fd4f05: xor r11, r10
    r11 = t95;

    // 0x140fd4f08: imul r11, rsi
    r11 = t96;

    // 0x140fd4f0c: xor r11, rax
    r11 = t97;

    // 0x140fd4f19: xor rcx, r11
    rcx = t98;

    // 0x140fd4f1c: mov rsi, r9
    rsi = v4852;

    // 0x140fd4f24: mov r10, rdi
    r10 = v5489;

    // 0x140fd4f31: sub r8, r14
    r8 = t99;

    // 0x140fd4f3b: imul r8, rdi
    r8 = v5934;

    // 0x140fd4f41: or rcx, rdx
    rcx = t100;

    // 0x140fd4f44: sete dil
    rdi = t101;

    // 0x140fd4f48: mov r9, rdi
    r9 = v5973;

    // 0x140fd4f55: mov rdi, r15
    rdi = v5648;

    // 0x140fd4f58: xor rdi, rdx
    rdi = t102;

    // 0x140fd4f5b: imul rdi, rdx
    rdi = t103;

    // 0x140fd4f5f: mov rcx, rdi
    rcx = v5988;

    // 0x140fd4f62: shr rcx, 0x3c
    rcx = t104;

    // 0x140fd4f66: mov r15, rdi
    r15 = v5988;

    // 0x140fd4f69: shr r15, 0x20
    r15 = t105;

    // 0x140fd4f6d: shr r15, cl
    r15 = t106;

    // 0x140fd4f70: and r9d, esi
    r9 = t107;

    // 0x140fd4f73: mov rsi, r9
    rsi = v6018;

    // 0x140fd4f7a: xor r15, rdi
    r15 = t108;

    // 0x140fd4f7d: imul r15, rdx
    r15 = t109;

    // 0x140fd4f81: xor r15, rax
    r15 = t110;

    // 0x140fd4f84: mov rax, r15
    rax = v6049;

    // 0x140fd4f87: sub rax, r14
    rax = t111;

    // 0x140fd4f8a: sub rax, r8
    rax = t112;

    // 0x140fd4f97: mov r9, qword ptr [rbp - 0x88]
    r9 = v3365;

    // 0x140fd4f9e: mov r12, r9
    r12 = v6076;

    // 0x140fd4fa8: mov rcx, r12
    rcx = v6087;

    // 0x140fd4faf: mov rbx, r12
    rbx = v6087;

    // 0x140fd4fc3: add rdi, rax
    rdi = t113;

    // 0x140fd4fd7: mov r12, r9
    r12 = v6076;

    // 0x140fd4fe1: mov rcx, r12
    rcx = v6148;

    // 0x140fd4fe8: mov rdx, r12
    rdx = v6148;

    // 0x140fd5013: mov r13, r9
    r13 = v6076;

    // 0x140fd501d: mov rcx, r13
    rcx = v6215;

    // 0x140fd5024: mov rbx, r13
    rbx = v6215;

    // 0x140fd5042: mov rax, r9
    rax = v6076;

    // 0x140fd504c: mov rcx, rax
    rcx = v6273;

    // 0x140fd5053: mov r13, rax
    r13 = v6273;

    // 0x140fd5084: imul rdi, rsi
    rdi = t114;

    // 0x140fd5088: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3747;

    // 0x140fd5092: lea r11, [r8 + rdi]
    r11 = t115;

    // 0x140fd5096: add r11, r14
    r11 = t116;

    // 0x140fd50a3: sub rbx, r11
    rbx = t117;

    // 0x140fd50ae: imul rbx, r12
    rbx = v6372;

    // 0x140fd50cc: mov rax, r9
    rax = v6076;

    // 0x140fd50d6: mov rcx, rax
    rcx = v6426;

    // 0x140fd50dd: mov r12, rax
    r12 = v6426;

    // 0x140fd50f1: sub r12, r14
    r12 = t118;

    // 0x140fd50f4: sub r12, r8
    r12 = t119;

    // 0x140fd50f7: sub r12, rdi
    r12 = t120;

    // 0x140fd50fa: sub r12, rbx
    r12 = t121;

    // 0x140fd5107: add rax, r12
    rax = t122;

    // 0x140fd510a: add r11, qword ptr [rbp - 0x98]
    r11 = t123;

    // 0x140fd5111: add r11, rbx
    r11 = t124;

    // 0x140fd511e: add rcx, r11
    rcx = t125;

    // 0x140fd5125: add rcx, rax
    rcx = v6533;

    // 0x140fd512c: mov rdx, r10
    rdx = v5930;

    // 0x140fd5136: mov rcx, r9
    rcx = v6076;

    // 0x140fd5139: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3339;

    // 0x140fd513d: sub rdi, r9
    rdi = t126;

    // 0x140fd5148: mov r10, r9
    r10 = v6591;

    // 0x140fd514b: mov r8, qword ptr [rbp - 0x18]
    r8 = v5584;

    // 0x140fd514f: or r10, r8
    r10 = v6600;

    // 0x140fd5152: mov rsi, r10
    rsi = v6602;

    // 0x140fd5155: imul rsi, rdi
    rsi = t127;

    // 0x140fd5159: mov rax, rdi
    rax = v6581;

    // 0x140fd515c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3391;

    // 0x140fd5160: sub rdi, rcx
    rdi = t128;

    // 0x140fd5163: mov rbx, rcx
    rbx = v6577;

    // 0x140fd5166: sub rdi, rsi
    rdi = t129;

    // 0x140fd5169: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5942;

    // 0x140fd516d: imul rdi, rcx
    rdi = v6629;

    // 0x140fd5171: add rdi, rsi
    rdi = t130;

    // 0x140fd5174: sub rax, rdi
    rax = t131;

    // 0x140fd5177: mov r14, qword ptr [rbp - 0x30]
    r14 = v6018;

    // 0x140fd517b: imul rax, r14
    rax = t132;

    // 0x140fd517f: lea rsi, [rdi + rbx]
    rsi = t133;

    // 0x140fd5183: add rsi, rax
    rsi = t134;

    // 0x140fd5186: add rax, rdi
    rax = t135;

    // 0x140fd5189: mov rdi, r13
    rdi = v6408;

    // 0x140fd5193: mov r12, qword ptr [rbp - 0x10]
    r12 = v6380;

    // 0x140fd5197: or rdi, r12
    rdi = v6696;

    // 0x140fd519e: neg rax
    rax = t136;

    // 0x140fd51a1: imul rax, rdi
    rax = v6716;

    // 0x140fd51a5: add rax, rsi
    rax = t137;

    // 0x140fd51b9: mov rax, qword ptr [rbp - 0xc0]
    rax = v3352;

    // 0x140fd51c0: sub rax, rsi
    rax = t138;

    // 0x140fd51cd: add rdi, rax
    rdi = t139;

    // 0x140fd51dd: mov rsi, rcx
    rsi = v6637;

    // 0x140fd51e3: or r9, rsi
    r9 = v6788;

    // 0x140fd51e6: or r9, r13
    r9 = v6795;

    // 0x140fd51e9: or r8, r14
    r8 = t140;

    // 0x140fd51ec: or r9, r8
    r9 = t141;

    // 0x140fd51ef: imul rdi, r9
    rdi = t142;

    // 0x140fd51f3: add rbx, rdi
    rbx = t143;

    // 0x140fd51ff: mov r12, rdi
    r12 = v6835;

    // 0x140fd5202: or r12, r14
    r12 = v6837;

    // 0x140fd5205: add r14, rdi
    r14 = v6837;

    // 0x140fd5208: mov rcx, r14
    rcx = v6848;

    // 0x140fd520e: mov rax, qword ptr [rbp - 0xc8]
    rax = v3430;

    // 0x140fd5215: lea rdx, [rcx + rax]
    rdx = v6866;

    // 0x140fd5219: shr rax, 0x25
    rax = t144;

    // 0x140fd521d: mov r11, rax
    r11 = v6870;

    // 0x140fd522a: mov rax, qword ptr [rbp - 0xb8]
    rax = v3711;

    // 0x140fd5231: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3906;

    // 0x140fd5238: mov r13, qword ptr [rbp - 0x58]
    r13 = v5116;

    // 0x140fd524a: mov rax, rcx
    rax = v6858;

    // 0x140fd5250: and rdx, rdi
    rdx = t145;

    // 0x140fd5256: adc r12d, r11d
    r12 = t146;

    // 0x140fd525c: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x140fd5263: mov rax, qword ptr [rbp - 0x20]
    rax = v6545;

    // 0x140fd526a: mov rax, qword ptr [rbp - 0x80]
    rax = v6728;

    // 0x140fd5276: sbb r12d, 0
    r12 = t146;

    // 0x140fd527a: shl r12, 0x25
    r12 = t147;

    // 0x140fd527e: or r12, rdx
    r12 = t148;

    // 0x140fd528f: imul rcx, r12
    rcx = t149;

    // 0x140fd5293: mov rdx, r12
    rdx = v7010;

    // 0x140fd5296: mov r14, qword ptr [rbp - 0x90]
    r14 = v3283;

    // 0x140fd52b3: add rbx, rcx
    rbx = v7021;

    // 0x140fd52b6: imul r12, rdi
    r12 = t150;

    // 0x140fd52ba: add r12, qword ptr [rbp - 0x88]
    r12 = t151;

    // 0x140fd52c5: add rdx, r12
    rdx = v7053;

    // 0x140fd52c8: mov r12, qword ptr [rbp - 0x48]
    r12 = v5508;

    // 0x140fd52cf: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6408;

    // 0x140fd52d6: or rsi, r13
    rsi = v7075;

    // 0x140fd52d9: or rsi, r8
    rsi = t152;

    // 0x140fd52dc: imul rsi, rdx
    rsi = t153;

    // 0x140fd52e0: add rsi, rbx
    rsi = t154;

    // 0x140fd52f1: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2796;

    // 0x140fd52f8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3404;

    // 0x140fd52ff: sub rdx, rax
    rdx = t155;

    // 0x140fd530c: add rcx, rdx
    rcx = t156;

    // 0x140fd531c: imul rcx, r9
    rcx = t157;

    // 0x140fd5320: add rdx, rcx
    rdx = t158;

    // 0x140fd532a: mov rax, qword ptr [rbp - 0x28]
    rax = v3039;

    // 0x140fd532e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4410;

    // 0x140fd5335: imul r10, rax
    r10 = t159;

    // 0x140fd5339: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4833;

    // 0x140fd533d: sub rcx, r10
    rcx = t160;

    // 0x140fd5340: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5942;

    // 0x140fd5344: imul rcx, rbx
    rcx = v7203;

    // 0x140fd5348: add rcx, r10
    rcx = t161;

    // 0x140fd534b: add rsi, rcx
    rsi = t162;

    // 0x140fd534e: sub rax, rcx
    rax = t163;

    // 0x140fd5351: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5077;

    // 0x140fd5355: sub rdx, rcx
    rdx = t164;

    // 0x140fd5358: mov r8, qword ptr [rbp - 0x30]
    r8 = v6018;

    // 0x140fd535c: imul rax, r8
    rax = t165;

    // 0x140fd5360: add rsi, rax
    rsi = t166;

    // 0x140fd5363: sub rdx, rax
    rdx = t167;

    // 0x140fd5366: imul rdx, qword ptr [rbp - 0x40]
    rdx = v7265;

    // 0x140fd536b: add rdx, rsi
    rdx = t168;

    // 0x140fd5382: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3456;

    // 0x140fd5389: sub rdx, rax
    rdx = t169;

    // 0x140fd5396: add rcx, rdx
    rcx = t170;

    // 0x140fd5399: imul rcx, r9
    rcx = t171;

    // 0x140fd53aa: add rdx, rcx
    rdx = t172;

    // 0x140fd53be: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3326;

    // 0x140fd53d0: add r15, rdi
    r15 = t173;

    // 0x140fd53d3: sub r15, rax
    r15 = v7382;

    // 0x140fd53e0: add rcx, r15
    rcx = t174;

    // 0x140fd53ed: add rdx, rax
    rdx = v7408;

    // 0x140fd53f0: imul rcx, r8
    rcx = t175;

    // 0x140fd53f4: add rdx, rcx
    rdx = t176;

    // 0x140fd542a: add rax, rdx
    rax = v7468;

    // 0x140fd542d: imul rax, r12
    rax = v7470;

    // 0x140fd5441: imul rsi, qword ptr [rbp - 0x18]
    rsi = t177;

    // 0x140fd5446: sub rdx, rsi
    rdx = t178;

    // 0x140fd5453: add rdi, rdx
    rdi = t179;

    // 0x140fd5456: imul rdi, rbx
    rdi = v7514;

    // 0x140fd545a: sub rdx, rdi
    rdx = t180;

    // 0x140fd5467: add rcx, rdx
    rcx = t181;

    // 0x140fd546a: imul rcx, r8
    rcx = t182;

    // 0x140fd546e: sub rdx, rcx
    rdx = t183;

    // 0x140fd547b: add r8, rdx
    r8 = t184;

    // 0x140fd547e: imul r8, qword ptr [rbp - 0x10]
    r8 = v7558;

    // 0x140fd5483: sub rdx, r8
    rdx = t185;

    // 0x140fd5490: add r9, rdx
    r9 = t186;

    // 0x140fd549e: add rax, rsi
    rax = t187;

    // 0x140fd54a1: add rax, rdi
    rax = t188;

    // 0x140fd54a4: add rax, rcx
    rax = t189;

    // 0x140fd54a7: add rax, r8
    rax = t190;

    // 0x140fd54aa: add rax, r9
    rax = v7624;

    // 0x140fd54b7: add rcx, rax
    rcx = t191;

    // 0x140fd54ba: add rcx, qword ptr [rbp - 0x20]
    rcx = t192;

    // 0x140fd54be: mov r12, r11
    r12 = v6956;

    // 0x140fd54c8: pop rbp
    rbp = v2057;

    // 0x14039353b: mov rsp, r12
    rsp = v7658;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6971;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6827;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7102;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7166;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7277;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7339;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039354b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t193;
    *(uint8_t*)0x7fff001fee4e = t194;
    *(uint8_t*)0x7fff001fee4d = t195;
    *(uint8_t*)0x7fff001fee4c = t196;
    *(uint8_t*)0x7fff001fee4b = t197;
    *(uint8_t*)0x7fff001fee4a = t198;
    *(uint8_t*)0x7fff001fee49 = t199;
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
    *(uint8_t*)0x7fff001fee77 = t200;
    *(uint8_t*)0x7fff001fee76 = t201;
    *(uint8_t*)0x7fff001fee75 = t202;
    *(uint8_t*)0x7fff001fee74 = t203;
    *(uint8_t*)0x7fff001fee73 = t204;
    *(uint8_t*)0x7fff001fee72 = t205;
    *(uint8_t*)0x7fff001fee71 = t206;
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
    *(uint8_t*)0x7fff001fee97 = t207;
    *(uint8_t*)0x7fff001fee96 = t208;
    *(uint8_t*)0x7fff001fee95 = t209;
    *(uint8_t*)0x7fff001fee94 = t210;
    *(uint8_t*)0x7fff001fee93 = t211;
    *(uint8_t*)0x7fff001fee92 = t212;
    *(uint8_t*)0x7fff001fee91 = t213;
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
    *(uint8_t*)0x7fff001feecf = t214;
    *(uint8_t*)0x7fff001feece = t215;
    *(uint8_t*)0x7fff001feecd = t216;
    *(uint8_t*)0x7fff001feecc = t217;
    *(uint8_t*)0x7fff001feecb = t218;
    *(uint8_t*)0x7fff001feeca = t219;
    *(uint8_t*)0x7fff001feec9 = t220;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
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
    *(uint8_t*)0x7fff001fef2f = t228;
    *(uint8_t*)0x7fff001fef2e = t229;
    *(uint8_t*)0x7fff001fef2d = t230;
    *(uint8_t*)0x7fff001fef2c = t231;
    *(uint8_t*)0x7fff001fef2b = t232;
    *(uint8_t*)0x7fff001fef2a = t233;
    *(uint8_t*)0x7fff001fef29 = t234;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t235;
    *(uint8_t*)0x7fff001fef3e = t236;
    *(uint8_t*)0x7fff001fef3d = t237;
    *(uint8_t*)0x7fff001fef3c = t238;
    *(uint8_t*)0x7fff001fef3b = t239;
    *(uint8_t*)0x7fff001fef3a = t240;
    *(uint8_t*)0x7fff001fef39 = t241;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t242;
    *(uint8_t*)0x7fff001fef46 = t243;
    *(uint8_t*)0x7fff001fef45 = t244;
    *(uint8_t*)0x7fff001fef44 = t245;
    *(uint8_t*)0x7fff001fef43 = t246;
    *(uint8_t*)0x7fff001fef42 = t247;
    *(uint8_t*)0x7fff001fef41 = t248;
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
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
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
    *(uint8_t*)0x7fff001fef97 = t256;
    *(uint8_t*)0x7fff001fef96 = t257;
    *(uint8_t*)0x7fff001fef95 = t258;
    *(uint8_t*)0x7fff001fef94 = t259;
    *(uint8_t*)0x7fff001fef93 = t260;
    *(uint8_t*)0x7fff001fef92 = t261;
    *(uint8_t*)0x7fff001fef91 = t262;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t263;
    *(uint8_t*)0x7fff001fef9e = t264;
    *(uint8_t*)0x7fff001fef9d = t265;
    *(uint8_t*)0x7fff001fef9c = t266;
    *(uint8_t*)0x7fff001fef9b = t267;
    *(uint8_t*)0x7fff001fef9a = t268;
    *(uint8_t*)0x7fff001fef99 = t269;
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
    *(uint8_t*)0x7fff001fefb7 = t270;
    *(uint8_t*)0x7fff001fefb6 = t271;
    *(uint8_t*)0x7fff001fefb5 = t272;
    *(uint8_t*)0x7fff001fefb4 = t273;
    *(uint8_t*)0x7fff001fefb3 = t274;
    *(uint8_t*)0x7fff001fefb2 = t275;
    *(uint8_t*)0x7fff001fefb1 = t276;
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

    // 0x14040e33a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14298cfb1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14298cfc2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fd4571: push rbp
    *(uint8_t*)0x7fff001fee37 = t249;
    *(uint8_t*)0x7fff001fee36 = t250;
    *(uint8_t*)0x7fff001fee35 = t251;
    *(uint8_t*)0x7fff001fee34 = t252;
    *(uint8_t*)0x7fff001fee33 = t253;
    *(uint8_t*)0x7fff001fee32 = t254;
    *(uint8_t*)0x7fff001fee31 = t255;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fd45cb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x51cf92e8f37040ca;

    // 0x140fd45d2: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x140fd45e2: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6f7bfed5bdb714ac;

    // 0x140fd45e9: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2884;

    // 0x140fd45f7: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6f7bfed5bdb714ab;

    // 0x140fd45fd: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xe6;
    *(uint8_t*)0x7fff001fedbe = 0xda;
    *(uint8_t*)0x7fff001fedbd = 0xaa;
    *(uint8_t*)0x7fff001fedbc = 0xb7;
    *(uint8_t*)0x7fff001fedbb = 0xaf;
    *(uint8_t*)0x7fff001fedba = 0xe3;
    *(uint8_t*)0x7fff001fedb9 = 0x9;
    *(uint64_t*)0x7fff001fedb8 = v2796;

    // 0x140fd4604: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140fd46b6: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3039;

    // 0x140fd46dc: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3095;

    // 0x140fd472b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x451783f982b879a0;

    // 0x140fd473b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3283;

    // 0x140fd4758: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3307;

    // 0x140fd4763: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x15;
    *(uint8_t*)0x7fff001fed9e = 0xde;
    *(uint8_t*)0x7fff001fed9d = 0xfd;
    *(uint8_t*)0x7fff001fed9c = 0x75;
    *(uint8_t*)0x7fff001fed9b = 0x67;
    *(uint8_t*)0x7fff001fed9a = 0x4d;
    *(uint8_t*)0x7fff001fed99 = 0x4f;
    *(uint64_t*)0x7fff001fed98 = v3326;

    // 0x140fd476f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t277;
    *(uint8_t*)0x7fff001fedb6 = t278;
    *(uint8_t*)0x7fff001fedb5 = t279;
    *(uint8_t*)0x7fff001fedb4 = t280;
    *(uint8_t*)0x7fff001fedb3 = t281;
    *(uint8_t*)0x7fff001fedb2 = t282;
    *(uint8_t*)0x7fff001fedb1 = t283;
    *(uint64_t*)0x7fff001fedb0 = v3339;

    // 0x140fd4778: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t284;
    *(uint8_t*)0x7fff001fed76 = t285;
    *(uint8_t*)0x7fff001fed75 = t286;
    *(uint8_t*)0x7fff001fed74 = t287;
    *(uint8_t*)0x7fff001fed73 = t288;
    *(uint8_t*)0x7fff001fed72 = t289;
    *(uint8_t*)0x7fff001fed71 = t290;
    *(uint64_t*)0x7fff001fed70 = v3352;

    // 0x140fd4784: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v3365;

    // 0x140fd4790: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t291;
    *(uint8_t*)0x7fff001fee06 = t292;
    *(uint8_t*)0x7fff001fee05 = t293;
    *(uint8_t*)0x7fff001fee04 = t294;
    *(uint8_t*)0x7fff001fee03 = t295;
    *(uint8_t*)0x7fff001fee02 = t296;
    *(uint8_t*)0x7fff001fee01 = t297;
    *(uint64_t*)0x7fff001fee00 = v3378;

    // 0x140fd479c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t298;
    *(uint8_t*)0x7fff001fedf6 = t299;
    *(uint8_t*)0x7fff001fedf5 = t300;
    *(uint8_t*)0x7fff001fedf4 = t301;
    *(uint8_t*)0x7fff001fedf3 = t302;
    *(uint8_t*)0x7fff001fedf2 = t303;
    *(uint8_t*)0x7fff001fedf1 = t304;
    *(uint64_t*)0x7fff001fedf0 = v3391;

    // 0x140fd47a8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t305;
    *(uint8_t*)0x7fff001fed66 = t306;
    *(uint8_t*)0x7fff001fed65 = t307;
    *(uint8_t*)0x7fff001fed64 = t308;
    *(uint8_t*)0x7fff001fed63 = t309;
    *(uint8_t*)0x7fff001fed62 = t310;
    *(uint8_t*)0x7fff001fed61 = t311;
    *(uint64_t*)0x7fff001fed60 = v3404;

    // 0x140fd47b7: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t312;
    *(uint8_t*)0x7fff001fedc6 = t313;
    *(uint8_t*)0x7fff001fedc5 = t314;
    *(uint8_t*)0x7fff001fedc4 = t315;
    *(uint8_t*)0x7fff001fedc3 = t316;
    *(uint8_t*)0x7fff001fedc2 = t317;
    *(uint8_t*)0x7fff001fedc1 = t318;
    *(uint64_t*)0x7fff001fedc0 = v3417;

    // 0x140fd47c3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t319;
    *(uint8_t*)0x7fff001fed6e = t320;
    *(uint8_t*)0x7fff001fed6d = t321;
    *(uint8_t*)0x7fff001fed6c = t322;
    *(uint8_t*)0x7fff001fed6b = t323;
    *(uint8_t*)0x7fff001fed6a = t324;
    *(uint8_t*)0x7fff001fed69 = t325;
    *(uint64_t*)0x7fff001fed68 = v3430;

    // 0x140fd47d2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t326;
    *(uint8_t*)0x7fff001fedee = t327;
    *(uint8_t*)0x7fff001feded = t328;
    *(uint8_t*)0x7fff001fedec = t329;
    *(uint8_t*)0x7fff001fedeb = t330;
    *(uint8_t*)0x7fff001fedea = t331;
    *(uint8_t*)0x7fff001fede9 = t332;
    *(uint64_t*)0x7fff001fede8 = v3443;

    // 0x140fd47de: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t333;
    *(uint8_t*)0x7fff001fed5e = t334;
    *(uint8_t*)0x7fff001fed5d = t335;
    *(uint8_t*)0x7fff001fed5c = t336;
    *(uint8_t*)0x7fff001fed5b = t337;
    *(uint8_t*)0x7fff001fed5a = t338;
    *(uint8_t*)0x7fff001fed59 = t339;
    *(uint64_t*)0x7fff001fed58 = v3456;

    // 0x140fd47ef: mov qword ptr [rcx + r10], rbx
    *(uint64_t*)0x7fff001fed48 = v3016;

    // 0x140fd4821: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3525;

    // 0x140fd484c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3583;

    // 0x140fd48b2: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x24;
    *(uint8_t*)0x7fff001fed7e = 0x40;
    *(uint8_t*)0x7fff001fed7d = 0x2c;
    *(uint8_t*)0x7fff001fed7c = 0x3e;
    *(uint8_t*)0x7fff001fed7b = 0xa6;
    *(uint8_t*)0x7fff001fed7a = 0xee;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3711;

    // 0x140fd48c5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf98902f749bf740;

    // 0x140fd48cf: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3747;

    // 0x140fd4908: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x140fd493c: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3873;

    // 0x140fd494d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xdb;
    *(uint8_t*)0x7fff001fed8e = 0xc0;
    *(uint8_t*)0x7fff001fed8d = 0x53;
    *(uint8_t*)0x7fff001fed8c = 0xc0;
    *(uint8_t*)0x7fff001fed8b = 0x59;
    *(uint8_t*)0x7fff001fed8a = 0x31;
    *(uint8_t*)0x7fff001fed89 = 0xb2;
    *(uint64_t*)0x7fff001fed88 = v3906;

    // 0x140fd49a3: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd49ac: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4a09: cmp qword ptr [rbp - 0x60], r13
    *(bytes<0>*)<sym> = v3873;

    // 0x140fd4a11: cmp rsi, r13
    *(bytes<0>*)<sym> = v3930;

    // 0x140fd4a20: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4a34: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4a5b: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4b3d: cmp rsi, rdi
    *(bytes<0>*)<sym> = v4446;

    // 0x140fd4b44: cmp rcx, rdi
    *(bytes<0>*)<sym> = v4501;

    // 0x140fd4b64: cmp rdx, r10
    *(bytes<0>*)<sym> = t340;

    // 0x140fd4b67: adc r9d, r11d
    *(bytes<0>*)<sym> = t341;

    // 0x140fd4b70: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4b88: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001fed4f = t342;
    *(uint8_t*)0x7fff001fed4e = t343;
    *(uint8_t*)0x7fff001fed4d = t344;
    *(uint8_t*)0x7fff001fed4c = t345;
    *(uint8_t*)0x7fff001fed4b = t346;
    *(uint8_t*)0x7fff001fed4a = t347;
    *(uint8_t*)0x7fff001fed49 = t348;
    *(uint64_t*)0x7fff001fed48 = v4759;

    // 0x140fd4bbe: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t349;
    *(uint8_t*)0x7fff001fedc6 = t350;
    *(uint8_t*)0x7fff001fedc5 = t351;
    *(uint8_t*)0x7fff001fedc4 = t352;
    *(uint8_t*)0x7fff001fedc3 = t353;
    *(uint8_t*)0x7fff001fedc2 = t354;
    *(uint8_t*)0x7fff001fedc1 = t355;
    *(uint64_t*)0x7fff001fedc0 = v4833;

    // 0x140fd4c28: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4c30: cmp rdx, r10
    *(bytes<0>*)<sym> = v4958;

    // 0x140fd4c5b: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x80;
    *(uint8_t*)0x7fff001fedd6 = 0x1d;
    *(uint8_t*)0x7fff001fedd5 = 0xd0;
    *(uint8_t*)0x7fff001fedd4 = 0x40;
    *(uint8_t*)0x7fff001fedd3 = 0xc4;
    *(uint8_t*)0x7fff001fedd2 = 0x71;
    *(uint8_t*)0x7fff001fedd1 = 0xb1;
    *(uint64_t*)0x7fff001fedd0 = v4410;

    // 0x140fd4c62: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xe6;
    *(uint8_t*)0x7fff001fedce = 0x3d;
    *(uint8_t*)0x7fff001fedcd = 0xe5;
    *(uint8_t*)0x7fff001fedcc = 0x11;
    *(uint8_t*)0x7fff001fedcb = 0x8f;
    *(uint8_t*)0x7fff001fedca = 0x7f;
    *(uint8_t*)0x7fff001fedc9 = 0xa9;
    *(uint64_t*)0x7fff001fedc8 = v5077;

    // 0x140fd4c74: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t356;
    *(uint8_t*)0x7fff001fedde = t357;
    *(uint8_t*)0x7fff001feddd = t358;
    *(uint8_t*)0x7fff001feddc = t359;
    *(uint8_t*)0x7fff001feddb = t360;
    *(uint8_t*)0x7fff001fedda = t361;
    *(uint8_t*)0x7fff001fedd9 = t362;
    *(uint64_t*)0x7fff001fedd8 = v5116;

    // 0x140fd4cd7: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x31;
    *(uint8_t*)0x7fff001fede6 = 0x96;
    *(uint8_t*)0x7fff001fede5 = 0x15;
    *(uint8_t*)0x7fff001fede4 = 0xce;
    *(uint8_t*)0x7fff001fede3 = 0xe7;
    *(uint8_t*)0x7fff001fede2 = 0x90;
    *(uint8_t*)0x7fff001fede1 = 0xf3;
    *(uint64_t*)0x7fff001fede0 = v5230;

    // 0x140fd4dd0: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5508;

    // 0x140fd4e0a: and ebx, r14d
    *(bytes<0>*)<sym> = t363;

    // 0x140fd4e0d: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t364;
    *(uint8_t*)0x7fff001fee1e = t365;
    *(uint8_t*)0x7fff001fee1d = t366;
    *(uint8_t*)0x7fff001fee1c = t367;
    *(uint8_t*)0x7fff001fee1b = t368;
    *(uint8_t*)0x7fff001fee1a = t369;
    *(uint8_t*)0x7fff001fee19 = t370;
    *(uint64_t*)0x7fff001fee18 = v5584;

    // 0x140fd4f37: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5942;

    // 0x140fd4f70: and r9d, esi
    *(bytes<0>*)<sym> = t371;

    // 0x140fd4f76: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t372;
    *(uint8_t*)0x7fff001fee06 = t373;
    *(uint8_t*)0x7fff001fee05 = t374;
    *(uint8_t*)0x7fff001fee04 = t375;
    *(uint8_t*)0x7fff001fee03 = t376;
    *(uint8_t*)0x7fff001fee02 = t377;
    *(uint8_t*)0x7fff001fee01 = t378;
    *(uint64_t*)0x7fff001fee00 = v6018;

    // 0x140fd50aa: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6380;

    // 0x140fd5128: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t379;
    *(uint8_t*)0x7fff001fee16 = t380;
    *(uint8_t*)0x7fff001fee15 = t381;
    *(uint8_t*)0x7fff001fee14 = t382;
    *(uint8_t*)0x7fff001fee13 = t383;
    *(uint8_t*)0x7fff001fee12 = t384;
    *(uint8_t*)0x7fff001fee11 = t385;
    *(uint64_t*)0x7fff001fee10 = v6545;

    // 0x140fd518c: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6408;

    // 0x140fd519a: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6698;

    // 0x140fd51a8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t386;
    *(uint8_t*)0x7fff001fedb6 = t387;
    *(uint8_t*)0x7fff001fedb5 = t388;
    *(uint8_t*)0x7fff001fedb4 = t389;
    *(uint8_t*)0x7fff001fedb3 = t390;
    *(uint8_t*)0x7fff001fedb2 = t391;
    *(uint8_t*)0x7fff001fedb1 = t392;
    *(uint64_t*)0x7fff001fedb0 = v6728;

    // 0x140fd5223: cmp rdi, r14
    *(bytes<0>*)<sym> = 0xffffffff00000010;

    // 0x140fd523c: mov qword ptr [rdi + rax], r13
    *(uint8_t*)0x7fff001ff00f = t393;
    *(uint8_t*)0x7fff001ff00e = t394;
    *(uint8_t*)0x7fff001ff00d = t395;
    *(uint8_t*)0x7fff001ff00c = t396;
    *(uint8_t*)0x7fff001ff00b = t397;
    *(uint8_t*)0x7fff001ff00a = t398;
    *(uint8_t*)0x7fff001ff009 = t399;
    *(uint64_t*)0x7fff001ff008 = v6900;

    // 0x140fd5253: cmp rdx, rax
    *(bytes<0>*)<sym> = v6924;

    // 0x140fd5256: adc r12d, r11d
    *(bytes<0>*)<sym> = t400;

    // 0x140fd5259: cmp r14, rcx
    *(bytes<0>*)<sym> = v6848;

    // 0x140fd5267: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t401;
    *(uint8_t*)0x7fff001fee46 = t402;
    *(uint8_t*)0x7fff001fee45 = t403;
    *(uint8_t*)0x7fff001fee44 = t404;
    *(uint8_t*)0x7fff001fee43 = t405;
    *(uint8_t*)0x7fff001fee42 = t406;
    *(uint8_t*)0x7fff001fee41 = t407;
    *(uint64_t*)0x7fff001fee40 = v6958;

    // 0x140fd526e: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
    *(uint64_t*)0x7fff001fee48 = v6971;

    // 0x140fd5272: mov qword ptr [r11 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t415;
    *(uint8_t*)0x7fff001fee76 = t416;
    *(uint8_t*)0x7fff001fee75 = t417;
    *(uint8_t*)0x7fff001fee74 = t418;
    *(uint8_t*)0x7fff001fee73 = t419;
    *(uint8_t*)0x7fff001fee72 = t420;
    *(uint8_t*)0x7fff001fee71 = t421;
    *(uint64_t*)0x7fff001fee70 = v6827;

    // 0x140fd52e3: mov qword ptr [r11 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t422;
    *(uint8_t*)0x7fff001fee8e = t423;
    *(uint8_t*)0x7fff001fee8d = t424;
    *(uint8_t*)0x7fff001fee8c = t425;
    *(uint8_t*)0x7fff001fee8b = t426;
    *(uint8_t*)0x7fff001fee8a = t427;
    *(uint8_t*)0x7fff001fee89 = t428;
    *(uint64_t*)0x7fff001fee88 = v7102;

    // 0x140fd5323: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t429;
    *(uint8_t*)0x7fff001fef2e = t430;
    *(uint8_t*)0x7fff001fef2d = t431;
    *(uint8_t*)0x7fff001fef2c = t432;
    *(uint8_t*)0x7fff001fef2b = t433;
    *(uint8_t*)0x7fff001fef2a = t434;
    *(uint8_t*)0x7fff001fef29 = t435;
    *(uint64_t*)0x7fff001fef28 = v7166;

    // 0x140fd536e: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t436;
    *(uint8_t*)0x7fff001fef36 = t437;
    *(uint8_t*)0x7fff001fef35 = t438;
    *(uint8_t*)0x7fff001fef34 = t439;
    *(uint8_t*)0x7fff001fef33 = t440;
    *(uint8_t*)0x7fff001fef32 = t441;
    *(uint8_t*)0x7fff001fef31 = t442;
    *(uint64_t*)0x7fff001fef30 = v7277;

    // 0x140fd53ad: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
    *(uint64_t*)0x7fff001fefb0 = v7339;

    // 0x140fd53f7: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t450;
    *(uint8_t*)0x7fff001fefde = t451;
    *(uint8_t*)0x7fff001fefdd = t452;
    *(uint8_t*)0x7fff001fefdc = t453;
    *(uint8_t*)0x7fff001fefdb = t454;
    *(uint8_t*)0x7fff001fefda = t455;
    *(uint8_t*)0x7fff001fefd9 = t456;
    *(uint64_t*)0x7fff001fefd8 = v7422;

    // 0x140fd540b: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x8d;
    *(uint8_t*)0x7fff001fefe6 = 0x17;
    *(uint8_t*)0x7fff001fefe5 = 0xca;
    *(uint8_t*)0x7fff001fefe4 = 0x5c;
    *(uint8_t*)0x7fff001fefe3 = 0x5e;
    *(uint8_t*)0x7fff001fefe2 = 0x33;
    *(uint8_t*)0x7fff001fefe1 = 0x5b;
    *(uint64_t*)0x7fff001fefe0 = v7443;

    // 0x14039353e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x140393543;

    // 0x14039354b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x14039354f;

    // 0x665bb55253f15ae9: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t457;
    *(uint8_t*)0x665bb55253f15ae9 = t457;

    // 0x665bb55253f15aeb: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t458;
    *(uint8_t*)0x665bb55253f15ae9 = t458;

    // 0x665bb55253f15aed: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t459;
    *(uint8_t*)0x665bb55253f15ae9 = t459;

    // 0x665bb55253f15aef: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t460;
    *(uint8_t*)0x665bb55253f15ae9 = t460;

    // 0x665bb55253f15af1: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t461;
    *(uint8_t*)0x665bb55253f15ae9 = t461;

    // 0x665bb55253f15af3: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t462;
    *(uint8_t*)0x665bb55253f15ae9 = t462;

    // 0x665bb55253f15af5: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t463;
    *(uint8_t*)0x665bb55253f15ae9 = t463;

    // 0x665bb55253f15af7: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t464;
    *(uint8_t*)0x665bb55253f15ae9 = t464;

    // 0x665bb55253f15af9: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t465;
    *(uint8_t*)0x665bb55253f15ae9 = t465;

    // 0x665bb55253f15afb: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t466;
    *(uint8_t*)0x665bb55253f15ae9 = t466;

    // 0x665bb55253f15afd: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t467;
    *(uint8_t*)0x665bb55253f15ae9 = t467;

    // 0x665bb55253f15aff: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t468;
    *(uint8_t*)0x665bb55253f15ae9 = t468;

    // 0x665bb55253f15b01: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t469;
    *(uint8_t*)0x665bb55253f15ae9 = t469;

    // 0x665bb55253f15b03: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t470;
    *(uint8_t*)0x665bb55253f15ae9 = t470;

    // 0x665bb55253f15b05: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t471;
    *(uint8_t*)0x665bb55253f15ae9 = t471;

    // 0x665bb55253f15b07: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t472;
    *(uint8_t*)0x665bb55253f15ae9 = t472;

    // 0x665bb55253f15b09: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t473;
    *(uint8_t*)0x665bb55253f15ae9 = t473;

    // 0x665bb55253f15b0b: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t474;
    *(uint8_t*)0x665bb55253f15ae9 = t474;

    // 0x665bb55253f15b0d: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t475;
    *(uint8_t*)0x665bb55253f15ae9 = t475;

    // 0x665bb55253f15b0f: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t476;
    *(uint8_t*)0x665bb55253f15ae9 = t476;

    // 0x665bb55253f15b11: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t477;
    *(uint8_t*)0x665bb55253f15ae9 = t477;

    // 0x665bb55253f15b13: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t478;
    *(uint8_t*)0x665bb55253f15ae9 = t478;

    // 0x665bb55253f15b15: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t479;
    *(uint8_t*)0x665bb55253f15ae9 = t479;

    // 0x665bb55253f15b17: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t480;
    *(uint8_t*)0x665bb55253f15ae9 = t480;

    // 0x665bb55253f15b19: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t481;
    *(uint8_t*)0x665bb55253f15ae9 = t481;

    // 0x665bb55253f15b1b: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t482;
    *(uint8_t*)0x665bb55253f15ae9 = t482;

    // 0x665bb55253f15b1d: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t483;
    *(uint8_t*)0x665bb55253f15ae9 = t483;

    // 0x665bb55253f15b1f: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t484;
    *(uint8_t*)0x665bb55253f15ae9 = t484;

    // 0x665bb55253f15b21: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t485;
    *(uint8_t*)0x665bb55253f15ae9 = t485;

    // 0x665bb55253f15b23: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t486;
    *(uint8_t*)0x665bb55253f15ae9 = t486;

    // 0x665bb55253f15b25: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t487;
    *(uint8_t*)0x665bb55253f15ae9 = t487;

    // 0x665bb55253f15b27: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t488;
    *(uint8_t*)0x665bb55253f15ae9 = t488;

    // 0x665bb55253f15b29: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t489;
    *(uint8_t*)0x665bb55253f15ae9 = t489;

    // 0x665bb55253f15b2b: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t490;
    *(uint8_t*)0x665bb55253f15ae9 = t490;

    // 0x665bb55253f15b2d: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t491;
    *(uint8_t*)0x665bb55253f15ae9 = t491;

    // 0x665bb55253f15b2f: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t492;
    *(uint8_t*)0x665bb55253f15ae9 = t492;

    // 0x665bb55253f15b31: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t493;
    *(uint8_t*)0x665bb55253f15ae9 = t493;

    // 0x665bb55253f15b33: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t494;
    *(uint8_t*)0x665bb55253f15ae9 = t494;

    // 0x665bb55253f15b35: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t495;
    *(uint8_t*)0x665bb55253f15ae9 = t495;

    // 0x665bb55253f15b37: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t496;
    *(uint8_t*)0x665bb55253f15ae9 = t496;

    // 0x665bb55253f15b39: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t497;
    *(uint8_t*)0x665bb55253f15ae9 = t497;

    // 0x665bb55253f15b3b: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t498;
    *(uint8_t*)0x665bb55253f15ae9 = t498;

    // 0x665bb55253f15b3d: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t499;
    *(uint8_t*)0x665bb55253f15ae9 = t499;
```
