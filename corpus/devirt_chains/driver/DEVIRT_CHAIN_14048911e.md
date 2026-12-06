# Devirtualized pseudocode — chain driver_14048911e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048911e` |
| seed | `0x9d0f90b62f39b186` |
| insns_emulated | `4000` |
| expected_insns | `3377` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cdf54` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3084 |
| raw mem_writes | 3755 |
| stmts after lifting | 5861 |
| constant-only writes before fold | 3974 |
| constant-only writes after fold  | 3974 |
| byte-stores coalesced | 362 |
| stmts killed by DCE | 2997 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.82 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cdf56
```

## CSE common sub-expressions

```
    t1 = (v2798 - v2792)
    t2 = (v3362 - v3271)
    t3 = (v3376 + v3366)
    t4 = (v3392 - v3271)
    t5 = (v3376 + v3394)
    t6 = (v3402 - v3386)
    t7 = (v3353 + v3271)
    t8 = (v3418 + v3386)
    t9 = (v3472 + v3366)
   t10 = (v3472 + v3394)
   t11 = (v3486 - v3482)
   t12 = (v3463 + v3271)
   t13 = (v3502 + v3482)
   t14 = (v3556 + v3366)
   t15 = (v3556 + v3394)
   t16 = (v3570 - v3566)
   t17 = (v3547 + v3271)
   t18 = (v3586 + v3566)
   t19 = (v3640 + v3366)
   t20 = (v3640 + v3394)
   t21 = (v3650 - v3658)
   t22 = (v3631 + v3271)
   t23 = (v3670 + v3658)
   t24 = (v4260 - v3271)
   t25 = (v4273 - v4100)
   t26 = (v4281 + v4256)
   t27 = (v4100 + v3271)
   t28 = (v3366 - v4309)
   t29 = (v4324 + v4316)
   t30 = (v4752 - v4771)
   t31 = (v4773 - v4309)
   t32 = (v4781 - v4363)
   t33 = (v4797 + v4789)
   t34 = (v4309 + v4771)
   t35 = (v4807 + v4363)
   t36 = (v9283 >> 0x2)
   t37 = zext<?>(v9292)
   t38 = (v9293 * v9275)
   t39 = zext<?>(v9323)
   t40 = zext<?>(v9376)
   t41 = zext<?>(v9379)
   t42 = zext<?>(v9418)
   t43 = zext<?>(v9432)
   t44 = zext<?>(v9495)
   t45 = zext<?>(v9498)
   t46 = zext<?>(v9513)
   t47 = zext<?>(v9523)
   t48 = zext<?>(v9537)
   t49 = zext<?>(v9545)
   t50 = zext<?>(v9556)
   t51 = zext<?>(v9565)
   t52 = zext<?>(v9573)
   t53 = concat(extract<63:16>(v9456), (extract<15:0>(v9379) + zext<?>(v9584)))
   t54 = zext<?>(v9622)
   t55 = zext<?>(v9631)
   t56 = zext<?>(v9640)
   t57 = zext<?>(v9643)
   t58 = zext<?>(v9651)
   t59 = concat(0x0, (((~(v9668) & ~(v9672)) == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v9684)
   t61 = concat(extract<63:16>(v9456), ((extract<15:0>(v9379) + zext<?>(v9584)) + zext<?>(v9678)))
   t62 = zext<?>(v9695)
   t63 = zext<?>(v9704)
   t64 = zext<?>(v9712)
   t65 = zext<?>(v9715)
   t66 = zext<?>(v9724)
   t67 = zext<?>(v9861)
   t68 = zext<?>(v9878)
   t69 = zext<?>(v11034)
   t70 = zext<?>(v11224)
   t71 = zext<?>(v11232)
   t72 = zext<?>(v11245)
   t73 = zext<?>(v11256)
   t74 = zext<?>(v11441)
   t75 = zext<?>(v11488)
   t76 = zext<?>(v11507)
   t77 = concat(extract<63:16>(v12573), (extract<15:0>(v9379) + zext<?>(v12585)))
   t78 = zext<?>(v12758)
   t79 = zext<?>(v12805)
   t80 = zext<?>(v12824)
   t81 = zext<?>(v12832)
   t82 = zext<?>(v12835)
   t83 = concat(extract<63:16>(v12836), (extract<15:0>(v12835) + zext<?>(v12847)))
   t84 = concat(extract<63:16>(v12793), ((extract<15:0>(v9379) + zext<?>(v12585)) + zext<?>(v12865)))
   t85 = zext<?>(v12879)
   t86 = zext<?>(v13160)
   t87 = (v13646 - v13639)
   t88 = (v13656 + v13648)
   t89 = zext<?>(v13684)
   t90 = (v13741 + v13778)
   t91 = (v13976 * v13982)
   t92 = (v13984 + v13966)
   t93 = (v13978 + v13998)
   t94 = (v13972 - v13998)
   t95 = (v13966 - v13998)
   t96 = (v14035 + v14018)
   t97 = (v14065 + v14057)
   t98 = (v14018 + v13982)
   t99 = zext<?>(v14193)
  t100 = zext<?>(v14222)
  t101 = zext<?>(v14230)
  t102 = (v14212 + v14239)
  t103 = (v14243 - v14231)
  t104 = concat(0x0, ((v14262 == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, (((~(v14279) & ~(v14283)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v14295)
  t107 = zext<?>(v14312)
  t108 = (v14313 << 0x26)
  t109 = (v14245 & v13948)
  t110 = (v14328 | v14321)
  t111 = (v14374 * v14335)
  t112 = (v14380 * v14335)
  t113 = (v14335 * v14386)
  t114 = (v14386 * v14392)
  t115 = (v14394 + v14376)
  t116 = (v14388 + v14406)
  t117 = (v14382 - v14406)
  t118 = (v14376 - v14406)
  t119 = (v14513 * v14392)
  t120 = (v14519 * v14392)
  t121 = (v14515 + v14505)
  t122 = (v14521 + v14505)
  t123 = (v15074 - v15067)
  t124 = (v15084 + v15076)
  t125 = (v15100 + v15094)
  t126 = (v16215 * v15539)
  t127 = (v16221 >> 0x22)
  t128 = zext<?>(v16251)
  t129 = (v16260 & v16262)
  t130 = (v16271 - v16230)
  t131 = (v16273 & v16262)
  t132 = zext<?>(v16296)
  t133 = zext<?>(v16307)
  t134 = zext<?>(v16315)
  t135 = (v16217 >> 0x3f)
  t136 = zext<?>(v16330)
  t137 = concat(extract<63:8>(v16331), (extract<7:0>(v16323) ^ extract<7:0>(v16315)))
  t138 = concat(extract<63:8>(v16331), ((extract<7:0>(v16323) ^ extract<7:0>(v16315)) & extract<7:0>(v16323)))
  t139 = concat(extract<63:8>(v16331), (((extract<7:0>(v16323) ^ extract<7:0>(v16315)) & extract<7:0>(v16323)) ^ extract<7:0>(v16315)))
  t140 = (v16297 << 0x22)
  t141 = (v16354 | v16281)
  t142 = (v16370 ^ v16368)
  t143 = (v16372 * v16368)
  t144 = (v16383 >> 0x3c)
  t145 = (v16392 >> 0x20)
  t146 = (v16394 >> (zext<64>(extract<7:0>(v16385)) & 0x3f))
  t147 = (v16410 ^ v16408)
  t148 = (v16412 * v16408)
  t149 = (v16423 >> 0x3c)
  t150 = (v16432 >> 0x20)
  t151 = (v16434 >> (zext<64>(extract<7:0>(v16425)) & 0x3f))
  t152 = (v16401 ^ v16379)
  t153 = (v16448 * v16368)
  t154 = (v16441 ^ v16419)
  t155 = (v16459 * v16408)
  t156 = (v16466 ^ v16455)
  t157 = (v16477 ^ v16470)
  t158 = (v16488 ^ v16486)
  t159 = (v16490 * v16486)
  t160 = (v16501 >> 0x3c)
  t161 = (v16510 >> 0x20)
  t162 = (v16512 >> (zext<64>(extract<7:0>(v16503)) & 0x3f))
  t163 = (v16519 ^ v16497)
  t164 = (v16526 * v16486)
  t165 = (v16533 ^ v16455)
  t166 = (v16544 ^ v16537)
  t167 = (v16546 | v16479)
  t168 = (v16361 ^ v16560)
  t169 = (v16562 * v16560)
  t170 = (v16573 >> 0x3c)
  t171 = (v16582 >> 0x20)
  t172 = (v16584 >> (zext<64>(extract<7:0>(v16575)) & 0x3f))
  t173 = (v16591 ^ v16569)
  t174 = (v16598 * v16560)
  t175 = (v16605 ^ v16455)
  t176 = (v16616 ^ v16609)
  t177 = (v16618 | v16553)
  t178 = concat(extract<63:8>(v16331), ~((((extract<7:0>(v16323) ^ extract<7:0>(v16315)) & extract<7:0>(v16323)) ^ extract<7:0>(v16315))))
  t179 = concat(extract<63:8>(v16625), ((v16630 == 0) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v16625), (((v16630 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v16323) ^ extract<7:0>(v16315)) & extract<7:0>(v16323)) ^ extract<7:0>(v16315)))))
  t181 = zext<?>(v16643)
  t182 = concat(extract<63:8>(v16644), (extract<7:0>(v16323) ^ (((v16630 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v16323) ^ extract<7:0>(v16315)) & extract<7:0>(v16323)) ^ extract<7:0>(v16315))))))
  t183 = concat(extract<63:8>(v16644), ((extract<7:0>(v16323) ^ (((v16630 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v16323) ^ extract<7:0>(v16315)) & extract<7:0>(v16323)) ^ extract<7:0>(v16315))))) & extract<7:0>(v16323)))
  t184 = concat(extract<63:8>(v16644), (((extract<7:0>(v16323) ^ (((v16630 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v16323) ^ extract<7:0>(v16315)) & extract<7:0>(v16323)) ^ extract<7:0>(v16315))))) & extract<7:0>(v16323)) ^ (((v16630 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v16323) ^ extract<7:0>(v16315)) & extract<7:0>(v16323)) ^ extract<7:0>(v16315))))))
  t185 = zext<?>(v16694)
  t186 = (v16201 * v16695)
  t187 = (v16678 + v16708)
  t188 = concat(extract<63:8>(v18873), 0x0)
  t189 = (v19109 * v19092)
  t190 = (v19094 * v19115)
  t191 = (v19111 + v19119)
  t192 = (v19141 * v19137)
  t193 = (v19143 + v19135)
  t194 = (v19135 * v19155)
  t195 = (v19163 * v19137)
  t196 = (v19180 * v19182)
  t197 = (v19184 - v19188)
  t198 = (v19182 - v19202)
  t199 = (v19222 - v19202)
  t200 = (v19244 - v19240)
  t201 = (v19161 + v19165)
  t202 = (v19316 + v19240)
  t203 = (v19342 * v19349)
  t204 = (v19117 * v19355)
  t205 = (v19357 + v19351)
  t206 = (v19369 * v19355)
  t207 = (v19371 + v19119)
  t208 = (v19361 + v19131)
  t209 = (v19375 - v19131)
  t210 = (v19500 - v19188)
  t211 = (v19502 + v19493)
  t212 = (v19485 - v19188)
  t213 = (v19524 - v19520)
  t214 = (v19540 + v19532)
  t215 = (v19188 + v19556)
  t216 = -(v19556)
  t217 = concat(extract<63:8>(v19954), 0x1)
  t218 = concat(extract<63:8>(v19954), 0x0)
  t219 = (v20147 * v20149)
  t220 = (v20151 - v20155)
  t221 = (v20149 - v20171)
  t222 = (v20618 - v20271)
  t223 = (v20982 * v20980)
  t224 = (v20988 >> 0x20)
  t225 = (v20997 >> 0x3c)
  t226 = (v20990 >> (zext<64>(extract<7:0>(v20999)) & 0x3f))
  t227 = (v21006 ^ v20984)
  t228 = (v21013 * v20980)
  t229 = (v21020 ^ v20978)
  t230 = (v21031 * v21024)
  t231 = (v21037 ^ v20978)
  t232 = (v21039 ^ v21033)
  t233 = (v21053 * v21024)
  t234 = (v21059 ^ v21055)
  t235 = (v21068 * v21024)
  t236 = (v21074 - v21070)
  t237 = extract<63:56>(v2048)
  t238 = extract<55:48>(v2048)
  t239 = extract<47:40>(v2048)
  t240 = extract<39:32>(v2048)
  t241 = extract<31:24>(v2048)
  t242 = extract<23:16>(v2048)
  t243 = extract<15:8>(v2048)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2054)
  t252 = extract<55:48>(v2054)
  t253 = extract<47:40>(v2054)
  t254 = extract<39:32>(v2054)
  t255 = extract<31:24>(v2054)
  t256 = extract<23:16>(v2054)
  t257 = extract<15:8>(v2054)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2056)
  t266 = extract<55:48>(v2056)
  t267 = extract<47:40>(v2056)
  t268 = extract<39:32>(v2056)
  t269 = extract<31:24>(v2056)
  t270 = extract<23:16>(v2056)
  t271 = extract<15:8>(v2056)
  t272 = extract<63:56>(v2051)
  t273 = extract<55:48>(v2051)
  t274 = extract<47:40>(v2051)
  t275 = extract<39:32>(v2051)
  t276 = extract<31:24>(v2051)
  t277 = extract<23:16>(v2051)
  t278 = extract<15:8>(v2051)
  t279 = extract<63:56>(v2053)
  t280 = extract<55:48>(v2053)
  t281 = extract<47:40>(v2053)
  t282 = extract<39:32>(v2053)
  t283 = extract<31:24>(v2053)
  t284 = extract<23:16>(v2053)
  t285 = extract<15:8>(v2053)
  t286 = extract<63:56>(v2055)
  t287 = extract<55:48>(v2055)
  t288 = extract<47:40>(v2055)
  t289 = extract<39:32>(v2055)
  t290 = extract<31:24>(v2055)
  t291 = extract<23:16>(v2055)
  t292 = extract<15:8>(v2055)
  t293 = extract<63:56>(v2057)
  t294 = extract<55:48>(v2057)
  t295 = extract<47:40>(v2057)
  t296 = extract<39:32>(v2057)
  t297 = extract<31:24>(v2057)
  t298 = extract<23:16>(v2057)
  t299 = extract<15:8>(v2057)
  t300 = extract<63:56>(v2403)
  t301 = extract<55:48>(v2403)
  t302 = extract<47:40>(v2403)
  t303 = extract<39:32>(v2403)
  t304 = extract<31:24>(v2403)
  t305 = extract<23:16>(v2403)
  t306 = extract<15:8>(v2403)
  t307 = extract<63:56>(v2059)
  t308 = extract<55:48>(v2059)
  t309 = extract<47:40>(v2059)
  t310 = extract<39:32>(v2059)
  t311 = extract<31:24>(v2059)
  t312 = extract<23:16>(v2059)
  t313 = extract<15:8>(v2059)
  t314 = extract<63:56>(v2049)
  t315 = extract<55:48>(v2049)
  t316 = extract<47:40>(v2049)
  t317 = extract<39:32>(v2049)
  t318 = extract<31:24>(v2049)
  t319 = extract<23:16>(v2049)
  t320 = extract<15:8>(v2049)
  t321 = extract<63:56>(v2792)
  t322 = extract<55:48>(v2792)
  t323 = extract<47:40>(v2792)
  t324 = extract<39:32>(v2792)
  t325 = extract<31:24>(v2792)
  t326 = extract<23:16>(v2792)
  t327 = extract<15:8>(v2792)
  t328 = extract<63:56>(v3211)
  t329 = extract<55:48>(v3211)
  t330 = extract<47:40>(v3211)
  t331 = extract<39:32>(v3211)
  t332 = extract<31:24>(v3211)
  t333 = extract<23:16>(v3211)
  t334 = extract<15:8>(v3211)
  t335 = extract<63:56>(v3228)
  t336 = extract<55:48>(v3228)
  t337 = extract<47:40>(v3228)
  t338 = extract<39:32>(v3228)
  t339 = extract<31:24>(v3228)
  t340 = extract<23:16>(v3228)
  t341 = extract<15:8>(v3228)
  t342 = extract<63:56>(v3288)
  t343 = extract<55:48>(v3288)
  t344 = extract<47:40>(v3288)
  t345 = extract<39:32>(v3288)
  t346 = extract<31:24>(v3288)
  t347 = extract<23:16>(v3288)
  t348 = extract<15:8>(v3288)
  t349 = extract<63:56>(v3314)
  t350 = extract<55:48>(v3314)
  t351 = extract<47:40>(v3314)
  t352 = extract<39:32>(v3314)
  t353 = extract<31:24>(v3314)
  t354 = extract<23:16>(v3314)
  t355 = extract<15:8>(v3314)
  t356 = extract<63:56>(v3271)
  t357 = extract<55:48>(v3271)
  t358 = extract<47:40>(v3271)
  t359 = extract<39:32>(v3271)
  t360 = extract<31:24>(v3271)
  t361 = extract<23:16>(v3271)
  t362 = extract<15:8>(v3271)
  t363 = extract<31:0>(v9285)
  t364 = extract<31:0>(v9295)
  t365 = extract<31:0>(v9332)
  t366 = (v9376 >> 0x12)
  t367 = extract<63:56>(v9380)
  t368 = extract<55:48>(v9380)
  t369 = extract<47:40>(v9380)
  t370 = extract<39:32>(v9380)
  t371 = extract<31:24>(v9379)
  t372 = extract<23:16>(v9379)
  t373 = extract<15:8>(v9379)
  t374 = extract<63:56>(v9332)
  t375 = extract<55:48>(v9332)
  t376 = extract<47:40>(v9332)
  t377 = extract<39:32>(v9332)
  t378 = extract<31:24>(v9332)
  t379 = extract<23:16>(v9332)
  t380 = extract<15:8>(v9332)
  t381 = (v9418 >> 0x11)
  t382 = extract<31:24>(v9432)
  t383 = extract<23:16>(v9432)
  t384 = extract<15:8>(v9432)
  t385 = (v9495 & 0x3ffff)
  t386 = extract<31:24>(v9498)
  t387 = extract<23:16>(v9498)
  t388 = extract<15:8>(v9498)
  t389 = extract<7:0>(v9498)
  t390 = (v9323 & 0x3ffff)
  t391 = (v9323 & 0x1a347)
  t392 = (v9537 + v9537)
  t393 = (v9323 + 0x1a347)
  t394 = (v9556 & 0x3ffff)
  t395 = -(v9545)
  t396 = (v9323 + v9573)
  t397 = (v9622 + 0x1a347)
  t398 = extract<31:0>(v9614)
  t399 = (v9640 & 0x1abb)
  t400 = (v9631 & 0x3ffff)
  t401 = (v9651 - v9565)
  t402 = (v9565 - 0x1a347)
  t403 = extract<31:0>((v9674 + (v9644 * 0x2)))
  t404 = (extract<31:0>(v9687) - v9684)
  t405 = (v9695 << 0x12)
  t406 = extract<31:0>((v9705 + v9652))
  t407 = (v9712 + 0x6aec0000)
  t408 = (v9704 | v9651)
  t409 = (0x5a - v9715)
  t410 = (v9724 + 0x6aec0000)
  t411 = extract<31:24>(v9878)
  t412 = extract<23:16>(v9878)
  t413 = extract<15:8>(v9878)
  t414 = extract<31:0>(v11032)
  t415 = (v11034 & 0xcae5)
  t416 = (v11224 + v11224)
  t417 = (v11034 + 0x2cae5)
  t418 = (v11245 - v11232)
  t419 = extract<63:56>(v11257)
  t420 = extract<55:48>(v11257)
  t421 = extract<47:40>(v11257)
  t422 = extract<39:32>(v11257)
  t423 = extract<31:24>(v11256)
  t424 = extract<23:16>(v11256)
  t425 = extract<15:8>(v11256)
  t426 = (v11034 & 0x3ffff)
  t427 = extract<31:24>(v11441)
  t428 = extract<23:16>(v11441)
  t429 = extract<15:8>(v11441)
  t430 = extract<7:0>(v11441)
  t431 = extract<63:56>(v11489)
  t432 = extract<55:48>(v11489)
  t433 = extract<47:40>(v11489)
  t434 = extract<39:32>(v11489)
  t435 = extract<31:24>(v11488)
  t436 = extract<23:16>(v11488)
  t437 = extract<15:8>(v11488)
  t438 = (v11245 & 0x3ffff)
  t439 = extract<31:24>(v11507)
  t440 = extract<23:16>(v11507)
  t441 = extract<15:8>(v11507)
  t442 = (v11441 - v9498)
  t443 = extract<31:0>(v12623)
  t444 = (v11256 & 0x3ffff)
  t445 = extract<63:56>(v12806)
  t446 = extract<55:48>(v12806)
  t447 = extract<47:40>(v12806)
  t448 = extract<39:32>(v12806)
  t449 = extract<31:24>(v12805)
  t450 = extract<23:16>(v12805)
  t451 = extract<15:8>(v12805)
  t452 = (v11488 >> 0x11)
  t453 = extract<31:0>((v12825 + (v12793 * 0x2)))
  t454 = (v12832 & 0x2115)
  t455 = (v11507 - v12805)
  t456 = (v11507 - 0x2cae5)
  t457 = (extract<31:0>(v12871) - extract<31:0>(v12853))
  t458 = (v12879 << 0x12)
  t459 = extract<31:0>((0x42280000 + (v13161 + v13682)))
  t460 = extract<63:56>(v13782)
  t461 = extract<55:48>(v13782)
  t462 = extract<47:40>(v13782)
  t463 = extract<39:32>(v13782)
  t464 = extract<31:24>(v13782)
  t465 = extract<23:16>(v13782)
  t466 = extract<15:8>(v13782)
  t467 = extract<31:24>((0x42280000 + (v13161 + v13682)))
  t468 = extract<23:16>((0x42280000 + (v13161 + v13682)))
  t469 = extract<15:8>((0x42280000 + (v13161 + v13682)))
  t470 = (v14193 & 0x6aeda347)
  t471 = (v14222 + v14222)
  t472 = (v14241 - v14239)
  t473 = (v14245 - v14241)
  t474 = (v14208 - v14194)
  t475 = (extract<31:0>(v14268) + zext<?>(v14289))
  t476 = (v14208 - v14212)
  t477 = (v14295 - (extract<31:0>(v14285) + zext<?>(v14306)))
  t478 = extract<63:56>(v14875)
  t479 = extract<55:48>(v14875)
  t480 = extract<47:40>(v14875)
  t481 = extract<39:32>(v14875)
  t482 = extract<31:24>(v14875)
  t483 = extract<23:16>(v14875)
  t484 = extract<15:8>(v14875)
  t485 = extract<63:56>(v14185)
  t486 = extract<55:48>(v14185)
  t487 = extract<47:40>(v14185)
  t488 = extract<39:32>(v14185)
  t489 = extract<31:24>(v14185)
  t490 = extract<23:16>(v14185)
  t491 = extract<15:8>(v14185)
  t492 = extract<63:56>(v14689)
  t493 = extract<55:48>(v14689)
  t494 = extract<47:40>(v14689)
  t495 = extract<39:32>(v14689)
  t496 = extract<31:24>(v14689)
  t497 = extract<23:16>(v14689)
  t498 = extract<15:8>(v14689)
  t499 = extract<63:56>(v15108)
  t500 = extract<55:48>(v15108)
  t501 = extract<47:40>(v15108)
  t502 = extract<39:32>(v15108)
  t503 = extract<31:24>(v15108)
  t504 = extract<23:16>(v15108)
  t505 = extract<15:8>(v15108)
  t506 = extract<63:56>(v15355)
  t507 = extract<55:48>(v15355)
  t508 = extract<47:40>(v15355)
  t509 = extract<39:32>(v15355)
  t510 = extract<31:24>(v15355)
  t511 = extract<23:16>(v15355)
  t512 = extract<15:8>(v15355)
  t513 = extract<63:56>(v15395)
  t514 = extract<55:48>(v15395)
  t515 = extract<47:40>(v15395)
  t516 = extract<39:32>(v15395)
  t517 = extract<31:24>(v15395)
  t518 = extract<23:16>(v15395)
  t519 = extract<15:8>(v15395)
  t520 = extract<63:56>(v15408)
  t521 = extract<55:48>(v15408)
  t522 = extract<47:40>(v15408)
  t523 = extract<39:32>(v15408)
  t524 = extract<31:24>(v15408)
  t525 = extract<23:16>(v15408)
  t526 = extract<15:8>(v15408)
  t527 = extract<63:56>(v15434)
  t528 = extract<55:48>(v15434)
  t529 = extract<47:40>(v15434)
  t530 = extract<39:32>(v15434)
  t531 = extract<31:24>(v15434)
  t532 = extract<23:16>(v15434)
  t533 = extract<15:8>(v15434)
  t534 = extract<63:56>(v15539)
  t535 = extract<55:48>(v15539)
  t536 = extract<47:40>(v15539)
  t537 = extract<39:32>(v15539)
  t538 = extract<31:24>(v15539)
  t539 = extract<23:16>(v15539)
  t540 = extract<15:8>(v15539)
  t541 = extract<63:56>(v15565)
  t542 = extract<55:48>(v15565)
  t543 = extract<47:40>(v15565)
  t544 = extract<39:32>(v15565)
  t545 = extract<31:24>(v15565)
  t546 = extract<23:16>(v15565)
  t547 = extract<15:8>(v15565)
  t548 = extract<63:56>(v15591)
  t549 = extract<55:48>(v15591)
  t550 = extract<47:40>(v15591)
  t551 = extract<39:32>(v15591)
  t552 = extract<31:24>(v15591)
  t553 = extract<23:16>(v15591)
  t554 = extract<15:8>(v15591)
  t555 = extract<63:56>(v15604)
  t556 = extract<55:48>(v15604)
  t557 = extract<47:40>(v15604)
  t558 = extract<39:32>(v15604)
  t559 = extract<31:24>(v15604)
  t560 = extract<23:16>(v15604)
  t561 = extract<15:8>(v15604)
  t562 = extract<63:56>(v15617)
  t563 = extract<55:48>(v15617)
  t564 = extract<47:40>(v15617)
  t565 = extract<39:32>(v15617)
  t566 = extract<31:24>(v15617)
  t567 = extract<23:16>(v15617)
  t568 = extract<15:8>(v15617)
  t569 = (extract<31:0>(v16223) + 0xffffffff)
  t570 = (v16281 - v16264)
  t571 = (v16251 + zext<?>(v16290))
  t572 = (v16296 >> 0x1d)
  t573 = (v16307 & 0x1)
  t574 = extract<31:0>(v16323)
  t575 = (((extract<7:0>(v16323) ^ (((v16630 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v16323) ^ extract<7:0>(v16315)) & extract<7:0>(v16323)) ^ extract<7:0>(v16315))))) & extract<7:0>(v16323)) ^ (((v16630 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v16323) ^ extract<7:0>(v16315)) & extract<7:0>(v16323)) ^ extract<7:0>(v16315)))))
  t576 = zext<?>(v16693)
  t577 = extract<63:56>(v16695)
  t578 = extract<55:48>(v16695)
  t579 = extract<47:40>(v16695)
  t580 = extract<39:32>(v16695)
  t581 = extract<31:24>(v16694)
  t582 = extract<23:16>(v16694)
  t583 = extract<15:8>(v16694)
  t584 = extract<63:56>(v19165)
  t585 = extract<55:48>(v19165)
  t586 = extract<47:40>(v19165)
  t587 = extract<39:32>(v19165)
  t588 = extract<31:24>(v19165)
  t589 = extract<23:16>(v19165)
  t590 = extract<15:8>(v19165)
  t591 = extract<63:56>(v19405)
  t592 = extract<55:48>(v19405)
  t593 = extract<47:40>(v19405)
  t594 = extract<39:32>(v19405)
  t595 = extract<31:24>(v19405)
  t596 = extract<23:16>(v19405)
  t597 = extract<15:8>(v19405)
  t598 = extract<63:56>(v19616)
  t599 = extract<55:48>(v19616)
  t600 = extract<47:40>(v19616)
  t601 = extract<39:32>(v19616)
  t602 = extract<31:24>(v19616)
  t603 = extract<23:16>(v19616)
  t604 = extract<15:8>(v19616)
  t605 = extract<63:56>(v19332)
  t606 = extract<55:48>(v19332)
  t607 = extract<47:40>(v19332)
  t608 = extract<39:32>(v19332)
  t609 = extract<31:24>(v19332)
  t610 = extract<23:16>(v19332)
  t611 = extract<15:8>(v19332)
  t612 = extract<63:56>(v19919)
  t613 = extract<55:48>(v19919)
  t614 = extract<47:40>(v19919)
  t615 = extract<39:32>(v19919)
  t616 = extract<31:24>(v19919)
  t617 = extract<23:16>(v19919)
  t618 = extract<15:8>(v19919)
  t619 = extract<63:56>(v19584)
  t620 = extract<55:48>(v19584)
  t621 = extract<47:40>(v19584)
  t622 = extract<39:32>(v19584)
  t623 = extract<31:24>(v19584)
  t624 = extract<23:16>(v19584)
  t625 = extract<15:8>(v19584)
  t626 = extract<63:56>(v19954)
  t627 = extract<55:48>(v19954)
  t628 = extract<47:40>(v19954)
  t629 = extract<39:32>(v19954)
  t630 = extract<31:24>(v19954)
  t631 = extract<23:16>(v19954)
  t632 = extract<15:8>(v19954)
  t633 = extract<63:56>(v19845)
  t634 = extract<55:48>(v19845)
  t635 = extract<47:40>(v19845)
  t636 = extract<39:32>(v19845)
  t637 = extract<31:24>(v19845)
  t638 = extract<23:16>(v19845)
  t639 = extract<15:8>(v19845)
  t640 = extract<63:56>(v20061)
  t641 = extract<55:48>(v20061)
  t642 = extract<47:40>(v20061)
  t643 = extract<39:32>(v20061)
  t644 = extract<31:24>(v20061)
  t645 = extract<23:16>(v20061)
  t646 = extract<15:8>(v20061)
  t647 = extract<63:56>(v20179)
  t648 = extract<55:48>(v20179)
  t649 = extract<47:40>(v20179)
  t650 = extract<39:32>(v20179)
  t651 = extract<31:24>(v20179)
  t652 = extract<23:16>(v20179)
  t653 = extract<15:8>(v20179)
  t654 = extract<63:56>(v20874)
  t655 = extract<55:48>(v20874)
  t656 = extract<47:40>(v20874)
  t657 = extract<39:32>(v20874)
  t658 = extract<31:24>(v20874)
  t659 = extract<23:16>(v20874)
  t660 = extract<15:8>(v20874)
  t661 = extract<63:56>(v20906)
  t662 = extract<55:48>(v20906)
  t663 = extract<47:40>(v20906)
  t664 = extract<39:32>(v20906)
  t665 = extract<31:24>(v20906)
  t666 = extract<23:16>(v20906)
  t667 = extract<15:8>(v20906)
  t668 = extract<63:56>(v20904)
  t669 = extract<55:48>(v20904)
  t670 = extract<47:40>(v20904)
  t671 = extract<39:32>(v20904)
  t672 = extract<31:24>(v20904)
  t673 = extract<23:16>(v20904)
  t674 = extract<15:8>(v20904)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142019015: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14238af5c: mov rbp, rsp
    rbp = v2770;

    // 0x14238af66: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x14238af6e: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14238af76: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14238af85: sub rax, r11
    rax = t1;

    // 0x14238afc5: mov rdi, r8
    rdi = v2794;

    // 0x14238afc8: xor rdi, rsi
    rdi = v2864;

    // 0x14238afcf: mov rcx, rdi
    rcx = v2875;

    // 0x14238afd6: mov rdx, rdi
    rdx = v2875;

    // 0x14238afed: mov rbx, r8
    rbx = v2794;

    // 0x14238aff0: xor r8, rdi
    r8 = v2911;

    // 0x14238aff7: mov rcx, r8
    rcx = v2922;

    // 0x14238affe: mov r9, r8
    r9 = v2922;

    // 0x14238b031: mov r8, rbx
    r8 = v2913;

    // 0x14238b034: xor r8, rsi
    r8 = v2986;

    // 0x14238b03b: mov rcx, r8
    rcx = v2997;

    // 0x14238b042: mov r9, r8
    r9 = v2997;

    // 0x14238b065: or rcx, rdi
    rcx = v2979;

    // 0x14238b076: mov r8, rbx
    r8 = v2913;

    // 0x14238b079: xor r8, rdi
    r8 = v3069;

    // 0x14238b080: mov rcx, r8
    rcx = v3080;

    // 0x14238b087: mov r9, r8
    r9 = v3080;

    // 0x14238b0bc: mov rdi, rbx
    rdi = v2913;

    // 0x14238b0c6: xor rdi, rsi
    rdi = v3153;

    // 0x14238b0cd: mov rcx, rdi
    rcx = v3175;

    // 0x14238b0d4: mov r8, rdi
    r8 = v3175;

    // 0x14238b0e1: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14238b0f1: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14238b10d: mov rdx, r12
    rdx = v2673;

    // 0x14238b117: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x14238b11c: mov r9, qword ptr [rdx + 0xa8]
    r9 = v2315;

    // 0x14238b123: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2390;

    // 0x14238b131: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x14238b14d: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x14238b15b: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x14238b17d: mov rdx, rcx
    rdx = v3360;

    // 0x14238b180: mov rbx, rcx
    rbx = v3360;

    // 0x14238b183: sub rdx, r12
    rdx = t2;

    // 0x14238b193: lea r8, [rdi + rdx]
    r8 = t3;

    // 0x14238b197: imul r8, r15
    r8 = v3384;

    // 0x14238b1a2: mov rcx, r11
    rcx = v3390;

    // 0x14238b1a5: sub rcx, r12
    rcx = t4;

    // 0x14238b1a8: add rdi, rcx
    rdi = t5;

    // 0x14238b1ab: sub rdi, r8
    rdi = t6;

    // 0x14238b1ae: add rsi, r12
    rsi = t7;

    // 0x14238b1b1: add rsi, r8
    rsi = t8;

    // 0x14238b1b8: add rsi, rdi
    rsi = v3426;

    // 0x14238b1e9: lea r8, [rdi + rdx]
    r8 = t9;

    // 0x14238b1ed: imul r8, r15
    r8 = v3480;

    // 0x14238b1f1: add rdi, rcx
    rdi = t10;

    // 0x14238b1f4: sub rdi, r8
    rdi = t11;

    // 0x14238b1f7: add rsi, r12
    rsi = t12;

    // 0x14238b1fa: add rsi, r8
    rsi = t13;

    // 0x14238b201: add rsi, rdi
    rsi = v3510;

    // 0x14238b232: lea r8, [rdi + rdx]
    r8 = t14;

    // 0x14238b236: imul r8, r15
    r8 = v3564;

    // 0x14238b23a: add rdi, rcx
    rdi = t15;

    // 0x14238b23d: sub rdi, r8
    rdi = t16;

    // 0x14238b240: add rsi, r12
    rsi = t17;

    // 0x14238b243: add rsi, r8
    rsi = t18;

    // 0x14238b24a: add rsi, rdi
    rsi = v3594;

    // 0x14238b27b: lea r8, [rdi + rdx]
    r8 = t19;

    // 0x14238b27f: add rdi, rcx
    rdi = t20;

    // 0x14238b282: imul r8, r15
    r8 = v3648;

    // 0x14238b286: sub rdi, r8
    rdi = t21;

    // 0x14238b289: add rsi, r12
    rsi = t22;

    // 0x14238b28c: add rsi, r8
    rsi = t23;

    // 0x14238b293: add rsi, rdi
    rsi = v3678;

    // 0x14238b2c5: mov rsi, r9
    rsi = v3273;

    // 0x14238b2ef: mov rcx, rbx
    rcx = v3364;

    // 0x14238b326: mov r9, rax
    r9 = v3857;

    // 0x14238b329: xor r9, r8
    r9 = v3859;

    // 0x14238b330: mov rcx, r9
    rcx = v3870;

    // 0x14238b337: mov rsi, r9
    rsi = v3870;

    // 0x14238b34b: mov r11, rax
    r11 = v3857;

    // 0x14238b34e: xor r11, r10
    r11 = v3899;

    // 0x14238b355: mov rcx, r11
    rcx = v3910;

    // 0x14238b35c: mov rbx, r11
    rbx = v3910;

    // 0x14238b38e: mov r10, rax
    r10 = v3857;

    // 0x14238b398: xor r10, r8
    r10 = v3977;

    // 0x14238b39f: mov rcx, r10
    rcx = v3999;

    // 0x14238b3a6: mov r11, r10
    r11 = v3999;

    // 0x14238b3d9: mov r8, r15
    r8 = v3146;

    // 0x14238b3e0: imul r8, rdx
    r8 = v3366;

    // 0x14238b3e6: or r10, r9
    r10 = v3970;

    // 0x14238b3fd: xor rax, r9
    rax = v4131;

    // 0x14238b404: mov rcx, rax
    rcx = v4140;

    // 0x14238b40b: mov r11, rax
    r11 = v4140;

    // 0x14238b445: mov r10, qword ptr [rbp - 0x120]
    r10 = v3273;

    // 0x14238b456: mov rcx, rsi
    rcx = v4216;

    // 0x14238b459: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v3823;

    // 0x14238b461: mov rdi, r9
    rdi = v4235;

    // 0x14238b468: sub rdi, r12
    rdi = t24;

    // 0x14238b46b: sub rdi, r8
    rdi = t25;

    // 0x14238b46e: add rdi, rcx
    rdi = t26;

    // 0x14238b471: lea rcx, [r8 + r12]
    rcx = t27;

    // 0x14238b486: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2796;

    // 0x14238b490: sub rdx, r8
    rdx = t28;

    // 0x14238b49d: add r9, rdx
    r9 = t29;

    // 0x14238b4ad: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3794;

    // 0x14238b4c1: imul r9, r15
    r9 = v4326;

    // 0x14238b4d2: mov rdx, rdi
    rdx = v4303;

    // 0x14238b4d5: lea r10, [rdi + rcx]
    r10 = v4375;

    // 0x14238b503: mov rbx, rdx
    rbx = v4377;

    // 0x14238b506: xor rbx, r11
    rbx = v4422;

    // 0x14238b50d: mov rcx, rbx
    rcx = v4433;

    // 0x14238b514: mov r10, rbx
    r10 = v4433;

    // 0x14238b51b: shr r10, cl
    r10 = v4448;

    // 0x14238b528: mov r15, rdx
    r15 = v4377;

    // 0x14238b52b: xor r15, r14
    r15 = v4462;

    // 0x14238b532: mov rcx, r15
    rcx = v4473;

    // 0x14238b539: mov r12, r15
    r12 = v4473;

    // 0x14238b56f: mov r14, rdx
    r14 = v4377;

    // 0x14238b572: xor r14, rbx
    r14 = v4540;

    // 0x14238b579: mov rcx, r14
    rcx = v4562;

    // 0x14238b580: mov r15, r14
    r15 = v4562;

    // 0x14238b5ab: mov r15, rdx
    r15 = v4377;

    // 0x14238b5ae: xor r15, r14
    r15 = v4618;

    // 0x14238b5b5: mov rcx, r15
    rcx = v4629;

    // 0x14238b5bc: mov r12, r15
    r12 = v4629;

    // 0x14238b606: imul r13, rcx
    r13 = v4355;

    // 0x14238b611: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3271;

    // 0x14238b615: sub r13, rdx
    r13 = t30;

    // 0x14238b618: sub r13, r8
    r13 = t31;

    // 0x14238b61b: sub r13, r9
    r13 = t32;

    // 0x14238b628: add rcx, r13
    rcx = t33;

    // 0x14238b62b: add r8, rdx
    r8 = t34;

    // 0x14238b62e: add r8, r9
    r8 = t35;

    // 0x14238b631: mov r12, qword ptr [rbp - 0x10]
    r12 = v2862;

    // 0x14238b639: add r8, rcx
    r8 = v4815;

    // 0x14238b65b: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2796;

    // 0x14238b679: mov rax, rdi
    rax = v4873;

    // 0x14238b67c: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2913;

    // 0x14238b683: sub rax, r13
    rax = v4875;

    // 0x14238b686: mov r9, qword ptr [rbp - 0x60]
    r9 = v3146;

    // 0x14238b68a: imul rax, r9
    rax = v4879;

    // 0x14238b695: mov rdx, rbx
    rdx = v4893;

    // 0x14238b698: sub rdx, r13
    rdx = v4895;

    // 0x14238b69e: add rax, r13
    rax = v4889;

    // 0x14238b6af: mov r8, r13
    r8 = v4877;

    // 0x14238b6b9: mov r10, r13
    r10 = v4877;

    // 0x14238b6ce: mov r15, r10
    r15 = v4949;

    // 0x14238b6dc: or rsi, r8
    rsi = v4958;

    // 0x14238b6df: mov r10, rdi
    r10 = v4873;

    // 0x14238b6e5: imul r10, r9
    r10 = v5012;

    // 0x14238b6e9: mov rax, rbx
    rax = v4893;

    // 0x14238b715: mov r13, r15
    r13 = v4975;

    // 0x14238b723: or rcx, rdx
    rcx = v5065;

    // 0x14238b726: mov r14, rcx
    r14 = v5110;

    // 0x14238b729: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3616;

    // 0x14238b733: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3532;

    // 0x14238b747: mov rbx, rdx
    rbx = v5119;

    // 0x14238b74a: mov r15, rcx
    r15 = v5123;

    // 0x14238b762: mov r9, rcx
    r9 = v5176;

    // 0x14238b780: mov rbx, r15
    rbx = v5147;

    // 0x14238b7a5: imul rdx, qword ptr [rbp - 0x60]
    rdx = v5280;

    // 0x14238b7be: mov r14, qword ptr [rbp - 0x10]
    r14 = v2862;

    // 0x14238b847: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2913;

    // 0x14238b86b: or r13, rax
    r13 = v5547;

    // 0x14238b86e: mov rax, qword ptr [rbp - 0x38]
    rax = v4929;

    // 0x14238b89d: add rcx, rsi
    rcx = v5604;

    // 0x14238b8a0: mov rax, qword ptr [rbp - 0x150]
    rax = v3700;

    // 0x14238b8b6: mov r12, rcx
    r12 = v5621;

    // 0x14238b8c0: mov rcx, rax
    rcx = v5629;

    // 0x14238b8d1: mov rsi, rax
    rsi = v5688;

    // 0x14238b8db: mov rax, r12
    rax = v5653;

    // 0x14238b8e2: mov rdx, rax
    rdx = v5710;

    // 0x14238b8f7: mov rcx, r12
    rcx = v5653;

    // 0x14238b918: mov r8, qword ptr [rbp - 0x60]
    r8 = v3146;

    // 0x14238b91c: imul rcx, r8
    rcx = v5785;

    // 0x14238b9bb: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4975;

    // 0x14238b9c8: or rcx, rax
    rcx = v6039;

    // 0x14238b9dd: mov rbx, rax
    rbx = v6093;

    // 0x14238b9e4: mov rdx, qword ptr [rbp - 8]
    rdx = v4377;

    // 0x14238b9ea: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3448;

    // 0x14238b9f8: mov r12, rcx
    r12 = v6118;

    // 0x14238ba06: mov r10, rax
    r10 = v6151;

    // 0x14238ba38: mov rax, qword ptr [rbp - 0x50]
    rax = v6073;

    // 0x14238ba3f: imul rcx, r8
    rcx = v6248;

    // 0x14238babe: mov rax, qword ptr [rbp - 0x148]
    rax = v5117;

    // 0x14238bac5: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5288;

    // 0x14238bad0: mov rax, qword ptr [rbp - 0xf8]
    rax = v5469;

    // 0x14238bb00: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4839;

    // 0x14238bb16: mov rcx, rdx
    rcx = v6545;

    // 0x14238bb20: mov rbx, rax
    rbx = v6565;

    // 0x14238bb2d: mov r14, r11
    r14 = v6576;

    // 0x14238bb54: mov r8, rcx
    r8 = v6574;

    // 0x14238bb80: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5323;

    // 0x14238bbc0: mov rax, qword ptr [rbp - 0xf0]
    rax = v5795;

    // 0x14238bbce: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5970;

    // 0x14238bc38: mov r12, rdi
    r12 = v6976;

    // 0x14238bd12: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5828;

    // 0x14238beb4: mov r12, rdx
    r12 = v8034;

    // 0x14238bf57: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7645;

    // 0x14238bf62: mov rax, qword ptr [rbp - 0xe0]
    rax = v7925;

    // 0x14238bfbb: mov r11, qword ptr [rbp - 0x28]
    r11 = v8034;

    // 0x14238c04a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6073;

    // 0x14238c04e: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6256;

    // 0x14238c076: mov r12, qword ptr [rbp - 0x10]
    r12 = v2862;

    // 0x14238c07e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6527;

    // 0x14238c08e: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3857;

    // 0x14238c095: mov rbx, qword ptr [rbp - 8]
    rbx = v4377;

    // 0x14238c0aa: mov r8, rdx
    r8 = v8734;

    // 0x14238c0bc: or r8, rcx
    r8 = v8742;

    // 0x14238c0c6: mov rdx, r10
    rdx = v8788;

    // 0x14238c0c9: sub rdx, r8
    rdx = v8790;

    // 0x14238c0d6: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4730;

    // 0x14238c0dd: imul rdx, r9
    rdx = v8792;

    // 0x14238c107: mov rbx, qword ptr [rbp - 0x130]
    rbx = v6287;

    // 0x14238c14a: mov rax, qword ptr [rbp - 0x70]
    rax = v6093;

    // 0x14238c151: mov r8, r12
    r8 = v8716;

    // 0x14238c189: mov rax, qword ptr [rbp - 0xb0]
    rax = v3823;

    // 0x14238c190: imul rax, r9
    rax = v9145;

    // 0x14238c194: mov r12, qword ptr [rbp - 0x40]
    r12 = v4235;

    // 0x14238c198: mov rsi, r12
    rsi = v9151;

    // 0x14238c1a1: mov rdi, rax
    rdi = v9147;

    // 0x14238c1a8: mov r14, r8
    r14 = v9021;

    // 0x14238c1ab: mov rax, qword ptr [rbp - 0xc8]
    rax = v2913;

    // 0x14238c1c7: mov rax, qword ptr [rbp - 0x20]
    rax = v4975;

    // 0x14238c1d6: or r13, rcx
    r13 = v9185;

    // 0x14238c1d9: mov rcx, r10
    rcx = v8788;

    // 0x14238c1df: imul rcx, qword ptr [rbp - 0x60]
    rcx = v9228;

    // 0x14238c20b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2792;

    // 0x14238c212: shr rdi, 2
    rdi = t36;

    // 0x14238c216: mov r9d, edi
    r9 = t37;

    // 0x14238c219: imul r9, r8
    r9 = t38;

    // 0x14238c21d: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4839;

    // 0x14238c227: mov r8, r9
    r8 = v9295;

    // 0x14238c234: add r9d, edi
    r9 = t39;

    // 0x14238c237: mov r11, r8
    r11 = v9303;

    // 0x14238c23a: mov r8, rdi
    r8 = v9299;

    // 0x14238c23d: mov ebx, r9d
    rbx = t39;

    // 0x14238c240: sub r9d, r10d
    r9 = t39;

    // 0x14238c243: sub r9d, r10d
    r9 = t39;

    // 0x14238c246: mov rdi, r8
    rdi = v9334;

    // 0x14238c24d: mov r15, r8
    r15 = v9356;

    // 0x14238c254: mov eax, r11d
    rax = t40;

    // 0x14238c257: shr eax, 0x12
    rax = t41;

    // 0x14238c25a: mov r8, rax
    r8 = v9380;

    // 0x14238c267: mov rax, rdi
    rax = v9354;

    // 0x14238c275: mov edi, r11d
    rdi = t42;

    // 0x14238c27c: shr edi, 0x11
    rdi = t43;

    // 0x14238c288: lea edi, [r15 + r8]
    rdi = t41;

    // 0x14238c28c: sub edi, r10d
    rdi = t41;

    // 0x14238c2a3: mov r10d, r11d
    r10 = t44;

    // 0x14238c2a6: and r10d, r14d
    r10 = t45;

    // 0x14238c2b0: and ebx, r14d
    rbx = t46;

    // 0x14238c2b3: mov r10d, r9d
    r10 = t39;

    // 0x14238c2b6: and r10d, r14d
    r10 = t47;

    // 0x14238c2bf: mov r11d, r9d
    r11 = t39;

    // 0x14238c2c8: and r11d, r14d
    r11 = t48;

    // 0x14238c2cb: add r11d, r11d
    r11 = t49;

    // 0x14238c2ce: mov r15d, r9d
    r15 = t39;

    // 0x14238c2d1: add r15d, r14d
    r15 = t50;

    // 0x14238c2d4: and r15d, r12d
    r15 = t51;

    // 0x14238c2d7: neg r11d
    r11 = t52;

    // 0x14238c2dc: adc di, 0
    rdi = t53;

    // 0x14238c2e7: mov r8, qword ptr [rbp - 0x70]
    r8 = v9023;

    // 0x14238c2f2: sbb di, 0
    rdi = t53;

    // 0x14238c2f6: add r9d, r11d
    r9 = t54;

    // 0x14238c2f9: add r9d, 0x1a347
    r9 = t55;

    // 0x14238c300: mov edx, edi
    rdx = t56;

    // 0x14238c302: and edx, 0x1abb
    rdx = t57;

    // 0x14238c308: and r9d, r12d
    r9 = t58;

    // 0x14238c311: seta r10b
    r10 = t59;

    // 0x14238c318: lea edx, [r10 + rdx*2]
    rdx = t60;

    // 0x14238c31c: adc di, 0
    rdi = t61;

    // 0x14238c320: sub edi, edx
    rdi = t62;

    // 0x14238c322: shl edi, 0x12
    rdi = t63;

    // 0x14238c325: lea edx, [rdi + r9]
    rdx = t64;

    // 0x14238c329: add edx, 0x6aec0000
    rdx = t65;

    // 0x14238c32f: or edi, r9d
    rdi = t66;

    // 0x14238c336: mov r14, rax
    r14 = v9598;

    // 0x14238c386: sub esi, edx
    rsi = t67;

    // 0x14238c388: mov r11, qword ptr [rbp - 0x10]
    r11 = v2862;

    // 0x14238c390: lea ecx, [rsi + rdi]
    rcx = t66;

    // 0x14238c393: add ecx, 0x6aec0000
    rcx = t68;

    // 0x14238c399: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9464;

    // 0x14238c3aa: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2796;

    // 0x14238c3b4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3746;

    // 0x14238c3d8: mov r9, qword ptr [rbp - 0x80]
    r9 = v3794;

    // 0x14238c3dc: mov rax, r9
    rax = v9936;

    // 0x14238c3fe: imul rsi, rcx
    rsi = v9950;

    // 0x14238c419: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2913;

    // 0x14238c435: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4975;

    // 0x14238c440: or rsi, rdx
    rsi = v10019;

    // 0x14238c450: mov rdi, r9
    rdi = v9936;

    // 0x14238c471: mov r9, rdi
    r9 = v10087;

    // 0x14238c47b: mov rcx, r9
    rcx = v10100;

    // 0x14238c482: mov r10, r9
    r10 = v10100;

    // 0x14238c499: mov r14, rdi
    r14 = v10087;

    // 0x14238c4a3: mov rcx, r14
    rcx = v10147;

    // 0x14238c4aa: mov r9, r14
    r9 = v10147;

    // 0x14238c4cc: mov rbx, rdi
    rbx = v10087;

    // 0x14238c4d6: mov rcx, rbx
    rcx = v10209;

    // 0x14238c4dd: mov r14, rbx
    r14 = v10209;

    // 0x14238c518: mov rbx, rdi
    rbx = v10087;

    // 0x14238c522: mov rcx, rbx
    rcx = v10292;

    // 0x14238c529: mov r14, rbx
    r14 = v10292;

    // 0x14238c558: mov r15, qword ptr [rbp - 0x60]
    r15 = v3146;

    // 0x14238c55c: imul r14, r15
    r14 = v10361;

    // 0x14238c56d: mov r9, rdi
    r9 = v10087;

    // 0x14238c574: mov r10, rdi
    r10 = v10087;

    // 0x14238c5cf: imul rax, r12
    rax = v10079;

    // 0x14238c5d3: mov r10, qword ptr [rbp - 0x120]
    r10 = v3273;

    // 0x14238c635: mov r9, qword ptr [rbp - 0x10]
    r9 = v2862;

    // 0x14238c63d: add rcx, rdx
    rcx = v10656;

    // 0x14238c661: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3794;

    // 0x14238c668: imul rcx, r15
    rcx = v10710;

    // 0x14238c68d: add rdi, rax
    rdi = v10767;

    // 0x14238c69d: mov r15, qword ptr [rbp - 8]
    r15 = v4377;

    // 0x14238c6a4: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4839;

    // 0x14238c6ad: mov rax, qword ptr [rbp - 0x158]
    rax = v3616;

    // 0x14238c6bb: mov r10, rsi
    r10 = v10810;

    // 0x14238c6c6: mov rax, qword ptr [rbp - 0x160]
    rax = v3532;

    // 0x14238c6f6: mov r12, qword ptr [rbp - 0x150]
    r12 = v3700;

    // 0x14238c6fd: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3448;

    // 0x14238c71e: mov rbx, r15
    rbx = v10927;

    // 0x14238c72b: mov rcx, rbx
    rcx = v11010;

    // 0x14238c72e: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v5621;

    // 0x14238c73c: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9332;

    // 0x14238c740: mov r13d, ebx
    r13 = t69;

    // 0x14238c743: sub r13d, r11d
    r13 = t69;

    // 0x14238c746: add r13d, r15d
    r13 = t69;

    // 0x14238c755: sub r13d, edx
    r13 = t69;

    // 0x14238c758: mov rdx, rcx
    rdx = v11068;

    // 0x14238c76b: sub r13d, edx
    r13 = t69;

    // 0x14238c76e: mov r12, rdx
    r12 = v11112;

    // 0x14238c774: mov rdx, r14
    rdx = v11020;

    // 0x14238c783: sub r13d, ecx
    r13 = t69;

    // 0x14238c792: mov r10d, r13d
    r10 = t69;

    // 0x14238c795: sub r13d, eax
    r13 = t69;

    // 0x14238c798: mov eax, r13d
    rax = t69;

    // 0x14238c79b: and eax, 0xcae5
    rax = t70;

    // 0x14238c7a0: add eax, eax
    rax = t71;

    // 0x14238c7a2: mov edx, r13d
    rdx = t69;

    // 0x14238c7aa: add r13d, ecx
    r13 = t72;

    // 0x14238c7ad: mov ecx, r13d
    rcx = t72;

    // 0x14238c7b0: sub r13d, eax
    r13 = t73;

    // 0x14238c7c9: mov rax, qword ptr [rbp - 0x40]
    rax = v10591;

    // 0x14238c7ea: mov r8, qword ptr [rbp - 0xa0]
    r8 = v10883;

    // 0x14238c7f7: mov rdi, qword ptr [rbp - 8]
    rdi = v10972;

    // 0x14238c807: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v11068;

    // 0x14238c82b: and r10d, eax
    r10 = t74;

    // 0x14238c846: and edx, eax
    rdx = t75;

    // 0x14238c84f: and ecx, eax
    rcx = t76;

    // 0x14238c857: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5176;

    // 0x14238c85b: mov r11, qword ptr [rbp - 0x28]
    r11 = v9356;

    // 0x14238c866: mov rax, qword ptr [rbp - 0x78]
    rax = v6151;

    // 0x14238c87e: mov r12, qword ptr [rbp - 0x110]
    r12 = v5198;

    // 0x14238c888: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5688;

    // 0x14238c88f: mov r15, qword ptr [rbp - 0x18]
    r15 = v6173;

    // 0x14238c8a7: mov rax, rsi
    rax = v11320;

    // 0x14238c8b8: mov r14, rsi
    r14 = v11320;

    // 0x14238c8c1: mov r10, r8
    r10 = v11338;

    // 0x14238c8d6: mov rdi, r11
    rdi = v11524;

    // 0x14238c910: mov rsi, qword ptr [rbp - 8]
    rsi = v11359;

    // 0x14238c921: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11526;

    // 0x14238c94b: mov r11, qword ptr [rbp - 0xa8]
    r11 = v11391;

    // 0x14238c97a: mov rax, rsi
    rax = v11971;

    // 0x14238c97d: mov rsi, rdi
    rsi = v11834;

    // 0x14238c995: mov rbx, qword ptr [rbp - 0x50]
    rbx = v11701;

    // 0x14238c9bc: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v11423;

    // 0x14238c9e0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11952;

    // 0x14238ca31: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v9380;

    // 0x14238ca38: add r8d, dword ptr [rbp - 0x1b0]
    r8 = t41;

    // 0x14238ca3f: mov rax, qword ptr [rbp - 0x100]
    rax = v11623;

    // 0x14238ca46: add r8d, eax
    r8 = t41;

    // 0x14238ca49: add r8d, edi
    r8 = t41;

    // 0x14238ca53: mov r15, qword ptr [rbp - 0xa0]
    r15 = v11423;

    // 0x14238ca5e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11701;

    // 0x14238caa3: sub r8d, r13d
    r8 = t41;

    // 0x14238caa6: add r8d, edi
    r8 = t41;

    // 0x14238caa9: sub r8d, r14d
    r8 = t41;

    // 0x14238caac: add r8d, ebx
    r8 = t41;

    // 0x14238cab2: sub r8d, r9d
    r8 = t41;

    // 0x14238cab8: sub r8d, r12d
    r8 = t41;

    // 0x14238cabe: sub r8d, r10d
    r8 = t41;

    // 0x14238cac1: add r8d, ecx
    r8 = t41;

    // 0x14238cac4: sub r8d, esi
    r8 = t41;

    // 0x14238cacb: sub r8d, r10d
    r8 = t41;

    // 0x14238cad5: add r8d, r9d
    r8 = t41;

    // 0x14238cad8: sub r8d, r11d
    r8 = t41;

    // 0x14238cadf: sub r8d, r11d
    r8 = t41;

    // 0x14238cae2: mov r12d, dword ptr [rbp - 0x184]
    r12 = t74;

    // 0x14238caf0: adc r8w, 0
    r8 = t77;

    // 0x14238caf5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10051;

    // 0x14238caf9: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v10371;

    // 0x14238cb03: mov rsi, qword ptr [rbp - 0x138]
    rsi = v11489;

    // 0x14238cb10: sbb r8w, ax
    r8 = t77;

    // 0x14238cb14: mov rbx, qword ptr [rbp - 0x40]
    rbx = v11294;

    // 0x14238cb18: mov r12, qword ptr [rbp - 0xd8]
    r12 = v10670;

    // 0x14238cb54: sub r8d, r15d
    r8 = t78;

    // 0x14238cb5a: mov rax, qword ptr [rbp - 0x30]
    rax = v11470;

    // 0x14238cb6a: sub r8d, eax
    r8 = t78;

    // 0x14238cb6d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11257;

    // 0x14238cb76: and ecx, eax
    rcx = t79;

    // 0x14238cb7c: shr esi, 0x11
    rsi = t80;

    // 0x14238cb7f: lea eax, [rsi + r8*2]
    rax = t81;

    // 0x14238cb83: and eax, 0x2115
    rax = t82;

    // 0x14238cb88: mov edx, dword ptr [rbp - 0x98]
    rdx = t76;

    // 0x14238cb90: adc ax, 0
    rax = t83;

    // 0x14238cb9b: adc r8w, 0
    r8 = t84;

    // 0x14238cba0: sub r8d, eax
    r8 = t85;

    // 0x14238cbad: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2796;

    // 0x14238cbc4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3794;

    // 0x14238cbd2: imul rcx, qword ptr [rbp - 0x60]
    rcx = v12911;

    // 0x14238cbe4: mov r15, qword ptr [rbp - 0x10]
    r15 = v2862;

    // 0x14238cbec: add r14, rax
    r14 = v12947;

    // 0x14238cbf9: mov rax, qword ptr [rbp - 0xc8]
    rax = v2913;

    // 0x14238cc00: mov rdi, rax
    rdi = v12971;

    // 0x14238cc03: xor rdi, rsi
    rdi = v12969;

    // 0x14238cc0a: mov rcx, rdi
    rcx = v12982;

    // 0x14238cc11: mov rdx, rdi
    rdx = v12982;

    // 0x14238cc25: mov r10, rax
    r10 = v12971;

    // 0x14238cc28: mov r12, rax
    r12 = v12971;

    // 0x14238cc2b: xor r10, r9
    r10 = v13011;

    // 0x14238cc32: mov rcx, r10
    rcx = v13024;

    // 0x14238cc39: mov rax, r10
    rax = v13024;

    // 0x14238cc6b: mov r10, r12
    r10 = v13015;

    // 0x14238cc6e: mov rdi, r12
    rdi = v13015;

    // 0x14238cc71: xor rdi, rdx
    rdi = v13091;

    // 0x14238cc78: mov rcx, rdi
    rcx = v13104;

    // 0x14238cc7f: mov r9, rdi
    r9 = v13104;

    // 0x14238cca0: shl r8d, 0x12
    r8 = t86;

    // 0x14238ccca: mov rdi, r12
    rdi = v13015;

    // 0x14238cccd: xor rdi, rsi
    rdi = v13208;

    // 0x14238ccd4: mov rcx, rdi
    rcx = v13219;

    // 0x14238ccdb: mov r9, rdi
    r9 = v13219;

    // 0x14238cd06: mov r12, rcx
    r12 = v13280;

    // 0x14238cd17: mov rdi, r10
    rdi = v13093;

    // 0x14238cd1a: xor rdi, rdx
    rdi = v13300;

    // 0x14238cd21: mov rcx, rdi
    rcx = v13311;

    // 0x14238cd28: mov rsi, rdi
    rsi = v13311;

    // 0x14238cd3c: mov r13, rsi
    r13 = v13351;

    // 0x14238cd41: mov rcx, r15
    rcx = v12955;

    // 0x14238cd46: mov rdi, rax
    rdi = v13364;

    // 0x14238cd4d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10531;

    // 0x14238cd57: mov rax, qword ptr [rbp - 0xb8]
    rax = v4730;

    // 0x14238cd63: mov r11, rax
    r11 = v13395;

    // 0x14238cd6d: mov rax, rdx
    rax = v13386;

    // 0x14238cd77: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4055;

    // 0x14238cd7e: sub r13, rcx
    r13 = v13358;

    // 0x14238cda0: sub rcx, rax
    rcx = v13456;

    // 0x14238cdad: lea r15, [rcx + rdx]
    r15 = v13497;

    // 0x14238cdb5: sub rcx, r15
    rcx = v13489;

    // 0x14238cdc2: lea r13, [rcx + r12]
    r13 = v13513;

    // 0x14238cdce: sub rcx, r13
    rcx = v13505;

    // 0x14238cdd1: add rdx, rcx
    rdx = v13497;

    // 0x14238cdd8: sub rcx, rdx
    rcx = v13532;

    // 0x14238cddb: add rcx, r12
    rcx = v13513;

    // 0x14238cdde: add rax, qword ptr [rbp - 0x170]
    rax = v3327;

    // 0x14238cde5: add rax, r15
    rax = v13568;

    // 0x14238cde8: add rax, r13
    rax = v13576;

    // 0x14238cdeb: add rax, rdx
    rax = v13584;

    // 0x14238cdfb: mov r9, r10
    r9 = v13419;

    // 0x14238ce02: add rdx, rcx
    rdx = v13602;

    // 0x14238ce13: mov r11, rbx
    r11 = v12890;

    // 0x14238ce19: mov rax, qword ptr [rbp - 0x1f0]
    rax = v3211;

    // 0x14238ce20: sub rax, rcx
    rax = t87;

    // 0x14238ce2d: add r15, rax
    r15 = t88;

    // 0x14238ce32: mov rax, qword ptr [rbp - 0x1d8]
    rax = v4196;

    // 0x14238ce39: or rax, qword ptr [rbp - 0x1e0]
    rax = v4111;

    // 0x14238ce40: mov rax, qword ptr [rbp - 0x70]
    rax = v12806;

    // 0x14238ce44: lea r10d, [r8 + rax + 0x42280000]
    r10 = t89;

    // 0x14238ce88: imul r15, rax
    r15 = v13658;

    // 0x14238ce8c: add rdx, r15
    rdx = t90;

    // 0x14238ce99: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3700;

    // 0x14238cea0: add rcx, rdi
    rcx = v13803;

    // 0x14238cea3: mov rax, qword ptr [rbp - 0x1d0]
    rax = v5633;

    // 0x14238ceaa: add rax, rax
    rax = v13813;

    // 0x14238cead: mov rdx, rcx
    rdx = v13805;

    // 0x14238ceb0: sub rdx, rax
    rdx = v13823;

    // 0x14238cec6: lea rax, [rdx + r13]
    rax = v13850;

    // 0x14238ceca: mov r15, rax
    r15 = v13852;

    // 0x14238cecd: sub r15, r12
    r15 = v13854;

    // 0x14238ceee: mov r8, qword ptr [rbp - 0xf8]
    r8 = v10779;

    // 0x14238cf17: or r15, r12
    r15 = v13950;

    // 0x14238cf44: mov rsi, qword ptr [rbp - 0x200]
    rsi = v3228;

    // 0x14238cf4b: imul rcx, rsi
    rcx = t91;

    // 0x14238cf4f: add rcx, rdx
    rcx = t92;

    // 0x14238cf52: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3146;

    // 0x14238cf56: imul rcx, rbx
    rcx = v13988;

    // 0x14238cf5a: add r15, rcx
    r15 = t93;

    // 0x14238cf5d: sub rax, rcx
    rax = t94;

    // 0x14238cf60: sub rdx, rcx
    rdx = t95;

    // 0x14238cf77: mov r11, qword ptr [rbp - 0x20]
    r11 = v13280;

    // 0x14238cf7f: add rcx, rdx
    rcx = t96;

    // 0x14238cf82: sub rcx, rax
    rcx = v14049;

    // 0x14238cf8f: add r12, rcx
    r12 = t97;

    // 0x14238cf92: add rdx, rsi
    rdx = t98;

    // 0x14238cf95: add r15, rax
    r15 = v14002;

    // 0x14238cf98: sub rdx, rax
    rdx = v14075;

    // 0x14238cf9b: mov rax, r12
    rax = v14067;

    // 0x14238cf9e: mov r10, qword ptr [rbp - 0x80]
    r10 = v13364;

    // 0x14238cfa6: add r15, rax
    r15 = v14083;

    // 0x14238cfa9: sub rdx, rax
    rdx = v14091;

    // 0x14238cfac: sub r12, rax
    r12 = v14067;

    // 0x14238cfaf: mov rax, qword ptr [rbp - 0x10]
    rax = v13428;

    // 0x14238cfb7: add r15, rax
    r15 = v14107;

    // 0x14238cfba: sub r12, rax
    r12 = v14123;

    // 0x14238cfbd: sub rdx, rax
    rdx = v14115;

    // 0x14238cfc8: add r15, r12
    r15 = v14137;

    // 0x14238cfcb: sub rdx, r12
    rdx = v14153;

    // 0x14238cfd2: add rdx, r15
    rdx = v14165;

    // 0x14238cfd5: mov edi, dword ptr [rbp - 0x68]
    rdi = t99;

    // 0x14238cfd8: mov rax, qword ptr [rbp - 0x130]
    rax = v9305;

    // 0x14238cfdf: add rax, rax
    rax = v14196;

    // 0x14238cfe2: mov r9, qword ptr [rbp - 0x118]
    r9 = v4839;

    // 0x14238cfe9: lea rcx, [r9 + rdi]
    rcx = v14194;

    // 0x14238cfed: mov rsi, rcx
    rsi = v14208;

    // 0x14238cff0: sub rsi, rax
    rsi = v14210;

    // 0x14238cff3: mov r12d, esi
    r12 = t99;

    // 0x14238cff6: and r12d, 0x6aeda347
    r12 = t100;

    // 0x14238cffd: add r12d, r12d
    r12 = t101;

    // 0x14238d006: lea rax, [rsi + r13]
    rax = t102;

    // 0x14238d00a: mov r15, rax
    r15 = v14241;

    // 0x14238d00d: sub r15, r12
    r15 = t103;

    // 0x14238d016: setb r12b
    r12 = t104;

    // 0x14238d020: seta r13b
    r13 = t105;

    // 0x14238d027: adc r12d, 0
    r12 = t106;

    // 0x14238d02e: sbb r12d, r13d
    r12 = t107;

    // 0x14238d031: shl r12, 0x26
    r12 = t108;

    // 0x14238d035: and r15, r8
    r15 = t109;

    // 0x14238d038: or r15, r12
    r15 = t110;

    // 0x14238d03b: mov rdi, qword ptr [rbp - 0x148]
    rdi = v6565;

    // 0x14238d042: mov r8, r9
    r8 = v14206;

    // 0x14238d045: add r8, rdi
    r8 = v14342;

    // 0x14238d048: mov rax, qword ptr [rbp - 0x140]
    rax = v6576;

    // 0x14238d04f: add rax, rax
    rax = v14354;

    // 0x14238d052: mov rcx, r8
    rcx = v14346;

    // 0x14238d055: sub rcx, rax
    rcx = v14364;

    // 0x14238d062: imul r13, r15
    r13 = t111;

    // 0x14238d070: imul r12, r15
    r12 = t112;

    // 0x14238d07e: imul r15, rsi
    r15 = t113;

    // 0x14238d082: mov r9, qword ptr [rbp - 0x208]
    r9 = v3288;

    // 0x14238d089: imul rsi, r9
    rsi = t114;

    // 0x14238d08d: add rsi, r13
    rsi = t115;

    // 0x14238d090: imul rsi, rbx
    rsi = v14398;

    // 0x14238d094: add r15, rsi
    r15 = t116;

    // 0x14238d097: sub r12, rsi
    r12 = t117;

    // 0x14238d09e: add r15, r12
    r15 = v14410;

    // 0x14238d0d4: or rax, rcx
    rax = v14457;

    // 0x14238d0d7: sub r13, rsi
    r13 = t118;

    // 0x14238d0e4: imul r11, r9
    r11 = t119;

    // 0x14238d0f2: imul r14, r9
    r14 = t120;

    // 0x14238d104: add rax, r13
    rax = v14505;

    // 0x14238d107: add rcx, r13
    rcx = v14505;

    // 0x14238d10a: add r11, r13
    r11 = t121;

    // 0x14238d10d: add r14, r13
    r14 = t122;

    // 0x14238d110: sub rax, r12
    rax = v14531;

    // 0x14238d113: sub rcx, r12
    rcx = v14539;

    // 0x14238d116: sub r11, r12
    r11 = v14547;

    // 0x14238d119: sub r14, r12
    r14 = v14555;

    // 0x14238d120: add r15, rax
    r15 = v14430;

    // 0x14238d123: sub rcx, rax
    rcx = v14571;

    // 0x14238d126: sub r11, rax
    r11 = v14579;

    // 0x14238d129: sub r14, rax
    r14 = v14587;

    // 0x14238d12c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13428;

    // 0x14238d134: add r15, rcx
    r15 = v14599;

    // 0x14238d137: sub r11, rcx
    r11 = v14615;

    // 0x14238d13a: sub r14, rcx
    r14 = v14623;

    // 0x14238d13d: mov rax, qword ptr [rbp - 0xb8]
    rax = v13395;

    // 0x14238d148: add r15, r11
    r15 = v14637;

    // 0x14238d14b: sub r14, r11
    r14 = v14653;

    // 0x14238d14e: mov r13, qword ptr [rbp - 8]
    r13 = v13610;

    // 0x14238d156: add r14, r15
    r14 = v14667;

    // 0x14238d159: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3857;

    // 0x14238d160: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2913;

    // 0x14238d167: sub r8, rcx
    r8 = v14697;

    // 0x14238d16a: mov r11, r10
    r11 = v14101;

    // 0x14238d16d: or r11, rdi
    r11 = v14631;

    // 0x14238d170: or r11, rax
    r11 = v14661;

    // 0x14238d177: add r8, rcx
    r8 = v14699;

    // 0x14238d17a: mov rax, qword ptr [rbp - 0x158]
    rax = v3616;

    // 0x14238d181: mov r9, qword ptr [rbp - 0x160]
    r9 = v3532;

    // 0x14238d188: add rax, r9
    rax = v14739;

    // 0x14238d18b: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v5125;

    // 0x14238d192: add rsi, rsi
    rsi = v14749;

    // 0x14238d195: mov rcx, rax
    rcx = v14741;

    // 0x14238d198: mov r12, rax
    r12 = v14741;

    // 0x14238d19b: sub rcx, rsi
    rcx = v14759;

    // 0x14238d1ad: lea r15, [rcx + rdi]
    r15 = v14788;

    // 0x14238d1b1: mov rax, r15
    rax = v14790;

    // 0x14238d1b4: sub rax, rsi
    rax = v14792;

    // 0x14238d1d2: mov r12, qword ptr [rbp - 0x1f8]
    r12 = v2673;

    // 0x14238d1d9: mov r15, qword ptr [rbp - 0x18]
    r15 = v13616;

    // 0x14238d1e1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13782;

    // 0x14238d212: or rax, rsi
    rax = v14931;

    // 0x14238d23f: mov rdi, qword ptr [rbp - 0x210]
    rdi = v3301;

    // 0x14238d24a: add rsi, rcx
    rsi = v14954;

    // 0x14238d24d: imul rsi, qword ptr [rbp - 0x60]
    rsi = v14976;

    // 0x14238d252: add rcx, rdi
    rcx = v14954;

    // 0x14238d25e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v13280;

    // 0x14238d266: add rax, rdx
    rax = v15022;

    // 0x14238d269: sub rcx, rdx
    rcx = v15012;

    // 0x14238d270: add rcx, rax
    rcx = v15026;

    // 0x14238d28c: mov rdx, qword ptr [rbp - 0x218]
    rdx = v3314;

    // 0x14238d293: sub rdx, rax
    rdx = t123;

    // 0x14238d2a0: add rcx, rdx
    rcx = t124;

    // 0x14238d2a3: imul rcx, qword ptr [rbp - 0x58]
    rcx = v15086;

    // 0x14238d2b5: add rdx, rcx
    rdx = t125;

    // 0x14238d2d2: mov rax, qword ptr [rbp - 0x168]
    rax = v13456;

    // 0x14238d2d9: sub rax, rcx
    rax = v15141;

    // 0x14238d2e6: add r10, rax
    r10 = v15151;

    // 0x14238d2f7: mov rbx, rsi
    rbx = v15020;

    // 0x14238d304: lea r11, [rax + r8]
    r11 = v15169;

    // 0x14238d30d: sub rax, r11
    rax = v15163;

    // 0x14238d31a: lea rdx, [rax + rsi]
    rdx = v15185;

    // 0x14238d31e: mov r9, qword ptr [rbp - 0x10]
    r9 = v13428;

    // 0x14238d326: or r9, r13
    r9 = v14683;

    // 0x14238d32d: add rcx, qword ptr [rbp - 0x170]
    rcx = v3327;

    // 0x14238d341: add rdi, r10
    rdi = v15216;

    // 0x14238d35a: sub rax, rdx
    rax = v15177;

    // 0x14238d35d: add r8, rax
    r8 = v15169;

    // 0x14238d368: sub rax, r8
    rax = v15249;

    // 0x14238d36b: add rax, rsi
    rax = v15185;

    // 0x14238d372: add rcx, qword ptr [rbp - 0x1b8]
    rcx = v3275;

    // 0x14238d379: add rcx, r11
    rcx = v15289;

    // 0x14238d37c: add rcx, rdx
    rcx = v15297;

    // 0x14238d37f: add rcx, r8
    rcx = v15305;

    // 0x14238d382: add rcx, rax
    rcx = v15313;

    // 0x14238d39c: pop rbp
    rbp = v2057;

    // 0x14157e742: mov rbp, rsp
    rbp = v15360;

    // 0x14157e74c: mov rax, qword ptr [r12]
    rax = v14862;

    // 0x14157e757: mov rax, qword ptr [r12 + 8]
    rax = v14875;

    // 0x14157e760: mov rax, qword ptr [r12 + 0x30]
    rax = v14185;

    // 0x14157e775: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14157e784: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x14157e790: mov r14, qword ptr [r12 + 0x198]
    r14 = v15224;

    // 0x14157e7aa: mov rsi, rcx
    rsi = v15479;

    // 0x14157e7d4: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14157e7e7: mov r11, rsi
    r11 = v15481;

    // 0x14157e7ea: mov rax, qword ptr [r12 + 0xe8]
    rax = v14689;

    // 0x14157e7f6: mov r10, qword ptr [r12 + 0xf0]
    r10 = v14729;

    // 0x14157e805: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14157e814: mov rax, qword ptr [r12 + 0x128]
    rax = v15046;

    // 0x14157e823: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14157e832: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14157e841: mov rax, qword ptr [r12 + 0x170]
    rax = v15108;

    // 0x14157e874: add r8, rdi
    r8 = v15643;

    // 0x14157e8ce: mov rsi, r11
    rsi = v15537;

    // 0x14157e8f9: mov rcx, r11
    rcx = v15786;

    // 0x14157e8ff: lea r10, [rax + r11]
    r10 = v15780;

    // 0x14157e91b: add r10, r11
    r10 = v15858;

    // 0x14157e974: mov r8, r13
    r8 = v15483;

    // 0x14157e98f: mov rcx, rdx
    rcx = v16038;

    // 0x14157e9cd: mov r13, qword ptr [rbp - 0x20]
    r13 = v15447;

    // 0x14157e9d1: mov rax, r8
    rax = v15997;

    // 0x14157ea10: imul r8, rdx
    r8 = v16151;

    // 0x14157ea22: imul rsi, qword ptr [rbp - 0x18]
    rsi = t126;

    // 0x14157ea27: mov rdx, rsi
    rdx = v16217;

    // 0x14157ea2a: shr rdx, 0x22
    rdx = t127;

    // 0x14157ea2e: mov rdi, rcx
    rdi = v16052;

    // 0x14157ea3b: adc edx, -1
    rdx = t128;

    // 0x14157ea3e: mov rax, rsi
    rax = v16217;

    // 0x14157ea4b: and rax, r10
    rax = t129;

    // 0x14157ea4e: mov rcx, rsi
    rcx = v16217;

    // 0x14157ea51: sub rcx, rdi
    rcx = t130;

    // 0x14157ea54: and rcx, r10
    rcx = t131;

    // 0x14157ea5a: adc edx, 0
    rdx = t132;

    // 0x14157ea5d: mov eax, edx
    rax = t132;

    // 0x14157ea5f: shr eax, 0x1d
    rax = t133;

    // 0x14157ea62: and eax, 1
    rax = t134;

    // 0x14157ea65: shr rsi, 0x3f
    rsi = t135;

    // 0x14157ea69: mov ebx, esi
    rbx = t136;

    // 0x14157ea6b: xor bl, al
    rbx = t137;

    // 0x14157ea6d: and bl, sil
    rbx = t138;

    // 0x14157ea70: xor bl, al
    rbx = t139;

    // 0x14157ea72: shl rdx, 0x22
    rdx = t140;

    // 0x14157ea76: or rdx, rcx
    rdx = t141;

    // 0x14157ea83: mov r10, rdx
    r10 = v16361;

    // 0x14157ea86: xor r10, r13
    r10 = t142;

    // 0x14157ea89: imul r10, r13
    r10 = t143;

    // 0x14157ea8d: mov rcx, r10
    rcx = v16379;

    // 0x14157ea90: shr rcx, 0x3c
    rcx = t144;

    // 0x14157ea94: mov rax, r10
    rax = v16379;

    // 0x14157ea97: shr rax, 0x20
    rax = t145;

    // 0x14157ea9b: shr rax, cl
    rax = t146;

    // 0x14157eaa8: mov r11, rdx
    r11 = v16361;

    // 0x14157eaab: xor r11, rdi
    r11 = t147;

    // 0x14157eaae: imul r11, rdi
    r11 = t148;

    // 0x14157eab2: mov rcx, r11
    rcx = v16419;

    // 0x14157eab5: shr rcx, 0x3c
    rcx = t149;

    // 0x14157eab9: mov r14, r11
    r14 = v16419;

    // 0x14157eabc: shr r14, 0x20
    r14 = t150;

    // 0x14157eac0: shr r14, cl
    r14 = t151;

    // 0x14157eac3: xor rax, r10
    rax = t152;

    // 0x14157eac6: imul rax, r13
    rax = t153;

    // 0x14157eaca: xor r14, r11
    r14 = t154;

    // 0x14157eacd: imul r14, rdi
    r14 = t155;

    // 0x14157ead1: xor r14, rax
    r14 = t156;

    // 0x14157eade: xor rdi, r14
    rdi = t157;

    // 0x14157eaeb: mov r11, rdx
    r11 = v16361;

    // 0x14157eaee: xor r11, r10
    r11 = t158;

    // 0x14157eaf1: imul r11, r10
    r11 = t159;

    // 0x14157eaf5: mov rcx, r11
    rcx = v16497;

    // 0x14157eaf8: shr rcx, 0x3c
    rcx = t160;

    // 0x14157eafc: mov r14, r11
    r14 = v16497;

    // 0x14157eaff: shr r14, 0x20
    r14 = t161;

    // 0x14157eb03: shr r14, cl
    r14 = t162;

    // 0x14157eb06: xor r14, r11
    r14 = t163;

    // 0x14157eb09: imul r14, r10
    r14 = t164;

    // 0x14157eb0d: xor r14, rax
    r14 = t165;

    // 0x14157eb1a: xor r10, r14
    r10 = t166;

    // 0x14157eb1d: or r10, rdi
    r10 = t167;

    // 0x14157eb2a: xor rdx, rdi
    rdx = t168;

    // 0x14157eb2d: imul rdx, rdi
    rdx = t169;

    // 0x14157eb31: mov rcx, rdx
    rcx = v16569;

    // 0x14157eb34: shr rcx, 0x3c
    rcx = t170;

    // 0x14157eb38: mov r11, rdx
    r11 = v16569;

    // 0x14157eb3b: shr r11, 0x20
    r11 = t171;

    // 0x14157eb3f: shr r11, cl
    r11 = t172;

    // 0x14157eb42: xor r11, rdx
    r11 = t173;

    // 0x14157eb45: imul r11, rdi
    r11 = t174;

    // 0x14157eb49: xor r11, rax
    r11 = t175;

    // 0x14157eb56: xor rax, r11
    rax = t176;

    // 0x14157eb59: or rax, r10
    rax = t177;

    // 0x14157eb5c: not bl
    rbx = t178;

    // 0x14157eb5e: setne al
    rax = t179;

    // 0x14157eb61: and al, bl
    rax = t180;

    // 0x14157eb63: mov ecx, esi
    rcx = t181;

    // 0x14157eb65: xor cl, al
    rcx = t182;

    // 0x14157eb67: and cl, sil
    rcx = t183;

    // 0x14157eb7d: xor cl, al
    rcx = t184;

    // 0x14157eb7f: movzx eax, cl
    rax = t185;

    // 0x14157eb86: imul r12, rax
    r12 = t186;

    // 0x14157eb8a: add rdx, r12
    rdx = t187;

    // 0x14157eb8d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15447;

    // 0x14157eb97: mov r8, qword ptr [rbp - 0x10]
    r8 = v15774;

    // 0x14157eb9f: add r9, rdx
    r9 = v16730;

    // 0x14157ebba: mov r13, qword ptr [rbp - 0x90]
    r13 = v15460;

    // 0x14157ebc4: mov r12, qword ptr [rbp - 0x38]
    r12 = v16122;

    // 0x14157ebc8: mov rax, r12
    rax = v16767;

    // 0x14157ebeb: add rdi, rcx
    rdi = v16804;

    // 0x14157ec05: mov rdx, r10
    rdx = v16754;

    // 0x14157ec0f: mov rcx, rdx
    rcx = v16840;

    // 0x14157ec16: mov r9, rdx
    r9 = v16840;

    // 0x14157ec3e: mov rdx, r10
    rdx = v16754;

    // 0x14157ec41: mov r14, r10
    r14 = v16754;

    // 0x14157ec4b: mov rcx, rdx
    rcx = v16903;

    // 0x14157ec52: mov rbx, rdx
    rbx = v16903;

    // 0x14157ec7d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v16161;

    // 0x14157eca7: mov rdx, r14
    rdx = v16894;

    // 0x14157ecb1: mov rcx, rdx
    rcx = v17019;

    // 0x14157ecb8: mov rbx, rdx
    rbx = v17019;

    // 0x14157ecf7: mov rdx, r14
    rdx = v16894;

    // 0x14157ed05: mov rcx, rdx
    rcx = v17133;

    // 0x14157ed0c: mov r11, rdx
    r11 = v17133;

    // 0x14157ed13: shr r11, cl
    r11 = v17148;

    // 0x14157ed55: mov r11, rax
    r11 = v17227;

    // 0x14157ed6c: sub rax, rsi
    rax = v17260;

    // 0x14157ed7f: mov r12, qword ptr [rbp - 0x40]
    r12 = v16105;

    // 0x14157ed83: imul rcx, r12
    rcx = v17278;

    // 0x14157ed8a: sub r8, rsi
    r8 = v17300;

    // 0x14157ed91: add r10, rsi
    r10 = v17316;

    // 0x14157ed9c: add r10, r8
    r10 = v17332;

    // 0x14157eddd: imul rdx, r12
    rdx = v17380;

    // 0x14157edf2: mov rax, r14
    rax = v16894;

    // 0x14157edfc: mov rcx, rax
    rcx = v17440;

    // 0x14157ee03: mov rsi, rax
    rsi = v17440;

    // 0x14157ee10: mov rbx, rsi
    rbx = v17469;

    // 0x14157ee1d: mov r8, qword ptr [rbp - 0xa0]
    r8 = v15552;

    // 0x14157ee24: mov rdi, r8
    rdi = v17480;

    // 0x14157ee27: xor rdi, rsi
    rdi = v17478;

    // 0x14157ee2e: mov rcx, rdi
    rcx = v17491;

    // 0x14157ee35: mov rax, rdi
    rax = v17491;

    // 0x14157ee5e: mov rdi, r8
    rdi = v17480;

    // 0x14157ee61: xor rdi, rsi
    rdi = v17553;

    // 0x14157ee68: mov rcx, rdi
    rcx = v17564;

    // 0x14157ee6f: mov rdx, rdi
    rdx = v17564;

    // 0x14157ee8d: mov rdi, r8
    rdi = v17480;

    // 0x14157ee90: mov r9, r8
    r9 = v17480;

    // 0x14157ee93: xor rdi, rsi
    rdi = v17611;

    // 0x14157ee9a: mov rcx, rdi
    rcx = v17624;

    // 0x14157eea1: mov r8, rdi
    r8 = v17624;

    // 0x14157eef3: mov r8, r9
    r8 = v17615;

    // 0x14157eef6: mov r11, r9
    r11 = v17615;

    // 0x14157eef9: xor r8, rdi
    r8 = v17719;

    // 0x14157ef00: mov rcx, r8
    rcx = v17732;

    // 0x14157ef07: mov r9, r8
    r9 = v17732;

    // 0x14157ef32: mov r9, rcx
    r9 = v17793;

    // 0x14157ef46: mov rdi, r11
    rdi = v17723;

    // 0x14157ef49: xor rdi, rsi
    rdi = v17813;

    // 0x14157ef50: mov rcx, rdi
    rcx = v17824;

    // 0x14157ef57: mov r8, rdi
    r8 = v17824;

    // 0x14157ef5e: shr r8, cl
    r8 = v17839;

    // 0x14157ef72: mov rax, r8
    rax = v17864;

    // 0x14157ef75: sub rax, rdx
    rax = v17882;

    // 0x14157ef89: mov r9, rcx
    r9 = v17902;

    // 0x14157ef96: mov r8, qword ptr [rbp - 0xa8]
    r8 = v15421;

    // 0x14157ef9d: mov rsi, r8
    rsi = v17910;

    // 0x14157efa7: mov rcx, rsi
    rcx = v17921;

    // 0x14157efae: mov rdi, rsi
    rdi = v17921;

    // 0x14157efb8: add r9, rdx
    r9 = v17699;

    // 0x14157efbb: mov r11, r9
    r11 = v17950;

    // 0x14157efcf: mov rdx, r8
    rdx = v17910;

    // 0x14157efd9: mov rcx, rdx
    rcx = v17982;

    // 0x14157efe0: mov rsi, rdx
    rsi = v17982;

    // 0x14157f001: mov rbx, rax
    rbx = v18031;

    // 0x14157f015: mov rsi, r8
    rsi = v17910;

    // 0x14157f01f: mov rcx, rsi
    rcx = v18062;

    // 0x14157f026: mov rax, rsi
    rax = v18062;

    // 0x14157f044: mov rsi, r8
    rsi = v17910;

    // 0x14157f047: mov r14, r8
    r14 = v17910;

    // 0x14157f051: mov rcx, rsi
    rcx = v18122;

    // 0x14157f058: mov r9, rsi
    r9 = v18122;

    // 0x14157f0a8: mov r15, r11
    r15 = v17958;

    // 0x14157f0ab: sub r8, r11
    r8 = v18229;

    // 0x14157f0ae: imul r8, rax
    r8 = v18233;

    // 0x14157f0b2: mov rax, rcx
    rax = v18153;

    // 0x14157f0c0: mov r11, rcx
    r11 = v18268;

    // 0x14157f0cd: mov rdx, r14
    rdx = v18113;

    // 0x14157f0d7: mov rcx, rdx
    rcx = v18283;

    // 0x14157f0de: mov r9, rdx
    r9 = v18283;

    // 0x14157f100: mov rax, r9
    rax = v18341;

    // 0x14157f103: sub rax, r15
    rax = v18359;

    // 0x14157f106: mov r12, r15
    r12 = v18231;

    // 0x14157f11a: mov r14, qword ptr [rbp - 0x30]
    r14 = v15786;

    // 0x14157f11e: mov rbx, r14
    rbx = v18392;

    // 0x14157f121: xor rbx, r9
    rbx = v18390;

    // 0x14157f128: mov rcx, rbx
    rcx = v18403;

    // 0x14157f12f: mov rdx, rbx
    rdx = v18403;

    // 0x14157f157: mov r9, r14
    r9 = v18392;

    // 0x14157f15a: xor r9, rax
    r9 = v18453;

    // 0x14157f161: mov rcx, r9
    rcx = v18464;

    // 0x14157f168: mov rbx, r9
    rbx = v18464;

    // 0x14157f193: mov rdx, r14
    rdx = v18392;

    // 0x14157f196: xor rdx, rax
    rdx = v18520;

    // 0x14157f19d: mov rcx, rdx
    rcx = v18531;

    // 0x14157f1a4: mov r15, rdx
    r15 = v18531;

    // 0x14157f1cc: mov r13, qword ptr [rbp - 0x10]
    r13 = v15774;

    // 0x14157f1d3: lea rax, [r8 + rdi]
    rax = v18241;

    // 0x14157f1de: lea rsi, [rax + r12]
    rsi = v18602;

    // 0x14157f20c: mov rax, r14
    rax = v18392;

    // 0x14157f20f: xor rax, r15
    rax = v18653;

    // 0x14157f216: mov rcx, rax
    rcx = v18664;

    // 0x14157f21d: mov r12, rax
    r12 = v18664;

    // 0x14157f231: mov r11, qword ptr [rbp - 0x60]
    r11 = v17410;

    // 0x14157f261: mov r10, rcx
    r10 = v18749;

    // 0x14157f26e: mov r9, r14
    r9 = v18392;

    // 0x14157f271: xor r9, rax
    r9 = v18758;

    // 0x14157f278: mov rcx, r9
    rcx = v18769;

    // 0x14157f27f: mov r14, r9
    r14 = v18769;

    // 0x14157f29a: mov rax, r14
    rax = v18809;

    // 0x14157f29d: mov r9, qword ptr [rbp - 0x38]
    r9 = v18231;

    // 0x14157f2a1: sub rax, r9
    rax = v18827;

    // 0x14157f2a7: sub rax, rdi
    rax = v18839;

    // 0x14157f2aa: sub rax, rdx
    rax = v18847;

    // 0x14157f2ba: mov rdi, qword ptr [rbp - 0x68]
    rdi = v16695;

    // 0x14157f2be: and dil, r13b
    rdi = t188;

    // 0x14157f2c9: add rsi, rdx
    rsi = v18615;

    // 0x14157f2cc: add rsi, rcx
    rsi = v18897;

    // 0x14157f2dc: add r9, qword ptr [rbp - 0xc0]
    r9 = v15382;

    // 0x14157f2ea: add r9, rdx
    r9 = v18931;

    // 0x14157f2ed: add r9, rcx
    r9 = v18939;

    // 0x14157f2fc: add r9, rax
    r9 = v18947;

    // 0x14157f303: mov rax, qword ptr [rbp - 0x48]
    rax = v16995;

    // 0x14157f312: or r10, qword ptr [rbp - 0x40]
    r10 = v18627;

    // 0x14157f31a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v18211;

    // 0x14157f31e: mov r8, rdi
    r8 = v19029;

    // 0x14157f321: mov r15, qword ptr [rbp - 0x98]
    r15 = v17793;

    // 0x14157f328: or r8, r15
    r8 = v19031;

    // 0x14157f32b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v18312;

    // 0x14157f32f: or r8, rdx
    r8 = v19035;

    // 0x14157f332: or r8, r10
    r8 = v19044;

    // 0x14157f335: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v17210;

    // 0x14157f343: or rsi, r15
    rsi = v19058;

    // 0x14157f349: mov r8, qword ptr [rbp - 0x28]
    r8 = v15408;

    // 0x14157f34d: imul rsi, r8
    rsi = v19092;

    // 0x14157f351: mov rax, rdx
    rax = v19042;

    // 0x14157f354: or rax, rdi
    rax = v19029;

    // 0x14157f357: mov rcx, rdi
    rcx = v19029;

    // 0x14157f364: imul r14, r8
    r14 = t189;

    // 0x14157f372: mov r13, rsi
    r13 = v19094;

    // 0x14157f375: imul rsi, rdx
    rsi = t190;

    // 0x14157f379: add r14, rsi
    r14 = t191;

    // 0x14157f37c: imul r14, rax
    r14 = v19123;

    // 0x14157f380: mov rdx, qword ptr [rbp - 0x18]
    rdx = v15539;

    // 0x14157f384: imul rax, rdx
    rax = v19135;

    // 0x14157f392: imul r10, rax
    r10 = t192;

    // 0x14157f396: add r10, rdx
    r10 = t193;

    // 0x14157f3a3: imul rdx, rdi
    rdx = t194;

    // 0x14157f3a7: mov rdi, rdx
    rdi = v19157;

    // 0x14157f3b4: imul r11, rax
    r11 = t195;

    // 0x14157f3c6: mov rbx, qword ptr [rbp - 0x58]
    rbx = v15395;

    // 0x14157f3ca: imul r8, rbx
    r8 = t196;

    // 0x14157f3ce: mov r9, qword ptr [rbp - 0x128]
    r9 = v15434;

    // 0x14157f3d5: sub r8, r9
    r8 = t197;

    // 0x14157f3dd: add r8, r9
    r8 = v19188;

    // 0x14157f3e0: sub rbx, r8
    rbx = t198;

    // 0x14157f3e7: mov r12, qword ptr [rbp - 0x120]
    r12 = v15604;

    // 0x14157f3ee: sub r12, r8
    r12 = t199;

    // 0x14157f3f1: sub r12, r15
    r12 = v19224;

    // 0x14157f3f4: imul r12, rcx
    r12 = v19232;

    // 0x14157f3f8: sub rbx, r15
    rbx = v19210;

    // 0x14157f3fb: sub rbx, r12
    rbx = t200;

    // 0x14157f3fe: mov rdx, qword ptr [rbp - 0x10]
    rdx = v18955;

    // 0x14157f402: mov rax, rdx
    rax = v19260;

    // 0x14157f405: mov rcx, qword ptr [rbp - 0x68]
    rcx = v19011;

    // 0x14157f409: or rax, rcx
    rax = v19264;

    // 0x14157f410: add rdi, r11
    rdi = t201;

    // 0x14157f417: or rcx, qword ptr [rbp - 0x70]
    rcx = v18312;

    // 0x14157f41b: or rcx, rdx
    rcx = v19260;

    // 0x14157f41e: mov rax, rdx
    rax = v19260;

    // 0x14157f425: add r15, r8
    r15 = v19202;

    // 0x14157f428: add r15, r12
    r15 = t202;

    // 0x14157f42b: add r15, rcx
    r15 = v19324;

    // 0x14157f43b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v15408;

    // 0x14157f43f: imul rcx, rdx
    rcx = t203;

    // 0x14157f44d: imul r13, r8
    r13 = t204;

    // 0x14157f451: add r13, rcx
    r13 = t205;

    // 0x14157f454: mov rcx, rdx
    rcx = v19349;

    // 0x14157f457: imul rcx, r8
    rcx = t206;

    // 0x14157f45b: add rcx, rsi
    rcx = t207;

    // 0x14157f45e: add r13, r14
    r13 = t208;

    // 0x14157f461: sub rcx, r14
    rcx = t209;

    // 0x14157f464: mov rdx, qword ptr [rbp - 0x58]
    rdx = v19266;

    // 0x14157f46c: add rcx, r13
    rcx = v19383;

    // 0x14157f473: mov rsi, qword ptr [rbp - 0x30]
    rsi = v19060;

    // 0x14157f47b: or rsi, rax
    rsi = v19426;

    // 0x14157f48c: imul rcx, rsi
    rcx = v19451;

    // 0x14157f49d: imul rbx, qword ptr [rbp - 0xa8]
    rbx = v15421;

    // 0x14157f4af: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15447;

    // 0x14157f4ce: mov rax, qword ptr [rbp - 0x90]
    rax = v15460;

    // 0x14157f4d8: mov r12, rsi
    r12 = v19475;

    // 0x14157f4db: sub r12, r9
    r12 = t210;

    // 0x14157f4de: add r12, rcx
    r12 = t211;

    // 0x14157f4e1: mov r14, qword ptr [rbp - 0x78]
    r14 = v18211;

    // 0x14157f4e5: imul r12, r14
    r12 = v19510;

    // 0x14157f4e9: sub r8, r9
    r8 = t212;

    // 0x14157f4ec: sub r8, r12
    r8 = t213;

    // 0x14157f4f9: add r13, r8
    r13 = t214;

    // 0x14157f4fc: mov r11, qword ptr [rbp - 0x70]
    r11 = v18312;

    // 0x14157f504: add r13, r12
    r13 = v19520;

    // 0x14157f507: add r9, r13
    r9 = t215;

    // 0x14157f50a: neg r13
    r13 = t216;

    // 0x14157f511: add r13, r9
    r13 = v19564;

    // 0x14157f514: add r10, rdi
    r10 = v19147;

    // 0x14157f517: mov r8, qword ptr [rbp - 0x18]
    r8 = v19165;

    // 0x14157f51b: sub r8, rdi
    r8 = v19600;

    // 0x14157f51e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v18955;

    // 0x14157f526: add r8, r10
    r8 = v19592;

    // 0x14157f531: mov r9, rax
    r9 = v19491;

    // 0x14157f53c: mov r10, rsi
    r10 = v19662;

    // 0x14157f53f: mov r12, qword ptr [rbp - 0xa0]
    r12 = v15552;

    // 0x14157f546: sub r10, r12
    r10 = v19669;

    // 0x14157f549: imul r10, r14
    r10 = v19673;

    // 0x14157f54d: lea rcx, [r10 + r12]
    rcx = v19681;

    // 0x14157f574: add rcx, r8
    rcx = v19685;

    // 0x14157f577: add r8, r10
    r8 = v19681;

    // 0x14157f587: mov rax, qword ptr [rbp - 0x118]
    rax = v16052;

    // 0x14157f5ab: add rcx, r8
    rcx = v19711;

    // 0x14157f5ae: sub r12, r8
    r12 = v19727;

    // 0x14157f5b1: sub r10, r8
    r10 = v19761;

    // 0x14157f5b4: mov r8, r12
    r8 = v19777;

    // 0x14157f5bc: add rcx, r8
    rcx = v19769;

    // 0x14157f5bf: sub r10, r8
    r10 = v19785;

    // 0x14157f5c6: add r10, rcx
    r10 = v19799;

    // 0x14157f5d3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v19433;

    // 0x14157f5d7: imul rcx, rdi
    rcx = v19827;

    // 0x14157f5e8: imul r12, qword ptr [rbp - 0x130]
    r12 = v15565;

    // 0x14157f5f0: mov rax, qword ptr [rbp - 0xd8]
    rax = v18191;

    // 0x14157f619: mov rax, qword ptr [rbp - 0x38]
    rax = v18972;

    // 0x14157f629: mov r8, qword ptr [rbp - 0xb0]
    r8 = v14860;

    // 0x14157f637: mov rax, qword ptr [rbp - 0x28]
    rax = v19405;

    // 0x14157f64a: mov rax, qword ptr [rbp - 0x18]
    rax = v19616;

    // 0x14157f663: setne al
    rax = t217;

    // 0x14157f666: or al, dl
    rax = t217;

    // 0x14157f668: and al, cl
    rax = t218;

    // 0x14157f66d: or rax, qword ptr [rbp - 0x58]
    rax = v19266;

    // 0x14157f689: add rax, rcx
    rax = v20020;

    // 0x14157f6a5: imul rax, rdi
    rax = v20045;

    // 0x14157f6b6: imul rcx, qword ptr [rbp - 0x140]
    rcx = v15591;

    // 0x14157f704: mov r10, r9
    r10 = v20138;

    // 0x14157f711: mov rcx, qword ptr [rbp - 0x88]
    rcx = v15617;

    // 0x14157f718: imul rdx, rcx
    rdx = t219;

    // 0x14157f71c: mov rax, qword ptr [rbp - 0x80]
    rax = v16894;

    // 0x14157f720: sub rdx, rax
    rdx = t220;

    // 0x14157f723: mov r8, qword ptr [rbp - 0x50]
    r8 = v17227;

    // 0x14157f72b: add rax, rdx
    rax = v20155;

    // 0x14157f72e: sub rcx, rax
    rcx = t221;

    // 0x14157f738: mov rsi, rax
    rsi = v20171;

    // 0x14157f73b: mov rax, rcx
    rax = v20179;

    // 0x14157f73e: mov r15, qword ptr [rbp - 0x98]
    r15 = v17793;

    // 0x14157f75e: sub r10, rax
    r10 = v20225;

    // 0x14157f761: mov r12, qword ptr [rbp - 0x78]
    r12 = v18211;

    // 0x14157f765: imul r10, r12
    r10 = v20233;

    // 0x14157f76c: sub r9, rax
    r9 = v20247;

    // 0x14157f772: add r10, rax
    r10 = v20243;

    // 0x14157f775: mov rcx, qword ptr [rbp - 0x110]
    rcx = v17524;

    // 0x14157f77c: mov rsi, qword ptr [rbp - 0x108]
    rsi = v17864;

    // 0x14157f797: add rax, rcx
    rax = v20279;

    // 0x14157f79a: mov rcx, qword ptr [rbp - 0x100]
    rcx = v18341;

    // 0x14157f7b1: mov r13, r11
    r13 = v19550;

    // 0x14157f7b8: add rsi, rax
    rsi = v20305;

    // 0x14157f7c8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18627;

    // 0x14157f7d4: add rax, rsi
    rax = v20339;

    // 0x14157f7d7: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v18809;

    // 0x14157f7ee: mov rdi, qword ptr [rbp - 0x60]
    rdi = v18756;

    // 0x14157f7f9: sub rax, r11
    rax = v20408;

    // 0x14157f825: add r14, rbx
    r14 = v20451;

    // 0x14157f82c: sub rbx, r14
    rbx = v20447;

    // 0x14157f839: add r15, rbx
    r15 = v20473;

    // 0x14157f83c: imul r15, r12
    r15 = v20475;

    // 0x14157f840: mov rax, r13
    rax = v20333;

    // 0x14157f85c: add rdx, r10
    rdx = v20271;

    // 0x14157f85f: add rdx, r9
    rdx = v20509;

    // 0x14157f865: mov rax, rcx
    rax = v20357;

    // 0x14157f86c: sub rbx, r13
    rbx = v20493;

    // 0x14157f880: sub rbx, rcx
    rbx = v20539;

    // 0x14157f88a: sub rbx, r12
    rbx = v20561;

    // 0x14157f89a: mov rax, qword ptr [rbp - 0x10]
    rax = v18955;

    // 0x14157f89e: mov r8, qword ptr [rbp - 0x48]
    r8 = v20426;

    // 0x14157f8aa: or rax, rdi
    rax = v20402;

    // 0x14157f8ad: mov rdi, qword ptr [rbp - 0x88]
    rdi = v20179;

    // 0x14157f8b4: sub rdi, r10
    rdi = t222;

    // 0x14157f8b7: sub rdi, r9
    rdi = v20620;

    // 0x14157f8ba: sub rdi, rdx
    rdi = v20628;

    // 0x14157f8c5: add r10, r9
    r10 = v20648;

    // 0x14157f8c8: add r10, rdx
    r10 = v20656;

    // 0x14157f8cb: add r10, rax
    r10 = v20664;

    // 0x14157f8ce: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v14860;

    // 0x14157f8e3: add rsi, qword ptr [rbp - 0x28]
    rsi = v20693;

    // 0x14157f8e7: add rsi, r11
    rsi = v20701;

    // 0x14157f8f7: add rax, r8
    rax = v20719;

    // 0x14157f910: add rax, qword ptr [rbp - 0xb8]
    rax = v15520;

    // 0x14157f917: add rax, r14
    rax = v20752;

    // 0x14157f91d: add rax, r13
    rax = v20768;

    // 0x14157f920: add rax, rcx
    rax = v20776;

    // 0x14157f923: add rax, r12
    rax = v20784;

    // 0x14157f926: add rax, rbx
    rax = v20792;

    // 0x14157f93a: mov r12, rdx
    r12 = v20680;

    // 0x14157f944: pop rbp
    rbp = v15355;

    // 0x14041e9f4: mov rsp, r12
    rsp = v20826;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19332;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v19919;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v19467;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v19584;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v19954;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19819;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v19845;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v20030;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v20061;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v20672;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v20910;

    // 0x1401b0888: mov rdi, rcx
    rdi = v20854;

    // 0x1401b0895: mov rdx, rcx
    rdx = v20854;

    // 0x1401b0898: imul rdx, rax
    rdx = t223;

    // 0x1401b089c: mov rbx, rdx
    rbx = v20984;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t224;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v20984;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t225;

    // 0x1401b08aa: shr rbx, cl
    rbx = t226;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t227;

    // 0x1401b08b0: imul rbx, rax
    rbx = t228;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t229;

    // 0x1401b08c1: imul rax, rbx
    rax = t230;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t231;

    // 0x1401b08d2: xor rcx, rax
    rcx = t232;

    // 0x1401b08df: imul rax, rbx
    rax = t233;

    // 0x1401b08ed: xor r8, rax
    r8 = t234;

    // 0x1401b08fa: imul rax, rbx
    rax = t235;

    // 0x1401b0905: sub r9, rax
    r9 = t236;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee77 = t244;
    *(uint8_t*)0x7fff001fee76 = t245;
    *(uint8_t*)0x7fff001fee75 = t246;
    *(uint8_t*)0x7fff001fee74 = t247;
    *(uint8_t*)0x7fff001fee73 = t248;
    *(uint8_t*)0x7fff001fee72 = t249;
    *(uint8_t*)0x7fff001fee71 = t250;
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
    *(uint8_t*)0x7fff001fee97 = t251;
    *(uint8_t*)0x7fff001fee96 = t252;
    *(uint8_t*)0x7fff001fee95 = t253;
    *(uint8_t*)0x7fff001fee94 = t254;
    *(uint8_t*)0x7fff001fee93 = t255;
    *(uint8_t*)0x7fff001fee92 = t256;
    *(uint8_t*)0x7fff001fee91 = t257;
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
    *(uint8_t*)0x7fff001feecf = t258;
    *(uint8_t*)0x7fff001feece = t259;
    *(uint8_t*)0x7fff001feecd = t260;
    *(uint8_t*)0x7fff001feecc = t261;
    *(uint8_t*)0x7fff001feecb = t262;
    *(uint8_t*)0x7fff001feeca = t263;
    *(uint8_t*)0x7fff001feec9 = t264;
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
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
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
    *(uint8_t*)0x7fff001fef2f = t272;
    *(uint8_t*)0x7fff001fef2e = t273;
    *(uint8_t*)0x7fff001fef2d = t274;
    *(uint8_t*)0x7fff001fef2c = t275;
    *(uint8_t*)0x7fff001fef2b = t276;
    *(uint8_t*)0x7fff001fef2a = t277;
    *(uint8_t*)0x7fff001fef29 = t278;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t279;
    *(uint8_t*)0x7fff001fef3e = t280;
    *(uint8_t*)0x7fff001fef3d = t281;
    *(uint8_t*)0x7fff001fef3c = t282;
    *(uint8_t*)0x7fff001fef3b = t283;
    *(uint8_t*)0x7fff001fef3a = t284;
    *(uint8_t*)0x7fff001fef39 = t285;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t286;
    *(uint8_t*)0x7fff001fef46 = t287;
    *(uint8_t*)0x7fff001fef45 = t288;
    *(uint8_t*)0x7fff001fef44 = t289;
    *(uint8_t*)0x7fff001fef43 = t290;
    *(uint8_t*)0x7fff001fef42 = t291;
    *(uint8_t*)0x7fff001fef41 = t292;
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
    *(uint8_t*)0x7fff001fef67 = t293;
    *(uint8_t*)0x7fff001fef66 = t294;
    *(uint8_t*)0x7fff001fef65 = t295;
    *(uint8_t*)0x7fff001fef64 = t296;
    *(uint8_t*)0x7fff001fef63 = t297;
    *(uint8_t*)0x7fff001fef62 = t298;
    *(uint8_t*)0x7fff001fef61 = t299;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t300;
    *(uint8_t*)0x7fff001fef96 = t301;
    *(uint8_t*)0x7fff001fef95 = t302;
    *(uint8_t*)0x7fff001fef94 = t303;
    *(uint8_t*)0x7fff001fef93 = t304;
    *(uint8_t*)0x7fff001fef92 = t305;
    *(uint8_t*)0x7fff001fef91 = t306;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t307;
    *(uint8_t*)0x7fff001fef9e = t308;
    *(uint8_t*)0x7fff001fef9d = t309;
    *(uint8_t*)0x7fff001fef9c = t310;
    *(uint8_t*)0x7fff001fef9b = t311;
    *(uint8_t*)0x7fff001fef9a = t312;
    *(uint8_t*)0x7fff001fef99 = t313;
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
    *(uint8_t*)0x7fff001fefb7 = t314;
    *(uint8_t*)0x7fff001fefb6 = t315;
    *(uint8_t*)0x7fff001fefb5 = t316;
    *(uint8_t*)0x7fff001fefb4 = t317;
    *(uint8_t*)0x7fff001fefb3 = t318;
    *(uint8_t*)0x7fff001fefb2 = t319;
    *(uint8_t*)0x7fff001fefb1 = t320;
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

    // 0x140489135: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142019026: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142019037: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14238af5b: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14238af88: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t321;
    *(uint8_t*)0x7fff001fed2e = t322;
    *(uint8_t*)0x7fff001fed2d = t323;
    *(uint8_t*)0x7fff001fed2c = t324;
    *(uint8_t*)0x7fff001fed2b = t325;
    *(uint8_t*)0x7fff001fed2a = t326;
    *(uint8_t*)0x7fff001fed29 = t327;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x14238af9b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeb008f7bf62053b9;

    // 0x14238afa1: mov dword ptr [rbp - 0x198], edx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x1;
    *(uint32_t*)0x7fff001fec98 = 0x1;

    // 0x14238afb4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeb008f7bf62053ba;

    // 0x14238b0a8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238b0bf: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v2913;

    // 0x14238b0e6: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t328;
    *(uint8_t*)0x7fff001fec46 = t329;
    *(uint8_t*)0x7fff001fec45 = t330;
    *(uint8_t*)0x7fff001fec44 = t331;
    *(uint8_t*)0x7fff001fec43 = t332;
    *(uint8_t*)0x7fff001fec42 = t333;
    *(uint8_t*)0x7fff001fec41 = t334;
    *(uint64_t*)0x7fff001fec40 = v3211;

    // 0x14238b0f6: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t335;
    *(uint8_t*)0x7fff001fec36 = t336;
    *(uint8_t*)0x7fff001fec35 = t337;
    *(uint8_t*)0x7fff001fec34 = t338;
    *(uint8_t*)0x7fff001fec33 = t339;
    *(uint8_t*)0x7fff001fec32 = t340;
    *(uint8_t*)0x7fff001fec31 = t341;
    *(uint64_t*)0x7fff001fec30 = v3228;

    // 0x14238b110: mov qword ptr [rbp - 0x1f8], r12
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x7f;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x1f;
    *(uint8_t*)0x7fff001fec39 = 0xee;
    *(uint64_t*)0x7fff001fec38 = v2673;

    // 0x14238b12a: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x3d;
    *(uint64_t*)0x7fff001fec78 = v3275;

    // 0x14238b138: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t342;
    *(uint8_t*)0x7fff001fec2e = t343;
    *(uint8_t*)0x7fff001fec2d = t344;
    *(uint8_t*)0x7fff001fec2c = t345;
    *(uint8_t*)0x7fff001fec2b = t346;
    *(uint8_t*)0x7fff001fec2a = t347;
    *(uint8_t*)0x7fff001fec29 = t348;
    *(uint64_t*)0x7fff001fec28 = v3288;

    // 0x14238b146: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3301;

    // 0x14238b154: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t349;
    *(uint8_t*)0x7fff001fec1e = t350;
    *(uint8_t*)0x7fff001fec1d = t351;
    *(uint8_t*)0x7fff001fec1c = t352;
    *(uint8_t*)0x7fff001fec1b = t353;
    *(uint8_t*)0x7fff001fec1a = t354;
    *(uint8_t*)0x7fff001fec19 = t355;
    *(uint64_t*)0x7fff001fec18 = v3314;

    // 0x14238b15e: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v3327;

    // 0x14238b165: mov qword ptr [rax + r11], rbx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2913;

    // 0x14238b1c8: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3448;

    // 0x14238b211: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3532;

    // 0x14238b25a: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3616;

    // 0x14238b2a3: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3700;

    // 0x14238b2b4: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v2796;

    // 0x14238b2be: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v3273;

    // 0x14238b2cb: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3746;

    // 0x14238b2f5: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3794;

    // 0x14238b309: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3823;

    // 0x14238b314: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2862;

    // 0x14238b391: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3857;

    // 0x14238b3cb: mov qword ptr [rbp - 0x168], r13
    *(uint64_t*)0x7fff001fecc8 = v4055;

    // 0x14238b3d2: add qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x99;
    *(uint8_t*)0x7fff001fecc6 = 0x1c;
    *(uint8_t*)0x7fff001fecc5 = 0xae;
    *(uint8_t*)0x7fff001fecc4 = 0xaf;
    *(uint8_t*)0x7fff001fecc3 = 0x10;
    *(uint8_t*)0x7fff001fecc2 = 0xb3;
    *(uint8_t*)0x7fff001fecc1 = 0xef;
    *(uint64_t*)0x7fff001fecc0 = v3327;

    // 0x14238b3dc: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3146;

    // 0x14238b3e9: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4111;

    // 0x14238b42e: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4196;

    // 0x14238b452: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4235;

    // 0x14238b464: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t356;
    *(uint8_t*)0x7fff001fee16 = t357;
    *(uint8_t*)0x7fff001fee15 = t358;
    *(uint8_t*)0x7fff001fee14 = t359;
    *(uint8_t*)0x7fff001fee13 = t360;
    *(uint8_t*)0x7fff001fee12 = t361;
    *(uint8_t*)0x7fff001fee11 = t362;
    *(uint64_t*)0x7fff001fee10 = v3271;

    // 0x14238b4e8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238b4f3: mov dword ptr [rbp - 0x194], ebx
    *(uint8_t*)0x7fff001fec9f = 0x7f;
    *(uint8_t*)0x7fff001fec9e = 0xff;
    *(uint8_t*)0x7fff001fec9d = 0xff;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint32_t*)0x7fff001fec9c = 0x7fffffff;

    // 0x14238b56b: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4377;

    // 0x14238b5ee: mov dword ptr [rbp - 0x190], r10d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x14238b5ff: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4730;

    // 0x14238b60d: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4752;

    // 0x14238b64a: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4839;

    // 0x14238b6b5: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4929;

    // 0x14238b6c7: cmp r8, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238b6d4: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fed60 = v4865;

    // 0x14238b70e: cmp rdx, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238b718: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v4975;

    // 0x14238b73d: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v5125;

    // 0x14238b753: mov dword ptr [rbp - 0x138], edi
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x14238b765: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5176;

    // 0x14238b76e: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v5198;

    // 0x14238b79b: mov qword ptr [rbp - 0x148], r14
    *(uint64_t*)0x7fff001fece8 = v5117;

    // 0x14238b7aa: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v5288;

    // 0x14238b7c6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5323;

    // 0x14238b800: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238b812: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238b826: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5469;

    // 0x14238b82d: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238b838: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x3c74b;

    // 0x14238b85f: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238b8ab: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5633;

    // 0x14238b8b9: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5621;

    // 0x14238b8d4: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5688;

    // 0x14238b8e5: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5710;

    // 0x14238b8f1: mov dword ptr [rbp - 0x18c], eax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x14238b8fe: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5748;

    // 0x14238b920: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v5795;

    // 0x14238b938: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5828;

    // 0x14238b963: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238b97a: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238b98e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5970;

    // 0x14238b992: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238b998: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x26069;

    // 0x14238b9b7: cmp rax, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238b9cb: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6073;

    // 0x14238b9e0: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6093;

    // 0x14238ba09: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6151;

    // 0x14238ba12: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6173;

    // 0x14238ba19: mov dword ptr [rbp - 0x188], ecx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x14238ba43: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v6256;

    // 0x14238ba54: mov qword ptr [rbp - 0x130], rbx
    *(uint64_t*)0x7fff001fed00 = v6287;

    // 0x14238ba8b: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238ba99: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238bab5: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238babc: cmp edx, eax
    *(bytes<0>*)<sym> = 0x32b00;

    // 0x14238baf9: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v6527;

    // 0x14238bb23: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6565;

    // 0x14238bb30: mov qword ptr [rbp - 0x140], r11
    *(uint64_t*)0x7fff001fecf0 = v6576;

    // 0x14238bb6e: cmp r11w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238bb78: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238bba6: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238bbbc: cmp r10w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238bbe3: test r14d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238bc4a: cmp ax, di
    *(bytes<0>*)<sym> = 0xeb19;

    // 0x14238bc9e: cmp r9w, bx
    *(bytes<0>*)<sym> = 0xc9;

    // 0x14238bca6: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v7175;

    // 0x14238bccc: cmp r11w, cx
    *(bytes<0>*)<sym> = 0xb19;

    // 0x14238bd0c: cmp di, cx
    *(bytes<0>*)<sym> = 0xff3e;

    // 0x14238bd1f: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x14238bd7e: mov dword ptr [rbp - 0x68], r13d
    *(uint32_t*)0x7fff001fedc8 = 0xd88;

    // 0x14238bda6: cmp di, r13w
    *(bytes<0>*)<sym> = 0x400;

    // 0x14238bdc0: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v7645;

    // 0x14238bdca: cmp di, r13w
    *(bytes<0>*)<sym> = 0x1800;

    // 0x14238bdec: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0xffffe0ca;

    // 0x14238be0e: cmp bx, r8w
    *(bytes<0>*)<sym> = 0xff36;

    // 0x14238be1d: test r12d, 0x1fff
    *(bytes<0>*)<sym> = 0x1f7d;

    // 0x14238be2f: cmp word ptr [rbp - 0x68], r8w
    *(bytes<0>*)<sym> = 0xff7d;

    // 0x14238be43: cmp r10w, cx
    *(bytes<0>*)<sym> = 0xd1;

    // 0x14238be79: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v7925;

    // 0x14238bea1: mov dword ptr [rbp - 0xd8], r8d
    *(uint32_t*)0x7fff001fed58 = 0x186e;

    // 0x14238bead: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x572;

    // 0x14238beb7: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8034;

    // 0x14238bee8: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = 0x1d18;

    // 0x14238bf03: cmp r8w, si
    *(bytes<0>*)<sym> = 0xef97;

    // 0x14238bf10: test ecx, 0x1fff
    *(bytes<0>*)<sym> = 0x1069;

    // 0x14238bf1e: cmp r10w, si
    *(bytes<0>*)<sym> = 0xffef;

    // 0x14238bf25: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x1fef;

    // 0x14238bf4c: cmp r14w, word ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0xef00;

    // 0x14238bfb2: cmp dword ptr [rbp - 0xe8], eax
    *(bytes<0>*)<sym> = 0xfffffde1;

    // 0x14238bfc2: cmp si, r8w
    *(bytes<0>*)<sym> = 0xe21f;

    // 0x14238bfd4: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0xffbf;

    // 0x14238c01c: cmp edi, eax
    *(bytes<0>*)<sym> = 0xffffea7e;

    // 0x14238c03a: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x1d22;

    // 0x14238c047: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xfffffd22;

    // 0x14238c0b1: cmp rcx, rbx
    *(bytes<0>*)<sym> = v8742;

    // 0x14238c0f7: cmp bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c101: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x1f;

    // 0x14238c133: cmp bl, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14238c13b: cmp bl, sil
    *(bytes<0>*)<sym> = 0x2;

    // 0x14238c158: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9023;

    // 0x14238c177: cmp bl, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x14238c17f: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c1c3: cmp rcx, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v9185;

    // 0x14238c216: mov r9d, edi
    *(bytes<0>*)<sym> = t363;

    // 0x14238c22d: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed00 = v9305;

    // 0x14238c234: add r9d, edi
    *(bytes<0>*)<sym> = t364;

    // 0x14238c250: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9356;

    // 0x14238c254: mov eax, r11d
    *(bytes<0>*)<sym> = t365;

    // 0x14238c257: shr eax, 0x12
    *(bytes<0>*)<sym> = t366;

    // 0x14238c25d: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t367;
    *(uint8_t*)0x7fff001fec76 = t368;
    *(uint8_t*)0x7fff001fec75 = t369;
    *(uint8_t*)0x7fff001fec74 = t370;
    *(uint8_t*)0x7fff001fec73 = t371;
    *(uint8_t*)0x7fff001fec72 = t372;
    *(uint8_t*)0x7fff001fec71 = t373;
    *(uint64_t*)0x7fff001fec70 = v9380;

    // 0x14238c275: mov edi, r11d
    *(bytes<0>*)<sym> = t365;

    // 0x14238c278: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t374;
    *(uint8_t*)0x7fff001fedce = t375;
    *(uint8_t*)0x7fff001fedcd = t376;
    *(uint8_t*)0x7fff001fedcc = t377;
    *(uint8_t*)0x7fff001fedcb = t378;
    *(uint8_t*)0x7fff001fedca = t379;
    *(uint8_t*)0x7fff001fedc9 = t380;
    *(uint64_t*)0x7fff001fedc8 = v9332;

    // 0x14238c27c: shr edi, 0x11
    *(bytes<0>*)<sym> = t381;

    // 0x14238c27f: mov dword ptr [rbp - 0x128], edi
    *(uint8_t*)0x7fff001fed0b = t382;
    *(uint8_t*)0x7fff001fed0a = t383;
    *(uint8_t*)0x7fff001fed09 = t384;
    *(uint32_t*)0x7fff001fed08 = v9432;

    // 0x14238c293: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v9464;

    // 0x14238c2a0: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14238c2a3: mov r10d, r11d
    *(bytes<0>*)<sym> = t365;

    // 0x14238c2a6: and r10d, r14d
    *(bytes<0>*)<sym> = t385;

    // 0x14238c2a9: mov dword ptr [rbp - 0x8c], r10d
    *(uint8_t*)0x7fff001feda7 = t386;
    *(uint8_t*)0x7fff001feda6 = t387;
    *(uint8_t*)0x7fff001feda5 = t388;
    *(uint8_t*)0x7fff001feda4 = t389;
    *(uint32_t*)0x7fff001feda4 = v9498;

    // 0x14238c2b0: and ebx, r14d
    *(bytes<0>*)<sym> = t390;

    // 0x14238c2b6: and r10d, r14d
    *(bytes<0>*)<sym> = t390;

    // 0x14238c2c8: and r11d, r14d
    *(bytes<0>*)<sym> = t391;

    // 0x14238c2cb: add r11d, r11d
    *(bytes<0>*)<sym> = t392;

    // 0x14238c2d1: add r15d, r14d
    *(bytes<0>*)<sym> = t393;

    // 0x14238c2d4: and r15d, r12d
    *(bytes<0>*)<sym> = t394;

    // 0x14238c2d7: neg r11d
    *(bytes<0>*)<sym> = t395;

    // 0x14238c2da: cmp ebx, eax
    *(bytes<0>*)<sym> = v9513;

    // 0x14238c2ef: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c2f6: add r9d, r11d
    *(bytes<0>*)<sym> = t396;

    // 0x14238c2f9: add r9d, 0x1a347
    *(bytes<0>*)<sym> = t397;

    // 0x14238c300: mov edx, edi
    *(bytes<0>*)<sym> = t398;

    // 0x14238c302: and edx, 0x1abb
    *(bytes<0>*)<sym> = t399;

    // 0x14238c308: and r9d, r12d
    *(bytes<0>*)<sym> = t400;

    // 0x14238c30e: cmp r9d, r15d
    *(bytes<0>*)<sym> = t401;

    // 0x14238c315: cmp r15d, r14d
    *(bytes<0>*)<sym> = t402;

    // 0x14238c318: lea edx, [r10 + rdx*2]
    *(bytes<0>*)<sym> = t403;

    // 0x14238c320: sub edi, edx
    *(bytes<0>*)<sym> = t404;

    // 0x14238c322: shl edi, 0x12
    *(bytes<0>*)<sym> = t405;

    // 0x14238c325: lea edx, [rdi + r9]
    *(bytes<0>*)<sym> = t406;

    // 0x14238c329: add edx, 0x6aec0000
    *(bytes<0>*)<sym> = t407;

    // 0x14238c32f: or edi, r9d
    *(bytes<0>*)<sym> = t408;

    // 0x14238c356: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x1;

    // 0x14238c36a: cmp ax, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c386: sub esi, edx
    *(bytes<0>*)<sym> = t409;

    // 0x14238c393: add ecx, 0x6aec0000
    *(bytes<0>*)<sym> = t410;

    // 0x14238c39d: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001fed63 = t411;
    *(uint8_t*)0x7fff001fed62 = t412;
    *(uint8_t*)0x7fff001fed61 = t413;
    *(uint32_t*)0x7fff001fed60 = v9878;

    // 0x14238c431: cmp rdx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c551: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v10051;

    // 0x14238c560: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v10371;

    // 0x14238c594: cmp r11, r10
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x14238c5c5: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v10531;

    // 0x14238c5f3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10591;

    // 0x14238c640: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v10670;

    // 0x14238c676: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v10724;

    // 0x14238c690: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v10779;

    // 0x14238c6d8: mov dword ptr [rbp - 0x30], ebx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x14238c6e0: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v10883;

    // 0x14238c71a: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v10972;

    // 0x14238c740: mov r13d, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x14238c75b: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v11068;

    // 0x14238c79b: and eax, 0xcae5
    *(bytes<0>*)<sym> = t415;

    // 0x14238c7a0: add eax, eax
    *(bytes<0>*)<sym> = t416;

    // 0x14238c7aa: add r13d, ecx
    *(bytes<0>*)<sym> = t417;

    // 0x14238c7b0: sub r13d, eax
    *(bytes<0>*)<sym> = t418;

    // 0x14238c7b3: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t419;
    *(uint8_t*)0x7fff001fedc6 = t420;
    *(uint8_t*)0x7fff001fedc5 = t421;
    *(uint8_t*)0x7fff001fedc4 = t422;
    *(uint8_t*)0x7fff001fedc3 = t423;
    *(uint8_t*)0x7fff001fedc2 = t424;
    *(uint8_t*)0x7fff001fedc1 = t425;
    *(uint64_t*)0x7fff001fedc0 = v11257;

    // 0x14238c7c3: mov dword ptr [rbp - 0xb0], ebx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14238c7d2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v11294;

    // 0x14238c7fd: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v11359;

    // 0x14238c801: and dword ptr [rbp - 0x108], eax
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x14238c810: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v11391;

    // 0x14238c81a: mov dword ptr [rbp - 0x17c], r15d
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x14238c824: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v11423;

    // 0x14238c82b: and r10d, eax
    *(bytes<0>*)<sym> = t426;

    // 0x14238c82e: mov dword ptr [rbp - 0x184], r10d
    *(uint8_t*)0x7fff001fecaf = t427;
    *(uint8_t*)0x7fff001fecae = t428;
    *(uint8_t*)0x7fff001fecad = t429;
    *(uint8_t*)0x7fff001fecac = t430;
    *(uint32_t*)0x7fff001fecac = v11441;

    // 0x14238c838: mov dword ptr [rbp - 0x180], r11d
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x14238c842: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v11470;

    // 0x14238c846: and edx, eax
    *(bytes<0>*)<sym> = t426;

    // 0x14238c848: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t431;
    *(uint8_t*)0x7fff001fecfe = t432;
    *(uint8_t*)0x7fff001fecfd = t433;
    *(uint8_t*)0x7fff001fecfc = t434;
    *(uint8_t*)0x7fff001fecfb = t435;
    *(uint8_t*)0x7fff001fecfa = t436;
    *(uint8_t*)0x7fff001fecf9 = t437;
    *(uint64_t*)0x7fff001fecf8 = v11489;

    // 0x14238c84f: and ecx, eax
    *(bytes<0>*)<sym> = t438;

    // 0x14238c851: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t439;
    *(uint8_t*)0x7fff001fed9a = t440;
    *(uint8_t*)0x7fff001fed99 = t441;
    *(uint32_t*)0x7fff001fed98 = v11507;

    // 0x14238c862: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v11526;

    // 0x14238c86c: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v11547;

    // 0x14238c873: cmp dword ptr [rbp - 0x50], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c89e: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v11623;

    // 0x14238c8aa: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c8b6: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c8c7: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c8ce: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v11701;

    // 0x14238c8ef: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c8fe: cmp dword ptr [rbp - 0x90], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c908: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x14238c914: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c91a: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14238c934: mov dword ptr [rbp - 0x174], r8d
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint32_t*)0x7fff001fecbc = 0x0;

    // 0x14238c958: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c95e: mov dword ptr [rbp - 0x44], eax
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x14238c963: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c969: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x14238c973: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v11952;

    // 0x14238c9b7: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x14238c9ca: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c9d0: mov dword ptr [rbp - 0x110], eax
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x14238c9d8: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238c9dd: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x14238ca22: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14238ca27: cmp dword ptr [rbp - 0x30], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238ca2e: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x14238ca65: mov dword ptr [rbp - 0x178], r14d
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x14238ca77: mov dword ptr [rbp - 0x94], r10d
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x14238cae9: cmp r12d, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t442;

    // 0x14238cb0a: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238cb1f: mov qword ptr [rbx + rcx], r12
    *(uint64_t*)0x7fff001fed60 = v12633;

    // 0x14238cb54: sub r8d, r15d
    *(bytes<0>*)<sym> = t443;

    // 0x14238cb76: and ecx, eax
    *(bytes<0>*)<sym> = t444;

    // 0x14238cb78: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t445;
    *(uint8_t*)0x7fff001fedc6 = t446;
    *(uint8_t*)0x7fff001fedc5 = t447;
    *(uint8_t*)0x7fff001fedc4 = t448;
    *(uint8_t*)0x7fff001fedc3 = t449;
    *(uint8_t*)0x7fff001fedc2 = t450;
    *(uint8_t*)0x7fff001fedc1 = t451;
    *(uint64_t*)0x7fff001fedc0 = v12806;

    // 0x14238cb7c: shr esi, 0x11
    *(bytes<0>*)<sym> = t452;

    // 0x14238cb7f: lea eax, [rsi + r8*2]
    *(bytes<0>*)<sym> = t453;

    // 0x14238cb83: and eax, 0x2115
    *(bytes<0>*)<sym> = t454;

    // 0x14238cb8e: cmp edx, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x14238cb99: cmp edx, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x14238cba0: sub r8d, eax
    *(bytes<0>*)<sym> = t457;

    // 0x14238cca0: shl r8d, 0x12
    *(bytes<0>*)<sym> = t458;

    // 0x14238ccb2: mov dword ptr [rbp - 0x100], edx
    *(uint32_t*)0x7fff001fed30 = 0x24;

    // 0x14238ccf9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcaa69d610b0794b2;

    // 0x14238cd09: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v13280;

    // 0x14238cd49: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v13364;

    // 0x14238cd66: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v13395;

    // 0x14238cd81: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v13437;

    // 0x14238cd88: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v13456;

    // 0x14238cdca: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13428;

    // 0x14238ce05: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v13616;

    // 0x14238ce44: lea r10d, [r8 + rax + 0x42280000]
    *(bytes<0>*)<sym> = t459;

    // 0x14238ce80: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v13749;

    // 0x14238ce84: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13610;

    // 0x14238ce8f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t460;
    *(uint8_t*)0x7fff001fedf6 = t461;
    *(uint8_t*)0x7fff001fedf5 = t462;
    *(uint8_t*)0x7fff001fedf4 = t463;
    *(uint8_t*)0x7fff001fedf3 = t464;
    *(uint8_t*)0x7fff001fedf2 = t465;
    *(uint8_t*)0x7fff001fedf1 = t466;
    *(uint64_t*)0x7fff001fedf0 = v13782;

    // 0x14238ced3: cmp rax, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238cedd: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238cef5: mov dword ptr [rax + r8], r10d
    *(uint8_t*)0x7fff001fed63 = t467;
    *(uint8_t*)0x7fff001fed62 = t468;
    *(uint8_t*)0x7fff001fed61 = t469;
    *(uint32_t*)0x7fff001fed60 = v13684;

    // 0x14238cef9: cmp rcx, rdi
    *(bytes<0>*)<sym> = v13805;

    // 0x14238cf00: cmp rcx, rdx
    *(bytes<0>*)<sym> = v13805;

    // 0x14238cfd5: mov edi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t365;

    // 0x14238cff6: and r12d, 0x6aeda347
    *(bytes<0>*)<sym> = t470;

    // 0x14238cffd: add r12d, r12d
    *(bytes<0>*)<sym> = t471;

    // 0x14238d013: cmp rax, r13
    *(bytes<0>*)<sym> = t472;

    // 0x14238d01d: cmp r15, rax
    *(bytes<0>*)<sym> = t473;

    // 0x14238d024: cmp rcx, rdi
    *(bytes<0>*)<sym> = t474;

    // 0x14238d027: adc r12d, 0
    *(bytes<0>*)<sym> = t475;

    // 0x14238d02b: cmp rcx, rsi
    *(bytes<0>*)<sym> = t476;

    // 0x14238d02e: sbb r12d, r13d
    *(bytes<0>*)<sym> = t477;

    // 0x14238d0a3: cmp rdi, r8
    *(bytes<0>*)<sym> = v14342;

    // 0x14238d0b6: cmp r8, rcx
    *(bytes<0>*)<sym> = v14346;

    // 0x14238d0cc: mov dword ptr [rdi + r14], ebx
    *(uint32_t*)0x7fff001fed60 = 0x24;

    // 0x14238d1b9: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238d1c2: cmp rax, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238d1c9: cmp r12, r9
    *(bytes<0>*)<sym> = v14761;

    // 0x14238d1cf: cmp r12, rcx
    *(bytes<0>*)<sym> = v14761;

    // 0x14238d1dd: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fee40 = v14862;

    // 0x14238d1e5: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t478;
    *(uint8_t*)0x7fff001fee4e = t479;
    *(uint8_t*)0x7fff001fee4d = t480;
    *(uint8_t*)0x7fff001fee4c = t481;
    *(uint8_t*)0x7fff001fee4b = t482;
    *(uint8_t*)0x7fff001fee4a = t483;
    *(uint8_t*)0x7fff001fee49 = t484;
    *(uint64_t*)0x7fff001fee48 = v14875;

    // 0x14238d1ea: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t485;
    *(uint8_t*)0x7fff001fee76 = t486;
    *(uint8_t*)0x7fff001fee75 = t487;
    *(uint8_t*)0x7fff001fee74 = t488;
    *(uint8_t*)0x7fff001fee73 = t489;
    *(uint8_t*)0x7fff001fee72 = t490;
    *(uint8_t*)0x7fff001fee71 = t491;
    *(uint64_t*)0x7fff001fee70 = v14185;

    // 0x14238d1ef: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t492;
    *(uint8_t*)0x7fff001fef2e = t493;
    *(uint8_t*)0x7fff001fef2d = t494;
    *(uint8_t*)0x7fff001fef2c = t495;
    *(uint8_t*)0x7fff001fef2b = t496;
    *(uint8_t*)0x7fff001fef2a = t497;
    *(uint8_t*)0x7fff001fef29 = t498;
    *(uint64_t*)0x7fff001fef28 = v14689;

    // 0x14238d1f7: mov qword ptr [r12 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v14729;

    // 0x14238d273: mov qword ptr [r12 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v15046;

    // 0x14238d2b8: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t499;
    *(uint8_t*)0x7fff001fefb6 = t500;
    *(uint8_t*)0x7fff001fefb5 = t501;
    *(uint8_t*)0x7fff001fefb4 = t502;
    *(uint8_t*)0x7fff001fefb3 = t503;
    *(uint8_t*)0x7fff001fefb2 = t504;
    *(uint8_t*)0x7fff001fefb1 = t505;
    *(uint64_t*)0x7fff001fefb0 = v15108;

    // 0x14238d344: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v15224;

    // 0x14157e741: push rbp
    *(uint8_t*)0x7fff001fee37 = t506;
    *(uint8_t*)0x7fff001fee36 = t507;
    *(uint8_t*)0x7fff001fee35 = t508;
    *(uint8_t*)0x7fff001fee34 = t509;
    *(uint8_t*)0x7fff001fee33 = t510;
    *(uint8_t*)0x7fff001fee32 = t511;
    *(uint8_t*)0x7fff001fee31 = t512;
    *(uint64_t*)0x7fff001fee30 = v15355;

    // 0x14157e750: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xe0;
    *(uint8_t*)0x7fff001fed76 = 0xbf;
    *(uint8_t*)0x7fff001fed75 = 0x5c;
    *(uint8_t*)0x7fff001fed74 = 0xd8;
    *(uint8_t*)0x7fff001fed73 = 0xbd;
    *(uint8_t*)0x7fff001fed72 = 0xd9;
    *(uint8_t*)0x7fff001fed71 = 0xc5;
    *(uint64_t*)0x7fff001fed70 = v15382;

    // 0x14157e75c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t513;
    *(uint8_t*)0x7fff001fedde = t514;
    *(uint8_t*)0x7fff001feddd = t515;
    *(uint8_t*)0x7fff001feddc = t516;
    *(uint8_t*)0x7fff001feddb = t517;
    *(uint8_t*)0x7fff001fedda = t518;
    *(uint8_t*)0x7fff001fedd9 = t519;
    *(uint64_t*)0x7fff001fedd8 = v15395;

    // 0x14157e765: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t520;
    *(uint8_t*)0x7fff001fee0e = t521;
    *(uint8_t*)0x7fff001fee0d = t522;
    *(uint8_t*)0x7fff001fee0c = t523;
    *(uint8_t*)0x7fff001fee0b = t524;
    *(uint8_t*)0x7fff001fee0a = t525;
    *(uint8_t*)0x7fff001fee09 = t526;
    *(uint64_t*)0x7fff001fee08 = v15408;

    // 0x14157e76e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v15421;

    // 0x14157e77d: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t527;
    *(uint8_t*)0x7fff001fed0e = t528;
    *(uint8_t*)0x7fff001fed0d = t529;
    *(uint8_t*)0x7fff001fed0c = t530;
    *(uint8_t*)0x7fff001fed0b = t531;
    *(uint8_t*)0x7fff001fed0a = t532;
    *(uint8_t*)0x7fff001fed09 = t533;
    *(uint64_t*)0x7fff001fed08 = v15434;

    // 0x14157e78c: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v15447;

    // 0x14157e7a4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x933c5f7b336905de;

    // 0x14157e7dc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v15520;

    // 0x14157e7f2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t534;
    *(uint8_t*)0x7fff001fee1e = t535;
    *(uint8_t*)0x7fff001fee1d = t536;
    *(uint8_t*)0x7fff001fee1c = t537;
    *(uint8_t*)0x7fff001fee1b = t538;
    *(uint8_t*)0x7fff001fee1a = t539;
    *(uint8_t*)0x7fff001fee19 = t540;
    *(uint64_t*)0x7fff001fee18 = v15539;

    // 0x14157e7fe: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15552;

    // 0x14157e80d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t541;
    *(uint8_t*)0x7fff001fed06 = t542;
    *(uint8_t*)0x7fff001fed05 = t543;
    *(uint8_t*)0x7fff001fed04 = t544;
    *(uint8_t*)0x7fff001fed03 = t545;
    *(uint8_t*)0x7fff001fed02 = t546;
    *(uint8_t*)0x7fff001fed01 = t547;
    *(uint64_t*)0x7fff001fed00 = v15565;

    // 0x14157e81c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v15578;

    // 0x14157e82b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t548;
    *(uint8_t*)0x7fff001fecf6 = t549;
    *(uint8_t*)0x7fff001fecf5 = t550;
    *(uint8_t*)0x7fff001fecf4 = t551;
    *(uint8_t*)0x7fff001fecf3 = t552;
    *(uint8_t*)0x7fff001fecf2 = t553;
    *(uint8_t*)0x7fff001fecf1 = t554;
    *(uint64_t*)0x7fff001fecf0 = v15591;

    // 0x14157e83a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t555;
    *(uint8_t*)0x7fff001fed16 = t556;
    *(uint8_t*)0x7fff001fed15 = t557;
    *(uint8_t*)0x7fff001fed14 = t558;
    *(uint8_t*)0x7fff001fed13 = t559;
    *(uint8_t*)0x7fff001fed12 = t560;
    *(uint8_t*)0x7fff001fed11 = t561;
    *(uint64_t*)0x7fff001fed10 = v15604;

    // 0x14157e849: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t562;
    *(uint8_t*)0x7fff001fedae = t563;
    *(uint8_t*)0x7fff001fedad = t564;
    *(uint8_t*)0x7fff001fedac = t565;
    *(uint8_t*)0x7fff001fedab = t566;
    *(uint8_t*)0x7fff001fedaa = t567;
    *(uint8_t*)0x7fff001feda9 = t568;
    *(uint64_t*)0x7fff001feda8 = v15617;

    // 0x14157e895: cmp esi, eax
    *(bytes<0>*)<sym> = 0x1c1e1;

    // 0x14157e8eb: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v15786;

    // 0x14157e90e: cmp r10, rcx
    *(bytes<0>*)<sym> = v15814;

    // 0x14157e922: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v15774;

    // 0x14157e936: cmp r8b, 0x1f
    *(bytes<0>*)<sym> = 0xea;

    // 0x14157e93d: cmp r8b, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x14157e97f: cmp eax, 1
    *(bytes<0>*)<sym> = 0x1c170;

    // 0x14157e98b: mov dword ptr [rcx + r13], edx
    *(uint8_t*)0x7fff001fece3 = 0x5b;
    *(uint8_t*)0x7fff001fece2 = 0xe1;
    *(uint8_t*)0x7fff001fece1 = 0xc1;
    *(uint32_t*)0x7fff001fece0 = 0x5be1c171;

    // 0x14157e99c: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x4d;
    *(uint8_t*)0x7fff001feda6 = 0x92;
    *(uint8_t*)0x7fff001feda5 = 0x1e;
    *(uint8_t*)0x7fff001feda4 = 0x2b;
    *(uint8_t*)0x7fff001feda3 = 0xc2;
    *(uint8_t*)0x7fff001feda2 = 0x66;
    *(uint8_t*)0x7fff001feda1 = 0x6b;
    *(uint64_t*)0x7fff001feda0 = v15460;

    // 0x14157e9b0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x10330f03485e993d;

    // 0x14157e9b3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14157e9c3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x10330f03485e993e;

    // 0x14157e9c9: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v16105;

    // 0x14157e9d7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v16122;

    // 0x14157e9f5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v16161;

    // 0x14157e9fc: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v14860;

    // 0x14157ea31: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x5b;
    *(uint8_t*)0x7fff001fed1a = 0xe1;
    *(uint8_t*)0x7fff001fed19 = 0xc1;
    *(uint64_t*)0x7fff001fed18 = v16052;

    // 0x14157ea38: cmp edi, 1
    *(bytes<0>*)<sym> = 0x5be1c170;

    // 0x14157ea3b: adc edx, -1
    *(bytes<0>*)<sym> = t569;

    // 0x14157ea57: cmp rcx, rax
    *(bytes<0>*)<sym> = t570;

    // 0x14157ea5a: adc edx, 0
    *(bytes<0>*)<sym> = t571;

    // 0x14157ea5f: shr eax, 0x1d
    *(bytes<0>*)<sym> = t572;

    // 0x14157ea62: and eax, 1
    *(bytes<0>*)<sym> = t573;

    // 0x14157ea69: mov ebx, esi
    *(bytes<0>*)<sym> = t574;

    // 0x14157eb63: mov ecx, esi
    *(bytes<0>*)<sym> = t574;

    // 0x14157eb7f: movzx eax, cl
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x14157eb82: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t577;
    *(uint8_t*)0x7fff001fedce = t578;
    *(uint8_t*)0x7fff001fedcd = t579;
    *(uint8_t*)0x7fff001fedcc = t580;
    *(uint8_t*)0x7fff001fedcb = t581;
    *(uint8_t*)0x7fff001fedca = t582;
    *(uint8_t*)0x7fff001fedc9 = t583;
    *(uint64_t*)0x7fff001fedc8 = v16695;

    // 0x14157ec99: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v16995;

    // 0x14157ecde: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17082;

    // 0x14157ecfa: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v16894;

    // 0x14157ed20: mov qword ptr [rcx + rdi], r15
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v16871;

    // 0x14157ed3a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x951b09a1bf6355e0;

    // 0x14157ed40: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v17210;

    // 0x14157ed58: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17227;

    // 0x14157ede4: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v17410;

    // 0x14157ee46: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0xd0;
    *(uint8_t*)0x7fff001fed26 = 0x7a;
    *(uint8_t*)0x7fff001fed25 = 0x6d;
    *(uint8_t*)0x7fff001fed24 = 0xda;
    *(uint8_t*)0x7fff001fed23 = 0x68;
    *(uint8_t*)0x7fff001fed22 = 0xbe;
    *(uint8_t*)0x7fff001fed21 = 0x60;
    *(uint64_t*)0x7fff001fed20 = v17524;

    // 0x14157ef25: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5ff864846e78bc35;

    // 0x14157ef35: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v17793;

    // 0x14157ef6b: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x1f;
    *(uint8_t*)0x7fff001fed2e = 0x8a;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xb7;
    *(uint8_t*)0x7fff001fed2b = 0x4;
    *(uint8_t*)0x7fff001fed2a = 0x83;
    *(uint8_t*)0x7fff001fed29 = 0x77;
    *(uint64_t*)0x7fff001fed28 = v17864;

    // 0x14157f004: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x60;
    *(uint8_t*)0x7fff001fed4e = 0x5f;
    *(uint8_t*)0x7fff001fed4d = 0x9b;
    *(uint8_t*)0x7fff001fed4c = 0x8e;
    *(uint8_t*)0x7fff001fed4b = 0x7e;
    *(uint8_t*)0x7fff001fed4a = 0xb5;
    *(uint8_t*)0x7fff001fed49 = 0xfd;
    *(uint64_t*)0x7fff001fed48 = v18031;

    // 0x14157f06f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x99;
    *(uint8_t*)0x7fff001fed56 = 0xd8;
    *(uint8_t*)0x7fff001fed55 = 0x5f;
    *(uint8_t*)0x7fff001fed54 = 0xbd;
    *(uint8_t*)0x7fff001fed53 = 0x9d;
    *(uint8_t*)0x7fff001fed52 = 0x71;
    *(uint8_t*)0x7fff001fed51 = 0x76;
    *(uint64_t*)0x7fff001fed50 = v18153;

    // 0x14157f08d: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x80;
    *(uint8_t*)0x7fff001fed5e = 0xde;
    *(uint8_t*)0x7fff001fed5d = 0xf0;
    *(uint8_t*)0x7fff001fed5c = 0xd3;
    *(uint8_t*)0x7fff001fed5b = 0x53;
    *(uint8_t*)0x7fff001fed5a = 0xd9;
    *(uint8_t*)0x7fff001fed59 = 0x80;
    *(uint64_t*)0x7fff001fed58 = v18191;

    // 0x14157f09a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v18211;

    // 0x14157f0eb: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18312;

    // 0x14157f0f9: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x5d;
    *(uint8_t*)0x7fff001fed36 = 0xe7;
    *(uint8_t*)0x7fff001fed35 = 0x68;
    *(uint8_t*)0x7fff001fed34 = 0xf8;
    *(uint8_t*)0x7fff001fed33 = 0x48;
    *(uint8_t*)0x7fff001fed32 = 0xd2;
    *(uint8_t*)0x7fff001fed31 = 0x17;
    *(uint64_t*)0x7fff001fed30 = v18341;

    // 0x14157f109: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v18231;

    // 0x14157f1d7: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x90;
    *(uint8_t*)0x7fff001fed6e = 0xcb;
    *(uint8_t*)0x7fff001fed6d = 0xb3;
    *(uint8_t*)0x7fff001fed6c = 0x66;
    *(uint8_t*)0x7fff001fed6b = 0xe9;
    *(uint8_t*)0x7fff001fed6a = 0x74;
    *(uint8_t*)0x7fff001fed69 = 0x42;
    *(uint64_t*)0x7fff001fed68 = v18602;

    // 0x14157f1f3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v18627;

    // 0x14157f235: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v18695;

    // 0x14157f250: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5e8ce95d4fee210f;

    // 0x14157f293: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0xc8;
    *(uint8_t*)0x7fff001fed66 = 0x45;
    *(uint8_t*)0x7fff001fed65 = 0x3b;
    *(uint8_t*)0x7fff001fed64 = 0xe0;
    *(uint8_t*)0x7fff001fed63 = 0x27;
    *(uint8_t*)0x7fff001fed62 = 0x27;
    *(uint8_t*)0x7fff001fed61 = 0xc2;
    *(uint64_t*)0x7fff001fed60 = v18809;

    // 0x14157f2c5: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18756;

    // 0x14157f2f4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v18955;

    // 0x14157f2ff: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x71;
    *(uint8_t*)0x7fff001fedfe = 0x8b;
    *(uint8_t*)0x7fff001fedfd = 0x10;
    *(uint8_t*)0x7fff001fedfc = 0x3f;
    *(uint8_t*)0x7fff001fedfb = 0xa7;
    *(uint8_t*)0x7fff001fedfa = 0x4e;
    *(uint8_t*)0x7fff001fedf9 = 0x7;
    *(uint64_t*)0x7fff001fedf8 = v18972;

    // 0x14157f30e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v18993;

    // 0x14157f316: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19011;

    // 0x14157f33f: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v19060;

    // 0x14157f3b8: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t584;
    *(uint8_t*)0x7fff001fee1e = t585;
    *(uint8_t*)0x7fff001fee1d = t586;
    *(uint8_t*)0x7fff001fee1c = t587;
    *(uint8_t*)0x7fff001fee1b = t588;
    *(uint8_t*)0x7fff001fee1a = t589;
    *(uint8_t*)0x7fff001fee19 = t590;
    *(uint64_t*)0x7fff001fee18 = v19165;

    // 0x14157f40c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v19266;

    // 0x14157f46f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t591;
    *(uint8_t*)0x7fff001fee0e = t592;
    *(uint8_t*)0x7fff001fee0d = t593;
    *(uint8_t*)0x7fff001fee0c = t594;
    *(uint8_t*)0x7fff001fee0b = t595;
    *(uint8_t*)0x7fff001fee0a = t596;
    *(uint8_t*)0x7fff001fee09 = t597;
    *(uint64_t*)0x7fff001fee08 = v19405;

    // 0x14157f47e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19433;

    // 0x14157f529: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t598;
    *(uint8_t*)0x7fff001fee1e = t599;
    *(uint8_t*)0x7fff001fee1d = t600;
    *(uint8_t*)0x7fff001fee1c = t601;
    *(uint8_t*)0x7fff001fee1b = t602;
    *(uint8_t*)0x7fff001fee1a = t603;
    *(uint8_t*)0x7fff001fee19 = t604;
    *(uint64_t*)0x7fff001fee18 = v19616;

    // 0x14157f625: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x44;
    *(uint8_t*)0x7fff001fee16 = 0x7d;
    *(uint8_t*)0x7fff001fee15 = 0x46;
    *(uint8_t*)0x7fff001fee14 = 0x3;
    *(uint8_t*)0x7fff001fee13 = 0x97;
    *(uint8_t*)0x7fff001fee12 = 0x81;
    *(uint8_t*)0x7fff001fee11 = 0xbb;
    *(uint64_t*)0x7fff001fee10 = v19882;

    // 0x14157f630: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = 0x44;
    *(uint8_t*)0x7fff001fee46 = 0x7d;
    *(uint8_t*)0x7fff001fee45 = 0x46;
    *(uint8_t*)0x7fff001fee44 = 0x3;
    *(uint8_t*)0x7fff001fee43 = 0x97;
    *(uint8_t*)0x7fff001fee42 = 0x81;
    *(uint8_t*)0x7fff001fee41 = 0xbb;
    *(uint64_t*)0x7fff001fee40 = v19882;

    // 0x14157f633: mov qword ptr [r8 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t605;
    *(uint8_t*)0x7fff001fee4e = t606;
    *(uint8_t*)0x7fff001fee4d = t607;
    *(uint8_t*)0x7fff001fee4c = t608;
    *(uint8_t*)0x7fff001fee4b = t609;
    *(uint8_t*)0x7fff001fee4a = t610;
    *(uint8_t*)0x7fff001fee49 = t611;
    *(uint64_t*)0x7fff001fee48 = v19332;

    // 0x14157f63b: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t612;
    *(uint8_t*)0x7fff001fee76 = t613;
    *(uint8_t*)0x7fff001fee75 = t614;
    *(uint8_t*)0x7fff001fee74 = t615;
    *(uint8_t*)0x7fff001fee73 = t616;
    *(uint8_t*)0x7fff001fee72 = t617;
    *(uint8_t*)0x7fff001fee71 = t618;
    *(uint64_t*)0x7fff001fee70 = v19919;

    // 0x14157f63f: mov qword ptr [r8 + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v19467;

    // 0x14157f643: mov qword ptr [r8 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t619;
    *(uint8_t*)0x7fff001feece = t620;
    *(uint8_t*)0x7fff001feecd = t621;
    *(uint8_t*)0x7fff001feecc = t622;
    *(uint8_t*)0x7fff001feecb = t623;
    *(uint8_t*)0x7fff001feeca = t624;
    *(uint8_t*)0x7fff001feec9 = t625;
    *(uint64_t*)0x7fff001feec8 = v19584;

    // 0x14157f64e: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t626;
    *(uint8_t*)0x7fff001fef2e = t627;
    *(uint8_t*)0x7fff001fef2d = t628;
    *(uint8_t*)0x7fff001fef2c = t629;
    *(uint8_t*)0x7fff001fef2b = t630;
    *(uint8_t*)0x7fff001fef2a = t631;
    *(uint8_t*)0x7fff001fef29 = t632;
    *(uint64_t*)0x7fff001fef28 = v19954;

    // 0x14157f655: mov qword ptr [r8 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v19819;

    // 0x14157f65c: mov qword ptr [r8 + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t633;
    *(uint8_t*)0x7fff001fef3e = t634;
    *(uint8_t*)0x7fff001fef3d = t635;
    *(uint8_t*)0x7fff001fef3c = t636;
    *(uint8_t*)0x7fff001fef3b = t637;
    *(uint8_t*)0x7fff001fef3a = t638;
    *(uint8_t*)0x7fff001fef39 = t639;
    *(uint64_t*)0x7fff001fef38 = v19845;

    // 0x14157f694: mov qword ptr [r8 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v20030;

    // 0x14157f6be: mov qword ptr [r8 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t640;
    *(uint8_t*)0x7fff001fef96 = t641;
    *(uint8_t*)0x7fff001fef95 = t642;
    *(uint8_t*)0x7fff001fef94 = t643;
    *(uint8_t*)0x7fff001fef93 = t644;
    *(uint8_t*)0x7fff001fef92 = t645;
    *(uint8_t*)0x7fff001fef91 = t646;
    *(uint64_t*)0x7fff001fef90 = v20061;

    // 0x14157f731: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t647;
    *(uint8_t*)0x7fff001fedae = t648;
    *(uint8_t*)0x7fff001fedad = t649;
    *(uint8_t*)0x7fff001fedac = t650;
    *(uint8_t*)0x7fff001fedab = t651;
    *(uint8_t*)0x7fff001fedaa = t652;
    *(uint8_t*)0x7fff001feda9 = t653;
    *(uint64_t*)0x7fff001feda8 = v20179;

    // 0x14157f757: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x5b;
    *(uint8_t*)0x7fff001fedb2 = 0xe1;
    *(uint8_t*)0x7fff001fedb1 = 0xc1;
    *(uint64_t*)0x7fff001fedb0 = v20198;

    // 0x14157f7d0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v20359;

    // 0x14157f809: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x65;
    *(uint8_t*)0x7fff001fedee = 0xbc;
    *(uint8_t*)0x7fff001feded = 0xbd;
    *(uint8_t*)0x7fff001fedec = 0x28;
    *(uint8_t*)0x7fff001fedeb = 0x19;
    *(uint8_t*)0x7fff001fedea = 0x79;
    *(uint8_t*)0x7fff001fede9 = 0x37;
    *(uint64_t*)0x7fff001fede8 = v20426;

    // 0x14157f8d5: mov qword ptr [rdx + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x9c;
    *(uint64_t*)0x7fff001fefb0 = v20672;

    // 0x14157f8fa: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x74;
    *(uint8_t*)0x7fff001fefde = 0xd7;
    *(uint8_t*)0x7fff001fefdd = 0x27;
    *(uint8_t*)0x7fff001fefdc = 0xce;
    *(uint8_t*)0x7fff001fefdb = 0x58;
    *(uint8_t*)0x7fff001fefda = 0xa1;
    *(uint8_t*)0x7fff001fefd9 = 0xf1;
    *(uint64_t*)0x7fff001fefd8 = v20727;

    // 0x14041e9f7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x14041e9fc;

    // 0x14041ea04: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xea;
    *(uint64_t*)0x7fff001feff8 = 0x14041ea08;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t654;
    *(uint8_t*)0x7fff001feff6 = t655;
    *(uint8_t*)0x7fff001feff5 = t656;
    *(uint8_t*)0x7fff001feff4 = t657;
    *(uint8_t*)0x7fff001feff3 = t658;
    *(uint8_t*)0x7fff001feff2 = t659;
    *(uint8_t*)0x7fff001feff1 = t660;
    *(uint64_t*)0x7fff001feff0 = v20874;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t661;
    *(uint8_t*)0x7fff001fefee = t662;
    *(uint8_t*)0x7fff001fefed = t663;
    *(uint8_t*)0x7fff001fefec = t664;
    *(uint8_t*)0x7fff001fefeb = t665;
    *(uint8_t*)0x7fff001fefea = t666;
    *(uint8_t*)0x7fff001fefe9 = t667;
    *(uint64_t*)0x7fff001fefe8 = v20906;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t668;
    *(uint8_t*)0x7fff001fefe6 = t669;
    *(uint8_t*)0x7fff001fefe5 = t670;
    *(uint8_t*)0x7fff001fefe4 = t671;
    *(uint8_t*)0x7fff001fefe3 = t672;
    *(uint8_t*)0x7fff001fefe2 = t673;
    *(uint8_t*)0x7fff001fefe1 = t674;
    *(uint64_t*)0x7fff001fefe0 = v20904;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;
```
