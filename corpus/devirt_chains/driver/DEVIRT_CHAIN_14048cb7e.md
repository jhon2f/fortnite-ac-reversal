# Devirtualized pseudocode — chain driver_14048cb7e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048cb7e` |
| seed | `0x9bf6bb6947a657ee` |
| insns_emulated | `3648` |
| expected_insns | `834` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25b48` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 829 |
| raw mem_writes | 6580 |
| stmts after lifting | 2063 |
| constant-only writes before fold | 1127 |
| constant-only writes after fold  | 1127 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 545 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25b4a
```

## CSE common sub-expressions

```
    t1 = (v3077 ^ v3075)
    t2 = (v3079 * v3075)
    t3 = (v3090 >> 0x3c)
    t4 = (v3099 >> 0x20)
    t5 = (v3101 >> (zext<64>(extract<7:0>(v3092)) & 0x3f))
    t6 = (v3108 ^ v3086)
    t7 = (v3123 * v3075)
    t8 = (v3136 ^ v3134)
    t9 = (v3138 * v3134)
   t10 = (v3149 >> 0x3c)
   t11 = (v3158 >> 0x20)
   t12 = (v3160 >> (zext<64>(extract<7:0>(v3151)) & 0x3f))
   t13 = (v3167 ^ v3145)
   t14 = (v3174 * v3134)
   t15 = (v3130 ^ v3181)
   t16 = (v3192 ^ v3185)
   t17 = (v3203 ^ v3201)
   t18 = (v3205 * v3201)
   t19 = (v3216 >> 0x3c)
   t20 = (v3225 >> 0x20)
   t21 = (v3227 >> (zext<64>(extract<7:0>(v3218)) & 0x3f))
   t22 = (v3234 ^ v3212)
   t23 = (v3241 * v3201)
   t24 = (v3248 ^ v3181)
   t25 = (v3283 ^ v3270)
   t26 = (v3285 * v3270)
   t27 = (v3296 >> 0x3c)
   t28 = (v3305 >> 0x20)
   t29 = (v3307 >> (zext<64>(extract<7:0>(v3298)) & 0x3f))
   t30 = (v3321 ^ v3252)
   t31 = (v3314 ^ v3292)
   t32 = (v3330 * v3270)
   t33 = (v3337 ^ v3181)
   t34 = (v3350 ^ v3348)
   t35 = (v3352 * v3348)
   t36 = (v3363 >> 0x3c)
   t37 = (v3372 >> 0x20)
   t38 = (v3374 >> (zext<64>(extract<7:0>(v3365)) & 0x3f))
   t39 = (v3388 ^ v3341)
   t40 = (v3381 ^ v3359)
   t41 = (v3397 * v3348)
   t42 = (v3410 ^ v3408)
   t43 = (v3412 * v3408)
   t44 = (v3423 >> 0x3c)
   t45 = (v3432 >> 0x20)
   t46 = (v3434 >> (zext<64>(extract<7:0>(v3425)) & 0x3f))
   t47 = (v3441 ^ v3419)
   t48 = (v3448 * v3408)
   t49 = (v3404 ^ v3455)
   t50 = (v3468 ^ v3466)
   t51 = (v3481 * v3466)
   t52 = (v3492 >> 0x3c)
   t53 = (v3501 >> 0x20)
   t54 = (v3503 >> (zext<64>(extract<7:0>(v3494)) & 0x3f))
   t55 = (v3517 ^ v3459)
   t56 = (v3510 ^ v3488)
   t57 = (v3526 * v3466)
   t58 = (v3533 ^ v3455)
   t59 = (v3544 ^ v3537)
   t60 = (v3546 | v3519)
   t61 = (v3073 ^ v3560)
   t62 = (v3562 * v3560)
   t63 = (v3573 >> 0x3c)
   t64 = (v3582 >> 0x20)
   t65 = (v3584 >> (zext<64>(extract<7:0>(v3575)) & 0x3f))
   t66 = (v3591 ^ v3569)
   t67 = (v3598 * v3560)
   t68 = (v3605 ^ v3455)
   t69 = (v3616 ^ v3609)
   t70 = (v3618 | v3553)
   t71 = concat(0x0, ((v3643 == 1) ? 0x1 : 0x0))
   t72 = (v3323 | v3194)
   t73 = (v3649 | v3390)
   t74 = concat(0x0, ((v3730 == 1) ? 0x1 : 0x0))
   t75 = concat(0x0, ((v3730 == 0) ? 0x1 : 0x0))
   t76 = (v3772 * v3765)
   t77 = (v3778 + v3774)
   t78 = (v3788 * v3765)
   t79 = (v3794 + v3790)
   t80 = (v3780 * 0x600000000400)
   t81 = (v3796 * v2055)
   t82 = (v5191 ^ v5187)
   t83 = (v5193 * v5187)
   t84 = (v5204 >> 0x3c)
   t85 = (v5213 >> 0x20)
   t86 = (v5215 >> (zext<64>(extract<7:0>(v5206)) & 0x3f))
   t87 = (v5222 ^ v5200)
   t88 = (v5229 * v5187)
   t89 = (v5236 ^ v3181)
   t90 = zext<?>(v5271)
   t91 = (v5344 - v5302)
   t92 = (v5189 ^ v5368)
   t93 = (v5370 * v5368)
   t94 = (v5381 >> 0x3c)
   t95 = (v5390 >> 0x20)
   t96 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
   t97 = (v5406 + v5360)
   t98 = (v5408 * v5272)
   t99 = (v5422 - v5420)
  t100 = (v5424 - v5313)
  t101 = (v5399 ^ v5377)
  t102 = (v5440 * v5368)
  t103 = (v5447 ^ v3455)
  t104 = (v5460 - v5302)
  t105 = (v5476 - v5416)
  t106 = (v5506 + v5498)
  t107 = (v5516 + v5420)
  t108 = -(v5582)
  t109 = (v5596 * v5582)
  t110 = (v5598 - v5592)
  t111 = (v5582 + v5616)
  t112 = -(v5616)
  t113 = (v5655 * v5649)
  t114 = (v5667 * v5675)
  t115 = -(v5677)
  t116 = (v5632 * v5693)
  t117 = (v5711 + v5624)
  t118 = (v5750 - v5752)
  t119 = (v5754 * v5778)
  t120 = (v5785 + v5752)
  t121 = (v5814 + v5677)
  t122 = concat(extract<63:8>(v5822), 0x1)
  t123 = concat(extract<63:8>(v5822), 0x67)
  t124 = zext<?>(v5922)
  t125 = (v6089 * v5778)
  t126 = (0x7031d + (v6148 + v5546))
  t127 = (v6338 * v5693)
  t128 = (v6358 + v6346)
  t129 = (v6400 * v5778)
  t130 = (v6501 + v5240)
  t131 = (v6503 + v6535)
  t132 = (v6543 * v6551)
  t133 = (v6535 - v6553)
  t134 = (v6565 + v6557)
  t135 = (v6511 - v6575)
  t136 = (v6597 + v6455)
  t137 = (v6625 + v6575)
  t138 = (v6649 + v6641)
  t139 = (v5451 - v6686)
  t140 = (v6718 + v6710)
  t141 = (v6845 * v6551)
  t142 = (v6835 - v6853)
  t143 = (v6148 + v6857)
  t144 = (v6883 + v6877)
  t145 = (v6927 + v6853)
  t146 = (v6959 + v6951)
  t147 = (v6961 + v6150)
  t148 = (v7145 * v7143)
  t149 = (v7151 >> 0x20)
  t150 = (v7160 >> 0x3c)
  t151 = (v7153 >> (zext<64>(extract<7:0>(v7162)) & 0x3f))
  t152 = (v7169 ^ v7147)
  t153 = (v7178 * v7143)
  t154 = (v7185 ^ v7139)
  t155 = (v7141 << 0x30)
  t156 = (v7196 | v7035)
  t157 = (v7210 * v7189)
  t158 = -(v7212)
  t159 = (v7228 * v7189)
  t160 = (v7234 ^ v7139)
  t161 = (v7236 ^ v7230)
  t162 = (v7250 * v7189)
  t163 = (v7256 - v7252)
  t164 = extract<63:56>(v2048)
  t165 = extract<55:48>(v2048)
  t166 = extract<47:40>(v2048)
  t167 = extract<39:32>(v2048)
  t168 = extract<31:24>(v2048)
  t169 = extract<23:16>(v2048)
  t170 = extract<15:8>(v2048)
  t171 = extract<63:56>(v2050)
  t172 = extract<55:48>(v2050)
  t173 = extract<47:40>(v2050)
  t174 = extract<39:32>(v2050)
  t175 = extract<31:24>(v2050)
  t176 = extract<23:16>(v2050)
  t177 = extract<15:8>(v2050)
  t178 = extract<63:56>(v2054)
  t179 = extract<55:48>(v2054)
  t180 = extract<47:40>(v2054)
  t181 = extract<39:32>(v2054)
  t182 = extract<31:24>(v2054)
  t183 = extract<23:16>(v2054)
  t184 = extract<15:8>(v2054)
  t185 = extract<63:56>(v2058)
  t186 = extract<55:48>(v2058)
  t187 = extract<47:40>(v2058)
  t188 = extract<39:32>(v2058)
  t189 = extract<31:24>(v2058)
  t190 = extract<23:16>(v2058)
  t191 = extract<15:8>(v2058)
  t192 = extract<63:56>(v2056)
  t193 = extract<55:48>(v2056)
  t194 = extract<47:40>(v2056)
  t195 = extract<39:32>(v2056)
  t196 = extract<31:24>(v2056)
  t197 = extract<23:16>(v2056)
  t198 = extract<15:8>(v2056)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2053)
  t207 = extract<55:48>(v2053)
  t208 = extract<47:40>(v2053)
  t209 = extract<39:32>(v2053)
  t210 = extract<31:24>(v2053)
  t211 = extract<23:16>(v2053)
  t212 = extract<15:8>(v2053)
  t213 = extract<63:56>(v2055)
  t214 = extract<55:48>(v2055)
  t215 = extract<47:40>(v2055)
  t216 = extract<39:32>(v2055)
  t217 = extract<31:24>(v2055)
  t218 = extract<23:16>(v2055)
  t219 = extract<15:8>(v2055)
  t220 = extract<63:56>(v2057)
  t221 = extract<55:48>(v2057)
  t222 = extract<47:40>(v2057)
  t223 = extract<39:32>(v2057)
  t224 = extract<31:24>(v2057)
  t225 = extract<23:16>(v2057)
  t226 = extract<15:8>(v2057)
  t227 = extract<63:56>(v2403)
  t228 = extract<55:48>(v2403)
  t229 = extract<47:40>(v2403)
  t230 = extract<39:32>(v2403)
  t231 = extract<31:24>(v2403)
  t232 = extract<23:16>(v2403)
  t233 = extract<15:8>(v2403)
  t234 = extract<63:56>(v2059)
  t235 = extract<55:48>(v2059)
  t236 = extract<47:40>(v2059)
  t237 = extract<39:32>(v2059)
  t238 = extract<31:24>(v2059)
  t239 = extract<23:16>(v2059)
  t240 = extract<15:8>(v2059)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v3181)
  t249 = extract<55:48>(v3181)
  t250 = extract<47:40>(v3181)
  t251 = extract<39:32>(v3181)
  t252 = extract<31:24>(v3181)
  t253 = extract<23:16>(v3181)
  t254 = extract<15:8>(v3181)
  t255 = extract<63:56>(v3073)
  t256 = extract<55:48>(v3073)
  t257 = extract<47:40>(v3073)
  t258 = extract<39:32>(v3073)
  t259 = extract<31:24>(v3073)
  t260 = extract<23:16>(v3073)
  t261 = extract<15:8>(v3073)
  t262 = extract<63:56>(v3806)
  t263 = extract<55:48>(v3806)
  t264 = extract<47:40>(v3806)
  t265 = extract<39:32>(v3806)
  t266 = extract<31:24>(v3806)
  t267 = extract<23:16>(v3806)
  t268 = extract<15:8>(v3806)
  t269 = extract<63:56>(v3821)
  t270 = extract<55:48>(v3821)
  t271 = extract<47:40>(v3821)
  t272 = extract<39:32>(v3821)
  t273 = extract<31:24>(v3821)
  t274 = extract<23:16>(v3821)
  t275 = extract<15:8>(v3821)
  t276 = extract<63:56>(v3849)
  t277 = extract<55:48>(v3849)
  t278 = extract<47:40>(v3849)
  t279 = extract<39:32>(v3849)
  t280 = extract<31:24>(v3849)
  t281 = extract<23:16>(v3849)
  t282 = extract<15:8>(v3849)
  t283 = extract<63:56>(v3862)
  t284 = extract<55:48>(v3862)
  t285 = extract<47:40>(v3862)
  t286 = extract<39:32>(v3862)
  t287 = extract<31:24>(v3862)
  t288 = extract<23:16>(v3862)
  t289 = extract<15:8>(v3862)
  t290 = extract<63:56>(v3875)
  t291 = extract<55:48>(v3875)
  t292 = extract<47:40>(v3875)
  t293 = extract<39:32>(v3875)
  t294 = extract<31:24>(v3875)
  t295 = extract<23:16>(v3875)
  t296 = extract<15:8>(v3875)
  t297 = extract<63:56>(v3890)
  t298 = extract<55:48>(v3890)
  t299 = extract<47:40>(v3890)
  t300 = extract<39:32>(v3890)
  t301 = extract<31:24>(v3890)
  t302 = extract<23:16>(v3890)
  t303 = extract<15:8>(v3890)
  t304 = extract<63:56>(v3903)
  t305 = extract<55:48>(v3903)
  t306 = extract<47:40>(v3903)
  t307 = extract<39:32>(v3903)
  t308 = extract<31:24>(v3903)
  t309 = extract<23:16>(v3903)
  t310 = extract<15:8>(v3903)
  t311 = extract<63:56>(v3916)
  t312 = extract<55:48>(v3916)
  t313 = extract<47:40>(v3916)
  t314 = extract<39:32>(v3916)
  t315 = extract<31:24>(v3916)
  t316 = extract<23:16>(v3916)
  t317 = extract<15:8>(v3916)
  t318 = (extract<31:0>(v5269) & 0x1)
  t319 = extract<63:56>(v5272)
  t320 = extract<55:48>(v5272)
  t321 = extract<47:40>(v5272)
  t322 = extract<39:32>(v5272)
  t323 = extract<31:24>(v5271)
  t324 = extract<23:16>(v5271)
  t325 = extract<15:8>(v5271)
  t326 = extract<63:56>(v5693)
  t327 = extract<55:48>(v5693)
  t328 = extract<47:40>(v5693)
  t329 = extract<39:32>(v5693)
  t330 = extract<63:56>(v5789)
  t331 = extract<55:48>(v5789)
  t332 = extract<47:40>(v5789)
  t333 = extract<39:32>(v5789)
  t334 = extract<31:24>(v5789)
  t335 = extract<23:16>(v5789)
  t336 = extract<15:8>(v5789)
  t337 = ((v3730 == 0) ? 0x1 : 0x0)
  t338 = zext<?>(v5921)
  t339 = extract<63:56>(v6150)
  t340 = extract<55:48>(v6150)
  t341 = extract<47:40>(v6150)
  t342 = extract<39:32>(v6150)
  t343 = extract<31:24>(v6150)
  t344 = extract<23:16>(v6150)
  t345 = extract<15:8>(v6150)
  t346 = extract<63:56>(v5715)
  t347 = extract<55:48>(v5715)
  t348 = extract<47:40>(v5715)
  t349 = extract<39:32>(v5715)
  t350 = extract<31:24>(v5715)
  t351 = extract<23:16>(v5715)
  t352 = extract<15:8>(v5715)
  t353 = extract<63:56>(v6187)
  t354 = extract<55:48>(v6187)
  t355 = extract<47:40>(v6187)
  t356 = extract<39:32>(v6187)
  t357 = extract<31:24>(v6187)
  t358 = extract<23:16>(v6187)
  t359 = extract<15:8>(v6187)
  t360 = extract<63:56>(v6200)
  t361 = extract<55:48>(v6200)
  t362 = extract<47:40>(v6200)
  t363 = extract<39:32>(v6200)
  t364 = extract<31:24>(v6200)
  t365 = extract<23:16>(v6200)
  t366 = extract<15:8>(v6200)
  t367 = extract<63:56>(v5830)
  t368 = extract<55:48>(v5830)
  t369 = extract<47:40>(v5830)
  t370 = extract<39:32>(v5830)
  t371 = extract<31:24>(v5830)
  t372 = extract<23:16>(v5830)
  t373 = extract<15:8>(v5830)
  t374 = extract<63:56>(v6109)
  t375 = extract<55:48>(v6109)
  t376 = extract<47:40>(v6109)
  t377 = extract<39:32>(v6109)
  t378 = extract<31:24>(v6109)
  t379 = extract<23:16>(v6109)
  t380 = extract<15:8>(v6109)
  t381 = extract<63:56>(v6366)
  t382 = extract<55:48>(v6366)
  t383 = extract<47:40>(v6366)
  t384 = extract<39:32>(v6366)
  t385 = extract<31:24>(v6366)
  t386 = extract<23:16>(v6366)
  t387 = extract<15:8>(v6366)
  t388 = extract<63:56>(v6385)
  t389 = extract<55:48>(v6385)
  t390 = extract<47:40>(v6385)
  t391 = extract<39:32>(v6385)
  t392 = extract<31:24>(v6385)
  t393 = extract<23:16>(v6385)
  t394 = extract<15:8>(v6385)
  t395 = extract<63:56>(v6412)
  t396 = extract<55:48>(v6412)
  t397 = extract<47:40>(v6412)
  t398 = extract<39:32>(v6412)
  t399 = extract<31:24>(v6412)
  t400 = extract<23:16>(v6412)
  t401 = extract<15:8>(v6412)
  t402 = extract<63:56>(v6665)
  t403 = extract<55:48>(v6665)
  t404 = extract<47:40>(v6665)
  t405 = extract<39:32>(v6665)
  t406 = extract<31:24>(v6665)
  t407 = extract<23:16>(v6665)
  t408 = extract<15:8>(v6665)
  t409 = extract<63:56>(v7017)
  t410 = extract<55:48>(v7017)
  t411 = extract<47:40>(v7017)
  t412 = extract<39:32>(v7017)
  t413 = extract<31:24>(v7017)
  t414 = extract<23:16>(v7017)
  t415 = extract<15:8>(v7017)
  t416 = extract<63:56>(v7025)
  t417 = extract<55:48>(v7025)
  t418 = extract<47:40>(v7025)
  t419 = extract<39:32>(v7025)
  t420 = extract<31:24>(v7025)
  t421 = extract<23:16>(v7025)
  t422 = extract<15:8>(v7025)
  t423 = extract<63:56>(v7057)
  t424 = extract<55:48>(v7057)
  t425 = extract<47:40>(v7057)
  t426 = extract<39:32>(v7057)
  t427 = extract<31:24>(v7057)
  t428 = extract<23:16>(v7057)
  t429 = extract<15:8>(v7057)
  t430 = extract<63:56>(v7055)
  t431 = extract<55:48>(v7055)
  t432 = extract<47:40>(v7055)
  t433 = extract<39:32>(v7055)
  t434 = extract<31:24>(v7055)
  t435 = extract<23:16>(v7055)
  t436 = extract<15:8>(v7055)
  t437 = extract<7:0>(v7203)
  t438 = (0x2 * extract<7:0>(v7203))
  t439 = (0x3 * extract<7:0>(v7203))
  t440 = (0x4 * extract<7:0>(v7203))
  t441 = (0x5 * extract<7:0>(v7203))
  t442 = (0x6 * extract<7:0>(v7203))
  t443 = (0x7 * extract<7:0>(v7203))
  t444 = (0x8 * extract<7:0>(v7203))
  t445 = (0x9 * extract<7:0>(v7203))
  t446 = (0xa * extract<7:0>(v7203))
  t447 = (0xb * extract<7:0>(v7203))
  t448 = (0xc * extract<7:0>(v7203))
  t449 = (0xd * extract<7:0>(v7203))
  t450 = (0xe * extract<7:0>(v7203))
  t451 = (0xf * extract<7:0>(v7203))
  t452 = (0x10 * extract<7:0>(v7203))
  t453 = (0x11 * extract<7:0>(v7203))
  t454 = (0x12 * extract<7:0>(v7203))
  t455 = (0x13 * extract<7:0>(v7203))
  t456 = (0x14 * extract<7:0>(v7203))
  t457 = (0x15 * extract<7:0>(v7203))
  t458 = (0x16 * extract<7:0>(v7203))
  t459 = (0x17 * extract<7:0>(v7203))
  t460 = (0x18 * extract<7:0>(v7203))
  t461 = (0x19 * extract<7:0>(v7203))
  t462 = (0x1a * extract<7:0>(v7203))
  t463 = (0x1b * extract<7:0>(v7203))
  t464 = (0x1c * extract<7:0>(v7203))
  t465 = (0x1d * extract<7:0>(v7203))
  t466 = (0x1e * extract<7:0>(v7203))
  t467 = (0x1f * extract<7:0>(v7203))
  t468 = (0x20 * extract<7:0>(v7203))
  t469 = (0x21 * extract<7:0>(v7203))
  t470 = (0x22 * extract<7:0>(v7203))
  t471 = (0x23 * extract<7:0>(v7203))
  t472 = (0x24 * extract<7:0>(v7203))
  t473 = (0x25 * extract<7:0>(v7203))
  t474 = (0x26 * extract<7:0>(v7203))
  t475 = (0x27 * extract<7:0>(v7203))
  t476 = (0x28 * extract<7:0>(v7203))
  t477 = (0x29 * extract<7:0>(v7203))
  t478 = (0x2a * extract<7:0>(v7203))
  t479 = (0x2b * extract<7:0>(v7203))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425ff041: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401c181e: mov rbp, rsp
    rbp = v2770;

    // 0x1401c1828: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1401c1830: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1401c183f: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1401c185b: mov rsi, rax
    rsi = v2829;

    // 0x1401c1869: mov r8, rdi
    r8 = v2849;

    // 0x1401c18a9: mov r11, r10
    r11 = v2908;

    // 0x1401c18dc: mov rdx, r10
    rdx = v2970;

    // 0x1401c18ed: mov rsi, r10
    rsi = v2985;

    // 0x1401c18fe: sub rax, rcx
    rax = v3019;

    // 0x1401c1904: add rbx, rcx
    rbx = v3035;

    // 0x1401c1907: or rdx, r11
    rdx = v2910;

    // 0x1401c1912: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1401c1924: mov r11, rdx
    r11 = v3073;

    // 0x1401c1927: xor r11, rsi
    r11 = t1;

    // 0x1401c192a: imul r11, rsi
    r11 = t2;

    // 0x1401c192e: mov rcx, r11
    rcx = v3086;

    // 0x1401c1931: shr rcx, 0x3c
    rcx = t3;

    // 0x1401c1935: mov r14, r11
    r14 = v3086;

    // 0x1401c1938: shr r14, 0x20
    r14 = t4;

    // 0x1401c193c: shr r14, cl
    r14 = t5;

    // 0x1401c193f: add rbx, rax
    rbx = v3043;

    // 0x1401c1942: xor r14, r11
    r14 = t6;

    // 0x1401c1945: imul r14, rsi
    r14 = t7;

    // 0x1401c1953: mov r11, rdx
    r11 = v3073;

    // 0x1401c1956: xor r11, rax
    r11 = t8;

    // 0x1401c1959: imul r11, rax
    r11 = t9;

    // 0x1401c195d: mov rcx, r11
    rcx = v3145;

    // 0x1401c1960: shr rcx, 0x3c
    rcx = t10;

    // 0x1401c1964: mov rsi, r11
    rsi = v3145;

    // 0x1401c1967: shr rsi, 0x20
    rsi = t11;

    // 0x1401c196b: shr rsi, cl
    rsi = t12;

    // 0x1401c196e: xor rsi, r11
    rsi = t13;

    // 0x1401c1971: imul rsi, rax
    rsi = t14;

    // 0x1401c1975: xor r14, rsi
    r14 = t15;

    // 0x1401c1982: xor r11, r14
    r11 = t16;

    // 0x1401c198f: mov r15, rdx
    r15 = v3073;

    // 0x1401c1992: xor r15, r14
    r15 = t17;

    // 0x1401c1995: imul r15, r14
    r15 = t18;

    // 0x1401c1999: mov rcx, r15
    rcx = v3212;

    // 0x1401c199c: shr rcx, 0x3c
    rcx = t19;

    // 0x1401c19a0: mov rax, r15
    rax = v3212;

    // 0x1401c19a3: shr rax, 0x20
    rax = t20;

    // 0x1401c19a7: shr rax, cl
    rax = t21;

    // 0x1401c19aa: xor rax, r15
    rax = t22;

    // 0x1401c19ad: imul rax, r14
    rax = t23;

    // 0x1401c19b1: xor rax, rsi
    rax = t24;

    // 0x1401c19c9: mov r12, rdx
    r12 = v3073;

    // 0x1401c19cc: xor r12, r15
    r12 = t25;

    // 0x1401c19cf: imul r12, r15
    r12 = t26;

    // 0x1401c19d3: mov rcx, r12
    rcx = v3292;

    // 0x1401c19d6: shr rcx, 0x3c
    rcx = t27;

    // 0x1401c19da: mov r14, r12
    r14 = v3292;

    // 0x1401c19dd: shr r14, 0x20
    r14 = t28;

    // 0x1401c19e1: shr r14, cl
    r14 = t29;

    // 0x1401c19ee: xor r13, rax
    r13 = t30;

    // 0x1401c19f1: xor r14, r12
    r14 = t31;

    // 0x1401c19f4: imul r14, r15
    r14 = t32;

    // 0x1401c19f8: xor r14, rsi
    r14 = t33;

    // 0x1401c1a05: mov r15, rdx
    r15 = v3073;

    // 0x1401c1a08: xor r15, r12
    r15 = t34;

    // 0x1401c1a0b: imul r15, r12
    r15 = t35;

    // 0x1401c1a0f: mov rcx, r15
    rcx = v3359;

    // 0x1401c1a12: shr rcx, 0x3c
    rcx = t36;

    // 0x1401c1a16: mov rax, r15
    rax = v3359;

    // 0x1401c1a19: shr rax, 0x20
    rax = t37;

    // 0x1401c1a1d: shr rax, cl
    rax = t38;

    // 0x1401c1a2a: xor rsi, r14
    rsi = t39;

    // 0x1401c1a2d: xor rax, r15
    rax = t40;

    // 0x1401c1a30: imul rax, r12
    rax = t41;

    // 0x1401c1a3e: mov r12, rdx
    r12 = v3073;

    // 0x1401c1a41: xor r12, r15
    r12 = t42;

    // 0x1401c1a44: imul r12, r15
    r12 = t43;

    // 0x1401c1a48: mov rcx, r12
    rcx = v3419;

    // 0x1401c1a4b: shr rcx, 0x3c
    rcx = t44;

    // 0x1401c1a4f: mov r14, r12
    r14 = v3419;

    // 0x1401c1a52: shr r14, 0x20
    r14 = t45;

    // 0x1401c1a56: shr r14, cl
    r14 = t46;

    // 0x1401c1a59: xor r14, r12
    r14 = t47;

    // 0x1401c1a5c: imul r14, r15
    r14 = t48;

    // 0x1401c1a60: xor rax, r14
    rax = t49;

    // 0x1401c1a6d: mov r9, rdx
    r9 = v3073;

    // 0x1401c1a77: xor r9, r15
    r9 = t50;

    // 0x1401c1a7a: imul r9, r15
    r9 = t51;

    // 0x1401c1a7e: mov rcx, r9
    rcx = v3488;

    // 0x1401c1a81: shr rcx, 0x3c
    rcx = t52;

    // 0x1401c1a85: mov r12, r9
    r12 = v3488;

    // 0x1401c1a88: shr r12, 0x20
    r12 = t53;

    // 0x1401c1a8c: shr r12, cl
    r12 = t54;

    // 0x1401c1a99: xor rcx, rax
    rcx = t55;

    // 0x1401c1a9c: xor r12, r9
    r12 = t56;

    // 0x1401c1a9f: imul r12, r15
    r12 = t57;

    // 0x1401c1aa3: xor r12, r14
    r12 = t58;

    // 0x1401c1ab0: xor r15, r12
    r15 = t59;

    // 0x1401c1ab3: or r15, rcx
    r15 = t60;

    // 0x1401c1ac0: xor rdx, rax
    rdx = t61;

    // 0x1401c1ac3: imul rdx, rax
    rdx = t62;

    // 0x1401c1ac7: mov rcx, rdx
    rcx = v3569;

    // 0x1401c1aca: shr rcx, 0x3c
    rcx = t63;

    // 0x1401c1ace: mov r12, rdx
    r12 = v3569;

    // 0x1401c1ad1: shr r12, 0x20
    r12 = t64;

    // 0x1401c1ad5: shr r12, cl
    r12 = t65;

    // 0x1401c1ad8: xor r12, rdx
    r12 = t66;

    // 0x1401c1adb: imul r12, rax
    r12 = t67;

    // 0x1401c1adf: xor r12, r14
    r12 = t68;

    // 0x1401c1aec: xor rax, r12
    rax = t69;

    // 0x1401c1aef: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2908;

    // 0x1401c1af5: mov r12, qword ptr [rbp - 0x68]
    r12 = v2807;

    // 0x1401c1afc: or rax, r15
    rax = t70;

    // 0x1401c1b04: sete al
    rax = t71;

    // 0x1401c1b07: or r13, r11
    r13 = t72;

    // 0x1401c1b0c: mov r15, rdx
    r15 = v3625;

    // 0x1401c1b0f: mov r9, rax
    r9 = v3656;

    // 0x1401c1b1d: mov rcx, rax
    rcx = v3678;

    // 0x1401c1b20: or rcx, qword ptr [rbp - 0x98]
    rcx = v2970;

    // 0x1401c1b32: or r13, rsi
    r13 = t73;

    // 0x1401c1b35: sete dl
    rdx = t74;

    // 0x1401c1b3c: setne al
    rax = t75;

    // 0x1401c1b46: or rax, rcx
    rax = v3745;

    // 0x1401c1b49: or rax, r9
    rax = v3758;

    // 0x1401c1b56: imul rcx, rax
    rcx = t76;

    // 0x1401c1b64: add r9, rcx
    r9 = t77;

    // 0x1401c1b71: imul rcx, rax
    rcx = t78;

    // 0x1401c1b7f: add rdx, rcx
    rdx = t79;

    // 0x1401c1b82: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x1401c1b89: imul r9, qword ptr [rax + 0x48]
    r9 = t80;

    // 0x1401c1b95: imul rdx, qword ptr [rax + 0x100]
    rdx = t81;

    // 0x1401c1ba4: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1401c1bae: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1401c1bb6: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1401c1bbe: mov rdx, qword ptr [rax + 0x50]
    rdx = v2054;

    // 0x1401c1bc9: mov r9, qword ptr [rax + 0xc0]
    r9 = v2390;

    // 0x1401c1bd0: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1401c1bde: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x1401c1bec: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1401c1c12: mov r13, r12
    r13 = v3629;

    // 0x1401c1c2c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2829;

    // 0x1401c1c3a: sub rcx, rdx
    rcx = v3987;

    // 0x1401c1c40: add rax, rdx
    rax = v4003;

    // 0x1401c1c43: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3051;

    // 0x1401c1c4b: add rax, rcx
    rax = v4011;

    // 0x1401c1c9e: add rdi, rdx
    rdi = v4094;

    // 0x1401c1ca1: imul rdi, qword ptr [rbp - 0x10]
    rdi = v4106;

    // 0x1401c1cc3: add rax, rcx
    rax = v4156;

    // 0x1401c1cf9: sub rax, r8
    rax = v4203;

    // 0x1401c1d04: add rdx, r8
    rdx = v4227;

    // 0x1401c1d07: add rdx, rax
    rdx = v4235;

    // 0x1401c1d24: mov rbx, r9
    rbx = v3888;

    // 0x1401c1d3b: mov r10, r12
    r10 = v4174;

    // 0x1401c1d3e: xor r10, rax
    r10 = v4291;

    // 0x1401c1d45: mov rcx, r10
    rcx = v4302;

    // 0x1401c1d4c: mov r15, r10
    r15 = v4302;

    // 0x1401c1d60: mov r11, r12
    r11 = v4174;

    // 0x1401c1d63: xor r11, r9
    r11 = v4331;

    // 0x1401c1d6a: mov rcx, r11
    rcx = v4342;

    // 0x1401c1d71: mov r8, r11
    r8 = v4342;

    // 0x1401c1d93: mov r9, r12
    r9 = v4174;

    // 0x1401c1d96: xor r9, rax
    r9 = v4393;

    // 0x1401c1d9d: mov rcx, r9
    rcx = v4404;

    // 0x1401c1da4: mov r10, r9
    r10 = v4404;

    // 0x1401c1df9: mov r10, r12
    r10 = v4174;

    // 0x1401c1dfc: xor r10, r9
    r10 = v4527;

    // 0x1401c1e03: mov rcx, r10
    rcx = v4538;

    // 0x1401c1e0a: mov r11, r10
    r11 = v4538;

    // 0x1401c1e46: mov r10, r12
    r10 = v4174;

    // 0x1401c1e49: xor r10, r9
    r10 = v4628;

    // 0x1401c1e50: mov rcx, r10
    rcx = v4639;

    // 0x1401c1e57: mov r11, r10
    r11 = v4639;

    // 0x1401c1e5e: shr r11, cl
    r11 = v4654;

    // 0x1401c1e97: mov r10, r12
    r10 = v4174;

    // 0x1401c1e9a: xor r10, r9
    r10 = v4724;

    // 0x1401c1ea1: mov rcx, r10
    rcx = v4735;

    // 0x1401c1ea8: mov r8, r10
    r8 = v4735;

    // 0x1401c1ed1: mov r9, r12
    r9 = v4174;

    // 0x1401c1ed4: xor r9, rdi
    r9 = v4788;

    // 0x1401c1edb: mov rcx, r9
    rcx = v4799;

    // 0x1401c1ee2: mov rdx, r9
    rdx = v4799;

    // 0x1401c1f0d: mov r8, r12
    r8 = v4174;

    // 0x1401c1f10: xor r8, rdi
    r8 = v4855;

    // 0x1401c1f17: mov rcx, r8
    rcx = v4866;

    // 0x1401c1f1e: mov r9, r8
    r9 = v4866;

    // 0x1401c1f66: mov r9, r12
    r9 = v4174;

    // 0x1401c1f70: xor r9, r8
    r9 = v4973;

    // 0x1401c1f77: mov rcx, r9
    rcx = v4995;

    // 0x1401c1f7e: mov r10, r9
    r10 = v4995;

    // 0x1401c1fb0: mov r9, rcx
    r9 = v5066;

    // 0x1401c1fc1: mov r8, r12
    r8 = v4174;

    // 0x1401c1fc4: xor r8, rdi
    r8 = v5086;

    // 0x1401c1fcb: mov rcx, r8
    rcx = v5097;

    // 0x1401c1fd2: mov r10, r8
    r10 = v5097;

    // 0x1401c1fed: mov rcx, r10
    rcx = v5137;

    // 0x1401c1ff0: sub rcx, rax
    rcx = v5155;

    // 0x1401c2004: add r8, rax
    r8 = v4942;

    // 0x1401c2011: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3073;

    // 0x1401c2018: mov rdx, r11
    rdx = v5189;

    // 0x1401c201b: xor rdx, rax
    rdx = t82;

    // 0x1401c201e: imul rdx, rax
    rdx = t83;

    // 0x1401c2022: mov rcx, rdx
    rcx = v5200;

    // 0x1401c2025: shr rcx, 0x3c
    rcx = t84;

    // 0x1401c2029: mov r12, rdx
    r12 = v5200;

    // 0x1401c202c: shr r12, 0x20
    r12 = t85;

    // 0x1401c2030: shr r12, cl
    r12 = t86;

    // 0x1401c2033: xor r12, rdx
    r12 = t87;

    // 0x1401c2036: imul r12, rax
    r12 = t88;

    // 0x1401c203a: xor r12, qword ptr [rbp - 0x18]
    r12 = t89;

    // 0x1401c2041: mov rax, qword ptr [rbp - 0x10]
    rax = v2940;

    // 0x1401c204b: mov r9, qword ptr [rbp - 0x38]
    r9 = v3732;

    // 0x1401c204f: and r9d, eax
    r9 = t90;

    // 0x1401c2062: sub rdi, r8
    rdi = v5292;

    // 0x1401c2065: imul rdi, rdx
    rdi = v5294;

    // 0x1401c206c: lea rbx, [r8 + rdi]
    rbx = v5302;

    // 0x1401c2088: mov rsi, r12
    rsi = v5240;

    // 0x1401c208b: sub rsi, r8
    rsi = v5342;

    // 0x1401c208e: sub rsi, rdi
    rsi = t91;

    // 0x1401c2091: sub rsi, rdx
    rsi = v5352;

    // 0x1401c209e: xor r11, r10
    r11 = t92;

    // 0x1401c20a1: imul r11, r10
    r11 = t93;

    // 0x1401c20a5: mov rcx, r11
    rcx = v5377;

    // 0x1401c20a8: shr rcx, 0x3c
    rcx = t94;

    // 0x1401c20ac: mov r15, r11
    r15 = v5377;

    // 0x1401c20af: shr r15, 0x20
    r15 = t95;

    // 0x1401c20b3: shr r15, cl
    r15 = t96;

    // 0x1401c20c0: add rax, rsi
    rax = t97;

    // 0x1401c20c3: imul rax, r9
    rax = t98;

    // 0x1401c20c7: lea r9, [rdx + rax]
    r9 = v5416;

    // 0x1401c20d5: sub rsi, r9
    rsi = t99;

    // 0x1401c20d8: sub rsi, rbx
    rsi = t100;

    // 0x1401c20db: xor r15, r11
    r15 = t101;

    // 0x1401c20de: imul r15, r10
    r15 = t102;

    // 0x1401c20e2: xor r15, r14
    r15 = t103;

    // 0x1401c20e5: mov rcx, r15
    rcx = v5451;

    // 0x1401c20e8: sub rcx, r8
    rcx = v5458;

    // 0x1401c20eb: sub rcx, rdi
    rcx = t104;

    // 0x1401c20ee: sub rcx, rdx
    rcx = v5468;

    // 0x1401c20f1: sub rcx, rax
    rcx = t105;

    // 0x1401c20f4: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3678;

    // 0x1401c20fc: sub rcx, rsi
    rcx = v5484;

    // 0x1401c2109: add rax, rcx
    rax = t106;

    // 0x1401c2113: add rbx, r9
    rbx = t107;

    // 0x1401c2116: add rbx, rsi
    rbx = v5524;

    // 0x1401c2119: mov r8, qword ptr [rbp - 0x50]
    r8 = v3656;

    // 0x1401c2121: add rbx, rax
    rbx = v5532;

    // 0x1401c2124: mov rdi, r13
    rdi = v3944;

    // 0x1401c212f: mov rax, qword ptr [rbp - 0x78]
    rax = v4035;

    // 0x1401c2136: mov r14, qword ptr [rbp - 0x40]
    r14 = v3849;

    // 0x1401c213a: sub rax, r14
    rax = t108;

    // 0x1401c213d: imul rax, qword ptr [rbp - 0x18]
    rax = v5584;

    // 0x1401c214c: imul r9, r14
    r9 = t109;

    // 0x1401c2150: sub r9, rax
    r9 = t110;

    // 0x1401c2153: mov r11, qword ptr [rbp - 0x10]
    r11 = v5325;

    // 0x1401c215b: add r9, rax
    r9 = v5592;

    // 0x1401c215e: add r14, r9
    r14 = t111;

    // 0x1401c2161: neg r9
    r9 = t112;

    // 0x1401c2164: or r8, rdx
    r8 = v5492;

    // 0x1401c2167: mov rcx, r11
    rcx = v5610;

    // 0x1401c216a: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3875;

    // 0x1401c217f: imul rdx, r10
    rdx = t113;

    // 0x1401c2191: add rdx, rsi
    rdx = v5657;

    // 0x1401c2194: mov r13, qword ptr [rbp - 0x38]
    r13 = v5272;

    // 0x1401c2198: imul rdx, r13
    rdx = t114;

    // 0x1401c219c: sub rsi, rdx
    rsi = t115;

    // 0x1401c21a3: or r8, r13
    r8 = v5675;

    // 0x1401c21aa: imul r9, r8
    r9 = t116;

    // 0x1401c21ae: add r9, r14
    r9 = t117;

    // 0x1401c21bf: or r14, qword ptr [rbp - 0xf8]
    r14 = v3693;

    // 0x1401c21c6: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3862;

    // 0x1401c21ca: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3903;

    // 0x1401c21d1: sub rdi, r8
    rdi = t118;

    // 0x1401c21d4: or r14, r11
    r14 = v5610;

    // 0x1401c21d7: mov r11, qword ptr [rbp - 0x50]
    r11 = v3656;

    // 0x1401c21db: or r14, r11
    r14 = v5769;

    // 0x1401c21de: or r14, r13
    r14 = v5675;

    // 0x1401c21e1: imul rdi, r14
    rdi = t119;

    // 0x1401c21e5: add rdi, r8
    rdi = t120;

    // 0x1401c21fa: add rdi, r10
    rdi = v5649;

    // 0x1401c21fd: add rdi, rdx
    rdi = t121;

    // 0x1401c2200: add rsi, rdi
    rsi = v5822;

    // 0x1401c2203: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2829;

    // 0x1401c220a: mov r8, qword ptr [rbp - 0x98]
    r8 = v2970;

    // 0x1401c2214: mov rdx, rcx
    rdx = v5849;

    // 0x1401c2217: mov dil, byte ptr [rbp - 1]
    rdi = t122;

    // 0x1401c221b: or dil, al
    rdi = t123;

    // 0x1401c2223: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5044;

    // 0x1401c2234: mov r10, qword ptr [rbp - 0x100]
    r10 = v3745;

    // 0x1401c223b: or r10b, r8b
    r10 = t75;

    // 0x1401c224c: movzx edx, r10b
    rdx = t124;

    // 0x1401c2267: mov rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x1401c2273: add rdx, rax
    rdx = v5962;

    // 0x1401c2276: mov rax, qword ptr [rbp - 0x78]
    rax = v4035;

    // 0x1401c227a: mov rcx, rax
    rcx = v5980;

    // 0x1401c2290: mov r11, rax
    r11 = v5980;

    // 0x1401c229d: and r10, r13
    r10 = v6006;

    // 0x1401c22aa: mov rcx, r11
    rcx = v6004;

    // 0x1401c22bc: or rax, rcx
    rax = v6042;

    // 0x1401c22bf: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3890;

    // 0x1401c22c6: sub rcx, rax
    rcx = v6087;

    // 0x1401c22c9: imul rcx, r14
    rcx = t125;

    // 0x1401c22cd: add rcx, rax
    rcx = v6097;

    // 0x1401c22d0: mov r11, rcx
    r11 = v6101;

    // 0x1401c22d3: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4695;

    // 0x1401c22e1: mov r8, qword ptr [rbp - 0x130]
    r8 = v2794;

    // 0x1401c22e8: mov rcx, r8
    rcx = v6120;

    // 0x1401c22eb: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4174;

    // 0x1401c22f2: sub rcx, r10
    rcx = v6122;

    // 0x1401c2308: lea rdi, [r13 + rbx + 0x7031d]
    rdi = t126;

    // 0x1401c2314: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2673;

    // 0x1401c2322: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5789;

    // 0x1401c232a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3806;

    // 0x1401c2358: mov r9, qword ptr [rbp - 0x20]
    r9 = v5066;

    // 0x1401c235c: or rax, r9
    rax = v6246;

    // 0x1401c2367: sub rdi, rsi
    rdi = v6250;

    // 0x1401c2385: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6282;

    // 0x1401c238a: add rax, rdx
    rax = v6296;

    // 0x1401c2390: sub rdi, rsi
    rdi = v6292;

    // 0x1401c2396: mov r8, qword ptr [rbp - 0x10]
    r8 = v5325;

    // 0x1401c239e: sub rcx, rdi
    rcx = v6308;

    // 0x1401c23a1: imul rcx, qword ptr [rbp - 0x40]
    rcx = t127;

    // 0x1401c23a6: add rdx, rsi
    rdx = v6296;

    // 0x1401c23a9: add rdx, rdi
    rdx = v6350;

    // 0x1401c23ac: add rdx, rcx
    rdx = t128;

    // 0x1401c23b6: mov rax, qword ptr [rbp - 0x128]
    rax = v3821;

    // 0x1401c23c4: mov rax, qword ptr [rbp - 0x120]
    rax = v3916;

    // 0x1401c23cb: sub rax, r10
    rax = v6398;

    // 0x1401c23ce: imul rax, r14
    rax = t129;

    // 0x1401c23d2: add rax, r10
    rax = v6408;

    // 0x1401c23ed: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4444;

    // 0x1401c23f4: mov rcx, rdi
    rcx = v6441;

    // 0x1401c23f7: mov r14, qword ptr [rbp - 0x90]
    r14 = v3836;

    // 0x1401c2414: sub rdi, rax
    rdi = v6441;

    // 0x1401c241a: mov r11, rdi
    r11 = v6463;

    // 0x1401c2421: add rax, rsi
    rax = v6481;

    // 0x1401c2424: sub r11, rsi
    r11 = v6479;

    // 0x1401c2431: add rsi, r12
    rsi = t130;

    // 0x1401c2434: sub rcx, rax
    rcx = v6447;

    // 0x1401c2444: mov r9, r8
    r9 = v6332;

    // 0x1401c244b: sub r11, rdi
    r11 = v6493;

    // 0x1401c244e: add rsi, r11
    rsi = t131;

    // 0x1401c2451: mov r10, qword ptr [rbp - 0x38]
    r10 = v5272;

    // 0x1401c2455: imul rsi, r10
    rsi = t132;

    // 0x1401c2459: sub r11, rsi
    r11 = t133;

    // 0x1401c2466: add r8, r11
    r8 = t134;

    // 0x1401c2469: add rsi, rdi
    rsi = v6553;

    // 0x1401c246c: mov r12, qword ptr [rbp - 0x80]
    r12 = v3678;

    // 0x1401c2474: sub rcx, rsi
    rcx = t135;

    // 0x1401c2477: sub rcx, r8
    rcx = v6589;

    // 0x1401c247a: add rcx, rdx
    rcx = t136;

    // 0x1401c247d: mov rdi, r14
    rdi = v6445;

    // 0x1401c2480: mov r14, qword ptr [rbp - 0x108]
    r14 = v3888;

    // 0x1401c2487: add rax, rdi
    rax = v6613;

    // 0x1401c248d: add rax, rsi
    rax = t137;

    // 0x1401c2490: add rax, r8
    rax = v6633;

    // 0x1401c249d: add rdx, rax
    rdx = t138;

    // 0x1401c24a0: mov r11, qword ptr [rbp - 0x50]
    r11 = v3656;

    // 0x1401c24a8: add rdx, rcx
    rdx = v6651;

    // 0x1401c24bc: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4463;

    // 0x1401c24c7: mov r8, r9
    r8 = v6529;

    // 0x1401c24ca: sub r15, rdx
    r15 = t139;

    // 0x1401c24cd: sub r15, rax
    r15 = v6702;

    // 0x1401c24da: add rcx, r15
    rcx = t140;

    // 0x1401c24e0: add rdx, rax
    rdx = v6728;

    // 0x1401c24f4: add rax, rcx
    rax = v6746;

    // 0x1401c2508: mov r9, qword ptr [rbp - 0x28]
    r9 = v4924;

    // 0x1401c2510: lea rcx, [rax + r13]
    rcx = v6148;

    // 0x1401c2519: sub rax, rcx
    rax = v6781;

    // 0x1401c2526: add rdx, rax
    rdx = v6799;

    // 0x1401c2529: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6801;

    // 0x1401c2542: sub rax, rsi
    rax = v6813;

    // 0x1401c2552: imul rdi, r10
    rdi = t141;

    // 0x1401c2556: sub rax, rdi
    rax = t142;

    // 0x1401c2559: add r13, rax
    r13 = t143;

    // 0x1401c256e: sub rax, r13
    rax = v6857;

    // 0x1401c2571: add rax, r8
    rax = t144;

    // 0x1401c2578: add r9, r14
    r9 = v6615;

    // 0x1401c257b: add r9, rcx
    r9 = v6903;

    // 0x1401c2581: add r9, rsi
    r9 = v6919;

    // 0x1401c2584: add r9, rdi
    r9 = t145;

    // 0x1401c2587: add r9, r13
    r9 = v6935;

    // 0x1401c258a: add r9, rax
    r9 = v6943;

    // 0x1401c2597: add rax, r9
    rax = t146;

    // 0x1401c259a: add rax, qword ptr [rbp - 0x30]
    rax = t147;

    // 0x1401c259e: mov r12, rbx
    r12 = v6163;

    // 0x1401c25a8: pop rbp
    rbp = v2057;

    // 0x14038ef1d: mov rsp, r12
    rsp = v6977;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5715;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6187;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6200;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5830;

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
    r9 = v6109;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6366;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6385;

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
    rdx = v6412;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7011;

    // 0x14014ff7b: mov rax, rcx
    rax = v7005;

    // 0x14014ff88: mov r10, rsi
    r10 = v7139;

    // 0x14014ff8b: imul r10, r8
    r10 = t148;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7147;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t149;

    // 0x14014ff96: mov rcx, r10
    rcx = v7147;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t150;

    // 0x14014ff9d: shr rbx, cl
    rbx = t151;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7061;

    // 0x14014ffa3: xor rbx, r10
    rbx = t152;

    // 0x14014ffa6: imul rbx, r8
    rbx = t153;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t154;

    // 0x14014ffad: shl rax, 0x30
    rax = t155;

    // 0x14014ffb1: or rax, r9
    rax = t156;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t157;

    // 0x14014ffc9: neg rcx
    rcx = t158;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t159;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t160;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t161;

    // 0x14014fff8: imul rdx, rbx
    rdx = t162;

    // 0x140150003: sub r9, rdx
    r9 = t163;

    // 0x140150006: mov rdx, rax
    rdx = v7203;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t164;
    *(uint8_t*)0x7fff001fee4e = t165;
    *(uint8_t*)0x7fff001fee4d = t166;
    *(uint8_t*)0x7fff001fee4c = t167;
    *(uint8_t*)0x7fff001fee4b = t168;
    *(uint8_t*)0x7fff001fee4a = t169;
    *(uint8_t*)0x7fff001fee49 = t170;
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
    *(uint8_t*)0x7fff001fee77 = t171;
    *(uint8_t*)0x7fff001fee76 = t172;
    *(uint8_t*)0x7fff001fee75 = t173;
    *(uint8_t*)0x7fff001fee74 = t174;
    *(uint8_t*)0x7fff001fee73 = t175;
    *(uint8_t*)0x7fff001fee72 = t176;
    *(uint8_t*)0x7fff001fee71 = t177;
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
    *(uint8_t*)0x7fff001fee97 = t178;
    *(uint8_t*)0x7fff001fee96 = t179;
    *(uint8_t*)0x7fff001fee95 = t180;
    *(uint8_t*)0x7fff001fee94 = t181;
    *(uint8_t*)0x7fff001fee93 = t182;
    *(uint8_t*)0x7fff001fee92 = t183;
    *(uint8_t*)0x7fff001fee91 = t184;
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
    *(uint8_t*)0x7fff001feecf = t185;
    *(uint8_t*)0x7fff001feece = t186;
    *(uint8_t*)0x7fff001feecd = t187;
    *(uint8_t*)0x7fff001feecc = t188;
    *(uint8_t*)0x7fff001feecb = t189;
    *(uint8_t*)0x7fff001feeca = t190;
    *(uint8_t*)0x7fff001feec9 = t191;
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
    *(uint8_t*)0x7fff001fee27 = t192;
    *(uint8_t*)0x7fff001fee26 = t193;
    *(uint8_t*)0x7fff001fee25 = t194;
    *(uint8_t*)0x7fff001fee24 = t195;
    *(uint8_t*)0x7fff001fee23 = t196;
    *(uint8_t*)0x7fff001fee22 = t197;
    *(uint8_t*)0x7fff001fee21 = t198;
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
    *(uint8_t*)0x7fff001fef2f = t199;
    *(uint8_t*)0x7fff001fef2e = t200;
    *(uint8_t*)0x7fff001fef2d = t201;
    *(uint8_t*)0x7fff001fef2c = t202;
    *(uint8_t*)0x7fff001fef2b = t203;
    *(uint8_t*)0x7fff001fef2a = t204;
    *(uint8_t*)0x7fff001fef29 = t205;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t206;
    *(uint8_t*)0x7fff001fef3e = t207;
    *(uint8_t*)0x7fff001fef3d = t208;
    *(uint8_t*)0x7fff001fef3c = t209;
    *(uint8_t*)0x7fff001fef3b = t210;
    *(uint8_t*)0x7fff001fef3a = t211;
    *(uint8_t*)0x7fff001fef39 = t212;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t213;
    *(uint8_t*)0x7fff001fef46 = t214;
    *(uint8_t*)0x7fff001fef45 = t215;
    *(uint8_t*)0x7fff001fef44 = t216;
    *(uint8_t*)0x7fff001fef43 = t217;
    *(uint8_t*)0x7fff001fef42 = t218;
    *(uint8_t*)0x7fff001fef41 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef97 = t227;
    *(uint8_t*)0x7fff001fef96 = t228;
    *(uint8_t*)0x7fff001fef95 = t229;
    *(uint8_t*)0x7fff001fef94 = t230;
    *(uint8_t*)0x7fff001fef93 = t231;
    *(uint8_t*)0x7fff001fef92 = t232;
    *(uint8_t*)0x7fff001fef91 = t233;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t234;
    *(uint8_t*)0x7fff001fef9e = t235;
    *(uint8_t*)0x7fff001fef9d = t236;
    *(uint8_t*)0x7fff001fef9c = t237;
    *(uint8_t*)0x7fff001fef9b = t238;
    *(uint8_t*)0x7fff001fef9a = t239;
    *(uint8_t*)0x7fff001fef99 = t240;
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
    *(uint8_t*)0x7fff001fefb7 = t241;
    *(uint8_t*)0x7fff001fefb6 = t242;
    *(uint8_t*)0x7fff001fefb5 = t243;
    *(uint8_t*)0x7fff001fefb4 = t244;
    *(uint8_t*)0x7fff001fefb3 = t245;
    *(uint8_t*)0x7fff001fefb2 = t246;
    *(uint8_t*)0x7fff001fefb1 = t247;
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

    // 0x14048cb95: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425ff052: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425ff063: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1401c181d: push rbp
    *(uint8_t*)0x7fff001fee37 = t220;
    *(uint8_t*)0x7fff001fee36 = t221;
    *(uint8_t*)0x7fff001fee35 = t222;
    *(uint8_t*)0x7fff001fee34 = t223;
    *(uint8_t*)0x7fff001fee33 = t224;
    *(uint8_t*)0x7fff001fee32 = t225;
    *(uint8_t*)0x7fff001fee31 = t226;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401c1838: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2794;

    // 0x1401c1847: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x89;
    *(uint8_t*)0x7fff001fedce = 0x47;
    *(uint8_t*)0x7fff001fedcd = 0x8d;
    *(uint8_t*)0x7fff001fedcc = 0x97;
    *(uint8_t*)0x7fff001fedcb = 0xa7;
    *(uint8_t*)0x7fff001fedca = 0x3e;
    *(uint8_t*)0x7fff001fedc9 = 0x90;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x1401c185e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2829;

    // 0x1401c188e: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xe458b7dcd1335117;

    // 0x1401c1891: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1401c18a2: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xe458b7dcd1335118;

    // 0x1401c18ac: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2908;

    // 0x1401c18bd: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x2cd93b4d6fef9ac8;

    // 0x1401c18c4: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2940;

    // 0x1401c18d5: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x2cd93b4d6fef9ac7;

    // 0x1401c18df: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2970;

    // 0x1401c18f0: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1401c18f7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3000;

    // 0x1401c190a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3051;

    // 0x1401c19b4: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t248;
    *(uint8_t*)0x7fff001fee1e = t249;
    *(uint8_t*)0x7fff001fee1d = t250;
    *(uint8_t*)0x7fff001fee1c = t251;
    *(uint8_t*)0x7fff001fee1b = t252;
    *(uint8_t*)0x7fff001fee1a = t253;
    *(uint8_t*)0x7fff001fee19 = t254;
    *(uint64_t*)0x7fff001fee18 = v3181;

    // 0x1401c19c2: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1401c1a70: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t255;
    *(uint8_t*)0x7fff001fed6e = t256;
    *(uint8_t*)0x7fff001fed6d = t257;
    *(uint8_t*)0x7fff001fed6c = t258;
    *(uint8_t*)0x7fff001fed6b = t259;
    *(uint8_t*)0x7fff001fed6a = t260;
    *(uint8_t*)0x7fff001fed69 = t261;
    *(uint64_t*)0x7fff001fed68 = v3073;

    // 0x1401c1b12: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3656;

    // 0x1401c1b19: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3678;

    // 0x1401c1b27: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3693;

    // 0x1401c1b38: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3732;

    // 0x1401c1b3f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3745;

    // 0x1401c1b8e: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t262;
    *(uint8_t*)0x7fff001fed1e = t263;
    *(uint8_t*)0x7fff001fed1d = t264;
    *(uint8_t*)0x7fff001fed1c = t265;
    *(uint8_t*)0x7fff001fed1b = t266;
    *(uint8_t*)0x7fff001fed1a = t267;
    *(uint8_t*)0x7fff001fed19 = t268;
    *(uint64_t*)0x7fff001fed18 = v3806;

    // 0x1401c1b9d: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t269;
    *(uint8_t*)0x7fff001fed0e = t270;
    *(uint8_t*)0x7fff001fed0d = t271;
    *(uint8_t*)0x7fff001fed0c = t272;
    *(uint8_t*)0x7fff001fed0b = t273;
    *(uint8_t*)0x7fff001fed0a = t274;
    *(uint8_t*)0x7fff001fed09 = t275;
    *(uint64_t*)0x7fff001fed08 = v3821;

    // 0x1401c1ba7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x10;
    *(uint8_t*)0x7fff001feda6 = 0x40;
    *(uint8_t*)0x7fff001feda5 = 0x86;
    *(uint8_t*)0x7fff001feda4 = 0xc2;
    *(uint8_t*)0x7fff001feda3 = 0xdf;
    *(uint8_t*)0x7fff001feda2 = 0x52;
    *(uint8_t*)0x7fff001feda1 = 0x2d;
    *(uint64_t*)0x7fff001feda0 = v3836;

    // 0x1401c1bb2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t276;
    *(uint8_t*)0x7fff001fedf6 = t277;
    *(uint8_t*)0x7fff001fedf5 = t278;
    *(uint8_t*)0x7fff001fedf4 = t279;
    *(uint8_t*)0x7fff001fedf3 = t280;
    *(uint8_t*)0x7fff001fedf2 = t281;
    *(uint8_t*)0x7fff001fedf1 = t282;
    *(uint64_t*)0x7fff001fedf0 = v3849;

    // 0x1401c1bba: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t283;
    *(uint8_t*)0x7fff001fedde = t284;
    *(uint8_t*)0x7fff001feddd = t285;
    *(uint8_t*)0x7fff001feddc = t286;
    *(uint8_t*)0x7fff001feddb = t287;
    *(uint8_t*)0x7fff001fedda = t288;
    *(uint8_t*)0x7fff001fedd9 = t289;
    *(uint64_t*)0x7fff001fedd8 = v3862;

    // 0x1401c1bc2: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t290;
    *(uint8_t*)0x7fff001fed56 = t291;
    *(uint8_t*)0x7fff001fed55 = t292;
    *(uint8_t*)0x7fff001fed54 = t293;
    *(uint8_t*)0x7fff001fed53 = t294;
    *(uint8_t*)0x7fff001fed52 = t295;
    *(uint8_t*)0x7fff001fed51 = t296;
    *(uint64_t*)0x7fff001fed50 = v3875;

    // 0x1401c1bd7: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t297;
    *(uint8_t*)0x7fff001fed26 = t298;
    *(uint8_t*)0x7fff001fed25 = t299;
    *(uint8_t*)0x7fff001fed24 = t300;
    *(uint8_t*)0x7fff001fed23 = t301;
    *(uint8_t*)0x7fff001fed22 = t302;
    *(uint8_t*)0x7fff001fed21 = t303;
    *(uint64_t*)0x7fff001fed20 = v3890;

    // 0x1401c1be5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t304;
    *(uint8_t*)0x7fff001fed4e = t305;
    *(uint8_t*)0x7fff001fed4d = t306;
    *(uint8_t*)0x7fff001fed4c = t307;
    *(uint8_t*)0x7fff001fed4b = t308;
    *(uint8_t*)0x7fff001fed4a = t309;
    *(uint8_t*)0x7fff001fed49 = t310;
    *(uint64_t*)0x7fff001fed48 = v3903;

    // 0x1401c1bf3: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t311;
    *(uint8_t*)0x7fff001fed16 = t312;
    *(uint8_t*)0x7fff001fed15 = t313;
    *(uint8_t*)0x7fff001fed14 = t314;
    *(uint8_t*)0x7fff001fed13 = t315;
    *(uint8_t*)0x7fff001fed12 = t316;
    *(uint8_t*)0x7fff001fed11 = t317;
    *(uint64_t*)0x7fff001fed10 = v3916;

    // 0x1401c1c04: mov qword ptr [rax + rbx], rdx
    *(uint8_t*)0x7fff001ff03f = t290;
    *(uint8_t*)0x7fff001ff03e = t291;
    *(uint8_t*)0x7fff001ff03d = t292;
    *(uint8_t*)0x7fff001ff03c = t293;
    *(uint8_t*)0x7fff001ff03b = t294;
    *(uint8_t*)0x7fff001ff03a = t295;
    *(uint8_t*)0x7fff001ff039 = t296;
    *(uint64_t*)0x7fff001ff038 = v3875;

    // 0x1401c1c5c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4035;

    // 0x1401c1d27: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3888;

    // 0x1401c1db8: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xff;
    *(uint8_t*)0x7fff001fed44 = 0xfe;
    *(uint8_t*)0x7fff001fed43 = 0xbf;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xc2;
    *(uint64_t*)0x7fff001fed40 = v4444;

    // 0x1401c1dc2: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x27;
    *(uint8_t*)0x7fff001fedee = 0xd7;
    *(uint8_t*)0x7fff001feded = 0x95;
    *(uint8_t*)0x7fff001fedec = 0x38;
    *(uint8_t*)0x7fff001fedeb = 0xd4;
    *(uint8_t*)0x7fff001fedea = 0x1d;
    *(uint8_t*)0x7fff001fede9 = 0xc9;
    *(uint64_t*)0x7fff001fede8 = v4463;

    // 0x1401c1de5: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xe4;
    *(uint8_t*)0x7fff001fed5e = 0xfa;
    *(uint8_t*)0x7fff001fed5d = 0xf6;
    *(uint8_t*)0x7fff001fed5c = 0x14;
    *(uint8_t*)0x7fff001fed5b = 0x7e;
    *(uint8_t*)0x7fff001fed5a = 0x8a;
    *(uint8_t*)0x7fff001fed59 = 0x23;
    *(uint64_t*)0x7fff001fed58 = v4507;

    // 0x1401c1e2d: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xcf;
    *(uint8_t*)0x7fff001fed66 = 0x18;
    *(uint8_t*)0x7fff001fed65 = 0xe9;
    *(uint8_t*)0x7fff001fed64 = 0x51;
    *(uint8_t*)0x7fff001fed63 = 0x58;
    *(uint8_t*)0x7fff001fed62 = 0x6b;
    *(uint8_t*)0x7fff001fed61 = 0xb2;
    *(uint64_t*)0x7fff001fed60 = v4594;

    // 0x1401c1e39: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1401c1e7b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x3e;
    *(uint8_t*)0x7fff001fed76 = 0xca;
    *(uint8_t*)0x7fff001fed75 = 0x27;
    *(uint8_t*)0x7fff001fed74 = 0x9e;
    *(uint8_t*)0x7fff001fed73 = 0xf1;
    *(uint8_t*)0x7fff001fed72 = 0xf7;
    *(uint8_t*)0x7fff001fed71 = 0x95;
    *(uint64_t*)0x7fff001fed70 = v4695;

    // 0x1401c1e89: mov dword ptr [rbp - 0x5c], r8d
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1401c1ebc: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4283;

    // 0x1401c1f44: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4924;

    // 0x1401c1f51: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xdd;
    *(uint8_t*)0x7fff001fed8e = 0xb6;
    *(uint8_t*)0x7fff001fed8d = 0x77;
    *(uint8_t*)0x7fff001fed8c = 0x7e;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0x7d;
    *(uint64_t*)0x7fff001fed88 = v4953;

    // 0x1401c1f69: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4174;

    // 0x1401c1f9f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x93;
    *(uint8_t*)0x7fff001fed96 = 0xd3;
    *(uint8_t*)0x7fff001fed95 = 0x59;
    *(uint8_t*)0x7fff001fed94 = 0x1c;
    *(uint8_t*)0x7fff001fed93 = 0xce;
    *(uint8_t*)0x7fff001fed92 = 0x2;
    *(uint8_t*)0x7fff001fed91 = 0xa9;
    *(uint64_t*)0x7fff001fed90 = v5044;

    // 0x1401c1fb3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5066;

    // 0x1401c1fe6: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xee;
    *(uint8_t*)0x7fff001fed7e = 0x14;
    *(uint8_t*)0x7fff001fed7d = 0x7c;
    *(uint8_t*)0x7fff001fed7c = 0xe;
    *(uint8_t*)0x7fff001fed7b = 0x7c;
    *(uint8_t*)0x7fff001fed7a = 0x6;
    *(uint8_t*)0x7fff001fed79 = 0x64;
    *(uint64_t*)0x7fff001fed78 = v5137;

    // 0x1401c2047: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5251;

    // 0x1401c204f: and r9d, eax
    *(bytes<0>*)<sym> = t318;

    // 0x1401c2052: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t319;
    *(uint8_t*)0x7fff001fedfe = t320;
    *(uint8_t*)0x7fff001fedfd = t321;
    *(uint8_t*)0x7fff001fedfc = t322;
    *(uint8_t*)0x7fff001fedfb = t323;
    *(uint8_t*)0x7fff001fedfa = t324;
    *(uint8_t*)0x7fff001fedf9 = t325;
    *(uint64_t*)0x7fff001fedf8 = v5272;

    // 0x1401c2080: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5325;

    // 0x1401c21a6: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t326;
    *(uint8_t*)0x7fff001fedf6 = t327;
    *(uint8_t*)0x7fff001fedf5 = t328;
    *(uint8_t*)0x7fff001fedf4 = t329;
    *(uint8_t*)0x7fff001fedf3 = t323;
    *(uint8_t*)0x7fff001fedf2 = t324;
    *(uint8_t*)0x7fff001fedf1 = t325;
    *(uint64_t*)0x7fff001fedf0 = v5693;

    // 0x1401c21e8: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t330;
    *(uint8_t*)0x7fff001fedde = t331;
    *(uint8_t*)0x7fff001feddd = t332;
    *(uint8_t*)0x7fff001feddc = t333;
    *(uint8_t*)0x7fff001feddb = t334;
    *(uint8_t*)0x7fff001fedda = t335;
    *(uint8_t*)0x7fff001fedd9 = t336;
    *(uint64_t*)0x7fff001fedd8 = v5789;

    // 0x1401c224c: movzx edx, r10b
    *(bytes<0>*)<sym> = t337;
    *(bytes<0>*)<sym> = t338;

    // 0x1401c22a2: cmp r10, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401c22b0: cmp r10, rcx
    *(bytes<0>*)<sym> = v6008;

    // 0x1401c2310: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t339;
    *(uint8_t*)0x7fff001fee06 = t340;
    *(uint8_t*)0x7fff001fee05 = t341;
    *(uint8_t*)0x7fff001fee04 = t342;
    *(uint8_t*)0x7fff001fee03 = t343;
    *(uint8_t*)0x7fff001fee02 = t344;
    *(uint8_t*)0x7fff001fee01 = t345;
    *(uint64_t*)0x7fff001fee00 = v6150;

    // 0x1401c231b: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = t339;
    *(uint8_t*)0x7fff001fee46 = t340;
    *(uint8_t*)0x7fff001fee45 = t341;
    *(uint8_t*)0x7fff001fee44 = t342;
    *(uint8_t*)0x7fff001fee43 = t343;
    *(uint8_t*)0x7fff001fee42 = t344;
    *(uint8_t*)0x7fff001fee41 = t345;
    *(uint64_t*)0x7fff001fee40 = v6150;

    // 0x1401c231e: mov qword ptr [rbx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t346;
    *(uint8_t*)0x7fff001fee4e = t347;
    *(uint8_t*)0x7fff001fee4d = t348;
    *(uint8_t*)0x7fff001fee4c = t349;
    *(uint8_t*)0x7fff001fee4b = t350;
    *(uint8_t*)0x7fff001fee4a = t351;
    *(uint8_t*)0x7fff001fee49 = t352;
    *(uint64_t*)0x7fff001fee48 = v5715;

    // 0x1401c2326: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t353;
    *(uint8_t*)0x7fff001fee76 = t354;
    *(uint8_t*)0x7fff001fee75 = t355;
    *(uint8_t*)0x7fff001fee74 = t356;
    *(uint8_t*)0x7fff001fee73 = t357;
    *(uint8_t*)0x7fff001fee72 = t358;
    *(uint8_t*)0x7fff001fee71 = t359;
    *(uint64_t*)0x7fff001fee70 = v6187;

    // 0x1401c2331: mov qword ptr [rbx + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t360;
    *(uint8_t*)0x7fff001fee8e = t361;
    *(uint8_t*)0x7fff001fee8d = t362;
    *(uint8_t*)0x7fff001fee8c = t363;
    *(uint8_t*)0x7fff001fee8b = t364;
    *(uint8_t*)0x7fff001fee8a = t365;
    *(uint8_t*)0x7fff001fee89 = t366;
    *(uint64_t*)0x7fff001fee88 = v6200;

    // 0x1401c2335: mov qword ptr [rbx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t367;
    *(uint8_t*)0x7fff001fee96 = t368;
    *(uint8_t*)0x7fff001fee95 = t369;
    *(uint8_t*)0x7fff001fee94 = t370;
    *(uint8_t*)0x7fff001fee93 = t371;
    *(uint8_t*)0x7fff001fee92 = t372;
    *(uint8_t*)0x7fff001fee91 = t373;
    *(uint64_t*)0x7fff001fee90 = v5830;

    // 0x1401c2339: mov qword ptr [rbx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5972;

    // 0x1401c2340: mov qword ptr [rbx + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t374;
    *(uint8_t*)0x7fff001fef2e = t375;
    *(uint8_t*)0x7fff001fef2d = t376;
    *(uint8_t*)0x7fff001fef2c = t377;
    *(uint8_t*)0x7fff001fef2b = t378;
    *(uint8_t*)0x7fff001fef2a = t379;
    *(uint8_t*)0x7fff001fef29 = t380;
    *(uint64_t*)0x7fff001fef28 = v6109;

    // 0x1401c23af: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t381;
    *(uint8_t*)0x7fff001fef36 = t382;
    *(uint8_t*)0x7fff001fef35 = t383;
    *(uint8_t*)0x7fff001fef34 = t384;
    *(uint8_t*)0x7fff001fef33 = t385;
    *(uint8_t*)0x7fff001fef32 = t386;
    *(uint8_t*)0x7fff001fef31 = t387;
    *(uint64_t*)0x7fff001fef30 = v6366;

    // 0x1401c23bd: mov qword ptr [rbx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t388;
    *(uint8_t*)0x7fff001fef46 = t389;
    *(uint8_t*)0x7fff001fef45 = t390;
    *(uint8_t*)0x7fff001fef44 = t391;
    *(uint8_t*)0x7fff001fef43 = t392;
    *(uint8_t*)0x7fff001fef42 = t393;
    *(uint8_t*)0x7fff001fef41 = t394;
    *(uint64_t*)0x7fff001fef40 = v6385;

    // 0x1401c23d5: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t395;
    *(uint8_t*)0x7fff001fefb6 = t396;
    *(uint8_t*)0x7fff001fefb5 = t397;
    *(uint8_t*)0x7fff001fefb4 = t398;
    *(uint8_t*)0x7fff001fefb3 = t399;
    *(uint8_t*)0x7fff001fefb2 = t400;
    *(uint8_t*)0x7fff001fefb1 = t401;
    *(uint64_t*)0x7fff001fefb0 = v6412;

    // 0x1401c24ab: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t402;
    *(uint8_t*)0x7fff001fefde = t403;
    *(uint8_t*)0x7fff001fefdd = t404;
    *(uint8_t*)0x7fff001fefdc = t405;
    *(uint8_t*)0x7fff001fefdb = t406;
    *(uint8_t*)0x7fff001fefda = t407;
    *(uint8_t*)0x7fff001fefd9 = t408;
    *(uint64_t*)0x7fff001fefd8 = v6665;

    // 0x1401c24f7: mov qword ptr [rbx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6758;

    // 0x14038ef20: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = 0x14038ef25;

    // 0x14038ef2d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x14038ef31;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t409;
    *(uint8_t*)0x7fff001feff6 = t410;
    *(uint8_t*)0x7fff001feff5 = t411;
    *(uint8_t*)0x7fff001feff4 = t412;
    *(uint8_t*)0x7fff001feff3 = t413;
    *(uint8_t*)0x7fff001feff2 = t414;
    *(uint8_t*)0x7fff001feff1 = t415;
    *(uint64_t*)0x7fff001feff0 = v7017;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t416;
    *(uint8_t*)0x7fff001fefee = t417;
    *(uint8_t*)0x7fff001fefed = t418;
    *(uint8_t*)0x7fff001fefec = t419;
    *(uint8_t*)0x7fff001fefeb = t420;
    *(uint8_t*)0x7fff001fefea = t421;
    *(uint8_t*)0x7fff001fefe9 = t422;
    *(uint64_t*)0x7fff001fefe8 = v7025;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t423;
    *(uint8_t*)0x7fff001fefe6 = t424;
    *(uint8_t*)0x7fff001fefe5 = t425;
    *(uint8_t*)0x7fff001fefe4 = t426;
    *(uint8_t*)0x7fff001fefe3 = t427;
    *(uint8_t*)0x7fff001fefe2 = t428;
    *(uint8_t*)0x7fff001fefe1 = t429;
    *(uint64_t*)0x7fff001fefe0 = v7057;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t430;
    *(uint8_t*)0x7fff001fefde = t431;
    *(uint8_t*)0x7fff001fefdd = t432;
    *(uint8_t*)0x7fff001fefdc = t433;
    *(uint8_t*)0x7fff001fefdb = t434;
    *(uint8_t*)0x7fff001fefda = t435;
    *(uint8_t*)0x7fff001fefd9 = t436;
    *(uint64_t*)0x7fff001fefd8 = v7055;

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
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;
```
