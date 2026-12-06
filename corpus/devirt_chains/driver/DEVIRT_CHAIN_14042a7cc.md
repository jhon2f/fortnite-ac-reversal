# Devirtualized pseudocode — chain driver_14042a7cc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042a7cc` |
| seed | `0x8e88b3ad872acef5` |
| insns_emulated | `3714` |
| expected_insns | `1071` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x722a86cd3865875f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 996 |
| raw mem_writes | 6485 |
| stmts after lifting | 2403 |
| constant-only writes before fold | 1259 |
| constant-only writes after fold  | 1259 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 667 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x722a86cd38657335
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x722a86cd38658761
```

## CSE common sub-expressions

```
    t1 = (v2929 * v2914)
    t2 = (v2953 * v2931)
    t3 = extract<127:64>((0x745974fba2ce8a0 * zext<?>(v2931)))
    t4 = zext<?>(v2978)
    t5 = zext<?>(v2989)
    t6 = zext<?>(v2992)
    t7 = zext<?>(v3000)
    t8 = zext<?>(v3005)
    t9 = zext<?>(v3024)
   t10 = zext<?>(v3033)
   t11 = (v3063 >> 0x19)
   t12 = zext<?>(v3083)
   t13 = zext<?>(v3097)
   t14 = concat(0x0, (((~(v3116) & ~(v3120)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3124)
   t16 = zext<?>(v3133)
   t17 = zext<?>(v3155)
   t18 = concat(0x0, ((v3181 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3189)
   t20 = (v3198 << 0x19)
   t21 = (v3034 | v3200)
   t22 = zext<?>(v3214)
   t23 = (v2969 >> 0x32)
   t24 = zext<?>(v3229)
   t25 = concat(0x0, (((~(v3276) & ~(v3280)) == 1) ? 0x1 : 0x0))
   t26 = concat(0x0, ((v3296 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3300)
   t28 = zext<?>(v3308)
   t29 = concat(0x0, ((v3335 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3339)
   t31 = zext<?>(v3347)
   t32 = zext<?>(v3356)
   t33 = (v3357 << 0x32)
   t34 = (v3207 & v3372)
   t35 = (v3374 - v3381)
   t36 = (v3383 + v3365)
   t37 = concat(extract<63:8>(v3638), 0x0)
   t38 = (v3774 & v3623)
   t39 = (v3809 >> 0x22)
   t40 = zext<?>(v3888)
   t41 = (v3903 >> 0x17)
   t42 = zext<?>(v3930)
   t43 = zext<?>(v3933)
   t44 = zext<?>(v3941)
   t45 = zext<?>(v3949)
   t46 = (v3957 >> 0x18)
   t47 = zext<?>(v3975)
   t48 = zext<?>(v3978)
   t49 = concat(0x0, (((~(v3995) & ~(v3999)) == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4020)
   t51 = zext<?>(v4031)
   t52 = zext<?>(v4055)
   t53 = (v4047 << 0x18)
   t54 = (v3950 | v4063)
   t55 = (v4077 >> 0x30)
   t56 = concat(0x0, (((~(v4118) & ~(v4122)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4126)
   t58 = concat(0x0, ((v4147 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4151)
   t60 = zext<?>(v4159)
   t61 = zext<?>(v4238)
   t62 = zext<?>(v4247)
   t63 = (v4264 & v4070)
   t64 = (v4256 << 0x30)
   t65 = (v4266 | v4273)
   t66 = -(v4523)
   t67 = (v4495 - v4318)
   t68 = (v4580 - v4576)
   t69 = (v4515 + v4582)
   t70 = (v4607 + v4582)
   t71 = (v4576 + v4318)
   t72 = (v4651 + v4643)
   t73 = (v5138 ^ v5134)
   t74 = (v5140 * v5134)
   t75 = (v5151 >> 0x3c)
   t76 = (v5160 >> 0x20)
   t77 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
   t78 = (v5169 ^ v5147)
   t79 = (v5203 * v5134)
   t80 = (v5216 ^ v5214)
   t81 = (v5218 * v5214)
   t82 = (v5229 >> 0x3c)
   t83 = (v5238 >> 0x20)
   t84 = (v5240 >> (zext<64>(extract<7:0>(v5231)) & 0x3f))
   t85 = (v5136 ^ v5254)
   t86 = (v5258 * v5254)
   t87 = (v5269 >> 0x3c)
   t88 = (v5278 >> 0x20)
   t89 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t90 = (v5247 ^ v5225)
   t91 = (v5294 * v5214)
   t92 = (v5287 ^ v5265)
   t93 = (v5305 * v5254)
   t94 = (v5301 ^ v5210)
   t95 = (v5334 + v5316)
   t96 = (v5312 ^ v5210)
   t97 = (v5351 ^ v5344)
   t98 = concat(0x0, ((v5365 == 0) ? 0x1 : 0x0))
   t99 = (v5382 ^ v5380)
  t100 = (v5386 * v5380)
  t101 = (v5397 >> 0x3c)
  t102 = (v5406 >> 0x20)
  t103 = (v5408 >> (zext<64>(extract<7:0>(v5399)) & 0x3f))
  t104 = (v5415 ^ v5393)
  t105 = (v5422 * v5380)
  t106 = (v5429 ^ v5210)
  t107 = (v5440 ^ v5433)
  t108 = concat(0x0, ((v5454 == 0) ? 0x1 : 0x0))
  t109 = (v5449 | v5360)
  t110 = concat(0x0, ((v5470 == 1) ? 0x1 : 0x0))
  t111 = (v5476 ^ v5474)
  t112 = (v5478 * v5474)
  t113 = (v5489 >> 0x3c)
  t114 = (v5498 >> 0x20)
  t115 = (v5500 >> (zext<64>(extract<7:0>(v5491)) & 0x3f))
  t116 = (v5507 ^ v5485)
  t117 = (v5529 * v5474)
  t118 = (v5536 ^ v5210)
  t119 = concat(0x0, ((v5562 == 0) ? 0x1 : 0x0))
  t120 = concat(0x0, ((v5562 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v5581)
  t122 = (v5336 * v5582)
  t123 = (v5813 - v5787)
  t124 = (v5823 + v5787)
  t125 = (v6096 - v6088)
  t126 = (v6106 + v6098)
  t127 = (v6345 - v6162)
  t128 = concat(extract<63:8>(v6088), 0x0)
  t129 = (v6081 - v6499)
  t130 = (v6509 + v6501)
  t131 = -(v6553)
  t132 = (v6574 - v6576)
  t133 = (v6676 - v6162)
  t134 = (v6694 + v6686)
  t135 = (v6751 - v6743)
  t136 = (v6786 - v6778)
  t137 = (v6162 + v6576)
  t138 = (v6828 + v6820)
  t139 = (v6863 | v5367)
  t140 = (v5456 | v6865)
  t141 = (v6881 - v6883)
  t142 = (v6872 | v6893)
  t143 = (v6911 * v6885)
  t144 = (v6942 * v6883)
  t145 = (v6944 - v6918)
  t146 = (v6918 + v6883)
  t147 = -(v6962)
  t148 = (v6978 - v6883)
  t149 = (v6998 * v7000)
  t150 = (v6980 + v7002)
  t151 = (v7055 - v7048)
  t152 = (v7065 + v7057)
  t153 = (v7077 + v7125)
  t154 = zext<?>(v7139)
  t155 = zext<?>(v7148)
  t156 = zext<?>(v7175)
  t157 = zext<?>(v7193)
  t158 = zext<?>(v7202)
  t159 = (v7194 << 0x19)
  t160 = (v7176 | v7210)
  t161 = concat(extract<63:16>(v7232), ((extract<15:0>(v3308) + extract<15:0>(v3229)) + zext<?>(v7226)))
  t162 = (v7217 & v7242)
  t163 = zext<?>(v7252)
  t164 = (v7253 << 0x32)
  t165 = (v7244 - v6879)
  t166 = (v7262 + v7255)
  t167 = -(v7000)
  t168 = (v7000 * v7355)
  t169 = concat(extract<63:8>(v7353), 0x1)
  t170 = -(v7551)
  t171 = (v7553 * v5582)
  t172 = (v7565 - v7561)
  t173 = (v7551 + v7561)
  t174 = (v7587 - v7561)
  t175 = (v7579 + v7575)
  t176 = (v7597 - v7575)
  t177 = (v7605 - v7575)
  t178 = (v7613 - v7575)
  t179 = -(v7730)
  t180 = (v7002 - v7730)
  t181 = -(v7848)
  t182 = (v7848 * v7868)
  t183 = (v7951 - v7944)
  t184 = (v7961 + v7953)
  t185 = (v7977 + v7971)
  t186 = (v8004 + v6590)
  t187 = (v8028 + v8020)
  t188 = (v8040 + v8038)
  t189 = (v8058 + v8050)
  t190 = (v8174 * v8176)
  t191 = (v8182 + v8178)
  t192 = (v8176 * v8196)
  t193 = (v8178 - v8192)
  t194 = (v8196 + v8202)
  t195 = (v8230 + v8222)
  t196 = (v8252 + v8244)
  t197 = (v8274 + v8266)
  t198 = (v8198 + v8135)
  t199 = (v8288 + v8192)
  t200 = (v8336 + v8328)
  t201 = (v8338 + v7426)
  t202 = extract<63:56>(v2048)
  t203 = extract<55:48>(v2048)
  t204 = extract<47:40>(v2048)
  t205 = extract<39:32>(v2048)
  t206 = extract<31:24>(v2048)
  t207 = extract<23:16>(v2048)
  t208 = extract<15:8>(v2048)
  t209 = extract<63:56>(v2050)
  t210 = extract<55:48>(v2050)
  t211 = extract<47:40>(v2050)
  t212 = extract<39:32>(v2050)
  t213 = extract<31:24>(v2050)
  t214 = extract<23:16>(v2050)
  t215 = extract<15:8>(v2050)
  t216 = extract<63:56>(v2054)
  t217 = extract<55:48>(v2054)
  t218 = extract<47:40>(v2054)
  t219 = extract<39:32>(v2054)
  t220 = extract<31:24>(v2054)
  t221 = extract<23:16>(v2054)
  t222 = extract<15:8>(v2054)
  t223 = extract<63:56>(v2058)
  t224 = extract<55:48>(v2058)
  t225 = extract<47:40>(v2058)
  t226 = extract<39:32>(v2058)
  t227 = extract<31:24>(v2058)
  t228 = extract<23:16>(v2058)
  t229 = extract<15:8>(v2058)
  t230 = extract<63:56>(v2056)
  t231 = extract<55:48>(v2056)
  t232 = extract<47:40>(v2056)
  t233 = extract<39:32>(v2056)
  t234 = extract<31:24>(v2056)
  t235 = extract<23:16>(v2056)
  t236 = extract<15:8>(v2056)
  t237 = extract<63:56>(v2051)
  t238 = extract<55:48>(v2051)
  t239 = extract<47:40>(v2051)
  t240 = extract<39:32>(v2051)
  t241 = extract<31:24>(v2051)
  t242 = extract<23:16>(v2051)
  t243 = extract<15:8>(v2051)
  t244 = extract<63:56>(v2053)
  t245 = extract<55:48>(v2053)
  t246 = extract<47:40>(v2053)
  t247 = extract<39:32>(v2053)
  t248 = extract<31:24>(v2053)
  t249 = extract<23:16>(v2053)
  t250 = extract<15:8>(v2053)
  t251 = extract<63:56>(v2055)
  t252 = extract<55:48>(v2055)
  t253 = extract<47:40>(v2055)
  t254 = extract<39:32>(v2055)
  t255 = extract<31:24>(v2055)
  t256 = extract<23:16>(v2055)
  t257 = extract<15:8>(v2055)
  t258 = extract<63:56>(v2057)
  t259 = extract<55:48>(v2057)
  t260 = extract<47:40>(v2057)
  t261 = extract<39:32>(v2057)
  t262 = extract<31:24>(v2057)
  t263 = extract<23:16>(v2057)
  t264 = extract<15:8>(v2057)
  t265 = extract<63:56>(v2403)
  t266 = extract<55:48>(v2403)
  t267 = extract<47:40>(v2403)
  t268 = extract<39:32>(v2403)
  t269 = extract<31:24>(v2403)
  t270 = extract<23:16>(v2403)
  t271 = extract<15:8>(v2403)
  t272 = extract<63:56>(v2059)
  t273 = extract<55:48>(v2059)
  t274 = extract<47:40>(v2059)
  t275 = extract<39:32>(v2059)
  t276 = extract<31:24>(v2059)
  t277 = extract<23:16>(v2059)
  t278 = extract<15:8>(v2059)
  t279 = extract<63:56>(v2049)
  t280 = extract<55:48>(v2049)
  t281 = extract<47:40>(v2049)
  t282 = extract<39:32>(v2049)
  t283 = extract<31:24>(v2049)
  t284 = extract<23:16>(v2049)
  t285 = extract<15:8>(v2049)
  t286 = extract<63:56>(v2914)
  t287 = extract<55:48>(v2914)
  t288 = extract<47:40>(v2914)
  t289 = extract<39:32>(v2914)
  t290 = extract<31:24>(v2914)
  t291 = extract<23:16>(v2914)
  t292 = extract<15:8>(v2914)
  t293 = extract<95:64>((0x745974fba2ce8a0 * zext<?>(v2931)))
  t294 = extract<31:0>(v2969)
  t295 = (v2989 & 0x1ffffff)
  t296 = extract<31:0>((v2792 + v2969))
  t297 = (v3000 & 0x1ffffff)
  t298 = extract<31:24>(v3005)
  t299 = extract<23:16>(v3005)
  t300 = extract<15:8>(v3005)
  t301 = extract<7:0>(v3005)
  t302 = (v3000 + 0x488)
  t303 = (v3024 & 0x1ffffff)
  t304 = extract<63:56>(v2969)
  t305 = extract<55:48>(v2969)
  t306 = extract<47:40>(v2969)
  t307 = extract<39:32>(v2969)
  t308 = extract<31:24>(v2969)
  t309 = extract<23:16>(v2969)
  t310 = extract<15:8>(v2969)
  t311 = extract<31:0>(v3076)
  t312 = extract<63:56>(v3076)
  t313 = extract<55:48>(v3076)
  t314 = extract<47:40>(v3076)
  t315 = extract<39:32>(v3076)
  t316 = extract<31:24>(v3076)
  t317 = extract<23:16>(v3076)
  t318 = extract<15:8>(v3076)
  t319 = (v3083 & 0x1ffffff)
  t320 = (v2992 - v3005)
  t321 = (0x300000 + extract<31:0>(v3122))
  t322 = (extract<31:0>(v3076) + v3124)
  t323 = extract<63:56>(v3125)
  t324 = extract<55:48>(v3125)
  t325 = extract<47:40>(v3125)
  t326 = extract<39:32>(v3125)
  t327 = extract<31:24>(v3124)
  t328 = extract<23:16>(v3124)
  t329 = extract<15:8>(v3124)
  t330 = (v3133 & 0x1ffffff)
  t331 = extract<31:24>(v3155)
  t332 = extract<23:16>(v3155)
  t333 = extract<15:8>(v3155)
  t334 = extract<7:0>(v3155)
  t335 = (v3033 - 0x488)
  t336 = (v3133 + extract<31:0>(v3187))
  t337 = (v2978 << 0xe)
  t338 = (extract<31:0>(v3222) | v3214)
  t339 = extract<63:56>(v3246)
  t340 = extract<55:48>(v3246)
  t341 = extract<47:40>(v3246)
  t342 = extract<39:32>(v3246)
  t343 = extract<31:24>(v3229)
  t344 = extract<23:16>(v3229)
  t345 = extract<15:8>(v3229)
  t346 = (v3097 - v3155)
  t347 = (v3124 & 0x1ffffff)
  t348 = (extract<31:0>(v3298) & extract<31:0>(v3122))
  t349 = (v3300 | extract<31:0>(v3282))
  t350 = extract<31:24>(v3308)
  t351 = extract<23:16>(v3308)
  t352 = extract<15:8>(v3308)
  t353 = extract<7:0>(v3308)
  t354 = (v3189 & 0x1ffffff)
  t355 = (extract<31:0>(v3337) & extract<31:0>(v3187))
  t356 = (v3339 + v3229)
  t357 = (v3347 + v3308)
  t358 = extract<63:56>(v3556)
  t359 = extract<55:48>(v3556)
  t360 = extract<47:40>(v3556)
  t361 = extract<39:32>(v3556)
  t362 = extract<31:24>(v3556)
  t363 = extract<23:16>(v3556)
  t364 = extract<15:8>(v3556)
  t365 = extract<63:56>(v3569)
  t366 = extract<55:48>(v3569)
  t367 = extract<47:40>(v3569)
  t368 = extract<39:32>(v3569)
  t369 = extract<31:24>(v3569)
  t370 = extract<23:16>(v3569)
  t371 = extract<15:8>(v3569)
  t372 = extract<63:56>(v3582)
  t373 = extract<55:48>(v3582)
  t374 = extract<47:40>(v3582)
  t375 = extract<39:32>(v3582)
  t376 = extract<31:24>(v3582)
  t377 = extract<23:16>(v3582)
  t378 = extract<15:8>(v3582)
  t379 = extract<63:56>(v3595)
  t380 = extract<55:48>(v3595)
  t381 = extract<47:40>(v3595)
  t382 = extract<39:32>(v3595)
  t383 = extract<31:24>(v3595)
  t384 = extract<23:16>(v3595)
  t385 = extract<15:8>(v3595)
  t386 = extract<63:56>(v3625)
  t387 = extract<55:48>(v3625)
  t388 = extract<47:40>(v3625)
  t389 = extract<39:32>(v3625)
  t390 = extract<31:24>(v3625)
  t391 = extract<23:16>(v3625)
  t392 = extract<15:8>(v3625)
  t393 = extract<63:56>(v3638)
  t394 = extract<55:48>(v3638)
  t395 = extract<47:40>(v3638)
  t396 = extract<39:32>(v3638)
  t397 = extract<31:24>(v3638)
  t398 = extract<23:16>(v3638)
  t399 = extract<15:8>(v3638)
  t400 = extract<63:56>(v3651)
  t401 = extract<55:48>(v3651)
  t402 = extract<47:40>(v3651)
  t403 = extract<39:32>(v3651)
  t404 = extract<31:24>(v3651)
  t405 = extract<23:16>(v3651)
  t406 = extract<15:8>(v3651)
  t407 = extract<63:56>(v3623)
  t408 = extract<55:48>(v3623)
  t409 = extract<47:40>(v3623)
  t410 = extract<39:32>(v3623)
  t411 = extract<31:24>(v3623)
  t412 = extract<23:16>(v3623)
  t413 = extract<15:8>(v3623)
  t414 = extract<31:0>(v3871)
  t415 = extract<31:0>(v3891)
  t416 = (v3930 & 0xffffff)
  t417 = (v3888 & 0xffffff)
  t418 = extract<31:0>(v3959)
  t419 = (extract<31:0>(v3959) & 0xffffff)
  t420 = (v3933 - v3941)
  t421 = (v3975 + extract<31:0>(v4001))
  t422 = (v4020 & 0xffffff)
  t423 = (0xffffff & v4020)
  t424 = (v3978 - v4031)
  t425 = extract<31:0>(v4001)
  t426 = (v4126 & 0xffffff)
  t427 = (extract<31:0>(v4149) & extract<31:0>(v4001))
  t428 = (v4151 | extract<31:0>(v4124))
  t429 = extract<31:0>(v4079)
  t430 = (v4238 + v4159)
  t431 = extract<63:56>(v4525)
  t432 = extract<55:48>(v4525)
  t433 = extract<47:40>(v4525)
  t434 = extract<39:32>(v4525)
  t435 = extract<31:24>(v4525)
  t436 = extract<23:16>(v4525)
  t437 = extract<15:8>(v4525)
  t438 = extract<63:56>(v4544)
  t439 = extract<55:48>(v4544)
  t440 = extract<47:40>(v4544)
  t441 = extract<39:32>(v4544)
  t442 = extract<31:24>(v4544)
  t443 = extract<23:16>(v4544)
  t444 = extract<15:8>(v4544)
  t445 = extract<63:56>(v4318)
  t446 = extract<55:48>(v4318)
  t447 = extract<47:40>(v4318)
  t448 = extract<39:32>(v4318)
  t449 = extract<31:24>(v4318)
  t450 = extract<23:16>(v4318)
  t451 = extract<15:8>(v4318)
  t452 = extract<63:56>(v5316)
  t453 = extract<55:48>(v5316)
  t454 = extract<47:40>(v5316)
  t455 = extract<39:32>(v5316)
  t456 = extract<31:24>(v5316)
  t457 = extract<23:16>(v5316)
  t458 = extract<15:8>(v5316)
  t459 = extract<63:56>(v4667)
  t460 = extract<55:48>(v4667)
  t461 = extract<47:40>(v4667)
  t462 = extract<39:32>(v4667)
  t463 = extract<31:24>(v4667)
  t464 = extract<23:16>(v4667)
  t465 = extract<15:8>(v4667)
  t466 = (v5540 - v5547)
  t467 = (extract<31:0>(v5579) & extract<31:0>(v5472))
  t468 = extract<63:56>(v5582)
  t469 = extract<55:48>(v5582)
  t470 = extract<47:40>(v5582)
  t471 = extract<39:32>(v5582)
  t472 = extract<31:24>(v5581)
  t473 = extract<23:16>(v5581)
  t474 = extract<15:8>(v5581)
  t475 = extract<63:56>(v6534)
  t476 = extract<55:48>(v6534)
  t477 = extract<47:40>(v6534)
  t478 = extract<39:32>(v6534)
  t479 = extract<31:24>(v6534)
  t480 = extract<23:16>(v6534)
  t481 = extract<15:8>(v6534)
  t482 = extract<63:56>(v6555)
  t483 = extract<55:48>(v6555)
  t484 = extract<47:40>(v6555)
  t485 = extract<39:32>(v6555)
  t486 = extract<31:24>(v6555)
  t487 = extract<23:16>(v6555)
  t488 = extract<15:8>(v6555)
  t489 = extract<63:56>(v6590)
  t490 = extract<55:48>(v6590)
  t491 = extract<47:40>(v6590)
  t492 = extract<39:32>(v6590)
  t493 = extract<31:24>(v6590)
  t494 = extract<23:16>(v6590)
  t495 = extract<15:8>(v6590)
  t496 = extract<63:56>(v6844)
  t497 = extract<55:48>(v6844)
  t498 = extract<47:40>(v6844)
  t499 = extract<39:32>(v6844)
  t500 = extract<31:24>(v6844)
  t501 = extract<23:16>(v6844)
  t502 = extract<15:8>(v6844)
  t503 = (extract<31:0>(v7137) + 0x400)
  t504 = (v7139 + 0x8)
  t505 = (v7148 & 0x1ffffff)
  t506 = (v7175 - v3005)
  t507 = ((v3124 + extract<31:0>(v3076)) + zext<?>(v7185))
  t508 = (0x1ffffff & v7193)
  t509 = (v7202 - v3155)
  t510 = ((extract<15:0>(v3308) + extract<15:0>(v3229)) + zext<?>(v7226))
  t511 = zext<?>(v7251)
  t512 = extract<63:56>(v7426)
  t513 = extract<55:48>(v7426)
  t514 = extract<47:40>(v7426)
  t515 = extract<39:32>(v7426)
  t516 = extract<31:24>(v7426)
  t517 = extract<23:16>(v7426)
  t518 = extract<15:8>(v7426)
  t519 = extract<63:56>(v7038)
  t520 = extract<55:48>(v7038)
  t521 = extract<47:40>(v7038)
  t522 = extract<39:32>(v7038)
  t523 = extract<31:24>(v7038)
  t524 = extract<23:16>(v7038)
  t525 = extract<15:8>(v7038)
  t526 = extract<63:56>(v7129)
  t527 = extract<55:48>(v7129)
  t528 = extract<47:40>(v7129)
  t529 = extract<39:32>(v7129)
  t530 = extract<31:24>(v7129)
  t531 = extract<23:16>(v7129)
  t532 = extract<15:8>(v7129)
  t533 = extract<63:56>(v7390)
  t534 = extract<55:48>(v7390)
  t535 = extract<47:40>(v7390)
  t536 = extract<39:32>(v7390)
  t537 = extract<31:24>(v7390)
  t538 = extract<23:16>(v7390)
  t539 = extract<15:8>(v7390)
  t540 = extract<63:56>(v7512)
  t541 = extract<55:48>(v7512)
  t542 = extract<47:40>(v7512)
  t543 = extract<39:32>(v7512)
  t544 = extract<31:24>(v7512)
  t545 = extract<23:16>(v7512)
  t546 = extract<15:8>(v7512)
  t547 = extract<63:56>(v7711)
  t548 = extract<55:48>(v7711)
  t549 = extract<47:40>(v7711)
  t550 = extract<39:32>(v7711)
  t551 = extract<31:24>(v7711)
  t552 = extract<23:16>(v7711)
  t553 = extract<15:8>(v7711)
  t554 = extract<63:56>(v7794)
  t555 = extract<55:48>(v7794)
  t556 = extract<47:40>(v7794)
  t557 = extract<39:32>(v7794)
  t558 = extract<31:24>(v7794)
  t559 = extract<23:16>(v7794)
  t560 = extract<15:8>(v7794)
  t561 = extract<63:56>(v7829)
  t562 = extract<55:48>(v7829)
  t563 = extract<47:40>(v7829)
  t564 = extract<39:32>(v7829)
  t565 = extract<31:24>(v7829)
  t566 = extract<23:16>(v7829)
  t567 = extract<15:8>(v7829)
  t568 = extract<63:56>(v7886)
  t569 = extract<55:48>(v7886)
  t570 = extract<47:40>(v7886)
  t571 = extract<39:32>(v7886)
  t572 = extract<31:24>(v7886)
  t573 = extract<23:16>(v7886)
  t574 = extract<15:8>(v7886)
  t575 = extract<63:56>(v7921)
  t576 = extract<55:48>(v7921)
  t577 = extract<47:40>(v7921)
  t578 = extract<39:32>(v7921)
  t579 = extract<31:24>(v7921)
  t580 = extract<23:16>(v7921)
  t581 = extract<15:8>(v7921)
  t582 = extract<63:56>(v7985)
  t583 = extract<55:48>(v7985)
  t584 = extract<47:40>(v7985)
  t585 = extract<39:32>(v7985)
  t586 = extract<31:24>(v7985)
  t587 = extract<23:16>(v7985)
  t588 = extract<15:8>(v7985)
  t589 = extract<63:56>(v8072)
  t590 = extract<55:48>(v8072)
  t591 = extract<47:40>(v8072)
  t592 = extract<39:32>(v8072)
  t593 = extract<31:24>(v8072)
  t594 = extract<23:16>(v8072)
  t595 = extract<15:8>(v8072)
  t596 = extract<7:0>(v8412)
  t597 = (0x2 * extract<7:0>(v8412))
  t598 = (0x3 * extract<7:0>(v8412))
  t599 = (0x4 * extract<7:0>(v8412))
  t600 = (0x5 * extract<7:0>(v8412))
  t601 = (0x6 * extract<7:0>(v8412))
  t602 = (0x7 * extract<7:0>(v8412))
  t603 = (0x8 * extract<7:0>(v8412))
  t604 = (0x9 * extract<7:0>(v8412))
  t605 = (0xa * extract<7:0>(v8412))
  t606 = (0xb * extract<7:0>(v8412))
  t607 = (0xc * extract<7:0>(v8412))
  t608 = (0xd * extract<7:0>(v8412))
  t609 = (0xe * extract<7:0>(v8412))
  t610 = (0xf * extract<7:0>(v8412))
  t611 = (0x10 * extract<7:0>(v8412))
  t612 = (0x11 * extract<7:0>(v8412))
  t613 = (0x12 * extract<7:0>(v8412))
  t614 = (0x13 * extract<7:0>(v8412))
  t615 = (0x14 * extract<7:0>(v8412))
  t616 = (0x15 * extract<7:0>(v8412))
  t617 = (0x16 * extract<7:0>(v8412))
  t618 = (0x17 * extract<7:0>(v8412))
  t619 = (0x18 * extract<7:0>(v8412))
  t620 = (0x19 * extract<7:0>(v8412))
  t621 = (0x1a * extract<7:0>(v8412))
  t622 = (0x1b * extract<7:0>(v8412))
  t623 = (0x1c * extract<7:0>(v8412))
  t624 = (0x1d * extract<7:0>(v8412))
  t625 = (0x1e * extract<7:0>(v8412))
  t626 = (0x1f * extract<7:0>(v8412))
  t627 = (0x20 * extract<7:0>(v8412))
  t628 = (0x21 * extract<7:0>(v8412))
  t629 = (0x22 * extract<7:0>(v8412))
  t630 = (0x23 * extract<7:0>(v8412))
  t631 = (0x24 * extract<7:0>(v8412))
  t632 = (0x25 * extract<7:0>(v8412))
  t633 = (0x26 * extract<7:0>(v8412))
  t634 = (0x27 * extract<7:0>(v8412))
  t635 = (0x28 * extract<7:0>(v8412))
  t636 = (0x29 * extract<7:0>(v8412))
  t637 = (0x2a * extract<7:0>(v8412))
  t638 = (0x2b * extract<7:0>(v8412))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400af0e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421eda48: mov rbp, rsp
    rbp = v2770;

    // 0x1421eda57: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1421edac3: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1421edae0: imul rcx, rdx
    rcx = t1;

    // 0x1421edb03: mul rcx
    rax = t2;
    rdx = t3;

    // 0x1421edb09: add edx, ecx
    rdx = t4;

    // 0x1421edb10: mov esi, eax
    rsi = t5;

    // 0x1421edb12: and esi, ecx
    rsi = t6;

    // 0x1421edb14: lea r11d, [rdi + rax]
    r11 = t7;

    // 0x1421edb18: mov ebx, r11d
    rbx = t7;

    // 0x1421edb1b: and ebx, ecx
    rbx = t8;

    // 0x1421edb1d: mov r10d, ebx
    r10 = t8;

    // 0x1421edb2c: add r11d, r8d
    r11 = t9;

    // 0x1421edb2f: and r11d, ecx
    r11 = t10;

    // 0x1421edb32: mov r14, rdi
    r14 = v2792;

    // 0x1421edb35: mov r15, rdi
    r15 = v2792;

    // 0x1421edb43: mov rdi, rax
    rdi = v2969;

    // 0x1421edb4d: shr rdi, 0x19
    rdi = t11;

    // 0x1421edb51: mov ebx, edi
    rbx = t12;

    // 0x1421edb5a: and ebx, ecx
    rbx = t13;

    // 0x1421edb67: seta cl
    rcx = t14;

    // 0x1421edb6a: add r14d, ecx
    r14 = t15;

    // 0x1421edb6d: add edi, r14d
    rdi = t16;

    // 0x1421edb77: mov esi, edi
    rsi = t16;

    // 0x1421edb79: and esi, r9d
    rsi = t17;

    // 0x1421edb7c: mov r9d, esi
    r9 = t17;

    // 0x1421edb8a: setb sil
    rsi = t18;

    // 0x1421edb8e: add edi, esi
    rdi = t19;

    // 0x1421edb90: mov r8, rdi
    r8 = v3190;

    // 0x1421edb93: shl r8, 0x19
    r8 = t20;

    // 0x1421edb97: or r11, r8
    r11 = t21;

    // 0x1421edb9a: shl edx, 0xe
    rdx = t22;

    // 0x1421edb9d: shr rax, 0x32
    rax = t23;

    // 0x1421edba1: or eax, edx
    rax = t24;

    // 0x1421edba3: mov rdx, r15
    rdx = v3043;

    // 0x1421edbaa: add eax, edx
    rax = t24;

    // 0x1421edbac: mov r8, rax
    r8 = v3246;

    // 0x1421edbbb: seta dl
    rdx = t25;

    // 0x1421edbc7: sete al
    rax = t26;

    // 0x1421edbca: and eax, ecx
    rax = t27;

    // 0x1421edbcc: or eax, edx
    rax = t28;

    // 0x1421edbdc: sete cl
    rcx = t29;

    // 0x1421edbdf: and ecx, esi
    rcx = t30;

    // 0x1421edbe1: add ecx, r8d
    rcx = t31;

    // 0x1421edbe4: add ecx, eax
    rcx = t32;

    // 0x1421edbe6: shl rcx, 0x32
    rcx = t33;

    // 0x1421edbf4: and r11, rax
    r11 = t34;

    // 0x1421edbfe: sub r11, r14
    r11 = t35;

    // 0x1421edc01: add r11, rcx
    r11 = t36;

    // 0x1421edc32: imul r9, qword ptr [rbp - 0x10]
    r9 = v3438;

    // 0x1421edc64: mov r8, r12
    r8 = v2673;

    // 0x1421edc67: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x1421edc89: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2901;

    // 0x1421edc98: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x1421edca2: mov rax, qword ptr [r8 + 8]
    rax = v2048;

    // 0x1421edcad: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x1421edcb8: mov rax, qword ptr [r8 + 0x50]
    rax = v2054;

    // 0x1421edcc3: mov rax, qword ptr [r8 + 0x88]
    rax = v2058;

    // 0x1421edcd1: mov rsi, qword ptr [r8 + 0xc0]
    rsi = v2390;

    // 0x1421edcdf: mov r15, qword ptr [r8 + 0xf0]
    r15 = v2406;

    // 0x1421edce6: mov r10, qword ptr [r8 + 0xf8]
    r10 = v2053;

    // 0x1421edced: mov rsi, qword ptr [r8 + 0x120]
    rsi = v2057;

    // 0x1421edcfb: mov rax, qword ptr [r8 + 0x158]
    rax = v2059;

    // 0x1421edd09: mov rsi, qword ptr [r8 + 0x170]
    rsi = v2049;

    // 0x1421edd17: mov al, byte ptr [r11 + r14]
    rax = t37;

    // 0x1421edd1b: shr al, 1
    rax = t37;

    // 0x1421edd2e: add rdx, rdi
    rdx = v3697;

    // 0x1421edd36: sub rdx, rcx
    rdx = v3705;

    // 0x1421edd49: add r9, rcx
    r9 = v3735;

    // 0x1421edd50: add r9, rax
    r9 = v3743;

    // 0x1421edd65: mov rax, r15
    rax = v3621;

    // 0x1421edd6b: mov rsi, r10
    rsi = v3623;

    // 0x1421edd6e: and rcx, r10
    rcx = t38;

    // 0x1421edd75: mov rdx, r10
    rdx = v3623;

    // 0x1421edd7f: shr rdx, 0x22
    rdx = t39;

    // 0x1421edd87: mov rax, r15
    rax = v3621;

    // 0x1421edd97: add rax, rcx
    rax = v3805;

    // 0x1421edd9c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2914;

    // 0x1421edda8: lea r10d, [rax + r9]
    r10 = t40;

    // 0x1421eddac: mov rcx, r9
    rcx = v3871;

    // 0x1421eddaf: mov r9d, r10d
    r9 = t40;

    // 0x1421eddb2: sub r10d, edx
    r10 = t40;

    // 0x1421eddb5: mov rsi, rcx
    rsi = v3891;

    // 0x1421eddb8: shr rsi, 0x17
    rsi = t41;

    // 0x1421eddbc: mov rdx, rax
    rdx = v3861;

    // 0x1421eddca: mov edi, ecx
    rdi = t42;

    // 0x1421eddcc: and edi, esi
    rdi = t43;

    // 0x1421eddce: and r9d, esi
    r9 = t44;

    // 0x1421eddd1: and r10d, esi
    r10 = t45;

    // 0x1421eddd4: mov r15, rcx
    r15 = v3891;

    // 0x1421eddd7: shr r15, 0x18
    r15 = t46;

    // 0x1421edddb: mov r8, rax
    r8 = v3861;

    // 0x1421edde2: lea r11d, [r8 + r15]
    r11 = t47;

    // 0x1421edde6: and r15d, esi
    r15 = t48;

    // 0x1421eddee: seta bl
    rbx = t49;

    // 0x1421eddfa: add r11d, ebx
    r11 = t50;

    // 0x1421eddfd: mov r13d, r11d
    r13 = t50;

    // 0x1421ede00: and r13d, esi
    r13 = t51;

    // 0x1421ede03: sub r11d, edx
    r11 = t50;

    // 0x1421ede06: sub r11d, edi
    r11 = t50;

    // 0x1421ede09: and esi, r11d
    rsi = t52;

    // 0x1421ede0c: shl r11, 0x18
    r11 = t53;

    // 0x1421ede10: or r10, r11
    r10 = t54;

    // 0x1421ede13: mov r11, rcx
    r11 = v3891;

    // 0x1421ede16: shr r11, 0x30
    r11 = t55;

    // 0x1421ede1a: mov r9, rax
    r9 = v3861;

    // 0x1421ede2d: seta cl
    rcx = t56;

    // 0x1421ede30: add r8d, ebx
    r8 = t57;

    // 0x1421ede3d: sete r15b
    r15 = t58;

    // 0x1421ede41: and r15d, ebx
    r15 = t59;

    // 0x1421ede44: or r15d, ecx
    r15 = t60;

    // 0x1421ede65: add r9d, r11d
    r9 = t61;

    // 0x1421ede68: add r9d, r15d
    r9 = t62;

    // 0x1421ede6b: sub r9d, esi
    r9 = t62;

    // 0x1421ede78: and r11, r10
    r11 = t63;

    // 0x1421ede7b: shl r9, 0x30
    r9 = t64;

    // 0x1421ede89: mov rax, qword ptr [rbp - 0x80]
    rax = v3621;

    // 0x1421edea1: mov rdi, rax
    rdi = v4300;

    // 0x1421edea4: mov r8, rdx
    r8 = v4301;

    // 0x1421edeb1: mov rax, rcx
    rax = v4284;

    // 0x1421edeb7: or r11, r9
    r11 = t65;

    // 0x1421edeba: add rax, rdi
    rax = v4305;

    // 0x1421edeca: mov rdi, rax
    rdi = v4325;

    // 0x1421eded0: add rdi, rdi
    rdi = v4345;

    // 0x1421eded3: lea rcx, [rax + r8]
    rcx = v4341;

    // 0x1421eded7: mov rsi, rcx
    rsi = v4360;

    // 0x1421ededa: sub rcx, rdi
    rcx = v4360;

    // 0x1421edee0: mov rdi, rax
    rdi = v4325;

    // 0x1421edf2f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2794;

    // 0x1421edf43: mov rsi, r11
    rsi = v4318;

    // 0x1421edf46: neg rsi
    rsi = t66;

    // 0x1421edf50: sub rdx, r11
    rdx = t67;

    // 0x1421edf61: mov rax, rdx
    rax = v4544;

    // 0x1421edf64: imul rax, qword ptr [rbp - 0x10]
    rax = v4574;

    // 0x1421edf69: mov rdx, rsi
    rdx = v4525;

    // 0x1421edf6c: sub rdx, rax
    rdx = t68;

    // 0x1421edf6f: add rcx, rdx
    rcx = t69;

    // 0x1421edf86: add rsi, rdx
    rsi = t70;

    // 0x1421edf89: add rax, r11
    rax = t71;

    // 0x1421edf91: add rax, rcx
    rax = v4623;

    // 0x1421edf94: sub rsi, rcx
    rsi = v4615;

    // 0x1421edfa1: add rdi, rsi
    rdi = t72;

    // 0x1421edfa4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2901;

    // 0x1421edfac: add rdi, rax
    rdi = v4635;

    // 0x1421edfbf: mov rax, r14
    rax = v4684;

    // 0x1421edfda: imul rdx, rcx
    rdx = v4704;

    // 0x1421edff5: mov rax, r14
    rax = v4684;

    // 0x1421ee008: imul rdx, rcx
    rdx = v4775;

    // 0x1421ee023: mov rax, r14
    rax = v4684;

    // 0x1421ee036: imul rdx, rcx
    rdx = v4835;

    // 0x1421ee051: mov rax, r14
    rax = v4684;

    // 0x1421ee064: imul rdx, rcx
    rdx = v4895;

    // 0x1421ee07f: mov rax, r14
    rax = v4684;

    // 0x1421ee092: imul rdx, rcx
    rdx = v4955;

    // 0x1421ee0ad: mov rax, r14
    rax = v4684;

    // 0x1421ee0c0: imul rdx, rcx
    rdx = v5015;

    // 0x1421ee0db: mov rax, r14
    rax = v4684;

    // 0x1421ee0ee: imul rdx, rcx
    rdx = v5075;

    // 0x1421ee115: imul rax, rcx
    rax = v5122;

    // 0x1421ee123: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3638;

    // 0x1421ee12a: mov rsi, r9
    rsi = v5136;

    // 0x1421ee12d: xor rsi, rdx
    rsi = t73;

    // 0x1421ee130: imul rsi, rdx
    rsi = t74;

    // 0x1421ee134: mov rcx, rsi
    rcx = v5147;

    // 0x1421ee137: shr rcx, 0x3c
    rcx = t75;

    // 0x1421ee13b: mov r14, rsi
    r14 = v5147;

    // 0x1421ee13e: shr r14, 0x20
    r14 = t76;

    // 0x1421ee142: shr r14, cl
    r14 = t77;

    // 0x1421ee14f: xor r14, rsi
    r14 = t78;

    // 0x1421ee152: imul r14, rdx
    r14 = t79;

    // 0x1421ee160: mov rax, r9
    rax = v5136;

    // 0x1421ee163: xor rax, rdx
    rax = t80;

    // 0x1421ee166: imul rax, rdx
    rax = t81;

    // 0x1421ee16a: mov rcx, rax
    rcx = v5225;

    // 0x1421ee16d: shr rcx, 0x3c
    rcx = t82;

    // 0x1421ee171: mov r8, rax
    r8 = v5225;

    // 0x1421ee174: shr r8, 0x20
    r8 = t83;

    // 0x1421ee178: shr r8, cl
    r8 = t84;

    // 0x1421ee185: mov r12, r9
    r12 = v5136;

    // 0x1421ee188: xor r9, rsi
    r9 = t85;

    // 0x1421ee18b: imul r9, rsi
    r9 = t86;

    // 0x1421ee18f: mov rcx, r9
    rcx = v5265;

    // 0x1421ee192: shr rcx, 0x3c
    rcx = t87;

    // 0x1421ee196: mov r10, r9
    r10 = v5265;

    // 0x1421ee199: shr r10, 0x20
    r10 = t88;

    // 0x1421ee19d: shr r10, cl
    r10 = t89;

    // 0x1421ee1a0: xor r8, rax
    r8 = t90;

    // 0x1421ee1a3: imul r8, rdx
    r8 = t91;

    // 0x1421ee1a7: xor r10, r9
    r10 = t92;

    // 0x1421ee1aa: imul r10, rsi
    r10 = t93;

    // 0x1421ee1ae: xor r8, r14
    r8 = t94;

    // 0x1421ee1bf: add r13, r8
    r13 = t95;

    // 0x1421ee1c2: xor r10, r14
    r10 = t96;

    // 0x1421ee1d1: xor rsi, r10
    rsi = t97;

    // 0x1421ee1d4: setne al
    rax = t98;

    // 0x1421ee1e8: mov rdx, r12
    rdx = v5256;

    // 0x1421ee1eb: mov r8, r12
    r8 = v5256;

    // 0x1421ee1ee: xor rdx, rax
    rdx = t99;

    // 0x1421ee1f1: imul rdx, rax
    rdx = t100;

    // 0x1421ee1f5: mov rcx, rdx
    rcx = v5393;

    // 0x1421ee1f8: shr rcx, 0x3c
    rcx = t101;

    // 0x1421ee1fc: mov r10, rdx
    r10 = v5393;

    // 0x1421ee1ff: shr r10, 0x20
    r10 = t102;

    // 0x1421ee203: shr r10, cl
    r10 = t103;

    // 0x1421ee206: xor r10, rdx
    r10 = t104;

    // 0x1421ee209: imul r10, rax
    r10 = t105;

    // 0x1421ee20d: xor r10, r14
    r10 = t106;

    // 0x1421ee21d: xor rcx, r10
    rcx = t107;

    // 0x1421ee220: setne r12b
    r12 = t108;

    // 0x1421ee226: or rcx, rsi
    rcx = t109;

    // 0x1421ee229: sete dl
    rdx = t110;

    // 0x1421ee236: mov rax, r8
    rax = v5384;

    // 0x1421ee239: xor rax, rsi
    rax = t111;

    // 0x1421ee23c: imul rax, rsi
    rax = t112;

    // 0x1421ee240: mov rcx, rax
    rcx = v5485;

    // 0x1421ee243: shr rcx, 0x3c
    rcx = t113;

    // 0x1421ee247: mov r10, rax
    r10 = v5485;

    // 0x1421ee24a: shr r10, 0x20
    r10 = t114;

    // 0x1421ee24e: shr r10, cl
    r10 = t115;

    // 0x1421ee25b: mov r8, qword ptr [rbp - 0x28]
    r8 = v3755;

    // 0x1421ee263: xor r10, rax
    r10 = t116;

    // 0x1421ee266: imul r10, rsi
    r10 = t117;

    // 0x1421ee26a: xor r10, r14
    r10 = t118;

    // 0x1421ee27c: setne cl
    rcx = t119;

    // 0x1421ee28c: sete r11b
    r11 = t120;

    // 0x1421ee290: and r11d, edx
    r11 = t121;

    // 0x1421ee2a4: mov r9, qword ptr [rbp - 0x80]
    r9 = v3621;

    // 0x1421ee2a8: mov r10, r9
    r10 = v5602;

    // 0x1421ee2ab: xor r10, r8
    r10 = v5600;

    // 0x1421ee2b2: mov rcx, r10
    rcx = v5613;

    // 0x1421ee2b9: mov rdi, r10
    rdi = v5613;

    // 0x1421ee2cd: mov r14, r9
    r14 = v5602;

    // 0x1421ee2d0: xor r14, rsi
    r14 = v5642;

    // 0x1421ee2d7: mov rcx, r14
    rcx = v5653;

    // 0x1421ee2de: mov rax, r14
    rax = v5653;

    // 0x1421ee310: mov rsi, r9
    rsi = v5602;

    // 0x1421ee313: xor rsi, r8
    rsi = v5720;

    // 0x1421ee31a: mov rcx, rsi
    rcx = v5731;

    // 0x1421ee321: mov rdi, rsi
    rdi = v5731;

    // 0x1421ee342: imul r13, r11
    r13 = t122;

    // 0x1421ee348: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2871;

    // 0x1421ee35c: sub r10, r13
    r10 = t123;

    // 0x1421ee35f: imul r10, rdx
    r10 = v5815;

    // 0x1421ee373: mov rdi, r9
    rdi = v5602;

    // 0x1421ee376: xor rdi, rdx
    rdi = v5836;

    // 0x1421ee37d: mov rcx, rdi
    rcx = v5847;

    // 0x1421ee384: mov r14, rdi
    r14 = v5847;

    // 0x1421ee3b2: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4735;

    // 0x1421ee3c4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4795;

    // 0x1421ee3da: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4855;

    // 0x1421ee3f0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4915;

    // 0x1421ee406: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4975;

    // 0x1421ee41f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5035;

    // 0x1421ee44b: mov rdi, rdx
    rdi = v6023;

    // 0x1421ee458: xor r9, rdx
    r9 = v6032;

    // 0x1421ee45f: mov rcx, r9
    rcx = v6041;

    // 0x1421ee466: mov r8, r9
    r8 = v6041;

    // 0x1421ee47a: add r10, r13
    r10 = t124;

    // 0x1421ee47d: mov rax, r8
    rax = v6081;

    // 0x1421ee480: sub rax, r10
    rax = t125;

    // 0x1421ee48d: add r9, rax
    r9 = t126;

    // 0x1421ee49a: mov rsi, r11
    rsi = v5915;

    // 0x1421ee49d: xor rsi, rdx
    rsi = v6116;

    // 0x1421ee4a4: mov rcx, rsi
    rcx = v6127;

    // 0x1421ee4ab: mov rax, rsi
    rax = v6127;

    // 0x1421ee4b9: mov rbx, rdi
    rbx = v6030;

    // 0x1421ee4bc: add r9, r10
    r9 = v6088;

    // 0x1421ee4d0: mov rsi, r11
    rsi = v5915;

    // 0x1421ee4d3: mov rdi, r11
    rdi = v5915;

    // 0x1421ee4d6: xor rsi, rdx
    rsi = v6181;

    // 0x1421ee4dd: mov rcx, rsi
    rcx = v6194;

    // 0x1421ee4e4: mov r11, rsi
    r11 = v6194;

    // 0x1421ee502: mov rsi, rdi
    rsi = v6185;

    // 0x1421ee505: mov r14, rdi
    r14 = v6185;

    // 0x1421ee508: xor rsi, rdx
    rsi = v6241;

    // 0x1421ee50f: mov rcx, rsi
    rcx = v6254;

    // 0x1421ee516: mov rdi, rsi
    rdi = v6254;

    // 0x1421ee544: mov rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x1421ee552: mov r15, qword ptr [rbp - 0x18]
    r15 = v2841;

    // 0x1421ee563: sub rax, r9
    rax = t127;

    // 0x1421ee57b: sete r10b
    r10 = t128;

    // 0x1421ee589: mov rsi, r14
    rsi = v6245;

    // 0x1421ee593: xor rsi, rdx
    rsi = v6392;

    // 0x1421ee59a: mov rcx, rsi
    rcx = v6414;

    // 0x1421ee5a1: mov rdi, rsi
    rdi = v6414;

    // 0x1421ee5ab: and r10b, r15b
    r10 = t128;

    // 0x1421ee5d1: mov rdi, rcx
    rdi = v6495;

    // 0x1421ee5d4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5316;

    // 0x1421ee5d8: sub r8, rcx
    r8 = t129;

    // 0x1421ee5e5: add rdx, r8
    rdx = t130;

    // 0x1421ee5f0: add rdx, rcx
    rdx = v6499;

    // 0x1421ee5fa: mov rcx, rdx
    rcx = v6534;

    // 0x1421ee5fd: neg rcx
    rcx = t131;

    // 0x1421ee604: mov rsi, rcx
    rsi = v6555;

    // 0x1421ee607: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3543;

    // 0x1421ee60e: sub rsi, r8
    rsi = t132;

    // 0x1421ee61b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5184;

    // 0x1421ee61f: add rsi, qword ptr [rcx + rdx]
    rsi = v6578;

    // 0x1421ee637: mov rsi, r14
    rsi = v6245;

    // 0x1421ee63a: xor rsi, rdx
    rsi = v6618;

    // 0x1421ee641: mov rcx, rsi
    rcx = v6629;

    // 0x1421ee648: mov r13, rsi
    r13 = v6629;

    // 0x1421ee65c: mov rcx, r13
    rcx = v6669;

    // 0x1421ee65f: sub rcx, r9
    rcx = t133;

    // 0x1421ee662: sub rcx, rax
    rcx = v6678;

    // 0x1421ee66f: add rdx, rcx
    rdx = t134;

    // 0x1421ee672: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2901;

    // 0x1421ee676: mov r10, qword ptr [rbp - 0x78]
    r10 = v3673;

    // 0x1421ee67d: mov r11, rdi
    r11 = v6611;

    // 0x1421ee68b: mov r14, qword ptr [rbp - 0x30]
    r14 = v2794;

    // 0x1421ee692: lea rsi, [r9 + rax]
    rsi = v6162;

    // 0x1421ee696: add rsi, rdx
    rsi = v6741;

    // 0x1421ee6a3: sub rdi, rsi
    rdi = t135;

    // 0x1421ee6b2: add rsi, rdi
    rsi = v6743;

    // 0x1421ee6bf: sub rcx, rsi
    rcx = t136;

    // 0x1421ee6c2: add r9, r8
    r9 = t137;

    // 0x1421ee6c5: add r9, rax
    r9 = v6796;

    // 0x1421ee6c8: add r9, rdx
    r9 = v6804;

    // 0x1421ee6cb: add r9, rdi
    r9 = v6812;

    // 0x1421ee6d8: add rax, r9
    rax = t138;

    // 0x1421ee6e3: add rax, rcx
    rax = v6830;

    // 0x1421ee6ed: mov rax, qword ptr [rbp - 0x100]
    rax = v5564;

    // 0x1421ee6f4: or rax, qword ptr [rbp - 0x108]
    rax = t139;

    // 0x1421ee6fb: or r12, rax
    r12 = t140;

    // 0x1421ee6fe: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2792;

    // 0x1421ee705: mov rax, rdi
    rax = v6879;

    // 0x1421ee708: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3556;

    // 0x1421ee70f: sub rax, rsi
    rax = t141;

    // 0x1421ee712: or rbx, qword ptr [rbp - 0x28]
    rbx = v5795;

    // 0x1421ee71a: or r12, rbx
    r12 = t142;

    // 0x1421ee71d: imul r12, rax
    r12 = t143;

    // 0x1421ee721: mov rax, qword ptr [rbp - 0x10]
    rax = v6355;

    // 0x1421ee725: or rax, r11
    rax = v6715;

    // 0x1421ee736: imul rcx, rsi
    rcx = t144;

    // 0x1421ee73a: sub rcx, r12
    rcx = t145;

    // 0x1421ee741: lea rax, [r12 + rsi]
    rax = t146;

    // 0x1421ee745: add r12, rcx
    r12 = v6918;

    // 0x1421ee748: neg r12
    r12 = t147;

    // 0x1421ee74b: mov rdx, r12
    rdx = v6970;

    // 0x1421ee74e: sub rdx, rsi
    rdx = t148;

    // 0x1421ee751: add rcx, rax
    rcx = v6960;

    // 0x1421ee762: mov r10, qword ptr [rbp - 0x130]
    r10 = v3582;

    // 0x1421ee769: imul r9, r10
    r9 = t149;

    // 0x1421ee76d: add rdx, r9
    rdx = t150;

    // 0x1421ee774: sub r12, rdx
    r12 = v6970;

    // 0x1421ee777: add rcx, rdx
    rcx = v6988;

    // 0x1421ee77e: add rcx, r12
    rcx = v7026;

    // 0x1421ee78e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3569;

    // 0x1421ee795: sub rdx, rax
    rdx = t151;

    // 0x1421ee7a2: add rsi, rdx
    rsi = t152;

    // 0x1421ee7cb: imul rsi, rax
    rsi = v7067;

    // 0x1421ee7cf: add r11, rsi
    r11 = t153;

    // 0x1421ee7d2: mov rax, qword ptr [rbp - 0x170]
    rax = v2969;

    // 0x1421ee7d9: add eax, edi
    rax = t154;

    // 0x1421ee7db: add eax, 8
    rax = t155;

    // 0x1421ee7de: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5972;

    // 0x1421ee7e8: mov r15, qword ptr [rbp - 0x10]
    r15 = v6924;

    // 0x1421ee7f5: and eax, ebx
    rax = t156;

    // 0x1421ee7fd: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3125;

    // 0x1421ee804: adc esi, dword ptr [rbp - 0x178]
    rsi = t157;

    // 0x1421ee80a: and ebx, esi
    rbx = t158;

    // 0x1421ee80c: shl rsi, 0x19
    rsi = t159;

    // 0x1421ee810: or rax, rsi
    rax = t160;

    // 0x1421ee819: mov esi, dword ptr [rbp - 0x84]
    rsi = t28;

    // 0x1421ee81f: adc si, word ptr [rbp - 0x158]
    rsi = t161;

    // 0x1421ee830: and rax, rbx
    rax = t162;

    // 0x1421ee833: movzx esi, si
    rsi = t163;

    // 0x1421ee836: shl rsi, 0x32
    rsi = t164;

    // 0x1421ee83a: sub rax, rdi
    rax = t165;

    // 0x1421ee83d: add rax, rsi
    rax = t166;

    // 0x1421ee840: sub rax, rdx
    rax = v7270;

    // 0x1421ee843: mov r12, qword ptr [rbp - 0x18]
    r12 = v6761;

    // 0x1421ee84b: add rax, rdx
    rax = v7169;

    // 0x1421ee84e: add rdi, rax
    rdi = v6879;

    // 0x1421ee85f: add rax, rdi
    rax = v7300;

    // 0x1421ee862: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6004;

    // 0x1421ee866: sub rdx, r10
    rdx = t167;

    // 0x1421ee86d: lea rsi, [rdx + r10]
    rsi = v7000;

    // 0x1421ee87b: imul r10, rdi
    r10 = t168;

    // 0x1421ee87f: sub r10, rdx
    r10 = v7357;

    // 0x1421ee882: mov r15, r8
    r15 = v6838;

    // 0x1421ee885: or r15, r12
    r15 = v7286;

    // 0x1421ee88c: add r10, rsi
    r10 = v7353;

    // 0x1421ee88f: mov rdx, r10
    rdx = v7382;

    // 0x1421ee892: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3595;

    // 0x1421ee899: mov r10, qword ptr [rbp - 0x50]
    r10 = v5955;

    // 0x1421ee89d: sub rbx, r10
    rbx = v7392;

    // 0x1421ee8a0: mov sil, byte ptr [rbp - 1]
    rsi = t169;

    // 0x1421ee8aa: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6477;

    // 0x1421ee8b8: mov r12, qword ptr [rbp - 0x148]
    r12 = v3494;

    // 0x1421ee8bf: mov r14, qword ptr [rbp - 0xc8]
    r14 = v6844;

    // 0x1421ee8ea: or rdi, r15
    rdi = v7499;

    // 0x1421ee8ed: imul rbx, rdi
    rbx = v7396;

    // 0x1421ee8f1: add rbx, r10
    rbx = v7508;

    // 0x1421ee906: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3621;

    // 0x1421ee92a: mov r8, qword ptr [rbp - 0x110]
    r8 = v4318;

    // 0x1421ee931: sub rbx, r8
    rbx = t170;

    // 0x1421ee934: imul rbx, qword ptr [rbp - 0x98]
    rbx = t171;

    // 0x1421ee93c: mov r10, qword ptr [rbp - 0x118]
    r10 = v4544;

    // 0x1421ee943: sub r10, rbx
    r10 = t172;

    // 0x1421ee946: imul r10, qword ptr [rbp - 0x78]
    r10 = v7567;

    // 0x1421ee94b: add r8, rbx
    r8 = t173;

    // 0x1421ee94e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4525;

    // 0x1421ee955: sub rcx, rbx
    rcx = t174;

    // 0x1421ee958: add rsi, rcx
    rsi = v7589;

    // 0x1421ee95b: add rdx, rcx
    rdx = v7589;

    // 0x1421ee95e: add rax, rcx
    rax = v7589;

    // 0x1421ee961: add r8, r10
    r8 = t175;

    // 0x1421ee964: sub rsi, r10
    rsi = t176;

    // 0x1421ee967: sub rdx, r10
    rdx = t177;

    // 0x1421ee96a: sub rax, r10
    rax = t178;

    // 0x1421ee96d: mov r11, qword ptr [rbp - 0x10]
    r11 = v6924;

    // 0x1421ee975: add r8, rsi
    r8 = v7621;

    // 0x1421ee978: sub rdx, rsi
    rdx = v7637;

    // 0x1421ee97b: sub rax, rsi
    rax = v7645;

    // 0x1421ee97e: mov r10, qword ptr [rbp - 0x18]
    r10 = v6761;

    // 0x1421ee986: add r8, rdx
    r8 = v7659;

    // 0x1421ee989: sub rax, rdx
    rax = v7675;

    // 0x1421ee98c: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6838;

    // 0x1421ee997: add rax, r8
    rax = v7689;

    // 0x1421ee9a2: mov rax, qword ptr [rbp - 0x168]
    rax = v3623;

    // 0x1421ee9a9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5989;

    // 0x1421ee9ad: sub rcx, rax
    rcx = t179;

    // 0x1421ee9b4: sub r9, rax
    r9 = t180;

    // 0x1421ee9b7: sub r9, rcx
    r9 = v7746;

    // 0x1421ee9be: add r9, rcx
    r9 = v7742;

    // 0x1421ee9c1: add rax, r9
    rax = v7730;

    // 0x1421ee9cb: add r9, rax
    r9 = v7774;

    // 0x1421ee9d6: mov rax, qword ptr [rbp - 0x180]
    rax = v3625;

    // 0x1421ee9dd: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5921;

    // 0x1421ee9e1: sub rax, rcx
    rax = v7813;

    // 0x1421ee9e4: imul rax, rdi
    rax = v7817;

    // 0x1421ee9e8: add rax, rcx
    rax = v7825;

    // 0x1421ee9f3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2914;

    // 0x1421ee9fa: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6245;

    // 0x1421eea01: sub rdx, rcx
    rdx = t181;

    // 0x1421eea08: lea rax, [rdx + rcx]
    rax = v7848;

    // 0x1421eea0c: mov rsi, rdx
    rsi = v7860;

    // 0x1421eea19: imul rcx, rdx
    rcx = t182;

    // 0x1421eea1d: sub rcx, rsi
    rcx = v7870;

    // 0x1421eea24: add rcx, rax
    rcx = v7864;

    // 0x1421eea2f: mov rax, qword ptr [rbp - 0xa0]
    rax = v3638;

    // 0x1421eea36: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5938;

    // 0x1421eea3a: sub rax, rcx
    rax = v7905;

    // 0x1421eea3d: imul rax, rdi
    rax = v7909;

    // 0x1421eea41: add rax, rcx
    rax = v7917;

    // 0x1421eea56: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2794;

    // 0x1421eea5d: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3651;

    // 0x1421eea64: sub rdx, rax
    rdx = t183;

    // 0x1421eea71: add rcx, rdx
    rcx = t184;

    // 0x1421eea74: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7963;

    // 0x1421eea86: add rdx, rcx
    rdx = t185;

    // 0x1421eea9b: add rax, qword ptr [rbp - 0x58]
    rax = t186;

    // 0x1421eeaa3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6555;

    // 0x1421eeaa7: sub rdx, rax
    rdx = v8018;

    // 0x1421eeab4: add rcx, rdx
    rcx = t187;

    // 0x1421eeab7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3543;

    // 0x1421eeabe: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v6534;

    // 0x1421eeac5: add rdi, rdx
    rdi = t188;

    // 0x1421eeac8: add rdi, rax
    rdi = v8042;

    // 0x1421eead5: add rax, rdi
    rax = t189;

    // 0x1421eeadc: add rax, rcx
    rax = v8060;

    // 0x1421eeb1e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3608;

    // 0x1421eeb35: add rcx, rax
    rcx = v8147;

    // 0x1421eeb4a: mov rax, qword ptr [rbp - 0x98]
    rax = v5582;

    // 0x1421eeb51: imul rdx, rax
    rdx = t190;

    // 0x1421eeb5f: add rcx, rdx
    rcx = t191;

    // 0x1421eeb62: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8184;

    // 0x1421eeb71: imul rax, rsi
    rax = t192;

    // 0x1421eeb75: sub rdx, rcx
    rdx = t193;

    // 0x1421eeb78: add rsi, rdx
    rsi = t194;

    // 0x1421eeb80: sub rdx, rsi
    rdx = v8202;

    // 0x1421eeb8d: add r8, rdx
    r8 = t195;

    // 0x1421eeb94: sub rdx, r8
    rdx = v8222;

    // 0x1421eeba1: add r9, rdx
    r9 = t196;

    // 0x1421eeba8: sub rdx, r9
    rdx = v8244;

    // 0x1421eebb5: add r10, rdx
    r10 = t197;

    // 0x1421eebbc: add rax, rdi
    rax = t198;

    // 0x1421eebbf: add rax, rcx
    rax = t199;

    // 0x1421eebc2: add rax, rsi
    rax = v8296;

    // 0x1421eebc5: add rax, r8
    rax = v8304;

    // 0x1421eebc8: add rax, r9
    rax = v8312;

    // 0x1421eebcb: add rax, r10
    rax = v8320;

    // 0x1421eebd8: add rcx, rax
    rcx = t200;

    // 0x1421eebdb: add rcx, r14
    rcx = t201;

    // 0x1421eebe5: pop rbp
    rbp = v2057;

    // 0x1403cf9c3: mov rsp, r12
    rsp = v7424;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7038;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7129;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7331;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7390;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7512;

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
    rax = v7711;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7794;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7829;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7886;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7921;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7985;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403cf9d3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t202;
    *(uint8_t*)0x7fff001fee4e = t203;
    *(uint8_t*)0x7fff001fee4d = t204;
    *(uint8_t*)0x7fff001fee4c = t205;
    *(uint8_t*)0x7fff001fee4b = t206;
    *(uint8_t*)0x7fff001fee4a = t207;
    *(uint8_t*)0x7fff001fee49 = t208;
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
    *(uint8_t*)0x7fff001fee77 = t209;
    *(uint8_t*)0x7fff001fee76 = t210;
    *(uint8_t*)0x7fff001fee75 = t211;
    *(uint8_t*)0x7fff001fee74 = t212;
    *(uint8_t*)0x7fff001fee73 = t213;
    *(uint8_t*)0x7fff001fee72 = t214;
    *(uint8_t*)0x7fff001fee71 = t215;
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
    *(uint8_t*)0x7fff001fee97 = t216;
    *(uint8_t*)0x7fff001fee96 = t217;
    *(uint8_t*)0x7fff001fee95 = t218;
    *(uint8_t*)0x7fff001fee94 = t219;
    *(uint8_t*)0x7fff001fee93 = t220;
    *(uint8_t*)0x7fff001fee92 = t221;
    *(uint8_t*)0x7fff001fee91 = t222;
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
    *(uint8_t*)0x7fff001feecf = t223;
    *(uint8_t*)0x7fff001feece = t224;
    *(uint8_t*)0x7fff001feecd = t225;
    *(uint8_t*)0x7fff001feecc = t226;
    *(uint8_t*)0x7fff001feecb = t227;
    *(uint8_t*)0x7fff001feeca = t228;
    *(uint8_t*)0x7fff001feec9 = t229;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t230;
    *(uint8_t*)0x7fff001fee26 = t231;
    *(uint8_t*)0x7fff001fee25 = t232;
    *(uint8_t*)0x7fff001fee24 = t233;
    *(uint8_t*)0x7fff001fee23 = t234;
    *(uint8_t*)0x7fff001fee22 = t235;
    *(uint8_t*)0x7fff001fee21 = t236;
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
    *(uint8_t*)0x7fff001fef2f = t237;
    *(uint8_t*)0x7fff001fef2e = t238;
    *(uint8_t*)0x7fff001fef2d = t239;
    *(uint8_t*)0x7fff001fef2c = t240;
    *(uint8_t*)0x7fff001fef2b = t241;
    *(uint8_t*)0x7fff001fef2a = t242;
    *(uint8_t*)0x7fff001fef29 = t243;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t244;
    *(uint8_t*)0x7fff001fef3e = t245;
    *(uint8_t*)0x7fff001fef3d = t246;
    *(uint8_t*)0x7fff001fef3c = t247;
    *(uint8_t*)0x7fff001fef3b = t248;
    *(uint8_t*)0x7fff001fef3a = t249;
    *(uint8_t*)0x7fff001fef39 = t250;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t251;
    *(uint8_t*)0x7fff001fef46 = t252;
    *(uint8_t*)0x7fff001fef45 = t253;
    *(uint8_t*)0x7fff001fef44 = t254;
    *(uint8_t*)0x7fff001fef43 = t255;
    *(uint8_t*)0x7fff001fef42 = t256;
    *(uint8_t*)0x7fff001fef41 = t257;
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
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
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
    *(uint8_t*)0x7fff001fef97 = t265;
    *(uint8_t*)0x7fff001fef96 = t266;
    *(uint8_t*)0x7fff001fef95 = t267;
    *(uint8_t*)0x7fff001fef94 = t268;
    *(uint8_t*)0x7fff001fef93 = t269;
    *(uint8_t*)0x7fff001fef92 = t270;
    *(uint8_t*)0x7fff001fef91 = t271;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t272;
    *(uint8_t*)0x7fff001fef9e = t273;
    *(uint8_t*)0x7fff001fef9d = t274;
    *(uint8_t*)0x7fff001fef9c = t275;
    *(uint8_t*)0x7fff001fef9b = t276;
    *(uint8_t*)0x7fff001fef9a = t277;
    *(uint8_t*)0x7fff001fef99 = t278;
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
    *(uint8_t*)0x7fff001fefb7 = t279;
    *(uint8_t*)0x7fff001fefb6 = t280;
    *(uint8_t*)0x7fff001fefb5 = t281;
    *(uint8_t*)0x7fff001fefb4 = t282;
    *(uint8_t*)0x7fff001fefb3 = t283;
    *(uint8_t*)0x7fff001fefb2 = t284;
    *(uint8_t*)0x7fff001fefb1 = t285;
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

    // 0x14042a7e3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400af0f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400af10a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421eda47: push rbp
    *(uint8_t*)0x7fff001fee37 = t258;
    *(uint8_t*)0x7fff001fee36 = t259;
    *(uint8_t*)0x7fff001fee35 = t260;
    *(uint8_t*)0x7fff001fee34 = t261;
    *(uint8_t*)0x7fff001fee33 = t262;
    *(uint8_t*)0x7fff001fee32 = t263;
    *(uint8_t*)0x7fff001fee31 = t264;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421eda69: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd99e66a69d6314c3;

    // 0x1421eda6c: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1421eda7a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfe6c88430a1db173;

    // 0x1421eda7d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1421eda8d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfe6c88430a1db174;

    // 0x1421eda93: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2841;

    // 0x1421edaa3: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb9205838e30104e;

    // 0x1421edaa9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2871;

    // 0x1421edab9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd99e66a69d6314c4;

    // 0x1421edabf: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2901;

    // 0x1421edacb: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t286;
    *(uint8_t*)0x7fff001fed86 = t287;
    *(uint8_t*)0x7fff001fed85 = t288;
    *(uint8_t*)0x7fff001fed84 = t289;
    *(uint8_t*)0x7fff001fed83 = t290;
    *(uint8_t*)0x7fff001fed82 = t291;
    *(uint8_t*)0x7fff001fed81 = t292;
    *(uint64_t*)0x7fff001fed80 = v2914;

    // 0x1421edb09: add edx, ecx
    *(bytes<0>*)<sym> = t293;

    // 0x1421edb10: mov esi, eax
    *(bytes<0>*)<sym> = t294;

    // 0x1421edb12: and esi, ecx
    *(bytes<0>*)<sym> = t295;

    // 0x1421edb14: lea r11d, [rdi + rax]
    *(bytes<0>*)<sym> = t296;

    // 0x1421edb1b: and ebx, ecx
    *(bytes<0>*)<sym> = t297;

    // 0x1421edb20: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = t298;
    *(uint8_t*)0x7fff001feda6 = t299;
    *(uint8_t*)0x7fff001feda5 = t300;
    *(uint8_t*)0x7fff001feda4 = t301;
    *(uint32_t*)0x7fff001feda4 = v3005;

    // 0x1421edb2c: add r11d, r8d
    *(bytes<0>*)<sym> = t302;

    // 0x1421edb2f: and r11d, ecx
    *(bytes<0>*)<sym> = t303;

    // 0x1421edb38: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v2792;

    // 0x1421edb46: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t304;
    *(uint8_t*)0x7fff001fecc6 = t305;
    *(uint8_t*)0x7fff001fecc5 = t306;
    *(uint8_t*)0x7fff001fecc4 = t307;
    *(uint8_t*)0x7fff001fecc3 = t308;
    *(uint8_t*)0x7fff001fecc2 = t309;
    *(uint8_t*)0x7fff001fecc1 = t310;
    *(uint64_t*)0x7fff001fecc0 = v2969;

    // 0x1421edb51: mov ebx, edi
    *(bytes<0>*)<sym> = t311;

    // 0x1421edb53: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t312;
    *(uint8_t*)0x7fff001fecbe = t313;
    *(uint8_t*)0x7fff001fecbd = t314;
    *(uint8_t*)0x7fff001fecbc = t315;
    *(uint8_t*)0x7fff001fecbb = t316;
    *(uint8_t*)0x7fff001fecba = t317;
    *(uint8_t*)0x7fff001fecb9 = t318;
    *(uint64_t*)0x7fff001fecb8 = v3076;

    // 0x1421edb5a: and ebx, ecx
    *(bytes<0>*)<sym> = t319;

    // 0x1421edb64: cmp esi, r10d
    *(bytes<0>*)<sym> = t320;

    // 0x1421edb6a: add r14d, ecx
    *(bytes<0>*)<sym> = t321;

    // 0x1421edb6d: add edi, r14d
    *(bytes<0>*)<sym> = t322;

    // 0x1421edb70: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t323;
    *(uint8_t*)0x7fff001fecd6 = t324;
    *(uint8_t*)0x7fff001fecd5 = t325;
    *(uint8_t*)0x7fff001fecd4 = t326;
    *(uint8_t*)0x7fff001fecd3 = t327;
    *(uint8_t*)0x7fff001fecd2 = t328;
    *(uint8_t*)0x7fff001fecd1 = t329;
    *(uint64_t*)0x7fff001fecd0 = v3125;

    // 0x1421edb79: and esi, r9d
    *(bytes<0>*)<sym> = t330;

    // 0x1421edb7f: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = t331;
    *(uint8_t*)0x7fff001fedaa = t332;
    *(uint8_t*)0x7fff001feda9 = t333;
    *(uint8_t*)0x7fff001feda8 = t334;
    *(uint32_t*)0x7fff001feda8 = v3155;

    // 0x1421edb87: cmp r11d, r8d
    *(bytes<0>*)<sym> = t335;

    // 0x1421edb8e: add edi, esi
    *(bytes<0>*)<sym> = t336;

    // 0x1421edb9a: shl edx, 0xe
    *(bytes<0>*)<sym> = t337;

    // 0x1421edba1: or eax, edx
    *(bytes<0>*)<sym> = t338;

    // 0x1421edbaf: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t339;
    *(uint8_t*)0x7fff001fecde = t340;
    *(uint8_t*)0x7fff001fecdd = t341;
    *(uint8_t*)0x7fff001fecdc = t342;
    *(uint8_t*)0x7fff001fecdb = t343;
    *(uint8_t*)0x7fff001fecda = t344;
    *(uint8_t*)0x7fff001fecd9 = t345;
    *(uint64_t*)0x7fff001fecd8 = v3246;

    // 0x1421edbb8: cmp ebx, r9d
    *(bytes<0>*)<sym> = t346;

    // 0x1421edbc0: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t347;

    // 0x1421edbca: and eax, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x1421edbcc: or eax, edx
    *(bytes<0>*)<sym> = t349;

    // 0x1421edbce: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = t350;
    *(uint8_t*)0x7fff001fedae = t351;
    *(uint8_t*)0x7fff001fedad = t352;
    *(uint8_t*)0x7fff001fedac = t353;
    *(uint32_t*)0x7fff001fedac = v3308;

    // 0x1421edbd6: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t354;

    // 0x1421edbdf: and ecx, esi
    *(bytes<0>*)<sym> = t355;

    // 0x1421edbe1: add ecx, r8d
    *(bytes<0>*)<sym> = t356;

    // 0x1421edbe4: add ecx, eax
    *(bytes<0>*)<sym> = t357;

    // 0x1421edc1e: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x8f;
    *(uint8_t*)0x7fff001fee06 = 0x98;
    *(uint8_t*)0x7fff001fee05 = 0x45;
    *(uint8_t*)0x7fff001fee04 = 0xbe;
    *(uint8_t*)0x7fff001fee03 = 0x9e;
    *(uint8_t*)0x7fff001fee02 = 0x5b;
    *(uint8_t*)0x7fff001fee01 = 0xb3;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x1421edc91: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v3494;

    // 0x1421edc9b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xc4;
    *(uint8_t*)0x7fff001fed8e = 0x2;
    *(uint8_t*)0x7fff001fed8d = 0xaf;
    *(uint8_t*)0x7fff001fed8c = 0xdd;
    *(uint8_t*)0x7fff001fed8b = 0xbe;
    *(uint8_t*)0x7fff001fed8a = 0x42;
    *(uint8_t*)0x7fff001fed89 = 0x8f;
    *(uint64_t*)0x7fff001fed88 = v3543;

    // 0x1421edca6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t358;
    *(uint8_t*)0x7fff001fed0e = t359;
    *(uint8_t*)0x7fff001fed0d = t360;
    *(uint8_t*)0x7fff001fed0c = t361;
    *(uint8_t*)0x7fff001fed0b = t362;
    *(uint8_t*)0x7fff001fed0a = t363;
    *(uint8_t*)0x7fff001fed09 = t364;
    *(uint64_t*)0x7fff001fed08 = v3556;

    // 0x1421edcb1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t365;
    *(uint8_t*)0x7fff001fecfe = t366;
    *(uint8_t*)0x7fff001fecfd = t367;
    *(uint8_t*)0x7fff001fecfc = t368;
    *(uint8_t*)0x7fff001fecfb = t369;
    *(uint8_t*)0x7fff001fecfa = t370;
    *(uint8_t*)0x7fff001fecf9 = t371;
    *(uint64_t*)0x7fff001fecf8 = v3569;

    // 0x1421edcbc: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t372;
    *(uint8_t*)0x7fff001fed06 = t373;
    *(uint8_t*)0x7fff001fed05 = t374;
    *(uint8_t*)0x7fff001fed04 = t375;
    *(uint8_t*)0x7fff001fed03 = t376;
    *(uint8_t*)0x7fff001fed02 = t377;
    *(uint8_t*)0x7fff001fed01 = t378;
    *(uint64_t*)0x7fff001fed00 = v3582;

    // 0x1421edcca: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t379;
    *(uint8_t*)0x7fff001fece6 = t380;
    *(uint8_t*)0x7fff001fece5 = t381;
    *(uint8_t*)0x7fff001fece4 = t382;
    *(uint8_t*)0x7fff001fece3 = t383;
    *(uint8_t*)0x7fff001fece2 = t384;
    *(uint8_t*)0x7fff001fece1 = t385;
    *(uint64_t*)0x7fff001fece0 = v3595;

    // 0x1421edcd8: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3608;

    // 0x1421edcf4: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t386;
    *(uint8_t*)0x7fff001fecb6 = t387;
    *(uint8_t*)0x7fff001fecb5 = t388;
    *(uint8_t*)0x7fff001fecb4 = t389;
    *(uint8_t*)0x7fff001fecb3 = t390;
    *(uint8_t*)0x7fff001fecb2 = t391;
    *(uint8_t*)0x7fff001fecb1 = t392;
    *(uint64_t*)0x7fff001fecb0 = v3625;

    // 0x1421edd02: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t393;
    *(uint8_t*)0x7fff001fed96 = t394;
    *(uint8_t*)0x7fff001fed95 = t395;
    *(uint8_t*)0x7fff001fed94 = t396;
    *(uint8_t*)0x7fff001fed93 = t397;
    *(uint8_t*)0x7fff001fed92 = t398;
    *(uint8_t*)0x7fff001fed91 = t399;
    *(uint64_t*)0x7fff001fed90 = v3638;

    // 0x1421edd10: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t400;
    *(uint8_t*)0x7fff001fecae = t401;
    *(uint8_t*)0x7fff001fecad = t402;
    *(uint8_t*)0x7fff001fecac = t403;
    *(uint8_t*)0x7fff001fecab = t404;
    *(uint8_t*)0x7fff001fecaa = t405;
    *(uint8_t*)0x7fff001feca9 = t406;
    *(uint64_t*)0x7fff001feca8 = v3651;

    // 0x1421edd20: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3673;

    // 0x1421edd53: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3755;

    // 0x1421edd61: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3621;

    // 0x1421edd78: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t407;
    *(uint8_t*)0x7fff001fecce = t408;
    *(uint8_t*)0x7fff001feccd = t409;
    *(uint8_t*)0x7fff001feccc = t410;
    *(uint8_t*)0x7fff001feccb = t411;
    *(uint8_t*)0x7fff001fecca = t412;
    *(uint8_t*)0x7fff001fecc9 = t413;
    *(uint64_t*)0x7fff001fecc8 = v3623;

    // 0x1421edda8: lea r10d, [rax + r9]
    *(bytes<0>*)<sym> = t414;

    // 0x1421eddca: mov edi, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x1421eddcc: and edi, esi
    *(bytes<0>*)<sym> = t416;

    // 0x1421eddce: and r9d, esi
    *(bytes<0>*)<sym> = t417;

    // 0x1421eddd1: and r10d, esi
    *(bytes<0>*)<sym> = t417;

    // 0x1421edde2: lea r11d, [r8 + r15]
    *(bytes<0>*)<sym> = t418;

    // 0x1421edde6: and r15d, esi
    *(bytes<0>*)<sym> = t419;

    // 0x1421eddeb: cmp edi, r9d
    *(bytes<0>*)<sym> = t420;

    // 0x1421eddf3: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421eddfa: add r11d, ebx
    *(bytes<0>*)<sym> = t421;

    // 0x1421ede00: and r13d, esi
    *(bytes<0>*)<sym> = t422;

    // 0x1421ede09: and esi, r11d
    *(bytes<0>*)<sym> = t423;

    // 0x1421ede2a: cmp r15d, r13d
    *(bytes<0>*)<sym> = t424;

    // 0x1421ede30: add r8d, ebx
    *(bytes<0>*)<sym> = t425;

    // 0x1421ede36: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t426;

    // 0x1421ede41: and r15d, ebx
    *(bytes<0>*)<sym> = t427;

    // 0x1421ede44: or r15d, ecx
    *(bytes<0>*)<sym> = t428;

    // 0x1421ede49: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421ede55: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421ede65: add r9d, r11d
    *(bytes<0>*)<sym> = t429;

    // 0x1421ede68: add r9d, r15d
    *(bytes<0>*)<sym> = t430;

    // 0x1421edf07: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421edf10: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421edf49: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t431;
    *(uint8_t*)0x7fff001fed16 = t432;
    *(uint8_t*)0x7fff001fed15 = t433;
    *(uint8_t*)0x7fff001fed14 = t434;
    *(uint8_t*)0x7fff001fed13 = t435;
    *(uint8_t*)0x7fff001fed12 = t436;
    *(uint8_t*)0x7fff001fed11 = t437;
    *(uint64_t*)0x7fff001fed10 = v4525;

    // 0x1421edf53: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t438;
    *(uint8_t*)0x7fff001fed1e = t439;
    *(uint8_t*)0x7fff001fed1d = t440;
    *(uint8_t*)0x7fff001fed1c = t441;
    *(uint8_t*)0x7fff001fed1b = t442;
    *(uint8_t*)0x7fff001fed1a = t443;
    *(uint8_t*)0x7fff001fed19 = t444;
    *(uint64_t*)0x7fff001fed18 = v4544;

    // 0x1421edf5a: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t445;
    *(uint8_t*)0x7fff001fed26 = t446;
    *(uint8_t*)0x7fff001fed25 = t447;
    *(uint8_t*)0x7fff001fed24 = t448;
    *(uint8_t*)0x7fff001fed23 = t449;
    *(uint8_t*)0x7fff001fed22 = t450;
    *(uint8_t*)0x7fff001fed21 = t451;
    *(uint64_t*)0x7fff001fed20 = v4318;

    // 0x1421edfe4: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4735;

    // 0x1421ee012: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4795;

    // 0x1421ee040: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4855;

    // 0x1421ee06e: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4915;

    // 0x1421ee09c: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4975;

    // 0x1421ee0ca: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5035;

    // 0x1421ee14b: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5184;

    // 0x1421ee1b1: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t452;
    *(uint8_t*)0x7fff001fedf6 = t453;
    *(uint8_t*)0x7fff001fedf5 = t454;
    *(uint8_t*)0x7fff001fedf4 = t455;
    *(uint8_t*)0x7fff001fedf3 = t456;
    *(uint8_t*)0x7fff001fedf2 = t457;
    *(uint8_t*)0x7fff001fedf1 = t458;
    *(uint64_t*)0x7fff001fedf0 = v5316;

    // 0x1421ee1d7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5367;

    // 0x1421ee25f: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001ff00f = t459;
    *(uint8_t*)0x7fff001ff00e = t460;
    *(uint8_t*)0x7fff001ff00d = t461;
    *(uint8_t*)0x7fff001ff00c = t462;
    *(uint8_t*)0x7fff001ff00b = t463;
    *(uint8_t*)0x7fff001ff00a = t464;
    *(uint8_t*)0x7fff001ff009 = t465;
    *(uint64_t*)0x7fff001ff008 = v4667;

    // 0x1421ee279: cmp r10, rax
    *(bytes<0>*)<sym> = t466;

    // 0x1421ee27f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5564;

    // 0x1421ee290: and r11d, edx
    *(bytes<0>*)<sym> = t467;

    // 0x1421ee293: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t468;
    *(uint8_t*)0x7fff001fed9e = t469;
    *(uint8_t*)0x7fff001fed9d = t470;
    *(uint8_t*)0x7fff001fed9c = t471;
    *(uint8_t*)0x7fff001fed9b = t472;
    *(uint8_t*)0x7fff001fed9a = t473;
    *(uint8_t*)0x7fff001fed99 = t474;
    *(uint64_t*)0x7fff001fed98 = v5582;

    // 0x1421ee34e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5795;

    // 0x1421ee3a5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc2da57d16c5a0869;

    // 0x1421ee3cc: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5921;

    // 0x1421ee3e2: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5938;

    // 0x1421ee3f8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5955;

    // 0x1421ee40e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5972;

    // 0x1421ee427: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5989;

    // 0x1421ee439: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6004;

    // 0x1421ee54d: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x26;

    // 0x1421ee569: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6355;

    // 0x1421ee574: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xef;
    *(uint8_t*)0x7fff001fed56 = 0xfa;
    *(uint8_t*)0x7fff001fed55 = 0xb7;
    *(uint8_t*)0x7fff001fed54 = 0xbe;
    *(uint8_t*)0x7fff001fed53 = 0x77;
    *(uint8_t*)0x7fff001fed52 = 0xf7;
    *(uint8_t*)0x7fff001fed51 = 0x4e;
    *(uint64_t*)0x7fff001fed50 = v6372;

    // 0x1421ee58c: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6245;

    // 0x1421ee5c7: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x11;
    *(uint8_t*)0x7fff001fed5e = 0x69;
    *(uint8_t*)0x7fff001fed5d = 0xf4;
    *(uint8_t*)0x7fff001fed5c = 0xe5;
    *(uint8_t*)0x7fff001fed5b = 0xc1;
    *(uint8_t*)0x7fff001fed5a = 0xb6;
    *(uint8_t*)0x7fff001fed59 = 0xf6;
    *(uint64_t*)0x7fff001fed58 = v6477;

    // 0x1421ee5e8: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6160;

    // 0x1421ee5f3: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t475;
    *(uint8_t*)0x7fff001fed66 = t476;
    *(uint8_t*)0x7fff001fed65 = t477;
    *(uint8_t*)0x7fff001fed64 = t478;
    *(uint8_t*)0x7fff001fed63 = t479;
    *(uint8_t*)0x7fff001fed62 = t480;
    *(uint8_t*)0x7fff001fed61 = t481;
    *(uint64_t*)0x7fff001fed60 = v6534;

    // 0x1421ee600: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t482;
    *(uint8_t*)0x7fff001fedf6 = t483;
    *(uint8_t*)0x7fff001fedf5 = t484;
    *(uint8_t*)0x7fff001fedf4 = t485;
    *(uint8_t*)0x7fff001fedf3 = t486;
    *(uint8_t*)0x7fff001fedf2 = t487;
    *(uint8_t*)0x7fff001fedf1 = t488;
    *(uint64_t*)0x7fff001fedf0 = v6555;

    // 0x1421ee623: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t489;
    *(uint8_t*)0x7fff001fedde = t490;
    *(uint8_t*)0x7fff001feddd = t491;
    *(uint8_t*)0x7fff001feddc = t492;
    *(uint8_t*)0x7fff001feddb = t493;
    *(uint8_t*)0x7fff001fedda = t494;
    *(uint8_t*)0x7fff001fedd9 = t495;
    *(uint64_t*)0x7fff001fedd8 = v6590;

    // 0x1421ee680: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6611;

    // 0x1421ee6ae: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6761;

    // 0x1421ee6e6: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t496;
    *(uint8_t*)0x7fff001fed6e = t497;
    *(uint8_t*)0x7fff001fed6d = t498;
    *(uint8_t*)0x7fff001fed6c = t499;
    *(uint8_t*)0x7fff001fed6b = t500;
    *(uint8_t*)0x7fff001fed6a = t501;
    *(uint8_t*)0x7fff001fed69 = t502;
    *(uint64_t*)0x7fff001fed68 = v6844;

    // 0x1421ee716: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6893;

    // 0x1421ee728: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6924;

    // 0x1421ee7c7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7107;

    // 0x1421ee7d9: add eax, edi
    *(bytes<0>*)<sym> = t503;

    // 0x1421ee7db: add eax, 8
    *(bytes<0>*)<sym> = t504;

    // 0x1421ee7f5: and eax, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x1421ee7f7: cmp eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t506;

    // 0x1421ee804: adc esi, dword ptr [rbp - 0x178]
    *(bytes<0>*)<sym> = t507;

    // 0x1421ee80a: and ebx, esi
    *(bytes<0>*)<sym> = t508;

    // 0x1421ee813: cmp ebx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t509;

    // 0x1421ee833: movzx esi, si
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x1421ee854: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6838;

    // 0x1421ee8c6: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t512;
    *(uint8_t*)0x7fff001fee46 = t513;
    *(uint8_t*)0x7fff001fee45 = t514;
    *(uint8_t*)0x7fff001fee44 = t515;
    *(uint8_t*)0x7fff001fee43 = t516;
    *(uint8_t*)0x7fff001fee42 = t517;
    *(uint8_t*)0x7fff001fee41 = t518;
    *(uint64_t*)0x7fff001fee40 = v7426;

    // 0x1421ee8ca: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t519;
    *(uint8_t*)0x7fff001fee4e = t520;
    *(uint8_t*)0x7fff001fee4d = t521;
    *(uint8_t*)0x7fff001fee4c = t522;
    *(uint8_t*)0x7fff001fee4b = t523;
    *(uint8_t*)0x7fff001fee4a = t524;
    *(uint8_t*)0x7fff001fee49 = t525;
    *(uint64_t*)0x7fff001fee48 = v7038;

    // 0x1421ee8cf: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t526;
    *(uint8_t*)0x7fff001fee76 = t527;
    *(uint8_t*)0x7fff001fee75 = t528;
    *(uint8_t*)0x7fff001fee74 = t529;
    *(uint8_t*)0x7fff001fee73 = t530;
    *(uint8_t*)0x7fff001fee72 = t531;
    *(uint8_t*)0x7fff001fee71 = t532;
    *(uint64_t*)0x7fff001fee70 = v7129;

    // 0x1421ee8d4: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7331;

    // 0x1421ee8d9: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t533;
    *(uint8_t*)0x7fff001fee96 = t534;
    *(uint8_t*)0x7fff001fee95 = t535;
    *(uint8_t*)0x7fff001fee94 = t536;
    *(uint8_t*)0x7fff001fee93 = t537;
    *(uint8_t*)0x7fff001fee92 = t538;
    *(uint8_t*)0x7fff001fee91 = t539;
    *(uint64_t*)0x7fff001fee90 = v7390;

    // 0x1421ee8f4: mov qword ptr [r12 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t540;
    *(uint8_t*)0x7fff001feece = t541;
    *(uint8_t*)0x7fff001feecd = t542;
    *(uint8_t*)0x7fff001feecc = t543;
    *(uint8_t*)0x7fff001feecb = t544;
    *(uint8_t*)0x7fff001feeca = t545;
    *(uint8_t*)0x7fff001feec9 = t546;
    *(uint64_t*)0x7fff001feec8 = v7512;

    // 0x1421ee99a: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t547;
    *(uint8_t*)0x7fff001fef36 = t548;
    *(uint8_t*)0x7fff001fef35 = t549;
    *(uint8_t*)0x7fff001fef34 = t550;
    *(uint8_t*)0x7fff001fef33 = t551;
    *(uint8_t*)0x7fff001fef32 = t552;
    *(uint8_t*)0x7fff001fef31 = t553;
    *(uint64_t*)0x7fff001fef30 = v7711;

    // 0x1421ee9ce: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t554;
    *(uint8_t*)0x7fff001fef3e = t555;
    *(uint8_t*)0x7fff001fef3d = t556;
    *(uint8_t*)0x7fff001fef3c = t557;
    *(uint8_t*)0x7fff001fef3b = t558;
    *(uint8_t*)0x7fff001fef3a = t559;
    *(uint8_t*)0x7fff001fef39 = t560;
    *(uint64_t*)0x7fff001fef38 = v7794;

    // 0x1421ee9eb: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t561;
    *(uint8_t*)0x7fff001fef66 = t562;
    *(uint8_t*)0x7fff001fef65 = t563;
    *(uint8_t*)0x7fff001fef64 = t564;
    *(uint8_t*)0x7fff001fef63 = t565;
    *(uint8_t*)0x7fff001fef62 = t566;
    *(uint8_t*)0x7fff001fef61 = t567;
    *(uint64_t*)0x7fff001fef60 = v7829;

    // 0x1421eea27: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t568;
    *(uint8_t*)0x7fff001fef96 = t569;
    *(uint8_t*)0x7fff001fef95 = t570;
    *(uint8_t*)0x7fff001fef94 = t571;
    *(uint8_t*)0x7fff001fef93 = t572;
    *(uint8_t*)0x7fff001fef92 = t573;
    *(uint8_t*)0x7fff001fef91 = t574;
    *(uint64_t*)0x7fff001fef90 = v7886;

    // 0x1421eea44: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t575;
    *(uint8_t*)0x7fff001fef9e = t576;
    *(uint8_t*)0x7fff001fef9d = t577;
    *(uint8_t*)0x7fff001fef9c = t578;
    *(uint8_t*)0x7fff001fef9b = t579;
    *(uint8_t*)0x7fff001fef9a = t580;
    *(uint8_t*)0x7fff001fef99 = t581;
    *(uint64_t*)0x7fff001fef98 = v7921;

    // 0x1421eea89: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t582;
    *(uint8_t*)0x7fff001fefb6 = t583;
    *(uint8_t*)0x7fff001fefb5 = t584;
    *(uint8_t*)0x7fff001fefb4 = t585;
    *(uint8_t*)0x7fff001fefb3 = t586;
    *(uint8_t*)0x7fff001fefb2 = t587;
    *(uint8_t*)0x7fff001fefb1 = t588;
    *(uint64_t*)0x7fff001fefb0 = v7985;

    // 0x1421eeadf: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t589;
    *(uint8_t*)0x7fff001fefde = t590;
    *(uint8_t*)0x7fff001fefdd = t591;
    *(uint8_t*)0x7fff001fefdc = t592;
    *(uint8_t*)0x7fff001fefdb = t593;
    *(uint8_t*)0x7fff001fefda = t594;
    *(uint8_t*)0x7fff001fefd9 = t595;
    *(uint64_t*)0x7fff001fefd8 = v8072;

    // 0x1421eeb01: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xd7;
    *(uint8_t*)0x7fff001fefe6 = 0xe7;
    *(uint8_t*)0x7fff001fefe5 = 0x54;
    *(uint8_t*)0x7fff001fefe4 = 0x6f;
    *(uint8_t*)0x7fff001fefe3 = 0x74;
    *(uint8_t*)0x7fff001fefe2 = 0xed;
    *(uint8_t*)0x7fff001fefe1 = 0xe2;
    *(uint64_t*)0x7fff001fefe0 = v8102;

    // 0x1421eeb38: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x39;
    *(uint8_t*)0x7fff001fefe9 = 0xb2;
    *(uint64_t*)0x7fff001fefe8 = v8155;

    // 0x1403cf9c6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x1403cf9cb;

    // 0x1403cf9d3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x1403cf9d7;

    // 0x722a86cd38657335: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t596;
    *(uint8_t*)0x722a86cd38657335 = t596;

    // 0x722a86cd38657337: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t597;
    *(uint8_t*)0x722a86cd38657335 = t597;

    // 0x722a86cd38657339: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t598;
    *(uint8_t*)0x722a86cd38657335 = t598;

    // 0x722a86cd3865733b: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t599;
    *(uint8_t*)0x722a86cd38657335 = t599;

    // 0x722a86cd3865733d: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t600;
    *(uint8_t*)0x722a86cd38657335 = t600;

    // 0x722a86cd3865733f: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t601;
    *(uint8_t*)0x722a86cd38657335 = t601;

    // 0x722a86cd38657341: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t602;
    *(uint8_t*)0x722a86cd38657335 = t602;

    // 0x722a86cd38657343: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t603;
    *(uint8_t*)0x722a86cd38657335 = t603;

    // 0x722a86cd38657345: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t604;
    *(uint8_t*)0x722a86cd38657335 = t604;

    // 0x722a86cd38657347: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t605;
    *(uint8_t*)0x722a86cd38657335 = t605;

    // 0x722a86cd38657349: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t606;
    *(uint8_t*)0x722a86cd38657335 = t606;

    // 0x722a86cd3865734b: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t607;
    *(uint8_t*)0x722a86cd38657335 = t607;

    // 0x722a86cd3865734d: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t608;
    *(uint8_t*)0x722a86cd38657335 = t608;

    // 0x722a86cd3865734f: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t609;
    *(uint8_t*)0x722a86cd38657335 = t609;

    // 0x722a86cd38657351: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t610;
    *(uint8_t*)0x722a86cd38657335 = t610;

    // 0x722a86cd38657353: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t611;
    *(uint8_t*)0x722a86cd38657335 = t611;

    // 0x722a86cd38657355: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t612;
    *(uint8_t*)0x722a86cd38657335 = t612;

    // 0x722a86cd38657357: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t613;
    *(uint8_t*)0x722a86cd38657335 = t613;

    // 0x722a86cd38657359: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t614;
    *(uint8_t*)0x722a86cd38657335 = t614;

    // 0x722a86cd3865735b: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t615;
    *(uint8_t*)0x722a86cd38657335 = t615;

    // 0x722a86cd3865735d: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t616;
    *(uint8_t*)0x722a86cd38657335 = t616;

    // 0x722a86cd3865735f: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t617;
    *(uint8_t*)0x722a86cd38657335 = t617;

    // 0x722a86cd38657361: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t618;
    *(uint8_t*)0x722a86cd38657335 = t618;

    // 0x722a86cd38657363: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t619;
    *(uint8_t*)0x722a86cd38657335 = t619;

    // 0x722a86cd38657365: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t620;
    *(uint8_t*)0x722a86cd38657335 = t620;

    // 0x722a86cd38657367: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t621;
    *(uint8_t*)0x722a86cd38657335 = t621;

    // 0x722a86cd38657369: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t622;
    *(uint8_t*)0x722a86cd38657335 = t622;

    // 0x722a86cd3865736b: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t623;
    *(uint8_t*)0x722a86cd38657335 = t623;

    // 0x722a86cd3865736d: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t624;
    *(uint8_t*)0x722a86cd38657335 = t624;

    // 0x722a86cd3865736f: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t625;
    *(uint8_t*)0x722a86cd38657335 = t625;

    // 0x722a86cd38657371: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t626;
    *(uint8_t*)0x722a86cd38657335 = t626;

    // 0x722a86cd38657373: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t627;
    *(uint8_t*)0x722a86cd38657335 = t627;

    // 0x722a86cd38657375: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t628;
    *(uint8_t*)0x722a86cd38657335 = t628;

    // 0x722a86cd38657377: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t629;
    *(uint8_t*)0x722a86cd38657335 = t629;

    // 0x722a86cd38657379: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t630;
    *(uint8_t*)0x722a86cd38657335 = t630;

    // 0x722a86cd3865737b: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t631;
    *(uint8_t*)0x722a86cd38657335 = t631;

    // 0x722a86cd3865737d: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t632;
    *(uint8_t*)0x722a86cd38657335 = t632;

    // 0x722a86cd3865737f: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t633;
    *(uint8_t*)0x722a86cd38657335 = t633;

    // 0x722a86cd38657381: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t634;
    *(uint8_t*)0x722a86cd38657335 = t634;

    // 0x722a86cd38657383: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t635;
    *(uint8_t*)0x722a86cd38657335 = t635;

    // 0x722a86cd38657385: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t636;
    *(uint8_t*)0x722a86cd38657335 = t636;

    // 0x722a86cd38657387: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t637;
    *(uint8_t*)0x722a86cd38657335 = t637;

    // 0x722a86cd38657389: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t638;
    *(uint8_t*)0x722a86cd38657335 = t638;
```
