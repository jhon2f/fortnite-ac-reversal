# Devirtualized pseudocode — chain driver_14048da86

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048da86` |
| seed | `0x4f4d890728583ba6` |
| insns_emulated | `4000` |
| expected_insns | `1390` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x569fc02024296a7a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1314 |
| raw mem_writes | 6686 |
| stmts after lifting | 3038 |
| constant-only writes before fold | 1759 |
| constant-only writes after fold  | 1759 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 1081 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.13 |

## Final register state (meta.final_regs)

```
   rax = 0x6b9b1f3e254e1f18
   rcx = 0x1ee93ed3bbb6b6c8
   rdx = 0x569fc020242956c8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x569fc02024296a7c
```

## CSE common sub-expressions

```
    t1 = (v3466 - v3464)
    t2 = (v4525 - v3464)
    t3 = (v5051 * v3466)
    t4 = (v5053 + concat(v4561, v4562, v4563, v4564, v4942, v4943, v4944, v4945))
    t5 = (v4959 ^ v3553)
    t6 = -(v5330)
    t7 = (v5369 + v5382)
    t8 = (v5382 - v5398)
    t9 = -(v5451)
   t10 = -(v5510)
   t11 = (v5873 + v5865)
   t12 = (v5854 + v5885)
   t13 = (v5908 - v5889)
   t14 = (v5910 + v5861)
   t15 = (v5883 - v5885)
   t16 = concat(v4561, v4562, v4563, v4564, v4942, v4943, v4944, v4945)
   t17 = (v6010 + concat(v4561, v4562, v4563, v4564, v4942, v4943, v4944, v4945))
   t18 = (v6700 - v6198)
   t19 = (v6692 + v6702)
   t20 = (v6724 + v6702)
   t21 = (v6731 - v6718)
   t22 = (v6198 + v6718)
   t23 = (v6749 - v6747)
   t24 = (v6779 + v6771)
   t25 = (v7165 ^ v7163)
   t26 = (v7167 * v7163)
   t27 = (v7178 >> 0x3c)
   t28 = (v7187 >> 0x20)
   t29 = (v7189 >> (zext<64>(extract<7:0>(v7180)) & 0x3f))
   t30 = (v7196 ^ v7174)
   t31 = (v7213 * v7163)
   t32 = (v7226 ^ v7224)
   t33 = (v7230 * v7224)
   t34 = (v7241 >> 0x3c)
   t35 = (v7250 >> 0x20)
   t36 = (v7252 >> (zext<64>(extract<7:0>(v7243)) & 0x3f))
   t37 = (v7259 ^ v7237)
   t38 = (v7266 * v7224)
   t39 = (v7273 ^ v7220)
   t40 = (v7284 ^ v7277)
   t41 = (v7295 ^ v7293)
   t42 = (v7308 * v7293)
   t43 = (v7319 >> 0x3c)
   t44 = (v7328 >> 0x20)
   t45 = (v7330 >> (zext<64>(extract<7:0>(v7321)) & 0x3f))
   t46 = (v7337 ^ v7315)
   t47 = (v7344 * v7293)
   t48 = (v7351 ^ v7220)
   t49 = (v7362 ^ v7355)
   t50 = (v7364 | v7286)
   t51 = concat(extract<63:8>(v7286), ((v7415 == 1) ? 0x1 : 0x0))
   t52 = (v7228 ^ v7419)
   t53 = (v7421 * v7419)
   t54 = (v7432 >> 0x3c)
   t55 = (v7441 >> 0x20)
   t56 = (v7443 >> (zext<64>(extract<7:0>(v7434)) & 0x3f))
   t57 = (v7450 ^ v7428)
   t58 = (v7470 * v7419)
   t59 = concat(extract<63:8>(v7286), 0x0)
   t60 = (v7477 ^ v7220)
   t61 = concat(0x0, ((v7503 == 1) ? 0x1 : 0x0))
   t62 = (v3644 + v5474)
   t63 = (v7600 - v7596)
   t64 = (v7602 + v7610)
   t65 = (v7610 ^ v7620)
   t66 = (v7622 * v7620)
   t67 = (v7633 >> 0x3c)
   t68 = (v7642 >> 0x20)
   t69 = (v7644 >> (zext<64>(extract<7:0>(v7635)) & 0x3f))
   t70 = (v7651 ^ v7629)
   t71 = (v7658 * v7620)
   t72 = (v7665 ^ v7220)
   t73 = (v7687 + v7669)
   t74 = (v7713 + v7705)
   t75 = (v7809 >> 0x3e)
   t76 = (v7820 + v5398)
   t77 = (v7811 + v5413)
   t78 = (v3631 + v5413)
   t79 = (v7944 + v7596)
   t80 = (v8175 & 0xffffffffffffff00)
   t81 = (v8184 | v8177)
   t82 = (v8244 * v8193)
   t83 = (v8246 + v8173)
   t84 = (v8217 ^ v8284)
   t85 = (v8304 * v8286)
   t86 = (v8306 + v7818)
   t87 = (v8236 ^ v8284)
   t88 = (v8362 * v8344)
   t89 = (v8364 + v7942)
   t90 = (v8463 - v8467)
   t91 = (v8517 + v8469)
   t92 = (v8607 - v8467)
   t93 = (v8631 + v8623)
   t94 = (v8641 * v8467)
   t95 = (v8702 & v8704)
   t96 = (v8704 >> 0x2e)
   t97 = zext<?>(v8720)
   t98 = zext<?>(v8723)
   t99 = zext<?>(v8731)
  t100 = zext<?>(v8740)
  t101 = zext<?>(v8749)
  t102 = (v8750 << 0x2e)
  t103 = (v8706 + v8758)
  t104 = (v3657 + v5533)
  t105 = (v8781 - v8777)
  t106 = (v8783 + v8765)
  t107 = (v8406 + v8777)
  t108 = (v8773 - v8777)
  t109 = (v9011 * v8186)
  t110 = (v9017 * v3540)
  t111 = (v9019 + v8246)
  t112 = (v9013 + v9031)
  t113 = (v9023 - v9031)
  t114 = (v9085 - v9078)
  t115 = (v9095 + v9087)
  t116 = (v9111 + v9105)
  t117 = (v9140 * v9142)
  t118 = (v9154 * v9156)
  t119 = (v9158 + v9144)
  t120 = (v9150 * v9138)
  t121 = (v9142 * v9156)
  t122 = (v9178 + v9170)
  t123 = (v9174 + v9170)
  t124 = (v9241 * v8286)
  t125 = (v9247 * v3566)
  t126 = (v9249 + v8306)
  t127 = (v9243 + v9261)
  t128 = (v9253 - v9261)
  t129 = (v9302 * v8344)
  t130 = (v9308 * v3579)
  t131 = (v9310 + v8364)
  t132 = (v9304 + v9322)
  t133 = (v9314 - v9322)
  t134 = (v9577 + v9569)
  t135 = (v9702 - v9694)
  t136 = (v9712 + v9704)
  t137 = (v10115 * v10113)
  t138 = (v10121 >> 0x20)
  t139 = (v10130 >> 0x3c)
  t140 = (v10123 >> (zext<64>(extract<7:0>(v10132)) & 0x3f))
  t141 = (v10139 ^ v10117)
  t142 = (v10146 * v10113)
  t143 = (v10153 ^ v10111)
  t144 = concat(extract<63:8>(v10051), 0x0)
  t145 = (v10168 * v10157)
  t146 = (v10174 ^ v10111)
  t147 = (v10176 ^ v10170)
  t148 = (v10190 * v10157)
  t149 = (v10196 - v10192)
  t150 = extract<63:56>(v2048)
  t151 = extract<55:48>(v2048)
  t152 = extract<47:40>(v2048)
  t153 = extract<39:32>(v2048)
  t154 = extract<31:24>(v2048)
  t155 = extract<23:16>(v2048)
  t156 = extract<15:8>(v2048)
  t157 = extract<63:56>(v2050)
  t158 = extract<55:48>(v2050)
  t159 = extract<47:40>(v2050)
  t160 = extract<39:32>(v2050)
  t161 = extract<31:24>(v2050)
  t162 = extract<23:16>(v2050)
  t163 = extract<15:8>(v2050)
  t164 = extract<63:56>(v2054)
  t165 = extract<55:48>(v2054)
  t166 = extract<47:40>(v2054)
  t167 = extract<39:32>(v2054)
  t168 = extract<31:24>(v2054)
  t169 = extract<23:16>(v2054)
  t170 = extract<15:8>(v2054)
  t171 = extract<63:56>(v2058)
  t172 = extract<55:48>(v2058)
  t173 = extract<47:40>(v2058)
  t174 = extract<39:32>(v2058)
  t175 = extract<31:24>(v2058)
  t176 = extract<23:16>(v2058)
  t177 = extract<15:8>(v2058)
  t178 = extract<63:56>(v2056)
  t179 = extract<55:48>(v2056)
  t180 = extract<47:40>(v2056)
  t181 = extract<39:32>(v2056)
  t182 = extract<31:24>(v2056)
  t183 = extract<23:16>(v2056)
  t184 = extract<15:8>(v2056)
  t185 = extract<63:56>(v2051)
  t186 = extract<55:48>(v2051)
  t187 = extract<47:40>(v2051)
  t188 = extract<39:32>(v2051)
  t189 = extract<31:24>(v2051)
  t190 = extract<23:16>(v2051)
  t191 = extract<15:8>(v2051)
  t192 = extract<63:56>(v2053)
  t193 = extract<55:48>(v2053)
  t194 = extract<47:40>(v2053)
  t195 = extract<39:32>(v2053)
  t196 = extract<31:24>(v2053)
  t197 = extract<23:16>(v2053)
  t198 = extract<15:8>(v2053)
  t199 = extract<63:56>(v2055)
  t200 = extract<55:48>(v2055)
  t201 = extract<47:40>(v2055)
  t202 = extract<39:32>(v2055)
  t203 = extract<31:24>(v2055)
  t204 = extract<23:16>(v2055)
  t205 = extract<15:8>(v2055)
  t206 = extract<63:56>(v2057)
  t207 = extract<55:48>(v2057)
  t208 = extract<47:40>(v2057)
  t209 = extract<39:32>(v2057)
  t210 = extract<31:24>(v2057)
  t211 = extract<23:16>(v2057)
  t212 = extract<15:8>(v2057)
  t213 = extract<63:56>(v2403)
  t214 = extract<55:48>(v2403)
  t215 = extract<47:40>(v2403)
  t216 = extract<39:32>(v2403)
  t217 = extract<31:24>(v2403)
  t218 = extract<23:16>(v2403)
  t219 = extract<15:8>(v2403)
  t220 = extract<63:56>(v2059)
  t221 = extract<55:48>(v2059)
  t222 = extract<47:40>(v2059)
  t223 = extract<39:32>(v2059)
  t224 = extract<31:24>(v2059)
  t225 = extract<23:16>(v2059)
  t226 = extract<15:8>(v2059)
  t227 = extract<63:56>(v2049)
  t228 = extract<55:48>(v2049)
  t229 = extract<47:40>(v2049)
  t230 = extract<39:32>(v2049)
  t231 = extract<31:24>(v2049)
  t232 = extract<23:16>(v2049)
  t233 = extract<15:8>(v2049)
  t234 = extract<63:56>(v3466)
  t235 = extract<55:48>(v3466)
  t236 = extract<47:40>(v3466)
  t237 = extract<39:32>(v3466)
  t238 = extract<31:24>(v3466)
  t239 = extract<23:16>(v3466)
  t240 = extract<15:8>(v3466)
  t241 = extract<63:56>(v3514)
  t242 = extract<55:48>(v3514)
  t243 = extract<47:40>(v3514)
  t244 = extract<39:32>(v3514)
  t245 = extract<31:24>(v3514)
  t246 = extract<23:16>(v3514)
  t247 = extract<15:8>(v3514)
  t248 = extract<63:56>(v3540)
  t249 = extract<55:48>(v3540)
  t250 = extract<47:40>(v3540)
  t251 = extract<39:32>(v3540)
  t252 = extract<31:24>(v3540)
  t253 = extract<23:16>(v3540)
  t254 = extract<15:8>(v3540)
  t255 = extract<63:56>(v3553)
  t256 = extract<55:48>(v3553)
  t257 = extract<47:40>(v3553)
  t258 = extract<39:32>(v3553)
  t259 = extract<31:24>(v3553)
  t260 = extract<23:16>(v3553)
  t261 = extract<15:8>(v3553)
  t262 = extract<63:56>(v3566)
  t263 = extract<55:48>(v3566)
  t264 = extract<47:40>(v3566)
  t265 = extract<39:32>(v3566)
  t266 = extract<31:24>(v3566)
  t267 = extract<23:16>(v3566)
  t268 = extract<15:8>(v3566)
  t269 = extract<63:56>(v3579)
  t270 = extract<55:48>(v3579)
  t271 = extract<47:40>(v3579)
  t272 = extract<39:32>(v3579)
  t273 = extract<31:24>(v3579)
  t274 = extract<23:16>(v3579)
  t275 = extract<15:8>(v3579)
  t276 = extract<63:56>(v3618)
  t277 = extract<55:48>(v3618)
  t278 = extract<47:40>(v3618)
  t279 = extract<39:32>(v3618)
  t280 = extract<31:24>(v3618)
  t281 = extract<23:16>(v3618)
  t282 = extract<15:8>(v3618)
  t283 = extract<63:56>(v3631)
  t284 = extract<55:48>(v3631)
  t285 = extract<47:40>(v3631)
  t286 = extract<39:32>(v3631)
  t287 = extract<31:24>(v3631)
  t288 = extract<23:16>(v3631)
  t289 = extract<15:8>(v3631)
  t290 = extract<63:56>(v3644)
  t291 = extract<55:48>(v3644)
  t292 = extract<47:40>(v3644)
  t293 = extract<39:32>(v3644)
  t294 = extract<31:24>(v3644)
  t295 = extract<23:16>(v3644)
  t296 = extract<15:8>(v3644)
  t297 = extract<63:56>(v3657)
  t298 = extract<55:48>(v3657)
  t299 = extract<47:40>(v3657)
  t300 = extract<39:32>(v3657)
  t301 = extract<31:24>(v3657)
  t302 = extract<23:16>(v3657)
  t303 = extract<15:8>(v3657)
  t304 = extract<63:56>(v3491)
  t305 = extract<55:48>(v3491)
  t306 = extract<47:40>(v3491)
  t307 = extract<39:32>(v3491)
  t308 = extract<31:24>(v3491)
  t309 = extract<23:16>(v3491)
  t310 = extract<15:8>(v3491)
  t311 = extract<63:56>(v3464)
  t312 = extract<55:48>(v3464)
  t313 = extract<47:40>(v3464)
  t314 = extract<39:32>(v3464)
  t315 = extract<31:24>(v3464)
  t316 = extract<23:16>(v3464)
  t317 = extract<15:8>(v3464)
  t318 = extract<63:56>(v4550)
  t319 = extract<55:48>(v4550)
  t320 = extract<47:40>(v4550)
  t321 = extract<39:32>(v4550)
  t322 = extract<31:24>(v4550)
  t323 = extract<23:16>(v4550)
  t324 = extract<15:8>(v4550)
  t325 = extract<63:56>(v5057)
  t326 = extract<55:48>(v5057)
  t327 = extract<47:40>(v5057)
  t328 = extract<39:32>(v5057)
  t329 = extract<31:24>(v5057)
  t330 = extract<23:16>(v5057)
  t331 = extract<15:8>(v5057)
  t332 = extract<63:56>(v5398)
  t333 = extract<55:48>(v5398)
  t334 = extract<47:40>(v5398)
  t335 = extract<39:32>(v5398)
  t336 = extract<31:24>(v5398)
  t337 = extract<23:16>(v5398)
  t338 = extract<15:8>(v5398)
  t339 = extract<63:56>(v5413)
  t340 = extract<55:48>(v5413)
  t341 = extract<47:40>(v5413)
  t342 = extract<39:32>(v5413)
  t343 = extract<31:24>(v5413)
  t344 = extract<23:16>(v5413)
  t345 = extract<15:8>(v5413)
  t346 = extract<63:56>((v3631 + v5413))
  t347 = extract<55:48>((v3631 + v5413))
  t348 = extract<47:40>((v3631 + v5413))
  t349 = extract<39:32>((v3631 + v5413))
  t350 = extract<31:24>((v3631 + v5413))
  t351 = extract<23:16>((v3631 + v5413))
  t352 = extract<15:8>((v3631 + v5413))
  t353 = extract<63:56>(v5474)
  t354 = extract<55:48>(v5474)
  t355 = extract<47:40>(v5474)
  t356 = extract<39:32>(v5474)
  t357 = extract<31:24>(v5474)
  t358 = extract<23:16>(v5474)
  t359 = extract<15:8>(v5474)
  t360 = extract<63:56>((v3644 + v5474))
  t361 = extract<55:48>((v3644 + v5474))
  t362 = extract<47:40>((v3644 + v5474))
  t363 = extract<39:32>((v3644 + v5474))
  t364 = extract<31:24>((v3644 + v5474))
  t365 = extract<23:16>((v3644 + v5474))
  t366 = extract<15:8>((v3644 + v5474))
  t367 = extract<63:56>(v5533)
  t368 = extract<55:48>(v5533)
  t369 = extract<47:40>(v5533)
  t370 = extract<39:32>(v5533)
  t371 = extract<31:24>(v5533)
  t372 = extract<23:16>(v5533)
  t373 = extract<15:8>(v5533)
  t374 = extract<63:56>((v3657 + v5533))
  t375 = extract<55:48>((v3657 + v5533))
  t376 = extract<47:40>((v3657 + v5533))
  t377 = extract<39:32>((v3657 + v5533))
  t378 = extract<31:24>((v3657 + v5533))
  t379 = extract<23:16>((v3657 + v5533))
  t380 = extract<15:8>((v3657 + v5533))
  t381 = extract<63:56>(v5889)
  t382 = extract<55:48>(v5889)
  t383 = extract<47:40>(v5889)
  t384 = extract<39:32>(v5889)
  t385 = extract<31:24>(v5889)
  t386 = extract<23:16>(v5889)
  t387 = extract<15:8>(v5889)
  t388 = extract<63:56>(v5918)
  t389 = extract<55:48>(v5918)
  t390 = extract<47:40>(v5918)
  t391 = extract<39:32>(v5918)
  t392 = extract<31:24>(v5918)
  t393 = extract<23:16>(v5918)
  t394 = extract<15:8>(v5918)
  t395 = extract<63:56>(v6020)
  t396 = extract<55:48>(v6020)
  t397 = extract<47:40>(v6020)
  t398 = extract<39:32>(v6020)
  t399 = extract<31:24>(v6020)
  t400 = extract<23:16>(v6020)
  t401 = extract<15:8>(v6020)
  t402 = extract<63:56>(v6793)
  t403 = extract<55:48>(v6793)
  t404 = extract<47:40>(v6793)
  t405 = extract<39:32>(v6793)
  t406 = extract<31:24>(v6793)
  t407 = extract<23:16>(v6793)
  t408 = extract<15:8>(v6793)
  t409 = (v7488 - v7495)
  t410 = extract<63:56>(v7669)
  t411 = extract<55:48>(v7669)
  t412 = extract<47:40>(v7669)
  t413 = extract<39:32>(v7669)
  t414 = extract<31:24>(v7669)
  t415 = extract<23:16>(v7669)
  t416 = extract<15:8>(v7669)
  t417 = extract<63:56>(v7904)
  t418 = extract<55:48>(v7904)
  t419 = extract<47:40>(v7904)
  t420 = extract<39:32>(v7904)
  t421 = extract<31:24>(v7904)
  t422 = extract<23:16>(v7904)
  t423 = extract<15:8>(v7904)
  t424 = extract<63:56>(v7998)
  t425 = extract<55:48>(v7998)
  t426 = extract<47:40>(v7998)
  t427 = extract<39:32>(v7998)
  t428 = extract<31:24>(v7998)
  t429 = extract<23:16>(v7998)
  t430 = extract<15:8>(v7998)
  t431 = extract<63:56>(v8186)
  t432 = extract<55:48>(v8186)
  t433 = extract<47:40>(v8186)
  t434 = extract<39:32>(v8186)
  t435 = extract<31:24>(v8186)
  t436 = extract<23:16>(v8186)
  t437 = extract<15:8>(v8186)
  t438 = extract<63:56>(v8246)
  t439 = extract<55:48>(v8246)
  t440 = extract<47:40>(v8246)
  t441 = extract<39:32>(v8246)
  t442 = extract<31:24>(v8246)
  t443 = extract<23:16>(v8246)
  t444 = extract<15:8>(v8246)
  t445 = extract<63:56>(v8269)
  t446 = extract<55:48>(v8269)
  t447 = extract<47:40>(v8269)
  t448 = extract<39:32>(v8269)
  t449 = extract<31:24>(v8269)
  t450 = extract<23:16>(v8269)
  t451 = extract<15:8>(v8269)
  t452 = extract<63:56>(v8286)
  t453 = extract<55:48>(v8286)
  t454 = extract<47:40>(v8286)
  t455 = extract<39:32>(v8286)
  t456 = extract<31:24>(v8286)
  t457 = extract<23:16>(v8286)
  t458 = extract<15:8>(v8286)
  t459 = extract<63:56>(v8306)
  t460 = extract<55:48>(v8306)
  t461 = extract<47:40>(v8306)
  t462 = extract<39:32>(v8306)
  t463 = extract<31:24>(v8306)
  t464 = extract<23:16>(v8306)
  t465 = extract<15:8>(v8306)
  t466 = extract<63:56>(v8329)
  t467 = extract<55:48>(v8329)
  t468 = extract<47:40>(v8329)
  t469 = extract<39:32>(v8329)
  t470 = extract<31:24>(v8329)
  t471 = extract<23:16>(v8329)
  t472 = extract<15:8>(v8329)
  t473 = extract<63:56>(v8344)
  t474 = extract<55:48>(v8344)
  t475 = extract<47:40>(v8344)
  t476 = extract<39:32>(v8344)
  t477 = extract<31:24>(v8344)
  t478 = extract<23:16>(v8344)
  t479 = extract<15:8>(v8344)
  t480 = extract<63:56>(v8364)
  t481 = extract<55:48>(v8364)
  t482 = extract<47:40>(v8364)
  t483 = extract<39:32>(v8364)
  t484 = extract<31:24>(v8364)
  t485 = extract<23:16>(v8364)
  t486 = extract<15:8>(v8364)
  t487 = extract<63:56>(v8387)
  t488 = extract<55:48>(v8387)
  t489 = extract<47:40>(v8387)
  t490 = extract<39:32>(v8387)
  t491 = extract<31:24>(v8387)
  t492 = extract<23:16>(v8387)
  t493 = extract<15:8>(v8387)
  t494 = extract<63:56>(v8442)
  t495 = extract<55:48>(v8442)
  t496 = extract<47:40>(v8442)
  t497 = extract<39:32>(v8442)
  t498 = extract<31:24>(v8442)
  t499 = extract<23:16>(v8442)
  t500 = extract<15:8>(v8442)
  t501 = extract<63:56>(v8683)
  t502 = extract<55:48>(v8683)
  t503 = extract<47:40>(v8683)
  t504 = extract<39:32>(v8683)
  t505 = extract<31:24>(v8683)
  t506 = extract<23:16>(v8683)
  t507 = extract<15:8>(v8683)
  t508 = extract<31:0>(v8713)
  t509 = (v8720 | 0x3)
  t510 = -(v8723)
  t511 = (extract<31:0>(v8713) + v8731)
  t512 = (v8740 + 0x3)
  t513 = extract<63:56>(v8841)
  t514 = extract<55:48>(v8841)
  t515 = extract<47:40>(v8841)
  t516 = extract<39:32>(v8841)
  t517 = extract<31:24>(v8841)
  t518 = extract<23:16>(v8841)
  t519 = extract<15:8>(v8841)
  t520 = extract<63:56>(v9055)
  t521 = extract<55:48>(v9055)
  t522 = extract<47:40>(v9055)
  t523 = extract<39:32>(v9055)
  t524 = extract<31:24>(v9055)
  t525 = extract<23:16>(v9055)
  t526 = extract<15:8>(v9055)
  t527 = extract<63:56>(v9119)
  t528 = extract<55:48>(v9119)
  t529 = extract<47:40>(v9119)
  t530 = extract<39:32>(v9119)
  t531 = extract<31:24>(v9119)
  t532 = extract<23:16>(v9119)
  t533 = extract<15:8>(v9119)
  t534 = extract<63:56>(v9222)
  t535 = extract<55:48>(v9222)
  t536 = extract<47:40>(v9222)
  t537 = extract<39:32>(v9222)
  t538 = extract<31:24>(v9222)
  t539 = extract<23:16>(v9222)
  t540 = extract<15:8>(v9222)
  t541 = extract<63:56>(v9283)
  t542 = extract<55:48>(v9283)
  t543 = extract<47:40>(v9283)
  t544 = extract<39:32>(v9283)
  t545 = extract<31:24>(v9283)
  t546 = extract<23:16>(v9283)
  t547 = extract<15:8>(v9283)
  t548 = extract<63:56>(v9344)
  t549 = extract<55:48>(v9344)
  t550 = extract<47:40>(v9344)
  t551 = extract<39:32>(v9344)
  t552 = extract<31:24>(v9344)
  t553 = extract<23:16>(v9344)
  t554 = extract<15:8>(v9344)
  t555 = extract<63:56>(v9591)
  t556 = extract<55:48>(v9591)
  t557 = extract<47:40>(v9591)
  t558 = extract<39:32>(v9591)
  t559 = extract<31:24>(v9591)
  t560 = extract<23:16>(v9591)
  t561 = extract<15:8>(v9591)
  t562 = extract<63:56>(v10021)
  t563 = extract<55:48>(v10021)
  t564 = extract<47:40>(v10021)
  t565 = extract<39:32>(v10021)
  t566 = extract<31:24>(v10021)
  t567 = extract<23:16>(v10021)
  t568 = extract<15:8>(v10021)
  t569 = extract<63:56>(v10051)
  t570 = extract<55:48>(v10051)
  t571 = extract<47:40>(v10051)
  t572 = extract<39:32>(v10051)
  t573 = extract<31:24>(v10051)
  t574 = extract<23:16>(v10051)
  t575 = extract<15:8>(v10051)
  t576 = extract<7:0>(v10192)
  t577 = (0x2 * extract<7:0>(v10192))
  t578 = (0x3 * extract<7:0>(v10192))
  t579 = (0x4 * extract<7:0>(v10192))
  t580 = (0x5 * extract<7:0>(v10192))
  t581 = (0x6 * extract<7:0>(v10192))
  t582 = (0x7 * extract<7:0>(v10192))
  t583 = (0x8 * extract<7:0>(v10192))
  t584 = (0x9 * extract<7:0>(v10192))
  t585 = (0xa * extract<7:0>(v10192))
  t586 = (0xb * extract<7:0>(v10192))
  t587 = (0xc * extract<7:0>(v10192))
  t588 = (0xd * extract<7:0>(v10192))
  t589 = (0xe * extract<7:0>(v10192))
  t590 = (0xf * extract<7:0>(v10192))
  t591 = (0x10 * extract<7:0>(v10192))
  t592 = (0x11 * extract<7:0>(v10192))
  t593 = (0x12 * extract<7:0>(v10192))
  t594 = (0x13 * extract<7:0>(v10192))
  t595 = (0x14 * extract<7:0>(v10192))
  t596 = (0x15 * extract<7:0>(v10192))
  t597 = (0x16 * extract<7:0>(v10192))
  t598 = (0x17 * extract<7:0>(v10192))
  t599 = (0x18 * extract<7:0>(v10192))
  t600 = (0x19 * extract<7:0>(v10192))
  t601 = (0x1a * extract<7:0>(v10192))
  t602 = (0x1b * extract<7:0>(v10192))
  t603 = (0x1c * extract<7:0>(v10192))
  t604 = (0x1d * extract<7:0>(v10192))
  t605 = (0x1e * extract<7:0>(v10192))
  t606 = (0x1f * extract<7:0>(v10192))
  t607 = (0x20 * extract<7:0>(v10192))
  t608 = (0x21 * extract<7:0>(v10192))
  t609 = (0x22 * extract<7:0>(v10192))
  t610 = (0x23 * extract<7:0>(v10192))
  t611 = (0x24 * extract<7:0>(v10192))
  t612 = (0x25 * extract<7:0>(v10192))
  t613 = (0x26 * extract<7:0>(v10192))
  t614 = (0x27 * extract<7:0>(v10192))
  t615 = (0x28 * extract<7:0>(v10192))
  t616 = (0x29 * extract<7:0>(v10192))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14109e449: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14205cb7b: mov rbp, rsp
    rbp = v2770;

    // 0x14205cb8c: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14205cb94: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14205cbbb: mov rdx, rcx
    rdx = v2833;

    // 0x14205cbe7: mov r8, rax
    r8 = v2890;

    // 0x14205cbea: imul r8, rdx
    r8 = v2898;

    // 0x14205cc3a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14205cc4c: mov r15, rsi
    r15 = v2997;

    // 0x14205cc4f: xor r15, r14
    r15 = v2999;

    // 0x14205cc56: mov rcx, r15
    rcx = v3010;

    // 0x14205cc5d: mov rbx, r15
    rbx = v3010;

    // 0x14205cc85: mov r14, rsi
    r14 = v2997;

    // 0x14205cc88: xor r14, rdx
    r14 = v3060;

    // 0x14205cc8f: mov rcx, r14
    rcx = v3071;

    // 0x14205cc96: mov r9, r14
    r9 = v3071;

    // 0x14205ccc1: mov r14, rsi
    r14 = v2997;

    // 0x14205ccc8: xor r14, rbx
    r14 = v3127;

    // 0x14205cccf: mov rcx, r14
    rcx = v3149;

    // 0x14205ccd6: mov r15, r14
    r15 = v3149;

    // 0x14205cd00: or rcx, rdx
    rcx = v3120;

    // 0x14205cd16: xor rsi, rdx
    rsi = v3239;

    // 0x14205cd1d: mov rcx, rsi
    rcx = v3248;

    // 0x14205cd24: mov r14, rsi
    r14 = v3248;

    // 0x14205cd57: imul r11, rdx
    r11 = v3041;

    // 0x14205cd5b: mov r9, rdx
    r9 = v3318;

    // 0x14205cd7b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2935;

    // 0x14205cdab: sub rax, rcx
    rax = v3412;

    // 0x14205cdae: add rdi, rcx
    rdi = v3428;

    // 0x14205cdb5: add rdi, rax
    rdi = v3444;

    // 0x14205cdb8: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x14205cdc0: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14205cdcf: sub rcx, r15
    rcx = t1;

    // 0x14205cdd6: add rcx, r15
    rcx = v3464;

    // 0x14205cdd9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14205cde9: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14205cdf5: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14205ce04: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14205ce13: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14205ce1f: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14205ce2e: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14205ce5b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14205ce6a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14205ce73: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14205ce7c: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14205cea3: mov r13, qword ptr [rbp - 0x28]
    r13 = v2997;

    // 0x14205cea7: mov r8, r13
    r8 = v3685;

    // 0x14205ceaa: xor r8, rdx
    r8 = v3683;

    // 0x14205ceb1: mov rcx, r8
    rcx = v3696;

    // 0x14205ceb8: mov rdi, r8
    rdi = v3696;

    // 0x14205cecc: mov r11, r13
    r11 = v3685;

    // 0x14205cecf: mov rbx, r13
    rbx = v3685;

    // 0x14205ced2: xor r11, r10
    r11 = v3725;

    // 0x14205ced9: mov rcx, r11
    rcx = v3738;

    // 0x14205cee0: mov rax, r11
    rax = v3738;

    // 0x14205cf02: mov r10, r13
    r10 = v3685;

    // 0x14205cf05: xor r10, rdx
    r10 = v3789;

    // 0x14205cf0c: mov rcx, r10
    rcx = v3800;

    // 0x14205cf13: mov r8, r10
    r8 = v3800;

    // 0x14205cf27: xor rbx, r11
    rbx = v3829;

    // 0x14205cf2e: mov rcx, rbx
    rcx = v3838;

    // 0x14205cf35: mov r14, rbx
    r14 = v3838;

    // 0x14205cfc0: mov r13, rsi
    r13 = v3512;

    // 0x14205cfc3: mov r8, rsi
    r8 = v3512;

    // 0x14205cfcd: mov rcx, r8
    rcx = v4047;

    // 0x14205cfd4: mov r10, r8
    r10 = v4047;

    // 0x14205cff1: mov rdx, rsi
    rdx = v3512;

    // 0x14205cffb: mov rcx, rdx
    rcx = v4105;

    // 0x14205d002: mov rdi, rdx
    rdi = v4105;

    // 0x14205d02d: mov r8, rsi
    r8 = v3512;

    // 0x14205d037: mov rcx, r8
    rcx = v4172;

    // 0x14205d03e: mov r10, r8
    r10 = v4172;

    // 0x14205d063: mov r8, rsi
    r8 = v3512;

    // 0x14205d06d: mov rcx, r8
    rcx = v4241;

    // 0x14205d074: mov r11, r8
    r11 = v4241;

    // 0x14205d0a5: mov r11, qword ptr [rbp - 0x40]
    r11 = v2833;

    // 0x14205d0ac: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2805;

    // 0x14205d0cf: mov r12, rsi
    r12 = v4317;

    // 0x14205d0d2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2850;

    // 0x14205d0d6: mov rdx, rdi
    rdx = v4368;

    // 0x14205d0f6: mov r8, qword ptr [rbp - 0x58]
    r8 = v2970;

    // 0x14205d10a: imul r10, r9
    r10 = v4411;

    // 0x14205d114: mov r8, rcx
    r8 = v4382;

    // 0x14205d117: imul r8, r11
    r8 = v4439;

    // 0x14205d12e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2803;

    // 0x14205d13b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2935;

    // 0x14205d146: sub rcx, r10
    rcx = v4463;

    // 0x14205d149: add rax, r10
    rax = v4481;

    // 0x14205d14c: mov r9, qword ptr [rbp - 0x30]
    r9 = v3399;

    // 0x14205d154: add rax, rcx
    rax = v4503;

    // 0x14205d157: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3540;

    // 0x14205d165: sub rcx, r15
    rcx = t2;

    // 0x14205d16c: add rcx, r15
    rcx = v3464;

    // 0x14205d18a: mov rcx, rdi
    rcx = v4368;

    // 0x14205d19d: imul rdx, r11
    rdx = v4592;

    // 0x14205d1d0: mov rcx, rdi
    rcx = v4368;

    // 0x14205d1e3: imul rdx, r11
    rdx = v4667;

    // 0x14205d216: mov rcx, rdi
    rcx = v4368;

    // 0x14205d229: imul rdx, r11
    rdx = v4742;

    // 0x14205d25c: mov rcx, rdi
    rcx = v4368;

    // 0x14205d26f: imul rdx, r11
    rdx = v4817;

    // 0x14205d2a2: mov rcx, rdi
    rcx = v4368;

    // 0x14205d2b5: imul rdx, r11
    rdx = v4892;

    // 0x14205d2b9: mov r8, r11
    r8 = v4313;

    // 0x14205d305: mov rcx, rsi
    rcx = v4471;

    // 0x14205d308: mov r10, rsi
    r10 = v4471;

    // 0x14205d325: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3527;

    // 0x14205d35e: imul rsi, qword ptr [rbp - 0x158]
    rsi = t3;

    // 0x14205d366: add rsi, qword ptr [rax + r11]
    rsi = t4;

    // 0x14205d39f: mov rcx, r10
    rcx = v4978;

    // 0x14205d3af: imul r11, r8
    r11 = v5141;

    // 0x14205d3b3: mov r10, r8
    r10 = v4904;

    // 0x14205d3d4: mov r14, qword ptr [rbp - 0x28]
    r14 = v2997;

    // 0x14205d3d8: mov r12, r14
    r12 = v5197;

    // 0x14205d3db: xor r12, r8
    r12 = v5195;

    // 0x14205d3e2: mov rcx, r12
    rcx = v5208;

    // 0x14205d3e9: mov rax, r12
    rax = v5208;

    // 0x14205d3fd: xor r14, rsi
    r14 = v5237;

    // 0x14205d404: mov rcx, r14
    rcx = v5246;

    // 0x14205d40b: mov r9, r14
    r9 = v5246;

    // 0x14205d423: mov r8, qword ptr [rbp - 0x38]
    r8 = v4344;

    // 0x14205d42e: mov rdx, rbx
    rdx = v4076;

    // 0x14205d438: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3566;

    // 0x14205d455: mov r10, r8
    r10 = v5299;

    // 0x14205d458: or r10, rsi
    r10 = v5347;

    // 0x14205d45b: xor rdi, qword ptr [rbp - 0x80]
    rdi = t5;

    // 0x14205d46d: sub rsi, rcx
    rsi = t6;

    // 0x14205d470: add rdi, rsi
    rdi = t7;

    // 0x14205d473: imul rdi, r10
    rdi = v5390;

    // 0x14205d47e: sub rsi, rdi
    rsi = t8;

    // 0x14205d48c: mov rdi, rdx
    rdi = v5317;

    // 0x14205d48f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3579;

    // 0x14205d4af: sub rsi, rcx
    rsi = t9;

    // 0x14205d4bd: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3514;

    // 0x14205d4dd: sub rsi, rcx
    rsi = t10;

    // 0x14205d4ee: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3399;

    // 0x14205d4f6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5095;

    // 0x14205d505: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5176;

    // 0x14205d511: mov r12, qword ptr [rbp - 0x78]
    r12 = v2805;

    // 0x14205d518: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2935;

    // 0x14205d544: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2997;

    // 0x14205d548: mov rsi, rdi
    rsi = v5655;

    // 0x14205d54b: xor rsi, rax
    rsi = v5653;

    // 0x14205d552: mov rcx, rsi
    rcx = v5666;

    // 0x14205d559: mov r14, rsi
    r14 = v5666;

    // 0x14205d58a: xor rdi, rax
    rdi = v5729;

    // 0x14205d591: mov rcx, rdi
    rcx = v5738;

    // 0x14205d598: mov r14, rdi
    r14 = v5738;

    // 0x14205d5c6: mov rbx, qword ptr [rbp - 0x170]
    rbx = v3318;

    // 0x14205d5d1: mov r14, rdx
    r14 = v5621;

    // 0x14205d5d9: mov r8, rax
    r8 = v5832;

    // 0x14205d5fa: mov rdx, rax
    rdx = v5861;

    // 0x14205d600: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3566;

    // 0x14205d607: add rcx, rdx
    rcx = t11;

    // 0x14205d60a: mov rdi, rdx
    rdi = v5865;

    // 0x14205d60d: imul rcx, r10
    rcx = v5875;

    // 0x14205d611: add rsi, rcx
    rsi = t12;

    // 0x14205d61b: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3618;

    // 0x14205d622: sub rdx, rsi
    rdx = t13;

    // 0x14205d625: add rdx, rax
    rdx = t14;

    // 0x14205d62f: sub rdi, rcx
    rdi = t15;

    // 0x14205d639: mov rax, qword ptr [r15 + rsi]
    rax = t16;

    // 0x14205d64c: mov rcx, r8
    rcx = v5839;

    // 0x14205d64f: or rcx, rax
    rcx = v5960;

    // 0x14205d659: mov rax, rcx
    rax = v5975;

    // 0x14205d667: sub rdi, rax
    rdi = v5937;

    // 0x14205d66a: mov rax, qword ptr [rbp - 0x20]
    rax = v5577;

    // 0x14205d66e: add rdi, qword ptr [rax + rsi]
    rdi = t17;

    // 0x14205d680: mov r13, r12
    r13 = v5617;

    // 0x14205d693: mov r9, qword ptr [rbp - 0x58]
    r9 = v2970;

    // 0x14205d69b: imul rax, rbx
    rax = v6062;

    // 0x14205d69f: mov r10, qword ptr [rbp - 0x48]
    r10 = v2850;

    // 0x14205d6a9: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2803;

    // 0x14205d6b9: mov r12, qword ptr [rbp - 0x30]
    r12 = v3399;

    // 0x14205d6c3: imul rdx, rax
    rdx = v6078;

    // 0x14205d6ff: mov r8, qword ptr [rbp - 0x10]
    r8 = v5602;

    // 0x14205d703: mov r15, qword ptr [r8 + r11]
    r15 = t16;

    // 0x14205d73e: mov r8, r9
    r8 = v6060;

    // 0x14205d745: imul rsi, rbx
    rsi = v6248;

    // 0x14205d752: mov r9, rdi
    r9 = v6086;

    // 0x14205d758: imul rdx, rax
    rdx = v6262;

    // 0x14205d78c: mov rdi, r8
    rdi = v6246;

    // 0x14205d78f: mov r8, rbx
    r8 = v5817;

    // 0x14205d792: imul rsi, rbx
    rsi = v6340;

    // 0x14205d7a2: imul rdx, rax
    rdx = v6358;

    // 0x14205d7d9: imul rsi, rbx
    rsi = v6434;

    // 0x14205d7e0: imul rdx, rax
    rdx = v6448;

    // 0x14205d833: mov rsi, rdi
    rsi = v6342;

    // 0x14205d846: imul rdx, r8
    rdx = v6562;

    // 0x14205d84a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2833;

    // 0x14205d84e: imul rbx, rsi
    rbx = v6533;

    // 0x14205d87c: sub rcx, rax
    rcx = v6627;

    // 0x14205d88f: add rbx, rax
    rbx = v6653;

    // 0x14205d896: add rbx, rdx
    rbx = v6661;

    // 0x14205d8b3: mov rax, qword ptr [rbp - 0x120]
    rax = v3527;

    // 0x14205d8ba: sub rax, r15
    rax = t18;

    // 0x14205d8bd: add rcx, rax
    rcx = t19;

    // 0x14205d8c0: imul rcx, rsi
    rcx = v6710;

    // 0x14205d8d1: add rsi, rax
    rsi = t20;

    // 0x14205d8d4: sub rsi, rcx
    rsi = t21;

    // 0x14205d8d7: lea rax, [r15 + rcx]
    rax = t22;

    // 0x14205d8db: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3553;

    // 0x14205d8df: sub rcx, rax
    rcx = t23;

    // 0x14205d8e6: add rax, rcx
    rax = v6747;

    // 0x14205d8e9: sub rsi, rcx
    rsi = v6739;

    // 0x14205d8f6: add r10, rsi
    r10 = t24;

    // 0x14205d8fd: add r10, rax
    r10 = v6763;

    // 0x14205d90a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2997;

    // 0x14205d90e: mov rsi, rdi
    rsi = v6803;

    // 0x14205d911: xor rsi, rax
    rsi = v6801;

    // 0x14205d918: mov rcx, rsi
    rcx = v6814;

    // 0x14205d91f: mov r8, rsi
    r8 = v6814;

    // 0x14205d945: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4036;

    // 0x14205d950: mov rcx, rsi
    rcx = v6883;

    // 0x14205d957: mov r9, rsi
    r9 = v6883;

    // 0x14205d992: sub rcx, rax
    rcx = v6955;

    // 0x14205d995: imul rcx, qword ptr [rbp - 0x100]
    rcx = v6957;

    // 0x14205d99d: add rcx, rax
    rcx = v6965;

    // 0x14205d9a0: mov rax, r9
    rax = v6923;

    // 0x14205d9b8: add r8, rcx
    r8 = v6969;

    // 0x14205d9c5: mov rsi, rdi
    rsi = v6803;

    // 0x14205d9c8: xor rsi, rax
    rsi = v7009;

    // 0x14205d9cf: mov rcx, rsi
    rcx = v7020;

    // 0x14205d9d6: mov rdi, rsi
    rdi = v7020;

    // 0x14205d9ee: mov rax, rdi
    rax = v7060;

    // 0x14205d9f5: mov r9, r8
    r9 = v7001;

    // 0x14205da0d: mov rdi, r9
    rdi = v7082;

    // 0x14205da10: sub rdi, r12
    rdi = v7104;

    // 0x14205da2f: add r12, rcx
    r12 = v7132;

    // 0x14205da32: sub r9, r12
    r9 = v7082;

    // 0x14205da3f: mov r14, r15
    r14 = v6198;

    // 0x14205da42: xor r14, r11
    r14 = t25;

    // 0x14205da45: imul r14, r11
    r14 = t26;

    // 0x14205da49: mov rcx, r14
    rcx = v7174;

    // 0x14205da4c: shr rcx, 0x3c
    rcx = t27;

    // 0x14205da50: mov rsi, r14
    rsi = v7174;

    // 0x14205da53: shr rsi, 0x20
    rsi = t28;

    // 0x14205da57: shr rsi, cl
    rsi = t29;

    // 0x14205da67: xor rsi, r14
    rsi = t30;

    // 0x14205da6a: imul rsi, r11
    rsi = t31;

    // 0x14205da78: mov r11, r15
    r11 = v6198;

    // 0x14205da7b: mov rax, r15
    rax = v6198;

    // 0x14205da7e: xor r11, r9
    r11 = t32;

    // 0x14205da81: imul r11, r9
    r11 = t33;

    // 0x14205da85: mov rcx, r11
    rcx = v7237;

    // 0x14205da88: shr rcx, 0x3c
    rcx = t34;

    // 0x14205da8c: mov r14, r11
    r14 = v7237;

    // 0x14205da8f: shr r14, 0x20
    r14 = t35;

    // 0x14205da93: shr r14, cl
    r14 = t36;

    // 0x14205da96: xor r14, r11
    r14 = t37;

    // 0x14205da99: imul r14, r9
    r14 = t38;

    // 0x14205da9d: xor r14, rsi
    r14 = t39;

    // 0x14205daaa: xor r9, r14
    r9 = t40;

    // 0x14205dab7: mov r14, r15
    r14 = v6198;

    // 0x14205dac1: xor r14, r11
    r14 = t41;

    // 0x14205dac4: imul r14, r11
    r14 = t42;

    // 0x14205dac8: mov rcx, r14
    rcx = v7315;

    // 0x14205dacb: shr rcx, 0x3c
    rcx = t43;

    // 0x14205dacf: mov r15, r14
    r15 = v7315;

    // 0x14205dad2: shr r15, 0x20
    r15 = t44;

    // 0x14205dad6: shr r15, cl
    r15 = t45;

    // 0x14205dad9: xor r15, r14
    r15 = t46;

    // 0x14205dadc: imul r15, r11
    r15 = t47;

    // 0x14205dae0: xor r15, rsi
    r15 = t48;

    // 0x14205daed: xor rcx, r15
    rcx = t49;

    // 0x14205daf3: mov r13, qword ptr [rbp - 0x30]
    r13 = v3399;

    // 0x14205db10: or rcx, r9
    rcx = t50;

    // 0x14205db13: sete r9b
    r9 = t51;

    // 0x14205db21: xor rax, r11
    rax = t52;

    // 0x14205db24: imul rax, r11
    rax = t53;

    // 0x14205db28: mov rcx, rax
    rcx = v7428;

    // 0x14205db2b: shr rcx, 0x3c
    rcx = t54;

    // 0x14205db2f: mov r15, rax
    r15 = v7428;

    // 0x14205db32: shr r15, 0x20
    r15 = t55;

    // 0x14205db36: shr r15, cl
    r15 = t56;

    // 0x14205db47: xor r15, rax
    r15 = t57;

    // 0x14205db4a: imul r15, r11
    r15 = t58;

    // 0x14205db4e: and r9b, r13b
    r9 = t59;

    // 0x14205db51: xor r15, rsi
    r15 = t60;

    // 0x14205db66: sete dl
    rdx = t61;

    // 0x14205db6f: mov r10, rdx
    r10 = v7511;

    // 0x14205db72: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4005;

    // 0x14205db80: mov rax, qword ptr [rbp - 0x110]
    rax = v3945;

    // 0x14205db8a: mov r13, qword ptr [rbp - 0x18]
    r13 = v5960;

    // 0x14205db8e: or r13, qword ptr [rbp - 0x100]
    r13 = v5347;

    // 0x14205db95: or r13, qword ptr [rbp - 0x38]
    r13 = v7540;

    // 0x14205dba3: mov r14, qword ptr [rbp - 0xf8]
    r14 = v5832;

    // 0x14205dbaa: or r13, r14
    r13 = v7547;

    // 0x14205dbb4: mov rdx, r13
    rdx = v7574;

    // 0x14205dbb7: mov r11, qword ptr [rbp - 0x60]
    r11 = t62;

    // 0x14205dbbb: imul rdx, r11
    rdx = v7594;

    // 0x14205dbbf: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5474;

    // 0x14205dbc6: sub r15, rdx
    r15 = t63;

    // 0x14205dbc9: mov r9, qword ptr [rbp - 0x168]
    r9 = v6198;

    // 0x14205dbd0: add r15, r9
    r15 = t64;

    // 0x14205dbdd: xor r9, rbx
    r9 = t65;

    // 0x14205dbe0: imul r9, rbx
    r9 = t66;

    // 0x14205dbe4: mov rcx, r9
    rcx = v7629;

    // 0x14205dbe7: shr rcx, 0x3c
    rcx = t67;

    // 0x14205dbeb: mov r13, r9
    r13 = v7629;

    // 0x14205dbee: shr r13, 0x20
    r13 = t68;

    // 0x14205dbf2: shr r13, cl
    r13 = t69;

    // 0x14205dbf5: xor r13, r9
    r13 = t70;

    // 0x14205dbf8: imul r13, rbx
    r13 = t71;

    // 0x14205dbfc: xor r13, rsi
    r13 = t72;

    // 0x14205dc06: sub rdi, qword ptr [rbp - 0x10]
    rdi = v7106;

    // 0x14205dc0a: add rdi, r13
    rdi = t73;

    // 0x14205dc0d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7395;

    // 0x14205dc14: sub rdi, rcx
    rdi = v7695;

    // 0x14205dc21: add rax, rdi
    rax = t74;

    // 0x14205dc2b: add r8, r12
    r8 = v7723;

    // 0x14205dc2e: add r8, rcx
    r8 = v7731;

    // 0x14205dc31: mov r12, r10
    r12 = v7518;

    // 0x14205dc45: add r8, rax
    r8 = v7755;

    // 0x14205dc48: mov rbx, r8
    rbx = v7763;

    // 0x14205dc64: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2805;

    // 0x14205dc70: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5947;

    // 0x14205dc77: shr rsi, cl
    rsi = t75;

    // 0x14205dc7a: mov r9, qword ptr [rbp - 0x88]
    r9 = v3566;

    // 0x14205dc81: add rax, r9
    rax = v7818;

    // 0x14205dc84: add rax, qword ptr [rbp - 0xc8]
    rax = t76;

    // 0x14205dc8b: add rsi, qword ptr [rbp - 0xc0]
    rsi = t77;

    // 0x14205dc92: mov rcx, qword ptr [rbp - 0x68]
    rcx = t78;

    // 0x14205dc96: mov r8, qword ptr [rbp - 0x178]
    r8 = v5975;

    // 0x14205dca1: add rax, r8
    rax = v7828;

    // 0x14205dca4: sub rsi, r8
    rsi = v7836;

    // 0x14205dca7: sub rcx, r8
    rcx = v7844;

    // 0x14205dcaa: mov r10, qword ptr [rbp - 0xe0]
    r10 = v7382;

    // 0x14205dcb5: add rax, rsi
    rax = v7852;

    // 0x14205dcb8: sub rcx, rsi
    rcx = v7868;

    // 0x14205dcbb: mov rsi, r12
    rsi = v7747;

    // 0x14205dcc2: add rcx, rax
    rcx = v7882;

    // 0x14205dcc5: mov r13, qword ptr [rbp - 0x180]
    r13 = v2673;

    // 0x14205dce6: mov r8, qword ptr [rbp - 0x108]
    r8 = v3579;

    // 0x14205dced: add rax, r8
    rax = v7942;

    // 0x14205dcf0: add rax, rdx
    rax = t79;

    // 0x14205dcf3: mov rcx, r11
    rcx = v7594;

    // 0x14205dcfd: mov r12, r10
    r12 = v7876;

    // 0x14205dd00: add rax, r15
    rax = v7952;

    // 0x14205dd03: sub rcx, r15
    rcx = v7962;

    // 0x14205dd0a: mov r11, rsi
    r11 = v7898;

    // 0x14205dd0d: add rcx, rax
    rcx = v7976;

    // 0x14205dd16: mov rbx, rdi
    rbx = v7790;

    // 0x14205dd2c: mov r10, qword ptr [rbp - 0x50]
    r10 = v4036;

    // 0x14205dd3e: or rcx, r14
    rcx = v8042;

    // 0x14205dd41: mov rax, rcx
    rax = v8060;

    // 0x14205dd44: imul rax, r10
    rax = v8034;

    // 0x14205dd6e: mov rdx, r11
    rdx = v7996;

    // 0x14205dd71: mov r14, r11
    r14 = v7996;

    // 0x14205dd74: or rdx, r12
    rdx = v7974;

    // 0x14205dd7f: add rax, rdi
    rax = v8079;

    // 0x14205dd9e: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3540;

    // 0x14205dda5: mov rdx, rsi
    rdx = v8173;

    // 0x14205dda8: and rdx, 0xffffffffffffff00
    rdx = t80;

    // 0x14205ddb2: or rax, rdx
    rax = t81;

    // 0x14205ddb5: mov rdx, rax
    rdx = v8186;

    // 0x14205ddfd: imul rax, rdx
    rax = t82;

    // 0x14205de08: add rax, rsi
    rax = t83;

    // 0x14205de0b: imul rax, rcx
    rax = v8261;

    // 0x14205de16: mov rax, qword ptr [rbp - 0x80]
    rax = v3553;

    // 0x14205de1a: xor rdi, rax
    rdi = t84;

    // 0x14205de2e: imul rdx, rdi
    rdx = t85;

    // 0x14205de36: add rdx, r9
    rdx = t86;

    // 0x14205de39: imul rdx, rcx
    rdx = v8321;

    // 0x14205de44: xor r11, rax
    r11 = t87;

    // 0x14205de58: imul rax, r11
    rax = t88;

    // 0x14205de60: add rax, r8
    rax = t89;

    // 0x14205de63: imul rax, rcx
    rax = v8379;

    // 0x14205de6b: mov r11, rcx
    r11 = v8060;

    // 0x14205de6e: mov rax, qword ptr [rbp - 0x140]
    rax = v3514;

    // 0x14205de75: add r10, rax
    r10 = v8404;

    // 0x14205de78: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2997;

    // 0x14205de7c: sub rax, rbx
    rax = v8404;

    // 0x14205de7f: or r11, r12
    r11 = v8402;

    // 0x14205de82: or r11, r14
    r11 = v8424;

    // 0x14205de85: imul rax, r11
    rax = v8416;

    // 0x14205de89: add rax, rbx
    rax = v8438;

    // 0x14205dea2: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v3464;

    // 0x14205dea9: sub rsi, r9
    rsi = t90;

    // 0x14205deb6: mov rax, rbx
    rax = v8414;

    // 0x14205deb9: xor rax, r8
    rax = v8477;

    // 0x14205dec0: mov rcx, rax
    rcx = v8488;

    // 0x14205dec7: mov rdx, rax
    rdx = v8488;

    // 0x14205dedb: add rdi, rsi
    rdi = t91;

    // 0x14205deef: mov rsi, rbx
    rsi = v8414;

    // 0x14205def2: xor rsi, rax
    rsi = v8538;

    // 0x14205def9: mov rcx, rsi
    rcx = v8549;

    // 0x14205df00: mov r8, rsi
    r8 = v8549;

    // 0x14205df34: sub rcx, r9
    rcx = t92;

    // 0x14205df37: sub rcx, rdi
    rcx = v8615;

    // 0x14205df44: add rax, rcx
    rax = t93;

    // 0x14205df51: imul rcx, r9
    rcx = t94;

    // 0x14205df55: lea rdx, [rdi + r9]
    rdx = v8467;

    // 0x14205df59: sub rcx, rdi
    rcx = v8643;

    // 0x14205df5c: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5832;

    // 0x14205df67: add rdx, rax
    rdx = v8647;

    // 0x14205df6a: sub rcx, rax
    rcx = v8649;

    // 0x14205df72: add rcx, rdx
    rcx = v8663;

    // 0x14205df86: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5947;

    // 0x14205df8d: and rax, rcx
    rax = t95;

    // 0x14205df90: shr rcx, 0x2e
    rcx = t96;

    // 0x14205df94: mov edx, ecx
    rdx = t97;

    // 0x14205df96: or edx, 3
    rdx = t98;

    // 0x14205df99: neg edx
    rdx = t99;

    // 0x14205df9b: add ecx, edx
    rcx = t100;

    // 0x14205df9d: add ecx, 3
    rcx = t101;

    // 0x14205dfa0: shl rcx, 0x2e
    rcx = t102;

    // 0x14205dfa4: add rax, rcx
    rax = t103;

    // 0x14205dfa7: mov rcx, qword ptr [rbp - 0x150]
    rcx = t104;

    // 0x14205dfae: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7574;

    // 0x14205dfb5: imul rsi, rcx
    rsi = v8773;

    // 0x14205dfb9: mov rdx, qword ptr [rbp - 0x190]
    rdx = v5533;

    // 0x14205dfc0: sub rdx, rsi
    rdx = t105;

    // 0x14205dfc3: add rdx, rax
    rdx = t106;

    // 0x14205dfc6: add r10, rsi
    r10 = t107;

    // 0x14205dfc9: sub rcx, rsi
    rcx = t108;

    // 0x14205dfd0: add r10, rdx
    r10 = v8799;

    // 0x14205dfd3: sub rcx, rdx
    rcx = v8807;

    // 0x14205dfd6: mov rsi, r14
    rsi = v8107;

    // 0x14205dfdd: add rcx, r10
    rcx = v8819;

    // 0x14205dff5: mov r10, rbx
    r10 = v8414;

    // 0x14205dffc: mov rbx, qword ptr [rbp - 0x110]
    rbx = v7554;

    // 0x14205e003: or rbx, r9
    rbx = v8870;

    // 0x14205e006: mov rdx, rbx
    rdx = v8872;

    // 0x14205e017: mov rdi, rdx
    rdi = v8881;

    // 0x14205e01e: add rdi, rcx
    rdi = v8866;

    // 0x14205e02b: mov r14, qword ptr [rbp - 0x78]
    r14 = v2805;

    // 0x14205e03a: add r8, rcx
    r8 = v8905;

    // 0x14205e04e: mov rcx, r10
    rcx = v8864;

    // 0x14205e055: add rax, rdx
    rax = v8932;

    // 0x14205e058: add rcx, rdx
    rcx = v8926;

    // 0x14205e05b: mov r10, r12
    r10 = v7974;

    // 0x14205e062: add rdi, rax
    rdi = v8964;

    // 0x14205e065: sub rcx, rax
    rcx = v8954;

    // 0x14205e068: mov r15, rsi
    r15 = v8835;

    // 0x14205e06f: add rcx, rdi
    rcx = v8968;

    // 0x14205e072: mov rdx, r13
    rdx = v7912;

    // 0x14205e086: imul rax, qword ptr [rbp - 0xb0]
    rax = t109;

    // 0x14205e098: imul rcx, qword ptr [rbp - 0x128]
    rcx = t110;

    // 0x14205e0a0: add rcx, qword ptr [rbp - 0xc0]
    rcx = t111;

    // 0x14205e0a7: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8269;

    // 0x14205e0ae: add rax, rsi
    rax = t112;

    // 0x14205e0b1: sub rcx, rsi
    rcx = t113;

    // 0x14205e0b4: mov r13, qword ptr [rbp - 0x10]
    r13 = v8109;

    // 0x14205e0bc: add rcx, rax
    rcx = v9033;

    // 0x14205e0c6: mov r12, rdx
    r12 = v8998;

    // 0x14205e0d6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3553;

    // 0x14205e0da: sub rcx, rax
    rcx = t114;

    // 0x14205e0e7: add rdx, rcx
    rdx = t115;

    // 0x14205e0ea: imul rdx, r11
    rdx = v9097;

    // 0x14205e0fb: add rcx, rdx
    rcx = t116;

    // 0x14205e114: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3466;

    // 0x14205e11b: imul rcx, rsi
    rcx = t117;

    // 0x14205e11f: mov rdi, rbx
    rdi = v8872;

    // 0x14205e122: imul rdi, rsi
    rdi = v9142;

    // 0x14205e126: mov rdx, rdi
    rdx = v9150;

    // 0x14205e133: imul rdx, r8
    rdx = t118;

    // 0x14205e137: add rdx, rcx
    rdx = t119;

    // 0x14205e13a: imul rdi, rax
    rdi = t120;

    // 0x14205e13e: imul rsi, r8
    rsi = t121;

    // 0x14205e142: mov rax, qword ptr [rbp - 0x1b8]
    rax = v5057;

    // 0x14205e149: add rax, rdi
    rax = t122;

    // 0x14205e14c: add rsi, rdi
    rsi = t123;

    // 0x14205e153: mov r11, r10
    r11 = v8962;

    // 0x14205e156: add rdx, rax
    rdx = v9162;

    // 0x14205e159: sub rsi, rax
    rsi = v9188;

    // 0x14205e160: add rsi, rdx
    rsi = v9202;

    // 0x14205e175: imul rax, qword ptr [rbp - 0xd0]
    rax = t124;

    // 0x14205e187: imul rcx, qword ptr [rbp - 0x88]
    rcx = t125;

    // 0x14205e18f: add rcx, qword ptr [rbp - 0x50]
    rcx = t126;

    // 0x14205e193: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8329;

    // 0x14205e19a: add rax, rdx
    rax = t127;

    // 0x14205e19d: sub rcx, rdx
    rcx = t128;

    // 0x14205e1a4: add rcx, rax
    rcx = v9263;

    // 0x14205e1b9: imul rax, qword ptr [rbp - 0xc8]
    rax = t129;

    // 0x14205e1cb: imul rcx, qword ptr [rbp - 0x108]
    rcx = t130;

    // 0x14205e1d3: add rcx, qword ptr [rbp - 0x68]
    rcx = t131;

    // 0x14205e1d7: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8387;

    // 0x14205e1db: add rax, rsi
    rax = t132;

    // 0x14205e1de: sub rcx, rsi
    rcx = t133;

    // 0x14205e1e5: add rcx, rax
    rcx = v9324;

    // 0x14205e1e8: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3605;

    // 0x14205e200: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v3592;

    // 0x14205e21a: mov r10, qword ptr [rbp - 0x30]
    r10 = v3399;

    // 0x14205e248: mov rax, r10
    rax = v9394;

    // 0x14205e24b: or rax, qword ptr [rbp - 0x70]
    rax = v8042;

    // 0x14205e24f: or rax, rdi
    rax = v9448;

    // 0x14205e252: or rax, r15
    rax = v9455;

    // 0x14205e259: mul rdx
    rax = v9376;

    // 0x14205e25c: add rdx, r8
    rdx = v9469;

    // 0x14205e285: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5918;

    // 0x14205e28c: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v5995;

    // 0x14205e293: sub rcx, rdx
    rcx = v9535;

    // 0x14205e296: add rdx, qword ptr [rbp - 0x1b0]
    rdx = v5889;

    // 0x14205e29d: mov rax, qword ptr [rbp - 0x20]
    rax = v6020;

    // 0x14205e2a5: sub rcx, rax
    rcx = v9539;

    // 0x14205e2a8: add rdx, rax
    rdx = v9547;

    // 0x14205e2b5: add rax, rdx
    rax = t134;

    // 0x14205e2bc: add rax, rcx
    rax = v9579;

    // 0x14205e2c7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6854;

    // 0x14205e2cb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6923;

    // 0x14205e2df: mov r8, qword ptr [rbp - 0x38]
    r8 = v5299;

    // 0x14205e2e7: add rax, rcx
    rax = v9610;

    // 0x14205e2f7: mov r10, qword ptr [rbp - 0x18]
    r10 = v5960;

    // 0x14205e2ff: add rcx, rax
    rcx = v9638;

    // 0x14205e302: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7060;

    // 0x14205e31a: add rax, rcx
    rax = v9662;

    // 0x14205e31d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7669;

    // 0x14205e324: sub rdx, rax
    rdx = t135;

    // 0x14205e331: add rcx, rdx
    rcx = t136;

    // 0x14205e34c: add rdx, rcx
    rdx = v9732;

    // 0x14205e361: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4076;

    // 0x14205e384: add rcx, rsi
    rcx = v9777;

    // 0x14205e387: imul rcx, qword ptr [rbp - 0x100]
    rcx = v9779;

    // 0x14205e3a4: sub rsi, rdi
    rsi = v9791;

    // 0x14205e3bf: sub rsi, r8
    rsi = v9807;

    // 0x14205e3c9: sub rsi, rdx
    rsi = v9837;

    // 0x14205e3dd: sub rsi, r9
    rsi = v9857;

    // 0x14205e3f1: add rax, qword ptr [rbp - 0x120]
    rax = v3527;

    // 0x14205e3fb: add rax, rdi
    rax = v9909;

    // 0x14205e3fe: add rax, r8
    rax = v9917;

    // 0x14205e401: add rax, rdx
    rax = v9925;

    // 0x14205e404: add rax, r9
    rax = v9933;

    // 0x14205e407: add rax, r10
    rax = v9941;

    // 0x14205e425: pop rbp
    rbp = v2057;

    // 0x1403af1d9: mov rsp, r12
    rsp = v9074;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7904;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7998;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8131;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8442;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8683;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8841;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8990;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9055;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9119;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9222;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9283;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9344;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9591;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v10001;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v10001;

    // 0x140016112: imul r9, r8
    r9 = t137;

    // 0x140016116: mov r10, r9
    r10 = v10117;

    // 0x140016119: shr r10, 0x20
    r10 = t138;

    // 0x14001611d: mov rcx, r9
    rcx = v10117;

    // 0x140016120: shr rcx, 0x3c
    rcx = t139;

    // 0x140016124: shr r10, cl
    r10 = t140;

    // 0x140016127: xor r10, r9
    r10 = t141;

    // 0x14001612a: imul r10, r8
    r10 = t142;

    // 0x14001612e: xor r10, rax
    r10 = t143;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t144;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t145;

    // 0x140016155: xor rcx, rax
    rcx = t146;

    // 0x140016158: xor rcx, rdx
    rcx = t147;

    // 0x140016165: imul rax, r10
    rax = t148;

    // 0x140016170: sub rdx, rax
    rdx = t149;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t150;
    *(uint8_t*)0x7fff001fee4e = t151;
    *(uint8_t*)0x7fff001fee4d = t152;
    *(uint8_t*)0x7fff001fee4c = t153;
    *(uint8_t*)0x7fff001fee4b = t154;
    *(uint8_t*)0x7fff001fee4a = t155;
    *(uint8_t*)0x7fff001fee49 = t156;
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
    *(uint8_t*)0x7fff001fee77 = t157;
    *(uint8_t*)0x7fff001fee76 = t158;
    *(uint8_t*)0x7fff001fee75 = t159;
    *(uint8_t*)0x7fff001fee74 = t160;
    *(uint8_t*)0x7fff001fee73 = t161;
    *(uint8_t*)0x7fff001fee72 = t162;
    *(uint8_t*)0x7fff001fee71 = t163;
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
    *(uint8_t*)0x7fff001fee97 = t164;
    *(uint8_t*)0x7fff001fee96 = t165;
    *(uint8_t*)0x7fff001fee95 = t166;
    *(uint8_t*)0x7fff001fee94 = t167;
    *(uint8_t*)0x7fff001fee93 = t168;
    *(uint8_t*)0x7fff001fee92 = t169;
    *(uint8_t*)0x7fff001fee91 = t170;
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
    *(uint8_t*)0x7fff001feecf = t171;
    *(uint8_t*)0x7fff001feece = t172;
    *(uint8_t*)0x7fff001feecd = t173;
    *(uint8_t*)0x7fff001feecc = t174;
    *(uint8_t*)0x7fff001feecb = t175;
    *(uint8_t*)0x7fff001feeca = t176;
    *(uint8_t*)0x7fff001feec9 = t177;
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
    *(uint8_t*)0x7fff001fee27 = t178;
    *(uint8_t*)0x7fff001fee26 = t179;
    *(uint8_t*)0x7fff001fee25 = t180;
    *(uint8_t*)0x7fff001fee24 = t181;
    *(uint8_t*)0x7fff001fee23 = t182;
    *(uint8_t*)0x7fff001fee22 = t183;
    *(uint8_t*)0x7fff001fee21 = t184;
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
    *(uint8_t*)0x7fff001fef2f = t185;
    *(uint8_t*)0x7fff001fef2e = t186;
    *(uint8_t*)0x7fff001fef2d = t187;
    *(uint8_t*)0x7fff001fef2c = t188;
    *(uint8_t*)0x7fff001fef2b = t189;
    *(uint8_t*)0x7fff001fef2a = t190;
    *(uint8_t*)0x7fff001fef29 = t191;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t192;
    *(uint8_t*)0x7fff001fef3e = t193;
    *(uint8_t*)0x7fff001fef3d = t194;
    *(uint8_t*)0x7fff001fef3c = t195;
    *(uint8_t*)0x7fff001fef3b = t196;
    *(uint8_t*)0x7fff001fef3a = t197;
    *(uint8_t*)0x7fff001fef39 = t198;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t199;
    *(uint8_t*)0x7fff001fef46 = t200;
    *(uint8_t*)0x7fff001fef45 = t201;
    *(uint8_t*)0x7fff001fef44 = t202;
    *(uint8_t*)0x7fff001fef43 = t203;
    *(uint8_t*)0x7fff001fef42 = t204;
    *(uint8_t*)0x7fff001fef41 = t205;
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
    *(uint8_t*)0x7fff001fef67 = t206;
    *(uint8_t*)0x7fff001fef66 = t207;
    *(uint8_t*)0x7fff001fef65 = t208;
    *(uint8_t*)0x7fff001fef64 = t209;
    *(uint8_t*)0x7fff001fef63 = t210;
    *(uint8_t*)0x7fff001fef62 = t211;
    *(uint8_t*)0x7fff001fef61 = t212;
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
    *(uint8_t*)0x7fff001fef97 = t213;
    *(uint8_t*)0x7fff001fef96 = t214;
    *(uint8_t*)0x7fff001fef95 = t215;
    *(uint8_t*)0x7fff001fef94 = t216;
    *(uint8_t*)0x7fff001fef93 = t217;
    *(uint8_t*)0x7fff001fef92 = t218;
    *(uint8_t*)0x7fff001fef91 = t219;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t220;
    *(uint8_t*)0x7fff001fef9e = t221;
    *(uint8_t*)0x7fff001fef9d = t222;
    *(uint8_t*)0x7fff001fef9c = t223;
    *(uint8_t*)0x7fff001fef9b = t224;
    *(uint8_t*)0x7fff001fef9a = t225;
    *(uint8_t*)0x7fff001fef99 = t226;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t227;
    *(uint8_t*)0x7fff001fefb6 = t228;
    *(uint8_t*)0x7fff001fefb5 = t229;
    *(uint8_t*)0x7fff001fefb4 = t230;
    *(uint8_t*)0x7fff001fefb3 = t231;
    *(uint8_t*)0x7fff001fefb2 = t232;
    *(uint8_t*)0x7fff001fefb1 = t233;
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

    // 0x14048da9d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14109e45a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14109e46b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14205cb7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t206;
    *(uint8_t*)0x7fff001fee36 = t207;
    *(uint8_t*)0x7fff001fee35 = t208;
    *(uint8_t*)0x7fff001fee34 = t209;
    *(uint8_t*)0x7fff001fee33 = t210;
    *(uint8_t*)0x7fff001fee32 = t211;
    *(uint8_t*)0x7fff001fee31 = t212;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14205cb85: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x14205cbb5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x387a421d5a0e324;

    // 0x14205cbbe: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x14205cbcc: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2850;

    // 0x14205cbd0: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2803;

    // 0x14205cbf8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe086578e4dcd5b2f;

    // 0x14205cc0b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe086578e4dcd5b30;

    // 0x14205cc11: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2935;

    // 0x14205cc25: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x80;
    *(uint8_t*)0x7fff001fedbe = 0xc;
    *(uint8_t*)0x7fff001fedbd = 0xf2;
    *(uint8_t*)0x7fff001fedbc = 0xf6;
    *(uint8_t*)0x7fff001fedbb = 0xd7;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0x29;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x14205cc33: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2970;

    // 0x14205ccc4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2997;

    // 0x14205ccea: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v3107;

    // 0x14205cd06: mov dword ptr [rbp - 0x130], ebx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x1;
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x14205cd42: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14205cd4d: mov dword ptr [rbp - 0x12c], ecx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint32_t*)0x7fff001fed04 = 0x1;

    // 0x14205cd5e: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3318;

    // 0x14205cd93: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xb3051e2c26710420;

    // 0x14205cd9a: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3399;

    // 0x14205cdc8: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t234;
    *(uint8_t*)0x7fff001fecde = t235;
    *(uint8_t*)0x7fff001fecdd = t236;
    *(uint8_t*)0x7fff001fecdc = t237;
    *(uint8_t*)0x7fff001fecdb = t238;
    *(uint8_t*)0x7fff001fecda = t239;
    *(uint8_t*)0x7fff001fecd9 = t240;
    *(uint64_t*)0x7fff001fecd8 = v3466;

    // 0x14205cddd: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xd3;
    *(uint8_t*)0x7fff001fecd6 = 0x6f;
    *(uint8_t*)0x7fff001fecd5 = 0xb0;
    *(uint8_t*)0x7fff001fecd4 = 0xdb;
    *(uint8_t*)0x7fff001fecd3 = 0x6c;
    *(uint8_t*)0x7fff001fecd2 = 0x5c;
    *(uint8_t*)0x7fff001fecd1 = 0xd0;
    *(uint64_t*)0x7fff001fecd0 = v3499;

    // 0x14205cdee: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t241;
    *(uint8_t*)0x7fff001fecf6 = t242;
    *(uint8_t*)0x7fff001fecf5 = t243;
    *(uint8_t*)0x7fff001fecf4 = t244;
    *(uint8_t*)0x7fff001fecf3 = t245;
    *(uint8_t*)0x7fff001fecf2 = t246;
    *(uint8_t*)0x7fff001fecf1 = t247;
    *(uint64_t*)0x7fff001fecf0 = v3514;

    // 0x14205cdfd: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3527;

    // 0x14205ce0c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t248;
    *(uint8_t*)0x7fff001fed0e = t249;
    *(uint8_t*)0x7fff001fed0d = t250;
    *(uint8_t*)0x7fff001fed0c = t251;
    *(uint8_t*)0x7fff001fed0b = t252;
    *(uint8_t*)0x7fff001fed0a = t253;
    *(uint8_t*)0x7fff001fed09 = t254;
    *(uint64_t*)0x7fff001fed08 = v3540;

    // 0x14205ce1b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t255;
    *(uint8_t*)0x7fff001fedb6 = t256;
    *(uint8_t*)0x7fff001fedb5 = t257;
    *(uint8_t*)0x7fff001fedb4 = t258;
    *(uint8_t*)0x7fff001fedb3 = t259;
    *(uint8_t*)0x7fff001fedb2 = t260;
    *(uint8_t*)0x7fff001fedb1 = t261;
    *(uint64_t*)0x7fff001fedb0 = v3553;

    // 0x14205ce27: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t262;
    *(uint8_t*)0x7fff001fedae = t263;
    *(uint8_t*)0x7fff001fedad = t264;
    *(uint8_t*)0x7fff001fedac = t265;
    *(uint8_t*)0x7fff001fedab = t266;
    *(uint8_t*)0x7fff001fedaa = t267;
    *(uint8_t*)0x7fff001feda9 = t268;
    *(uint64_t*)0x7fff001feda8 = v3566;

    // 0x14205ce36: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t269;
    *(uint8_t*)0x7fff001fed2e = t270;
    *(uint8_t*)0x7fff001fed2d = t271;
    *(uint8_t*)0x7fff001fed2c = t272;
    *(uint8_t*)0x7fff001fed2b = t273;
    *(uint8_t*)0x7fff001fed2a = t274;
    *(uint8_t*)0x7fff001fed29 = t275;
    *(uint64_t*)0x7fff001fed28 = v3579;

    // 0x14205ce45: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3592;

    // 0x14205ce54: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3605;

    // 0x14205ce63: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t276;
    *(uint8_t*)0x7fff001fed1e = t277;
    *(uint8_t*)0x7fff001fed1d = t278;
    *(uint8_t*)0x7fff001fed1c = t279;
    *(uint8_t*)0x7fff001fed1b = t280;
    *(uint8_t*)0x7fff001fed1a = t281;
    *(uint8_t*)0x7fff001fed19 = t282;
    *(uint64_t*)0x7fff001fed18 = v3618;

    // 0x14205ce6f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t283;
    *(uint8_t*)0x7fff001fedce = t284;
    *(uint8_t*)0x7fff001fedcd = t285;
    *(uint8_t*)0x7fff001fedcc = t286;
    *(uint8_t*)0x7fff001fedcb = t287;
    *(uint8_t*)0x7fff001fedca = t288;
    *(uint8_t*)0x7fff001fedc9 = t289;
    *(uint64_t*)0x7fff001fedc8 = v3631;

    // 0x14205ce78: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t290;
    *(uint8_t*)0x7fff001fedd6 = t291;
    *(uint8_t*)0x7fff001fedd5 = t292;
    *(uint8_t*)0x7fff001fedd4 = t293;
    *(uint8_t*)0x7fff001fedd3 = t294;
    *(uint8_t*)0x7fff001fedd2 = t295;
    *(uint8_t*)0x7fff001fedd1 = t296;
    *(uint64_t*)0x7fff001fedd0 = v3644;

    // 0x14205ce84: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t297;
    *(uint8_t*)0x7fff001fece6 = t298;
    *(uint8_t*)0x7fff001fece5 = t299;
    *(uint8_t*)0x7fff001fece4 = t300;
    *(uint8_t*)0x7fff001fece3 = t301;
    *(uint8_t*)0x7fff001fece2 = t302;
    *(uint8_t*)0x7fff001fece1 = t303;
    *(uint64_t*)0x7fff001fece0 = v3657;

    // 0x14205ce95: mov qword ptr [rax + rdi], rcx
    *(uint8_t*)0x7fff001fec57 = t304;
    *(uint8_t*)0x7fff001fec56 = t305;
    *(uint8_t*)0x7fff001fec55 = t306;
    *(uint8_t*)0x7fff001fec54 = t307;
    *(uint8_t*)0x7fff001fec53 = t308;
    *(uint8_t*)0x7fff001fec52 = t309;
    *(uint8_t*)0x7fff001fec51 = t310;
    *(uint64_t*)0x7fff001fec50 = v3491;

    // 0x14205cf4d: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3774;

    // 0x14205cf6b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbcdcf055317967c4;

    // 0x14205cf71: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3945;

    // 0x14205cf8d: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v3976;

    // 0x14205cfa7: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v4005;

    // 0x14205d052: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4141;

    // 0x14205d0be: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4344;

    // 0x14205d15e: mov qword ptr [rbp - 0x1c0], r15
    *(uint8_t*)0x7fff001fec77 = t311;
    *(uint8_t*)0x7fff001fec76 = t312;
    *(uint8_t*)0x7fff001fec75 = t313;
    *(uint8_t*)0x7fff001fec74 = t314;
    *(uint8_t*)0x7fff001fec73 = t315;
    *(uint8_t*)0x7fff001fec72 = t316;
    *(uint8_t*)0x7fff001fec71 = t317;
    *(uint64_t*)0x7fff001fec70 = v3464;

    // 0x14205d179: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fec57 = t318;
    *(uint8_t*)0x7fff001fec56 = t319;
    *(uint8_t*)0x7fff001fec55 = t320;
    *(uint8_t*)0x7fff001fec54 = t321;
    *(uint8_t*)0x7fff001fec53 = t322;
    *(uint8_t*)0x7fff001fec52 = t323;
    *(uint8_t*)0x7fff001fec51 = t324;
    *(uint64_t*)0x7fff001fec50 = v4550;

    // 0x14205d2db: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fec50 = 0xfb798e30;

    // 0x14205d36a: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t325;
    *(uint8_t*)0x7fff001fec7e = t326;
    *(uint8_t*)0x7fff001fec7d = t327;
    *(uint8_t*)0x7fff001fec7c = t328;
    *(uint8_t*)0x7fff001fec7b = t329;
    *(uint8_t*)0x7fff001fec7a = t330;
    *(uint8_t*)0x7fff001fec79 = t331;
    *(uint64_t*)0x7fff001fec78 = v5057;

    // 0x14205d38e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5095;

    // 0x14205d3ab: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v4036;

    // 0x14205d3c6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5176;

    // 0x14205d42a: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5299;

    // 0x14205d431: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4076;

    // 0x14205d443: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v5332;

    // 0x14205d44e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5347;

    // 0x14205d477: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t332;
    *(uint8_t*)0x7fff001fed6e = t333;
    *(uint8_t*)0x7fff001fed6d = t334;
    *(uint8_t*)0x7fff001fed6c = t335;
    *(uint8_t*)0x7fff001fed6b = t336;
    *(uint8_t*)0x7fff001fed6a = t337;
    *(uint8_t*)0x7fff001fed69 = t338;
    *(uint64_t*)0x7fff001fed68 = v5398;

    // 0x14205d481: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t339;
    *(uint8_t*)0x7fff001fed76 = t340;
    *(uint8_t*)0x7fff001fed75 = t341;
    *(uint8_t*)0x7fff001fed74 = t342;
    *(uint8_t*)0x7fff001fed73 = t343;
    *(uint8_t*)0x7fff001fed72 = t344;
    *(uint8_t*)0x7fff001fed71 = t345;
    *(uint64_t*)0x7fff001fed70 = v5413;

    // 0x14205d488: add qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t346;
    *(uint8_t*)0x7fff001fedce = t347;
    *(uint8_t*)0x7fff001fedcd = t348;
    *(uint8_t*)0x7fff001fedcc = t349;
    *(uint8_t*)0x7fff001fedcb = t350;
    *(uint8_t*)0x7fff001fedca = t351;
    *(uint8_t*)0x7fff001fedc9 = t352;
    *(uint64_t*)0x7fff001fedc8 = t78;

    // 0x14205d49a: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v5453;

    // 0x14205d4b2: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t353;
    *(uint8_t*)0x7fff001fed86 = t354;
    *(uint8_t*)0x7fff001fed85 = t355;
    *(uint8_t*)0x7fff001fed84 = t356;
    *(uint8_t*)0x7fff001fed83 = t357;
    *(uint8_t*)0x7fff001fed82 = t358;
    *(uint8_t*)0x7fff001fed81 = t359;
    *(uint64_t*)0x7fff001fed80 = v5474;

    // 0x14205d4b9: add qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t360;
    *(uint8_t*)0x7fff001fedd6 = t361;
    *(uint8_t*)0x7fff001fedd5 = t362;
    *(uint8_t*)0x7fff001fedd4 = t363;
    *(uint8_t*)0x7fff001fedd3 = t364;
    *(uint8_t*)0x7fff001fedd2 = t365;
    *(uint8_t*)0x7fff001fedd1 = t366;
    *(uint64_t*)0x7fff001fedd0 = t62;

    // 0x14205d4c8: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v5512;

    // 0x14205d4e0: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t367;
    *(uint8_t*)0x7fff001feca6 = t368;
    *(uint8_t*)0x7fff001feca5 = t369;
    *(uint8_t*)0x7fff001feca4 = t370;
    *(uint8_t*)0x7fff001feca3 = t371;
    *(uint8_t*)0x7fff001feca2 = t372;
    *(uint8_t*)0x7fff001feca1 = t373;
    *(uint64_t*)0x7fff001feca0 = v5533;

    // 0x14205d4e7: add qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t374;
    *(uint8_t*)0x7fff001fece6 = t375;
    *(uint8_t*)0x7fff001fece5 = t376;
    *(uint8_t*)0x7fff001fece4 = t377;
    *(uint8_t*)0x7fff001fece3 = t378;
    *(uint8_t*)0x7fff001fece2 = t379;
    *(uint8_t*)0x7fff001fece1 = t380;
    *(uint64_t*)0x7fff001fece0 = t104;

    // 0x14205d4fe: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5577;

    // 0x14205d50d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5602;

    // 0x14205d52f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x7ecce692dae210b5;

    // 0x14205d536: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14205d577: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcbe7eda8e12bce96;

    // 0x14205d57d: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14205d5bb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x19412897e4b7904d;

    // 0x14205d5c1: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14205d5dc: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5832;

    // 0x14205d614: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t381;
    *(uint8_t*)0x7fff001fec86 = t382;
    *(uint8_t*)0x7fff001fec85 = t383;
    *(uint8_t*)0x7fff001fec84 = t384;
    *(uint8_t*)0x7fff001fec83 = t385;
    *(uint8_t*)0x7fff001fec82 = t386;
    *(uint8_t*)0x7fff001fec81 = t387;
    *(uint64_t*)0x7fff001fec80 = v5889;

    // 0x14205d628: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t388;
    *(uint8_t*)0x7fff001fed1e = t389;
    *(uint8_t*)0x7fff001fed1d = t390;
    *(uint8_t*)0x7fff001fed1c = t391;
    *(uint8_t*)0x7fff001fed1b = t392;
    *(uint8_t*)0x7fff001fed1a = t393;
    *(uint8_t*)0x7fff001fed19 = t394;
    *(uint64_t*)0x7fff001fed18 = v5918;

    // 0x14205d63d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = v4561;
    *(uint8_t*)0x7fff001fecfe = v4562;
    *(uint8_t*)0x7fff001fecfd = v4563;
    *(uint8_t*)0x7fff001fecfc = v4564;
    *(uint8_t*)0x7fff001fecfb = v4942;
    *(uint8_t*)0x7fff001fecfa = v4943;
    *(uint8_t*)0x7fff001fecf9 = v4944;
    *(uint64_t*)0x7fff001fecf8 = v5947;

    // 0x14205d648: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5960;

    // 0x14205d652: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5975;

    // 0x14205d660: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5995;

    // 0x14205d672: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t395;
    *(uint8_t*)0x7fff001fee16 = t396;
    *(uint8_t*)0x7fff001fee15 = t397;
    *(uint8_t*)0x7fff001fee14 = t398;
    *(uint8_t*)0x7fff001fee13 = t399;
    *(uint8_t*)0x7fff001fee12 = t400;
    *(uint8_t*)0x7fff001fee11 = t401;
    *(uint64_t*)0x7fff001fee10 = v6020;

    // 0x14205d6d7: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x87;
    *(uint8_t*)0x7fff001fecae = 0x3f;
    *(uint8_t*)0x7fff001fecad = 0x2a;
    *(uint8_t*)0x7fff001fecac = 0x45;
    *(uint8_t*)0x7fff001fecab = 0xdc;
    *(uint8_t*)0x7fff001fecaa = 0xe7;
    *(uint8_t*)0x7fff001feca9 = 0x63;
    *(uint64_t*)0x7fff001feca8 = v6131;

    // 0x14205d6ed: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0xca;
    *(uint8_t*)0x7fff001fec9e = 0x4c;
    *(uint8_t*)0x7fff001fec9d = 0xc3;
    *(uint8_t*)0x7fff001fec9c = 0x7e;
    *(uint8_t*)0x7fff001fec9b = 0x6b;
    *(uint8_t*)0x7fff001fec9a = 0x2d;
    *(uint8_t*)0x7fff001fec99 = 0x15;
    *(uint64_t*)0x7fff001fec98 = v6158;

    // 0x14205d6f8: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0xff;
    *(uint8_t*)0x7fff001fec96 = 0xff;
    *(uint8_t*)0x7fff001fec95 = 0xff;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0xff;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xff;
    *(uint64_t*)0x7fff001fec90 = v6177;

    // 0x14205d7f7: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fec5f = 0xff;
    *(uint8_t*)0x7fff001fec5e = 0xff;
    *(uint8_t*)0x7fff001fec5d = 0xff;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0xff;
    *(uint8_t*)0x7fff001fec5a = 0xff;
    *(uint8_t*)0x7fff001fec59 = 0xff;
    *(uint8_t*)0x7fff001fec58 = 0xff;
    *(uint8_t*)0x7fff001fec57 = 0xca;
    *(uint8_t*)0x7fff001fec56 = 0x4c;
    *(uint8_t*)0x7fff001fec55 = 0xc3;
    *(uint8_t*)0x7fff001fec54 = 0x7e;
    *(uint8_t*)0x7fff001fec53 = 0x6b;
    *(uint8_t*)0x7fff001fec52 = 0x2d;
    *(uint8_t*)0x7fff001fec51 = 0x15;
    *(uint128_t*)0x7fff001fec50 = 0xffffffffffffffffca4cc37e6b2d1504;

    // 0x14205d937: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x1c;
    *(uint8_t*)0x7fff001fedde = 0xd3;
    *(uint8_t*)0x7fff001feddd = 0x29;
    *(uint8_t*)0x7fff001feddc = 0x45;
    *(uint8_t*)0x7fff001feddb = 0xdc;
    *(uint8_t*)0x7fff001fedda = 0x9;
    *(uint8_t*)0x7fff001fedd9 = 0x4d;
    *(uint64_t*)0x7fff001fedd8 = v6854;

    // 0x14205d96f: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x90;
    *(uint8_t*)0x7fff001fedee = 0xbb;
    *(uint8_t*)0x7fff001feded = 0x3f;
    *(uint8_t*)0x7fff001fedec = 0x86;
    *(uint8_t*)0x7fff001fedeb = 0xc9;
    *(uint8_t*)0x7fff001fedea = 0xde;
    *(uint8_t*)0x7fff001fede9 = 0x97;
    *(uint64_t*)0x7fff001fede8 = v6923;

    // 0x14205d9f1: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x32;
    *(uint8_t*)0x7fff001fedf6 = 0xcf;
    *(uint8_t*)0x7fff001fedf5 = 0x28;
    *(uint8_t*)0x7fff001fedf4 = 0x8f;
    *(uint8_t*)0x7fff001fedf3 = 0x73;
    *(uint8_t*)0x7fff001fedf2 = 0xbf;
    *(uint8_t*)0x7fff001fedf1 = 0xd2;
    *(uint64_t*)0x7fff001fedf0 = v7060;

    // 0x14205da2b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7132;

    // 0x14205daba: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = v4561;
    *(uint8_t*)0x7fff001fecce = v4562;
    *(uint8_t*)0x7fff001feccd = v4563;
    *(uint8_t*)0x7fff001feccc = v4564;
    *(uint8_t*)0x7fff001feccb = v4942;
    *(uint8_t*)0x7fff001fecca = v4943;
    *(uint8_t*)0x7fff001fecc9 = v4944;
    *(uint64_t*)0x7fff001fecc8 = v6198;

    // 0x14205dafe: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7382;

    // 0x14205db09: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7395;

    // 0x14205db43: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001ff00f = t402;
    *(uint8_t*)0x7fff001ff00e = t403;
    *(uint8_t*)0x7fff001ff00d = t404;
    *(uint8_t*)0x7fff001ff00c = t405;
    *(uint8_t*)0x7fff001ff00b = t406;
    *(uint8_t*)0x7fff001ff00a = t407;
    *(uint8_t*)0x7fff001ff009 = t408;
    *(uint64_t*)0x7fff001ff008 = v6793;

    // 0x14205db5e: cmp r15, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x14205db9c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7554;

    // 0x14205dbad: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7574;

    // 0x14205dbff: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t410;
    *(uint8_t*)0x7fff001fed4e = t411;
    *(uint8_t*)0x7fff001fed4d = t412;
    *(uint8_t*)0x7fff001fed4c = t413;
    *(uint8_t*)0x7fff001fed4b = t414;
    *(uint8_t*)0x7fff001fed4a = t415;
    *(uint8_t*)0x7fff001fed49 = t416;
    *(uint64_t*)0x7fff001fed48 = v7669;

    // 0x14205dc4b: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x95;
    *(uint8_t*)0x7fff001fed46 = 0x60;
    *(uint8_t*)0x7fff001fed45 = 0x3e;
    *(uint8_t*)0x7fff001fed44 = 0xf3;
    *(uint8_t*)0x7fff001fed43 = 0xfe;
    *(uint8_t*)0x7fff001fed42 = 0x47;
    *(uint8_t*)0x7fff001fed41 = 0x83;
    *(uint64_t*)0x7fff001fed40 = v7763;

    // 0x14205dccc: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = 0x95;
    *(uint8_t*)0x7fff001fee46 = 0x60;
    *(uint8_t*)0x7fff001fee45 = 0x3e;
    *(uint8_t*)0x7fff001fee44 = 0xf3;
    *(uint8_t*)0x7fff001fee43 = 0xfe;
    *(uint8_t*)0x7fff001fee42 = 0x47;
    *(uint8_t*)0x7fff001fee41 = 0x83;
    *(uint64_t*)0x7fff001fee40 = v7771;

    // 0x14205dcd0: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t417;
    *(uint8_t*)0x7fff001fee4e = t418;
    *(uint8_t*)0x7fff001fee4d = t419;
    *(uint8_t*)0x7fff001fee4c = t420;
    *(uint8_t*)0x7fff001fee4b = t421;
    *(uint8_t*)0x7fff001fee4a = t422;
    *(uint8_t*)0x7fff001fee49 = t423;
    *(uint64_t*)0x7fff001fee48 = v7904;

    // 0x14205dd10: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t424;
    *(uint8_t*)0x7fff001fee76 = t425;
    *(uint8_t*)0x7fff001fee75 = t426;
    *(uint8_t*)0x7fff001fee74 = t427;
    *(uint8_t*)0x7fff001fee73 = t428;
    *(uint8_t*)0x7fff001fee72 = t429;
    *(uint8_t*)0x7fff001fee71 = t430;
    *(uint64_t*)0x7fff001fee70 = v7998;

    // 0x14205dd3a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8042;

    // 0x14205dd77: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8109;

    // 0x14205dd82: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8131;

    // 0x14205ddb8: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t431;
    *(uint8_t*)0x7fff001fed86 = t432;
    *(uint8_t*)0x7fff001fed85 = t433;
    *(uint8_t*)0x7fff001fed84 = t434;
    *(uint8_t*)0x7fff001fed83 = t435;
    *(uint8_t*)0x7fff001fed82 = t436;
    *(uint8_t*)0x7fff001fed81 = t437;
    *(uint64_t*)0x7fff001fed80 = v8186;

    // 0x14205de01: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t438;
    *(uint8_t*)0x7fff001fed76 = t439;
    *(uint8_t*)0x7fff001fed75 = t440;
    *(uint8_t*)0x7fff001fed74 = t441;
    *(uint8_t*)0x7fff001fed73 = t442;
    *(uint8_t*)0x7fff001fed72 = t443;
    *(uint8_t*)0x7fff001fed71 = t444;
    *(uint64_t*)0x7fff001fed70 = v8246;

    // 0x14205de0f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t445;
    *(uint8_t*)0x7fff001fed7e = t446;
    *(uint8_t*)0x7fff001fed7d = t447;
    *(uint8_t*)0x7fff001fed7c = t448;
    *(uint8_t*)0x7fff001fed7b = t449;
    *(uint8_t*)0x7fff001fed7a = t450;
    *(uint8_t*)0x7fff001fed79 = t451;
    *(uint64_t*)0x7fff001fed78 = v8269;

    // 0x14205de1d: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t452;
    *(uint8_t*)0x7fff001fed66 = t453;
    *(uint8_t*)0x7fff001fed65 = t454;
    *(uint8_t*)0x7fff001fed64 = t455;
    *(uint8_t*)0x7fff001fed63 = t456;
    *(uint8_t*)0x7fff001fed62 = t457;
    *(uint8_t*)0x7fff001fed61 = t458;
    *(uint64_t*)0x7fff001fed60 = v8286;

    // 0x14205de32: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t459;
    *(uint8_t*)0x7fff001fede6 = t460;
    *(uint8_t*)0x7fff001fede5 = t461;
    *(uint8_t*)0x7fff001fede4 = t462;
    *(uint8_t*)0x7fff001fede3 = t463;
    *(uint8_t*)0x7fff001fede2 = t464;
    *(uint8_t*)0x7fff001fede1 = t465;
    *(uint64_t*)0x7fff001fede0 = v8306;

    // 0x14205de3d: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t466;
    *(uint8_t*)0x7fff001fed5e = t467;
    *(uint8_t*)0x7fff001fed5d = t468;
    *(uint8_t*)0x7fff001fed5c = t469;
    *(uint8_t*)0x7fff001fed5b = t470;
    *(uint8_t*)0x7fff001fed5a = t471;
    *(uint8_t*)0x7fff001fed59 = t472;
    *(uint64_t*)0x7fff001fed58 = v8329;

    // 0x14205de47: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t473;
    *(uint8_t*)0x7fff001fed6e = t474;
    *(uint8_t*)0x7fff001fed6d = t475;
    *(uint8_t*)0x7fff001fed6c = t476;
    *(uint8_t*)0x7fff001fed6b = t477;
    *(uint8_t*)0x7fff001fed6a = t478;
    *(uint8_t*)0x7fff001fed69 = t479;
    *(uint64_t*)0x7fff001fed68 = v8344;

    // 0x14205de5c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t480;
    *(uint8_t*)0x7fff001fedce = t481;
    *(uint8_t*)0x7fff001fedcd = t482;
    *(uint8_t*)0x7fff001fedcc = t483;
    *(uint8_t*)0x7fff001fedcb = t484;
    *(uint8_t*)0x7fff001fedca = t485;
    *(uint8_t*)0x7fff001fedc9 = t486;
    *(uint64_t*)0x7fff001fedc8 = v8364;

    // 0x14205de67: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t487;
    *(uint8_t*)0x7fff001fedd6 = t488;
    *(uint8_t*)0x7fff001fedd5 = t489;
    *(uint8_t*)0x7fff001fedd4 = t490;
    *(uint8_t*)0x7fff001fedd3 = t491;
    *(uint8_t*)0x7fff001fedd2 = t492;
    *(uint8_t*)0x7fff001fedd1 = t493;
    *(uint64_t*)0x7fff001fedd0 = v8387;

    // 0x14205de8c: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t494;
    *(uint8_t*)0x7fff001fee96 = t495;
    *(uint8_t*)0x7fff001fee95 = t496;
    *(uint8_t*)0x7fff001fee94 = t497;
    *(uint8_t*)0x7fff001fee93 = t498;
    *(uint8_t*)0x7fff001fee92 = t499;
    *(uint8_t*)0x7fff001fee91 = t500;
    *(uint64_t*)0x7fff001fee90 = v8442;

    // 0x14205df75: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t501;
    *(uint8_t*)0x7fff001feece = t502;
    *(uint8_t*)0x7fff001feecd = t503;
    *(uint8_t*)0x7fff001feecc = t504;
    *(uint8_t*)0x7fff001feecb = t505;
    *(uint8_t*)0x7fff001feeca = t506;
    *(uint8_t*)0x7fff001feec9 = t507;
    *(uint64_t*)0x7fff001feec8 = v8683;

    // 0x14205df94: mov edx, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x14205df96: or edx, 3
    *(bytes<0>*)<sym> = t509;

    // 0x14205df99: neg edx
    *(bytes<0>*)<sym> = t510;

    // 0x14205df9b: add ecx, edx
    *(bytes<0>*)<sym> = t511;

    // 0x14205df9d: add ecx, 3
    *(bytes<0>*)<sym> = t512;

    // 0x14205dfe0: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t513;
    *(uint8_t*)0x7fff001fef2e = t514;
    *(uint8_t*)0x7fff001fef2d = t515;
    *(uint8_t*)0x7fff001fef2c = t516;
    *(uint8_t*)0x7fff001fef2b = t517;
    *(uint8_t*)0x7fff001fef2a = t518;
    *(uint8_t*)0x7fff001fef29 = t519;
    *(uint64_t*)0x7fff001fef28 = v8841;

    // 0x14205e075: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8990;

    // 0x14205e0bf: mov qword ptr [rdx + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t520;
    *(uint8_t*)0x7fff001fef3e = t521;
    *(uint8_t*)0x7fff001fef3d = t522;
    *(uint8_t*)0x7fff001fef3c = t523;
    *(uint8_t*)0x7fff001fef3b = t524;
    *(uint8_t*)0x7fff001fef3a = t525;
    *(uint8_t*)0x7fff001fef39 = t526;
    *(uint64_t*)0x7fff001fef38 = v9055;

    // 0x14205e0fe: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t527;
    *(uint8_t*)0x7fff001fef46 = t528;
    *(uint8_t*)0x7fff001fef45 = t529;
    *(uint8_t*)0x7fff001fef44 = t530;
    *(uint8_t*)0x7fff001fef43 = t531;
    *(uint8_t*)0x7fff001fef42 = t532;
    *(uint8_t*)0x7fff001fef41 = t533;
    *(uint64_t*)0x7fff001fef40 = v9119;

    // 0x14205e163: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t534;
    *(uint8_t*)0x7fff001fef66 = t535;
    *(uint8_t*)0x7fff001fef65 = t536;
    *(uint8_t*)0x7fff001fef64 = t537;
    *(uint8_t*)0x7fff001fef63 = t538;
    *(uint8_t*)0x7fff001fef62 = t539;
    *(uint8_t*)0x7fff001fef61 = t540;
    *(uint64_t*)0x7fff001fef60 = v9222;

    // 0x14205e1a7: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t541;
    *(uint8_t*)0x7fff001fef96 = t542;
    *(uint8_t*)0x7fff001fef95 = t543;
    *(uint8_t*)0x7fff001fef94 = t544;
    *(uint8_t*)0x7fff001fef93 = t545;
    *(uint8_t*)0x7fff001fef92 = t546;
    *(uint8_t*)0x7fff001fef91 = t547;
    *(uint64_t*)0x7fff001fef90 = v9283;

    // 0x14205e26d: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t548;
    *(uint8_t*)0x7fff001fef9e = t549;
    *(uint8_t*)0x7fff001fef9d = t550;
    *(uint8_t*)0x7fff001fef9c = t551;
    *(uint8_t*)0x7fff001fef9b = t552;
    *(uint8_t*)0x7fff001fef9a = t553;
    *(uint8_t*)0x7fff001fef99 = t554;
    *(uint64_t*)0x7fff001fef98 = v9344;

    // 0x14205e275: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9486;

    // 0x14205e27d: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9494;

    // 0x14205e2bf: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t555;
    *(uint8_t*)0x7fff001fefb6 = t556;
    *(uint8_t*)0x7fff001fefb5 = t557;
    *(uint8_t*)0x7fff001fefb4 = t558;
    *(uint8_t*)0x7fff001fefb3 = t559;
    *(uint8_t*)0x7fff001fefb2 = t560;
    *(uint8_t*)0x7fff001fefb1 = t561;
    *(uint64_t*)0x7fff001fefb0 = v9591;

    // 0x14205e34f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xc2;
    *(uint8_t*)0x7fff001fefde = 0x18;
    *(uint8_t*)0x7fff001fefdd = 0x46;
    *(uint8_t*)0x7fff001fefdc = 0x85;
    *(uint8_t*)0x7fff001fefdb = 0x90;
    *(uint8_t*)0x7fff001fefda = 0x3a;
    *(uint8_t*)0x7fff001fefd9 = 0xe6;
    *(uint64_t*)0x7fff001fefd8 = v9744;

    // 0x1403af1dc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x1403af1e1;

    // 0x1403af1e9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf1;
    *(uint64_t*)0x7fff001feff8 = 0x1403af1ed;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t562;
    *(uint8_t*)0x7fff001feff6 = t563;
    *(uint8_t*)0x7fff001feff5 = t564;
    *(uint8_t*)0x7fff001feff4 = t565;
    *(uint8_t*)0x7fff001feff3 = t566;
    *(uint8_t*)0x7fff001feff2 = t567;
    *(uint8_t*)0x7fff001feff1 = t568;
    *(uint64_t*)0x7fff001feff0 = v10021;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t569;
    *(uint8_t*)0x7fff001fefee = t570;
    *(uint8_t*)0x7fff001fefed = t571;
    *(uint8_t*)0x7fff001fefec = t572;
    *(uint8_t*)0x7fff001fefeb = t573;
    *(uint8_t*)0x7fff001fefea = t574;
    *(uint8_t*)0x7fff001fefe9 = t575;
    *(uint64_t*)0x7fff001fefe8 = v10051;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x569fc020242956c8: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t576;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t576;

    // 0x569fc020242956ca: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t577;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t577;

    // 0x569fc020242956cc: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t578;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t578;

    // 0x569fc020242956ce: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t579;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t579;

    // 0x569fc020242956d0: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t580;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t580;

    // 0x569fc020242956d2: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t581;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t581;

    // 0x569fc020242956d4: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t582;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t582;

    // 0x569fc020242956d6: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t583;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t583;

    // 0x569fc020242956d8: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t584;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t584;

    // 0x569fc020242956da: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t585;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t585;

    // 0x569fc020242956dc: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t586;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t586;

    // 0x569fc020242956de: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t587;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t587;

    // 0x569fc020242956e0: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t588;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t588;

    // 0x569fc020242956e2: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t589;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t589;

    // 0x569fc020242956e4: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t590;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t590;

    // 0x569fc020242956e6: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t591;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t591;

    // 0x569fc020242956e8: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t592;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t592;

    // 0x569fc020242956ea: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t593;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t593;

    // 0x569fc020242956ec: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t594;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t594;

    // 0x569fc020242956ee: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t595;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t595;

    // 0x569fc020242956f0: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t596;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t596;

    // 0x569fc020242956f2: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t597;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t597;

    // 0x569fc020242956f4: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t598;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t598;

    // 0x569fc020242956f6: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t599;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t599;

    // 0x569fc020242956f8: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t600;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t600;

    // 0x569fc020242956fa: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t601;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t601;

    // 0x569fc020242956fc: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t602;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t602;

    // 0x569fc020242956fe: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t603;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t603;

    // 0x569fc02024295700: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t604;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t604;

    // 0x569fc02024295702: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t605;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t605;

    // 0x569fc02024295704: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t606;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t606;

    // 0x569fc02024295706: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t607;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t607;

    // 0x569fc02024295708: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t608;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t608;

    // 0x569fc0202429570a: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t609;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t609;

    // 0x569fc0202429570c: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t610;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t610;

    // 0x569fc0202429570e: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t611;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t611;

    // 0x569fc02024295710: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t612;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t612;

    // 0x569fc02024295712: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t613;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t613;

    // 0x569fc02024295714: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t614;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t614;

    // 0x569fc02024295716: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t615;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t615;

    // 0x569fc02024295718: add byte ptr [rax], al
    *(uint8_t*)0x6b9b1f3e254e1f18 = t616;
    *(uint8_t*)0x6b9b1f3e254e1f18 = t616;
```
