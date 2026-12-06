# Devirtualized pseudocode — chain driver_14040b4e8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040b4e8` |
| seed | `0xc909e60ca25254c4` |
| insns_emulated | `3602` |
| expected_insns | `915` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a4a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 899 |
| raw mem_writes | 6376 |
| stmts after lifting | 2183 |
| constant-only writes before fold | 1134 |
| constant-only writes after fold  | 1134 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 557 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a4c
```

## CSE common sub-expressions

```
    t1 = (v3037 ^ v3035)
    t2 = (v3041 * v3035)
    t3 = (v3052 >> 0x3c)
    t4 = (v3072 >> 0x20)
    t5 = (v3074 >> (zext<64>(extract<7:0>(v3054)) & 0x3f))
    t6 = (v3081 ^ v3048)
    t7 = (v3097 ^ v3095)
    t8 = (v3099 * v3095)
    t9 = (v3110 >> 0x3c)
   t10 = (v3119 >> 0x20)
   t11 = (v3121 >> (zext<64>(extract<7:0>(v3112)) & 0x3f))
   t12 = (v3088 * v3035)
   t13 = (v3128 ^ v3106)
   t14 = (v3139 * v3095)
   t15 = (v3146 ^ v3135)
   t16 = (v3157 ^ v3150)
   t17 = concat(0x0, ((v3171 == 0) ? 0x1 : 0x0))
   t18 = (v3188 ^ v3186)
   t19 = (v3201 * v3186)
   t20 = (v3212 >> 0x3c)
   t21 = (v3221 >> 0x20)
   t22 = (v3223 >> (zext<64>(extract<7:0>(v3214)) & 0x3f))
   t23 = (v3230 ^ v3208)
   t24 = (v3237 * v3186)
   t25 = (v3244 ^ v3135)
   t26 = (v3266 ^ v3248)
   t27 = concat(0x0, ((v3280 == 0) ? 0x1 : 0x0))
   t28 = (v3297 ^ v3295)
   t29 = (v3299 * v3295)
   t30 = (v3310 >> 0x3c)
   t31 = (v3319 >> 0x20)
   t32 = (v3321 >> (zext<64>(extract<7:0>(v3312)) & 0x3f))
   t33 = (v3328 ^ v3306)
   t34 = (v3335 * v3295)
   t35 = (v3342 ^ v3135)
   t36 = (v3353 ^ v3346)
   t37 = concat(0x0, ((v3367 == 0) ? 0x1 : 0x0))
   t38 = (v3386 ^ v3384)
   t39 = (v3388 * v3384)
   t40 = (v3399 >> 0x3c)
   t41 = (v3408 >> 0x20)
   t42 = (v3410 >> (zext<64>(extract<7:0>(v3401)) & 0x3f))
   t43 = (v3417 ^ v3395)
   t44 = (v3433 ^ v3431)
   t45 = (v3435 * v3431)
   t46 = (v3446 >> 0x3c)
   t47 = (v3455 >> 0x20)
   t48 = (v3457 >> (zext<64>(extract<7:0>(v3448)) & 0x3f))
   t49 = (v3424 * v3384)
   t50 = (v3464 ^ v3442)
   t51 = (v3475 * v3431)
   t52 = (v3471 ^ v3482)
   t53 = (v3495 ^ v3493)
   t54 = (v3508 * v3493)
   t55 = (v3519 >> 0x3c)
   t56 = (v3528 >> 0x20)
   t57 = (v3530 >> (zext<64>(extract<7:0>(v3521)) & 0x3f))
   t58 = (v3544 ^ v3486)
   t59 = (v3537 ^ v3515)
   t60 = (v3553 * v3493)
   t61 = (v3560 ^ v3482)
   t62 = (v3584 ^ v3564)
   t63 = (v3586 | v3546)
   t64 = concat(extract<63:8>(v3602), ((v3607 == 1) ? 0x1 : 0x0))
   t65 = (v3382 ^ v3611)
   t66 = (v3613 * v3611)
   t67 = (v3624 >> 0x3c)
   t68 = (v3633 >> 0x20)
   t69 = (v3635 >> (zext<64>(extract<7:0>(v3626)) & 0x3f))
   t70 = (v3642 ^ v3620)
   t71 = (v3649 * v3611)
   t72 = concat(extract<63:8>(v3602), 0x0)
   t73 = (v3656 ^ v3571)
   t74 = concat(0x0, ((v3682 == 1) ? 0x1 : 0x0))
   t75 = (v3184 | v3293)
   t76 = (v3380 | v3710)
   t77 = (v3717 | v2820)
   t78 = (v3780 * v3762)
   t79 = (v3786 + v3782)
   t80 = (v4388 + v4369)
   t81 = (v5050 | v3166)
   t82 = (v5052 | v3362)
   t83 = concat(0x0, ((v5100 == 1) ? 0x1 : 0x0))
   t84 = (v5106 ^ v5104)
   t85 = (v5108 * v5104)
   t86 = (v5119 >> 0x3c)
   t87 = (v5128 >> 0x20)
   t88 = (v5130 >> (zext<64>(extract<7:0>(v5121)) & 0x3f))
   t89 = (v5137 ^ v5115)
   t90 = (v5151 * v5104)
   t91 = (v5158 ^ v3135)
   t92 = (v5180 - v5042)
   t93 = (v5200 ^ v5198)
   t94 = (v5202 * v5198)
   t95 = (v5213 >> 0x3c)
   t96 = (v5222 >> 0x20)
   t97 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
   t98 = (v5238 + v5190)
   t99 = (v5231 ^ v5209)
  t100 = (v5248 * v5198)
  t101 = (v5255 ^ v3482)
  t102 = (v5291 - v5042)
  t103 = (v5339 + v5331)
  t104 = -(v5426)
  t105 = (v5436 + v5426)
  t106 = (v4541 - v5440)
  t107 = (v5466 - v5440)
  t108 = (v5501 * v5464)
  t109 = (v5503 - v5440)
  t110 = (v5667 * v3762)
  t111 = (v5673 + v5669)
  t112 = (v4543 - v5683)
  t113 = (v5675 * v5727)
  t114 = (v5727 - v5717)
  t115 = (v5659 + v5748)
  t116 = (v5729 - v5717)
  t117 = (v5784 + v5776)
  t118 = zext<?>(v5854)
  t119 = zext<?>(v5862)
  t120 = zext<?>(v5867)
  t121 = zext<?>(v5887)
  t122 = zext<?>(v5895)
  t123 = (v5903 >> 0x18)
  t124 = zext<?>(v5930)
  t125 = zext<?>(v5933)
  t126 = concat(0x0, (((~(v5950) & ~(v5954)) == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, (((~(v5967) & ~(v5971)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v5975)
  t129 = zext<?>(v5986)
  t130 = zext<?>(v5994)
  t131 = zext<?>(v6003)
  t132 = zext<?>(v6012)
  t133 = (v6004 << 0x18)
  t134 = (v5896 | v6020)
  t135 = (v6034 >> 0x30)
  t136 = zext<?>(v6052)
  t137 = concat(0x0, (((~(v6069) & ~(v6073)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v6077)
  t139 = concat(0x0, ((v6098 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v6102)
  t141 = zext<?>(v6110)
  t142 = concat(0x0, (((~(v6127) & ~(v6131)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v6158)
  t144 = zext<?>(v6167)
  t145 = concat(0x0, ((v6188 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6192)
  t147 = zext<?>(v6200)
  t148 = zext<?>(v6208)
  t149 = zext<?>(v6217)
  t150 = zext<?>(v6226)
  t151 = zext<?>(v6235)
  t152 = (v6246 & v6027)
  t153 = (v6244 << 0x30)
  t154 = (v6248 | v6255)
  t155 = (v6305 - v6262)
  t156 = (v6262 + v6338)
  t157 = (v6338 + v4558)
  t158 = (v6348 - v6368)
  t159 = (v6368 + v6358)
  t160 = (v6430 + v6358)
  t161 = zext<?>(v6492)
  t162 = zext<?>(v6495)
  t163 = zext<?>(v6503)
  t164 = zext<?>(v6512)
  t165 = zext<?>(v6517)
  t166 = zext<?>(v6525)
  t167 = zext<?>(v6534)
  t168 = zext<?>(v6543)
  t169 = zext<?>(v6552)
  t170 = (v6560 >> 0x1e)
  t171 = (v6569 >> 0x1d)
  t172 = zext<?>(v6578)
  t173 = concat(0x0, ((v6595 == 1) ? 0x1 : 0x0))
  t174 = concat(0x0, (((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v6620)
  t176 = zext<?>(v6631)
  t177 = zext<?>(v6636)
  t178 = zext<?>(v6644)
  t179 = zext<?>(v6653)
  t180 = zext<?>(v6662)
  t181 = (v6654 << 0x1e)
  t182 = (v6553 | v6670)
  t183 = (v6684 >> 0x3c)
  t184 = (v6490 >> 0x3b)
  t185 = concat(extract<63:8>(v6693), (extract<7:0>(v6693) & 0x8))
  t186 = concat(extract<63:8>(v6621), ((v6712 == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, (((v6595 == 1) ? 0x1 : 0x0) & ((v6712 == 1) ? 0x1 : 0x0)))
  t188 = concat(0x4c4bf, ((v6725 == 1) ? 0x1 : 0x0))
  t189 = concat(0x4c4bf, (((v6725 == 1) ? 0x1 : 0x0) | (((v6595 == 1) ? 0x1 : 0x0) & ((v6712 == 1) ? 0x1 : 0x0))))
  t190 = zext<?>(v6740)
  t191 = concat(0x0, ((v6746 == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, ((((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0) & ((v6746 == 1) ? 0x1 : 0x0)))
  t193 = concat(0x0, (((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0))
  t194 = concat(0x0, ((((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0) | ((((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0) & ((v6746 == 1) ? 0x1 : 0x0))))
  t195 = concat(0x0, (((((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0) | ((((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0) & ((v6746 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6693) & 0x8)))
  t196 = concat(0x4c4bf, ((((v6725 == 1) ? 0x1 : 0x0) | (((v6595 == 1) ? 0x1 : 0x0) & ((v6712 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6686)))
  t197 = (v6889 & v6677)
  t198 = concat(0x4c4bf, (((((v6725 == 1) ? 0x1 : 0x0) | (((v6595 == 1) ? 0x1 : 0x0) & ((v6712 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6686)) - (((((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0) | ((((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0) & ((v6746 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6693) & 0x8))))
  t199 = concat(0x4c4bf, ((((((v6725 == 1) ? 0x1 : 0x0) | (((v6595 == 1) ? 0x1 : 0x0) & ((v6712 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6686)) - (((((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0) | ((((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0) & ((v6746 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6693) & 0x8))) + 0xc))
  t200 = zext<?>(v6915)
  t201 = (v6916 << 0x3c)
  t202 = (v6891 | v6918)
  t203 = (v6942 * v6925)
  t204 = (v7078 + v5162)
  t205 = (v7224 + v7222)
  t206 = (v7641 * v7639)
  t207 = (v7647 >> 0x20)
  t208 = (v7656 >> 0x3c)
  t209 = (v7649 >> (zext<64>(extract<7:0>(v7658)) & 0x3f))
  t210 = (v7665 ^ v7643)
  t211 = (v7674 * v7639)
  t212 = (v7681 ^ v7635)
  t213 = (v7637 << 0x30)
  t214 = (v7692 | v7531)
  t215 = (v7706 * v7685)
  t216 = -(v7708)
  t217 = (v7724 * v7685)
  t218 = (v7730 ^ v7635)
  t219 = (v7732 ^ v7726)
  t220 = (v7746 * v7685)
  t221 = (v7752 - v7748)
  t222 = extract<63:56>(v2048)
  t223 = extract<55:48>(v2048)
  t224 = extract<47:40>(v2048)
  t225 = extract<39:32>(v2048)
  t226 = extract<31:24>(v2048)
  t227 = extract<23:16>(v2048)
  t228 = extract<15:8>(v2048)
  t229 = extract<63:56>(v2050)
  t230 = extract<55:48>(v2050)
  t231 = extract<47:40>(v2050)
  t232 = extract<39:32>(v2050)
  t233 = extract<31:24>(v2050)
  t234 = extract<23:16>(v2050)
  t235 = extract<15:8>(v2050)
  t236 = extract<63:56>(v2054)
  t237 = extract<55:48>(v2054)
  t238 = extract<47:40>(v2054)
  t239 = extract<39:32>(v2054)
  t240 = extract<31:24>(v2054)
  t241 = extract<23:16>(v2054)
  t242 = extract<15:8>(v2054)
  t243 = extract<63:56>(v2058)
  t244 = extract<55:48>(v2058)
  t245 = extract<47:40>(v2058)
  t246 = extract<39:32>(v2058)
  t247 = extract<31:24>(v2058)
  t248 = extract<23:16>(v2058)
  t249 = extract<15:8>(v2058)
  t250 = extract<63:56>(v2056)
  t251 = extract<55:48>(v2056)
  t252 = extract<47:40>(v2056)
  t253 = extract<39:32>(v2056)
  t254 = extract<31:24>(v2056)
  t255 = extract<23:16>(v2056)
  t256 = extract<15:8>(v2056)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2053)
  t265 = extract<55:48>(v2053)
  t266 = extract<47:40>(v2053)
  t267 = extract<39:32>(v2053)
  t268 = extract<31:24>(v2053)
  t269 = extract<23:16>(v2053)
  t270 = extract<15:8>(v2053)
  t271 = extract<63:56>(v2055)
  t272 = extract<55:48>(v2055)
  t273 = extract<47:40>(v2055)
  t274 = extract<39:32>(v2055)
  t275 = extract<31:24>(v2055)
  t276 = extract<23:16>(v2055)
  t277 = extract<15:8>(v2055)
  t278 = extract<63:56>(v2057)
  t279 = extract<55:48>(v2057)
  t280 = extract<47:40>(v2057)
  t281 = extract<39:32>(v2057)
  t282 = extract<31:24>(v2057)
  t283 = extract<23:16>(v2057)
  t284 = extract<15:8>(v2057)
  t285 = extract<63:56>(v2403)
  t286 = extract<55:48>(v2403)
  t287 = extract<47:40>(v2403)
  t288 = extract<39:32>(v2403)
  t289 = extract<31:24>(v2403)
  t290 = extract<23:16>(v2403)
  t291 = extract<15:8>(v2403)
  t292 = extract<63:56>(v2059)
  t293 = extract<55:48>(v2059)
  t294 = extract<47:40>(v2059)
  t295 = extract<39:32>(v2059)
  t296 = extract<31:24>(v2059)
  t297 = extract<23:16>(v2059)
  t298 = extract<15:8>(v2059)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v3166)
  t307 = extract<55:48>(v3166)
  t308 = extract<47:40>(v3166)
  t309 = extract<39:32>(v3166)
  t310 = extract<31:24>(v3166)
  t311 = extract<23:16>(v3166)
  t312 = extract<15:8>(v3166)
  t313 = extract<63:56>(v3039)
  t314 = extract<55:48>(v3039)
  t315 = extract<47:40>(v3039)
  t316 = extract<39:32>(v3039)
  t317 = extract<31:24>(v3039)
  t318 = extract<23:16>(v3039)
  t319 = extract<15:8>(v3039)
  t320 = extract<63:56>(v3135)
  t321 = extract<55:48>(v3135)
  t322 = extract<47:40>(v3135)
  t323 = extract<39:32>(v3135)
  t324 = extract<31:24>(v3135)
  t325 = extract<23:16>(v3135)
  t326 = extract<15:8>(v3135)
  t327 = extract<63:56>(v3275)
  t328 = extract<55:48>(v3275)
  t329 = extract<47:40>(v3275)
  t330 = extract<39:32>(v3275)
  t331 = extract<31:24>(v3275)
  t332 = extract<23:16>(v3275)
  t333 = extract<15:8>(v3275)
  t334 = extract<63:56>(v3362)
  t335 = extract<55:48>(v3362)
  t336 = extract<47:40>(v3362)
  t337 = extract<39:32>(v3362)
  t338 = extract<31:24>(v3362)
  t339 = extract<23:16>(v3362)
  t340 = extract<15:8>(v3362)
  t341 = extract<63:56>(v3382)
  t342 = extract<55:48>(v3382)
  t343 = extract<47:40>(v3382)
  t344 = extract<39:32>(v3382)
  t345 = extract<31:24>(v3382)
  t346 = extract<23:16>(v3382)
  t347 = extract<15:8>(v3382)
  t348 = extract<63:56>(v3482)
  t349 = extract<55:48>(v3482)
  t350 = extract<47:40>(v3482)
  t351 = extract<39:32>(v3482)
  t352 = extract<31:24>(v3482)
  t353 = extract<23:16>(v3482)
  t354 = extract<15:8>(v3482)
  t355 = (v3667 - v3674)
  t356 = extract<63:56>(v3762)
  t357 = extract<55:48>(v3762)
  t358 = extract<47:40>(v3762)
  t359 = extract<39:32>(v3762)
  t360 = extract<31:24>(v3762)
  t361 = extract<23:16>(v3762)
  t362 = extract<15:8>(v3762)
  t363 = extract<63:56>(v4390)
  t364 = extract<55:48>(v4390)
  t365 = extract<47:40>(v4390)
  t366 = extract<39:32>(v4390)
  t367 = extract<31:24>(v4390)
  t368 = extract<23:16>(v4390)
  t369 = extract<15:8>(v4390)
  t370 = extract<63:56>(v4545)
  t371 = extract<55:48>(v4545)
  t372 = extract<47:40>(v4545)
  t373 = extract<39:32>(v4545)
  t374 = extract<31:24>(v4545)
  t375 = extract<23:16>(v4545)
  t376 = extract<15:8>(v4545)
  t377 = extract<63:56>(v4558)
  t378 = extract<55:48>(v4558)
  t379 = extract<47:40>(v4558)
  t380 = extract<39:32>(v4558)
  t381 = extract<31:24>(v4558)
  t382 = extract<23:16>(v4558)
  t383 = extract<15:8>(v4558)
  t384 = extract<63:56>(v4571)
  t385 = extract<55:48>(v4571)
  t386 = extract<47:40>(v4571)
  t387 = extract<39:32>(v4571)
  t388 = extract<31:24>(v4571)
  t389 = extract<23:16>(v4571)
  t390 = extract<15:8>(v4571)
  t391 = extract<63:56>(v5162)
  t392 = extract<55:48>(v5162)
  t393 = extract<47:40>(v5162)
  t394 = extract<39:32>(v5162)
  t395 = extract<31:24>(v5162)
  t396 = extract<23:16>(v5162)
  t397 = extract<15:8>(v5162)
  t398 = extract<63:56>(v5259)
  t399 = extract<55:48>(v5259)
  t400 = extract<47:40>(v5259)
  t401 = extract<39:32>(v5259)
  t402 = extract<31:24>(v5259)
  t403 = extract<23:16>(v5259)
  t404 = extract<15:8>(v5259)
  t405 = extract<63:56>(v5596)
  t406 = extract<55:48>(v5596)
  t407 = extract<47:40>(v5596)
  t408 = extract<39:32>(v5596)
  t409 = extract<31:24>(v5596)
  t410 = extract<23:16>(v5596)
  t411 = extract<15:8>(v5596)
  t412 = extract<63:56>(v5733)
  t413 = extract<55:48>(v5733)
  t414 = extract<47:40>(v5733)
  t415 = extract<39:32>(v5733)
  t416 = extract<31:24>(v5733)
  t417 = extract<23:16>(v5733)
  t418 = extract<15:8>(v5733)
  t419 = extract<31:0>(v5852)
  t420 = extract<31:0>(v5507)
  t421 = (v5862 - v5854)
  t422 = (v5862 & 0xffffff)
  t423 = (v5867 & 0xffffff)
  t424 = extract<31:0>(v5905)
  t425 = -(v5887)
  t426 = (v5895 - v5887)
  t427 = (v5930 + extract<31:0>(v5956))
  t428 = (v5975 & 0xffffff)
  t429 = (v5975 - v5933)
  t430 = (v5994 - extract<31:0>(v5973))
  t431 = (0xffffff & v6003)
  t432 = extract<31:0>(v6036)
  t433 = -(v5986)
  t434 = (extract<31:0>(v5905) + extract<31:0>(v5956))
  t435 = (v6077 & 0xffffff)
  t436 = (extract<31:0>(v6100) & extract<31:0>(v5956))
  t437 = (v6102 | extract<31:0>(v6075))
  t438 = (v6012 - v5986)
  t439 = (v5933 + extract<31:0>(v5973))
  t440 = -(v6158)
  t441 = (v6167 & 0xffffff)
  t442 = (extract<31:0>(v6190) & extract<31:0>(v5973))
  t443 = (v6192 | extract<31:0>(v6139))
  t444 = (v6200 + v6052)
  t445 = (v6217 + v6110)
  t446 = (v6226 - v6208)
  t447 = extract<63:56>(v6319)
  t448 = extract<55:48>(v6319)
  t449 = extract<47:40>(v6319)
  t450 = extract<39:32>(v6319)
  t451 = extract<31:24>(v6319)
  t452 = extract<23:16>(v6319)
  t453 = extract<15:8>(v6319)
  t454 = extract<63:56>(v6444)
  t455 = extract<55:48>(v6444)
  t456 = extract<47:40>(v6444)
  t457 = extract<39:32>(v6444)
  t458 = extract<31:24>(v6444)
  t459 = extract<23:16>(v6444)
  t460 = extract<15:8>(v6444)
  t461 = extract<31:0>(v6490)
  t462 = (v6492 & 0xdd5ff87)
  t463 = (v6495 + v6495)
  t464 = extract<31:0>((v6488 + v6490))
  t465 = (v6512 & 0x3fffffff)
  t466 = -(v6503)
  t467 = (v6525 + extract<31:0>(v6490))
  t468 = (v6534 + 0xdd5ff87)
  t469 = (v6543 & 0x3fffffff)
  t470 = (extract<31:0>(v6571) & 0x9897f62)
  t471 = (v6517 - 0xdd5ff87)
  t472 = (v6552 - v6517)
  t473 = (extract<31:0>(v6562) + extract<31:0>(v6601))
  t474 = extract<31:0>((v6621 + v6629))
  t475 = (v6631 & 0x3fffffff)
  t476 = (v6631 - v6578)
  t477 = (v6644 - extract<31:0>(v6618))
  t478 = (0x3fffffff & v6653)
  t479 = (v6620 & 0x3fffffff)
  t480 = (v6636 - 0x4c4bfb1)
  t481 = (v6578 | extract<31:0>(v6618))
  t482 = (v6662 - v6636)
  t483 = extract<63:56>(v6780)
  t484 = extract<55:48>(v6780)
  t485 = extract<47:40>(v6780)
  t486 = extract<39:32>(v6780)
  t487 = extract<31:24>(v6780)
  t488 = extract<23:16>(v6780)
  t489 = extract<15:8>(v6780)
  t490 = extract<63:56>(v5842)
  t491 = extract<55:48>(v5842)
  t492 = extract<47:40>(v5842)
  t493 = extract<39:32>(v5842)
  t494 = extract<31:24>(v5842)
  t495 = extract<23:16>(v5842)
  t496 = extract<15:8>(v5842)
  t497 = extract<63:56>(v6804)
  t498 = extract<55:48>(v6804)
  t499 = extract<47:40>(v6804)
  t500 = extract<39:32>(v6804)
  t501 = extract<31:24>(v6804)
  t502 = extract<23:16>(v6804)
  t503 = extract<15:8>(v6804)
  t504 = extract<63:56>(v6817)
  t505 = extract<55:48>(v6817)
  t506 = extract<47:40>(v6817)
  t507 = extract<39:32>(v6817)
  t508 = extract<31:24>(v6817)
  t509 = extract<23:16>(v6817)
  t510 = extract<15:8>(v6817)
  t511 = extract<63:56>(v6415)
  t512 = extract<55:48>(v6415)
  t513 = extract<47:40>(v6415)
  t514 = extract<39:32>(v6415)
  t515 = extract<31:24>(v6415)
  t516 = extract<23:16>(v6415)
  t517 = extract<15:8>(v6415)
  t518 = extract<63:56>(v6434)
  t519 = extract<55:48>(v6434)
  t520 = extract<47:40>(v6434)
  t521 = extract<39:32>(v6434)
  t522 = extract<31:24>(v6434)
  t523 = extract<23:16>(v6434)
  t524 = extract<15:8>(v6434)
  t525 = ((((((v6725 == 1) ? 0x1 : 0x0) | (((v6595 == 1) ? 0x1 : 0x0) & ((v6712 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6686)) - (((((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0) | ((((~(v6612) & ~(v6616)) == 1) ? 0x1 : 0x0) & ((v6746 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6693) & 0x8))) + 0xc)
  t526 = zext<?>(v6914)
  t527 = extract<63:56>(v7513)
  t528 = extract<55:48>(v7513)
  t529 = extract<47:40>(v7513)
  t530 = extract<39:32>(v7513)
  t531 = extract<31:24>(v7513)
  t532 = extract<23:16>(v7513)
  t533 = extract<15:8>(v7513)
  t534 = extract<63:56>(v7521)
  t535 = extract<55:48>(v7521)
  t536 = extract<47:40>(v7521)
  t537 = extract<39:32>(v7521)
  t538 = extract<31:24>(v7521)
  t539 = extract<23:16>(v7521)
  t540 = extract<15:8>(v7521)
  t541 = extract<63:56>(v7553)
  t542 = extract<55:48>(v7553)
  t543 = extract<47:40>(v7553)
  t544 = extract<39:32>(v7553)
  t545 = extract<31:24>(v7553)
  t546 = extract<23:16>(v7553)
  t547 = extract<15:8>(v7553)
  t548 = extract<63:56>(v7551)
  t549 = extract<55:48>(v7551)
  t550 = extract<47:40>(v7551)
  t551 = extract<39:32>(v7551)
  t552 = extract<31:24>(v7551)
  t553 = extract<23:16>(v7551)
  t554 = extract<15:8>(v7551)
  t555 = extract<7:0>(v7699)
  t556 = (0x2 * extract<7:0>(v7699))
  t557 = (0x3 * extract<7:0>(v7699))
  t558 = (0x4 * extract<7:0>(v7699))
  t559 = (0x5 * extract<7:0>(v7699))
  t560 = (0x6 * extract<7:0>(v7699))
  t561 = (0x7 * extract<7:0>(v7699))
  t562 = (0x8 * extract<7:0>(v7699))
  t563 = (0x9 * extract<7:0>(v7699))
  t564 = (0xa * extract<7:0>(v7699))
  t565 = (0xb * extract<7:0>(v7699))
  t566 = (0xc * extract<7:0>(v7699))
  t567 = (0xd * extract<7:0>(v7699))
  t568 = (0xe * extract<7:0>(v7699))
  t569 = (0xf * extract<7:0>(v7699))
  t570 = (0x10 * extract<7:0>(v7699))
  t571 = (0x11 * extract<7:0>(v7699))
  t572 = (0x12 * extract<7:0>(v7699))
  t573 = (0x13 * extract<7:0>(v7699))
  t574 = (0x14 * extract<7:0>(v7699))
  t575 = (0x15 * extract<7:0>(v7699))
  t576 = (0x16 * extract<7:0>(v7699))
  t577 = (0x17 * extract<7:0>(v7699))
  t578 = (0x18 * extract<7:0>(v7699))
  t579 = (0x19 * extract<7:0>(v7699))
  t580 = (0x1a * extract<7:0>(v7699))
  t581 = (0x1b * extract<7:0>(v7699))
  t582 = (0x1c * extract<7:0>(v7699))
  t583 = (0x1d * extract<7:0>(v7699))
  t584 = (0x1e * extract<7:0>(v7699))
  t585 = (0x1f * extract<7:0>(v7699))
  t586 = (0x20 * extract<7:0>(v7699))
  t587 = (0x21 * extract<7:0>(v7699))
  t588 = (0x22 * extract<7:0>(v7699))
  t589 = (0x23 * extract<7:0>(v7699))
  t590 = (0x24 * extract<7:0>(v7699))
  t591 = (0x25 * extract<7:0>(v7699))
  t592 = (0x26 * extract<7:0>(v7699))
  t593 = (0x27 * extract<7:0>(v7699))
  t594 = (0x28 * extract<7:0>(v7699))
  t595 = (0x29 * extract<7:0>(v7699))
  t596 = (0x2a * extract<7:0>(v7699))
  t597 = (0x2b * extract<7:0>(v7699))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a795dc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414cb9b5: mov rbp, rsp
    rbp = v2770;

    // 0x1414cb9bf: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1414cb9fc: mov rsi, rdx
    rsi = v2850;

    // 0x1414cba19: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1414cba41: or rax, rsi
    rax = v2852;

    // 0x1414cba44: mov rsi, rax
    rsi = v2933;

    // 0x1414cba55: mov rax, r11
    rax = v2955;

    // 0x1414cba6f: add rdi, rcx
    rdi = v2987;

    // 0x1414cba86: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1414cba9c: mov rsi, rcx
    rsi = v3031;

    // 0x1414cba9f: mov rdx, rcx
    rdx = v3031;

    // 0x1414cbaa2: xor rsi, rax
    rsi = t1;

    // 0x1414cbaa5: imul rsi, rax
    rsi = t2;

    // 0x1414cbaa9: mov rcx, rsi
    rcx = v3048;

    // 0x1414cbaac: shr rcx, 0x3c
    rcx = t3;

    // 0x1414cbab4: mov rdi, rsi
    rdi = v3048;

    // 0x1414cbab7: shr rdi, 0x20
    rdi = t4;

    // 0x1414cbabb: shr rdi, cl
    rdi = t5;

    // 0x1414cbabe: xor rdi, rsi
    rdi = t6;

    // 0x1414cbacb: mov r8, rdx
    r8 = v3039;

    // 0x1414cbace: xor r8, rsi
    r8 = t7;

    // 0x1414cbad1: imul r8, rsi
    r8 = t8;

    // 0x1414cbad5: mov rcx, r8
    rcx = v3106;

    // 0x1414cbad8: shr rcx, 0x3c
    rcx = t9;

    // 0x1414cbadc: mov r15, r8
    r15 = v3106;

    // 0x1414cbadf: shr r15, 0x20
    r15 = t10;

    // 0x1414cbae3: shr r15, cl
    r15 = t11;

    // 0x1414cbae6: imul rdi, rax
    rdi = t12;

    // 0x1414cbaea: xor r15, r8
    r15 = t13;

    // 0x1414cbaed: imul r15, rsi
    r15 = t14;

    // 0x1414cbaf1: xor r15, rdi
    r15 = t15;

    // 0x1414cbb01: xor rax, r15
    rax = t16;

    // 0x1414cbb08: setne r14b
    r14 = t17;

    // 0x1414cbb16: mov rsi, rdx
    rsi = v3039;

    // 0x1414cbb20: xor rsi, rax
    rsi = t18;

    // 0x1414cbb23: imul rsi, rax
    rsi = t19;

    // 0x1414cbb27: mov rcx, rsi
    rcx = v3208;

    // 0x1414cbb2a: shr rcx, 0x3c
    rcx = t20;

    // 0x1414cbb2e: mov r8, rsi
    r8 = v3208;

    // 0x1414cbb31: shr r8, 0x20
    r8 = t21;

    // 0x1414cbb35: shr r8, cl
    r8 = t22;

    // 0x1414cbb38: xor r8, rsi
    r8 = t23;

    // 0x1414cbb3b: imul r8, rax
    r8 = t24;

    // 0x1414cbb3f: xor r8, rdi
    r8 = t25;

    // 0x1414cbb53: xor rax, r8
    rax = t26;

    // 0x1414cbb5a: setne r15b
    r15 = t27;

    // 0x1414cbb68: mov rsi, rdx
    rsi = v3039;

    // 0x1414cbb6b: xor rsi, rax
    rsi = t28;

    // 0x1414cbb6e: imul rsi, rax
    rsi = t29;

    // 0x1414cbb72: mov rcx, rsi
    rcx = v3306;

    // 0x1414cbb75: shr rcx, 0x3c
    rcx = t30;

    // 0x1414cbb79: mov r8, rsi
    r8 = v3306;

    // 0x1414cbb7c: shr r8, 0x20
    r8 = t31;

    // 0x1414cbb80: shr r8, cl
    r8 = t32;

    // 0x1414cbb83: xor r8, rsi
    r8 = t33;

    // 0x1414cbb86: imul r8, rax
    r8 = t34;

    // 0x1414cbb8a: xor r8, rdi
    r8 = t35;

    // 0x1414cbb99: xor rax, r8
    rax = t36;

    // 0x1414cbba0: setne dil
    rdi = t37;

    // 0x1414cbba4: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1414cbbb6: mov r8, rdx
    r8 = v3382;

    // 0x1414cbbb9: xor r8, rsi
    r8 = t38;

    // 0x1414cbbbc: imul r8, rsi
    r8 = t39;

    // 0x1414cbbc0: mov rcx, r8
    rcx = v3395;

    // 0x1414cbbc3: shr rcx, 0x3c
    rcx = t40;

    // 0x1414cbbc7: mov rax, r8
    rax = v3395;

    // 0x1414cbbca: shr rax, 0x20
    rax = t41;

    // 0x1414cbbce: shr rax, cl
    rax = t42;

    // 0x1414cbbd1: xor rax, r8
    rax = t43;

    // 0x1414cbbde: mov r8, rdx
    r8 = v3382;

    // 0x1414cbbe1: xor r8, r13
    r8 = t44;

    // 0x1414cbbe4: imul r8, r13
    r8 = t45;

    // 0x1414cbbe8: mov rcx, r8
    rcx = v3442;

    // 0x1414cbbeb: shr rcx, 0x3c
    rcx = t46;

    // 0x1414cbbef: mov rbx, r8
    rbx = v3442;

    // 0x1414cbbf2: shr rbx, 0x20
    rbx = t47;

    // 0x1414cbbf6: shr rbx, cl
    rbx = t48;

    // 0x1414cbbf9: imul rax, rsi
    rax = t49;

    // 0x1414cbbfd: xor rbx, r8
    rbx = t50;

    // 0x1414cbc00: imul rbx, r13
    rbx = t51;

    // 0x1414cbc04: xor rax, rbx
    rax = t52;

    // 0x1414cbc11: mov r8, rdx
    r8 = v3382;

    // 0x1414cbc18: xor r8, rsi
    r8 = t53;

    // 0x1414cbc1b: imul r8, rsi
    r8 = t54;

    // 0x1414cbc1f: mov rcx, r8
    rcx = v3515;

    // 0x1414cbc22: shr rcx, 0x3c
    rcx = t55;

    // 0x1414cbc26: mov r13, r8
    r13 = v3515;

    // 0x1414cbc29: shr r13, 0x20
    r13 = t56;

    // 0x1414cbc2d: shr r13, cl
    r13 = t57;

    // 0x1414cbc3a: xor rcx, rax
    rcx = t58;

    // 0x1414cbc3d: xor r13, r8
    r13 = t59;

    // 0x1414cbc40: imul r13, rsi
    r13 = t60;

    // 0x1414cbc44: xor r13, rbx
    r13 = t61;

    // 0x1414cbc47: mov r12, rbx
    r12 = v3482;

    // 0x1414cbc58: xor rsi, r13
    rsi = t62;

    // 0x1414cbc61: or rsi, rcx
    rsi = t63;

    // 0x1414cbc64: sete sil
    rsi = t64;

    // 0x1414cbc72: xor rdx, r8
    rdx = t65;

    // 0x1414cbc75: imul rdx, r8
    rdx = t66;

    // 0x1414cbc79: mov rcx, rdx
    rcx = v3620;

    // 0x1414cbc7c: shr rcx, 0x3c
    rcx = t67;

    // 0x1414cbc80: mov r13, rdx
    r13 = v3620;

    // 0x1414cbc83: shr r13, 0x20
    r13 = t68;

    // 0x1414cbc87: shr r13, cl
    r13 = t69;

    // 0x1414cbc8a: xor r13, rdx
    r13 = t70;

    // 0x1414cbc8d: imul r13, r8
    r13 = t71;

    // 0x1414cbc91: and sil, r10b
    rsi = t72;

    // 0x1414cbc94: xor r13, r12
    r13 = t73;

    // 0x1414cbca9: sete cl
    rcx = t74;

    // 0x1414cbcb2: mov rax, rcx
    rax = v3690;

    // 0x1414cbcbc: or r14, r15
    r14 = t75;

    // 0x1414cbcbf: or rdi, r14
    rdi = t76;

    // 0x1414cbcc2: or rdi, qword ptr [rbp - 0x28]
    rdi = t77;

    // 0x1414cbcd0: or rax, rdx
    rax = v3731;

    // 0x1414cbcd7: or rdi, rax
    rdi = v3724;

    // 0x1414cbceb: imul rax, rdi
    rax = t78;

    // 0x1414cbcf9: add rcx, rax
    rcx = t79;

    // 0x1414cbcfc: mov rdi, rcx
    rdi = v3788;

    // 0x1414cbd21: mov r8, qword ptr [rbp - 0x90]
    r8 = v2895;

    // 0x1414cbd2b: add rcx, rax
    rcx = v3831;

    // 0x1414cbd35: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x1414cbd39: mov rax, qword ptr [rbx + 0xa8]
    rax = v2315;

    // 0x1414cbd7e: mov r15, qword ptr [rbp - 0x18]
    r15 = v2882;

    // 0x1414cbd82: imul rdx, r15
    rdx = v3902;

    // 0x1414cbd96: mov r11, qword ptr [rbp - 8]
    r11 = v2850;

    // 0x1414cbd9e: add rsi, rdx
    rsi = v3929;

    // 0x1414cbdca: mov r13, r9
    r13 = v2792;

    // 0x1414cbdfd: mov r9, rcx
    r9 = v4057;

    // 0x1414cbe0b: mov r11, rbx
    r11 = v3858;

    // 0x1414cbe18: mov r8, rdx
    r8 = v4071;

    // 0x1414cbe1b: xor r8, rax
    r8 = v4075;

    // 0x1414cbe22: mov rcx, r8
    rcx = v4086;

    // 0x1414cbe29: mov r10, r8
    r10 = v4086;

    // 0x1414cbe33: add r9, rsi
    r9 = v4065;

    // 0x1414cbe4e: mov rsi, rdx
    rsi = v4071;

    // 0x1414cbe51: xor rsi, rax
    rsi = v4145;

    // 0x1414cbe58: mov rcx, rsi
    rcx = v4156;

    // 0x1414cbe5f: mov r8, rsi
    r8 = v4156;

    // 0x1414cbe6c: mov rbx, r8
    rbx = v4185;

    // 0x1414cbe79: mov r9, rdx
    r9 = v4071;

    // 0x1414cbe7c: xor r9, r8
    r9 = v4194;

    // 0x1414cbe83: mov rcx, r9
    rcx = v4205;

    // 0x1414cbe8a: mov rsi, r9
    rsi = v4205;

    // 0x1414cbeac: mov r8, rdx
    r8 = v4071;

    // 0x1414cbeaf: xor r8, rax
    r8 = v4256;

    // 0x1414cbeb6: mov rcx, r8
    rcx = v4267;

    // 0x1414cbebd: mov r9, r8
    r9 = v4267;

    // 0x1414cbf22: mov rsi, qword ptr [r11 + 0x158]
    rsi = v2059;

    // 0x1414cbf29: add rsi, rdi
    rsi = t80;

    // 0x1414cbf5c: xor rdx, rax
    rdx = v4453;

    // 0x1414cbf63: mov rcx, rdx
    rcx = v4462;

    // 0x1414cbf6a: mov r8, rdx
    r8 = v4462;

    // 0x1414cbf8d: mov rcx, r11
    rcx = v4073;

    // 0x1414cbf90: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x1414cbf97: mov r11, qword ptr [r11 + 8]
    r11 = v2048;

    // 0x1414cbf9b: mov r12, qword ptr [rcx + 0x30]
    r12 = v2050;

    // 0x1414cbf9f: mov rdi, qword ptr [rcx + 0x50]
    rdi = v2054;

    // 0x1414cbfaa: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x1414cbfb5: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x1414cbfca: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2995;

    // 0x1414cbfd5: mov r10, rdx
    r10 = v4590;

    // 0x1414cbfe2: mov r9, r14
    r9 = v4588;

    // 0x1414cbfe5: xor r9, r8
    r9 = v4594;

    // 0x1414cbfec: mov rcx, r9
    rcx = v4605;

    // 0x1414cbff3: mov rdx, r9
    rdx = v4605;

    // 0x1414cc000: mov rdi, r10
    rdi = v4634;

    // 0x1414cc01b: mov r10, r14
    r10 = v4588;

    // 0x1414cc01e: xor r10, r8
    r10 = v4665;

    // 0x1414cc025: mov rcx, r10
    rcx = v4676;

    // 0x1414cc02c: mov r9, r10
    r9 = v4676;

    // 0x1414cc04a: mov r10, r14
    r10 = v4588;

    // 0x1414cc04d: xor r10, r8
    r10 = v4723;

    // 0x1414cc054: mov rcx, r10
    rcx = v4734;

    // 0x1414cc05b: mov rbx, r10
    rbx = v4734;

    // 0x1414cc08d: mov r8, r15
    r8 = v3927;

    // 0x1414cc0a0: sub r10, rsi
    r10 = v4814;

    // 0x1414cc0aa: imul r10, rax
    r10 = v4816;

    // 0x1414cc0c1: mov rbx, r14
    rbx = v4588;

    // 0x1414cc0c4: xor rbx, r8
    rbx = v4857;

    // 0x1414cc0cb: mov rcx, rbx
    rcx = v4868;

    // 0x1414cc0d2: mov r15, rbx
    r15 = v4868;

    // 0x1414cc103: mov rbx, r14
    rbx = v4588;

    // 0x1414cc106: xor rbx, r8
    rbx = v4934;

    // 0x1414cc10d: mov rcx, rbx
    rcx = v4945;

    // 0x1414cc114: mov r15, rbx
    r15 = v4945;

    // 0x1414cc131: add r10, rsi
    r10 = v4837;

    // 0x1414cc148: add r9, r10
    r9 = v5012;

    // 0x1414cc14b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3275;

    // 0x1414cc14f: or rdx, qword ptr [rbp - 0x38]
    rdx = t81;

    // 0x1414cc153: mov rax, qword ptr [rbp - 8]
    rax = v2850;

    // 0x1414cc159: mov r10, r13
    r10 = v4011;

    // 0x1414cc177: or rdx, qword ptr [rbp - 0x50]
    rdx = t82;

    // 0x1414cc17b: sete r15b
    r15 = t83;

    // 0x1414cc189: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3039;

    // 0x1414cc190: xor rsi, rdx
    rsi = t84;

    // 0x1414cc193: imul rsi, rdx
    rsi = t85;

    // 0x1414cc197: mov rcx, rsi
    rcx = v5115;

    // 0x1414cc19a: shr rcx, 0x3c
    rcx = t86;

    // 0x1414cc19e: mov rdi, rsi
    rdi = v5115;

    // 0x1414cc1a1: shr rdi, 0x20
    rdi = t87;

    // 0x1414cc1a5: shr rdi, cl
    rdi = t88;

    // 0x1414cc1ab: xor rdi, rsi
    rdi = t89;

    // 0x1414cc1ae: imul rdi, rdx
    rdi = t90;

    // 0x1414cc1b2: xor rdi, qword ptr [rbp - 0x58]
    rdi = t91;

    // 0x1414cc1ba: mov rdx, rdi
    rdx = v5162;

    // 0x1414cc1bd: sub rdx, r9
    rdx = t92;

    // 0x1414cc1c0: sub rdx, rbx
    rdx = v5182;

    // 0x1414cc1cd: mov r8, qword ptr [rbp - 0x40]
    r8 = v3382;

    // 0x1414cc1d1: xor r8, rsi
    r8 = t93;

    // 0x1414cc1d4: imul r8, rsi
    r8 = t94;

    // 0x1414cc1d8: mov rcx, r8
    rcx = v5209;

    // 0x1414cc1db: shr rcx, 0x3c
    rcx = t95;

    // 0x1414cc1df: mov rdi, r8
    rdi = v5209;

    // 0x1414cc1e2: shr rdi, 0x20
    rdi = t96;

    // 0x1414cc1e6: shr rdi, cl
    rdi = t97;

    // 0x1414cc1f3: add rcx, rdx
    rcx = t98;

    // 0x1414cc1f6: xor rdi, r8
    rdi = t99;

    // 0x1414cc1f9: imul rdi, rsi
    rdi = t100;

    // 0x1414cc1fd: xor rdi, qword ptr [rbp - 0x48]
    rdi = t101;

    // 0x1414cc20d: add rdx, r9
    rdx = v5042;

    // 0x1414cc210: mov rsi, rdi
    rsi = v5259;

    // 0x1414cc213: sub rsi, r9
    rsi = t102;

    // 0x1414cc216: sub rsi, rbx
    rsi = v5293;

    // 0x1414cc219: sub rsi, rcx
    rsi = v5301;

    // 0x1414cc231: sub rsi, rcx
    rsi = v5309;

    // 0x1414cc23e: add rdi, rsi
    rdi = t103;

    // 0x1414cc245: add rdx, rcx
    rdx = v5349;

    // 0x1414cc25d: add rcx, rdi
    rcx = v5367;

    // 0x1414cc264: mov r8, r10
    r8 = v5063;

    // 0x1414cc270: mov rdx, r14
    rdx = v4588;

    // 0x1414cc276: mov rax, qword ptr [rbp - 0x10]
    rax = v4571;

    // 0x1414cc27a: sub rdx, rax
    rdx = t104;

    // 0x1414cc27d: imul rdx, qword ptr [rbp - 0x20]
    rdx = v5428;

    // 0x1414cc282: add rdx, rax
    rdx = t105;

    // 0x1414cc285: sub r11, rdx
    r11 = t106;

    // 0x1414cc288: mov rax, qword ptr [rbp - 0x18]
    rax = v4976;

    // 0x1414cc28c: mov rcx, rax
    rcx = v5456;

    // 0x1414cc293: mov r9, qword ptr [rbp - 0x70]
    r9 = v4558;

    // 0x1414cc297: mov rsi, r9
    rsi = v5464;

    // 0x1414cc29a: sub rsi, rdx
    rsi = t107;

    // 0x1414cc29d: sub rsi, rcx
    rsi = v5468;

    // 0x1414cc2a0: mov r10, r13
    r10 = v5082;

    // 0x1414cc2b5: imul rdi, r9
    rdi = t108;

    // 0x1414cc2b9: mov rbx, r9
    rbx = v5464;

    // 0x1414cc2bc: sub rdi, rdx
    rdi = t109;

    // 0x1414cc2bf: sub rdi, rcx
    rdi = v5509;

    // 0x1414cc2c2: add rcx, rsi
    rcx = v5497;

    // 0x1414cc2c5: sub rdi, rsi
    rdi = v5517;

    // 0x1414cc2c8: add rdx, rcx
    rdx = v5440;

    // 0x1414cc2cb: sub r11, rcx
    r11 = v5448;

    // 0x1414cc2ce: mov r9, r15
    r9 = v5144;

    // 0x1414cc2d9: add rdx, rdi
    rdx = v5541;

    // 0x1414cc2dc: sub r11, rdi
    r11 = v5549;

    // 0x1414cc2df: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3744;

    // 0x1414cc2e7: add r11, rdx
    r11 = v5574;

    // 0x1414cc2ee: mov rdx, r8
    rdx = v5398;

    // 0x1414cc304: or r11, qword ptr [rbp - 0x60]
    r11 = v2920;

    // 0x1414cc32c: imul rcx, qword ptr [rbp - 0xe0]
    rcx = t110;

    // 0x1414cc33e: add r13, rcx
    r13 = t111;

    // 0x1414cc341: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4545;

    // 0x1414cc348: sub r12, r8
    r12 = t112;

    // 0x1414cc34b: mov rcx, r11
    rcx = v5641;

    // 0x1414cc34e: or rcx, rax
    rcx = v5456;

    // 0x1414cc359: add r8, rcx
    r8 = v5683;

    // 0x1414cc366: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3860;

    // 0x1414cc371: imul r13, rsi
    r13 = t113;

    // 0x1414cc379: sub rsi, r8
    rsi = t114;

    // 0x1414cc37c: add r15, rsi
    r15 = t115;

    // 0x1414cc383: sub rdx, r8
    rdx = t116;

    // 0x1414cc386: sub rdx, r15
    rdx = v5768;

    // 0x1414cc393: add rsi, rdx
    rsi = t117;

    // 0x1414cc396: add rcx, r15
    rcx = v5764;

    // 0x1414cc399: sub r12, rcx
    r12 = v5685;

    // 0x1414cc39c: add r15, r8
    r15 = v5717;

    // 0x1414cc3a3: sub r12, rsi
    r12 = v5802;

    // 0x1414cc3a6: add r15, rsi
    r15 = v5810;

    // 0x1414cc3ad: add r15, r12
    r15 = v5830;

    // 0x1414cc3b3: mov rcx, rbx
    rcx = v5507;

    // 0x1414cc3b6: or eax, ecx
    rax = t118;

    // 0x1414cc3b8: lea r9d, [r14 + rbx]
    r9 = t119;

    // 0x1414cc3bc: mov esi, r9d
    rsi = t119;

    // 0x1414cc3bf: sub r9d, eax
    r9 = t120;

    // 0x1414cc3ce: and esi, r12d
    rsi = t121;

    // 0x1414cc3d1: and r9d, r12d
    r9 = t122;

    // 0x1414cc3d4: mov rax, rcx
    rax = v5852;

    // 0x1414cc3d7: shr rax, 0x18
    rax = t123;

    // 0x1414cc3db: mov rdx, r14
    rdx = v4588;

    // 0x1414cc3e8: lea r8d, [rdx + rax]
    r8 = t124;

    // 0x1414cc3ec: or edx, eax
    rdx = t125;

    // 0x1414cc3f2: seta dil
    rdi = t126;

    // 0x1414cc3fc: seta r13b
    r13 = t127;

    // 0x1414cc400: add r8d, edi
    r8 = t128;

    // 0x1414cc403: mov esi, r8d
    rsi = t128;

    // 0x1414cc406: and esi, r12d
    rsi = t129;

    // 0x1414cc409: sub r8d, edx
    r8 = t130;

    // 0x1414cc40c: sub r8d, r13d
    r8 = t131;

    // 0x1414cc40f: and r12d, r8d
    r12 = t132;

    // 0x1414cc412: shl r8, 0x18
    r8 = t133;

    // 0x1414cc416: or r9, r8
    r9 = t134;

    // 0x1414cc419: mov r8, rcx
    r8 = v5852;

    // 0x1414cc41c: shr r8, 0x30
    r8 = t135;

    // 0x1414cc427: or ebx, r8d
    rbx = t136;

    // 0x1414cc42f: seta cl
    rcx = t137;

    // 0x1414cc432: add eax, edi
    rax = t138;

    // 0x1414cc43c: sete r10b
    r10 = t139;

    // 0x1414cc440: and r10d, edi
    r10 = t140;

    // 0x1414cc443: or r10d, ecx
    r10 = t141;

    // 0x1414cc455: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3839;

    // 0x1414cc460: seta al
    rax = t142;

    // 0x1414cc463: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3967;

    // 0x1414cc46a: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4115;

    // 0x1414cc471: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3994;

    // 0x1414cc47c: add edx, r13d
    rdx = t143;

    // 0x1414cc47f: neg edx
    rdx = t144;

    // 0x1414cc489: sete cl
    rcx = t145;

    // 0x1414cc48c: and ecx, r13d
    rcx = t146;

    // 0x1414cc48f: or ecx, eax
    rcx = t147;

    // 0x1414cc491: add ecx, ebx
    rcx = t148;

    // 0x1414cc493: add r14d, r8d
    r14 = t149;

    // 0x1414cc496: add r14d, r10d
    r14 = t150;

    // 0x1414cc499: sub r14d, ecx
    r14 = t151;

    // 0x1414cc49c: mov rax, r14
    rax = v6236;

    // 0x1414cc4a9: and r14, r9
    r14 = t152;

    // 0x1414cc4ac: shl rax, 0x30
    rax = t153;

    // 0x1414cc4b0: or r14, rax
    r14 = t154;

    // 0x1414cc4b3: mov r8, qword ptr [rbp - 0x68]
    r8 = v5082;

    // 0x1414cc4b7: or r11, r8
    r11 = v6269;

    // 0x1414cc4ba: mov r10, qword ptr [rbp - 0x30]
    r10 = v5144;

    // 0x1414cc4be: or r11, r10
    r11 = v6278;

    // 0x1414cc4c1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3744;

    // 0x1414cc4c5: or r11, rdx
    r11 = v6287;

    // 0x1414cc4c8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4976;

    // 0x1414cc4cc: or r11, rdi
    r11 = v6296;

    // 0x1414cc4cf: mov rax, qword ptr [rbp - 0x40]
    rax = v3382;

    // 0x1414cc4d3: sub rax, r14
    rax = t155;

    // 0x1414cc4da: add rax, r14
    rax = v6262;

    // 0x1414cc4e1: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4369;

    // 0x1414cc4e8: add r14, r9
    r14 = t156;

    // 0x1414cc4eb: add r9, qword ptr [rbp - 0x70]
    r9 = t157;

    // 0x1414cc500: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4824;

    // 0x1414cc504: imul r14, rsi
    r14 = v6340;

    // 0x1414cc508: mov rax, r8
    rax = v6269;

    // 0x1414cc50b: or rax, r10
    rax = v6278;

    // 0x1414cc50e: or rax, rdx
    rax = v6287;

    // 0x1414cc511: or rax, rdi
    rax = v6296;

    // 0x1414cc514: sub r9, r14
    r9 = t158;

    // 0x1414cc51b: add r14, rcx
    r14 = t159;

    // 0x1414cc51e: add r14, r9
    r14 = v6407;

    // 0x1414cc521: or rax, rsi
    rax = v6366;

    // 0x1414cc524: imul rax, qword ptr [rbp - 0xf0]
    rax = v4390;

    // 0x1414cc52c: add rax, rcx
    rax = t160;

    // 0x1414cc52f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4571;

    // 0x1414cc533: sub rcx, r12
    rcx = v6442;

    // 0x1414cc53a: mov rdx, qword ptr [rbp - 8]
    rdx = v5695;

    // 0x1414cc546: add r12, rdx
    r12 = v6465;

    // 0x1414cc54e: mov r13, qword ptr [rbp - 0x98]
    r13 = v3039;

    // 0x1414cc555: mov ecx, r13d
    rcx = t161;

    // 0x1414cc558: and ecx, esi
    rcx = t162;

    // 0x1414cc55a: add ecx, ecx
    rcx = t163;

    // 0x1414cc55c: lea ebx, [rsi + r13]
    rbx = t164;

    // 0x1414cc565: and ebx, edx
    rbx = t165;

    // 0x1414cc567: neg ecx
    rcx = t166;

    // 0x1414cc569: add ecx, r13d
    rcx = t167;

    // 0x1414cc56c: add ecx, 0xdd5ff87
    rcx = t168;

    // 0x1414cc572: and ecx, edx
    rcx = t169;

    // 0x1414cc574: mov r11, r13
    r11 = v6490;

    // 0x1414cc577: shr r11, 0x1e
    r11 = t170;

    // 0x1414cc57b: mov r9, r13
    r9 = v6490;

    // 0x1414cc57e: shr r9, 0x1d
    r9 = t171;

    // 0x1414cc582: and r9d, 0x9897f62
    r9 = t172;

    // 0x1414cc58d: setb dil
    rdi = t173;

    // 0x1414cc595: seta sil
    rsi = t174;

    // 0x1414cc599: add r11d, edi
    r11 = t175;

    // 0x1414cc5a1: lea r8d, [r11 + rbx]
    r8 = t176;

    // 0x1414cc5a5: mov r10d, r8d
    r10 = t176;

    // 0x1414cc5a8: and r10d, edx
    r10 = t177;

    // 0x1414cc5ab: sub r8d, r9d
    r8 = t178;

    // 0x1414cc5ae: sub r8d, esi
    r8 = t179;

    // 0x1414cc5b1: and edx, r8d
    rdx = t180;

    // 0x1414cc5b4: shl r8, 0x1e
    r8 = t181;

    // 0x1414cc5b8: or rcx, r8
    rcx = t182;

    // 0x1414cc5bb: mov r8, r13
    r8 = v6490;

    // 0x1414cc5be: shr r8, 0x3c
    r8 = t183;

    // 0x1414cc5c2: shr r13, 0x3b
    r13 = t184;

    // 0x1414cc5c6: and r13b, 8
    r13 = t185;

    // 0x1414cc5d1: sete r11b
    r11 = t186;

    // 0x1414cc5d5: and dil, r11b
    rdi = t187;

    // 0x1414cc5db: setb bl
    rbx = t188;

    // 0x1414cc5de: or bl, dil
    rbx = t189;

    // 0x1414cc5e1: or r9d, esi
    r9 = t190;

    // 0x1414cc5e4: sete dil
    rdi = t191;

    // 0x1414cc5e8: and sil, dil
    rsi = t192;

    // 0x1414cc5ee: mov r10, qword ptr [rbp - 0x78]
    r10 = v2673;

    // 0x1414cc5f2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5379;

    // 0x1414cc5f9: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5596;

    // 0x1414cc605: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5733;

    // 0x1414cc610: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6319;

    // 0x1414cc61b: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4316;

    // 0x1414cc637: seta dl
    rdx = t193;

    // 0x1414cc63a: or dl, sil
    rdx = t194;

    // 0x1414cc63d: or dl, r13b
    rdx = t195;

    // 0x1414cc640: add bl, r8b
    rbx = t196;

    // 0x1414cc64d: and rax, rcx
    rax = t197;

    // 0x1414cc650: sub bl, dl
    rbx = t198;

    // 0x1414cc652: add bl, 0xc
    rbx = t199;

    // 0x1414cc655: movzx ecx, bl
    rcx = t200;

    // 0x1414cc658: shl rcx, 0x3c
    rcx = t201;

    // 0x1414cc65c: or rax, rcx
    rax = t202;

    // 0x1414cc65f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6444;

    // 0x1414cc663: sub rdx, qword ptr [rbp - 8]
    rdx = v6932;

    // 0x1414cc671: imul rcx, rax
    rcx = t203;

    // 0x1414cc675: sub rax, r12
    rax = v6925;

    // 0x1414cc678: mov r15, qword ptr [rbp - 0x68]
    r15 = v5082;

    // 0x1414cc680: sub rcx, r12
    rcx = v6944;

    // 0x1414cc683: add r12, rax
    r12 = v6958;

    // 0x1414cc686: sub rcx, rax
    rcx = v6962;

    // 0x1414cc689: sub rdx, rax
    rdx = v6934;

    // 0x1414cc68c: mov rax, rdx
    rax = v6986;

    // 0x1414cc68f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5144;

    // 0x1414cc697: add r12, rcx
    r12 = v6998;

    // 0x1414cc69a: sub rax, rcx
    rax = v6994;

    // 0x1414cc69d: mov r14, qword ptr [rbp - 0x28]
    r14 = v3744;

    // 0x1414cc6a5: add rax, r12
    rax = v7002;

    // 0x1414cc6b9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5398;

    // 0x1414cc6c3: mov r11, qword ptr [rbp - 0x90]
    r11 = v2895;

    // 0x1414cc6cd: mov r9, qword ptr [rbp - 0x80]
    r9 = v4528;

    // 0x1414cc6d1: mov rcx, r9
    rcx = v7064;

    // 0x1414cc6e4: add rdx, qword ptr [rbp - 0x58]
    rdx = t204;

    // 0x1414cc6fc: sub rcx, rdx
    rcx = v7107;

    // 0x1414cc70c: add rdx, rax
    rdx = v7056;

    // 0x1414cc720: add rax, rsi
    rax = v7143;

    // 0x1414cc73b: mov r8, qword ptr [rbp - 0x108]
    r8 = v4634;

    // 0x1414cc74d: sub rcx, rax
    rcx = v7190;

    // 0x1414cc758: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5259;

    // 0x1414cc75c: sub rdx, rax
    rdx = v7204;

    // 0x1414cc75f: sub rdx, rcx
    rdx = v7206;

    // 0x1414cc762: mov rsi, rdx
    rsi = v7214;

    // 0x1414cc76f: add rdx, rsi
    rdx = t205;

    // 0x1414cc77a: mov rsi, r9
    rsi = v7064;

    // 0x1414cc780: add rsi, rax
    rsi = v7240;

    // 0x1414cc783: add rsi, rcx
    rsi = v7248;

    // 0x1414cc793: add rax, rdx
    rax = v7266;

    // 0x1414cc7c3: add rcx, rdx
    rcx = v7305;

    // 0x1414cc7c6: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7307;

    // 0x1414cc7e0: sub rdx, rsi
    rdx = v7319;

    // 0x1414cc7f4: sub rdx, rdi
    rdx = v7341;

    // 0x1414cc808: sub rdx, r8
    rdx = v7363;

    // 0x1414cc81c: add rax, r11
    rax = v7054;

    // 0x1414cc822: add rax, rsi
    rax = v7415;

    // 0x1414cc825: add rax, rdi
    rax = v7423;

    // 0x1414cc828: add rax, r8
    rax = v7431;

    // 0x1414cc82b: add rax, r9
    rax = v7439;

    // 0x1414cc83f: mov r12, r10
    r12 = v6765;

    // 0x1414cc849: pop rbp
    rbp = v2057;

    // 0x140487f1a: mov rsp, r12
    rsp = v7473;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6780;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5842;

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
    r9 = v6817;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6830;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6415;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6434;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7024;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7507;

    // 0x14014ff7b: mov rax, rcx
    rax = v7501;

    // 0x14014ff88: mov r10, rsi
    r10 = v7635;

    // 0x14014ff8b: imul r10, r8
    r10 = t206;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7643;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t207;

    // 0x14014ff96: mov rcx, r10
    rcx = v7643;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t208;

    // 0x14014ff9d: shr rbx, cl
    rbx = t209;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7557;

    // 0x14014ffa3: xor rbx, r10
    rbx = t210;

    // 0x14014ffa6: imul rbx, r8
    rbx = t211;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t212;

    // 0x14014ffad: shl rax, 0x30
    rax = t213;

    // 0x14014ffb1: or rax, r9
    rax = t214;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t215;

    // 0x14014ffc9: neg rcx
    rcx = t216;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t217;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t218;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t219;

    // 0x14014fff8: imul rdx, rbx
    rdx = t220;

    // 0x140150003: sub r9, rdx
    r9 = t221;

    // 0x140150006: mov rdx, rax
    rdx = v7699;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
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
    *(uint8_t*)0x7fff001fee77 = t229;
    *(uint8_t*)0x7fff001fee76 = t230;
    *(uint8_t*)0x7fff001fee75 = t231;
    *(uint8_t*)0x7fff001fee74 = t232;
    *(uint8_t*)0x7fff001fee73 = t233;
    *(uint8_t*)0x7fff001fee72 = t234;
    *(uint8_t*)0x7fff001fee71 = t235;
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
    *(uint8_t*)0x7fff001fee97 = t236;
    *(uint8_t*)0x7fff001fee96 = t237;
    *(uint8_t*)0x7fff001fee95 = t238;
    *(uint8_t*)0x7fff001fee94 = t239;
    *(uint8_t*)0x7fff001fee93 = t240;
    *(uint8_t*)0x7fff001fee92 = t241;
    *(uint8_t*)0x7fff001fee91 = t242;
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
    *(uint8_t*)0x7fff001feecf = t243;
    *(uint8_t*)0x7fff001feece = t244;
    *(uint8_t*)0x7fff001feecd = t245;
    *(uint8_t*)0x7fff001feecc = t246;
    *(uint8_t*)0x7fff001feecb = t247;
    *(uint8_t*)0x7fff001feeca = t248;
    *(uint8_t*)0x7fff001feec9 = t249;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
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
    *(uint8_t*)0x7fff001fef2f = t257;
    *(uint8_t*)0x7fff001fef2e = t258;
    *(uint8_t*)0x7fff001fef2d = t259;
    *(uint8_t*)0x7fff001fef2c = t260;
    *(uint8_t*)0x7fff001fef2b = t261;
    *(uint8_t*)0x7fff001fef2a = t262;
    *(uint8_t*)0x7fff001fef29 = t263;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t264;
    *(uint8_t*)0x7fff001fef3e = t265;
    *(uint8_t*)0x7fff001fef3d = t266;
    *(uint8_t*)0x7fff001fef3c = t267;
    *(uint8_t*)0x7fff001fef3b = t268;
    *(uint8_t*)0x7fff001fef3a = t269;
    *(uint8_t*)0x7fff001fef39 = t270;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t271;
    *(uint8_t*)0x7fff001fef46 = t272;
    *(uint8_t*)0x7fff001fef45 = t273;
    *(uint8_t*)0x7fff001fef44 = t274;
    *(uint8_t*)0x7fff001fef43 = t275;
    *(uint8_t*)0x7fff001fef42 = t276;
    *(uint8_t*)0x7fff001fef41 = t277;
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
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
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
    *(uint8_t*)0x7fff001fef97 = t285;
    *(uint8_t*)0x7fff001fef96 = t286;
    *(uint8_t*)0x7fff001fef95 = t287;
    *(uint8_t*)0x7fff001fef94 = t288;
    *(uint8_t*)0x7fff001fef93 = t289;
    *(uint8_t*)0x7fff001fef92 = t290;
    *(uint8_t*)0x7fff001fef91 = t291;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t292;
    *(uint8_t*)0x7fff001fef9e = t293;
    *(uint8_t*)0x7fff001fef9d = t294;
    *(uint8_t*)0x7fff001fef9c = t295;
    *(uint8_t*)0x7fff001fef9b = t296;
    *(uint8_t*)0x7fff001fef9a = t297;
    *(uint8_t*)0x7fff001fef99 = t298;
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
    *(uint8_t*)0x7fff001fefb7 = t299;
    *(uint8_t*)0x7fff001fefb6 = t300;
    *(uint8_t*)0x7fff001fefb5 = t301;
    *(uint8_t*)0x7fff001fefb4 = t302;
    *(uint8_t*)0x7fff001fefb3 = t303;
    *(uint8_t*)0x7fff001fefb2 = t304;
    *(uint8_t*)0x7fff001fefb1 = t305;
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

    // 0x14040b4ff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a795ed: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a795fe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414cb9b4: push rbp
    *(uint8_t*)0x7fff001fee37 = t278;
    *(uint8_t*)0x7fff001fee36 = t279;
    *(uint8_t*)0x7fff001fee35 = t280;
    *(uint8_t*)0x7fff001fee34 = t281;
    *(uint8_t*)0x7fff001fee33 = t282;
    *(uint8_t*)0x7fff001fee32 = t283;
    *(uint8_t*)0x7fff001fee31 = t284;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414cb9e0: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf9e4331aef9b4c13;

    // 0x1414cb9e6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x1414cb9f6: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf9e4331aef9b4c14;

    // 0x1414cb9ff: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2850;

    // 0x1414cba0f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4f6b50a5d7020808;

    // 0x1414cba15: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2882;

    // 0x1414cba21: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2895;

    // 0x1414cba32: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4f6b50a5d7020807;

    // 0x1414cba3d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2920;

    // 0x1414cba47: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2933;

    // 0x1414cba72: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2995;

    // 0x1414cba83: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd2fef353ec180916;

    // 0x1414cbab0: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1414cbb04: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t306;
    *(uint8_t*)0x7fff001fedfe = t307;
    *(uint8_t*)0x7fff001fedfd = t308;
    *(uint8_t*)0x7fff001fedfc = t309;
    *(uint8_t*)0x7fff001fedfb = t310;
    *(uint8_t*)0x7fff001fedfa = t311;
    *(uint8_t*)0x7fff001fedf9 = t312;
    *(uint64_t*)0x7fff001fedf8 = v3166;

    // 0x1414cbb19: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t313;
    *(uint8_t*)0x7fff001fed9e = t314;
    *(uint8_t*)0x7fff001fed9d = t315;
    *(uint8_t*)0x7fff001fed9c = t316;
    *(uint8_t*)0x7fff001fed9b = t317;
    *(uint8_t*)0x7fff001fed9a = t318;
    *(uint8_t*)0x7fff001fed99 = t319;
    *(uint64_t*)0x7fff001fed98 = v3039;

    // 0x1414cbb42: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t320;
    *(uint8_t*)0x7fff001fedde = t321;
    *(uint8_t*)0x7fff001feddd = t322;
    *(uint8_t*)0x7fff001feddc = t323;
    *(uint8_t*)0x7fff001feddb = t324;
    *(uint8_t*)0x7fff001fedda = t325;
    *(uint8_t*)0x7fff001fedd9 = t326;
    *(uint64_t*)0x7fff001fedd8 = v3135;

    // 0x1414cbb56: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t327;
    *(uint8_t*)0x7fff001fee06 = t328;
    *(uint8_t*)0x7fff001fee05 = t329;
    *(uint8_t*)0x7fff001fee04 = t330;
    *(uint8_t*)0x7fff001fee03 = t331;
    *(uint8_t*)0x7fff001fee02 = t332;
    *(uint8_t*)0x7fff001fee01 = t333;
    *(uint64_t*)0x7fff001fee00 = v3275;

    // 0x1414cbb9c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t334;
    *(uint8_t*)0x7fff001fede6 = t335;
    *(uint8_t*)0x7fff001fede5 = t336;
    *(uint8_t*)0x7fff001fede4 = t337;
    *(uint8_t*)0x7fff001fede3 = t338;
    *(uint8_t*)0x7fff001fede2 = t339;
    *(uint8_t*)0x7fff001fede1 = t340;
    *(uint64_t*)0x7fff001fede0 = v3362;

    // 0x1414cbc14: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t341;
    *(uint8_t*)0x7fff001fedf6 = t342;
    *(uint8_t*)0x7fff001fedf5 = t343;
    *(uint8_t*)0x7fff001fedf4 = t344;
    *(uint8_t*)0x7fff001fedf3 = t345;
    *(uint8_t*)0x7fff001fedf2 = t346;
    *(uint8_t*)0x7fff001fedf1 = t347;
    *(uint64_t*)0x7fff001fedf0 = v3382;

    // 0x1414cbc4a: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t348;
    *(uint8_t*)0x7fff001fedee = t349;
    *(uint8_t*)0x7fff001feded = t350;
    *(uint8_t*)0x7fff001fedec = t351;
    *(uint8_t*)0x7fff001fedeb = t352;
    *(uint8_t*)0x7fff001fedea = t353;
    *(uint8_t*)0x7fff001fede9 = t354;
    *(uint64_t*)0x7fff001fede8 = v3482;

    // 0x1414cbca1: cmp r13, rax
    *(bytes<0>*)<sym> = t355;

    // 0x1414cbcb5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3690;

    // 0x1414cbcc9: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3731;

    // 0x1414cbcd3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3744;

    // 0x1414cbcda: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t356;
    *(uint8_t*)0x7fff001fed56 = t357;
    *(uint8_t*)0x7fff001fed55 = t358;
    *(uint8_t*)0x7fff001fed54 = t359;
    *(uint8_t*)0x7fff001fed53 = t360;
    *(uint8_t*)0x7fff001fed52 = t361;
    *(uint8_t*)0x7fff001fed51 = t362;
    *(uint64_t*)0x7fff001fed50 = v3762;

    // 0x1414cbd2e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x9e;
    *(uint8_t*)0x7fff001fed36 = 0x6e;
    *(uint8_t*)0x7fff001fed35 = 0x83;
    *(uint8_t*)0x7fff001fed34 = 0xf7;
    *(uint8_t*)0x7fff001fed33 = 0xc0;
    *(uint8_t*)0x7fff001fed32 = 0x6a;
    *(uint8_t*)0x7fff001fed31 = 0x97;
    *(uint64_t*)0x7fff001fed30 = v3839;

    // 0x1414cbd40: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v3860;

    // 0x1414cbdab: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v3967;

    // 0x1414cbdb9: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3994;

    // 0x1414cbe36: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v4115;

    // 0x1414cbee3: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4316;

    // 0x1414cbf07: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x54;
    *(uint8_t*)0x7fff001fed5e = 0xf1;
    *(uint8_t*)0x7fff001fed5d = 0xcc;
    *(uint8_t*)0x7fff001fed5c = 0x6;
    *(uint8_t*)0x7fff001fed5b = 0xaa;
    *(uint8_t*)0x7fff001fed5a = 0xfa;
    *(uint8_t*)0x7fff001fed59 = 0x1a;
    *(uint64_t*)0x7fff001fed58 = v4349;

    // 0x1414cbf1b: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x6c;
    *(uint8_t*)0x7fff001fed66 = 0xde;
    *(uint8_t*)0x7fff001fed65 = 0xac;
    *(uint8_t*)0x7fff001fed64 = 0x4d;
    *(uint8_t*)0x7fff001fed63 = 0xd6;
    *(uint8_t*)0x7fff001fed62 = 0x52;
    *(uint8_t*)0x7fff001fed61 = 0xfb;
    *(uint64_t*)0x7fff001fed60 = v4369;

    // 0x1414cbf2c: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t363;
    *(uint8_t*)0x7fff001fed46 = t364;
    *(uint8_t*)0x7fff001fed45 = t365;
    *(uint8_t*)0x7fff001fed44 = t366;
    *(uint8_t*)0x7fff001fed43 = t367;
    *(uint8_t*)0x7fff001fed42 = t368;
    *(uint8_t*)0x7fff001fed41 = t369;
    *(uint64_t*)0x7fff001fed40 = v4390;

    // 0x1414cbf36: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0xa5;
    *(uint8_t*)0x7fff001fed1e = 0xd0;
    *(uint8_t*)0x7fff001fed1d = 0x88;
    *(uint8_t*)0x7fff001fed1c = 0x8d;
    *(uint8_t*)0x7fff001fed1b = 0xf9;
    *(uint8_t*)0x7fff001fed1a = 0x26;
    *(uint8_t*)0x7fff001fed19 = 0xf5;
    *(uint64_t*)0x7fff001fed18 = v4409;

    // 0x1414cbf8a: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb3fe83daf64d14b7;

    // 0x1414cbf93: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x14;
    *(uint8_t*)0x7fff001fedb6 = 0x63;
    *(uint8_t*)0x7fff001fedb5 = 0xeb;
    *(uint8_t*)0x7fff001fedb4 = 0xfd;
    *(uint8_t*)0x7fff001fedb3 = 0xa3;
    *(uint8_t*)0x7fff001fedb2 = 0xf4;
    *(uint8_t*)0x7fff001fedb1 = 0x71;
    *(uint64_t*)0x7fff001fedb0 = v4528;

    // 0x1414cbfa3: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t370;
    *(uint8_t*)0x7fff001fed86 = t371;
    *(uint8_t*)0x7fff001fed85 = t372;
    *(uint8_t*)0x7fff001fed84 = t373;
    *(uint8_t*)0x7fff001fed83 = t374;
    *(uint8_t*)0x7fff001fed82 = t375;
    *(uint8_t*)0x7fff001fed81 = t376;
    *(uint64_t*)0x7fff001fed80 = v4545;

    // 0x1414cbfb1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t377;
    *(uint8_t*)0x7fff001fedc6 = t378;
    *(uint8_t*)0x7fff001fedc5 = t379;
    *(uint8_t*)0x7fff001fedc4 = t380;
    *(uint8_t*)0x7fff001fedc3 = t381;
    *(uint8_t*)0x7fff001fedc2 = t382;
    *(uint8_t*)0x7fff001fedc1 = t383;
    *(uint64_t*)0x7fff001fedc0 = v4558;

    // 0x1414cbfbc: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t384;
    *(uint8_t*)0x7fff001fee26 = t385;
    *(uint8_t*)0x7fff001fee25 = t386;
    *(uint8_t*)0x7fff001fee24 = t387;
    *(uint8_t*)0x7fff001fee23 = t388;
    *(uint8_t*)0x7fff001fee22 = t389;
    *(uint8_t*)0x7fff001fee21 = t390;
    *(uint64_t*)0x7fff001fee20 = v4571;

    // 0x1414cc003: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4634;

    // 0x1414cc0a6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4824;

    // 0x1414cc0f2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc462f3c9c0b66e2;

    // 0x1414cc123: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4976;

    // 0x1414cc1b6: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t391;
    *(uint8_t*)0x7fff001fedde = t392;
    *(uint8_t*)0x7fff001feddd = t393;
    *(uint8_t*)0x7fff001feddc = t394;
    *(uint8_t*)0x7fff001feddb = t395;
    *(uint8_t*)0x7fff001fedda = t396;
    *(uint8_t*)0x7fff001fedd9 = t397;
    *(uint64_t*)0x7fff001fedd8 = v5162;

    // 0x1414cc201: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t398;
    *(uint8_t*)0x7fff001fede6 = t399;
    *(uint8_t*)0x7fff001fede5 = t400;
    *(uint8_t*)0x7fff001fede4 = t401;
    *(uint8_t*)0x7fff001fede3 = t402;
    *(uint8_t*)0x7fff001fede2 = t403;
    *(uint8_t*)0x7fff001fede1 = t404;
    *(uint64_t*)0x7fff001fede0 = v5259;

    // 0x1414cc260: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xb1;
    *(uint8_t*)0x7fff001fedfe = 0xb0;
    *(uint8_t*)0x7fff001fedfd = 0xf;
    *(uint8_t*)0x7fff001fedfc = 0x8c;
    *(uint8_t*)0x7fff001fedfb = 0xfc;
    *(uint8_t*)0x7fff001fedfa = 0xc7;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v5379;

    // 0x1414cc2a3: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5082;

    // 0x1414cc2d1: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5144;

    // 0x1414cc2ea: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t405;
    *(uint8_t*)0x7fff001fedee = t406;
    *(uint8_t*)0x7fff001feded = t407;
    *(uint8_t*)0x7fff001fedec = t408;
    *(uint8_t*)0x7fff001fedeb = t409;
    *(uint8_t*)0x7fff001fedea = t410;
    *(uint8_t*)0x7fff001fede9 = t411;
    *(uint64_t*)0x7fff001fede8 = v5596;

    // 0x1414cc2f1: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xa8;
    *(uint8_t*)0x7fff001fed7e = 0x51;
    *(uint8_t*)0x7fff001fed7d = 0x2a;
    *(uint8_t*)0x7fff001fed7c = 0x39;
    *(uint8_t*)0x7fff001fed7b = 0xf6;
    *(uint8_t*)0x7fff001fed7a = 0xf1;
    *(uint8_t*)0x7fff001fed79 = 0x5e;
    *(uint64_t*)0x7fff001fed78 = v5398;

    // 0x1414cc351: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5695;

    // 0x1414cc375: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t412;
    *(uint8_t*)0x7fff001fedd6 = t413;
    *(uint8_t*)0x7fff001fedd5 = t414;
    *(uint8_t*)0x7fff001fedd4 = t415;
    *(uint8_t*)0x7fff001fedd3 = t416;
    *(uint8_t*)0x7fff001fedd2 = t417;
    *(uint8_t*)0x7fff001fedd1 = t418;
    *(uint64_t*)0x7fff001fedd0 = v5733;

    // 0x1414cc3b6: or eax, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x1414cc3b8: lea r9d, [r14 + rbx]
    *(bytes<0>*)<sym> = t420;

    // 0x1414cc3bf: sub r9d, eax
    *(bytes<0>*)<sym> = t421;

    // 0x1414cc3ce: and esi, r12d
    *(bytes<0>*)<sym> = t422;

    // 0x1414cc3d1: and r9d, r12d
    *(bytes<0>*)<sym> = t423;

    // 0x1414cc3e8: lea r8d, [rdx + rax]
    *(bytes<0>*)<sym> = t424;

    // 0x1414cc3ec: or edx, eax
    *(bytes<0>*)<sym> = t424;

    // 0x1414cc3f0: cmp ebx, esi
    *(bytes<0>*)<sym> = t425;

    // 0x1414cc3f9: cmp r9d, esi
    *(bytes<0>*)<sym> = t426;

    // 0x1414cc400: add r8d, edi
    *(bytes<0>*)<sym> = t427;

    // 0x1414cc406: and esi, r12d
    *(bytes<0>*)<sym> = t428;

    // 0x1414cc409: sub r8d, edx
    *(bytes<0>*)<sym> = t429;

    // 0x1414cc40c: sub r8d, r13d
    *(bytes<0>*)<sym> = t430;

    // 0x1414cc40f: and r12d, r8d
    *(bytes<0>*)<sym> = t431;

    // 0x1414cc427: or ebx, r8d
    *(bytes<0>*)<sym> = t432;

    // 0x1414cc42c: cmp r10d, esi
    *(bytes<0>*)<sym> = t433;

    // 0x1414cc432: add eax, edi
    *(bytes<0>*)<sym> = t434;

    // 0x1414cc437: test eax, 0xffffff
    *(bytes<0>*)<sym> = t435;

    // 0x1414cc440: and r10d, edi
    *(bytes<0>*)<sym> = t436;

    // 0x1414cc443: or r10d, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x1414cc448: cmp r12d, esi
    *(bytes<0>*)<sym> = t438;

    // 0x1414cc478: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6143;

    // 0x1414cc47c: add edx, r13d
    *(bytes<0>*)<sym> = t439;

    // 0x1414cc47f: neg edx
    *(bytes<0>*)<sym> = t440;

    // 0x1414cc483: test edx, 0xffffff
    *(bytes<0>*)<sym> = t441;

    // 0x1414cc48c: and ecx, r13d
    *(bytes<0>*)<sym> = t442;

    // 0x1414cc48f: or ecx, eax
    *(bytes<0>*)<sym> = t443;

    // 0x1414cc491: add ecx, ebx
    *(bytes<0>*)<sym> = t444;

    // 0x1414cc493: add r14d, r8d
    *(bytes<0>*)<sym> = t432;

    // 0x1414cc496: add r14d, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x1414cc499: sub r14d, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x1414cc4dd: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t447;
    *(uint8_t*)0x7fff001fedf6 = t448;
    *(uint8_t*)0x7fff001fedf5 = t449;
    *(uint8_t*)0x7fff001fedf4 = t450;
    *(uint8_t*)0x7fff001fedf3 = t451;
    *(uint8_t*)0x7fff001fedf2 = t452;
    *(uint8_t*)0x7fff001fedf1 = t453;
    *(uint64_t*)0x7fff001fedf0 = v6319;

    // 0x1414cc536: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t454;
    *(uint8_t*)0x7fff001fee26 = t455;
    *(uint8_t*)0x7fff001fee25 = t456;
    *(uint8_t*)0x7fff001fee24 = t457;
    *(uint8_t*)0x7fff001fee23 = t458;
    *(uint8_t*)0x7fff001fee22 = t459;
    *(uint8_t*)0x7fff001fee21 = t460;
    *(uint64_t*)0x7fff001fee20 = v6444;

    // 0x1414cc542: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6465;

    // 0x1414cc555: mov ecx, r13d
    *(bytes<0>*)<sym> = t461;

    // 0x1414cc558: and ecx, esi
    *(bytes<0>*)<sym> = t462;

    // 0x1414cc55a: add ecx, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x1414cc55c: lea ebx, [rsi + r13]
    *(bytes<0>*)<sym> = t464;

    // 0x1414cc565: and ebx, edx
    *(bytes<0>*)<sym> = t465;

    // 0x1414cc567: neg ecx
    *(bytes<0>*)<sym> = t466;

    // 0x1414cc569: add ecx, r13d
    *(bytes<0>*)<sym> = t467;

    // 0x1414cc56c: add ecx, 0xdd5ff87
    *(bytes<0>*)<sym> = t468;

    // 0x1414cc572: and ecx, edx
    *(bytes<0>*)<sym> = t469;

    // 0x1414cc582: and r9d, 0x9897f62
    *(bytes<0>*)<sym> = t470;

    // 0x1414cc58b: cmp ebx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x1414cc593: cmp ecx, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x1414cc599: add r11d, edi
    *(bytes<0>*)<sym> = t473;

    // 0x1414cc5a1: lea r8d, [r11 + rbx]
    *(bytes<0>*)<sym> = t474;

    // 0x1414cc5a8: and r10d, edx
    *(bytes<0>*)<sym> = t475;

    // 0x1414cc5ab: sub r8d, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x1414cc5ae: sub r8d, esi
    *(bytes<0>*)<sym> = t477;

    // 0x1414cc5b1: and edx, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x1414cc5ca: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t479;

    // 0x1414cc5d8: cmp r10d, ebx
    *(bytes<0>*)<sym> = t480;

    // 0x1414cc5e1: or r9d, esi
    *(bytes<0>*)<sym> = t481;

    // 0x1414cc5eb: cmp edx, r10d
    *(bytes<0>*)<sym> = t482;

    // 0x1414cc5f6: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = 0xb1;
    *(uint8_t*)0x7fff001fee46 = 0xb0;
    *(uint8_t*)0x7fff001fee45 = 0xf;
    *(uint8_t*)0x7fff001fee44 = 0x8c;
    *(uint8_t*)0x7fff001fee43 = 0xfc;
    *(uint8_t*)0x7fff001fee42 = 0xc7;
    *(uint8_t*)0x7fff001fee41 = 0xee;
    *(uint64_t*)0x7fff001fee40 = v6767;

    // 0x1414cc5fd: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t483;
    *(uint8_t*)0x7fff001fee4e = t484;
    *(uint8_t*)0x7fff001fee4d = t485;
    *(uint8_t*)0x7fff001fee4c = t486;
    *(uint8_t*)0x7fff001fee4b = t487;
    *(uint8_t*)0x7fff001fee4a = t488;
    *(uint8_t*)0x7fff001fee49 = t489;
    *(uint64_t*)0x7fff001fee48 = v6780;

    // 0x1414cc601: mov qword ptr [r10 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t490;
    *(uint8_t*)0x7fff001fee76 = t491;
    *(uint8_t*)0x7fff001fee75 = t492;
    *(uint8_t*)0x7fff001fee74 = t493;
    *(uint8_t*)0x7fff001fee73 = t494;
    *(uint8_t*)0x7fff001fee72 = t495;
    *(uint8_t*)0x7fff001fee71 = t496;
    *(uint64_t*)0x7fff001fee70 = v5842;

    // 0x1414cc609: mov qword ptr [r10 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t497;
    *(uint8_t*)0x7fff001feeee = t498;
    *(uint8_t*)0x7fff001feeed = t499;
    *(uint8_t*)0x7fff001feeec = t500;
    *(uint8_t*)0x7fff001feeeb = t501;
    *(uint8_t*)0x7fff001feeea = t502;
    *(uint8_t*)0x7fff001feee9 = t503;
    *(uint64_t*)0x7fff001feee8 = v6804;

    // 0x1414cc614: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t504;
    *(uint8_t*)0x7fff001fef2e = t505;
    *(uint8_t*)0x7fff001fef2d = t506;
    *(uint8_t*)0x7fff001fef2c = t507;
    *(uint8_t*)0x7fff001fef2b = t508;
    *(uint8_t*)0x7fff001fef2a = t509;
    *(uint8_t*)0x7fff001fef29 = t510;
    *(uint64_t*)0x7fff001fef28 = v6817;

    // 0x1414cc622: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6830;

    // 0x1414cc629: mov qword ptr [r10 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t511;
    *(uint8_t*)0x7fff001fef96 = t512;
    *(uint8_t*)0x7fff001fef95 = t513;
    *(uint8_t*)0x7fff001fef94 = t514;
    *(uint8_t*)0x7fff001fef93 = t515;
    *(uint8_t*)0x7fff001fef92 = t516;
    *(uint8_t*)0x7fff001fef91 = t517;
    *(uint64_t*)0x7fff001fef90 = v6415;

    // 0x1414cc630: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t518;
    *(uint8_t*)0x7fff001fef9e = t519;
    *(uint8_t*)0x7fff001fef9d = t520;
    *(uint8_t*)0x7fff001fef9c = t521;
    *(uint8_t*)0x7fff001fef9b = t522;
    *(uint8_t*)0x7fff001fef9a = t523;
    *(uint8_t*)0x7fff001fef99 = t524;
    *(uint64_t*)0x7fff001fef98 = v6434;

    // 0x1414cc655: movzx ecx, bl
    *(bytes<0>*)<sym> = t525;
    *(bytes<0>*)<sym> = t526;

    // 0x1414cc6a8: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7024;

    // 0x1414cc723: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7155;

    // 0x1414cc796: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7274;

    // 0x140487f1d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x7f;
    *(uint64_t*)0x7fff001fee38 = 0x140487f22;

    // 0x140487f2a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x7f;
    *(uint64_t*)0x7fff001feff8 = 0x140487f2e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t527;
    *(uint8_t*)0x7fff001feff6 = t528;
    *(uint8_t*)0x7fff001feff5 = t529;
    *(uint8_t*)0x7fff001feff4 = t530;
    *(uint8_t*)0x7fff001feff3 = t531;
    *(uint8_t*)0x7fff001feff2 = t532;
    *(uint8_t*)0x7fff001feff1 = t533;
    *(uint64_t*)0x7fff001feff0 = v7513;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t534;
    *(uint8_t*)0x7fff001fefee = t535;
    *(uint8_t*)0x7fff001fefed = t536;
    *(uint8_t*)0x7fff001fefec = t537;
    *(uint8_t*)0x7fff001fefeb = t538;
    *(uint8_t*)0x7fff001fefea = t539;
    *(uint8_t*)0x7fff001fefe9 = t540;
    *(uint64_t*)0x7fff001fefe8 = v7521;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t541;
    *(uint8_t*)0x7fff001fefe6 = t542;
    *(uint8_t*)0x7fff001fefe5 = t543;
    *(uint8_t*)0x7fff001fefe4 = t544;
    *(uint8_t*)0x7fff001fefe3 = t545;
    *(uint8_t*)0x7fff001fefe2 = t546;
    *(uint8_t*)0x7fff001fefe1 = t547;
    *(uint64_t*)0x7fff001fefe0 = v7553;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t548;
    *(uint8_t*)0x7fff001fefde = t549;
    *(uint8_t*)0x7fff001fefdd = t550;
    *(uint8_t*)0x7fff001fefdc = t551;
    *(uint8_t*)0x7fff001fefdb = t552;
    *(uint8_t*)0x7fff001fefda = t553;
    *(uint8_t*)0x7fff001fefd9 = t554;
    *(uint64_t*)0x7fff001fefd8 = v7551;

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
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;
```
