# Devirtualized pseudocode — chain driver_14042ff4c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042ff4c` |
| seed | `0xab16ea75fae7493a` |
| insns_emulated | `3587` |
| expected_insns | `968` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259c2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 959 |
| raw mem_writes | 6247 |
| stmts after lifting | 2250 |
| constant-only writes before fold | 1277 |
| constant-only writes after fold  | 1277 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 648 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259c4
```

## CSE common sub-expressions

```
    t1 = (v2792 ^ v2990)
    t2 = (v2994 * v2990)
    t3 = (v3005 >> 0x3c)
    t4 = (v3014 >> 0x20)
    t5 = (v3016 >> (zext<64>(extract<7:0>(v3007)) & 0x3f))
    t6 = (v3023 ^ v3001)
    t7 = (v3041 ^ v3039)
    t8 = (v3043 * v3039)
    t9 = (v3054 >> 0x3c)
   t10 = (v3063 >> 0x20)
   t11 = (v3065 >> (zext<64>(extract<7:0>(v3056)) & 0x3f))
   t12 = (v3037 * v2990)
   t13 = (v3072 ^ v3050)
   t14 = (v3083 * v3039)
   t15 = (v3090 ^ v3079)
   t16 = (v3103 ^ v3101)
   t17 = (v3105 * v3101)
   t18 = (v3116 >> 0x3c)
   t19 = (v3125 >> 0x20)
   t20 = (v3127 >> (zext<64>(extract<7:0>(v3118)) & 0x3f))
   t21 = (v3141 ^ v3094)
   t22 = (v3134 ^ v3112)
   t23 = (v3150 * v3101)
   t24 = (v3157 ^ v3079)
   t25 = (v3179 ^ v3161)
   t26 = (v3181 | v3143)
   t27 = (v3197 ^ v3195)
   t28 = (v3199 * v3195)
   t29 = (v3210 >> 0x3c)
   t30 = (v3219 >> 0x20)
   t31 = (v3221 >> (zext<64>(extract<7:0>(v3212)) & 0x3f))
   t32 = (v3228 ^ v3206)
   t33 = (v3235 * v3195)
   t34 = (v3242 ^ v3079)
   t35 = (v3253 ^ v3246)
   t36 = (v3255 | v3188)
   t37 = concat(0x0, ((v3274 == 1) ? 0x1 : 0x0))
   t38 = (v3280 ^ v3278)
   t39 = (v3282 * v3278)
   t40 = (v3293 >> 0x3c)
   t41 = (v3302 >> 0x20)
   t42 = (v3304 >> (zext<64>(extract<7:0>(v3295)) & 0x3f))
   t43 = (v3311 ^ v3289)
   t44 = (v3318 * v3278)
   t45 = (v3331 ^ v3329)
   t46 = (v3333 * v3329)
   t47 = (v3344 >> 0x3c)
   t48 = (v3353 >> 0x20)
   t49 = (v3355 >> (zext<64>(extract<7:0>(v3346)) & 0x3f))
   t50 = (v3362 ^ v3340)
   t51 = (v3369 * v3329)
   t52 = (v3376 ^ v3325)
   t53 = concat(extract<63:8>(v2050), ((v3435 == 1) ? 0x1 : 0x0))
   t54 = (v3445 ^ v3443)
   t55 = (v3458 * v3443)
   t56 = (v3469 >> 0x3c)
   t57 = (v3480 >> 0x20)
   t58 = (v3482 >> (zext<64>(extract<7:0>(v3471)) & 0x3f))
   t59 = (v3489 ^ v3465)
   t60 = (v3496 * v3443)
   t61 = (v3503 ^ v3425)
   t62 = concat(0xacb5554ec8e3b5, ((v3535 == 1) ? 0x1 : 0x0))
   t63 = (v2992 ^ v3543)
   t64 = (v3545 * v3543)
   t65 = (v3556 >> 0x3c)
   t66 = (v3565 >> 0x20)
   t67 = (v3567 >> (zext<64>(extract<7:0>(v3558)) & 0x3f))
   t68 = (v3574 ^ v3552)
   t69 = (v3581 * v3543)
   t70 = (v3588 ^ v3514)
   t71 = concat(extract<63:8>(v3465), ((v3607 == 1) ? 0x1 : 0x0))
   t72 = concat(0xacb5554ec8e3b5, (((v3535 == 1) ? 0x1 : 0x0) & ((v3435 == 1) ? 0x1 : 0x0)))
   t73 = concat(0xacb5554ec8e3b5, ((((v3535 == 1) ? 0x1 : 0x0) & ((v3435 == 1) ? 0x1 : 0x0)) & ((v3607 == 1) ? 0x1 : 0x0)))
   t74 = zext<?>(v3634)
   t75 = (v4553 * v3773)
   t76 = (v5161 ^ v5157)
   t77 = (v5163 * v5157)
   t78 = (v5174 >> 0x3c)
   t79 = (v5183 >> 0x20)
   t80 = (v5185 >> (zext<64>(extract<7:0>(v5176)) & 0x3f))
   t81 = (v5192 ^ v5170)
   t82 = (v5199 * v5157)
   t83 = (v5206 ^ v3079)
   t84 = (v5273 + v5265)
   t85 = (v5285 ^ v5283)
   t86 = (v5287 * v5283)
   t87 = (v5298 >> 0x3c)
   t88 = (v5307 >> 0x20)
   t89 = (v5309 >> (zext<64>(extract<7:0>(v5300)) & 0x3f))
   t90 = (v5316 ^ v5294)
   t91 = (v5323 * v5283)
   t92 = (v5330 ^ v3425)
   t93 = (v5418 + v5410)
   t94 = concat(0x0, ((v3535 == 1) ? 0x1 : 0x0))
   t95 = concat(0x0, (((v3535 == 1) ? 0x1 : 0x0) & ((v3607 == 1) ? 0x1 : 0x0)))
   t96 = concat(0x0, ((((v3535 == 1) ? 0x1 : 0x0) & ((v3607 == 1) ? 0x1 : 0x0)) & ((v3435 == 1) ? 0x1 : 0x0)))
   t97 = zext<?>(v5904)
   t98 = zext<?>(v5907)
   t99 = (v5973 - v5975)
  t100 = zext<?>(v6053)
  t101 = zext<?>(v6061)
  t102 = zext<?>(v6076)
  t103 = zext<?>(v6079)
  t104 = zext<?>(v6087)
  t105 = (v6051 >> 0x1b)
  t106 = zext<?>(v6109)
  t107 = zext<?>(v6112)
  t108 = zext<?>(v6129)
  t109 = zext<?>(v6132)
  t110 = concat(0x0, (((~(v6166) & ~(v6170)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v6184)
  t112 = zext<?>(v6200)
  t113 = zext<?>(v6209)
  t114 = (v6201 << 0x1b)
  t115 = (v6231 >> 0x36)
  t116 = zext<?>(v6249)
  t117 = concat(0x0, (((~(v6321) & ~(v6325)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6392)
  t119 = zext<?>(v6401)
  t120 = concat(0x0, ((v6422 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v6426)
  t122 = zext<?>(v6434)
  t123 = zext<?>(v6442)
  t124 = zext<?>(v6451)
  t125 = zext<?>(v6468)
  t126 = (v6477 & v6224)
  t127 = (v6469 << 0x36)
  t128 = (v6479 | v6486)
  t129 = (v6500 - v6493)
  t130 = (v6635 - v6493)
  t131 = (v7251 - v7227)
  t132 = (v7271 + v7269)
  t133 = (v7281 - v7227)
  t134 = (v7311 + v7303)
  t135 = (v7777 * v7775)
  t136 = (v7783 >> 0x20)
  t137 = (v7792 >> 0x3c)
  t138 = (v7785 >> (zext<64>(extract<7:0>(v7794)) & 0x3f))
  t139 = (v7801 ^ v7779)
  t140 = (v7810 * v7775)
  t141 = (v7817 ^ v7771)
  t142 = (v7842 * v7821)
  t143 = -(v7844)
  t144 = (v7860 * v7821)
  t145 = (v7866 ^ v7771)
  t146 = (v7868 ^ v7862)
  t147 = (v7882 * v7821)
  t148 = (v7888 - v7884)
  t149 = extract<63:56>(v2048)
  t150 = extract<55:48>(v2048)
  t151 = extract<47:40>(v2048)
  t152 = extract<39:32>(v2048)
  t153 = extract<31:24>(v2048)
  t154 = extract<23:16>(v2048)
  t155 = extract<15:8>(v2048)
  t156 = extract<63:56>(v2050)
  t157 = extract<55:48>(v2050)
  t158 = extract<47:40>(v2050)
  t159 = extract<39:32>(v2050)
  t160 = extract<31:24>(v2050)
  t161 = extract<23:16>(v2050)
  t162 = extract<15:8>(v2050)
  t163 = extract<63:56>(v2054)
  t164 = extract<55:48>(v2054)
  t165 = extract<47:40>(v2054)
  t166 = extract<39:32>(v2054)
  t167 = extract<31:24>(v2054)
  t168 = extract<23:16>(v2054)
  t169 = extract<15:8>(v2054)
  t170 = extract<63:56>(v2058)
  t171 = extract<55:48>(v2058)
  t172 = extract<47:40>(v2058)
  t173 = extract<39:32>(v2058)
  t174 = extract<31:24>(v2058)
  t175 = extract<23:16>(v2058)
  t176 = extract<15:8>(v2058)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2053)
  t192 = extract<55:48>(v2053)
  t193 = extract<47:40>(v2053)
  t194 = extract<39:32>(v2053)
  t195 = extract<31:24>(v2053)
  t196 = extract<23:16>(v2053)
  t197 = extract<15:8>(v2053)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2057)
  t206 = extract<55:48>(v2057)
  t207 = extract<47:40>(v2057)
  t208 = extract<39:32>(v2057)
  t209 = extract<31:24>(v2057)
  t210 = extract<23:16>(v2057)
  t211 = extract<15:8>(v2057)
  t212 = extract<63:56>(v2403)
  t213 = extract<55:48>(v2403)
  t214 = extract<47:40>(v2403)
  t215 = extract<39:32>(v2403)
  t216 = extract<31:24>(v2403)
  t217 = extract<23:16>(v2403)
  t218 = extract<15:8>(v2403)
  t219 = extract<63:56>(v2059)
  t220 = extract<55:48>(v2059)
  t221 = extract<47:40>(v2059)
  t222 = extract<39:32>(v2059)
  t223 = extract<31:24>(v2059)
  t224 = extract<23:16>(v2059)
  t225 = extract<15:8>(v2059)
  t226 = extract<63:56>(v2049)
  t227 = extract<55:48>(v2049)
  t228 = extract<47:40>(v2049)
  t229 = extract<39:32>(v2049)
  t230 = extract<31:24>(v2049)
  t231 = extract<23:16>(v2049)
  t232 = extract<15:8>(v2049)
  t233 = extract<63:56>(v3079)
  t234 = extract<55:48>(v3079)
  t235 = extract<47:40>(v3079)
  t236 = extract<39:32>(v3079)
  t237 = extract<31:24>(v3079)
  t238 = extract<23:16>(v3079)
  t239 = extract<15:8>(v3079)
  t240 = (v3418 - v3427)
  t241 = extract<63:56>(v2992)
  t242 = extract<55:48>(v2992)
  t243 = extract<47:40>(v2992)
  t244 = extract<39:32>(v2992)
  t245 = extract<31:24>(v2992)
  t246 = extract<23:16>(v2992)
  t247 = extract<15:8>(v2992)
  t248 = extract<63:56>(v3425)
  t249 = extract<55:48>(v3425)
  t250 = extract<47:40>(v3425)
  t251 = extract<39:32>(v3425)
  t252 = extract<31:24>(v3425)
  t253 = extract<23:16>(v3425)
  t254 = extract<15:8>(v3425)
  t255 = (v3507 - v3527)
  t256 = ((v3535 == 1) ? 0x1 : 0x0)
  t257 = (v3592 - v3599)
  t258 = ((v3607 == 1) ? 0x1 : 0x0)
  t259 = ((((v3535 == 1) ? 0x1 : 0x0) & ((v3435 == 1) ? 0x1 : 0x0)) & ((v3607 == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v3633)
  t261 = extract<63:56>(v3745)
  t262 = extract<55:48>(v3745)
  t263 = extract<47:40>(v3745)
  t264 = extract<39:32>(v3745)
  t265 = extract<31:24>(v3745)
  t266 = extract<23:16>(v3745)
  t267 = extract<15:8>(v3745)
  t268 = extract<63:56>(v3773)
  t269 = extract<55:48>(v3773)
  t270 = extract<47:40>(v3773)
  t271 = extract<39:32>(v3773)
  t272 = extract<31:24>(v3773)
  t273 = extract<23:16>(v3773)
  t274 = extract<15:8>(v3773)
  t275 = extract<63:56>(v3812)
  t276 = extract<55:48>(v3812)
  t277 = extract<47:40>(v3812)
  t278 = extract<39:32>(v3812)
  t279 = extract<31:24>(v3812)
  t280 = extract<23:16>(v3812)
  t281 = extract<15:8>(v3812)
  t282 = extract<63:56>(v3825)
  t283 = extract<55:48>(v3825)
  t284 = extract<47:40>(v3825)
  t285 = extract<39:32>(v3825)
  t286 = extract<31:24>(v3825)
  t287 = extract<23:16>(v3825)
  t288 = extract<15:8>(v3825)
  t289 = extract<63:56>(v3840)
  t290 = extract<55:48>(v3840)
  t291 = extract<47:40>(v3840)
  t292 = extract<39:32>(v3840)
  t293 = extract<31:24>(v3840)
  t294 = extract<23:16>(v3840)
  t295 = extract<15:8>(v3840)
  t296 = extract<63:56>(v3866)
  t297 = extract<55:48>(v3866)
  t298 = extract<47:40>(v3866)
  t299 = extract<39:32>(v3866)
  t300 = extract<31:24>(v3866)
  t301 = extract<23:16>(v3866)
  t302 = extract<15:8>(v3866)
  t303 = extract<63:56>(v3905)
  t304 = extract<55:48>(v3905)
  t305 = extract<47:40>(v3905)
  t306 = extract<39:32>(v3905)
  t307 = extract<31:24>(v3905)
  t308 = extract<23:16>(v3905)
  t309 = extract<15:8>(v3905)
  t310 = extract<31:24>(v4555)
  t311 = extract<23:16>(v4555)
  t312 = extract<15:8>(v4555)
  t313 = extract<31:0>(v4555)
  t314 = extract<63:56>(v5210)
  t315 = extract<55:48>(v5210)
  t316 = extract<47:40>(v5210)
  t317 = extract<39:32>(v5210)
  t318 = extract<31:24>(v5210)
  t319 = extract<23:16>(v5210)
  t320 = extract<15:8>(v5210)
  t321 = extract<63:56>(v5334)
  t322 = extract<55:48>(v5334)
  t323 = extract<47:40>(v5334)
  t324 = extract<39:32>(v5334)
  t325 = extract<31:24>(v5334)
  t326 = extract<23:16>(v5334)
  t327 = extract<15:8>(v5334)
  t328 = ((((v3535 == 1) ? 0x1 : 0x0) & ((v3607 == 1) ? 0x1 : 0x0)) & ((v3435 == 1) ? 0x1 : 0x0))
  t329 = zext<?>(v5903)
  t330 = (v5904 | 0x1c066bab)
  t331 = extract<63:56>(v6028)
  t332 = extract<55:48>(v6028)
  t333 = extract<47:40>(v6028)
  t334 = extract<39:32>(v6028)
  t335 = extract<31:24>(v6028)
  t336 = extract<23:16>(v6028)
  t337 = extract<15:8>(v6028)
  t338 = extract<31:0>(v6051)
  t339 = (v6076 & 0x7ffffff)
  t340 = (v6061 & 0x7ffffff)
  t341 = extract<31:0>(v6102)
  t342 = (v6109 & 0x7ffffff)
  t343 = -(v6087)
  t344 = (v6129 & 0x7ffffff)
  t345 = -(extract<31:0>(v6172))
  t346 = (0x7ffffff & v6200)
  t347 = extract<31:0>(v6233)
  t348 = (v6209 - v6184)
  t349 = extract<63:56>(v6377)
  t350 = extract<55:48>(v6377)
  t351 = extract<47:40>(v6377)
  t352 = extract<39:32>(v6377)
  t353 = extract<31:24>(v6377)
  t354 = extract<23:16>(v6377)
  t355 = extract<15:8>(v6377)
  t356 = (v6132 + extract<31:0>(v6172))
  t357 = -(v6392)
  t358 = (v6401 & 0x7ffffff)
  t359 = (extract<31:0>(v6424) & extract<31:0>(v6172))
  t360 = (v6426 | extract<31:0>(v6390))
  t361 = (v6434 + v6249)
  t362 = (v6451 - v6442)
  t363 = extract<63:56>(v6516)
  t364 = extract<55:48>(v6516)
  t365 = extract<47:40>(v6516)
  t366 = extract<39:32>(v6516)
  t367 = extract<31:24>(v6516)
  t368 = extract<23:16>(v6516)
  t369 = extract<15:8>(v6516)
  t370 = extract<63:56>(v6622)
  t371 = extract<55:48>(v6622)
  t372 = extract<47:40>(v6622)
  t373 = extract<39:32>(v6622)
  t374 = extract<31:24>(v6622)
  t375 = extract<23:16>(v6622)
  t376 = extract<15:8>(v6622)
  t377 = extract<63:56>(v6649)
  t378 = extract<55:48>(v6649)
  t379 = extract<47:40>(v6649)
  t380 = extract<39:32>(v6649)
  t381 = extract<31:24>(v6649)
  t382 = extract<23:16>(v6649)
  t383 = extract<15:8>(v6649)
  t384 = extract<63:56>(v7649)
  t385 = extract<55:48>(v7649)
  t386 = extract<47:40>(v7649)
  t387 = extract<39:32>(v7649)
  t388 = extract<31:24>(v7649)
  t389 = extract<23:16>(v7649)
  t390 = extract<15:8>(v7649)
  t391 = extract<63:56>(v7657)
  t392 = extract<55:48>(v7657)
  t393 = extract<47:40>(v7657)
  t394 = extract<39:32>(v7657)
  t395 = extract<31:24>(v7657)
  t396 = extract<23:16>(v7657)
  t397 = extract<15:8>(v7657)
  t398 = extract<63:56>(v7689)
  t399 = extract<55:48>(v7689)
  t400 = extract<47:40>(v7689)
  t401 = extract<39:32>(v7689)
  t402 = extract<31:24>(v7689)
  t403 = extract<23:16>(v7689)
  t404 = extract<15:8>(v7689)
  t405 = extract<63:56>(v7687)
  t406 = extract<55:48>(v7687)
  t407 = extract<47:40>(v7687)
  t408 = extract<39:32>(v7687)
  t409 = extract<31:24>(v7687)
  t410 = extract<23:16>(v7687)
  t411 = extract<15:8>(v7687)
  t412 = extract<7:0>(v7835)
  t413 = (0x2 * extract<7:0>(v7835))
  t414 = (0x3 * extract<7:0>(v7835))
  t415 = (0x4 * extract<7:0>(v7835))
  t416 = (0x5 * extract<7:0>(v7835))
  t417 = (0x6 * extract<7:0>(v7835))
  t418 = (0x7 * extract<7:0>(v7835))
  t419 = (0x8 * extract<7:0>(v7835))
  t420 = (0x9 * extract<7:0>(v7835))
  t421 = (0xa * extract<7:0>(v7835))
  t422 = (0xb * extract<7:0>(v7835))
  t423 = (0xc * extract<7:0>(v7835))
  t424 = (0xd * extract<7:0>(v7835))
  t425 = (0xe * extract<7:0>(v7835))
  t426 = (0xf * extract<7:0>(v7835))
  t427 = (0x10 * extract<7:0>(v7835))
  t428 = (0x11 * extract<7:0>(v7835))
  t429 = (0x12 * extract<7:0>(v7835))
  t430 = (0x13 * extract<7:0>(v7835))
  t431 = (0x14 * extract<7:0>(v7835))
  t432 = (0x15 * extract<7:0>(v7835))
  t433 = (0x16 * extract<7:0>(v7835))
  t434 = (0x17 * extract<7:0>(v7835))
  t435 = (0x18 * extract<7:0>(v7835))
  t436 = (0x19 * extract<7:0>(v7835))
  t437 = (0x1a * extract<7:0>(v7835))
  t438 = (0x1b * extract<7:0>(v7835))
  t439 = (0x1c * extract<7:0>(v7835))
  t440 = (0x1d * extract<7:0>(v7835))
  t441 = (0x1e * extract<7:0>(v7835))
  t442 = (0x1f * extract<7:0>(v7835))
  t443 = (0x20 * extract<7:0>(v7835))
  t444 = (0x21 * extract<7:0>(v7835))
  t445 = (0x22 * extract<7:0>(v7835))
  t446 = (0x23 * extract<7:0>(v7835))
  t447 = (0x24 * extract<7:0>(v7835))
  t448 = (0x25 * extract<7:0>(v7835))
  t449 = (0x26 * extract<7:0>(v7835))
  t450 = (0x27 * extract<7:0>(v7835))
  t451 = (0x28 * extract<7:0>(v7835))
  t452 = (0x29 * extract<7:0>(v7835))
  t453 = (0x2a * extract<7:0>(v7835))
  t454 = (0x2b * extract<7:0>(v7835))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426ea46d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429089ea: mov rbp, rsp
    rbp = v2770;

    // 0x1429089f4: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1429089f9: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142908a08: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x142908a2f: mov rax, rcx
    rax = v2835;

    // 0x142908a5b: add r11, rdx
    r11 = v2893;

    // 0x142908a82: mov rsi, rdx
    rsi = v2945;

    // 0x142908aa9: mov rax, rdi
    rax = v2792;

    // 0x142908aac: xor rdi, rdx
    rdi = t1;

    // 0x142908aaf: imul rdi, rdx
    rdi = t2;

    // 0x142908ab3: mov rcx, rdi
    rcx = v3001;

    // 0x142908ab6: shr rcx, 0x3c
    rcx = t3;

    // 0x142908aba: mov r10, rdi
    r10 = v3001;

    // 0x142908abd: shr r10, 0x20
    r10 = t4;

    // 0x142908ac1: shr r10, cl
    r10 = t5;

    // 0x142908ac4: xor r10, rdi
    r10 = t6;

    // 0x142908ac7: mov r13, r10
    r13 = v3030;

    // 0x142908ad4: mov r14, rax
    r14 = v2992;

    // 0x142908ad7: xor r14, r10
    r14 = t7;

    // 0x142908ada: imul r14, r10
    r14 = t8;

    // 0x142908ade: mov rcx, r14
    rcx = v3050;

    // 0x142908ae1: shr rcx, 0x3c
    rcx = t9;

    // 0x142908ae5: mov rdi, r14
    rdi = v3050;

    // 0x142908ae8: shr rdi, 0x20
    rdi = t10;

    // 0x142908aec: shr rdi, cl
    rdi = t11;

    // 0x142908aef: imul r13, rdx
    r13 = t12;

    // 0x142908af3: xor rdi, r14
    rdi = t13;

    // 0x142908af6: imul rdi, r10
    rdi = t14;

    // 0x142908afa: xor rdi, r13
    rdi = t15;

    // 0x142908b07: mov r10, rax
    r10 = v2992;

    // 0x142908b0a: xor r10, rdx
    r10 = t16;

    // 0x142908b0d: imul r10, rdx
    r10 = t17;

    // 0x142908b11: mov rcx, r10
    rcx = v3112;

    // 0x142908b14: shr rcx, 0x3c
    rcx = t18;

    // 0x142908b18: mov r14, r10
    r14 = v3112;

    // 0x142908b1b: shr r14, 0x20
    r14 = t19;

    // 0x142908b1f: shr r14, cl
    r14 = t20;

    // 0x142908b2c: xor rcx, rdi
    rcx = t21;

    // 0x142908b2f: xor r14, r10
    r14 = t22;

    // 0x142908b32: imul r14, rdx
    r14 = t23;

    // 0x142908b36: xor r14, r13
    r14 = t24;

    // 0x142908b47: xor rdx, r14
    rdx = t25;

    // 0x142908b4a: or rdx, rcx
    rdx = t26;

    // 0x142908b57: mov r10, rax
    r10 = v2992;

    // 0x142908b5a: xor r10, rdi
    r10 = t27;

    // 0x142908b5d: imul r10, rdi
    r10 = t28;

    // 0x142908b61: mov rcx, r10
    rcx = v3206;

    // 0x142908b64: shr rcx, 0x3c
    rcx = t29;

    // 0x142908b68: mov r14, r10
    r14 = v3206;

    // 0x142908b6b: shr r14, 0x20
    r14 = t30;

    // 0x142908b6f: shr r14, cl
    r14 = t31;

    // 0x142908b72: xor r14, r10
    r14 = t32;

    // 0x142908b75: imul r14, rdi
    r14 = t33;

    // 0x142908b79: xor r14, r13
    r14 = t34;

    // 0x142908b86: xor rcx, r14
    rcx = t35;

    // 0x142908b8c: or rcx, rdx
    rcx = t36;

    // 0x142908b8f: sete r13b
    r13 = t37;

    // 0x142908b9d: mov rdi, rax
    rdi = v2992;

    // 0x142908ba0: xor rdi, rdx
    rdi = t38;

    // 0x142908ba3: imul rdi, rdx
    rdi = t39;

    // 0x142908ba7: mov rcx, rdi
    rcx = v3289;

    // 0x142908baa: shr rcx, 0x3c
    rcx = t40;

    // 0x142908bae: mov r9, rdi
    r9 = v3289;

    // 0x142908bb1: shr r9, 0x20
    r9 = t41;

    // 0x142908bb5: shr r9, cl
    r9 = t42;

    // 0x142908bb8: xor r9, rdi
    r9 = t43;

    // 0x142908bbb: imul r9, rdx
    r9 = t44;

    // 0x142908bc9: mov rdi, rax
    rdi = v2992;

    // 0x142908bcc: xor rdi, rdx
    rdi = t45;

    // 0x142908bcf: imul rdi, rdx
    rdi = t46;

    // 0x142908bd3: mov rcx, rdi
    rcx = v3340;

    // 0x142908bd6: shr rcx, 0x3c
    rcx = t47;

    // 0x142908bda: mov r14, rdi
    r14 = v3340;

    // 0x142908bdd: shr r14, 0x20
    r14 = t48;

    // 0x142908be1: shr r14, cl
    r14 = t49;

    // 0x142908be4: xor r14, rdi
    r14 = t50;

    // 0x142908be7: imul r14, rdx
    r14 = t51;

    // 0x142908bfb: xor r14, r9
    r14 = t52;

    // 0x142908bfe: mov rdx, r9
    rdx = v3325;

    // 0x142908c0e: sete r8b
    r8 = t53;

    // 0x142908c20: mov r14, rax
    r14 = v2992;

    // 0x142908c2a: xor r14, rdi
    r14 = t54;

    // 0x142908c2d: imul r14, rdi
    r14 = t55;

    // 0x142908c31: mov rcx, r14
    rcx = v3465;

    // 0x142908c34: shr rcx, 0x3c
    rcx = t56;

    // 0x142908c38: mov r9, r12
    r9 = v2673;

    // 0x142908c3b: mov r12, r14
    r12 = v3465;

    // 0x142908c3e: shr r12, 0x20
    r12 = t57;

    // 0x142908c42: shr r12, cl
    r12 = t58;

    // 0x142908c45: xor r12, r14
    r12 = t59;

    // 0x142908c48: imul r12, rdi
    r12 = t60;

    // 0x142908c4c: xor r12, rdx
    r12 = t61;

    // 0x142908c4f: mov r10, rdx
    r10 = v3425;

    // 0x142908c63: sete dil
    rdi = t62;

    // 0x142908c75: xor rax, rdx
    rax = t63;

    // 0x142908c78: imul rax, rdx
    rax = t64;

    // 0x142908c7c: mov rcx, rax
    rcx = v3552;

    // 0x142908c7f: shr rcx, 0x3c
    rcx = t65;

    // 0x142908c83: mov r12, rax
    r12 = v3552;

    // 0x142908c86: shr r12, 0x20
    r12 = t66;

    // 0x142908c8a: shr r12, cl
    r12 = t67;

    // 0x142908c8d: xor r12, rax
    r12 = t68;

    // 0x142908c90: imul r12, rdx
    r12 = t69;

    // 0x142908c94: xor r12, r10
    r12 = t70;

    // 0x142908ca9: sete r14b
    r14 = t71;

    // 0x142908cb1: and dil, r8b
    rdi = t72;

    // 0x142908cb4: and dil, r14b
    rdi = t73;

    // 0x142908cb7: movzx eax, dil
    rax = t74;

    // 0x142908cc9: mov r14, rax
    r14 = v3637;

    // 0x142908ccc: or r14, rdx
    r14 = v3655;

    // 0x142908cdc: or rcx, qword ptr [rbp - 0x18]
    rcx = v2977;

    // 0x142908ce0: or rcx, r13
    rcx = v3697;

    // 0x142908ce3: or rcx, r14
    rcx = v3704;

    // 0x142908cf0: imul rdx, rcx
    rdx = v3718;

    // 0x142908d08: imul rcx, qword ptr [r9 + 0xf8]
    rcx = v2053;

    // 0x142908d17: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x142908d21: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x142908d3f: mov rax, qword ptr [r9 + 0x30]
    rax = v2050;

    // 0x142908d47: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x142908d55: mov rsi, qword ptr [r9 + 0xa8]
    rsi = v2315;

    // 0x142908d5c: mov rdx, qword ptr [r9 + 0xe8]
    rdx = v2051;

    // 0x142908d6a: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2406;

    // 0x142908d75: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x142908d9c: mov rdx, qword ptr [r9 + 0x170]
    rdx = v2049;

    // 0x142908de8: mov r10, qword ptr [rbp - 0x28]
    r10 = v2852;

    // 0x142908dec: mov rdi, r10
    rdi = v3968;

    // 0x142908dff: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2835;

    // 0x142908e07: mov r9, qword ptr [rbp - 0x98]
    r9 = v2794;

    // 0x142908e11: add rdx, r8
    rdx = v3998;

    // 0x142908e2f: mov rdi, r9
    rdi = v3996;

    // 0x142908e32: mov r14, r9
    r14 = v3996;

    // 0x142908e4f: mov r11, qword ptr [rbp - 0x10]
    r11 = v2926;

    // 0x142908e8f: sub rax, rdi
    rax = v4124;

    // 0x142908ea2: add r9, rdi
    r9 = v4150;

    // 0x142908ea9: add r9, r8
    r9 = v4158;

    // 0x142908ed6: mov rdx, r14
    rdx = v4029;

    // 0x142908eed: add rdi, r8
    rdi = v4226;

    // 0x142908f0d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2977;

    // 0x142908f11: or rsi, r11
    rsi = v4273;

    // 0x142908f14: imul rax, rsi
    rax = v4265;

    // 0x142908f22: mov r8, r12
    r8 = v4016;

    // 0x142908f25: xor r8, rsi
    r8 = v4286;

    // 0x142908f2c: mov rcx, r8
    rcx = v4297;

    // 0x142908f33: mov r11, r8
    r11 = v4297;

    // 0x142908f4a: mov r10, r11
    r10 = v4349;

    // 0x142908f57: mov rax, r12
    rax = v4016;

    // 0x142908f5a: mov r8, r12
    r8 = v4016;

    // 0x142908f5d: xor r8, rsi
    r8 = v4355;

    // 0x142908f64: mov rcx, r8
    rcx = v4368;

    // 0x142908f6b: mov rdx, r8
    rdx = v4368;

    // 0x142908f7f: xor r12, r11
    r12 = v4397;

    // 0x142908f86: mov rcx, r12
    rcx = v4406;

    // 0x142908f8d: mov r13, r12
    r13 = v4406;

    // 0x142908fbf: mov r13, rax
    r13 = v4357;

    // 0x142908fc9: mov r8, rax
    r8 = v4357;

    // 0x142908fcc: xor r8, rsi
    r8 = v4473;

    // 0x142908fd3: mov rcx, r8
    rcx = v4497;

    // 0x142908fda: mov r11, r8
    r11 = v4497;

    // 0x142909005: imul r11, qword ptr [rbp - 0x38]
    r11 = t75;

    // 0x14290900a: mov rax, r10
    rax = v4353;

    // 0x142909037: mov rax, r13
    rax = v4475;

    // 0x14290903a: xor rax, r12
    rax = v4605;

    // 0x142909041: mov rcx, rax
    rcx = v4616;

    // 0x142909048: mov r13, rax
    r13 = v4616;

    // 0x14290906e: mov r13, rcx
    r13 = v4680;

    // 0x14290907b: mov r8, qword ptr [rbp - 0x70]
    r8 = v3853;

    // 0x14290907f: mov r12, r8
    r12 = v4686;

    // 0x142909082: xor r12, rdx
    r12 = v4684;

    // 0x142909089: mov rcx, r12
    rcx = v4697;

    // 0x142909090: mov rax, r12
    rax = v4697;

    // 0x1429090c3: mov rsi, r8
    rsi = v4686;

    // 0x1429090c6: xor rsi, rdx
    rsi = v4768;

    // 0x1429090cd: mov rcx, rsi
    rcx = v4779;

    // 0x1429090d4: mov rdi, rsi
    rdi = v4779;

    // 0x1429090f2: mov rsi, r8
    rsi = v4686;

    // 0x1429090f5: xor rsi, rdx
    rsi = v4826;

    // 0x1429090fc: mov rcx, rsi
    rcx = v4837;

    // 0x142909103: mov r9, rsi
    r9 = v4837;

    // 0x142909149: mov rax, rsi
    rax = v4926;

    // 0x14290914c: sub rax, r10
    rax = v4928;

    // 0x142909163: mov r12, r8
    r12 = v4686;

    // 0x142909166: xor r12, r9
    r12 = v4951;

    // 0x14290916d: mov rcx, r12
    rcx = v4962;

    // 0x142909174: mov r13, r12
    r13 = v4962;

    // 0x142909193: mov r9, rbx
    r9 = v3990;

    // 0x1429091b7: mov r12, rdx
    r12 = v5043;

    // 0x1429091c4: xor r8, rdx
    r8 = v5052;

    // 0x1429091cb: mov rcx, r8
    rcx = v5061;

    // 0x1429091d2: mov r14, r8
    r14 = v5061;

    // 0x1429091e6: add rax, r10
    rax = v4902;

    // 0x1429091e9: sub r14, rax
    r14 = v5101;

    // 0x142909201: add rdx, rax
    rdx = v5108;

    // 0x14290920e: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2992;

    // 0x142909215: mov rdi, r14
    rdi = v5159;

    // 0x142909218: xor rdi, rax
    rdi = t76;

    // 0x14290921b: imul rdi, rax
    rdi = t77;

    // 0x14290921f: mov rcx, rdi
    rcx = v5170;

    // 0x142909222: shr rcx, 0x3c
    rcx = t78;

    // 0x142909226: mov r9, rdi
    r9 = v5170;

    // 0x142909229: shr r9, 0x20
    r9 = t79;

    // 0x14290922d: shr r9, cl
    r9 = t80;

    // 0x142909230: xor r9, rdi
    r9 = t81;

    // 0x142909233: imul r9, rax
    r9 = t82;

    // 0x142909237: xor r9, qword ptr [rbp - 0x20]
    r9 = t83;

    // 0x142909242: mov r8, qword ptr [rbp - 0x58]
    r8 = v2945;

    // 0x14290924c: sub rsi, rdx
    rsi = v4926;

    // 0x142909256: mov rbx, rax
    rbx = v5247;

    // 0x142909259: mov rcx, r9
    rcx = v5210;

    // 0x14290925c: sub rcx, rdx
    rcx = v5255;

    // 0x14290925f: sub rcx, rsi
    rcx = v5257;

    // 0x14290926c: add rax, rcx
    rax = t84;

    // 0x142909279: mov r9, r14
    r9 = v5159;

    // 0x14290927c: xor r9, rdi
    r9 = t85;

    // 0x14290927f: imul r9, rdi
    r9 = t86;

    // 0x142909283: mov rcx, r9
    rcx = v5294;

    // 0x142909286: shr rcx, 0x3c
    rcx = t87;

    // 0x14290928a: mov r13, r9
    r13 = v5294;

    // 0x14290928d: shr r13, 0x20
    r13 = t88;

    // 0x142909291: shr r13, cl
    r13 = t89;

    // 0x142909294: xor r13, r9
    r13 = t90;

    // 0x142909297: imul r13, rdi
    r13 = t91;

    // 0x14290929b: xor r13, qword ptr [rbp - 0x40]
    r13 = t92;

    // 0x1429092a3: mov r14, qword ptr [rbp - 0x50]
    r14 = v3380;

    // 0x1429092af: add rcx, rdx
    rcx = v5149;

    // 0x1429092b2: mov rdi, r13
    rdi = v5334;

    // 0x1429092b5: sub rdi, rdx
    rdi = v5368;

    // 0x1429092b8: sub rdi, rsi
    rdi = v5370;

    // 0x1429092bb: sub rdi, rax
    rdi = v5378;

    // 0x1429092c8: sub rax, rcx
    rax = v5394;

    // 0x1429092cb: mov r9, qword ptr [rbp - 0x80]
    r9 = v3655;

    // 0x1429092d3: sub rdi, rax
    rdi = v5386;

    // 0x1429092e0: add rdx, rdi
    rdx = t93;

    // 0x1429092e3: add rcx, qword ptr [rbp - 0xa0]
    rcx = v3760;

    // 0x1429092ea: add rcx, rax
    rcx = v5428;

    // 0x1429092fa: mov rsi, rax
    rsi = v5446;

    // 0x142909306: mov rax, qword ptr [rbp - 0x88]
    rax = v3946;

    // 0x142909310: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3637;

    // 0x142909318: add rsi, rdx
    rsi = v5454;

    // 0x14290931f: mov r10, qword ptr [rbp - 0x38]
    r10 = v3773;

    // 0x142909323: sub r10, rax
    r10 = v5507;

    // 0x142909326: mov rcx, r12
    rcx = v5050;

    // 0x142909329: mov r12, qword ptr [rbp - 0x28]
    r12 = v4908;

    // 0x14290932d: or rcx, r12
    rcx = v5519;

    // 0x142909334: add rax, rcx
    rax = v5528;

    // 0x142909337: mov rdx, r14
    rdx = v5352;

    // 0x14290933a: or rdx, rbx
    rdx = v5253;

    // 0x14290933d: mov r13, rbx
    r13 = v5253;

    // 0x142909344: sub r11, rax
    r11 = v4555;

    // 0x142909358: sub rdx, rax
    rdx = v5576;

    // 0x14290935b: sub rdx, r11
    rdx = v5583;

    // 0x14290936b: add rax, r11
    rax = v5570;

    // 0x14290936e: add r11, rcx
    r11 = v5528;

    // 0x142909371: mov rcx, r10
    rcx = v5509;

    // 0x142909374: sub rcx, r11
    rcx = v5625;

    // 0x14290937b: add rax, rsi
    rax = v5635;

    // 0x14290937e: sub rcx, rsi
    rcx = v5627;

    // 0x142909385: add rcx, rax
    rcx = v5639;

    // 0x14290938c: mov rax, r8
    rax = v5228;

    // 0x142909392: mov r10, rax
    r10 = v5680;

    // 0x142909395: mov rbx, rax
    rbx = v5680;

    // 0x14290939c: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3786;

    // 0x1429093bf: mov rax, r10
    rax = v5704;

    // 0x1429093c5: mov rcx, rax
    rcx = v5718;

    // 0x1429093c8: add rdx, rdi
    rdx = v5710;

    // 0x1429093cb: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3799;

    // 0x1429093da: add rsi, rdx
    rsi = v5725;

    // 0x1429093dd: mov rax, r8
    rax = v5702;

    // 0x1429093e0: add rcx, r8
    rcx = v5702;

    // 0x142909401: mov r9, rax
    r9 = v5777;

    // 0x142909404: add rdx, rdi
    rdx = v5771;

    // 0x142909407: mov rax, r11
    rax = v5733;

    // 0x14290940e: add rax, rdx
    rax = v5784;

    // 0x142909411: mov r8, rax
    r8 = v5798;

    // 0x14290942c: mov rax, r10
    rax = v5704;

    // 0x142909432: mov r11, rax
    r11 = v5818;

    // 0x142909435: add rdx, rdi
    rdx = v5810;

    // 0x14290943c: add rbx, rdx
    rbx = v5825;

    // 0x14290943f: add r9, rax
    r9 = v5818;

    // 0x142909445: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3380;

    // 0x142909451: add rcx, r9
    rcx = v5867;

    // 0x142909457: mov al, byte ptr [rbp - 2]
    rax = t94;

    // 0x14290945a: and al, byte ptr [rbp - 1]
    rax = t95;

    // 0x14290945d: and al, byte ptr [rbp - 0x48]
    rax = t96;

    // 0x142909460: movzx eax, al
    rax = t97;

    // 0x142909463: or eax, r15d
    rax = t98;

    // 0x14290946d: sub r11, r9
    r11 = v5823;

    // 0x142909470: sbb rbx, r8
    rbx = v5837;

    // 0x14290947b: add r11, rcx
    r11 = v5871;

    // 0x142909481: mov rax, qword ptr [rbp - 0x60]
    rax = v3812;

    // 0x142909485: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3825;

    // 0x14290948c: sub rax, rcx
    rax = t99;

    // 0x14290948f: or r12, r13
    r12 = v5549;

    // 0x142909492: or r12, rdi
    r12 = v5861;

    // 0x142909495: or r12, qword ptr [rbp - 0x90]
    r12 = v3670;

    // 0x14290949c: or r12, qword ptr [rbp - 0x30]
    r12 = v5050;

    // 0x1429094a8: add rax, rcx
    rax = v5975;

    // 0x1429094af: mov r14, qword ptr [rbp - 0x88]
    r14 = v3946;

    // 0x1429094b9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3866;

    // 0x1429094bd: or eax, edx
    rax = t100;

    // 0x1429094bf: lea r8d, [r14 + rdx]
    r8 = t101;

    // 0x1429094c3: mov edi, r8d
    rdi = t101;

    // 0x1429094ce: mov eax, edx
    rax = t102;

    // 0x1429094d0: and eax, esi
    rax = t103;

    // 0x1429094d2: and edi, esi
    rdi = t104;

    // 0x1429094d7: shr rdx, 0x1b
    rdx = t105;

    // 0x1429094db: mov r13d, edx
    r13 = t106;

    // 0x1429094de: and r13d, esi
    r13 = t107;

    // 0x1429094e1: mov r15, r14
    r15 = v6047;

    // 0x1429094e8: lea r9d, [r15 + rdx]
    r9 = t108;

    // 0x1429094ec: or edx, r15d
    rdx = t109;

    // 0x1429094fe: seta r10b
    r10 = t110;

    // 0x142909502: add r9d, r12d
    r9 = t108;

    // 0x142909505: mov ecx, r9d
    rcx = t108;

    // 0x142909508: and ecx, esi
    rcx = t111;

    // 0x14290950d: sub r9d, r10d
    r9 = t112;

    // 0x142909510: and esi, r9d
    rsi = t113;

    // 0x142909513: shl r9, 0x1b
    r9 = t114;

    // 0x142909517: or r8, r9
    r8 = v6217;

    // 0x14290951a: mov r9, qword ptr [rbp - 0x68]
    r9 = v3866;

    // 0x14290951e: shr r9, 0x36
    r9 = t115;

    // 0x142909529: or edi, r9d
    rdi = t116;

    // 0x14290954f: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3478;

    // 0x142909556: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5488;

    // 0x14290955e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5659;

    // 0x142909571: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6028;

    // 0x14290957a: seta al
    rax = t117;

    // 0x14290957d: add edx, r10d
    rdx = t118;

    // 0x142909580: neg edx
    rdx = t119;

    // 0x14290958a: sete cl
    rcx = t120;

    // 0x14290958d: and ecx, r10d
    rcx = t121;

    // 0x142909590: or ecx, eax
    rcx = t122;

    // 0x142909592: add ecx, edi
    rcx = t123;

    // 0x142909594: add r14d, r9d
    r14 = t124;

    // 0x142909597: add r14d, r13d
    r14 = t124;

    // 0x14290959a: sub r14d, ecx
    r14 = t125;

    // 0x1429095a7: and rax, r8
    rax = t126;

    // 0x1429095aa: shl r14, 0x36
    r14 = t127;

    // 0x1429095ae: or rax, r14
    rax = t128;

    // 0x1429095b1: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3840;

    // 0x1429095b8: sub rcx, rax
    rcx = t129;

    // 0x1429095bb: mov r8, qword ptr [rbp - 0x10]
    r8 = v6006;

    // 0x1429095c3: add rcx, rax
    rcx = v6493;

    // 0x1429095ce: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5253;

    // 0x1429095d2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3853;

    // 0x1429095e8: add rdx, rdi
    rdx = v6537;

    // 0x142909607: add rsi, rdi
    rsi = v6565;

    // 0x14290960a: mov r13, qword ptr [rbp - 0x50]
    r13 = v3380;

    // 0x142909612: add rdx, rsi
    rdx = v6579;

    // 0x142909615: sub rdi, rsi
    rdi = v6565;

    // 0x142909620: add rdi, rdx
    rdi = v6583;

    // 0x14290962b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3745;

    // 0x14290963a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3866;

    // 0x14290963e: sub rcx, rax
    rcx = t130;

    // 0x142909645: add rcx, rax
    rcx = v6493;

    // 0x142909650: mov r14, qword ptr [rbp - 0x58]
    r14 = v5680;

    // 0x142909654: mov r9, r14
    r9 = v6668;

    // 0x142909657: mov r8, qword ptr [rbp - 0x100]
    r8 = v3879;

    // 0x14290967a: mov rax, r9
    rax = v6674;

    // 0x142909680: mov rcx, rax
    rcx = v6688;

    // 0x142909683: add rdx, rdi
    rdx = v6680;

    // 0x142909686: mov rbx, r14
    rbx = v6668;

    // 0x142909689: mov r11, qword ptr [rbp - 0x108]
    r11 = v3892;

    // 0x142909698: add rsi, rdx
    rsi = v6695;

    // 0x14290969b: mov rax, r8
    rax = v6672;

    // 0x14290969e: add rcx, r8
    rcx = v6672;

    // 0x1429096bf: mov r8, rax
    r8 = v6749;

    // 0x1429096c2: add rdx, rdi
    rdx = v6743;

    // 0x1429096c9: add r11, rdx
    r11 = v6756;

    // 0x1429096e4: mov rax, r9
    rax = v6674;

    // 0x1429096ea: add rdx, rdi
    rdx = v6778;

    // 0x1429096f1: add rbx, rdx
    rbx = v6791;

    // 0x1429096f4: add r8, rax
    r8 = v6786;

    // 0x1429096f7: mov rdx, r11
    rdx = v6768;

    // 0x142909705: add rcx, r8
    rcx = v6833;

    // 0x14290970b: sub rax, r8
    rax = v6786;

    // 0x14290970e: sbb rbx, rdx
    rbx = v6803;

    // 0x142909711: mov r15, qword ptr [rbp - 0x48]
    r15 = v5915;

    // 0x14290971d: add rax, rcx
    rax = v6837;

    // 0x142909733: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3905;

    // 0x14290973a: mov rax, qword ptr [rbp - 0xd0]
    rax = v4357;

    // 0x142909741: sub rbx, rax
    rbx = v6917;

    // 0x142909749: add rbx, rax
    rbx = v6919;

    // 0x14290974c: mov r11, r14
    r11 = v6668;

    // 0x14290974f: mov rsi, r14
    rsi = v6668;

    // 0x142909752: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3918;

    // 0x142909767: mov rax, r11
    rax = v6947;

    // 0x14290976d: mov rcx, rax
    rcx = v6955;

    // 0x14290977e: add rdx, rax
    rdx = v6964;

    // 0x142909781: mov r14, qword ptr [rbp - 0x120]
    r14 = v3931;

    // 0x142909790: add r8, rdx
    r8 = v6968;

    // 0x142909793: mov rax, rdi
    rax = v6945;

    // 0x142909796: add rcx, rdi
    rcx = v6945;

    // 0x1429097b7: mov rdi, rax
    rdi = v7020;

    // 0x1429097ba: add rdx, r9
    rdx = v7014;

    // 0x1429097c1: add r14, rdx
    r14 = v7027;

    // 0x1429097dc: mov rax, r11
    rax = v6947;

    // 0x1429097e2: add rdx, r9
    rdx = v7049;

    // 0x1429097e9: add rsi, rdx
    rsi = v7062;

    // 0x1429097ec: add rdi, rax
    rdi = v7057;

    // 0x1429097ef: mov rdx, r14
    rdx = v7039;

    // 0x1429097fd: add rcx, rdi
    rcx = v7104;

    // 0x142909803: sub rax, rdi
    rax = v7057;

    // 0x142909806: sbb rsi, rdx
    rsi = v7074;

    // 0x142909811: add rax, rcx
    rax = v7108;

    // 0x14290982f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3760;

    // 0x142909836: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4561;

    // 0x14290984e: mov r8, qword ptr [rbp - 0x28]
    r8 = v4908;

    // 0x142909856: add rax, rdx
    rax = v7201;

    // 0x142909859: add rdx, rcx
    rdx = v7199;

    // 0x142909869: mov r10, qword ptr [rbp - 0x20]
    r10 = v5253;

    // 0x142909871: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5210;

    // 0x142909878: sub rsi, rdx
    rsi = t131;

    // 0x14290987b: sub rsi, rcx
    rsi = v7253;

    // 0x14290987e: mov r11, rsi
    r11 = v7261;

    // 0x14290988b: add rsi, r11
    rsi = t132;

    // 0x14290988e: mov r11, qword ptr [rbp - 0x40]
    r11 = v5334;

    // 0x142909892: sub r11, rdx
    r11 = t133;

    // 0x142909899: sub r11, rcx
    r11 = v7283;

    // 0x14290989c: sub r11, rsi
    r11 = v7295;

    // 0x1429098a9: add rdx, r11
    rdx = t134;

    // 0x1429098ac: add rcx, rax
    rcx = v7219;

    // 0x1429098af: add rcx, rsi
    rcx = v7321;

    // 0x1429098bf: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3637;

    // 0x1429098c7: add rax, rdx
    rax = v7339;

    // 0x1429098e0: mov r11, r10
    r11 = v7245;

    // 0x1429098f0: add rcx, rax
    rcx = v7382;

    // 0x142909905: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4739;

    // 0x14290991a: lea rdx, [rax + rcx]
    rdx = v7417;

    // 0x142909922: sub rax, rdx
    rax = v7413;

    // 0x14290992f: add rsi, rax
    rsi = v7433;

    // 0x142909937: sub rax, rsi
    rax = v7425;

    // 0x14290993a: add rcx, rax
    rcx = v7417;

    // 0x142909941: sub rax, rcx
    rax = v7447;

    // 0x14290994e: add rdi, rax
    rdi = v7475;

    // 0x142909955: sub rax, rdi
    rax = v7467;

    // 0x142909962: add r8, rax
    r8 = v7497;

    // 0x142909978: sub rax, r8
    rax = v7489;

    // 0x14290997b: add rax, r9
    rax = v7511;

    // 0x142909982: add r10, qword ptr [rbp - 0x98]
    r10 = v2794;

    // 0x142909989: add r10, rdx
    r10 = v7537;

    // 0x14290998c: add r10, rsi
    r10 = v7545;

    // 0x14290998f: add r10, rcx
    r10 = v7553;

    // 0x142909992: add r10, rdi
    r10 = v7561;

    // 0x142909995: add r10, r8
    r10 = v7569;

    // 0x142909998: add r10, rax
    r10 = v7577;

    // 0x1429099b3: pop rbp
    rbp = v2057;

    // 0x140484e12: mov rsp, r12
    rsp = v6327;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6342;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6377;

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
    r9 = v6516;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6603;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6622;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v6649;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6933;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7643;

    // 0x14014ff7b: mov rax, rcx
    rax = v7637;

    // 0x14014ff88: mov r10, rsi
    r10 = v7771;

    // 0x14014ff8b: imul r10, r8
    r10 = t135;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7779;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t136;

    // 0x14014ff96: mov rcx, r10
    rcx = v7779;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t137;

    // 0x14014ff9d: shr rbx, cl
    rbx = t138;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7693;

    // 0x14014ffa3: xor rbx, r10
    rbx = t139;

    // 0x14014ffa6: imul rbx, r8
    rbx = t140;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t141;

    // 0x14014ffb1: or rax, r9
    rax = v7667;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t142;

    // 0x14014ffc9: neg rcx
    rcx = t143;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t144;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t145;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t146;

    // 0x14014fff8: imul rdx, rbx
    rdx = t147;

    // 0x140150003: sub r9, rdx
    r9 = t148;

    // 0x140150006: mov rdx, rax
    rdx = v7835;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t149;
    *(uint8_t*)0x7fff001fee4e = t150;
    *(uint8_t*)0x7fff001fee4d = t151;
    *(uint8_t*)0x7fff001fee4c = t152;
    *(uint8_t*)0x7fff001fee4b = t153;
    *(uint8_t*)0x7fff001fee4a = t154;
    *(uint8_t*)0x7fff001fee49 = t155;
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
    *(uint8_t*)0x7fff001fee77 = t156;
    *(uint8_t*)0x7fff001fee76 = t157;
    *(uint8_t*)0x7fff001fee75 = t158;
    *(uint8_t*)0x7fff001fee74 = t159;
    *(uint8_t*)0x7fff001fee73 = t160;
    *(uint8_t*)0x7fff001fee72 = t161;
    *(uint8_t*)0x7fff001fee71 = t162;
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
    *(uint8_t*)0x7fff001fee97 = t163;
    *(uint8_t*)0x7fff001fee96 = t164;
    *(uint8_t*)0x7fff001fee95 = t165;
    *(uint8_t*)0x7fff001fee94 = t166;
    *(uint8_t*)0x7fff001fee93 = t167;
    *(uint8_t*)0x7fff001fee92 = t168;
    *(uint8_t*)0x7fff001fee91 = t169;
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
    *(uint8_t*)0x7fff001feecf = t170;
    *(uint8_t*)0x7fff001feece = t171;
    *(uint8_t*)0x7fff001feecd = t172;
    *(uint8_t*)0x7fff001feecc = t173;
    *(uint8_t*)0x7fff001feecb = t174;
    *(uint8_t*)0x7fff001feeca = t175;
    *(uint8_t*)0x7fff001feec9 = t176;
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
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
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
    *(uint8_t*)0x7fff001fef2f = t184;
    *(uint8_t*)0x7fff001fef2e = t185;
    *(uint8_t*)0x7fff001fef2d = t186;
    *(uint8_t*)0x7fff001fef2c = t187;
    *(uint8_t*)0x7fff001fef2b = t188;
    *(uint8_t*)0x7fff001fef2a = t189;
    *(uint8_t*)0x7fff001fef29 = t190;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t191;
    *(uint8_t*)0x7fff001fef3e = t192;
    *(uint8_t*)0x7fff001fef3d = t193;
    *(uint8_t*)0x7fff001fef3c = t194;
    *(uint8_t*)0x7fff001fef3b = t195;
    *(uint8_t*)0x7fff001fef3a = t196;
    *(uint8_t*)0x7fff001fef39 = t197;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t198;
    *(uint8_t*)0x7fff001fef46 = t199;
    *(uint8_t*)0x7fff001fef45 = t200;
    *(uint8_t*)0x7fff001fef44 = t201;
    *(uint8_t*)0x7fff001fef43 = t202;
    *(uint8_t*)0x7fff001fef42 = t203;
    *(uint8_t*)0x7fff001fef41 = t204;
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
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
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
    *(uint8_t*)0x7fff001fef97 = t212;
    *(uint8_t*)0x7fff001fef96 = t213;
    *(uint8_t*)0x7fff001fef95 = t214;
    *(uint8_t*)0x7fff001fef94 = t215;
    *(uint8_t*)0x7fff001fef93 = t216;
    *(uint8_t*)0x7fff001fef92 = t217;
    *(uint8_t*)0x7fff001fef91 = t218;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t219;
    *(uint8_t*)0x7fff001fef9e = t220;
    *(uint8_t*)0x7fff001fef9d = t221;
    *(uint8_t*)0x7fff001fef9c = t222;
    *(uint8_t*)0x7fff001fef9b = t223;
    *(uint8_t*)0x7fff001fef9a = t224;
    *(uint8_t*)0x7fff001fef99 = t225;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t226;
    *(uint8_t*)0x7fff001fefb6 = t227;
    *(uint8_t*)0x7fff001fefb5 = t228;
    *(uint8_t*)0x7fff001fefb4 = t229;
    *(uint8_t*)0x7fff001fefb3 = t230;
    *(uint8_t*)0x7fff001fefb2 = t231;
    *(uint8_t*)0x7fff001fefb1 = t232;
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

    // 0x14042ff63: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426ea47e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426ea48f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429089e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t205;
    *(uint8_t*)0x7fff001fee36 = t206;
    *(uint8_t*)0x7fff001fee35 = t207;
    *(uint8_t*)0x7fff001fee34 = t208;
    *(uint8_t*)0x7fff001fee33 = t209;
    *(uint8_t*)0x7fff001fee32 = t210;
    *(uint8_t*)0x7fff001fee31 = t211;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142908a01: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x142908a29: cmp r15, rax
    *(bytes<0>*)<sym> = 0xffbd6547f77a11e2;

    // 0x142908a32: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2835;

    // 0x142908a40: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2852;

    // 0x142908a6a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8a0faf7a466e30ca;

    // 0x142908a7c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa1665e84b855b99a;

    // 0x142908a85: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2945;

    // 0x142908a95: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa1665e84b855b999;

    // 0x142908a9b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2977;

    // 0x142908b39: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t233;
    *(uint8_t*)0x7fff001fee16 = t234;
    *(uint8_t*)0x7fff001fee15 = t235;
    *(uint8_t*)0x7fff001fee14 = t236;
    *(uint8_t*)0x7fff001fee13 = t237;
    *(uint8_t*)0x7fff001fee12 = t238;
    *(uint8_t*)0x7fff001fee11 = t239;
    *(uint64_t*)0x7fff001fee10 = v3079;

    // 0x142908bee: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3380;

    // 0x142908bf2: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2926;

    // 0x142908c0b: cmp r14, rcx
    *(bytes<0>*)<sym> = t240;

    // 0x142908c23: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t241;
    *(uint8_t*)0x7fff001fed8e = t242;
    *(uint8_t*)0x7fff001fed8d = t243;
    *(uint8_t*)0x7fff001fed8c = t244;
    *(uint8_t*)0x7fff001fed8b = t245;
    *(uint8_t*)0x7fff001fed8a = t246;
    *(uint8_t*)0x7fff001fed89 = t247;
    *(uint64_t*)0x7fff001fed88 = v2992;

    // 0x142908c52: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t248;
    *(uint8_t*)0x7fff001fedf6 = t249;
    *(uint8_t*)0x7fff001fedf5 = t250;
    *(uint8_t*)0x7fff001fedf4 = t251;
    *(uint8_t*)0x7fff001fedf3 = t252;
    *(uint8_t*)0x7fff001fedf2 = t253;
    *(uint8_t*)0x7fff001fedf1 = t254;
    *(uint64_t*)0x7fff001fedf0 = v3425;

    // 0x142908c60: cmp r12, rcx
    *(bytes<0>*)<sym> = t255;

    // 0x142908c67: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = t256;
    *(uint8_t*)0x7fff001fee2e = t256;

    // 0x142908ca1: cmp r12, rcx
    *(bytes<0>*)<sym> = t257;

    // 0x142908cad: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t258;
    *(uint8_t*)0x7fff001fee2f = t258;

    // 0x142908cb7: movzx eax, dil
    *(bytes<0>*)<sym> = t259;
    *(bytes<0>*)<sym> = t260;

    // 0x142908cbd: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3637;

    // 0x142908cc5: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3655;

    // 0x142908ccf: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3670;

    // 0x142908d01: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v3478;

    // 0x142908d10: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t261;
    *(uint8_t*)0x7fff001fed3e = t262;
    *(uint8_t*)0x7fff001fed3d = t263;
    *(uint8_t*)0x7fff001fed3c = t264;
    *(uint8_t*)0x7fff001fed3b = t265;
    *(uint8_t*)0x7fff001fed3a = t266;
    *(uint8_t*)0x7fff001fed39 = t267;
    *(uint64_t*)0x7fff001fed38 = v3745;

    // 0x142908d1a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x9d;
    *(uint8_t*)0x7fff001fed96 = 0xae;
    *(uint8_t*)0x7fff001fed95 = 0x80;
    *(uint8_t*)0x7fff001fed94 = 0x35;
    *(uint8_t*)0x7fff001fed93 = 0x25;
    *(uint8_t*)0x7fff001fed92 = 0x2e;
    *(uint8_t*)0x7fff001fed91 = 0xb;
    *(uint64_t*)0x7fff001fed90 = v3760;

    // 0x142908d25: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t268;
    *(uint8_t*)0x7fff001fedfe = t269;
    *(uint8_t*)0x7fff001fedfd = t270;
    *(uint8_t*)0x7fff001fedfc = t271;
    *(uint8_t*)0x7fff001fedfb = t272;
    *(uint8_t*)0x7fff001fedfa = t273;
    *(uint8_t*)0x7fff001fedf9 = t274;
    *(uint64_t*)0x7fff001fedf8 = v3773;

    // 0x142908d2d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3786;

    // 0x142908d38: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3799;

    // 0x142908d43: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t275;
    *(uint8_t*)0x7fff001fedd6 = t276;
    *(uint8_t*)0x7fff001fedd5 = t277;
    *(uint8_t*)0x7fff001fedd4 = t278;
    *(uint8_t*)0x7fff001fedd3 = t279;
    *(uint8_t*)0x7fff001fedd2 = t280;
    *(uint8_t*)0x7fff001fedd1 = t281;
    *(uint64_t*)0x7fff001fedd0 = v3812;

    // 0x142908d4e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t282;
    *(uint8_t*)0x7fff001fed6e = t283;
    *(uint8_t*)0x7fff001fed6d = t284;
    *(uint8_t*)0x7fff001fed6c = t285;
    *(uint8_t*)0x7fff001fed6b = t286;
    *(uint8_t*)0x7fff001fed6a = t287;
    *(uint8_t*)0x7fff001fed69 = t288;
    *(uint64_t*)0x7fff001fed68 = v3825;

    // 0x142908d63: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t289;
    *(uint8_t*)0x7fff001fed4e = t290;
    *(uint8_t*)0x7fff001fed4d = t291;
    *(uint8_t*)0x7fff001fed4c = t292;
    *(uint8_t*)0x7fff001fed4b = t293;
    *(uint8_t*)0x7fff001fed4a = t294;
    *(uint8_t*)0x7fff001fed49 = t295;
    *(uint64_t*)0x7fff001fed48 = v3840;

    // 0x142908d71: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3853;

    // 0x142908d7c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t296;
    *(uint8_t*)0x7fff001fedce = t297;
    *(uint8_t*)0x7fff001fedcd = t298;
    *(uint8_t*)0x7fff001fedcc = t299;
    *(uint8_t*)0x7fff001fedcb = t300;
    *(uint8_t*)0x7fff001fedca = t301;
    *(uint8_t*)0x7fff001fedc9 = t302;
    *(uint64_t*)0x7fff001fedc8 = v3866;

    // 0x142908d87: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3879;

    // 0x142908d95: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3892;

    // 0x142908da3: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t303;
    *(uint8_t*)0x7fff001fed26 = t304;
    *(uint8_t*)0x7fff001fed25 = t305;
    *(uint8_t*)0x7fff001fed24 = t306;
    *(uint8_t*)0x7fff001fed23 = t307;
    *(uint8_t*)0x7fff001fed22 = t308;
    *(uint8_t*)0x7fff001fed21 = t309;
    *(uint64_t*)0x7fff001fed20 = v3905;

    // 0x142908db1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3918;

    // 0x142908dbf: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3931;

    // 0x142908dd4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3946;

    // 0x142908e57: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3853;

    // 0x142908fc2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4357;

    // 0x142909010: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x75;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xb7;
    *(uint8_t*)0x7fff001fed44 = 0x3a;
    *(uint8_t*)0x7fff001fed43 = 0xf2;
    *(uint8_t*)0x7fff001fed42 = 0xce;
    *(uint8_t*)0x7fff001fed41 = 0x12;
    *(uint64_t*)0x7fff001fed40 = v4561;

    // 0x142909068: cmp r13, rax
    *(bytes<0>*)<sym> = 0x98a5448792cc492e;

    // 0x1429090a4: mov qword ptr [rcx + r9], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4238;

    // 0x1429090ab: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4739;

    // 0x14290913b: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4908;

    // 0x142909188: mov dword ptr [rcx + r14], r11d
    *(uint8_t*)0x7fff001fed0b = t310;
    *(uint8_t*)0x7fff001fed0a = t311;
    *(uint8_t*)0x7fff001fed09 = t312;
    *(uint32_t*)0x7fff001fed08 = t313;

    // 0x1429091a6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8b31cfdc486abfc3;

    // 0x1429091fd: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5050;

    // 0x14290923b: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t314;
    *(uint8_t*)0x7fff001fed76 = t315;
    *(uint8_t*)0x7fff001fed75 = t316;
    *(uint8_t*)0x7fff001fed74 = t317;
    *(uint8_t*)0x7fff001fed73 = t318;
    *(uint8_t*)0x7fff001fed72 = t319;
    *(uint8_t*)0x7fff001fed71 = t320;
    *(uint64_t*)0x7fff001fed70 = v5210;

    // 0x14290929f: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t321;
    *(uint8_t*)0x7fff001fedf6 = t322;
    *(uint8_t*)0x7fff001fedf5 = t323;
    *(uint8_t*)0x7fff001fedf4 = t324;
    *(uint8_t*)0x7fff001fedf3 = t325;
    *(uint8_t*)0x7fff001fedf2 = t326;
    *(uint8_t*)0x7fff001fedf1 = t327;
    *(uint64_t*)0x7fff001fedf0 = v5334;

    // 0x14290931b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x45;
    *(uint8_t*)0x7fff001fee1e = 0x37;
    *(uint8_t*)0x7fff001fee1d = 0x5a;
    *(uint8_t*)0x7fff001fee1c = 0xd;
    *(uint8_t*)0x7fff001fee1b = 0x5e;
    *(uint8_t*)0x7fff001fee1a = 0x52;
    *(uint8_t*)0x7fff001fee19 = 0x9b;
    *(uint64_t*)0x7fff001fee18 = v5488;

    // 0x142909340: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5253;

    // 0x142909388: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5659;

    // 0x142909398: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5680;

    // 0x142909460: movzx eax, al
    *(bytes<0>*)<sym> = t328;
    *(bytes<0>*)<sym> = t329;

    // 0x142909463: or eax, r15d
    *(bytes<0>*)<sym> = t330;

    // 0x142909469: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5915;

    // 0x1429094a0: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6006;

    // 0x1429094ab: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t331;
    *(uint8_t*)0x7fff001fedd6 = t332;
    *(uint8_t*)0x7fff001fedd5 = t333;
    *(uint8_t*)0x7fff001fedd4 = t334;
    *(uint8_t*)0x7fff001fedd3 = t335;
    *(uint8_t*)0x7fff001fedd2 = t336;
    *(uint8_t*)0x7fff001fedd1 = t337;
    *(uint64_t*)0x7fff001fedd0 = v6028;

    // 0x1429094bd: or eax, edx
    *(bytes<0>*)<sym> = t338;

    // 0x1429094bf: lea r8d, [r14 + rdx]
    *(bytes<0>*)<sym> = t338;

    // 0x1429094ce: mov eax, edx
    *(bytes<0>*)<sym> = t338;

    // 0x1429094d0: and eax, esi
    *(bytes<0>*)<sym> = t339;

    // 0x1429094d2: and edi, esi
    *(bytes<0>*)<sym> = t340;

    // 0x1429094db: mov r13d, edx
    *(bytes<0>*)<sym> = t341;

    // 0x1429094de: and r13d, esi
    *(bytes<0>*)<sym> = t342;

    // 0x1429094e8: lea r9d, [r15 + rdx]
    *(bytes<0>*)<sym> = t341;

    // 0x1429094ec: or edx, r15d
    *(bytes<0>*)<sym> = t341;

    // 0x1429094f2: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429094fb: cmp r8d, edi
    *(bytes<0>*)<sym> = t343;

    // 0x142909508: and ecx, esi
    *(bytes<0>*)<sym> = t344;

    // 0x14290950d: sub r9d, r10d
    *(bytes<0>*)<sym> = t345;

    // 0x142909510: and esi, r9d
    *(bytes<0>*)<sym> = t346;

    // 0x142909529: or edi, r9d
    *(bytes<0>*)<sym> = t347;

    // 0x14290952e: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290953a: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290954d: cmp esi, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x14290955a: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x45;
    *(uint8_t*)0x7fff001fee46 = 0x37;
    *(uint8_t*)0x7fff001fee45 = 0x5a;
    *(uint8_t*)0x7fff001fee44 = 0xd;
    *(uint8_t*)0x7fff001fee43 = 0x5e;
    *(uint8_t*)0x7fff001fee42 = 0x52;
    *(uint8_t*)0x7fff001fee41 = 0x9b;
    *(uint64_t*)0x7fff001fee40 = v6329;

    // 0x142909562: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6342;

    // 0x142909567: mov qword ptr [r12 + 0x18], rbx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v5965;

    // 0x14290956c: mov qword ptr [r12 + 0x10], r11
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v5957;

    // 0x142909575: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t349;
    *(uint8_t*)0x7fff001fee76 = t350;
    *(uint8_t*)0x7fff001fee75 = t351;
    *(uint8_t*)0x7fff001fee74 = t352;
    *(uint8_t*)0x7fff001fee73 = t353;
    *(uint8_t*)0x7fff001fee72 = t354;
    *(uint8_t*)0x7fff001fee71 = t355;
    *(uint64_t*)0x7fff001fee70 = v6377;

    // 0x14290957d: add edx, r10d
    *(bytes<0>*)<sym> = t356;

    // 0x142909580: neg edx
    *(bytes<0>*)<sym> = t357;

    // 0x142909584: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t358;

    // 0x14290958d: and ecx, r10d
    *(bytes<0>*)<sym> = t359;

    // 0x142909590: or ecx, eax
    *(bytes<0>*)<sym> = t360;

    // 0x142909592: add ecx, edi
    *(bytes<0>*)<sym> = t361;

    // 0x142909594: add r14d, r9d
    *(bytes<0>*)<sym> = t347;

    // 0x14290959a: sub r14d, ecx
    *(bytes<0>*)<sym> = t362;

    // 0x1429095c6: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t363;
    *(uint8_t*)0x7fff001fef2e = t364;
    *(uint8_t*)0x7fff001fef2d = t365;
    *(uint8_t*)0x7fff001fef2c = t366;
    *(uint8_t*)0x7fff001fef2b = t367;
    *(uint8_t*)0x7fff001fef2a = t368;
    *(uint8_t*)0x7fff001fef29 = t369;
    *(uint64_t*)0x7fff001fef28 = v6516;

    // 0x142909623: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6603;

    // 0x142909632: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t370;
    *(uint8_t*)0x7fff001fef3e = t371;
    *(uint8_t*)0x7fff001fef3d = t372;
    *(uint8_t*)0x7fff001fef3c = t373;
    *(uint8_t*)0x7fff001fef3b = t374;
    *(uint8_t*)0x7fff001fef3a = t375;
    *(uint8_t*)0x7fff001fef39 = t376;
    *(uint64_t*)0x7fff001fef38 = v6622;

    // 0x142909648: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t377;
    *(uint8_t*)0x7fff001fef9e = t378;
    *(uint8_t*)0x7fff001fef9d = t379;
    *(uint8_t*)0x7fff001fef9c = t380;
    *(uint8_t*)0x7fff001fef9b = t381;
    *(uint8_t*)0x7fff001fef9a = t382;
    *(uint8_t*)0x7fff001fef99 = t383;
    *(uint64_t*)0x7fff001fef98 = v6649;

    // 0x142909723: mov qword ptr [r12 + 0x168], rbx
    *(uint64_t*)0x7fff001fefa8 = v6887;

    // 0x14290972b: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6879;

    // 0x142909817: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6933;

    // 0x14290981f: mov qword ptr [r12 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7156;

    // 0x142909827: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7148;

    // 0x1429098ca: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7353;

    // 0x1429098f3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7390;

    // 0x140484e15: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x140484e1a;

    // 0x140484e22: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x140484e26;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t384;
    *(uint8_t*)0x7fff001feff6 = t385;
    *(uint8_t*)0x7fff001feff5 = t386;
    *(uint8_t*)0x7fff001feff4 = t387;
    *(uint8_t*)0x7fff001feff3 = t388;
    *(uint8_t*)0x7fff001feff2 = t389;
    *(uint8_t*)0x7fff001feff1 = t390;
    *(uint64_t*)0x7fff001feff0 = v7649;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t391;
    *(uint8_t*)0x7fff001fefee = t392;
    *(uint8_t*)0x7fff001fefed = t393;
    *(uint8_t*)0x7fff001fefec = t394;
    *(uint8_t*)0x7fff001fefeb = t395;
    *(uint8_t*)0x7fff001fefea = t396;
    *(uint8_t*)0x7fff001fefe9 = t397;
    *(uint64_t*)0x7fff001fefe8 = v7657;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t398;
    *(uint8_t*)0x7fff001fefe6 = t399;
    *(uint8_t*)0x7fff001fefe5 = t400;
    *(uint8_t*)0x7fff001fefe4 = t401;
    *(uint8_t*)0x7fff001fefe3 = t402;
    *(uint8_t*)0x7fff001fefe2 = t403;
    *(uint8_t*)0x7fff001fefe1 = t404;
    *(uint64_t*)0x7fff001fefe0 = v7689;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t405;
    *(uint8_t*)0x7fff001fefde = t406;
    *(uint8_t*)0x7fff001fefdd = t407;
    *(uint8_t*)0x7fff001fefdc = t408;
    *(uint8_t*)0x7fff001fefdb = t409;
    *(uint8_t*)0x7fff001fefda = t410;
    *(uint8_t*)0x7fff001fefd9 = t411;
    *(uint64_t*)0x7fff001fefd8 = v7687;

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
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;
```
