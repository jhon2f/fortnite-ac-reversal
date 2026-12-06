# Devirtualized pseudocode — chain driver_1404372a0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404372a0` |
| seed | `0xce1ff29285454cef` |
| insns_emulated | `3970` |
| expected_insns | `1318` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb9146189b3632023` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1235 |
| raw mem_writes | 6510 |
| stmts after lifting | 2649 |
| constant-only writes before fold | 1418 |
| constant-only writes after fold  | 1418 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 821 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xb9146189b3630be7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb9146189b3632025
```

## CSE common sub-expressions

```
    t1 = (v2960 ^ v2958)
    t2 = (v2962 * v2958)
    t3 = (v2973 >> 0x3c)
    t4 = (v2982 >> 0x20)
    t5 = (v2984 >> (zext<64>(extract<7:0>(v2975)) & 0x3f))
    t6 = (v2991 ^ v2969)
    t7 = (v3006 * v2958)
    t8 = (v3019 ^ v3017)
    t9 = (v3021 * v3017)
   t10 = (v3032 >> 0x3c)
   t11 = (v3041 >> 0x20)
   t12 = (v3043 >> (zext<64>(extract<7:0>(v3034)) & 0x3f))
   t13 = (v3050 ^ v3028)
   t14 = (v3057 * v3017)
   t15 = (v3064 ^ v3013)
   t16 = (v3077 ^ v3068)
   t17 = (v3088 ^ v3086)
   t18 = (v3103 * v3086)
   t19 = (v3114 >> 0x3c)
   t20 = (v3123 >> 0x20)
   t21 = (v3125 >> (zext<64>(extract<7:0>(v3116)) & 0x3f))
   t22 = (v3132 ^ v3110)
   t23 = (v3139 * v3086)
   t24 = (v3146 ^ v3075)
   t25 = (v3168 ^ v3150)
   t26 = (v3170 | v3079)
   t27 = concat(0x0, ((v3189 == 1) ? 0x1 : 0x0))
   t28 = (v3195 ^ v3193)
   t29 = (v3197 * v3193)
   t30 = (v3208 >> 0x3c)
   t31 = (v3217 >> 0x20)
   t32 = (v3219 >> (zext<64>(extract<7:0>(v3210)) & 0x3f))
   t33 = (v3226 ^ v3204)
   t34 = (v3233 * v3193)
   t35 = (v3240 ^ v3075)
   t36 = concat(0x0, ((v3259 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3265)
   t38 = (v3297 ^ v3335)
   t39 = (v3366 * v3348)
   t40 = (v3368 + 0x600000000400)
   t41 = (v3327 ^ v3335)
   t42 = (v3409 * v3391)
   t43 = (v3411 + v2057)
   t44 = (v3434 * v3273)
   t45 = (v3436 + v2390)
   t46 = (v3552 - v3524)
   t47 = (v3554 - v3545)
   t48 = (v3629 + v3573)
   t49 = (v3524 - v2807)
   t50 = (v3932 + v3545)
   t51 = (v3956 + v3948)
   t52 = (v4652 - v4682)
   t53 = (v5224 ^ v3335)
   t54 = (v5232 - v5206)
   t55 = (v5294 * v3472)
   t56 = zext<?>(v5300)
   t57 = zext<?>(v5303)
   t58 = zext<?>(v5318)
   t59 = zext<?>(v5323)
   t60 = (v5351 >> 0x1b)
   t61 = zext<?>(v5371)
   t62 = zext<?>(v5385)
   t63 = concat(0x0, (((~(v5411) & ~(v5415)) == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v5419)
   t65 = (v5422 << 0x1b)
   t66 = (v5324 | v5432)
   t67 = zext<?>(v5446)
   t68 = (v5465 >> 0x36)
   t69 = concat(0x0, (((~(v5494) & ~(v5498)) == 1) ? 0x1 : 0x0))
   t70 = concat(0x0, ((v5514 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v5518)
   t72 = zext<?>(v5526)
   t73 = zext<?>(v5534)
   t74 = (v5543 << 0x36)
   t75 = (v5439 & v5558)
   t76 = (v5560 | v5551)
   t77 = (v5574 - v5567)
   t78 = (v5567 - v5584)
   t79 = (v5610 ^ v5608)
   t80 = (v5612 * v5608)
   t81 = (v5623 >> 0x3c)
   t82 = (v5632 >> 0x20)
   t83 = (v5634 >> (zext<64>(extract<7:0>(v5625)) & 0x3f))
   t84 = (v5641 ^ v5619)
   t85 = (v5648 * v5608)
   t86 = (v5655 ^ v3075)
   t87 = (v5666 + v5659)
   t88 = (v5668 * v3266)
   t89 = (v5906 - v5865)
   t90 = (v6131 - v6123)
   t91 = (v6141 + v6133)
   t92 = (v6211 - v6233)
   t93 = (v6289 + v6241)
   t94 = (v6487 - v6474)
   t95 = (v6691 - v6233)
   t96 = (v6757 + v6709)
   t97 = (v6805 - v6233)
   t98 = (v6856 + v6848)
   t99 = (v6866 + v3459)
  t100 = (v6884 + v6909)
  t101 = (v6940 - v6938)
  t102 = (v6950 * v6942)
  t103 = (v6938 + v6952)
  t104 = -(v6956)
  t105 = (v6942 - v6980)
  t106 = zext<?>(v7020)
  t107 = zext<?>(v7025)
  t108 = concat(0x0, (((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v7052)
  t110 = zext<?>(v7063)
  t111 = (v7064 << 0x1b)
  t112 = (v7026 | v7074)
  t113 = zext<?>(v7088)
  t114 = concat(extract<63:8>(v7089), (((~(v7098) & ~(v7102)) == 1) ? 0x1 : 0x0))
  t115 = concat(0x0, ((((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0) | (((~(v7098) & ~(v7102)) == 1) ? 0x1 : 0x0)))
  t116 = zext<?>(v7114)
  t117 = zext<?>(v7119)
  t118 = zext<?>(v7128)
  t119 = (v7129 << 0x36)
  t120 = (v7081 & v7143)
  t121 = (v7145 | v7136)
  t122 = (v7159 * v7152)
  t123 = (v7161 - v6956)
  t124 = (v7018 - v6956)
  t125 = (v7312 * v3348)
  t126 = concat(extract<63:8>(v7293), 0xd0)
  t127 = concat(extract<63:8>(v7293), 0xd1)
  t128 = (v7390 + v7314)
  t129 = (v7435 - v7428)
  t130 = (v7445 + v7437)
  t131 = (v7457 + v7465)
  t132 = (v7627 + v7676)
  t133 = (v7678 * v7658)
  t134 = (v7684 * v7676)
  t135 = zext<?>(v7690)
  t136 = zext<?>(v7695)
  t137 = zext<?>(v7703)
  t138 = zext<?>(v7706)
  t139 = (v7714 >> 0x1b)
  t140 = zext<?>(v7723)
  t141 = zext<?>(v7726)
  t142 = concat(0x0, (((~(v7754) & ~(v7758)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v7762)
  t144 = zext<?>(v7771)
  t145 = (v7772 << 0x1b)
  t146 = (v7707 | v7782)
  t147 = (v7686 >> 0x36)
  t148 = zext<?>(v7810)
  t149 = zext<?>(v7819)
  t150 = concat(0x0, (((~(v7836) & ~(v7840)) == 1) ? 0x1 : 0x0))
  t151 = concat(0x0, ((v7856 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v7860)
  t153 = zext<?>(v7868)
  t154 = zext<?>(v7876)
  t155 = (v7877 << 0x36)
  t156 = (v7789 & v7892)
  t157 = (v7894 | v7885)
  t158 = (v7908 * v7901)
  t159 = (v7914 * v7676)
  t160 = (v7627 - v7680)
  t161 = (v7910 + v7920)
  t162 = (v7916 + v7920)
  t163 = (v7680 + v7618)
  t164 = (v7972 + v7964)
  t165 = (v8005 * v5232)
  t166 = (v8023 * v3266)
  t167 = (v8013 + v8025)
  t168 = (v8007 - v8029)
  t169 = (v8015 - v8049)
  t170 = (v8255 - v8029)
  t171 = -(v8387)
  t172 = (v8673 - v8029)
  t173 = concat(extract<63:8>(v8829), 0x0)
  t174 = concat(extract<63:8>(v8829), 0x1)
  t175 = (v8999 * v3266)
  t176 = (v9005 + v9001)
  t177 = (v9027 + v9019)
  t178 = (v9049 + v9041)
  t179 = (v9063 + v9071)
  t180 = (v9073 + 0x27c98)
  t181 = (v9112 + v9104)
  t182 = (v9146 * v9126)
  t183 = (v9189 * v3391)
  t184 = (v9199 + v9191)
  t185 = (v9233 - v9226)
  t186 = (v9243 + v9235)
  t187 = (v9255 * v9245)
  t188 = (v9268 + v9262)
  t189 = (v9304 - v9297)
  t190 = (v9314 + v9306)
  t191 = (v9330 + v9324)
  t192 = (v9493 + v9485)
  t193 = (v9547 + v6919)
  t194 = (v9563 + v9555)
  t195 = extract<63:56>(v2048)
  t196 = extract<55:48>(v2048)
  t197 = extract<47:40>(v2048)
  t198 = extract<39:32>(v2048)
  t199 = extract<31:24>(v2048)
  t200 = extract<23:16>(v2048)
  t201 = extract<15:8>(v2048)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2054)
  t210 = extract<55:48>(v2054)
  t211 = extract<47:40>(v2054)
  t212 = extract<39:32>(v2054)
  t213 = extract<31:24>(v2054)
  t214 = extract<23:16>(v2054)
  t215 = extract<15:8>(v2054)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2056)
  t224 = extract<55:48>(v2056)
  t225 = extract<47:40>(v2056)
  t226 = extract<39:32>(v2056)
  t227 = extract<31:24>(v2056)
  t228 = extract<23:16>(v2056)
  t229 = extract<15:8>(v2056)
  t230 = extract<63:56>(v2051)
  t231 = extract<55:48>(v2051)
  t232 = extract<47:40>(v2051)
  t233 = extract<39:32>(v2051)
  t234 = extract<31:24>(v2051)
  t235 = extract<23:16>(v2051)
  t236 = extract<15:8>(v2051)
  t237 = extract<63:56>(v2053)
  t238 = extract<55:48>(v2053)
  t239 = extract<47:40>(v2053)
  t240 = extract<39:32>(v2053)
  t241 = extract<31:24>(v2053)
  t242 = extract<23:16>(v2053)
  t243 = extract<15:8>(v2053)
  t244 = extract<63:56>(v2055)
  t245 = extract<55:48>(v2055)
  t246 = extract<47:40>(v2055)
  t247 = extract<39:32>(v2055)
  t248 = extract<31:24>(v2055)
  t249 = extract<23:16>(v2055)
  t250 = extract<15:8>(v2055)
  t251 = extract<63:56>(v2057)
  t252 = extract<55:48>(v2057)
  t253 = extract<47:40>(v2057)
  t254 = extract<39:32>(v2057)
  t255 = extract<31:24>(v2057)
  t256 = extract<23:16>(v2057)
  t257 = extract<15:8>(v2057)
  t258 = extract<63:56>(v2403)
  t259 = extract<55:48>(v2403)
  t260 = extract<47:40>(v2403)
  t261 = extract<39:32>(v2403)
  t262 = extract<31:24>(v2403)
  t263 = extract<23:16>(v2403)
  t264 = extract<15:8>(v2403)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = extract<63:56>(v2794)
  t280 = extract<55:48>(v2794)
  t281 = extract<47:40>(v2794)
  t282 = extract<39:32>(v2794)
  t283 = extract<31:24>(v2794)
  t284 = extract<23:16>(v2794)
  t285 = extract<15:8>(v2794)
  t286 = extract<63:56>(v3075)
  t287 = extract<55:48>(v3075)
  t288 = extract<47:40>(v3075)
  t289 = extract<39:32>(v3075)
  t290 = extract<31:24>(v3075)
  t291 = extract<23:16>(v3075)
  t292 = extract<15:8>(v3075)
  t293 = (v3244 - v3251)
  t294 = (extract<31:0>(v3263) & extract<31:0>(v3191))
  t295 = extract<63:56>(v3266)
  t296 = extract<55:48>(v3266)
  t297 = extract<47:40>(v3266)
  t298 = extract<39:32>(v3266)
  t299 = extract<31:24>(v3265)
  t300 = extract<23:16>(v3265)
  t301 = extract<15:8>(v3265)
  t302 = extract<63:56>(v3335)
  t303 = extract<55:48>(v3335)
  t304 = extract<47:40>(v3335)
  t305 = extract<39:32>(v3335)
  t306 = extract<31:24>(v3335)
  t307 = extract<23:16>(v3335)
  t308 = extract<15:8>(v3335)
  t309 = extract<63:56>(v3348)
  t310 = extract<55:48>(v3348)
  t311 = extract<47:40>(v3348)
  t312 = extract<39:32>(v3348)
  t313 = extract<31:24>(v3348)
  t314 = extract<23:16>(v3348)
  t315 = extract<15:8>(v3348)
  t316 = extract<63:56>(v3372)
  t317 = extract<55:48>(v3372)
  t318 = extract<47:40>(v3372)
  t319 = extract<39:32>(v3372)
  t320 = extract<31:24>(v3372)
  t321 = extract<23:16>(v3372)
  t322 = extract<15:8>(v3372)
  t323 = extract<63:56>(v3391)
  t324 = extract<55:48>(v3391)
  t325 = extract<47:40>(v3391)
  t326 = extract<39:32>(v3391)
  t327 = extract<31:24>(v3391)
  t328 = extract<23:16>(v3391)
  t329 = extract<15:8>(v3391)
  t330 = extract<63:56>(v3415)
  t331 = extract<55:48>(v3415)
  t332 = extract<47:40>(v3415)
  t333 = extract<39:32>(v3415)
  t334 = extract<31:24>(v3415)
  t335 = extract<23:16>(v3415)
  t336 = extract<15:8>(v3415)
  t337 = extract<63:56>(v3440)
  t338 = extract<55:48>(v3440)
  t339 = extract<47:40>(v3440)
  t340 = extract<39:32>(v3440)
  t341 = extract<31:24>(v3440)
  t342 = extract<23:16>(v3440)
  t343 = extract<15:8>(v3440)
  t344 = extract<63:56>(v3472)
  t345 = extract<55:48>(v3472)
  t346 = extract<47:40>(v3472)
  t347 = extract<39:32>(v3472)
  t348 = extract<31:24>(v3472)
  t349 = extract<23:16>(v3472)
  t350 = extract<15:8>(v3472)
  t351 = extract<63:56>(v3485)
  t352 = extract<55:48>(v3485)
  t353 = extract<47:40>(v3485)
  t354 = extract<39:32>(v3485)
  t355 = extract<31:24>(v3485)
  t356 = extract<23:16>(v3485)
  t357 = extract<15:8>(v3485)
  t358 = extract<63:56>(v3498)
  t359 = extract<55:48>(v3498)
  t360 = extract<47:40>(v3498)
  t361 = extract<39:32>(v3498)
  t362 = extract<31:24>(v3498)
  t363 = extract<23:16>(v3498)
  t364 = extract<15:8>(v3498)
  t365 = extract<63:56>(v3526)
  t366 = extract<55:48>(v3526)
  t367 = extract<47:40>(v3526)
  t368 = extract<39:32>(v3526)
  t369 = extract<31:24>(v3526)
  t370 = extract<23:16>(v3526)
  t371 = extract<15:8>(v3526)
  t372 = extract<63:56>(v3524)
  t373 = extract<55:48>(v3524)
  t374 = extract<47:40>(v3524)
  t375 = extract<39:32>(v3524)
  t376 = extract<31:24>(v3524)
  t377 = extract<23:16>(v3524)
  t378 = extract<15:8>(v3524)
  t379 = extract<63:56>(v4704)
  t380 = extract<55:48>(v4704)
  t381 = extract<47:40>(v4704)
  t382 = extract<39:32>(v4704)
  t383 = extract<31:24>(v4704)
  t384 = extract<23:16>(v4704)
  t385 = extract<15:8>(v4704)
  t386 = extract<63:56>(v5232)
  t387 = extract<55:48>(v5232)
  t388 = extract<47:40>(v5232)
  t389 = extract<39:32>(v5232)
  t390 = extract<31:24>(v5232)
  t391 = extract<23:16>(v5232)
  t392 = extract<15:8>(v5232)
  t393 = extract<31:0>(v5296)
  t394 = (v5300 & 0x7ffffff)
  t395 = extract<31:24>(v5303)
  t396 = extract<23:16>(v5303)
  t397 = extract<15:8>(v5303)
  t398 = (v5318 & 0x7ffffff)
  t399 = extract<63:56>(v5321)
  t400 = extract<55:48>(v5321)
  t401 = extract<47:40>(v5321)
  t402 = extract<39:32>(v5321)
  t403 = extract<31:24>(v5321)
  t404 = extract<23:16>(v5321)
  t405 = extract<15:8>(v5321)
  t406 = extract<31:0>(v5364)
  t407 = extract<63:56>(v5364)
  t408 = extract<55:48>(v5364)
  t409 = extract<47:40>(v5364)
  t410 = extract<39:32>(v5364)
  t411 = extract<31:24>(v5364)
  t412 = extract<23:16>(v5364)
  t413 = extract<15:8>(v5364)
  t414 = (v5371 & 0x7ffffff)
  t415 = extract<31:24>(v5385)
  t416 = extract<23:16>(v5385)
  t417 = extract<15:8>(v5385)
  t418 = -(v5323)
  t419 = extract<31:0>((v5417 + v5364))
  t420 = (v5419 & 0x7ffffff)
  t421 = extract<63:56>(v5467)
  t422 = extract<55:48>(v5467)
  t423 = extract<47:40>(v5467)
  t424 = extract<39:32>(v5467)
  t425 = extract<31:24>(v5467)
  t426 = extract<23:16>(v5467)
  t427 = extract<15:8>(v5467)
  t428 = -(v5446)
  t429 = (extract<31:0>(v5516) & extract<31:0>(v5417))
  t430 = (v5518 | extract<31:0>(v5500))
  t431 = (v5526 + extract<31:0>(v5467))
  t432 = extract<63:56>(v6474)
  t433 = extract<55:48>(v6474)
  t434 = extract<47:40>(v6474)
  t435 = extract<39:32>(v6474)
  t436 = extract<31:24>(v6474)
  t437 = extract<23:16>(v6474)
  t438 = extract<15:8>(v6474)
  t439 = extract<63:56>(v6919)
  t440 = extract<55:48>(v6919)
  t441 = extract<47:40>(v6919)
  t442 = extract<39:32>(v6919)
  t443 = extract<31:24>(v6919)
  t444 = extract<23:16>(v6919)
  t445 = extract<15:8>(v6919)
  t446 = extract<31:0>((0x7ffffe8 + v7018))
  t447 = (v7020 & 0x7ffffff)
  t448 = (v5303 - v7025)
  t449 = (extract<31:0>(v7050) + 0x7ffffff)
  t450 = (v7052 + extract<31:0>(v7048))
  t451 = (v7063 & 0x7ffffff)
  t452 = (v5385 - v7088)
  t453 = ((((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0) | (((~(v7098) & ~(v7102)) == 1) ? 0x1 : 0x0))
  t454 = zext<?>(v7113)
  t455 = (v7114 + extract<31:0>(v7117))
  t456 = (v7119 - 0x1)
  t457 = extract<63:56>(v7293)
  t458 = extract<55:48>(v7293)
  t459 = extract<47:40>(v7293)
  t460 = extract<39:32>(v7293)
  t461 = extract<31:24>(v7293)
  t462 = extract<23:16>(v7293)
  t463 = extract<15:8>(v7293)
  t464 = extract<63:56>(v7405)
  t465 = extract<55:48>(v7405)
  t466 = extract<47:40>(v7405)
  t467 = extract<39:32>(v7405)
  t468 = extract<31:24>(v7405)
  t469 = extract<23:16>(v7405)
  t470 = extract<15:8>(v7405)
  t471 = extract<63:56>(v7469)
  t472 = extract<55:48>(v7469)
  t473 = extract<47:40>(v7469)
  t474 = extract<39:32>(v7469)
  t475 = extract<31:24>(v7469)
  t476 = extract<23:16>(v7469)
  t477 = extract<15:8>(v7469)
  t478 = extract<63:56>(v7658)
  t479 = extract<55:48>(v7658)
  t480 = extract<47:40>(v7658)
  t481 = extract<39:32>(v7658)
  t482 = extract<31:0>(v7686)
  t483 = (v7690 & 0x7ffffff)
  t484 = extract<31:0>((v7608 + v7686))
  t485 = (v7703 & 0x7ffffff)
  t486 = extract<31:0>(v7716)
  t487 = (v7723 & 0x7ffffff)
  t488 = (v7695 - v7706)
  t489 = (0xffffffff + extract<31:0>(v7760))
  t490 = (extract<31:0>(v7716) + v7762)
  t491 = (0x3ff + extract<31:0>(v7796))
  t492 = (v7771 & 0x7ffffff)
  t493 = (v7726 - v7819)
  t494 = (v7762 & 0x7ffffff)
  t495 = (extract<31:0>(v7858) & extract<31:0>(v7760))
  t496 = (v7860 | extract<31:0>(v7842))
  t497 = (v7868 + v7810)
  t498 = extract<63:56>(v7986)
  t499 = extract<55:48>(v7986)
  t500 = extract<47:40>(v7986)
  t501 = extract<39:32>(v7986)
  t502 = extract<31:24>(v7986)
  t503 = extract<23:16>(v7986)
  t504 = extract<15:8>(v7986)
  t505 = extract<63:56>(v8029)
  t506 = extract<55:48>(v8029)
  t507 = extract<47:40>(v8029)
  t508 = extract<39:32>(v8029)
  t509 = extract<31:24>(v8029)
  t510 = extract<23:16>(v8029)
  t511 = extract<15:8>(v8029)
  t512 = extract<63:56>(v8777)
  t513 = extract<55:48>(v8777)
  t514 = extract<47:40>(v8777)
  t515 = extract<39:32>(v8777)
  t516 = extract<31:24>(v8777)
  t517 = extract<23:16>(v8777)
  t518 = extract<15:8>(v8777)
  t519 = extract<63:56>(v8790)
  t520 = extract<55:48>(v8790)
  t521 = extract<47:40>(v8790)
  t522 = extract<39:32>(v8790)
  t523 = extract<31:24>(v8790)
  t524 = extract<23:16>(v8790)
  t525 = extract<15:8>(v8790)
  t526 = extract<63:56>(v8803)
  t527 = extract<55:48>(v8803)
  t528 = extract<47:40>(v8803)
  t529 = extract<39:32>(v8803)
  t530 = extract<31:24>(v8803)
  t531 = extract<23:16>(v8803)
  t532 = extract<15:8>(v8803)
  t533 = extract<63:56>(v8816)
  t534 = extract<55:48>(v8816)
  t535 = extract<47:40>(v8816)
  t536 = extract<39:32>(v8816)
  t537 = extract<31:24>(v8816)
  t538 = extract<23:16>(v8816)
  t539 = extract<15:8>(v8816)
  t540 = extract<63:56>(v8829)
  t541 = extract<55:48>(v8829)
  t542 = extract<47:40>(v8829)
  t543 = extract<39:32>(v8829)
  t544 = extract<31:24>(v8829)
  t545 = extract<23:16>(v8829)
  t546 = extract<15:8>(v8829)
  t547 = extract<63:56>(v8721)
  t548 = extract<55:48>(v8721)
  t549 = extract<47:40>(v8721)
  t550 = extract<39:32>(v8721)
  t551 = extract<31:24>(v8721)
  t552 = extract<23:16>(v8721)
  t553 = extract<15:8>(v8721)
  t554 = extract<63:56>(v8882)
  t555 = extract<55:48>(v8882)
  t556 = extract<47:40>(v8882)
  t557 = extract<39:32>(v8882)
  t558 = extract<31:24>(v8882)
  t559 = extract<23:16>(v8882)
  t560 = extract<15:8>(v8882)
  t561 = extract<63:56>(v9170)
  t562 = extract<55:48>(v9170)
  t563 = extract<47:40>(v9170)
  t564 = extract<39:32>(v9170)
  t565 = extract<31:24>(v9170)
  t566 = extract<23:16>(v9170)
  t567 = extract<15:8>(v9170)
  t568 = extract<63:56>(v9203)
  t569 = extract<55:48>(v9203)
  t570 = extract<47:40>(v9203)
  t571 = extract<39:32>(v9203)
  t572 = extract<31:24>(v9203)
  t573 = extract<23:16>(v9203)
  t574 = extract<15:8>(v9203)
  t575 = extract<63:56>(v9276)
  t576 = extract<55:48>(v9276)
  t577 = extract<47:40>(v9276)
  t578 = extract<39:32>(v9276)
  t579 = extract<31:24>(v9276)
  t580 = extract<23:16>(v9276)
  t581 = extract<15:8>(v9276)
  t582 = extract<63:56>(v9338)
  t583 = extract<55:48>(v9338)
  t584 = extract<47:40>(v9338)
  t585 = extract<39:32>(v9338)
  t586 = extract<31:24>(v9338)
  t587 = extract<23:16>(v9338)
  t588 = extract<15:8>(v9338)
  t589 = extract<7:0>(v9633)
  t590 = (0x2 * extract<7:0>(v9633))
  t591 = (0x3 * extract<7:0>(v9633))
  t592 = (0x4 * extract<7:0>(v9633))
  t593 = (0x5 * extract<7:0>(v9633))
  t594 = (0x6 * extract<7:0>(v9633))
  t595 = (0x7 * extract<7:0>(v9633))
  t596 = (0x8 * extract<7:0>(v9633))
  t597 = (0x9 * extract<7:0>(v9633))
  t598 = (0xa * extract<7:0>(v9633))
  t599 = (0xb * extract<7:0>(v9633))
  t600 = (0xc * extract<7:0>(v9633))
  t601 = (0xd * extract<7:0>(v9633))
  t602 = (0xe * extract<7:0>(v9633))
  t603 = (0xf * extract<7:0>(v9633))
  t604 = (0x10 * extract<7:0>(v9633))
  t605 = (0x11 * extract<7:0>(v9633))
  t606 = (0x12 * extract<7:0>(v9633))
  t607 = (0x13 * extract<7:0>(v9633))
  t608 = (0x14 * extract<7:0>(v9633))
  t609 = (0x15 * extract<7:0>(v9633))
  t610 = (0x16 * extract<7:0>(v9633))
  t611 = (0x17 * extract<7:0>(v9633))
  t612 = (0x18 * extract<7:0>(v9633))
  t613 = (0x19 * extract<7:0>(v9633))
  t614 = (0x1a * extract<7:0>(v9633))
  t615 = (0x1b * extract<7:0>(v9633))
  t616 = (0x1c * extract<7:0>(v9633))
  t617 = (0x1d * extract<7:0>(v9633))
  t618 = (0x1e * extract<7:0>(v9633))
  t619 = (0x1f * extract<7:0>(v9633))
  t620 = (0x20 * extract<7:0>(v9633))
  t621 = (0x21 * extract<7:0>(v9633))
  t622 = (0x22 * extract<7:0>(v9633))
  t623 = (0x23 * extract<7:0>(v9633))
  t624 = (0x24 * extract<7:0>(v9633))
  t625 = (0x25 * extract<7:0>(v9633))
  t626 = (0x26 * extract<7:0>(v9633))
  t627 = (0x27 * extract<7:0>(v9633))
  t628 = (0x28 * extract<7:0>(v9633))
  t629 = (0x29 * extract<7:0>(v9633))
  t630 = (0x2a * extract<7:0>(v9633))
  t631 = (0x2b * extract<7:0>(v9633))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401e1e54: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14134131d: mov rbp, rsp
    rbp = v2770;

    // 0x141341327: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14134132f: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141341337: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141341353: mov rsi, r15
    rsi = v2807;

    // 0x141341361: mov rcx, rsi
    rcx = v2811;

    // 0x1413413bc: imul rsi, rdx
    rsi = v2853;

    // 0x1413413cd: mov r8, r9
    r8 = v2794;

    // 0x1413413d0: xor r8, rdx
    r8 = t1;

    // 0x1413413d3: imul r8, rdx
    r8 = t2;

    // 0x1413413d7: mov rcx, r8
    rcx = v2969;

    // 0x1413413da: shr rcx, 0x3c
    rcx = t3;

    // 0x1413413de: mov r10, r8
    r10 = v2969;

    // 0x1413413e1: shr r10, 0x20
    r10 = t4;

    // 0x1413413e5: shr r10, cl
    r10 = t5;

    // 0x1413413eb: xor r10, r8
    r10 = t6;

    // 0x1413413ee: imul r10, rdx
    r10 = t7;

    // 0x1413413fc: mov rsi, r9
    rsi = v2794;

    // 0x1413413ff: xor rsi, rdx
    rsi = t8;

    // 0x141341402: imul rsi, rdx
    rsi = t9;

    // 0x141341406: mov rcx, rsi
    rcx = v3028;

    // 0x141341409: shr rcx, 0x3c
    rcx = t10;

    // 0x14134140d: mov r8, rsi
    r8 = v3028;

    // 0x141341410: shr r8, 0x20
    r8 = t11;

    // 0x141341414: shr r8, cl
    r8 = t12;

    // 0x141341417: xor r8, rsi
    r8 = t13;

    // 0x14134141a: imul r8, rdx
    r8 = t14;

    // 0x14134141e: xor r8, r10
    r8 = t15;

    // 0x141341421: mov r11, r10
    r11 = v3013;

    // 0x14134142e: xor rsi, r8
    rsi = t16;

    // 0x14134143b: mov r8, r9
    r8 = v2794;

    // 0x14134143e: mov r10, r9
    r10 = v2794;

    // 0x141341448: xor r8, rdx
    r8 = t17;

    // 0x14134144b: imul r8, rdx
    r8 = t18;

    // 0x14134144f: mov rcx, r8
    rcx = v3110;

    // 0x141341452: shr rcx, 0x3c
    rcx = t19;

    // 0x141341456: mov r9, r8
    r9 = v3110;

    // 0x141341459: shr r9, 0x20
    r9 = t20;

    // 0x14134145d: shr r9, cl
    r9 = t21;

    // 0x141341460: xor r9, r8
    r9 = t22;

    // 0x141341463: imul r9, rdx
    r9 = t23;

    // 0x141341467: xor r9, r11
    r9 = t24;

    // 0x141341478: xor rcx, r9
    rcx = t25;

    // 0x14134147d: or rcx, rsi
    rcx = t26;

    // 0x141341480: sete dl
    rdx = t27;

    // 0x14134148d: mov r8, r10
    r8 = v3090;

    // 0x141341490: xor r8, rsi
    r8 = t28;

    // 0x141341493: imul r8, rsi
    r8 = t29;

    // 0x141341497: mov rcx, r8
    rcx = v3204;

    // 0x14134149a: shr rcx, 0x3c
    rcx = t30;

    // 0x14134149e: mov r9, r8
    r9 = v3204;

    // 0x1413414a1: shr r9, 0x20
    r9 = t31;

    // 0x1413414a5: shr r9, cl
    r9 = t32;

    // 0x1413414a8: xor r9, r8
    r9 = t33;

    // 0x1413414ab: imul r9, rsi
    r9 = t34;

    // 0x1413414af: xor r9, r11
    r9 = t35;

    // 0x1413414c4: sete cl
    rcx = t36;

    // 0x1413414c7: and ecx, edx
    rcx = t37;

    // 0x1413414c9: mov rsi, rcx
    rsi = v3266;

    // 0x141341508: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141341517: xor r9, rcx
    r9 = t38;

    // 0x14134152b: imul r8, r9
    r8 = t39;

    // 0x14134152f: add r8, qword ptr [r12 + 0x48]
    r8 = t40;

    // 0x14134153b: xor rdx, rcx
    rdx = t41;

    // 0x14134154f: imul rcx, rdx
    rcx = t42;

    // 0x141341553: add rcx, qword ptr [r12 + 0x120]
    rcx = t43;

    // 0x14134156c: imul rcx, rsi
    rcx = t44;

    // 0x141341570: add rcx, qword ptr [r12 + 0xc0]
    rcx = t45;

    // 0x14134157f: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14134158a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141341593: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14134159f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1413415ae: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1413415ba: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1413415c2: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1413415f3: sub rdx, rdi
    rdx = t46;

    // 0x1413415fd: sub rdx, rax
    rdx = t47;

    // 0x141341618: mov r9, rcx
    r9 = v3583;

    // 0x14134161b: mov r10, rcx
    r10 = v3583;

    // 0x14134161e: xor r9, r8
    r9 = v3587;

    // 0x141341625: mov rcx, r9
    rcx = v3600;

    // 0x14134162c: mov r11, r9
    r11 = v3600;

    // 0x141341640: add rsi, rdx
    rsi = t48;

    // 0x141341654: mov r9, r10
    r9 = v3591;

    // 0x141341657: xor r9, r8
    r9 = v3650;

    // 0x14134165e: mov rcx, r9
    rcx = v3661;

    // 0x141341665: mov rdx, r9
    rdx = v3661;

    // 0x141341679: mov rbx, r11
    rbx = v3646;

    // 0x141341686: mov r9, r10
    r9 = v3591;

    // 0x141341689: mov r11, r10
    r11 = v3591;

    // 0x141341693: xor r9, r8
    r9 = v3710;

    // 0x14134169a: mov rcx, r9
    rcx = v3734;

    // 0x1413416a1: mov r10, r9
    r10 = v3734;

    // 0x1413416c2: mov r13, rbx
    r13 = v3708;

    // 0x1413416d9: mov rdx, r14
    rdx = v3541;

    // 0x1413416f6: mov r9, r11
    r9 = v3714;

    // 0x1413416f9: xor r9, r8
    r9 = v3842;

    // 0x141341700: mov rcx, r9
    rcx = v3853;

    // 0x141341707: mov r10, r9
    r10 = v3853;

    // 0x14134170e: shr r10, cl
    r10 = v3868;

    // 0x141341736: sub rdi, r15
    rdi = t49;

    // 0x141341739: add rdi, rax
    rdi = t50;

    // 0x14134173c: sub rdi, rdx
    rdi = v3940;

    // 0x141341749: add rax, rdi
    rax = t51;

    // 0x141341750: add rax, rsi
    rax = v3958;

    // 0x141341753: lea rcx, [rdx + r15]
    rcx = v2807;

    // 0x14134176a: mov rax, qword ptr [rbp - 0x28]
    rax = v2796;

    // 0x141341783: mov rcx, r12
    rcx = v4010;

    // 0x1413417b4: mov rcx, rdi
    rcx = v3984;

    // 0x1413417ba: mov r11, r14
    r11 = v3541;

    // 0x1413417c1: mov r9, r14
    r9 = v3541;

    // 0x1413417c7: mov rdx, r14
    rdx = v3541;

    // 0x1413417d0: mov r10, rdi
    r10 = v3984;

    // 0x1413417d3: sub r10, r14
    r10 = v4108;

    // 0x1413417f5: or rdi, r10
    rdi = v4132;

    // 0x141341802: mov r10, rdi
    r10 = v4186;

    // 0x141341805: xor r10, rdx
    r10 = v4193;

    // 0x14134180c: mov rcx, r10
    rcx = v4204;

    // 0x141341813: mov rax, r10
    rax = v4204;

    // 0x141341827: mov r13, rdi
    r13 = v4186;

    // 0x14134182a: xor r13, rbx
    r13 = v4233;

    // 0x141341831: mov rcx, r13
    rcx = v4244;

    // 0x141341838: mov r14, r13
    r14 = v4244;

    // 0x141341860: mov r14, rcx
    r14 = v4304;

    // 0x14134187b: mov r10, rdi
    r10 = v4186;

    // 0x14134187e: xor r10, rdx
    r10 = v4324;

    // 0x141341885: mov rcx, r10
    rcx = v4346;

    // 0x14134188c: mov rbx, r10
    rbx = v4346;

    // 0x1413418ba: or rcx, r14
    rcx = v4311;

    // 0x1413418ca: xor rdi, r10
    rdi = v4440;

    // 0x1413418d1: mov rcx, rdi
    rcx = v4449;

    // 0x1413418d8: mov r14, rdi
    r14 = v4449;

    // 0x1413418df: shr r14, cl
    r14 = v4464;

    // 0x14134190a: mov rdx, rcx
    rdx = v4520;

    // 0x14134191d: imul r8, rdx
    r8 = v4030;

    // 0x141341921: mov rbx, rdx
    rbx = v4527;

    // 0x14134192b: mov r10, qword ptr [rbp - 0x10]
    r10 = v2908;

    // 0x141341933: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2811;

    // 0x141341937: mov rax, rdi
    rax = v4578;

    // 0x14134193d: sub rax, rcx
    rax = v4582;

    // 0x14134194d: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x141341954: add rsi, rcx
    rsi = v4610;

    // 0x141341957: mov r14, qword ptr [rbp - 0x38]
    r14 = v2878;

    // 0x14134195f: add rsi, rdx
    rsi = v4618;

    // 0x141341962: mov rax, qword ptr [rbp - 0x58]
    rax = v3541;

    // 0x141341982: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3524;

    // 0x141341989: sub rax, rcx
    rax = t52;

    // 0x14134198c: add rax, r11
    rax = v4684;

    // 0x141341993: add rax, rcx
    rax = v4682;

    // 0x1413419ae: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2796;

    // 0x1413419e2: imul rcx, rbx
    rcx = v4746;

    // 0x1413419ed: mov rax, rdi
    rax = v4578;

    // 0x1413419f3: sub rax, rdx
    rax = v4799;

    // 0x1413419f6: mov rcx, rax
    rcx = v4807;

    // 0x141341a09: add r13, rdx
    r13 = v4827;

    // 0x141341a10: add r13, rax
    r13 = v4835;

    // 0x141341a18: mov r14, qword ptr [rbp - 0x70]
    r14 = v3511;

    // 0x141341a1c: mov rdx, r14
    rdx = v4857;

    // 0x141341a22: mov rax, r14
    rax = v4857;

    // 0x141341a33: mov r12, r15
    r12 = v4884;

    // 0x141341a41: add r12, r11
    r12 = v4897;

    // 0x141341a4b: mov rcx, r8
    rcx = v4909;

    // 0x141341a52: add rcx, r12
    rcx = v4901;

    // 0x141341a6f: mov rdi, rcx
    rdi = v4922;

    // 0x141341a75: add rdi, rdi
    rdi = v4950;

    // 0x141341a78: add rcx, rbx
    rcx = v4946;

    // 0x141341a7b: mov r9, rcx
    r9 = v4965;

    // 0x141341a7e: sub rcx, rdi
    rcx = v4965;

    // 0x141341ac5: mov r14, rsi
    r14 = v4939;

    // 0x141341b22: xor rdi, qword ptr [rbp - 0xe0]
    rdi = t53;

    // 0x141341b34: sub rdi, r14
    rdi = t54;

    // 0x141341b3b: add rdi, r14
    rdi = v5206;

    // 0x141341b44: mov rax, qword ptr [rbp - 0xd0]
    rax = v3984;

    // 0x141341b5a: imul rdx, qword ptr [rbp - 0x60]
    rdx = t55;

    // 0x141341b5f: mov ecx, edx
    rcx = t56;

    // 0x141341b61: and ecx, r10d
    rcx = t57;

    // 0x141341b67: lea ecx, [rax + rdx]
    rcx = t58;

    // 0x141341b6a: mov r8, rdx
    r8 = v5296;

    // 0x141341b6d: and ecx, r10d
    rcx = t59;

    // 0x141341b70: mov r11, rax
    r11 = v5283;

    // 0x141341b73: mov r14, rax
    r14 = v5283;

    // 0x141341b80: mov r9, r8
    r9 = v5321;

    // 0x141341b8a: shr r9, 0x1b
    r9 = t60;

    // 0x141341b8e: mov eax, r9d
    rax = t61;

    // 0x141341b98: and eax, r10d
    rax = t62;

    // 0x141341ba8: seta al
    rax = t63;

    // 0x141341bab: lea esi, [rax + r9]
    rsi = t64;

    // 0x141341baf: add r11d, esi
    r11 = t64;

    // 0x141341bb2: mov ebx, r11d
    rbx = t64;

    // 0x141341bb5: shl r11, 0x1b
    r11 = t65;

    // 0x141341bb9: or rcx, r11
    rcx = t66;

    // 0x141341bbc: and ebx, r10d
    rbx = t67;

    // 0x141341bbf: mov r11, r14
    r11 = v5333;

    // 0x141341bc2: mov r15, r14
    r15 = v5333;

    // 0x141341bc9: mov r9, r8
    r9 = v5321;

    // 0x141341bcc: shr r9, 0x36
    r9 = t68;

    // 0x141341bdc: seta r14b
    r14 = t69;

    // 0x141341be8: sete dl
    rdx = t70;

    // 0x141341beb: and edx, eax
    rdx = t71;

    // 0x141341bed: or edx, r14d
    rdx = t72;

    // 0x141341bf0: add edx, r9d
    rdx = t73;

    // 0x141341bf3: add edx, r11d
    rdx = t73;

    // 0x141341bf6: shl rdx, 0x36
    rdx = t74;

    // 0x141341c04: and rcx, rax
    rcx = t75;

    // 0x141341c07: or rcx, rdx
    rcx = t76;

    // 0x141341c11: sub rax, rcx
    rax = t77;

    // 0x141341c1b: sub rcx, rdx
    rcx = t78;

    // 0x141341c23: add rax, rcx
    rax = v5586;

    // 0x141341c26: mov r9, rax
    r9 = v5598;

    // 0x141341c33: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2794;

    // 0x141341c3a: xor rdx, rax
    rdx = t79;

    // 0x141341c3d: imul rdx, rax
    rdx = t80;

    // 0x141341c41: mov rcx, rdx
    rcx = v5619;

    // 0x141341c44: shr rcx, 0x3c
    rcx = t81;

    // 0x141341c48: mov r11, rdx
    r11 = v5619;

    // 0x141341c4b: shr r11, 0x20
    r11 = t82;

    // 0x141341c4f: shr r11, cl
    r11 = t83;

    // 0x141341c52: xor r11, rdx
    r11 = t84;

    // 0x141341c55: imul r11, rax
    r11 = t85;

    // 0x141341c59: xor r11, qword ptr [rbp - 0x48]
    r11 = t86;

    // 0x141341c67: add r8, r11
    r8 = t87;

    // 0x141341c74: mov rdx, r15
    rdx = v5456;

    // 0x141341c77: xor rdx, rax
    rdx = v5676;

    // 0x141341c7e: mov rcx, rdx
    rcx = v5687;

    // 0x141341c85: mov rbx, rdx
    rbx = v5687;

    // 0x141341c99: mov r14, r15
    r14 = v5456;

    // 0x141341c9c: xor r14, r11
    r14 = v5716;

    // 0x141341ca3: mov rcx, r14
    rcx = v5727;

    // 0x141341caa: mov r12, r14
    r12 = v5727;

    // 0x141341cdc: mov r11, r15
    r11 = v5456;

    // 0x141341cdf: xor r11, rdx
    r11 = v5794;

    // 0x141341ce6: mov rcx, r11
    rcx = v5805;

    // 0x141341ced: mov r14, r11
    r14 = v5805;

    // 0x141341d13: imul r8, qword ptr [rbp - 0x20]
    r8 = t88;

    // 0x141341d18: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2796;

    // 0x141341d28: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2908;

    // 0x141341d3c: sub r12, r8
    r12 = t89;

    // 0x141341d54: mov r11, r15
    r11 = v5456;

    // 0x141341d57: mov r10, r15
    r10 = v5456;

    // 0x141341d5a: xor r11, rax
    r11 = v5929;

    // 0x141341d61: mov rcx, r11
    rcx = v5942;

    // 0x141341d68: mov r14, r11
    r14 = v5942;

    // 0x141341dad: mov r14, rcx
    r14 = v6032;

    // 0x141341dba: xor r10, rax
    r10 = v6036;

    // 0x141341dc1: mov rcx, r10
    rcx = v6045;

    // 0x141341dc8: mov r11, r10
    r11 = v6045;

    // 0x141341df1: add r12, r8
    r12 = v5865;

    // 0x141341df4: mov rcx, r11
    rcx = v6105;

    // 0x141341df7: sub rcx, r12
    rcx = t90;

    // 0x141341e04: add rax, rcx
    rax = t91;

    // 0x141341e11: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4186;

    // 0x141341e18: xor rdi, rsi
    rdi = v6151;

    // 0x141341e1f: mov rcx, rdi
    rcx = v6162;

    // 0x141341e26: mov r10, rdi
    r10 = v6162;

    // 0x141341e30: mov r9, qword ptr [rbp - 0x68]
    r9 = v4527;

    // 0x141341e4d: add rax, r12
    rax = v6123;

    // 0x141341e50: sub r10, rax
    r10 = t92;

    // 0x141341e5d: mov rbx, r15
    rbx = v6030;

    // 0x141341e60: xor rbx, r11
    rbx = v6249;

    // 0x141341e67: mov rcx, rbx
    rcx = v6260;

    // 0x141341e6e: mov rdi, rbx
    rdi = v6260;

    // 0x141341e82: add rsi, r10
    rsi = t93;

    // 0x141341e96: mov rbx, r15
    rbx = v6030;

    // 0x141341e99: mov r8, r15
    r8 = v6030;

    // 0x141341e9c: xor rbx, r11
    rbx = v6310;

    // 0x141341ea3: mov rcx, rbx
    rcx = v6323;

    // 0x141341eaa: mov r10, rbx
    r10 = v6323;

    // 0x141341ec8: mov rbx, r15
    rbx = v6030;

    // 0x141341ecb: xor rbx, r11
    rbx = v6370;

    // 0x141341ed2: mov rcx, rbx
    rcx = v6381;

    // 0x141341ed9: mov r14, rbx
    r14 = v6381;

    // 0x141341f0f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2796;

    // 0x141341f15: mov r13, qword ptr [rbp - 0x38]
    r13 = v2878;

    // 0x141341f1c: lea rdx, [rax + rsi]
    rdx = v6233;

    // 0x141341f2e: sub r12, rdx
    r12 = t94;

    // 0x141341f3c: or r10, rcx
    r10 = v6412;

    // 0x141341f53: mov r11, r15
    r11 = v6030;

    // 0x141341f56: xor r11, r10
    r11 = v6523;

    // 0x141341f5d: mov rcx, r11
    rcx = v6545;

    // 0x141341f64: mov r14, r11
    r14 = v6545;

    // 0x141341fa2: mov r11, r8
    r11 = v6314;

    // 0x141341fa5: xor r11, r10
    r11 = v6622;

    // 0x141341fac: mov rcx, r11
    rcx = v6633;

    // 0x141341fb3: mov rbx, r11
    rbx = v6633;

    // 0x141341fce: mov rdi, rbx
    rdi = v6673;

    // 0x141341fd1: sub rdi, rax
    rdi = t95;

    // 0x141341fd4: sub rdi, rsi
    rdi = v6693;

    // 0x141341fd7: sub rdi, r12
    rdi = v6701;

    // 0x141341fe4: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3591;

    // 0x141341feb: xor r11, r10
    r11 = v6717;

    // 0x141341ff2: mov rcx, r11
    rcx = v6728;

    // 0x141341ff9: mov r14, r11
    r14 = v6728;

    // 0x14134200d: add rcx, rdi
    rcx = t96;

    // 0x141342010: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3914;

    // 0x141342029: mov rdi, r14
    rdi = v6787;

    // 0x14134202c: sub rdi, rax
    rdi = t97;

    // 0x14134202f: sub rdi, rsi
    rdi = v6807;

    // 0x141342032: mov r13, r15
    r13 = v6615;

    // 0x14134203d: sub rdi, r12
    rdi = v6815;

    // 0x141342040: sub rdi, rcx
    rdi = v6840;

    // 0x14134204d: add rax, rdi
    rax = t98;

    // 0x141342050: mov r15, qword ptr [rbp - 0x10]
    r15 = v6474;

    // 0x141342054: add r15, qword ptr [rbp - 0xc8]
    r15 = t99;

    // 0x14134205b: add r15, r12
    r15 = v6868;

    // 0x14134205e: add r15, rcx
    r15 = v6876;

    // 0x141342065: mov r12, rbx
    r12 = v6769;

    // 0x141342076: add r15, rcx
    r15 = t100;

    // 0x141342079: add r15, rax
    r15 = v6911;

    // 0x141342080: mov rax, qword ptr [rbp - 0xb8]
    rax = v3524;

    // 0x141342087: mov r11, qword ptr [rbp - 0x60]
    r11 = v3472;

    // 0x14134208b: sub r11, rax
    r11 = t101;

    // 0x14134208e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3266;

    // 0x141342092: imul rsi, r11
    rsi = t102;

    // 0x141342096: add rax, rsi
    rax = t103;

    // 0x141342099: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3541;

    // 0x14134209d: sub rdi, rax
    rdi = t104;

    // 0x1413420a0: mov rcx, rdi
    rcx = v6966;

    // 0x1413420a8: add rsi, rcx
    rsi = v6952;

    // 0x1413420ab: sub r11, rsi
    r11 = t105;

    // 0x1413420ae: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6076;

    // 0x1413420bd: sub rdi, rdx
    rdi = v6966;

    // 0x1413420c4: mov r15, rdi
    r15 = v7012;

    // 0x1413420c7: mov r8, qword ptr [rbp - 0x108]
    r8 = v5321;

    // 0x1413420ce: lea esi, [r8 + 0x7ffffe8]
    rsi = t106;

    // 0x1413420da: and esi, ebx
    rsi = t107;

    // 0x1413420e1: seta dil
    rdi = t108;

    // 0x1413420e5: mov r9, qword ptr [rbp - 0x118]
    r9 = v5364;

    // 0x1413420ec: add r9d, ebx
    r9 = t109;

    // 0x1413420f5: add r9d, edi
    r9 = t110;

    // 0x1413420f8: mov ebx, r9d
    rbx = t110;

    // 0x1413420fb: shl r9, 0x1b
    r9 = t111;

    // 0x1413420ff: or rsi, r9
    rsi = t112;

    // 0x141342102: and ebx, r10d
    rbx = t113;

    // 0x141342108: seta bl
    rbx = t114;

    // 0x14134210b: or dil, bl
    rdi = t115;

    // 0x14134210e: movzx edi, dil
    rdi = t116;

    // 0x141342112: mov r9, qword ptr [rbp - 0x110]
    r9 = v5467;

    // 0x141342119: add edi, r9d
    rdi = t117;

    // 0x14134211c: dec edi
    rdi = t118;

    // 0x14134211e: shl rdi, 0x36
    rdi = t119;

    // 0x14134212c: and rsi, r9
    rsi = t120;

    // 0x14134212f: or rsi, rdi
    rsi = t121;

    // 0x14134213c: imul rdi, rsi
    rdi = t122;

    // 0x141342140: sub rdi, rax
    rdi = t123;

    // 0x141342143: sub rdi, rcx
    rdi = v7165;

    // 0x141342146: sub r8, rax
    r8 = t124;

    // 0x141342149: sub r8, rcx
    r8 = v7181;

    // 0x14134214c: sub rdi, r11
    rdi = v7173;

    // 0x14134214f: sub r8, r11
    r8 = v7189;

    // 0x141342152: add rdx, rax
    rdx = v6956;

    // 0x141342155: sub rdi, r15
    rdi = v7197;

    // 0x141342158: sub r8, r15
    r8 = v7205;

    // 0x14134215b: add rdx, r15
    rdx = v7213;

    // 0x14134215e: mov r10, qword ptr [rbp - 0x48]
    r10 = v6497;

    // 0x141342166: sub r8, rdi
    r8 = v7229;

    // 0x141342169: add rdx, rdi
    rdx = v7237;

    // 0x14134216c: mov rax, r13
    rax = v6823;

    // 0x14134216f: or rax, r12
    rax = v6896;

    // 0x141342176: mov rsi, rax
    rsi = v7269;

    // 0x14134217d: add rdx, r8
    rdx = v7259;

    // 0x141342191: imul rax, qword ptr [rbp - 0x98]
    rax = t125;

    // 0x141342199: mov dl, byte ptr [rbp - 2]
    rdx = t126;

    // 0x14134219c: or dl, byte ptr [rbp - 1]
    rdx = t127;

    // 0x1413421a9: or rsi, r10
    rsi = v7245;

    // 0x1413421b3: or rdi, r14
    rdi = v7340;

    // 0x1413421b6: mov r15, qword ptr [rbp - 0x68]
    r15 = v6193;

    // 0x1413421ba: or rdi, r15
    rdi = v7365;

    // 0x1413421bd: or rdi, rsi
    rdi = v7374;

    // 0x1413421c0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3372;

    // 0x1413421c7: imul rcx, rdi
    rcx = v7388;

    // 0x1413421cf: add rcx, rax
    rcx = t128;

    // 0x1413421e3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2796;

    // 0x1413421ea: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3485;

    // 0x1413421f1: sub rsi, rax
    rsi = t129;

    // 0x1413421fe: add rcx, rsi
    rcx = t130;

    // 0x14134220e: imul rcx, rdi
    rcx = v7447;

    // 0x141342212: add rsi, rcx
    rsi = t131;

    // 0x141342223: mov r9, qword ptr [rbp - 0x100]
    r9 = v6030;

    // 0x14134222a: mov rdi, r9
    rdi = v7490;

    // 0x14134222d: xor rdi, rax
    rdi = v7488;

    // 0x141342234: mov rcx, rdi
    rcx = v7501;

    // 0x14134223b: mov rsi, rdi
    rsi = v7501;

    // 0x141342252: xor r9, rdi
    r9 = v7537;

    // 0x141342259: mov rcx, r9
    rcx = v7546;

    // 0x141342260: mov r8, r9
    r8 = v7546;

    // 0x1413422ac: mov rax, r10
    rax = v7245;

    // 0x1413422af: or rax, qword ptr [rbp - 0x18]
    rax = v5888;

    // 0x1413422b3: or rax, qword ptr [rbp - 0x20]
    rax = v3266;

    // 0x1413422b7: or rax, r14
    rax = v7644;

    // 0x1413422ba: or rax, r15
    rax = v7651;

    // 0x1413422c4: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3498;

    // 0x1413422cb: lea rcx, [rdx + r14]
    rcx = t132;

    // 0x1413422cf: imul rcx, rax
    rcx = t133;

    // 0x1413422dd: imul rax, r14
    rax = t134;

    // 0x1413422e1: mov r12d, eax
    r12 = t135;

    // 0x1413422ea: and r12d, r9d
    r12 = t136;

    // 0x1413422ed: lea edi, [rsi + rax]
    rdi = t137;

    // 0x1413422f0: and edi, r9d
    rdi = t138;

    // 0x1413422f3: mov r8, rax
    r8 = v7686;

    // 0x1413422f6: shr r8, 0x1b
    r8 = t139;

    // 0x1413422fa: mov r11d, r8d
    r11 = t140;

    // 0x1413422fd: and r11d, r9d
    r11 = t141;

    // 0x141342306: mov r10, rsi
    r10 = v7608;

    // 0x141342313: seta r9b
    r9 = t142;

    // 0x141342317: add r10d, r9d
    r10 = t143;

    // 0x14134231a: add r8d, r10d
    r8 = t144;

    // 0x14134231d: mov r12d, r8d
    r12 = t144;

    // 0x141342320: shl r8, 0x1b
    r8 = t145;

    // 0x141342324: or rdi, r8
    rdi = t146;

    // 0x141342327: shr rax, 0x36
    rax = t147;

    // 0x14134232f: add esi, eax
    rsi = t148;

    // 0x141342331: and r12d, r13d
    r12 = t149;

    // 0x141342339: seta al
    rax = t150;

    // 0x141342346: sete r8b
    r8 = t151;

    // 0x14134234a: and r8d, r9d
    r8 = t152;

    // 0x14134234d: or r8d, eax
    r8 = t153;

    // 0x141342350: add r8d, esi
    r8 = t154;

    // 0x141342353: shl r8, 0x36
    r8 = t155;

    // 0x141342361: and rdi, r10
    rdi = t156;

    // 0x141342364: or rdi, r8
    rdi = t157;

    // 0x141342371: imul rax, rdi
    rax = t158;

    // 0x14134237f: imul rsi, r14
    rsi = t159;

    // 0x141342383: sub rdx, rcx
    rdx = t160;

    // 0x141342386: add rax, rdx
    rax = t161;

    // 0x141342389: add rsi, rdx
    rsi = t162;

    // 0x14134238c: add rcx, rbx
    rcx = t163;

    // 0x141342394: sub rsi, rax
    rsi = v7936;

    // 0x141342397: add rcx, rax
    rcx = v7944;

    // 0x1413423a4: add rax, rcx
    rax = t164;

    // 0x1413423ac: add rax, rsi
    rax = v7974;

    // 0x1413423c0: imul r9, qword ptr [rbp - 0x128]
    r9 = t165;

    // 0x1413423c8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3511;

    // 0x1413423cc: mov r13, qword ptr [rbp - 0x50]
    r13 = v5206;

    // 0x1413423d3: mov rax, rcx
    rax = v8015;

    // 0x1413423d6: imul rax, qword ptr [rbp - 0x20]
    rax = t166;

    // 0x1413423db: add r13, rax
    r13 = t167;

    // 0x1413423de: sub r9, r13
    r9 = t168;

    // 0x1413423e6: add rax, r9
    rax = v8025;

    // 0x1413423e9: sub rcx, rax
    rcx = t169;

    // 0x1413423ec: or r15, qword ptr [rbp - 0xb0]
    r15 = v6076;

    // 0x1413423fb: lea r14, [r9 + r13]
    r14 = v8029;

    // 0x1413423ff: add r14, rcx
    r14 = v8087;

    // 0x141342402: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3591;

    // 0x141342419: mov r11, r15
    r11 = v8097;

    // 0x141342445: mov r12, r15
    r12 = v8097;

    // 0x141342461: and rax, r10
    rax = v8175;

    // 0x14134247f: mov rsi, r15
    rsi = v8097;

    // 0x141342482: xor rsi, r10
    rsi = v8259;

    // 0x141342489: mov rcx, rsi
    rcx = v8270;

    // 0x141342490: mov rdx, rsi
    rdx = v8270;

    // 0x1413424a7: mov rax, r15
    rax = v8097;

    // 0x1413424aa: xor rax, rsi
    rax = v8306;

    // 0x1413424b1: mov rcx, rax
    rcx = v8317;

    // 0x1413424b8: mov rbx, rax
    rbx = v8317;

    // 0x1413424ea: mov rsi, r13
    rsi = v8029;

    // 0x1413424f1: sub r8, r13
    r8 = t170;

    // 0x1413424f4: sub r8, r9
    r8 = v8400;

    // 0x1413424f7: mov r13, qword ptr [rbp - 0x70]
    r13 = v8072;

    // 0x1413424fb: sub r8, r13
    r8 = v8408;

    // 0x141342503: add r14, r8
    r14 = v8089;

    // 0x14134250a: mov rcx, r15
    rcx = v8097;

    // 0x14134250d: sub rcx, rsi
    rcx = t171;

    // 0x141342510: sub rcx, r9
    rcx = v8442;

    // 0x141342513: sub rcx, r13
    rcx = v8450;

    // 0x141342516: sub rcx, r8
    rcx = v8458;

    // 0x14134251e: add r14, rcx
    r14 = v8430;

    // 0x14134252c: mov r10, rdx
    r10 = v8379;

    // 0x14134259a: sub rdx, qword ptr [rbp - 0x50]
    rdx = t172;

    // 0x14134259e: sub rdx, r9
    rdx = v8677;

    // 0x1413425a1: sub rdx, r13
    rdx = v8685;

    // 0x1413425a4: sub rdx, r8
    rdx = v8693;

    // 0x1413425a7: sub rdx, rcx
    rdx = v8701;

    // 0x1413425af: add rdx, r14
    rdx = v8478;

    // 0x1413425b2: mov rax, qword ptr [rbp - 0x138]
    rax = v4498;

    // 0x1413425b9: or rax, qword ptr [rbp - 0x140]
    rax = v4304;

    // 0x1413425c0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3984;

    // 0x1413425c7: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3524;

    // 0x1413425ce: sub rdi, rcx
    rdi = v8740;

    // 0x1413425d1: mov r8, qword ptr [rbp - 0x80]
    r8 = v7327;

    // 0x1413425d9: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6076;

    // 0x1413425e3: or rax, qword ptr [rbp - 0x148]
    rax = v4406;

    // 0x1413425ea: mov r13, qword ptr [rbp - 0x150]
    r13 = v2673;

    // 0x1413425f1: mov rax, qword ptr [rbp - 0x10]
    rax = v6919;

    // 0x1413425f9: mov rax, qword ptr [rbp - 0x88]
    rax = v7293;

    // 0x141342604: mov rax, qword ptr [rbp - 0xc0]
    rax = v7405;

    // 0x14134260f: mov rax, qword ptr [rbp - 0x78]
    rax = v7469;

    // 0x141342617: mov rax, qword ptr [rbp - 0xa8]
    rax = v7986;

    // 0x14134262c: setne al
    rax = t173;

    // 0x14134262f: or al, byte ptr [rbp - 1]
    rax = t174;

    // 0x141342638: or rax, qword ptr [rbp - 0x98]
    rax = v8864;

    // 0x14134263f: imul rax, rdi
    rax = v8742;

    // 0x141342643: add rax, rcx
    rax = v8878;

    // 0x14134264d: mov r8, r13
    r8 = v8775;

    // 0x141342665: mov r9, rsi
    r9 = v8759;

    // 0x141342668: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6211;

    // 0x14134266f: sub rdx, rcx
    rdx = v8919;

    // 0x14134267f: mov r10, qword ptr [rbp - 0x68]
    r10 = v6193;

    // 0x141342687: add rax, rcx
    rax = v8913;

    // 0x141342694: sub r13, rax
    r13 = v8953;

    // 0x141342697: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6497;

    // 0x14134269f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6673;

    // 0x1413426a6: sub rdx, rax
    rdx = v8969;

    // 0x1413426a9: sub rdx, r13
    rdx = v8971;

    // 0x1413426ac: mov rsi, rdx
    rsi = v8979;

    // 0x1413426c6: imul rdi, qword ptr [rbp - 0x20]
    rdi = t175;

    // 0x1413426d5: add rsi, rdi
    rsi = t176;

    // 0x1413426dd: sub rdi, rsi
    rdi = v9001;

    // 0x1413426ea: add r11, rdi
    r11 = t177;

    // 0x1413426f1: sub rdi, r11
    rdi = v9019;

    // 0x1413426fe: add r9, rdi
    r9 = t178;

    // 0x141342705: sub rdi, r9
    rdi = v9041;

    // 0x141342712: lea rbx, [rdi + r10]
    rbx = t179;

    // 0x141342716: add rbx, 0x27c98
    rbx = t180;

    // 0x141342725: mov r10, qword ptr [rbp - 0x40]
    r10 = v6615;

    // 0x14134272d: sub rdi, rbx
    rdi = v9063;

    // 0x14134273a: add r14, rdi
    r14 = t181;

    // 0x141342741: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3335;

    // 0x14134275a: add rbx, r12
    rbx = v9126;

    // 0x141342767: imul r15, r12
    r15 = t182;

    // 0x141342779: add r12, r15
    r12 = v9148;

    // 0x141342781: add r12, rbx
    r12 = v9138;

    // 0x141342795: imul r10, qword ptr [rbp - 0x168]
    r10 = t183;

    // 0x14134279d: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3415;

    // 0x1413427a4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7381;

    // 0x1413427a8: imul rbx, rcx
    rbx = v9195;

    // 0x1413427ac: add rbx, r10
    rbx = t184;

    // 0x1413427c0: mov r12, qword ptr [rbp - 0x28]
    r12 = v2796;

    // 0x1413427c7: mov r15, qword ptr [rbp - 0x158]
    r15 = v3526;

    // 0x1413427ce: sub r15, r10
    r15 = t185;

    // 0x1413427db: add rbx, r15
    rbx = t186;

    // 0x1413427de: mov r15, qword ptr [rbp - 0xa0]
    r15 = v7658;

    // 0x1413427e5: or r15, qword ptr [rbp - 0x60]
    r15 = v9253;

    // 0x1413427e9: imul r15, rbx
    r15 = t187;

    // 0x1413427fa: add rbx, r15
    rbx = t188;

    // 0x141342811: mov r15, qword ptr [rbp - 0xe8]
    r15 = v2794;

    // 0x141342818: sub r15, r10
    r15 = t189;

    // 0x141342825: add rbx, r15
    rbx = t190;

    // 0x141342828: imul rbx, rcx
    rbx = v9316;

    // 0x141342839: add r15, rbx
    r15 = t191;

    // 0x141342843: mov r10, qword ptr [rbp - 0x38]
    r10 = v6787;

    // 0x141342847: sub r10, rax
    r10 = v9357;

    // 0x14134284a: sub r10, r13
    r10 = v9359;

    // 0x14134284d: sub r10, rdx
    r10 = v9367;

    // 0x141342850: mov rbx, r10
    rbx = v9375;

    // 0x141342860: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3459;

    // 0x141342867: add rax, rbx
    rax = v9395;

    // 0x14134286a: add rax, r13
    rax = v9397;

    // 0x14134286d: add rax, rdx
    rax = v9405;

    // 0x14134287d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6769;

    // 0x141342885: add rcx, r10
    rcx = v9423;

    // 0x1413428aa: sub rdi, r14
    rdi = v9104;

    // 0x1413428b7: add rax, rdi
    rax = t192;

    // 0x1413428be: add rsi, qword ptr [rbp - 0x170]
    rsi = v3440;

    // 0x1413428c5: add rsi, r11
    rsi = v9507;

    // 0x1413428c8: add rsi, r9
    rsi = v9515;

    // 0x1413428cb: add rsi, qword ptr [rbp - 0x20]
    rsi = v9523;

    // 0x1413428cf: add rsi, r14
    rsi = v9531;

    // 0x1413428d2: add rsi, rax
    rsi = v9539;

    // 0x1413428d5: add rsi, qword ptr [rbp - 0x10]
    rsi = t193;

    // 0x1413428e3: add rax, rsi
    rax = t194;

    // 0x1413428e6: mov r12, r8
    r12 = v8901;

    // 0x1413428f0: pop rbp
    rbp = v2057;

    // 0x1403d3a29: mov rsp, r12
    rsp = v9573;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8790;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8803;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8816;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8829;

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
    rax = v8721;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8882;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9170;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9203;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9276;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9338;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d3a39: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee77 = t202;
    *(uint8_t*)0x7fff001fee76 = t203;
    *(uint8_t*)0x7fff001fee75 = t204;
    *(uint8_t*)0x7fff001fee74 = t205;
    *(uint8_t*)0x7fff001fee73 = t206;
    *(uint8_t*)0x7fff001fee72 = t207;
    *(uint8_t*)0x7fff001fee71 = t208;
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
    *(uint8_t*)0x7fff001fee97 = t209;
    *(uint8_t*)0x7fff001fee96 = t210;
    *(uint8_t*)0x7fff001fee95 = t211;
    *(uint8_t*)0x7fff001fee94 = t212;
    *(uint8_t*)0x7fff001fee93 = t213;
    *(uint8_t*)0x7fff001fee92 = t214;
    *(uint8_t*)0x7fff001fee91 = t215;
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
    *(uint8_t*)0x7fff001feecf = t216;
    *(uint8_t*)0x7fff001feece = t217;
    *(uint8_t*)0x7fff001feecd = t218;
    *(uint8_t*)0x7fff001feecc = t219;
    *(uint8_t*)0x7fff001feecb = t220;
    *(uint8_t*)0x7fff001feeca = t221;
    *(uint8_t*)0x7fff001feec9 = t222;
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
    *(uint8_t*)0x7fff001fee27 = t223;
    *(uint8_t*)0x7fff001fee26 = t224;
    *(uint8_t*)0x7fff001fee25 = t225;
    *(uint8_t*)0x7fff001fee24 = t226;
    *(uint8_t*)0x7fff001fee23 = t227;
    *(uint8_t*)0x7fff001fee22 = t228;
    *(uint8_t*)0x7fff001fee21 = t229;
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
    *(uint8_t*)0x7fff001fef2f = t230;
    *(uint8_t*)0x7fff001fef2e = t231;
    *(uint8_t*)0x7fff001fef2d = t232;
    *(uint8_t*)0x7fff001fef2c = t233;
    *(uint8_t*)0x7fff001fef2b = t234;
    *(uint8_t*)0x7fff001fef2a = t235;
    *(uint8_t*)0x7fff001fef29 = t236;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t237;
    *(uint8_t*)0x7fff001fef3e = t238;
    *(uint8_t*)0x7fff001fef3d = t239;
    *(uint8_t*)0x7fff001fef3c = t240;
    *(uint8_t*)0x7fff001fef3b = t241;
    *(uint8_t*)0x7fff001fef3a = t242;
    *(uint8_t*)0x7fff001fef39 = t243;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t244;
    *(uint8_t*)0x7fff001fef46 = t245;
    *(uint8_t*)0x7fff001fef45 = t246;
    *(uint8_t*)0x7fff001fef44 = t247;
    *(uint8_t*)0x7fff001fef43 = t248;
    *(uint8_t*)0x7fff001fef42 = t249;
    *(uint8_t*)0x7fff001fef41 = t250;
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
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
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
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t265;
    *(uint8_t*)0x7fff001fef9e = t266;
    *(uint8_t*)0x7fff001fef9d = t267;
    *(uint8_t*)0x7fff001fef9c = t268;
    *(uint8_t*)0x7fff001fef9b = t269;
    *(uint8_t*)0x7fff001fef9a = t270;
    *(uint8_t*)0x7fff001fef99 = t271;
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
    *(uint8_t*)0x7fff001fefb7 = t272;
    *(uint8_t*)0x7fff001fefb6 = t273;
    *(uint8_t*)0x7fff001fefb5 = t274;
    *(uint8_t*)0x7fff001fefb4 = t275;
    *(uint8_t*)0x7fff001fefb3 = t276;
    *(uint8_t*)0x7fff001fefb2 = t277;
    *(uint8_t*)0x7fff001fefb1 = t278;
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

    // 0x1404372b7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401e1e65: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401e1e76: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14134131c: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141341359: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2811;

    // 0x14134135d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x141341380: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x66856ca381694064;

    // 0x141341387: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2878;

    // 0x141341398: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe5a8a50886dde86a;

    // 0x14134139f: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2908;

    // 0x1413413ad: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe5a8a50886dde869;

    // 0x1413413b3: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141341441: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t279;
    *(uint8_t*)0x7fff001fed4e = t280;
    *(uint8_t*)0x7fff001fed4d = t281;
    *(uint8_t*)0x7fff001fed4c = t282;
    *(uint8_t*)0x7fff001fed4b = t283;
    *(uint8_t*)0x7fff001fed4a = t284;
    *(uint8_t*)0x7fff001fed49 = t285;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x14134146a: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t286;
    *(uint8_t*)0x7fff001fedee = t287;
    *(uint8_t*)0x7fff001feded = t288;
    *(uint8_t*)0x7fff001fedec = t289;
    *(uint8_t*)0x7fff001fedeb = t290;
    *(uint8_t*)0x7fff001fedea = t291;
    *(uint8_t*)0x7fff001fede9 = t292;
    *(uint64_t*)0x7fff001fede8 = v3075;

    // 0x1413414bc: cmp r9, rcx
    *(bytes<0>*)<sym> = t293;

    // 0x1413414c7: and ecx, edx
    *(bytes<0>*)<sym> = t294;

    // 0x1413414cc: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t295;
    *(uint8_t*)0x7fff001fee16 = t296;
    *(uint8_t*)0x7fff001fee15 = t297;
    *(uint8_t*)0x7fff001fee14 = t298;
    *(uint8_t*)0x7fff001fee13 = t299;
    *(uint8_t*)0x7fff001fee12 = t300;
    *(uint8_t*)0x7fff001fee11 = t301;
    *(uint64_t*)0x7fff001fee10 = v3266;

    // 0x1413414f7: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x36;
    *(uint8_t*)0x7fff001fee0e = 0x20;
    *(uint8_t*)0x7fff001fee0d = 0x5c;
    *(uint8_t*)0x7fff001fee0c = 0x60;
    *(uint8_t*)0x7fff001fee0b = 0xe6;
    *(uint8_t*)0x7fff001fee0a = 0x9;
    *(uint8_t*)0x7fff001fee09 = 0xf1;
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x141341510: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t302;
    *(uint8_t*)0x7fff001fed56 = t303;
    *(uint8_t*)0x7fff001fed55 = t304;
    *(uint8_t*)0x7fff001fed54 = t305;
    *(uint8_t*)0x7fff001fed53 = t306;
    *(uint8_t*)0x7fff001fed52 = t307;
    *(uint8_t*)0x7fff001fed51 = t308;
    *(uint64_t*)0x7fff001fed50 = v3335;

    // 0x14134151a: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t309;
    *(uint8_t*)0x7fff001fed9e = t310;
    *(uint8_t*)0x7fff001fed9d = t311;
    *(uint8_t*)0x7fff001fed9c = t312;
    *(uint8_t*)0x7fff001fed9b = t313;
    *(uint8_t*)0x7fff001fed9a = t314;
    *(uint8_t*)0x7fff001fed99 = t315;
    *(uint64_t*)0x7fff001fed98 = v3348;

    // 0x141341534: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t316;
    *(uint8_t*)0x7fff001fed76 = t317;
    *(uint8_t*)0x7fff001fed75 = t318;
    *(uint8_t*)0x7fff001fed74 = t319;
    *(uint8_t*)0x7fff001fed73 = t320;
    *(uint8_t*)0x7fff001fed72 = t321;
    *(uint8_t*)0x7fff001fed71 = t322;
    *(uint64_t*)0x7fff001fed70 = v3372;

    // 0x14134153e: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t323;
    *(uint8_t*)0x7fff001fecce = t324;
    *(uint8_t*)0x7fff001feccd = t325;
    *(uint8_t*)0x7fff001feccc = t326;
    *(uint8_t*)0x7fff001feccb = t327;
    *(uint8_t*)0x7fff001fecca = t328;
    *(uint8_t*)0x7fff001fecc9 = t329;
    *(uint64_t*)0x7fff001fecc8 = v3391;

    // 0x14134155b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t330;
    *(uint8_t*)0x7fff001fecd6 = t331;
    *(uint8_t*)0x7fff001fecd5 = t332;
    *(uint8_t*)0x7fff001fecd4 = t333;
    *(uint8_t*)0x7fff001fecd3 = t334;
    *(uint8_t*)0x7fff001fecd2 = t335;
    *(uint8_t*)0x7fff001fecd1 = t336;
    *(uint64_t*)0x7fff001fecd0 = v3415;

    // 0x141341578: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t337;
    *(uint8_t*)0x7fff001fecc6 = t338;
    *(uint8_t*)0x7fff001fecc5 = t339;
    *(uint8_t*)0x7fff001fecc4 = t340;
    *(uint8_t*)0x7fff001fecc3 = t341;
    *(uint8_t*)0x7fff001fecc2 = t342;
    *(uint8_t*)0x7fff001fecc1 = t343;
    *(uint64_t*)0x7fff001fecc0 = v3440;

    // 0x141341583: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x4b;
    *(uint8_t*)0x7fff001fed6e = 0x13;
    *(uint8_t*)0x7fff001fed6d = 0x71;
    *(uint8_t*)0x7fff001fed6c = 0xb3;
    *(uint8_t*)0x7fff001fed6b = 0xca;
    *(uint8_t*)0x7fff001fed6a = 0x70;
    *(uint8_t*)0x7fff001fed69 = 0xc6;
    *(uint64_t*)0x7fff001fed68 = v3459;

    // 0x14134158f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t344;
    *(uint8_t*)0x7fff001fedd6 = t345;
    *(uint8_t*)0x7fff001fedd5 = t346;
    *(uint8_t*)0x7fff001fedd4 = t347;
    *(uint8_t*)0x7fff001fedd3 = t348;
    *(uint8_t*)0x7fff001fedd2 = t349;
    *(uint8_t*)0x7fff001fedd1 = t350;
    *(uint64_t*)0x7fff001fedd0 = v3472;

    // 0x141341598: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t351;
    *(uint8_t*)0x7fff001fed96 = t352;
    *(uint8_t*)0x7fff001fed95 = t353;
    *(uint8_t*)0x7fff001fed94 = t354;
    *(uint8_t*)0x7fff001fed93 = t355;
    *(uint8_t*)0x7fff001fed92 = t356;
    *(uint8_t*)0x7fff001fed91 = t357;
    *(uint64_t*)0x7fff001fed90 = v3485;

    // 0x1413415a7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t358;
    *(uint8_t*)0x7fff001fed8e = t359;
    *(uint8_t*)0x7fff001fed8d = t360;
    *(uint8_t*)0x7fff001fed8c = t361;
    *(uint8_t*)0x7fff001fed8b = t362;
    *(uint8_t*)0x7fff001fed8a = t363;
    *(uint8_t*)0x7fff001fed89 = t364;
    *(uint64_t*)0x7fff001fed88 = v3498;

    // 0x1413415b6: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3511;

    // 0x1413415ca: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t365;
    *(uint8_t*)0x7fff001fecde = t366;
    *(uint8_t*)0x7fff001fecdd = t367;
    *(uint8_t*)0x7fff001fecdc = t368;
    *(uint8_t*)0x7fff001fecdb = t369;
    *(uint8_t*)0x7fff001fecda = t370;
    *(uint8_t*)0x7fff001fecd9 = t371;
    *(uint64_t*)0x7fff001fecd8 = v3526;

    // 0x1413415f6: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t372;
    *(uint8_t*)0x7fff001fed7e = t373;
    *(uint8_t*)0x7fff001fed7d = t374;
    *(uint8_t*)0x7fff001fed7c = t375;
    *(uint8_t*)0x7fff001fed7b = t376;
    *(uint8_t*)0x7fff001fed7a = t377;
    *(uint8_t*)0x7fff001fed79 = t378;
    *(uint64_t*)0x7fff001fed78 = v3524;

    // 0x14134168c: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3591;

    // 0x1413416c5: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3708;

    // 0x141341725: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6af2b77124172007;

    // 0x141341732: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3914;

    // 0x141341771: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x1413417ad: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3984;

    // 0x1413417bd: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3541;

    // 0x1413417e1: cmp r10, rcx
    *(bytes<0>*)<sym> = v4132;

    // 0x1413417e7: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141341863: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4304;

    // 0x141341874: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4186;

    // 0x1413418a0: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4280;

    // 0x1413418b1: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4406;

    // 0x1413418f9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4498;

    // 0x141341924: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4527;

    // 0x141341977: cmp rax, r9
    *(bytes<0>*)<sym> = v4652;

    // 0x1413419a0: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001ff047 = t379;
    *(uint8_t*)0x7fff001ff046 = t380;
    *(uint8_t*)0x7fff001ff045 = t381;
    *(uint8_t*)0x7fff001ff044 = t382;
    *(uint8_t*)0x7fff001ff043 = t383;
    *(uint8_t*)0x7fff001ff042 = t384;
    *(uint8_t*)0x7fff001ff041 = t385;
    *(uint64_t*)0x7fff001ff040 = v4704;

    // 0x141341a93: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141341ace: cmp r11, r12
    *(bytes<0>*)<sym> = v4897;

    // 0x141341ad4: cmp rsi, r12
    *(bytes<0>*)<sym> = v4939;

    // 0x141341af0: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141341b29: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t386;
    *(uint8_t*)0x7fff001fed0e = t387;
    *(uint8_t*)0x7fff001fed0d = t388;
    *(uint8_t*)0x7fff001fed0c = t389;
    *(uint8_t*)0x7fff001fed0b = t390;
    *(uint8_t*)0x7fff001fed0a = t391;
    *(uint8_t*)0x7fff001fed09 = t392;
    *(uint64_t*)0x7fff001fed08 = v5232;

    // 0x141341b30: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v5206;

    // 0x141341b5f: mov ecx, edx
    *(bytes<0>*)<sym> = t393;

    // 0x141341b61: and ecx, r10d
    *(bytes<0>*)<sym> = t394;

    // 0x141341b64: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = t395;
    *(uint8_t*)0x7fff001fedba = t396;
    *(uint8_t*)0x7fff001fedb9 = t397;
    *(uint32_t*)0x7fff001fedb8 = v5303;

    // 0x141341b67: lea ecx, [rax + rdx]
    *(bytes<0>*)<sym> = t393;

    // 0x141341b6d: and ecx, r10d
    *(bytes<0>*)<sym> = t398;

    // 0x141341b83: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t399;
    *(uint8_t*)0x7fff001fed2e = t400;
    *(uint8_t*)0x7fff001fed2d = t401;
    *(uint8_t*)0x7fff001fed2c = t402;
    *(uint8_t*)0x7fff001fed2b = t403;
    *(uint8_t*)0x7fff001fed2a = t404;
    *(uint8_t*)0x7fff001fed29 = t405;
    *(uint64_t*)0x7fff001fed28 = v5321;

    // 0x141341b8e: mov eax, r9d
    *(bytes<0>*)<sym> = t406;

    // 0x141341b91: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t407;
    *(uint8_t*)0x7fff001fed1e = t408;
    *(uint8_t*)0x7fff001fed1d = t409;
    *(uint8_t*)0x7fff001fed1c = t410;
    *(uint8_t*)0x7fff001fed1b = t411;
    *(uint8_t*)0x7fff001fed1a = t412;
    *(uint8_t*)0x7fff001fed19 = t413;
    *(uint64_t*)0x7fff001fed18 = v5364;

    // 0x141341b98: and eax, r10d
    *(bytes<0>*)<sym> = t414;

    // 0x141341b9b: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = t415;
    *(uint8_t*)0x7fff001fedb2 = t416;
    *(uint8_t*)0x7fff001fedb1 = t417;
    *(uint32_t*)0x7fff001fedb0 = v5385;

    // 0x141341ba6: cmp esi, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x141341bab: lea esi, [rax + r9]
    *(bytes<0>*)<sym> = t419;

    // 0x141341bbc: and ebx, r10d
    *(bytes<0>*)<sym> = t420;

    // 0x141341bd0: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t421;
    *(uint8_t*)0x7fff001fed26 = t422;
    *(uint8_t*)0x7fff001fed25 = t423;
    *(uint8_t*)0x7fff001fed24 = t424;
    *(uint8_t*)0x7fff001fed23 = t425;
    *(uint8_t*)0x7fff001fed22 = t426;
    *(uint8_t*)0x7fff001fed21 = t427;
    *(uint64_t*)0x7fff001fed20 = v5467;

    // 0x141341bda: cmp edx, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x141341be2: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t420;

    // 0x141341beb: and edx, eax
    *(bytes<0>*)<sym> = t429;

    // 0x141341bed: or edx, r14d
    *(bytes<0>*)<sym> = t430;

    // 0x141341bf0: add edx, r9d
    *(bytes<0>*)<sym> = t431;

    // 0x141341d22: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0xd0;

    // 0x141341d2e: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5888;

    // 0x141341d7c: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001ff00f = 0xb9;
    *(uint8_t*)0x7fff001ff00e = 0x14;
    *(uint8_t*)0x7fff001ff00d = 0x61;
    *(uint8_t*)0x7fff001ff00c = 0x89;
    *(uint8_t*)0x7fff001ff00b = 0xb3;
    *(uint8_t*)0x7fff001ff00a = 0x63;
    *(uint8_t*)0x7fff001ff009 = 0xb;
    *(uint64_t*)0x7fff001ff008 = v5273;

    // 0x141341d9b: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc5a3802c7493ee4a;

    // 0x141341dd9: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6076;

    // 0x141341dea: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x17;
    *(uint8_t*)0x7fff001fed06 = 0xf2;
    *(uint8_t*)0x7fff001fed05 = 0x77;
    *(uint8_t*)0x7fff001fed04 = 0x9d;
    *(uint8_t*)0x7fff001fed03 = 0xfd;
    *(uint8_t*)0x7fff001fed02 = 0x32;
    *(uint8_t*)0x7fff001fed01 = 0x16;
    *(uint64_t*)0x7fff001fed00 = v6105;

    // 0x141341e42: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xc3;
    *(uint8_t*)0x7fff001feda6 = 0x93;
    *(uint8_t*)0x7fff001feda5 = 0xd3;
    *(uint8_t*)0x7fff001feda4 = 0x3c;
    *(uint8_t*)0x7fff001feda3 = 0x38;
    *(uint8_t*)0x7fff001feda2 = 0x10;
    *(uint8_t*)0x7fff001feda1 = 0xbd;
    *(uint64_t*)0x7fff001feda0 = v6211;

    // 0x141341f0b: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6193;

    // 0x141341f20: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t432;
    *(uint8_t*)0x7fff001fee26 = t433;
    *(uint8_t*)0x7fff001fee25 = t434;
    *(uint8_t*)0x7fff001fee24 = t435;
    *(uint8_t*)0x7fff001fee23 = t436;
    *(uint8_t*)0x7fff001fee22 = t437;
    *(uint8_t*)0x7fff001fee21 = t438;
    *(uint64_t*)0x7fff001fee20 = v6474;

    // 0x141341f34: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6497;

    // 0x141341f4c: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6030;

    // 0x141341f85: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141341fc7: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x41;
    *(uint8_t*)0x7fff001fed16 = 0x48;
    *(uint8_t*)0x7fff001fed15 = 0x22;
    *(uint8_t*)0x7fff001fed14 = 0xc6;
    *(uint8_t*)0x7fff001fed13 = 0x72;
    *(uint8_t*)0x7fff001fed12 = 0xf4;
    *(uint8_t*)0x7fff001fed11 = 0xb4;
    *(uint64_t*)0x7fff001fed10 = v6673;

    // 0x141342025: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x36;
    *(uint8_t*)0x7fff001fedfe = 0x53;
    *(uint8_t*)0x7fff001fedfd = 0x8b;
    *(uint8_t*)0x7fff001fedfc = 0x7a;
    *(uint8_t*)0x7fff001fedfb = 0xc2;
    *(uint8_t*)0x7fff001fedfa = 0xfb;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v6787;

    // 0x141342035: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6615;

    // 0x141342068: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6769;

    // 0x14134207c: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t439;
    *(uint8_t*)0x7fff001fee26 = t440;
    *(uint8_t*)0x7fff001fee25 = t441;
    *(uint8_t*)0x7fff001fee24 = t442;
    *(uint8_t*)0x7fff001fee23 = t443;
    *(uint8_t*)0x7fff001fee22 = t444;
    *(uint8_t*)0x7fff001fee21 = t445;
    *(uint64_t*)0x7fff001fee20 = v6919;

    // 0x1413420ce: lea esi, [r8 + 0x7ffffe8]
    *(bytes<0>*)<sym> = t446;

    // 0x1413420da: and esi, ebx
    *(bytes<0>*)<sym> = t447;

    // 0x1413420de: cmp dword ptr [rbp - 0x78], esi
    *(bytes<0>*)<sym> = t448;

    // 0x1413420ec: add r9d, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x1413420f5: add r9d, edi
    *(bytes<0>*)<sym> = t450;

    // 0x141342102: and ebx, r10d
    *(bytes<0>*)<sym> = t451;

    // 0x141342105: cmp dword ptr [rbp - 0x80], ebx
    *(bytes<0>*)<sym> = t452;

    // 0x14134210e: movzx edi, dil
    *(bytes<0>*)<sym> = t453;
    *(bytes<0>*)<sym> = t454;

    // 0x141342119: add edi, r9d
    *(bytes<0>*)<sym> = t455;

    // 0x14134211c: dec edi
    *(bytes<0>*)<sym> = t456;

    // 0x141342179: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7269;

    // 0x141342180: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t457;
    *(uint8_t*)0x7fff001fedae = t458;
    *(uint8_t*)0x7fff001fedad = t459;
    *(uint8_t*)0x7fff001fedac = t460;
    *(uint8_t*)0x7fff001fedab = t461;
    *(uint8_t*)0x7fff001fedaa = t462;
    *(uint8_t*)0x7fff001feda9 = t463;
    *(uint64_t*)0x7fff001feda8 = v7293;

    // 0x1413421a2: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7327;

    // 0x1413421ac: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7347;

    // 0x1413421cb: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7381;

    // 0x1413421d2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t464;
    *(uint8_t*)0x7fff001fed76 = t465;
    *(uint8_t*)0x7fff001fed75 = t466;
    *(uint8_t*)0x7fff001fed74 = t467;
    *(uint8_t*)0x7fff001fed73 = t468;
    *(uint8_t*)0x7fff001fed72 = t469;
    *(uint8_t*)0x7fff001fed71 = t470;
    *(uint64_t*)0x7fff001fed70 = v7405;

    // 0x141342215: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t471;
    *(uint8_t*)0x7fff001fedbe = t472;
    *(uint8_t*)0x7fff001fedbd = t473;
    *(uint8_t*)0x7fff001fedbc = t474;
    *(uint8_t*)0x7fff001fedbb = t475;
    *(uint8_t*)0x7fff001fedba = t476;
    *(uint8_t*)0x7fff001fedb9 = t477;
    *(uint64_t*)0x7fff001fedb8 = v7469;

    // 0x1413422bd: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t478;
    *(uint8_t*)0x7fff001fed96 = t479;
    *(uint8_t*)0x7fff001fed95 = t480;
    *(uint8_t*)0x7fff001fed94 = t481;
    *(uint8_t*)0x7fff001fed93 = t299;
    *(uint8_t*)0x7fff001fed92 = t300;
    *(uint8_t*)0x7fff001fed91 = t301;
    *(uint64_t*)0x7fff001fed90 = v7658;

    // 0x1413422e1: mov r12d, eax
    *(bytes<0>*)<sym> = t482;

    // 0x1413422ea: and r12d, r9d
    *(bytes<0>*)<sym> = t483;

    // 0x1413422ed: lea edi, [rsi + rax]
    *(bytes<0>*)<sym> = t484;

    // 0x1413422f0: and edi, r9d
    *(bytes<0>*)<sym> = t485;

    // 0x1413422fa: mov r11d, r8d
    *(bytes<0>*)<sym> = t486;

    // 0x1413422fd: and r11d, r9d
    *(bytes<0>*)<sym> = t487;

    // 0x141342310: cmp r12d, edi
    *(bytes<0>*)<sym> = t488;

    // 0x141342317: add r10d, r9d
    *(bytes<0>*)<sym> = t489;

    // 0x14134231a: add r8d, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x14134232f: add esi, eax
    *(bytes<0>*)<sym> = t491;

    // 0x141342331: and r12d, r13d
    *(bytes<0>*)<sym> = t492;

    // 0x141342336: cmp r11d, r12d
    *(bytes<0>*)<sym> = t493;

    // 0x14134233f: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = t494;

    // 0x14134234a: and r8d, r9d
    *(bytes<0>*)<sym> = t495;

    // 0x14134234d: or r8d, eax
    *(bytes<0>*)<sym> = t496;

    // 0x141342350: add r8d, esi
    *(bytes<0>*)<sym> = t497;

    // 0x1413423af: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t498;
    *(uint8_t*)0x7fff001fed8e = t499;
    *(uint8_t*)0x7fff001fed8d = t500;
    *(uint8_t*)0x7fff001fed8c = t501;
    *(uint8_t*)0x7fff001fed8b = t502;
    *(uint8_t*)0x7fff001fed8a = t503;
    *(uint8_t*)0x7fff001fed89 = t504;
    *(uint64_t*)0x7fff001fed88 = v7986;

    // 0x1413423f7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8072;

    // 0x141342427: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x14134244c: cmp edx, edi
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x1413424ed: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t505;
    *(uint8_t*)0x7fff001fede6 = t506;
    *(uint8_t*)0x7fff001fede5 = t507;
    *(uint8_t*)0x7fff001fede4 = t508;
    *(uint8_t*)0x7fff001fede3 = t509;
    *(uint8_t*)0x7fff001fede2 = t510;
    *(uint8_t*)0x7fff001fede1 = t511;
    *(uint64_t*)0x7fff001fede0 = v8029;

    // 0x141342540: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134255f: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141342567: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413425f5: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t512;
    *(uint8_t*)0x7fff001fee46 = t513;
    *(uint8_t*)0x7fff001fee45 = t514;
    *(uint8_t*)0x7fff001fee44 = t515;
    *(uint8_t*)0x7fff001fee43 = t516;
    *(uint8_t*)0x7fff001fee42 = t517;
    *(uint8_t*)0x7fff001fee41 = t518;
    *(uint64_t*)0x7fff001fee40 = v8777;

    // 0x141342600: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t519;
    *(uint8_t*)0x7fff001fee4e = t520;
    *(uint8_t*)0x7fff001fee4d = t521;
    *(uint8_t*)0x7fff001fee4c = t522;
    *(uint8_t*)0x7fff001fee4b = t523;
    *(uint8_t*)0x7fff001fee4a = t524;
    *(uint8_t*)0x7fff001fee49 = t525;
    *(uint64_t*)0x7fff001fee48 = v8790;

    // 0x14134260b: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t526;
    *(uint8_t*)0x7fff001fee8e = t527;
    *(uint8_t*)0x7fff001fee8d = t528;
    *(uint8_t*)0x7fff001fee8c = t529;
    *(uint8_t*)0x7fff001fee8b = t530;
    *(uint8_t*)0x7fff001fee8a = t531;
    *(uint8_t*)0x7fff001fee89 = t532;
    *(uint64_t*)0x7fff001fee88 = v8803;

    // 0x141342613: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t533;
    *(uint8_t*)0x7fff001fee96 = t534;
    *(uint8_t*)0x7fff001fee95 = t535;
    *(uint8_t*)0x7fff001fee94 = t536;
    *(uint8_t*)0x7fff001fee93 = t537;
    *(uint8_t*)0x7fff001fee92 = t538;
    *(uint8_t*)0x7fff001fee91 = t539;
    *(uint64_t*)0x7fff001fee90 = v8816;

    // 0x14134261e: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t540;
    *(uint8_t*)0x7fff001feece = t541;
    *(uint8_t*)0x7fff001feecd = t542;
    *(uint8_t*)0x7fff001feecc = t543;
    *(uint8_t*)0x7fff001feecb = t544;
    *(uint8_t*)0x7fff001feeca = t545;
    *(uint8_t*)0x7fff001feec9 = t546;
    *(uint64_t*)0x7fff001feec8 = v8829;

    // 0x141342625: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t547;
    *(uint8_t*)0x7fff001fef36 = t548;
    *(uint8_t*)0x7fff001fef35 = t549;
    *(uint8_t*)0x7fff001fef34 = t550;
    *(uint8_t*)0x7fff001fef33 = t551;
    *(uint8_t*)0x7fff001fef32 = t552;
    *(uint8_t*)0x7fff001fef31 = t553;
    *(uint64_t*)0x7fff001fef30 = v8721;

    // 0x141342646: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t554;
    *(uint8_t*)0x7fff001fef3e = t555;
    *(uint8_t*)0x7fff001fef3d = t556;
    *(uint8_t*)0x7fff001fef3c = t557;
    *(uint8_t*)0x7fff001fef3b = t558;
    *(uint8_t*)0x7fff001fef3a = t559;
    *(uint8_t*)0x7fff001fef39 = t560;
    *(uint64_t*)0x7fff001fef38 = v8882;

    // 0x141342721: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9083;

    // 0x141342784: mov qword ptr [r8 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t561;
    *(uint8_t*)0x7fff001fef46 = t562;
    *(uint8_t*)0x7fff001fef45 = t563;
    *(uint8_t*)0x7fff001fef44 = t564;
    *(uint8_t*)0x7fff001fef43 = t565;
    *(uint8_t*)0x7fff001fef42 = t566;
    *(uint8_t*)0x7fff001fef41 = t567;
    *(uint64_t*)0x7fff001fef40 = v9170;

    // 0x1413427af: mov qword ptr [r8 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t568;
    *(uint8_t*)0x7fff001fef66 = t569;
    *(uint8_t*)0x7fff001fef65 = t570;
    *(uint8_t*)0x7fff001fef64 = t571;
    *(uint8_t*)0x7fff001fef63 = t572;
    *(uint8_t*)0x7fff001fef62 = t573;
    *(uint8_t*)0x7fff001fef61 = t574;
    *(uint64_t*)0x7fff001fef60 = v9203;

    // 0x1413427fd: mov qword ptr [r8 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t575;
    *(uint8_t*)0x7fff001fef96 = t576;
    *(uint8_t*)0x7fff001fef95 = t577;
    *(uint8_t*)0x7fff001fef94 = t578;
    *(uint8_t*)0x7fff001fef93 = t579;
    *(uint8_t*)0x7fff001fef92 = t580;
    *(uint8_t*)0x7fff001fef91 = t581;
    *(uint64_t*)0x7fff001fef90 = v9276;

    // 0x14134283c: mov qword ptr [r8 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t582;
    *(uint8_t*)0x7fff001fef9e = t583;
    *(uint8_t*)0x7fff001fef9d = t584;
    *(uint8_t*)0x7fff001fef9c = t585;
    *(uint8_t*)0x7fff001fef9b = t586;
    *(uint8_t*)0x7fff001fef9a = t587;
    *(uint8_t*)0x7fff001fef99 = t588;
    *(uint64_t*)0x7fff001fef98 = v9338;

    // 0x141342888: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xb9;
    *(uint8_t*)0x7fff001fefde = 0xe;
    *(uint8_t*)0x7fff001fefdd = 0x63;
    *(uint8_t*)0x7fff001fefdc = 0x1e;
    *(uint8_t*)0x7fff001fefdb = 0x8e;
    *(uint8_t*)0x7fff001fefda = 0x35;
    *(uint8_t*)0x7fff001fefd9 = 0x73;
    *(uint64_t*)0x7fff001fefd8 = v9437;

    // 0x1413428a3: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x84;
    *(uint8_t*)0x7fff001fefe6 = 0xbf;
    *(uint8_t*)0x7fff001fefe5 = 0x36;
    *(uint8_t*)0x7fff001fefe4 = 0x5c;
    *(uint8_t*)0x7fff001fefe3 = 0x68;
    *(uint8_t*)0x7fff001fefe2 = 0x41;
    *(uint8_t*)0x7fff001fefe1 = 0xc8;
    *(uint64_t*)0x7fff001fefe0 = v9466;

    // 0x1403d3a2c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x1403d3a31;

    // 0x1403d3a39: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x1403d3a3d;

    // 0xb9146189b3630be7: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t589;
    *(uint8_t*)0xb9146189b3630be7 = t589;

    // 0xb9146189b3630be9: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t590;
    *(uint8_t*)0xb9146189b3630be7 = t590;

    // 0xb9146189b3630beb: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t591;
    *(uint8_t*)0xb9146189b3630be7 = t591;

    // 0xb9146189b3630bed: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t592;
    *(uint8_t*)0xb9146189b3630be7 = t592;

    // 0xb9146189b3630bef: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t593;
    *(uint8_t*)0xb9146189b3630be7 = t593;

    // 0xb9146189b3630bf1: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t594;
    *(uint8_t*)0xb9146189b3630be7 = t594;

    // 0xb9146189b3630bf3: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t595;
    *(uint8_t*)0xb9146189b3630be7 = t595;

    // 0xb9146189b3630bf5: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t596;
    *(uint8_t*)0xb9146189b3630be7 = t596;

    // 0xb9146189b3630bf7: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t597;
    *(uint8_t*)0xb9146189b3630be7 = t597;

    // 0xb9146189b3630bf9: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t598;
    *(uint8_t*)0xb9146189b3630be7 = t598;

    // 0xb9146189b3630bfb: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t599;
    *(uint8_t*)0xb9146189b3630be7 = t599;

    // 0xb9146189b3630bfd: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t600;
    *(uint8_t*)0xb9146189b3630be7 = t600;

    // 0xb9146189b3630bff: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t601;
    *(uint8_t*)0xb9146189b3630be7 = t601;

    // 0xb9146189b3630c01: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t602;
    *(uint8_t*)0xb9146189b3630be7 = t602;

    // 0xb9146189b3630c03: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t603;
    *(uint8_t*)0xb9146189b3630be7 = t603;

    // 0xb9146189b3630c05: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t604;
    *(uint8_t*)0xb9146189b3630be7 = t604;

    // 0xb9146189b3630c07: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t605;
    *(uint8_t*)0xb9146189b3630be7 = t605;

    // 0xb9146189b3630c09: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t606;
    *(uint8_t*)0xb9146189b3630be7 = t606;

    // 0xb9146189b3630c0b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t607;
    *(uint8_t*)0xb9146189b3630be7 = t607;

    // 0xb9146189b3630c0d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t608;
    *(uint8_t*)0xb9146189b3630be7 = t608;

    // 0xb9146189b3630c0f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t609;
    *(uint8_t*)0xb9146189b3630be7 = t609;

    // 0xb9146189b3630c11: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t610;
    *(uint8_t*)0xb9146189b3630be7 = t610;

    // 0xb9146189b3630c13: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t611;
    *(uint8_t*)0xb9146189b3630be7 = t611;

    // 0xb9146189b3630c15: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t612;
    *(uint8_t*)0xb9146189b3630be7 = t612;

    // 0xb9146189b3630c17: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t613;
    *(uint8_t*)0xb9146189b3630be7 = t613;

    // 0xb9146189b3630c19: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t614;
    *(uint8_t*)0xb9146189b3630be7 = t614;

    // 0xb9146189b3630c1b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t615;
    *(uint8_t*)0xb9146189b3630be7 = t615;

    // 0xb9146189b3630c1d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t616;
    *(uint8_t*)0xb9146189b3630be7 = t616;

    // 0xb9146189b3630c1f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t617;
    *(uint8_t*)0xb9146189b3630be7 = t617;

    // 0xb9146189b3630c21: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t618;
    *(uint8_t*)0xb9146189b3630be7 = t618;

    // 0xb9146189b3630c23: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t619;
    *(uint8_t*)0xb9146189b3630be7 = t619;

    // 0xb9146189b3630c25: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t620;
    *(uint8_t*)0xb9146189b3630be7 = t620;

    // 0xb9146189b3630c27: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t621;
    *(uint8_t*)0xb9146189b3630be7 = t621;

    // 0xb9146189b3630c29: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t622;
    *(uint8_t*)0xb9146189b3630be7 = t622;

    // 0xb9146189b3630c2b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t623;
    *(uint8_t*)0xb9146189b3630be7 = t623;

    // 0xb9146189b3630c2d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t624;
    *(uint8_t*)0xb9146189b3630be7 = t624;

    // 0xb9146189b3630c2f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t625;
    *(uint8_t*)0xb9146189b3630be7 = t625;

    // 0xb9146189b3630c31: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t626;
    *(uint8_t*)0xb9146189b3630be7 = t626;

    // 0xb9146189b3630c33: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t627;
    *(uint8_t*)0xb9146189b3630be7 = t627;

    // 0xb9146189b3630c35: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t628;
    *(uint8_t*)0xb9146189b3630be7 = t628;

    // 0xb9146189b3630c37: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t629;
    *(uint8_t*)0xb9146189b3630be7 = t629;

    // 0xb9146189b3630c39: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t630;
    *(uint8_t*)0xb9146189b3630be7 = t630;

    // 0xb9146189b3630c3b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t631;
    *(uint8_t*)0xb9146189b3630be7 = t631;
```
