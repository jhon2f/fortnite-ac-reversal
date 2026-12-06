# Devirtualized pseudocode — chain bdll_1803f520e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f520e` |
| seed | `0x6859f9e692b3f851` |
| insns_emulated | `3727` |
| expected_insns | `1000` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8a0e206b2d22419b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 986 |
| raw mem_writes | 6553 |
| stmts after lifting | 2401 |
| constant-only writes before fold | 1281 |
| constant-only writes after fold  | 1281 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 627 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x8a0e206b2d222d35
   rcx = 0x561b74a1755c5c4e
   rdx = 0x8f119f3881ea0d66
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8a0e206b2d22419d
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = (v2945 ^ v2943)
    t3 = (v2947 * v2943)
    t4 = (v2958 >> 0x3c)
    t5 = (v2967 >> 0x20)
    t6 = (v2969 >> (zext<64>(extract<7:0>(v2960)) & 0x3f))
    t7 = (v2976 ^ v2954)
    t8 = (v2992 ^ v2990)
    t9 = (v2994 * v2990)
   t10 = (v3005 >> 0x3c)
   t11 = (v3014 >> 0x20)
   t12 = (v3016 >> (zext<64>(extract<7:0>(v3007)) & 0x3f))
   t13 = (v2983 * v2943)
   t14 = (v3023 ^ v3001)
   t15 = (v3034 * v2990)
   t16 = (v3041 ^ v3030)
   t17 = concat(0x0, ((v3067 == 1) ? 0x1 : 0x0))
   t18 = (v3097 ^ v3084)
   t19 = (v3099 * v3084)
   t20 = (v3110 >> 0x3c)
   t21 = (v3119 >> 0x20)
   t22 = (v3121 >> (zext<64>(extract<7:0>(v3112)) & 0x3f))
   t23 = (v3128 ^ v3106)
   t24 = (v3135 * v3084)
   t25 = (v3142 ^ v3030)
   t26 = concat(extract<63:8>(v2055), ((v3161 == 1) ? 0x1 : 0x0))
   t27 = (v3171 ^ v3169)
   t28 = (v3173 * v3169)
   t29 = (v3184 >> 0x3c)
   t30 = (v3193 >> 0x20)
   t31 = (v3195 >> (zext<64>(extract<7:0>(v3186)) & 0x3f))
   t32 = (v3202 ^ v3180)
   t33 = (v3209 * v3169)
   t34 = zext<?>(v3220)
   t35 = concat(extract<63:8>(v3221), (((v3161 == 1) ? 0x1 : 0x0) & ((v3067 == 1) ? 0x1 : 0x0)))
   t36 = (v3216 ^ v3030)
   t37 = concat(0x0, ((v3245 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3259)
   t39 = zext<?>(v3262)
   t40 = (v3281 * v3263)
   t41 = (v3283 + v2234)
   t42 = (v3378 & v3376)
   t43 = (0x8 + v3374)
   t44 = (v3387 & v3376)
   t45 = (v3396 >> 0x27)
   t46 = zext<?>(v3413)
   t47 = zext<?>(v3416)
   t48 = (v3417 << 0x27)
   t49 = (v3602 | v3389)
   t50 = (v3616 - v3618)
   t51 = zext<?>(v3632)
   t52 = zext<?>(v3635)
   t53 = (v3581 >> 0x1f)
   t54 = concat(0x0, ((v3672 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v3680)
   t56 = (v3689 << 0x1f)
   t57 = (v3636 | v3691)
   t58 = (v3705 >> 0x3e)
   t59 = concat(extract<63:8>(v3681), ((v3719 == 1) ? 0x1 : 0x0))
   t60 = concat(0x0, (((v3672 == 1) ? 0x1 : 0x0) & ((v3719 == 1) ? 0x1 : 0x0)))
   t61 = concat(0x0, ((((v3672 == 1) ? 0x1 : 0x0) & ((v3719 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3707)))
   t62 = (v3738 & v3698)
   t63 = zext<?>(v3748)
   t64 = (v3749 << 0x3e)
   t65 = (v3740 | v3751)
   t66 = (v3618 - v3758)
   t67 = (v3609 - v3758)
   t68 = (0x10 + v3374)
   t69 = (v4012 & v3856)
   t70 = zext<?>(v4031)
   t71 = (v4032 << 0x27)
   t72 = (v4049 ^ v4047)
   t73 = (v4051 * v4047)
   t74 = (v4062 >> 0x3c)
   t75 = (v4071 >> 0x20)
   t76 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
   t77 = (v4029 - v4087)
   t78 = (v4089 + v4040)
   t79 = (v4080 ^ v4058)
   t80 = (v4114 * v4047)
   t81 = (v4158 ^ v3030)
   t82 = (v4257 + v4162)
   t83 = (v4259 * v3263)
   t84 = (v4293 - v4267)
   t85 = (v4601 - v4593)
   t86 = (v4611 + v4603)
   t87 = (v5061 - v5053)
   t88 = (v5082 + v5063)
   t89 = (v5120 ^ v5118)
   t90 = (v5122 * v5118)
   t91 = (v5133 >> 0x3c)
   t92 = (v5142 >> 0x20)
   t93 = (v5144 >> (zext<64>(extract<7:0>(v5135)) & 0x3f))
   t94 = (v5151 ^ v5129)
   t95 = (v5168 * v5118)
   t96 = (v5181 ^ v5179)
   t97 = (v5183 * v5179)
   t98 = (v5194 >> 0x3c)
   t99 = (v5203 >> 0x20)
  t100 = (v5205 >> (zext<64>(extract<7:0>(v5196)) & 0x3f))
  t101 = (v5212 ^ v5190)
  t102 = (v5219 * v5179)
  t103 = (v5175 ^ v5226)
  t104 = (v5237 ^ v5230)
  t105 = (v5261 ^ v5259)
  t106 = (v5263 * v5259)
  t107 = (v5274 >> 0x3c)
  t108 = (v5283 >> 0x20)
  t109 = (v5285 >> (zext<64>(extract<7:0>(v5276)) & 0x3f))
  t110 = (v5292 ^ v5270)
  t111 = (v5299 * v5259)
  t112 = (v5306 ^ v5226)
  t113 = (v5319 ^ v5317)
  t114 = (v5321 * v5317)
  t115 = (v5332 >> 0x3c)
  t116 = (v5341 >> 0x20)
  t117 = (v5343 >> (zext<64>(extract<7:0>(v5334)) & 0x3f))
  t118 = (v5357 ^ v5310)
  t119 = (v5350 ^ v5328)
  t120 = (v5379 * v5317)
  t121 = (v5386 ^ v5226)
  t122 = (v5397 ^ v5390)
  t123 = (v5430 - v5166)
  t124 = (v5470 | v5246)
  t125 = (v5472 | v5406)
  t126 = concat(0x0, ((v5491 == 1) ? 0x1 : 0x0))
  t127 = (v3374 ^ v5495)
  t128 = (v5497 * v5495)
  t129 = (v5508 >> 0x3c)
  t130 = (v5517 >> 0x20)
  t131 = (v5519 >> (zext<64>(extract<7:0>(v5510)) & 0x3f))
  t132 = (v5526 ^ v5504)
  t133 = (v5554 * v5495)
  t134 = (v5561 ^ v5226)
  t135 = (v5585 - v5583)
  t136 = (v5595 + v5587)
  t137 = -(v5583)
  t138 = (v6135 + v6127)
  t139 = (v6145 + v3425)
  t140 = (v6225 - v6223)
  t141 = (v6227 - v6216)
  t142 = (v6245 + v6243)
  t143 = (v6360 + v6346)
  t144 = (v6398 - v6223)
  t145 = (v6400 - v6391)
  t146 = (v6416 + v6408)
  t147 = (v6428 * v6418)
  t148 = (v6445 - v6430)
  t149 = (v6461 + v6453)
  t150 = (v6418 - v6430)
  t151 = (v6471 + v6430)
  t152 = (v6517 + v6509)
  t153 = (v6571 ^ v6579)
  t154 = (v6588 - v6581)
  t155 = (v6598 * v6590)
  t156 = (v6606 - v6581)
  t157 = (v6632 - v6600)
  t158 = (v6590 - v6600)
  t159 = (v6600 + v6581)
  t160 = (v6718 * v6579)
  t161 = (v6752 - v6581)
  t162 = (v6829 * v6809)
  t163 = (v6861 * v6863)
  t164 = (v6881 | v5359)
  t165 = (v6883 | v5239)
  t166 = (0x5c79 + (v6897 + v6899))
  t167 = concat(extract<63:8>(v6873), ((v6895 == 0) ? 0x1 : 0x0))
  t168 = concat(0x0, (0x1 | ((v6895 == 0) ? 0x1 : 0x0)))
  t169 = zext<?>(v7033)
  t170 = (v7043 * v7036)
  t171 = (v7049 + v7045)
  t172 = (v7078 + v2794)
  t173 = (v7114 + v7108)
  t174 = (v7120 - v7108)
  t175 = zext<?>(v7212)
  t176 = concat(extract<63:8>(v7213), (((v3245 == 1) ? 0x1 : 0x0) & ((v3161 == 1) ? 0x1 : 0x0)))
  t177 = zext<?>(v7223)
  t178 = zext<?>(v7228)
  t179 = (v7395 - v7393)
  t180 = (v7405 + v7397)
  t181 = (v7423 - v7421)
  t182 = (v7433 + v7425)
  t183 = (v7457 - v7449)
  t184 = (v7481 - v7473)
  t185 = (v7491 + v7483)
  t186 = -(v7473)
  t187 = (v7521 + v7513)
  t188 = (v7531 + v3425)
  t189 = (v7573 + v7565)
  t190 = (v7606 * v3263)
  t191 = (v7612 + v7608)
  t192 = (v6897 + v7626)
  t193 = (v7646 + v7654)
  t194 = (v7670 + v7662)
  t195 = (v7692 + v7684)
  t196 = (v7706 + v7654)
  t197 = (v7774 + v7766)
  t198 = (v7776 + v6901)
  t199 = (v7996 * v7994)
  t200 = (v8002 >> 0x20)
  t201 = (v8011 >> 0x3c)
  t202 = (v8004 >> (zext<64>(extract<7:0>(v8013)) & 0x3f))
  t203 = (v8020 ^ v7998)
  t204 = (v8027 * v7994)
  t205 = (v8034 ^ v7836)
  t206 = (v8062 * v8038)
  t207 = (v8068 ^ v7836)
  t208 = (v8070 ^ v8064)
  t209 = (v8084 * v8038)
  t210 = (v8090 ^ v8086)
  t211 = (v8038 * v7992)
  t212 = (v8129 - v8125)
  t213 = extract<63:56>(v2059)
  t214 = extract<55:48>(v2059)
  t215 = extract<47:40>(v2059)
  t216 = extract<39:32>(v2059)
  t217 = extract<31:24>(v2059)
  t218 = extract<23:16>(v2059)
  t219 = extract<15:8>(v2059)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2056)
  t228 = extract<55:48>(v2056)
  t229 = extract<47:40>(v2056)
  t230 = extract<39:32>(v2056)
  t231 = extract<31:24>(v2056)
  t232 = extract<23:16>(v2056)
  t233 = extract<15:8>(v2056)
  t234 = extract<63:56>(v2048)
  t235 = extract<55:48>(v2048)
  t236 = extract<47:40>(v2048)
  t237 = extract<39:32>(v2048)
  t238 = extract<31:24>(v2048)
  t239 = extract<23:16>(v2048)
  t240 = extract<15:8>(v2048)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v2055)
  t249 = extract<55:48>(v2055)
  t250 = extract<47:40>(v2055)
  t251 = extract<39:32>(v2055)
  t252 = extract<31:24>(v2055)
  t253 = extract<23:16>(v2055)
  t254 = extract<15:8>(v2055)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2247)
  t270 = extract<55:48>(v2247)
  t271 = extract<47:40>(v2247)
  t272 = extract<39:32>(v2247)
  t273 = extract<31:24>(v2247)
  t274 = extract<23:16>(v2247)
  t275 = extract<15:8>(v2247)
  t276 = extract<63:56>(v2058)
  t277 = extract<55:48>(v2058)
  t278 = extract<47:40>(v2058)
  t279 = extract<39:32>(v2058)
  t280 = extract<31:24>(v2058)
  t281 = extract<23:16>(v2058)
  t282 = extract<15:8>(v2058)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2057)
  t291 = extract<55:48>(v2057)
  t292 = extract<47:40>(v2057)
  t293 = extract<39:32>(v2057)
  t294 = extract<31:24>(v2057)
  t295 = extract<23:16>(v2057)
  t296 = extract<15:8>(v2057)
  t297 = (v3045 - v3052)
  t298 = extract<63:56>(v2794)
  t299 = extract<55:48>(v2794)
  t300 = extract<47:40>(v2794)
  t301 = extract<39:32>(v2794)
  t302 = extract<31:24>(v2794)
  t303 = extract<23:16>(v2794)
  t304 = extract<15:8>(v2794)
  t305 = (v3146 - v3153)
  t306 = ((v3161 == 1) ? 0x1 : 0x0)
  t307 = extract<31:0>(v3163)
  t308 = (v3230 - v3237)
  t309 = ((v3245 == 1) ? 0x1 : 0x0)
  t310 = extract<31:0>(v3249)
  t311 = (((v3161 == 1) ? 0x1 : 0x0) & ((v3067 == 1) ? 0x1 : 0x0))
  t312 = zext<?>(v3258)
  t313 = (v3259 & extract<31:0>(v3249))
  t314 = extract<63:56>(v3263)
  t315 = extract<55:48>(v3263)
  t316 = extract<47:40>(v3263)
  t317 = extract<39:32>(v3263)
  t318 = extract<31:24>(v3262)
  t319 = extract<23:16>(v3262)
  t320 = extract<15:8>(v3262)
  t321 = extract<63:56>(v3287)
  t322 = extract<55:48>(v3287)
  t323 = extract<47:40>(v3287)
  t324 = extract<39:32>(v3287)
  t325 = extract<31:24>(v3287)
  t326 = extract<23:16>(v3287)
  t327 = extract<15:8>(v3287)
  t328 = (v3389 - v3380)
  t329 = extract<31:0>(v3398)
  t330 = (v3413 + zext<?>(v3407))
  t331 = extract<63:56>(v3438)
  t332 = extract<55:48>(v3438)
  t333 = extract<47:40>(v3438)
  t334 = extract<39:32>(v3438)
  t335 = extract<31:24>(v3438)
  t336 = extract<23:16>(v3438)
  t337 = extract<15:8>(v3438)
  t338 = extract<63:56>(v3451)
  t339 = extract<55:48>(v3451)
  t340 = extract<47:40>(v3451)
  t341 = extract<39:32>(v3451)
  t342 = extract<31:24>(v3451)
  t343 = extract<23:16>(v3451)
  t344 = extract<15:8>(v3451)
  t345 = extract<63:56>(v3464)
  t346 = extract<55:48>(v3464)
  t347 = extract<47:40>(v3464)
  t348 = extract<39:32>(v3464)
  t349 = extract<31:24>(v3464)
  t350 = extract<23:16>(v3464)
  t351 = extract<15:8>(v3464)
  t352 = extract<63:56>(v3477)
  t353 = extract<55:48>(v3477)
  t354 = extract<47:40>(v3477)
  t355 = extract<39:32>(v3477)
  t356 = extract<31:24>(v3477)
  t357 = extract<23:16>(v3477)
  t358 = extract<15:8>(v3477)
  t359 = extract<63:56>(v3503)
  t360 = extract<55:48>(v3503)
  t361 = extract<47:40>(v3503)
  t362 = extract<39:32>(v3503)
  t363 = extract<31:24>(v3503)
  t364 = extract<23:16>(v3503)
  t365 = extract<15:8>(v3503)
  t366 = extract<63:56>(v3529)
  t367 = extract<55:48>(v3529)
  t368 = extract<47:40>(v3529)
  t369 = extract<39:32>(v3529)
  t370 = extract<31:24>(v3529)
  t371 = extract<23:16>(v3529)
  t372 = extract<15:8>(v3529)
  t373 = extract<31:0>((0x10 + v3581))
  t374 = (v3632 & 0x7fffffff)
  t375 = extract<63:56>(v3581)
  t376 = extract<55:48>(v3581)
  t377 = extract<47:40>(v3581)
  t378 = extract<39:32>(v3581)
  t379 = extract<31:24>(v3581)
  t380 = extract<23:16>(v3581)
  t381 = extract<15:8>(v3581)
  t382 = (v3635 - 0x10)
  t383 = (extract<31:0>(v3656) + extract<31:0>(v3678))
  t384 = (v3680 & 0x7fffffff)
  t385 = ((((v3672 == 1) ? 0x1 : 0x0) & ((v3719 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3707))
  t386 = zext<?>(v3747)
  t387 = extract<63:56>(v3758)
  t388 = extract<55:48>(v3758)
  t389 = extract<47:40>(v3758)
  t390 = extract<39:32>(v3758)
  t391 = extract<31:24>(v3758)
  t392 = extract<23:16>(v3758)
  t393 = extract<15:8>(v3758)
  t394 = (v4014 - v3380)
  t395 = (extract<31:0>(v3398) + zext<?>(v4023))
  t396 = extract<63:56>(v4162)
  t397 = extract<55:48>(v4162)
  t398 = extract<47:40>(v4162)
  t399 = extract<39:32>(v4162)
  t400 = extract<31:24>(v4162)
  t401 = extract<23:16>(v4162)
  t402 = extract<15:8>(v4162)
  t403 = extract<63:56>(v5239)
  t404 = extract<55:48>(v5239)
  t405 = extract<47:40>(v5239)
  t406 = extract<39:32>(v5239)
  t407 = extract<31:24>(v5239)
  t408 = extract<23:16>(v5239)
  t409 = extract<15:8>(v5239)
  t410 = extract<63:56>(v5359)
  t411 = extract<55:48>(v5359)
  t412 = extract<47:40>(v5359)
  t413 = extract<39:32>(v5359)
  t414 = extract<31:24>(v5359)
  t415 = extract<23:16>(v5359)
  t416 = extract<15:8>(v5359)
  t417 = extract<63:56>(v5399)
  t418 = extract<55:48>(v5399)
  t419 = extract<47:40>(v5399)
  t420 = extract<39:32>(v5399)
  t421 = extract<31:24>(v5399)
  t422 = extract<23:16>(v5399)
  t423 = extract<15:8>(v5399)
  t424 = extract<63:56>(v5166)
  t425 = extract<55:48>(v5166)
  t426 = extract<47:40>(v5166)
  t427 = extract<39:32>(v5166)
  t428 = extract<31:24>(v5166)
  t429 = extract<23:16>(v5166)
  t430 = extract<15:8>(v5166)
  t431 = extract<63:56>(v5565)
  t432 = extract<55:48>(v5565)
  t433 = extract<47:40>(v5565)
  t434 = extract<39:32>(v5565)
  t435 = extract<31:24>(v5565)
  t436 = extract<23:16>(v5565)
  t437 = extract<15:8>(v5565)
  t438 = extract<63:56>(v6193)
  t439 = extract<55:48>(v6193)
  t440 = extract<47:40>(v6193)
  t441 = extract<39:32>(v6193)
  t442 = extract<31:24>(v6193)
  t443 = extract<23:16>(v6193)
  t444 = extract<15:8>(v6193)
  t445 = extract<63:56>(v6368)
  t446 = extract<55:48>(v6368)
  t447 = extract<47:40>(v6368)
  t448 = extract<39:32>(v6368)
  t449 = extract<31:24>(v6368)
  t450 = extract<23:16>(v6368)
  t451 = extract<15:8>(v6368)
  t452 = extract<63:56>(v6901)
  t453 = extract<55:48>(v6901)
  t454 = extract<47:40>(v6901)
  t455 = extract<39:32>(v6901)
  t456 = extract<31:24>(v6901)
  t457 = extract<23:16>(v6901)
  t458 = extract<15:8>(v6901)
  t459 = extract<63:56>(v6927)
  t460 = extract<55:48>(v6927)
  t461 = extract<47:40>(v6927)
  t462 = extract<39:32>(v6927)
  t463 = extract<31:24>(v6927)
  t464 = extract<23:16>(v6927)
  t465 = extract<15:8>(v6927)
  t466 = extract<63:56>(v6552)
  t467 = extract<55:48>(v6552)
  t468 = extract<47:40>(v6552)
  t469 = extract<39:32>(v6552)
  t470 = extract<31:24>(v6552)
  t471 = extract<23:16>(v6552)
  t472 = extract<15:8>(v6552)
  t473 = extract<63:56>(v6690)
  t474 = extract<55:48>(v6690)
  t475 = extract<47:40>(v6690)
  t476 = extract<39:32>(v6690)
  t477 = extract<31:24>(v6690)
  t478 = extract<23:16>(v6690)
  t479 = extract<15:8>(v6690)
  t480 = extract<63:56>(v6744)
  t481 = extract<55:48>(v6744)
  t482 = extract<47:40>(v6744)
  t483 = extract<39:32>(v6744)
  t484 = extract<31:24>(v6744)
  t485 = extract<23:16>(v6744)
  t486 = extract<15:8>(v6744)
  t487 = extract<63:56>(v6773)
  t488 = extract<55:48>(v6773)
  t489 = extract<47:40>(v6773)
  t490 = extract<39:32>(v6773)
  t491 = extract<31:24>(v6773)
  t492 = extract<23:16>(v6773)
  t493 = extract<15:8>(v6773)
  t494 = extract<63:56>(v6853)
  t495 = extract<55:48>(v6853)
  t496 = extract<47:40>(v6853)
  t497 = extract<39:32>(v6853)
  t498 = extract<31:24>(v6853)
  t499 = extract<23:16>(v6853)
  t500 = extract<15:8>(v6853)
  t501 = extract<63:56>(v6873)
  t502 = extract<55:48>(v6873)
  t503 = extract<47:40>(v6873)
  t504 = extract<39:32>(v6873)
  t505 = extract<31:24>(v6873)
  t506 = extract<23:16>(v6873)
  t507 = extract<15:8>(v6873)
  t508 = (0x1 | ((v6895 == 0) ? 0x1 : 0x0))
  t509 = zext<?>(v7032)
  t510 = (((v3245 == 1) ? 0x1 : 0x0) & ((v3161 == 1) ? 0x1 : 0x0))
  t511 = zext<?>(v7222)
  t512 = (extract<31:0>(v7226) & v7223)
  t513 = extract<63:56>(v7144)
  t514 = extract<55:48>(v7144)
  t515 = extract<47:40>(v7144)
  t516 = extract<39:32>(v7144)
  t517 = extract<31:24>(v7144)
  t518 = extract<23:16>(v7144)
  t519 = extract<15:8>(v7144)
  t520 = extract<63:56>(v7587)
  t521 = extract<55:48>(v7587)
  t522 = extract<47:40>(v7587)
  t523 = extract<39:32>(v7587)
  t524 = extract<31:24>(v7587)
  t525 = extract<23:16>(v7587)
  t526 = extract<15:8>(v7587)
  t527 = extract<63:56>(v7842)
  t528 = extract<55:48>(v7842)
  t529 = extract<47:40>(v7842)
  t530 = extract<39:32>(v7842)
  t531 = extract<31:24>(v7842)
  t532 = extract<23:16>(v7842)
  t533 = extract<15:8>(v7842)
  t534 = extract<63:56>(v7846)
  t535 = extract<55:48>(v7846)
  t536 = extract<47:40>(v7846)
  t537 = extract<39:32>(v7846)
  t538 = extract<31:24>(v7846)
  t539 = extract<23:16>(v7846)
  t540 = extract<15:8>(v7846)
  t541 = extract<63:56>(v7866)
  t542 = extract<55:48>(v7866)
  t543 = extract<47:40>(v7866)
  t544 = extract<39:32>(v7866)
  t545 = extract<31:24>(v7866)
  t546 = extract<23:16>(v7866)
  t547 = extract<15:8>(v7866)
  t548 = extract<63:56>(v7862)
  t549 = extract<55:48>(v7862)
  t550 = extract<47:40>(v7862)
  t551 = extract<39:32>(v7862)
  t552 = extract<31:24>(v7862)
  t553 = extract<23:16>(v7862)
  t554 = extract<15:8>(v7862)
  t555 = extract<63:56>(v7820)
  t556 = extract<55:48>(v7820)
  t557 = extract<47:40>(v7820)
  t558 = extract<39:32>(v7820)
  t559 = extract<31:24>(v7820)
  t560 = extract<23:16>(v7820)
  t561 = extract<15:8>(v7820)
  t562 = extract<63:56>(v7854)
  t563 = extract<55:48>(v7854)
  t564 = extract<47:40>(v7854)
  t565 = extract<39:32>(v7854)
  t566 = extract<31:24>(v7854)
  t567 = extract<23:16>(v7854)
  t568 = extract<15:8>(v7854)
  t569 = extract<7:0>(v8131)
  t570 = (0x2 * extract<7:0>(v8131))
  t571 = (0x3 * extract<7:0>(v8131))
  t572 = (0x4 * extract<7:0>(v8131))
  t573 = (0x5 * extract<7:0>(v8131))
  t574 = (0x6 * extract<7:0>(v8131))
  t575 = (0x7 * extract<7:0>(v8131))
  t576 = (0x8 * extract<7:0>(v8131))
  t577 = (0x9 * extract<7:0>(v8131))
  t578 = (0xa * extract<7:0>(v8131))
  t579 = (0xb * extract<7:0>(v8131))
  t580 = (0xc * extract<7:0>(v8131))
  t581 = (0xd * extract<7:0>(v8131))
  t582 = (0xe * extract<7:0>(v8131))
  t583 = (0xf * extract<7:0>(v8131))
  t584 = (0x10 * extract<7:0>(v8131))
  t585 = (0x11 * extract<7:0>(v8131))
  t586 = (0x12 * extract<7:0>(v8131))
  t587 = (0x13 * extract<7:0>(v8131))
  t588 = (0x14 * extract<7:0>(v8131))
  t589 = (0x15 * extract<7:0>(v8131))
  t590 = (0x16 * extract<7:0>(v8131))
  t591 = (0x17 * extract<7:0>(v8131))
  t592 = (0x18 * extract<7:0>(v8131))
  t593 = (0x19 * extract<7:0>(v8131))
  t594 = (0x1a * extract<7:0>(v8131))
  t595 = (0x1b * extract<7:0>(v8131))
  t596 = (0x1c * extract<7:0>(v8131))
  t597 = (0x1d * extract<7:0>(v8131))
  t598 = (0x1e * extract<7:0>(v8131))
  t599 = (0x1f * extract<7:0>(v8131))
  t600 = (0x20 * extract<7:0>(v8131))
  t601 = (0x21 * extract<7:0>(v8131))
  t602 = (0x22 * extract<7:0>(v8131))
  t603 = (0x23 * extract<7:0>(v8131))
  t604 = (0x24 * extract<7:0>(v8131))
  t605 = (0x25 * extract<7:0>(v8131))
  t606 = (0x26 * extract<7:0>(v8131))
  t607 = (0x27 * extract<7:0>(v8131))
  t608 = (0x28 * extract<7:0>(v8131))
  t609 = (0x29 * extract<7:0>(v8131))
  t610 = (0x2a * extract<7:0>(v8131))
  t611 = (0x2b * extract<7:0>(v8131))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e2defd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806340bc: mov rbp, rsp
    rbp = v2770;

    // 0x1806340c6: mov r13, qword ptr [r12 + 0x120]
    r13 = v2058;

    // 0x1806340ce: mov r14, qword ptr [r12 + 0x178]
    r14 = v2057;

    // 0x1806340dd: sub rax, r13
    rax = t1;

    // 0x1806340e0: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18063413b: mov r9, rdx
    r9 = v2901;

    // 0x180634149: mov r10, rcx
    r10 = v2922;

    // 0x18063415d: mov rsi, r14
    rsi = v2794;

    // 0x180634160: xor rsi, rdx
    rsi = t2;

    // 0x180634163: imul rsi, rdx
    rsi = t3;

    // 0x180634167: mov rcx, rsi
    rcx = v2954;

    // 0x18063416a: shr rcx, 0x3c
    rcx = t4;

    // 0x18063416e: mov r11, rsi
    r11 = v2954;

    // 0x180634171: shr r11, 0x20
    r11 = t5;

    // 0x180634175: shr r11, cl
    r11 = t6;

    // 0x180634178: xor r11, rsi
    r11 = t7;

    // 0x180634185: mov rdi, r14
    rdi = v2794;

    // 0x180634188: xor rdi, rsi
    rdi = t8;

    // 0x18063418b: imul rdi, rsi
    rdi = t9;

    // 0x18063418f: mov rcx, rdi
    rcx = v3001;

    // 0x180634192: shr rcx, 0x3c
    rcx = t10;

    // 0x180634196: mov r8, rdi
    r8 = v3001;

    // 0x180634199: shr r8, 0x20
    r8 = t11;

    // 0x18063419d: shr r8, cl
    r8 = t12;

    // 0x1806341a0: imul r11, rdx
    r11 = t13;

    // 0x1806341a4: xor r8, rdi
    r8 = t14;

    // 0x1806341a7: imul r8, rsi
    r8 = t15;

    // 0x1806341ab: xor r8, r11
    r8 = t16;

    // 0x1806341bd: sete dl
    rdx = t17;

    // 0x1806341c0: mov r8, rdx
    r8 = v3069;

    // 0x1806341db: mov rsi, r14
    rsi = v2794;

    // 0x1806341de: xor rsi, rdx
    rsi = t18;

    // 0x1806341e1: imul rsi, rdx
    rsi = t19;

    // 0x1806341e5: mov rcx, rsi
    rcx = v3106;

    // 0x1806341e8: shr rcx, 0x3c
    rcx = t20;

    // 0x1806341ec: mov rdi, rsi
    rdi = v3106;

    // 0x1806341ef: shr rdi, 0x20
    rdi = t21;

    // 0x1806341f3: shr rdi, cl
    rdi = t22;

    // 0x1806341f6: xor rdi, rsi
    rdi = t23;

    // 0x1806341f9: imul rdi, rdx
    rdi = t24;

    // 0x1806341fd: xor rdi, r11
    rdi = t25;

    // 0x18063420d: sete r15b
    r15 = t26;

    // 0x18063421f: mov rsi, r14
    rsi = v2794;

    // 0x180634222: xor rsi, rdx
    rsi = t27;

    // 0x180634225: imul rsi, rdx
    rsi = t28;

    // 0x180634229: mov rcx, rsi
    rcx = v3180;

    // 0x18063422c: shr rcx, 0x3c
    rcx = t29;

    // 0x180634230: mov rdi, rsi
    rdi = v3180;

    // 0x180634233: shr rdi, 0x20
    rdi = t30;

    // 0x180634237: shr rdi, cl
    rdi = t31;

    // 0x18063423a: xor rdi, rsi
    rdi = t32;

    // 0x18063423d: imul rdi, rdx
    rdi = t33;

    // 0x180634241: mov ecx, r15d
    rcx = t34;

    // 0x180634244: and cl, r8b
    rcx = t35;

    // 0x180634247: xor rdi, r11
    rdi = t36;

    // 0x18063425c: sete sil
    rsi = t37;

    // 0x180634266: movzx edx, cl
    rdx = t38;

    // 0x180634269: and edx, esi
    rdx = t39;

    // 0x180634279: imul rcx, rdx
    rcx = t40;

    // 0x18063427d: add rcx, qword ptr [r12 + 0x50]
    rcx = t41;

    // 0x1806342c6: mov rdi, rdx
    rdi = v3370;

    // 0x1806342c9: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x1806342d8: mov rcx, r15
    rcx = v3374;

    // 0x1806342db: and rcx, rsi
    rcx = t42;

    // 0x1806342de: lea rdx, [r15 + 8]
    rdx = t43;

    // 0x1806342e2: and rdx, rsi
    rdx = t44;

    // 0x1806342e5: mov r8, r15
    r8 = v3374;

    // 0x1806342e8: shr r8, 0x27
    r8 = t45;

    // 0x1806342ef: mov r14d, r8d
    r14 = t46;

    // 0x1806342f2: adc r14d, 0
    r14 = t47;

    // 0x1806342f6: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x180634301: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x18063430a: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180634316: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180634325: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x180634334: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180634343: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180634361: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180634370: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18063439a: mov rsi, r13
    rsi = v2792;

    // 0x1806343a3: shl r14, 0x27
    r14 = t48;

    // 0x1806343a7: or r14, rdx
    r14 = t49;

    // 0x1806343aa: mov rax, r14
    rax = v3609;

    // 0x1806343b4: sub rax, r13
    rax = t50;

    // 0x1806343bb: lea r9d, [rsi + 0x10]
    r9 = t51;

    // 0x1806343bf: and r9d, 0x7fffffff
    r9 = t52;

    // 0x1806343c6: mov rbx, rsi
    rbx = v3581;

    // 0x1806343d0: shr rsi, 0x1f
    rsi = t53;

    // 0x1806343da: setb dl
    rdx = t54;

    // 0x1806343dd: add esi, edx
    rsi = t55;

    // 0x1806343df: mov r10, rsi
    r10 = v3681;

    // 0x1806343e2: shl r10, 0x1f
    r10 = t56;

    // 0x1806343e6: or r9, r10
    r9 = t57;

    // 0x1806343e9: mov r10, rbx
    r10 = v3643;

    // 0x1806343ec: shr r10, 0x3e
    r10 = t58;

    // 0x1806343f6: sete sil
    rsi = t59;

    // 0x1806343fa: and dl, sil
    rdx = t60;

    // 0x1806343fd: add dl, r10b
    rdx = t61;

    // 0x18063440a: and rsi, r9
    rsi = t62;

    // 0x18063440d: movzx edx, dl
    rdx = t63;

    // 0x180634410: shl rdx, 0x3e
    rdx = t64;

    // 0x180634414: or rsi, rdx
    rsi = t65;

    // 0x180634426: sub r13, rsi
    r13 = t66;

    // 0x180634432: sub r14, rsi
    r14 = t67;

    // 0x180634435: sub r14, r13
    r14 = v3812;

    // 0x18063444a: mov r9, qword ptr [rbp - 0x20]
    r9 = v2806;

    // 0x180634451: mov rdx, r10
    rdx = v3776;

    // 0x180634468: mov rbx, r10
    rbx = v3776;

    // 0x180634486: or rdx, rsi
    rdx = v3867;

    // 0x1806344b1: mov rbx, rdi
    rbx = v3372;

    // 0x1806344b8: add rdx, rsi
    rdx = v3976;

    // 0x1806344bf: lea rax, [r15 + 0x10]
    rax = t68;

    // 0x1806344c3: and rax, r14
    rax = t69;

    // 0x1806344c9: mov rsi, rax
    rsi = v4014;

    // 0x1806344cc: adc r8d, 0
    r8 = t70;

    // 0x1806344d0: shl r8, 0x27
    r8 = t71;

    // 0x1806344de: mov rax, qword ptr [rbp - 0xb0]
    rax = v2794;

    // 0x1806344e5: xor rax, r13
    rax = t72;

    // 0x1806344e8: imul rax, r13
    rax = t73;

    // 0x1806344ec: mov rcx, rax
    rcx = v4058;

    // 0x1806344ef: shr rcx, 0x3c
    rcx = t74;

    // 0x1806344f3: mov rdx, rax
    rdx = v4058;

    // 0x1806344f6: shr rdx, 0x20
    rdx = t75;

    // 0x1806344fa: shr rdx, cl
    rdx = t76;

    // 0x180634504: sub rsi, rcx
    rsi = t77;

    // 0x180634507: add rsi, r8
    rsi = t78;

    // 0x18063450a: mov r8, rsi
    r8 = v4097;

    // 0x18063450d: xor rdx, rax
    rdx = t79;

    // 0x180634510: mov rdi, rdx
    rdi = v4107;

    // 0x180634521: mov rsi, r10
    rsi = v4116;

    // 0x180634524: xor rsi, rdx
    rsi = v4118;

    // 0x18063452b: mov rcx, rsi
    rcx = v4129;

    // 0x180634532: mov rax, rsi
    rax = v4129;

    // 0x18063453c: imul rdi, r13
    rdi = t80;

    // 0x180634540: xor rdi, r11
    rdi = t81;

    // 0x18063455b: mov rsi, r10
    rsi = v4116;

    // 0x18063455e: xor rsi, rdx
    rsi = v4191;

    // 0x180634565: mov rcx, rsi
    rcx = v4202;

    // 0x18063456c: mov r11, rsi
    r11 = v4202;

    // 0x180634592: add r13, rdi
    r13 = t82;

    // 0x180634595: imul r13, qword ptr [rbp - 0x68]
    r13 = t83;

    // 0x18063459d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2855;

    // 0x1806345b4: sub r9, r13
    r9 = t84;

    // 0x1806345e0: mov rdx, r10
    rdx = v4116;

    // 0x1806345e3: xor rdx, rax
    rdx = v4340;

    // 0x1806345ea: mov rcx, rdx
    rcx = v4351;

    // 0x1806345f1: mov rsi, rdx
    rsi = v4351;

    // 0x180634626: mov rdx, r10
    rdx = v4116;

    // 0x180634629: xor rdx, rbx
    rdx = v4426;

    // 0x180634630: mov rcx, rdx
    rcx = v4437;

    // 0x180634637: mov rsi, rdx
    rsi = v4437;

    // 0x180634675: xor r10, rax
    r10 = v4526;

    // 0x18063467c: mov rcx, r10
    rcx = v4535;

    // 0x180634683: mov rdx, r10
    rdx = v4535;

    // 0x18063469e: add r9, r13
    r9 = v4267;

    // 0x1806346a1: mov rax, rdx
    rax = v4575;

    // 0x1806346a4: sub rax, r9
    rax = t85;

    // 0x1806346b1: add r11, rax
    r11 = t86;

    // 0x1806346be: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3542;

    // 0x1806346c2: mov rax, rdi
    rax = v4623;

    // 0x1806346c5: xor rax, r8
    rax = v4621;

    // 0x1806346cc: mov rcx, rax
    rcx = v4634;

    // 0x1806346d3: mov r13, rax
    r13 = v4634;

    // 0x1806346e7: mov r10, rdi
    r10 = v4623;

    // 0x1806346ea: xor r10, rsi
    r10 = v4663;

    // 0x1806346f1: mov rcx, r10
    rcx = v4674;

    // 0x1806346f8: mov rdx, r10
    rdx = v4674;

    // 0x180634745: mov r10, rdi
    r10 = v4623;

    // 0x180634748: mov rsi, rdi
    rsi = v4623;

    // 0x18063474b: xor rsi, rax
    rsi = v4784;

    // 0x180634752: mov rcx, rsi
    rcx = v4797;

    // 0x180634759: mov rdi, rsi
    rdi = v4797;

    // 0x18063478f: mov rsi, r10
    rsi = v4786;

    // 0x180634792: xor rsi, rax
    rsi = v4872;

    // 0x180634799: mov rcx, rsi
    rcx = v4883;

    // 0x1806347a0: mov rdi, rsi
    rdi = v4883;

    // 0x1806347de: xor r10, rsi
    r10 = v4974;

    // 0x1806347e5: mov rcx, r10
    rcx = v4983;

    // 0x1806347ec: mov r8, r10
    r8 = v4983;

    // 0x1806347f6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3758;

    // 0x1806347fa: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3797;

    // 0x1806347fe: add rdi, rcx
    rdi = v5012;

    // 0x180634812: add r11, r9
    r11 = v4593;

    // 0x180634815: mov rcx, r8
    rcx = v5035;

    // 0x180634818: sub rcx, r11
    rcx = t87;

    // 0x18063482c: add rdx, rcx
    rdx = t88;

    // 0x18063483f: mov rsi, rdx
    rsi = v5112;

    // 0x18063484c: mov rdx, r15
    rdx = v3374;

    // 0x18063484f: xor rdx, rax
    rdx = t89;

    // 0x180634852: imul rdx, rax
    rdx = t90;

    // 0x180634856: mov rcx, rdx
    rcx = v5129;

    // 0x180634859: shr rcx, 0x3c
    rcx = t91;

    // 0x18063485d: mov r10, rdx
    r10 = v5129;

    // 0x180634860: shr r10, 0x20
    r10 = t92;

    // 0x180634864: shr r10, cl
    r10 = t93;

    // 0x180634867: add rsi, r11
    rsi = v5053;

    // 0x18063486a: mov rbx, rsi
    rbx = v5158;

    // 0x18063486d: xor r10, rdx
    r10 = t94;

    // 0x180634870: imul r10, rax
    r10 = t95;

    // 0x18063487e: mov rsi, r15
    rsi = v3374;

    // 0x180634881: xor rsi, rdx
    rsi = t96;

    // 0x180634884: imul rsi, rdx
    rsi = t97;

    // 0x180634888: mov rcx, rsi
    rcx = v5190;

    // 0x18063488b: shr rcx, 0x3c
    rcx = t98;

    // 0x18063488f: mov rax, rsi
    rax = v5190;

    // 0x180634892: shr rax, 0x20
    rax = t99;

    // 0x180634896: shr rax, cl
    rax = t100;

    // 0x180634899: xor rax, rsi
    rax = t101;

    // 0x18063489c: imul rax, rdx
    rax = t102;

    // 0x1806348a0: xor r10, rax
    r10 = t103;

    // 0x1806348ad: xor rcx, r10
    rcx = t104;

    // 0x1806348b0: mov r8, rcx
    r8 = v5239;

    // 0x1806348c4: mov r10, r15
    r10 = v3374;

    // 0x1806348c7: xor r10, rdx
    r10 = t105;

    // 0x1806348ca: imul r10, rdx
    r10 = t106;

    // 0x1806348ce: mov rcx, r10
    rcx = v5270;

    // 0x1806348d1: shr rcx, 0x3c
    rcx = t107;

    // 0x1806348d5: mov rsi, r10
    rsi = v5270;

    // 0x1806348d8: shr rsi, 0x20
    rsi = t108;

    // 0x1806348dc: shr rsi, cl
    rsi = t109;

    // 0x1806348df: xor rsi, r10
    rsi = t110;

    // 0x1806348e2: imul rsi, rdx
    rsi = t111;

    // 0x1806348e6: xor rsi, rax
    rsi = t112;

    // 0x1806348f3: mov r10, r15
    r10 = v3374;

    // 0x1806348f6: xor r10, rdx
    r10 = t113;

    // 0x1806348f9: imul r10, rdx
    r10 = t114;

    // 0x1806348fd: mov rcx, r10
    rcx = v5328;

    // 0x180634900: shr rcx, 0x3c
    rcx = t115;

    // 0x180634904: mov r11, r10
    r11 = v5328;

    // 0x180634907: shr r11, 0x20
    r11 = t116;

    // 0x18063490b: shr r11, cl
    r11 = t117;

    // 0x180634918: xor rcx, rsi
    rcx = t118;

    // 0x18063491b: mov r9, rcx
    r9 = v5359;

    // 0x180634925: xor r11, r10
    r11 = t119;

    // 0x180634928: imul r11, rdx
    r11 = t120;

    // 0x18063492c: xor r11, rax
    r11 = t121;

    // 0x180634939: xor rcx, r11
    rcx = t122;

    // 0x18063493c: mov rdx, rcx
    rdx = v5399;

    // 0x180634946: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3372;

    // 0x180634959: mov r14, rbx
    r14 = v5166;

    // 0x180634960: sub r11, rbx
    r11 = t123;

    // 0x18063496e: mov rcx, r9
    rcx = v5366;

    // 0x180634971: or rcx, r8
    rcx = t124;

    // 0x180634976: or rcx, rdx
    rcx = t125;

    // 0x180634979: sete bl
    rbx = t126;

    // 0x180634986: xor r15, rdx
    r15 = t127;

    // 0x180634989: imul r15, rdx
    r15 = t128;

    // 0x18063498d: mov rcx, r15
    rcx = v5504;

    // 0x180634990: shr rcx, 0x3c
    rcx = t129;

    // 0x180634994: mov r10, r15
    r10 = v5504;

    // 0x180634997: shr r10, 0x20
    r10 = t130;

    // 0x18063499b: shr r10, cl
    r10 = t131;

    // 0x18063499e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3828;

    // 0x1806349a2: mov r8, qword ptr [rbp - 0x30]
    r8 = v3993;

    // 0x1806349b1: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4242;

    // 0x1806349bc: xor r10, r15
    r10 = t132;

    // 0x1806349bf: imul r10, rdx
    r10 = t133;

    // 0x1806349c3: xor r10, rax
    r10 = t134;

    // 0x1806349ca: lea r9, [r14 + r11]
    r9 = v5432;

    // 0x1806349ce: mov rax, r10
    rax = v5565;

    // 0x1806349d1: sub rax, r9
    rax = t135;

    // 0x1806349de: add r10, rax
    r10 = t136;

    // 0x1806349eb: mov rdx, r8
    rdx = v5552;

    // 0x1806349f2: mov rax, r8
    rax = v5552;

    // 0x1806349f5: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3776;

    // 0x1806349fc: sub rax, rdi
    rax = v5636;

    // 0x180634a0f: mov rcx, rax
    rcx = v5640;

    // 0x180634a32: add rax, rbx
    rax = v5714;

    // 0x180634a44: or rdx, rcx
    rdx = v5667;

    // 0x180634a51: mov r12, qword ptr [rbp - 0x38]
    r12 = v3904;

    // 0x180634a6f: mov r13, rdx
    r13 = v5756;

    // 0x180634a72: xor r13, r14
    r13 = v5816;

    // 0x180634a79: mov rcx, r13
    rcx = v5827;

    // 0x180634a80: mov r15, r13
    r15 = v5827;

    // 0x180634aa0: mov r13, rdx
    r13 = v5756;

    // 0x180634aa3: xor r13, r14
    r13 = v5881;

    // 0x180634aaa: mov rcx, r13
    rcx = v5892;

    // 0x180634ab1: mov rax, r13
    rax = v5892;

    // 0x180634acf: mov rdi, rdx
    rdi = v5756;

    // 0x180634ad2: xor rdi, r14
    rdi = v5939;

    // 0x180634ad9: mov rcx, rdi
    rcx = v5950;

    // 0x180634ae0: mov r13, rdi
    r13 = v5950;

    // 0x180634b0b: xor rdx, rdi
    rdx = v6006;

    // 0x180634b12: mov rcx, rdx
    rcx = v6015;

    // 0x180634b19: mov r14, rdx
    r14 = v6015;

    // 0x180634b5a: neg r9
    r9 = t137;

    // 0x180634b5d: sub r9, r10
    r9 = v6119;

    // 0x180634b6a: add rdx, r9
    rdx = t138;

    // 0x180634b6d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5166;

    // 0x180634b71: add rcx, qword ptr [rbp - 0xa8]
    rcx = t139;

    // 0x180634b78: add rcx, r11
    rcx = v6147;

    // 0x180634b7b: add rcx, r10
    rcx = v6155;

    // 0x180634b8c: mov r9, rax
    r9 = v6180;

    // 0x180634b8f: add rcx, rdx
    rcx = v6163;

    // 0x180634ba0: mov r14, qword ptr [rbp - 0x20]
    r14 = v2806;

    // 0x180634ba7: mov r11, qword ptr [rbp - 0x108]
    r11 = v3490;

    // 0x180634bae: mov rax, qword ptr [rbp - 0x48]
    rax = v3438;

    // 0x180634bb2: sub rax, r11
    rax = t140;

    // 0x180634bb5: sub rax, rdx
    rax = t141;

    // 0x180634bb8: mov rcx, rax
    rcx = v6235;

    // 0x180634bc5: add rax, rcx
    rax = t142;

    // 0x180634bcb: mov r8, r14
    r8 = v6214;

    // 0x180634bda: mov r13, qword ptr [rbp - 0x30]
    r13 = v5605;

    // 0x180634bde: mov rdi, r13
    rdi = v6281;

    // 0x180634be1: or rdi, qword ptr [rbp - 0x18]
    rdi = v5453;

    // 0x180634be5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2825;

    // 0x180634be9: or rsi, rcx
    rsi = v6292;

    // 0x180634bec: mov r14, qword ptr [rbp - 0x90]
    r14 = v5094;

    // 0x180634bf3: or rsi, r14
    rsi = v6294;

    // 0x180634bf6: or rsi, rdi
    rsi = v6303;

    // 0x180634bf9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4727;

    // 0x180634c00: or rsi, rcx
    rsi = v6310;

    // 0x180634c03: or rsi, r9
    rsi = v6319;

    // 0x180634c06: mov r12, r9
    r12 = v6191;

    // 0x180634c0d: imul rsi, rax
    rsi = v6247;

    // 0x180634c21: add rax, rsi
    rax = t143;

    // 0x180634c32: mov r9, r8
    r9 = v6257;

    // 0x180634c38: mov rax, qword ptr [rbp - 0x110]
    rax = v3451;

    // 0x180634c3f: sub rax, r11
    rax = t144;

    // 0x180634c42: sub rax, rdx
    rax = t145;

    // 0x180634c4f: add rsi, rax
    rsi = t146;

    // 0x180634c52: mov r10, qword ptr [rbp - 0x68]
    r10 = v3263;

    // 0x180634c56: mov rax, r10
    rax = v6426;

    // 0x180634c59: imul rax, rsi
    rax = t147;

    // 0x180634c6a: mov rbx, r9
    rbx = v6389;

    // 0x180634c70: sub r8, rax
    r8 = t148;

    // 0x180634c7d: add r9, r8
    r9 = t149;

    // 0x180634c83: sub rsi, rax
    rsi = t150;

    // 0x180634c86: add rdx, rax
    rdx = t151;

    // 0x180634c89: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4275;

    // 0x180634c94: sub rsi, r9
    rsi = v6479;

    // 0x180634c97: add rdx, r9
    rdx = v6487;

    // 0x180634ca4: add r15, rdx
    r15 = t152;

    // 0x180634ca7: or rdi, r14
    rdi = v6301;

    // 0x180634caa: or rdi, rcx
    rdi = v6317;

    // 0x180634cad: or rdi, r12
    rdi = v6333;

    // 0x180634cb4: add r15, rsi
    r15 = v6519;

    // 0x180634cd1: mov r12, qword ptr [rbp - 0x120]
    r12 = v3477;

    // 0x180634cd8: xor rdx, r12
    rdx = t153;

    // 0x180634cdb: mov r14, qword ptr [rbp - 0x128]
    r14 = v3464;

    // 0x180634ce2: sub r14, rdx
    r14 = t154;

    // 0x180634ce5: mov rsi, r10
    rsi = v6426;

    // 0x180634ce8: imul rsi, r14
    rsi = t155;

    // 0x180634cec: mov rbx, r13
    rbx = v6281;

    // 0x180634cef: mov r8, qword ptr [rbp - 0x130]
    r8 = v3516;

    // 0x180634d08: add r9, r8
    r9 = v6606;

    // 0x180634d19: sub r8, rdx
    r8 = t156;

    // 0x180634d1c: sub r8, rsi
    r8 = t157;

    // 0x180634d1f: sub r14, rsi
    r14 = t158;

    // 0x180634d22: add rsi, rdx
    rsi = t159;

    // 0x180634d29: mov rax, r11
    rax = v6495;

    // 0x180634d2c: add rsi, r8
    rsi = v6656;

    // 0x180634d2f: sub r14, r8
    r14 = v6648;

    // 0x180634d36: add r14, rsi
    r14 = v6670;

    // 0x180634d39: mov rsi, rbx
    rsi = v6604;

    // 0x180634d4e: add r8, r12
    r8 = v6579;

    // 0x180634d5b: imul r11, r12
    r11 = t160;

    // 0x180634d6d: add r10, r11
    r10 = v6720;

    // 0x180634d70: mov r12, qword ptr [rbp - 0x38]
    r12 = v6191;

    // 0x180634d78: add r10, r8
    r10 = v6710;

    // 0x180634d7b: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3503;

    // 0x180634d82: sub rsi, rdx
    rsi = t161;

    // 0x180634d85: or rdi, rax
    rdi = v6668;

    // 0x180634d8c: add rdi, rdx
    rdi = v6581;

    // 0x180634d9d: add rdx, rcx
    rdx = v6628;

    // 0x180634da4: add rdx, r9
    rdx = v6618;

    // 0x180634da7: mov rax, rbx
    rax = v6604;

    // 0x180634daa: mov r9, qword ptr [rbp - 0x138]
    r9 = v3581;

    // 0x180634dc3: add rsi, r9
    rsi = v6809;

    // 0x180634dd0: imul r8, r9
    r8 = t162;

    // 0x180634de2: add r13, r8
    r13 = v6831;

    // 0x180634de9: add r13, rsi
    r13 = v6821;

    // 0x180634df6: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3529;

    // 0x180634dfd: imul rax, rsi
    rax = t163;

    // 0x180634e05: add rax, rsi
    rax = v6863;

    // 0x180634e08: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5399;

    // 0x180634e0f: or rcx, qword ptr [rbp - 0xd8]
    rcx = t164;

    // 0x180634e16: or rcx, qword ptr [rbp - 0xe0]
    rcx = t165;

    // 0x180634e27: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6193;

    // 0x180634e2b: lea rsi, [r9 + rcx + 0x5c79]
    rsi = t166;

    // 0x180634e37: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2673;

    // 0x180634e41: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6368;

    // 0x180634e77: mov r14, rcx
    r14 = v6914;

    // 0x180634e7a: setne al
    rax = t167;

    // 0x180634e7d: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3334;

    // 0x180634e86: or dl, al
    rdx = t168;

    // 0x180634e88: movzx eax, dl
    rax = t169;

    // 0x180634e8b: or rax, r12
    rax = v7034;

    // 0x180634e98: imul rdx, rax
    rdx = t170;

    // 0x180634ea6: add rax, rdx
    rax = t171;

    // 0x180634ebf: mov r8, qword ptr [rbp - 0x148]
    r8 = v3930;

    // 0x180634eca: add rax, qword ptr [rbp - 0xb0]
    rax = t172;

    // 0x180634ed1: mov rdx, rdi
    rdx = v7021;

    // 0x180634ed4: or rdx, qword ptr [rbp - 0x48]
    rdx = v7090;

    // 0x180634ed8: mov rsi, rbx
    rsi = v6604;

    // 0x180634edb: or rdx, rbx
    rdx = v7092;

    // 0x180634ede: imul rdx, rax
    rdx = v7082;

    // 0x180634efe: add rax, rdx
    rax = t173;

    // 0x180634f01: sub rdi, rdx
    rdi = t174;

    // 0x180634f08: add rdi, rax
    rdi = v7124;

    // 0x180634f0b: mov r8, qword ptr [rbp - 0x168]
    r8 = v3568;

    // 0x180634f23: mov r11, qword ptr [rbp - 0x170]
    r11 = v3555;

    // 0x180634f3d: mov r8, qword ptr [rbp - 0x28]
    r8 = v2855;

    // 0x180634f41: mov rax, qword ptr [rbp - 0x58]
    rax = v3372;

    // 0x180634f4b: mov rbx, rax
    rbx = v7203;

    // 0x180634f4e: mov eax, dword ptr [rbp - 0x84]
    rax = t175;

    // 0x180634f54: and al, byte ptr [rbp - 1]
    rax = t176;

    // 0x180634f57: movzx eax, al
    rax = t177;

    // 0x180634f5a: mov r10, qword ptr [rbp - 0x178]
    r10 = v3069;

    // 0x180634f61: and r10d, eax
    r10 = t178;

    // 0x180634f64: or r10d, ebx
    r10 = t178;

    // 0x180634f6d: mov rax, r8
    rax = v7192;

    // 0x180634f88: mov rax, r10
    rax = v7236;

    // 0x180634f8b: or eax, esi
    rax = t178;

    // 0x180634f8d: or eax, ecx
    rax = t178;

    // 0x180634f8f: or eax, r12d
    rax = t178;

    // 0x180634f99: add rdx, r11
    rdx = v7327;

    // 0x180634f9c: add rax, qword ptr [rbp - 0x180]
    rax = v2901;

    // 0x180634fbf: mov rbx, qword ptr [rbp - 0x140]
    rbx = v4162;

    // 0x180634fc6: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4575;

    // 0x180634fcd: sub rcx, rbx
    rcx = t179;

    // 0x180634fda: add rax, rcx
    rax = t180;

    // 0x180634fdd: mov r13, qword ptr [rbp - 0x98]
    r13 = v4727;

    // 0x180634fe8: lea r8, [rbx + rax]
    r8 = v7393;

    // 0x180634fec: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5035;

    // 0x180634ff3: sub rcx, r8
    rcx = t181;

    // 0x180635000: add rdx, rcx
    rdx = t182;

    // 0x180635003: mov r15, qword ptr [rbp - 0x90]
    r15 = v5094;

    // 0x18063500e: add r8, rdx
    r8 = v7421;

    // 0x18063501b: sub rdi, r8
    rdi = t183;

    // 0x18063501e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5453;

    // 0x180635026: add r8, rdi
    r8 = v7449;

    // 0x180635029: mov r11, qword ptr [rbp - 0x40]
    r11 = v5565;

    // 0x18063502d: sub r11, r8
    r11 = t184;

    // 0x18063503a: add r10, r11
    r10 = t185;

    // 0x180635041: neg r8
    r8 = t186;

    // 0x180635044: sub r8, r10
    r8 = v7505;

    // 0x180635051: add r11, r8
    r11 = t187;

    // 0x180635054: mov r8, rbx
    r8 = v7393;

    // 0x180635057: add r8, qword ptr [rbp - 0xa8]
    r8 = t188;

    // 0x18063505e: add r8, rax
    r8 = v7533;

    // 0x180635061: add r8, rdx
    r8 = v7541;

    // 0x180635064: add r8, rdi
    r8 = v7549;

    // 0x180635067: add r8, r10
    r8 = v7557;

    // 0x180635074: add rax, r8
    rax = t189;

    // 0x18063507b: add rax, r11
    rax = v7575;

    // 0x18063508f: imul rdx, qword ptr [rbp - 0x68]
    rdx = t190;

    // 0x18063509e: add rax, rdx
    rax = t191;

    // 0x1806350a9: sub rdx, rax
    rdx = v7608;

    // 0x1806350ac: add r9, rdx
    r9 = t192;

    // 0x1806350b3: sub rdx, r9
    rdx = v7626;

    // 0x1806350c0: lea r8, [rdx + rdi]
    r8 = t193;

    // 0x1806350c8: sub rdx, r8
    rdx = v7646;

    // 0x1806350d5: add r10, rdx
    r10 = t194;

    // 0x1806350dc: sub rdx, r10
    rdx = v7662;

    // 0x1806350e9: add r11, rdx
    r11 = t195;

    // 0x1806350f0: sub rdx, r11
    rdx = v7684;

    // 0x1806350f3: add rdx, rdi
    rdx = t196;

    // 0x1806350fa: add rax, qword ptr [rbp - 0x198]
    rax = v3287;

    // 0x180635101: add rax, r9
    rax = v7726;

    // 0x180635104: add rax, r8
    rax = v7734;

    // 0x180635107: add rax, r10
    rax = v7742;

    // 0x18063510a: add rax, r11
    rax = v7750;

    // 0x18063510d: add rax, rdx
    rax = v7758;

    // 0x18063511a: add rcx, rax
    rcx = t197;

    // 0x18063511d: add rcx, qword ptr [rbp - 0x10]
    rcx = t198;

    // 0x180635121: mov r12, r14
    r12 = v7017;

    // 0x18063512b: pop rbp
    rbp = v2057;

    // 0x1803a607c: mov rsp, r12
    rsp = v7792;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6927;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6552;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6690;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6744;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6773;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6799;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6853;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6873;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7059;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7144;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d77f: mov rsi, rcx
    rsi = v7834;

    // 0x18006d796: mov r8, rdx
    r8 = v7836;

    // 0x18006d799: imul r8, rax
    r8 = t199;

    // 0x18006d79d: mov r15, r8
    r15 = v7998;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t200;

    // 0x18006d7a4: mov rcx, r8
    rcx = v7998;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t201;

    // 0x18006d7ab: shr r15, cl
    r15 = t202;

    // 0x18006d7ae: xor r15, r8
    r15 = t203;

    // 0x18006d7b1: imul r15, rax
    r15 = t204;

    // 0x18006d7b5: xor r15, rdx
    r15 = t205;

    // 0x18006d7d3: imul rax, r15
    rax = t206;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t207;

    // 0x18006d7e4: xor rdi, rax
    rdi = t208;

    // 0x18006d7f1: imul rax, r15
    rax = t209;

    // 0x18006d7ff: xor rbx, rax
    rbx = t210;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t211;

    // 0x18006d855: sub rax, r15
    rax = t212;

    // 0x18006d858: mov rcx, rdi
    rcx = v8077;

    // 0x18006d85b: mov rdx, rbx
    rdx = v8092;

    // 0x18006d862: pop rbx
    rbx = v7854;

    // 0x18006d863: pop rdi
    rdi = v7820;

    // 0x18006d864: pop rsi
    rsi = v7862;

    // 0x18006d865: pop r12
    r12 = v7856;

    // 0x18006d867: pop r13
    r13 = v7866;

    // 0x18006d869: pop r14
    r14 = v7846;

    // 0x18006d86b: pop r15
    r15 = v7842;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t220;
    *(uint8_t*)0x7fff001fee7e = t221;
    *(uint8_t*)0x7fff001fee7d = t222;
    *(uint8_t*)0x7fff001fee7c = t223;
    *(uint8_t*)0x7fff001fee7b = t224;
    *(uint8_t*)0x7fff001fee7a = t225;
    *(uint8_t*)0x7fff001fee79 = t226;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t234;
    *(uint8_t*)0x7fff001feebe = t235;
    *(uint8_t*)0x7fff001feebd = t236;
    *(uint8_t*)0x7fff001feebc = t237;
    *(uint8_t*)0x7fff001feebb = t238;
    *(uint8_t*)0x7fff001feeba = t239;
    *(uint8_t*)0x7fff001feeb9 = t240;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t241;
    *(uint8_t*)0x7fff001feec6 = t242;
    *(uint8_t*)0x7fff001feec5 = t243;
    *(uint8_t*)0x7fff001feec4 = t244;
    *(uint8_t*)0x7fff001feec3 = t245;
    *(uint8_t*)0x7fff001feec2 = t246;
    *(uint8_t*)0x7fff001feec1 = t247;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t248;
    *(uint8_t*)0x7fff001feee6 = t249;
    *(uint8_t*)0x7fff001feee5 = t250;
    *(uint8_t*)0x7fff001feee4 = t251;
    *(uint8_t*)0x7fff001feee3 = t252;
    *(uint8_t*)0x7fff001feee2 = t253;
    *(uint8_t*)0x7fff001feee1 = t254;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t255;
    *(uint8_t*)0x7fff001feefe = t256;
    *(uint8_t*)0x7fff001feefd = t257;
    *(uint8_t*)0x7fff001feefc = t258;
    *(uint8_t*)0x7fff001feefb = t259;
    *(uint8_t*)0x7fff001feefa = t260;
    *(uint8_t*)0x7fff001feef9 = t261;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t262;
    *(uint8_t*)0x7fff001fef0e = t263;
    *(uint8_t*)0x7fff001fef0d = t264;
    *(uint8_t*)0x7fff001fef0c = t265;
    *(uint8_t*)0x7fff001fef0b = t266;
    *(uint8_t*)0x7fff001fef0a = t267;
    *(uint8_t*)0x7fff001fef09 = t268;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t269;
    *(uint8_t*)0x7fff001fef36 = t270;
    *(uint8_t*)0x7fff001fef35 = t271;
    *(uint8_t*)0x7fff001fef34 = t272;
    *(uint8_t*)0x7fff001fef33 = t273;
    *(uint8_t*)0x7fff001fef32 = t274;
    *(uint8_t*)0x7fff001fef31 = t275;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t283;
    *(uint8_t*)0x7fff001fef7e = t284;
    *(uint8_t*)0x7fff001fef7d = t285;
    *(uint8_t*)0x7fff001fef7c = t286;
    *(uint8_t*)0x7fff001fef7b = t287;
    *(uint8_t*)0x7fff001fef7a = t288;
    *(uint8_t*)0x7fff001fef79 = t289;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t290;
    *(uint8_t*)0x7fff001fefbe = t291;
    *(uint8_t*)0x7fff001fefbd = t292;
    *(uint8_t*)0x7fff001fefbc = t293;
    *(uint8_t*)0x7fff001fefbb = t294;
    *(uint8_t*)0x7fff001fefba = t295;
    *(uint8_t*)0x7fff001fefb9 = t296;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f5225: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e2df0e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e2df1f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806340bb: push rbp
    *(uint8_t*)0x7fff001fee37 = t290;
    *(uint8_t*)0x7fff001fee36 = t291;
    *(uint8_t*)0x7fff001fee35 = t292;
    *(uint8_t*)0x7fff001fee34 = t293;
    *(uint8_t*)0x7fff001fee33 = t294;
    *(uint8_t*)0x7fff001fee32 = t295;
    *(uint8_t*)0x7fff001fee31 = t296;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806340f4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xee77b9318d221c95;

    // 0x1806340fa: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2825;

    // 0x18063410a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xee77b9318d221c96;

    // 0x180634110: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2855;

    // 0x180634125: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x47;
    *(uint8_t*)0x7fff001feca6 = 0x7c;
    *(uint8_t*)0x7fff001feca5 = 0xa3;
    *(uint8_t*)0x7fff001feca4 = 0x5e;
    *(uint8_t*)0x7fff001feca3 = 0xa7;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4c;
    *(uint64_t*)0x7fff001feca0 = v2874;

    // 0x18063413e: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v2901;

    // 0x18063414c: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v2922;

    // 0x1806341ba: cmp r8, rcx
    *(bytes<0>*)<sym> = t297;

    // 0x1806341c3: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3069;

    // 0x1806341d4: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t298;
    *(uint8_t*)0x7fff001fed86 = t299;
    *(uint8_t*)0x7fff001fed85 = t300;
    *(uint8_t*)0x7fff001fed84 = t301;
    *(uint8_t*)0x7fff001fed83 = t302;
    *(uint8_t*)0x7fff001fed82 = t303;
    *(uint8_t*)0x7fff001fed81 = t304;
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x18063420a: cmp rdi, rcx
    *(bytes<0>*)<sym> = t305;

    // 0x180634211: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t306;
    *(uint8_t*)0x7fff001fee2f = t306;

    // 0x180634241: mov ecx, r15d
    *(bytes<0>*)<sym> = t307;

    // 0x180634254: cmp rdi, rdx
    *(bytes<0>*)<sym> = t308;

    // 0x180634260: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t309;
    *(uint32_t*)0x7fff001fedac = t310;

    // 0x180634266: movzx edx, cl
    *(bytes<0>*)<sym> = t311;
    *(bytes<0>*)<sym> = t312;

    // 0x180634269: and edx, esi
    *(bytes<0>*)<sym> = t313;

    // 0x18063426b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t314;
    *(uint8_t*)0x7fff001fedce = t315;
    *(uint8_t*)0x7fff001fedcd = t316;
    *(uint8_t*)0x7fff001fedcc = t317;
    *(uint8_t*)0x7fff001fedcb = t318;
    *(uint8_t*)0x7fff001fedca = t319;
    *(uint8_t*)0x7fff001fedc9 = t320;
    *(uint64_t*)0x7fff001fedc8 = v3263;

    // 0x180634282: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t321;
    *(uint8_t*)0x7fff001fec9e = t322;
    *(uint8_t*)0x7fff001fec9d = t323;
    *(uint8_t*)0x7fff001fec9c = t324;
    *(uint8_t*)0x7fff001fec9b = t325;
    *(uint8_t*)0x7fff001fec9a = t326;
    *(uint8_t*)0x7fff001fec99 = t327;
    *(uint64_t*)0x7fff001fec98 = v3287;

    // 0x180634295: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x74;
    *(uint8_t*)0x7fff001fee16 = 0xa;
    *(uint8_t*)0x7fff001fee15 = 0x86;
    *(uint8_t*)0x7fff001fee14 = 0x6d;
    *(uint8_t*)0x7fff001fee13 = 0xab;
    *(uint8_t*)0x7fff001fee12 = 0x6;
    *(uint8_t*)0x7fff001fee11 = 0x47;
    *(uint64_t*)0x7fff001fee10 = v2806;

    // 0x180634299: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc5c04ae130c3301d;

    // 0x18063429f: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3334;

    // 0x1806342b2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc5c04ae130c3301e;

    // 0x1806342ec: cmp rdx, rcx
    *(bytes<0>*)<sym> = t328;

    // 0x1806342ef: mov r14d, r8d
    *(bytes<0>*)<sym> = t329;

    // 0x1806342f2: adc r14d, 0
    *(bytes<0>*)<sym> = t330;

    // 0x1806342fa: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x9f;
    *(uint8_t*)0x7fff001fed8e = 0xa5;
    *(uint8_t*)0x7fff001fed8d = 0x5e;
    *(uint8_t*)0x7fff001fed8c = 0x82;
    *(uint8_t*)0x7fff001fed8b = 0xeb;
    *(uint8_t*)0x7fff001fed8a = 0xcb;
    *(uint8_t*)0x7fff001fed89 = 0xf2;
    *(uint64_t*)0x7fff001fed88 = v3425;

    // 0x180634306: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t331;
    *(uint8_t*)0x7fff001fedee = t332;
    *(uint8_t*)0x7fff001feded = t333;
    *(uint8_t*)0x7fff001fedec = t334;
    *(uint8_t*)0x7fff001fedeb = t335;
    *(uint8_t*)0x7fff001fedea = t336;
    *(uint8_t*)0x7fff001fede9 = t337;
    *(uint64_t*)0x7fff001fede8 = v3438;

    // 0x18063430f: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t338;
    *(uint8_t*)0x7fff001fed26 = t339;
    *(uint8_t*)0x7fff001fed25 = t340;
    *(uint8_t*)0x7fff001fed24 = t341;
    *(uint8_t*)0x7fff001fed23 = t342;
    *(uint8_t*)0x7fff001fed22 = t343;
    *(uint8_t*)0x7fff001fed21 = t344;
    *(uint64_t*)0x7fff001fed20 = v3451;

    // 0x18063431e: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t345;
    *(uint8_t*)0x7fff001fed0e = t346;
    *(uint8_t*)0x7fff001fed0d = t347;
    *(uint8_t*)0x7fff001fed0c = t348;
    *(uint8_t*)0x7fff001fed0b = t349;
    *(uint8_t*)0x7fff001fed0a = t350;
    *(uint8_t*)0x7fff001fed09 = t351;
    *(uint64_t*)0x7fff001fed08 = v3464;

    // 0x18063432d: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t352;
    *(uint8_t*)0x7fff001fed16 = t353;
    *(uint8_t*)0x7fff001fed15 = t354;
    *(uint8_t*)0x7fff001fed14 = t355;
    *(uint8_t*)0x7fff001fed13 = t356;
    *(uint8_t*)0x7fff001fed12 = t357;
    *(uint8_t*)0x7fff001fed11 = t358;
    *(uint64_t*)0x7fff001fed10 = v3477;

    // 0x18063433c: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v3490;

    // 0x18063434b: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t359;
    *(uint8_t*)0x7fff001fece6 = t360;
    *(uint8_t*)0x7fff001fece5 = t361;
    *(uint8_t*)0x7fff001fece4 = t362;
    *(uint8_t*)0x7fff001fece3 = t363;
    *(uint8_t*)0x7fff001fece2 = t364;
    *(uint8_t*)0x7fff001fece1 = t365;
    *(uint64_t*)0x7fff001fece0 = v3503;

    // 0x18063435a: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3516;

    // 0x180634369: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t366;
    *(uint8_t*)0x7fff001fecde = t367;
    *(uint8_t*)0x7fff001fecdd = t368;
    *(uint8_t*)0x7fff001fecdc = t369;
    *(uint8_t*)0x7fff001fecdb = t370;
    *(uint8_t*)0x7fff001fecda = t371;
    *(uint8_t*)0x7fff001fecd9 = t372;
    *(uint64_t*)0x7fff001fecd8 = v3529;

    // 0x180634378: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3542;

    // 0x180634384: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3555;

    // 0x180634393: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3568;

    // 0x18063439d: movdqu xmmword ptr [rax + r13], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x1806343bb: lea r9d, [rsi + 0x10]
    *(bytes<0>*)<sym> = t373;

    // 0x1806343bf: and r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t374;

    // 0x1806343c9: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t375;
    *(uint8_t*)0x7fff001fecfe = t376;
    *(uint8_t*)0x7fff001fecfd = t377;
    *(uint8_t*)0x7fff001fecfc = t378;
    *(uint8_t*)0x7fff001fecfb = t379;
    *(uint8_t*)0x7fff001fecfa = t380;
    *(uint8_t*)0x7fff001fecf9 = t381;
    *(uint64_t*)0x7fff001fecf8 = v3581;

    // 0x1806343d6: cmp r9d, 0x10
    *(bytes<0>*)<sym> = t382;

    // 0x1806343dd: add esi, edx
    *(bytes<0>*)<sym> = t383;

    // 0x1806343f0: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t384;

    // 0x18063440d: movzx edx, dl
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x180634417: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
    *(uint64_t*)0x7fff001fee20 = v3758;

    // 0x18063441f: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3776;

    // 0x18063442e: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3797;

    // 0x18063443c: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3828;

    // 0x18063446f: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3876;

    // 0x180634476: cmp rsi, rdx
    *(bytes<0>*)<sym> = v3867;

    // 0x18063447e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3904;

    // 0x180634489: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3930;

    // 0x1806344b4: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3372;

    // 0x1806344bb: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3993;

    // 0x1806344c6: cmp rax, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x1806344cc: adc r8d, 0
    *(bytes<0>*)<sym> = t395;

    // 0x180634543: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t396;
    *(uint8_t*)0x7fff001fecf6 = t397;
    *(uint8_t*)0x7fff001fecf5 = t398;
    *(uint8_t*)0x7fff001fecf4 = t399;
    *(uint8_t*)0x7fff001fecf3 = t400;
    *(uint8_t*)0x7fff001fecf2 = t401;
    *(uint8_t*)0x7fff001fecf1 = t402;
    *(uint64_t*)0x7fff001fecf0 = v4162;

    // 0x180634581: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4242;

    // 0x1806345a3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4275;

    // 0x1806345cb: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806345d2: mov dword ptr [rbp - 0x80], r8d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x1;
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x180634611: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180634619: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x180634660: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180634667: mov dword ptr [rbp - 0x78], r14d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x1;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x180634697: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xde;
    *(uint8_t*)0x7fff001fed1e = 0x9d;
    *(uint8_t*)0x7fff001fed1d = 0x4d;
    *(uint8_t*)0x7fff001fed1c = 0xd5;
    *(uint8_t*)0x7fff001fed1b = 0xb9;
    *(uint8_t*)0x7fff001fed1a = 0x32;
    *(uint8_t*)0x7fff001fed19 = 0x75;
    *(uint64_t*)0x7fff001fed18 = v4575;

    // 0x180634716: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4727;

    // 0x180634730: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdccc0ea6261bde22;

    // 0x180634738: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x180634779: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xac1b7583d834d896;

    // 0x180634782: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1806347c8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3c38d2a03e3253ff;

    // 0x1806347d1: mov dword ptr [rbp - 0x6c], esi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x18063480b: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x92;
    *(uint8_t*)0x7fff001fed36 = 0x78;
    *(uint8_t*)0x7fff001fed35 = 0x39;
    *(uint8_t*)0x7fff001fed34 = 0xf5;
    *(uint8_t*)0x7fff001fed33 = 0x4a;
    *(uint8_t*)0x7fff001fed32 = 0xed;
    *(uint8_t*)0x7fff001fed31 = 0x36;
    *(uint64_t*)0x7fff001fed30 = v5035;

    // 0x18063481b: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x180634834: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5094;

    // 0x1806348b3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t403;
    *(uint8_t*)0x7fff001fed56 = t404;
    *(uint8_t*)0x7fff001fed55 = t405;
    *(uint8_t*)0x7fff001fed54 = t406;
    *(uint8_t*)0x7fff001fed53 = t407;
    *(uint8_t*)0x7fff001fed52 = t408;
    *(uint8_t*)0x7fff001fed51 = t409;
    *(uint64_t*)0x7fff001fed50 = v5239;

    // 0x18063491e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t410;
    *(uint8_t*)0x7fff001fed5e = t411;
    *(uint8_t*)0x7fff001fed5d = t412;
    *(uint8_t*)0x7fff001fed5c = t413;
    *(uint8_t*)0x7fff001fed5b = t414;
    *(uint8_t*)0x7fff001fed5a = t415;
    *(uint8_t*)0x7fff001fed59 = t416;
    *(uint64_t*)0x7fff001fed58 = v5359;

    // 0x18063493f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t417;
    *(uint8_t*)0x7fff001fed66 = t418;
    *(uint8_t*)0x7fff001fed65 = t419;
    *(uint8_t*)0x7fff001fed64 = t420;
    *(uint8_t*)0x7fff001fed63 = t421;
    *(uint8_t*)0x7fff001fed62 = t422;
    *(uint8_t*)0x7fff001fed61 = t423;
    *(uint64_t*)0x7fff001fed60 = v5399;

    // 0x18063495c: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t424;
    *(uint8_t*)0x7fff001fee26 = t425;
    *(uint8_t*)0x7fff001fee25 = t426;
    *(uint8_t*)0x7fff001fee24 = t427;
    *(uint8_t*)0x7fff001fee23 = t428;
    *(uint8_t*)0x7fff001fee22 = t429;
    *(uint8_t*)0x7fff001fee21 = t430;
    *(uint64_t*)0x7fff001fee20 = v5166;

    // 0x180634966: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5453;

    // 0x1806349a6: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v5535;

    // 0x1806349c6: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t431;
    *(uint8_t*)0x7fff001fedf6 = t432;
    *(uint8_t*)0x7fff001fedf5 = t433;
    *(uint8_t*)0x7fff001fedf4 = t434;
    *(uint8_t*)0x7fff001fedf3 = t435;
    *(uint8_t*)0x7fff001fedf2 = t436;
    *(uint8_t*)0x7fff001fedf1 = t437;
    *(uint64_t*)0x7fff001fedf0 = v5565;

    // 0x1806349e3: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5605;

    // 0x180634a15: cmp rcx, rdi
    *(bytes<0>*)<sym> = v5667;

    // 0x180634a1b: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180634a38: cmp rax, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180634b92: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t438;
    *(uint8_t*)0x7fff001fee26 = t439;
    *(uint8_t*)0x7fff001fee25 = t440;
    *(uint8_t*)0x7fff001fee24 = t441;
    *(uint8_t*)0x7fff001fee23 = t442;
    *(uint8_t*)0x7fff001fee22 = t443;
    *(uint8_t*)0x7fff001fee21 = t444;
    *(uint64_t*)0x7fff001fee20 = v6193;

    // 0x180634bd6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6263;

    // 0x180634c09: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6191;

    // 0x180634c24: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t445;
    *(uint8_t*)0x7fff001fede6 = t446;
    *(uint8_t*)0x7fff001fede5 = t447;
    *(uint8_t*)0x7fff001fede4 = t448;
    *(uint8_t*)0x7fff001fede3 = t449;
    *(uint8_t*)0x7fff001fede2 = t450;
    *(uint8_t*)0x7fff001fede1 = t451;
    *(uint64_t*)0x7fff001fede0 = v6368;

    // 0x180634e33: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t452;
    *(uint8_t*)0x7fff001fee26 = t453;
    *(uint8_t*)0x7fff001fee25 = t454;
    *(uint8_t*)0x7fff001fee24 = t455;
    *(uint8_t*)0x7fff001fee23 = t456;
    *(uint8_t*)0x7fff001fee22 = t457;
    *(uint8_t*)0x7fff001fee21 = t458;
    *(uint64_t*)0x7fff001fee20 = v6901;

    // 0x180634e3e: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t452;
    *(uint8_t*)0x7fff001fee46 = t453;
    *(uint8_t*)0x7fff001fee45 = t454;
    *(uint8_t*)0x7fff001fee44 = t455;
    *(uint8_t*)0x7fff001fee43 = t456;
    *(uint8_t*)0x7fff001fee42 = t457;
    *(uint8_t*)0x7fff001fee41 = t458;
    *(uint64_t*)0x7fff001fee40 = v6901;

    // 0x180634e45: mov qword ptr [rcx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t459;
    *(uint8_t*)0x7fff001fee7e = t460;
    *(uint8_t*)0x7fff001fee7d = t461;
    *(uint8_t*)0x7fff001fee7c = t462;
    *(uint8_t*)0x7fff001fee7b = t463;
    *(uint8_t*)0x7fff001fee7a = t464;
    *(uint8_t*)0x7fff001fee79 = t465;
    *(uint64_t*)0x7fff001fee78 = v6927;

    // 0x180634e49: mov qword ptr [rcx + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t466;
    *(uint8_t*)0x7fff001feebe = t467;
    *(uint8_t*)0x7fff001feebd = t468;
    *(uint8_t*)0x7fff001feebc = t469;
    *(uint8_t*)0x7fff001feebb = t470;
    *(uint8_t*)0x7fff001feeba = t471;
    *(uint8_t*)0x7fff001feeb9 = t472;
    *(uint64_t*)0x7fff001feeb8 = v6552;

    // 0x180634e4d: mov qword ptr [rcx + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t473;
    *(uint8_t*)0x7fff001feec6 = t474;
    *(uint8_t*)0x7fff001feec5 = t475;
    *(uint8_t*)0x7fff001feec4 = t476;
    *(uint8_t*)0x7fff001feec3 = t477;
    *(uint8_t*)0x7fff001feec2 = t478;
    *(uint8_t*)0x7fff001feec1 = t479;
    *(uint64_t*)0x7fff001feec0 = v6690;

    // 0x180634e54: mov qword ptr [rcx + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t480;
    *(uint8_t*)0x7fff001feee6 = t481;
    *(uint8_t*)0x7fff001feee5 = t482;
    *(uint8_t*)0x7fff001feee4 = t483;
    *(uint8_t*)0x7fff001feee3 = t484;
    *(uint8_t*)0x7fff001feee2 = t485;
    *(uint8_t*)0x7fff001feee1 = t486;
    *(uint64_t*)0x7fff001feee0 = v6744;

    // 0x180634e5b: mov qword ptr [rcx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t487;
    *(uint8_t*)0x7fff001fef36 = t488;
    *(uint8_t*)0x7fff001fef35 = t489;
    *(uint8_t*)0x7fff001fef34 = t490;
    *(uint8_t*)0x7fff001fef33 = t491;
    *(uint8_t*)0x7fff001fef32 = t492;
    *(uint8_t*)0x7fff001fef31 = t493;
    *(uint64_t*)0x7fff001fef30 = v6773;

    // 0x180634e62: mov qword ptr [rcx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6799;

    // 0x180634e69: mov qword ptr [rcx + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t494;
    *(uint8_t*)0x7fff001fef66 = t495;
    *(uint8_t*)0x7fff001fef65 = t496;
    *(uint8_t*)0x7fff001fef64 = t497;
    *(uint8_t*)0x7fff001fef63 = t498;
    *(uint8_t*)0x7fff001fef62 = t499;
    *(uint8_t*)0x7fff001fef61 = t500;
    *(uint64_t*)0x7fff001fef60 = v6853;

    // 0x180634e70: mov qword ptr [rcx + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t501;
    *(uint8_t*)0x7fff001fef7e = t502;
    *(uint8_t*)0x7fff001fef7d = t503;
    *(uint8_t*)0x7fff001fef7c = t504;
    *(uint8_t*)0x7fff001fef7b = t505;
    *(uint8_t*)0x7fff001fef7a = t506;
    *(uint8_t*)0x7fff001fef79 = t507;
    *(uint64_t*)0x7fff001fef78 = v6873;

    // 0x180634e88: movzx eax, dl
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x180634eae: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7059;

    // 0x180634f4e: mov eax, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t310;

    // 0x180634f57: movzx eax, al
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x180634f61: and r10d, eax
    *(bytes<0>*)<sym> = t512;

    // 0x180634faa: mov qword ptr [r14 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t513;
    *(uint8_t*)0x7fff001fefbe = t514;
    *(uint8_t*)0x7fff001fefbd = t515;
    *(uint8_t*)0x7fff001fefbc = t516;
    *(uint8_t*)0x7fff001fefbb = t517;
    *(uint8_t*)0x7fff001fefba = t518;
    *(uint8_t*)0x7fff001fefb9 = t519;
    *(uint64_t*)0x7fff001fefb8 = v7144;

    // 0x180634fb1: mov qword ptr [r14 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7344;

    // 0x180634fb8: mov qword ptr [r14 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7352;

    // 0x18063507e: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t520;
    *(uint8_t*)0x7fff001fefde = t521;
    *(uint8_t*)0x7fff001fefdd = t522;
    *(uint8_t*)0x7fff001fefdc = t523;
    *(uint8_t*)0x7fff001fefdb = t524;
    *(uint8_t*)0x7fff001fefda = t525;
    *(uint8_t*)0x7fff001fefd9 = t526;
    *(uint64_t*)0x7fff001fefd8 = v7587;

    // 0x1803a607f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x1803a6084;

    // 0x1803a608c: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x1803a6091;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t527;
    *(uint8_t*)0x7fff001feff6 = t528;
    *(uint8_t*)0x7fff001feff5 = t529;
    *(uint8_t*)0x7fff001feff4 = t530;
    *(uint8_t*)0x7fff001feff3 = t531;
    *(uint8_t*)0x7fff001feff2 = t532;
    *(uint8_t*)0x7fff001feff1 = t533;
    *(uint64_t*)0x7fff001feff0 = v7842;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t534;
    *(uint8_t*)0x7fff001fefee = t535;
    *(uint8_t*)0x7fff001fefed = t536;
    *(uint8_t*)0x7fff001fefec = t537;
    *(uint8_t*)0x7fff001fefeb = t538;
    *(uint8_t*)0x7fff001fefea = t539;
    *(uint8_t*)0x7fff001fefe9 = t540;
    *(uint64_t*)0x7fff001fefe8 = v7846;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t541;
    *(uint8_t*)0x7fff001fefe6 = t542;
    *(uint8_t*)0x7fff001fefe5 = t543;
    *(uint8_t*)0x7fff001fefe4 = t544;
    *(uint8_t*)0x7fff001fefe3 = t545;
    *(uint8_t*)0x7fff001fefe2 = t546;
    *(uint8_t*)0x7fff001fefe1 = t547;
    *(uint64_t*)0x7fff001fefe0 = v7866;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7856;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t548;
    *(uint8_t*)0x7fff001fefd6 = t549;
    *(uint8_t*)0x7fff001fefd5 = t550;
    *(uint8_t*)0x7fff001fefd4 = t551;
    *(uint8_t*)0x7fff001fefd3 = t552;
    *(uint8_t*)0x7fff001fefd2 = t553;
    *(uint8_t*)0x7fff001fefd1 = t554;
    *(uint64_t*)0x7fff001fefd0 = v7862;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = t555;
    *(uint8_t*)0x7fff001fefce = t556;
    *(uint8_t*)0x7fff001fefcd = t557;
    *(uint8_t*)0x7fff001fefcc = t558;
    *(uint8_t*)0x7fff001fefcb = t559;
    *(uint8_t*)0x7fff001fefca = t560;
    *(uint8_t*)0x7fff001fefc9 = t561;
    *(uint64_t*)0x7fff001fefc8 = v7820;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t562;
    *(uint8_t*)0x7fff001fefc6 = t563;
    *(uint8_t*)0x7fff001fefc5 = t564;
    *(uint8_t*)0x7fff001fefc4 = t565;
    *(uint8_t*)0x7fff001fefc3 = t566;
    *(uint8_t*)0x7fff001fefc2 = t567;
    *(uint8_t*)0x7fff001fefc1 = t568;
    *(uint64_t*)0x7fff001fefc0 = v7854;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x8a0e206b2d222d35: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t569;
    *(uint8_t*)0x8a0e206b2d222d35 = t569;

    // 0x8a0e206b2d222d37: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t570;
    *(uint8_t*)0x8a0e206b2d222d35 = t570;

    // 0x8a0e206b2d222d39: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t571;
    *(uint8_t*)0x8a0e206b2d222d35 = t571;

    // 0x8a0e206b2d222d3b: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t572;
    *(uint8_t*)0x8a0e206b2d222d35 = t572;

    // 0x8a0e206b2d222d3d: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t573;
    *(uint8_t*)0x8a0e206b2d222d35 = t573;

    // 0x8a0e206b2d222d3f: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t574;
    *(uint8_t*)0x8a0e206b2d222d35 = t574;

    // 0x8a0e206b2d222d41: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t575;
    *(uint8_t*)0x8a0e206b2d222d35 = t575;

    // 0x8a0e206b2d222d43: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t576;
    *(uint8_t*)0x8a0e206b2d222d35 = t576;

    // 0x8a0e206b2d222d45: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t577;
    *(uint8_t*)0x8a0e206b2d222d35 = t577;

    // 0x8a0e206b2d222d47: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t578;
    *(uint8_t*)0x8a0e206b2d222d35 = t578;

    // 0x8a0e206b2d222d49: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t579;
    *(uint8_t*)0x8a0e206b2d222d35 = t579;

    // 0x8a0e206b2d222d4b: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t580;
    *(uint8_t*)0x8a0e206b2d222d35 = t580;

    // 0x8a0e206b2d222d4d: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t581;
    *(uint8_t*)0x8a0e206b2d222d35 = t581;

    // 0x8a0e206b2d222d4f: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t582;
    *(uint8_t*)0x8a0e206b2d222d35 = t582;

    // 0x8a0e206b2d222d51: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t583;
    *(uint8_t*)0x8a0e206b2d222d35 = t583;

    // 0x8a0e206b2d222d53: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t584;
    *(uint8_t*)0x8a0e206b2d222d35 = t584;

    // 0x8a0e206b2d222d55: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t585;
    *(uint8_t*)0x8a0e206b2d222d35 = t585;

    // 0x8a0e206b2d222d57: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t586;
    *(uint8_t*)0x8a0e206b2d222d35 = t586;

    // 0x8a0e206b2d222d59: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t587;
    *(uint8_t*)0x8a0e206b2d222d35 = t587;

    // 0x8a0e206b2d222d5b: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t588;
    *(uint8_t*)0x8a0e206b2d222d35 = t588;

    // 0x8a0e206b2d222d5d: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t589;
    *(uint8_t*)0x8a0e206b2d222d35 = t589;

    // 0x8a0e206b2d222d5f: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t590;
    *(uint8_t*)0x8a0e206b2d222d35 = t590;

    // 0x8a0e206b2d222d61: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t591;
    *(uint8_t*)0x8a0e206b2d222d35 = t591;

    // 0x8a0e206b2d222d63: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t592;
    *(uint8_t*)0x8a0e206b2d222d35 = t592;

    // 0x8a0e206b2d222d65: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t593;
    *(uint8_t*)0x8a0e206b2d222d35 = t593;

    // 0x8a0e206b2d222d67: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t594;
    *(uint8_t*)0x8a0e206b2d222d35 = t594;

    // 0x8a0e206b2d222d69: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t595;
    *(uint8_t*)0x8a0e206b2d222d35 = t595;

    // 0x8a0e206b2d222d6b: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t596;
    *(uint8_t*)0x8a0e206b2d222d35 = t596;

    // 0x8a0e206b2d222d6d: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t597;
    *(uint8_t*)0x8a0e206b2d222d35 = t597;

    // 0x8a0e206b2d222d6f: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t598;
    *(uint8_t*)0x8a0e206b2d222d35 = t598;

    // 0x8a0e206b2d222d71: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t599;
    *(uint8_t*)0x8a0e206b2d222d35 = t599;

    // 0x8a0e206b2d222d73: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t600;
    *(uint8_t*)0x8a0e206b2d222d35 = t600;

    // 0x8a0e206b2d222d75: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t601;
    *(uint8_t*)0x8a0e206b2d222d35 = t601;

    // 0x8a0e206b2d222d77: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t602;
    *(uint8_t*)0x8a0e206b2d222d35 = t602;

    // 0x8a0e206b2d222d79: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t603;
    *(uint8_t*)0x8a0e206b2d222d35 = t603;

    // 0x8a0e206b2d222d7b: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t604;
    *(uint8_t*)0x8a0e206b2d222d35 = t604;

    // 0x8a0e206b2d222d7d: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t605;
    *(uint8_t*)0x8a0e206b2d222d35 = t605;

    // 0x8a0e206b2d222d7f: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t606;
    *(uint8_t*)0x8a0e206b2d222d35 = t606;

    // 0x8a0e206b2d222d81: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t607;
    *(uint8_t*)0x8a0e206b2d222d35 = t607;

    // 0x8a0e206b2d222d83: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t608;
    *(uint8_t*)0x8a0e206b2d222d35 = t608;

    // 0x8a0e206b2d222d85: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t609;
    *(uint8_t*)0x8a0e206b2d222d35 = t609;

    // 0x8a0e206b2d222d87: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t610;
    *(uint8_t*)0x8a0e206b2d222d35 = t610;

    // 0x8a0e206b2d222d89: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = t611;
    *(uint8_t*)0x8a0e206b2d222d35 = t611;
```
