# Devirtualized pseudocode — chain driver_140454919

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140454919` |
| seed | `0x5e491441303781c2` |
| insns_emulated | `3836` |
| expected_insns | `1137` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a62` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1126 |
| raw mem_writes | 6350 |
| stmts after lifting | 2360 |
| constant-only writes before fold | 1279 |
| constant-only writes after fold  | 1279 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 705 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a64
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2844)
    t2 = (v2852 - v2831)
    t3 = (v2854 + v2862)
    t4 = (v2864 - v2837)
    t5 = (v2866 * v2845)
    t6 = (v2854 + v2901)
    t7 = (v2903 - v2837)
    t8 = (v2911 - v2874)
    t9 = (v2837 + v2831)
   t10 = (v2931 + v2874)
   t11 = (v2995 * v2845)
   t12 = (v3048 - v2997)
   t13 = (v3064 + v2997)
   t14 = (v3122 * v2845)
   t15 = (v3130 - v3138)
   t16 = (v3161 + v3138)
   t17 = (v3222 * v2845)
   t18 = (v3234 - v3230)
   t19 = (v3254 + v3230)
   t20 = (v3344 ^ v3342)
   t21 = (v3348 * v3342)
   t22 = (v3359 >> 0x3c)
   t23 = (v3385 >> 0x20)
   t24 = zext<?>(v3396)
   t25 = (v3389 >> (zext<64>(extract<7:0>(v3361)) & 0x3f))
   t26 = (v3399 ^ v3355)
   t27 = (v3415 ^ v3413)
   t28 = (v3419 * v3413)
   t29 = (v3430 >> 0x3c)
   t30 = (v3439 >> 0x20)
   t31 = zext<?>(v3450)
   t32 = (v3443 >> (zext<64>(extract<7:0>(v3432)) & 0x3f))
   t33 = (v3406 * v3342)
   t34 = (v3466 ^ v3464)
   t35 = (v3468 * v3464)
   t36 = (v3479 >> 0x3c)
   t37 = (v3488 >> 0x20)
   t38 = zext<?>(v3499)
   t39 = (v3492 >> (zext<64>(extract<7:0>(v3481)) & 0x3f))
   t40 = (v3453 ^ v3426)
   t41 = (v3509 * v3413)
   t42 = (v3502 ^ v3475)
   t43 = (v3520 * v3464)
   t44 = (v3527 ^ v3460)
   t45 = (v3551 ^ v3538)
   t46 = (v3553 * v3538)
   t47 = (v3564 >> 0x3c)
   t48 = (v3573 >> 0x20)
   t49 = zext<?>(v3584)
   t50 = (v3577 >> (zext<64>(extract<7:0>(v3566)) & 0x3f))
   t51 = (v3594 ^ v3531)
   t52 = (v3587 ^ v3560)
   t53 = (v3603 * v3538)
   t54 = (v3610 ^ v3460)
   t55 = (v3621 ^ v3614)
   t56 = (v3643 * v3630)
   t57 = (v3664 * v2845)
   t58 = (v3516 ^ v3460)
   t59 = (v3705 + v3672)
   t60 = (v3707 + v3687)
   t61 = (v3623 | v3596)
   t62 = concat(0x0, ((v3735 == 1) ? 0x1 : 0x0))
   t63 = (v3741 ^ v3739)
   t64 = (v3743 * v3739)
   t65 = (v3754 >> 0x3c)
   t66 = (v3763 >> 0x20)
   t67 = zext<?>(v3774)
   t68 = (v3767 >> (zext<64>(extract<7:0>(v3756)) & 0x3f))
   t69 = (v3777 ^ v3750)
   t70 = (v3784 * v3739)
   t71 = (v3791 ^ v3460)
   t72 = concat(0x0, ((v3817 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v3888)
   t74 = (v3715 * v3896)
   t75 = (v4088 - v4062)
   t76 = (v4098 + v4090)
   t77 = concat(extract<63:8>(v3896), 0x0)
   t78 = (v4108 + v4497)
   t79 = (v4525 + v4517)
   t80 = (v4941 + v4923)
   t81 = (v4983 + v4975)
   t82 = (v5049 + v5041)
   t83 = (v5396 ^ v5392)
   t84 = (v5398 * v5392)
   t85 = (v5409 >> 0x3c)
   t86 = (v5418 >> 0x26)
   t87 = zext<?>(v5429)
   t88 = (v5422 >> (zext<64>(extract<7:0>(v5411)) & 0x3f))
   t89 = (v5432 ^ v5405)
   t90 = (v5439 * v5392)
   t91 = (v5452 ^ v5450)
   t92 = (v5454 * v5450)
   t93 = (v5465 >> 0x3c)
   t94 = (v5474 >> 0x26)
   t95 = zext<?>(v5485)
   t96 = (v5478 >> (zext<64>(extract<7:0>(v5467)) & 0x3f))
   t97 = (v5488 ^ v5461)
   t98 = (v5495 * v5450)
   t99 = (v5502 ^ v5446)
  t100 = (v5513 ^ v5506)
  t101 = (v5524 ^ v5522)
  t102 = (v5526 * v5522)
  t103 = (v5537 >> 0x3c)
  t104 = (v5546 >> 0x26)
  t105 = zext<?>(v5557)
  t106 = (v5550 >> (zext<64>(extract<7:0>(v5539)) & 0x3f))
  t107 = (v5560 ^ v5533)
  t108 = (v5567 * v5522)
  t109 = (v5574 ^ v5446)
  t110 = (v5585 ^ v5578)
  t111 = (v5587 | v5515)
  t112 = (v5603 ^ v5601)
  t113 = (v5605 * v5601)
  t114 = (v5616 >> 0x3c)
  t115 = (v5625 >> 0x26)
  t116 = zext<?>(v5644)
  t117 = (v5637 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
  t118 = (v5647 ^ v5627)
  t119 = (v5654 * v5601)
  t120 = (v5661 ^ v5446)
  t121 = (v5672 ^ v5665)
  t122 = (v5674 | v5594)
  t123 = concat(0x0, ((v5700 == 0) ? 0x1 : 0x0))
  t124 = (v5786 + v5768)
  t125 = (v5830 + v5828)
  t126 = (v5840 + v4147)
  t127 = (v5842 + v4062)
  t128 = (v5884 + v5882)
  t129 = (v5937 * v5939)
  t130 = (v5945 * v5939)
  t131 = (v5959 * v5961)
  t132 = (v5941 - v5967)
  t133 = (v5975 * v5983)
  t134 = (v5963 + v5985)
  t135 = (v5951 - v5989)
  t136 = (v5947 - v5967)
  t137 = (v6021 - v5985)
  t138 = (v5985 + v5967)
  t139 = (v6126 * v6128)
  t140 = (v6128 - v6134)
  t141 = (v6146 | v5983)
  t142 = (v6153 * v6136)
  t143 = (v6134 + v6171)
  t144 = (v6130 - v6175)
  t145 = (v6136 - v6195)
  t146 = (v6213 - v6175)
  t147 = (v6258 + v6250)
  t148 = (v6774 * v6754)
  t149 = (v7324 * v6754)
  t150 = (v7355 * v7357)
  t151 = (v7373 * v7365)
  t152 = (v7359 - v7379)
  t153 = (v7365 - v7401)
  t154 = (v7417 - v7379)
  t155 = (v7522 * v3889)
  t156 = (v7520 + v7530)
  t157 = (v7639 - v7663)
  t158 = (v7655 + v7665)
  t159 = (v7687 + v7520)
  t160 = (v7697 - v7695)
  t161 = (v7711 - v7687)
  t162 = (v7731 + v7729)
  t163 = (v7741 - v7695)
  t164 = (v7743 + v7755)
  t165 = (v7790 + v7782)
  t166 = (v7800 - v7687)
  t167 = (v7840 + v7832)
  t168 = (v7882 + v7874)
  t169 = (v8039 - v8037)
  t170 = (v8049 + v8041)
  t171 = (v8063 * v8075)
  t172 = (v8075 * v8081)
  t173 = (v8083 + v7915)
  t174 = (v8087 - v8037)
  t175 = (v8115 + v8107)
  t176 = (v8125 + v7520)
  t177 = (v8143 + v8135)
  t178 = (v8176 + v8077)
  t179 = (v8178 * v3889)
  t180 = (v8077 - v8186)
  t181 = (v8198 + v8190)
  t182 = (v8220 + v8212)
  t183 = (v8234 + v8081)
  t184 = (v8258 + v8250)
  t185 = (v8272 + v8244)
  t186 = (v8089 + v8186)
  t187 = (v8332 + v5898)
  t188 = (v8348 + v8340)
  t189 = (v8526 * v8524)
  t190 = (v8532 >> 0x20)
  t191 = (v8541 >> 0x3c)
  t192 = (v8534 >> (zext<64>(extract<7:0>(v8543)) & 0x3f))
  t193 = (v8550 ^ v8528)
  t194 = (v8559 * v8524)
  t195 = (v8566 ^ v8520)
  t196 = (v8522 << 0x30)
  t197 = (v8577 | v8416)
  t198 = (v8591 * v8570)
  t199 = -(v8593)
  t200 = (v8609 * v8570)
  t201 = (v8615 ^ v8520)
  t202 = (v8617 ^ v8611)
  t203 = (v8631 * v8570)
  t204 = (v8637 - v8633)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2403)
  t269 = extract<55:48>(v2403)
  t270 = extract<47:40>(v2403)
  t271 = extract<39:32>(v2403)
  t272 = extract<31:24>(v2403)
  t273 = extract<23:16>(v2403)
  t274 = extract<15:8>(v2403)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<63:56>(v2818)
  t290 = extract<55:48>(v2818)
  t291 = extract<47:40>(v2818)
  t292 = extract<39:32>(v2818)
  t293 = extract<31:24>(v2818)
  t294 = extract<23:16>(v2818)
  t295 = extract<15:8>(v2818)
  t296 = (extract<31:0>(v2818) >> 0x1f)
  t297 = extract<63:56>(v2947)
  t298 = extract<55:48>(v2947)
  t299 = extract<47:40>(v2947)
  t300 = extract<39:32>(v2947)
  t301 = extract<31:24>(v2947)
  t302 = extract<23:16>(v2947)
  t303 = extract<15:8>(v2947)
  t304 = extract<63:56>(v3084)
  t305 = extract<55:48>(v3084)
  t306 = extract<47:40>(v3084)
  t307 = extract<39:32>(v3084)
  t308 = extract<31:24>(v3084)
  t309 = extract<23:16>(v3084)
  t310 = extract<15:8>(v3084)
  t311 = extract<63:56>(v3194)
  t312 = extract<55:48>(v3194)
  t313 = extract<47:40>(v3194)
  t314 = extract<39:32>(v3194)
  t315 = extract<31:24>(v3194)
  t316 = extract<23:16>(v3194)
  t317 = extract<15:8>(v3194)
  t318 = extract<31:0>(v3361)
  t319 = extract<31:0>(v3432)
  t320 = extract<31:0>(v3481)
  t321 = extract<63:56>(v3417)
  t322 = extract<55:48>(v3417)
  t323 = extract<47:40>(v3417)
  t324 = extract<39:32>(v3417)
  t325 = extract<31:24>(v3417)
  t326 = extract<23:16>(v3417)
  t327 = extract<15:8>(v3417)
  t328 = extract<31:0>(v3566)
  t329 = extract<63:56>(v2845)
  t330 = extract<55:48>(v2845)
  t331 = extract<47:40>(v2845)
  t332 = extract<39:32>(v2845)
  t333 = extract<31:24>(v2844)
  t334 = extract<23:16>(v2844)
  t335 = extract<15:8>(v2844)
  t336 = extract<63:56>(v3645)
  t337 = extract<55:48>(v3645)
  t338 = extract<47:40>(v3645)
  t339 = extract<39:32>(v3645)
  t340 = extract<31:24>(v3645)
  t341 = extract<23:16>(v3645)
  t342 = extract<15:8>(v3645)
  t343 = extract<63:56>(v3672)
  t344 = extract<55:48>(v3672)
  t345 = extract<47:40>(v3672)
  t346 = extract<39:32>(v3672)
  t347 = extract<31:24>(v3672)
  t348 = extract<23:16>(v3672)
  t349 = extract<15:8>(v3672)
  t350 = extract<63:56>(v3687)
  t351 = extract<55:48>(v3687)
  t352 = extract<47:40>(v3687)
  t353 = extract<39:32>(v3687)
  t354 = extract<31:24>(v3687)
  t355 = extract<23:16>(v3687)
  t356 = extract<15:8>(v3687)
  t357 = extract<31:0>(v3756)
  t358 = (v3795 - v3802)
  t359 = (extract<31:0>(v3821) & extract<31:0>(v3737))
  t360 = extract<63:56>(v3889)
  t361 = extract<55:48>(v3889)
  t362 = extract<47:40>(v3889)
  t363 = extract<39:32>(v3889)
  t364 = extract<31:24>(v3888)
  t365 = extract<23:16>(v3888)
  t366 = extract<15:8>(v3888)
  t367 = extract<63:56>(v4062)
  t368 = extract<55:48>(v4062)
  t369 = extract<47:40>(v4062)
  t370 = extract<39:32>(v4062)
  t371 = extract<31:24>(v4062)
  t372 = extract<23:16>(v4062)
  t373 = extract<15:8>(v4062)
  t374 = extract<63:56>(v4090)
  t375 = extract<55:48>(v4090)
  t376 = extract<47:40>(v4090)
  t377 = extract<39:32>(v4090)
  t378 = extract<31:24>(v4090)
  t379 = extract<23:16>(v4090)
  t380 = extract<15:8>(v4090)
  t381 = extract<63:56>(v4160)
  t382 = extract<55:48>(v4160)
  t383 = extract<47:40>(v4160)
  t384 = extract<39:32>(v4160)
  t385 = extract<31:24>(v4160)
  t386 = extract<23:16>(v4160)
  t387 = extract<15:8>(v4160)
  t388 = extract<63:56>(v4173)
  t389 = extract<55:48>(v4173)
  t390 = extract<47:40>(v4173)
  t391 = extract<39:32>(v4173)
  t392 = extract<31:24>(v4173)
  t393 = extract<23:16>(v4173)
  t394 = extract<15:8>(v4173)
  t395 = extract<63:56>(v4199)
  t396 = extract<55:48>(v4199)
  t397 = extract<47:40>(v4199)
  t398 = extract<39:32>(v4199)
  t399 = extract<31:24>(v4199)
  t400 = extract<23:16>(v4199)
  t401 = extract<15:8>(v4199)
  t402 = extract<63:56>(v4212)
  t403 = extract<55:48>(v4212)
  t404 = extract<47:40>(v4212)
  t405 = extract<39:32>(v4212)
  t406 = extract<31:24>(v4212)
  t407 = extract<23:16>(v4212)
  t408 = extract<15:8>(v4212)
  t409 = extract<63:56>(v4238)
  t410 = extract<55:48>(v4238)
  t411 = extract<47:40>(v4238)
  t412 = extract<39:32>(v4238)
  t413 = extract<31:24>(v4238)
  t414 = extract<23:16>(v4238)
  t415 = extract<15:8>(v4238)
  t416 = extract<31:0>(v5411)
  t417 = extract<31:0>(v5467)
  t418 = extract<31:0>(v5539)
  t419 = extract<31:0>(v5618)
  t420 = extract<63:56>(v5898)
  t421 = extract<55:48>(v5898)
  t422 = extract<47:40>(v5898)
  t423 = extract<39:32>(v5898)
  t424 = extract<31:24>(v5898)
  t425 = extract<23:16>(v5898)
  t426 = extract<15:8>(v5898)
  t427 = extract<63:56>(v6153)
  t428 = extract<55:48>(v6153)
  t429 = extract<47:40>(v6153)
  t430 = extract<39:32>(v6153)
  t431 = extract<31:24>(v6153)
  t432 = extract<23:16>(v6153)
  t433 = extract<15:8>(v6153)
  t434 = extract<63:56>(v6585)
  t435 = extract<55:48>(v6585)
  t436 = extract<47:40>(v6585)
  t437 = extract<39:32>(v6585)
  t438 = extract<31:24>(v6585)
  t439 = extract<23:16>(v6585)
  t440 = extract<15:8>(v6585)
  t441 = extract<63:56>(v6118)
  t442 = extract<55:48>(v6118)
  t443 = extract<47:40>(v6118)
  t444 = extract<39:32>(v6118)
  t445 = extract<31:24>(v6118)
  t446 = extract<23:16>(v6118)
  t447 = extract<15:8>(v6118)
  t448 = extract<63:56>(v6308)
  t449 = extract<55:48>(v6308)
  t450 = extract<47:40>(v6308)
  t451 = extract<39:32>(v6308)
  t452 = extract<31:24>(v6308)
  t453 = extract<23:16>(v6308)
  t454 = extract<15:8>(v6308)
  t455 = extract<63:56>(v6754)
  t456 = extract<55:48>(v6754)
  t457 = extract<47:40>(v6754)
  t458 = extract<39:32>(v6754)
  t459 = extract<31:24>(v6754)
  t460 = extract<23:16>(v6754)
  t461 = extract<15:8>(v6754)
  t462 = extract<63:56>(v6786)
  t463 = extract<55:48>(v6786)
  t464 = extract<47:40>(v6786)
  t465 = extract<39:32>(v6786)
  t466 = extract<31:24>(v6786)
  t467 = extract<23:16>(v6786)
  t468 = extract<15:8>(v6786)
  t469 = extract<63:56>(v7336)
  t470 = extract<55:48>(v7336)
  t471 = extract<47:40>(v7336)
  t472 = extract<39:32>(v7336)
  t473 = extract<31:24>(v7336)
  t474 = extract<23:16>(v7336)
  t475 = extract<15:8>(v7336)
  t476 = extract<63:56>(v7499)
  t477 = extract<55:48>(v7499)
  t478 = extract<47:40>(v7499)
  t479 = extract<39:32>(v7499)
  t480 = extract<31:24>(v7499)
  t481 = extract<23:16>(v7499)
  t482 = extract<15:8>(v7499)
  t483 = extract<63:56>(v7896)
  t484 = extract<55:48>(v7896)
  t485 = extract<47:40>(v7896)
  t486 = extract<39:32>(v7896)
  t487 = extract<31:24>(v7896)
  t488 = extract<23:16>(v7896)
  t489 = extract<15:8>(v7896)
  t490 = extract<63:56>(v8157)
  t491 = extract<55:48>(v8157)
  t492 = extract<47:40>(v8157)
  t493 = extract<39:32>(v8157)
  t494 = extract<31:24>(v8157)
  t495 = extract<23:16>(v8157)
  t496 = extract<15:8>(v8157)
  t497 = extract<63:56>(v8398)
  t498 = extract<55:48>(v8398)
  t499 = extract<47:40>(v8398)
  t500 = extract<39:32>(v8398)
  t501 = extract<31:24>(v8398)
  t502 = extract<23:16>(v8398)
  t503 = extract<15:8>(v8398)
  t504 = extract<63:56>(v8406)
  t505 = extract<55:48>(v8406)
  t506 = extract<47:40>(v8406)
  t507 = extract<39:32>(v8406)
  t508 = extract<31:24>(v8406)
  t509 = extract<23:16>(v8406)
  t510 = extract<15:8>(v8406)
  t511 = extract<63:56>(v8438)
  t512 = extract<55:48>(v8438)
  t513 = extract<47:40>(v8438)
  t514 = extract<39:32>(v8438)
  t515 = extract<31:24>(v8438)
  t516 = extract<23:16>(v8438)
  t517 = extract<15:8>(v8438)
  t518 = extract<63:56>(v8436)
  t519 = extract<55:48>(v8436)
  t520 = extract<47:40>(v8436)
  t521 = extract<39:32>(v8436)
  t522 = extract<31:24>(v8436)
  t523 = extract<23:16>(v8436)
  t524 = extract<15:8>(v8436)
  t525 = extract<7:0>(v8584)
  t526 = (0x2 * extract<7:0>(v8584))
  t527 = (0x3 * extract<7:0>(v8584))
  t528 = (0x4 * extract<7:0>(v8584))
  t529 = (0x5 * extract<7:0>(v8584))
  t530 = (0x6 * extract<7:0>(v8584))
  t531 = (0x7 * extract<7:0>(v8584))
  t532 = (0x8 * extract<7:0>(v8584))
  t533 = (0x9 * extract<7:0>(v8584))
  t534 = (0xa * extract<7:0>(v8584))
  t535 = (0xb * extract<7:0>(v8584))
  t536 = (0xc * extract<7:0>(v8584))
  t537 = (0xd * extract<7:0>(v8584))
  t538 = (0xe * extract<7:0>(v8584))
  t539 = (0xf * extract<7:0>(v8584))
  t540 = (0x10 * extract<7:0>(v8584))
  t541 = (0x11 * extract<7:0>(v8584))
  t542 = (0x12 * extract<7:0>(v8584))
  t543 = (0x13 * extract<7:0>(v8584))
  t544 = (0x14 * extract<7:0>(v8584))
  t545 = (0x15 * extract<7:0>(v8584))
  t546 = (0x16 * extract<7:0>(v8584))
  t547 = (0x17 * extract<7:0>(v8584))
  t548 = (0x18 * extract<7:0>(v8584))
  t549 = (0x19 * extract<7:0>(v8584))
  t550 = (0x1a * extract<7:0>(v8584))
  t551 = (0x1b * extract<7:0>(v8584))
  t552 = (0x1c * extract<7:0>(v8584))
  t553 = (0x1d * extract<7:0>(v8584))
  t554 = (0x1e * extract<7:0>(v8584))
  t555 = (0x1f * extract<7:0>(v8584))
  t556 = (0x20 * extract<7:0>(v8584))
  t557 = (0x21 * extract<7:0>(v8584))
  t558 = (0x22 * extract<7:0>(v8584))
  t559 = (0x23 * extract<7:0>(v8584))
  t560 = (0x24 * extract<7:0>(v8584))
  t561 = (0x25 * extract<7:0>(v8584))
  t562 = (0x26 * extract<7:0>(v8584))
  t563 = (0x27 * extract<7:0>(v8584))
  t564 = (0x28 * extract<7:0>(v8584))
  t565 = (0x29 * extract<7:0>(v8584))
  t566 = (0x2a * extract<7:0>(v8584))
  t567 = (0x2b * extract<7:0>(v8584))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416d47c0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141511d46: mov rbp, rsp
    rbp = v2796;

    // 0x141511d50: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x141511d5f: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141511d67: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2757;

    // 0x141511d7c: shr ebx, 0x1f
    rbx = t1;

    // 0x141511d89: sub rsi, rdx
    rsi = t2;

    // 0x141511d93: lea rdi, [rsi + rax]
    rdi = t3;

    // 0x141511d97: sub rdi, r9
    rdi = t4;

    // 0x141511d9a: imul rdi, rbx
    rdi = t5;

    // 0x141511db2: mov r14, r8
    r14 = v2895;

    // 0x141511db5: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141511dc4: add rsi, rcx
    rsi = t6;

    // 0x141511dc7: sub rsi, r9
    rsi = t7;

    // 0x141511dca: sub rsi, rdi
    rsi = t8;

    // 0x141511dd1: add r9, rdx
    r9 = t9;

    // 0x141511dd4: add r9, rdi
    r9 = t10;

    // 0x141511dd7: add r9, rsi
    r9 = v2939;

    // 0x141511deb: mov rdx, rax
    rdx = v2862;

    // 0x141511e02: imul rdi, rbx
    rdi = t11;

    // 0x141511e06: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141511e2e: sub rsi, rdi
    rsi = t12;

    // 0x141511e34: add r13, rdi
    r13 = t13;

    // 0x141511e3b: add r13, rsi
    r13 = v3072;

    // 0x141511e62: imul rdx, rbx
    rdx = t14;

    // 0x141511e66: sub rdi, rdx
    rdi = t15;

    // 0x141511e73: add rsi, rdx
    rsi = t16;

    // 0x141511e76: mov rcx, r14
    rcx = v2897;

    // 0x141511e81: add rsi, rdi
    rsi = v3169;

    // 0x141511e98: imul rax, rbx
    rax = t17;

    // 0x141511e9f: sub r8, rax
    r8 = t18;

    // 0x141511ea9: add r14, rax
    r14 = t19;

    // 0x141511eac: add r14, r8
    r14 = v3262;

    // 0x141511ed4: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141511edc: mov r9, r12
    r9 = v2673;

    // 0x141511eed: mov r8, rax
    r8 = v3327;

    // 0x141511ef0: mov rsi, rax
    rsi = v3327;

    // 0x141511ef3: xor r8, r11
    r8 = t20;

    // 0x141511ef6: imul r8, r11
    r8 = t21;

    // 0x141511efa: mov rdx, r8
    rdx = v3355;

    // 0x141511efd: shr rdx, 0x3c
    rdx = t22;

    // 0x141511f08: mov rdi, r8
    rdi = v3355;

    // 0x141511f0d: shr rdi, cl
    rdi = t23;

    // 0x141511f10: mov ecx, edx
    rcx = t24;

    // 0x141511f12: shr rdi, cl
    rdi = t25;

    // 0x141511f15: xor rdi, r8
    rdi = t26;

    // 0x141511f22: mov r10, rsi
    r10 = v3346;

    // 0x141511f25: mov r12, rsi
    r12 = v3346;

    // 0x141511f28: xor r10, r8
    r10 = t27;

    // 0x141511f2b: imul r10, r8
    r10 = t28;

    // 0x141511f2f: mov rdx, r10
    rdx = v3426;

    // 0x141511f32: shr rdx, 0x3c
    rdx = t29;

    // 0x141511f36: mov rsi, r10
    rsi = v3426;

    // 0x141511f3b: shr rsi, cl
    rsi = t30;

    // 0x141511f3e: mov ecx, edx
    rcx = t31;

    // 0x141511f40: shr rsi, cl
    rsi = t32;

    // 0x141511f43: imul rdi, r11
    rdi = t33;

    // 0x141511f51: mov r13, r12
    r13 = v3417;

    // 0x141511f54: xor r13, r15
    r13 = t34;

    // 0x141511f57: imul r13, r15
    r13 = t35;

    // 0x141511f5b: mov rdx, r13
    rdx = v3475;

    // 0x141511f5e: shr rdx, 0x3c
    rdx = t36;

    // 0x141511f62: mov r11, r13
    r11 = v3475;

    // 0x141511f67: shr r11, cl
    r11 = t37;

    // 0x141511f6a: mov ecx, edx
    rcx = t38;

    // 0x141511f6c: shr r11, cl
    r11 = t39;

    // 0x141511f6f: xor rsi, r10
    rsi = t40;

    // 0x141511f72: imul rsi, r8
    rsi = t41;

    // 0x141511f76: xor r11, r13
    r11 = t42;

    // 0x141511f79: imul r11, r15
    r11 = t43;

    // 0x141511f7d: xor r11, rdi
    r11 = t44;

    // 0x141511f91: mov r10, r12
    r10 = v3417;

    // 0x141511f94: xor r10, r8
    r10 = t45;

    // 0x141511f97: imul r10, r8
    r10 = t46;

    // 0x141511f9b: mov rdx, r10
    rdx = v3560;

    // 0x141511f9e: shr rdx, 0x3c
    rdx = t47;

    // 0x141511fa2: mov r15, r10
    r15 = v3560;

    // 0x141511fa7: shr r15, cl
    r15 = t48;

    // 0x141511faa: mov ecx, edx
    rcx = t49;

    // 0x141511fac: shr r15, cl
    r15 = t50;

    // 0x141511fb9: xor rcx, r11
    rcx = t51;

    // 0x141511fbc: xor r15, r10
    r15 = t52;

    // 0x141511fbf: imul r15, r8
    r15 = t53;

    // 0x141511fc3: xor r15, rdi
    r15 = t54;

    // 0x141511fd0: xor rdx, r15
    rdx = t55;

    // 0x141511fe1: mov r10, rbx
    r10 = v2845;

    // 0x141511fe4: imul r10, r8
    r10 = t56;

    // 0x141511fff: imul r10, rbx
    r10 = t57;

    // 0x141512007: xor rsi, rdi
    rsi = t58;

    // 0x14151201b: add r8, r10
    r8 = t59;

    // 0x14151201e: add r8, rsi
    r8 = t60;

    // 0x141512024: or rdx, rcx
    rdx = t61;

    // 0x141512027: sete r11b
    r11 = t62;

    // 0x141512035: mov rdx, r12
    rdx = v3417;

    // 0x141512038: xor rdx, rsi
    rdx = t63;

    // 0x14151203b: imul rdx, rsi
    rdx = t64;

    // 0x14151203f: mov r10, rdx
    r10 = v3750;

    // 0x141512042: shr r10, 0x3c
    r10 = t65;

    // 0x141512046: mov r13, rdx
    r13 = v3750;

    // 0x14151204b: shr r13, cl
    r13 = t66;

    // 0x14151204e: mov ecx, r10d
    rcx = t67;

    // 0x141512051: shr r13, cl
    r13 = t68;

    // 0x141512054: xor r13, rdx
    r13 = t69;

    // 0x141512057: imul r13, rsi
    r13 = t70;

    // 0x14151205b: xor r13, rdi
    r13 = t71;

    // 0x14151206d: sete cl
    rcx = t72;

    // 0x141512070: mov rsi, rcx
    rsi = v3819;

    // 0x141512073: mov r15, qword ptr [r9 + 0x1a0]
    r15 = v2742;

    // 0x141512084: mov r10, r15
    r10 = v3823;

    // 0x14151208e: mov rdx, r10
    rdx = v3836;

    // 0x141512095: mov r9, qword ptr [rbp - 0x48]
    r9 = v2833;

    // 0x1415120a4: mov rdi, r10
    rdi = v3836;

    // 0x1415120b2: and esi, r11d
    rsi = t73;

    // 0x1415120b5: mov rbx, rsi
    rbx = v3889;

    // 0x1415120c6: mov r13, r15
    r13 = v3823;

    // 0x1415120d0: mov rdx, r13
    rdx = v3920;

    // 0x1415120d7: mov r11, r13
    r11 = v3920;

    // 0x1415120e2: shr r11, cl
    r11 = v3937;

    // 0x141512100: mov rsi, r15
    rsi = v3823;

    // 0x14151210a: mov rdx, rsi
    rdx = v3993;

    // 0x141512111: mov r10, rsi
    r10 = v3993;

    // 0x141512143: imul r8, rbx
    r8 = t74;

    // 0x14151214e: mov r10, qword ptr [rbp - 0x10]
    r10 = v2897;

    // 0x141512158: mov r9, qword ptr [rbp - 0x20]
    r9 = v3672;

    // 0x14151215c: sub r9, r8
    r9 = t75;

    // 0x141512169: add r13, r9
    r13 = t76;

    // 0x14151216c: mov r11, r9
    r11 = v4090;

    // 0x141512181: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x141512185: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14151218f: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14151219a: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1415121b0: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x1415121bb: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1415121c9: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x1415121d7: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1415121e5: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x1415121fa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2947;

    // 0x141512213: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3084;

    // 0x141512229: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3194;

    // 0x141512238: sete bl
    rbx = t77;

    // 0x141512245: mov rsi, r15
    rsi = v3823;

    // 0x14151224f: mov rdx, rsi
    rdx = v4328;

    // 0x141512256: mov r9, rsi
    r9 = v4328;

    // 0x14151226e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3308;

    // 0x14151227d: and bl, r10b
    rbx = t77;

    // 0x141512295: mov r8, rcx
    r8 = v4418;

    // 0x1415122a2: mov rsi, r15
    rsi = v3823;

    // 0x1415122ac: mov rdx, rsi
    rdx = v4433;

    // 0x1415122b3: mov r9, rsi
    r9 = v4433;

    // 0x1415122be: shr r9, cl
    r9 = v4450;

    // 0x1415122d9: lea rax, [r11 + r9]
    rax = t78;

    // 0x1415122dd: sub rax, r13
    rax = v4515;

    // 0x1415122ea: add r14, rax
    r14 = t79;

    // 0x1415122f7: mov rsi, r15
    rsi = v3823;

    // 0x141512301: mov rdx, rsi
    rdx = v4546;

    // 0x141512308: mov rdi, rsi
    rdi = v4546;

    // 0x141512323: mov r11, r15
    r11 = v3823;

    // 0x14151232d: mov rdx, r11
    rdx = v4597;

    // 0x141512334: mov rsi, r11
    rsi = v4597;

    // 0x14151235a: mov r9, r15
    r9 = v3823;

    // 0x141512364: mov rdx, r9
    rdx = v4663;

    // 0x14151236b: mov r11, r9
    r11 = v4663;

    // 0x1415123a4: sete bl
    rbx = t77;

    // 0x1415123b8: mov rdi, r15
    rdi = v3823;

    // 0x1415123c2: mov rdx, rdi
    rdx = v4767;

    // 0x1415123c9: mov r9, rdi
    r9 = v4767;

    // 0x1415123db: and bl, byte ptr [rbp - 0x10]
    rbx = t77;

    // 0x1415123fa: mov r8, rcx
    r8 = v4846;

    // 0x14151240e: mov rdx, r15
    rdx = v4859;

    // 0x141512415: mov r9, r15
    r9 = v4859;

    // 0x14151243e: mov r12, qword ptr [rbp - 0x20]
    r12 = v4090;

    // 0x141512442: lea rax, [r12 + r9]
    rax = t80;

    // 0x14151244d: sub rax, r13
    rax = v4943;

    // 0x141512457: sub rax, r14
    rax = v4956;

    // 0x141512464: add r15, rax
    r15 = t81;

    // 0x141512478: mov r10, qword ptr [rbp - 0x48]
    r10 = v2833;

    // 0x14151248e: mov rax, r12
    rax = v4941;

    // 0x141512491: sub rax, rsi
    rax = v5031;

    // 0x141512494: sub rax, r15
    rax = v5033;

    // 0x1415124a1: add r13, rax
    r13 = t82;

    // 0x1415124ae: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4251;

    // 0x1415124b2: mov rdi, rbx
    rdi = v5061;

    // 0x1415124bc: mov rsi, rdi
    rsi = v5072;

    // 0x1415124ce: mov rdx, rdi
    rdx = v5072;

    // 0x1415124ed: mov r9, rbx
    r9 = v5061;

    // 0x1415124f7: mov rsi, r9
    rsi = v5144;

    // 0x1415124fe: mov rdi, r9
    rdi = v5144;

    // 0x14151252d: mov r9, rbx
    r9 = v5061;

    // 0x141512530: mov r14, rbx
    r14 = v5061;

    // 0x14151253a: mov rsi, r9
    rsi = v5217;

    // 0x141512541: mov rbx, r9
    rbx = v5217;

    // 0x141512570: mov rsi, r14
    rsi = v5208;

    // 0x14151257a: mov r14, rsi
    r14 = v5288;

    // 0x141512581: mov rbx, rsi
    rbx = v5288;

    // 0x1415125cc: mov r10, qword ptr [rbp - 0x60]
    r10 = v4199;

    // 0x1415125d0: mov r9, r10
    r9 = v5394;

    // 0x1415125d3: xor r9, rax
    r9 = t83;

    // 0x1415125d6: imul r9, rax
    r9 = t84;

    // 0x1415125da: mov rsi, r9
    rsi = v5405;

    // 0x1415125dd: shr rsi, 0x3c
    rsi = t85;

    // 0x1415125e1: mov rdx, r9
    rdx = v5405;

    // 0x1415125e7: shr rdx, cl
    rdx = t86;

    // 0x1415125ea: mov ecx, esi
    rcx = t87;

    // 0x1415125ec: shr rdx, cl
    rdx = t88;

    // 0x1415125ef: xor rdx, r9
    rdx = t89;

    // 0x1415125f2: imul rdx, rax
    rdx = t90;

    // 0x141512600: mov r9, r10
    r9 = v5394;

    // 0x141512603: xor r9, rax
    r9 = t91;

    // 0x141512606: imul r9, rax
    r9 = t92;

    // 0x14151260a: mov rsi, r9
    rsi = v5461;

    // 0x14151260d: shr rsi, 0x3c
    rsi = t93;

    // 0x141512611: mov rbx, r9
    rbx = v5461;

    // 0x141512617: shr rbx, cl
    rbx = t94;

    // 0x14151261a: mov ecx, esi
    rcx = t95;

    // 0x14151261c: shr rbx, cl
    rbx = t96;

    // 0x14151261f: xor rbx, r9
    rbx = t97;

    // 0x141512622: imul rbx, rax
    rbx = t98;

    // 0x141512626: xor rbx, rdx
    rbx = t99;

    // 0x141512633: xor r9, rbx
    r9 = t100;

    // 0x141512640: mov rbx, r10
    rbx = v5394;

    // 0x141512643: xor rbx, rax
    rbx = t101;

    // 0x141512646: imul rbx, rax
    rbx = t102;

    // 0x14151264a: mov rsi, rbx
    rsi = v5533;

    // 0x14151264d: shr rsi, 0x3c
    rsi = t103;

    // 0x141512651: mov r14, rbx
    r14 = v5533;

    // 0x141512657: shr r14, cl
    r14 = t104;

    // 0x14151265a: mov ecx, esi
    rcx = t105;

    // 0x14151265c: shr r14, cl
    r14 = t106;

    // 0x14151265f: xor r14, rbx
    r14 = t107;

    // 0x141512662: imul r14, rax
    r14 = t108;

    // 0x141512666: xor r14, rdx
    r14 = t109;

    // 0x141512673: xor rax, r14
    rax = t110;

    // 0x141512676: or rax, r9
    rax = t111;

    // 0x141512683: mov rcx, r10
    rcx = v5394;

    // 0x141512686: xor rcx, r9
    rcx = t112;

    // 0x141512689: imul rcx, r9
    rcx = t113;

    // 0x14151268d: mov rsi, rcx
    rsi = v5612;

    // 0x141512690: shr rsi, 0x3c
    rsi = t114;

    // 0x141512694: mov rbx, rcx
    rbx = v5612;

    // 0x141512697: mov r10, rcx
    r10 = v5612;

    // 0x1415126a4: shr rbx, cl
    rbx = t115;

    // 0x1415126a7: mov ecx, esi
    rcx = t116;

    // 0x1415126a9: shr rbx, cl
    rbx = t117;

    // 0x1415126ac: xor rbx, r10
    rbx = t118;

    // 0x1415126af: imul rbx, r9
    rbx = t119;

    // 0x1415126b3: xor rbx, rdx
    rbx = t120;

    // 0x1415126c0: xor rcx, rbx
    rcx = t121;

    // 0x1415126c9: or rcx, rax
    rcx = t122;

    // 0x1415126cc: setne dl
    rdx = t123;

    // 0x1415126d9: mov r9, qword ptr [rbp - 0x50]
    r9 = v4251;

    // 0x1415126e4: mov rsi, r9
    rsi = v5715;

    // 0x1415126eb: mov r8, r9
    r8 = v5715;

    // 0x14151270e: mov rax, r12
    rax = v4941;

    // 0x141512711: add rax, r8
    rax = t124;

    // 0x141512714: sub rax, qword ptr [rbp - 0xa0]
    rax = v5788;

    // 0x14151271b: sub rax, qword ptr [rbp - 0xa8]
    rax = v5796;

    // 0x141512722: sub rax, r15
    rax = v5804;

    // 0x141512725: sub rax, r13
    rax = v5812;

    // 0x141512728: mov rdx, rax
    rdx = v5820;

    // 0x141512735: add rax, rdx
    rax = t125;

    // 0x141512738: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3645;

    // 0x14151273c: add rdx, qword ptr [rbp - 0x98]
    rdx = t126;

    // 0x141512743: add rdx, qword ptr [rbp - 0xb8]
    rdx = t127;

    // 0x14151274a: add rdx, qword ptr [rbp - 0xb0]
    rdx = v5850;

    // 0x141512751: add rdx, r15
    rdx = v5858;

    // 0x141512754: add rdx, r13
    rdx = v5866;

    // 0x141512757: mov rsi, rdx
    rsi = v5874;

    // 0x141512764: add rdx, rsi
    rdx = t128;

    // 0x14151276b: add rdx, rax
    rdx = v5886;

    // 0x141512772: mov r13, qword ptr [rbp - 0x48]
    r13 = v2833;

    // 0x14151277c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4285;

    // 0x14151278d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4160;

    // 0x141512794: imul rcx, rdx
    rcx = t129;

    // 0x1415127a2: imul rax, rdx
    rax = t130;

    // 0x1415127a6: sub rdx, rsi
    rdx = v5939;

    // 0x1415127a9: mov rdi, rdx
    rdi = v5951;

    // 0x1415127ac: mov r9, qword ptr [rbp - 0x80]
    r9 = v2845;

    // 0x1415127b0: imul rdi, r9
    rdi = t131;

    // 0x1415127b4: add rsi, rdi
    rsi = v5963;

    // 0x1415127b7: sub rcx, rsi
    rcx = t132;

    // 0x1415127ba: mov r11, qword ptr [rbp - 0x58]
    r11 = v3889;

    // 0x1415127be: imul rcx, r11
    rcx = t133;

    // 0x1415127c2: add rdi, rcx
    rdi = t134;

    // 0x1415127c5: sub rdx, rdi
    rdx = t135;

    // 0x1415127c8: mov rdi, rdx
    rdi = v5997;

    // 0x1415127cb: mov r14, qword ptr [rbp - 0x70]
    r14 = v4121;

    // 0x1415127d3: sub rax, rsi
    rax = t136;

    // 0x1415127d6: sub rax, rdi
    rax = v6013;

    // 0x1415127d9: sub rax, rcx
    rax = t137;

    // 0x1415127dc: mov r15, qword ptr [rbp - 0x30]
    r15 = v4468;

    // 0x1415127e4: mov r12, qword ptr [rbp - 0x10]
    r12 = v4894;

    // 0x1415127e8: mov r8, r12
    r8 = v6043;

    // 0x1415127eb: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5364;

    // 0x1415127ef: or r8, rbx
    r8 = v6047;

    // 0x1415127f2: or r8, r10
    r8 = v5750;

    // 0x1415127f9: sub rdx, rdi
    rdx = v5997;

    // 0x1415127fc: sub rdx, rax
    rdx = v6074;

    // 0x141512803: add rcx, rsi
    rcx = t138;

    // 0x141512806: add rcx, rdi
    rcx = v6094;

    // 0x141512809: add rcx, rax
    rcx = v6102;

    // 0x14151280c: add rcx, rdx
    rcx = v6110;

    // 0x141512819: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4173;

    // 0x141512820: imul rax, rsi
    rax = t139;

    // 0x141512824: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3417;

    // 0x14151282b: sub rsi, rdi
    rsi = t140;

    // 0x14151282e: mov rdx, r14
    rdx = v6007;

    // 0x141512831: or rdx, r9
    rdx = v5961;

    // 0x141512834: or rdx, r11
    rdx = t141;

    // 0x14151283b: imul rdx, rsi
    rdx = t142;

    // 0x14151283f: add rdi, rdx
    rdi = t143;

    // 0x141512842: sub rax, rdi
    rax = t144;

    // 0x141512849: add rdx, rax
    rdx = v6171;

    // 0x14151284c: sub rsi, rdx
    rsi = t145;

    // 0x14151285c: sub rdx, rdi
    rdx = t146;

    // 0x14151285f: add rdi, rax
    rdi = v6175;

    // 0x141512862: sub rdx, rax
    rdx = v6220;

    // 0x141512865: mov rax, rsi
    rax = v6203;

    // 0x14151286c: sub rdx, rax
    rdx = v6236;

    // 0x141512879: add r8, rdx
    r8 = t147;

    // 0x14151287c: add rdi, rax
    rdi = v6228;

    // 0x14151287f: sub rsi, rax
    rsi = v6203;

    // 0x141512886: add rdi, r8
    rdi = v6268;

    // 0x141512889: sub rsi, r8
    rsi = v6276;

    // 0x141512890: add rsi, rdi
    rsi = v6288;

    // 0x141512893: mov r10, qword ptr [rbp - 0x40]
    r10 = v4285;

    // 0x14151289a: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4186;

    // 0x1415128c0: mov r11, r9
    r11 = v6320;

    // 0x1415128cd: mov r12, r10
    r12 = v6316;

    // 0x141512904: or r8, rax
    r8 = v6476;

    // 0x141512936: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x14151293a: mov r14, qword ptr [rbp - 0x20]
    r14 = v5898;

    // 0x141512965: mov rax, r10
    rax = v6497;

    // 0x14151296f: mov rcx, rax
    rcx = v6694;

    // 0x141512983: or rax, rcx
    rax = v6713;

    // 0x141512986: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6153;

    // 0x14151298a: or rcx, qword ptr [rbp - 0x28]
    rcx = v6727;

    // 0x14151298e: mov r8, qword ptr [rbp - 0x30]
    r8 = v4468;

    // 0x141512992: mov rsi, r8
    rsi = v6736;

    // 0x141512995: or rsi, qword ptr [rbp - 0x10]
    rsi = v4894;

    // 0x141512999: or rsi, rcx
    rsi = v6729;

    // 0x14151299c: or rsi, qword ptr [rbp - 0x18]
    rsi = v6747;

    // 0x1415129a4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4212;

    // 0x1415129ab: sub rcx, rax
    rcx = v6772;

    // 0x1415129ae: imul rcx, rsi
    rcx = t148;

    // 0x1415129b2: add rcx, rax
    rcx = v6782;

    // 0x1415129bc: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3889;

    // 0x1415129c0: mov r9, qword ptr [rbp - 0x90]
    r9 = v4225;

    // 0x1415129e3: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3823;

    // 0x1415129ea: mov r10, rbx
    r10 = v6821;

    // 0x1415129f4: mov rsi, r10
    rsi = v6832;

    // 0x1415129fb: mov rdx, r10
    rdx = v6832;

    // 0x141512a0a: shr rdx, cl
    rdx = v6851;

    // 0x141512a28: mov rcx, rbx
    rcx = v6821;

    // 0x141512a32: mov rsi, rcx
    rsi = v6891;

    // 0x141512a39: mov r10, rcx
    r10 = v6891;

    // 0x141512a3c: mov rbx, rcx
    rbx = v6891;

    // 0x141512a80: mov r15, r14
    r15 = v6869;

    // 0x141512a83: sub r15, r9
    r15 = v6973;

    // 0x141512a86: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4251;

    // 0x141512a8a: lea r10, [r15 + rdi]
    r10 = v6983;

    // 0x141512a93: sub r15, r10
    r15 = v6975;

    // 0x141512a96: add rsi, r15
    rsi = v6965;

    // 0x141512aab: add r12, r15
    r12 = v7013;

    // 0x141512aae: sub r12, rsi
    r12 = v7017;

    // 0x141512abb: mov rbx, rdi
    rbx = v6983;

    // 0x141512ac5: mov rax, rbx
    rax = v7044;

    // 0x141512acc: mov rdx, rbx
    rdx = v7044;

    // 0x141512b03: mov rax, rdi
    rax = v7109;

    // 0x141512b0a: mov r12, rdi
    r12 = v7109;

    // 0x141512b3d: add rax, r15
    rax = v7171;

    // 0x141512b40: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4894;

    // 0x141512b48: sub r14, r10
    r14 = v6869;

    // 0x141512b4b: sub r14, rsi
    r14 = v7189;

    // 0x141512b4e: sub r14, r13
    r14 = v7197;

    // 0x141512b51: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5364;

    // 0x141512b59: sub rax, rsi
    rax = v7175;

    // 0x141512b5c: sub rax, r13
    rax = v7219;

    // 0x141512b5f: sub rax, r14
    rax = v7227;

    // 0x141512b6f: add r11, qword ptr [rbp - 0x90]
    r11 = v4225;

    // 0x141512b76: add r11, r10
    r11 = v6987;

    // 0x141512b79: add r11, rsi
    r11 = v7007;

    // 0x141512b7c: add r11, r13
    r11 = v7185;

    // 0x141512b7f: add r11, r14
    r11 = v7215;

    // 0x141512b82: mov r12, qword ptr [rbp - 0x18]
    r12 = v5750;

    // 0x141512b8a: add r11, rcx
    r11 = v7295;

    // 0x141512b8d: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x141512b98: mov rax, qword ptr [rbp - 0x110]
    rax = v2818;

    // 0x141512b9f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4268;

    // 0x141512ba6: sub rax, rcx
    rax = v7320;

    // 0x141512ba9: imul rax, qword ptr [rbp - 0x40]
    rax = t149;

    // 0x141512bae: add rax, rcx
    rax = v7332;

    // 0x141512bc2: mov rax, qword ptr [rbp - 0x100]
    rax = v4238;

    // 0x141512bc9: imul rcx, rax
    rcx = t150;

    // 0x141512bcd: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4302;

    // 0x141512bd4: sub rax, rdx
    rax = v7357;

    // 0x141512bd7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6153;

    // 0x141512bdb: imul rsi, rax
    rsi = t151;

    // 0x141512bdf: add rdx, rsi
    rdx = v7375;

    // 0x141512be2: sub rcx, rdx
    rcx = t152;

    // 0x141512be5: mov r14, qword ptr [rbp - 0x30]
    r14 = v4468;

    // 0x141512bed: add rsi, rcx
    rsi = v7375;

    // 0x141512bf0: sub rax, rsi
    rax = t153;

    // 0x141512bf3: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3417;

    // 0x141512bfa: sub rsi, rdx
    rsi = t154;

    // 0x141512bfd: add rdx, rcx
    rdx = v7379;

    // 0x141512c00: sub rsi, rcx
    rsi = v7419;

    // 0x141512c03: mov rcx, rax
    rcx = v7409;

    // 0x141512c0a: mov r11, rbx
    r11 = v7183;

    // 0x141512c0d: add rdx, rcx
    rdx = v7427;

    // 0x141512c10: sub rsi, rcx
    rsi = v7435;

    // 0x141512c13: sub rax, rcx
    rax = v7409;

    // 0x141512c1a: add rdx, rsi
    rdx = v7451;

    // 0x141512c1d: sub rax, rsi
    rax = v7467;

    // 0x141512c24: add rax, rdx
    rax = v7479;

    // 0x141512c38: mov r10, qword ptr [rbp - 0x98]
    r10 = v4147;

    // 0x141512c42: imul rax, qword ptr [rbp - 0x58]
    rax = t155;

    // 0x141512c4c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4251;

    // 0x141512c59: mov rsi, rdi
    rsi = v7536;

    // 0x141512c5c: mov r8, rdi
    r8 = v7536;

    // 0x141512c6d: mov rdx, rsi
    rdx = v7575;

    // 0x141512ca9: lea rsi, [r10 + rax]
    rsi = t156;

    // 0x141512cad: sub rdi, rsi
    rdi = t157;

    // 0x141512cb0: add rcx, rdi
    rcx = t158;

    // 0x141512cb3: mov r15, qword ptr [rbp - 0x70]
    r15 = v4121;

    // 0x141512cbb: add rax, rcx
    rax = v7530;

    // 0x141512cbe: lea rdx, [rax + r10]
    rdx = t159;

    // 0x141512ccc: sub rdi, rdx
    rdi = t160;

    // 0x141512cd3: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4923;

    // 0x141512cda: sub r8, rax
    r8 = t161;

    // 0x141512cdd: sub r8, rdi
    r8 = v7713;

    // 0x141512ce0: mov r9, r8
    r9 = v7721;

    // 0x141512ced: add r8, r9
    r8 = t162;

    // 0x141512cf0: mov r9, qword ptr [rbp - 0x118]
    r9 = v3001;

    // 0x141512cf7: sub r9, rdx
    r9 = t163;

    // 0x141512d04: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2833;

    // 0x141512d0b: add r9, rdx
    r9 = t164;

    // 0x141512d12: sub r9, rdi
    r9 = v7762;

    // 0x141512d15: sub r9, r8
    r9 = v7774;

    // 0x141512d22: add rdx, r9
    rdx = t165;

    // 0x141512d25: mov r9, qword ptr [rbp - 0x60]
    r9 = v5768;

    // 0x141512d29: sub r9, rax
    r9 = t166;

    // 0x141512d2c: mov r11, qword ptr [rbp - 0x28]
    r11 = v5364;

    // 0x141512d34: sub r9, rdi
    r9 = v7802;

    // 0x141512d37: sub r9, r8
    r9 = v7816;

    // 0x141512d3a: sub r9, rdx
    r9 = v7824;

    // 0x141512d47: add rax, r9
    rax = t167;

    // 0x141512d4a: add rcx, rsi
    rcx = v7663;

    // 0x141512d4d: add rcx, rdi
    rcx = v7850;

    // 0x141512d50: add rcx, r8
    rcx = v7858;

    // 0x141512d53: add rcx, rdx
    rcx = v7866;

    // 0x141512d60: add rdx, rcx
    rdx = t168;

    // 0x141512d67: add rdx, rax
    rdx = v7884;

    // 0x141512d71: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2899;

    // 0x141512da3: sub rdx, rax
    rdx = v7948;

    // 0x141512dad: sub rcx, rax
    rcx = v7962;

    // 0x141512db0: sub rcx, rdx
    rcx = v7970;

    // 0x141512dc0: add rdx, rax
    rdx = v7944;

    // 0x141512dcd: add rax, rdx
    rax = v8004;

    // 0x141512dd4: add rax, rsi
    rax = v8006;

    // 0x141512dde: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3687;

    // 0x141512de5: mov rax, qword ptr [rbp - 0x68]
    rax = v4497;

    // 0x141512de9: sub rax, rsi
    rax = t169;

    // 0x141512df6: add rcx, rax
    rcx = t170;

    // 0x141512e0f: mov rax, qword ptr [rbp - 0x80]
    rax = v2845;

    // 0x141512e13: imul r9, rax
    r9 = t171;

    // 0x141512e21: imul rax, r8
    rax = t172;

    // 0x141512e25: mov rdx, rdi
    rdx = v7915;

    // 0x141512e28: add rax, rdi
    rax = t173;

    // 0x141512e2b: mov rdi, rsi
    rdi = v8037;

    // 0x141512e2e: sub rdx, rsi
    rdx = t174;

    // 0x141512e31: sub rdx, rcx
    rdx = v8099;

    // 0x141512e3e: add rsi, rdx
    rsi = t175;

    // 0x141512e41: mov rdx, rdi
    rdx = v8097;

    // 0x141512e44: add rdx, r10
    rdx = t176;

    // 0x141512e47: add rdx, rcx
    rdx = v8127;

    // 0x141512e54: add rcx, rdx
    rcx = t177;

    // 0x141512e5b: add rcx, rsi
    rcx = v8145;

    // 0x141512e6f: add rcx, r9
    rcx = t178;

    // 0x141512e72: imul rcx, qword ptr [rbp - 0x58]
    rcx = t179;

    // 0x141512e77: sub r9, rcx
    r9 = t180;

    // 0x141512e84: add rdx, r9
    rdx = t181;

    // 0x141512e8b: sub r9, rdx
    r9 = v8190;

    // 0x141512e98: add rsi, r9
    rsi = t182;

    // 0x141512e9f: sub r9, rsi
    r9 = v8212;

    // 0x141512ea2: lea rdi, [r9 + r8]
    rdi = t183;

    // 0x141512ea6: mov r10, r8
    r10 = v8081;

    // 0x141512eae: sub r9, rdi
    r9 = v8234;

    // 0x141512ebb: add r8, r9
    r8 = t184;

    // 0x141512ec2: sub r9, r8
    r9 = v8250;

    // 0x141512ec5: add r9, r10
    r9 = t185;

    // 0x141512ecc: add rax, rcx
    rax = t186;

    // 0x141512ecf: add rax, rdx
    rax = v8292;

    // 0x141512ed2: add rax, rsi
    rax = v8300;

    // 0x141512ed5: add rax, rdi
    rax = v8308;

    // 0x141512ed8: add rax, r8
    rax = v8316;

    // 0x141512edb: add rax, r9
    rax = v8324;

    // 0x141512ede: add rax, qword ptr [rbp - 0x20]
    rax = t187;

    // 0x141512eec: add rcx, rax
    rcx = t188;

    // 0x141512eef: mov r12, r13
    r12 = v7307;

    // 0x141512ef9: pop rbp
    rbp = v2057;

    // 0x140472036: mov rsp, r12
    rsp = v8358;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6118;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6308;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v6786;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7299;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7336;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v7499;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8392;

    // 0x14014ff7b: mov rax, rcx
    rax = v8386;

    // 0x14014ff88: mov r10, rsi
    r10 = v8520;

    // 0x14014ff8b: imul r10, r8
    r10 = t189;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8528;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t190;

    // 0x14014ff96: mov rcx, r10
    rcx = v8528;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t191;

    // 0x14014ff9d: shr rbx, cl
    rbx = t192;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8442;

    // 0x14014ffa3: xor rbx, r10
    rbx = t193;

    // 0x14014ffa6: imul rbx, r8
    rbx = t194;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t195;

    // 0x14014ffad: shl rax, 0x30
    rax = t196;

    // 0x14014ffb1: or rax, r9
    rax = t197;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t198;

    // 0x14014ffc9: neg rcx
    rcx = t199;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t200;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t201;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t202;

    // 0x14014fff8: imul rdx, rbx
    rdx = t203;

    // 0x140150003: sub r9, rdx
    r9 = t204;

    // 0x140150006: mov rdx, rax
    rdx = v8584;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee77 = t212;
    *(uint8_t*)0x7fff001fee76 = t213;
    *(uint8_t*)0x7fff001fee75 = t214;
    *(uint8_t*)0x7fff001fee74 = t215;
    *(uint8_t*)0x7fff001fee73 = t216;
    *(uint8_t*)0x7fff001fee72 = t217;
    *(uint8_t*)0x7fff001fee71 = t218;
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
    *(uint8_t*)0x7fff001fee97 = t219;
    *(uint8_t*)0x7fff001fee96 = t220;
    *(uint8_t*)0x7fff001fee95 = t221;
    *(uint8_t*)0x7fff001fee94 = t222;
    *(uint8_t*)0x7fff001fee93 = t223;
    *(uint8_t*)0x7fff001fee92 = t224;
    *(uint8_t*)0x7fff001fee91 = t225;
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
    *(uint8_t*)0x7fff001feecf = t226;
    *(uint8_t*)0x7fff001feece = t227;
    *(uint8_t*)0x7fff001feecd = t228;
    *(uint8_t*)0x7fff001feecc = t229;
    *(uint8_t*)0x7fff001feecb = t230;
    *(uint8_t*)0x7fff001feeca = t231;
    *(uint8_t*)0x7fff001feec9 = t232;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001fef2f = t240;
    *(uint8_t*)0x7fff001fef2e = t241;
    *(uint8_t*)0x7fff001fef2d = t242;
    *(uint8_t*)0x7fff001fef2c = t243;
    *(uint8_t*)0x7fff001fef2b = t244;
    *(uint8_t*)0x7fff001fef2a = t245;
    *(uint8_t*)0x7fff001fef29 = t246;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t247;
    *(uint8_t*)0x7fff001fef3e = t248;
    *(uint8_t*)0x7fff001fef3d = t249;
    *(uint8_t*)0x7fff001fef3c = t250;
    *(uint8_t*)0x7fff001fef3b = t251;
    *(uint8_t*)0x7fff001fef3a = t252;
    *(uint8_t*)0x7fff001fef39 = t253;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t254;
    *(uint8_t*)0x7fff001fef46 = t255;
    *(uint8_t*)0x7fff001fef45 = t256;
    *(uint8_t*)0x7fff001fef44 = t257;
    *(uint8_t*)0x7fff001fef43 = t258;
    *(uint8_t*)0x7fff001fef42 = t259;
    *(uint8_t*)0x7fff001fef41 = t260;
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
    *(uint8_t*)0x7fff001fef67 = t261;
    *(uint8_t*)0x7fff001fef66 = t262;
    *(uint8_t*)0x7fff001fef65 = t263;
    *(uint8_t*)0x7fff001fef64 = t264;
    *(uint8_t*)0x7fff001fef63 = t265;
    *(uint8_t*)0x7fff001fef62 = t266;
    *(uint8_t*)0x7fff001fef61 = t267;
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
    *(uint8_t*)0x7fff001fef97 = t268;
    *(uint8_t*)0x7fff001fef96 = t269;
    *(uint8_t*)0x7fff001fef95 = t270;
    *(uint8_t*)0x7fff001fef94 = t271;
    *(uint8_t*)0x7fff001fef93 = t272;
    *(uint8_t*)0x7fff001fef92 = t273;
    *(uint8_t*)0x7fff001fef91 = t274;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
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

    // 0x140454930: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416d47d1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416d47df: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1416d47f1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1416d4806: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x141511d45: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141511d58: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t289;
    *(uint8_t*)0x7fff001fed26 = t290;
    *(uint8_t*)0x7fff001fed25 = t291;
    *(uint8_t*)0x7fff001fed24 = t292;
    *(uint8_t*)0x7fff001fed23 = t293;
    *(uint8_t*)0x7fff001fed22 = t294;
    *(uint8_t*)0x7fff001fed21 = t295;
    *(uint64_t*)0x7fff001fed20 = v2818;

    // 0x141511d7c: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t296;

    // 0x141511dab: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xce194a069539cf82;

    // 0x141511dda: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t297;
    *(uint8_t*)0x7fff001fee0e = t298;
    *(uint8_t*)0x7fff001fee0d = t299;
    *(uint8_t*)0x7fff001fee0c = t300;
    *(uint8_t*)0x7fff001fee0b = t301;
    *(uint8_t*)0x7fff001fee0a = t302;
    *(uint8_t*)0x7fff001fee09 = t303;
    *(uint64_t*)0x7fff001fee08 = v2947;

    // 0x141511e1b: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v3001;

    // 0x141511e3e: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t304;
    *(uint8_t*)0x7fff001fee06 = t305;
    *(uint8_t*)0x7fff001fee05 = t306;
    *(uint8_t*)0x7fff001fee04 = t307;
    *(uint8_t*)0x7fff001fee03 = t308;
    *(uint8_t*)0x7fff001fee02 = t309;
    *(uint8_t*)0x7fff001fee01 = t310;
    *(uint64_t*)0x7fff001fee00 = v3084;

    // 0x141511e69: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v2899;

    // 0x141511e79: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2897;

    // 0x141511e84: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t311;
    *(uint8_t*)0x7fff001fee1e = t312;
    *(uint8_t*)0x7fff001fee1d = t313;
    *(uint8_t*)0x7fff001fee1c = t314;
    *(uint8_t*)0x7fff001fee1b = t315;
    *(uint8_t*)0x7fff001fee1a = t316;
    *(uint8_t*)0x7fff001fee19 = t317;
    *(uint64_t*)0x7fff001fee18 = v3194;

    // 0x141511eb9: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x9;
    *(uint8_t*)0x7fff001fedee = 0xd9;
    *(uint8_t*)0x7fff001feded = 0x2b;
    *(uint8_t*)0x7fff001fedec = 0x6b;
    *(uint8_t*)0x7fff001fedeb = 0xf0;
    *(uint8_t*)0x7fff001fedea = 0xf1;
    *(uint8_t*)0x7fff001fede9 = 0x98;
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x141511ed0: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3308;

    // 0x141511edf: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x141511f10: mov ecx, edx
    *(bytes<0>*)<sym> = t318;

    // 0x141511f3e: mov ecx, edx
    *(bytes<0>*)<sym> = t319;

    // 0x141511f6a: mov ecx, edx
    *(bytes<0>*)<sym> = t320;

    // 0x141511f8a: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t321;
    *(uint8_t*)0x7fff001fedae = t322;
    *(uint8_t*)0x7fff001fedad = t323;
    *(uint8_t*)0x7fff001fedac = t324;
    *(uint8_t*)0x7fff001fedab = t325;
    *(uint8_t*)0x7fff001fedaa = t326;
    *(uint8_t*)0x7fff001feda9 = t327;
    *(uint64_t*)0x7fff001feda8 = v3417;

    // 0x141511faa: mov ecx, edx
    *(bytes<0>*)<sym> = t328;

    // 0x141511fdd: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t329;
    *(uint8_t*)0x7fff001fedb6 = t330;
    *(uint8_t*)0x7fff001fedb5 = t331;
    *(uint8_t*)0x7fff001fedb4 = t332;
    *(uint8_t*)0x7fff001fedb3 = t333;
    *(uint8_t*)0x7fff001fedb2 = t334;
    *(uint8_t*)0x7fff001fedb1 = t335;
    *(uint64_t*)0x7fff001fedb0 = v2845;

    // 0x141511fe8: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t336;
    *(uint8_t*)0x7fff001fedfe = t337;
    *(uint8_t*)0x7fff001fedfd = t338;
    *(uint8_t*)0x7fff001fedfc = t339;
    *(uint8_t*)0x7fff001fedfb = t340;
    *(uint8_t*)0x7fff001fedfa = t341;
    *(uint8_t*)0x7fff001fedf9 = t342;
    *(uint64_t*)0x7fff001fedf8 = v3645;

    // 0x141512003: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t343;
    *(uint8_t*)0x7fff001fee16 = t344;
    *(uint8_t*)0x7fff001fee15 = t345;
    *(uint8_t*)0x7fff001fee14 = t346;
    *(uint8_t*)0x7fff001fee13 = t347;
    *(uint8_t*)0x7fff001fee12 = t348;
    *(uint8_t*)0x7fff001fee11 = t349;
    *(uint64_t*)0x7fff001fee10 = v3672;

    // 0x14151200a: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t350;
    *(uint8_t*)0x7fff001fed2e = t351;
    *(uint8_t*)0x7fff001fed2d = t352;
    *(uint8_t*)0x7fff001fed2c = t353;
    *(uint8_t*)0x7fff001fed2b = t354;
    *(uint8_t*)0x7fff001fed2a = t355;
    *(uint8_t*)0x7fff001fed29 = t356;
    *(uint64_t*)0x7fff001fed28 = v3687;

    // 0x14151204e: mov ecx, r10d
    *(bytes<0>*)<sym> = t357;

    // 0x14151206a: cmp r13, rax
    *(bytes<0>*)<sym> = t358;

    // 0x1415120b2: and esi, r11d
    *(bytes<0>*)<sym> = t359;

    // 0x1415120b8: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t360;
    *(uint8_t*)0x7fff001fedde = t361;
    *(uint8_t*)0x7fff001feddd = t362;
    *(uint8_t*)0x7fff001feddc = t363;
    *(uint8_t*)0x7fff001feddb = t364;
    *(uint8_t*)0x7fff001fedda = t365;
    *(uint8_t*)0x7fff001fedd9 = t366;
    *(uint64_t*)0x7fff001fedd8 = v3889;

    // 0x141512147: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t367;
    *(uint8_t*)0x7fff001fed7e = t368;
    *(uint8_t*)0x7fff001fed7d = t369;
    *(uint8_t*)0x7fff001fed7c = t370;
    *(uint8_t*)0x7fff001fed7b = t371;
    *(uint8_t*)0x7fff001fed7a = t372;
    *(uint8_t*)0x7fff001fed79 = t373;
    *(uint64_t*)0x7fff001fed78 = v4062;

    // 0x14151216f: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t374;
    *(uint8_t*)0x7fff001fee16 = t375;
    *(uint8_t*)0x7fff001fee15 = t376;
    *(uint8_t*)0x7fff001fee14 = t377;
    *(uint8_t*)0x7fff001fee13 = t378;
    *(uint8_t*)0x7fff001fee12 = t379;
    *(uint8_t*)0x7fff001fee11 = t380;
    *(uint64_t*)0x7fff001fee10 = v4090;

    // 0x141512176: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4121;

    // 0x141512188: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x4a;
    *(uint8_t*)0x7fff001fed9e = 0x53;
    *(uint8_t*)0x7fff001fed9d = 0xac;
    *(uint8_t*)0x7fff001fed9c = 0xbf;
    *(uint8_t*)0x7fff001fed9b = 0x88;
    *(uint8_t*)0x7fff001fed9a = 0xf4;
    *(uint8_t*)0x7fff001fed99 = 0x49;
    *(uint64_t*)0x7fff001fed98 = v4147;

    // 0x141512193: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t381;
    *(uint8_t*)0x7fff001fed76 = t382;
    *(uint8_t*)0x7fff001fed75 = t383;
    *(uint8_t*)0x7fff001fed74 = t384;
    *(uint8_t*)0x7fff001fed73 = t385;
    *(uint8_t*)0x7fff001fed72 = t386;
    *(uint8_t*)0x7fff001fed71 = t387;
    *(uint64_t*)0x7fff001fed70 = v4160;

    // 0x14151219e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t388;
    *(uint8_t*)0x7fff001fed6e = t389;
    *(uint8_t*)0x7fff001fed6d = t390;
    *(uint8_t*)0x7fff001fed6c = t391;
    *(uint8_t*)0x7fff001fed6b = t392;
    *(uint8_t*)0x7fff001fed6a = t393;
    *(uint8_t*)0x7fff001fed69 = t394;
    *(uint64_t*)0x7fff001fed68 = v4173;

    // 0x1415121a9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v4186;

    // 0x1415121b7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t395;
    *(uint8_t*)0x7fff001fedd6 = t396;
    *(uint8_t*)0x7fff001fedd5 = t397;
    *(uint8_t*)0x7fff001fedd4 = t398;
    *(uint8_t*)0x7fff001fedd3 = t399;
    *(uint8_t*)0x7fff001fedd2 = t400;
    *(uint8_t*)0x7fff001fedd1 = t401;
    *(uint64_t*)0x7fff001fedd0 = v4199;

    // 0x1415121c2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t402;
    *(uint8_t*)0x7fff001fed56 = t403;
    *(uint8_t*)0x7fff001fed55 = t404;
    *(uint8_t*)0x7fff001fed54 = t405;
    *(uint8_t*)0x7fff001fed53 = t406;
    *(uint8_t*)0x7fff001fed52 = t407;
    *(uint8_t*)0x7fff001fed51 = t408;
    *(uint64_t*)0x7fff001fed50 = v4212;

    // 0x1415121d0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4225;

    // 0x1415121de: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t409;
    *(uint8_t*)0x7fff001fed36 = t410;
    *(uint8_t*)0x7fff001fed35 = t411;
    *(uint8_t*)0x7fff001fed34 = t412;
    *(uint8_t*)0x7fff001fed33 = t413;
    *(uint8_t*)0x7fff001fed32 = t414;
    *(uint8_t*)0x7fff001fed31 = t415;
    *(uint64_t*)0x7fff001fed30 = v4238;

    // 0x1415121ec: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x49;
    *(uint8_t*)0x7fff001fede6 = 0x2c;
    *(uint8_t*)0x7fff001fede5 = 0xa1;
    *(uint8_t*)0x7fff001fede4 = 0x3d;
    *(uint8_t*)0x7fff001fede3 = 0x24;
    *(uint8_t*)0x7fff001fede2 = 0x6b;
    *(uint8_t*)0x7fff001fede1 = 0x22;
    *(uint64_t*)0x7fff001fede0 = v4251;

    // 0x141512202: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4268;

    // 0x14151221b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4285;

    // 0x141512231: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4302;

    // 0x141512272: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4363;

    // 0x14151228f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe21a90275f81d23b;

    // 0x1415122c7: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4468;

    // 0x1415122d5: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xdf;
    *(uint8_t*)0x7fff001fedce = 0xcb;
    *(uint8_t*)0x7fff001fedcd = 0x47;
    *(uint8_t*)0x7fff001fedcc = 0xbf;
    *(uint8_t*)0x7fff001fedcb = 0x51;
    *(uint8_t*)0x7fff001fedca = 0x15;
    *(uint8_t*)0x7fff001fedc9 = 0x4e;
    *(uint64_t*)0x7fff001fedc8 = v4497;

    // 0x1415123b1: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x40;
    *(uint8_t*)0x7fff001fed66 = 0x89;
    *(uint8_t*)0x7fff001fed65 = 0x72;
    *(uint8_t*)0x7fff001fed64 = 0xdb;
    *(uint8_t*)0x7fff001fed63 = 0xd3;
    *(uint8_t*)0x7fff001fed62 = 0xfb;
    *(uint8_t*)0x7fff001fed61 = 0x78;
    *(uint64_t*)0x7fff001fed60 = v3823;

    // 0x1415123cc: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x28;

    // 0x1415123f4: cmp r9, rax
    *(bytes<0>*)<sym> = 0x19f500e23afa0879;

    // 0x141512429: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4894;

    // 0x141512437: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x5d;
    *(uint8_t*)0x7fff001fed4d = 0x2b;
    *(uint8_t*)0x7fff001fed4c = 0x8f;
    *(uint8_t*)0x7fff001fed4b = 0x11;
    *(uint8_t*)0x7fff001fed4a = 0x48;
    *(uint8_t*)0x7fff001fed49 = 0x3a;
    *(uint64_t*)0x7fff001fed48 = v4923;

    // 0x141512446: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4134;

    // 0x141512450: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4732;

    // 0x14151247c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7bdeeb6299305d20;

    // 0x141512487: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5018;

    // 0x1415125b3: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5364;

    // 0x1415125ea: mov ecx, esi
    *(bytes<0>*)<sym> = t416;

    // 0x14151261a: mov ecx, esi
    *(bytes<0>*)<sym> = t417;

    // 0x14151265a: mov ecx, esi
    *(bytes<0>*)<sym> = t418;

    // 0x14151269d: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0xe6;

    // 0x1415126a7: mov ecx, esi
    *(bytes<0>*)<sym> = t419;

    // 0x14151270a: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xd6;
    *(uint8_t*)0x7fff001fedd6 = 0x2a;
    *(uint8_t*)0x7fff001fedd5 = 0xea;
    *(uint8_t*)0x7fff001fedd4 = 0x62;
    *(uint8_t*)0x7fff001fedd3 = 0xdc;
    *(uint8_t*)0x7fff001fedd2 = 0x3f;
    *(uint8_t*)0x7fff001fedd1 = 0x33;
    *(uint64_t*)0x7fff001fedd0 = v5768;

    // 0x14151276e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t420;
    *(uint8_t*)0x7fff001fee16 = t421;
    *(uint8_t*)0x7fff001fee15 = t422;
    *(uint8_t*)0x7fff001fee14 = t423;
    *(uint8_t*)0x7fff001fee13 = t424;
    *(uint8_t*)0x7fff001fee12 = t425;
    *(uint8_t*)0x7fff001fee11 = t426;
    *(uint64_t*)0x7fff001fee10 = v5898;

    // 0x1415127f5: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5750;

    // 0x141512837: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t427;
    *(uint8_t*)0x7fff001fedfe = t428;
    *(uint8_t*)0x7fff001fedfd = t429;
    *(uint8_t*)0x7fff001fedfc = t430;
    *(uint8_t*)0x7fff001fedfb = t431;
    *(uint8_t*)0x7fff001fedfa = t432;
    *(uint8_t*)0x7fff001fedf9 = t433;
    *(uint64_t*)0x7fff001fedf8 = v6153;

    // 0x1415128de: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415128e8: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141512917: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141512921: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141512933: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xffa00000;

    // 0x14151293e: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = t434;
    *(uint8_t*)0x7fff001fee46 = t435;
    *(uint8_t*)0x7fff001fee45 = t436;
    *(uint8_t*)0x7fff001fee44 = t437;
    *(uint8_t*)0x7fff001fee43 = t438;
    *(uint8_t*)0x7fff001fee42 = t439;
    *(uint8_t*)0x7fff001fee41 = t440;
    *(uint64_t*)0x7fff001fee40 = v6585;

    // 0x141512941: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t441;
    *(uint8_t*)0x7fff001fee4e = t442;
    *(uint8_t*)0x7fff001fee4d = t443;
    *(uint8_t*)0x7fff001fee4c = t444;
    *(uint8_t*)0x7fff001fee4b = t445;
    *(uint8_t*)0x7fff001fee4a = t446;
    *(uint8_t*)0x7fff001fee49 = t447;
    *(uint64_t*)0x7fff001fee48 = v6118;

    // 0x141512945: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t448;
    *(uint8_t*)0x7fff001fee76 = t449;
    *(uint8_t*)0x7fff001fee75 = t450;
    *(uint8_t*)0x7fff001fee74 = t451;
    *(uint8_t*)0x7fff001fee73 = t452;
    *(uint8_t*)0x7fff001fee72 = t453;
    *(uint8_t*)0x7fff001fee71 = t454;
    *(uint64_t*)0x7fff001fee70 = v6308;

    // 0x141512954: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0xa00000;

    // 0x1415129a0: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t455;
    *(uint8_t*)0x7fff001fedf6 = t456;
    *(uint8_t*)0x7fff001fedf5 = t457;
    *(uint8_t*)0x7fff001fedf4 = t458;
    *(uint8_t*)0x7fff001fedf3 = t459;
    *(uint8_t*)0x7fff001fedf2 = t460;
    *(uint8_t*)0x7fff001fedf1 = t461;
    *(uint64_t*)0x7fff001fedf0 = v6754;

    // 0x1415129b5: mov qword ptr [rdx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t462;
    *(uint8_t*)0x7fff001fef2e = t463;
    *(uint8_t*)0x7fff001fef2d = t464;
    *(uint8_t*)0x7fff001fef2c = t465;
    *(uint8_t*)0x7fff001fef2b = t466;
    *(uint8_t*)0x7fff001fef2a = t467;
    *(uint8_t*)0x7fff001fef29 = t468;
    *(uint64_t*)0x7fff001fef28 = v6786;

    // 0x141512b91: mov qword ptr [r13 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7299;

    // 0x141512bb1: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t469;
    *(uint8_t*)0x7fff001fef46 = t470;
    *(uint8_t*)0x7fff001fef45 = t471;
    *(uint8_t*)0x7fff001fef44 = t472;
    *(uint8_t*)0x7fff001fef43 = t473;
    *(uint8_t*)0x7fff001fef42 = t474;
    *(uint8_t*)0x7fff001fef41 = t475;
    *(uint64_t*)0x7fff001fef40 = v7336;

    // 0x141512c27: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t476;
    *(uint8_t*)0x7fff001fefb6 = t477;
    *(uint8_t*)0x7fff001fefb5 = t478;
    *(uint8_t*)0x7fff001fefb4 = t479;
    *(uint8_t*)0x7fff001fefb3 = t480;
    *(uint8_t*)0x7fff001fefb2 = t481;
    *(uint8_t*)0x7fff001fefb1 = t482;
    *(uint64_t*)0x7fff001fefb0 = v7499;

    // 0x141512c65: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x6b227a;

    // 0x141512c7d: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x509e92;

    // 0x141512d6a: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t483;
    *(uint8_t*)0x7fff001fefde = t484;
    *(uint8_t*)0x7fff001fefdd = t485;
    *(uint8_t*)0x7fff001fefdc = t486;
    *(uint8_t*)0x7fff001fefdb = t487;
    *(uint8_t*)0x7fff001fefda = t488;
    *(uint8_t*)0x7fff001fefd9 = t489;
    *(uint64_t*)0x7fff001fefd8 = v7896;

    // 0x141512dd7: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8018;

    // 0x141512e5e: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t490;
    *(uint8_t*)0x7fff001fefee = t491;
    *(uint8_t*)0x7fff001fefed = t492;
    *(uint8_t*)0x7fff001fefec = t493;
    *(uint8_t*)0x7fff001fefeb = t494;
    *(uint8_t*)0x7fff001fefea = t495;
    *(uint8_t*)0x7fff001fefe9 = t496;
    *(uint64_t*)0x7fff001fefe8 = v8157;

    // 0x140472039: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x14047203e;

    // 0x140472046: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x14047204a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t497;
    *(uint8_t*)0x7fff001feff6 = t498;
    *(uint8_t*)0x7fff001feff5 = t499;
    *(uint8_t*)0x7fff001feff4 = t500;
    *(uint8_t*)0x7fff001feff3 = t501;
    *(uint8_t*)0x7fff001feff2 = t502;
    *(uint8_t*)0x7fff001feff1 = t503;
    *(uint64_t*)0x7fff001feff0 = v8398;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t504;
    *(uint8_t*)0x7fff001fefee = t505;
    *(uint8_t*)0x7fff001fefed = t506;
    *(uint8_t*)0x7fff001fefec = t507;
    *(uint8_t*)0x7fff001fefeb = t508;
    *(uint8_t*)0x7fff001fefea = t509;
    *(uint8_t*)0x7fff001fefe9 = t510;
    *(uint64_t*)0x7fff001fefe8 = v8406;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t511;
    *(uint8_t*)0x7fff001fefe6 = t512;
    *(uint8_t*)0x7fff001fefe5 = t513;
    *(uint8_t*)0x7fff001fefe4 = t514;
    *(uint8_t*)0x7fff001fefe3 = t515;
    *(uint8_t*)0x7fff001fefe2 = t516;
    *(uint8_t*)0x7fff001fefe1 = t517;
    *(uint64_t*)0x7fff001fefe0 = v8438;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t518;
    *(uint8_t*)0x7fff001fefde = t519;
    *(uint8_t*)0x7fff001fefdd = t520;
    *(uint8_t*)0x7fff001fefdc = t521;
    *(uint8_t*)0x7fff001fefdb = t522;
    *(uint8_t*)0x7fff001fefda = t523;
    *(uint8_t*)0x7fff001fefd9 = t524;
    *(uint64_t*)0x7fff001fefd8 = v8436;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;
```
