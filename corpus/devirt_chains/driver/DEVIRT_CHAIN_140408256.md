# Devirtualized pseudocode — chain driver_140408256

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140408256` |
| seed | `0x5b507aaa9027db5d` |
| insns_emulated | `4000` |
| expected_insns | `1210` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25b18` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1146 |
| raw mem_writes | 7025 |
| stmts after lifting | 8171 |
| constant-only writes before fold | 7049 |
| constant-only writes after fold  | 7049 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 6276 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25b1a
```

## CSE common sub-expressions

```
    t1 = (v3026 ^ v3024)
    t2 = (v3028 * v3024)
    t3 = (v3039 >> 0x3c)
    t4 = (v3048 >> 0x20)
    t5 = (v3050 >> (zext<64>(extract<7:0>(v3041)) & 0x3f))
    t6 = (v3066 ^ v3064)
    t7 = (v3068 * v3064)
    t8 = (v3079 >> 0x3c)
    t9 = (v3088 >> 0x20)
   t10 = (v3090 >> (zext<64>(extract<7:0>(v3081)) & 0x3f))
   t11 = (v3057 ^ v3035)
   t12 = (v3104 * v3024)
   t13 = (v3097 ^ v3075)
   t14 = (v3115 * v3064)
   t15 = (v3122 ^ v3111)
   t16 = (v3133 ^ v3126)
   t17 = (v3166 ^ v3153)
   t18 = (v3168 * v3153)
   t19 = (v3179 >> 0x3c)
   t20 = (v3188 >> 0x20)
   t21 = (v3190 >> (zext<64>(extract<7:0>(v3181)) & 0x3f))
   t22 = (v3197 ^ v3175)
   t23 = (v3204 * v3153)
   t24 = (v3211 ^ v3111)
   t25 = (v3233 ^ v3215)
   t26 = (v3244 ^ v3242)
   t27 = (v3246 * v3242)
   t28 = (v3257 >> 0x3c)
   t29 = (v3266 >> 0x20)
   t30 = (v3268 >> (zext<64>(extract<7:0>(v3259)) & 0x3f))
   t31 = (v3275 ^ v3253)
   t32 = (v3282 * v3242)
   t33 = (v3289 ^ v3111)
   t34 = (v3304 ^ v3302)
   t35 = (v3308 * v3302)
   t36 = (v3319 >> 0x3c)
   t37 = (v3328 >> 0x20)
   t38 = (v3330 >> (zext<64>(extract<7:0>(v3321)) & 0x3f))
   t39 = (v3344 ^ v3293)
   t40 = (v3337 ^ v3315)
   t41 = (v3364 * v3302)
   t42 = (v3377 ^ v3375)
   t43 = (v3379 * v3375)
   t44 = (v3390 >> 0x3c)
   t45 = (v3399 >> 0x20)
   t46 = (v3401 >> (zext<64>(extract<7:0>(v3392)) & 0x3f))
   t47 = (v3408 ^ v3386)
   t48 = (v3415 * v3375)
   t49 = (v3422 ^ v3371)
   t50 = (v3473 ^ v3471)
   t51 = (v3475 * v3471)
   t52 = (v3486 >> 0x3c)
   t53 = (v3495 >> 0x20)
   t54 = (v3497 >> (zext<64>(extract<7:0>(v3488)) & 0x3f))
   t55 = (v3504 ^ v3482)
   t56 = (v3511 * v3471)
   t57 = (v3518 ^ v3371)
   t58 = concat(0x7fff001fee, ((v3548 == 1) ? 0x1 : 0x0))
   t59 = (v3558 ^ v3556)
   t60 = (v3560 * v3556)
   t61 = (v3571 >> 0x3c)
   t62 = (v3580 >> 0x20)
   t63 = (v3582 >> (zext<64>(extract<7:0>(v3573)) & 0x3f))
   t64 = (v3589 ^ v3567)
   t65 = (v3596 * v3556)
   t66 = (v3603 ^ v3371)
   t67 = concat(extract<63:8>(v2403), ((v3622 == 1) ? 0x1 : 0x0))
   t68 = (v3632 ^ v3630)
   t69 = (v3634 * v3630)
   t70 = (v3645 >> 0x3c)
   t71 = (v3654 >> 0x20)
   t72 = (v3656 >> (zext<64>(extract<7:0>(v3647)) & 0x3f))
   t73 = (v3672 ^ v3670)
   t74 = (v3674 * v3670)
   t75 = (v3685 >> 0x3c)
   t76 = (v3694 >> 0x20)
   t77 = (v3696 >> (zext<64>(extract<7:0>(v3687)) & 0x3f))
   t78 = (v3663 ^ v3641)
   t79 = (v3710 * v3630)
   t80 = (v3703 ^ v3681)
   t81 = (v3721 * v3670)
   t82 = (v3717 ^ v3728)
   t83 = concat(0xb15622ea73966b, ((v3747 == 1) ? 0x1 : 0x0))
   t84 = (v3768 ^ v3755)
   t85 = (v3770 * v3755)
   t86 = (v3781 >> 0x3c)
   t87 = (v3790 >> 0x20)
   t88 = (v3792 >> (zext<64>(extract<7:0>(v3783)) & 0x3f))
   t89 = (v3799 ^ v3777)
   t90 = (v3806 * v3755)
   t91 = (v3813 ^ v3728)
   t92 = concat(0xee58d8dd38bb98, ((v3843 == 1) ? 0x1 : 0x0))
   t93 = (v3853 ^ v3851)
   t94 = (v3855 * v3851)
   t95 = (v3866 >> 0x3c)
   t96 = (v3875 >> 0x20)
   t97 = (v3877 >> (zext<64>(extract<7:0>(v3868)) & 0x3f))
   t98 = (v3884 ^ v3862)
   t99 = (v3891 * v3851)
  t100 = (v3898 ^ v3728)
  t101 = concat(extract<63:8>(v3862), ((v3917 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v3959)
  t103 = concat(extract<63:8>(v3960), (((v3917 == 1) ? 0x1 : 0x0) & ((v3843 == 1) ? 0x1 : 0x0)))
  t104 = concat(extract<63:8>(v3960), ((((v3917 == 1) ? 0x1 : 0x0) & ((v3843 == 1) ? 0x1 : 0x0)) & ((v3747 == 1) ? 0x1 : 0x0)))
  t105 = zext<?>(v3977)
  t106 = concat(extract<63:8>(v2403), (((v3622 == 1) ? 0x1 : 0x0) & ((v3548 == 1) ? 0x1 : 0x0)))
  t107 = concat(extract<63:8>(v2403), ((((v3622 == 1) ? 0x1 : 0x0) & ((v3548 == 1) ? 0x1 : 0x0)) & ((v3465 == 1) ? 0x1 : 0x0)))
  t108 = zext<?>(v4009)
  t109 = (v3235 | v3135)
  t110 = (v4055 | v3346)
  t111 = concat(0x0, ((v4280 == 1) ? 0x1 : 0x0))
  t112 = (v6531 ^ v6527)
  t113 = (v6533 * v6527)
  t114 = (v6544 >> 0x3c)
  t115 = (v6553 >> 0x20)
  t116 = (v6555 >> (zext<64>(extract<7:0>(v6546)) & 0x3f))
  t117 = (v6562 ^ v6540)
  t118 = (v6569 * v6527)
  t119 = (v6576 ^ v3111)
  t120 = (v6634 + v6626)
  t121 = concat(0x0, ((v3548 == 1) ? 0x1 : 0x0))
  t122 = concat(0x0, (((v3548 == 1) ? 0x1 : 0x0) & ((v3465 == 1) ? 0x1 : 0x0)))
  t123 = concat(0x0, ((((v3548 == 1) ? 0x1 : 0x0) & ((v3465 == 1) ? 0x1 : 0x0)) & ((v3622 == 1) ? 0x1 : 0x0)))
  t124 = zext<?>(v6695)
  t125 = (v6711 ^ v6707)
  t126 = (v6713 * v6707)
  t127 = (v6724 >> 0x3c)
  t128 = (v6733 >> 0x20)
  t129 = (v6735 >> (zext<64>(extract<7:0>(v6726)) & 0x3f))
  t130 = (v6742 ^ v6720)
  t131 = (v6749 * v6707)
  t132 = (v6756 ^ v3371)
  t133 = (v6810 + v6802)
  t134 = (v6822 ^ v6820)
  t135 = (v6824 * v6820)
  t136 = (v6835 >> 0x3c)
  t137 = (v6844 >> 0x20)
  t138 = (v6846 >> (zext<64>(extract<7:0>(v6837)) & 0x3f))
  t139 = (v6853 ^ v6831)
  t140 = (v6860 * v6820)
  t141 = (v6867 ^ v3728)
  t142 = concat(extract<63:8>(v6871), ((v3843 == 1) ? 0x1 : 0x0))
  t143 = concat(extract<63:8>(v6871), (((v3843 == 1) ? 0x1 : 0x0) & ((v3747 == 1) ? 0x1 : 0x0)))
  t144 = concat(extract<63:8>(v6871), ((((v3843 == 1) ? 0x1 : 0x0) & ((v3747 == 1) ? 0x1 : 0x0)) & ((v3917 == 1) ? 0x1 : 0x0)))
  t145 = zext<?>(v6948)
  t146 = (v6995 + v6987)
  t147 = concat(0x0, ((v4280 == 0) ? 0x1 : 0x0))
  t148 = concat(0x0, (((v4280 == 0) ? 0x1 : 0x0) | 0x1))
  t149 = concat(0x0, ((((v4280 == 0) ? 0x1 : 0x0) | 0x1) & 0xa3))
  t150 = (v7348 - v7350)
  t151 = zext<?>(v7410)
  t152 = (v7352 * v7413)
  t153 = (v7431 + v7350)
  t154 = (v7350 - v7454)
  t155 = (v7508 - v7454)
  t156 = (v7578 & v7574)
  t157 = (0x10 + v7576)
  t158 = (v7587 & v7574)
  t159 = (v7576 >> 0x26)
  t160 = zext<?>(v7629)
  t161 = (v7630 << 0x26)
  t162 = (v7638 | v7589)
  t163 = (v7652 * v7645)
  t164 = (v7654 - v7658)
  t165 = (v7645 - v7658)
  t166 = (v8407 - v8409)
  t167 = (v8411 * v8419)
  t168 = (v8421 + v8409)
  t169 = (v8502 - v8500)
  t170 = (v8504 * v8419)
  t171 = (v8512 + v8500)
  t172 = (v8708 + v6580)
  t173 = (v8758 + v8756)
  t174 = (v9187 * v9185)
  t175 = (v9193 >> 0x20)
  t176 = (v9202 >> 0x3c)
  t177 = (v9195 >> (zext<64>(extract<7:0>(v9204)) & 0x3f))
  t178 = (v9211 ^ v9189)
  t179 = (v9220 * v9185)
  t180 = (v9227 ^ v9181)
  t181 = (v9252 * v9231)
  t182 = -(v9254)
  t183 = (v9270 * v9231)
  t184 = (v9276 ^ v9181)
  t185 = (v9278 ^ v9272)
  t186 = (v9292 * v9231)
  t187 = (v9298 - v9294)
  t188 = extract<63:56>(v2048)
  t189 = extract<55:48>(v2048)
  t190 = extract<47:40>(v2048)
  t191 = extract<39:32>(v2048)
  t192 = extract<31:24>(v2048)
  t193 = extract<23:16>(v2048)
  t194 = extract<15:8>(v2048)
  t195 = extract<63:56>(v2050)
  t196 = extract<55:48>(v2050)
  t197 = extract<47:40>(v2050)
  t198 = extract<39:32>(v2050)
  t199 = extract<31:24>(v2050)
  t200 = extract<23:16>(v2050)
  t201 = extract<15:8>(v2050)
  t202 = extract<63:56>(v2054)
  t203 = extract<55:48>(v2054)
  t204 = extract<47:40>(v2054)
  t205 = extract<39:32>(v2054)
  t206 = extract<31:24>(v2054)
  t207 = extract<23:16>(v2054)
  t208 = extract<15:8>(v2054)
  t209 = extract<63:56>(v2058)
  t210 = extract<55:48>(v2058)
  t211 = extract<47:40>(v2058)
  t212 = extract<39:32>(v2058)
  t213 = extract<31:24>(v2058)
  t214 = extract<23:16>(v2058)
  t215 = extract<15:8>(v2058)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2051)
  t224 = extract<55:48>(v2051)
  t225 = extract<47:40>(v2051)
  t226 = extract<39:32>(v2051)
  t227 = extract<31:24>(v2051)
  t228 = extract<23:16>(v2051)
  t229 = extract<15:8>(v2051)
  t230 = extract<63:56>(v2053)
  t231 = extract<55:48>(v2053)
  t232 = extract<47:40>(v2053)
  t233 = extract<39:32>(v2053)
  t234 = extract<31:24>(v2053)
  t235 = extract<23:16>(v2053)
  t236 = extract<15:8>(v2053)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2057)
  t245 = extract<55:48>(v2057)
  t246 = extract<47:40>(v2057)
  t247 = extract<39:32>(v2057)
  t248 = extract<31:24>(v2057)
  t249 = extract<23:16>(v2057)
  t250 = extract<15:8>(v2057)
  t251 = extract<63:56>(v2403)
  t252 = extract<55:48>(v2403)
  t253 = extract<47:40>(v2403)
  t254 = extract<39:32>(v2403)
  t255 = extract<31:24>(v2403)
  t256 = extract<23:16>(v2403)
  t257 = extract<15:8>(v2403)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<63:56>(v3135)
  t273 = extract<55:48>(v3135)
  t274 = extract<47:40>(v3135)
  t275 = extract<39:32>(v3135)
  t276 = extract<31:24>(v3135)
  t277 = extract<23:16>(v3135)
  t278 = extract<15:8>(v3135)
  t279 = extract<63:56>(v2794)
  t280 = extract<55:48>(v2794)
  t281 = extract<47:40>(v2794)
  t282 = extract<39:32>(v2794)
  t283 = extract<31:24>(v2794)
  t284 = extract<23:16>(v2794)
  t285 = extract<15:8>(v2794)
  t286 = extract<63:56>(v3111)
  t287 = extract<55:48>(v3111)
  t288 = extract<47:40>(v3111)
  t289 = extract<39:32>(v3111)
  t290 = extract<31:24>(v3111)
  t291 = extract<23:16>(v3111)
  t292 = extract<15:8>(v3111)
  t293 = extract<63:56>(v3346)
  t294 = extract<55:48>(v3346)
  t295 = extract<47:40>(v3346)
  t296 = extract<39:32>(v3346)
  t297 = extract<31:24>(v3346)
  t298 = extract<23:16>(v3346)
  t299 = extract<15:8>(v3346)
  t300 = (v3450 - v3457)
  t301 = extract<63:56>(v3371)
  t302 = extract<55:48>(v3371)
  t303 = extract<47:40>(v3371)
  t304 = extract<39:32>(v3371)
  t305 = extract<31:24>(v3371)
  t306 = extract<23:16>(v3371)
  t307 = extract<15:8>(v3371)
  t308 = (v3522 - v3540)
  t309 = ((v3548 == 1) ? 0x1 : 0x0)
  t310 = (v3607 - v3614)
  t311 = (v3732 - v3739)
  t312 = extract<63:56>(v3306)
  t313 = extract<55:48>(v3306)
  t314 = extract<47:40>(v3306)
  t315 = extract<39:32>(v3306)
  t316 = extract<31:24>(v3306)
  t317 = extract<23:16>(v3306)
  t318 = extract<15:8>(v3306)
  t319 = extract<63:56>(v3728)
  t320 = extract<55:48>(v3728)
  t321 = extract<47:40>(v3728)
  t322 = extract<39:32>(v3728)
  t323 = extract<31:24>(v3728)
  t324 = extract<23:16>(v3728)
  t325 = extract<15:8>(v3728)
  t326 = (v3817 - v3835)
  t327 = (v3902 - v3909)
  t328 = extract<31:0>(v3919)
  t329 = ((((v3917 == 1) ? 0x1 : 0x0) & ((v3843 == 1) ? 0x1 : 0x0)) & ((v3747 == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v3976)
  t331 = ((((v3622 == 1) ? 0x1 : 0x0) & ((v3548 == 1) ? 0x1 : 0x0)) & ((v3465 == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v4008)
  t333 = extract<63:56>(v4388)
  t334 = extract<55:48>(v4388)
  t335 = extract<47:40>(v4388)
  t336 = extract<39:32>(v4388)
  t337 = extract<31:24>(v4388)
  t338 = extract<23:16>(v4388)
  t339 = extract<15:8>(v4388)
  t340 = extract<63:56>(v4414)
  t341 = extract<55:48>(v4414)
  t342 = extract<47:40>(v4414)
  t343 = extract<39:32>(v4414)
  t344 = extract<31:24>(v4414)
  t345 = extract<23:16>(v4414)
  t346 = extract<15:8>(v4414)
  t347 = extract<63:56>(v4442)
  t348 = extract<55:48>(v4442)
  t349 = extract<47:40>(v4442)
  t350 = extract<39:32>(v4442)
  t351 = extract<31:24>(v4442)
  t352 = extract<23:16>(v4442)
  t353 = extract<15:8>(v4442)
  t354 = extract<63:56>(v4468)
  t355 = extract<55:48>(v4468)
  t356 = extract<47:40>(v4468)
  t357 = extract<39:32>(v4468)
  t358 = extract<31:24>(v4468)
  t359 = extract<23:16>(v4468)
  t360 = extract<15:8>(v4468)
  t361 = extract<63:56>(v4481)
  t362 = extract<55:48>(v4481)
  t363 = extract<47:40>(v4481)
  t364 = extract<39:32>(v4481)
  t365 = extract<31:24>(v4481)
  t366 = extract<23:16>(v4481)
  t367 = extract<15:8>(v4481)
  t368 = extract<63:56>(v4494)
  t369 = extract<55:48>(v4494)
  t370 = extract<47:40>(v4494)
  t371 = extract<39:32>(v4494)
  t372 = extract<31:24>(v4494)
  t373 = extract<23:16>(v4494)
  t374 = extract<15:8>(v4494)
  t375 = extract<63:56>(v4507)
  t376 = extract<55:48>(v4507)
  t377 = extract<47:40>(v4507)
  t378 = extract<39:32>(v4507)
  t379 = extract<31:24>(v4507)
  t380 = extract<23:16>(v4507)
  t381 = extract<15:8>(v4507)
  t382 = extract<63:56>(v4520)
  t383 = extract<55:48>(v4520)
  t384 = extract<47:40>(v4520)
  t385 = extract<39:32>(v4520)
  t386 = extract<31:24>(v4520)
  t387 = extract<23:16>(v4520)
  t388 = extract<15:8>(v4520)
  t389 = extract<63:56>(v4546)
  t390 = extract<55:48>(v4546)
  t391 = extract<47:40>(v4546)
  t392 = extract<39:32>(v4546)
  t393 = extract<31:24>(v4546)
  t394 = extract<23:16>(v4546)
  t395 = extract<15:8>(v4546)
  t396 = extract<63:56>(v4880)
  t397 = extract<55:48>(v4880)
  t398 = extract<47:40>(v4880)
  t399 = extract<39:32>(v4880)
  t400 = extract<31:24>(v4880)
  t401 = extract<23:16>(v4880)
  t402 = extract<15:8>(v4880)
  t403 = extract<63:56>(v4944)
  t404 = extract<55:48>(v4944)
  t405 = extract<47:40>(v4944)
  t406 = extract<39:32>(v4944)
  t407 = extract<31:24>(v4944)
  t408 = extract<23:16>(v4944)
  t409 = extract<15:8>(v4944)
  t410 = extract<63:56>(v5008)
  t411 = extract<55:48>(v5008)
  t412 = extract<47:40>(v5008)
  t413 = extract<39:32>(v5008)
  t414 = extract<31:24>(v5008)
  t415 = extract<23:16>(v5008)
  t416 = extract<15:8>(v5008)
  t417 = extract<63:56>(v5136)
  t418 = extract<55:48>(v5136)
  t419 = extract<47:40>(v5136)
  t420 = extract<39:32>(v5136)
  t421 = extract<31:24>(v5136)
  t422 = extract<23:16>(v5136)
  t423 = extract<15:8>(v5136)
  t424 = extract<63:56>(v5200)
  t425 = extract<55:48>(v5200)
  t426 = extract<47:40>(v5200)
  t427 = extract<39:32>(v5200)
  t428 = extract<31:24>(v5200)
  t429 = extract<23:16>(v5200)
  t430 = extract<15:8>(v5200)
  t431 = extract<63:56>(v5264)
  t432 = extract<55:48>(v5264)
  t433 = extract<47:40>(v5264)
  t434 = extract<39:32>(v5264)
  t435 = extract<31:24>(v5264)
  t436 = extract<23:16>(v5264)
  t437 = extract<15:8>(v5264)
  t438 = extract<63:56>(v5328)
  t439 = extract<55:48>(v5328)
  t440 = extract<47:40>(v5328)
  t441 = extract<39:32>(v5328)
  t442 = extract<31:24>(v5328)
  t443 = extract<23:16>(v5328)
  t444 = extract<15:8>(v5328)
  t445 = extract<63:56>(v6580)
  t446 = extract<55:48>(v6580)
  t447 = extract<47:40>(v6580)
  t448 = extract<39:32>(v6580)
  t449 = extract<31:24>(v6580)
  t450 = extract<23:16>(v6580)
  t451 = extract<15:8>(v6580)
  t452 = ((((v3548 == 1) ? 0x1 : 0x0) & ((v3465 == 1) ? 0x1 : 0x0)) & ((v3622 == 1) ? 0x1 : 0x0))
  t453 = zext<?>(v6694)
  t454 = extract<63:56>(v6871)
  t455 = extract<55:48>(v6871)
  t456 = extract<47:40>(v6871)
  t457 = extract<39:32>(v6871)
  t458 = extract<31:24>(v6871)
  t459 = extract<23:16>(v6871)
  t460 = extract<15:8>(v6871)
  t461 = ((((v3843 == 1) ? 0x1 : 0x0) & ((v3747 == 1) ? 0x1 : 0x0)) & ((v3917 == 1) ? 0x1 : 0x0))
  t462 = zext<?>(v6947)
  t463 = ((((v4280 == 0) ? 0x1 : 0x0) | 0x1) & 0xa3)
  t464 = zext<?>(v7409)
  t465 = extract<63:56>(v7413)
  t466 = extract<55:48>(v7413)
  t467 = extract<47:40>(v7413)
  t468 = extract<39:32>(v7413)
  t469 = extract<31:24>(v7410)
  t470 = extract<23:16>(v7410)
  t471 = extract<15:8>(v7410)
  t472 = extract<63:56>(v7435)
  t473 = extract<55:48>(v7435)
  t474 = extract<47:40>(v7435)
  t475 = extract<39:32>(v7435)
  t476 = extract<31:24>(v7435)
  t477 = extract<23:16>(v7435)
  t478 = extract<15:8>(v7435)
  t479 = (v7589 - v7580)
  t480 = (extract<31:0>(v7614) + zext<?>(v7623))
  t481 = extract<63:56>(v7566)
  t482 = extract<55:48>(v7566)
  t483 = extract<47:40>(v7566)
  t484 = extract<39:32>(v7566)
  t485 = extract<31:24>(v7566)
  t486 = extract<23:16>(v7566)
  t487 = extract<15:8>(v7566)
  t488 = extract<63:56>(v8111)
  t489 = extract<55:48>(v8111)
  t490 = extract<47:40>(v8111)
  t491 = extract<39:32>(v8111)
  t492 = extract<31:24>(v8111)
  t493 = extract<23:16>(v8111)
  t494 = extract<15:8>(v8111)
  t495 = extract<63:56>(v7731)
  t496 = extract<55:48>(v7731)
  t497 = extract<47:40>(v7731)
  t498 = extract<39:32>(v7731)
  t499 = extract<31:24>(v7731)
  t500 = extract<23:16>(v7731)
  t501 = extract<15:8>(v7731)
  t502 = extract<63:56>(v8425)
  t503 = extract<55:48>(v8425)
  t504 = extract<47:40>(v8425)
  t505 = extract<39:32>(v8425)
  t506 = extract<31:24>(v8425)
  t507 = extract<23:16>(v8425)
  t508 = extract<15:8>(v8425)
  t509 = extract<63:56>(v8485)
  t510 = extract<55:48>(v8485)
  t511 = extract<47:40>(v8485)
  t512 = extract<39:32>(v8485)
  t513 = extract<31:24>(v8485)
  t514 = extract<23:16>(v8485)
  t515 = extract<15:8>(v8485)
  t516 = extract<63:56>(v8516)
  t517 = extract<55:48>(v8516)
  t518 = extract<47:40>(v8516)
  t519 = extract<39:32>(v8516)
  t520 = extract<31:24>(v8516)
  t521 = extract<23:16>(v8516)
  t522 = extract<15:8>(v8516)
  t523 = extract<63:56>(v9059)
  t524 = extract<55:48>(v9059)
  t525 = extract<47:40>(v9059)
  t526 = extract<39:32>(v9059)
  t527 = extract<31:24>(v9059)
  t528 = extract<23:16>(v9059)
  t529 = extract<15:8>(v9059)
  t530 = extract<63:56>(v9067)
  t531 = extract<55:48>(v9067)
  t532 = extract<47:40>(v9067)
  t533 = extract<39:32>(v9067)
  t534 = extract<31:24>(v9067)
  t535 = extract<23:16>(v9067)
  t536 = extract<15:8>(v9067)
  t537 = extract<63:56>(v9099)
  t538 = extract<55:48>(v9099)
  t539 = extract<47:40>(v9099)
  t540 = extract<39:32>(v9099)
  t541 = extract<31:24>(v9099)
  t542 = extract<23:16>(v9099)
  t543 = extract<15:8>(v9099)
  t544 = extract<63:56>(v9097)
  t545 = extract<55:48>(v9097)
  t546 = extract<47:40>(v9097)
  t547 = extract<39:32>(v9097)
  t548 = extract<31:24>(v9097)
  t549 = extract<23:16>(v9097)
  t550 = extract<15:8>(v9097)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14246bfe1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14244f530: mov rbp, rsp
    rbp = v2770;

    // 0x14244f53a: mov r13, r12
    r13 = v2673;

    // 0x14244f53d: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x14244f542: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14244f551: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14244f5b5: add rdi, rcx
    rdi = v2907;

    // 0x14244f60b: mov rdx, r10
    rdx = v2794;

    // 0x14244f60e: xor rdx, rax
    rdx = t1;

    // 0x14244f611: imul rdx, rax
    rdx = t2;

    // 0x14244f615: mov rcx, rdx
    rcx = v3035;

    // 0x14244f618: shr rcx, 0x3c
    rcx = t3;

    // 0x14244f61c: mov r11, rdx
    r11 = v3035;

    // 0x14244f61f: shr r11, 0x20
    r11 = t4;

    // 0x14244f623: shr r11, cl
    r11 = t5;

    // 0x14244f630: mov r8, r10
    r8 = v2794;

    // 0x14244f633: xor r8, rsi
    r8 = t6;

    // 0x14244f636: imul r8, rsi
    r8 = t7;

    // 0x14244f63a: mov rcx, r8
    rcx = v3075;

    // 0x14244f63d: shr rcx, 0x3c
    rcx = t8;

    // 0x14244f641: mov r9, r8
    r9 = v3075;

    // 0x14244f644: shr r9, 0x20
    r9 = t9;

    // 0x14244f648: shr r9, cl
    r9 = t10;

    // 0x14244f64b: xor r11, rdx
    r11 = t11;

    // 0x14244f64e: imul r11, rax
    r11 = t12;

    // 0x14244f652: xor r9, r8
    r9 = t13;

    // 0x14244f655: imul r9, rsi
    r9 = t14;

    // 0x14244f659: xor r9, r11
    r9 = t15;

    // 0x14244f666: xor rax, r9
    rax = t16;

    // 0x14244f67e: mov rdx, r10
    rdx = v2794;

    // 0x14244f681: xor rdx, rax
    rdx = t17;

    // 0x14244f684: imul rdx, rax
    rdx = t18;

    // 0x14244f688: mov rcx, rdx
    rcx = v3175;

    // 0x14244f68b: shr rcx, 0x3c
    rcx = t19;

    // 0x14244f68f: mov rsi, rdx
    rsi = v3175;

    // 0x14244f692: shr rsi, 0x20
    rsi = t20;

    // 0x14244f696: shr rsi, cl
    rsi = t21;

    // 0x14244f699: xor rsi, rdx
    rsi = t22;

    // 0x14244f69c: imul rsi, rax
    rsi = t23;

    // 0x14244f6a0: xor rsi, r11
    rsi = t24;

    // 0x14244f6b4: xor r9, rsi
    r9 = t25;

    // 0x14244f6c1: mov rsi, r10
    rsi = v2794;

    // 0x14244f6c4: xor rsi, rdx
    rsi = t26;

    // 0x14244f6c7: imul rsi, rdx
    rsi = t27;

    // 0x14244f6cb: mov rcx, rsi
    rcx = v3253;

    // 0x14244f6ce: shr rcx, 0x3c
    rcx = t28;

    // 0x14244f6d2: mov rax, rsi
    rax = v3253;

    // 0x14244f6d5: shr rax, 0x20
    rax = t29;

    // 0x14244f6d9: shr rax, cl
    rax = t30;

    // 0x14244f6dc: xor rax, rsi
    rax = t31;

    // 0x14244f6df: imul rax, rdx
    rax = t32;

    // 0x14244f6e3: xor rax, r11
    rax = t33;

    // 0x14244f6e6: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14244f6f8: mov rsi, rcx
    rsi = v3300;

    // 0x14244f6fb: mov r14, rcx
    r14 = v3300;

    // 0x14244f6fe: xor rsi, rdx
    rsi = t34;

    // 0x14244f701: imul rsi, rdx
    rsi = t35;

    // 0x14244f705: mov rcx, rsi
    rcx = v3315;

    // 0x14244f708: shr rcx, 0x3c
    rcx = t36;

    // 0x14244f70c: mov r10, rsi
    r10 = v3315;

    // 0x14244f70f: shr r10, 0x20
    r10 = t37;

    // 0x14244f713: shr r10, cl
    r10 = t38;

    // 0x14244f720: xor rcx, rax
    rcx = t39;

    // 0x14244f727: xor r10, rsi
    r10 = t40;

    // 0x14244f72a: imul r10, rdx
    r10 = t41;

    // 0x14244f738: mov rdx, r14
    rdx = v3306;

    // 0x14244f73b: xor rdx, rax
    rdx = t42;

    // 0x14244f73e: imul rdx, rax
    rdx = t43;

    // 0x14244f742: mov rcx, rdx
    rcx = v3386;

    // 0x14244f745: shr rcx, 0x3c
    rcx = t44;

    // 0x14244f749: mov rsi, rdx
    rsi = v3386;

    // 0x14244f74c: shr rsi, 0x20
    rsi = t45;

    // 0x14244f750: shr rsi, cl
    rsi = t46;

    // 0x14244f753: xor rsi, rdx
    rsi = t47;

    // 0x14244f756: imul rsi, rax
    rsi = t48;

    // 0x14244f76f: xor rsi, r10
    rsi = t49;

    // 0x14244f78d: mov rdx, r14
    rdx = v3306;

    // 0x14244f790: xor rdx, rax
    rdx = t50;

    // 0x14244f793: imul rdx, rax
    rdx = t51;

    // 0x14244f797: mov rcx, rdx
    rcx = v3482;

    // 0x14244f79a: shr rcx, 0x3c
    rcx = t52;

    // 0x14244f79e: mov rsi, rdx
    rsi = v3482;

    // 0x14244f7a1: shr rsi, 0x20
    rsi = t53;

    // 0x14244f7a5: shr rsi, cl
    rsi = t54;

    // 0x14244f7a8: xor rsi, rdx
    rsi = t55;

    // 0x14244f7ab: imul rsi, rax
    rsi = t56;

    // 0x14244f7af: xor rsi, r10
    rsi = t57;

    // 0x14244f7c6: sete r12b
    r12 = t58;

    // 0x14244f7d8: mov rdx, r14
    rdx = v3306;

    // 0x14244f7db: xor rdx, rax
    rdx = t59;

    // 0x14244f7de: imul rdx, rax
    rdx = t60;

    // 0x14244f7e2: mov rcx, rdx
    rcx = v3567;

    // 0x14244f7e5: shr rcx, 0x3c
    rcx = t61;

    // 0x14244f7e9: mov rsi, rdx
    rsi = v3567;

    // 0x14244f7ec: shr rsi, 0x20
    rsi = t62;

    // 0x14244f7f0: shr rsi, cl
    rsi = t63;

    // 0x14244f7f3: xor rsi, rdx
    rsi = t64;

    // 0x14244f7f6: imul rsi, rax
    rsi = t65;

    // 0x14244f7fa: xor rsi, r10
    rsi = t66;

    // 0x14244f80a: sete bl
    rbx = t67;

    // 0x14244f81a: mov rsi, r14
    rsi = v3306;

    // 0x14244f81d: xor rsi, rdi
    rsi = t68;

    // 0x14244f820: imul rsi, rdi
    rsi = t69;

    // 0x14244f824: mov rcx, rsi
    rcx = v3641;

    // 0x14244f827: shr rcx, 0x3c
    rcx = t70;

    // 0x14244f82b: mov rax, rsi
    rax = v3641;

    // 0x14244f82e: shr rax, 0x20
    rax = t71;

    // 0x14244f832: shr rax, cl
    rax = t72;

    // 0x14244f83f: mov rdx, r14
    rdx = v3306;

    // 0x14244f842: xor rdx, r10
    rdx = t73;

    // 0x14244f845: imul rdx, r10
    rdx = t74;

    // 0x14244f849: mov rcx, rdx
    rcx = v3681;

    // 0x14244f84c: shr rcx, 0x3c
    rcx = t75;

    // 0x14244f850: mov r11, rdx
    r11 = v3681;

    // 0x14244f853: shr r11, 0x20
    r11 = t76;

    // 0x14244f857: shr r11, cl
    r11 = t77;

    // 0x14244f85a: xor rax, rsi
    rax = t78;

    // 0x14244f85d: imul rax, rdi
    rax = t79;

    // 0x14244f861: xor r11, rdx
    r11 = t80;

    // 0x14244f864: imul r11, r10
    r11 = t81;

    // 0x14244f868: xor rax, r11
    rax = t82;

    // 0x14244f878: sete dil
    rdi = t83;

    // 0x14244f88e: mov rdx, r14
    rdx = v3306;

    // 0x14244f891: xor rdx, rax
    rdx = t84;

    // 0x14244f894: imul rdx, rax
    rdx = t85;

    // 0x14244f898: mov rcx, rdx
    rcx = v3777;

    // 0x14244f89b: shr rcx, 0x3c
    rcx = t86;

    // 0x14244f89f: mov rsi, rdx
    rsi = v3777;

    // 0x14244f8a2: shr rsi, 0x20
    rsi = t87;

    // 0x14244f8a6: shr rsi, cl
    rsi = t88;

    // 0x14244f8a9: xor rsi, rdx
    rsi = t89;

    // 0x14244f8ac: imul rsi, rax
    rsi = t90;

    // 0x14244f8b0: xor rsi, r11
    rsi = t91;

    // 0x14244f8c7: sete r10b
    r10 = t92;

    // 0x14244f8dc: mov rdx, r14
    rdx = v3306;

    // 0x14244f8df: xor rdx, rax
    rdx = t93;

    // 0x14244f8e2: imul rdx, rax
    rdx = t94;

    // 0x14244f8e6: mov rcx, rdx
    rcx = v3862;

    // 0x14244f8e9: shr rcx, 0x3c
    rcx = t95;

    // 0x14244f8ed: mov rsi, rdx
    rsi = v3862;

    // 0x14244f8f0: shr rsi, 0x20
    rsi = t96;

    // 0x14244f8f4: shr rsi, cl
    rsi = t97;

    // 0x14244f8f7: xor rsi, rdx
    rsi = t98;

    // 0x14244f8fa: imul rsi, rax
    rsi = t99;

    // 0x14244f8fe: xor rsi, r11
    rsi = t100;

    // 0x14244f90e: sete dl
    rdx = t101;

    // 0x14244f928: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2951;

    // 0x14244f92e: or rcx, rax
    rcx = v3934;

    // 0x14244f931: mov eax, edx
    rax = t102;

    // 0x14244f933: and al, r10b
    rax = t103;

    // 0x14244f936: and al, dil
    rax = t104;

    // 0x14244f939: movzx eax, al
    rax = t105;

    // 0x14244f93e: or rax, rcx
    rax = v3952;

    // 0x14244f941: and bl, r12b
    rbx = t106;

    // 0x14244f944: and bl, byte ptr [rbp - 0x30]
    rbx = t107;

    // 0x14244f947: movzx esi, bl
    rsi = t108;

    // 0x14244f94d: or rsi, rax
    rsi = v3987;

    // 0x14244f95a: imul r10, rsi
    r10 = v4026;

    // 0x14244f968: mov rax, rsi
    rax = v4019;

    // 0x14244f96b: mul rcx
    rax = v4032;

    // 0x14244f96e: mov r14, r13
    r14 = v2792;

    // 0x14244f971: mov r13, rax
    r13 = v4036;

    // 0x14244f974: mov rcx, rdx
    rcx = v4037;

    // 0x14244f977: add rcx, r10
    rcx = v4028;

    // 0x14244f97a: or r9, qword ptr [rbp - 0x18]
    r9 = t109;

    // 0x14244f988: imul r8, rsi
    r8 = v4062;

    // 0x14244f996: mov rax, rsi
    rax = v4019;

    // 0x14244f999: mul rdx
    rax = v4068;

    // 0x14244f99c: mov r11, rax
    r11 = v4072;

    // 0x14244f99f: mov r10, rdx
    r10 = v4073;

    // 0x14244f9a2: add r10, r8
    r10 = v4064;

    // 0x14244f9af: imul r15, rsi
    r15 = v4089;

    // 0x14244f9bd: mov rax, rsi
    rax = v4019;

    // 0x14244f9c0: mul rdx
    rax = v4095;

    // 0x14244f9c3: mov rbx, rax
    rbx = v4099;

    // 0x14244f9c6: mov r8, rdx
    r8 = v4100;

    // 0x14244f9c9: add r8, r15
    r8 = v4091;

    // 0x14244f9d6: imul r15, rsi
    r15 = v4116;

    // 0x14244f9e4: mov rax, rsi
    rax = v4019;

    // 0x14244f9e7: mul rdx
    rax = v4122;

    // 0x14244f9ea: mov r12, rax
    r12 = v4126;

    // 0x14244f9ed: or rdx, r15
    rdx = v4118;

    // 0x14244fa25: mov rbx, rax
    rbx = v4184;

    // 0x14244fa6d: or r9, qword ptr [rbp - 0x28]
    r9 = t110;

    // 0x14244fa71: sete al
    rax = t111;

    // 0x14244facd: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x14244fadf: mov rax, qword ptr [r14 + 0x30]
    rax = v2050;

    // 0x14244faf2: mov rax, qword ptr [r14 + 0x50]
    rax = v2054;

    // 0x14244fafa: mov r15, qword ptr [r14 + 0xa8]
    r15 = v2315;

    // 0x14244fb0f: mov rax, qword ptr [r14 + 0xe8]
    rax = v2051;

    // 0x14244fb1d: mov rax, qword ptr [r14 + 0xf0]
    rax = v2406;

    // 0x14244fb2b: mov rax, qword ptr [r14 + 0xf8]
    rax = v2053;

    // 0x14244fb36: mov rax, qword ptr [r14 + 0x100]
    rax = v2055;

    // 0x14244fb44: mov rcx, qword ptr [r14 + 0x120]
    rcx = v2057;

    // 0x14244fb52: mov rax, qword ptr [r14 + 0x150]
    rax = v2403;

    // 0x14244fb60: mov rax, qword ptr [r14 + 0x158]
    rax = v2059;

    // 0x14244fb7c: mov rax, qword ptr [r14 + 0x170]
    rax = v2049;

    // 0x14244fbbb: mov r8, qword ptr [rbp - 0x48]
    r8 = v2915;

    // 0x14244fbd1: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2809;

    // 0x14244fbdb: mov r9, qword ptr [rbp - 0x10]
    r9 = v2866;

    // 0x14244fc1b: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2851;

    // 0x14244fc44: mov r10, r15
    r10 = v4427;

    // 0x14244fc47: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2796;

    // 0x14244fc57: sub r10, r8
    r10 = v4737;

    // 0x14244fc6a: add rcx, r8
    rcx = v4763;

    // 0x14244fc72: add rcx, r9
    rcx = v4771;

    // 0x14244fca1: mov rcx, rdi
    rcx = v4817;

    // 0x14244fcb7: mov r11, qword ptr [rbp - 0x40]
    r11 = v3011;

    // 0x14244fcc1: imul r9, rcx
    r9 = v4837;

    // 0x14244fcd5: mov rax, qword ptr [rbp - 0xf8]
    rax = v4481;

    // 0x14244fced: mov r9, rdi
    r9 = v4817;

    // 0x14244fd00: imul r10, rcx
    r10 = v4914;

    // 0x14244fd14: mov rax, qword ptr [rbp - 0x68]
    rax = v4414;

    // 0x14244fd29: mov r8, rdi
    r8 = v4817;

    // 0x14244fd3c: imul r9, rcx
    r9 = v4978;

    // 0x14244fd50: mov rax, qword ptr [rbp - 0x58]
    rax = v4468;

    // 0x14244fd65: mov r8, rdi
    r8 = v4817;

    // 0x14244fd78: imul r9, rcx
    r9 = v5042;

    // 0x14244fd8c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4401;

    // 0x14244fda1: mov r8, rdi
    r8 = v4817;

    // 0x14244fdb4: imul r9, rcx
    r9 = v5106;

    // 0x14244fdc8: mov rax, qword ptr [rbp - 0x38]
    rax = v3306;

    // 0x14244fddd: mov r8, rdi
    r8 = v4817;

    // 0x14244fdf0: imul r9, rcx
    r9 = v5170;

    // 0x14244fe04: mov rax, qword ptr [rbp - 0xf0]
    rax = v4520;

    // 0x14244fe1c: mov r8, rdi
    r8 = v4817;

    // 0x14244fe2f: imul r9, rcx
    r9 = v5234;

    // 0x14244fe43: mov rax, qword ptr [rbp - 0x100]
    rax = v4494;

    // 0x14244fe5b: mov r8, rdi
    r8 = v4817;

    // 0x14244fe6e: imul r9, rcx
    r9 = v5298;

    // 0x14244fe82: mov rax, qword ptr [rbp - 0xd0]
    rax = v4507;

    // 0x14244fe9a: mov r8, rdi
    r8 = v4817;

    // 0x14244fead: imul r9, rcx
    r9 = v5362;

    // 0x14244fed3: mov r8, rdi
    r8 = v4817;

    // 0x14244fee6: imul r9, rcx
    r9 = v5432;

    // 0x14244ff0c: mov r8, rdi
    r8 = v4817;

    // 0x14244ff1f: imul r9, rcx
    r9 = v5502;

    // 0x14244ff45: mov r8, rdi
    r8 = v4817;

    // 0x14244ff58: imul r9, rcx
    r9 = v5572;

    // 0x14244ff7e: mov r8, rdi
    r8 = v4817;

    // 0x14244ff91: imul r9, rcx
    r9 = v5642;

    // 0x14244ffb7: mov rsi, rdi
    rsi = v4817;

    // 0x14244ffe7: imul r8, rcx
    r8 = v5712;

    // 0x14244ffee: mov r10, rax
    r10 = v5739;

    // 0x142450010: mov r8, r14
    r8 = v4719;

    // 0x142450041: add rsi, r9
    rsi = v5825;

    // 0x142450058: mov rax, r11
    rax = v4847;

    // 0x14245006b: sub rdi, r8
    rdi = v5895;

    // 0x14245007e: add rsi, r8
    rsi = v5921;

    // 0x142450081: mov r15, qword ptr [rbp - 0x20]
    r15 = v2951;

    // 0x142450089: add rsi, r9
    rsi = v5929;

    // 0x142450099: mov r8, r10
    r8 = v5759;

    // 0x1424500c3: sub r8, r9
    r8 = v6001;

    // 0x1424500d6: add rdi, r9
    rdi = v6027;

    // 0x1424500ea: add r8, r10
    r8 = v6045;

    // 0x142450108: mov r8, qword ptr [rbp - 0x10]
    r8 = v2866;

    // 0x14245011c: imul rdi, rcx
    rdi = v6099;

    // 0x142450130: mov r8, rbx
    r8 = v5072;

    // 0x14245013a: mov rcx, r8
    rcx = v6138;

    // 0x142450141: mov r9, r8
    r9 = v6138;

    // 0x142450158: mov r11, rbx
    r11 = v5072;

    // 0x142450162: mov rcx, r11
    rcx = v6185;

    // 0x142450169: mov r8, r11
    r8 = v6185;

    // 0x14245018b: mov r11, rbx
    r11 = v5072;

    // 0x14245018e: mov r15, rbx
    r15 = v5072;

    // 0x142450198: mov rcx, r11
    rcx = v6249;

    // 0x14245019f: mov rbx, r11
    rbx = v6249;

    // 0x1424501d7: mov r11, r15
    r11 = v6240;

    // 0x1424501e1: mov rcx, r11
    rcx = v6326;

    // 0x1424501e8: mov rbx, r11
    rbx = v6326;

    // 0x14245021b: mov r10, r15
    r10 = v6240;

    // 0x142450225: mov rcx, r10
    rcx = v6409;

    // 0x14245022c: mov r11, r10
    r11 = v6409;

    // 0x142450257: mov r15, qword ptr [rcx + rsi]
    r15 = v5731;

    // 0x142450265: mov r11, rcx
    r11 = v6474;

    // 0x142450272: mov rcx, rdx
    rcx = v4688;

    // 0x142450278: mov rsi, r8
    rsi = v6498;

    // 0x14245027f: mov r10, qword ptr [rbp - 0x28]
    r10 = v4282;

    // 0x142450290: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2794;

    // 0x142450297: mov r9, r14
    r9 = v6529;

    // 0x14245029a: xor r9, r8
    r9 = t112;

    // 0x14245029d: imul r9, r8
    r9 = t113;

    // 0x1424502a1: mov rcx, r9
    rcx = v6540;

    // 0x1424502a4: shr rcx, 0x3c
    rcx = t114;

    // 0x1424502a8: mov rdx, r9
    rdx = v6540;

    // 0x1424502ab: shr rdx, 0x20
    rdx = t115;

    // 0x1424502af: shr rdx, cl
    rdx = t116;

    // 0x1424502b2: xor rdx, r9
    rdx = t117;

    // 0x1424502b5: imul rdx, r8
    rdx = t118;

    // 0x1424502b9: xor rdx, qword ptr [rbp - 0xb0]
    rdx = t119;

    // 0x1424502c0: mov r8, rdx
    r8 = v6580;

    // 0x1424502d8: sub rcx, rdi
    rcx = v6604;

    // 0x1424502df: add rcx, rdi
    rcx = v6600;

    // 0x1424502e2: sub r8, rcx
    r8 = v6587;

    // 0x1424502ef: add rdi, r8
    rdi = t120;

    // 0x1424502f6: mov rsi, r10
    rsi = v6520;

    // 0x1424502fd: add rdi, rcx
    rdi = v6618;

    // 0x142450300: mov cl, byte ptr [rbp - 1]
    rcx = t121;

    // 0x142450303: and cl, byte ptr [rbp - 0x30]
    rcx = t122;

    // 0x142450306: and cl, byte ptr [rbp - 0x60]
    rcx = t123;

    // 0x14245030e: movzx ecx, cl
    rcx = t124;

    // 0x142450313: mov rdx, rcx
    rdx = v6698;

    // 0x142450320: mov r12, qword ptr [rbp - 0x38]
    r12 = v3306;

    // 0x142450324: mov r9, r12
    r9 = v6709;

    // 0x142450327: xor r9, r8
    r9 = t125;

    // 0x14245032a: imul r9, r8
    r9 = t126;

    // 0x14245032e: mov rcx, r9
    rcx = v6720;

    // 0x142450331: shr rcx, 0x3c
    rcx = t127;

    // 0x142450335: mov r10, r9
    r10 = v6720;

    // 0x142450338: shr r10, 0x20
    r10 = t128;

    // 0x14245033c: shr r10, cl
    r10 = t129;

    // 0x14245033f: xor r10, r9
    r10 = t130;

    // 0x142450342: imul r10, r8
    r10 = t131;

    // 0x142450346: xor r10, qword ptr [rbp - 0xa0]
    r10 = t132;

    // 0x142450357: sub r8, rdi
    r8 = v6767;

    // 0x142450365: sub r10, rdi
    r10 = v6760;

    // 0x142450368: sub r10, r8
    r10 = v6794;

    // 0x142450375: add r9, r10
    r9 = t133;

    // 0x142450382: mov rbx, r12
    rbx = v6709;

    // 0x142450385: xor rbx, r11
    rbx = t134;

    // 0x142450388: imul rbx, r11
    rbx = t135;

    // 0x14245038c: mov rcx, rbx
    rcx = v6831;

    // 0x14245038f: shr rcx, 0x3c
    rcx = t136;

    // 0x142450393: mov rax, rbx
    rax = v6831;

    // 0x142450396: shr rax, 0x20
    rax = t137;

    // 0x14245039a: shr rax, cl
    rax = t138;

    // 0x14245039d: xor rax, rbx
    rax = t139;

    // 0x1424503a0: imul rax, r11
    rax = t140;

    // 0x1424503a4: xor rax, qword ptr [rbp - 0x98]
    rax = t141;

    // 0x1424503af: mov r10, rdx
    r10 = v6705;

    // 0x1424503ba: add rcx, rdi
    rcx = v6661;

    // 0x1424503bd: mov r11, rax
    r11 = v6871;

    // 0x1424503c0: sub r11, rdi
    r11 = v6905;

    // 0x1424503c3: sub r11, r8
    r11 = v6907;

    // 0x1424503c6: sub r11, r9
    r11 = v6915;

    // 0x1424503c9: mov al, byte ptr [rbp - 0x88]
    rax = t142;

    // 0x1424503cf: and al, byte ptr [rbp - 0x80]
    rax = t143;

    // 0x1424503d2: and al, byte ptr [rbp - 0x90]
    rax = t144;

    // 0x1424503d8: movzx edx, al
    rdx = t145;

    // 0x1424503db: mov rax, qword ptr [rbp - 0x20]
    rax = v2951;

    // 0x1424503e1: mov r9, rdx
    r9 = v6953;

    // 0x1424503f3: sub rdi, rcx
    rdi = v6971;

    // 0x1424503fd: sub r11, rdi
    r11 = v6923;

    // 0x14245040a: add r8, r11
    r8 = t146;

    // 0x14245040d: add rcx, qword ptr [rbp - 0x108]
    rcx = v4362;

    // 0x142450414: add rcx, rdi
    rcx = v7005;

    // 0x142450428: add rax, r8
    rax = v7023;

    // 0x14245043b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4584;

    // 0x142450442: sub r15, rdi
    r15 = v6468;

    // 0x142450445: mov rcx, rsi
    rcx = v6648;

    // 0x142450448: or rcx, qword ptr [rbp - 0x10]
    rcx = v6498;

    // 0x142450450: add rcx, rdi
    rcx = v7073;

    // 0x142450460: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4427;

    // 0x142450467: sub rdi, rcx
    rdi = v7118;

    // 0x14245046d: mov r12, r10
    r12 = v6889;

    // 0x142450470: mov r13, r10
    r13 = v6889;

    // 0x142450477: mov r15, qword ptr [rbp - 0x30]
    r15 = v6777;

    // 0x14245047b: or r12, r15
    r12 = v7151;

    // 0x14245047e: mov rsi, r14
    rsi = v6529;

    // 0x142450481: sub rsi, rcx
    rsi = v7160;

    // 0x142450484: mov rax, rsi
    rax = v7162;

    // 0x14245048b: sub rdi, rax
    rdi = v7128;

    // 0x14245049b: sub rsi, rax
    rsi = v7162;

    // 0x14245049e: add rax, rcx
    rax = v7101;

    // 0x1424504a5: sub rsi, r8
    rsi = v7194;

    // 0x1424504a8: add rax, r8
    rax = v7210;

    // 0x1424504af: add rax, rsi
    rax = v7230;

    // 0x1424504b9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4322;

    // 0x1424504bd: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4375;

    // 0x1424504c5: mov rax, qword ptr [rbp - 0x128]
    rax = v4301;

    // 0x1424504d6: add rdx, rcx
    rdx = v7257;

    // 0x1424504d9: add rdx, qword ptr [rbp - 0x130]
    rdx = v4628;

    // 0x1424504ed: mov r14, rcx
    r14 = v7306;

    // 0x1424504fc: mov dl, byte ptr [rbp - 0xa8]
    rdx = t147;

    // 0x142450502: or dl, cl
    rdx = t148;

    // 0x142450504: and dl, al
    rdx = t149;

    // 0x142450506: mov rax, qword ptr [rbp - 0x18]
    rax = v4401;

    // 0x14245050a: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4388;

    // 0x142450511: sub rax, rdi
    rax = t150;

    // 0x14245051b: mov rcx, r9
    rcx = v6960;

    // 0x142450522: or rcx, rbx
    rcx = v6981;

    // 0x142450529: or r12, rcx
    r12 = v7384;

    // 0x14245052c: movzx ecx, dl
    rcx = t151;

    // 0x14245052f: or rcx, r12
    rcx = v7411;

    // 0x142450539: imul rax, rcx
    rax = t152;

    // 0x14245053d: add rax, rdi
    rax = t153;

    // 0x142450544: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4507;

    // 0x14245054b: sub rdi, rcx
    rdi = t154;

    // 0x14245054e: mov r11, qword ptr [rbp - 0x10]
    r11 = v6498;

    // 0x142450552: mov r8, r11
    r8 = v7464;

    // 0x142450555: or r8, r15
    r8 = v7151;

    // 0x142450558: mov r10, qword ptr [rbp - 0x28]
    r10 = v6520;

    // 0x14245055c: or r8, r10
    r8 = v7475;

    // 0x14245055f: mov rax, r8
    rax = v7477;

    // 0x142450562: or rax, r13
    rax = v7138;

    // 0x14245056d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4468;

    // 0x142450571: sub rdx, rcx
    rdx = t155;

    // 0x142450574: add rcx, rax
    rcx = v7454;

    // 0x142450577: sub rdx, rax
    rdx = v7510;

    // 0x14245057a: sub rdi, rax
    rdi = v7456;

    // 0x142450581: add rcx, rdx
    rcx = v7518;

    // 0x142450584: sub rdi, rdx
    rdi = v7534;

    // 0x14245058b: add rdi, rcx
    rdi = v7546;

    // 0x142450598: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4546;

    // 0x14245059f: mov rdx, rcx
    rdx = v7576;

    // 0x1424505a2: and rdx, rax
    rdx = t156;

    // 0x1424505a5: lea rsi, [rcx + 0x10]
    rsi = t157;

    // 0x1424505a9: and rsi, rax
    rsi = t158;

    // 0x1424505b4: shr rcx, 0x26
    rcx = t159;

    // 0x1424505bb: adc ecx, 0
    rcx = t160;

    // 0x1424505be: shl rcx, 0x26
    rcx = t161;

    // 0x1424505c2: or rcx, rsi
    rcx = t162;

    // 0x1424505cf: imul rax, rcx
    rax = t163;

    // 0x1424505d3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3306;

    // 0x1424505d7: sub rax, rdx
    rax = t164;

    // 0x1424505de: sub rcx, rdx
    rcx = t165;

    // 0x1424505e1: sub rcx, rax
    rcx = v7672;

    // 0x1424505e8: add rcx, rax
    rcx = v7668;

    // 0x1424505eb: add rdx, rcx
    rdx = v7658;

    // 0x1424505f9: add rcx, rdx
    rcx = v7700;

    // 0x142450606: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4427;

    // 0x14245062c: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2809;

    // 0x142450636: sub rax, rdx
    rax = v7765;

    // 0x14245064a: add rsi, rdx
    rsi = v7757;

    // 0x14245064d: lea rax, [rsi + r9]
    rax = v7741;

    // 0x142450658: add rsi, rax
    rsi = v7802;

    // 0x14245065b: mov r9, qword ptr [rbp - 0x158]
    r9 = v4249;

    // 0x142450662: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4429;

    // 0x14245066d: mov rax, qword ptr [rbp - 0x140]
    rax = v4228;

    // 0x14245067b: mov r10, rdx
    r10 = v7835;

    // 0x14245067e: add r10, r9
    r10 = v7828;

    // 0x142450681: add r10, qword ptr [rbp - 0x148]
    r10 = v4643;

    // 0x14245068d: mov r9, qword ptr [rbp - 0x48]
    r9 = v4584;

    // 0x142450697: mov r12, r9
    r12 = v7870;

    // 0x1424506ce: or r9, rax
    r9 = v7947;

    // 0x1424506fd: mov r12, qword ptr [rbp - 0x160]
    r12 = v4041;

    // 0x142450704: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v7035;

    // 0x14245070f: mov rax, qword ptr [rbp - 0x90]
    rax = v7234;

    // 0x14245071b: mov rax, qword ptr [rbp - 0x88]
    rax = v7263;

    // 0x142450727: mov rax, qword ptr [rbp - 0x80]
    rax = v7287;

    // 0x142450735: mov rax, qword ptr [rbp - 0x18]
    rax = v7435;

    // 0x142450756: mov rax, qword ptr [rbp - 0x38]
    rax = v7834;

    // 0x14245077e: or rax, r13
    rax = v8198;

    // 0x142450781: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4442;

    // 0x142450788: sub rcx, rax
    rcx = v8212;

    // 0x14245078b: mov r14, qword ptr [rbp - 0x78]
    r14 = v7384;

    // 0x14245078f: or r8, r14
    r8 = v8222;

    // 0x142450792: mov r10, qword ptr [rbp - 0x60]
    r10 = v6889;

    // 0x142450796: or r8, r10
    r8 = v8231;

    // 0x14245079d: add r8, rax
    r8 = v8205;

    // 0x1424507d7: mov r8, qword ptr [rbp - 0x10]
    r8 = v6498;

    // 0x1424507df: add rdx, rax
    rdx = v8265;

    // 0x1424507e2: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5739;

    // 0x1424507f6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6520;

    // 0x1424507fe: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4455;

    // 0x142450808: sub rcx, rax
    rcx = v8338;

    // 0x14245080b: mov rsi, rcx
    rsi = v8346;

    // 0x142450820: add rax, rdx
    rax = v8302;

    // 0x142450830: add rdx, rcx
    rdx = v8380;

    // 0x14245083b: mov rax, qword ptr [rbp - 0xf8]
    rax = v4481;

    // 0x142450842: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4546;

    // 0x142450849: sub rax, r9
    rax = t166;

    // 0x14245084c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7413;

    // 0x142450853: imul rax, rdx
    rax = t167;

    // 0x142450857: add rax, r9
    rax = t168;

    // 0x142450862: mov rax, qword ptr [rbp - 0x110]
    rax = v2981;

    // 0x142450869: or rax, qword ptr [rbp - 0x58]
    rax = v8444;

    // 0x14245086d: or rax, r10
    rax = v8446;

    // 0x142450870: or rax, r14
    rax = v8453;

    // 0x142450873: mov rcx, rax
    rcx = v8460;

    // 0x142450880: imul rax, rcx
    rax = v8469;

    // 0x142450891: imul rcx, qword ptr [rbp - 0x100]
    rcx = v4494;

    // 0x1424508a1: mov rax, qword ptr [rbp - 0xe8]
    rax = v2794;

    // 0x1424508a8: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4520;

    // 0x1424508af: sub rcx, rax
    rcx = t169;

    // 0x1424508b2: imul rcx, rdx
    rcx = t170;

    // 0x1424508b6: add rcx, rax
    rcx = t171;

    // 0x1424508c1: mov rax, qword ptr [rbp - 0x180]
    rax = v4184;

    // 0x1424508c8: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4533;

    // 0x1424508d2: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v4207;

    // 0x1424508dd: add rdx, rcx
    rdx = v8546;

    // 0x1424508e0: add rdx, qword ptr [rbp - 0x188]
    rdx = v4658;

    // 0x142450906: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4793;

    // 0x14245090d: sub r9, rcx
    r9 = v8409;

    // 0x142450913: mov r11, qword ptr [rbp - 0x98]
    r11 = v6960;

    // 0x142450921: add rax, rcx
    rax = v8606;

    // 0x14245092c: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4163;

    // 0x142450933: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v4559;

    // 0x14245093e: mov rax, qword ptr [rbp - 0x198]
    rax = v4142;

    // 0x142450948: add rdx, rcx
    rdx = v8659;

    // 0x14245094b: add rdx, qword ptr [rbp - 0x1a0]
    rdx = v4673;

    // 0x14245096c: add rax, qword ptr [rbp - 0xb0]
    rax = t172;

    // 0x142450981: sub rcx, rax
    rcx = v8722;

    // 0x142450984: mov r9, qword ptr [rbp - 0x30]
    r9 = v6777;

    // 0x14245098c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6871;

    // 0x142450990: sub rdx, rax
    rdx = v8738;

    // 0x142450993: sub rdx, rcx
    rdx = v8740;

    // 0x142450996: mov rsi, rdx
    rsi = v8748;

    // 0x1424509a3: add rdx, rsi
    rdx = t173;

    // 0x1424509a6: add rax, qword ptr [rbp - 0x108]
    rax = v4362;

    // 0x1424509b1: add rax, rcx
    rax = v8768;

    // 0x1424509c1: add rcx, rdx
    rcx = v8790;

    // 0x1424509d6: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6474;

    // 0x1424509f9: add rdx, rcx
    rdx = v8831;

    // 0x142450a00: sub rcx, rdx
    rcx = v8827;

    // 0x142450a0d: lea rsi, [rcx + r8]
    rsi = v8853;

    // 0x142450a15: sub rcx, rsi
    rcx = v8845;

    // 0x142450a22: add rdi, rcx
    rdi = v8869;

    // 0x142450a29: sub rcx, rdi
    rcx = v8861;

    // 0x142450a36: add r9, rcx
    r9 = v8891;

    // 0x142450a3d: sub rcx, r9
    rcx = v8883;

    // 0x142450a4a: add r10, rcx
    r10 = v8913;

    // 0x142450a52: sub rcx, r10
    rcx = v8905;

    // 0x142450a55: add rcx, r8
    rcx = v8853;

    // 0x142450a5c: add rax, qword ptr [rbp - 0xd8]
    rax = v2796;

    // 0x142450a63: add rax, rdx
    rax = v8947;

    // 0x142450a66: add rax, rsi
    rax = v8955;

    // 0x142450a69: add rax, rdi
    rax = v8963;

    // 0x142450a6c: add rax, r9
    rax = v8971;

    // 0x142450a6f: add rax, r10
    rax = v8979;

    // 0x142450a72: add rax, rcx
    rax = v8987;

    // 0x142450a8c: pop rbp
    rbp = v2057;

    // 0x1403f93b4: mov rsp, r12
    rsp = v8046;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8061;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7566;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8111;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7731;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8244;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8388;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8425;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8485;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8516;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8636;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9053;

    // 0x14014ff7b: mov rax, rcx
    rax = v9047;

    // 0x14014ff88: mov r10, rsi
    r10 = v9181;

    // 0x14014ff8b: imul r10, r8
    r10 = t174;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9189;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t175;

    // 0x14014ff96: mov rcx, r10
    rcx = v9189;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t176;

    // 0x14014ff9d: shr rbx, cl
    rbx = t177;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9103;

    // 0x14014ffa3: xor rbx, r10
    rbx = t178;

    // 0x14014ffa6: imul rbx, r8
    rbx = t179;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t180;

    // 0x14014ffb1: or rax, r9
    rax = v9077;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t181;

    // 0x14014ffc9: neg rcx
    rcx = t182;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t183;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t184;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t185;

    // 0x14014fff8: imul rdx, rbx
    rdx = t186;

    // 0x140150003: sub r9, rdx
    r9 = t187;

    // 0x140150006: mov rdx, rax
    rdx = v9245;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t188;
    *(uint8_t*)0x7fff001fee4e = t189;
    *(uint8_t*)0x7fff001fee4d = t190;
    *(uint8_t*)0x7fff001fee4c = t191;
    *(uint8_t*)0x7fff001fee4b = t192;
    *(uint8_t*)0x7fff001fee4a = t193;
    *(uint8_t*)0x7fff001fee49 = t194;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t195;
    *(uint8_t*)0x7fff001fee76 = t196;
    *(uint8_t*)0x7fff001fee75 = t197;
    *(uint8_t*)0x7fff001fee74 = t198;
    *(uint8_t*)0x7fff001fee73 = t199;
    *(uint8_t*)0x7fff001fee72 = t200;
    *(uint8_t*)0x7fff001fee71 = t201;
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
    *(uint8_t*)0x7fff001fee97 = t202;
    *(uint8_t*)0x7fff001fee96 = t203;
    *(uint8_t*)0x7fff001fee95 = t204;
    *(uint8_t*)0x7fff001fee94 = t205;
    *(uint8_t*)0x7fff001fee93 = t206;
    *(uint8_t*)0x7fff001fee92 = t207;
    *(uint8_t*)0x7fff001fee91 = t208;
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
    *(uint8_t*)0x7fff001feecf = t209;
    *(uint8_t*)0x7fff001feece = t210;
    *(uint8_t*)0x7fff001feecd = t211;
    *(uint8_t*)0x7fff001feecc = t212;
    *(uint8_t*)0x7fff001feecb = t213;
    *(uint8_t*)0x7fff001feeca = t214;
    *(uint8_t*)0x7fff001feec9 = t215;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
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
    *(uint8_t*)0x7fff001fef2f = t223;
    *(uint8_t*)0x7fff001fef2e = t224;
    *(uint8_t*)0x7fff001fef2d = t225;
    *(uint8_t*)0x7fff001fef2c = t226;
    *(uint8_t*)0x7fff001fef2b = t227;
    *(uint8_t*)0x7fff001fef2a = t228;
    *(uint8_t*)0x7fff001fef29 = t229;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t230;
    *(uint8_t*)0x7fff001fef3e = t231;
    *(uint8_t*)0x7fff001fef3d = t232;
    *(uint8_t*)0x7fff001fef3c = t233;
    *(uint8_t*)0x7fff001fef3b = t234;
    *(uint8_t*)0x7fff001fef3a = t235;
    *(uint8_t*)0x7fff001fef39 = t236;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t237;
    *(uint8_t*)0x7fff001fef46 = t238;
    *(uint8_t*)0x7fff001fef45 = t239;
    *(uint8_t*)0x7fff001fef44 = t240;
    *(uint8_t*)0x7fff001fef43 = t241;
    *(uint8_t*)0x7fff001fef42 = t242;
    *(uint8_t*)0x7fff001fef41 = t243;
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
    *(uint8_t*)0x7fff001fef67 = t244;
    *(uint8_t*)0x7fff001fef66 = t245;
    *(uint8_t*)0x7fff001fef65 = t246;
    *(uint8_t*)0x7fff001fef64 = t247;
    *(uint8_t*)0x7fff001fef63 = t248;
    *(uint8_t*)0x7fff001fef62 = t249;
    *(uint8_t*)0x7fff001fef61 = t250;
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
    *(uint8_t*)0x7fff001fef97 = t251;
    *(uint8_t*)0x7fff001fef96 = t252;
    *(uint8_t*)0x7fff001fef95 = t253;
    *(uint8_t*)0x7fff001fef94 = t254;
    *(uint8_t*)0x7fff001fef93 = t255;
    *(uint8_t*)0x7fff001fef92 = t256;
    *(uint8_t*)0x7fff001fef91 = t257;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t258;
    *(uint8_t*)0x7fff001fef9e = t259;
    *(uint8_t*)0x7fff001fef9d = t260;
    *(uint8_t*)0x7fff001fef9c = t261;
    *(uint8_t*)0x7fff001fef9b = t262;
    *(uint8_t*)0x7fff001fef9a = t263;
    *(uint8_t*)0x7fff001fef99 = t264;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t265;
    *(uint8_t*)0x7fff001fefb6 = t266;
    *(uint8_t*)0x7fff001fefb5 = t267;
    *(uint8_t*)0x7fff001fefb4 = t268;
    *(uint8_t*)0x7fff001fefb3 = t269;
    *(uint8_t*)0x7fff001fefb2 = t270;
    *(uint8_t*)0x7fff001fefb1 = t271;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14040826d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14246bff2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14246c003: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14244f52f: push rbp
    *(uint8_t*)0x7fff001fee37 = t244;
    *(uint8_t*)0x7fff001fee36 = t245;
    *(uint8_t*)0x7fff001fee35 = t246;
    *(uint8_t*)0x7fff001fee34 = t247;
    *(uint8_t*)0x7fff001fee33 = t248;
    *(uint8_t*)0x7fff001fee32 = t249;
    *(uint8_t*)0x7fff001fee31 = t250;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14244f54a: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2796;

    // 0x14244f570: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfcef210d13dc588f;

    // 0x14244f583: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfcef210d13dc5890;

    // 0x14244f589: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2851;

    // 0x14244f59a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2866;

    // 0x14244f5b8: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2915;

    // 0x14244f5c8: cmp r15, rax
    *(bytes<0>*)<sym> = 0x39ff08f8cc0fe348;

    // 0x14244f5ce: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2951;

    // 0x14244f5de: cmp r15, rax
    *(bytes<0>*)<sym> = 0x46618913cfcdfe7d;

    // 0x14244f5e4: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2981;

    // 0x14244f5f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x46618913cfcdfe7e;

    // 0x14244f5fd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3011;

    // 0x14244f669: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t272;
    *(uint8_t*)0x7fff001fee1e = t273;
    *(uint8_t*)0x7fff001fee1d = t274;
    *(uint8_t*)0x7fff001fee1c = t275;
    *(uint8_t*)0x7fff001fee1b = t276;
    *(uint8_t*)0x7fff001fee1a = t277;
    *(uint8_t*)0x7fff001fee19 = t278;
    *(uint64_t*)0x7fff001fee18 = v3135;

    // 0x14244f677: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t279;
    *(uint8_t*)0x7fff001fed4e = t280;
    *(uint8_t*)0x7fff001fed4d = t281;
    *(uint8_t*)0x7fff001fed4c = t282;
    *(uint8_t*)0x7fff001fed4b = t283;
    *(uint8_t*)0x7fff001fed4a = t284;
    *(uint8_t*)0x7fff001fed49 = t285;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x14244f6a3: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t286;
    *(uint8_t*)0x7fff001fed86 = t287;
    *(uint8_t*)0x7fff001fed85 = t288;
    *(uint8_t*)0x7fff001fed84 = t289;
    *(uint8_t*)0x7fff001fed83 = t290;
    *(uint8_t*)0x7fff001fed82 = t291;
    *(uint8_t*)0x7fff001fed81 = t292;
    *(uint64_t*)0x7fff001fed80 = v3111;

    // 0x14244f723: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t293;
    *(uint8_t*)0x7fff001fee0e = t294;
    *(uint8_t*)0x7fff001fee0d = t295;
    *(uint8_t*)0x7fff001fee0c = t296;
    *(uint8_t*)0x7fff001fee0b = t297;
    *(uint8_t*)0x7fff001fee0a = t298;
    *(uint8_t*)0x7fff001fee09 = t299;
    *(uint64_t*)0x7fff001fee08 = v3346;

    // 0x14244f75d: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x13;
    *(uint8_t*)0x7fff001fed6e = 0x5b;
    *(uint8_t*)0x7fff001fed6d = 0x13;
    *(uint8_t*)0x7fff001fed6c = 0x81;
    *(uint8_t*)0x7fff001fed6b = 0x17;
    *(uint8_t*)0x7fff001fed6a = 0xf0;
    *(uint8_t*)0x7fff001fed69 = 0xc4;
    *(uint64_t*)0x7fff001fed68 = v2809;

    // 0x14244f77c: cmp rsi, rax
    *(bytes<0>*)<sym> = t300;

    // 0x14244f7b2: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t301;
    *(uint8_t*)0x7fff001fed96 = t302;
    *(uint8_t*)0x7fff001fed95 = t303;
    *(uint8_t*)0x7fff001fed94 = t304;
    *(uint8_t*)0x7fff001fed93 = t305;
    *(uint8_t*)0x7fff001fed92 = t306;
    *(uint8_t*)0x7fff001fed91 = t307;
    *(uint64_t*)0x7fff001fed90 = v3371;

    // 0x14244f7c3: cmp rsi, rax
    *(bytes<0>*)<sym> = t308;

    // 0x14244f7ca: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t309;
    *(uint8_t*)0x7fff001fee2f = t309;

    // 0x14244f807: cmp rsi, rax
    *(bytes<0>*)<sym> = t310;

    // 0x14244f875: cmp rax, rcx
    *(bytes<0>*)<sym> = t311;

    // 0x14244f88a: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t312;
    *(uint8_t*)0x7fff001fedfe = t313;
    *(uint8_t*)0x7fff001fedfd = t314;
    *(uint8_t*)0x7fff001fedfc = t315;
    *(uint8_t*)0x7fff001fedfb = t316;
    *(uint8_t*)0x7fff001fedfa = t317;
    *(uint8_t*)0x7fff001fedf9 = t318;
    *(uint64_t*)0x7fff001fedf8 = v3306;

    // 0x14244f8b3: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t319;
    *(uint8_t*)0x7fff001fed9e = t320;
    *(uint8_t*)0x7fff001fed9d = t321;
    *(uint8_t*)0x7fff001fed9c = t322;
    *(uint8_t*)0x7fff001fed9b = t323;
    *(uint8_t*)0x7fff001fed9a = t324;
    *(uint8_t*)0x7fff001fed99 = t325;
    *(uint64_t*)0x7fff001fed98 = v3728;

    // 0x14244f8c4: cmp rsi, rax
    *(bytes<0>*)<sym> = t326;

    // 0x14244f90b: cmp rsi, rax
    *(bytes<0>*)<sym> = t327;

    // 0x14244f931: mov eax, edx
    *(bytes<0>*)<sym> = t328;

    // 0x14244f939: movzx eax, al
    *(bytes<0>*)<sym> = t329;
    *(bytes<0>*)<sym> = t330;

    // 0x14244f947: movzx esi, bl
    *(bytes<0>*)<sym> = t331;
    *(bytes<0>*)<sym> = t332;

    // 0x14244f9fd: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4142;

    // 0x14244fa11: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4163;

    // 0x14244fa28: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4184;

    // 0x14244fa3c: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4207;

    // 0x14244fa50: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4228;

    // 0x14244fa64: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4249;

    // 0x14244fa74: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4282;

    // 0x14244fa8c: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4301;

    // 0x14244faa0: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4322;

    // 0x14244faa4: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v4041;

    // 0x14244fad0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xbe;
    *(uint8_t*)0x7fff001fed2e = 0xcf;
    *(uint8_t*)0x7fff001fed2d = 0x2e;
    *(uint8_t*)0x7fff001fed2c = 0x18;
    *(uint8_t*)0x7fff001fed2b = 0xd7;
    *(uint8_t*)0x7fff001fed2a = 0x18;
    *(uint8_t*)0x7fff001fed29 = 0xf;
    *(uint64_t*)0x7fff001fed28 = v4362;

    // 0x14244fadb: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4375;

    // 0x14244fae3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t333;
    *(uint8_t*)0x7fff001fecfe = t334;
    *(uint8_t*)0x7fff001fecfd = t335;
    *(uint8_t*)0x7fff001fecfc = t336;
    *(uint8_t*)0x7fff001fecfb = t337;
    *(uint8_t*)0x7fff001fecfa = t338;
    *(uint8_t*)0x7fff001fecf9 = t339;
    *(uint64_t*)0x7fff001fecf8 = v4388;

    // 0x14244faee: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4401;

    // 0x14244faf6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t340;
    *(uint8_t*)0x7fff001fedce = t341;
    *(uint8_t*)0x7fff001fedcd = t342;
    *(uint8_t*)0x7fff001fedcc = t343;
    *(uint8_t*)0x7fff001fedcb = t344;
    *(uint8_t*)0x7fff001fedca = t345;
    *(uint8_t*)0x7fff001fedc9 = t346;
    *(uint64_t*)0x7fff001fedc8 = v4414;

    // 0x14244fb08: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4429;

    // 0x14244fb16: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t347;
    *(uint8_t*)0x7fff001fecce = t348;
    *(uint8_t*)0x7fff001feccd = t349;
    *(uint8_t*)0x7fff001feccc = t350;
    *(uint8_t*)0x7fff001feccb = t351;
    *(uint8_t*)0x7fff001fecca = t352;
    *(uint8_t*)0x7fff001fecc9 = t353;
    *(uint64_t*)0x7fff001fecc8 = v4442;

    // 0x14244fb24: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4455;

    // 0x14244fb32: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t354;
    *(uint8_t*)0x7fff001fedde = t355;
    *(uint8_t*)0x7fff001feddd = t356;
    *(uint8_t*)0x7fff001feddc = t357;
    *(uint8_t*)0x7fff001feddb = t358;
    *(uint8_t*)0x7fff001fedda = t359;
    *(uint8_t*)0x7fff001fedd9 = t360;
    *(uint64_t*)0x7fff001fedd8 = v4468;

    // 0x14244fb3d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t361;
    *(uint8_t*)0x7fff001fed3e = t362;
    *(uint8_t*)0x7fff001fed3d = t363;
    *(uint8_t*)0x7fff001fed3c = t364;
    *(uint8_t*)0x7fff001fed3b = t365;
    *(uint8_t*)0x7fff001fed3a = t366;
    *(uint8_t*)0x7fff001fed39 = t367;
    *(uint64_t*)0x7fff001fed38 = v4481;

    // 0x14244fb4b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t368;
    *(uint8_t*)0x7fff001fed36 = t369;
    *(uint8_t*)0x7fff001fed35 = t370;
    *(uint8_t*)0x7fff001fed34 = t371;
    *(uint8_t*)0x7fff001fed33 = t372;
    *(uint8_t*)0x7fff001fed32 = t373;
    *(uint8_t*)0x7fff001fed31 = t374;
    *(uint64_t*)0x7fff001fed30 = v4494;

    // 0x14244fb59: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t375;
    *(uint8_t*)0x7fff001fed66 = t376;
    *(uint8_t*)0x7fff001fed65 = t377;
    *(uint8_t*)0x7fff001fed64 = t378;
    *(uint8_t*)0x7fff001fed63 = t379;
    *(uint8_t*)0x7fff001fed62 = t380;
    *(uint8_t*)0x7fff001fed61 = t381;
    *(uint64_t*)0x7fff001fed60 = v4507;

    // 0x14244fb67: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t382;
    *(uint8_t*)0x7fff001fed46 = t383;
    *(uint8_t*)0x7fff001fed45 = t384;
    *(uint8_t*)0x7fff001fed44 = t385;
    *(uint8_t*)0x7fff001fed43 = t386;
    *(uint8_t*)0x7fff001fed42 = t387;
    *(uint8_t*)0x7fff001fed41 = t388;
    *(uint64_t*)0x7fff001fed40 = v4520;

    // 0x14244fb75: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4533;

    // 0x14244fb83: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t389;
    *(uint8_t*)0x7fff001fed56 = t390;
    *(uint8_t*)0x7fff001fed55 = t391;
    *(uint8_t*)0x7fff001fed54 = t392;
    *(uint8_t*)0x7fff001fed53 = t393;
    *(uint8_t*)0x7fff001fed52 = t394;
    *(uint8_t*)0x7fff001fed51 = t395;
    *(uint64_t*)0x7fff001fed50 = v4546;

    // 0x14244fb91: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4559;

    // 0x14244fbc3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4584;

    // 0x14244fbf3: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4628;

    // 0x14244fbfe: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4643;

    // 0x14244fc09: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4658;

    // 0x14244fc14: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4673;

    // 0x14244fc30: cmp r13, r9
    *(bytes<0>*)<sym> = 0x39ff08f8cc0fe347;

    // 0x14244fc33: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14244fc83: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4793;

    // 0x14244fcdc: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001fec67 = t396;
    *(uint8_t*)0x7fff001fec66 = t397;
    *(uint8_t*)0x7fff001fec65 = t398;
    *(uint8_t*)0x7fff001fec64 = t399;
    *(uint8_t*)0x7fff001fec63 = t400;
    *(uint8_t*)0x7fff001fec62 = t401;
    *(uint8_t*)0x7fff001fec61 = t402;
    *(uint64_t*)0x7fff001fec60 = v4880;

    // 0x14244fd18: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001fec67 = t403;
    *(uint8_t*)0x7fff001fec66 = t404;
    *(uint8_t*)0x7fff001fec65 = t405;
    *(uint8_t*)0x7fff001fec64 = t406;
    *(uint8_t*)0x7fff001fec63 = t407;
    *(uint8_t*)0x7fff001fec62 = t408;
    *(uint8_t*)0x7fff001fec61 = t409;
    *(uint64_t*)0x7fff001fec60 = v4944;

    // 0x14244fd54: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fec67 = t410;
    *(uint8_t*)0x7fff001fec66 = t411;
    *(uint8_t*)0x7fff001fec65 = t412;
    *(uint8_t*)0x7fff001fec64 = t413;
    *(uint8_t*)0x7fff001fec63 = t414;
    *(uint8_t*)0x7fff001fec62 = t415;
    *(uint8_t*)0x7fff001fec61 = t416;
    *(uint64_t*)0x7fff001fec60 = v5008;

    // 0x14244fd90: mov qword ptr [r8 + rsi], rbx
    *(uint64_t*)0x7fff001fec60 = v5072;

    // 0x14244fdcc: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fec67 = t417;
    *(uint8_t*)0x7fff001fec66 = t418;
    *(uint8_t*)0x7fff001fec65 = t419;
    *(uint8_t*)0x7fff001fec64 = t420;
    *(uint8_t*)0x7fff001fec63 = t421;
    *(uint8_t*)0x7fff001fec62 = t422;
    *(uint8_t*)0x7fff001fec61 = t423;
    *(uint64_t*)0x7fff001fec60 = v5136;

    // 0x14244fe0b: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fec67 = t424;
    *(uint8_t*)0x7fff001fec66 = t425;
    *(uint8_t*)0x7fff001fec65 = t426;
    *(uint8_t*)0x7fff001fec64 = t427;
    *(uint8_t*)0x7fff001fec63 = t428;
    *(uint8_t*)0x7fff001fec62 = t429;
    *(uint8_t*)0x7fff001fec61 = t430;
    *(uint64_t*)0x7fff001fec60 = v5200;

    // 0x14244fe4a: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fec67 = t431;
    *(uint8_t*)0x7fff001fec66 = t432;
    *(uint8_t*)0x7fff001fec65 = t433;
    *(uint8_t*)0x7fff001fec64 = t434;
    *(uint8_t*)0x7fff001fec63 = t435;
    *(uint8_t*)0x7fff001fec62 = t436;
    *(uint8_t*)0x7fff001fec61 = t437;
    *(uint64_t*)0x7fff001fec60 = v5264;

    // 0x14244fe89: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fec67 = t438;
    *(uint8_t*)0x7fff001fec66 = t439;
    *(uint8_t*)0x7fff001fec65 = t440;
    *(uint8_t*)0x7fff001fec64 = t441;
    *(uint8_t*)0x7fff001fec63 = t442;
    *(uint8_t*)0x7fff001fec62 = t443;
    *(uint8_t*)0x7fff001fec61 = t444;
    *(uint64_t*)0x7fff001fec60 = v5328;

    // 0x14244ffa5: movups xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x14244fff1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x4b;
    *(uint8_t*)0x7fff001fedce = 0xec;
    *(uint8_t*)0x7fff001fedcd = 0x74;
    *(uint8_t*)0x7fff001fedcc = 0xe9;
    *(uint8_t*)0x7fff001fedcb = 0x4;
    *(uint8_t*)0x7fff001fedca = 0xd9;
    *(uint8_t*)0x7fff001fedc9 = 0x7a;
    *(uint64_t*)0x7fff001fedc8 = v5739;

    // 0x14244ffff: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7fff001fec67 = 0x87;
    *(uint8_t*)0x7fff001fec66 = 0xca;
    *(uint8_t*)0x7fff001fec65 = 0x19;
    *(uint8_t*)0x7fff001fec64 = 0xdf;
    *(uint8_t*)0x7fff001fec63 = 0xc4;
    *(uint8_t*)0x7fff001fec62 = 0x67;
    *(uint8_t*)0x7fff001fec61 = 0x90;
    *(uint64_t*)0x7fff001fec60 = v5731;

    // 0x142450016: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v4427;

    // 0x1424500f7: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6057;

    // 0x14245024a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x18e63d1a1c20291;

    // 0x142450268: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6474;

    // 0x14245027b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6498;

    // 0x1424502c3: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t445;
    *(uint8_t*)0x7fff001fed86 = t446;
    *(uint8_t*)0x7fff001fed85 = t447;
    *(uint8_t*)0x7fff001fed84 = t448;
    *(uint8_t*)0x7fff001fed83 = t449;
    *(uint8_t*)0x7fff001fed82 = t450;
    *(uint8_t*)0x7fff001fed81 = t451;
    *(uint64_t*)0x7fff001fed80 = v6580;

    // 0x1424502f9: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6520;

    // 0x14245030e: movzx ecx, cl
    *(bytes<0>*)<sym> = t452;
    *(bytes<0>*)<sym> = t453;

    // 0x14245035d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6777;

    // 0x1424503ab: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t454;
    *(uint8_t*)0x7fff001fedf6 = t455;
    *(uint8_t*)0x7fff001fedf5 = t456;
    *(uint8_t*)0x7fff001fedf4 = t457;
    *(uint8_t*)0x7fff001fedf3 = t458;
    *(uint8_t*)0x7fff001fedf2 = t459;
    *(uint8_t*)0x7fff001fedf1 = t460;
    *(uint64_t*)0x7fff001fedf0 = v6871;

    // 0x1424503d8: movzx edx, al
    *(bytes<0>*)<sym> = t461;
    *(bytes<0>*)<sym> = t462;

    // 0x14245042b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x7f;
    *(uint8_t*)0x7fff001fed96 = 0x15;
    *(uint8_t*)0x7fff001fed95 = 0xbd;
    *(uint8_t*)0x7fff001fed94 = 0x81;
    *(uint8_t*)0x7fff001fed93 = 0x87;
    *(uint8_t*)0x7fff001fed92 = 0x38;
    *(uint8_t*)0x7fff001fed91 = 0x65;
    *(uint64_t*)0x7fff001fed90 = v7035;

    // 0x142450473: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6889;

    // 0x1424504b2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7234;

    // 0x1424504cf: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7263;

    // 0x1424504e0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7287;

    // 0x1424504f0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7306;

    // 0x142450514: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6960;

    // 0x14245051e: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6981;

    // 0x142450525: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7384;

    // 0x14245052c: movzx ecx, dl
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x142450532: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t465;
    *(uint8_t*)0x7fff001fed8e = t466;
    *(uint8_t*)0x7fff001fed8d = t467;
    *(uint8_t*)0x7fff001fed8c = t468;
    *(uint8_t*)0x7fff001fed8b = t469;
    *(uint8_t*)0x7fff001fed8a = t470;
    *(uint8_t*)0x7fff001fed89 = t471;
    *(uint64_t*)0x7fff001fed88 = v7413;

    // 0x142450540: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t472;
    *(uint8_t*)0x7fff001fee1e = t473;
    *(uint8_t*)0x7fff001fee1d = t474;
    *(uint8_t*)0x7fff001fee1c = t475;
    *(uint8_t*)0x7fff001fee1b = t476;
    *(uint8_t*)0x7fff001fee1a = t477;
    *(uint8_t*)0x7fff001fee19 = t478;
    *(uint64_t*)0x7fff001fee18 = v7435;

    // 0x142450565: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7486;

    // 0x1424505b0: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7596;

    // 0x1424505b8: cmp rsi, rdx
    *(bytes<0>*)<sym> = t479;

    // 0x1424505bb: adc ecx, 0
    *(bytes<0>*)<sym> = t480;

    // 0x1424505f1: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7402;

    // 0x142450677: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7834;

    // 0x1424506a8: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424506b1: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1424506d6: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424506f0: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424506fa: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14245070b: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0x7f;
    *(uint8_t*)0x7fff001fee46 = 0x15;
    *(uint8_t*)0x7fff001fee45 = 0xbd;
    *(uint8_t*)0x7fff001fee44 = 0x81;
    *(uint8_t*)0x7fff001fee43 = 0x87;
    *(uint8_t*)0x7fff001fee42 = 0x38;
    *(uint8_t*)0x7fff001fee41 = 0x65;
    *(uint64_t*)0x7fff001fee40 = v8048;

    // 0x142450716: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8061;

    // 0x142450722: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8074;

    // 0x14245072b: mov qword ptr [r12 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8087;

    // 0x142450730: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t481;
    *(uint8_t*)0x7fff001fee76 = t482;
    *(uint8_t*)0x7fff001fee75 = t483;
    *(uint8_t*)0x7fff001fee74 = t484;
    *(uint8_t*)0x7fff001fee73 = t485;
    *(uint8_t*)0x7fff001fee72 = t486;
    *(uint8_t*)0x7fff001fee71 = t487;
    *(uint64_t*)0x7fff001fee70 = v7566;

    // 0x142450739: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t488;
    *(uint8_t*)0x7fff001fee8e = t489;
    *(uint8_t*)0x7fff001fee8d = t490;
    *(uint8_t*)0x7fff001fee8c = t491;
    *(uint8_t*)0x7fff001fee8b = t492;
    *(uint8_t*)0x7fff001fee8a = t493;
    *(uint8_t*)0x7fff001fee89 = t494;
    *(uint64_t*)0x7fff001fee88 = v8111;

    // 0x14245073e: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t495;
    *(uint8_t*)0x7fff001feece = t496;
    *(uint8_t*)0x7fff001feecd = t497;
    *(uint8_t*)0x7fff001feecc = t498;
    *(uint8_t*)0x7fff001feecb = t499;
    *(uint8_t*)0x7fff001feeca = t500;
    *(uint8_t*)0x7fff001feec9 = t501;
    *(uint64_t*)0x7fff001feec8 = v7731;

    // 0x142450746: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7816;

    // 0x14245074e: mov qword ptr [r12 + 0xe0], r10
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7860;

    // 0x14245075a: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8157;

    // 0x1424507a0: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8244;

    // 0x142450833: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v8388;

    // 0x14245085a: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t502;
    *(uint8_t*)0x7fff001fef46 = t503;
    *(uint8_t*)0x7fff001fef45 = t504;
    *(uint8_t*)0x7fff001fef44 = t505;
    *(uint8_t*)0x7fff001fef43 = t506;
    *(uint8_t*)0x7fff001fef42 = t507;
    *(uint8_t*)0x7fff001fef41 = t508;
    *(uint64_t*)0x7fff001fef40 = v8425;

    // 0x142450899: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t509;
    *(uint8_t*)0x7fff001fef66 = t510;
    *(uint8_t*)0x7fff001fef65 = t511;
    *(uint8_t*)0x7fff001fef64 = t512;
    *(uint8_t*)0x7fff001fef63 = t513;
    *(uint8_t*)0x7fff001fef62 = t514;
    *(uint8_t*)0x7fff001fef61 = t515;
    *(uint64_t*)0x7fff001fef60 = v8485;

    // 0x1424508b9: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t516;
    *(uint8_t*)0x7fff001fef9e = t517;
    *(uint8_t*)0x7fff001fef9d = t518;
    *(uint8_t*)0x7fff001fef9c = t519;
    *(uint8_t*)0x7fff001fef9b = t520;
    *(uint8_t*)0x7fff001fef9a = t521;
    *(uint8_t*)0x7fff001fef99 = t522;
    *(uint64_t*)0x7fff001fef98 = v8516;

    // 0x1424508e7: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8558;

    // 0x1424508ef: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8539;

    // 0x142450924: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8636;

    // 0x142450952: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8678;

    // 0x14245095a: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8665;

    // 0x1424509c4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8798;

    // 0x1403f93b7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x93;
    *(uint64_t*)0x7fff001fee38 = 0x1403f93bc;

    // 0x1403f93c4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x93;
    *(uint64_t*)0x7fff001feff8 = 0x1403f93c8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t523;
    *(uint8_t*)0x7fff001feff6 = t524;
    *(uint8_t*)0x7fff001feff5 = t525;
    *(uint8_t*)0x7fff001feff4 = t526;
    *(uint8_t*)0x7fff001feff3 = t527;
    *(uint8_t*)0x7fff001feff2 = t528;
    *(uint8_t*)0x7fff001feff1 = t529;
    *(uint64_t*)0x7fff001feff0 = v9059;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t530;
    *(uint8_t*)0x7fff001fefee = t531;
    *(uint8_t*)0x7fff001fefed = t532;
    *(uint8_t*)0x7fff001fefec = t533;
    *(uint8_t*)0x7fff001fefeb = t534;
    *(uint8_t*)0x7fff001fefea = t535;
    *(uint8_t*)0x7fff001fefe9 = t536;
    *(uint64_t*)0x7fff001fefe8 = v9067;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t537;
    *(uint8_t*)0x7fff001fefe6 = t538;
    *(uint8_t*)0x7fff001fefe5 = t539;
    *(uint8_t*)0x7fff001fefe4 = t540;
    *(uint8_t*)0x7fff001fefe3 = t541;
    *(uint8_t*)0x7fff001fefe2 = t542;
    *(uint8_t*)0x7fff001fefe1 = t543;
    *(uint64_t*)0x7fff001fefe0 = v9099;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t544;
    *(uint8_t*)0x7fff001fefde = t545;
    *(uint8_t*)0x7fff001fefdd = t546;
    *(uint8_t*)0x7fff001fefdc = t547;
    *(uint8_t*)0x7fff001fefdb = t548;
    *(uint8_t*)0x7fff001fefda = t549;
    *(uint8_t*)0x7fff001fefd9 = t550;
    *(uint64_t*)0x7fff001fefd8 = v9097;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25b18: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
