# Devirtualized pseudocode — chain driver_1403ea9a4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ea9a4` |
| seed | `0x7c855767d8ed922c` |
| insns_emulated | `3905` |
| expected_insns | `1380` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25906` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1306 |
| raw mem_writes | 6328 |
| stmts after lifting | 2866 |
| constant-only writes before fold | 1740 |
| constant-only writes after fold  | 1740 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 991 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25908
```

## CSE common sub-expressions

```
    t1 = (v2867 - v2854)
    t2 = (v2869 - v2798)
    t3 = (v2885 + v2877)
    t4 = (v2798 + v2854)
    t5 = (v2899 + v2895)
    t6 = (v2917 ^ v2915)
    t7 = (v2919 * v2915)
    t8 = (v2930 >> 0x3c)
    t9 = (v2969 >> 0x20)
   t10 = zext<?>(v2980)
   t11 = (v2973 >> (zext<64>(extract<7:0>(v2932)) & 0x3f))
   t12 = (v2983 ^ v2926)
   t13 = (v2999 ^ v2997)
   t14 = (v3001 * v2997)
   t15 = (v3012 >> 0x3c)
   t16 = (v3021 >> 0x20)
   t17 = zext<?>(v3032)
   t18 = (v3025 >> (zext<64>(extract<7:0>(v3014)) & 0x3f))
   t19 = (v2990 * v2915)
   t20 = (v3035 ^ v3008)
   t21 = zext<?>(v3053)
   t22 = zext<?>(v3056)
   t23 = (v3046 * v2997)
   t24 = concat(extract<63:8>(v3088), (extract<7:0>(v3056) & 0x1))
   t25 = (v3042 ^ v3084)
   t26 = concat(0x9a472c7664725c, ((v3116 == 1) ? 0x1 : 0x0))
   t27 = (v3122 ^ v3120)
   t28 = (v3137 * v3120)
   t29 = (v3148 >> 0x3c)
   t30 = (v3157 >> 0x20)
   t31 = zext<?>(v3172)
   t32 = (v3165 >> (zext<64>(extract<7:0>(v3150)) & 0x3f))
   t33 = (v3175 ^ v3144)
   t34 = (v3182 * v3120)
   t35 = (v3189 ^ v3106)
   t36 = concat(0x46948a74d1888b, ((v3219 == 1) ? 0x1 : 0x0))
   t37 = (v3225 ^ v3223)
   t38 = (v3227 * v3223)
   t39 = (v3238 >> 0x3c)
   t40 = (v3247 >> 0x20)
   t41 = zext<?>(v3258)
   t42 = (v3251 >> (zext<64>(extract<7:0>(v3240)) & 0x3f))
   t43 = (v3261 ^ v3234)
   t44 = (v3268 * v3223)
   t45 = concat(0x9a472c7664725c, (((v3116 == 1) ? 0x1 : 0x0) & 0x1))
   t46 = concat(0x9a472c7664725c, ((((v3116 == 1) ? 0x1 : 0x0) & 0x1) & ((v3219 == 1) ? 0x1 : 0x0)))
   t47 = (v3275 ^ v3106)
   t48 = concat(0x0, ((v3321 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3335)
   t50 = zext<?>(v3345)
   t51 = zext<?>(v3365)
   t52 = (v3379 | v3366)
   t53 = (v3412 | v3399)
   t54 = (v3432 * v3414)
   t55 = (v3438 + v3434)
   t56 = (v3440 * v2059)
   t57 = (v3515 - v3662)
   t58 = (v3612 + v3664)
   t59 = (v3683 - v3655)
   t60 = (v3699 + v3691)
   t61 = (v3645 * v3057)
   t62 = (v3701 + v3709)
   t63 = (v3655 + v3662)
   t64 = (v3725 + v3721)
   t65 = (v3662 + v3745)
   t66 = (v3782 - v3763)
   t67 = (v3803 + v3784)
   t68 = (v4240 + v3664)
   t69 = (v4265 - v3745)
   t70 = (v4257 * v3057)
   t71 = (v4273 + v4281)
   t72 = (v4325 + v4317)
   t73 = (v4335 + v4343)
   t74 = (v5261 * v3057)
   t75 = (v5293 + v5269)
   t76 = (v6937 ^ v6933)
   t77 = (v6939 * v6933)
   t78 = (v6950 >> 0x3c)
   t79 = (v6959 >> 0x20)
   t80 = zext<?>(v6970)
   t81 = (v6963 >> (zext<64>(extract<7:0>(v6952)) & 0x3f))
   t82 = (v6973 ^ v6946)
   t83 = (v6980 * v6933)
   t84 = (v6987 ^ v3106)
   t85 = (v6925 * v7009)
   t86 = (v6889 + v6991)
   t87 = (v7015 - v6909)
   t88 = (v7023 - v7011)
   t89 = (v7039 + v7031)
   t90 = (v7081 + v7011)
   t91 = (v7097 + v7089)
   t92 = (v7041 * v7107)
   t93 = (v7099 + v7109)
   t94 = (v7156 * v7191)
   t95 = -(v7233)
   t96 = (v7306 - v7233)
   t97 = (v7308 - v7300)
   t98 = (v7326 + v7300)
   t99 = (v7338 * v7316)
  t100 = (v7316 + v7330)
  t101 = (v7340 - v7330)
  t102 = -(v7330)
  t103 = (v7360 * v7009)
  t104 = (v7344 + v7368)
  t105 = (v7352 - v7368)
  t106 = (v7380 * v7107)
  t107 = (v7388 + v7372)
  t108 = (v7402 * v3414)
  t109 = (v7594 & v7612)
  t110 = (v7577 >> 0x23)
  t111 = zext<?>(v7646)
  t112 = zext<?>(v7662)
  t113 = zext<?>(v7686)
  t114 = (v7687 << 0x23)
  t115 = (v7730 - v7726)
  t116 = (v7746 * v7604)
  t117 = (v7752 - v7726)
  t118 = (v7738 * v7784)
  t119 = (v7768 - v7786)
  t120 = (v7776 + v7786)
  t121 = (v7790 * v7806)
  t122 = (v7798 + v7808)
  t123 = (v8294 * v8296)
  t124 = (v8290 - v8316)
  t125 = (v8326 + v8318)
  t126 = (v8302 - v8484)
  t127 = -(v8594)
  t128 = (v8298 - v8484)
  t129 = (v8624 - v8604)
  t130 = (v8492 - v8632)
  t131 = (v8648 + v8632)
  t132 = (v8656 * v8672)
  t133 = (v8640 - v8674)
  t134 = (v8664 + v8674)
  t135 = (v8678 * v3346)
  t136 = (v8686 + v8694)
  t137 = zext<?>(v8737)
  t138 = concat(extract<63:8>(v8738), (((v3321 == 1) ? 0x1 : 0x0) & v3342))
  t139 = (v8749 + v6991)
  t140 = zext<?>(v8902)
  t141 = concat(extract<63:8>(v8903), extract<7:0>(v8757))
  t142 = concat(0xb222, (0x9f * zext<?>(v3364)))
  t143 = zext<?>(v8939)
  t144 = concat(extract<63:8>(v8903), (extract<7:0>(v8757) - extract<7:0>((0x9f * zext<?>(v3364)))))
  t145 = zext<?>(v8950)
  t146 = concat(extract<63:16>(v8951), (zext<16>((extract<7:0>(v8757) - extract<7:0>((0x9f * zext<?>(v3364))))) * zext<16>((((v3321 == 1) ? 0x1 : 0x0) & v3342))))
  t147 = concat(0x0, (0x4 + extract<7:0>((0x9f * zext<?>(v3364)))))
  t148 = concat(0x0, ((0x4 + extract<7:0>((0x9f * zext<?>(v3364)))) + extract<7:0>((zext<16>((extract<7:0>(v8757) - extract<7:0>((0x9f * zext<?>(v3364))))) * zext<16>((((v3321 == 1) ? 0x1 : 0x0) & v3342))))))
  t149 = concat(0x0, (extract<7:0>((0x9f * zext<?>(v3364))) + extract<7:0>((zext<16>((extract<7:0>(v8757) - extract<7:0>((0x9f * zext<?>(v3364))))) * zext<16>((((v3321 == 1) ? 0x1 : 0x0) & v3342))))))
  t150 = concat(extract<63:8>(v8953), 0x0)
  t151 = (v8757 >> 0x8)
  t152 = (v9086 + v9024)
  t153 = (v9129 * v9153)
  t154 = (v9137 - v9155)
  t155 = (v9145 + v9155)
  t156 = (v9175 + v9167)
  t157 = (v9159 * v9185)
  t158 = (v9177 + v9187)
  t159 = (v9199 >> 0x30)
  t160 = (v9191 >> 0x20)
  t161 = (v9574 * v9153)
  t162 = (v9564 - v9582)
  t163 = (v9596 + v9594)
  t164 = (v9598 * v9185)
  t165 = (v9644 + v9582)
  t166 = (v9652 + v9606)
  t167 = (v9660 + v7113)
  t168 = (v9676 + v9668)
  t169 = (v9854 * v9852)
  t170 = (v9860 >> 0x20)
  t171 = (v9869 >> 0x3c)
  t172 = (v9862 >> (zext<64>(extract<7:0>(v9871)) & 0x3f))
  t173 = (v9878 ^ v9856)
  t174 = (v9887 * v9852)
  t175 = (v9894 ^ v9848)
  t176 = (v9850 << 0x30)
  t177 = (v9905 | v9744)
  t178 = (v9919 * v9898)
  t179 = -(v9921)
  t180 = (v9937 * v9898)
  t181 = (v9943 ^ v9848)
  t182 = (v9945 ^ v9939)
  t183 = (v9959 * v9898)
  t184 = (v9965 - v9961)
  t185 = extract<63:56>(v2048)
  t186 = extract<55:48>(v2048)
  t187 = extract<47:40>(v2048)
  t188 = extract<39:32>(v2048)
  t189 = extract<31:24>(v2048)
  t190 = extract<23:16>(v2048)
  t191 = extract<15:8>(v2048)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2054)
  t200 = extract<55:48>(v2054)
  t201 = extract<47:40>(v2054)
  t202 = extract<39:32>(v2054)
  t203 = extract<31:24>(v2054)
  t204 = extract<23:16>(v2054)
  t205 = extract<15:8>(v2054)
  t206 = extract<63:56>(v2058)
  t207 = extract<55:48>(v2058)
  t208 = extract<47:40>(v2058)
  t209 = extract<39:32>(v2058)
  t210 = extract<31:24>(v2058)
  t211 = extract<23:16>(v2058)
  t212 = extract<15:8>(v2058)
  t213 = extract<63:56>(v2056)
  t214 = extract<55:48>(v2056)
  t215 = extract<47:40>(v2056)
  t216 = extract<39:32>(v2056)
  t217 = extract<31:24>(v2056)
  t218 = extract<23:16>(v2056)
  t219 = extract<15:8>(v2056)
  t220 = extract<63:56>(v2051)
  t221 = extract<55:48>(v2051)
  t222 = extract<47:40>(v2051)
  t223 = extract<39:32>(v2051)
  t224 = extract<31:24>(v2051)
  t225 = extract<23:16>(v2051)
  t226 = extract<15:8>(v2051)
  t227 = extract<63:56>(v2053)
  t228 = extract<55:48>(v2053)
  t229 = extract<47:40>(v2053)
  t230 = extract<39:32>(v2053)
  t231 = extract<31:24>(v2053)
  t232 = extract<23:16>(v2053)
  t233 = extract<15:8>(v2053)
  t234 = extract<63:56>(v2055)
  t235 = extract<55:48>(v2055)
  t236 = extract<47:40>(v2055)
  t237 = extract<39:32>(v2055)
  t238 = extract<31:24>(v2055)
  t239 = extract<23:16>(v2055)
  t240 = extract<15:8>(v2055)
  t241 = extract<63:56>(v2057)
  t242 = extract<55:48>(v2057)
  t243 = extract<47:40>(v2057)
  t244 = extract<39:32>(v2057)
  t245 = extract<31:24>(v2057)
  t246 = extract<23:16>(v2057)
  t247 = extract<15:8>(v2057)
  t248 = extract<63:56>(v2403)
  t249 = extract<55:48>(v2403)
  t250 = extract<47:40>(v2403)
  t251 = extract<39:32>(v2403)
  t252 = extract<31:24>(v2403)
  t253 = extract<23:16>(v2403)
  t254 = extract<15:8>(v2403)
  t255 = extract<63:56>(v2059)
  t256 = extract<55:48>(v2059)
  t257 = extract<47:40>(v2059)
  t258 = extract<39:32>(v2059)
  t259 = extract<31:24>(v2059)
  t260 = extract<23:16>(v2059)
  t261 = extract<15:8>(v2059)
  t262 = extract<63:56>(v2049)
  t263 = extract<55:48>(v2049)
  t264 = extract<47:40>(v2049)
  t265 = extract<39:32>(v2049)
  t266 = extract<31:24>(v2049)
  t267 = extract<23:16>(v2049)
  t268 = extract<15:8>(v2049)
  t269 = extract<63:56>(v2854)
  t270 = extract<55:48>(v2854)
  t271 = extract<47:40>(v2854)
  t272 = extract<39:32>(v2854)
  t273 = extract<31:24>(v2854)
  t274 = extract<23:16>(v2854)
  t275 = extract<15:8>(v2854)
  t276 = extract<31:0>(v2932)
  t277 = extract<31:0>(v3014)
  t278 = extract<31:0>(v2058)
  t279 = (v3053 >> 0x1f)
  t280 = extract<63:56>(v3057)
  t281 = extract<55:48>(v3057)
  t282 = extract<47:40>(v3057)
  t283 = extract<39:32>(v3057)
  t284 = extract<31:24>(v3056)
  t285 = extract<23:16>(v3056)
  t286 = extract<15:8>(v3056)
  t287 = (v3099 - v3108)
  t288 = extract<63:56>(v2792)
  t289 = extract<55:48>(v2792)
  t290 = extract<47:40>(v2792)
  t291 = extract<39:32>(v2792)
  t292 = extract<31:24>(v2792)
  t293 = extract<23:16>(v2792)
  t294 = extract<15:8>(v2792)
  t295 = extract<31:0>(v3150)
  t296 = extract<63:56>(v3106)
  t297 = extract<55:48>(v3106)
  t298 = extract<47:40>(v3106)
  t299 = extract<39:32>(v3106)
  t300 = extract<31:24>(v3106)
  t301 = extract<23:16>(v3106)
  t302 = extract<15:8>(v3106)
  t303 = (v3204 - v3211)
  t304 = extract<31:0>(v3240)
  t305 = (v3306 - v3313)
  t306 = ((v3321 == 1) ? 0x1 : 0x0)
  t307 = extract<31:0>(v3325)
  t308 = ((((v3116 == 1) ? 0x1 : 0x0) & 0x1) & ((v3219 == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v3334)
  t310 = extract<31:24>(v3335)
  t311 = extract<23:16>(v3335)
  t312 = extract<15:8>(v3335)
  t313 = (v3335 & extract<31:0>(v3325))
  t314 = extract<63:56>(v3346)
  t315 = extract<55:48>(v3346)
  t316 = extract<47:40>(v3346)
  t317 = extract<39:32>(v3346)
  t318 = extract<31:24>(v3345)
  t319 = extract<23:16>(v3345)
  t320 = extract<15:8>(v3345)
  t321 = (extract<7:0>(v3056) & 0x1)
  t322 = zext<?>(v3364)
  t323 = extract<63:56>(v3366)
  t324 = extract<55:48>(v3366)
  t325 = extract<47:40>(v3366)
  t326 = extract<39:32>(v3366)
  t327 = extract<31:24>(v3365)
  t328 = extract<23:16>(v3365)
  t329 = extract<15:8>(v3365)
  t330 = extract<63:56>(v3381)
  t331 = extract<55:48>(v3381)
  t332 = extract<47:40>(v3381)
  t333 = extract<39:32>(v3381)
  t334 = extract<31:24>(v3381)
  t335 = extract<23:16>(v3381)
  t336 = extract<15:8>(v3381)
  t337 = extract<63:56>(v3414)
  t338 = extract<55:48>(v3414)
  t339 = extract<47:40>(v3414)
  t340 = extract<39:32>(v3414)
  t341 = extract<31:24>(v3414)
  t342 = extract<23:16>(v3414)
  t343 = extract<15:8>(v3414)
  t344 = extract<63:56>(v3448)
  t345 = extract<55:48>(v3448)
  t346 = extract<47:40>(v3448)
  t347 = extract<39:32>(v3448)
  t348 = extract<31:24>(v3448)
  t349 = extract<23:16>(v3448)
  t350 = extract<15:8>(v3448)
  t351 = extract<63:56>(v3476)
  t352 = extract<55:48>(v3476)
  t353 = extract<47:40>(v3476)
  t354 = extract<39:32>(v3476)
  t355 = extract<31:24>(v3476)
  t356 = extract<23:16>(v3476)
  t357 = extract<15:8>(v3476)
  t358 = extract<63:56>(v3489)
  t359 = extract<55:48>(v3489)
  t360 = extract<47:40>(v3489)
  t361 = extract<39:32>(v3489)
  t362 = extract<31:24>(v3489)
  t363 = extract<23:16>(v3489)
  t364 = extract<15:8>(v3489)
  t365 = extract<63:56>(v3528)
  t366 = extract<55:48>(v3528)
  t367 = extract<47:40>(v3528)
  t368 = extract<39:32>(v3528)
  t369 = extract<31:24>(v3528)
  t370 = extract<23:16>(v3528)
  t371 = extract<15:8>(v3528)
  t372 = extract<63:56>(v3554)
  t373 = extract<55:48>(v3554)
  t374 = extract<47:40>(v3554)
  t375 = extract<39:32>(v3554)
  t376 = extract<31:24>(v3554)
  t377 = extract<23:16>(v3554)
  t378 = extract<15:8>(v3554)
  t379 = extract<63:56>(v3580)
  t380 = extract<55:48>(v3580)
  t381 = extract<47:40>(v3580)
  t382 = extract<39:32>(v3580)
  t383 = extract<31:24>(v3580)
  t384 = extract<23:16>(v3580)
  t385 = extract<15:8>(v3580)
  t386 = extract<63:56>(v3664)
  t387 = extract<55:48>(v3664)
  t388 = extract<47:40>(v3664)
  t389 = extract<39:32>(v3664)
  t390 = extract<31:24>(v3664)
  t391 = extract<23:16>(v3664)
  t392 = extract<15:8>(v3664)
  t393 = extract<63:56>(v3763)
  t394 = extract<55:48>(v3763)
  t395 = extract<47:40>(v3763)
  t396 = extract<39:32>(v3763)
  t397 = extract<31:24>(v3763)
  t398 = extract<23:16>(v3763)
  t399 = extract<15:8>(v3763)
  t400 = extract<63:56>(v5309)
  t401 = extract<55:48>(v5309)
  t402 = extract<47:40>(v5309)
  t403 = extract<39:32>(v5309)
  t404 = extract<31:24>(v5309)
  t405 = extract<23:16>(v5309)
  t406 = extract<15:8>(v5309)
  t407 = extract<31:0>(v6952)
  t408 = extract<63:56>(v6991)
  t409 = extract<55:48>(v6991)
  t410 = extract<47:40>(v6991)
  t411 = extract<39:32>(v6991)
  t412 = extract<31:24>(v6991)
  t413 = extract<23:16>(v6991)
  t414 = extract<15:8>(v6991)
  t415 = extract<63:56>(v7113)
  t416 = extract<55:48>(v7113)
  t417 = extract<47:40>(v7113)
  t418 = extract<39:32>(v7113)
  t419 = extract<31:24>(v7113)
  t420 = extract<23:16>(v7113)
  t421 = extract<15:8>(v7113)
  t422 = extract<63:56>(v7203)
  t423 = extract<55:48>(v7203)
  t424 = extract<47:40>(v7203)
  t425 = extract<39:32>(v7203)
  t426 = extract<31:24>(v7203)
  t427 = extract<23:16>(v7203)
  t428 = extract<15:8>(v7203)
  t429 = extract<63:56>(v7506)
  t430 = extract<55:48>(v7506)
  t431 = extract<47:40>(v7506)
  t432 = extract<39:32>(v7506)
  t433 = extract<31:24>(v7506)
  t434 = extract<23:16>(v7506)
  t435 = extract<15:8>(v7506)
  t436 = extract<63:56>(v7392)
  t437 = extract<55:48>(v7392)
  t438 = extract<47:40>(v7392)
  t439 = extract<39:32>(v7392)
  t440 = extract<31:24>(v7392)
  t441 = extract<23:16>(v7392)
  t442 = extract<15:8>(v7392)
  t443 = extract<63:56>(v7469)
  t444 = extract<55:48>(v7469)
  t445 = extract<47:40>(v7469)
  t446 = extract<39:32>(v7469)
  t447 = extract<31:24>(v7469)
  t448 = extract<23:16>(v7469)
  t449 = extract<15:8>(v7469)
  t450 = extract<31:0>(v7630)
  t451 = (extract<31:0>(v7630) + zext<?>(v7656))
  t452 = (v7662 - (v7646 + zext<?>(v7680)))
  t453 = extract<63:56>(v7812)
  t454 = extract<55:48>(v7812)
  t455 = extract<47:40>(v7812)
  t456 = extract<39:32>(v7812)
  t457 = extract<31:24>(v7812)
  t458 = extract<23:16>(v7812)
  t459 = extract<15:8>(v7812)
  t460 = extract<63:56>(v8145)
  t461 = extract<55:48>(v8145)
  t462 = extract<47:40>(v8145)
  t463 = extract<39:32>(v8145)
  t464 = extract<31:24>(v8145)
  t465 = extract<23:16>(v8145)
  t466 = extract<15:8>(v8145)
  t467 = extract<63:56>(v8698)
  t468 = extract<55:48>(v8698)
  t469 = extract<47:40>(v8698)
  t470 = extract<39:32>(v8698)
  t471 = extract<31:24>(v8698)
  t472 = extract<23:16>(v8698)
  t473 = extract<15:8>(v8698)
  t474 = extract<31:0>(v8757)
  t475 = extract<31:0>(v8935)
  t476 = extract<31:0>(v8942)
  t477 = extract<7:0>(v9201)
  t478 = extract<31:24>(v9191)
  t479 = extract<23:16>(v9191)
  t480 = extract<15:8>(v9191)
  t481 = extract<7:0>(v9191)
  t482 = extract<31:0>(v9191)
  t483 = extract<15:8>(v9219)
  t484 = extract<7:0>(v9219)
  t485 = extract<15:0>(v9219)
  t486 = extract<63:56>(v9726)
  t487 = extract<55:48>(v9726)
  t488 = extract<47:40>(v9726)
  t489 = extract<39:32>(v9726)
  t490 = extract<31:24>(v9726)
  t491 = extract<23:16>(v9726)
  t492 = extract<15:8>(v9726)
  t493 = extract<63:56>(v9734)
  t494 = extract<55:48>(v9734)
  t495 = extract<47:40>(v9734)
  t496 = extract<39:32>(v9734)
  t497 = extract<31:24>(v9734)
  t498 = extract<23:16>(v9734)
  t499 = extract<15:8>(v9734)
  t500 = extract<63:56>(v9766)
  t501 = extract<55:48>(v9766)
  t502 = extract<47:40>(v9766)
  t503 = extract<39:32>(v9766)
  t504 = extract<31:24>(v9766)
  t505 = extract<23:16>(v9766)
  t506 = extract<15:8>(v9766)
  t507 = extract<63:56>(v9764)
  t508 = extract<55:48>(v9764)
  t509 = extract<47:40>(v9764)
  t510 = extract<39:32>(v9764)
  t511 = extract<31:24>(v9764)
  t512 = extract<23:16>(v9764)
  t513 = extract<15:8>(v9764)
  t514 = extract<7:0>(v9912)
  t515 = (0x2 * extract<7:0>(v9912))
  t516 = (0x3 * extract<7:0>(v9912))
  t517 = (0x4 * extract<7:0>(v9912))
  t518 = (0x5 * extract<7:0>(v9912))
  t519 = (0x6 * extract<7:0>(v9912))
  t520 = (0x7 * extract<7:0>(v9912))
  t521 = (0x8 * extract<7:0>(v9912))
  t522 = (0x9 * extract<7:0>(v9912))
  t523 = (0xa * extract<7:0>(v9912))
  t524 = (0xb * extract<7:0>(v9912))
  t525 = (0xc * extract<7:0>(v9912))
  t526 = (0xd * extract<7:0>(v9912))
  t527 = (0xe * extract<7:0>(v9912))
  t528 = (0xf * extract<7:0>(v9912))
  t529 = (0x10 * extract<7:0>(v9912))
  t530 = (0x11 * extract<7:0>(v9912))
  t531 = (0x12 * extract<7:0>(v9912))
  t532 = (0x13 * extract<7:0>(v9912))
  t533 = (0x14 * extract<7:0>(v9912))
  t534 = (0x15 * extract<7:0>(v9912))
  t535 = (0x16 * extract<7:0>(v9912))
  t536 = (0x17 * extract<7:0>(v9912))
  t537 = (0x18 * extract<7:0>(v9912))
  t538 = (0x19 * extract<7:0>(v9912))
  t539 = (0x1a * extract<7:0>(v9912))
  t540 = (0x1b * extract<7:0>(v9912))
  t541 = (0x1c * extract<7:0>(v9912))
  t542 = (0x1d * extract<7:0>(v9912))
  t543 = (0x1e * extract<7:0>(v9912))
  t544 = (0x1f * extract<7:0>(v9912))
  t545 = (0x20 * extract<7:0>(v9912))
  t546 = (0x21 * extract<7:0>(v9912))
  t547 = (0x22 * extract<7:0>(v9912))
  t548 = (0x23 * extract<7:0>(v9912))
  t549 = (0x24 * extract<7:0>(v9912))
  t550 = (0x25 * extract<7:0>(v9912))
  t551 = (0x26 * extract<7:0>(v9912))
  t552 = (0x27 * extract<7:0>(v9912))
  t553 = (0x28 * extract<7:0>(v9912))
  t554 = (0x29 * extract<7:0>(v9912))
  t555 = (0x2a * extract<7:0>(v9912))
  t556 = (0x2b * extract<7:0>(v9912))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414ebf5e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14146a3f3: mov rbp, rsp
    rbp = v2770;

    // 0x14146a3fd: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x14146a402: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14146a441: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14146a454: sub rax, rdx
    rax = t1;

    // 0x14146a457: sub rax, rsi
    rax = t2;

    // 0x14146a464: add rcx, rax
    rcx = t3;

    // 0x14146a467: imul rcx, r8
    rcx = v2887;

    // 0x14146a46b: add rsi, rdx
    rsi = t4;

    // 0x14146a46e: add rsi, rcx
    rsi = t5;

    // 0x14146a47b: mov r9, r11
    r9 = v2792;

    // 0x14146a47e: xor r9, rdi
    r9 = t6;

    // 0x14146a481: imul r9, rdi
    r9 = t7;

    // 0x14146a485: mov rax, r9
    rax = v2926;

    // 0x14146a488: shr rax, 0x3c
    rax = t8;

    // 0x14146a48f: mov r15, r10
    r15 = v2794;

    // 0x14146a49e: mov rdx, r9
    rdx = v2926;

    // 0x14146a4a4: shr rdx, cl
    rdx = t9;

    // 0x14146a4a7: mov ecx, eax
    rcx = t10;

    // 0x14146a4a9: shr rdx, cl
    rdx = t11;

    // 0x14146a4ac: xor rdx, r9
    rdx = t12;

    // 0x14146a4b9: mov r10, r11
    r10 = v2792;

    // 0x14146a4bc: xor r10, r9
    r10 = t13;

    // 0x14146a4bf: imul r10, r9
    r10 = t14;

    // 0x14146a4c3: mov rax, r10
    rax = v3008;

    // 0x14146a4c6: shr rax, 0x3c
    rax = t15;

    // 0x14146a4ca: mov r14, r10
    r14 = v3008;

    // 0x14146a4d0: shr r14, cl
    r14 = t16;

    // 0x14146a4d3: mov ecx, eax
    rcx = t17;

    // 0x14146a4d5: shr r14, cl
    r14 = t18;

    // 0x14146a4d8: imul rdx, rdi
    rdx = t19;

    // 0x14146a4dc: xor r14, r10
    r14 = t20;

    // 0x14146a4df: mov eax, dword ptr [r12 + 0x88]
    rax = t21;

    // 0x14146a4e7: shr eax, 0x1f
    rax = t22;

    // 0x14146a4f4: imul r14, r9
    r14 = t23;

    // 0x14146a4f8: mov edi, eax
    rdi = t22;

    // 0x14146a4fa: and dil, r8b
    rdi = t24;

    // 0x14146a4fd: mov r15, r8
    r15 = v2852;

    // 0x14146a500: xor rdx, r14
    rdx = t25;

    // 0x14146a503: mov r8, r14
    r8 = v3084;

    // 0x14146a513: sete r9b
    r9 = t26;

    // 0x14146a521: mov r10, r11
    r10 = v2792;

    // 0x14146a524: mov r14, r11
    r14 = v2792;

    // 0x14146a52e: xor r10, rdx
    r10 = t27;

    // 0x14146a531: imul r10, rdx
    r10 = t28;

    // 0x14146a535: mov rax, r10
    rax = v3144;

    // 0x14146a538: shr rax, 0x3c
    rax = t29;

    // 0x14146a53c: mov r11, r10
    r11 = v3144;

    // 0x14146a549: shr r11, cl
    r11 = t30;

    // 0x14146a54c: mov ecx, eax
    rcx = t31;

    // 0x14146a54e: shr r11, cl
    r11 = t32;

    // 0x14146a551: xor r11, r10
    r11 = t33;

    // 0x14146a554: imul r11, rdx
    r11 = t34;

    // 0x14146a55f: xor r11, r8
    r11 = t35;

    // 0x14146a56f: sete dl
    rdx = t36;

    // 0x14146a57c: mov r11, r14
    r11 = v3124;

    // 0x14146a57f: xor r11, r10
    r11 = t37;

    // 0x14146a582: imul r11, r10
    r11 = t38;

    // 0x14146a586: mov rax, r11
    rax = v3234;

    // 0x14146a589: shr rax, 0x3c
    rax = t39;

    // 0x14146a58d: mov r14, r11
    r14 = v3234;

    // 0x14146a593: shr r14, cl
    r14 = t40;

    // 0x14146a596: mov ecx, eax
    rcx = t41;

    // 0x14146a598: shr r14, cl
    r14 = t42;

    // 0x14146a59b: xor r14, r11
    r14 = t43;

    // 0x14146a59e: imul r14, r10
    r14 = t44;

    // 0x14146a5a2: mov r10, r15
    r10 = v3097;

    // 0x14146a5a9: and r9b, r10b
    r9 = t45;

    // 0x14146a5ac: and r9b, dl
    r9 = t46;

    // 0x14146a5af: xor r14, r8
    r14 = t47;

    // 0x14146a5c4: sete cl
    rcx = t48;

    // 0x14146a5cd: movzx eax, r9b
    rax = t49;

    // 0x14146a5d7: and eax, ecx
    rax = t50;

    // 0x14146a5dd: movzx ecx, dil
    rcx = t51;

    // 0x14146a5e5: mov rdx, rax
    rdx = v3346;

    // 0x14146a5e8: or rdx, rcx
    rdx = t52;

    // 0x14146a5fc: mov rcx, rdx
    rcx = v3381;

    // 0x14146a5ff: or rcx, rax
    rcx = t53;

    // 0x14146a613: imul rax, rcx
    rax = t54;

    // 0x14146a621: add rcx, rax
    rcx = t55;

    // 0x14146a624: imul rcx, qword ptr [r12 + 0x158]
    rcx = t56;

    // 0x14146a634: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14146a63f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14146a64b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14146a657: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14146a663: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x14146a672: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14146a681: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14146a690: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14146a6ae: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14146a6d9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2794;

    // 0x14146a6e7: mov r11, rcx
    r11 = v3619;

    // 0x14146a6ea: mov r9, rcx
    r9 = v3619;

    // 0x14146a6f0: mov rcx, r11
    rcx = v3625;

    // 0x14146a710: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2854;

    // 0x14146a714: sub rbx, rdx
    rbx = t57;

    // 0x14146a71b: add rax, rbx
    rax = t58;

    // 0x14146a71e: sub rax, r15
    rax = t59;

    // 0x14146a72b: add rcx, rax
    rcx = t60;

    // 0x14146a72e: imul rsi, qword ptr [rbp - 0x10]
    rsi = t61;

    // 0x14146a733: add rcx, rsi
    rcx = t62;

    // 0x14146a736: imul rcx, r10
    rcx = v3713;

    // 0x14146a73a: add r15, rdx
    r15 = t63;

    // 0x14146a73d: add r15, rcx
    r15 = t64;

    // 0x14146a74a: mov rax, rdi
    rax = v3610;

    // 0x14146a754: add rdx, rcx
    rdx = t65;

    // 0x14146a75b: mov rcx, r9
    rcx = v3623;

    // 0x14146a75e: sub rcx, rdx
    rcx = t66;

    // 0x14146a772: add r12, rcx
    r12 = t67;

    // 0x14146a784: mov rdi, rcx
    rdi = v3815;

    // 0x14146a787: mov r8, rcx
    r8 = v3815;

    // 0x14146a78a: xor rdi, r13
    rdi = v3822;

    // 0x14146a791: mov rsi, rdi
    rsi = v3835;

    // 0x14146a7a0: mov r10, rdi
    r10 = v3835;

    // 0x14146a7ba: mov r14, r8
    r14 = v3826;

    // 0x14146a7bd: mov rdi, r8
    rdi = v3826;

    // 0x14146a7c0: xor r14, r9
    r14 = v3892;

    // 0x14146a7c7: mov rsi, r14
    rsi = v3905;

    // 0x14146a7ce: mov rax, r14
    rax = v3905;

    // 0x14146a7df: xor rax, r14
    rax = v3905;

    // 0x14146a7e9: mov r8, rax
    r8 = v3949;

    // 0x14146a805: mov r14, rcx
    r14 = v3989;

    // 0x14146a819: mov r9, rdi
    r9 = v3896;

    // 0x14146a81c: mov rdx, rdi
    rdx = v3896;

    // 0x14146a826: xor r9, rax
    r9 = v4004;

    // 0x14146a82d: mov rsi, r9
    rsi = v4028;

    // 0x14146a834: mov r10, r9
    r10 = v4028;

    // 0x14146a876: mov r9, rdx
    r9 = v4008;

    // 0x14146a879: xor r9, rdi
    r9 = v4116;

    // 0x14146a880: mov rsi, r9
    rsi = v4127;

    // 0x14146a887: mov r10, r9
    r10 = v4127;

    // 0x14146a8f2: add rsi, qword ptr [rbp - 0x28]
    rsi = t68;

    // 0x14146a8f6: sub rsi, qword ptr [rbp - 0x40]
    rsi = t69;

    // 0x14146a8fa: imul rdi, qword ptr [rbp - 0x10]
    rdi = t70;

    // 0x14146a8ff: add rsi, rdi
    rsi = t71;

    // 0x14146a911: sub rsi, r12
    rsi = v4285;

    // 0x14146a91e: add rax, rsi
    rax = t72;

    // 0x14146a921: add r12, qword ptr [rbp - 0x20]
    r12 = v3763;

    // 0x14146a925: imul rax, qword ptr [rbp - 0x18]
    rax = v4327;

    // 0x14146a92a: add r12, rax
    r12 = t73;

    // 0x14146a94b: mov rcx, rdx
    rcx = v4357;

    // 0x14146a94e: mov r14, rdx
    r14 = v4357;

    // 0x14146a965: or r12, rcx
    r12 = v4372;

    // 0x14146a96a: mov rcx, rdx
    rcx = v4357;

    // 0x14146a994: mov r10, rdx
    r10 = v4357;

    // 0x14146a997: xor r10, r8
    r10 = v4481;

    // 0x14146a99e: mov rsi, r10
    rsi = v4492;

    // 0x14146a9a5: mov rax, r10
    rax = v4492;

    // 0x14146a9b2: or r12, rdi
    r12 = v4474;

    // 0x14146a9bf: mov r9, rdx
    r9 = v4357;

    // 0x14146a9c2: xor r9, rdi
    r9 = v4532;

    // 0x14146a9c9: mov rsi, r9
    rsi = v4543;

    // 0x14146a9d0: mov r15, r9
    r15 = v4543;

    // 0x14146a9dd: shr r15, cl
    r15 = v4562;

    // 0x14146a9e0: xor rax, r10
    rax = v4492;

    // 0x14146aa23: mov rdi, r14
    rdi = v4381;

    // 0x14146aa26: xor rdi, rax
    rdi = v4643;

    // 0x14146aa2d: mov rsi, rdi
    rsi = v4665;

    // 0x14146aa34: mov r8, rdi
    r8 = v4665;

    // 0x14146aa6d: mov r9, rax
    r9 = v4758;

    // 0x14146aa81: mov rdi, r14
    rdi = v4381;

    // 0x14146aa84: xor rdi, rax
    rdi = v4773;

    // 0x14146aa8b: mov rsi, rdi
    rsi = v4784;

    // 0x14146aa92: mov r8, rdi
    r8 = v4784;

    // 0x14146aaa0: xor r8, rdi
    r8 = v4784;

    // 0x14146aadd: or r13, rax
    r13 = v4884;

    // 0x14146aaf5: lea rcx, [rdx + r12]
    rcx = v4525;

    // 0x14146ab00: sub rax, rdx
    rax = v4926;

    // 0x14146ab03: mov r9, qword ptr [rbp - 0x18]
    r9 = v3097;

    // 0x14146ab07: imul rax, r9
    rax = v4947;

    // 0x14146ab15: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3595;

    // 0x14146ab65: mov r13, rsi
    r13 = v4974;

    // 0x14146abbd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2794;

    // 0x14146abc4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3502;

    // 0x14146abe6: imul rdx, qword ptr [rbp - 0x10]
    rdx = t74;

    // 0x14146ac05: add rax, rdx
    rax = t75;

    // 0x14146ac08: imul rax, r9
    rax = v5301;

    // 0x14146ac5e: mov rcx, r13
    rcx = v5073;

    // 0x14146ad3d: or rdi, rsi
    rdi = v5794;

    // 0x14146ad55: or r12, rax
    r12 = v5819;

    // 0x14146ad62: mov rdi, r12
    rdi = v5826;

    // 0x14146ad65: xor rdi, rdx
    rdi = v5833;

    // 0x14146ad6c: mov rsi, rdi
    rsi = v5844;

    // 0x14146ad73: mov rax, rdi
    rax = v5844;

    // 0x14146ad83: xor rax, rdi
    rax = v5844;

    // 0x14146ad94: mov rdi, r12
    rdi = v5826;

    // 0x14146ad97: xor rdi, rdx
    rdi = v5890;

    // 0x14146ad9e: mov rsi, rdi
    rsi = v5901;

    // 0x14146ada5: mov r13, rdi
    r13 = v5901;

    // 0x14146adb2: xor r13, rdi
    r13 = v5901;

    // 0x14146adf6: mov rdx, r12
    rdx = v5826;

    // 0x14146adf9: xor rdx, rax
    rdx = v6007;

    // 0x14146ae00: mov rsi, rdx
    rsi = v6018;

    // 0x14146ae07: mov rdi, rdx
    rdi = v6018;

    // 0x14146ae49: xor r12, rax
    r12 = v6105;

    // 0x14146ae50: mov rsi, r12
    rsi = v6114;

    // 0x14146ae57: mov rdx, r12
    rdx = v6114;

    // 0x14146ae61: shr rdx, cl
    rdx = v6131;

    // 0x14146ae96: mov r15, qword ptr [rbp - 0x40]
    r15 = v4381;

    // 0x14146ae9a: mov rdx, r15
    rdx = v6200;

    // 0x14146ae9d: xor rdx, rax
    rdx = v6198;

    // 0x14146aea4: mov rsi, rdx
    rsi = v6211;

    // 0x14146aeab: mov r14, rdx
    r14 = v6211;

    // 0x14146aeb8: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4934;

    // 0x14146aebf: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4957;

    // 0x14146aede: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3896;

    // 0x14146aee5: xor rcx, rdx
    rcx = v6264;

    // 0x14146aeec: mov rsi, rcx
    rsi = v6275;

    // 0x14146aef3: mov r13, rcx
    r13 = v6275;

    // 0x14146aef6: mov r9, rcx
    r9 = v6275;

    // 0x14146af2e: mov rax, r15
    rax = v6200;

    // 0x14146af31: xor rax, r9
    rax = v6361;

    // 0x14146af38: mov rsi, rax
    rsi = v6372;

    // 0x14146af3f: mov r8, rax
    r8 = v6372;

    // 0x14146af59: mov rdx, r15
    rdx = v6200;

    // 0x14146af5c: xor rdx, rax
    rdx = v6412;

    // 0x14146af63: mov rsi, rdx
    rsi = v6423;

    // 0x14146af6a: mov rdi, rdx
    rdi = v6423;

    // 0x14146af85: mov r10, r15
    r10 = v6200;

    // 0x14146af88: xor r10, r9
    r10 = v6460;

    // 0x14146af8f: mov rsi, r10
    rsi = v6471;

    // 0x14146af96: mov r11, r10
    r11 = v6471;

    // 0x14146afba: xor r11, r10
    r11 = v6471;

    // 0x14146affc: imul rdi, r12
    rdi = v6598;

    // 0x14146b00a: imul r12, rax
    r12 = v6610;

    // 0x14146b01e: mov rax, qword ptr [rbp - 0x20]
    rax = v4884;

    // 0x14146b026: sub r12, r9
    r12 = v6612;

    // 0x14146b050: mov r10, r15
    r10 = v6200;

    // 0x14146b053: xor r10, rdx
    r10 = v6686;

    // 0x14146b05a: mov rsi, r10
    rsi = v6697;

    // 0x14146b061: mov r11, r10
    r11 = v6697;

    // 0x14146b075: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5309;

    // 0x14146b079: mov r13, qword ptr [rbp - 0x108]
    r13 = v5343;

    // 0x14146b0a5: mov r11, rcx
    r11 = v6779;

    // 0x14146b0b6: xor r15, rax
    r15 = v6799;

    // 0x14146b0bd: mov rsi, r15
    rsi = v6808;

    // 0x14146b0c4: mov r10, r15
    r10 = v6808;

    // 0x14146b0e8: sub r12, r14
    r12 = v6640;

    // 0x14146b0f2: sub r12, rax
    r12 = v6869;

    // 0x14146b102: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3399;

    // 0x14146b109: imul rdx, r15
    rdx = v6899;

    // 0x14146b10d: mov rcx, r12
    rcx = v6889;

    // 0x14146b12a: mov r13, qword ptr [rbp - 0x178]
    r13 = v2792;

    // 0x14146b131: mov rsi, r13
    rsi = v6935;

    // 0x14146b134: xor rsi, rbx
    rsi = t76;

    // 0x14146b137: imul rsi, rbx
    rsi = t77;

    // 0x14146b13b: mov r10, rsi
    r10 = v6946;

    // 0x14146b13e: shr r10, 0x3c
    r10 = t78;

    // 0x14146b142: mov r11, rsi
    r11 = v6946;

    // 0x14146b14b: shr r11, cl
    r11 = t79;

    // 0x14146b14e: mov ecx, r10d
    rcx = t80;

    // 0x14146b151: shr r11, cl
    r11 = t81;

    // 0x14146b154: xor r11, rsi
    r11 = t82;

    // 0x14146b157: imul r11, rbx
    r11 = t83;

    // 0x14146b15b: xor r11, qword ptr [rbp - 0x98]
    r11 = t84;

    // 0x14146b169: mov r10, qword ptr [rbp - 0x70]
    r10 = v3366;

    // 0x14146b16d: imul r8, r10
    r8 = t85;

    // 0x14146b171: add r12, r11
    r12 = t86;

    // 0x14146b174: sub r12, rdx
    r12 = t87;

    // 0x14146b177: sub r12, r8
    r12 = t88;

    // 0x14146b184: add rcx, r12
    rcx = t89;

    // 0x14146b18e: add rdi, r9
    rdi = v7049;

    // 0x14146b191: add rdi, r14
    rdi = v7057;

    // 0x14146b194: add rdi, rax
    rdi = v7065;

    // 0x14146b19a: add rdi, r8
    rdi = t90;

    // 0x14146b1a7: add r12, rdi
    r12 = t91;

    // 0x14146b1aa: mov r11, qword ptr [rbp - 0x78]
    r11 = v3346;

    // 0x14146b1ae: imul rcx, r11
    rcx = t92;

    // 0x14146b1b2: add r12, rcx
    r12 = t93;

    // 0x14146b1bc: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x14146b1ca: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2822;

    // 0x14146b1ce: or rdx, rax
    rdx = v7140;

    // 0x14146b1d1: or rdx, qword ptr [rbp - 0x188]
    rdx = v3381;

    // 0x14146b1de: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4162;

    // 0x14146b1e5: mov rax, rdi
    rax = v7178;

    // 0x14146b1eb: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3476;

    // 0x14146b1f2: sub rcx, rax
    rcx = v7189;

    // 0x14146b1f5: imul rdx, rcx
    rdx = t94;

    // 0x14146b1f9: add rdx, rax
    rdx = v7199;

    // 0x14146b200: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4846;

    // 0x14146b20e: mov rax, qword ptr [rbp - 0x40]
    rax = v4381;

    // 0x14146b212: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3489;

    // 0x14146b219: sub rax, rsi
    rax = t95;

    // 0x14146b228: mov r8, qword ptr [rbp - 0x160]
    r8 = v4211;

    // 0x14146b244: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6779;

    // 0x14146b24a: imul rdx, rax
    rdx = v7235;

    // 0x14146b24e: mov r8, r13
    r8 = v6935;

    // 0x14146b251: mov rax, r13
    rax = v6935;

    // 0x14146b254: sub rax, rsi
    rax = t96;

    // 0x14146b257: mov rcx, rsi
    rcx = v7233;

    // 0x14146b25a: sub rax, rdx
    rax = t97;

    // 0x14146b25d: imul rax, r15
    rax = v7318;

    // 0x14146b261: add rax, rdx
    rax = t98;

    // 0x14146b26e: imul rsi, rcx
    rsi = t99;

    // 0x14146b272: add rcx, rax
    rcx = t100;

    // 0x14146b275: sub rsi, rax
    rsi = t101;

    // 0x14146b278: neg rax
    rax = t102;

    // 0x14146b27b: imul rax, r10
    rax = t103;

    // 0x14146b27f: add rcx, rax
    rcx = t104;

    // 0x14146b282: sub rsi, rax
    rsi = t105;

    // 0x14146b285: imul rsi, r11
    rsi = t106;

    // 0x14146b289: add rsi, rcx
    rsi = t107;

    // 0x14146b28c: mov r10, rdi
    r10 = v7178;

    // 0x14146b28f: sub r8, rdi
    r8 = v7304;

    // 0x14146b292: imul r8, qword ptr [rbp - 0x198]
    r8 = t108;

    // 0x14146b29a: mov rax, qword ptr [rbp - 0x128]
    rax = v5630;

    // 0x14146b2a5: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5595;

    // 0x14146b2ac: or rcx, rax
    rcx = v7416;

    // 0x14146b2c4: or rcx, rax
    rcx = v7443;

    // 0x14146b2e3: add r8, rdi
    r8 = v7410;

    // 0x14146b2e8: mov rax, qword ptr [rbp - 0x110]
    rax = v6176;

    // 0x14146b2f6: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2673;

    // 0x14146b301: mov rax, qword ptr [rbp - 0x48]
    rax = v7203;

    // 0x14146b314: mov rax, qword ptr [rbp - 0x118]
    rax = v6086;

    // 0x14146b321: or rdx, rbx
    rdx = v7291;

    // 0x14146b324: or rdx, qword ptr [rbp - 0x150]
    rdx = v4902;

    // 0x14146b32b: or rdx, rax
    rdx = v7545;

    // 0x14146b32e: mov rsi, rdi
    rsi = v7178;

    // 0x14146b331: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3554;

    // 0x14146b338: or rsi, rax
    rsi = v7577;

    // 0x14146b33b: add rdi, rax
    rdi = v7577;

    // 0x14146b33e: mov r8, rdi
    r8 = v7586;

    // 0x14146b344: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v3528;

    // 0x14146b34b: lea rsi, [r9 + r11]
    rsi = v7604;

    // 0x14146b35d: mov rcx, r10
    rcx = v7400;

    // 0x14146b363: and r8, r12
    r8 = t109;

    // 0x14146b366: shr rax, 0x23
    rax = t110;

    // 0x14146b371: or ebx, eax
    rbx = t111;

    // 0x14146b376: adc r10d, eax
    r10 = t112;

    // 0x14146b37f: sbb r10d, ebx
    r10 = t113;

    // 0x14146b382: shl r10, 0x23
    r10 = t114;

    // 0x14146b386: add r10, rdi
    r10 = v7695;

    // 0x14146b389: sub r9, rdx
    r9 = v7465;

    // 0x14146b38c: add r10, r9
    r10 = v7702;

    // 0x14146b38f: imul r10, r15
    r10 = v7718;

    // 0x14146b393: sub rsi, rdx
    rsi = v7606;

    // 0x14146b396: sub rsi, r10
    rsi = t115;

    // 0x14146b3a3: imul rdi, r11
    rdi = t116;

    // 0x14146b3a7: add rdi, r9
    rdi = v7748;

    // 0x14146b3aa: add rdx, r14
    rdx = v7459;

    // 0x14146b3ad: sub rdi, r10
    rdi = t117;

    // 0x14146b3b0: add rdx, r10
    rdx = v7726;

    // 0x14146b3b3: mov r9, qword ptr [rbp - 0x70]
    r9 = v3366;

    // 0x14146b3b7: imul rsi, r9
    rsi = t118;

    // 0x14146b3bb: sub rdi, rsi
    rdi = t119;

    // 0x14146b3be: add rdx, rsi
    rdx = t120;

    // 0x14146b3c1: mov r10, qword ptr [rbp - 0x78]
    r10 = v3346;

    // 0x14146b3c5: imul rdi, r10
    rdi = t121;

    // 0x14146b3c9: add rdx, rdi
    rdx = t122;

    // 0x14146b3dd: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3595;

    // 0x14146b3e5: mov r12, qword ptr [rbp - 0x18]
    r12 = v6576;

    // 0x14146b3e9: mov rdx, r12
    rdx = v7839;

    // 0x14146b3fe: add rax, rcx
    rax = v7835;

    // 0x14146b41d: add rdx, rcx
    rdx = v7863;

    // 0x14146b425: add rax, rdx
    rax = v7881;

    // 0x14146b428: sub rcx, rdx
    rcx = v7863;

    // 0x14146b459: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3541;

    // 0x14146b464: add rdi, rbx
    rdi = v7915;

    // 0x14146b467: add r8, rbx
    r8 = v7915;

    // 0x14146b46a: add rdx, rcx
    rdx = v7893;

    // 0x14146b46d: add rsi, rcx
    rsi = v7893;

    // 0x14146b470: add rdi, rcx
    rdi = v7893;

    // 0x14146b473: add r8, rcx
    r8 = v7893;

    // 0x14146b47b: add rax, rdx
    rax = v7975;

    // 0x14146b47e: sub rsi, rdx
    rsi = v7951;

    // 0x14146b481: sub rdi, rdx
    rdi = v7959;

    // 0x14146b484: sub r8, rdx
    r8 = v7967;

    // 0x14146b48c: add rax, rsi
    rax = v8011;

    // 0x14146b48f: sub rdi, rsi
    rdi = v7995;

    // 0x14146b492: sub r8, rsi
    r8 = v8003;

    // 0x14146b495: mov rcx, rdi
    rcx = v8023;

    // 0x14146b49c: mov r11, r15
    r11 = v6907;

    // 0x14146b49f: add rax, rcx
    rax = v8041;

    // 0x14146b4a2: sub r8, rcx
    r8 = v8031;

    // 0x14146b4a5: sub rdi, rcx
    rdi = v8023;

    // 0x14146b4ac: add rax, r8
    rax = v8071;

    // 0x14146b4af: sub rdi, r8
    rdi = v8063;

    // 0x14146b4b6: add rdi, rax
    rdi = v8075;

    // 0x14146b4ca: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3567;

    // 0x14146b4d9: add rax, rdx
    rax = v8116;

    // 0x14146b4e3: mov rax, qword ptr [rbp - 0xa8]
    rax = v3448;

    // 0x14146b4fb: mov r10, qword ptr [rbp - 0x40]
    r10 = v4381;

    // 0x14146b4ff: mov rdi, r10
    rdi = v8160;

    // 0x14146b502: xor rdi, rsi
    rdi = v8158;

    // 0x14146b509: mov rdx, rdi
    rdx = v8171;

    // 0x14146b510: mov rax, rdi
    rax = v8171;

    // 0x14146b51d: shr rax, cl
    rax = v8190;

    // 0x14146b531: mov rdi, r10
    rdi = v8160;

    // 0x14146b534: xor rdi, rsi
    rdi = v8217;

    // 0x14146b53b: mov rdx, rdi
    rdx = v8228;

    // 0x14146b542: mov r8, rdi
    r8 = v8228;

    // 0x14146b57e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3580;

    // 0x14146b585: imul rax, rcx
    rax = t123;

    // 0x14146b589: sub rcx, r10
    rcx = v8296;

    // 0x14146b58c: mov rbx, r12
    rbx = v7839;

    // 0x14146b58f: imul rbx, rcx
    rbx = v8302;

    // 0x14146b593: lea rsi, [r10 + rbx]
    rsi = v8312;

    // 0x14146b597: sub rdi, rsi
    rdi = t124;

    // 0x14146b5a4: add rdx, rdi
    rdx = t125;

    // 0x14146b5c4: imul r8, r12
    r8 = v8348;

    // 0x14146b5d9: imul r14, r12
    r14 = v8365;

    // 0x14146b5e7: imul r8, r12
    r8 = v8371;

    // 0x14146b5f9: imul r8, r12
    r8 = v8388;

    // 0x14146b60e: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3463;

    // 0x14146b618: imul r8, r12
    r8 = v8409;

    // 0x14146b620: imul rdi, r12
    rdi = v8340;

    // 0x14146b632: imul r12, rdi
    r12 = v8447;

    // 0x14146b636: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4884;

    // 0x14146b653: add rbx, rdx
    rbx = v8312;

    // 0x14146b656: sub rcx, rbx
    rcx = t126;

    // 0x14146b659: mov rdi, rcx
    rdi = v8492;

    // 0x14146b65c: mov r8, qword ptr [rbp - 0x28]
    r8 = v4295;

    // 0x14146b664: sub r12, r9
    r12 = v8449;

    // 0x14146b67c: sub r12, r9
    r12 = v8508;

    // 0x14146b690: mov r8, qword ptr [rbp - 0x10]
    r8 = v6779;

    // 0x14146b69c: or r8, r11
    r8 = v8045;

    // 0x14146b69f: lea r9, [rbx + rdi]
    r9 = v8484;

    // 0x14146b6a3: neg r9
    r9 = t127;

    // 0x14146b6a6: imul r9, r8
    r9 = v8596;

    // 0x14146b6aa: sub rax, rbx
    rax = t128;

    // 0x14146b6ad: sub rax, r10
    rax = v8608;

    // 0x14146b6b0: sub rax, rdi
    rax = v8616;

    // 0x14146b6b3: add rdi, r9
    rdi = v8604;

    // 0x14146b6b6: sub rax, r9
    rax = t129;

    // 0x14146b6b9: add rdx, rsi
    rdx = v8316;

    // 0x14146b6bc: sub rcx, rdi
    rcx = t130;

    // 0x14146b6bf: add rdx, rdi
    rdx = t131;

    // 0x14146b6c2: mov r11, qword ptr [rbp - 0x70]
    r11 = v3366;

    // 0x14146b6c6: imul rcx, r11
    rcx = t132;

    // 0x14146b6ca: sub rax, rcx
    rax = t133;

    // 0x14146b6cd: add rdx, rcx
    rdx = t134;

    // 0x14146b6d0: imul rax, qword ptr [rbp - 0x78]
    rax = t135;

    // 0x14146b6d5: add rdx, rax
    rdx = t136;

    // 0x14146b6d8: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x14146b6f7: mov r10d, dword ptr [rbp - 0xcc]
    r10 = t137;

    // 0x14146b6fe: and r10b, byte ptr [rbp - 0xd0]
    r10 = t138;

    // 0x14146b712: add r8, qword ptr [rbp - 0x98]
    r8 = t139;

    // 0x14146b75a: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v3989;

    // 0x14146b782: add esi, r8d
    rsi = t140;

    // 0x14146b785: sub sil, bl
    rsi = t141;

    // 0x14146b78b: sub sil, r9b
    rsi = t141;

    // 0x14146b78e: mul r11b
    rax = t142;

    // 0x14146b791: mov ebx, eax
    rbx = t143;

    // 0x14146b793: sub sil, al
    rsi = t144;

    // 0x14146b796: mov eax, esi
    rax = t145;

    // 0x14146b798: mul r10b
    rax = t146;

    // 0x14146b79e: add cl, bl
    rcx = t147;

    // 0x14146b7a0: add cl, al
    rcx = t148;

    // 0x14146b7a2: add cl, 0xfc
    rcx = t149;

    // 0x14146b7a5: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2673;

    // 0x14146b7b3: mov al, byte ptr [rbp - 5]
    rax = t150;

    // 0x14146b7b6: and al, byte ptr [rbp - 0x4c]
    rax = t150;

    // 0x14146b7bc: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v4758;

    // 0x14146b7e4: sub r14, rdi
    r14 = v8367;

    // 0x14146b7fb: shr r8, 8
    r8 = t151;

    // 0x14146b7ff: add r8, rax
    r8 = t152;

    // 0x14146b802: sub rdx, rdi
    rdx = v9078;

    // 0x14146b805: sub r8, rdi
    r8 = v9093;

    // 0x14146b808: add rdi, qword ptr [rbp - 0xa8]
    rdi = v8350;

    // 0x14146b813: sub rdx, rcx
    rdx = v9101;

    // 0x14146b816: sub r8, rcx
    r8 = v9109;

    // 0x14146b819: add rdi, rcx
    rdi = v9117;

    // 0x14146b81c: mov r9, qword ptr [rbp - 0x70]
    r9 = v3366;

    // 0x14146b820: imul rdx, r9
    rdx = t153;

    // 0x14146b824: sub r8, rdx
    r8 = t154;

    // 0x14146b827: add rdi, rdx
    rdi = t155;

    // 0x14146b834: add rax, rdi
    rax = t156;

    // 0x14146b837: mov r10, qword ptr [rbp - 0x78]
    r10 = v3346;

    // 0x14146b83b: imul r8, r10
    r8 = t157;

    // 0x14146b83f: add rax, r8
    rax = t158;

    // 0x14146b842: mov rcx, rax
    rcx = v9191;

    // 0x14146b845: shr rcx, 0x30
    rcx = t159;

    // 0x14146b857: shr rax, 0x20
    rax = t160;

    // 0x14146b877: mov r8, qword ptr [rbp - 0x10]
    r8 = v8790;

    // 0x14146b8bc: add rcx, rdx
    rcx = v9326;

    // 0x14146b8c8: mov rax, rcx
    rax = v9334;

    // 0x14146b904: mov rcx, rax
    rcx = v9404;

    // 0x14146b953: mov rax, rdx
    rax = v9456;

    // 0x14146b961: mov rax, rdx
    rax = v9456;

    // 0x14146b97b: mov r8, qword ptr [rbp - 0x20]
    r8 = v8572;

    // 0x14146b97f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8541;

    // 0x14146b983: sub rdx, r8
    rdx = v9540;

    // 0x14146b993: imul rax, qword ptr [rbp - 0xd8]
    rax = v9552;

    // 0x14146b9ab: imul rcx, r9
    rcx = t161;

    // 0x14146b9af: sub rdx, rcx
    rdx = t162;

    // 0x14146b9b2: mov rdi, rdx
    rdi = v9586;

    // 0x14146b9bf: add rdx, rdi
    rdx = t163;

    // 0x14146b9c2: imul rdx, r10
    rdx = t164;

    // 0x14146b9c6: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8432;

    // 0x14146b9d1: add rdi, qword ptr [rbp - 0x48]
    rdi = v9612;

    // 0x14146b9d5: add rdi, qword ptr [rbp - 0x28]
    rdi = v9620;

    // 0x14146b9d9: add rdi, r8
    rdi = v9628;

    // 0x14146b9df: add rdi, rcx
    rdi = t165;

    // 0x14146b9e2: add rdi, rdx
    rdi = t166;

    // 0x14146b9e5: add rdi, qword ptr [rbp - 0xa0]
    rdi = t167;

    // 0x14146b9f6: add rax, rdi
    rax = t168;

    // 0x14146b9f9: mov r12, r11
    r12 = v8989;

    // 0x14146ba03: pop rbp
    rbp = v2057;

    // 0x1403ef2ec: mov rsp, r12
    rsp = v9686;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7506;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7392;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7469;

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
    r9 = v7812;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8095;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8126;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8145;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8698;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9720;

    // 0x14014ff7b: mov rax, rcx
    rax = v9714;

    // 0x14014ff88: mov r10, rsi
    r10 = v9848;

    // 0x14014ff8b: imul r10, r8
    r10 = t169;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9856;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t170;

    // 0x14014ff96: mov rcx, r10
    rcx = v9856;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t171;

    // 0x14014ff9d: shr rbx, cl
    rbx = t172;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9770;

    // 0x14014ffa3: xor rbx, r10
    rbx = t173;

    // 0x14014ffa6: imul rbx, r8
    rbx = t174;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t175;

    // 0x14014ffad: shl rax, 0x30
    rax = t176;

    // 0x14014ffb1: or rax, r9
    rax = t177;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t178;

    // 0x14014ffc9: neg rcx
    rcx = t179;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t180;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t181;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t182;

    // 0x14014fff8: imul rdx, rbx
    rdx = t183;

    // 0x140150003: sub r9, rdx
    r9 = t184;

    // 0x140150006: mov rdx, rax
    rdx = v9912;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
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
    *(uint8_t*)0x7fff001fee77 = t192;
    *(uint8_t*)0x7fff001fee76 = t193;
    *(uint8_t*)0x7fff001fee75 = t194;
    *(uint8_t*)0x7fff001fee74 = t195;
    *(uint8_t*)0x7fff001fee73 = t196;
    *(uint8_t*)0x7fff001fee72 = t197;
    *(uint8_t*)0x7fff001fee71 = t198;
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
    *(uint8_t*)0x7fff001fee97 = t199;
    *(uint8_t*)0x7fff001fee96 = t200;
    *(uint8_t*)0x7fff001fee95 = t201;
    *(uint8_t*)0x7fff001fee94 = t202;
    *(uint8_t*)0x7fff001fee93 = t203;
    *(uint8_t*)0x7fff001fee92 = t204;
    *(uint8_t*)0x7fff001fee91 = t205;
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
    *(uint8_t*)0x7fff001feecf = t206;
    *(uint8_t*)0x7fff001feece = t207;
    *(uint8_t*)0x7fff001feecd = t208;
    *(uint8_t*)0x7fff001feecc = t209;
    *(uint8_t*)0x7fff001feecb = t210;
    *(uint8_t*)0x7fff001feeca = t211;
    *(uint8_t*)0x7fff001feec9 = t212;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t213;
    *(uint8_t*)0x7fff001fee26 = t214;
    *(uint8_t*)0x7fff001fee25 = t215;
    *(uint8_t*)0x7fff001fee24 = t216;
    *(uint8_t*)0x7fff001fee23 = t217;
    *(uint8_t*)0x7fff001fee22 = t218;
    *(uint8_t*)0x7fff001fee21 = t219;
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
    *(uint8_t*)0x7fff001fef2f = t220;
    *(uint8_t*)0x7fff001fef2e = t221;
    *(uint8_t*)0x7fff001fef2d = t222;
    *(uint8_t*)0x7fff001fef2c = t223;
    *(uint8_t*)0x7fff001fef2b = t224;
    *(uint8_t*)0x7fff001fef2a = t225;
    *(uint8_t*)0x7fff001fef29 = t226;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t227;
    *(uint8_t*)0x7fff001fef3e = t228;
    *(uint8_t*)0x7fff001fef3d = t229;
    *(uint8_t*)0x7fff001fef3c = t230;
    *(uint8_t*)0x7fff001fef3b = t231;
    *(uint8_t*)0x7fff001fef3a = t232;
    *(uint8_t*)0x7fff001fef39 = t233;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t234;
    *(uint8_t*)0x7fff001fef46 = t235;
    *(uint8_t*)0x7fff001fef45 = t236;
    *(uint8_t*)0x7fff001fef44 = t237;
    *(uint8_t*)0x7fff001fef43 = t238;
    *(uint8_t*)0x7fff001fef42 = t239;
    *(uint8_t*)0x7fff001fef41 = t240;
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
    *(uint8_t*)0x7fff001fef67 = t241;
    *(uint8_t*)0x7fff001fef66 = t242;
    *(uint8_t*)0x7fff001fef65 = t243;
    *(uint8_t*)0x7fff001fef64 = t244;
    *(uint8_t*)0x7fff001fef63 = t245;
    *(uint8_t*)0x7fff001fef62 = t246;
    *(uint8_t*)0x7fff001fef61 = t247;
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
    *(uint8_t*)0x7fff001fef97 = t248;
    *(uint8_t*)0x7fff001fef96 = t249;
    *(uint8_t*)0x7fff001fef95 = t250;
    *(uint8_t*)0x7fff001fef94 = t251;
    *(uint8_t*)0x7fff001fef93 = t252;
    *(uint8_t*)0x7fff001fef92 = t253;
    *(uint8_t*)0x7fff001fef91 = t254;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t255;
    *(uint8_t*)0x7fff001fef9e = t256;
    *(uint8_t*)0x7fff001fef9d = t257;
    *(uint8_t*)0x7fff001fef9c = t258;
    *(uint8_t*)0x7fff001fef9b = t259;
    *(uint8_t*)0x7fff001fef9a = t260;
    *(uint8_t*)0x7fff001fef99 = t261;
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
    *(uint8_t*)0x7fff001fefb7 = t262;
    *(uint8_t*)0x7fff001fefb6 = t263;
    *(uint8_t*)0x7fff001fefb5 = t264;
    *(uint8_t*)0x7fff001fefb4 = t265;
    *(uint8_t*)0x7fff001fefb3 = t266;
    *(uint8_t*)0x7fff001fefb2 = t267;
    *(uint8_t*)0x7fff001fefb1 = t268;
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

    // 0x1403ea9bb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414ebf6f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414ebf80: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14146a3f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t241;
    *(uint8_t*)0x7fff001fee36 = t242;
    *(uint8_t*)0x7fff001fee35 = t243;
    *(uint8_t*)0x7fff001fee34 = t244;
    *(uint8_t*)0x7fff001fee33 = t245;
    *(uint8_t*)0x7fff001fee32 = t246;
    *(uint8_t*)0x7fff001fee31 = t247;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14146a423: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7b5032197444b619;

    // 0x14146a429: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2822;

    // 0x14146a43a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7b5032197444b61a;

    // 0x14146a449: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t269;
    *(uint8_t*)0x7fff001fee16 = t270;
    *(uint8_t*)0x7fff001fee15 = t271;
    *(uint8_t*)0x7fff001fee14 = t272;
    *(uint8_t*)0x7fff001fee13 = t273;
    *(uint8_t*)0x7fff001fee12 = t274;
    *(uint8_t*)0x7fff001fee11 = t275;
    *(uint64_t*)0x7fff001fee10 = v2854;

    // 0x14146a492: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x14146a4a7: mov ecx, eax
    *(bytes<0>*)<sym> = t276;

    // 0x14146a4d3: mov ecx, eax
    *(bytes<0>*)<sym> = t277;

    // 0x14146a4df: mov eax, dword ptr [r12 + 0x88]
    *(bytes<0>*)<sym> = t278;

    // 0x14146a4e7: shr eax, 0x1f
    *(bytes<0>*)<sym> = t279;

    // 0x14146a4ea: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
    *(uint64_t*)0x7fff001fee20 = v3057;

    // 0x14146a510: cmp rdx, rax
    *(bytes<0>*)<sym> = t287;

    // 0x14146a527: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t288;
    *(uint8_t*)0x7fff001fecbe = t289;
    *(uint8_t*)0x7fff001fecbd = t290;
    *(uint8_t*)0x7fff001fecbc = t291;
    *(uint8_t*)0x7fff001fecbb = t292;
    *(uint8_t*)0x7fff001fecba = t293;
    *(uint8_t*)0x7fff001fecb9 = t294;
    *(uint64_t*)0x7fff001fecb8 = v2792;

    // 0x14146a54c: mov ecx, eax
    *(bytes<0>*)<sym> = t295;

    // 0x14146a558: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t296;
    *(uint8_t*)0x7fff001fed9e = t297;
    *(uint8_t*)0x7fff001fed9d = t298;
    *(uint8_t*)0x7fff001fed9c = t299;
    *(uint8_t*)0x7fff001fed9b = t300;
    *(uint8_t*)0x7fff001fed9a = t301;
    *(uint8_t*)0x7fff001fed99 = t302;
    *(uint64_t*)0x7fff001fed98 = v3106;

    // 0x14146a56c: cmp r11, rax
    *(bytes<0>*)<sym> = t303;

    // 0x14146a596: mov ecx, eax
    *(bytes<0>*)<sym> = t304;

    // 0x14146a5a5: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3097;

    // 0x14146a5bc: cmp r14, rax
    *(bytes<0>*)<sym> = t305;

    // 0x14146a5c7: mov dword ptr [rbp - 0xcc], ecx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t306;
    *(uint32_t*)0x7fff001fed64 = t307;

    // 0x14146a5cd: movzx eax, r9b
    *(bytes<0>*)<sym> = t308;
    *(bytes<0>*)<sym> = t309;

    // 0x14146a5d1: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = t310;
    *(uint8_t*)0x7fff001fed62 = t311;
    *(uint8_t*)0x7fff001fed61 = t312;
    *(uint8_t*)0x7fff001fed60 = v3334;
    *(uint32_t*)0x7fff001fed60 = v3335;

    // 0x14146a5d7: and eax, ecx
    *(bytes<0>*)<sym> = t313;

    // 0x14146a5d9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t314;
    *(uint8_t*)0x7fff001fedbe = t315;
    *(uint8_t*)0x7fff001fedbd = t316;
    *(uint8_t*)0x7fff001fedbc = t317;
    *(uint8_t*)0x7fff001fedbb = t318;
    *(uint8_t*)0x7fff001fedba = t319;
    *(uint8_t*)0x7fff001fedb9 = t320;
    *(uint64_t*)0x7fff001fedb8 = v3346;

    // 0x14146a5dd: movzx ecx, dil
    *(bytes<0>*)<sym> = t321;
    *(bytes<0>*)<sym> = t322;

    // 0x14146a5e1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t323;
    *(uint8_t*)0x7fff001fedc6 = t324;
    *(uint8_t*)0x7fff001fedc5 = t325;
    *(uint8_t*)0x7fff001fedc4 = t326;
    *(uint8_t*)0x7fff001fedc3 = t327;
    *(uint8_t*)0x7fff001fedc2 = t328;
    *(uint8_t*)0x7fff001fedc1 = t329;
    *(uint64_t*)0x7fff001fedc0 = v3366;

    // 0x14146a5eb: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t330;
    *(uint8_t*)0x7fff001fecae = t331;
    *(uint8_t*)0x7fff001fecad = t332;
    *(uint8_t*)0x7fff001fecac = t333;
    *(uint8_t*)0x7fff001fecab = t334;
    *(uint8_t*)0x7fff001fecaa = t335;
    *(uint8_t*)0x7fff001feca9 = t336;
    *(uint64_t*)0x7fff001feca8 = v3381;

    // 0x14146a5f5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3399;

    // 0x14146a602: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t337;
    *(uint8_t*)0x7fff001fec9e = t338;
    *(uint8_t*)0x7fff001fec9d = t339;
    *(uint8_t*)0x7fff001fec9c = t340;
    *(uint8_t*)0x7fff001fec9b = t341;
    *(uint8_t*)0x7fff001fec9a = t342;
    *(uint8_t*)0x7fff001fec99 = t343;
    *(uint64_t*)0x7fff001fec98 = v3414;

    // 0x14146a62d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t344;
    *(uint8_t*)0x7fff001fed8e = t345;
    *(uint8_t*)0x7fff001fed8d = t346;
    *(uint8_t*)0x7fff001fed8c = t347;
    *(uint8_t*)0x7fff001fed8b = t348;
    *(uint8_t*)0x7fff001fed8a = t349;
    *(uint8_t*)0x7fff001fed89 = t350;
    *(uint64_t*)0x7fff001fed88 = v3448;

    // 0x14146a638: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x8f;
    *(uint8_t*)0x7fff001fed56 = 0xb1;
    *(uint8_t*)0x7fff001fed55 = 0x9e;
    *(uint8_t*)0x7fff001fed54 = 0xf9;
    *(uint8_t*)0x7fff001fed53 = 0x81;
    *(uint8_t*)0x7fff001fed52 = 0x7e;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3463;

    // 0x14146a644: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t351;
    *(uint8_t*)0x7fff001fecb6 = t352;
    *(uint8_t*)0x7fff001fecb5 = t353;
    *(uint8_t*)0x7fff001fecb4 = t354;
    *(uint8_t*)0x7fff001fecb3 = t355;
    *(uint8_t*)0x7fff001fecb2 = t356;
    *(uint8_t*)0x7fff001fecb1 = t357;
    *(uint64_t*)0x7fff001fecb0 = v3476;

    // 0x14146a650: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t358;
    *(uint8_t*)0x7fff001feca6 = t359;
    *(uint8_t*)0x7fff001feca5 = t360;
    *(uint8_t*)0x7fff001feca4 = t361;
    *(uint8_t*)0x7fff001feca3 = t362;
    *(uint8_t*)0x7fff001feca2 = t363;
    *(uint8_t*)0x7fff001feca1 = t364;
    *(uint64_t*)0x7fff001feca0 = v3489;

    // 0x14146a65f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v3502;

    // 0x14146a66b: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3515;

    // 0x14146a67a: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t365;
    *(uint8_t*)0x7fff001fec8e = t366;
    *(uint8_t*)0x7fff001fec8d = t367;
    *(uint8_t*)0x7fff001fec8c = t368;
    *(uint8_t*)0x7fff001fec8b = t369;
    *(uint8_t*)0x7fff001fec8a = t370;
    *(uint8_t*)0x7fff001fec89 = t371;
    *(uint64_t*)0x7fff001fec88 = v3528;

    // 0x14146a689: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3541;

    // 0x14146a698: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t372;
    *(uint8_t*)0x7fff001fec96 = t373;
    *(uint8_t*)0x7fff001fec95 = t374;
    *(uint8_t*)0x7fff001fec94 = t375;
    *(uint8_t*)0x7fff001fec93 = t376;
    *(uint8_t*)0x7fff001fec92 = t377;
    *(uint8_t*)0x7fff001fec91 = t378;
    *(uint64_t*)0x7fff001fec90 = v3554;

    // 0x14146a6a7: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3567;

    // 0x14146a6b6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t379;
    *(uint8_t*)0x7fff001fed86 = t380;
    *(uint8_t*)0x7fff001fed85 = t381;
    *(uint8_t*)0x7fff001fed84 = t382;
    *(uint8_t*)0x7fff001fed83 = t383;
    *(uint8_t*)0x7fff001fed82 = t384;
    *(uint8_t*)0x7fff001fed81 = t385;
    *(uint64_t*)0x7fff001fed80 = v3580;

    // 0x14146a6cb: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3595;

    // 0x14146a717: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t386;
    *(uint8_t*)0x7fff001fee0e = t387;
    *(uint8_t*)0x7fff001fee0d = t388;
    *(uint8_t*)0x7fff001fee0c = t389;
    *(uint8_t*)0x7fff001fee0b = t390;
    *(uint8_t*)0x7fff001fee0a = t391;
    *(uint8_t*)0x7fff001fee09 = t392;
    *(uint64_t*)0x7fff001fee08 = v3664;

    // 0x14146a750: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3745;

    // 0x14146a757: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t393;
    *(uint8_t*)0x7fff001fee16 = t394;
    *(uint8_t*)0x7fff001fee15 = t395;
    *(uint8_t*)0x7fff001fee14 = t396;
    *(uint8_t*)0x7fff001fee13 = t397;
    *(uint8_t*)0x7fff001fee12 = t398;
    *(uint8_t*)0x7fff001fee11 = t399;
    *(uint64_t*)0x7fff001fee10 = v3763;

    // 0x14146a761: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x14146a7fb: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x60;
    *(uint8_t*)0x7fff001fecc6 = 0xde;
    *(uint8_t*)0x7fff001fecc5 = 0xeb;
    *(uint8_t*)0x7fff001fecc4 = 0x8a;
    *(uint8_t*)0x7fff001fecc3 = 0x72;
    *(uint8_t*)0x7fff001fecc2 = 0x1a;
    *(uint8_t*)0x7fff001fecc1 = 0x71;
    *(uint64_t*)0x7fff001fecc0 = v3971;

    // 0x14146a808: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3989;

    // 0x14146a81f: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3896;

    // 0x14146a84b: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xc1;
    *(uint8_t*)0x7fff001fedae = 0x38;
    *(uint8_t*)0x7fff001fedad = 0x8e;
    *(uint8_t*)0x7fff001fedac = 0x46;
    *(uint64_t*)0x7fff001feda8 = v3960;

    // 0x14146a85f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xe1;
    *(uint8_t*)0x7fff001fecce = 0x4c;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0x81;
    *(uint8_t*)0x7fff001feccb = 0x7d;
    *(uint8_t*)0x7fff001fecca = 0x9d;
    *(uint8_t*)0x7fff001fecc9 = 0x35;
    *(uint64_t*)0x7fff001fecc8 = v4092;

    // 0x14146a869: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x14146a8a2: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4162;

    // 0x14146a8c7: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xe0;
    *(uint8_t*)0x7fff001fecd6 = 0x29;
    *(uint8_t*)0x7fff001fecd5 = 0x26;
    *(uint8_t*)0x7fff001fecd4 = 0x2c;
    *(uint8_t*)0x7fff001fecd3 = 0xc1;
    *(uint8_t*)0x7fff001fecd2 = 0xd;
    *(uint8_t*)0x7fff001fecd1 = 0xe8;
    *(uint64_t*)0x7fff001fecd0 = v4211;

    // 0x14146a90d: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v4295;

    // 0x14146a959: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x20;

    // 0x14146a971: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14146aa08: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x14;
    *(uint8_t*)0x7fff001fecee = 0xb3;
    *(uint8_t*)0x7fff001feced = 0xae;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x26;
    *(uint8_t*)0x7fff001fecea = 0x42;
    *(uint8_t*)0x7fff001fece9 = 0xd1;
    *(uint64_t*)0x7fff001fece8 = v4619;

    // 0x14146aa12: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x14146aa1f: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4381;

    // 0x14146aa50: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v4596;

    // 0x14146aa63: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x94;
    *(uint8_t*)0x7fff001fecf6 = 0x86;
    *(uint8_t*)0x7fff001fecf5 = 0x16;
    *(uint8_t*)0x7fff001fecf4 = 0xbf;
    *(uint8_t*)0x7fff001fecf3 = 0x3b;
    *(uint8_t*)0x7fff001fecf2 = 0xaf;
    *(uint8_t*)0x7fff001fecf1 = 0x8b;
    *(uint64_t*)0x7fff001fecf0 = v4740;

    // 0x14146aa70: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4758;

    // 0x14146aabc: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xc6;
    *(uint8_t*)0x7fff001fecfe = 0x59;
    *(uint8_t*)0x7fff001fecfd = 0xe4;
    *(uint8_t*)0x7fff001fecfc = 0x17;
    *(uint8_t*)0x7fff001fecfb = 0xad;
    *(uint8_t*)0x7fff001fecfa = 0x88;
    *(uint8_t*)0x7fff001fecf9 = 0x69;
    *(uint64_t*)0x7fff001fecf8 = v4846;

    // 0x14146aacb: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x14146aad1: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x14146aad9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4884;

    // 0x14146aae0: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4902;

    // 0x14146aaf9: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4934;

    // 0x14146ab0b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xed;
    *(uint64_t*)0x7fff001fed38 = v4957;

    // 0x14146ab6c: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x3fffffdc;

    // 0x14146ab92: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14146ab99: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x1fffdc;

    // 0x14146abac: mov dword ptr [rbp - 0xc4], r10d
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xdc;
    *(uint32_t*)0x7fff001fed6c = 0xffffffdc;

    // 0x14146ac0c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t400;
    *(uint8_t*)0x7fff001fee26 = t401;
    *(uint8_t*)0x7fff001fee25 = t402;
    *(uint8_t*)0x7fff001fee24 = t403;
    *(uint8_t*)0x7fff001fee23 = t404;
    *(uint8_t*)0x7fff001fee22 = t405;
    *(uint8_t*)0x7fff001fee21 = t406;
    *(uint64_t*)0x7fff001fee20 = v5309;

    // 0x14146ac31: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v5343;

    // 0x14146ac44: cmp eax, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x14146ac6f: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x3f;

    // 0x14146ac8e: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14146acae: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14146accf: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5595;

    // 0x14146acd9: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x14146ace6: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5630;

    // 0x14146aced: cmp r11d, edi
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x14146ad04: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14146ad17: cmp dword ptr [rbp - 0x18], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14146ad2f: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14146adc1: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14146addd: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x1f;
    *(uint8_t*)0x7fff001fed16 = 0x46;
    *(uint8_t*)0x7fff001fed15 = 0xf7;
    *(uint8_t*)0x7fff001fed14 = 0xb4;
    *(uint8_t*)0x7fff001fed13 = 0xf0;
    *(uint8_t*)0x7fff001fed12 = 0x58;
    *(uint8_t*)0x7fff001fed11 = 0x55;
    *(uint64_t*)0x7fff001fed10 = v5983;

    // 0x14146ade8: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14146ae2a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x37a7e8112728d94b;

    // 0x14146ae30: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6086;

    // 0x14146ae3b: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14146ae81: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x88;
    *(uint8_t*)0x7fff001fed26 = 0xd3;
    *(uint8_t*)0x7fff001fed25 = 0x79;
    *(uint8_t*)0x7fff001fed24 = 0x3;
    *(uint8_t*)0x7fff001fed23 = 0xcd;
    *(uint8_t*)0x7fff001fed22 = 0x70;
    *(uint8_t*)0x7fff001fed21 = 0x65;
    *(uint64_t*)0x7fff001fed20 = v6176;

    // 0x14146aecd: mov dword ptr [rsi + rcx], r8d
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint8_t*)0x7fff001fed70 = 0xdc;
    *(uint32_t*)0x7fff001fed70 = 0xffffffdc;

    // 0x14146af0b: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x92;
    *(uint8_t*)0x7fff001fedb6 = 0x8;
    *(uint8_t*)0x7fff001fedb5 = 0x43;
    *(uint8_t*)0x7fff001fedb4 = 0x16;
    *(uint8_t*)0x7fff001fedb3 = 0xa8;
    *(uint8_t*)0x7fff001fedb2 = 0xb8;
    *(uint8_t*)0x7fff001fedb1 = 0x41;
    *(uint64_t*)0x7fff001fedb0 = v6314;

    // 0x14146af1d: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x1d;
    *(uint8_t*)0x7fff001feda6 = 0xc1;
    *(uint8_t*)0x7fff001feda5 = 0x29;
    *(uint8_t*)0x7fff001feda4 = 0x1a;
    *(uint8_t*)0x7fff001feda3 = 0x7d;
    *(uint8_t*)0x7fff001feda2 = 0x69;
    *(uint8_t*)0x7fff001feda1 = 0xad;
    *(uint64_t*)0x7fff001feda0 = v6343;

    // 0x14146afdd: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x14146afe6: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v6576;

    // 0x14146b080: mov qword ptr [rsi + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6734;

    // 0x14146b098: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x79d2d59863c850f5;

    // 0x14146b0a8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6779;

    // 0x14146b14e: mov ecx, r10d
    *(bytes<0>*)<sym> = t407;

    // 0x14146b162: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t408;
    *(uint8_t*)0x7fff001fed9e = t409;
    *(uint8_t*)0x7fff001fed9d = t410;
    *(uint8_t*)0x7fff001fed9c = t411;
    *(uint8_t*)0x7fff001fed9b = t412;
    *(uint8_t*)0x7fff001fed9a = t413;
    *(uint8_t*)0x7fff001fed99 = t414;
    *(uint64_t*)0x7fff001fed98 = v6991;

    // 0x14146b1b5: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t415;
    *(uint8_t*)0x7fff001fed96 = t416;
    *(uint8_t*)0x7fff001fed95 = t417;
    *(uint8_t*)0x7fff001fed94 = t418;
    *(uint8_t*)0x7fff001fed93 = t419;
    *(uint8_t*)0x7fff001fed92 = t420;
    *(uint8_t*)0x7fff001fed91 = t421;
    *(uint64_t*)0x7fff001fed90 = v7113;

    // 0x14146b1fc: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t422;
    *(uint8_t*)0x7fff001fedee = t423;
    *(uint8_t*)0x7fff001feded = t424;
    *(uint8_t*)0x7fff001fedec = t425;
    *(uint8_t*)0x7fff001fedeb = t426;
    *(uint8_t*)0x7fff001fedea = t427;
    *(uint8_t*)0x7fff001fede9 = t428;
    *(uint64_t*)0x7fff001fede8 = v7203;

    // 0x14146b2fd: mov qword ptr [r13], r12
    *(uint8_t*)0x7fff001fee47 = t415;
    *(uint8_t*)0x7fff001fee46 = t416;
    *(uint8_t*)0x7fff001fee45 = t417;
    *(uint8_t*)0x7fff001fee44 = t418;
    *(uint8_t*)0x7fff001fee43 = t419;
    *(uint8_t*)0x7fff001fee42 = t420;
    *(uint8_t*)0x7fff001fee41 = t421;
    *(uint64_t*)0x7fff001fee40 = v7113;

    // 0x14146b305: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
    *(uint64_t*)0x7fff001fee48 = v7506;

    // 0x14146b309: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t436;
    *(uint8_t*)0x7fff001fee76 = t437;
    *(uint8_t*)0x7fff001fee75 = t438;
    *(uint8_t*)0x7fff001fee74 = t439;
    *(uint8_t*)0x7fff001fee73 = t440;
    *(uint8_t*)0x7fff001fee72 = t441;
    *(uint8_t*)0x7fff001fee71 = t442;
    *(uint64_t*)0x7fff001fee70 = v7392;

    // 0x14146b30d: mov qword ptr [r13 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t443;
    *(uint8_t*)0x7fff001fee96 = t444;
    *(uint8_t*)0x7fff001fee95 = t445;
    *(uint8_t*)0x7fff001fee94 = t446;
    *(uint8_t*)0x7fff001fee93 = t447;
    *(uint8_t*)0x7fff001fee92 = t448;
    *(uint8_t*)0x7fff001fee91 = t449;
    *(uint64_t*)0x7fff001fee90 = v7469;

    // 0x14146b371: or ebx, eax
    *(bytes<0>*)<sym> = t450;

    // 0x14146b373: cmp r8, rcx
    *(bytes<0>*)<sym> = v7623;

    // 0x14146b376: adc r10d, eax
    *(bytes<0>*)<sym> = t451;

    // 0x14146b37c: cmp r8, rdi
    *(bytes<0>*)<sym> = v7623;

    // 0x14146b37f: sbb r10d, ebx
    *(bytes<0>*)<sym> = t452;

    // 0x14146b3cc: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t453;
    *(uint8_t*)0x7fff001fef2e = t454;
    *(uint8_t*)0x7fff001fef2d = t455;
    *(uint8_t*)0x7fff001fef2c = t456;
    *(uint8_t*)0x7fff001fef2b = t457;
    *(uint8_t*)0x7fff001fef2a = t458;
    *(uint8_t*)0x7fff001fef29 = t459;
    *(uint64_t*)0x7fff001fef28 = v7812;

    // 0x14146b4b9: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8095;

    // 0x14146b4dc: mov qword ptr [r13 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8126;

    // 0x14146b4ea: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t460;
    *(uint8_t*)0x7fff001fef9e = t461;
    *(uint8_t*)0x7fff001fef9d = t462;
    *(uint8_t*)0x7fff001fef9c = t463;
    *(uint8_t*)0x7fff001fef9b = t464;
    *(uint8_t*)0x7fff001fef9a = t465;
    *(uint8_t*)0x7fff001fef99 = t466;
    *(uint64_t*)0x7fff001fef98 = v8145;

    // 0x14146b5c8: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x1f;
    *(uint8_t*)0x7fff001fed8d = 0xdc;
    *(uint8_t*)0x7fff001fed8c = 0x49;
    *(uint8_t*)0x7fff001fed8b = 0x36;
    *(uint8_t*)0x7fff001fed8a = 0xa5;
    *(uint8_t*)0x7fff001fed89 = 0x11;
    *(uint64_t*)0x7fff001fed88 = v8350;

    // 0x14146b5eb: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xc4;
    *(uint8_t*)0x7fff001feddd = 0x5f;
    *(uint8_t*)0x7fff001feddc = 0xca;
    *(uint8_t*)0x7fff001feddb = 0x1a;
    *(uint8_t*)0x7fff001fedda = 0x92;
    *(uint8_t*)0x7fff001fedd9 = 0x2f;
    *(uint64_t*)0x7fff001fedd8 = v8373;

    // 0x14146b5fd: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x3b;
    *(uint8_t*)0x7fff001fed85 = 0xa0;
    *(uint8_t*)0x7fff001fed84 = 0x35;
    *(uint8_t*)0x7fff001fed83 = 0xe5;
    *(uint8_t*)0x7fff001fed82 = 0x6d;
    *(uint8_t*)0x7fff001fed81 = 0xd0;
    *(uint64_t*)0x7fff001fed80 = v8390;

    // 0x14146b61c: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xe9;
    *(uint8_t*)0x7fff001fedd6 = 0x62;
    *(uint8_t*)0x7fff001fedd5 = 0xb8;
    *(uint8_t*)0x7fff001fedd4 = 0x16;
    *(uint8_t*)0x7fff001fedd3 = 0x61;
    *(uint8_t*)0x7fff001fedd2 = 0x7f;
    *(uint8_t*)0x7fff001fedd1 = 0xc7;
    *(uint64_t*)0x7fff001fedd0 = v8417;

    // 0x14146b624: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x91;
    *(uint8_t*)0x7fff001fedfe = 0xbb;
    *(uint8_t*)0x7fff001fedfd = 0xac;
    *(uint8_t*)0x7fff001fedfc = 0x6;
    *(uint8_t*)0x7fff001fedfb = 0x3c;
    *(uint8_t*)0x7fff001fedfa = 0xa9;
    *(uint8_t*)0x7fff001fedf9 = 0x8e;
    *(uint64_t*)0x7fff001fedf8 = v8432;

    // 0x14146b64f: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8469;

    // 0x14146b678: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8526;

    // 0x14146b67f: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x6e;
    *(uint8_t*)0x7fff001fee1e = 0x44;
    *(uint8_t*)0x7fff001fee1d = 0x53;
    *(uint8_t*)0x7fff001fee1c = 0xf9;
    *(uint8_t*)0x7fff001fee1b = 0xc3;
    *(uint8_t*)0x7fff001fee1a = 0x56;
    *(uint8_t*)0x7fff001fee19 = 0x71;
    *(uint64_t*)0x7fff001fee18 = v8541;

    // 0x14146b698: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8572;

    // 0x14146b6df: mov qword ptr [rax + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t467;
    *(uint8_t*)0x7fff001fefb6 = t468;
    *(uint8_t*)0x7fff001fefb5 = t469;
    *(uint8_t*)0x7fff001fefb4 = t470;
    *(uint8_t*)0x7fff001fefb3 = t471;
    *(uint8_t*)0x7fff001fefb2 = t472;
    *(uint8_t*)0x7fff001fefb1 = t473;
    *(uint64_t*)0x7fff001fefb0 = v8698;

    // 0x14146b6f7: mov r10d, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t307;

    // 0x14146b72d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8790;

    // 0x14146b754: mov dword ptr [rbp - 0x2c], eax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x14146b782: add esi, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x14146b791: mov ebx, eax
    *(bytes<0>*)<sym> = t475;

    // 0x14146b796: mov eax, esi
    *(bytes<0>*)<sym> = t476;

    // 0x14146b849: mov byte ptr [r11 + 0x19f], cl
    *(uint8_t*)0x7fff001fefdf = t477;
    *(uint8_t*)0x7fff001fefdf = t477;

    // 0x14146b850: mov dword ptr [r11 + 0x199], eax
    *(uint8_t*)0x7fff001fefdc = t478;
    *(uint8_t*)0x7fff001fefdb = t479;
    *(uint8_t*)0x7fff001fefda = t480;
    *(uint8_t*)0x7fff001fefd9 = t481;
    *(uint32_t*)0x7fff001fefd9 = t482;

    // 0x14146b85b: mov word ptr [r11 + 0x19d], ax
    *(uint8_t*)0x7fff001fefde = t483;
    *(uint8_t*)0x7fff001fefdd = t484;
    *(uint16_t*)0x7fff001fefdd = t485;

    // 0x14146b8d6: mov dword ptr [r11 + 0x1a1], ecx
    *(uint32_t*)0x7fff001fefe1 = 0xfe134d49;

    // 0x14146b8e1: mov word ptr [r11 + 0x1a5], cx
    *(uint16_t*)0x7fff001fefe5 = 0x2195;

    // 0x14146b912: mov dword ptr [r11 + 0x1a9], eax
    *(uint32_t*)0x7fff001fefe9 = 0xa31a20a7;

    // 0x14146b91d: mov word ptr [r11 + 0x1ad], ax
    *(uint16_t*)0x7fff001fefed = 0xd90b;

    // 0x14146b968: mov word ptr [r11 + 0x1b5], dx
    *(uint16_t*)0x7fff001feff5 = 0x82cf;

    // 0x14146b974: mov dword ptr [r11 + 0x1b1], eax
    *(uint32_t*)0x7fff001feff1 = 0xc5c7be9f;

    // 0x1403ef2ef: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x1403ef2f4;

    // 0x1403ef2fc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x1403ef300;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t486;
    *(uint8_t*)0x7fff001feff6 = t487;
    *(uint8_t*)0x7fff001feff5 = t488;
    *(uint8_t*)0x7fff001feff4 = t489;
    *(uint8_t*)0x7fff001feff3 = t490;
    *(uint8_t*)0x7fff001feff2 = t491;
    *(uint8_t*)0x7fff001feff1 = t492;
    *(uint64_t*)0x7fff001feff0 = v9726;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t493;
    *(uint8_t*)0x7fff001fefee = t494;
    *(uint8_t*)0x7fff001fefed = t495;
    *(uint8_t*)0x7fff001fefec = t496;
    *(uint8_t*)0x7fff001fefeb = t497;
    *(uint8_t*)0x7fff001fefea = t498;
    *(uint8_t*)0x7fff001fefe9 = t499;
    *(uint64_t*)0x7fff001fefe8 = v9734;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t500;
    *(uint8_t*)0x7fff001fefe6 = t501;
    *(uint8_t*)0x7fff001fefe5 = t502;
    *(uint8_t*)0x7fff001fefe4 = t503;
    *(uint8_t*)0x7fff001fefe3 = t504;
    *(uint8_t*)0x7fff001fefe2 = t505;
    *(uint8_t*)0x7fff001fefe1 = t506;
    *(uint64_t*)0x7fff001fefe0 = v9766;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t507;
    *(uint8_t*)0x7fff001fefde = t508;
    *(uint8_t*)0x7fff001fefdd = t509;
    *(uint8_t*)0x7fff001fefdc = t510;
    *(uint8_t*)0x7fff001fefdb = t511;
    *(uint8_t*)0x7fff001fefda = t512;
    *(uint8_t*)0x7fff001fefd9 = t513;
    *(uint64_t*)0x7fff001fefd8 = v9764;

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
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;
```
