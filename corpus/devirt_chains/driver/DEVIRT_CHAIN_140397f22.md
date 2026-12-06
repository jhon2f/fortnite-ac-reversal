# Devirtualized pseudocode — chain driver_140397f22

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140397f22` |
| seed | `0xa3b2debecbe51e6e` |
| insns_emulated | `3408` |
| expected_insns | `1003` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x60000000164e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 939 |
| raw mem_writes | 5909 |
| stmts after lifting | 2244 |
| constant-only writes before fold | 1124 |
| constant-only writes after fold  | 1124 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 586 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x600000001650
```

## CSE common sub-expressions

```
    t1 = (v2987 * v2891)
    t2 = (v2995 ^ v2993)
    t3 = (v2999 * v2993)
    t4 = (v3010 >> 0x3c)
    t5 = (v3019 >> 0x20)
    t6 = (v3021 >> (zext<64>(extract<7:0>(v3012)) & 0x3f))
    t7 = (v3028 ^ v3006)
    t8 = (v3054 * v2993)
    t9 = (v3069 ^ v3067)
   t10 = (v3073 * v3067)
   t11 = (v3084 >> 0x3c)
   t12 = (v3093 >> 0x20)
   t13 = (v3095 >> (zext<64>(extract<7:0>(v3086)) & 0x3f))
   t14 = (v3102 ^ v3080)
   t15 = (v3109 * v3067)
   t16 = (v3116 ^ v3065)
   t17 = (v3127 ^ v3120)
   t18 = (v2997 ^ v3136)
   t19 = (v3149 * v3136)
   t20 = (v3160 >> 0x3c)
   t21 = (v3169 >> 0x20)
   t22 = (v3171 >> (zext<64>(extract<7:0>(v3162)) & 0x3f))
   t23 = (v3178 ^ v3156)
   t24 = (v3185 * v3136)
   t25 = (v3192 ^ v3065)
   t26 = (v3216 ^ v3214)
   t27 = (v3218 * v3214)
   t28 = (v3229 >> 0x3c)
   t29 = (v3238 >> 0x20)
   t30 = (v3240 >> (zext<64>(extract<7:0>(v3231)) & 0x3f))
   t31 = (v3254 ^ v3196)
   t32 = (v3247 ^ v3225)
   t33 = (v3263 * v3214)
   t34 = (v3270 ^ v3065)
   t35 = (v3290 ^ v3283)
   t36 = concat(0x0, ((v3304 == 1) ? 0x1 : 0x0))
   t37 = (v3323 ^ v3321)
   t38 = (v3327 * v3321)
   t39 = (v3338 >> 0x3c)
   t40 = (v3347 >> 0x20)
   t41 = (v3349 >> (zext<64>(extract<7:0>(v3340)) & 0x3f))
   t42 = (v3356 ^ v3334)
   t43 = (v3383 ^ v3370)
   t44 = (v3385 * v3370)
   t45 = (v3396 >> 0x3c)
   t46 = (v3405 >> 0x20)
   t47 = (v3407 >> (zext<64>(extract<7:0>(v3398)) & 0x3f))
   t48 = (v3363 * v3321)
   t49 = (v3414 ^ v3392)
   t50 = (v3425 * v3370)
   t51 = (v3421 ^ v3432)
   t52 = (v3445 ^ v3443)
   t53 = (v3458 * v3443)
   t54 = (v3469 >> 0x3c)
   t55 = (v3478 >> 0x20)
   t56 = (v3480 >> (zext<64>(extract<7:0>(v3471)) & 0x3f))
   t57 = (v3494 ^ v3436)
   t58 = (v3487 ^ v3465)
   t59 = (v3503 * v3443)
   t60 = (v3510 ^ v3432)
   t61 = (v3532 ^ v3514)
   t62 = (v3534 | v3496)
   t63 = concat(extract<63:8>(v3552), ((v3557 == 1) ? 0x1 : 0x0))
   t64 = (v3563 ^ v3561)
   t65 = (v3565 * v3561)
   t66 = (v3576 >> 0x3c)
   t67 = (v3585 >> 0x20)
   t68 = (v3587 >> (zext<64>(extract<7:0>(v3578)) & 0x3f))
   t69 = (v3594 ^ v3572)
   t70 = (v3601 * v3561)
   t71 = concat(extract<63:8>(v3552), 0x0)
   t72 = (v3608 ^ v3432)
   t73 = concat(0x0, ((v3636 == 1) ? 0x1 : 0x0))
   t74 = (v3256 | v3129)
   t75 = (v3299 | v3662)
   t76 = concat(0x0, ((v3758 == 0) ? 0x1 : 0x0))
   t77 = concat(0x0, (0x1 | ((v3758 == 0) ? 0x1 : 0x0)))
   t78 = zext<?>(v3770)
   t79 = zext<?>(v3775)
   t80 = (v3801 * v3783)
   t81 = (v3807 + v3803)
   t82 = (v3809 * v2403)
   t83 = (v4124 >> 0x24)
   t84 = (v4177 & v4168)
   t85 = (v4408 & v4406)
   t86 = (v4453 >> 0x1c)
   t87 = (v4455 & v4406)
   t88 = (v4404 >> 0x38)
   t89 = (v5307 ^ v5305)
   t90 = (v5311 * v5305)
   t91 = (v5322 >> 0x3c)
   t92 = (v5331 >> 0x20)
   t93 = (v5333 >> (zext<64>(extract<7:0>(v5324)) & 0x3f))
   t94 = (v5340 ^ v5318)
   t95 = (v5356 ^ v5354)
   t96 = (v5358 * v5354)
   t97 = (v5369 >> 0x3c)
   t98 = (v5378 >> 0x20)
   t99 = (v5380 >> (zext<64>(extract<7:0>(v5371)) & 0x3f))
  t100 = (v5347 * v5305)
  t101 = (v5387 ^ v5365)
  t102 = (v5398 * v5354)
  t103 = (v5405 ^ v5394)
  t104 = (v5418 ^ v5416)
  t105 = (v5422 * v5416)
  t106 = (v5433 >> 0x3c)
  t107 = (v5442 >> 0x20)
  t108 = (v5444 >> (zext<64>(extract<7:0>(v5435)) & 0x3f))
  t109 = (v5458 ^ v5409)
  t110 = (v5451 ^ v5429)
  t111 = (v5467 * v5416)
  t112 = (v5474 ^ v5394)
  t113 = (v5485 ^ v5478)
  t114 = (v5487 | v5460)
  t115 = concat(0x0, ((v5547 == 1) ? 0x1 : 0x0))
  t116 = (v5630 ^ v5628)
  t117 = (v5645 * v5628)
  t118 = (v5656 >> 0x3c)
  t119 = (v5665 >> 0x20)
  t120 = (v5667 >> (zext<64>(extract<7:0>(v5658)) & 0x3f))
  t121 = concat(0x0, (((v5547 == 1) ? 0x1 : 0x0) & 0x1))
  t122 = (v5674 ^ v5652)
  t123 = (v5703 * v5628)
  t124 = (v5710 ^ v5394)
  t125 = concat(0x0, ((v5729 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5736)
  t127 = zext<?>(v5739)
  t128 = (v5632 ^ v5749)
  t129 = (v5751 * v5749)
  t130 = (v5762 >> 0x3c)
  t131 = (v5771 >> 0x20)
  t132 = (v5773 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
  t133 = (v5780 ^ v5758)
  t134 = (v5787 * v5749)
  t135 = (v5794 ^ v5394)
  t136 = (v5824 - v5816)
  t137 = (v5834 + v5826)
  t138 = (v5836 * v5747)
  t139 = (v5844 + v5816)
  t140 = (v5871 - v5850)
  t141 = concat(0x0, ((v5904 == 1) ? 0x1 : 0x0))
  t142 = (v5928 ^ v5926)
  t143 = (v5930 * v5926)
  t144 = (v5941 >> 0x3c)
  t145 = (v5950 >> 0x20)
  t146 = (v5952 >> (zext<64>(extract<7:0>(v5943)) & 0x3f))
  t147 = (v5959 ^ v5937)
  t148 = (v5966 * v5926)
  t149 = (v5973 ^ v3065)
  t150 = (v5995 - v5850)
  t151 = (v6013 + v6005)
  t152 = (v6025 ^ v6023)
  t153 = (v6027 * v6023)
  t154 = (v6038 >> 0x3c)
  t155 = (v6047 >> 0x20)
  t156 = (v6049 >> (zext<64>(extract<7:0>(v6040)) & 0x3f))
  t157 = (v6056 ^ v6034)
  t158 = (v6063 * v6023)
  t159 = (v6070 ^ v3432)
  t160 = (v6117 - v5850)
  t161 = (v6143 - v6109)
  t162 = (v6165 + v6157)
  t163 = (v6109 + v5549)
  t164 = (v6214 - v6212)
  t165 = (v6246 * v6216)
  t166 = -(v6212)
  t167 = (v6287 - v6253)
  t168 = (v6216 - v6253)
  t169 = (v6253 + v6212)
  t170 = (v5575 - v6389)
  t171 = (v6396 + v6404)
  t172 = (v6414 * v6406)
  t173 = (v5577 - v6421)
  t174 = (v6425 - v6389)
  t175 = (v6433 + v6404)
  t176 = (v6453 - v6421)
  t177 = (v6421 + v6389)
  t178 = (v6485 + v6477)
  t179 = (v6518 * v3783)
  t180 = (v6524 + v6520)
  t181 = (v6526 * v4559)
  t182 = zext<?>(v6542)
  t183 = zext<?>(v6550)
  t184 = zext<?>(v6565)
  t185 = zext<?>(v6568)
  t186 = zext<?>(v6576)
  t187 = (v6600 >> 0x19)
  t188 = zext<?>(v6611)
  t189 = zext<?>(v6614)
  t190 = zext<?>(v6622)
  t191 = zext<?>(v6625)
  t192 = concat(0x0, (((~(v6659) & ~(v6663)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v6677)
  t194 = zext<?>(v6693)
  t195 = zext<?>(v6702)
  t196 = (v6694 << 0x19)
  t197 = (v6731 >> 0x32)
  t198 = zext<?>(v6742)
  t199 = (0x2d0db + (v6820 + v6195))
  t200 = concat(0x0, (((~(v6814) & ~(v6818)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6889)
  t202 = zext<?>(v6898)
  t203 = concat(0x0, ((v6919 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v6923)
  t205 = zext<?>(v6931)
  t206 = zext<?>(v6939)
  t207 = zext<?>(v6948)
  t208 = zext<?>(v6965)
  t209 = (v6974 & v6717)
  t210 = (v6966 << 0x32)
  t211 = (v6976 | v6983)
  t212 = (v7033 - v6990)
  t213 = (v7043 + v6990)
  t214 = (v7167 - v7160)
  t215 = (v7169 + v7177)
  t216 = (v7250 - v5798)
  t217 = (v7260 + v7252)
  t218 = (v7288 * v7290)
  t219 = (v7302 * v7290)
  t220 = (v7284 - v7310)
  t221 = (v7333 + v7325)
  t222 = (v7357 + v7349)
  t223 = (v7148 - v7292)
  t224 = (v7140 + v7292)
  t225 = (v7124 - v7292)
  t226 = (v7449 * v7451)
  t227 = (v7457 + v7453)
  t228 = (v7459 * v4111)
  t229 = (v7482 * v2891)
  t230 = (v7484 * v7451)
  t231 = (v7488 + v2997)
  t232 = (v7524 - v6990)
  t233 = (v7534 + v6990)
  t234 = (v7567 - v7559)
  t235 = (v7577 * v7569)
  t236 = (v7593 - v7579)
  t237 = (v7601 + v7609)
  t238 = (v7569 - v7579)
  t239 = (v7643 + v7579)
  t240 = (v7667 + v7659)
  t241 = (v7698 - v7705)
  t242 = (v7717 - v7715)
  t243 = (v7733 + v7725)
  t244 = (v7705 + v7715)
  t245 = (v7759 + v7751)
  t246 = (v7792 + v6074)
  t247 = (v7853 + v7845)
  t248 = (v7867 + v7310)
  t249 = (v7907 + v7899)
  t250 = (v7909 + v6822)
  t251 = extract<63:56>(v2048)
  t252 = extract<55:48>(v2048)
  t253 = extract<47:40>(v2048)
  t254 = extract<39:32>(v2048)
  t255 = extract<31:24>(v2048)
  t256 = extract<23:16>(v2048)
  t257 = extract<15:8>(v2048)
  t258 = extract<63:56>(v2050)
  t259 = extract<55:48>(v2050)
  t260 = extract<47:40>(v2050)
  t261 = extract<39:32>(v2050)
  t262 = extract<31:24>(v2050)
  t263 = extract<23:16>(v2050)
  t264 = extract<15:8>(v2050)
  t265 = extract<63:56>(v2054)
  t266 = extract<55:48>(v2054)
  t267 = extract<47:40>(v2054)
  t268 = extract<39:32>(v2054)
  t269 = extract<31:24>(v2054)
  t270 = extract<23:16>(v2054)
  t271 = extract<15:8>(v2054)
  t272 = extract<63:56>(v2058)
  t273 = extract<55:48>(v2058)
  t274 = extract<47:40>(v2058)
  t275 = extract<39:32>(v2058)
  t276 = extract<31:24>(v2058)
  t277 = extract<23:16>(v2058)
  t278 = extract<15:8>(v2058)
  t279 = extract<63:56>(v2056)
  t280 = extract<55:48>(v2056)
  t281 = extract<47:40>(v2056)
  t282 = extract<39:32>(v2056)
  t283 = extract<31:24>(v2056)
  t284 = extract<23:16>(v2056)
  t285 = extract<15:8>(v2056)
  t286 = extract<63:56>(v2051)
  t287 = extract<55:48>(v2051)
  t288 = extract<47:40>(v2051)
  t289 = extract<39:32>(v2051)
  t290 = extract<31:24>(v2051)
  t291 = extract<23:16>(v2051)
  t292 = extract<15:8>(v2051)
  t293 = extract<63:56>(v2053)
  t294 = extract<55:48>(v2053)
  t295 = extract<47:40>(v2053)
  t296 = extract<39:32>(v2053)
  t297 = extract<31:24>(v2053)
  t298 = extract<23:16>(v2053)
  t299 = extract<15:8>(v2053)
  t300 = extract<63:56>(v2055)
  t301 = extract<55:48>(v2055)
  t302 = extract<47:40>(v2055)
  t303 = extract<39:32>(v2055)
  t304 = extract<31:24>(v2055)
  t305 = extract<23:16>(v2055)
  t306 = extract<15:8>(v2055)
  t307 = extract<63:56>(v2057)
  t308 = extract<55:48>(v2057)
  t309 = extract<47:40>(v2057)
  t310 = extract<39:32>(v2057)
  t311 = extract<31:24>(v2057)
  t312 = extract<23:16>(v2057)
  t313 = extract<15:8>(v2057)
  t314 = extract<63:56>(v2403)
  t315 = extract<55:48>(v2403)
  t316 = extract<47:40>(v2403)
  t317 = extract<39:32>(v2403)
  t318 = extract<31:24>(v2403)
  t319 = extract<23:16>(v2403)
  t320 = extract<15:8>(v2403)
  t321 = extract<63:56>(v2059)
  t322 = extract<55:48>(v2059)
  t323 = extract<47:40>(v2059)
  t324 = extract<39:32>(v2059)
  t325 = extract<31:24>(v2059)
  t326 = extract<23:16>(v2059)
  t327 = extract<15:8>(v2059)
  t328 = extract<63:56>(v2049)
  t329 = extract<55:48>(v2049)
  t330 = extract<47:40>(v2049)
  t331 = extract<39:32>(v2049)
  t332 = extract<31:24>(v2049)
  t333 = extract<23:16>(v2049)
  t334 = extract<15:8>(v2049)
  t335 = extract<63:56>(v2891)
  t336 = extract<55:48>(v2891)
  t337 = extract<47:40>(v2891)
  t338 = extract<39:32>(v2891)
  t339 = extract<31:24>(v2891)
  t340 = extract<23:16>(v2891)
  t341 = extract<15:8>(v2891)
  t342 = extract<63:56>(v2997)
  t343 = extract<55:48>(v2997)
  t344 = extract<47:40>(v2997)
  t345 = extract<39:32>(v2997)
  t346 = extract<31:24>(v2997)
  t347 = extract<23:16>(v2997)
  t348 = extract<15:8>(v2997)
  t349 = extract<63:56>(v3065)
  t350 = extract<55:48>(v3065)
  t351 = extract<47:40>(v3065)
  t352 = extract<39:32>(v3065)
  t353 = extract<31:24>(v3065)
  t354 = extract<23:16>(v3065)
  t355 = extract<15:8>(v3065)
  t356 = extract<63:56>(v3325)
  t357 = extract<55:48>(v3325)
  t358 = extract<47:40>(v3325)
  t359 = extract<39:32>(v3325)
  t360 = extract<31:24>(v3325)
  t361 = extract<23:16>(v3325)
  t362 = extract<15:8>(v3325)
  t363 = extract<63:56>(v3432)
  t364 = extract<55:48>(v3432)
  t365 = extract<47:40>(v3432)
  t366 = extract<39:32>(v3432)
  t367 = extract<31:24>(v3432)
  t368 = extract<23:16>(v3432)
  t369 = extract<15:8>(v3432)
  t370 = (v3621 - v3628)
  t371 = extract<63:56>(v3662)
  t372 = extract<55:48>(v3662)
  t373 = extract<47:40>(v3662)
  t374 = extract<39:32>(v3662)
  t375 = extract<31:24>(v3662)
  t376 = extract<23:16>(v3662)
  t377 = extract<15:8>(v3662)
  t378 = (0x1 | ((v3758 == 0) ? 0x1 : 0x0))
  t379 = zext<?>(v3769)
  t380 = (0x1 & v3770)
  t381 = extract<63:56>(v3783)
  t382 = extract<55:48>(v3783)
  t383 = extract<47:40>(v3783)
  t384 = extract<39:32>(v3783)
  t385 = extract<31:24>(v3775)
  t386 = extract<23:16>(v3775)
  t387 = extract<15:8>(v3775)
  t388 = extract<63:56>(v3881)
  t389 = extract<55:48>(v3881)
  t390 = extract<47:40>(v3881)
  t391 = extract<39:32>(v3881)
  t392 = extract<31:24>(v3881)
  t393 = extract<23:16>(v3881)
  t394 = extract<15:8>(v3881)
  t395 = extract<63:56>(v4111)
  t396 = extract<55:48>(v4111)
  t397 = extract<47:40>(v4111)
  t398 = extract<39:32>(v4111)
  t399 = extract<31:24>(v4111)
  t400 = extract<23:16>(v4111)
  t401 = extract<15:8>(v4111)
  t402 = extract<63:56>(v5562)
  t403 = extract<55:48>(v5562)
  t404 = extract<47:40>(v5562)
  t405 = extract<39:32>(v5562)
  t406 = extract<31:24>(v5562)
  t407 = extract<23:16>(v5562)
  t408 = extract<15:8>(v5562)
  t409 = extract<63:56>(v5579)
  t410 = extract<55:48>(v5579)
  t411 = extract<47:40>(v5579)
  t412 = extract<39:32>(v5579)
  t413 = extract<31:24>(v5579)
  t414 = extract<23:16>(v5579)
  t415 = extract<15:8>(v5579)
  t416 = extract<63:56>(v5420)
  t417 = extract<55:48>(v5420)
  t418 = extract<47:40>(v5420)
  t419 = extract<39:32>(v5420)
  t420 = extract<31:24>(v5420)
  t421 = extract<23:16>(v5420)
  t422 = extract<15:8>(v5420)
  t423 = (v5714 - v5721)
  t424 = (((v5547 == 1) ? 0x1 : 0x0) & 0x1)
  t425 = zext<?>(v5735)
  t426 = (extract<31:0>(v5733) & v5736)
  t427 = extract<63:56>(v5798)
  t428 = extract<55:48>(v5798)
  t429 = extract<47:40>(v5798)
  t430 = extract<39:32>(v5798)
  t431 = extract<31:24>(v5798)
  t432 = extract<23:16>(v5798)
  t433 = extract<15:8>(v5798)
  t434 = extract<63:56>(v5977)
  t435 = extract<55:48>(v5977)
  t436 = extract<47:40>(v5977)
  t437 = extract<39:32>(v5977)
  t438 = extract<31:24>(v5977)
  t439 = extract<23:16>(v5977)
  t440 = extract<15:8>(v5977)
  t441 = extract<63:56>(v6074)
  t442 = extract<55:48>(v6074)
  t443 = extract<47:40>(v6074)
  t444 = extract<39:32>(v6074)
  t445 = extract<31:24>(v6074)
  t446 = extract<23:16>(v6074)
  t447 = extract<15:8>(v6074)
  t448 = extract<63:56>(v5848)
  t449 = extract<55:48>(v5848)
  t450 = extract<47:40>(v5848)
  t451 = extract<39:32>(v5848)
  t452 = extract<31:24>(v5739)
  t453 = extract<23:16>(v5739)
  t454 = extract<15:8>(v5739)
  t455 = extract<63:56>(v6361)
  t456 = extract<55:48>(v6361)
  t457 = extract<47:40>(v6361)
  t458 = extract<39:32>(v6361)
  t459 = extract<31:24>(v6361)
  t460 = extract<23:16>(v6361)
  t461 = extract<15:8>(v6361)
  t462 = extract<63:56>(v6499)
  t463 = extract<55:48>(v6499)
  t464 = extract<47:40>(v6499)
  t465 = extract<39:32>(v6499)
  t466 = extract<31:24>(v6499)
  t467 = extract<23:16>(v6499)
  t468 = extract<15:8>(v6499)
  t469 = extract<31:0>(v6540)
  t470 = (v6565 & 0x1ffffff)
  t471 = (v6550 & 0x1ffffff)
  t472 = extract<31:0>(v6604)
  t473 = (v6611 & 0x1ffffff)
  t474 = -(v6576)
  t475 = (v6622 & 0x1ffffff)
  t476 = -(extract<31:0>(v6665))
  t477 = (0x1ffffff & v6693)
  t478 = extract<31:0>(v6733)
  t479 = (v6702 - v6677)
  t480 = extract<63:56>(v6822)
  t481 = extract<55:48>(v6822)
  t482 = extract<47:40>(v6822)
  t483 = extract<39:32>(v6822)
  t484 = extract<31:24>(v6822)
  t485 = extract<23:16>(v6822)
  t486 = extract<15:8>(v6822)
  t487 = extract<63:56>(v6848)
  t488 = extract<55:48>(v6848)
  t489 = extract<47:40>(v6848)
  t490 = extract<39:32>(v6848)
  t491 = extract<31:24>(v6848)
  t492 = extract<23:16>(v6848)
  t493 = extract<15:8>(v6848)
  t494 = extract<63:56>(v6861)
  t495 = extract<55:48>(v6861)
  t496 = extract<47:40>(v6861)
  t497 = extract<39:32>(v6861)
  t498 = extract<31:24>(v6861)
  t499 = extract<23:16>(v6861)
  t500 = extract<15:8>(v6861)
  t501 = extract<63:56>(v6534)
  t502 = extract<55:48>(v6534)
  t503 = extract<47:40>(v6534)
  t504 = extract<39:32>(v6534)
  t505 = extract<31:24>(v6534)
  t506 = extract<23:16>(v6534)
  t507 = extract<15:8>(v6534)
  t508 = (v6625 + extract<31:0>(v6665))
  t509 = -(v6889)
  t510 = (v6898 & 0x1ffffff)
  t511 = (extract<31:0>(v6921) & extract<31:0>(v6665))
  t512 = (v6923 | extract<31:0>(v6887))
  t513 = (v6931 + v6742)
  t514 = (v6948 - v6939)
  t515 = extract<63:56>(v7047)
  t516 = extract<55:48>(v7047)
  t517 = extract<47:40>(v7047)
  t518 = extract<39:32>(v7047)
  t519 = extract<31:24>(v7047)
  t520 = extract<23:16>(v7047)
  t521 = extract<15:8>(v7047)
  t522 = extract<63:56>(v7179)
  t523 = extract<55:48>(v7179)
  t524 = extract<47:40>(v7179)
  t525 = extract<39:32>(v7179)
  t526 = extract<31:24>(v7179)
  t527 = extract<23:16>(v7179)
  t528 = extract<15:8>(v7179)
  t529 = extract<63:56>(v7310)
  t530 = extract<55:48>(v7310)
  t531 = extract<47:40>(v7310)
  t532 = extract<39:32>(v7310)
  t533 = extract<31:24>(v7310)
  t534 = extract<23:16>(v7310)
  t535 = extract<15:8>(v7310)
  t536 = extract<63:56>(v7428)
  t537 = extract<55:48>(v7428)
  t538 = extract<47:40>(v7428)
  t539 = extract<39:32>(v7428)
  t540 = extract<31:24>(v7428)
  t541 = extract<23:16>(v7428)
  t542 = extract<15:8>(v7428)
  t543 = extract<63:56>(v7467)
  t544 = extract<55:48>(v7467)
  t545 = extract<47:40>(v7467)
  t546 = extract<39:32>(v7467)
  t547 = extract<31:24>(v7467)
  t548 = extract<23:16>(v7467)
  t549 = extract<15:8>(v7467)
  t550 = extract<63:56>(v7492)
  t551 = extract<55:48>(v7492)
  t552 = extract<47:40>(v7492)
  t553 = extract<39:32>(v7492)
  t554 = extract<31:24>(v7492)
  t555 = extract<23:16>(v7492)
  t556 = extract<15:8>(v7492)
  t557 = extract<63:56>(v7511)
  t558 = extract<55:48>(v7511)
  t559 = extract<47:40>(v7511)
  t560 = extract<39:32>(v7511)
  t561 = extract<31:24>(v7511)
  t562 = extract<23:16>(v7511)
  t563 = extract<15:8>(v7511)
  t564 = extract<63:56>(v7538)
  t565 = extract<55:48>(v7538)
  t566 = extract<47:40>(v7538)
  t567 = extract<39:32>(v7538)
  t568 = extract<31:24>(v7538)
  t569 = extract<23:16>(v7538)
  t570 = extract<15:8>(v7538)
  t571 = extract<63:56>(v7677)
  t572 = extract<55:48>(v7677)
  t573 = extract<47:40>(v7677)
  t574 = extract<39:32>(v7677)
  t575 = extract<31:24>(v7677)
  t576 = extract<23:16>(v7677)
  t577 = extract<15:8>(v7677)
  t578 = extract<63:56>(v7773)
  t579 = extract<55:48>(v7773)
  t580 = extract<47:40>(v7773)
  t581 = extract<39:32>(v7773)
  t582 = extract<31:24>(v7773)
  t583 = extract<23:16>(v7773)
  t584 = extract<15:8>(v7773)
  t585 = (vip_ctx_200 + extract<7:0>(v7983))
  t586 = ((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t587 = (((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t588 = ((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t589 = (((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t590 = ((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t591 = (((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t592 = ((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t593 = (((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t594 = ((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t595 = (((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t596 = ((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t597 = (((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t598 = ((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t599 = (((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t600 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t601 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t602 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t603 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t604 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t605 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t606 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t607 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t608 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t609 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t610 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t611 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t612 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t613 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t614 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t615 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t616 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t617 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t618 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t619 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t620 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t621 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t622 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t623 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t624 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t625 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
  t626 = ((((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983)) + extract<7:0>(v7983))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142775275: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ad321e: mov rbp, rsp
    rbp = v2770;

    // 0x140ad3228: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x140ad3230: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140ad325a: mov rcx, rax
    rcx = v2807;

    // 0x140ad3260: mov rbx, rdx
    rbx = v2798;

    // 0x140ad3282: mov rdx, rax
    rdx = v2876;

    // 0x140ad3289: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x140ad32c2: mov rax, r8
    rax = v2951;

    // 0x140ad32c5: or rax, rdx
    rax = v2953;

    // 0x140ad32cc: imul r9, rax
    r9 = v2851;

    // 0x140ad32d0: mov rax, rbx
    rax = v2847;

    // 0x140ad32e0: imul rcx, r11
    rcx = t1;

    // 0x140ad32ee: mov r11, rcx
    r11 = v2989;

    // 0x140ad32f1: mov rbx, rcx
    rbx = v2989;

    // 0x140ad32f4: xor r11, r10
    r11 = t2;

    // 0x140ad32f7: imul r11, r10
    r11 = t3;

    // 0x140ad32fb: mov rcx, r11
    rcx = v3006;

    // 0x140ad32fe: shr rcx, 0x3c
    rcx = t4;

    // 0x140ad3302: mov r14, r11
    r14 = v3006;

    // 0x140ad3305: shr r14, 0x20
    r14 = t5;

    // 0x140ad3309: shr r14, cl
    r14 = t6;

    // 0x140ad3313: xor r14, r11
    r14 = t7;

    // 0x140ad3316: imul r14, r10
    r14 = t8;

    // 0x140ad331a: mov r15, r14
    r15 = v3061;

    // 0x140ad3327: mov r10, rbx
    r10 = v2997;

    // 0x140ad332a: mov r14, rbx
    r14 = v2997;

    // 0x140ad332d: xor r10, r9
    r10 = t9;

    // 0x140ad3330: imul r10, r9
    r10 = t10;

    // 0x140ad3334: mov rcx, r10
    rcx = v3080;

    // 0x140ad3337: shr rcx, 0x3c
    rcx = t11;

    // 0x140ad333b: mov r11, r10
    r11 = v3080;

    // 0x140ad333e: shr r11, 0x20
    r11 = t12;

    // 0x140ad3342: shr r11, cl
    r11 = t13;

    // 0x140ad3345: xor r11, r10
    r11 = t14;

    // 0x140ad3348: imul r11, r9
    r11 = t15;

    // 0x140ad334c: xor r11, r15
    r11 = t16;

    // 0x140ad3359: xor r9, r11
    r9 = t17;

    // 0x140ad336d: xor rbx, r11
    rbx = t18;

    // 0x140ad3370: imul rbx, r11
    rbx = t19;

    // 0x140ad3374: mov rcx, rbx
    rcx = v3156;

    // 0x140ad3377: shr rcx, 0x3c
    rcx = t20;

    // 0x140ad337b: mov r10, rbx
    r10 = v3156;

    // 0x140ad337e: shr r10, 0x20
    r10 = t21;

    // 0x140ad3382: shr r10, cl
    r10 = t22;

    // 0x140ad3385: xor r10, rbx
    r10 = t23;

    // 0x140ad3388: imul r10, r11
    r10 = t24;

    // 0x140ad338c: xor r10, r15
    r10 = t25;

    // 0x140ad339d: mov rbx, r14
    rbx = v3071;

    // 0x140ad33a0: xor rbx, r11
    rbx = t26;

    // 0x140ad33a3: imul rbx, r11
    rbx = t27;

    // 0x140ad33a7: mov rcx, rbx
    rcx = v3225;

    // 0x140ad33aa: shr rcx, 0x3c
    rcx = t28;

    // 0x140ad33ae: mov r14, rbx
    r14 = v3225;

    // 0x140ad33b1: shr r14, 0x20
    r14 = t29;

    // 0x140ad33b5: shr r14, cl
    r14 = t30;

    // 0x140ad33c2: xor rdi, r10
    rdi = t31;

    // 0x140ad33c5: xor r14, rbx
    r14 = t32;

    // 0x140ad33c8: imul r14, r11
    r14 = t33;

    // 0x140ad33d1: xor r14, r15
    r14 = t34;

    // 0x140ad33e0: xor r10, r14
    r10 = t35;

    // 0x140ad33e3: sete al
    rax = t36;

    // 0x140ad33ea: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140ad33fc: mov r15, rcx
    r15 = v3319;

    // 0x140ad33ff: mov r13, rcx
    r13 = v3319;

    // 0x140ad3402: xor r15, r14
    r15 = t37;

    // 0x140ad3405: imul r15, r14
    r15 = t38;

    // 0x140ad3409: mov rcx, r15
    rcx = v3334;

    // 0x140ad340c: shr rcx, 0x3c
    rcx = t39;

    // 0x140ad3410: mov r11, r15
    r11 = v3334;

    // 0x140ad3413: shr r11, 0x20
    r11 = t40;

    // 0x140ad3417: shr r11, cl
    r11 = t41;

    // 0x140ad341a: xor r11, r15
    r11 = t42;

    // 0x140ad342b: mov rax, r13
    rax = v3325;

    // 0x140ad342e: xor rax, r15
    rax = t43;

    // 0x140ad3431: imul rax, r15
    rax = t44;

    // 0x140ad3435: mov rcx, rax
    rcx = v3392;

    // 0x140ad3438: shr rcx, 0x3c
    rcx = t45;

    // 0x140ad343c: mov rdx, rax
    rdx = v3392;

    // 0x140ad343f: shr rdx, 0x20
    rdx = t46;

    // 0x140ad3443: shr rdx, cl
    rdx = t47;

    // 0x140ad3446: imul r11, r14
    r11 = t48;

    // 0x140ad344a: xor rdx, rax
    rdx = t49;

    // 0x140ad344d: imul rdx, r15
    rdx = t50;

    // 0x140ad3451: xor r11, rdx
    r11 = t51;

    // 0x140ad345e: mov r15, r13
    r15 = v3325;

    // 0x140ad3465: xor r15, r14
    r15 = t52;

    // 0x140ad3468: imul r15, r14
    r15 = t53;

    // 0x140ad346c: mov rcx, r15
    rcx = v3465;

    // 0x140ad346f: shr rcx, 0x3c
    rcx = t54;

    // 0x140ad3473: mov r12, r15
    r12 = v3465;

    // 0x140ad3476: shr r12, 0x20
    r12 = t55;

    // 0x140ad347a: shr r12, cl
    r12 = t56;

    // 0x140ad3487: xor rcx, r11
    rcx = t57;

    // 0x140ad348a: xor r12, r15
    r12 = t58;

    // 0x140ad348d: imul r12, r14
    r12 = t59;

    // 0x140ad3491: xor r12, rdx
    r12 = t60;

    // 0x140ad34a2: xor r14, r12
    r14 = t61;

    // 0x140ad34a5: mov rax, qword ptr [rbp - 0x38]
    rax = v2876;

    // 0x140ad34af: or r14, rcx
    r14 = t62;

    // 0x140ad34b2: sete r14b
    r14 = t63;

    // 0x140ad34c0: mov r12, r13
    r12 = v3325;

    // 0x140ad34c3: xor r12, r15
    r12 = t64;

    // 0x140ad34c6: imul r12, r15
    r12 = t65;

    // 0x140ad34ca: mov rcx, r12
    rcx = v3572;

    // 0x140ad34cd: shr rcx, 0x3c
    rcx = t66;

    // 0x140ad34d1: mov r13, r12
    r13 = v3572;

    // 0x140ad34d4: shr r13, 0x20
    r13 = t67;

    // 0x140ad34d8: shr r13, cl
    r13 = t68;

    // 0x140ad34db: xor r13, r12
    r13 = t69;

    // 0x140ad34de: imul r13, r15
    r13 = t70;

    // 0x140ad34e2: and r14b, al
    r14 = t71;

    // 0x140ad34e5: mov r12, rax
    r12 = v3541;

    // 0x140ad34e8: xor r13, rdx
    r13 = t72;

    // 0x140ad34fe: sete r15b
    r15 = t73;

    // 0x140ad3510: or rdi, r9
    rdi = t74;

    // 0x140ad352f: mov rcx, r15
    rcx = v3644;

    // 0x140ad3532: or rcx, r9
    rcx = v3700;

    // 0x140ad3535: mov r9, rcx
    r9 = v3715;

    // 0x140ad353f: or rbx, r8
    rbx = v2951;

    // 0x140ad3546: or r10, rdi
    r10 = t75;

    // 0x140ad3549: setne cl
    rcx = t76;

    // 0x140ad354c: or r8b, cl
    r8 = t77;

    // 0x140ad354f: movzx ecx, r8b
    rcx = t78;

    // 0x140ad3556: and r8d, ecx
    r8 = t79;

    // 0x140ad3559: or r8, r9
    r8 = v3776;

    // 0x140ad356d: imul rcx, r8
    rcx = t80;

    // 0x140ad357b: add r8, rcx
    r8 = t81;

    // 0x140ad3588: mov rax, rsi
    rax = v2794;

    // 0x140ad358e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2807;

    // 0x140ad35a2: imul rcx, qword ptr [rbp - 8]
    rcx = v3840;

    // 0x140ad35b5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2673;

    // 0x140ad35b9: imul r8, qword ptr [rdi + 0x150]
    r8 = t82;

    // 0x140ad3620: imul r8, rdx
    r8 = v3979;

    // 0x140ad3653: mov rdx, rdi
    rdx = v3879;

    // 0x140ad3656: mov rcx, qword ptr [rdi + 0xa8]
    rcx = v2315;

    // 0x140ad365d: sub rax, rsi
    rax = v4032;

    // 0x140ad3677: add r8, rsi
    r8 = v4074;

    // 0x140ad367a: add r8, rdi
    r8 = v4082;

    // 0x140ad3681: mov rcx, rdx
    rcx = v4040;

    // 0x140ad3684: mov rdx, qword ptr [rdx + 0xf8]
    rdx = v2053;

    // 0x140ad3692: mov rax, rdx
    rax = v4111;

    // 0x140ad3695: shr rax, 0x24
    rax = t83;

    // 0x140ad3699: mov rdi, qword ptr [rcx + 0xf0]
    rdi = v2406;

    // 0x140ad36a0: mov r9, rcx
    r9 = v4109;

    // 0x140ad36a7: mov rsi, rdi
    rsi = v4133;

    // 0x140ad36b2: add rsi, rax
    rsi = v4137;

    // 0x140ad36bf: mov rcx, rdi
    rcx = v4133;

    // 0x140ad36c2: mov r8, rdi
    r8 = v4133;

    // 0x140ad36c5: mov rdi, rax
    rdi = v4162;

    // 0x140ad36cb: mov rax, rdx
    rax = v4111;

    // 0x140ad36ce: and rax, rdi
    rax = t84;

    // 0x140ad36d4: mov rcx, rsi
    rcx = v4154;

    // 0x140ad36df: add rsi, rax
    rsi = v4186;

    // 0x140ad36e8: mov r10, r9
    r10 = v4135;

    // 0x140ad36eb: mov rdi, rsi
    rdi = v4207;

    // 0x140ad36f1: add rdi, rdi
    rdi = v4229;

    // 0x140ad36f4: lea rax, [rsi + rbx]
    rax = v4223;

    // 0x140ad36f8: mov rdx, rax
    rdx = v4244;

    // 0x140ad36fb: sub rax, rdi
    rax = v4244;

    // 0x140ad3701: mov r9, rsi
    r9 = v4207;

    // 0x140ad370b: mov rcx, rbx
    rcx = v4223;

    // 0x140ad3712: mov rdi, rsi
    rdi = v4207;

    // 0x140ad372b: mov r11, rbx
    r11 = v4223;

    // 0x140ad3750: mov r10, qword ptr [r10 + 0x120]
    r10 = v2057;

    // 0x140ad375c: mov rdx, r10
    rdx = v4404;

    // 0x140ad375f: and rdx, rcx
    rdx = t85;

    // 0x140ad3762: mov rdi, r8
    rdi = v4166;

    // 0x140ad3768: mov r11, r8
    r11 = v4166;

    // 0x140ad3779: mov rsi, r10
    rsi = v4404;

    // 0x140ad377c: shr rsi, 0x1c
    rsi = t86;

    // 0x140ad3780: and rsi, rcx
    rsi = t87;

    // 0x140ad378b: mov r9, rdx
    r9 = v4410;

    // 0x140ad379a: mov r13, r9
    r13 = v4497;

    // 0x140ad37a1: add r13, rdx
    r13 = v4493;

    // 0x140ad37a4: mov r12, rsi
    r12 = v4462;

    // 0x140ad37ab: mov r14, r12
    r14 = v4520;

    // 0x140ad37b2: add r14, r13
    r14 = v4510;

    // 0x140ad37c5: mov rax, r14
    rax = v4533;

    // 0x140ad37c8: mov rdi, rbx
    rdi = v4223;

    // 0x140ad37cb: add rbx, r14
    rbx = v4223;

    // 0x140ad37d8: add r14, r14
    r14 = v4569;

    // 0x140ad37db: mov rcx, rbx
    rcx = v4561;

    // 0x140ad37de: sub rbx, r14
    rbx = v4561;

    // 0x140ad37e5: shr r10, 0x38
    r10 = t88;

    // 0x140ad3806: mov r14, r15
    r14 = v4550;

    // 0x140ad3871: mov rax, r14
    rax = v4835;

    // 0x140ad3874: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4386;

    // 0x140ad387b: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3936;

    // 0x140ad3890: mov r12, qword ptr [rbp - 0x40]
    r12 = v3819;

    // 0x140ad38a1: sub rcx, rax
    rcx = v4890;

    // 0x140ad38b1: add rax, rdx
    rax = v4855;

    // 0x140ad38b9: add r11, rax
    r11 = v4916;

    // 0x140ad38c6: mov rax, qword ptr [rbp - 0xa8]
    rax = v4166;

    // 0x140ad38cd: mov rdi, rax
    rdi = v4938;

    // 0x140ad38d0: xor rdi, rsi
    rdi = v4936;

    // 0x140ad38d7: mov rcx, rdi
    rcx = v4949;

    // 0x140ad38de: mov rdx, rdi
    rdx = v4949;

    // 0x140ad38f2: mov r10, rax
    r10 = v4938;

    // 0x140ad38f5: mov rbx, rax
    rbx = v4938;

    // 0x140ad38f8: xor r10, r9
    r10 = v4978;

    // 0x140ad38ff: mov rcx, r10
    rcx = v4991;

    // 0x140ad3906: mov rax, r10
    rax = v4991;

    // 0x140ad3938: mov rsi, rbx
    rsi = v4982;

    // 0x140ad393b: xor rsi, rdx
    rsi = v5059;

    // 0x140ad3942: mov rcx, rsi
    rcx = v5070;

    // 0x140ad3949: mov rdi, rsi
    rdi = v5070;

    // 0x140ad3974: mov rdi, rbx
    rdi = v4982;

    // 0x140ad3977: xor rdi, rdx
    rdi = v5126;

    // 0x140ad397e: mov rcx, rdi
    rcx = v5137;

    // 0x140ad3985: mov r9, rdi
    r9 = v5137;

    // 0x140ad39b8: mov rdi, rbx
    rdi = v4982;

    // 0x140ad39bb: xor rdi, rsi
    rdi = v5209;

    // 0x140ad39c2: mov rcx, rdi
    rcx = v5220;

    // 0x140ad39c9: mov r9, rdi
    r9 = v5220;

    // 0x140ad39f4: mov r10, rax
    r10 = v5281;

    // 0x140ad39fb: mov r14, qword ptr [rbp - 0x48]
    r14 = v2673;

    // 0x140ad39ff: mov rcx, qword ptr [r14 + 0x158]
    rcx = v2059;

    // 0x140ad3a10: mov rsi, rcx
    rsi = v5303;

    // 0x140ad3a13: mov rbx, rcx
    rbx = v5303;

    // 0x140ad3a16: xor rsi, rax
    rsi = t89;

    // 0x140ad3a19: imul rsi, rax
    rsi = t90;

    // 0x140ad3a1d: mov rcx, rsi
    rcx = v5318;

    // 0x140ad3a20: shr rcx, 0x3c
    rcx = t91;

    // 0x140ad3a24: mov rdx, rsi
    rdx = v5318;

    // 0x140ad3a27: shr rdx, 0x20
    rdx = t92;

    // 0x140ad3a2b: shr rdx, cl
    rdx = t93;

    // 0x140ad3a2e: xor rdx, rsi
    rdx = t94;

    // 0x140ad3a3b: mov r9, rbx
    r9 = v5309;

    // 0x140ad3a3e: xor r9, rdi
    r9 = t95;

    // 0x140ad3a41: imul r9, rdi
    r9 = t96;

    // 0x140ad3a45: mov rcx, r9
    rcx = v5365;

    // 0x140ad3a48: shr rcx, 0x3c
    rcx = t97;

    // 0x140ad3a4c: mov rsi, r9
    rsi = v5365;

    // 0x140ad3a4f: shr rsi, 0x20
    rsi = t98;

    // 0x140ad3a53: shr rsi, cl
    rsi = t99;

    // 0x140ad3a56: imul rdx, rax
    rdx = t100;

    // 0x140ad3a5a: xor rsi, r9
    rsi = t101;

    // 0x140ad3a5d: imul rsi, rdi
    rsi = t102;

    // 0x140ad3a61: xor rsi, rdx
    rsi = t103;

    // 0x140ad3a6e: mov rdi, rbx
    rdi = v5309;

    // 0x140ad3a71: mov r13, rbx
    r13 = v5309;

    // 0x140ad3a74: xor rdi, rax
    rdi = t104;

    // 0x140ad3a77: imul rdi, rax
    rdi = t105;

    // 0x140ad3a7b: mov rcx, rdi
    rcx = v5429;

    // 0x140ad3a7e: shr rcx, 0x3c
    rcx = t106;

    // 0x140ad3a82: mov r9, rdi
    r9 = v5429;

    // 0x140ad3a85: shr r9, 0x20
    r9 = t107;

    // 0x140ad3a89: shr r9, cl
    r9 = t108;

    // 0x140ad3a96: xor rcx, rsi
    rcx = t109;

    // 0x140ad3a99: xor r9, rdi
    r9 = t110;

    // 0x140ad3a9c: imul r9, rax
    r9 = t111;

    // 0x140ad3aa0: xor r9, rdx
    r9 = t112;

    // 0x140ad3aad: xor rsi, r9
    rsi = t113;

    // 0x140ad3ac4: sub rax, r15
    rax = v5507;

    // 0x140ad3ad7: imul rax, rdi
    rax = v5517;

    // 0x140ad3adb: or rsi, rcx
    rsi = t114;

    // 0x140ad3ade: mov rsi, qword ptr [r14]
    rsi = v2710;

    // 0x140ad3ae8: mov rsi, qword ptr [r14 + 8]
    rsi = v2048;

    // 0x140ad3af0: mov rdi, qword ptr [r14 + 0x30]
    rdi = v2050;

    // 0x140ad3af4: mov r12, qword ptr [r14 + 0x88]
    r12 = v2058;

    // 0x140ad3afb: mov r9, qword ptr [r14 + 0xe8]
    r9 = v2051;

    // 0x140ad3b13: mov r9, qword ptr [rbp - 0x30]
    r9 = v3035;

    // 0x140ad3b2c: mov r9, qword ptr [rbp - 0x28]
    r9 = v3860;

    // 0x140ad3b3b: sete bl
    rbx = t115;

    // 0x140ad3b48: mov r10, r13
    r10 = v5420;

    // 0x140ad3b4b: mov rsi, r13
    rsi = v5420;

    // 0x140ad3b55: xor r10, r9
    r10 = t116;

    // 0x140ad3b58: imul r10, r9
    r10 = t117;

    // 0x140ad3b5c: mov rcx, r10
    rcx = v5652;

    // 0x140ad3b5f: shr rcx, 0x3c
    rcx = t118;

    // 0x140ad3b63: mov r14, r10
    r14 = v5652;

    // 0x140ad3b66: shr r14, 0x20
    r14 = t119;

    // 0x140ad3b6a: shr r14, cl
    r14 = t120;

    // 0x140ad3b77: mov r13, qword ptr [rbp - 0x20]
    r13 = v4090;

    // 0x140ad3b7f: and bl, r8b
    rbx = t121;

    // 0x140ad3b82: xor r14, r10
    r14 = t122;

    // 0x140ad3b85: imul r14, r9
    r14 = t123;

    // 0x140ad3b89: xor r14, rdx
    r14 = t124;

    // 0x140ad3b9f: sete r8b
    r8 = t125;

    // 0x140ad3ba3: movzx ecx, bl
    rcx = t126;

    // 0x140ad3ba6: and r8d, ecx
    r8 = t127;

    // 0x140ad3ba9: mov rbx, r8
    rbx = v5740;

    // 0x140ad3bb6: xor rsi, r8
    rsi = t128;

    // 0x140ad3bb9: imul rsi, r8
    rsi = t129;

    // 0x140ad3bbd: mov rcx, rsi
    rcx = v5758;

    // 0x140ad3bc0: shr rcx, 0x3c
    rcx = t130;

    // 0x140ad3bc4: mov r10, rsi
    r10 = v5758;

    // 0x140ad3bc7: shr r10, 0x20
    r10 = t131;

    // 0x140ad3bcb: shr r10, cl
    r10 = t132;

    // 0x140ad3bce: xor r10, rsi
    r10 = t133;

    // 0x140ad3bd1: imul r10, r8
    r10 = t134;

    // 0x140ad3bd5: xor r10, rdx
    r10 = t135;

    // 0x140ad3bdc: add rax, r15
    rax = v5538;

    // 0x140ad3bdf: mov rcx, r10
    rcx = v5798;

    // 0x140ad3be2: sub rcx, rax
    rcx = t136;

    // 0x140ad3bef: add rdx, rcx
    rdx = t137;

    // 0x140ad3bf2: imul rdx, rbx
    rdx = t138;

    // 0x140ad3bf6: mov r15, rbx
    r15 = v5747;

    // 0x140ad3bf9: add rdx, rax
    rdx = t139;

    // 0x140ad3bfc: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3819;

    // 0x140ad3c02: mov r8, qword ptr [rbp - 0x18]
    r8 = v2921;

    // 0x140ad3c13: sub rax, rdx
    rax = t140;

    // 0x140ad3c29: sete cl
    rcx = t141;

    // 0x140ad3c32: mov r11, qword ptr [rbp - 0x78]
    r11 = v3306;

    // 0x140ad3c43: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2997;

    // 0x140ad3c4a: xor r9, r8
    r9 = t142;

    // 0x140ad3c4d: imul r9, r8
    r9 = t143;

    // 0x140ad3c51: mov rcx, r9
    rcx = v5937;

    // 0x140ad3c54: shr rcx, 0x3c
    rcx = t144;

    // 0x140ad3c58: mov r10, r9
    r10 = v5937;

    // 0x140ad3c5b: shr r10, 0x20
    r10 = t145;

    // 0x140ad3c5f: shr r10, cl
    r10 = t146;

    // 0x140ad3c62: xor r10, r9
    r10 = t147;

    // 0x140ad3c65: imul r10, r8
    r10 = t148;

    // 0x140ad3c69: xor r10, qword ptr [rbp - 0x70]
    r10 = t149;

    // 0x140ad3c71: mov rcx, r10
    rcx = v5977;

    // 0x140ad3c74: sub rcx, rdx
    rcx = t150;

    // 0x140ad3c77: sub rcx, rax
    rcx = v5997;

    // 0x140ad3c84: add r8, rcx
    r8 = t151;

    // 0x140ad3c91: mov r10, qword ptr [rbp - 0x50]
    r10 = v3325;

    // 0x140ad3c95: xor r10, r9
    r10 = t152;

    // 0x140ad3c98: imul r10, r9
    r10 = t153;

    // 0x140ad3c9c: mov rcx, r10
    rcx = v6034;

    // 0x140ad3c9f: shr rcx, 0x3c
    rcx = t154;

    // 0x140ad3ca3: mov r14, r10
    r14 = v6034;

    // 0x140ad3ca6: shr r14, 0x20
    r14 = t155;

    // 0x140ad3caa: shr r14, cl
    r14 = t156;

    // 0x140ad3cad: xor r14, r10
    r14 = t157;

    // 0x140ad3cb0: imul r14, r9
    r14 = t158;

    // 0x140ad3cb4: xor r14, qword ptr [rbp - 0x60]
    r14 = t159;

    // 0x140ad3cc8: add r13, rdx
    r13 = v5850;

    // 0x140ad3ccb: mov rcx, r14
    rcx = v6074;

    // 0x140ad3cce: sub rcx, rdx
    rcx = t160;

    // 0x140ad3cd1: sub rcx, rax
    rcx = v6119;

    // 0x140ad3cd4: sub rcx, r8
    rcx = v6127;

    // 0x140ad3ce1: sub rax, r13
    rax = t161;

    // 0x140ad3cec: sub rcx, rax
    rcx = v6135;

    // 0x140ad3cf9: add rdx, rcx
    rdx = t162;

    // 0x140ad3cfc: add r13, qword ptr [rbp - 0xa0]
    r13 = t163;

    // 0x140ad3d03: add r13, rax
    r13 = v6175;

    // 0x140ad3d0e: add r13, rdx
    r13 = v6183;

    // 0x140ad3d11: mov rax, qword ptr [rbp - 0x68]
    rax = v3680;

    // 0x140ad3d18: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2891;

    // 0x140ad3d1f: mov r10, qword ptr [rbp - 8]
    r10 = v5562;

    // 0x140ad3d23: sub r10, r9
    r10 = t164;

    // 0x140ad3d29: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5281;

    // 0x140ad3d33: or edx, r15d
    rdx = t127;

    // 0x140ad3d36: imul rdx, r10
    rdx = t165;

    // 0x140ad3d3a: mov rsi, rbx
    rsi = v5858;

    // 0x140ad3d45: mov r14, qword ptr [rbp - 0xd8]
    r14 = v5596;

    // 0x140ad3d4c: mov r8, r14
    r8 = v6276;

    // 0x140ad3d52: sub r8, r9
    r8 = t166;

    // 0x140ad3d55: sub r8, rdx
    r8 = t167;

    // 0x140ad3d58: sub r10, rdx
    r10 = t168;

    // 0x140ad3d5b: lea rcx, [rdx + r9]
    rcx = t169;

    // 0x140ad3d5f: mov r9, qword ptr [rbp - 0x28]
    r9 = v5881;

    // 0x140ad3d67: add rcx, r8
    rcx = v6311;

    // 0x140ad3d6a: sub r10, r8
    r10 = v6303;

    // 0x140ad3d6d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3715;

    // 0x140ad3d74: or rdx, r11
    rdx = v5919;

    // 0x140ad3d7b: mov r8, rdx
    r8 = v6337;

    // 0x140ad3d82: add r10, rcx
    r10 = v6319;

    // 0x140ad3d99: sub rdi, rcx
    rdi = t170;

    // 0x140ad3da6: add rdi, rdx
    rdi = t171;

    // 0x140ad3da9: or rax, r15
    rax = v5848;

    // 0x140ad3dac: imul rax, rdi
    rax = t172;

    // 0x140ad3db0: sub r12, rax
    r12 = t173;

    // 0x140ad3db3: sub r12, rcx
    r12 = t174;

    // 0x140ad3db6: add r12, rdx
    r12 = t175;

    // 0x140ad3dbd: sub rdi, r12
    rdi = v6406;

    // 0x140ad3dc0: sub rdi, rax
    rdi = t176;

    // 0x140ad3dc3: add rax, rcx
    rax = t177;

    // 0x140ad3dc6: add rax, r12
    rax = v6469;

    // 0x140ad3dd3: add rcx, rax
    rcx = t178;

    // 0x140ad3dda: add rcx, rdi
    rcx = v6487;

    // 0x140ad3deb: imul rax, qword ptr [rbp - 0xc8]
    rax = t179;

    // 0x140ad3dfd: add r12, rax
    r12 = t180;

    // 0x140ad3e00: imul r12, qword ptr [rbp - 0xf8]
    r12 = t181;

    // 0x140ad3e0b: mov r15, qword ptr [rbp - 0x98]
    r15 = v5420;

    // 0x140ad3e12: or eax, r15d
    rax = t182;

    // 0x140ad3e15: lea r10d, [r14 + r15]
    r10 = t183;

    // 0x140ad3e19: mov edx, r10d
    rdx = t183;

    // 0x140ad3e24: mov r9d, r15d
    r9 = t184;

    // 0x140ad3e27: and r9d, esi
    r9 = t185;

    // 0x140ad3e2a: and edx, esi
    rdx = t186;

    // 0x140ad3e2f: mov r8, r14
    r8 = v6276;

    // 0x140ad3e36: mov rcx, r15
    rcx = v6540;

    // 0x140ad3e39: mov rax, r15
    rax = v6540;

    // 0x140ad3e3c: shr rcx, 0x19
    rcx = t187;

    // 0x140ad3e40: mov ebx, ecx
    rbx = t188;

    // 0x140ad3e42: and ebx, esi
    rbx = t189;

    // 0x140ad3e44: lea r15d, [r8 + rcx]
    r15 = t190;

    // 0x140ad3e48: or ecx, r8d
    rcx = t191;

    // 0x140ad3e5a: seta r9b
    r9 = t192;

    // 0x140ad3e5e: add r15d, edi
    r15 = t190;

    // 0x140ad3e61: mov edx, r15d
    rdx = t190;

    // 0x140ad3e64: and edx, esi
    rdx = t193;

    // 0x140ad3e69: sub r15d, r9d
    r15 = t194;

    // 0x140ad3e6c: and esi, r15d
    rsi = t195;

    // 0x140ad3e6f: shl r15, 0x19
    r15 = t196;

    // 0x140ad3e73: or r10, r15
    r10 = v6710;

    // 0x140ad3e7a: mov r15, rax
    r15 = v6602;

    // 0x140ad3e7d: shr r15, 0x32
    r15 = t197;

    // 0x140ad3e84: or r11d, r15d
    r11 = t198;

    // 0x140ad3eaf: lea rsi, [rdx + r13 + 0x2d0db]
    rsi = t199;

    // 0x140ad3ebb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x140ad3ec2: mov rsi, qword ptr [rbp - 8]
    rsi = v6361;

    // 0x140ad3eca: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6499;

    // 0x140ad3ed6: mov rsi, rdx
    rsi = v6835;

    // 0x140ad3ed9: seta al
    rax = t200;

    // 0x140ad3edc: add ecx, r9d
    rcx = t201;

    // 0x140ad3edf: neg ecx
    rcx = t202;

    // 0x140ad3ee9: sete dl
    rdx = t203;

    // 0x140ad3eec: and edx, r9d
    rdx = t204;

    // 0x140ad3eef: or edx, eax
    rdx = t205;

    // 0x140ad3ef1: add edx, r11d
    rdx = t206;

    // 0x140ad3ef4: add r14d, r15d
    r14 = t207;

    // 0x140ad3ef7: add r14d, ebx
    r14 = t207;

    // 0x140ad3efa: sub r14d, edx
    r14 = t208;

    // 0x140ad3f07: and rcx, r10
    rcx = t209;

    // 0x140ad3f0a: shl r14, 0x32
    r14 = t210;

    // 0x140ad3f0e: or rcx, r14
    rcx = t211;

    // 0x140ad3f11: mov rax, qword ptr [rbp - 0x80]
    rax = v3735;

    // 0x140ad3f15: or rax, qword ptr [rbp - 0xb8]
    rax = v6997;

    // 0x140ad3f1c: or rax, qword ptr [rbp - 0x88]
    rax = v6999;

    // 0x140ad3f23: mov r12, qword ptr [rbp - 0x78]
    r12 = v5919;

    // 0x140ad3f27: or rax, r12
    rax = v7006;

    // 0x140ad3f2e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5579;

    // 0x140ad3f35: sub rdx, rcx
    rdx = t212;

    // 0x140ad3f38: imul rdx, rax
    rdx = v7035;

    // 0x140ad3f3c: add rdx, rcx
    rdx = t213;

    // 0x140ad3f50: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4166;

    // 0x140ad3f5b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4386;

    // 0x140ad3f62: mov rax, rdx
    rax = v7076;

    // 0x140ad3f65: mov r9, qword ptr [rbp - 0x10]
    r9 = v5281;

    // 0x140ad3f6d: add rdi, rax
    rdi = v7074;

    // 0x140ad3f70: mov r8, qword ptr [rbp - 0x110]
    r8 = v4835;

    // 0x140ad3f7a: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5525;

    // 0x140ad3f85: add rax, r8
    rax = v7112;

    // 0x140ad3f88: sub rdx, rax
    rdx = v7076;

    // 0x140ad3f8e: add rdi, r8
    rdi = v7092;

    // 0x140ad3f91: sub rsi, r8
    rsi = v7132;

    // 0x140ad3f9e: mov r11, qword ptr [rbp - 0x40]
    r11 = v3819;

    // 0x140ad3fa5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3325;

    // 0x140ad3fa9: sub rbx, r10
    rbx = t214;

    // 0x140ad3fb6: add rbx, rax
    rbx = t215;

    // 0x140ad3fbd: mov r8, r9
    r8 = v7086;

    // 0x140ad3fd5: add r10, r8
    r10 = v7160;

    // 0x140ad3fe8: mov rax, qword ptr [rbp - 0x70]
    rax = v5977;

    // 0x140ad3fec: sub rax, qword ptr [rbp - 0x30]
    rax = t216;

    // 0x140ad3ffa: add r8, rax
    r8 = t217;

    // 0x140ad3ffd: mov r11, r14
    r11 = v7110;

    // 0x140ad4000: imul rbx, r14
    rbx = v7242;

    // 0x140ad400e: imul r9, r14
    r9 = v7276;

    // 0x140ad401c: imul r11, rax
    r11 = v7282;

    // 0x140ad4020: mov r15, rdx
    r15 = v7124;

    // 0x140ad4023: mov r14, qword ptr [rbp - 0x20]
    r14 = v5848;

    // 0x140ad4027: imul r15, r14
    r15 = t218;

    // 0x140ad403c: imul rax, r14
    rax = t219;

    // 0x140ad4044: sub r11, rax
    r11 = t220;

    // 0x140ad4051: add r14, r11
    r14 = t221;

    // 0x140ad4054: mov r13, qword ptr [rbp - 0x28]
    r13 = v5881;

    // 0x140ad405c: sub r11, r14
    r11 = v7325;

    // 0x140ad4069: add rax, r11
    rax = t222;

    // 0x140ad4070: or r12, r13
    r12 = v7343;

    // 0x140ad4073: sub rsi, r15
    rsi = t223;

    // 0x140ad407a: add rdi, r15
    rdi = t224;

    // 0x140ad407d: sub rdx, r15
    rdx = t225;

    // 0x140ad4080: add rdi, rsi
    rdi = v7390;

    // 0x140ad4083: sub rdx, rsi
    rdx = v7398;

    // 0x140ad4086: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3715;

    // 0x140ad4091: add rdx, rdi
    rdx = v7406;

    // 0x140ad4094: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x140ad40aa: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3783;

    // 0x140ad40b1: imul rdx, rdi
    rdx = t226;

    // 0x140ad40bf: add rsi, rdx
    rsi = t227;

    // 0x140ad40c2: imul rsi, qword ptr [rbp - 0x118]
    rsi = t228;

    // 0x140ad40dc: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t229;

    // 0x140ad40e4: imul rdx, rdi
    rdx = t230;

    // 0x140ad40e8: add rdx, qword ptr [rbp - 0xd0]
    rdx = t231;

    // 0x140ad40f7: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3881;

    // 0x140ad4106: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5420;

    // 0x140ad410d: sub rdx, rcx
    rdx = t232;

    // 0x140ad4110: imul rdx, qword ptr [rbp - 0x80]
    rdx = v7526;

    // 0x140ad4115: add rdx, rcx
    rdx = t233;

    // 0x140ad4120: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7200;

    // 0x140ad4124: add rcx, rbx
    rcx = v7272;

    // 0x140ad4127: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7179;

    // 0x140ad412b: sub rdx, rcx
    rdx = t234;

    // 0x140ad412e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5848;

    // 0x140ad4132: imul rcx, rdx
    rcx = t235;

    // 0x140ad4136: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5613;

    // 0x140ad4143: sub rsi, rcx
    rsi = t236;

    // 0x140ad4150: add rsi, rdi
    rsi = t237;

    // 0x140ad4157: sub rdx, rcx
    rdx = t238;

    // 0x140ad415a: sub rdx, rsi
    rdx = v7623;

    // 0x140ad4165: add rbx, rcx
    rbx = t239;

    // 0x140ad4168: add rbx, rsi
    rbx = v7651;

    // 0x140ad4175: add rcx, rbx
    rcx = t240;

    // 0x140ad4178: add rcx, rdx
    rcx = v7669;

    // 0x140ad4191: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5798;

    // 0x140ad4195: sub rcx, rdi
    rcx = t241;

    // 0x140ad4198: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5549;

    // 0x140ad419f: sub rcx, r8
    rcx = v7707;

    // 0x140ad41a2: sub rcx, r10
    rcx = t242;

    // 0x140ad41af: add rdx, rcx
    rdx = t243;

    // 0x140ad41b2: add rdi, r10
    rdi = t244;

    // 0x140ad41b5: add rdi, r8
    rdi = v7743;

    // 0x140ad41c2: add rcx, rdi
    rcx = t245;

    // 0x140ad41c9: add rcx, rdx
    rcx = v7761;

    // 0x140ad41de: add rcx, qword ptr [rbp - 0x18]
    rcx = t246;

    // 0x140ad41ea: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2792;

    // 0x140ad4201: add rdx, rcx
    rdx = v7818;

    // 0x140ad420c: sub r11, rax
    r11 = v7349;

    // 0x140ad4219: add rcx, r11
    rcx = t247;

    // 0x140ad4223: add r9, qword ptr [rbp - 8]
    r9 = t248;

    // 0x140ad4227: add r9, r14
    r9 = v7875;

    // 0x140ad422a: add r9, rax
    r9 = v7883;

    // 0x140ad422d: add r9, rcx
    r9 = v7891;

    // 0x140ad423a: add rax, r9
    rax = t249;

    // 0x140ad423d: add rax, qword ptr [rbp - 0x60]
    rax = t250;

    // 0x140ad4248: pop rbp
    rbp = v2057;

    // 0x1404686d9: mov rsp, r12
    rsp = v7436;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6848;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6861;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6534;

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
    r9 = v7047;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7428;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7467;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7492;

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
    rbx = v7511;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7538;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7677;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404686e9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t251;
    *(uint8_t*)0x7fff001fee4e = t252;
    *(uint8_t*)0x7fff001fee4d = t253;
    *(uint8_t*)0x7fff001fee4c = t254;
    *(uint8_t*)0x7fff001fee4b = t255;
    *(uint8_t*)0x7fff001fee4a = t256;
    *(uint8_t*)0x7fff001fee49 = t257;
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
    *(uint8_t*)0x7fff001fee77 = t258;
    *(uint8_t*)0x7fff001fee76 = t259;
    *(uint8_t*)0x7fff001fee75 = t260;
    *(uint8_t*)0x7fff001fee74 = t261;
    *(uint8_t*)0x7fff001fee73 = t262;
    *(uint8_t*)0x7fff001fee72 = t263;
    *(uint8_t*)0x7fff001fee71 = t264;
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
    *(uint8_t*)0x7fff001fee97 = t265;
    *(uint8_t*)0x7fff001fee96 = t266;
    *(uint8_t*)0x7fff001fee95 = t267;
    *(uint8_t*)0x7fff001fee94 = t268;
    *(uint8_t*)0x7fff001fee93 = t269;
    *(uint8_t*)0x7fff001fee92 = t270;
    *(uint8_t*)0x7fff001fee91 = t271;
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
    *(uint8_t*)0x7fff001feecf = t272;
    *(uint8_t*)0x7fff001feece = t273;
    *(uint8_t*)0x7fff001feecd = t274;
    *(uint8_t*)0x7fff001feecc = t275;
    *(uint8_t*)0x7fff001feecb = t276;
    *(uint8_t*)0x7fff001feeca = t277;
    *(uint8_t*)0x7fff001feec9 = t278;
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
    *(uint8_t*)0x7fff001fee27 = t279;
    *(uint8_t*)0x7fff001fee26 = t280;
    *(uint8_t*)0x7fff001fee25 = t281;
    *(uint8_t*)0x7fff001fee24 = t282;
    *(uint8_t*)0x7fff001fee23 = t283;
    *(uint8_t*)0x7fff001fee22 = t284;
    *(uint8_t*)0x7fff001fee21 = t285;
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
    *(uint8_t*)0x7fff001fef2f = t286;
    *(uint8_t*)0x7fff001fef2e = t287;
    *(uint8_t*)0x7fff001fef2d = t288;
    *(uint8_t*)0x7fff001fef2c = t289;
    *(uint8_t*)0x7fff001fef2b = t290;
    *(uint8_t*)0x7fff001fef2a = t291;
    *(uint8_t*)0x7fff001fef29 = t292;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t293;
    *(uint8_t*)0x7fff001fef3e = t294;
    *(uint8_t*)0x7fff001fef3d = t295;
    *(uint8_t*)0x7fff001fef3c = t296;
    *(uint8_t*)0x7fff001fef3b = t297;
    *(uint8_t*)0x7fff001fef3a = t298;
    *(uint8_t*)0x7fff001fef39 = t299;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t300;
    *(uint8_t*)0x7fff001fef46 = t301;
    *(uint8_t*)0x7fff001fef45 = t302;
    *(uint8_t*)0x7fff001fef44 = t303;
    *(uint8_t*)0x7fff001fef43 = t304;
    *(uint8_t*)0x7fff001fef42 = t305;
    *(uint8_t*)0x7fff001fef41 = t306;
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
    *(uint8_t*)0x7fff001fef67 = t307;
    *(uint8_t*)0x7fff001fef66 = t308;
    *(uint8_t*)0x7fff001fef65 = t309;
    *(uint8_t*)0x7fff001fef64 = t310;
    *(uint8_t*)0x7fff001fef63 = t311;
    *(uint8_t*)0x7fff001fef62 = t312;
    *(uint8_t*)0x7fff001fef61 = t313;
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
    *(uint8_t*)0x7fff001fef97 = t314;
    *(uint8_t*)0x7fff001fef96 = t315;
    *(uint8_t*)0x7fff001fef95 = t316;
    *(uint8_t*)0x7fff001fef94 = t317;
    *(uint8_t*)0x7fff001fef93 = t318;
    *(uint8_t*)0x7fff001fef92 = t319;
    *(uint8_t*)0x7fff001fef91 = t320;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t321;
    *(uint8_t*)0x7fff001fef9e = t322;
    *(uint8_t*)0x7fff001fef9d = t323;
    *(uint8_t*)0x7fff001fef9c = t324;
    *(uint8_t*)0x7fff001fef9b = t325;
    *(uint8_t*)0x7fff001fef9a = t326;
    *(uint8_t*)0x7fff001fef99 = t327;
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
    *(uint8_t*)0x7fff001fefb7 = t328;
    *(uint8_t*)0x7fff001fefb6 = t329;
    *(uint8_t*)0x7fff001fefb5 = t330;
    *(uint8_t*)0x7fff001fefb4 = t331;
    *(uint8_t*)0x7fff001fefb3 = t332;
    *(uint8_t*)0x7fff001fefb2 = t333;
    *(uint8_t*)0x7fff001fefb1 = t334;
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

    // 0x140397f39: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142775286: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142775297: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ad321d: push rbp
    *(uint8_t*)0x7fff001fee37 = t307;
    *(uint8_t*)0x7fff001fee36 = t308;
    *(uint8_t*)0x7fff001fee35 = t309;
    *(uint8_t*)0x7fff001fee34 = t310;
    *(uint8_t*)0x7fff001fee33 = t311;
    *(uint8_t*)0x7fff001fee32 = t312;
    *(uint8_t*)0x7fff001fee31 = t313;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ad324f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x140ad3253: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x140ad327c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9a86749692de1e9a;

    // 0x140ad3285: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2876;

    // 0x140ad3291: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t335;
    *(uint8_t*)0x7fff001fed86 = t336;
    *(uint8_t*)0x7fff001fed85 = t337;
    *(uint8_t*)0x7fff001fed84 = t338;
    *(uint8_t*)0x7fff001fed83 = t339;
    *(uint8_t*)0x7fff001fed82 = t340;
    *(uint8_t*)0x7fff001fed81 = t341;
    *(uint64_t*)0x7fff001fed80 = v2891;

    // 0x140ad32a4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xed8ed38778f4a2ba;

    // 0x140ad32aa: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2921;

    // 0x140ad32bb: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xed8ed38778f4a2b9;

    // 0x140ad32c8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2955;

    // 0x140ad330f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3035;

    // 0x140ad3366: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t342;
    *(uint8_t*)0x7fff001fed66 = t343;
    *(uint8_t*)0x7fff001fed65 = t344;
    *(uint8_t*)0x7fff001fed64 = t345;
    *(uint8_t*)0x7fff001fed63 = t346;
    *(uint8_t*)0x7fff001fed62 = t347;
    *(uint8_t*)0x7fff001fed61 = t348;
    *(uint64_t*)0x7fff001fed60 = v2997;

    // 0x140ad338f: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t349;
    *(uint8_t*)0x7fff001fedc6 = t350;
    *(uint8_t*)0x7fff001fedc5 = t351;
    *(uint8_t*)0x7fff001fedc4 = t352;
    *(uint8_t*)0x7fff001fedc3 = t353;
    *(uint8_t*)0x7fff001fedc2 = t354;
    *(uint8_t*)0x7fff001fedc1 = t355;
    *(uint64_t*)0x7fff001fedc0 = v3065;

    // 0x140ad33e6: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3306;

    // 0x140ad3427: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x140ad3461: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t356;
    *(uint8_t*)0x7fff001fede6 = t357;
    *(uint8_t*)0x7fff001fede5 = t358;
    *(uint8_t*)0x7fff001fede4 = t359;
    *(uint8_t*)0x7fff001fede3 = t360;
    *(uint8_t*)0x7fff001fede2 = t361;
    *(uint8_t*)0x7fff001fede1 = t362;
    *(uint64_t*)0x7fff001fede0 = v3325;

    // 0x140ad3494: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t363;
    *(uint8_t*)0x7fff001fedd6 = t364;
    *(uint8_t*)0x7fff001fedd5 = t365;
    *(uint8_t*)0x7fff001fedd4 = t366;
    *(uint8_t*)0x7fff001fedd3 = t367;
    *(uint8_t*)0x7fff001fedd2 = t368;
    *(uint8_t*)0x7fff001fedd1 = t369;
    *(uint64_t*)0x7fff001fedd0 = v3432;

    // 0x140ad34f5: cmp r13, rcx
    *(bytes<0>*)<sym> = t370;

    // 0x140ad3509: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3644;

    // 0x140ad3513: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t371;
    *(uint8_t*)0x7fff001fed2e = t372;
    *(uint8_t*)0x7fff001fed2d = t373;
    *(uint8_t*)0x7fff001fed2c = t374;
    *(uint8_t*)0x7fff001fed2b = t375;
    *(uint8_t*)0x7fff001fed2a = t376;
    *(uint8_t*)0x7fff001fed29 = t377;
    *(uint64_t*)0x7fff001fed28 = v3662;

    // 0x140ad351d: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v3680;

    // 0x140ad3528: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3700;

    // 0x140ad3538: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3715;

    // 0x140ad3542: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3735;

    // 0x140ad354f: movzx ecx, r8b
    *(bytes<0>*)<sym> = t378;
    *(bytes<0>*)<sym> = t379;

    // 0x140ad3556: and r8d, ecx
    *(bytes<0>*)<sym> = t380;

    // 0x140ad355c: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t381;
    *(uint8_t*)0x7fff001fed6e = t382;
    *(uint8_t*)0x7fff001fed6d = t383;
    *(uint8_t*)0x7fff001fed6c = t384;
    *(uint8_t*)0x7fff001fed6b = t385;
    *(uint8_t*)0x7fff001fed6a = t386;
    *(uint8_t*)0x7fff001fed69 = t387;
    *(uint64_t*)0x7fff001fed68 = v3783;

    // 0x140ad35b1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3860;

    // 0x140ad35c1: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t388;
    *(uint8_t*)0x7fff001fed16 = t389;
    *(uint8_t*)0x7fff001fed15 = t390;
    *(uint8_t*)0x7fff001fed14 = t391;
    *(uint8_t*)0x7fff001fed13 = t392;
    *(uint8_t*)0x7fff001fed12 = t393;
    *(uint8_t*)0x7fff001fed11 = t394;
    *(uint64_t*)0x7fff001fed10 = v3881;

    // 0x140ad35df: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x3835b8c5441a9bd9;

    // 0x140ad35f2: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x3835b8c5441a9bda;

    // 0x140ad35f8: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3936;

    // 0x140ad360c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x77;
    *(uint8_t*)0x7fff001fedf6 = 0xe1;
    *(uint8_t*)0x7fff001fedf5 = 0x76;
    *(uint8_t*)0x7fff001fedf4 = 0x61;
    *(uint8_t*)0x7fff001fedf3 = 0xd4;
    *(uint8_t*)0x7fff001fedf2 = 0xdc;
    *(uint8_t*)0x7fff001fedf1 = 0xe7;
    *(uint64_t*)0x7fff001fedf0 = v3819;

    // 0x140ad367d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4090;

    // 0x140ad368b: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t395;
    *(uint8_t*)0x7fff001fed1e = t396;
    *(uint8_t*)0x7fff001fed1d = t397;
    *(uint8_t*)0x7fff001fed1c = t398;
    *(uint8_t*)0x7fff001fed1b = t399;
    *(uint8_t*)0x7fff001fed1a = t400;
    *(uint8_t*)0x7fff001fed19 = t401;
    *(uint64_t*)0x7fff001fed18 = v4111;

    // 0x140ad3732: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4322;

    // 0x140ad3736: cmp rdx, rdi
    *(bytes<0>*)<sym> = v4313;

    // 0x140ad373f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad374c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v4386;

    // 0x140ad376b: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4166;

    // 0x140ad378e: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4419;

    // 0x140ad37d1: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v4559;

    // 0x140ad37fb: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4622;

    // 0x140ad3818: cmp rdx, r13
    *(bytes<0>*)<sym> = v4493;

    // 0x140ad382b: cmp r15, r13
    *(bytes<0>*)<sym> = v4550;

    // 0x140ad3846: cmp rcx, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v4640;

    // 0x140ad385d: cmp rcx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad386a: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v4835;

    // 0x140ad39e7: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfc79a3f7663825c6;

    // 0x140ad39f7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5281;

    // 0x140ad3ad0: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5525;

    // 0x140ad3ae1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x10;
    *(uint8_t*)0x7fff001fed96 = 0xf;
    *(uint8_t*)0x7fff001fed95 = 0xa;
    *(uint8_t*)0x7fff001fed94 = 0x93;
    *(uint8_t*)0x7fff001fed93 = 0xd7;
    *(uint8_t*)0x7fff001fed92 = 0x4b;
    *(uint8_t*)0x7fff001fed91 = 0xc2;
    *(uint64_t*)0x7fff001fed90 = v5549;

    // 0x140ad3aec: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t402;
    *(uint8_t*)0x7fff001fee2e = t403;
    *(uint8_t*)0x7fff001fee2d = t404;
    *(uint8_t*)0x7fff001fee2c = t405;
    *(uint8_t*)0x7fff001fee2b = t406;
    *(uint8_t*)0x7fff001fee2a = t407;
    *(uint8_t*)0x7fff001fee29 = t408;
    *(uint64_t*)0x7fff001fee28 = v5562;

    // 0x140ad3b02: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t409;
    *(uint8_t*)0x7fff001fed4e = t410;
    *(uint8_t*)0x7fff001fed4d = t411;
    *(uint8_t*)0x7fff001fed4c = t412;
    *(uint8_t*)0x7fff001fed4b = t413;
    *(uint8_t*)0x7fff001fed4a = t414;
    *(uint8_t*)0x7fff001fed49 = t415;
    *(uint64_t*)0x7fff001fed48 = v5579;

    // 0x140ad3b1b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5596;

    // 0x140ad3b34: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5613;

    // 0x140ad3b4e: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t416;
    *(uint8_t*)0x7fff001fed9e = t417;
    *(uint8_t*)0x7fff001fed9d = t418;
    *(uint8_t*)0x7fff001fed9c = t419;
    *(uint8_t*)0x7fff001fed9b = t420;
    *(uint8_t*)0x7fff001fed9a = t421;
    *(uint8_t*)0x7fff001fed99 = t422;
    *(uint64_t*)0x7fff001fed98 = v5420;

    // 0x140ad3b7b: mov qword ptr [rcx + r13], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v4928;

    // 0x140ad3b96: cmp r14, rcx
    *(bytes<0>*)<sym> = t423;

    // 0x140ad3ba3: movzx ecx, bl
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x140ad3ba6: and r8d, ecx
    *(bytes<0>*)<sym> = t426;

    // 0x140ad3bd8: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t427;
    *(uint8_t*)0x7fff001fee06 = t428;
    *(uint8_t*)0x7fff001fee05 = t429;
    *(uint8_t*)0x7fff001fee04 = t430;
    *(uint8_t*)0x7fff001fee03 = t431;
    *(uint8_t*)0x7fff001fee02 = t432;
    *(uint8_t*)0x7fff001fee01 = t433;
    *(uint64_t*)0x7fff001fee00 = v5798;

    // 0x140ad3c19: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5881;

    // 0x140ad3c21: cmp qword ptr [rbp - 0x108], 0
    *(bytes<0>*)<sym> = v3662;

    // 0x140ad3c6d: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t434;
    *(uint8_t*)0x7fff001fedc6 = t435;
    *(uint8_t*)0x7fff001fedc5 = t436;
    *(uint8_t*)0x7fff001fedc4 = t437;
    *(uint8_t*)0x7fff001fedc3 = t438;
    *(uint8_t*)0x7fff001fedc2 = t439;
    *(uint8_t*)0x7fff001fedc1 = t440;
    *(uint64_t*)0x7fff001fedc0 = v5977;

    // 0x140ad3cb8: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t441;
    *(uint8_t*)0x7fff001fee1e = t442;
    *(uint8_t*)0x7fff001fee1d = t443;
    *(uint8_t*)0x7fff001fee1c = t444;
    *(uint8_t*)0x7fff001fee1b = t445;
    *(uint8_t*)0x7fff001fee1a = t446;
    *(uint8_t*)0x7fff001fee19 = t447;
    *(uint64_t*)0x7fff001fee18 = v6074;

    // 0x140ad3cc0: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5919;

    // 0x140ad3d2f: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t448;
    *(uint8_t*)0x7fff001fee16 = t449;
    *(uint8_t*)0x7fff001fee15 = t450;
    *(uint8_t*)0x7fff001fee14 = t451;
    *(uint8_t*)0x7fff001fee13 = t452;
    *(uint8_t*)0x7fff001fee12 = t453;
    *(uint8_t*)0x7fff001fee11 = t454;
    *(uint64_t*)0x7fff001fee10 = v5848;

    // 0x140ad3d7e: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6337;

    // 0x140ad3d85: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t455;
    *(uint8_t*)0x7fff001fee2e = t456;
    *(uint8_t*)0x7fff001fee2d = t457;
    *(uint8_t*)0x7fff001fee2c = t458;
    *(uint8_t*)0x7fff001fee2b = t459;
    *(uint8_t*)0x7fff001fee2a = t460;
    *(uint8_t*)0x7fff001fee29 = t461;
    *(uint64_t*)0x7fff001fee28 = v6361;

    // 0x140ad3ddd: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t462;
    *(uint8_t*)0x7fff001fedde = t463;
    *(uint8_t*)0x7fff001feddd = t464;
    *(uint8_t*)0x7fff001feddc = t465;
    *(uint8_t*)0x7fff001feddb = t466;
    *(uint8_t*)0x7fff001fedda = t467;
    *(uint8_t*)0x7fff001fedd9 = t468;
    *(uint64_t*)0x7fff001fedd8 = v6499;

    // 0x140ad3e12: or eax, r15d
    *(bytes<0>*)<sym> = t469;

    // 0x140ad3e15: lea r10d, [r14 + r15]
    *(bytes<0>*)<sym> = t469;

    // 0x140ad3e24: mov r9d, r15d
    *(bytes<0>*)<sym> = t469;

    // 0x140ad3e27: and r9d, esi
    *(bytes<0>*)<sym> = t470;

    // 0x140ad3e2a: and edx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x140ad3e40: mov ebx, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x140ad3e42: and ebx, esi
    *(bytes<0>*)<sym> = t473;

    // 0x140ad3e44: lea r15d, [r8 + rcx]
    *(bytes<0>*)<sym> = t472;

    // 0x140ad3e48: or ecx, r8d
    *(bytes<0>*)<sym> = t472;

    // 0x140ad3e4d: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad3e57: cmp r10d, edx
    *(bytes<0>*)<sym> = t474;

    // 0x140ad3e64: and edx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x140ad3e69: sub r15d, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x140ad3e6c: and esi, r15d
    *(bytes<0>*)<sym> = t477;

    // 0x140ad3e84: or r11d, r15d
    *(bytes<0>*)<sym> = t478;

    // 0x140ad3e89: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad3e93: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad3ea3: cmp esi, edx
    *(bytes<0>*)<sym> = t479;

    // 0x140ad3eb7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t480;
    *(uint8_t*)0x7fff001fedd6 = t481;
    *(uint8_t*)0x7fff001fedd5 = t482;
    *(uint8_t*)0x7fff001fedd4 = t483;
    *(uint8_t*)0x7fff001fedd3 = t484;
    *(uint8_t*)0x7fff001fedd2 = t485;
    *(uint8_t*)0x7fff001fedd1 = t486;
    *(uint64_t*)0x7fff001fedd0 = v6822;

    // 0x140ad3ebf: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t480;
    *(uint8_t*)0x7fff001fee46 = t481;
    *(uint8_t*)0x7fff001fee45 = t482;
    *(uint8_t*)0x7fff001fee44 = t483;
    *(uint8_t*)0x7fff001fee43 = t484;
    *(uint8_t*)0x7fff001fee42 = t485;
    *(uint8_t*)0x7fff001fee41 = t486;
    *(uint64_t*)0x7fff001fee40 = v6822;

    // 0x140ad3ec6: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t487;
    *(uint8_t*)0x7fff001fee4e = t488;
    *(uint8_t*)0x7fff001fee4d = t489;
    *(uint8_t*)0x7fff001fee4c = t490;
    *(uint8_t*)0x7fff001fee4b = t491;
    *(uint8_t*)0x7fff001fee4a = t492;
    *(uint8_t*)0x7fff001fee49 = t493;
    *(uint64_t*)0x7fff001fee48 = v6848;

    // 0x140ad3ece: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t494;
    *(uint8_t*)0x7fff001fee76 = t495;
    *(uint8_t*)0x7fff001fee75 = t496;
    *(uint8_t*)0x7fff001fee74 = t497;
    *(uint8_t*)0x7fff001fee73 = t498;
    *(uint8_t*)0x7fff001fee72 = t499;
    *(uint8_t*)0x7fff001fee71 = t500;
    *(uint64_t*)0x7fff001fee70 = v6861;

    // 0x140ad3ed2: mov qword ptr [rdx + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t501;
    *(uint8_t*)0x7fff001fee8e = t502;
    *(uint8_t*)0x7fff001fee8d = t503;
    *(uint8_t*)0x7fff001fee8c = t504;
    *(uint8_t*)0x7fff001fee8b = t505;
    *(uint8_t*)0x7fff001fee8a = t506;
    *(uint8_t*)0x7fff001fee89 = t507;
    *(uint64_t*)0x7fff001fee88 = v6534;

    // 0x140ad3edc: add ecx, r9d
    *(bytes<0>*)<sym> = t508;

    // 0x140ad3edf: neg ecx
    *(bytes<0>*)<sym> = t509;

    // 0x140ad3ee3: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t510;

    // 0x140ad3eec: and edx, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x140ad3eef: or edx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x140ad3ef1: add edx, r11d
    *(bytes<0>*)<sym> = t513;

    // 0x140ad3ef4: add r14d, r15d
    *(bytes<0>*)<sym> = t478;

    // 0x140ad3efa: sub r14d, edx
    *(bytes<0>*)<sym> = t514;

    // 0x140ad3f2a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7015;

    // 0x140ad3f3f: mov qword ptr [rsi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t515;
    *(uint8_t*)0x7fff001fef2e = t516;
    *(uint8_t*)0x7fff001fef2d = t517;
    *(uint8_t*)0x7fff001fef2c = t518;
    *(uint8_t*)0x7fff001fef2b = t519;
    *(uint8_t*)0x7fff001fef2a = t520;
    *(uint8_t*)0x7fff001fef29 = t521;
    *(uint64_t*)0x7fff001fef28 = v7047;

    // 0x140ad3fb9: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t522;
    *(uint8_t*)0x7fff001fede6 = t523;
    *(uint8_t*)0x7fff001fede5 = t524;
    *(uint8_t*)0x7fff001fede4 = t525;
    *(uint8_t*)0x7fff001fede3 = t526;
    *(uint8_t*)0x7fff001fede2 = t527;
    *(uint8_t*)0x7fff001fede1 = t528;
    *(uint64_t*)0x7fff001fede0 = v7179;

    // 0x140ad3fc4: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7200;

    // 0x140ad4040: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t529;
    *(uint8_t*)0x7fff001fee2e = t530;
    *(uint8_t*)0x7fff001fee2d = t531;
    *(uint8_t*)0x7fff001fee2c = t532;
    *(uint8_t*)0x7fff001fee2b = t533;
    *(uint8_t*)0x7fff001fee2a = t534;
    *(uint8_t*)0x7fff001fee29 = t535;
    *(uint64_t*)0x7fff001fee28 = v7310;

    // 0x140ad4098: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t536;
    *(uint8_t*)0x7fff001fef36 = t537;
    *(uint8_t*)0x7fff001fef35 = t538;
    *(uint8_t*)0x7fff001fef34 = t539;
    *(uint8_t*)0x7fff001fef33 = t540;
    *(uint8_t*)0x7fff001fef32 = t541;
    *(uint8_t*)0x7fff001fef31 = t542;
    *(uint64_t*)0x7fff001fef30 = v7428;

    // 0x140ad40ca: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t543;
    *(uint8_t*)0x7fff001fef3e = t544;
    *(uint8_t*)0x7fff001fef3d = t545;
    *(uint8_t*)0x7fff001fef3c = t546;
    *(uint8_t*)0x7fff001fef3b = t547;
    *(uint8_t*)0x7fff001fef3a = t548;
    *(uint8_t*)0x7fff001fef39 = t549;
    *(uint64_t*)0x7fff001fef38 = v7467;

    // 0x140ad40ef: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t550;
    *(uint8_t*)0x7fff001fef46 = t551;
    *(uint8_t*)0x7fff001fef45 = t552;
    *(uint8_t*)0x7fff001fef44 = t553;
    *(uint8_t*)0x7fff001fef43 = t554;
    *(uint8_t*)0x7fff001fef42 = t555;
    *(uint8_t*)0x7fff001fef41 = t556;
    *(uint64_t*)0x7fff001fef40 = v7492;

    // 0x140ad40fe: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t557;
    *(uint8_t*)0x7fff001fef96 = t558;
    *(uint8_t*)0x7fff001fef95 = t559;
    *(uint8_t*)0x7fff001fef94 = t560;
    *(uint8_t*)0x7fff001fef93 = t561;
    *(uint8_t*)0x7fff001fef92 = t562;
    *(uint8_t*)0x7fff001fef91 = t563;
    *(uint64_t*)0x7fff001fef90 = v7511;

    // 0x140ad4118: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t564;
    *(uint8_t*)0x7fff001fef9e = t565;
    *(uint8_t*)0x7fff001fef9d = t566;
    *(uint8_t*)0x7fff001fef9c = t567;
    *(uint8_t*)0x7fff001fef9b = t568;
    *(uint8_t*)0x7fff001fef9a = t569;
    *(uint8_t*)0x7fff001fef99 = t570;
    *(uint64_t*)0x7fff001fef98 = v7538;

    // 0x140ad417b: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t571;
    *(uint8_t*)0x7fff001fefb6 = t572;
    *(uint8_t*)0x7fff001fefb5 = t573;
    *(uint8_t*)0x7fff001fefb4 = t574;
    *(uint8_t*)0x7fff001fefb3 = t575;
    *(uint8_t*)0x7fff001fefb2 = t576;
    *(uint8_t*)0x7fff001fefb1 = t577;
    *(uint64_t*)0x7fff001fefb0 = v7677;

    // 0x140ad41cc: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t578;
    *(uint8_t*)0x7fff001fefde = t579;
    *(uint8_t*)0x7fff001fefdd = t580;
    *(uint8_t*)0x7fff001fefdc = t581;
    *(uint8_t*)0x7fff001fefdb = t582;
    *(uint8_t*)0x7fff001fefda = t583;
    *(uint8_t*)0x7fff001fefd9 = t584;
    *(uint64_t*)0x7fff001fefd8 = v7773;

    // 0x140ad4204: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0x8f;
    *(uint64_t*)0x7fff001fefe0 = v7826;

    // 0x1404686dc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x86;
    *(uint64_t*)0x7fff001fee38 = 0x1404686e1;

    // 0x1404686e9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x86;
    *(uint64_t*)0x7fff001feff8 = 0x1404686ed;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t585;
    *(uint8_t*)0x600000000400 = t585;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t586;
    *(uint8_t*)0x600000000400 = t586;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t587;
    *(uint8_t*)0x600000000400 = t587;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t588;
    *(uint8_t*)0x600000000400 = t588;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t589;
    *(uint8_t*)0x600000000400 = t589;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t590;
    *(uint8_t*)0x600000000400 = t590;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t591;
    *(uint8_t*)0x600000000400 = t591;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t592;
    *(uint8_t*)0x600000000400 = t592;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t593;
    *(uint8_t*)0x600000000400 = t593;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t594;
    *(uint8_t*)0x600000000400 = t594;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t595;
    *(uint8_t*)0x600000000400 = t595;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t596;
    *(uint8_t*)0x600000000400 = t596;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t597;
    *(uint8_t*)0x600000000400 = t597;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t598;
    *(uint8_t*)0x600000000400 = t598;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t599;
    *(uint8_t*)0x600000000400 = t599;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t600;
    *(uint8_t*)0x600000000400 = t600;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t601;
    *(uint8_t*)0x600000000400 = t601;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t602;
    *(uint8_t*)0x600000000400 = t602;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t603;
    *(uint8_t*)0x600000000400 = t603;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t604;
    *(uint8_t*)0x600000000400 = t604;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t605;
    *(uint8_t*)0x600000000400 = t605;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t606;
    *(uint8_t*)0x600000000400 = t606;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t607;
    *(uint8_t*)0x600000000400 = t607;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t608;
    *(uint8_t*)0x600000000400 = t608;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t609;
    *(uint8_t*)0x600000000400 = t609;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t610;
    *(uint8_t*)0x600000000400 = t610;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t611;
    *(uint8_t*)0x600000000400 = t611;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t612;
    *(uint8_t*)0x600000000400 = t612;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t613;
    *(uint8_t*)0x600000000400 = t613;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t614;
    *(uint8_t*)0x600000000400 = t614;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t615;
    *(uint8_t*)0x600000000400 = t615;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t616;
    *(uint8_t*)0x600000000400 = t616;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t617;
    *(uint8_t*)0x600000000400 = t617;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t618;
    *(uint8_t*)0x600000000400 = t618;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t619;
    *(uint8_t*)0x600000000400 = t619;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t620;
    *(uint8_t*)0x600000000400 = t620;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t621;
    *(uint8_t*)0x600000000400 = t621;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t622;
    *(uint8_t*)0x600000000400 = t622;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t623;
    *(uint8_t*)0x600000000400 = t623;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t624;
    *(uint8_t*)0x600000000400 = t624;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t625;
    *(uint8_t*)0x600000000400 = t625;

    // 0x600000000452: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t626;
    *(uint8_t*)0x600000000400 = t626;
```
