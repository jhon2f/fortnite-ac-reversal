# Devirtualized pseudocode — chain driver_1403c27bc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c27bc` |
| seed | `0xe95efb1ec4984723` |
| insns_emulated | `3618` |
| expected_insns | `6335` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2bd4a132a20c0d08` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1155 |
| raw mem_writes | 6090 |
| stmts after lifting | 2701 |
| constant-only writes before fold | 1314 |
| constant-only writes after fold  | 1314 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 777 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.91 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x8181c176a4523263
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x2bd4a132a20c0d0a
```

## CSE common sub-expressions

```
    t1 = (v2993 ^ v2991)
    t2 = (v2995 * v2991)
    t3 = (v3006 >> 0x3c)
    t4 = (v3015 >> 0x20)
    t5 = (v3017 >> (zext<64>(extract<7:0>(v3008)) & 0x3f))
    t6 = (v3024 ^ v3002)
    t7 = (v3031 * v2991)
    t8 = (v3044 ^ v3042)
    t9 = (v3048 * v3042)
   t10 = (v3059 >> 0x3c)
   t11 = (v3068 >> 0x20)
   t12 = (v3070 >> (zext<64>(extract<7:0>(v3061)) & 0x3f))
   t13 = (v3077 ^ v3055)
   t14 = (v3084 * v3042)
   t15 = (v3091 ^ v3038)
   t16 = (v3102 ^ v3095)
   t17 = (v3113 ^ v3111)
   t18 = (v3128 * v3111)
   t19 = (v3139 >> 0x3c)
   t20 = (v3148 >> 0x20)
   t21 = (v3150 >> (zext<64>(extract<7:0>(v3141)) & 0x3f))
   t22 = (v3157 ^ v3135)
   t23 = (v3164 * v3111)
   t24 = (v3171 ^ v3038)
   t25 = (v3193 ^ v3175)
   t26 = (v3195 | v3104)
   t27 = concat(0x0, ((v3214 == 1) ? 0x1 : 0x0))
   t28 = (v3220 ^ v3218)
   t29 = (v3222 * v3218)
   t30 = (v3233 >> 0x3c)
   t31 = (v3242 >> 0x20)
   t32 = (v3244 >> (zext<64>(extract<7:0>(v3235)) & 0x3f))
   t33 = (v3251 ^ v3229)
   t34 = (v3258 * v3218)
   t35 = (v3265 ^ v3038)
   t36 = concat(0x0, ((v3291 == 1) ? 0x1 : 0x0))
   t37 = (v3310 * v3297)
   t38 = (v3318 ^ v3316)
   t39 = (v3322 * v3316)
   t40 = (v3333 >> 0x3c)
   t41 = (v3342 >> 0x20)
   t42 = (v3344 >> (zext<64>(extract<7:0>(v3335)) & 0x3f))
   t43 = zext<?>(v3358)
   t44 = (v3351 ^ v3329)
   t45 = (v3377 * v3316)
   t46 = (v3390 ^ v3388)
   t47 = (v3392 * v3388)
   t48 = (v3403 >> 0x3c)
   t49 = (v3412 >> 0x20)
   t50 = (v3414 >> (zext<64>(extract<7:0>(v3405)) & 0x3f))
   t51 = (v3421 ^ v3399)
   t52 = (v3428 * v3388)
   t53 = (v3435 ^ v3384)
   t54 = (v3448 ^ v3446)
   t55 = (v3461 * v3446)
   t56 = (v3472 >> 0x3c)
   t57 = (v3481 >> 0x20)
   t58 = (v3483 >> (zext<64>(extract<7:0>(v3474)) & 0x3f))
   t59 = (v3497 ^ v3439)
   t60 = (v3490 ^ v3468)
   t61 = (v3506 * v3446)
   t62 = (v3513 ^ v3384)
   t63 = (v3524 ^ v3517)
   t64 = (v3526 | v3499)
   t65 = (v3542 ^ v3540)
   t66 = (v3544 * v3540)
   t67 = (v3555 >> 0x3c)
   t68 = (v3564 >> 0x20)
   t69 = (v3566 >> (zext<64>(extract<7:0>(v3557)) & 0x3f))
   t70 = (v3573 ^ v3551)
   t71 = (v3580 * v3540)
   t72 = (v3587 ^ v3384)
   t73 = (v3598 ^ v3591)
   t74 = (v3600 | v3533)
   t75 = concat(0x0, ((v3632 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v3642)
   t77 = (v4371 | v3643)
   t78 = (v4378 | v4385)
   t79 = (v4394 * v4387)
   t80 = (v4411 + v4396)
   t81 = (v4413 * v2048)
   t82 = (v4436 * v4387)
   t83 = (v4442 + v4438)
   t84 = (v4444 * v2051)
   t85 = (v4482 + v2403)
   t86 = (v4505 * v4385)
   t87 = (v4507 + v2390)
   t88 = zext<?>(v4596)
   t89 = zext<?>(v4599)
   t90 = zext<?>(v4607)
   t91 = zext<?>(v4610)
   t92 = (v4618 >> 0x1e)
   t93 = zext<?>(v4627)
   t94 = zext<?>(v4630)
   t95 = zext<?>(v4646)
   t96 = zext<?>(v4657)
   t97 = (v4647 << 0x1e)
   t98 = (v4665 | v4611)
   t99 = (v4558 >> 0x3c)
  t100 = concat(extract<63:8>(v4679), (extract<7:0>(v4679) + zext<?>(v4688)))
  t101 = (v4702 & v4672)
  t102 = zext<?>(v4712)
  t103 = (v4713 << 0x3c)
  t104 = (v4704 - v4722)
  t105 = (v4724 + v4715)
  t106 = concat(extract<63:8>(v4631), 0x0)
  t107 = (v4985 & 0xffffffffffff0000)
  t108 = (v4994 | v4987)
  t109 = (v5026 * v4996)
  t110 = (v5028 + v4983)
  t111 = (v4983 ^ v5051)
  t112 = (v5053 * v5051)
  t113 = (v5064 >> 0x3c)
  t114 = (v5073 >> 0x20)
  t115 = (v5075 >> (zext<64>(extract<7:0>(v5066)) & 0x3f))
  t116 = (v5082 ^ v5060)
  t117 = (v5110 * v5051)
  t118 = (v5117 ^ v3038)
  t119 = (v5128 + v5121)
  t120 = concat(0x0, ((v3632 == 0) ? 0x1 : 0x0))
  t121 = concat(0x0, (((v3632 == 0) ? 0x1 : 0x0) & 0x8a))
  t122 = (v5185 * v3297)
  t123 = zext<?>(v5192)
  t124 = (v4362 | v5193)
  t125 = (v5187 * v5206)
  t126 = (v5213 + v5217)
  t127 = (v5217 ^ v5238)
  t128 = (v5240 * v5238)
  t129 = (v5251 >> 0x3c)
  t130 = (v5260 >> 0x20)
  t131 = (v5262 >> (zext<64>(extract<7:0>(v5253)) & 0x3f))
  t132 = (v5269 ^ v5247)
  t133 = (v5276 * v5238)
  t134 = (v5283 ^ v3384)
  t135 = (v5130 * v4511)
  t136 = (v5298 - v5294)
  t137 = (v5310 + v5294)
  t138 = (v5322 - v5314)
  t139 = (v5332 + v5324)
  t140 = (v5334 * v5342)
  t141 = (v5344 + v5314)
  t142 = (v5475 * v5206)
  t143 = (v5481 + v5477)
  t144 = (v5493 - v5348)
  t145 = (v5517 - v5348)
  t146 = (v5519 - v5503)
  t147 = (v5491 * v5108)
  t148 = (v5590 + v5527)
  t149 = (v5503 + v5620)
  t150 = (v5624 + v5348)
  t151 = (v5634 - v5348)
  t152 = (v5636 - v5503)
  t153 = (v5644 - v5620)
  t154 = (v5660 - v5626)
  t155 = (v5682 + v5674)
  t156 = (v5626 + v5692)
  t157 = (v5722 + v5714)
  t158 = (v5724 + 0xfffffffffff9d9d6)
  t159 = (v5287 - v5785)
  t160 = (v5797 + v5789)
  t161 = (v5799 * v5342)
  t162 = (v5807 + v5785)
  t163 = (v5819 - v5811)
  t164 = (v5773 - v5811)
  t165 = (v5846 - v5831)
  t166 = (v5881 * v5883)
  t167 = (v5885 + v5889)
  t168 = (v5885 - v5893)
  t169 = (v5905 + v5897)
  t170 = (v5907 * v5342)
  t171 = (v5897 - v5915)
  t172 = (v5938 + v5930)
  t173 = (v5930 - v5948)
  t174 = (v5889 + v5963)
  t175 = (v6003 | v5883)
  t176 = (v6019 * v6026)
  t177 = (v6010 | v5342)
  t178 = (v6032 * v6026)
  t179 = (v6045 * v6039)
  t180 = (v6047 + v6028)
  t181 = (v5994 | v5193)
  t182 = (v6194 + v5862)
  t183 = (v6196 + v5811)
  t184 = (v6217 - v6209)
  t185 = (v5611 - v5811)
  t186 = (v6227 - v6194)
  t187 = (v6235 - v5862)
  t188 = (v6265 + v6257)
  t189 = (v5963 - v5979)
  t190 = (v6283 + v6275)
  t191 = (v6308 + v6316)
  t192 = (v6363 * v6365)
  t193 = (v6371 + v6367)
  t194 = (v6039 * v6381)
  t195 = (v6387 + v6373)
  t196 = (v6389 + v6383)
  t197 = (v6488 - v6490)
  t198 = (v6500 + v6492)
  t199 = (v6510 | v3643)
  t200 = (v6512 * v6502)
  t201 = (v6525 + v6519)
  t202 = (v6599 + v4486)
  t203 = (v6601 * v6619)
  t204 = (v6611 + v6621)
  t205 = (v6644 * v4996)
  t206 = (v6650 * v6619)
  t207 = (v6652 + v6646)
  t208 = (v5811 + v6675)
  t209 = (v6677 + v6196)
  t210 = (v6701 + v6693)
  t211 = (v5893 + v4513)
  t212 = (v6759 + v5915)
  t213 = (v6767 + v5948)
  t214 = (v6775 + v5979)
  t215 = (v6807 + v6799)
  t216 = (v6809 + v5726)
  t217 = (v6864 - v6898)
  t218 = (v6900 + v6891)
  t219 = (v6916 + v6908)
  t220 = (v7094 ^ v7092)
  t221 = (v7096 * v7092)
  t222 = (v7107 >> 0x3c)
  t223 = (v7116 >> 0x20)
  t224 = (v7118 >> (zext<64>(extract<7:0>(v7109)) & 0x3f))
  t225 = (v7125 ^ v7103)
  t226 = (v7161 * v7092)
  t227 = (v7174 ^ v7172)
  t228 = (v7178 * v7172)
  t229 = (v7189 >> 0x3c)
  t230 = (v7198 >> 0x20)
  t231 = (v7200 >> (zext<64>(extract<7:0>(v7191)) & 0x3f))
  t232 = (v7207 ^ v7185)
  t233 = (v7214 * v7172)
  t234 = (v7221 ^ v7168)
  t235 = (v7234 ^ v7232)
  t236 = (v7236 * v7232)
  t237 = (v7247 >> 0x3c)
  t238 = (v7256 >> 0x20)
  t239 = (v7258 >> (zext<64>(extract<7:0>(v7249)) & 0x3f))
  t240 = (v7272 + v7225)
  t241 = (v7265 ^ v7243)
  t242 = (v7282 * v7232)
  t243 = (v7289 ^ v7168)
  t244 = (v7302 ^ v7300)
  t245 = (v7315 * v7300)
  t246 = (v7326 >> 0x3c)
  t247 = (v7335 >> 0x20)
  t248 = (v7337 >> (zext<64>(extract<7:0>(v7328)) & 0x3f))
  t249 = (v7351 ^ v7293)
  t250 = (v7344 ^ v7322)
  t251 = (v7360 * v7300)
  t252 = (v7367 ^ v7168)
  t253 = (v7378 ^ v7371)
  t254 = (v7391 ^ v2053)
  t255 = (v7380 | v7353)
  t256 = concat(0x0, ((v7446 == 1) ? 0x1 : 0x0))
  t257 = (v7452 ^ v7450)
  t258 = (v7454 * v7450)
  t259 = (v7465 >> 0x3c)
  t260 = (v7474 >> 0x20)
  t261 = (v7476 >> (zext<64>(extract<7:0>(v7467)) & 0x3f))
  t262 = (v7483 ^ v7461)
  t263 = (v7490 * v7450)
  t264 = (v7497 ^ v7168)
  t265 = concat(0x0, ((v7523 == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v7527)
  t267 = (v7528 * v7274)
  t268 = (v7847 - v7535)
  t269 = (v7849 + 0xa14e)
  t270 = (v8038 - v7535)
  t271 = (v8040 - v7865)
  t272 = (v8056 + v8048)
  t273 = (v7535 + v7539)
  t274 = (v8066 + v7865)
  t275 = (v8082 + v8074)
  t276 = -(v7552)
  t277 = (v8161 - v8157)
  t278 = (v8181 + v7552)
  t279 = (v8197 * v8199)
  t280 = (v8199 - v8205)
  t281 = (v8201 - v8205)
  t282 = (v8205 + v8215)
  t283 = (v8219 - v8215)
  t284 = concat(extract<63:8>(v8189), 0x0)
  t285 = -(v8579)
  t286 = (v8579 + v8589)
  t287 = (v8593 - v8589)
  t288 = -(v8640)
  t289 = (v8661 + v8640)
  t290 = (v8684 * v8686)
  t291 = -(v8723)
  t292 = (v8723 + v8733)
  t293 = (v8737 - v8733)
  t294 = (v8784 + v7539)
  t295 = (v8786 + v8031)
  t296 = (v8847 + v8492)
  t297 = (v8863 + v8855)
  t298 = (v9041 * v9039)
  t299 = (v9047 >> 0x20)
  t300 = (v9056 >> 0x3c)
  t301 = (v9049 >> (zext<64>(extract<7:0>(v9058)) & 0x3f))
  t302 = (v9065 ^ v9043)
  t303 = (v9074 * v9039)
  t304 = (v9081 ^ v9035)
  t305 = (v9037 << 0x30)
  t306 = (v9092 | v8931)
  t307 = (v9106 * v9085)
  t308 = -(v9108)
  t309 = (v9124 * v9085)
  t310 = (v9130 ^ v9035)
  t311 = (v9132 ^ v9126)
  t312 = (v9146 * v9085)
  t313 = (v9152 - v9148)
  t314 = extract<63:56>(v2048)
  t315 = extract<55:48>(v2048)
  t316 = extract<47:40>(v2048)
  t317 = extract<39:32>(v2048)
  t318 = extract<31:24>(v2048)
  t319 = extract<23:16>(v2048)
  t320 = extract<15:8>(v2048)
  t321 = extract<63:56>(v2050)
  t322 = extract<55:48>(v2050)
  t323 = extract<47:40>(v2050)
  t324 = extract<39:32>(v2050)
  t325 = extract<31:24>(v2050)
  t326 = extract<23:16>(v2050)
  t327 = extract<15:8>(v2050)
  t328 = extract<63:56>(v2054)
  t329 = extract<55:48>(v2054)
  t330 = extract<47:40>(v2054)
  t331 = extract<39:32>(v2054)
  t332 = extract<31:24>(v2054)
  t333 = extract<23:16>(v2054)
  t334 = extract<15:8>(v2054)
  t335 = extract<63:56>(v2058)
  t336 = extract<55:48>(v2058)
  t337 = extract<47:40>(v2058)
  t338 = extract<39:32>(v2058)
  t339 = extract<31:24>(v2058)
  t340 = extract<23:16>(v2058)
  t341 = extract<15:8>(v2058)
  t342 = extract<63:56>(v2056)
  t343 = extract<55:48>(v2056)
  t344 = extract<47:40>(v2056)
  t345 = extract<39:32>(v2056)
  t346 = extract<31:24>(v2056)
  t347 = extract<23:16>(v2056)
  t348 = extract<15:8>(v2056)
  t349 = extract<63:56>(v2051)
  t350 = extract<55:48>(v2051)
  t351 = extract<47:40>(v2051)
  t352 = extract<39:32>(v2051)
  t353 = extract<31:24>(v2051)
  t354 = extract<23:16>(v2051)
  t355 = extract<15:8>(v2051)
  t356 = extract<63:56>(v2053)
  t357 = extract<55:48>(v2053)
  t358 = extract<47:40>(v2053)
  t359 = extract<39:32>(v2053)
  t360 = extract<31:24>(v2053)
  t361 = extract<23:16>(v2053)
  t362 = extract<15:8>(v2053)
  t363 = extract<63:56>(v2055)
  t364 = extract<55:48>(v2055)
  t365 = extract<47:40>(v2055)
  t366 = extract<39:32>(v2055)
  t367 = extract<31:24>(v2055)
  t368 = extract<23:16>(v2055)
  t369 = extract<15:8>(v2055)
  t370 = extract<63:56>(v2057)
  t371 = extract<55:48>(v2057)
  t372 = extract<47:40>(v2057)
  t373 = extract<39:32>(v2057)
  t374 = extract<31:24>(v2057)
  t375 = extract<23:16>(v2057)
  t376 = extract<15:8>(v2057)
  t377 = extract<63:56>(v2403)
  t378 = extract<55:48>(v2403)
  t379 = extract<47:40>(v2403)
  t380 = extract<39:32>(v2403)
  t381 = extract<31:24>(v2403)
  t382 = extract<23:16>(v2403)
  t383 = extract<15:8>(v2403)
  t384 = extract<63:56>(v2059)
  t385 = extract<55:48>(v2059)
  t386 = extract<47:40>(v2059)
  t387 = extract<39:32>(v2059)
  t388 = extract<31:24>(v2059)
  t389 = extract<23:16>(v2059)
  t390 = extract<15:8>(v2059)
  t391 = extract<63:56>(v2049)
  t392 = extract<55:48>(v2049)
  t393 = extract<47:40>(v2049)
  t394 = extract<39:32>(v2049)
  t395 = extract<31:24>(v2049)
  t396 = extract<23:16>(v2049)
  t397 = extract<15:8>(v2049)
  t398 = extract<63:56>(v3046)
  t399 = extract<55:48>(v3046)
  t400 = extract<47:40>(v3046)
  t401 = extract<39:32>(v3046)
  t402 = extract<31:24>(v3046)
  t403 = extract<23:16>(v3046)
  t404 = extract<15:8>(v3046)
  t405 = extract<63:56>(v3038)
  t406 = extract<55:48>(v3038)
  t407 = extract<47:40>(v3038)
  t408 = extract<39:32>(v3038)
  t409 = extract<31:24>(v3038)
  t410 = extract<23:16>(v3038)
  t411 = extract<15:8>(v3038)
  t412 = (v3269 - v3276)
  t413 = extract<63:56>(v3297)
  t414 = extract<55:48>(v3297)
  t415 = extract<47:40>(v3297)
  t416 = extract<39:32>(v3297)
  t417 = extract<31:24>(v3297)
  t418 = extract<23:16>(v3297)
  t419 = extract<15:8>(v3297)
  t420 = (extract<31:0>(v3295) & extract<31:0>(v3216))
  t421 = extract<63:56>(v3359)
  t422 = extract<55:48>(v3359)
  t423 = extract<47:40>(v3359)
  t424 = extract<39:32>(v3359)
  t425 = extract<31:24>(v3358)
  t426 = extract<23:16>(v3358)
  t427 = extract<15:8>(v3358)
  t428 = extract<63:56>(v3320)
  t429 = extract<55:48>(v3320)
  t430 = extract<47:40>(v3320)
  t431 = extract<39:32>(v3320)
  t432 = extract<31:24>(v3320)
  t433 = extract<23:16>(v3320)
  t434 = extract<15:8>(v3320)
  t435 = (extract<31:0>(v3636) & 0x1)
  t436 = extract<63:56>(v3643)
  t437 = extract<55:48>(v3643)
  t438 = extract<47:40>(v3643)
  t439 = extract<39:32>(v3643)
  t440 = extract<31:24>(v3642)
  t441 = extract<23:16>(v3642)
  t442 = extract<15:8>(v3642)
  t443 = extract<63:56>(v4387)
  t444 = extract<55:48>(v4387)
  t445 = extract<47:40>(v4387)
  t446 = extract<39:32>(v4387)
  t447 = extract<31:24>(v4387)
  t448 = extract<23:16>(v4387)
  t449 = extract<15:8>(v4387)
  t450 = extract<63:56>(v4421)
  t451 = extract<55:48>(v4421)
  t452 = extract<47:40>(v4421)
  t453 = extract<39:32>(v4421)
  t454 = extract<31:24>(v4421)
  t455 = extract<23:16>(v4421)
  t456 = extract<15:8>(v4421)
  t457 = extract<63:56>(v4463)
  t458 = extract<55:48>(v4463)
  t459 = extract<47:40>(v4463)
  t460 = extract<39:32>(v4463)
  t461 = extract<31:24>(v4463)
  t462 = extract<23:16>(v4463)
  t463 = extract<15:8>(v4463)
  t464 = extract<63:56>(v4486)
  t465 = extract<55:48>(v4486)
  t466 = extract<47:40>(v4486)
  t467 = extract<39:32>(v4486)
  t468 = extract<31:24>(v4486)
  t469 = extract<23:16>(v4486)
  t470 = extract<15:8>(v4486)
  t471 = extract<63:56>(v4513)
  t472 = extract<55:48>(v4513)
  t473 = extract<47:40>(v4513)
  t474 = extract<39:32>(v4513)
  t475 = extract<31:24>(v4513)
  t476 = extract<23:16>(v4513)
  t477 = extract<15:8>(v4513)
  t478 = extract<63:56>(v4545)
  t479 = extract<55:48>(v4545)
  t480 = extract<47:40>(v4545)
  t481 = extract<39:32>(v4545)
  t482 = extract<31:24>(v4545)
  t483 = extract<23:16>(v4545)
  t484 = extract<15:8>(v4545)
  t485 = extract<63:56>(v4560)
  t486 = extract<55:48>(v4560)
  t487 = extract<47:40>(v4560)
  t488 = extract<39:32>(v4560)
  t489 = extract<31:24>(v4560)
  t490 = extract<23:16>(v4560)
  t491 = extract<15:8>(v4560)
  t492 = extract<31:0>(v4558)
  t493 = (v4596 & 0x3fffffff)
  t494 = extract<31:0>((0x4 + v4558))
  t495 = (v4607 & 0x3fffffff)
  t496 = extract<31:0>(v4620)
  t497 = (v4627 & 0x3fffffff)
  t498 = (v4610 - v4599)
  t499 = (extract<31:0>(v4620) + zext<?>(v4640))
  t500 = (v4646 & 0x3fffffff)
  t501 = (v4657 - v4630)
  t502 = (extract<7:0>(v4679) + zext<?>(v4688))
  t503 = zext<?>(v4711)
  t504 = extract<63:56>(v4996)
  t505 = extract<55:48>(v4996)
  t506 = extract<47:40>(v4996)
  t507 = extract<39:32>(v4996)
  t508 = extract<31:24>(v4996)
  t509 = extract<23:16>(v4996)
  t510 = extract<15:8>(v4996)
  t511 = extract<63:56>(v5032)
  t512 = extract<55:48>(v5032)
  t513 = extract<47:40>(v5032)
  t514 = extract<39:32>(v5032)
  t515 = extract<31:24>(v5032)
  t516 = extract<23:16>(v5032)
  t517 = extract<15:8>(v5032)
  t518 = (((v3632 == 0) ? 0x1 : 0x0) & 0x8a)
  t519 = zext<?>(v5191)
  t520 = extract<63:56>(v5193)
  t521 = extract<55:48>(v5193)
  t522 = extract<47:40>(v5193)
  t523 = extract<39:32>(v5193)
  t524 = extract<31:24>(v5192)
  t525 = extract<23:16>(v5192)
  t526 = extract<15:8>(v5192)
  t527 = extract<63:56>(v5219)
  t528 = extract<55:48>(v5219)
  t529 = extract<47:40>(v5219)
  t530 = extract<39:32>(v5219)
  t531 = extract<31:24>(v5219)
  t532 = extract<23:16>(v5219)
  t533 = extract<15:8>(v5219)
  t534 = extract<63:56>(v5537)
  t535 = extract<55:48>(v5537)
  t536 = extract<47:40>(v5537)
  t537 = extract<39:32>(v5537)
  t538 = extract<31:24>(v5537)
  t539 = extract<23:16>(v5537)
  t540 = extract<15:8>(v5537)
  t541 = extract<63:56>(v5726)
  t542 = extract<55:48>(v5726)
  t543 = extract<47:40>(v5726)
  t544 = extract<39:32>(v5726)
  t545 = extract<31:24>(v5726)
  t546 = extract<23:16>(v5726)
  t547 = extract<15:8>(v5726)
  t548 = extract<63:56>(v5758)
  t549 = extract<55:48>(v5758)
  t550 = extract<47:40>(v5758)
  t551 = extract<39:32>(v5758)
  t552 = extract<31:24>(v5758)
  t553 = extract<23:16>(v5758)
  t554 = extract<15:8>(v5758)
  t555 = extract<63:56>(v5831)
  t556 = extract<55:48>(v5831)
  t557 = extract<47:40>(v5831)
  t558 = extract<39:32>(v5831)
  t559 = extract<31:24>(v5831)
  t560 = extract<23:16>(v5831)
  t561 = extract<15:8>(v5831)
  t562 = extract<63:56>(v5915)
  t563 = extract<55:48>(v5915)
  t564 = extract<47:40>(v5915)
  t565 = extract<39:32>(v5915)
  t566 = extract<31:24>(v5915)
  t567 = extract<23:16>(v5915)
  t568 = extract<15:8>(v5915)
  t569 = extract<63:56>(v5948)
  t570 = extract<55:48>(v5948)
  t571 = extract<47:40>(v5948)
  t572 = extract<39:32>(v5948)
  t573 = extract<31:24>(v5948)
  t574 = extract<23:16>(v5948)
  t575 = extract<15:8>(v5948)
  t576 = extract<63:56>(v5979)
  t577 = extract<55:48>(v5979)
  t578 = extract<47:40>(v5979)
  t579 = extract<39:32>(v5979)
  t580 = extract<31:24>(v5979)
  t581 = extract<23:16>(v5979)
  t582 = extract<15:8>(v5979)
  t583 = extract<63:56>(v6196)
  t584 = extract<55:48>(v6196)
  t585 = extract<47:40>(v6196)
  t586 = extract<39:32>(v6196)
  t587 = extract<31:24>(v6196)
  t588 = extract<23:16>(v6196)
  t589 = extract<15:8>(v6196)
  t590 = extract<63:56>(v6409)
  t591 = extract<55:48>(v6409)
  t592 = extract<47:40>(v6409)
  t593 = extract<39:32>(v6409)
  t594 = extract<31:24>(v6409)
  t595 = extract<23:16>(v6409)
  t596 = extract<15:8>(v6409)
  t597 = extract<63:56>(v6430)
  t598 = extract<55:48>(v6430)
  t599 = extract<47:40>(v6430)
  t600 = extract<39:32>(v6430)
  t601 = extract<31:24>(v6430)
  t602 = extract<23:16>(v6430)
  t603 = extract<15:8>(v6430)
  t604 = extract<63:56>(v6443)
  t605 = extract<55:48>(v6443)
  t606 = extract<47:40>(v6443)
  t607 = extract<39:32>(v6443)
  t608 = extract<31:24>(v6443)
  t609 = extract<23:16>(v6443)
  t610 = extract<15:8>(v6443)
  t611 = extract<63:56>(v6456)
  t612 = extract<55:48>(v6456)
  t613 = extract<47:40>(v6456)
  t614 = extract<39:32>(v6456)
  t615 = extract<31:24>(v6456)
  t616 = extract<23:16>(v6456)
  t617 = extract<15:8>(v6456)
  t618 = extract<63:56>(v6533)
  t619 = extract<55:48>(v6533)
  t620 = extract<47:40>(v6533)
  t621 = extract<39:32>(v6533)
  t622 = extract<31:24>(v6533)
  t623 = extract<23:16>(v6533)
  t624 = extract<15:8>(v6533)
  t625 = extract<63:56>(v6625)
  t626 = extract<55:48>(v6625)
  t627 = extract<47:40>(v6625)
  t628 = extract<39:32>(v6625)
  t629 = extract<31:24>(v6625)
  t630 = extract<23:16>(v6625)
  t631 = extract<15:8>(v6625)
  t632 = extract<63:56>(v6656)
  t633 = extract<55:48>(v6656)
  t634 = extract<47:40>(v6656)
  t635 = extract<39:32>(v6656)
  t636 = extract<31:24>(v6656)
  t637 = extract<23:16>(v6656)
  t638 = extract<15:8>(v6656)
  t639 = extract<63:56>(v6711)
  t640 = extract<55:48>(v6711)
  t641 = extract<47:40>(v6711)
  t642 = extract<39:32>(v6711)
  t643 = extract<31:24>(v6711)
  t644 = extract<23:16>(v6711)
  t645 = extract<15:8>(v6711)
  t646 = extract<63:56>(v6833)
  t647 = extract<55:48>(v6833)
  t648 = extract<47:40>(v6833)
  t649 = extract<39:32>(v6833)
  t650 = extract<31:24>(v6833)
  t651 = extract<23:16>(v6833)
  t652 = extract<15:8>(v6833)
  t653 = extract<63:56>(v7176)
  t654 = extract<55:48>(v7176)
  t655 = extract<47:40>(v7176)
  t656 = extract<39:32>(v7176)
  t657 = extract<31:24>(v7176)
  t658 = extract<23:16>(v7176)
  t659 = extract<15:8>(v7176)
  t660 = extract<63:56>(v7393)
  t661 = extract<55:48>(v7393)
  t662 = extract<47:40>(v7393)
  t663 = extract<39:32>(v7393)
  t664 = extract<31:24>(v7393)
  t665 = extract<23:16>(v7393)
  t666 = extract<15:8>(v7393)
  t667 = (v7501 - v7508)
  t668 = (extract<31:0>(v7525) & extract<31:0>(v7448))
  t669 = extract<63:56>(v7539)
  t670 = extract<55:48>(v7539)
  t671 = extract<47:40>(v7539)
  t672 = extract<39:32>(v7539)
  t673 = extract<31:24>(v7539)
  t674 = extract<23:16>(v7539)
  t675 = extract<15:8>(v7539)
  t676 = extract<63:56>(v7554)
  t677 = extract<55:48>(v7554)
  t678 = extract<47:40>(v7554)
  t679 = extract<39:32>(v7554)
  t680 = extract<31:24>(v7554)
  t681 = extract<23:16>(v7554)
  t682 = extract<15:8>(v7554)
  t683 = extract<63:56>(v7567)
  t684 = extract<55:48>(v7567)
  t685 = extract<47:40>(v7567)
  t686 = extract<39:32>(v7567)
  t687 = extract<31:24>(v7567)
  t688 = extract<23:16>(v7567)
  t689 = extract<15:8>(v7567)
  t690 = extract<63:56>(v7580)
  t691 = extract<55:48>(v7580)
  t692 = extract<47:40>(v7580)
  t693 = extract<39:32>(v7580)
  t694 = extract<31:24>(v7580)
  t695 = extract<23:16>(v7580)
  t696 = extract<15:8>(v7580)
  t697 = extract<63:56>(v7593)
  t698 = extract<55:48>(v7593)
  t699 = extract<47:40>(v7593)
  t700 = extract<39:32>(v7593)
  t701 = extract<31:24>(v7593)
  t702 = extract<23:16>(v7593)
  t703 = extract<15:8>(v7593)
  t704 = extract<63:56>(v8124)
  t705 = extract<55:48>(v8124)
  t706 = extract<47:40>(v8124)
  t707 = extract<39:32>(v8124)
  t708 = extract<31:24>(v8124)
  t709 = extract<23:16>(v8124)
  t710 = extract<15:8>(v8124)
  t711 = extract<63:56>(v8492)
  t712 = extract<55:48>(v8492)
  t713 = extract<47:40>(v8492)
  t714 = extract<39:32>(v8492)
  t715 = extract<31:24>(v8492)
  t716 = extract<23:16>(v8492)
  t717 = extract<15:8>(v8492)
  t718 = extract<63:56>(v8189)
  t719 = extract<55:48>(v8189)
  t720 = extract<47:40>(v8189)
  t721 = extract<39:32>(v8189)
  t722 = extract<31:24>(v8189)
  t723 = extract<23:16>(v8189)
  t724 = extract<15:8>(v8189)
  t725 = extract<63:56>(v8247)
  t726 = extract<55:48>(v8247)
  t727 = extract<47:40>(v8247)
  t728 = extract<39:32>(v8247)
  t729 = extract<31:24>(v8247)
  t730 = extract<23:16>(v8247)
  t731 = extract<15:8>(v8247)
  t732 = extract<63:56>(v8621)
  t733 = extract<55:48>(v8621)
  t734 = extract<47:40>(v8621)
  t735 = extract<39:32>(v8621)
  t736 = extract<31:24>(v8621)
  t737 = extract<23:16>(v8621)
  t738 = extract<15:8>(v8621)
  t739 = extract<63:56>(v8665)
  t740 = extract<55:48>(v8665)
  t741 = extract<47:40>(v8665)
  t742 = extract<39:32>(v8665)
  t743 = extract<31:24>(v8665)
  t744 = extract<23:16>(v8665)
  t745 = extract<15:8>(v8665)
  t746 = extract<63:56>(v8696)
  t747 = extract<55:48>(v8696)
  t748 = extract<47:40>(v8696)
  t749 = extract<39:32>(v8696)
  t750 = extract<31:24>(v8696)
  t751 = extract<23:16>(v8696)
  t752 = extract<15:8>(v8696)
  t753 = extract<63:56>(v8765)
  t754 = extract<55:48>(v8765)
  t755 = extract<47:40>(v8765)
  t756 = extract<39:32>(v8765)
  t757 = extract<31:24>(v8765)
  t758 = extract<23:16>(v8765)
  t759 = extract<15:8>(v8765)
  t760 = extract<63:56>(v8794)
  t761 = extract<55:48>(v8794)
  t762 = extract<47:40>(v8794)
  t763 = extract<39:32>(v8794)
  t764 = extract<31:24>(v8794)
  t765 = extract<23:16>(v8794)
  t766 = extract<15:8>(v8794)
  t767 = extract<63:56>(v8913)
  t768 = extract<55:48>(v8913)
  t769 = extract<47:40>(v8913)
  t770 = extract<39:32>(v8913)
  t771 = extract<31:24>(v8913)
  t772 = extract<23:16>(v8913)
  t773 = extract<15:8>(v8913)
  t774 = extract<63:56>(v8921)
  t775 = extract<55:48>(v8921)
  t776 = extract<47:40>(v8921)
  t777 = extract<39:32>(v8921)
  t778 = extract<31:24>(v8921)
  t779 = extract<23:16>(v8921)
  t780 = extract<15:8>(v8921)
  t781 = extract<63:56>(v8953)
  t782 = extract<55:48>(v8953)
  t783 = extract<47:40>(v8953)
  t784 = extract<39:32>(v8953)
  t785 = extract<31:24>(v8953)
  t786 = extract<23:16>(v8953)
  t787 = extract<15:8>(v8953)
  t788 = extract<63:56>(v8951)
  t789 = extract<55:48>(v8951)
  t790 = extract<47:40>(v8951)
  t791 = extract<39:32>(v8951)
  t792 = extract<31:24>(v8951)
  t793 = extract<23:16>(v8951)
  t794 = extract<15:8>(v8951)
  t795 = extract<7:0>(v9099)
  t796 = (0x2 * extract<7:0>(v9099))
  t797 = (0x3 * extract<7:0>(v9099))
  t798 = (0x4 * extract<7:0>(v9099))
  t799 = (0x5 * extract<7:0>(v9099))
  t800 = (0x6 * extract<7:0>(v9099))
  t801 = (0x7 * extract<7:0>(v9099))
  t802 = (0x8 * extract<7:0>(v9099))
  t803 = (0x9 * extract<7:0>(v9099))
  t804 = (0xa * extract<7:0>(v9099))
  t805 = (0xb * extract<7:0>(v9099))
  t806 = (0xc * extract<7:0>(v9099))
  t807 = (0xd * extract<7:0>(v9099))
  t808 = (0xe * extract<7:0>(v9099))
  t809 = (0xf * extract<7:0>(v9099))
  t810 = (0x10 * extract<7:0>(v9099))
  t811 = (0x11 * extract<7:0>(v9099))
  t812 = (0x12 * extract<7:0>(v9099))
  t813 = (0x13 * extract<7:0>(v9099))
  t814 = (0x14 * extract<7:0>(v9099))
  t815 = (0x15 * extract<7:0>(v9099))
  t816 = (0x16 * extract<7:0>(v9099))
  t817 = (0x17 * extract<7:0>(v9099))
  t818 = (0x18 * extract<7:0>(v9099))
  t819 = (0x19 * extract<7:0>(v9099))
  t820 = (0x1a * extract<7:0>(v9099))
  t821 = (0x1b * extract<7:0>(v9099))
  t822 = (0x1c * extract<7:0>(v9099))
  t823 = (0x1d * extract<7:0>(v9099))
  t824 = (0x1e * extract<7:0>(v9099))
  t825 = (0x1f * extract<7:0>(v9099))
  t826 = (0x20 * extract<7:0>(v9099))
  t827 = (0x21 * extract<7:0>(v9099))
  t828 = (0x22 * extract<7:0>(v9099))
  t829 = (0x23 * extract<7:0>(v9099))
  t830 = (0x24 * extract<7:0>(v9099))
  t831 = (0x25 * extract<7:0>(v9099))
  t832 = (0x26 * extract<7:0>(v9099))
  t833 = (0x27 * extract<7:0>(v9099))
  t834 = (0x28 * extract<7:0>(v9099))
  t835 = (0x29 * extract<7:0>(v9099))
  t836 = (0x2a * extract<7:0>(v9099))
  t837 = (0x2b * extract<7:0>(v9099))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427fc1b8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419193fb: mov rbp, rsp
    rbp = v2770;

    // 0x141919405: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141919414: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14191941c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141919468: mov rcx, rax
    rcx = v2869;

    // 0x14191947b: imul rdx, rsi
    rdx = v2900;

    // 0x1419194c0: mov r8, r9
    r8 = v2805;

    // 0x1419194c3: xor r8, rdx
    r8 = t1;

    // 0x1419194c6: imul r8, rdx
    r8 = t2;

    // 0x1419194ca: mov rcx, r8
    rcx = v3002;

    // 0x1419194cd: shr rcx, 0x3c
    rcx = t3;

    // 0x1419194d1: mov rax, r8
    rax = v3002;

    // 0x1419194d4: shr rax, 0x20
    rax = t4;

    // 0x1419194d8: shr rax, cl
    rax = t5;

    // 0x1419194db: xor rax, r8
    rax = t6;

    // 0x1419194de: imul rax, rdx
    rax = t7;

    // 0x1419194ec: mov r8, r9
    r8 = v2805;

    // 0x1419194ef: mov r10, r9
    r10 = v2805;

    // 0x1419194f2: xor r8, rdx
    r8 = t8;

    // 0x1419194f5: imul r8, rdx
    r8 = t9;

    // 0x1419194f9: mov rcx, r8
    rcx = v3055;

    // 0x1419194fc: shr rcx, 0x3c
    rcx = t10;

    // 0x141919500: mov r9, r8
    r9 = v3055;

    // 0x141919503: shr r9, 0x20
    r9 = t11;

    // 0x141919507: shr r9, cl
    r9 = t12;

    // 0x14191950a: xor r9, r8
    r9 = t13;

    // 0x14191950d: imul r9, rdx
    r9 = t14;

    // 0x141919511: xor r9, rax
    r9 = t15;

    // 0x14191951e: xor r8, r9
    r8 = t16;

    // 0x14191952b: mov r9, r10
    r9 = v3046;

    // 0x14191952e: mov r14, r10
    r14 = v3046;

    // 0x141919538: xor r9, rdx
    r9 = t17;

    // 0x14191953b: imul r9, rdx
    r9 = t18;

    // 0x14191953f: mov rcx, r9
    rcx = v3135;

    // 0x141919542: shr rcx, 0x3c
    rcx = t19;

    // 0x141919546: mov r10, r9
    r10 = v3135;

    // 0x141919549: shr r10, 0x20
    r10 = t20;

    // 0x14191954d: shr r10, cl
    r10 = t21;

    // 0x141919550: xor r10, r9
    r10 = t22;

    // 0x141919553: imul r10, rdx
    r10 = t23;

    // 0x141919557: xor r10, rax
    r10 = t24;

    // 0x141919568: xor rcx, r10
    rcx = t25;

    // 0x14191956d: or rcx, r8
    rcx = t26;

    // 0x141919570: sete dl
    rdx = t27;

    // 0x14191957d: mov r9, r14
    r9 = v3115;

    // 0x141919580: xor r9, r8
    r9 = t28;

    // 0x141919583: imul r9, r8
    r9 = t29;

    // 0x141919587: mov rcx, r9
    rcx = v3229;

    // 0x14191958a: shr rcx, 0x3c
    rcx = t30;

    // 0x14191958e: mov r10, r9
    r10 = v3229;

    // 0x141919591: shr r10, 0x20
    r10 = t31;

    // 0x141919595: shr r10, cl
    r10 = t32;

    // 0x141919598: xor r10, r9
    r10 = t33;

    // 0x14191959b: imul r10, r8
    r10 = t34;

    // 0x14191959f: xor r10, rax
    r10 = t35;

    // 0x1419195b2: sete r8b
    r8 = t36;

    // 0x1419195b6: mov r14, r8
    r14 = v3293;

    // 0x1419195b9: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1419195cf: imul rcx, rax
    rcx = t37;

    // 0x1419195dd: mov r10, rcx
    r10 = v3312;

    // 0x1419195e0: mov rax, rcx
    rax = v3312;

    // 0x1419195e3: xor r10, r9
    r10 = t38;

    // 0x1419195e6: imul r10, r9
    r10 = t39;

    // 0x1419195ea: mov rcx, r10
    rcx = v3329;

    // 0x1419195ed: shr rcx, 0x3c
    rcx = t40;

    // 0x1419195f1: mov r8, r10
    r8 = v3329;

    // 0x1419195f4: shr r8, 0x20
    r8 = t41;

    // 0x1419195f8: shr r8, cl
    r8 = t42;

    // 0x1419195fb: and r14d, edx
    r14 = t43;

    // 0x141919605: xor r8, r10
    r8 = t44;

    // 0x141919608: imul r8, r9
    r8 = t45;

    // 0x141919616: mov r10, rax
    r10 = v3320;

    // 0x141919619: xor r10, r9
    r10 = t46;

    // 0x14191961c: imul r10, r9
    r10 = t47;

    // 0x141919620: mov rcx, r10
    rcx = v3399;

    // 0x141919623: shr rcx, 0x3c
    rcx = t48;

    // 0x141919627: mov rdx, r10
    rdx = v3399;

    // 0x14191962a: shr rdx, 0x20
    rdx = t49;

    // 0x14191962e: shr rdx, cl
    rdx = t50;

    // 0x141919631: xor rdx, r10
    rdx = t51;

    // 0x141919634: imul rdx, r9
    rdx = t52;

    // 0x141919638: xor rdx, r8
    rdx = t53;

    // 0x141919645: mov r10, rax
    r10 = v3320;

    // 0x14191964c: xor r10, r9
    r10 = t54;

    // 0x14191964f: imul r10, r9
    r10 = t55;

    // 0x141919653: mov rcx, r10
    rcx = v3468;

    // 0x141919656: shr rcx, 0x3c
    rcx = t56;

    // 0x14191965a: mov r14, r10
    r14 = v3468;

    // 0x14191965d: shr r14, 0x20
    r14 = t57;

    // 0x141919661: shr r14, cl
    r14 = t58;

    // 0x14191966e: xor rcx, rdx
    rcx = t59;

    // 0x141919671: xor r14, r10
    r14 = t60;

    // 0x141919674: imul r14, r9
    r14 = t61;

    // 0x141919678: xor r14, r8
    r14 = t62;

    // 0x141919685: xor rdx, r14
    rdx = t63;

    // 0x141919688: or rdx, rcx
    rdx = t64;

    // 0x141919695: mov r10, rax
    r10 = v3320;

    // 0x141919698: xor r10, r9
    r10 = t65;

    // 0x14191969b: imul r10, r9
    r10 = t66;

    // 0x14191969f: mov rcx, r10
    rcx = v3551;

    // 0x1419196a2: shr rcx, 0x3c
    rcx = t67;

    // 0x1419196a6: mov r14, r10
    r14 = v3551;

    // 0x1419196a9: shr r14, 0x20
    r14 = t68;

    // 0x1419196ad: shr r14, cl
    r14 = t69;

    // 0x1419196b0: xor r14, r10
    r14 = t70;

    // 0x1419196b3: imul r14, r9
    r14 = t71;

    // 0x1419196b7: xor r14, r8
    r14 = t72;

    // 0x1419196c4: xor rcx, r14
    rcx = t73;

    // 0x1419196d0: or rcx, rdx
    rcx = t74;

    // 0x1419196d9: sete r13b
    r13 = t75;

    // 0x1419196e1: and r13d, esi
    r13 = t76;

    // 0x1419196eb: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1419196fd: mov r9, rax
    r9 = v3661;

    // 0x141919700: mov rdx, rax
    rdx = v3661;

    // 0x141919703: xor r9, rsi
    r9 = v3663;

    // 0x14191970a: mov rcx, r9
    rcx = v3676;

    // 0x141919711: mov rax, r9
    rax = v3676;

    // 0x141919725: mov r14, rdx
    r14 = v3667;

    // 0x141919728: xor r14, r10
    r14 = v3705;

    // 0x14191972f: mov rcx, r14
    rcx = v3716;

    // 0x141919736: mov r15, r14
    r15 = v3716;

    // 0x14191976c: mov r10, rdx
    r10 = v3667;

    // 0x14191976f: xor r10, rsi
    r10 = v3783;

    // 0x141919776: mov rcx, r10
    rcx = v3805;

    // 0x14191977d: mov r14, r10
    r14 = v3805;

    // 0x1419197ac: or rcx, r9
    rcx = v3776;

    // 0x1419197bd: mov r14, rdx
    r14 = v3667;

    // 0x1419197c0: xor r14, r10
    r14 = v3894;

    // 0x1419197c7: mov rcx, r14
    rcx = v3905;

    // 0x1419197ce: mov r15, r14
    r15 = v3905;

    // 0x141919817: mov r10, rdx
    r10 = v3993;

    // 0x141919821: mov rcx, r10
    rcx = v4006;

    // 0x141919828: mov rax, r10
    rax = v4006;

    // 0x141919835: mov r14, rax
    r14 = v4035;

    // 0x141919842: mov rax, r12
    rax = v2673;

    // 0x141919845: mov r12, rdx
    r12 = v3993;

    // 0x14191984f: mov rcx, r12
    rcx = v4057;

    // 0x141919856: mov r10, r12
    r10 = v4057;

    // 0x141919878: mov r15, rdx
    r15 = v3993;

    // 0x141919886: mov rcx, r15
    rcx = v4130;

    // 0x14191988d: mov r12, r15
    r12 = v4130;

    // 0x1419198d3: mov rcx, rdx
    rcx = v4222;

    // 0x1419198da: mov r12, rdx
    r12 = v4222;

    // 0x1419198fe: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2966;

    // 0x141919912: mov r14, rcx
    r14 = v4300;

    // 0x14191992f: or rcx, rsi
    rcx = v4320;

    // 0x141919932: mov r9, rdi
    r9 = v3975;

    // 0x141919935: or r9, r14
    r9 = v4353;

    // 0x14191993b: mov r10, r9
    r10 = v4362;

    // 0x141919942: or r10, r13
    r10 = t77;

    // 0x141919945: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3359;

    // 0x14191994c: or r10, rsi
    r10 = t78;

    // 0x141919959: imul rcx, r10
    rcx = t79;

    // 0x14191996e: add r14, rcx
    r14 = t80;

    // 0x141919971: imul r14, qword ptr [rax + 8]
    r14 = t81;

    // 0x141919984: imul rcx, r10
    rcx = t82;

    // 0x141919992: add r10, rcx
    r10 = t83;

    // 0x14191999c: imul r10, qword ptr [rax + 0xe8]
    r10 = t84;

    // 0x1419199b5: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2792;

    // 0x1419199c0: add rcx, qword ptr [rax + 0x150]
    rcx = t85;

    // 0x1419199d8: imul rcx, rsi
    rcx = t86;

    // 0x1419199dc: mov r14, rsi
    r14 = v4385;

    // 0x1419199df: add rcx, qword ptr [rax + 0xc0]
    rcx = t87;

    // 0x1419199ed: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1419199f7: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141919a02: mov rsi, qword ptr [rax + 0x50]
    rsi = v2054;

    // 0x141919a06: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x141919a37: mov ecx, esi
    rcx = t88;

    // 0x141919a39: and ecx, eax
    rcx = t89;

    // 0x141919a3b: lea r10d, [rsi + 4]
    r10 = t90;

    // 0x141919a3f: and r10d, eax
    r10 = t91;

    // 0x141919a42: mov r15, rsi
    r15 = v4558;

    // 0x141919a45: shr r15, 0x1e
    r15 = t92;

    // 0x141919a49: mov r12d, r15d
    r12 = t93;

    // 0x141919a4c: and r12d, eax
    r12 = t94;

    // 0x141919a52: adc r15d, 0
    r15 = t95;

    // 0x141919a56: mov ecx, r15d
    rcx = t95;

    // 0x141919a59: and ecx, eax
    rcx = t96;

    // 0x141919a5b: shl r15, 0x1e
    r15 = t97;

    // 0x141919a5f: or r15, r10
    r15 = t98;

    // 0x141919a62: shr rsi, 0x3c
    rsi = t99;

    // 0x141919a69: adc sil, 0
    rsi = t100;

    // 0x141919a77: and rcx, r15
    rcx = t101;

    // 0x141919a7a: movzx eax, sil
    rax = t102;

    // 0x141919a7e: shl rax, 0x3c
    rax = t103;

    // 0x141919a89: sub rcx, rbx
    rcx = t104;

    // 0x141919a8c: add rcx, rax
    rcx = t105;

    // 0x141919a9c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2869;

    // 0x141919ac1: setb r12b
    r12 = t106;

    // 0x141919ad1: imul r10, rsi
    r10 = v4761;

    // 0x141919aff: add rax, r15
    rax = v4843;

    // 0x141919b2e: or r12b, dl
    r12 = t106;

    // 0x141919b64: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3046;

    // 0x141919b6b: mov rcx, rsi
    rcx = v4983;

    // 0x141919b6e: and rcx, 0xffffffffffff0000
    rcx = t107;

    // 0x141919b79: or rdx, rcx
    rdx = t108;

    // 0x141919b80: mov r11, rbx
    r11 = v4722;

    // 0x141919b83: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3993;

    // 0x141919b94: imul rcx, rdx
    rcx = t109;

    // 0x141919b98: add rcx, rsi
    rcx = t110;

    // 0x141919ba9: xor rsi, rdi
    rsi = t111;

    // 0x141919bac: imul rsi, rdi
    rsi = t112;

    // 0x141919bb0: mov rcx, rsi
    rcx = v5060;

    // 0x141919bb3: shr rcx, 0x3c
    rcx = t113;

    // 0x141919bb7: mov r10, rsi
    r10 = v5060;

    // 0x141919bba: shr r10, 0x20
    r10 = t114;

    // 0x141919bbe: shr r10, cl
    r10 = t115;

    // 0x141919bc9: mov r15, qword ptr [rbp - 0x58]
    r15 = v3667;

    // 0x141919bd1: mov r11, rbx
    r11 = v5016;

    // 0x141919bd4: xor r10, rsi
    r10 = t116;

    // 0x141919bd7: imul r10, rdi
    r10 = t117;

    // 0x141919bdb: xor r10, qword ptr [rbp - 8]
    r10 = t118;

    // 0x141919be9: add rdi, r10
    rdi = t119;

    // 0x141919bf7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2835;

    // 0x141919bfd: mov cl, byte ptr [rbp - 0x78]
    rcx = t120;

    // 0x141919c00: or cl, dl
    rcx = t120;

    // 0x141919c02: and cl, al
    rcx = t121;

    // 0x141919c0e: imul rdx, qword ptr [rbp - 0x18]
    rdx = t122;

    // 0x141919c13: movzx eax, cl
    rax = t123;

    // 0x141919c1a: or r9, rax
    r9 = t124;

    // 0x141919c1d: imul rdx, r9
    rdx = t125;

    // 0x141919c21: mov rax, qword ptr [rbp - 0x80]
    rax = v3320;

    // 0x141919c25: add rdx, rax
    rdx = t126;

    // 0x141919c39: xor rax, r10
    rax = t127;

    // 0x141919c3c: imul rax, r10
    rax = t128;

    // 0x141919c40: mov rcx, rax
    rcx = v5247;

    // 0x141919c43: shr rcx, 0x3c
    rcx = t129;

    // 0x141919c47: mov rsi, rax
    rsi = v5247;

    // 0x141919c4a: shr rsi, 0x20
    rsi = t130;

    // 0x141919c4e: shr rsi, cl
    rsi = t131;

    // 0x141919c51: xor rsi, rax
    rsi = t132;

    // 0x141919c54: imul rsi, r10
    rsi = t133;

    // 0x141919c58: xor rsi, r8
    rsi = t134;

    // 0x141919c5b: imul rdi, r14
    rdi = t135;

    // 0x141919c69: sub rax, rdi
    rax = t136;

    // 0x141919c6c: mov r14, qword ptr [rbp - 0x28]
    r14 = v3609;

    // 0x141919c70: imul rax, r14
    rax = v5300;

    // 0x141919c74: add rax, rdi
    rax = t137;

    // 0x141919c77: mov rcx, rsi
    rcx = v5287;

    // 0x141919c7a: sub rcx, rax
    rcx = t138;

    // 0x141919c87: add rdi, rcx
    rdi = t139;

    // 0x141919c8a: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3643;

    // 0x141919c91: imul rdi, rbx
    rdi = t140;

    // 0x141919c95: add rdi, rax
    rdi = t141;

    // 0x141919c98: mov r12, qword ptr [rbp - 0x90]
    r12 = v4333;

    // 0x141919c9f: mov rcx, r12
    rcx = v5356;

    // 0x141919ca2: mov r8, r15
    r8 = v5095;

    // 0x141919cbe: add rax, r15
    rax = v5095;

    // 0x141919ce4: xor r8, r10
    r8 = v5419;

    // 0x141919ceb: mov rcx, r8
    rcx = v5428;

    // 0x141919cf2: mov rax, r8
    rax = v5428;

    // 0x141919d11: imul rcx, r9
    rcx = t142;

    // 0x141919d1f: add rdx, rcx
    rdx = t143;

    // 0x141919d22: mov rcx, rdx
    rcx = v5483;

    // 0x141919d2f: sub rdx, rdi
    rdx = t144;

    // 0x141919d32: imul rdx, qword ptr [rbp - 0x20]
    rdx = v5495;

    // 0x141919d44: mov r8, rax
    r8 = v5468;

    // 0x141919d47: sub r8, rdi
    r8 = t145;

    // 0x141919d4a: sub r8, rdx
    r8 = t146;

    // 0x141919d4d: mov r9, r11
    r9 = v5108;

    // 0x141919d50: imul rcx, r11
    rcx = t147;

    // 0x141919d69: mov rcx, r9
    rcx = v5561;

    // 0x141919d70: mov rax, r9
    rax = v5561;

    // 0x141919d84: add rcx, r8
    rcx = t148;

    // 0x141919d92: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3975;

    // 0x141919d99: imul rcx, r11
    rcx = v5592;

    // 0x141919d9d: lea r8, [rdx + rcx]
    r8 = t149;

    // 0x141919da1: add r8, rdi
    r8 = t150;

    // 0x141919da4: mov r9, rax
    r9 = v5611;

    // 0x141919da7: sub r9, rdi
    r9 = t151;

    // 0x141919daa: sub r9, rdx
    r9 = t152;

    // 0x141919dad: sub r9, rcx
    r9 = t153;

    // 0x141919dba: sub rcx, r8
    rcx = t154;

    // 0x141919dc1: sub r9, rcx
    r9 = v5652;

    // 0x141919dce: add rdx, r9
    rdx = t155;

    // 0x141919dd1: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4532;

    // 0x141919dd8: add r8, rdi
    r8 = t156;

    // 0x141919ddb: add r8, rcx
    r8 = v5694;

    // 0x141919de6: add r8, rdx
    r8 = v5702;

    // 0x141919df3: lea rdx, [rcx + r8]
    rdx = t157;

    // 0x141919df7: add rdx, -0x6262a
    rdx = t158;

    // 0x141919e02: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4046;

    // 0x141919e0c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4421;

    // 0x141919e21: mov rdi, r14
    rdi = v5308;

    // 0x141919e24: mov rcx, r14
    rcx = v5308;

    // 0x141919e27: imul rcx, r13
    rcx = v5773;

    // 0x141919e2b: sub rsi, rcx
    rsi = t159;

    // 0x141919e38: add r14, rsi
    r14 = t160;

    // 0x141919e3b: imul r14, rbx
    r14 = t161;

    // 0x141919e3f: add r14, rcx
    r14 = t162;

    // 0x141919e4c: sub rdx, r14
    rdx = t163;

    // 0x141919e4f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4320;

    // 0x141919e53: imul rdx, rcx
    rdx = v5821;

    // 0x141919e5e: sub r13, r14
    r13 = t164;

    // 0x141919e61: sub r13, rdx
    r13 = t165;

    // 0x141919e64: imul r13, r11
    r13 = v5854;

    // 0x141919e7a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3359;

    // 0x141919e81: imul rdx, r9
    rdx = t166;

    // 0x141919e8f: lea r10, [rdx + r15]
    r10 = t167;

    // 0x141919e93: imul r10, rdi
    r10 = v5891;

    // 0x141919e97: sub rdx, r10
    rdx = t168;

    // 0x141919ea4: add r12, rdx
    r12 = t169;

    // 0x141919ea7: imul r12, rbx
    r12 = t170;

    // 0x141919eaf: sub rdx, r12
    rdx = t171;

    // 0x141919ebc: add rsi, rdx
    rsi = t172;

    // 0x141919ebf: imul rsi, rcx
    rsi = v5940;

    // 0x141919ec7: sub rdx, rsi
    rdx = t173;

    // 0x141919eca: add r15, rdx
    r15 = t174;

    // 0x141919ecd: imul r15, r11
    r15 = v5971;

    // 0x141919ed5: or r11, rcx
    r11 = v5618;

    // 0x141919ed8: mov rcx, r11
    rcx = v5994;

    // 0x141919ede: or rcx, r9
    rcx = t175;

    // 0x141919eee: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4545;

    // 0x141919ef5: imul rsi, rdi
    rsi = t176;

    // 0x141919ef9: or rcx, rbx
    rcx = t177;

    // 0x141919efc: imul rcx, rdi
    rcx = t178;

    // 0x141919f0e: imul r12, rcx
    r12 = t179;

    // 0x141919f12: add r12, rsi
    r12 = t180;

    // 0x141919f15: mov rdi, qword ptr [rbp - 8]
    rdi = v5147;

    // 0x141919f1c: or rdi, qword ptr [rbp - 0x10]
    rdi = v2835;

    // 0x141919f32: add rsi, qword ptr [rbp - 0xd8]
    rsi = v5404;

    // 0x141919f39: or rdi, qword ptr [rbp - 0x90]
    rdi = v4333;

    // 0x141919f40: or rdi, qword ptr [rbp - 0x98]
    rdi = v4300;

    // 0x141919f47: or rdi, r11
    rdi = v5994;

    // 0x141919f4e: or r11, qword ptr [rbp - 0x78]
    r11 = t181;

    // 0x141919f52: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4573;

    // 0x141919f67: mov rbx, r11
    rbx = v6130;

    // 0x141919f87: add rdi, r11
    rdi = v6138;

    // 0x141919f98: add r8, r11
    r8 = v6138;

    // 0x141919f9b: mov r9, r8
    r9 = v6184;

    // 0x141919f9e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5831;

    // 0x141919fa5: lea r11, [r8 + r13]
    r11 = t182;

    // 0x141919fad: add r11, r14
    r11 = t183;

    // 0x141919fba: sub r15, r11
    r15 = t184;

    // 0x141919fbd: sub rax, r14
    rax = t185;

    // 0x141919fc0: sub rax, r8
    rax = t186;

    // 0x141919fc3: sub rax, r13
    rax = t187;

    // 0x141919fc6: mov r13, qword ptr [rbp - 0x90]
    r13 = v4333;

    // 0x141919fd1: sub rax, r15
    rax = v6243;

    // 0x141919fde: add r8, rax
    r8 = t188;

    // 0x141919fe1: sub rdx, qword ptr [rbp - 0x18]
    rdx = t189;

    // 0x141919fef: add rax, rdx
    rax = t190;

    // 0x141919ffa: sub rdx, rax
    rdx = v6275;

    // 0x14191a007: add rdx, rax
    rdx = t191;

    // 0x14191a00a: mov r11, qword ptr [rbp - 0x98]
    r11 = v4300;

    // 0x14191a019: sub r9, rdi
    r9 = v6192;

    // 0x14191a028: or r11, r13
    r11 = v6251;

    // 0x14191a02b: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4545;

    // 0x14191a03c: imul r13, rax
    r13 = t192;

    // 0x14191a040: mov rax, qword ptr [rbp - 0x50]
    rax = v4928;

    // 0x14191a044: add rax, r13
    rax = t193;

    // 0x14191a051: imul rcx, r13
    rcx = t194;

    // 0x14191a05f: add r13, rax
    r13 = t195;

    // 0x14191a062: add r13, rcx
    r13 = t196;

    // 0x14191a069: add r13, r12
    r13 = v6051;

    // 0x14191a06c: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4046;

    // 0x14191a078: mov rax, qword ptr [rbp - 0x58]
    rax = v5537;

    // 0x14191a081: mov rax, qword ptr [rbp - 0x88]
    rax = v5219;

    // 0x14191a090: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4463;

    // 0x14191a09f: add rsi, qword ptr [rbp - 0x80]
    rsi = v5383;

    // 0x14191a0ab: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4560;

    // 0x14191a0b2: mov rax, qword ptr [rbp - 0x40]
    rax = v4948;

    // 0x14191a0b6: sub rsi, rax
    rsi = t197;

    // 0x14191a0c3: add rcx, rsi
    rcx = t198;

    // 0x14191a0c6: mov rsi, qword ptr [rbp - 8]
    rsi = v6103;

    // 0x14191a0ca: or rsi, qword ptr [rbp - 0xa8]
    rsi = t199;

    // 0x14191a0d1: imul rsi, rcx
    rsi = t200;

    // 0x14191a0e2: add rcx, rsi
    rcx = t201;

    // 0x14191a0fb: add rbx, qword ptr [rbp - 0x20]
    rbx = v6149;

    // 0x14191a0ff: add rbx, rdi
    rbx = v6332;

    // 0x14191a102: add r9, rbx
    r9 = v6566;

    // 0x14191a129: add rsi, qword ptr [rbp - 0x108]
    rsi = t202;

    // 0x14191a13d: mov r9, qword ptr [rbp - 0x110]
    r9 = v4387;

    // 0x14191a144: imul rsi, r9
    rsi = t203;

    // 0x14191a148: add rdi, rsi
    rdi = t204;

    // 0x14191a15d: imul rcx, qword ptr [rbp - 0x38]
    rcx = t205;

    // 0x14191a162: mov rax, qword ptr [rbp - 0x30]
    rax = v5032;

    // 0x14191a166: imul rax, r9
    rax = t206;

    // 0x14191a16a: add rax, rcx
    rax = t207;

    // 0x14191a175: mov rax, qword ptr [rbp - 0xb0]
    rax = v4532;

    // 0x14191a17c: add r14, rax
    r14 = t208;

    // 0x14191a17f: add r14, qword ptr [rbp - 0x10]
    r14 = t209;

    // 0x14191a183: add r14, r15
    r14 = v6685;

    // 0x14191a190: add rcx, r14
    rcx = t210;

    // 0x14191a193: add rcx, r8
    rcx = v6703;

    // 0x14191a1ab: add rcx, qword ptr [rbp - 0x68]
    rcx = v6732;

    // 0x14191a1b7: add r10, qword ptr [rbp - 0x118]
    r10 = t211;

    // 0x14191a1be: add r10, qword ptr [rbp - 0x60]
    r10 = t212;

    // 0x14191a1c2: add r10, qword ptr [rbp - 0x48]
    r10 = t213;

    // 0x14191a1c6: add r10, qword ptr [rbp - 0x18]
    r10 = t214;

    // 0x14191a1ca: add r10, qword ptr [rbp - 0x28]
    r10 = v6783;

    // 0x14191a1ce: add r10, rdx
    r10 = v6791;

    // 0x14191a1db: add rax, r10
    rax = t215;

    // 0x14191a1de: add rax, qword ptr [rbp - 0x70]
    rax = t216;

    // 0x14191a1e9: pop rbp
    rbp = v2057;

    // 0x14142f45c: mov rbp, rsp
    rbp = v6838;

    // 0x14142f466: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14142f46e: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14142f476: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14142f47e: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6711;

    // 0x14142f486: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v6740;

    // 0x14142f4b3: sub rcx, rdi
    rcx = t217;

    // 0x14142f4b6: add rcx, rdx
    rcx = t218;

    // 0x14142f4c3: add r13, rcx
    r13 = t219;

    // 0x14142f4f1: mov r10, r8
    r10 = v6868;

    // 0x14142f4f8: mov rdx, rsi
    rdx = v6862;

    // 0x14142f4fb: mov r9, rsi
    r9 = v6862;

    // 0x14142f508: mov rsi, rdi
    rsi = v6898;

    // 0x14142f56f: mov r11, rbx
    r11 = v6866;

    // 0x14142f572: xor r11, r10
    r11 = t220;

    // 0x14142f575: imul r11, r10
    r11 = t221;

    // 0x14142f579: mov rcx, r11
    rcx = v7103;

    // 0x14142f57c: shr rcx, 0x3c
    rcx = t222;

    // 0x14142f580: mov rax, r11
    rax = v7103;

    // 0x14142f583: shr rax, 0x20
    rax = t223;

    // 0x14142f587: shr rax, cl
    rax = t224;

    // 0x14142f59e: xor rax, r11
    rax = t225;

    // 0x14142f5a1: imul rax, r10
    rax = t226;

    // 0x14142f5af: mov r10, rbx
    r10 = v6866;

    // 0x14142f5b2: mov r9, rbx
    r9 = v6866;

    // 0x14142f5b5: xor r10, rdx
    r10 = t227;

    // 0x14142f5b8: imul r10, rdx
    r10 = t228;

    // 0x14142f5bc: mov rcx, r10
    rcx = v7185;

    // 0x14142f5bf: shr rcx, 0x3c
    rcx = t229;

    // 0x14142f5c3: mov r11, r10
    r11 = v7185;

    // 0x14142f5c6: shr r11, 0x20
    r11 = t230;

    // 0x14142f5ca: shr r11, cl
    r11 = t231;

    // 0x14142f5cd: xor r11, r10
    r11 = t232;

    // 0x14142f5d0: imul r11, rdx
    r11 = t233;

    // 0x14142f5d4: xor r11, rax
    r11 = t234;

    // 0x14142f5e1: mov r15, r9
    r15 = v7176;

    // 0x14142f5e4: xor r15, rbx
    r15 = t235;

    // 0x14142f5e7: imul r15, rbx
    r15 = t236;

    // 0x14142f5eb: mov rcx, r15
    rcx = v7243;

    // 0x14142f5ee: shr rcx, 0x3c
    rcx = t237;

    // 0x14142f5f2: mov rdx, r15
    rdx = v7243;

    // 0x14142f5f5: shr rdx, 0x20
    rdx = t238;

    // 0x14142f5f9: shr rdx, cl
    rdx = t239;

    // 0x14142f606: add r10, r11
    r10 = t240;

    // 0x14142f609: xor rdx, r15
    rdx = t241;

    // 0x14142f60c: imul rdx, rbx
    rdx = t242;

    // 0x14142f610: xor rdx, rax
    rdx = t243;

    // 0x14142f61d: mov rbx, r9
    rbx = v7176;

    // 0x14142f624: xor rbx, r11
    rbx = t244;

    // 0x14142f627: imul rbx, r11
    rbx = t245;

    // 0x14142f62b: mov rcx, rbx
    rcx = v7322;

    // 0x14142f62e: shr rcx, 0x3c
    rcx = t246;

    // 0x14142f632: mov r15, rbx
    r15 = v7322;

    // 0x14142f635: shr r15, 0x20
    r15 = t247;

    // 0x14142f639: shr r15, cl
    r15 = t248;

    // 0x14142f646: xor rcx, rdx
    rcx = t249;

    // 0x14142f649: xor r15, rbx
    r15 = t250;

    // 0x14142f64c: imul r15, r11
    r15 = t251;

    // 0x14142f650: xor r15, rax
    r15 = t252;

    // 0x14142f65d: xor rdx, r15
    rdx = t253;

    // 0x14142f660: imul r13, r14
    r13 = v6918;

    // 0x14142f664: mov r11, qword ptr [rbp - 8]
    r11 = v6937;

    // 0x14142f668: xor r11, qword ptr [r12 + 0xf8]
    r11 = t254;

    // 0x14142f674: imul rdi, r14
    rdi = v7013;

    // 0x14142f678: imul r8, r14
    r8 = v7040;

    // 0x14142f67c: imul rsi, r14
    rsi = v7075;

    // 0x14142f686: or rdx, rcx
    rdx = t255;

    // 0x14142f689: sete bl
    rbx = t256;

    // 0x14142f696: mov r11, r9
    r11 = v7176;

    // 0x14142f699: xor r11, rdx
    r11 = t257;

    // 0x14142f69c: imul r11, rdx
    r11 = t258;

    // 0x14142f6a0: mov rcx, r11
    rcx = v7461;

    // 0x14142f6a3: shr rcx, 0x3c
    rcx = t259;

    // 0x14142f6a7: mov r15, r11
    r15 = v7461;

    // 0x14142f6aa: shr r15, 0x20
    r15 = t260;

    // 0x14142f6ae: shr r15, cl
    r15 = t261;

    // 0x14142f6b1: xor r15, r11
    r15 = t262;

    // 0x14142f6b4: imul r15, rdx
    r15 = t263;

    // 0x14142f6b8: xor r15, rax
    r15 = t264;

    // 0x14142f6cb: sete r9b
    r9 = t265;

    // 0x14142f6cf: and r9d, ebx
    r9 = t266;

    // 0x14142f6d2: imul r9, r10
    r9 = t267;

    // 0x14142f6d6: mov rax, qword ptr [r12]
    rax = v5726;

    // 0x14142f6de: mov r15, qword ptr [r12 + 8]
    r15 = v5758;

    // 0x14142f6e3: mov rax, qword ptr [r12 + 0x30]
    rax = v6409;

    // 0x14142f6ec: mov rax, qword ptr [r12 + 0xe8]
    rax = v6456;

    // 0x14142f6f8: mov rax, qword ptr [r12 + 0x150]
    rax = v6625;

    // 0x14142f704: mov rax, qword ptr [r12 + 0x170]
    rax = v6656;

    // 0x14142f733: mov rsi, rcx
    rsi = v7634;

    // 0x14142f736: mov rdx, rcx
    rdx = v7634;

    // 0x14142f739: xor rsi, rax
    rsi = v7636;

    // 0x14142f740: mov rcx, rsi
    rcx = v7649;

    // 0x14142f747: mov r10, rsi
    r10 = v7649;

    // 0x14142f74e: shr r10, cl
    r10 = v7664;

    // 0x14142f75e: mov r11, rdx
    r11 = v7640;

    // 0x14142f761: xor r11, r8
    r11 = v7685;

    // 0x14142f768: mov rcx, r11
    rcx = v7696;

    // 0x14142f76f: mov rsi, r11
    rsi = v7696;

    // 0x14142f791: mov r8, rdx
    r8 = v7640;

    // 0x14142f794: mov r13, rdx
    r13 = v7640;

    // 0x14142f797: xor r8, rax
    r8 = v7747;

    // 0x14142f79e: mov rcx, r8
    rcx = v7760;

    // 0x14142f7a5: mov r11, r8
    r11 = v7760;

    // 0x14142f7d7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6868;

    // 0x14142f7eb: sub rdi, r9
    rdi = t268;

    // 0x14142f7ee: add rdi, 0xa14e
    rdi = t269;

    // 0x14142f7f5: imul rdi, r12
    rdi = v7857;

    // 0x14142f80e: xor rdx, r8
    rdx = v7878;

    // 0x14142f815: mov rcx, rdx
    rcx = v7898;

    // 0x14142f81c: mov rax, rdx
    rax = v7898;

    // 0x14142f858: mov rdx, r13
    rdx = v7751;

    // 0x14142f85b: xor rdx, rax
    rdx = v7980;

    // 0x14142f862: mov rcx, rdx
    rcx = v7991;

    // 0x14142f869: mov r14, rdx
    r14 = v7991;

    // 0x14142f87d: mov rax, r14
    rax = v8031;

    // 0x14142f880: sub rax, r9
    rax = t270;

    // 0x14142f883: sub rax, rdi
    rax = t271;

    // 0x14142f890: add rdx, rax
    rdx = t272;

    // 0x14142f893: add r9, qword ptr [rbp - 0x18]
    r9 = t273;

    // 0x14142f897: add r9, rdi
    r9 = t274;

    // 0x14142f8a4: add rax, r9
    rax = t275;

    // 0x14142f8af: mov r8, qword ptr [rbp - 0x30]
    r8 = v7621;

    // 0x14142f8b3: mov rsi, r8
    rsi = v8109;

    // 0x14142f8bd: add rax, rdx
    rax = v8084;

    // 0x14142f8d2: sub rsi, r15
    rsi = t276;

    // 0x14142f8d5: imul rsi, r12
    rsi = v8149;

    // 0x14142f8d9: sub rax, r15
    rax = t276;

    // 0x14142f8dc: sub rax, rsi
    rax = t277;

    // 0x14142f8e3: add rax, rsi
    rax = v8157;

    // 0x14142f8e6: add rax, r15
    rax = t278;

    // 0x14142f8f3: mov r13, qword ptr [rbp - 8]
    r13 = v7393;

    // 0x14142f8f7: imul rcx, r13
    rcx = t279;

    // 0x14142f8fb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7554;

    // 0x14142f8ff: sub r13, rdx
    r13 = t280;

    // 0x14142f902: imul r13, r12
    r13 = v8207;

    // 0x14142f906: sub rcx, rdx
    rcx = t281;

    // 0x14142f909: add rdx, r13
    rdx = t282;

    // 0x14142f90c: sub rcx, r13
    rcx = t283;

    // 0x14142f913: add rcx, rdx
    rcx = v8227;

    // 0x14142f922: mov r15, r8
    r15 = v8109;

    // 0x14142f941: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7142;

    // 0x14142f945: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7419;

    // 0x14142f969: or r8, r9
    r8 = v8349;

    // 0x14142f96c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6868;

    // 0x14142f9b7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6417;

    // 0x14142f9bb: mov r9, qword ptr [rbp - 0x28]
    r9 = v8124;

    // 0x14142f9ca: seta al
    rax = t284;

    // 0x14142f9e9: or rcx, rax
    rcx = v8559;

    // 0x14142f9fa: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7567;

    // 0x14142f9fe: sub rcx, rdx
    rcx = t285;

    // 0x14142fa01: imul rcx, r12
    rcx = v8581;

    // 0x14142fa05: sub rax, rdx
    rax = t285;

    // 0x14142fa08: add rdx, rcx
    rdx = t286;

    // 0x14142fa0b: sub rax, rcx
    rax = t287;

    // 0x14142fa12: add rax, rdx
    rax = v8601;

    // 0x14142fa1c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7176;

    // 0x14142fa20: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7608;

    // 0x14142fa24: sub rdx, rcx
    rdx = t288;

    // 0x14142fa27: mov rax, r11
    rax = v7973;

    // 0x14142fa2a: or rax, r12
    rax = v7840;

    // 0x14142fa2d: imul rax, rdx
    rax = v8644;

    // 0x14142fa31: add rax, rcx
    rax = t289;

    // 0x14142fa45: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7580;

    // 0x14142fa49: imul rax, rcx
    rax = t290;

    // 0x14142fa51: add rax, rcx
    rax = v8686;

    // 0x14142fa65: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7640;

    // 0x14142fa6d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7593;

    // 0x14142fa71: sub rcx, rdx
    rcx = t291;

    // 0x14142fa74: imul rcx, r12
    rcx = v8725;

    // 0x14142fa78: sub rax, rdx
    rax = t291;

    // 0x14142fa7b: add rdx, rcx
    rdx = t292;

    // 0x14142fa7e: sub rax, rcx
    rax = t293;

    // 0x14142fa85: add rax, rdx
    rax = v8745;

    // 0x14142fa99: add rax, qword ptr [rbp - 0x18]
    rax = t294;

    // 0x14142fa9d: add rax, r14
    rax = t295;

    // 0x14142fab1: imul rax, r12
    rax = v8813;

    // 0x14142fabf: imul r12, rcx
    r12 = v8819;

    // 0x14142fadb: add rax, rcx
    rax = v8839;

    // 0x14142fade: add rax, r9
    rax = t296;

    // 0x14142faeb: add rcx, rax
    rcx = t297;

    // 0x14142faee: mov r12, rdi
    r12 = v8490;

    // 0x14142faf8: pop rbp
    rbp = v6833;

    // 0x14048faa6: mov rsp, r12
    rsp = v8873;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8189;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8247;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6430;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6443;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8621;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6469;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8665;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6533;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6574;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8696;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8765;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8907;

    // 0x14014ff7b: mov rax, rcx
    rax = v8901;

    // 0x14014ff88: mov r10, rsi
    r10 = v9035;

    // 0x14014ff8b: imul r10, r8
    r10 = t298;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9043;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t299;

    // 0x14014ff96: mov rcx, r10
    rcx = v9043;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t300;

    // 0x14014ff9d: shr rbx, cl
    rbx = t301;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8957;

    // 0x14014ffa3: xor rbx, r10
    rbx = t302;

    // 0x14014ffa6: imul rbx, r8
    rbx = t303;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t304;

    // 0x14014ffad: shl rax, 0x30
    rax = t305;

    // 0x14014ffb1: or rax, r9
    rax = t306;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t307;

    // 0x14014ffc9: neg rcx
    rcx = t308;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t309;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t310;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t311;

    // 0x14014fff8: imul rdx, rbx
    rdx = t312;

    // 0x140150003: sub r9, rdx
    r9 = t313;

    // 0x140150006: mov rdx, rax
    rdx = v9099;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t314;
    *(uint8_t*)0x7fff001fee4e = t315;
    *(uint8_t*)0x7fff001fee4d = t316;
    *(uint8_t*)0x7fff001fee4c = t317;
    *(uint8_t*)0x7fff001fee4b = t318;
    *(uint8_t*)0x7fff001fee4a = t319;
    *(uint8_t*)0x7fff001fee49 = t320;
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
    *(uint8_t*)0x7fff001fee77 = t321;
    *(uint8_t*)0x7fff001fee76 = t322;
    *(uint8_t*)0x7fff001fee75 = t323;
    *(uint8_t*)0x7fff001fee74 = t324;
    *(uint8_t*)0x7fff001fee73 = t325;
    *(uint8_t*)0x7fff001fee72 = t326;
    *(uint8_t*)0x7fff001fee71 = t327;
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
    *(uint8_t*)0x7fff001fee97 = t328;
    *(uint8_t*)0x7fff001fee96 = t329;
    *(uint8_t*)0x7fff001fee95 = t330;
    *(uint8_t*)0x7fff001fee94 = t331;
    *(uint8_t*)0x7fff001fee93 = t332;
    *(uint8_t*)0x7fff001fee92 = t333;
    *(uint8_t*)0x7fff001fee91 = t334;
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
    *(uint8_t*)0x7fff001feecf = t335;
    *(uint8_t*)0x7fff001feece = t336;
    *(uint8_t*)0x7fff001feecd = t337;
    *(uint8_t*)0x7fff001feecc = t338;
    *(uint8_t*)0x7fff001feecb = t339;
    *(uint8_t*)0x7fff001feeca = t340;
    *(uint8_t*)0x7fff001feec9 = t341;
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
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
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
    *(uint8_t*)0x7fff001fef2f = t349;
    *(uint8_t*)0x7fff001fef2e = t350;
    *(uint8_t*)0x7fff001fef2d = t351;
    *(uint8_t*)0x7fff001fef2c = t352;
    *(uint8_t*)0x7fff001fef2b = t353;
    *(uint8_t*)0x7fff001fef2a = t354;
    *(uint8_t*)0x7fff001fef29 = t355;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t356;
    *(uint8_t*)0x7fff001fef3e = t357;
    *(uint8_t*)0x7fff001fef3d = t358;
    *(uint8_t*)0x7fff001fef3c = t359;
    *(uint8_t*)0x7fff001fef3b = t360;
    *(uint8_t*)0x7fff001fef3a = t361;
    *(uint8_t*)0x7fff001fef39 = t362;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t363;
    *(uint8_t*)0x7fff001fef46 = t364;
    *(uint8_t*)0x7fff001fef45 = t365;
    *(uint8_t*)0x7fff001fef44 = t366;
    *(uint8_t*)0x7fff001fef43 = t367;
    *(uint8_t*)0x7fff001fef42 = t368;
    *(uint8_t*)0x7fff001fef41 = t369;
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
    *(uint8_t*)0x7fff001fef67 = t370;
    *(uint8_t*)0x7fff001fef66 = t371;
    *(uint8_t*)0x7fff001fef65 = t372;
    *(uint8_t*)0x7fff001fef64 = t373;
    *(uint8_t*)0x7fff001fef63 = t374;
    *(uint8_t*)0x7fff001fef62 = t375;
    *(uint8_t*)0x7fff001fef61 = t376;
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
    *(uint8_t*)0x7fff001fef97 = t377;
    *(uint8_t*)0x7fff001fef96 = t378;
    *(uint8_t*)0x7fff001fef95 = t379;
    *(uint8_t*)0x7fff001fef94 = t380;
    *(uint8_t*)0x7fff001fef93 = t381;
    *(uint8_t*)0x7fff001fef92 = t382;
    *(uint8_t*)0x7fff001fef91 = t383;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t384;
    *(uint8_t*)0x7fff001fef9e = t385;
    *(uint8_t*)0x7fff001fef9d = t386;
    *(uint8_t*)0x7fff001fef9c = t387;
    *(uint8_t*)0x7fff001fef9b = t388;
    *(uint8_t*)0x7fff001fef9a = t389;
    *(uint8_t*)0x7fff001fef99 = t390;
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
    *(uint8_t*)0x7fff001fefb7 = t391;
    *(uint8_t*)0x7fff001fefb6 = t392;
    *(uint8_t*)0x7fff001fefb5 = t393;
    *(uint8_t*)0x7fff001fefb4 = t394;
    *(uint8_t*)0x7fff001fefb3 = t395;
    *(uint8_t*)0x7fff001fefb2 = t396;
    *(uint8_t*)0x7fff001fefb1 = t397;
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

    // 0x1403c27d3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427fc1c9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427fc1da: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419193fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t370;
    *(uint8_t*)0x7fff001fee36 = t371;
    *(uint8_t*)0x7fff001fee35 = t372;
    *(uint8_t*)0x7fff001fee34 = t373;
    *(uint8_t*)0x7fff001fee33 = t374;
    *(uint8_t*)0x7fff001fee32 = t375;
    *(uint8_t*)0x7fff001fee31 = t376;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14191940d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x14191943d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x66c3486274155537;

    // 0x141919443: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x141919453: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x66c3486274155538;

    // 0x141919464: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2869;

    // 0x14191949b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf1480e26209229f8;

    // 0x1419194a1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2966;

    // 0x1419194af: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1b138cd4713f7cbc;

    // 0x141919531: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t398;
    *(uint8_t*)0x7fff001fedae = t399;
    *(uint8_t*)0x7fff001fedad = t400;
    *(uint8_t*)0x7fff001fedac = t401;
    *(uint8_t*)0x7fff001fedab = t402;
    *(uint8_t*)0x7fff001fedaa = t403;
    *(uint8_t*)0x7fff001feda9 = t404;
    *(uint64_t*)0x7fff001feda8 = v3046;

    // 0x14191955a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t405;
    *(uint8_t*)0x7fff001fee2e = t406;
    *(uint8_t*)0x7fff001fee2d = t407;
    *(uint8_t*)0x7fff001fee2c = t408;
    *(uint8_t*)0x7fff001fee2b = t409;
    *(uint8_t*)0x7fff001fee2a = t410;
    *(uint8_t*)0x7fff001fee29 = t411;
    *(uint64_t*)0x7fff001fee28 = v3038;

    // 0x1419195af: cmp r10, rcx
    *(bytes<0>*)<sym> = t412;

    // 0x1419195c1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t413;
    *(uint8_t*)0x7fff001fee1e = t414;
    *(uint8_t*)0x7fff001fee1d = t415;
    *(uint8_t*)0x7fff001fee1c = t416;
    *(uint8_t*)0x7fff001fee1b = t417;
    *(uint8_t*)0x7fff001fee1a = t418;
    *(uint8_t*)0x7fff001fee19 = t419;
    *(uint64_t*)0x7fff001fee18 = v3297;

    // 0x1419195fb: and r14d, edx
    *(bytes<0>*)<sym> = t420;

    // 0x1419195fe: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t421;
    *(uint8_t*)0x7fff001fed96 = t422;
    *(uint8_t*)0x7fff001fed95 = t423;
    *(uint8_t*)0x7fff001fed94 = t424;
    *(uint8_t*)0x7fff001fed93 = t425;
    *(uint8_t*)0x7fff001fed92 = t426;
    *(uint8_t*)0x7fff001fed91 = t427;
    *(uint64_t*)0x7fff001fed90 = v3359;

    // 0x141919648: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t428;
    *(uint8_t*)0x7fff001fedb6 = t429;
    *(uint8_t*)0x7fff001fedb5 = t430;
    *(uint8_t*)0x7fff001fedb4 = t431;
    *(uint8_t*)0x7fff001fedb3 = t432;
    *(uint8_t*)0x7fff001fedb2 = t433;
    *(uint8_t*)0x7fff001fedb1 = t434;
    *(uint64_t*)0x7fff001fedb0 = v3320;

    // 0x1419196cc: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3609;

    // 0x1419196e1: and r13d, esi
    *(bytes<0>*)<sym> = t435;

    // 0x1419196e4: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t436;
    *(uint8_t*)0x7fff001fed8e = t437;
    *(uint8_t*)0x7fff001fed8d = t438;
    *(uint8_t*)0x7fff001fed8c = t439;
    *(uint8_t*)0x7fff001fed8b = t440;
    *(uint8_t*)0x7fff001fed8a = t441;
    *(uint8_t*)0x7fff001fed89 = t442;
    *(uint64_t*)0x7fff001fed88 = v3643;

    // 0x141919768: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3667;

    // 0x141919791: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3752;

    // 0x1419197ef: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141919801: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3975;

    // 0x14191987b: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3993;

    // 0x1419198ae: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4086;

    // 0x141919915: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4300;

    // 0x141919920: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4320;

    // 0x141919928: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4333;

    // 0x14191995d: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t443;
    *(uint8_t*)0x7fff001fed26 = t444;
    *(uint8_t*)0x7fff001fed25 = t445;
    *(uint8_t*)0x7fff001fed24 = t446;
    *(uint8_t*)0x7fff001fed23 = t447;
    *(uint8_t*)0x7fff001fed22 = t448;
    *(uint8_t*)0x7fff001fed21 = t449;
    *(uint64_t*)0x7fff001fed20 = v4387;

    // 0x141919976: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t450;
    *(uint8_t*)0x7fff001fedd6 = t451;
    *(uint8_t*)0x7fff001fedd5 = t452;
    *(uint8_t*)0x7fff001fedd4 = t453;
    *(uint8_t*)0x7fff001fedd3 = t454;
    *(uint8_t*)0x7fff001fedd2 = t455;
    *(uint8_t*)0x7fff001fedd1 = t456;
    *(uint64_t*)0x7fff001fedd0 = v4421;

    // 0x141919995: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v4046;

    // 0x1419199a4: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t457;
    *(uint8_t*)0x7fff001fed36 = t458;
    *(uint8_t*)0x7fff001fed35 = t459;
    *(uint8_t*)0x7fff001fed34 = t460;
    *(uint8_t*)0x7fff001fed33 = t461;
    *(uint8_t*)0x7fff001fed32 = t462;
    *(uint8_t*)0x7fff001fed31 = t463;
    *(uint64_t*)0x7fff001fed30 = v4463;

    // 0x1419199c7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t464;
    *(uint8_t*)0x7fff001fed2e = t465;
    *(uint8_t*)0x7fff001fed2d = t466;
    *(uint8_t*)0x7fff001fed2c = t467;
    *(uint8_t*)0x7fff001fed2b = t468;
    *(uint8_t*)0x7fff001fed2a = t469;
    *(uint8_t*)0x7fff001fed29 = t470;
    *(uint64_t*)0x7fff001fed28 = v4486;

    // 0x1419199e6: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t471;
    *(uint8_t*)0x7fff001fed1e = t472;
    *(uint8_t*)0x7fff001fed1d = t473;
    *(uint8_t*)0x7fff001fed1c = t474;
    *(uint8_t*)0x7fff001fed1b = t475;
    *(uint8_t*)0x7fff001fed1a = t476;
    *(uint8_t*)0x7fff001fed19 = t477;
    *(uint64_t*)0x7fff001fed18 = v4513;

    // 0x1419199f0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x13;
    *(uint8_t*)0x7fff001fed86 = 0x6d;
    *(uint8_t*)0x7fff001fed85 = 0x1c;
    *(uint8_t*)0x7fff001fed84 = 0x72;
    *(uint8_t*)0x7fff001fed83 = 0x52;
    *(uint8_t*)0x7fff001fed82 = 0xd7;
    *(uint8_t*)0x7fff001fed81 = 0xa8;
    *(uint64_t*)0x7fff001fed80 = v4532;

    // 0x1419199fb: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t478;
    *(uint8_t*)0x7fff001fed76 = t479;
    *(uint8_t*)0x7fff001fed75 = t480;
    *(uint8_t*)0x7fff001fed74 = t481;
    *(uint8_t*)0x7fff001fed73 = t482;
    *(uint8_t*)0x7fff001fed72 = t483;
    *(uint8_t*)0x7fff001fed71 = t484;
    *(uint64_t*)0x7fff001fed70 = v4545;

    // 0x141919a0d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t485;
    *(uint8_t*)0x7fff001fed3e = t486;
    *(uint8_t*)0x7fff001fed3d = t487;
    *(uint8_t*)0x7fff001fed3c = t488;
    *(uint8_t*)0x7fff001fed3b = t489;
    *(uint8_t*)0x7fff001fed3a = t490;
    *(uint8_t*)0x7fff001fed39 = t491;
    *(uint64_t*)0x7fff001fed38 = v4560;

    // 0x141919a1b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4573;

    // 0x141919a37: mov ecx, esi
    *(bytes<0>*)<sym> = t492;

    // 0x141919a39: and ecx, eax
    *(bytes<0>*)<sym> = t493;

    // 0x141919a3b: lea r10d, [rsi + 4]
    *(bytes<0>*)<sym> = t494;

    // 0x141919a3f: and r10d, eax
    *(bytes<0>*)<sym> = t495;

    // 0x141919a49: mov r12d, r15d
    *(bytes<0>*)<sym> = t496;

    // 0x141919a4c: and r12d, eax
    *(bytes<0>*)<sym> = t497;

    // 0x141919a4f: cmp r10d, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x141919a52: adc r15d, 0
    *(bytes<0>*)<sym> = t499;

    // 0x141919a59: and ecx, eax
    *(bytes<0>*)<sym> = t500;

    // 0x141919a66: cmp ecx, r12d
    *(bytes<0>*)<sym> = t501;

    // 0x141919a7a: movzx eax, sil
    *(bytes<0>*)<sym> = t502;
    *(bytes<0>*)<sym> = t503;

    // 0x141919abe: cmp r11, r10
    *(bytes<0>*)<sym> = 0x1b138cd4713f7cbb;

    // 0x141919b2b: mov dword ptr [rsi + rax], ecx
    *(uint8_t*)0x7fff001fed13 = 0x92;
    *(uint8_t*)0x7fff001fed12 = 0xc1;
    *(uint8_t*)0x7fff001fed11 = 0x49;
    *(uint8_t*)0x7fff001fed10 = 0x30;
    *(uint32_t*)0x7fff001fed10 = 0x92c14930;

    // 0x141919b3e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4928;

    // 0x141919b4f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4948;

    // 0x141919b7c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t504;
    *(uint8_t*)0x7fff001fedfe = t505;
    *(uint8_t*)0x7fff001fedfd = t506;
    *(uint8_t*)0x7fff001fedfc = t507;
    *(uint8_t*)0x7fff001fedfb = t508;
    *(uint8_t*)0x7fff001fedfa = t509;
    *(uint8_t*)0x7fff001fedf9 = t510;
    *(uint64_t*)0x7fff001fedf8 = v4996;

    // 0x141919b9b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t511;
    *(uint8_t*)0x7fff001fee06 = t512;
    *(uint8_t*)0x7fff001fee05 = t513;
    *(uint8_t*)0x7fff001fee04 = t514;
    *(uint8_t*)0x7fff001fee03 = t515;
    *(uint8_t*)0x7fff001fee02 = t516;
    *(uint8_t*)0x7fff001fee01 = t517;
    *(uint64_t*)0x7fff001fee00 = v5032;

    // 0x141919bcd: mov qword ptr [rcx + rbx], r15
    *(uint8_t*)0x600000000407 = 0x0;
    *(uint8_t*)0x600000000406 = 0x0;
    *(uint8_t*)0x600000000405 = 0x0;
    *(uint8_t*)0x600000000404 = 0x0;
    *(uint8_t*)0x600000000403 = 0x0;
    *(uint8_t*)0x600000000402 = 0x0;
    *(uint8_t*)0x600000000401 = 0x0;
    *(uint64_t*)0x600000000400 = v5095;

    // 0x141919bf3: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5147;

    // 0x141919c13: movzx eax, cl
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x141919c16: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t520;
    *(uint8_t*)0x7fff001fedbe = t521;
    *(uint8_t*)0x7fff001fedbd = t522;
    *(uint8_t*)0x7fff001fedbc = t523;
    *(uint8_t*)0x7fff001fedbb = t524;
    *(uint8_t*)0x7fff001fedba = t525;
    *(uint8_t*)0x7fff001fedb9 = t526;
    *(uint64_t*)0x7fff001fedb8 = v5193;

    // 0x141919c28: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t527;
    *(uint8_t*)0x7fff001fedae = t528;
    *(uint8_t*)0x7fff001fedad = t529;
    *(uint8_t*)0x7fff001fedac = t530;
    *(uint8_t*)0x7fff001fedab = t531;
    *(uint8_t*)0x7fff001fedaa = t532;
    *(uint8_t*)0x7fff001feda9 = t533;
    *(uint64_t*)0x7fff001feda8 = v5219;

    // 0x141919ca9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5362;

    // 0x141919cc1: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5383;

    // 0x141919cd3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5404;

    // 0x141919d54: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t534;
    *(uint8_t*)0x7fff001fedde = t535;
    *(uint8_t*)0x7fff001feddd = t536;
    *(uint8_t*)0x7fff001feddc = t537;
    *(uint8_t*)0x7fff001feddb = t538;
    *(uint8_t*)0x7fff001fedda = t539;
    *(uint8_t*)0x7fff001fedd9 = t540;
    *(uint64_t*)0x7fff001fedd8 = v5537;

    // 0x141919dfe: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t541;
    *(uint8_t*)0x7fff001fedc6 = t542;
    *(uint8_t*)0x7fff001fedc5 = t543;
    *(uint8_t*)0x7fff001fedc4 = t544;
    *(uint8_t*)0x7fff001fedc3 = t545;
    *(uint8_t*)0x7fff001fedc2 = t546;
    *(uint8_t*)0x7fff001fedc1 = t547;
    *(uint64_t*)0x7fff001fedc0 = v5726;

    // 0x141919e09: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t541;
    *(uint8_t*)0x7fff001fee46 = t542;
    *(uint8_t*)0x7fff001fee45 = t543;
    *(uint8_t*)0x7fff001fee44 = t544;
    *(uint8_t*)0x7fff001fee43 = t545;
    *(uint8_t*)0x7fff001fee42 = t546;
    *(uint8_t*)0x7fff001fee41 = t547;
    *(uint64_t*)0x7fff001fee40 = v5726;

    // 0x141919e10: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t548;
    *(uint8_t*)0x7fff001fee4e = t549;
    *(uint8_t*)0x7fff001fee4d = t550;
    *(uint8_t*)0x7fff001fee4c = t551;
    *(uint8_t*)0x7fff001fee4b = t552;
    *(uint8_t*)0x7fff001fee4a = t553;
    *(uint8_t*)0x7fff001fee49 = t554;
    *(uint64_t*)0x7fff001fee48 = v5758;

    // 0x141919e57: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t555;
    *(uint8_t*)0x7fff001fed66 = t556;
    *(uint8_t*)0x7fff001fed65 = t557;
    *(uint8_t*)0x7fff001fed64 = t558;
    *(uint8_t*)0x7fff001fed63 = t559;
    *(uint8_t*)0x7fff001fed62 = t560;
    *(uint8_t*)0x7fff001fed61 = t561;
    *(uint64_t*)0x7fff001fed60 = v5831;

    // 0x141919e6c: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v5866;

    // 0x141919eab: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t562;
    *(uint8_t*)0x7fff001fedd6 = t563;
    *(uint8_t*)0x7fff001fedd5 = t564;
    *(uint8_t*)0x7fff001fedd4 = t565;
    *(uint8_t*)0x7fff001fedd3 = t566;
    *(uint8_t*)0x7fff001fedd2 = t567;
    *(uint8_t*)0x7fff001fedd1 = t568;
    *(uint64_t*)0x7fff001fedd0 = v5915;

    // 0x141919ec3: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t569;
    *(uint8_t*)0x7fff001fedee = t570;
    *(uint8_t*)0x7fff001feded = t571;
    *(uint8_t*)0x7fff001fedec = t572;
    *(uint8_t*)0x7fff001fedeb = t573;
    *(uint8_t*)0x7fff001fedea = t574;
    *(uint8_t*)0x7fff001fede9 = t575;
    *(uint64_t*)0x7fff001fede8 = v5948;

    // 0x141919ed1: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t576;
    *(uint8_t*)0x7fff001fee1e = t577;
    *(uint8_t*)0x7fff001fee1d = t578;
    *(uint8_t*)0x7fff001fee1c = t579;
    *(uint8_t*)0x7fff001fee1b = t580;
    *(uint8_t*)0x7fff001fee1a = t581;
    *(uint8_t*)0x7fff001fee19 = t582;
    *(uint64_t*)0x7fff001fee18 = v5979;

    // 0x141919f4a: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6103;

    // 0x141919f75: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6149;

    // 0x141919fa9: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t583;
    *(uint8_t*)0x7fff001fee26 = t584;
    *(uint8_t*)0x7fff001fee25 = t585;
    *(uint8_t*)0x7fff001fee24 = t586;
    *(uint8_t*)0x7fff001fee23 = t587;
    *(uint8_t*)0x7fff001fee22 = t588;
    *(uint8_t*)0x7fff001fee21 = t589;
    *(uint64_t*)0x7fff001fee20 = v6196;

    // 0x141919ff6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6293;

    // 0x14191a073: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t590;
    *(uint8_t*)0x7fff001fee76 = t591;
    *(uint8_t*)0x7fff001fee75 = t592;
    *(uint8_t*)0x7fff001fee74 = t593;
    *(uint8_t*)0x7fff001fee73 = t594;
    *(uint8_t*)0x7fff001fee72 = t595;
    *(uint8_t*)0x7fff001fee71 = t596;
    *(uint64_t*)0x7fff001fee70 = v6409;

    // 0x14191a07c: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t597;
    *(uint8_t*)0x7fff001fee8e = t598;
    *(uint8_t*)0x7fff001fee8d = t599;
    *(uint8_t*)0x7fff001fee8c = t600;
    *(uint8_t*)0x7fff001fee8b = t601;
    *(uint8_t*)0x7fff001fee8a = t602;
    *(uint8_t*)0x7fff001fee89 = t603;
    *(uint64_t*)0x7fff001fee88 = v6430;

    // 0x14191a088: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t604;
    *(uint8_t*)0x7fff001feece = t605;
    *(uint8_t*)0x7fff001feecd = t606;
    *(uint8_t*)0x7fff001feecc = t607;
    *(uint8_t*)0x7fff001feecb = t608;
    *(uint8_t*)0x7fff001feeca = t609;
    *(uint8_t*)0x7fff001feec9 = t610;
    *(uint64_t*)0x7fff001feec8 = v6443;

    // 0x14191a097: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t611;
    *(uint8_t*)0x7fff001fef2e = t612;
    *(uint8_t*)0x7fff001fef2d = t613;
    *(uint8_t*)0x7fff001fef2c = t614;
    *(uint8_t*)0x7fff001fef2b = t615;
    *(uint8_t*)0x7fff001fef2a = t616;
    *(uint8_t*)0x7fff001fef29 = t617;
    *(uint64_t*)0x7fff001fef28 = v6456;

    // 0x14191a0a3: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6469;

    // 0x14191a0e5: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t618;
    *(uint8_t*)0x7fff001fef66 = t619;
    *(uint8_t*)0x7fff001fef65 = t620;
    *(uint8_t*)0x7fff001fef64 = t621;
    *(uint8_t*)0x7fff001fef63 = t622;
    *(uint8_t*)0x7fff001fef62 = t623;
    *(uint8_t*)0x7fff001fef61 = t624;
    *(uint64_t*)0x7fff001fef60 = v6533;

    // 0x14191a105: mov qword ptr [r12 + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6574;

    // 0x14191a14b: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t625;
    *(uint8_t*)0x7fff001fef96 = t626;
    *(uint8_t*)0x7fff001fef95 = t627;
    *(uint8_t*)0x7fff001fef94 = t628;
    *(uint8_t*)0x7fff001fef93 = t629;
    *(uint8_t*)0x7fff001fef92 = t630;
    *(uint8_t*)0x7fff001fef91 = t631;
    *(uint64_t*)0x7fff001fef90 = v6625;

    // 0x14191a16d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t632;
    *(uint8_t*)0x7fff001fefb6 = t633;
    *(uint8_t*)0x7fff001fefb5 = t634;
    *(uint8_t*)0x7fff001fefb4 = t635;
    *(uint8_t*)0x7fff001fefb3 = t636;
    *(uint8_t*)0x7fff001fefb2 = t637;
    *(uint8_t*)0x7fff001fefb1 = t638;
    *(uint64_t*)0x7fff001fefb0 = v6656;

    // 0x14191a196: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t639;
    *(uint8_t*)0x7fff001fefde = t640;
    *(uint8_t*)0x7fff001fefdd = t641;
    *(uint8_t*)0x7fff001fefdc = t642;
    *(uint8_t*)0x7fff001fefdb = t643;
    *(uint8_t*)0x7fff001fefda = t644;
    *(uint8_t*)0x7fff001fefd9 = t645;
    *(uint64_t*)0x7fff001fefd8 = v6711;

    // 0x14191a1af: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6740;

    // 0x14142f45b: push rbp
    *(uint8_t*)0x7fff001fee37 = t646;
    *(uint8_t*)0x7fff001fee36 = t647;
    *(uint8_t*)0x7fff001fee35 = t648;
    *(uint8_t*)0x7fff001fee34 = t649;
    *(uint8_t*)0x7fff001fee33 = t650;
    *(uint8_t*)0x7fff001fee32 = t651;
    *(uint8_t*)0x7fff001fee31 = t652;
    *(uint64_t*)0x7fff001fee30 = v6833;

    // 0x14142f49b: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x7c236b7cdba524e;

    // 0x14142f4e0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6937;

    // 0x14142f4f4: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0xff;
    *(uint8_t*)0x7fff001fee26 = 0x4a;
    *(uint8_t*)0x7fff001fee25 = 0xc3;
    *(uint8_t*)0x7fff001fee24 = 0x97;
    *(uint8_t*)0x7fff001fee23 = 0x90;
    *(uint8_t*)0x7fff001fee22 = 0x3;
    *(uint8_t*)0x7fff001fee21 = 0x44;
    *(uint64_t*)0x7fff001fee20 = v6868;

    // 0x14142f4fe: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v6862;

    // 0x14142f59a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x14;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v7142;

    // 0x14142f620: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t653;
    *(uint8_t*)0x7fff001fedb6 = t654;
    *(uint8_t*)0x7fff001fedb5 = t655;
    *(uint8_t*)0x7fff001fedb4 = t656;
    *(uint8_t*)0x7fff001fedb3 = t657;
    *(uint8_t*)0x7fff001fedb2 = t658;
    *(uint8_t*)0x7fff001fedb1 = t659;
    *(uint64_t*)0x7fff001fedb0 = v7176;

    // 0x14142f670: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t660;
    *(uint8_t*)0x7fff001fee2e = t661;
    *(uint8_t*)0x7fff001fee2d = t662;
    *(uint8_t*)0x7fff001fee2c = t663;
    *(uint8_t*)0x7fff001fee2b = t664;
    *(uint8_t*)0x7fff001fee2a = t665;
    *(uint8_t*)0x7fff001fee29 = t666;
    *(uint64_t*)0x7fff001fee28 = v7393;

    // 0x14142f680: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x1;
    *(uint64_t*)0x7fff001fede0 = v7419;

    // 0x14142f6c8: cmp r15, rax
    *(bytes<0>*)<sym> = t667;

    // 0x14142f6cf: and r9d, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x14142f6da: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t669;
    *(uint8_t*)0x7fff001fee1e = t670;
    *(uint8_t*)0x7fff001fee1d = t671;
    *(uint8_t*)0x7fff001fee1c = t672;
    *(uint8_t*)0x7fff001fee1b = t673;
    *(uint8_t*)0x7fff001fee1a = t674;
    *(uint8_t*)0x7fff001fee19 = t675;
    *(uint64_t*)0x7fff001fee18 = v7539;

    // 0x14142f6e8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t676;
    *(uint8_t*)0x7fff001fedf6 = t677;
    *(uint8_t*)0x7fff001fedf5 = t678;
    *(uint8_t*)0x7fff001fedf4 = t679;
    *(uint8_t*)0x7fff001fedf3 = t680;
    *(uint8_t*)0x7fff001fedf2 = t681;
    *(uint8_t*)0x7fff001fedf1 = t682;
    *(uint64_t*)0x7fff001fedf0 = v7554;

    // 0x14142f6f4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t683;
    *(uint8_t*)0x7fff001fedde = t684;
    *(uint8_t*)0x7fff001feddd = t685;
    *(uint8_t*)0x7fff001feddc = t686;
    *(uint8_t*)0x7fff001feddb = t687;
    *(uint8_t*)0x7fff001fedda = t688;
    *(uint8_t*)0x7fff001fedd9 = t689;
    *(uint64_t*)0x7fff001fedd8 = v7567;

    // 0x14142f700: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t690;
    *(uint8_t*)0x7fff001fedce = t691;
    *(uint8_t*)0x7fff001fedcd = t692;
    *(uint8_t*)0x7fff001fedcc = t693;
    *(uint8_t*)0x7fff001fedcb = t694;
    *(uint8_t*)0x7fff001fedca = t695;
    *(uint8_t*)0x7fff001fedc9 = t696;
    *(uint64_t*)0x7fff001fedc8 = v7580;

    // 0x14142f70c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t697;
    *(uint8_t*)0x7fff001fedc6 = t698;
    *(uint8_t*)0x7fff001fedc5 = t699;
    *(uint8_t*)0x7fff001fedc4 = t700;
    *(uint8_t*)0x7fff001fedc3 = t701;
    *(uint8_t*)0x7fff001fedc2 = t702;
    *(uint8_t*)0x7fff001fedc1 = t703;
    *(uint64_t*)0x7fff001fedc0 = v7593;

    // 0x14142f719: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7608;

    // 0x14142f721: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7621;

    // 0x14142f7d3: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v6417;

    // 0x14142f80a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7640;

    // 0x14142f840: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb35f9e11f110ae10;

    // 0x14142f8c0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t704;
    *(uint8_t*)0x7fff001fee0e = t705;
    *(uint8_t*)0x7fff001fee0d = t706;
    *(uint8_t*)0x7fff001fee0c = t707;
    *(uint8_t*)0x7fff001fee0b = t708;
    *(uint8_t*)0x7fff001fee0a = t709;
    *(uint8_t*)0x7fff001fee09 = t710;
    *(uint64_t*)0x7fff001fee08 = v8124;

    // 0x14142f933: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142f93c: cmp edx, edi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14142f94d: mov qword ptr [rsi + rdi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8318;

    // 0x14142f986: cmp edi, 0xb15c32
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142f99f: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142f9b5: cmp edx, edi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14142f9bf: mov qword ptr [rdi], r9
    *(uint8_t*)0x7fff001fee47 = t711;
    *(uint8_t*)0x7fff001fee46 = t712;
    *(uint8_t*)0x7fff001fee45 = t713;
    *(uint8_t*)0x7fff001fee44 = t714;
    *(uint8_t*)0x7fff001fee43 = t715;
    *(uint8_t*)0x7fff001fee42 = t716;
    *(uint8_t*)0x7fff001fee41 = t717;
    *(uint64_t*)0x7fff001fee40 = v8492;

    // 0x14142f9c2: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t718;
    *(uint8_t*)0x7fff001fee4e = t719;
    *(uint8_t*)0x7fff001fee4d = t720;
    *(uint8_t*)0x7fff001fee4c = t721;
    *(uint8_t*)0x7fff001fee4b = t722;
    *(uint8_t*)0x7fff001fee4a = t723;
    *(uint8_t*)0x7fff001fee49 = t724;
    *(uint64_t*)0x7fff001fee48 = v8189;

    // 0x14142f9c6: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t725;
    *(uint8_t*)0x7fff001fee76 = t726;
    *(uint8_t*)0x7fff001fee75 = t727;
    *(uint8_t*)0x7fff001fee74 = t728;
    *(uint8_t*)0x7fff001fee73 = t729;
    *(uint8_t*)0x7fff001fee72 = t730;
    *(uint8_t*)0x7fff001fee71 = t731;
    *(uint64_t*)0x7fff001fee70 = v8247;

    // 0x14142fa15: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t732;
    *(uint8_t*)0x7fff001fef2e = t733;
    *(uint8_t*)0x7fff001fef2d = t734;
    *(uint8_t*)0x7fff001fef2c = t735;
    *(uint8_t*)0x7fff001fef2b = t736;
    *(uint8_t*)0x7fff001fef2a = t737;
    *(uint8_t*)0x7fff001fef29 = t738;
    *(uint64_t*)0x7fff001fef28 = v8621;

    // 0x14142fa34: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t739;
    *(uint8_t*)0x7fff001fef46 = t740;
    *(uint8_t*)0x7fff001fef45 = t741;
    *(uint8_t*)0x7fff001fef44 = t742;
    *(uint8_t*)0x7fff001fef43 = t743;
    *(uint8_t*)0x7fff001fef42 = t744;
    *(uint8_t*)0x7fff001fef41 = t745;
    *(uint64_t*)0x7fff001fef40 = v8665;

    // 0x14142fa54: mov qword ptr [rdi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t746;
    *(uint8_t*)0x7fff001fef96 = t747;
    *(uint8_t*)0x7fff001fef95 = t748;
    *(uint8_t*)0x7fff001fef94 = t749;
    *(uint8_t*)0x7fff001fef93 = t750;
    *(uint8_t*)0x7fff001fef92 = t751;
    *(uint8_t*)0x7fff001fef91 = t752;
    *(uint64_t*)0x7fff001fef90 = v8696;

    // 0x14142fa88: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t753;
    *(uint8_t*)0x7fff001fefb6 = t754;
    *(uint8_t*)0x7fff001fefb5 = t755;
    *(uint8_t*)0x7fff001fefb4 = t756;
    *(uint8_t*)0x7fff001fefb3 = t757;
    *(uint8_t*)0x7fff001fefb2 = t758;
    *(uint8_t*)0x7fff001fefb1 = t759;
    *(uint64_t*)0x7fff001fefb0 = v8765;

    // 0x14142faa0: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t760;
    *(uint8_t*)0x7fff001fefde = t761;
    *(uint8_t*)0x7fff001fefdd = t762;
    *(uint8_t*)0x7fff001fefdc = t763;
    *(uint8_t*)0x7fff001fefdb = t764;
    *(uint8_t*)0x7fff001fefda = t765;
    *(uint8_t*)0x7fff001fefd9 = t766;
    *(uint64_t*)0x7fff001fefd8 = v8794;

    // 0x14048faa9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xfa;
    *(uint64_t*)0x7fff001fee38 = 0x14048faae;

    // 0x14048fab6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xfa;
    *(uint64_t*)0x7fff001feff8 = 0x14048faba;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t767;
    *(uint8_t*)0x7fff001feff6 = t768;
    *(uint8_t*)0x7fff001feff5 = t769;
    *(uint8_t*)0x7fff001feff4 = t770;
    *(uint8_t*)0x7fff001feff3 = t771;
    *(uint8_t*)0x7fff001feff2 = t772;
    *(uint8_t*)0x7fff001feff1 = t773;
    *(uint64_t*)0x7fff001feff0 = v8913;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t774;
    *(uint8_t*)0x7fff001fefee = t775;
    *(uint8_t*)0x7fff001fefed = t776;
    *(uint8_t*)0x7fff001fefec = t777;
    *(uint8_t*)0x7fff001fefeb = t778;
    *(uint8_t*)0x7fff001fefea = t779;
    *(uint8_t*)0x7fff001fefe9 = t780;
    *(uint64_t*)0x7fff001fefe8 = v8921;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t781;
    *(uint8_t*)0x7fff001fefe6 = t782;
    *(uint8_t*)0x7fff001fefe5 = t783;
    *(uint8_t*)0x7fff001fefe4 = t784;
    *(uint8_t*)0x7fff001fefe3 = t785;
    *(uint8_t*)0x7fff001fefe2 = t786;
    *(uint8_t*)0x7fff001fefe1 = t787;
    *(uint64_t*)0x7fff001fefe0 = v8953;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t788;
    *(uint8_t*)0x7fff001fefde = t789;
    *(uint8_t*)0x7fff001fefdd = t790;
    *(uint8_t*)0x7fff001fefdc = t791;
    *(uint8_t*)0x7fff001fefdb = t792;
    *(uint8_t*)0x7fff001fefda = t793;
    *(uint8_t*)0x7fff001fefd9 = t794;
    *(uint64_t*)0x7fff001fefd8 = v8951;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x2bd4a132a20bfaf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x2bd4a132a20bfaf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x2bd4a132a20bfaf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x2bd4a132a20bfafa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x2bd4a132a20bfafc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x2bd4a132a20bfafe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x2bd4a132a20bfb00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x2bd4a132a20bfb02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x2bd4a132a20bfb04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x2bd4a132a20bfb06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x2bd4a132a20bfb08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x2bd4a132a20bfb0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x2bd4a132a20bfb0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x2bd4a132a20bfb0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x2bd4a132a20bfb10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x2bd4a132a20bfb12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x2bd4a132a20bfb14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x2bd4a132a20bfb16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x2bd4a132a20bfb18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x2bd4a132a20bfb1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x2bd4a132a20bfb1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x2bd4a132a20bfb1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x2bd4a132a20bfb20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x2bd4a132a20bfb22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x2bd4a132a20bfb24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x2bd4a132a20bfb26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x2bd4a132a20bfb28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x2bd4a132a20bfb2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x2bd4a132a20bfb2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x2bd4a132a20bfb2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x2bd4a132a20bfb30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x2bd4a132a20bfb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x2bd4a132a20bfb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x2bd4a132a20bfb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x2bd4a132a20bfb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x2bd4a132a20bfb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x2bd4a132a20bfb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x2bd4a132a20bfb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x2bd4a132a20bfb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x2bd4a132a20bfb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x2bd4a132a20bfb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x2bd4a132a20bfb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x2bd4a132a20bfb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;
```
