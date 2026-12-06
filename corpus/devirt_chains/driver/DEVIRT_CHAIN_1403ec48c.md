# Devirtualized pseudocode — chain driver_1403ec48c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ec48c` |
| seed | `0x18d20b263cff0f08` |
| insns_emulated | `3871` |
| expected_insns | `1234` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1208 |
| raw mem_writes | 6343 |
| stmts after lifting | 2559 |
| constant-only writes before fold | 1405 |
| constant-only writes after fold  | 1405 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 807 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259e8
```

## CSE common sub-expressions

```
    t1 = (v2861 + 0x3)
    t2 = (v2996 >> 0x3f)
    t3 = (v3011 >> 0x3f)
    t4 = zext<?>(v3020)
    t5 = zext<?>(v3023)
    t6 = zext<?>(v3031)
    t7 = concat(extract<63:8>(v3032), (extract<7:0>(v3013) ^ extract<7:0>(v3004)))
    t8 = concat(extract<63:8>(v3032), ((extract<7:0>(v3013) ^ extract<7:0>(v3004)) & extract<7:0>(v3023)))
    t9 = (v3050 ^ v3048)
   t10 = (v3052 * v3048)
   t11 = (v3063 >> 0x3c)
   t12 = (v3074 >> 0x20)
   t13 = (v3076 >> (zext<64>(extract<7:0>(v3065)) & 0x3f))
   t14 = concat(extract<63:8>(v3032), (((extract<7:0>(v3013) ^ extract<7:0>(v3004)) & extract<7:0>(v3023)) ^ extract<7:0>(v3004)))
   t15 = (v3083 ^ v3059)
   t16 = (v3097 * v3048)
   t17 = (v3110 ^ v3108)
   t18 = (v3112 * v3108)
   t19 = (v3123 >> 0x3c)
   t20 = (v3132 >> 0x20)
   t21 = (v3134 >> (zext<64>(extract<7:0>(v3125)) & 0x3f))
   t22 = (v3141 ^ v3119)
   t23 = (v3148 * v3108)
   t24 = (v3104 ^ v3155)
   t25 = (v3166 ^ v3159)
   t26 = (v3177 ^ v3175)
   t27 = (v3190 * v3175)
   t28 = (v3201 >> 0x3c)
   t29 = (v3210 >> 0x20)
   t30 = (v3212 >> (zext<64>(extract<7:0>(v3203)) & 0x3f))
   t31 = (v3219 ^ v3197)
   t32 = (v3226 * v3175)
   t33 = (v3233 ^ v3155)
   t34 = (v2994 ^ v3244)
   t35 = (v3246 * v3244)
   t36 = (v3257 >> 0x3c)
   t37 = (v3266 >> 0x20)
   t38 = (v3268 >> (zext<64>(extract<7:0>(v3259)) & 0x3f))
   t39 = (v3282 ^ v3237)
   t40 = (v3284 | v3168)
   t41 = (v3275 ^ v3253)
   t42 = (v3298 * v3244)
   t43 = (v3305 ^ v3155)
   t44 = (v3316 ^ v3309)
   t45 = (v3329 + v2403)
   t46 = (v3385 + v3366)
   t47 = (v3318 | v3291)
   t48 = concat(extract<63:8>(v3032), ~((((extract<7:0>(v3013) ^ extract<7:0>(v3004)) & extract<7:0>(v3023)) ^ extract<7:0>(v3004))))
   t49 = concat(0x0, ((v3420 == 0) ? 0x1 : 0x0))
   t50 = concat(0x0, (((v3420 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3013) ^ extract<7:0>(v3004)) & extract<7:0>(v3023)) ^ extract<7:0>(v3004)))))
   t51 = concat(extract<63:8>(v3013), (extract<7:0>(v3013) ^ (((v3420 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3013) ^ extract<7:0>(v3004)) & extract<7:0>(v3023)) ^ extract<7:0>(v3004))))))
   t52 = concat(extract<63:8>(v3013), ((extract<7:0>(v3013) ^ (((v3420 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3013) ^ extract<7:0>(v3004)) & extract<7:0>(v3023)) ^ extract<7:0>(v3004))))) & extract<7:0>(v3023)))
   t53 = concat(extract<63:8>(v3013), (((extract<7:0>(v3013) ^ (((v3420 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3013) ^ extract<7:0>(v3004)) & extract<7:0>(v3023)) ^ extract<7:0>(v3004))))) & extract<7:0>(v3023)) ^ (((v3420 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3013) ^ extract<7:0>(v3004)) & extract<7:0>(v3023)) ^ extract<7:0>(v3004))))))
   t54 = zext<?>(v3627)
   t55 = (v2986 * v3628)
   t56 = (v3611 + v3630)
   t57 = (v3659 + v3655)
   t58 = (v3743 - v3336)
   t59 = (v3753 + v3745)
   t60 = (v4247 - v3336)
   t61 = (v4249 + v4220)
   t62 = (v4239 * v3628)
   t63 = (v4257 + v4265)
   t64 = (v4269 - v4277)
   t65 = (v4289 + v4281)
   t66 = (v4277 + v3336)
   t67 = (v4299 + v4309)
   t68 = (v5863 * v5871)
   t69 = (v5879 + v5873)
   t70 = (v5887 - v5906)
   t71 = (v5931 + v5923)
   t72 = (v5953 + v5963)
   t73 = (v6011 * v5871)
   t74 = (v6025 + v6019)
   t75 = (v6033 - v6041)
   t76 = (v6053 + v6045)
   t77 = (v6171 ^ v6167)
   t78 = (v6173 * v6167)
   t79 = (v6184 >> 0x3c)
   t80 = (v6193 >> 0x20)
   t81 = (v6195 >> (zext<64>(extract<7:0>(v6186)) & 0x3f))
   t82 = (v6202 ^ v6180)
   t83 = (v6221 * v6167)
   t84 = (v6234 ^ v6232)
   t85 = (v6236 * v6232)
   t86 = (v6247 >> 0x3c)
   t87 = (v6256 >> 0x20)
   t88 = (v6258 >> (zext<64>(extract<7:0>(v6249)) & 0x3f))
   t89 = (v6274 ^ v6272)
   t90 = (v6276 * v6272)
   t91 = (v6287 >> 0x3c)
   t92 = (v6296 >> 0x20)
   t93 = (v6298 >> (zext<64>(extract<7:0>(v6289)) & 0x3f))
   t94 = (v6265 ^ v6243)
   t95 = (v6312 * v6232)
   t96 = (v6305 ^ v6283)
   t97 = (v6323 * v6272)
   t98 = (v6330 ^ v6319)
   t99 = (v6341 ^ v6334)
  t100 = (v6352 ^ v6350)
  t101 = (v6354 * v6350)
  t102 = (v6365 >> 0x3c)
  t103 = (v6374 >> 0x20)
  t104 = (v6376 >> (zext<64>(extract<7:0>(v6367)) & 0x3f))
  t105 = (v6383 ^ v6361)
  t106 = (v6390 * v6350)
  t107 = (v6397 ^ v6319)
  t108 = (v6408 ^ v6401)
  t109 = (v6228 ^ v6319)
  t110 = (v6439 + v6421)
  t111 = (v6410 | v6343)
  t112 = concat(0x0, ((v6461 == 1) ? 0x1 : 0x0))
  t113 = (v6467 ^ v6465)
  t114 = (v6469 * v6465)
  t115 = (v6480 >> 0x3c)
  t116 = (v6489 >> 0x20)
  t117 = (v6491 >> (zext<64>(extract<7:0>(v6482)) & 0x3f))
  t118 = (v6498 ^ v6476)
  t119 = (v6522 * v6465)
  t120 = (v6529 ^ v6319)
  t121 = concat(0x0, ((v6548 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v6554)
  t123 = (v6441 * v6562)
  t124 = (v6648 - v6644)
  t125 = (v6658 + v6644)
  t126 = (v6631 - v6662)
  t127 = (v6678 + v6670)
  t128 = (v6688 + v6662)
  t129 = (v6909 - v6692)
  t130 = (v6692 + v6919)
  t131 = (v7114 - v7112)
  t132 = (v7124 + v7116)
  t133 = concat(extract<63:8>(v7134), (v3626 & 0x1))
  t134 = -(v7112)
  t135 = (v7155 + v7163)
  t136 = (v6692 + v3433)
  t137 = (v7173 + v6919)
  t138 = (v7197 + v7189)
  t139 = zext<?>(v7208)
  t140 = (v7165 * v7209)
  t141 = (v7199 + v7211)
  t142 = -(v7250)
  t143 = (v7306 + v7316)
  t144 = -(v7316)
  t145 = (v7328 * v7360)
  t146 = (v7367 + v7320)
  t147 = (v7392 - v7406)
  t148 = (v7404 - v7406)
  t149 = (v7406 + v6065)
  t150 = (v7418 - v7434)
  t151 = (v7426 + v7434)
  t152 = (v7438 * v7360)
  t153 = (v7446 + v7454)
  t154 = (v7498 | v7215)
  t155 = (v7488 * v7559)
  t156 = (v7574 * v7559)
  t157 = -(v7774)
  t158 = (v7764 - v7774)
  t159 = (v7786 + v7810)
  t160 = (v7802 - v7810)
  t161 = (v7822 * v7360)
  t162 = (v7830 + v7814)
  t163 = (v8163 - v8165)
  t164 = (v8175 + v8165)
  t165 = (v8187 - v8179)
  t166 = (v8197 + v8189)
  t167 = (v8265 * v6555)
  t168 = (v8271 + v8267)
  t169 = (v8267 - v8281)
  t170 = (v8304 + v8296)
  t171 = (v8431 * v8467)
  t172 = (v8459 + v8469)
  t173 = (v8538 * v8528)
  t174 = (v8549 - v8534)
  t175 = (v8565 * v8467)
  t176 = (v8573 + v8557)
  t177 = (v8598 - v8596)
  t178 = (v7516 | v8227)
  t179 = (v8608 * v8600)
  t180 = (v8610 + v8596)
  t181 = -(v8673)
  t182 = (v8663 - v8673)
  t183 = (v8685 + v8711)
  t184 = (v8701 - v8711)
  t185 = (v8723 * v7360)
  t186 = (v8731 + v8715)
  t187 = (v8261 + v8179)
  t188 = (v8762 - v8754)
  t189 = (v8772 + v8764)
  t190 = (v8161 - v8788)
  t191 = (v8788 + v3433)
  t192 = (v8812 + v8804)
  t193 = (v8796 * v8467)
  t194 = (v8814 + v8822)
  t195 = (v8845 * v6555)
  t196 = (v8296 - v8314)
  t197 = (v8859 + v8851)
  t198 = (v8851 - v8869)
  t199 = (v8881 + v8873)
  t200 = (v8895 + v8903)
  t201 = (v8905 * v8467)
  t202 = (v8847 + v2805)
  t203 = (v8917 + v8281)
  t204 = (v8925 + v8314)
  t205 = (v8933 + v8869)
  t206 = (v8949 + v8913)
  t207 = (v8965 + v8957)
  t208 = (v8967 + v7217)
  t209 = (v9151 * v9149)
  t210 = (v9157 >> 0x20)
  t211 = (v9166 >> 0x3c)
  t212 = (v9159 >> (zext<64>(extract<7:0>(v9168)) & 0x3f))
  t213 = (v9175 ^ v9153)
  t214 = (v9184 * v9149)
  t215 = (v9191 ^ v9145)
  t216 = (v9147 << 0x30)
  t217 = (v9202 | v9041)
  t218 = (v9216 * v9195)
  t219 = -(v9218)
  t220 = (v9234 * v9195)
  t221 = (v9240 ^ v9145)
  t222 = (v9242 ^ v9236)
  t223 = (v9256 * v9195)
  t224 = (v9262 - v9258)
  t225 = extract<63:56>(v2048)
  t226 = extract<55:48>(v2048)
  t227 = extract<47:40>(v2048)
  t228 = extract<39:32>(v2048)
  t229 = extract<31:24>(v2048)
  t230 = extract<23:16>(v2048)
  t231 = extract<15:8>(v2048)
  t232 = extract<63:56>(v2050)
  t233 = extract<55:48>(v2050)
  t234 = extract<47:40>(v2050)
  t235 = extract<39:32>(v2050)
  t236 = extract<31:24>(v2050)
  t237 = extract<23:16>(v2050)
  t238 = extract<15:8>(v2050)
  t239 = extract<63:56>(v2054)
  t240 = extract<55:48>(v2054)
  t241 = extract<47:40>(v2054)
  t242 = extract<39:32>(v2054)
  t243 = extract<31:24>(v2054)
  t244 = extract<23:16>(v2054)
  t245 = extract<15:8>(v2054)
  t246 = extract<63:56>(v2058)
  t247 = extract<55:48>(v2058)
  t248 = extract<47:40>(v2058)
  t249 = extract<39:32>(v2058)
  t250 = extract<31:24>(v2058)
  t251 = extract<23:16>(v2058)
  t252 = extract<15:8>(v2058)
  t253 = extract<63:56>(v2056)
  t254 = extract<55:48>(v2056)
  t255 = extract<47:40>(v2056)
  t256 = extract<39:32>(v2056)
  t257 = extract<31:24>(v2056)
  t258 = extract<23:16>(v2056)
  t259 = extract<15:8>(v2056)
  t260 = extract<63:56>(v2051)
  t261 = extract<55:48>(v2051)
  t262 = extract<47:40>(v2051)
  t263 = extract<39:32>(v2051)
  t264 = extract<31:24>(v2051)
  t265 = extract<23:16>(v2051)
  t266 = extract<15:8>(v2051)
  t267 = extract<63:56>(v2053)
  t268 = extract<55:48>(v2053)
  t269 = extract<47:40>(v2053)
  t270 = extract<39:32>(v2053)
  t271 = extract<31:24>(v2053)
  t272 = extract<23:16>(v2053)
  t273 = extract<15:8>(v2053)
  t274 = extract<63:56>(v2055)
  t275 = extract<55:48>(v2055)
  t276 = extract<47:40>(v2055)
  t277 = extract<39:32>(v2055)
  t278 = extract<31:24>(v2055)
  t279 = extract<23:16>(v2055)
  t280 = extract<15:8>(v2055)
  t281 = extract<63:56>(v2057)
  t282 = extract<55:48>(v2057)
  t283 = extract<47:40>(v2057)
  t284 = extract<39:32>(v2057)
  t285 = extract<31:24>(v2057)
  t286 = extract<23:16>(v2057)
  t287 = extract<15:8>(v2057)
  t288 = extract<63:56>(v2403)
  t289 = extract<55:48>(v2403)
  t290 = extract<47:40>(v2403)
  t291 = extract<39:32>(v2403)
  t292 = extract<31:24>(v2403)
  t293 = extract<23:16>(v2403)
  t294 = extract<15:8>(v2403)
  t295 = extract<63:56>(v2059)
  t296 = extract<55:48>(v2059)
  t297 = extract<47:40>(v2059)
  t298 = extract<39:32>(v2059)
  t299 = extract<31:24>(v2059)
  t300 = extract<23:16>(v2059)
  t301 = extract<15:8>(v2059)
  t302 = extract<63:56>(v2049)
  t303 = extract<55:48>(v2049)
  t304 = extract<47:40>(v2049)
  t305 = extract<39:32>(v2049)
  t306 = extract<31:24>(v2049)
  t307 = extract<23:16>(v2049)
  t308 = extract<15:8>(v2049)
  t309 = extract<31:0>(v3013)
  t310 = (v3020 ^ 0xb4184233)
  t311 = extract<63:56>(v2994)
  t312 = extract<55:48>(v2994)
  t313 = extract<47:40>(v2994)
  t314 = extract<39:32>(v2994)
  t315 = extract<31:24>(v2994)
  t316 = extract<23:16>(v2994)
  t317 = extract<15:8>(v2994)
  t318 = extract<63:56>(v3387)
  t319 = extract<55:48>(v3387)
  t320 = extract<47:40>(v3387)
  t321 = extract<39:32>(v3387)
  t322 = extract<31:24>(v3387)
  t323 = extract<23:16>(v3387)
  t324 = extract<15:8>(v3387)
  t325 = extract<63:56>(v3446)
  t326 = extract<55:48>(v3446)
  t327 = extract<47:40>(v3446)
  t328 = extract<39:32>(v3446)
  t329 = extract<31:24>(v3446)
  t330 = extract<23:16>(v3446)
  t331 = extract<15:8>(v3446)
  t332 = extract<63:56>(v3472)
  t333 = extract<55:48>(v3472)
  t334 = extract<47:40>(v3472)
  t335 = extract<39:32>(v3472)
  t336 = extract<31:24>(v3472)
  t337 = extract<23:16>(v3472)
  t338 = extract<15:8>(v3472)
  t339 = extract<63:56>(v3485)
  t340 = extract<55:48>(v3485)
  t341 = extract<47:40>(v3485)
  t342 = extract<39:32>(v3485)
  t343 = extract<31:24>(v3485)
  t344 = extract<23:16>(v3485)
  t345 = extract<15:8>(v3485)
  t346 = extract<63:56>(v3500)
  t347 = extract<55:48>(v3500)
  t348 = extract<47:40>(v3500)
  t349 = extract<39:32>(v3500)
  t350 = extract<31:24>(v3500)
  t351 = extract<23:16>(v3500)
  t352 = extract<15:8>(v3500)
  t353 = extract<63:56>(v3513)
  t354 = extract<55:48>(v3513)
  t355 = extract<47:40>(v3513)
  t356 = extract<39:32>(v3513)
  t357 = extract<31:24>(v3513)
  t358 = extract<23:16>(v3513)
  t359 = extract<15:8>(v3513)
  t360 = extract<63:56>(v3526)
  t361 = extract<55:48>(v3526)
  t362 = extract<47:40>(v3526)
  t363 = extract<39:32>(v3526)
  t364 = extract<31:24>(v3526)
  t365 = extract<23:16>(v3526)
  t366 = extract<15:8>(v3526)
  t367 = (((extract<7:0>(v3013) ^ (((v3420 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3013) ^ extract<7:0>(v3004)) & extract<7:0>(v3023)) ^ extract<7:0>(v3004))))) & extract<7:0>(v3023)) ^ (((v3420 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3013) ^ extract<7:0>(v3004)) & extract<7:0>(v3023)) ^ extract<7:0>(v3004)))))
  t368 = zext<?>(v3626)
  t369 = extract<63:56>(v3628)
  t370 = extract<55:48>(v3628)
  t371 = extract<47:40>(v3628)
  t372 = extract<39:32>(v3628)
  t373 = extract<31:24>(v3627)
  t374 = extract<23:16>(v3627)
  t375 = extract<15:8>(v3627)
  t376 = extract<63:56>(v5967)
  t377 = extract<55:48>(v5967)
  t378 = extract<47:40>(v5967)
  t379 = extract<39:32>(v5967)
  t380 = extract<31:24>(v5967)
  t381 = extract<23:16>(v5967)
  t382 = extract<15:8>(v5967)
  t383 = extract<63:56>(v6421)
  t384 = extract<55:48>(v6421)
  t385 = extract<47:40>(v6421)
  t386 = extract<39:32>(v6421)
  t387 = extract<31:24>(v6421)
  t388 = extract<23:16>(v6421)
  t389 = extract<15:8>(v6421)
  t390 = (v6533 - v6540)
  t391 = (extract<31:0>(v6552) & extract<31:0>(v6463))
  t392 = extract<63:56>(v6555)
  t393 = extract<55:48>(v6555)
  t394 = extract<47:40>(v6555)
  t395 = extract<39:32>(v6555)
  t396 = extract<31:24>(v6554)
  t397 = extract<23:16>(v6554)
  t398 = extract<15:8>(v6554)
  t399 = (v3626 & 0x1)
  t400 = zext<?>(v7207)
  t401 = extract<63:56>(v7217)
  t402 = extract<55:48>(v7217)
  t403 = extract<47:40>(v7217)
  t404 = extract<39:32>(v7217)
  t405 = extract<31:24>(v7217)
  t406 = extract<23:16>(v7217)
  t407 = extract<15:8>(v7217)
  t408 = extract<63:56>(v7215)
  t409 = extract<55:48>(v7215)
  t410 = extract<47:40>(v7215)
  t411 = extract<39:32>(v7215)
  t412 = extract<31:24>(v7208)
  t413 = extract<23:16>(v7208)
  t414 = extract<15:8>(v7208)
  t415 = extract<63:56>(v7371)
  t416 = extract<55:48>(v7371)
  t417 = extract<47:40>(v7371)
  t418 = extract<39:32>(v7371)
  t419 = extract<31:24>(v7371)
  t420 = extract<23:16>(v7371)
  t421 = extract<15:8>(v7371)
  t422 = extract<63:56>(v7360)
  t423 = extract<55:48>(v7360)
  t424 = extract<47:40>(v7360)
  t425 = extract<39:32>(v7360)
  t426 = extract<63:56>(v7516)
  t427 = extract<55:48>(v7516)
  t428 = extract<47:40>(v7516)
  t429 = extract<39:32>(v7516)
  t430 = extract<31:24>(v7516)
  t431 = extract<23:16>(v7516)
  t432 = extract<15:8>(v7516)
  t433 = extract<63:56>(v8009)
  t434 = extract<55:48>(v8009)
  t435 = extract<47:40>(v8009)
  t436 = extract<39:32>(v8009)
  t437 = extract<31:24>(v8009)
  t438 = extract<23:16>(v8009)
  t439 = extract<15:8>(v8009)
  t440 = extract<63:56>(v8022)
  t441 = extract<55:48>(v8022)
  t442 = extract<47:40>(v8022)
  t443 = extract<39:32>(v8022)
  t444 = extract<31:24>(v8022)
  t445 = extract<23:16>(v8022)
  t446 = extract<15:8>(v8022)
  t447 = extract<63:56>(v7469)
  t448 = extract<55:48>(v7469)
  t449 = extract<47:40>(v7469)
  t450 = extract<39:32>(v7469)
  t451 = extract<31:24>(v7469)
  t452 = extract<23:16>(v7469)
  t453 = extract<15:8>(v7469)
  t454 = extract<63:56>(v7627)
  t455 = extract<55:48>(v7627)
  t456 = extract<47:40>(v7627)
  t457 = extract<39:32>(v7627)
  t458 = extract<31:24>(v7627)
  t459 = extract<23:16>(v7627)
  t460 = extract<15:8>(v7627)
  t461 = extract<63:56>(v7586)
  t462 = extract<55:48>(v7586)
  t463 = extract<47:40>(v7586)
  t464 = extract<39:32>(v7586)
  t465 = extract<31:24>(v7586)
  t466 = extract<23:16>(v7586)
  t467 = extract<15:8>(v7586)
  t468 = extract<63:56>(v7834)
  t469 = extract<55:48>(v7834)
  t470 = extract<47:40>(v7834)
  t471 = extract<39:32>(v7834)
  t472 = extract<31:24>(v7834)
  t473 = extract<23:16>(v7834)
  t474 = extract<15:8>(v7834)
  t475 = extract<63:56>((v7516 | v8227))
  t476 = extract<55:48>((v7516 | v8227))
  t477 = extract<47:40>((v7516 | v8227))
  t478 = extract<39:32>((v7516 | v8227))
  t479 = extract<31:24>((v7516 | v8227))
  t480 = extract<23:16>((v7516 | v8227))
  t481 = extract<15:8>((v7516 | v8227))
  t482 = extract<63:56>(v8281)
  t483 = extract<55:48>(v8281)
  t484 = extract<47:40>(v8281)
  t485 = extract<39:32>(v8281)
  t486 = extract<31:24>(v8281)
  t487 = extract<23:16>(v8281)
  t488 = extract<15:8>(v8281)
  t489 = extract<63:56>(v8473)
  t490 = extract<55:48>(v8473)
  t491 = extract<47:40>(v8473)
  t492 = extract<39:32>(v8473)
  t493 = extract<31:24>(v8473)
  t494 = extract<23:16>(v8473)
  t495 = extract<15:8>(v8473)
  t496 = extract<63:56>(v8577)
  t497 = extract<55:48>(v8577)
  t498 = extract<47:40>(v8577)
  t499 = extract<39:32>(v8577)
  t500 = extract<31:24>(v8577)
  t501 = extract<23:16>(v8577)
  t502 = extract<15:8>(v8577)
  t503 = extract<63:56>(v8614)
  t504 = extract<55:48>(v8614)
  t505 = extract<47:40>(v8614)
  t506 = extract<39:32>(v8614)
  t507 = extract<31:24>(v8614)
  t508 = extract<23:16>(v8614)
  t509 = extract<15:8>(v8614)
  t510 = extract<63:56>(v8735)
  t511 = extract<55:48>(v8735)
  t512 = extract<47:40>(v8735)
  t513 = extract<39:32>(v8735)
  t514 = extract<31:24>(v8735)
  t515 = extract<23:16>(v8735)
  t516 = extract<15:8>(v8735)
  t517 = extract<63:56>(v8826)
  t518 = extract<55:48>(v8826)
  t519 = extract<47:40>(v8826)
  t520 = extract<39:32>(v8826)
  t521 = extract<31:24>(v8826)
  t522 = extract<23:16>(v8826)
  t523 = extract<15:8>(v8826)
  t524 = extract<63:56>(v9023)
  t525 = extract<55:48>(v9023)
  t526 = extract<47:40>(v9023)
  t527 = extract<39:32>(v9023)
  t528 = extract<31:24>(v9023)
  t529 = extract<23:16>(v9023)
  t530 = extract<15:8>(v9023)
  t531 = extract<63:56>(v9031)
  t532 = extract<55:48>(v9031)
  t533 = extract<47:40>(v9031)
  t534 = extract<39:32>(v9031)
  t535 = extract<31:24>(v9031)
  t536 = extract<23:16>(v9031)
  t537 = extract<15:8>(v9031)
  t538 = extract<63:56>(v9063)
  t539 = extract<55:48>(v9063)
  t540 = extract<47:40>(v9063)
  t541 = extract<39:32>(v9063)
  t542 = extract<31:24>(v9063)
  t543 = extract<23:16>(v9063)
  t544 = extract<15:8>(v9063)
  t545 = extract<63:56>(v9061)
  t546 = extract<55:48>(v9061)
  t547 = extract<47:40>(v9061)
  t548 = extract<39:32>(v9061)
  t549 = extract<31:24>(v9061)
  t550 = extract<23:16>(v9061)
  t551 = extract<15:8>(v9061)
  t552 = extract<7:0>(v9209)
  t553 = (0x2 * extract<7:0>(v9209))
  t554 = (0x3 * extract<7:0>(v9209))
  t555 = (0x4 * extract<7:0>(v9209))
  t556 = (0x5 * extract<7:0>(v9209))
  t557 = (0x6 * extract<7:0>(v9209))
  t558 = (0x7 * extract<7:0>(v9209))
  t559 = (0x8 * extract<7:0>(v9209))
  t560 = (0x9 * extract<7:0>(v9209))
  t561 = (0xa * extract<7:0>(v9209))
  t562 = (0xb * extract<7:0>(v9209))
  t563 = (0xc * extract<7:0>(v9209))
  t564 = (0xd * extract<7:0>(v9209))
  t565 = (0xe * extract<7:0>(v9209))
  t566 = (0xf * extract<7:0>(v9209))
  t567 = (0x10 * extract<7:0>(v9209))
  t568 = (0x11 * extract<7:0>(v9209))
  t569 = (0x12 * extract<7:0>(v9209))
  t570 = (0x13 * extract<7:0>(v9209))
  t571 = (0x14 * extract<7:0>(v9209))
  t572 = (0x15 * extract<7:0>(v9209))
  t573 = (0x16 * extract<7:0>(v9209))
  t574 = (0x17 * extract<7:0>(v9209))
  t575 = (0x18 * extract<7:0>(v9209))
  t576 = (0x19 * extract<7:0>(v9209))
  t577 = (0x1a * extract<7:0>(v9209))
  t578 = (0x1b * extract<7:0>(v9209))
  t579 = (0x1c * extract<7:0>(v9209))
  t580 = (0x1d * extract<7:0>(v9209))
  t581 = (0x1e * extract<7:0>(v9209))
  t582 = (0x1f * extract<7:0>(v9209))
  t583 = (0x20 * extract<7:0>(v9209))
  t584 = (0x21 * extract<7:0>(v9209))
  t585 = (0x22 * extract<7:0>(v9209))
  t586 = (0x23 * extract<7:0>(v9209))
  t587 = (0x24 * extract<7:0>(v9209))
  t588 = (0x25 * extract<7:0>(v9209))
  t589 = (0x26 * extract<7:0>(v9209))
  t590 = (0x27 * extract<7:0>(v9209))
  t591 = (0x28 * extract<7:0>(v9209))
  t592 = (0x29 * extract<7:0>(v9209))
  t593 = (0x2a * extract<7:0>(v9209))
  t594 = (0x2b * extract<7:0>(v9209))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410fd0fc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14258011f: mov rbp, rsp
    rbp = v2770;

    // 0x142580129: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142580135: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142580141: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142580168: mov r9, rcx
    r9 = v2846;

    // 0x14258016f: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x142580195: imul rcx, r9
    rcx = v2894;

    // 0x1425801a9: mov r9, r10
    r9 = v2818;

    // 0x1425801d5: mov rdx, rdi
    rdx = v2861;

    // 0x1425801d8: add rdi, 3
    rdi = t1;

    // 0x1425801dc: shr rdi, 0x3f
    rdi = t2;

    // 0x1425801e0: mov r11, rdx
    r11 = v2994;

    // 0x1425801e3: shr r11, 0x3f
    r11 = t3;

    // 0x1425801e7: mov ebx, r11d
    rbx = t4;

    // 0x1425801ea: xor ebx, r9d
    rbx = t5;

    // 0x1425801ed: mov r14d, r11d
    r14 = t6;

    // 0x1425801f0: xor r14b, dil
    r14 = t7;

    // 0x1425801f3: and r14b, bl
    r14 = t8;

    // 0x142580200: mov r13, rdx
    r13 = v2994;

    // 0x142580203: xor r13, r15
    r13 = t9;

    // 0x142580206: imul r13, r15
    r13 = t10;

    // 0x14258020a: mov rcx, r13
    rcx = v3059;

    // 0x14258020d: shr rcx, 0x3c
    rcx = t11;

    // 0x142580211: mov r9, r12
    r9 = v2673;

    // 0x142580214: mov r12, r13
    r12 = v3059;

    // 0x142580217: shr r12, 0x20
    r12 = t12;

    // 0x14258021b: shr r12, cl
    r12 = t13;

    // 0x14258021e: xor r14b, dil
    r14 = t14;

    // 0x142580221: xor r12, r13
    r12 = t15;

    // 0x142580224: imul r12, r15
    r12 = t16;

    // 0x142580232: mov r13, rdx
    r13 = v2994;

    // 0x142580235: xor r13, r15
    r13 = t17;

    // 0x142580238: imul r13, r15
    r13 = t18;

    // 0x14258023c: mov rcx, r13
    rcx = v3119;

    // 0x14258023f: shr rcx, 0x3c
    rcx = t19;

    // 0x142580243: mov rdi, r13
    rdi = v3119;

    // 0x142580246: shr rdi, 0x20
    rdi = t20;

    // 0x14258024a: shr rdi, cl
    rdi = t21;

    // 0x14258024d: xor rdi, r13
    rdi = t22;

    // 0x142580250: imul rdi, r15
    rdi = t23;

    // 0x142580254: xor r12, rdi
    r12 = t24;

    // 0x142580261: xor r15, r12
    r15 = t25;

    // 0x14258026e: mov rax, rdx
    rax = v2994;

    // 0x142580278: xor rax, r13
    rax = t26;

    // 0x14258027b: imul rax, r13
    rax = t27;

    // 0x14258027f: mov rcx, rax
    rcx = v3197;

    // 0x142580282: shr rcx, 0x3c
    rcx = t28;

    // 0x142580286: mov r12, rax
    r12 = v3197;

    // 0x142580289: shr r12, 0x20
    r12 = t29;

    // 0x14258028d: shr r12, cl
    r12 = t30;

    // 0x142580290: xor r12, rax
    r12 = t31;

    // 0x142580293: imul r12, r13
    r12 = t32;

    // 0x142580297: xor r12, rdi
    r12 = t33;

    // 0x1425802a4: xor rdx, rsi
    rdx = t34;

    // 0x1425802a7: imul rdx, rsi
    rdx = t35;

    // 0x1425802ab: mov rcx, rdx
    rcx = v3253;

    // 0x1425802ae: shr rcx, 0x3c
    rcx = t36;

    // 0x1425802b2: mov r13, rdx
    r13 = v3253;

    // 0x1425802b5: shr r13, 0x20
    r13 = t37;

    // 0x1425802b9: shr r13, cl
    r13 = t38;

    // 0x1425802c6: xor rcx, r12
    rcx = t39;

    // 0x1425802c9: or rcx, r15
    rcx = t40;

    // 0x1425802cc: xor r13, rdx
    r13 = t41;

    // 0x1425802cf: imul r13, rsi
    r13 = t42;

    // 0x1425802d3: xor r13, rdi
    r13 = t43;

    // 0x1425802e0: xor rdx, r13
    rdx = t44;

    // 0x1425802ed: mov r13, qword ptr [rbp - 0x38]
    r13 = v2818;

    // 0x1425802f4: add rdi, qword ptr [r9 + 0x150]
    rdi = t45;

    // 0x142580320: mov rax, qword ptr [r9 + 0x30]
    rax = v2050;

    // 0x142580324: add rax, r15
    rax = t46;

    // 0x14258033b: or rdx, rcx
    rdx = t47;

    // 0x142580345: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x14258034f: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x142580362: mov rcx, qword ptr [r9 + 0x88]
    rcx = v2058;

    // 0x142580370: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x14258037e: mov rsi, qword ptr [r9 + 0xf0]
    rsi = v2406;

    // 0x142580385: mov rcx, qword ptr [r9 + 0xf8]
    rcx = v2053;

    // 0x142580393: mov rcx, qword ptr [r9 + 0x100]
    rcx = v2055;

    // 0x1425803a1: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x1425803c4: not r14b
    r14 = t48;

    // 0x1425803c7: setne cl
    rcx = t49;

    // 0x1425803ca: and cl, r14b
    rcx = t50;

    // 0x1425803cd: xor r11b, cl
    r11 = t51;

    // 0x1425803d0: and r11b, bl
    r11 = t52;

    // 0x1425803d3: mov r15, qword ptr [rbp - 0x68]
    r15 = v2805;

    // 0x1425803d7: mov rdx, r15
    rdx = v3579;

    // 0x1425803da: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2792;

    // 0x1425803f5: xor r11b, cl
    r11 = t53;

    // 0x1425803f8: movzx r12d, r11b
    r12 = t54;

    // 0x1425803fc: imul r10, r12
    r10 = t55;

    // 0x142580404: add r8, r10
    r8 = t56;

    // 0x142580407: mov r9, qword ptr [rbp - 0x20]
    r9 = v2846;

    // 0x14258040b: imul r8, r9
    r8 = v3645;

    // 0x142580412: add rax, r8
    rax = t57;

    // 0x142580437: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2865;

    // 0x14258044b: imul rdx, r9
    rdx = v3711;

    // 0x142580469: sub rax, rdi
    rax = t58;

    // 0x142580476: add r14, rax
    r14 = t59;

    // 0x14258047e: mov r11, rsi
    r11 = v3498;

    // 0x1425804c6: mov r10, r11
    r10 = v3882;

    // 0x1425804c9: xor r10, r9
    r10 = v3889;

    // 0x1425804d0: mov rcx, r10
    rcx = v3900;

    // 0x1425804d7: mov r8, r10
    r8 = v3900;

    // 0x1425804eb: mov rdx, r11
    rdx = v3882;

    // 0x1425804ee: xor rdx, rax
    rdx = v3929;

    // 0x1425804f5: mov rcx, rdx
    rcx = v3940;

    // 0x1425804fc: mov rsi, rdx
    rsi = v3940;

    // 0x142580517: mov r9, rsi
    r9 = v3987;

    // 0x142580527: mov rsi, rax
    rsi = v4002;

    // 0x14258053b: mov rdx, r11
    rdx = v3882;

    // 0x14258053e: xor rdx, rax
    rdx = v4022;

    // 0x142580545: mov rcx, rdx
    rcx = v4033;

    // 0x14258054c: mov r8, rdx
    r8 = v4033;

    // 0x14258057a: or rax, rsi
    rax = v4009;

    // 0x14258058a: mov rdx, r11
    rdx = v3882;

    // 0x14258058d: xor rdx, rax
    rdx = v4127;

    // 0x142580594: mov rcx, rdx
    rcx = v4138;

    // 0x14258059b: mov r8, rdx
    r8 = v4138;

    // 0x1425805cd: mov rsi, rax
    rsi = v4209;

    // 0x1425805dd: mov rdx, qword ptr [rbp - 8]
    rdx = v2957;

    // 0x1425805f1: mov rdx, r15
    rdx = v3579;

    // 0x1425805f4: sub rdx, rdi
    rdx = t60;

    // 0x1425805f7: add rdx, rax
    rdx = t61;

    // 0x1425805fa: imul rcx, r12
    rcx = t62;

    // 0x1425805fe: add rdx, rcx
    rdx = t63;

    // 0x142580601: imul r14, rsi
    r14 = v3755;

    // 0x142580605: sub rdx, r14
    rdx = t64;

    // 0x142580612: add rax, rdx
    rax = t65;

    // 0x142580615: add r14, rdi
    r14 = t66;

    // 0x142580618: mov r12, qword ptr [rbp - 0x20]
    r12 = v2846;

    // 0x14258061c: imul rax, r12
    rax = v4291;

    // 0x142580620: add r14, rax
    r14 = t67;

    // 0x142580630: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2792;

    // 0x14258064f: mov r8, rdx
    r8 = v4334;

    // 0x142580652: mov rdx, rsi
    rdx = v4216;

    // 0x14258065c: imul rcx, rsi
    rcx = v4352;

    // 0x142580660: mov r9, qword ptr [rbp - 0x18]
    r9 = v2865;

    // 0x142580670: imul rax, r12
    rax = v4383;

    // 0x14258069c: imul rcx, rdx
    rcx = v4438;

    // 0x1425806a9: imul rax, r12
    rax = v4463;

    // 0x1425806c5: mov rax, r8
    rax = v4354;

    // 0x1425806d5: mov r15, qword ptr [rbp - 0x90]
    r15 = v3677;

    // 0x1425806dc: mov r10, r15
    r10 = v4542;

    // 0x1425806df: xor r10, r8
    r10 = v4540;

    // 0x1425806e6: mov rcx, r10
    rcx = v4553;

    // 0x1425806ed: mov rdi, r10
    rdi = v4553;

    // 0x142580715: mov r8, r15
    r8 = v4542;

    // 0x142580718: xor r8, rax
    r8 = v4603;

    // 0x14258071f: mov rcx, r8
    rcx = v4614;

    // 0x142580726: mov r10, r8
    r10 = v4614;

    // 0x142580751: mov r10, r15
    r10 = v4542;

    // 0x142580754: mov rdx, r15
    rdx = v4542;

    // 0x142580757: xor r10, r8
    r10 = v4670;

    // 0x14258075e: mov rcx, r10
    rcx = v4683;

    // 0x142580765: mov r15, r10
    r15 = v4683;

    // 0x142580789: or rcx, rax
    rcx = v4663;

    // 0x1425807a1: mov r8, rdx
    r8 = v4674;

    // 0x1425807a4: xor r8, rax
    r8 = v4764;

    // 0x1425807ab: mov rcx, r8
    rcx = v4775;

    // 0x1425807b2: mov r10, r8
    r10 = v4775;

    // 0x1425807f6: mov rax, rdi
    rax = v4841;

    // 0x1425807f9: mov r10, rdi
    r10 = v4841;

    // 0x1425807fc: xor rax, r8
    rax = v4854;

    // 0x142580803: mov rcx, rax
    rcx = v4867;

    // 0x14258080a: mov rdi, rax
    rdi = v4867;

    // 0x142580821: mov r14, r10
    r14 = v4858;

    // 0x142580824: mov r13, r10
    r13 = v4858;

    // 0x142580827: xor r14, rax
    r14 = v4903;

    // 0x14258082e: mov rcx, r14
    rcx = v4916;

    // 0x142580835: mov r10, r14
    r10 = v4916;

    // 0x142580857: mov r8, r13
    r8 = v4907;

    // 0x14258085e: xor r8, rax
    r8 = v4967;

    // 0x142580865: mov rcx, r8
    rcx = v4989;

    // 0x14258086c: mov r14, r8
    r14 = v4989;

    // 0x1425808a3: or rax, rcx
    rax = v5020;

    // 0x1425808bb: mov r8, r13
    r8 = v4907;

    // 0x1425808be: xor r8, rax
    r8 = v5088;

    // 0x1425808c5: mov rcx, r8
    rcx = v5099;

    // 0x1425808cc: mov r10, r8
    r10 = v5099;

    // 0x142580902: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3541;

    // 0x142580909: mov rax, rdi
    rax = v5176;

    // 0x14258090c: xor rax, r10
    rax = v5174;

    // 0x142580913: mov rcx, rax
    rcx = v5187;

    // 0x14258091a: mov r8, rax
    r8 = v5187;

    // 0x142580931: mov r15, rdi
    r15 = v5176;

    // 0x142580934: mov rdx, rdi
    rdx = v5176;

    // 0x142580937: xor r15, rax
    r15 = v5223;

    // 0x14258093e: mov rcx, r15
    rcx = v5236;

    // 0x142580945: mov rdi, r15
    rdi = v5236;

    // 0x142580967: mov r10, rdx
    r10 = v5227;

    // 0x14258096a: xor r10, rax
    r10 = v5287;

    // 0x142580971: mov rcx, r10
    rcx = v5298;

    // 0x142580978: mov r15, r10
    r15 = v5298;

    // 0x1425809af: or rax, rcx
    rax = v5329;

    // 0x1425809c7: mov r10, rdx
    r10 = v5227;

    // 0x1425809ca: mov r12, rdx
    r12 = v5227;

    // 0x1425809cd: xor r10, rax
    r10 = v5397;

    // 0x1425809d4: mov rcx, r10
    rcx = v5410;

    // 0x1425809db: mov r15, r10
    r15 = v5410;

    // 0x1425809e2: shr r15, cl
    r15 = v5425;

    // 0x142580a18: mov r10, rcx
    r10 = v5487;

    // 0x142580a1b: mov r15, rcx
    r15 = v5487;

    // 0x142580a1e: xor r10, rax
    r10 = v5489;

    // 0x142580a25: mov rcx, r10
    rcx = v5502;

    // 0x142580a2c: mov rdi, r10
    rdi = v5502;

    // 0x142580a55: mov rbx, r15
    rbx = v5493;

    // 0x142580a58: xor rbx, rax
    rbx = v5555;

    // 0x142580a5f: mov rcx, rbx
    rcx = v5566;

    // 0x142580a66: mov r10, rbx
    r10 = v5566;

    // 0x142580a84: mov rbx, r15
    rbx = v5493;

    // 0x142580a87: mov r12, r15
    r12 = v5493;

    // 0x142580a91: xor rbx, rax
    rbx = v5613;

    // 0x142580a98: mov rcx, rbx
    rcx = v5637;

    // 0x142580a9f: mov r15, rbx
    r15 = v5637;

    // 0x142580ad5: or rax, rcx
    rax = v5668;

    // 0x142580ae6: xor r12, rax
    r12 = v5727;

    // 0x142580aed: mov rcx, r12
    rcx = v5736;

    // 0x142580af4: mov r15, r12
    r15 = v5736;

    // 0x142580b28: mov rdx, rax
    rdx = v5818;

    // 0x142580b39: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2818;

    // 0x142580b40: mov r14, qword ptr [rbp - 0x50]
    r14 = v4354;

    // 0x142580b44: mov rcx, r14
    rcx = v5849;

    // 0x142580b57: mov r15, qword ptr [rbp - 0x48]
    r15 = v3628;

    // 0x142580b5b: imul rdi, r15
    rdi = t68;

    // 0x142580b5f: mov r8, qword ptr [rbp - 8]
    r8 = v4512;

    // 0x142580b66: add rax, rdi
    rax = t69;

    // 0x142580b69: mov r12, qword ptr [rbp - 0x98]
    r12 = v4216;

    // 0x142580b70: mov rcx, r12
    rcx = v5895;

    // 0x142580b76: imul r9, rcx
    r9 = v4584;

    // 0x142580b7a: mov rsi, rcx
    rsi = v5899;

    // 0x142580b84: sub rax, r9
    rax = t70;

    // 0x142580b91: add rcx, rax
    rcx = t71;

    // 0x142580b94: mov rax, r8
    rax = v5877;

    // 0x142580b97: mov r8, qword ptr [rbp - 0x10]
    r8 = v2792;

    // 0x142580ba1: mov r9, qword ptr [rbp - 0x20]
    r9 = v2846;

    // 0x142580ba5: imul rcx, r9
    rcx = v5933;

    // 0x142580ba9: add rax, rcx
    rax = t72;

    // 0x142580bbd: mov rax, qword ptr [rbp - 0xb8]
    rax = v3366;

    // 0x142580bc4: mov rdi, r14
    rdi = v5849;

    // 0x142580bdb: imul rax, r15
    rax = t73;

    // 0x142580bdf: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3346;

    // 0x142580be6: add rcx, rax
    rcx = t74;

    // 0x142580be9: imul rdx, rsi
    rdx = v5999;

    // 0x142580bed: sub rcx, rdx
    rcx = t75;

    // 0x142580bfa: add r13, rcx
    r13 = t76;

    // 0x142580c11: mov rax, r8
    rax = v5943;

    // 0x142580c63: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3472;

    // 0x142580c6a: mov r8, rsi
    r8 = v6169;

    // 0x142580c6d: xor r8, rdx
    r8 = t77;

    // 0x142580c70: imul r8, rdx
    r8 = t78;

    // 0x142580c74: mov rcx, r8
    rcx = v6180;

    // 0x142580c77: shr rcx, 0x3c
    rcx = t79;

    // 0x142580c7b: mov rbx, r8
    rbx = v6180;

    // 0x142580c7e: shr rbx, 0x20
    rbx = t80;

    // 0x142580c82: shr rbx, cl
    rbx = t81;

    // 0x142580c85: imul rdi, r9
    rdi = v6141;

    // 0x142580c8c: xor rbx, r8
    rbx = t82;

    // 0x142580c8f: imul rbx, rdx
    rbx = t83;

    // 0x142580c9d: mov r8, rsi
    r8 = v6169;

    // 0x142580ca0: xor r8, rdi
    r8 = t84;

    // 0x142580ca3: imul r8, rdi
    r8 = t85;

    // 0x142580ca7: mov rcx, r8
    rcx = v6243;

    // 0x142580caa: shr rcx, 0x3c
    rcx = t86;

    // 0x142580cae: mov rdx, r8
    rdx = v6243;

    // 0x142580cb1: shr rdx, 0x20
    rdx = t87;

    // 0x142580cb5: shr rdx, cl
    rdx = t88;

    // 0x142580cc2: mov rax, rsi
    rax = v6169;

    // 0x142580cc5: xor rax, r10
    rax = t89;

    // 0x142580cc8: imul rax, r10
    rax = t90;

    // 0x142580ccc: mov rcx, rax
    rcx = v6283;

    // 0x142580ccf: shr rcx, 0x3c
    rcx = t91;

    // 0x142580cd3: mov r14, rax
    r14 = v6283;

    // 0x142580cd6: shr r14, 0x20
    r14 = t92;

    // 0x142580cda: shr r14, cl
    r14 = t93;

    // 0x142580cdd: xor rdx, r8
    rdx = t94;

    // 0x142580ce0: imul rdx, rdi
    rdx = t95;

    // 0x142580ce4: xor r14, rax
    r14 = t96;

    // 0x142580ce7: imul r14, r10
    r14 = t97;

    // 0x142580ceb: xor r14, rdx
    r14 = t98;

    // 0x142580cf8: xor r10, r14
    r10 = t99;

    // 0x142580d05: mov rdi, rsi
    rdi = v6169;

    // 0x142580d08: xor rdi, rax
    rdi = t100;

    // 0x142580d0b: imul rdi, rax
    rdi = t101;

    // 0x142580d0f: mov rcx, rdi
    rcx = v6361;

    // 0x142580d12: shr rcx, 0x3c
    rcx = t102;

    // 0x142580d16: mov r8, rdi
    r8 = v6361;

    // 0x142580d19: shr r8, 0x20
    r8 = t103;

    // 0x142580d1d: shr r8, cl
    r8 = t104;

    // 0x142580d20: xor r8, rdi
    r8 = t105;

    // 0x142580d23: imul r8, rax
    r8 = t106;

    // 0x142580d27: xor r8, rdx
    r8 = t107;

    // 0x142580d34: xor rax, r8
    rax = t108;

    // 0x142580d37: imul r13, r9
    r13 = v6055;

    // 0x142580d3b: xor rbx, rdx
    rbx = t109;

    // 0x142580d4f: add r8, rbx
    r8 = t110;

    // 0x142580d54: or rax, r10
    rax = t111;

    // 0x142580d57: sete dil
    rdi = t112;

    // 0x142580d65: mov r10, rsi
    r10 = v6169;

    // 0x142580d68: xor r10, rax
    r10 = t113;

    // 0x142580d6b: imul r10, rax
    r10 = t114;

    // 0x142580d6f: mov rcx, r10
    rcx = v6476;

    // 0x142580d72: shr rcx, 0x3c
    rcx = t115;

    // 0x142580d76: mov r14, r10
    r14 = v6476;

    // 0x142580d79: shr r14, 0x20
    r14 = t116;

    // 0x142580d7d: shr r14, cl
    r14 = t117;

    // 0x142580d8a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3677;

    // 0x142580d91: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4491;

    // 0x142580d99: xor r14, r10
    r14 = t118;

    // 0x142580d9c: imul r14, rax
    r14 = t119;

    // 0x142580da0: xor r14, rdx
    r14 = t120;

    // 0x142580db5: sete al
    rax = t121;

    // 0x142580db8: and eax, edi
    rax = t122;

    // 0x142580dba: mov rdx, rax
    rdx = v6555;

    // 0x142580dcb: xor r11, rax
    r11 = v6575;

    // 0x142580dd2: mov rcx, r11
    rcx = v6584;

    // 0x142580dd9: mov rsi, r11
    rsi = v6584;

    // 0x142580dee: mov rcx, rsi
    rcx = v6624;

    // 0x142580df5: imul r8, rdx
    r8 = t123;

    // 0x142580e03: sub rax, r8
    rax = t124;

    // 0x142580e06: imul rax, qword ptr [rbp - 0x18]
    rax = v6650;

    // 0x142580e0b: add rax, r8
    rax = t125;

    // 0x142580e0e: sub rcx, rax
    rcx = t126;

    // 0x142580e1b: add r14, rcx
    r14 = t127;

    // 0x142580e1e: imul r14, r12
    r14 = v6680;

    // 0x142580e22: add r14, rax
    r14 = t128;

    // 0x142580e2f: mov rax, rbx
    rax = v6507;

    // 0x142580e32: xor rax, rdx
    rax = v6700;

    // 0x142580e39: mov rcx, rax
    rcx = v6711;

    // 0x142580e40: mov rsi, rax
    rsi = v6711;

    // 0x142580e57: mov r10, rbx
    r10 = v6507;

    // 0x142580e5a: xor r10, rax
    r10 = v6747;

    // 0x142580e61: mov rcx, r10
    rcx = v6758;

    // 0x142580e68: mov r8, r10
    r8 = v6758;

    // 0x142580e8a: mov rdx, rbx
    rdx = v6507;

    // 0x142580e8d: xor rdx, rax
    rdx = v6809;

    // 0x142580e94: mov rcx, rdx
    rcx = v6820;

    // 0x142580e9b: mov r10, rdx
    r10 = v6820;

    // 0x142580ec9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2818;

    // 0x142580ecf: mov r12, r9
    r12 = v5961;

    // 0x142580ee3: sub r8, r14
    r8 = t129;

    // 0x142580ee6: imul r8, rdx
    r8 = v6911;

    // 0x142580ef7: mov rcx, qword ptr [rbp - 8]
    rcx = v5967;

    // 0x142580f0d: mov r10, rbx
    r10 = v6507;

    // 0x142580f10: xor r10, rax
    r10 = v6938;

    // 0x142580f17: mov rcx, r10
    rcx = v6949;

    // 0x142580f1e: mov r11, r10
    r11 = v6949;

    // 0x142580f28: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6094;

    // 0x142580f3b: mov r10, r12
    r10 = v6889;

    // 0x142580f5c: mov r11, rcx
    r11 = v7034;

    // 0x142580f69: mov r9, rbx
    r9 = v6507;

    // 0x142580f6c: xor r9, rax
    r9 = v7043;

    // 0x142580f73: mov rcx, r9
    rcx = v7054;

    // 0x142580f7a: mov r15, r9
    r15 = v7054;

    // 0x142580f95: lea rax, [r14 + r8]
    rax = t130;

    // 0x142580f99: mov rcx, r15
    rcx = v7094;

    // 0x142580f9c: sub rcx, rax
    rcx = t131;

    // 0x142580fa9: add rsi, rcx
    rsi = t132;

    // 0x142580fac: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3628;

    // 0x142580fb0: and cl, r10b
    rcx = t133;

    // 0x142580fb7: neg rax
    rax = t134;

    // 0x142580fba: sub rax, rsi
    rax = v7147;

    // 0x142580fc7: add rax, r9
    rax = t135;

    // 0x142580fca: add r14, qword ptr [rbp - 0xc0]
    r14 = t136;

    // 0x142580fd1: add r14, r8
    r14 = t137;

    // 0x142580fd4: add r14, rsi
    r14 = v7181;

    // 0x142580fe1: add rsi, r14
    rsi = t138;

    // 0x142580fe4: movzx ecx, cl
    rcx = t139;

    // 0x142580fe7: imul rax, rcx
    rax = t140;

    // 0x142580feb: mov r9, rcx
    r9 = v7209;

    // 0x142580fee: add rsi, rax
    rsi = t141;

    // 0x142580ff5: mov r15, qword ptr [rbp - 0x30]
    r15 = v3446;

    // 0x142580ff9: sub r15, rdx
    r15 = v7236;

    // 0x142580ffc: mov r8, qword ptr [rbp - 0x88]
    r8 = v5899;

    // 0x142581003: mov rax, r8
    rax = v7246;

    // 0x142581006: imul rax, r15
    rax = v7238;

    // 0x142581012: mov rsi, rbx
    rsi = v6507;

    // 0x142581018: sub rsi, rdx
    rsi = v7273;

    // 0x14258101b: sub rsi, rax
    rsi = t142;

    // 0x14258101e: mov rdi, r15
    rdi = v7238;

    // 0x142581024: add rax, rdx
    rax = v7250;

    // 0x142581027: mov r15, qword ptr [rbp - 0x28]
    r15 = v6891;

    // 0x14258102b: imul rsi, r15
    rsi = v7288;

    // 0x14258102f: add rax, rsi
    rax = t143;

    // 0x142581032: sub rdi, rsi
    rdi = t144;

    // 0x142581035: mov r12, r9
    r12 = v7215;

    // 0x142581040: or r12, r11
    r12 = v7336;

    // 0x142581043: imul rdi, r12
    rdi = t145;

    // 0x142581047: add rdi, rax
    rdi = t146;

    // 0x14258104e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3366;

    // 0x142581055: add rcx, rdx
    rcx = v7390;

    // 0x142581058: mov rdi, r8
    rdi = v7246;

    // 0x14258105b: mov r13, r8
    r13 = v7246;

    // 0x14258105e: mov rax, qword ptr [rbp - 0x118]
    rax = v3387;

    // 0x142581065: imul rdi, rax
    rdi = v7404;

    // 0x142581069: sub rcx, rdi
    rcx = t147;

    // 0x14258106c: sub rax, rdi
    rax = t148;

    // 0x14258106f: add rdi, qword ptr [rbp - 0xd8]
    rdi = t149;

    // 0x142581076: imul rcx, r15
    rcx = v7410;

    // 0x14258107a: sub rax, rcx
    rax = t150;

    // 0x14258107d: add rdi, rcx
    rdi = t151;

    // 0x142581080: imul rax, r12
    rax = t152;

    // 0x14258108b: add rdi, rax
    rdi = t153;

    // 0x14258108e: mov rax, qword ptr [rbp - 0x100]
    rax = v4187;

    // 0x142581095: or rax, qword ptr [rbp - 0x108]
    rax = v4002;

    // 0x14258109c: mov r10, qword ptr [rbp - 0x120]
    r10 = v3459;

    // 0x1425810a3: sub r10, rbx
    r10 = v7486;

    // 0x1425810a6: mov rcx, r11
    rcx = v7041;

    // 0x1425810a9: or rcx, r15
    rcx = v7314;

    // 0x1425810b0: or rcx, r9
    rcx = t154;

    // 0x1425810b3: mov rdx, rcx
    rdx = v7516;

    // 0x1425810bc: or rax, qword ptr [rbp - 0x110]
    rax = v4093;

    // 0x1425810c9: or rcx, rdx
    rcx = v7523;

    // 0x1425810cc: imul r10, rcx
    r10 = t155;

    // 0x1425810d0: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3472;

    // 0x1425810d7: mov rax, qword ptr [rbp - 0xa0]
    rax = v3541;

    // 0x1425810de: sub r11, rax
    r11 = v7570;

    // 0x1425810e1: imul r11, rcx
    r11 = t156;

    // 0x1425810e5: add r11, rax
    r11 = v7582;

    // 0x1425810f2: mov rax, qword ptr [rbp - 0x58]
    rax = v4907;

    // 0x1425810f6: mov rcx, rax
    rcx = v7596;

    // 0x1425810f9: or rcx, rdx
    rcx = v7594;

    // 0x1425810fc: add rdx, rax
    rdx = v7594;

    // 0x1425810ff: mov r9, rax
    r9 = v7596;

    // 0x142581102: mov rsi, rdx
    rsi = v7607;

    // 0x142581108: add r10, rbx
    r10 = v7566;

    // 0x142581130: or rcx, rdx
    rcx = v7668;

    // 0x142581159: or rdx, rsi
    rdx = v7748;

    // 0x14258115c: mov r14, qword ptr [rbp - 0x128]
    r14 = v3485;

    // 0x142581163: sub r14, rcx
    r14 = v7762;

    // 0x142581166: mov rsi, r13
    rsi = v7402;

    // 0x142581169: imul rsi, r14
    rsi = v7764;

    // 0x14258116d: sub rdx, rcx
    rdx = v7755;

    // 0x142581170: add rcx, rsi
    rcx = v7774;

    // 0x142581173: sub rdx, rsi
    rdx = t157;

    // 0x142581176: sub r14, rsi
    r14 = t158;

    // 0x142581179: imul rdx, r15
    rdx = v7794;

    // 0x14258117d: add rcx, rdx
    rcx = t159;

    // 0x142581180: sub r14, rdx
    r14 = t160;

    // 0x142581183: imul r14, r12
    r14 = t161;

    // 0x142581187: add r14, rcx
    r14 = t162;

    // 0x14258118a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5474;

    // 0x1425811b2: mov rax, r8
    rax = v7844;

    // 0x1425811f7: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3072;

    // 0x1425811fe: mov r8, qword ptr [rbp - 0x10]
    r8 = v7217;

    // 0x142581205: mov r8, qword ptr [rbp - 0x30]
    r8 = v7371;

    // 0x142581223: mov r10, rcx
    r10 = v8007;

    // 0x142581230: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3498;

    // 0x142581237: mov rax, rcx
    rax = v8103;

    // 0x142581244: or rdi, rax
    rdi = v8114;

    // 0x142581251: imul rdi, rax
    rdi = v8123;

    // 0x142581265: mov r14, qword ptr [rbp - 0x18]
    r14 = v5818;

    // 0x142581269: imul rdi, r14
    rdi = v8139;

    // 0x14258127a: mov r11, r13
    r11 = v8161;

    // 0x14258127d: mov rax, qword ptr [rbp - 0xe8]
    rax = v6421;

    // 0x142581284: sub r11, rax
    r11 = t163;

    // 0x142581287: imul r11, r14
    r11 = v8167;

    // 0x14258128b: add r11, rax
    r11 = t164;

    // 0x14258128e: mov rax, qword ptr [rbp - 0x60]
    rax = v6624;

    // 0x142581292: sub rax, r11
    rax = t165;

    // 0x14258129f: add r15, rax
    r15 = t166;

    // 0x1425812a2: mov rsi, rcx
    rsi = v8103;

    // 0x1425812a5: mov rdx, rcx
    rdx = v8103;

    // 0x1425812ae: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4216;

    // 0x1425812bd: imul r15, rbx
    r15 = v8199;

    // 0x1425812cb: imul r8, qword ptr [rbp - 0x50]
    r8 = t167;

    // 0x1425812da: add rax, r8
    rax = t168;

    // 0x1425812dd: imul rax, r14
    rax = v8273;

    // 0x1425812e5: sub r8, rax
    r8 = t169;

    // 0x1425812f2: add r14, r8
    r14 = t170;

    // 0x1425812f5: imul r14, rbx
    r14 = v8306;

    // 0x1425812f9: imul rbx, rdx
    rbx = v8219;

    // 0x142581307: mov r12, qword ptr [rbp - 0x38]
    r12 = v2818;

    // 0x142581321: mov rax, rsi
    rax = v8207;

    // 0x142581332: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8351;

    // 0x14258134b: sub rax, rdx
    rax = v8407;

    // 0x142581351: mov rsi, rax
    rsi = v8423;

    // 0x14258135a: add rbx, rdx
    rbx = v8441;

    // 0x14258136a: mov r9, qword ptr [rbp - 0x48]
    r9 = v7215;

    // 0x14258136e: imul rsi, r9
    rsi = t171;

    // 0x142581372: add rax, rsi
    rax = t172;

    // 0x14258137c: mov rax, qword ptr [rbp - 0x18]
    rax = v5818;

    // 0x142581380: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5493;

    // 0x1425813a7: add rax, rsi
    rax = v8494;

    // 0x1425813aa: sub rcx, rsi
    rcx = v8502;

    // 0x1425813ad: mov rbx, qword ptr [rbp - 0x138]
    rbx = v3500;

    // 0x1425813b4: lea rsi, [rcx + rbx]
    rsi = v8528;

    // 0x1425813b8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7498;

    // 0x1425813bc: imul rdi, rsi
    rdi = v8530;

    // 0x1425813c3: imul rdx, rbx
    rdx = t173;

    // 0x1425813c7: add rdx, rcx
    rdx = v8545;

    // 0x1425813ca: add rax, rdi
    rax = v8534;

    // 0x1425813cd: sub rdx, rdi
    rdx = t174;

    // 0x1425813d0: imul rdx, r9
    rdx = t175;

    // 0x1425813d4: add rdx, rax
    rdx = t176;

    // 0x1425813de: mov rax, qword ptr [rbp - 0x150]
    rax = v2994;

    // 0x1425813e5: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3513;

    // 0x1425813ec: sub rcx, rax
    rcx = t177;

    // 0x1425813ef: mov rdx, qword ptr [rbp - 8]
    rdx = t178;

    // 0x1425813f3: imul rdx, rcx
    rdx = t179;

    // 0x1425813f7: add rdx, rax
    rdx = t180;

    // 0x142581409: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4907;

    // 0x14258140d: mov rax, rdx
    rax = v8648;

    // 0x142581416: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3526;

    // 0x14258141d: sub rcx, rax
    rcx = v8661;

    // 0x142581420: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5899;

    // 0x142581427: imul rsi, rcx
    rsi = v8663;

    // 0x14258142b: sub rdx, rax
    rdx = v8648;

    // 0x14258142e: add rax, rsi
    rax = v8673;

    // 0x142581431: sub rdx, rsi
    rdx = t181;

    // 0x142581434: sub rcx, rsi
    rcx = t182;

    // 0x142581437: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6891;

    // 0x14258143b: imul rdx, rbx
    rdx = v8693;

    // 0x14258143f: add rax, rdx
    rax = t183;

    // 0x142581442: sub rcx, rdx
    rcx = t184;

    // 0x142581445: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t185;

    // 0x14258144d: add rcx, rax
    rcx = t186;

    // 0x142581457: add r15, r11
    r15 = t187;

    // 0x14258145a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7094;

    // 0x142581461: sub rcx, r15
    rcx = t188;

    // 0x14258146e: add rax, rcx
    rax = t189;

    // 0x142581471: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7041;

    // 0x142581479: add rax, r15
    rax = v8754;

    // 0x14258147c: sub r13, rax
    r13 = t190;

    // 0x14258147f: add rax, qword ptr [rbp - 0xc0]
    rax = t191;

    // 0x142581490: add rcx, rax
    rcx = t192;

    // 0x142581493: imul r13, r9
    r13 = t193;

    // 0x142581497: add rcx, r13
    rcx = t194;

    // 0x1425814ab: imul rax, qword ptr [rbp - 0x50]
    rax = t195;

    // 0x1425814b0: sub r8, r14
    r8 = t196;

    // 0x1425814bd: add rcx, r8
    rcx = t197;

    // 0x1425814c0: imul rcx, rbx
    rcx = v8861;

    // 0x1425814c4: sub r8, rcx
    r8 = t198;

    // 0x1425814d1: add rdx, r8
    rdx = t199;

    // 0x1425814d8: sub r8, rdx
    r8 = v8873;

    // 0x1425814e5: add r8, rsi
    r8 = t200;

    // 0x1425814e8: imul r8, r9
    r8 = t201;

    // 0x1425814ec: add rax, qword ptr [rbp - 0x68]
    rax = t202;

    // 0x1425814f0: add rax, qword ptr [rbp - 0x30]
    rax = t203;

    // 0x1425814f4: add rax, r14
    rax = t204;

    // 0x1425814f7: add rax, rcx
    rax = t205;

    // 0x1425814fa: add rax, rdx
    rax = v8941;

    // 0x1425814fd: add rax, r8
    rax = t206;

    // 0x14258150a: add rcx, rax
    rcx = t207;

    // 0x14258150d: add rcx, qword ptr [rbp - 0x10]
    rcx = t208;

    // 0x142581511: mov r12, r10
    r12 = v8079;

    // 0x14258151b: pop rbp
    rbp = v2057;

    // 0x140493e65: mov rsp, r12
    rsp = v8983;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8022;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7469;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7627;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7586;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7834;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8473;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8577;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8614;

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
    rdx = v8735;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9017;

    // 0x14014ff7b: mov rax, rcx
    rax = v9011;

    // 0x14014ff88: mov r10, rsi
    r10 = v9145;

    // 0x14014ff8b: imul r10, r8
    r10 = t209;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9153;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t210;

    // 0x14014ff96: mov rcx, r10
    rcx = v9153;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t211;

    // 0x14014ff9d: shr rbx, cl
    rbx = t212;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9067;

    // 0x14014ffa3: xor rbx, r10
    rbx = t213;

    // 0x14014ffa6: imul rbx, r8
    rbx = t214;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t215;

    // 0x14014ffad: shl rax, 0x30
    rax = t216;

    // 0x14014ffb1: or rax, r9
    rax = t217;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t218;

    // 0x14014ffc9: neg rcx
    rcx = t219;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t220;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t221;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t222;

    // 0x14014fff8: imul rdx, rbx
    rdx = t223;

    // 0x140150003: sub r9, rdx
    r9 = t224;

    // 0x140150006: mov rdx, rax
    rdx = v9209;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t225;
    *(uint8_t*)0x7fff001fee4e = t226;
    *(uint8_t*)0x7fff001fee4d = t227;
    *(uint8_t*)0x7fff001fee4c = t228;
    *(uint8_t*)0x7fff001fee4b = t229;
    *(uint8_t*)0x7fff001fee4a = t230;
    *(uint8_t*)0x7fff001fee49 = t231;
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
    *(uint8_t*)0x7fff001fee77 = t232;
    *(uint8_t*)0x7fff001fee76 = t233;
    *(uint8_t*)0x7fff001fee75 = t234;
    *(uint8_t*)0x7fff001fee74 = t235;
    *(uint8_t*)0x7fff001fee73 = t236;
    *(uint8_t*)0x7fff001fee72 = t237;
    *(uint8_t*)0x7fff001fee71 = t238;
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
    *(uint8_t*)0x7fff001fee97 = t239;
    *(uint8_t*)0x7fff001fee96 = t240;
    *(uint8_t*)0x7fff001fee95 = t241;
    *(uint8_t*)0x7fff001fee94 = t242;
    *(uint8_t*)0x7fff001fee93 = t243;
    *(uint8_t*)0x7fff001fee92 = t244;
    *(uint8_t*)0x7fff001fee91 = t245;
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
    *(uint8_t*)0x7fff001feecf = t246;
    *(uint8_t*)0x7fff001feece = t247;
    *(uint8_t*)0x7fff001feecd = t248;
    *(uint8_t*)0x7fff001feecc = t249;
    *(uint8_t*)0x7fff001feecb = t250;
    *(uint8_t*)0x7fff001feeca = t251;
    *(uint8_t*)0x7fff001feec9 = t252;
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
    *(uint8_t*)0x7fff001fee27 = t253;
    *(uint8_t*)0x7fff001fee26 = t254;
    *(uint8_t*)0x7fff001fee25 = t255;
    *(uint8_t*)0x7fff001fee24 = t256;
    *(uint8_t*)0x7fff001fee23 = t257;
    *(uint8_t*)0x7fff001fee22 = t258;
    *(uint8_t*)0x7fff001fee21 = t259;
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
    *(uint8_t*)0x7fff001fef2f = t260;
    *(uint8_t*)0x7fff001fef2e = t261;
    *(uint8_t*)0x7fff001fef2d = t262;
    *(uint8_t*)0x7fff001fef2c = t263;
    *(uint8_t*)0x7fff001fef2b = t264;
    *(uint8_t*)0x7fff001fef2a = t265;
    *(uint8_t*)0x7fff001fef29 = t266;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t267;
    *(uint8_t*)0x7fff001fef3e = t268;
    *(uint8_t*)0x7fff001fef3d = t269;
    *(uint8_t*)0x7fff001fef3c = t270;
    *(uint8_t*)0x7fff001fef3b = t271;
    *(uint8_t*)0x7fff001fef3a = t272;
    *(uint8_t*)0x7fff001fef39 = t273;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t274;
    *(uint8_t*)0x7fff001fef46 = t275;
    *(uint8_t*)0x7fff001fef45 = t276;
    *(uint8_t*)0x7fff001fef44 = t277;
    *(uint8_t*)0x7fff001fef43 = t278;
    *(uint8_t*)0x7fff001fef42 = t279;
    *(uint8_t*)0x7fff001fef41 = t280;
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
    *(uint8_t*)0x7fff001fef67 = t281;
    *(uint8_t*)0x7fff001fef66 = t282;
    *(uint8_t*)0x7fff001fef65 = t283;
    *(uint8_t*)0x7fff001fef64 = t284;
    *(uint8_t*)0x7fff001fef63 = t285;
    *(uint8_t*)0x7fff001fef62 = t286;
    *(uint8_t*)0x7fff001fef61 = t287;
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
    *(uint8_t*)0x7fff001fef97 = t288;
    *(uint8_t*)0x7fff001fef96 = t289;
    *(uint8_t*)0x7fff001fef95 = t290;
    *(uint8_t*)0x7fff001fef94 = t291;
    *(uint8_t*)0x7fff001fef93 = t292;
    *(uint8_t*)0x7fff001fef92 = t293;
    *(uint8_t*)0x7fff001fef91 = t294;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t295;
    *(uint8_t*)0x7fff001fef9e = t296;
    *(uint8_t*)0x7fff001fef9d = t297;
    *(uint8_t*)0x7fff001fef9c = t298;
    *(uint8_t*)0x7fff001fef9b = t299;
    *(uint8_t*)0x7fff001fef9a = t300;
    *(uint8_t*)0x7fff001fef99 = t301;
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
    *(uint8_t*)0x7fff001fefb7 = t302;
    *(uint8_t*)0x7fff001fefb6 = t303;
    *(uint8_t*)0x7fff001fefb5 = t304;
    *(uint8_t*)0x7fff001fefb4 = t305;
    *(uint8_t*)0x7fff001fefb3 = t306;
    *(uint8_t*)0x7fff001fefb2 = t307;
    *(uint8_t*)0x7fff001fefb1 = t308;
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

    // 0x1403ec4a3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410fd10d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410fd11e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14258011e: push rbp
    *(uint8_t*)0x7fff001fee37 = t281;
    *(uint8_t*)0x7fff001fee36 = t282;
    *(uint8_t*)0x7fff001fee35 = t283;
    *(uint8_t*)0x7fff001fee34 = t284;
    *(uint8_t*)0x7fff001fee33 = t285;
    *(uint8_t*)0x7fff001fee32 = t286;
    *(uint8_t*)0x7fff001fee31 = t287;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142580131: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x14258013d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x142580162: cmp r10, rax
    *(bytes<0>*)<sym> = 0x846695c6e497de86;

    // 0x14258016b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2846;

    // 0x142580181: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x1425801ac: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0xd8;
    *(uint8_t*)0x7fff001fedfe = 0x2f;
    *(uint8_t*)0x7fff001fedfd = 0xef;
    *(uint8_t*)0x7fff001fedfc = 0x17;
    *(uint8_t*)0x7fff001fedfb = 0xb4;
    *(uint8_t*)0x7fff001fedfa = 0x18;
    *(uint8_t*)0x7fff001fedf9 = 0x42;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x1425801b3: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2937;

    // 0x1425801c1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2957;

    // 0x1425801e7: mov ebx, r11d
    *(bytes<0>*)<sym> = t309;

    // 0x1425801ea: xor ebx, r9d
    *(bytes<0>*)<sym> = t310;

    // 0x1425801ed: mov r14d, r11d
    *(bytes<0>*)<sym> = t309;

    // 0x142580271: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t311;
    *(uint8_t*)0x7fff001fece6 = t312;
    *(uint8_t*)0x7fff001fece5 = t313;
    *(uint8_t*)0x7fff001fece4 = t314;
    *(uint8_t*)0x7fff001fece3 = t315;
    *(uint8_t*)0x7fff001fece2 = t316;
    *(uint8_t*)0x7fff001fece1 = t317;
    *(uint64_t*)0x7fff001fece0 = v2994;

    // 0x142580308: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3346;

    // 0x142580319: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0xe7;
    *(uint8_t*)0x7fff001fed7e = 0x39;
    *(uint8_t*)0x7fff001fed7d = 0xa5;
    *(uint8_t*)0x7fff001fed7c = 0x20;
    *(uint8_t*)0x7fff001fed7b = 0xce;
    *(uint8_t*)0x7fff001fed7a = 0xf5;
    *(uint8_t*)0x7fff001fed79 = 0x48;
    *(uint64_t*)0x7fff001fed78 = v3366;

    // 0x142580327: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t318;
    *(uint8_t*)0x7fff001fed1e = t319;
    *(uint8_t*)0x7fff001fed1d = t320;
    *(uint8_t*)0x7fff001fed1c = t321;
    *(uint8_t*)0x7fff001fed1b = t322;
    *(uint8_t*)0x7fff001fed1a = t323;
    *(uint8_t*)0x7fff001fed19 = t324;
    *(uint64_t*)0x7fff001fed18 = v3387;

    // 0x14258033e: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v3072;

    // 0x142580348: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xf6;
    *(uint8_t*)0x7fff001fed76 = 0x9f;
    *(uint8_t*)0x7fff001fed75 = 0xe1;
    *(uint8_t*)0x7fff001fed74 = 0x20;
    *(uint8_t*)0x7fff001fed73 = 0x3f;
    *(uint8_t*)0x7fff001fed72 = 0xfe;
    *(uint8_t*)0x7fff001fed71 = 0x50;
    *(uint64_t*)0x7fff001fed70 = v3433;

    // 0x142580353: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t325;
    *(uint8_t*)0x7fff001fee06 = t326;
    *(uint8_t*)0x7fff001fee05 = t327;
    *(uint8_t*)0x7fff001fee04 = t328;
    *(uint8_t*)0x7fff001fee03 = t329;
    *(uint8_t*)0x7fff001fee02 = t330;
    *(uint8_t*)0x7fff001fee01 = t331;
    *(uint64_t*)0x7fff001fee00 = v3446;

    // 0x14258035b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v3459;

    // 0x142580369: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t332;
    *(uint8_t*)0x7fff001fed8e = t333;
    *(uint8_t*)0x7fff001fed8d = t334;
    *(uint8_t*)0x7fff001fed8c = t335;
    *(uint8_t*)0x7fff001fed8b = t336;
    *(uint8_t*)0x7fff001fed8a = t337;
    *(uint8_t*)0x7fff001fed89 = t338;
    *(uint64_t*)0x7fff001fed88 = v3472;

    // 0x142580377: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t339;
    *(uint8_t*)0x7fff001fed0e = t340;
    *(uint8_t*)0x7fff001fed0d = t341;
    *(uint8_t*)0x7fff001fed0c = t342;
    *(uint8_t*)0x7fff001fed0b = t343;
    *(uint8_t*)0x7fff001fed0a = t344;
    *(uint8_t*)0x7fff001fed09 = t345;
    *(uint64_t*)0x7fff001fed08 = v3485;

    // 0x14258038c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t346;
    *(uint8_t*)0x7fff001fecfe = t347;
    *(uint8_t*)0x7fff001fecfd = t348;
    *(uint8_t*)0x7fff001fecfc = t349;
    *(uint8_t*)0x7fff001fecfb = t350;
    *(uint8_t*)0x7fff001fecfa = t351;
    *(uint8_t*)0x7fff001fecf9 = t352;
    *(uint64_t*)0x7fff001fecf8 = v3500;

    // 0x14258039a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t353;
    *(uint8_t*)0x7fff001fecf6 = t354;
    *(uint8_t*)0x7fff001fecf5 = t355;
    *(uint8_t*)0x7fff001fecf4 = t356;
    *(uint8_t*)0x7fff001fecf3 = t357;
    *(uint8_t*)0x7fff001fecf2 = t358;
    *(uint8_t*)0x7fff001fecf1 = t359;
    *(uint64_t*)0x7fff001fecf0 = v3513;

    // 0x1425803a8: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t360;
    *(uint8_t*)0x7fff001fecee = t361;
    *(uint8_t*)0x7fff001feced = t362;
    *(uint8_t*)0x7fff001fecec = t363;
    *(uint8_t*)0x7fff001feceb = t364;
    *(uint8_t*)0x7fff001fecea = t365;
    *(uint8_t*)0x7fff001fece9 = t366;
    *(uint64_t*)0x7fff001fece8 = v3526;

    // 0x1425803bd: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3541;

    // 0x1425803f8: movzx r12d, r11b
    *(bytes<0>*)<sym> = t367;
    *(bytes<0>*)<sym> = t368;

    // 0x142580400: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t369;
    *(uint8_t*)0x7fff001fedee = t370;
    *(uint8_t*)0x7fff001feded = t371;
    *(uint8_t*)0x7fff001fedec = t372;
    *(uint8_t*)0x7fff001fedeb = t373;
    *(uint8_t*)0x7fff001fedea = t374;
    *(uint8_t*)0x7fff001fede9 = t375;
    *(uint64_t*)0x7fff001fede8 = v3628;

    // 0x142580423: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3677;

    // 0x142580481: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3498;

    // 0x1425804a0: cmp ebx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1425804aa: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258052a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4002;

    // 0x142580560: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3998;

    // 0x142580571: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4093;

    // 0x1425805bc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4187;

    // 0x142580655: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4216;

    // 0x142580695: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4354;

    // 0x1425806b0: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4491;

    // 0x1425806c1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4512;

    // 0x142580793: mov dword ptr [rbp - 0x7c], r8d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x1425807d2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425807e9: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x1;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x14258085a: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4907;

    // 0x1425808ad: mov dword ptr [rbp - 0x74], r8d
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x1425808ec: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425808f5: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x1;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1425809b9: mov dword ptr [rbp - 0x6c], r10d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x1425809fb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142580a01: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5474;

    // 0x142580a40: mov qword ptr [rcx + rbx], r12
    *(uint64_t*)0x7fff001fecd8 = v5401;

    // 0x142580a8a: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5493;

    // 0x142580b12: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142580b2b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5818;

    // 0x142580b7d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5899;

    // 0x142580bac: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t376;
    *(uint8_t*)0x7fff001fee2e = t377;
    *(uint8_t*)0x7fff001fee2d = t378;
    *(uint8_t*)0x7fff001fee2c = t379;
    *(uint8_t*)0x7fff001fee2b = t380;
    *(uint8_t*)0x7fff001fee2a = t381;
    *(uint8_t*)0x7fff001fee29 = t382;
    *(uint64_t*)0x7fff001fee28 = v5967;

    // 0x142580c0a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x18;
    *(uint8_t*)0x7fff001fed5e = 0xc6;
    *(uint8_t*)0x7fff001fed5d = 0x5a;
    *(uint8_t*)0x7fff001fed5c = 0xdf;
    *(uint8_t*)0x7fff001fed5b = 0x31;
    *(uint8_t*)0x7fff001fed5a = 0xa;
    *(uint8_t*)0x7fff001fed59 = 0xb7;
    *(uint64_t*)0x7fff001fed58 = v6065;

    // 0x142580c1a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6094;

    // 0x142580d3e: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t383;
    *(uint8_t*)0x7fff001fed4e = t384;
    *(uint8_t*)0x7fff001fed4d = t385;
    *(uint8_t*)0x7fff001fed4c = t386;
    *(uint8_t*)0x7fff001fed4b = t387;
    *(uint8_t*)0x7fff001fed4a = t388;
    *(uint8_t*)0x7fff001fed49 = t389;
    *(uint64_t*)0x7fff001fed48 = v6421;

    // 0x142580d95: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6507;

    // 0x142580dad: cmp r14, rax
    *(bytes<0>*)<sym> = t390;

    // 0x142580db8: and eax, edi
    *(bytes<0>*)<sym> = t391;

    // 0x142580dbd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t392;
    *(uint8_t*)0x7fff001fede6 = t393;
    *(uint8_t*)0x7fff001fede5 = t394;
    *(uint8_t*)0x7fff001fede4 = t395;
    *(uint8_t*)0x7fff001fede3 = t396;
    *(uint8_t*)0x7fff001fede2 = t397;
    *(uint8_t*)0x7fff001fede1 = t398;
    *(uint64_t*)0x7fff001fede0 = v6555;

    // 0x142580df1: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x91;
    *(uint8_t*)0x7fff001fedd6 = 0x84;
    *(uint8_t*)0x7fff001fedd5 = 0x7b;
    *(uint8_t*)0x7fff001fedd4 = 0xf0;
    *(uint8_t*)0x7fff001fedd3 = 0xd7;
    *(uint8_t*)0x7fff001fedd2 = 0x9c;
    *(uint8_t*)0x7fff001fedd1 = 0x8d;
    *(uint64_t*)0x7fff001fedd0 = v6624;

    // 0x142580ed5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6891;

    // 0x142580f2c: mov qword ptr [r13 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6213;

    // 0x142580f4b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4fc3be1c1ffbcb16;

    // 0x142580f8e: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x20;
    *(uint8_t*)0x7fff001fed56 = 0x32;
    *(uint8_t*)0x7fff001fed55 = 0xfe;
    *(uint8_t*)0x7fff001fed54 = 0x1c;
    *(uint8_t*)0x7fff001fed53 = 0x68;
    *(uint8_t*)0x7fff001fed52 = 0x82;
    *(uint8_t*)0x7fff001fed51 = 0x3f;
    *(uint64_t*)0x7fff001fed50 = v7094;

    // 0x142580fe4: movzx ecx, cl
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x142580ff1: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t401;
    *(uint8_t*)0x7fff001fee26 = t402;
    *(uint8_t*)0x7fff001fee25 = t403;
    *(uint8_t*)0x7fff001fee24 = t404;
    *(uint8_t*)0x7fff001fee23 = t405;
    *(uint8_t*)0x7fff001fee22 = t406;
    *(uint8_t*)0x7fff001fee21 = t407;
    *(uint64_t*)0x7fff001fee20 = v7217;

    // 0x142581038: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t408;
    *(uint8_t*)0x7fff001fedee = t409;
    *(uint8_t*)0x7fff001feded = t410;
    *(uint8_t*)0x7fff001fedec = t411;
    *(uint8_t*)0x7fff001fedeb = t412;
    *(uint8_t*)0x7fff001fedea = t413;
    *(uint8_t*)0x7fff001fede9 = t414;
    *(uint64_t*)0x7fff001fede8 = v7215;

    // 0x14258103c: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7041;

    // 0x14258104a: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t415;
    *(uint8_t*)0x7fff001fee06 = t416;
    *(uint8_t*)0x7fff001fee05 = t417;
    *(uint8_t*)0x7fff001fee04 = t418;
    *(uint8_t*)0x7fff001fee03 = t419;
    *(uint8_t*)0x7fff001fee02 = t420;
    *(uint8_t*)0x7fff001fee01 = t421;
    *(uint64_t*)0x7fff001fee00 = v7371;

    // 0x142581084: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t422;
    *(uint8_t*)0x7fff001fed66 = t423;
    *(uint8_t*)0x7fff001fed65 = t424;
    *(uint8_t*)0x7fff001fed64 = t425;
    *(uint8_t*)0x7fff001fed63 = t412;
    *(uint8_t*)0x7fff001fed62 = t413;
    *(uint8_t*)0x7fff001fed61 = t414;
    *(uint64_t*)0x7fff001fed60 = v7360;

    // 0x1425810ac: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7498;

    // 0x1425810b6: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t426;
    *(uint8_t*)0x7fff001fee2e = t427;
    *(uint8_t*)0x7fff001fee2d = t428;
    *(uint8_t*)0x7fff001fee2c = t429;
    *(uint8_t*)0x7fff001fee2b = t430;
    *(uint8_t*)0x7fff001fee2a = t431;
    *(uint8_t*)0x7fff001fee29 = t432;
    *(uint64_t*)0x7fff001fee28 = v7516;

    // 0x14258111d: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xfffffff000000001;

    // 0x142581126: cmp rsi, rdx
    *(bytes<0>*)<sym> = v7644;

    // 0x1425811dd: cmp r8b, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x1425811e8: cmp r9b, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x1425811ee: cmp cl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1425811f4: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142581202: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t433;
    *(uint8_t*)0x7fff001fee46 = t434;
    *(uint8_t*)0x7fff001fee45 = t435;
    *(uint8_t*)0x7fff001fee44 = t436;
    *(uint8_t*)0x7fff001fee43 = t437;
    *(uint8_t*)0x7fff001fee42 = t438;
    *(uint8_t*)0x7fff001fee41 = t439;
    *(uint64_t*)0x7fff001fee40 = v8009;

    // 0x142581209: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t440;
    *(uint8_t*)0x7fff001fee4e = t441;
    *(uint8_t*)0x7fff001fee4d = t442;
    *(uint8_t*)0x7fff001fee4c = t443;
    *(uint8_t*)0x7fff001fee4b = t444;
    *(uint8_t*)0x7fff001fee4a = t445;
    *(uint8_t*)0x7fff001fee49 = t446;
    *(uint64_t*)0x7fff001fee48 = v8022;

    // 0x14258120d: mov qword ptr [rcx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t447;
    *(uint8_t*)0x7fff001fee76 = t448;
    *(uint8_t*)0x7fff001fee75 = t449;
    *(uint8_t*)0x7fff001fee74 = t450;
    *(uint8_t*)0x7fff001fee73 = t451;
    *(uint8_t*)0x7fff001fee72 = t452;
    *(uint8_t*)0x7fff001fee71 = t453;
    *(uint64_t*)0x7fff001fee70 = v7469;

    // 0x142581211: mov qword ptr [rcx + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t454;
    *(uint8_t*)0x7fff001fee8e = t455;
    *(uint8_t*)0x7fff001fee8d = t456;
    *(uint8_t*)0x7fff001fee8c = t457;
    *(uint8_t*)0x7fff001fee8b = t458;
    *(uint8_t*)0x7fff001fee8a = t459;
    *(uint8_t*)0x7fff001fee89 = t460;
    *(uint64_t*)0x7fff001fee88 = v7627;

    // 0x142581215: mov qword ptr [rcx + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t461;
    *(uint8_t*)0x7fff001feece = t462;
    *(uint8_t*)0x7fff001feecd = t463;
    *(uint8_t*)0x7fff001feecc = t464;
    *(uint8_t*)0x7fff001feecb = t465;
    *(uint8_t*)0x7fff001feeca = t466;
    *(uint8_t*)0x7fff001feec9 = t467;
    *(uint64_t*)0x7fff001feec8 = v7586;

    // 0x14258121c: mov qword ptr [rcx + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t468;
    *(uint8_t*)0x7fff001fef2e = t469;
    *(uint8_t*)0x7fff001fef2d = t470;
    *(uint8_t*)0x7fff001fef2c = t471;
    *(uint8_t*)0x7fff001fef2b = t472;
    *(uint8_t*)0x7fff001fef2a = t473;
    *(uint8_t*)0x7fff001fef29 = t474;
    *(uint64_t*)0x7fff001fef28 = v7834;

    // 0x1425812b5: or qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7498;

    // 0x1425812b9: or qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t475;
    *(uint8_t*)0x7fff001fee2e = t476;
    *(uint8_t*)0x7fff001fee2d = t477;
    *(uint8_t*)0x7fff001fee2c = t478;
    *(uint8_t*)0x7fff001fee2b = t479;
    *(uint8_t*)0x7fff001fee2a = t480;
    *(uint8_t*)0x7fff001fee29 = t481;
    *(uint64_t*)0x7fff001fee28 = t178;

    // 0x1425812e1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t482;
    *(uint8_t*)0x7fff001fee06 = t483;
    *(uint8_t*)0x7fff001fee05 = t484;
    *(uint8_t*)0x7fff001fee04 = t485;
    *(uint8_t*)0x7fff001fee03 = t486;
    *(uint8_t*)0x7fff001fee02 = t487;
    *(uint8_t*)0x7fff001fee01 = t488;
    *(uint64_t*)0x7fff001fee00 = v8281;

    // 0x142581375: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t489;
    *(uint8_t*)0x7fff001fef36 = t490;
    *(uint8_t*)0x7fff001fef35 = t491;
    *(uint8_t*)0x7fff001fef34 = t492;
    *(uint8_t*)0x7fff001fef33 = t493;
    *(uint8_t*)0x7fff001fef32 = t494;
    *(uint8_t*)0x7fff001fef31 = t495;
    *(uint64_t*)0x7fff001fef30 = v8473;

    // 0x1425813d7: mov qword ptr [r10 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t496;
    *(uint8_t*)0x7fff001fef3e = t497;
    *(uint8_t*)0x7fff001fef3d = t498;
    *(uint8_t*)0x7fff001fef3c = t499;
    *(uint8_t*)0x7fff001fef3b = t500;
    *(uint8_t*)0x7fff001fef3a = t501;
    *(uint8_t*)0x7fff001fef39 = t502;
    *(uint64_t*)0x7fff001fef38 = v8577;

    // 0x1425813fa: mov qword ptr [r10 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t503;
    *(uint8_t*)0x7fff001fef46 = t504;
    *(uint8_t*)0x7fff001fef45 = t505;
    *(uint8_t*)0x7fff001fef44 = t506;
    *(uint8_t*)0x7fff001fef43 = t507;
    *(uint8_t*)0x7fff001fef42 = t508;
    *(uint8_t*)0x7fff001fef41 = t509;
    *(uint64_t*)0x7fff001fef40 = v8614;

    // 0x142581450: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t510;
    *(uint8_t*)0x7fff001fefb6 = t511;
    *(uint8_t*)0x7fff001fefb5 = t512;
    *(uint8_t*)0x7fff001fefb4 = t513;
    *(uint8_t*)0x7fff001fefb3 = t514;
    *(uint8_t*)0x7fff001fefb2 = t515;
    *(uint8_t*)0x7fff001fefb1 = t516;
    *(uint64_t*)0x7fff001fefb0 = v8735;

    // 0x14258149a: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t517;
    *(uint8_t*)0x7fff001fefde = t518;
    *(uint8_t*)0x7fff001fefdd = t519;
    *(uint8_t*)0x7fff001fefdc = t520;
    *(uint8_t*)0x7fff001fefdb = t521;
    *(uint8_t*)0x7fff001fefda = t522;
    *(uint8_t*)0x7fff001fefd9 = t523;
    *(uint64_t*)0x7fff001fefd8 = v8826;

    // 0x140493e68: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x140493e6d;

    // 0x140493e75: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x140493e79;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t524;
    *(uint8_t*)0x7fff001feff6 = t525;
    *(uint8_t*)0x7fff001feff5 = t526;
    *(uint8_t*)0x7fff001feff4 = t527;
    *(uint8_t*)0x7fff001feff3 = t528;
    *(uint8_t*)0x7fff001feff2 = t529;
    *(uint8_t*)0x7fff001feff1 = t530;
    *(uint64_t*)0x7fff001feff0 = v9023;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t531;
    *(uint8_t*)0x7fff001fefee = t532;
    *(uint8_t*)0x7fff001fefed = t533;
    *(uint8_t*)0x7fff001fefec = t534;
    *(uint8_t*)0x7fff001fefeb = t535;
    *(uint8_t*)0x7fff001fefea = t536;
    *(uint8_t*)0x7fff001fefe9 = t537;
    *(uint64_t*)0x7fff001fefe8 = v9031;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t538;
    *(uint8_t*)0x7fff001fefe6 = t539;
    *(uint8_t*)0x7fff001fefe5 = t540;
    *(uint8_t*)0x7fff001fefe4 = t541;
    *(uint8_t*)0x7fff001fefe3 = t542;
    *(uint8_t*)0x7fff001fefe2 = t543;
    *(uint8_t*)0x7fff001fefe1 = t544;
    *(uint64_t*)0x7fff001fefe0 = v9063;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t545;
    *(uint8_t*)0x7fff001fefde = t546;
    *(uint8_t*)0x7fff001fefdd = t547;
    *(uint8_t*)0x7fff001fefdc = t548;
    *(uint8_t*)0x7fff001fefdb = t549;
    *(uint8_t*)0x7fff001fefda = t550;
    *(uint8_t*)0x7fff001fefd9 = t551;
    *(uint64_t*)0x7fff001fefd8 = v9061;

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
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;
```
