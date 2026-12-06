# Devirtualized pseudocode — chain driver_1403ca81a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ca81a` |
| seed | `0x2c77f68e51da7671` |
| insns_emulated | `3751` |
| expected_insns | `1196` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25942` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1165 |
| raw mem_writes | 6235 |
| stmts after lifting | 2572 |
| constant-only writes before fold | 1204 |
| constant-only writes after fold  | 1204 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 645 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.78 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25944
```

## CSE common sub-expressions

```
    t1 = (v3310 ^ v3297)
    t2 = (v3312 * v3297)
    t3 = (v3323 >> 0x3c)
    t4 = (v3332 >> 0x20)
    t5 = (v3334 >> (zext<64>(extract<7:0>(v3325)) & 0x3f))
    t6 = (v3350 ^ v3348)
    t7 = (v3352 * v3348)
    t8 = (v3363 >> 0x3c)
    t9 = (v3372 >> 0x20)
   t10 = (v3374 >> (zext<64>(extract<7:0>(v3365)) & 0x3f))
   t11 = (v3341 ^ v3319)
   t12 = (v3388 * v3297)
   t13 = (v3381 ^ v3359)
   t14 = (v3399 * v3348)
   t15 = (v3395 ^ v3406)
   t16 = (v3419 ^ v3410)
   t17 = (v3441 ^ v3428)
   t18 = (v3443 * v3428)
   t19 = (v3454 >> 0x3c)
   t20 = (v3463 >> 0x20)
   t21 = (v3465 >> (zext<64>(extract<7:0>(v3456)) & 0x3f))
   t22 = (v3472 ^ v3450)
   t23 = (v3479 * v3428)
   t24 = (v3486 ^ v3417)
   t25 = (v3508 ^ v3490)
   t26 = (v3295 ^ v3517)
   t27 = (v3519 * v3517)
   t28 = (v3530 >> 0x3c)
   t29 = (v3539 >> 0x20)
   t30 = (v3541 >> (zext<64>(extract<7:0>(v3532)) & 0x3f))
   t31 = (v3510 | v3421)
   t32 = (v3548 ^ v3526)
   t33 = (v3562 * v3517)
   t34 = (v3569 ^ v3417)
   t35 = (v3580 ^ v3573)
   t36 = (v3582 | v3555)
   t37 = concat(0x0, ((v3623 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3656)
   t39 = (v3697 | v3677)
   t40 = (v3711 * v3704)
   t41 = (v3717 + v3713)
   t42 = (v3719 * 0x600000000400)
   t43 = (v3895 - v3824)
   t44 = (v3905 - v3886)
   t45 = (v3915 + v3907)
   t46 = (v3886 + v3824)
   t47 = (v3929 + v3925)
   t48 = (v3852 + v4049)
   t49 = (v4056 - v4026)
   t50 = (v4058 - v4043)
   t51 = (v4082 + v4074)
   t52 = (v4118 - v4111)
   t53 = (v4128 + v4120)
   t54 = (v4111 + v3824)
   t55 = (v4142 + v4138)
   t56 = (v3893 - v3852)
   t57 = (v4188 - v4173)
   t58 = (v4198 + v4190)
   t59 = (v4173 + v3852)
   t60 = (v4212 + v4208)
   t61 = (v4252 - v4245)
   t62 = (v4262 + v4254)
   t63 = (v4245 + v3824)
   t64 = (v4276 + v4272)
   t65 = (v4342 - v3852)
   t66 = (v4344 - v4322)
   t67 = (v4312 + v4352)
   t68 = (v4322 + v4368)
   t69 = (v4180 - v4372)
   t70 = (v4388 + v4380)
   t71 = (v4400 + v4352)
   t72 = (v4407 - v4368)
   t73 = (v4415 - v4425)
   t74 = (v4437 + v4429)
   t75 = (v4372 + v3852)
   t76 = (v4447 + v4425)
   t77 = (v4455 + v4465)
   t78 = (v4501 - v4494)
   t79 = (v4511 + v4503)
   t80 = (v4494 + v3824)
   t81 = (v4536 + v4521)
   t82 = (v3897 - v4567)
   t83 = (v4582 + v4574)
   t84 = (v4567 + v3824)
   t85 = (v4596 + v4592)
   t86 = (v4792 * v4790)
   t87 = (v5520 ^ v5516)
   t88 = (v5522 * v5516)
   t89 = (v5533 >> 0x3c)
   t90 = (v5542 >> 0x20)
   t91 = (v5544 >> (zext<64>(extract<7:0>(v5535)) & 0x3f))
   t92 = (v5560 ^ v5558)
   t93 = (v5562 * v5558)
   t94 = (v5573 >> 0x3c)
   t95 = (v5582 >> 0x20)
   t96 = (v5584 >> (zext<64>(extract<7:0>(v5575)) & 0x3f))
   t97 = (v5551 ^ v5529)
   t98 = (v5598 * v5516)
   t99 = (v5591 ^ v5569)
  t100 = (v5609 * v5558)
  t101 = (v5605 ^ v5616)
  t102 = (v5627 ^ v5620)
  t103 = (v5651 ^ v5649)
  t104 = (v5653 * v5649)
  t105 = (v5664 >> 0x3c)
  t106 = (v5673 >> 0x20)
  t107 = (v5675 >> (zext<64>(extract<7:0>(v5666)) & 0x3f))
  t108 = (v5682 ^ v5660)
  t109 = (v5689 * v5649)
  t110 = (v5696 ^ v5616)
  t111 = (v5707 ^ v5700)
  t112 = (v5731 ^ v5729)
  t113 = (v5733 * v5729)
  t114 = (v5744 >> 0x3c)
  t115 = (v5753 >> 0x20)
  t116 = (v5755 >> (zext<64>(extract<7:0>(v5746)) & 0x3f))
  t117 = (v5762 ^ v5740)
  t118 = (v5769 * v5729)
  t119 = (v5776 ^ v5616)
  t120 = (v5787 ^ v5780)
  t121 = (v5849 | v5636)
  t122 = (v5851 | v5796)
  t123 = concat(0x0, ((v5870 == 1) ? 0x1 : 0x0))
  t124 = (v5876 ^ v5874)
  t125 = (v5878 * v5874)
  t126 = (v5889 >> 0x3c)
  t127 = (v5898 >> 0x20)
  t128 = (v5900 >> (zext<64>(extract<7:0>(v5891)) & 0x3f))
  t129 = zext<?>(v5914)
  t130 = (v5907 ^ v5885)
  t131 = (v5922 * v5874)
  t132 = (v5929 ^ v5616)
  t133 = (v5959 - v5951)
  t134 = (v5969 + v5961)
  t135 = (v5971 * v5915)
  t136 = (v5979 + v5951)
  t137 = (v6084 - v5985)
  t138 = (v6098 - v5985)
  t139 = (v6100 - v6094)
  t140 = (v6116 + v6108)
  t141 = (v6128 ^ v6126)
  t142 = (v6130 * v6126)
  t143 = (v6141 >> 0x3c)
  t144 = (v6150 >> 0x20)
  t145 = (v6152 >> (zext<64>(extract<7:0>(v6143)) & 0x3f))
  t146 = (v6159 ^ v6137)
  t147 = (v6166 * v6126)
  t148 = (v6173 ^ v3417)
  t149 = (v6190 + v5985)
  t150 = (v6177 - v5985)
  t151 = (v6200 - v6094)
  t152 = (v6224 - v6192)
  t153 = (v6216 - v6236)
  t154 = (v6248 + v6240)
  t155 = (v6192 + v3744)
  t156 = (v6258 + v6236)
  t157 = (v6274 + v6266)
  t158 = (v6250 * v3657)
  t159 = (v6276 + v6284)
  t160 = (v6311 + v3824)
  t161 = (v6326 * v6328)
  t162 = (v6328 - v6318)
  t163 = (v6342 + v6334)
  t164 = (v5983 | v5836)
  t165 = (v6330 - v6318)
  t166 = (v6406 + v6398)
  t167 = (v6422 - v6318)
  t168 = (v6432 * v6389)
  t169 = (v6414 - v6440)
  t170 = (v6334 - v6467)
  t171 = (v6475 - v6463)
  t172 = (v6483 + v6342)
  t173 = (v6515 - v6440)
  t174 = (v6467 + v6318)
  t175 = (v6523 - v6463)
  t176 = (v6531 + v6463)
  t177 = (v6571 - v6587)
  t178 = (v6579 + v6587)
  t179 = (v6609 + v6601)
  t180 = (v6593 * v6619)
  t181 = (v6611 + v6621)
  t182 = zext<?>(v6645)
  t183 = -(v6648)
  t184 = (v6658 * v6660)
  t185 = (v6660 - v6646)
  t186 = (v6692 + v6684)
  t187 = (v6662 + v6684)
  t188 = (v6389 * v6694)
  t189 = (v6714 - v6710)
  t190 = (v6702 - v6710)
  t191 = (v6694 - v6710)
  t192 = (v6744 - v6740)
  t193 = (v6760 + v6710)
  t194 = (v6722 - v6740)
  t195 = (v6768 + v6740)
  t196 = (v6806 - v6826)
  t197 = (v6814 + v6826)
  t198 = (v6830 * v6619)
  t199 = (v6838 + v6846)
  t200 = (v6869 * v6871)
  t201 = (v6873 - v6646)
  t202 = (v6871 + v6889)
  t203 = (v6939 | v6921)
  t204 = (v6957 * v6897)
  t205 = (v6905 - v6964)
  t206 = (v6897 - v6964)
  t207 = (v6913 + v6964)
  t208 = (v6996 - v6992)
  t209 = (v6984 + v6992)
  t210 = (v6998 * v6619)
  t211 = (v7006 + v7014)
  t212 = zext<?>(v7032)
  t213 = zext<?>(v7040)
  t214 = zext<?>(v7064)
  t215 = (v7079 >> 0x17)
  t216 = zext<?>(v7106)
  t217 = zext<?>(v7109)
  t218 = concat(0x0, (((~(v7126) & ~(v7130)) == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, (((~(v7143) & ~(v7147)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v7151)
  t221 = zext<?>(v7162)
  t222 = zext<?>(v7170)
  t223 = zext<?>(v7179)
  t224 = zext<?>(v7188)
  t225 = (v7180 << 0x17)
  t226 = (v7210 >> 0x2e)
  t227 = zext<?>(v7230)
  t228 = concat(0x0, (((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7255)
  t230 = concat(0x0, ((v7276 == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v7280)
  t232 = zext<?>(v7288)
  t233 = concat(0x0, (((~(v7305) & ~(v7309)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v7313)
  t235 = zext<?>(v7322)
  t236 = concat(0x0, ((v7343 == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v7347)
  t238 = zext<?>(v7355)
  t239 = zext<?>(v7363)
  t240 = zext<?>(v7372)
  t241 = zext<?>(v7381)
  t242 = zext<?>(v7390)
  t243 = (v7399 & v7203)
  t244 = (v7391 << 0x2e)
  t245 = (v7401 | v7408)
  t246 = (v7435 | v5709)
  t247 = concat(extract<63:8>(v7323), 0x0)
  t248 = (v7437 | v5629)
  t249 = concat(extract<63:8>(v7464), ((v7469 == 0) ? 0x1 : 0x0))
  t250 = concat(extract<63:8>(v7464), (((v7469 == 0) ? 0x1 : 0x0) & 0x4))
  t251 = zext<?>(v7488)
  t252 = (v7489 | v7446)
  t253 = zext<?>(v7500)
  t254 = zext<?>(v7512)
  t255 = (v7525 - v7422)
  t256 = (v7491 * v7527)
  t257 = zext<?>(v7552)
  t258 = zext<?>(v7555)
  t259 = zext<?>(v7563)
  t260 = (v7498 >> 0x1a)
  t261 = zext<?>(v7585)
  t262 = zext<?>(v7588)
  t263 = zext<?>(v7605)
  t264 = zext<?>(v7608)
  t265 = concat(0x0, (((~(v7642) & ~(v7646)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v7677)
  t267 = zext<?>(v7693)
  t268 = zext<?>(v7702)
  t269 = (v7694 << 0x1a)
  t270 = (v7724 >> 0x34)
  t271 = zext<?>(v7744)
  t272 = concat(0x0, (((~(v7818) & ~(v7822)) == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v7893)
  t274 = zext<?>(v7902)
  t275 = concat(0x0, ((v7923 == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v7927)
  t277 = zext<?>(v7935)
  t278 = zext<?>(v7943)
  t279 = zext<?>(v7952)
  t280 = zext<?>(v7969)
  t281 = (v7978 & v7717)
  t282 = (v7970 << 0x34)
  t283 = (v7980 | v7987)
  t284 = (v7994 - v8001)
  t285 = (v8001 + v7546)
  t286 = (v8003 - v7546)
  t287 = (v8027 - v7546)
  t288 = (v8011 + v8039)
  t289 = (v8029 - v8039)
  t290 = (v8051 * v8059)
  t291 = (v8061 + v8043)
  t292 = (v8108 * v8110)
  t293 = (v8118 * v8116)
  t294 = (v8124 * v8116)
  t295 = (v8130 * v8110)
  t296 = (v8175 | v8059)
  t297 = (v8182 | v6939)
  t298 = (v8235 * v8223)
  t299 = (v8267 * v8110)
  t300 = (v8120 + v8269)
  t301 = (v8281 * v8110)
  t302 = (v8112 * v8265)
  t303 = (v8291 + v8283)
  t304 = (v8293 + v8287)
  t305 = (v8273 + v8311)
  t306 = (v8287 - v8311)
  t307 = (v8126 + v8323)
  t308 = (v8141 + v8323)
  t309 = (v8355 + v8379)
  t310 = (v8371 - v8379)
  t311 = (v8391 * v8059)
  t312 = (v8399 + v8383)
  t313 = (v8233 | v8431)
  t314 = (v8433 | v8424)
  t315 = (v8449 * v8440)
  t316 = (v8455 + v8451)
  t317 = (v8480 | v8431)
  t318 = (v8482 | v8447)
  t319 = (v8489 * v8496)
  t320 = (v8502 * v8504)
  t321 = (v8506 - v8498)
  t322 = (v8518 + v8498)
  t323 = (v8530 * v8504)
  t324 = (v8538 * v8504)
  t325 = (v8532 + v8522)
  t326 = (v8545 - v8522)
  t327 = (v8565 - v8522)
  t328 = (v8581 + v8605)
  t329 = (v8597 - v8605)
  t330 = (v8617 * v8059)
  t331 = (v8625 + v8609)
  t332 = (v8652 - v8650)
  t333 = (v8662 + v8654)
  t334 = (v8664 * v8672)
  t335 = (v8680 + v8674)
  t336 = (v8696 - v8688)
  t337 = (v8706 + v8688)
  t338 = (v8718 - v8710)
  t339 = (v8728 + v8710)
  t340 = (v8874 * v8672)
  t341 = (v8864 - v8882)
  t342 = (v8894 + v8886)
  t343 = (v8886 - v8904)
  t344 = (v8916 + v8908)
  t345 = (v8629 | v8037)
  t346 = (v8945 + v8937)
  t347 = (v8947 * v8930)
  t348 = (v8967 + v8882)
  t349 = (v8975 + v8904)
  t350 = (v8991 + v8955)
  t351 = (v9007 + v8999)
  t352 = (v9009 + v6288)
  t353 = (v9193 * v9191)
  t354 = (v9199 >> 0x20)
  t355 = (v9208 >> 0x3c)
  t356 = (v9201 >> (zext<64>(extract<7:0>(v9210)) & 0x3f))
  t357 = (v9217 ^ v9195)
  t358 = (v9226 * v9191)
  t359 = (v9233 ^ v9187)
  t360 = (v9189 << 0x30)
  t361 = (v9244 | v9083)
  t362 = (v9258 * v9237)
  t363 = -(v9260)
  t364 = (v9276 * v9237)
  t365 = (v9282 ^ v9187)
  t366 = (v9284 ^ v9278)
  t367 = (v9298 * v9237)
  t368 = (v9304 - v9300)
  t369 = extract<63:56>(v2048)
  t370 = extract<55:48>(v2048)
  t371 = extract<47:40>(v2048)
  t372 = extract<39:32>(v2048)
  t373 = extract<31:24>(v2048)
  t374 = extract<23:16>(v2048)
  t375 = extract<15:8>(v2048)
  t376 = extract<63:56>(v2050)
  t377 = extract<55:48>(v2050)
  t378 = extract<47:40>(v2050)
  t379 = extract<39:32>(v2050)
  t380 = extract<31:24>(v2050)
  t381 = extract<23:16>(v2050)
  t382 = extract<15:8>(v2050)
  t383 = extract<63:56>(v2054)
  t384 = extract<55:48>(v2054)
  t385 = extract<47:40>(v2054)
  t386 = extract<39:32>(v2054)
  t387 = extract<31:24>(v2054)
  t388 = extract<23:16>(v2054)
  t389 = extract<15:8>(v2054)
  t390 = extract<63:56>(v2058)
  t391 = extract<55:48>(v2058)
  t392 = extract<47:40>(v2058)
  t393 = extract<39:32>(v2058)
  t394 = extract<31:24>(v2058)
  t395 = extract<23:16>(v2058)
  t396 = extract<15:8>(v2058)
  t397 = extract<63:56>(v2056)
  t398 = extract<55:48>(v2056)
  t399 = extract<47:40>(v2056)
  t400 = extract<39:32>(v2056)
  t401 = extract<31:24>(v2056)
  t402 = extract<23:16>(v2056)
  t403 = extract<15:8>(v2056)
  t404 = extract<63:56>(v2051)
  t405 = extract<55:48>(v2051)
  t406 = extract<47:40>(v2051)
  t407 = extract<39:32>(v2051)
  t408 = extract<31:24>(v2051)
  t409 = extract<23:16>(v2051)
  t410 = extract<15:8>(v2051)
  t411 = extract<63:56>(v2053)
  t412 = extract<55:48>(v2053)
  t413 = extract<47:40>(v2053)
  t414 = extract<39:32>(v2053)
  t415 = extract<31:24>(v2053)
  t416 = extract<23:16>(v2053)
  t417 = extract<15:8>(v2053)
  t418 = extract<63:56>(v2055)
  t419 = extract<55:48>(v2055)
  t420 = extract<47:40>(v2055)
  t421 = extract<39:32>(v2055)
  t422 = extract<31:24>(v2055)
  t423 = extract<23:16>(v2055)
  t424 = extract<15:8>(v2055)
  t425 = extract<63:56>(v2057)
  t426 = extract<55:48>(v2057)
  t427 = extract<47:40>(v2057)
  t428 = extract<39:32>(v2057)
  t429 = extract<31:24>(v2057)
  t430 = extract<23:16>(v2057)
  t431 = extract<15:8>(v2057)
  t432 = extract<63:56>(v2403)
  t433 = extract<55:48>(v2403)
  t434 = extract<47:40>(v2403)
  t435 = extract<39:32>(v2403)
  t436 = extract<31:24>(v2403)
  t437 = extract<23:16>(v2403)
  t438 = extract<15:8>(v2403)
  t439 = extract<63:56>(v2059)
  t440 = extract<55:48>(v2059)
  t441 = extract<47:40>(v2059)
  t442 = extract<39:32>(v2059)
  t443 = extract<31:24>(v2059)
  t444 = extract<23:16>(v2059)
  t445 = extract<15:8>(v2059)
  t446 = extract<63:56>(v2049)
  t447 = extract<55:48>(v2049)
  t448 = extract<47:40>(v2049)
  t449 = extract<39:32>(v2049)
  t450 = extract<31:24>(v2049)
  t451 = extract<23:16>(v2049)
  t452 = extract<15:8>(v2049)
  t453 = extract<63:56>(v3295)
  t454 = extract<55:48>(v3295)
  t455 = extract<47:40>(v3295)
  t456 = extract<39:32>(v3295)
  t457 = extract<31:24>(v3295)
  t458 = extract<23:16>(v3295)
  t459 = extract<15:8>(v3295)
  t460 = extract<63:56>(v3417)
  t461 = extract<55:48>(v3417)
  t462 = extract<47:40>(v3417)
  t463 = extract<39:32>(v3417)
  t464 = extract<31:24>(v3417)
  t465 = extract<23:16>(v3417)
  t466 = extract<15:8>(v3417)
  t467 = (extract<31:0>(v3627) & 0x1)
  t468 = extract<63:56>(v3657)
  t469 = extract<55:48>(v3657)
  t470 = extract<47:40>(v3657)
  t471 = extract<39:32>(v3657)
  t472 = extract<31:24>(v3656)
  t473 = extract<23:16>(v3656)
  t474 = extract<15:8>(v3656)
  t475 = extract<63:56>(v3729)
  t476 = extract<55:48>(v3729)
  t477 = extract<47:40>(v3729)
  t478 = extract<39:32>(v3729)
  t479 = extract<31:24>(v3729)
  t480 = extract<23:16>(v3729)
  t481 = extract<15:8>(v3729)
  t482 = extract<63:56>(v3757)
  t483 = extract<55:48>(v3757)
  t484 = extract<47:40>(v3757)
  t485 = extract<39:32>(v3757)
  t486 = extract<31:24>(v3757)
  t487 = extract<23:16>(v3757)
  t488 = extract<15:8>(v3757)
  t489 = extract<63:56>(v3770)
  t490 = extract<55:48>(v3770)
  t491 = extract<47:40>(v3770)
  t492 = extract<39:32>(v3770)
  t493 = extract<31:24>(v3770)
  t494 = extract<23:16>(v3770)
  t495 = extract<15:8>(v3770)
  t496 = extract<63:56>(v3783)
  t497 = extract<55:48>(v3783)
  t498 = extract<47:40>(v3783)
  t499 = extract<39:32>(v3783)
  t500 = extract<31:24>(v3783)
  t501 = extract<23:16>(v3783)
  t502 = extract<15:8>(v3783)
  t503 = extract<63:56>(v3798)
  t504 = extract<55:48>(v3798)
  t505 = extract<47:40>(v3798)
  t506 = extract<39:32>(v3798)
  t507 = extract<31:24>(v3798)
  t508 = extract<23:16>(v3798)
  t509 = extract<15:8>(v3798)
  t510 = extract<63:56>(v3811)
  t511 = extract<55:48>(v3811)
  t512 = extract<47:40>(v3811)
  t513 = extract<39:32>(v3811)
  t514 = extract<31:24>(v3811)
  t515 = extract<23:16>(v3811)
  t516 = extract<15:8>(v3811)
  t517 = extract<63:56>(v3826)
  t518 = extract<55:48>(v3826)
  t519 = extract<47:40>(v3826)
  t520 = extract<39:32>(v3826)
  t521 = extract<31:24>(v3826)
  t522 = extract<23:16>(v3826)
  t523 = extract<15:8>(v3826)
  t524 = extract<63:56>(v3854)
  t525 = extract<55:48>(v3854)
  t526 = extract<47:40>(v3854)
  t527 = extract<39:32>(v3854)
  t528 = extract<31:24>(v3854)
  t529 = extract<23:16>(v3854)
  t530 = extract<15:8>(v3854)
  t531 = extract<63:56>(v3867)
  t532 = extract<55:48>(v3867)
  t533 = extract<47:40>(v3867)
  t534 = extract<39:32>(v3867)
  t535 = extract<31:24>(v3867)
  t536 = extract<23:16>(v3867)
  t537 = extract<15:8>(v3867)
  t538 = extract<63:56>(v3824)
  t539 = extract<55:48>(v3824)
  t540 = extract<47:40>(v3824)
  t541 = extract<39:32>(v3824)
  t542 = extract<31:24>(v3824)
  t543 = extract<23:16>(v3824)
  t544 = extract<15:8>(v3824)
  t545 = extract<15:8>(v4614)
  t546 = extract<15:0>(v4614)
  t547 = extract<63:56>(v4800)
  t548 = extract<55:48>(v4800)
  t549 = extract<47:40>(v4800)
  t550 = extract<39:32>(v4800)
  t551 = extract<31:24>(v4800)
  t552 = extract<23:16>(v4800)
  t553 = extract<15:8>(v4800)
  t554 = extract<63:56>(v5629)
  t555 = extract<55:48>(v5629)
  t556 = extract<47:40>(v5629)
  t557 = extract<39:32>(v5629)
  t558 = extract<31:24>(v5629)
  t559 = extract<23:16>(v5629)
  t560 = extract<15:8>(v5629)
  t561 = extract<63:56>(v5709)
  t562 = extract<55:48>(v5709)
  t563 = extract<47:40>(v5709)
  t564 = extract<39:32>(v5709)
  t565 = extract<31:24>(v5709)
  t566 = extract<23:16>(v5709)
  t567 = extract<15:8>(v5709)
  t568 = extract<63:56>(v5789)
  t569 = extract<55:48>(v5789)
  t570 = extract<47:40>(v5789)
  t571 = extract<39:32>(v5789)
  t572 = extract<31:24>(v5789)
  t573 = extract<23:16>(v5789)
  t574 = extract<15:8>(v5789)
  t575 = (extract<31:0>(v5872) & 0x1)
  t576 = extract<63:56>(v5933)
  t577 = extract<55:48>(v5933)
  t578 = extract<47:40>(v5933)
  t579 = extract<39:32>(v5933)
  t580 = extract<31:24>(v5933)
  t581 = extract<23:16>(v5933)
  t582 = extract<15:8>(v5933)
  t583 = extract<63:56>(v6288)
  t584 = extract<55:48>(v6288)
  t585 = extract<47:40>(v6288)
  t586 = extract<39:32>(v6288)
  t587 = extract<31:24>(v6288)
  t588 = extract<23:16>(v6288)
  t589 = extract<15:8>(v6288)
  t590 = extract<63:56>(v5983)
  t591 = extract<55:48>(v5983)
  t592 = extract<47:40>(v5983)
  t593 = extract<39:32>(v5983)
  t594 = extract<31:24>(v5914)
  t595 = extract<23:16>(v5914)
  t596 = extract<15:8>(v5914)
  t597 = extract<63:56>(v6389)
  t598 = extract<55:48>(v6389)
  t599 = extract<47:40>(v6389)
  t600 = extract<39:32>(v6389)
  t601 = extract<31:24>(v6389)
  t602 = extract<23:16>(v6389)
  t603 = extract<15:8>(v6389)
  t604 = extract<63:56>(v6625)
  t605 = extract<55:48>(v6625)
  t606 = extract<47:40>(v6625)
  t607 = extract<39:32>(v6625)
  t608 = extract<31:24>(v6625)
  t609 = extract<23:16>(v6625)
  t610 = extract<15:8>(v6625)
  t611 = extract<15:0>(v3854)
  t612 = zext<?>(v6644)
  t613 = extract<63:56>(v6850)
  t614 = extract<55:48>(v6850)
  t615 = extract<47:40>(v6850)
  t616 = extract<39:32>(v6850)
  t617 = extract<31:24>(v6850)
  t618 = extract<23:16>(v6850)
  t619 = extract<15:8>(v6850)
  t620 = extract<63:56>(v6939)
  t621 = extract<55:48>(v6939)
  t622 = extract<47:40>(v6939)
  t623 = extract<39:32>(v6939)
  t624 = extract<31:0>(v7030)
  t625 = (v7040 & 0x7fffff)
  t626 = extract<31:0>(v7081)
  t627 = -(v7064)
  t628 = (v7106 + extract<31:0>(v7132))
  t629 = (v7151 & 0x7fffff)
  t630 = (v7151 - v7109)
  t631 = (v7170 - extract<31:0>(v7149))
  t632 = (0x7fffff & v7179)
  t633 = extract<31:0>(v7212)
  t634 = -(v7162)
  t635 = (extract<31:0>(v7081) + extract<31:0>(v7132))
  t636 = (v7255 & 0x7fffff)
  t637 = (extract<31:0>(v7278) & extract<31:0>(v7132))
  t638 = (v7280 | extract<31:0>(v7253))
  t639 = (v7188 - v7162)
  t640 = (v7109 + extract<31:0>(v7149))
  t641 = -(v7313)
  t642 = (v7322 & 0x7fffff)
  t643 = (extract<31:0>(v7345) & extract<31:0>(v7149))
  t644 = (v7347 | extract<31:0>(v7311))
  t645 = (v7355 + v7230)
  t646 = (v7372 + v7288)
  t647 = (v7381 - v7363)
  t648 = extract<63:56>(v7415)
  t649 = extract<55:48>(v7415)
  t650 = extract<47:40>(v7415)
  t651 = extract<39:32>(v7415)
  t652 = extract<31:24>(v7415)
  t653 = extract<23:16>(v7415)
  t654 = extract<15:8>(v7415)
  t655 = (((v7469 == 0) ? 0x1 : 0x0) & 0x4)
  t656 = zext<?>(v7487)
  t657 = extract<31:0>(v7498)
  t658 = extract<63:56>(v7527)
  t659 = extract<55:48>(v7527)
  t660 = extract<47:40>(v7527)
  t661 = extract<39:32>(v7527)
  t662 = extract<31:24>(v7527)
  t663 = extract<23:16>(v7527)
  t664 = extract<15:8>(v7527)
  t665 = (v7552 & 0x3ffffff)
  t666 = (v7512 & 0x3ffffff)
  t667 = extract<31:0>(v7578)
  t668 = (v7585 & 0x3ffffff)
  t669 = -(v7563)
  t670 = (v7605 & 0x3ffffff)
  t671 = -(extract<31:0>(v7648))
  t672 = (0x3ffffff & v7693)
  t673 = extract<31:0>(v7726)
  t674 = (v7702 - v7677)
  t675 = extract<63:56>(v7826)
  t676 = extract<55:48>(v7826)
  t677 = extract<47:40>(v7826)
  t678 = extract<39:32>(v7826)
  t679 = extract<31:24>(v7826)
  t680 = extract<23:16>(v7826)
  t681 = extract<15:8>(v7826)
  t682 = extract<63:56>(v7839)
  t683 = extract<55:48>(v7839)
  t684 = extract<47:40>(v7839)
  t685 = extract<39:32>(v7839)
  t686 = extract<31:24>(v7839)
  t687 = extract<23:16>(v7839)
  t688 = extract<15:8>(v7839)
  t689 = extract<63:56>(v7852)
  t690 = extract<55:48>(v7852)
  t691 = extract<47:40>(v7852)
  t692 = extract<39:32>(v7852)
  t693 = extract<31:24>(v7852)
  t694 = extract<23:16>(v7852)
  t695 = extract<15:8>(v7852)
  t696 = extract<63:56>(v7865)
  t697 = extract<55:48>(v7865)
  t698 = extract<47:40>(v7865)
  t699 = extract<39:32>(v7865)
  t700 = extract<31:24>(v7865)
  t701 = extract<23:16>(v7865)
  t702 = extract<15:8>(v7865)
  t703 = extract<63:56>(v7018)
  t704 = extract<55:48>(v7018)
  t705 = extract<47:40>(v7018)
  t706 = extract<39:32>(v7018)
  t707 = extract<31:24>(v7018)
  t708 = extract<23:16>(v7018)
  t709 = extract<15:8>(v7018)
  t710 = (v7608 + extract<31:0>(v7648))
  t711 = -(v7893)
  t712 = (v7902 & 0x3ffffff)
  t713 = (extract<31:0>(v7925) & extract<31:0>(v7648))
  t714 = (v7927 | extract<31:0>(v7878))
  t715 = (v7935 + v7744)
  t716 = extract<31:0>(v7752)
  t717 = (v7952 - v7943)
  t718 = extract<63:56>(v8065)
  t719 = extract<55:48>(v8065)
  t720 = extract<47:40>(v8065)
  t721 = extract<39:32>(v8065)
  t722 = extract<31:24>(v8065)
  t723 = extract<23:16>(v8065)
  t724 = extract<15:8>(v8065)
  t725 = extract<63:56>(v8246)
  t726 = extract<55:48>(v8246)
  t727 = extract<47:40>(v8246)
  t728 = extract<39:32>(v8246)
  t729 = extract<31:24>(v8246)
  t730 = extract<23:16>(v8246)
  t731 = extract<15:8>(v8246)
  t732 = extract<63:56>(v8403)
  t733 = extract<55:48>(v8403)
  t734 = extract<47:40>(v8403)
  t735 = extract<39:32>(v8403)
  t736 = extract<31:24>(v8403)
  t737 = extract<23:16>(v8403)
  t738 = extract<15:8>(v8403)
  t739 = extract<63:56>(v8631)
  t740 = extract<55:48>(v8631)
  t741 = extract<47:40>(v8631)
  t742 = extract<39:32>(v8631)
  t743 = extract<31:24>(v8631)
  t744 = extract<23:16>(v8631)
  t745 = extract<15:8>(v8631)
  t746 = extract<63:56>(v8742)
  t747 = extract<55:48>(v8742)
  t748 = extract<47:40>(v8742)
  t749 = extract<39:32>(v8742)
  t750 = extract<31:24>(v8742)
  t751 = extract<23:16>(v8742)
  t752 = extract<15:8>(v8742)
  t753 = extract<63:56>(v9065)
  t754 = extract<55:48>(v9065)
  t755 = extract<47:40>(v9065)
  t756 = extract<39:32>(v9065)
  t757 = extract<31:24>(v9065)
  t758 = extract<23:16>(v9065)
  t759 = extract<15:8>(v9065)
  t760 = extract<63:56>(v9073)
  t761 = extract<55:48>(v9073)
  t762 = extract<47:40>(v9073)
  t763 = extract<39:32>(v9073)
  t764 = extract<31:24>(v9073)
  t765 = extract<23:16>(v9073)
  t766 = extract<15:8>(v9073)
  t767 = extract<63:56>(v9105)
  t768 = extract<55:48>(v9105)
  t769 = extract<47:40>(v9105)
  t770 = extract<39:32>(v9105)
  t771 = extract<31:24>(v9105)
  t772 = extract<23:16>(v9105)
  t773 = extract<15:8>(v9105)
  t774 = extract<63:56>(v9103)
  t775 = extract<55:48>(v9103)
  t776 = extract<47:40>(v9103)
  t777 = extract<39:32>(v9103)
  t778 = extract<31:24>(v9103)
  t779 = extract<23:16>(v9103)
  t780 = extract<15:8>(v9103)
  t781 = extract<7:0>(v9251)
  t782 = (0x2 * extract<7:0>(v9251))
  t783 = (0x3 * extract<7:0>(v9251))
  t784 = (0x4 * extract<7:0>(v9251))
  t785 = (0x5 * extract<7:0>(v9251))
  t786 = (0x6 * extract<7:0>(v9251))
  t787 = (0x7 * extract<7:0>(v9251))
  t788 = (0x8 * extract<7:0>(v9251))
  t789 = (0x9 * extract<7:0>(v9251))
  t790 = (0xa * extract<7:0>(v9251))
  t791 = (0xb * extract<7:0>(v9251))
  t792 = (0xc * extract<7:0>(v9251))
  t793 = (0xd * extract<7:0>(v9251))
  t794 = (0xe * extract<7:0>(v9251))
  t795 = (0xf * extract<7:0>(v9251))
  t796 = (0x10 * extract<7:0>(v9251))
  t797 = (0x11 * extract<7:0>(v9251))
  t798 = (0x12 * extract<7:0>(v9251))
  t799 = (0x13 * extract<7:0>(v9251))
  t800 = (0x14 * extract<7:0>(v9251))
  t801 = (0x15 * extract<7:0>(v9251))
  t802 = (0x16 * extract<7:0>(v9251))
  t803 = (0x17 * extract<7:0>(v9251))
  t804 = (0x18 * extract<7:0>(v9251))
  t805 = (0x19 * extract<7:0>(v9251))
  t806 = (0x1a * extract<7:0>(v9251))
  t807 = (0x1b * extract<7:0>(v9251))
  t808 = (0x1c * extract<7:0>(v9251))
  t809 = (0x1d * extract<7:0>(v9251))
  t810 = (0x1e * extract<7:0>(v9251))
  t811 = (0x1f * extract<7:0>(v9251))
  t812 = (0x20 * extract<7:0>(v9251))
  t813 = (0x21 * extract<7:0>(v9251))
  t814 = (0x22 * extract<7:0>(v9251))
  t815 = (0x23 * extract<7:0>(v9251))
  t816 = (0x24 * extract<7:0>(v9251))
  t817 = (0x25 * extract<7:0>(v9251))
  t818 = (0x26 * extract<7:0>(v9251))
  t819 = (0x27 * extract<7:0>(v9251))
  t820 = (0x28 * extract<7:0>(v9251))
  t821 = (0x29 * extract<7:0>(v9251))
  t822 = (0x2a * extract<7:0>(v9251))
  t823 = (0x2b * extract<7:0>(v9251))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142866e06: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14241831a: mov rbp, rsp
    rbp = v2770;

    // 0x142418324: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142418330: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x142418338: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x142418390: imul rcx, r13
    rcx = v2882;

    // 0x1424183e4: mov r9, r8
    r9 = v2805;

    // 0x1424183e7: xor r9, rax
    r9 = v2989;

    // 0x1424183ee: mov rcx, r9
    rcx = v3000;

    // 0x1424183f5: mov rdx, r9
    rdx = v3000;

    // 0x142418409: mov r14, r8
    r14 = v2805;

    // 0x14241840c: xor r14, rbx
    r14 = v3029;

    // 0x142418413: mov rcx, r14
    rcx = v3040;

    // 0x14241841a: mov r15, r14
    r15 = v3040;

    // 0x142418453: mov rbx, r8
    rbx = v2805;

    // 0x142418456: xor rbx, r9
    rbx = v3107;

    // 0x14241845d: mov rcx, rbx
    rcx = v3129;

    // 0x142418464: mov r14, rbx
    r14 = v3129;

    // 0x142418493: mov r14, r8
    r14 = v2805;

    // 0x142418496: xor r14, rbx
    r14 = v3196;

    // 0x14241849d: mov rcx, r14
    rcx = v3207;

    // 0x1424184a4: mov r15, r14
    r15 = v3207;

    // 0x1424184d7: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1424184ed: mov r12, rdx
    r12 = v3295;

    // 0x1424184f0: xor r12, r9
    r12 = t1;

    // 0x1424184f3: imul r12, r9
    r12 = t2;

    // 0x1424184f7: mov rcx, r12
    rcx = v3319;

    // 0x1424184fa: shr rcx, 0x3c
    rcx = t3;

    // 0x1424184fe: mov r14, r12
    r14 = v3319;

    // 0x142418501: shr r14, 0x20
    r14 = t4;

    // 0x142418505: shr r14, cl
    r14 = t5;

    // 0x142418512: mov rax, rdx
    rax = v3295;

    // 0x142418515: xor rax, rsi
    rax = t6;

    // 0x142418518: imul rax, rsi
    rax = t7;

    // 0x14241851c: mov rcx, rax
    rcx = v3359;

    // 0x14241851f: shr rcx, 0x3c
    rcx = t8;

    // 0x142418523: mov r15, rax
    r15 = v3359;

    // 0x142418526: shr r15, 0x20
    r15 = t9;

    // 0x14241852a: shr r15, cl
    r15 = t10;

    // 0x14241852d: xor r14, r12
    r14 = t11;

    // 0x142418530: imul r14, r9
    r14 = t12;

    // 0x142418534: xor r15, rax
    r15 = t13;

    // 0x142418537: imul r15, rsi
    r15 = t14;

    // 0x14241853b: xor r14, r15
    r14 = t15;

    // 0x14241853e: mov rsi, r15
    rsi = v3406;

    // 0x14241854b: xor r9, r14
    r9 = t16;

    // 0x14241855c: mov r14, rdx
    r14 = v3295;

    // 0x14241855f: xor r14, rax
    r14 = t17;

    // 0x142418562: imul r14, rax
    r14 = t18;

    // 0x142418566: mov rcx, r14
    rcx = v3450;

    // 0x142418569: shr rcx, 0x3c
    rcx = t19;

    // 0x14241856d: mov r15, r14
    r15 = v3450;

    // 0x142418570: shr r15, 0x20
    r15 = t20;

    // 0x142418574: shr r15, cl
    r15 = t21;

    // 0x142418577: xor r15, r14
    r15 = t22;

    // 0x14241857a: imul r15, rax
    r15 = t23;

    // 0x14241857e: xor r15, rsi
    r15 = t24;

    // 0x14241858f: xor r14, r15
    r14 = t25;

    // 0x14241859c: xor rdx, rax
    rdx = t26;

    // 0x14241859f: imul rdx, rax
    rdx = t27;

    // 0x1424185a3: mov rcx, rdx
    rcx = v3526;

    // 0x1424185a6: shr rcx, 0x3c
    rcx = t28;

    // 0x1424185aa: mov r12, rdx
    r12 = v3526;

    // 0x1424185ad: shr r12, 0x20
    r12 = t29;

    // 0x1424185b1: shr r12, cl
    r12 = t30;

    // 0x1424185b4: or r14, r9
    r14 = t31;

    // 0x1424185b7: xor r12, rdx
    r12 = t32;

    // 0x1424185ba: imul r12, rax
    r12 = t33;

    // 0x1424185be: xor r12, rsi
    r12 = t34;

    // 0x1424185cb: xor rax, r12
    rax = t35;

    // 0x1424185d6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2927;

    // 0x1424185df: or rax, r14
    rax = t36;

    // 0x1424185e7: sete dl
    rdx = t37;

    // 0x1424185f7: or rax, r10
    rax = v2957;

    // 0x1424185fa: and edx, esi
    rdx = t38;

    // 0x1424185fc: mov r9, rsi
    r9 = v3607;

    // 0x142418603: or r8, rdx
    r8 = v3657;

    // 0x142418610: or rax, rcx
    rax = v3684;

    // 0x142418613: or rax, r8
    rax = t39;

    // 0x142418620: imul rcx, rax
    rcx = t40;

    // 0x14241862e: add rax, rcx
    rax = t41;

    // 0x142418631: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x142418638: imul rax, qword ptr [rcx + 0x48]
    rax = t42;

    // 0x142418644: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x14241864e: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x142418656: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x14241865e: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x142418669: mov r12, qword ptr [rcx + 0xc0]
    r12 = v2390;

    // 0x142418670: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x14241867e: mov rax, qword ptr [rcx + 0xf8]
    rax = v2053;

    // 0x14241868c: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x142418693: mov rax, qword ptr [rcx + 0x120]
    rax = v2057;

    // 0x1424186af: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x1424186b6: mov rsi, qword ptr [rcx + 0x158]
    rsi = v2059;

    // 0x1424186c1: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x1424186f1: mov r11, rsi
    r11 = v3893;

    // 0x1424186f4: sub r11, rdx
    r11 = t43;

    // 0x1424186f7: mov r8, r11
    r8 = v3897;

    // 0x1424186fa: sub r8, rcx
    r8 = t44;

    // 0x142418707: add rbx, r8
    rbx = t45;

    // 0x14241870a: imul rbx, r13
    rbx = v3917;

    // 0x14241870e: add rcx, rdx
    rcx = t46;

    // 0x142418711: add rcx, rbx
    rcx = t47;

    // 0x142418714: mov r8, rsi
    r8 = v3893;

    // 0x142418717: sub r8, r14
    r8 = v3945;

    // 0x14241871a: imul r8, r13
    r8 = v3947;

    // 0x14241873a: mov r8, r14
    r8 = v3882;

    // 0x142418747: mov r15, r14
    r15 = v3882;

    // 0x142418759: or r15, rbx
    r15 = v3987;

    // 0x14241875c: mov r8, rsi
    r8 = v3893;

    // 0x142418762: imul r8, r13
    r8 = v4035;

    // 0x142418773: lea rbx, [rax + rcx]
    rbx = t48;

    // 0x142418777: sub rbx, r15
    rbx = t49;

    // 0x14241877d: sub rbx, r8
    rbx = t50;

    // 0x14241878a: add r8, rbx
    r8 = t51;

    // 0x14241878d: imul r8, r9
    r8 = v4084;

    // 0x1424187a6: mov rbx, r11
    rbx = v3897;

    // 0x1424187a9: sub rbx, r8
    rbx = t52;

    // 0x1424187b6: add r15, rbx
    r15 = t53;

    // 0x1424187b9: imul r15, r13
    r15 = v4130;

    // 0x1424187bd: add r8, rdx
    r8 = t54;

    // 0x1424187c0: add r8, r15
    r8 = t55;

    // 0x1424187de: sub rsi, rax
    rsi = t56;

    // 0x1424187e1: mov rbx, rsi
    rbx = v4180;

    // 0x1424187e4: sub rbx, r8
    rbx = t57;

    // 0x1424187f1: add r15, rbx
    r15 = t58;

    // 0x1424187f4: imul r15, r13
    r15 = v4200;

    // 0x1424187f8: add r8, rax
    r8 = t59;

    // 0x1424187fb: add r8, r15
    r8 = t60;

    // 0x142418820: mov rbx, r11
    rbx = v3897;

    // 0x142418823: sub rbx, r8
    rbx = t61;

    // 0x142418830: add r15, rbx
    r15 = t62;

    // 0x142418833: imul r15, r13
    r15 = v4264;

    // 0x142418837: add r8, rdx
    r8 = t63;

    // 0x14241883a: add r8, r15
    r8 = t64;

    // 0x142418872: mov r10, r12
    r10 = v3796;

    // 0x14241887c: mov r15, r12
    r15 = v3796;

    // 0x14241887f: sub r15, rax
    r15 = t65;

    // 0x142418882: sub r15, r8
    r15 = t66;

    // 0x142418885: add rbx, r15
    rbx = t67;

    // 0x142418888: imul rbx, r13
    rbx = v4360;

    // 0x14241888c: add r8, rbx
    r8 = t68;

    // 0x14241888f: sub rsi, r8
    rsi = t69;

    // 0x14241889c: add r12, rsi
    r12 = t70;

    // 0x1424188ac: add rsi, r15
    rsi = t71;

    // 0x1424188af: sub rsi, rbx
    rsi = t72;

    // 0x1424188b2: mov r9, qword ptr [rbp - 0x10]
    r9 = v2976;

    // 0x1424188b6: imul r12, r9
    r12 = v4390;

    // 0x1424188ba: sub rsi, r12
    rsi = t73;

    // 0x1424188c7: add rbx, rsi
    rbx = t74;

    // 0x1424188ca: add r8, rax
    r8 = t75;

    // 0x1424188cd: add r8, r12
    r8 = t76;

    // 0x1424188d0: mov r12, qword ptr [rbp - 0x18]
    r12 = v2927;

    // 0x1424188d4: imul rbx, r12
    rbx = v4439;

    // 0x1424188d8: add r8, rbx
    r8 = t77;

    // 0x1424188fa: mov rsi, r11
    rsi = v3897;

    // 0x1424188fd: sub rsi, rax
    rsi = t78;

    // 0x14241890a: add r8, rsi
    r8 = t79;

    // 0x14241890d: imul r8, r13
    r8 = v4513;

    // 0x142418918: add rax, rdx
    rax = t80;

    // 0x14241891b: add rax, r8
    rax = t81;

    // 0x142418939: sub r11, rax
    r11 = t82;

    // 0x142418946: add rsi, r11
    rsi = t83;

    // 0x142418949: imul rsi, r13
    rsi = v4584;

    // 0x14241894d: add rax, rdx
    rax = t84;

    // 0x142418950: add rax, rsi
    rax = t85;

    // 0x14241895d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3854;

    // 0x14241897f: mov r8, r10
    r8 = v4329;

    // 0x142418982: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2792;

    // 0x14241899c: imul r11, r13
    r11 = v4669;

    // 0x1424189a4: mov r10, qword ptr [rbp - 0x38]
    r10 = v2853;

    // 0x1424189a8: mov rbx, r10
    rbx = v4683;

    // 0x1424189d1: imul r15, r9
    r15 = v4697;

    // 0x1424189e8: mov r11, rdx
    r11 = v4641;

    // 0x1424189ee: imul rsi, r12
    rsi = v4752;

    // 0x1424189ff: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3867;

    // 0x142418a06: imul r8, rsi
    r8 = t86;

    // 0x142418a14: add r8, qword ptr [rsi + rax]
    r8 = v4794;

    // 0x142418a49: imul rdx, r13
    rdx = v4847;

    // 0x142418a60: imul rax, r9
    rax = v4877;

    // 0x142418a7d: imul rsi, r12
    rsi = v4907;

    // 0x142418a95: mov r9, rdi
    r9 = v2807;

    // 0x142418ab8: imul rsi, r13
    rsi = v4984;

    // 0x142418abc: mov r15, r13
    r15 = v2849;

    // 0x142418adf: imul r8, r12
    r8 = v5025;

    // 0x142418afa: mov rdx, rcx
    rdx = v5055;

    // 0x142418b07: mov rsi, r14
    rsi = v3882;

    // 0x142418b0a: xor rsi, rax
    rsi = v5065;

    // 0x142418b11: mov rcx, rsi
    rcx = v5076;

    // 0x142418b18: mov r10, rsi
    r10 = v5076;

    // 0x142418b33: mov rbx, r10
    rbx = v5131;

    // 0x142418b40: mov r8, r14
    r8 = v3882;

    // 0x142418b43: xor r8, rsi
    r8 = v5137;

    // 0x142418b4a: mov rcx, r8
    rcx = v5148;

    // 0x142418b51: mov rax, r8
    rax = v5148;

    // 0x142418b68: mov r10, r14
    r10 = v3882;

    // 0x142418b6b: xor r10, r8
    r10 = v5184;

    // 0x142418b72: mov rcx, r10
    rcx = v5195;

    // 0x142418b79: mov r11, r10
    r11 = v5195;

    // 0x142418bcb: mov r10, r14
    r10 = v3882;

    // 0x142418bce: xor r10, rsi
    r10 = v5303;

    // 0x142418bd5: mov rcx, r10
    rcx = v5314;

    // 0x142418bdc: mov r11, r10
    r11 = v5314;

    // 0x142418c1d: xor r14, r8
    r14 = v5406;

    // 0x142418c24: mov rcx, r14
    rcx = v5415;

    // 0x142418c2b: mov r10, r14
    r10 = v5415;

    // 0x142418c62: mov r14, rax
    r14 = v5496;

    // 0x142418c73: mov r12, qword ptr [rbp - 0x30]
    r12 = v3783;

    // 0x142418c77: mov r10, r12
    r10 = v5518;

    // 0x142418c7a: xor r10, r8
    r10 = t87;

    // 0x142418c7d: imul r10, r8
    r10 = t88;

    // 0x142418c81: mov rcx, r10
    rcx = v5529;

    // 0x142418c84: shr rcx, 0x3c
    rcx = t89;

    // 0x142418c88: mov rsi, r10
    rsi = v5529;

    // 0x142418c8b: shr rsi, 0x20
    rsi = t90;

    // 0x142418c8f: shr rsi, cl
    rsi = t91;

    // 0x142418c9c: mov rbx, r12
    rbx = v5518;

    // 0x142418c9f: xor rbx, r11
    rbx = t92;

    // 0x142418ca2: imul rbx, r11
    rbx = t93;

    // 0x142418ca6: mov rcx, rbx
    rcx = v5569;

    // 0x142418ca9: shr rcx, 0x3c
    rcx = t94;

    // 0x142418cad: mov rax, rbx
    rax = v5569;

    // 0x142418cb0: shr rax, 0x20
    rax = t95;

    // 0x142418cb4: shr rax, cl
    rax = t96;

    // 0x142418cb7: xor rsi, r10
    rsi = t97;

    // 0x142418cba: imul rsi, r8
    rsi = t98;

    // 0x142418cbe: xor rax, rbx
    rax = t99;

    // 0x142418cc1: imul rax, r11
    rax = t100;

    // 0x142418cc5: xor rsi, rax
    rsi = t101;

    // 0x142418cd2: xor rcx, rsi
    rcx = t102;

    // 0x142418cd5: mov rdx, rcx
    rdx = v5629;

    // 0x142418ce9: mov r8, r12
    r8 = v5518;

    // 0x142418cec: xor r8, rsi
    r8 = t103;

    // 0x142418cef: imul r8, rsi
    r8 = t104;

    // 0x142418cf3: mov rcx, r8
    rcx = v5660;

    // 0x142418cf6: shr rcx, 0x3c
    rcx = t105;

    // 0x142418cfa: mov r10, r8
    r10 = v5660;

    // 0x142418cfd: shr r10, 0x20
    r10 = t106;

    // 0x142418d01: shr r10, cl
    r10 = t107;

    // 0x142418d04: xor r10, r8
    r10 = t108;

    // 0x142418d07: imul r10, rsi
    r10 = t109;

    // 0x142418d0b: xor r10, rax
    r10 = t110;

    // 0x142418d18: xor rcx, r10
    rcx = t111;

    // 0x142418d1b: mov rdi, rcx
    rdi = v5709;

    // 0x142418d2f: mov r8, r12
    r8 = v5518;

    // 0x142418d32: xor r8, rsi
    r8 = t112;

    // 0x142418d35: imul r8, rsi
    r8 = t113;

    // 0x142418d39: mov rcx, r8
    rcx = v5740;

    // 0x142418d3c: shr rcx, 0x3c
    rcx = t114;

    // 0x142418d40: mov r11, r8
    r11 = v5740;

    // 0x142418d43: shr r11, 0x20
    r11 = t115;

    // 0x142418d47: shr r11, cl
    r11 = t116;

    // 0x142418d4a: xor r11, r8
    r11 = t117;

    // 0x142418d4d: imul r11, rsi
    r11 = t118;

    // 0x142418d51: xor r11, rax
    r11 = t119;

    // 0x142418d5e: xor rcx, r11
    rcx = t120;

    // 0x142418d61: mov r8, rcx
    r8 = v5789;

    // 0x142418d7f: sub rsi, r13
    rsi = v5822;

    // 0x142418d82: imul rsi, rcx
    rsi = v5824;

    // 0x142418d86: mov r14, rcx
    r14 = v5815;

    // 0x142418d8d: mov rcx, rdi
    rcx = v5716;

    // 0x142418d90: or rcx, rdx
    rcx = t121;

    // 0x142418d95: or rcx, r8
    rcx = t122;

    // 0x142418d98: sete dl
    rdx = t123;

    // 0x142418da5: mov r11, r12
    r11 = v5518;

    // 0x142418da8: xor r11, r8
    r11 = t124;

    // 0x142418dab: imul r11, r8
    r11 = t125;

    // 0x142418daf: mov rcx, r11
    rcx = v5885;

    // 0x142418db2: shr rcx, 0x3c
    rcx = t126;

    // 0x142418db6: mov rdi, r11
    rdi = v5885;

    // 0x142418db9: shr rdi, 0x20
    rdi = t127;

    // 0x142418dbd: shr rdi, cl
    rdi = t128;

    // 0x142418dc0: and edx, r15d
    rdx = t129;

    // 0x142418dc3: xor rdi, r11
    rdi = t130;

    // 0x142418dc6: imul rdi, r8
    rdi = t131;

    // 0x142418dca: xor rdi, rax
    rdi = t132;

    // 0x142418dd4: add rsi, r13
    rsi = v5832;

    // 0x142418dd7: mov rcx, rdi
    rcx = v5933;

    // 0x142418dda: sub rcx, rsi
    rcx = t133;

    // 0x142418de7: add rax, rcx
    rax = t134;

    // 0x142418dea: imul rax, rdx
    rax = t135;

    // 0x142418dee: mov r12, rdx
    r12 = v5915;

    // 0x142418df1: add rax, rsi
    rax = t136;

    // 0x142418dfe: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2805;

    // 0x142418e05: xor rdi, rsi
    rdi = v5993;

    // 0x142418e0c: mov rcx, rdi
    rcx = v6004;

    // 0x142418e13: mov rdx, rdi
    rdx = v6004;

    // 0x142418e2f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2976;

    // 0x142418e47: sub rsi, rax
    rsi = t137;

    // 0x142418e4a: imul rsi, rcx
    rsi = v6086;

    // 0x142418e4e: mov rcx, rdx
    rcx = v6044;

    // 0x142418e51: sub rcx, rax
    rcx = t138;

    // 0x142418e54: sub rcx, rsi
    rcx = t139;

    // 0x142418e61: add rdi, rcx
    rdi = t140;

    // 0x142418e6e: mov r11, qword ptr [rbp - 0x48]
    r11 = v3295;

    // 0x142418e72: xor r11, r8
    r11 = t141;

    // 0x142418e75: imul r11, r8
    r11 = t142;

    // 0x142418e79: mov rcx, r11
    rcx = v6137;

    // 0x142418e7c: shr rcx, 0x3c
    rcx = t143;

    // 0x142418e80: mov rbx, r11
    rbx = v6137;

    // 0x142418e83: shr rbx, 0x20
    rbx = t144;

    // 0x142418e87: shr rbx, cl
    rbx = t145;

    // 0x142418e8a: xor rbx, r11
    rbx = t146;

    // 0x142418e8d: imul rbx, r8
    rbx = t147;

    // 0x142418e91: xor rbx, qword ptr [rbp - 0x58]
    rbx = t148;

    // 0x142418e95: mov r15, qword ptr [rbp - 0x78]
    r15 = v3589;

    // 0x142418e9d: lea rcx, [rsi + rdi]
    rcx = v6094;

    // 0x142418ea1: add rcx, rax
    rcx = t149;

    // 0x142418ea4: sub rbx, rax
    rbx = t150;

    // 0x142418ea7: sub rbx, rsi
    rbx = t151;

    // 0x142418eaa: sub rbx, rdi
    rbx = v6208;

    // 0x142418eb7: sub rax, rcx
    rax = t152;

    // 0x142418eba: mov r10, qword ptr [rbp - 0x90]
    r10 = v3684;

    // 0x142418ec1: imul rax, r10
    rax = v6226;

    // 0x142418ec5: sub rbx, rax
    rbx = t153;

    // 0x142418ed2: add rsi, rbx
    rsi = t154;

    // 0x142418ed5: add rcx, qword ptr [rbp - 0xc0]
    rcx = t155;

    // 0x142418edc: add rcx, rax
    rcx = t156;

    // 0x142418ee9: add rax, rcx
    rax = t157;

    // 0x142418eec: imul rsi, qword ptr [rbp - 0x80]
    rsi = t158;

    // 0x142418ef1: add rax, rsi
    rax = t159;

    // 0x142418f02: mov r8, r9
    r8 = v4956;

    // 0x142418f08: add rdi, qword ptr [rbp - 0xe0]
    rdi = t160;

    // 0x142418f19: mov r13, qword ptr [rbp - 0x20]
    r13 = v3757;

    // 0x142418f1d: imul rsi, r13
    rsi = t161;

    // 0x142418f21: sub r13, rdi
    r13 = t162;

    // 0x142418f2e: lea rax, [r9 + r13]
    rax = t163;

    // 0x142418f40: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4479;

    // 0x142418f44: mov r11, rdx
    r11 = v6367;

    // 0x142418f4e: or r12, r14
    r12 = t164;

    // 0x142418f51: mov rcx, r9
    rcx = v6342;

    // 0x142418f54: sub rcx, rax
    rcx = v6396;

    // 0x142418f57: sub rsi, rdi
    rsi = t165;

    // 0x142418f5a: add rsi, rcx
    rsi = t166;

    // 0x142418f5d: mov r14, rcx
    r14 = v6398;

    // 0x142418f60: sub r14, rdi
    r14 = t167;

    // 0x142418f63: add r11, r14
    r11 = v6424;

    // 0x142418f66: imul r11, r12
    r11 = t168;

    // 0x142418f6e: sub rsi, r11
    rsi = t169;

    // 0x142418f71: imul rsi, qword ptr [rbp - 0x10]
    rsi = v6455;

    // 0x142418f76: add rax, r11
    rax = v6440;

    // 0x142418f79: sub r13, rax
    r13 = t170;

    // 0x142418f7c: sub r13, rsi
    r13 = t171;

    // 0x142418f89: add r13, r9
    r13 = t172;

    // 0x142418f8c: add rdx, r14
    rdx = v6424;

    // 0x142418f8f: sub rdx, r11
    rdx = t173;

    // 0x142418f92: add rax, rdi
    rax = t174;

    // 0x142418f95: sub rdx, rsi
    rdx = t175;

    // 0x142418f98: add rax, rsi
    rax = t176;

    // 0x142418f9b: mov rcx, r13
    rcx = v6507;

    // 0x142418fa2: mov r14, r15
    r14 = v6184;

    // 0x142418fa5: sub rdx, rcx
    rdx = v6539;

    // 0x142418fa8: sub r13, rcx
    r13 = v6507;

    // 0x142418fab: add rax, rcx
    rax = v6547;

    // 0x142418fae: imul rdx, r10
    rdx = v6563;

    // 0x142418fb2: mov r9, r10
    r9 = v6234;

    // 0x142418fb5: sub r13, rdx
    r13 = t177;

    // 0x142418fb8: add rax, rdx
    rax = t178;

    // 0x142418fc5: add rcx, rax
    rcx = t179;

    // 0x142418fc8: mov r11, qword ptr [rbp - 0x80]
    r11 = v3657;

    // 0x142418fcc: imul r13, r11
    r13 = t180;

    // 0x142418fd0: add rcx, r13
    rcx = t181;

    // 0x142418fd7: movzx edx, word ptr [rbp - 0x50]
    rdx = t182;

    // 0x142418fdb: mov rax, rdx
    rax = v6646;

    // 0x142418fde: neg rax
    rax = t183;

    // 0x142418feb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3770;

    // 0x142418fef: imul rsi, rcx
    rsi = t184;

    // 0x142418ff3: sub rcx, rdx
    rcx = t185;

    // 0x142418ff6: mov r15, qword ptr [rbp - 0x18]
    r15 = v5496;

    // 0x142418ffa: mov r13, r15
    r13 = v6674;

    // 0x142419001: mov rdi, rax
    rdi = v6650;

    // 0x142419004: sub rdi, r13
    rdi = v6682;

    // 0x142419007: mov r10, qword ptr [rbp - 0x48]
    r10 = v3295;

    // 0x14241900b: add r10, rdi
    r10 = t186;

    // 0x14241900e: add rsi, rdi
    rsi = t187;

    // 0x142419011: imul r12, r10
    r12 = t188;

    // 0x142419015: sub rcx, r13
    rcx = v6666;

    // 0x142419018: sub rcx, r12
    rcx = t189;

    // 0x14241901b: sub rsi, r12
    rsi = t190;

    // 0x14241901e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6071;

    // 0x142419022: imul rsi, rbx
    rsi = v6730;

    // 0x142419026: sub r10, r12
    r10 = t191;

    // 0x142419029: sub r10, rsi
    r10 = t192;

    // 0x14241902c: add r13, rdx
    r13 = v6646;

    // 0x14241902f: add r13, r12
    r13 = t193;

    // 0x142419032: sub rcx, rsi
    rcx = t194;

    // 0x142419035: add r13, rsi
    r13 = t195;

    // 0x142419038: mov rsi, rcx
    rsi = v6776;

    // 0x14241903f: sub r10, rsi
    r10 = v6752;

    // 0x142419042: sub rcx, rsi
    rcx = v6776;

    // 0x142419045: add r13, rsi
    r13 = v6784;

    // 0x142419048: mov rdi, r9
    rdi = v6591;

    // 0x14241904b: mov rsi, r10
    rsi = v6798;

    // 0x14241904e: imul rsi, r9
    rsi = v6824;

    // 0x142419052: sub rcx, rsi
    rcx = t196;

    // 0x142419055: add r13, rsi
    r13 = t197;

    // 0x142419058: imul rcx, r11
    rcx = t198;

    // 0x14241905c: add r13, rcx
    r13 = t199;

    // 0x14241906d: mov r9, qword ptr [rbp - 0x30]
    r9 = v3783;

    // 0x142419071: imul r13, r9
    r13 = t200;

    // 0x142419075: sub r13, rdx
    r13 = t201;

    // 0x14241907c: sub rax, r13
    rax = v6650;

    // 0x14241907f: add r9, rax
    r9 = t202;

    // 0x142419082: add rax, qword ptr [rbp - 0x60]
    rax = v6889;

    // 0x142419086: add r13, rdx
    r13 = v6646;

    // 0x142419091: or r14, qword ptr [rbp - 0x28]
    r14 = v5983;

    // 0x142419099: or r14, rbx
    r14 = t203;

    // 0x14241909c: imul r14, r9
    r14 = t204;

    // 0x1424190a0: sub rax, r14
    rax = t205;

    // 0x1424190a3: sub r9, r14
    r9 = t206;

    // 0x1424190a6: add r13, r14
    r13 = t207;

    // 0x1424190a9: imul rax, rdi
    rax = v6968;

    // 0x1424190ad: mov rcx, r9
    rcx = v6976;

    // 0x1424190b0: sub rcx, rax
    rcx = t208;

    // 0x1424190b3: add r13, rax
    r13 = t209;

    // 0x1424190b6: imul rcx, r11
    rcx = t210;

    // 0x1424190ba: add r13, rcx
    r13 = t211;

    // 0x1424190bd: mov r14, qword ptr [rbp - 0x70]
    r14 = v4479;

    // 0x1424190c4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3826;

    // 0x1424190cb: or eax, ecx
    rax = t212;

    // 0x1424190cd: lea r10d, [r14 + rcx]
    r10 = t213;

    // 0x1424190d1: mov esi, r10d
    rsi = t213;

    // 0x1424190e2: and esi, edi
    rsi = t214;

    // 0x1424190e7: mov rax, rcx
    rax = v7030;

    // 0x1424190ea: shr rax, 0x17
    rax = t215;

    // 0x1424190ee: mov rdx, r14
    rdx = v7026;

    // 0x1424190fb: lea r11d, [rdx + rax]
    r11 = t216;

    // 0x1424190ff: or edx, eax
    rdx = t217;

    // 0x142419106: seta bl
    rbx = t218;

    // 0x14241910f: seta r9b
    r9 = t219;

    // 0x142419113: add r11d, ebx
    r11 = t220;

    // 0x142419116: mov r15d, r11d
    r15 = t220;

    // 0x142419119: and r15d, edi
    r15 = t221;

    // 0x14241911c: sub r11d, edx
    r11 = t222;

    // 0x14241911f: sub r11d, r9d
    r11 = t223;

    // 0x142419122: and edi, r11d
    rdi = t224;

    // 0x142419125: shl r11, 0x17
    r11 = t225;

    // 0x142419129: or r10, r11
    r10 = v7196;

    // 0x14241912c: mov r11, rcx
    r11 = v7030;

    // 0x14241912f: shr r11, 0x2e
    r11 = t226;

    // 0x142419133: mov rsi, r14
    rsi = v7026;

    // 0x14241913d: or r12d, r11d
    r12 = t227;

    // 0x142419145: seta cl
    rcx = t228;

    // 0x142419148: add eax, ebx
    rax = t229;

    // 0x142419152: sete r8b
    r8 = t230;

    // 0x142419156: and r8d, ebx
    r8 = t231;

    // 0x142419159: or r8d, ecx
    r8 = t232;

    // 0x142419161: seta al
    rax = t233;

    // 0x142419164: add edx, r9d
    rdx = t234;

    // 0x142419167: neg edx
    rdx = t235;

    // 0x142419171: sete cl
    rcx = t236;

    // 0x142419174: and ecx, r9d
    rcx = t237;

    // 0x142419177: or ecx, eax
    rcx = t238;

    // 0x142419179: add ecx, r12d
    rcx = t239;

    // 0x14241917c: add esi, r11d
    rsi = t240;

    // 0x14241917f: add esi, r8d
    rsi = t241;

    // 0x142419182: sub esi, ecx
    rsi = t242;

    // 0x14241918e: and rax, r10
    rax = t243;

    // 0x142419191: shl rsi, 0x2e
    rsi = t244;

    // 0x142419195: or rax, rsi
    rax = t245;

    // 0x142419198: mov r8, rax
    r8 = v7415;

    // 0x14241919f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5789;

    // 0x1424191a6: or rcx, qword ptr [rbp - 0xd0]
    rcx = t246;

    // 0x1424191ad: mov rax, qword ptr [rbp - 0x78]
    rax = v3589;

    // 0x1424191b1: or rax, qword ptr [rbp - 0x10]
    rax = v6071;

    // 0x1424191b5: mov dl, byte ptr [rbp - 1]
    rdx = t247;

    // 0x1424191b8: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3629;

    // 0x1424191c2: or rcx, qword ptr [rbp - 0xd8]
    rcx = t248;

    // 0x1424191c9: setne cl
    rcx = t249;

    // 0x1424191cc: or cl, dl
    rcx = t249;

    // 0x1424191ce: and cl, sil
    rcx = t250;

    // 0x1424191d1: movzx r12d, cl
    r12 = t251;

    // 0x1424191d5: or r12, rax
    r12 = t252;

    // 0x1424191d8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3854;

    // 0x1424191dc: mov eax, edx
    rax = t253;

    // 0x1424191de: mov r15, r14
    r15 = v7026;

    // 0x1424191e1: or eax, r15d
    rax = t253;

    // 0x1424191e4: lea r10d, [r14 + rdx]
    r10 = t254;

    // 0x1424191e8: mov esi, r10d
    rsi = t254;

    // 0x1424191ee: mov rax, qword ptr [rbp - 0x88]
    rax = v3798;

    // 0x1424191f5: sub rax, r8
    rax = t255;

    // 0x1424191ff: imul r12, rax
    r12 = t256;

    // 0x142419208: mov ebx, edx
    rbx = t257;

    // 0x14241920a: and ebx, ecx
    rbx = t258;

    // 0x14241920c: and esi, ecx
    rsi = t259;

    // 0x142419211: shr rdx, 0x1a
    rdx = t260;

    // 0x142419215: mov r11d, edx
    r11 = t261;

    // 0x142419218: and r11d, ecx
    r11 = t262;

    // 0x14241921b: mov rdi, r14
    rdi = v7026;

    // 0x142419222: lea r8d, [rdi + rdx]
    r8 = t263;

    // 0x142419226: or edx, edi
    rdx = t264;

    // 0x142419236: seta bl
    rbx = t265;

    // 0x142419243: mov rax, qword ptr [rbp - 0xf0]
    rax = v4935;

    // 0x14241924a: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5105;

    // 0x142419255: add r8d, r9d
    r8 = t263;

    // 0x142419258: mov esi, r8d
    rsi = t263;

    // 0x14241925b: and esi, ecx
    rsi = t266;

    // 0x142419260: sub r8d, ebx
    r8 = t267;

    // 0x142419263: and ecx, r8d
    rcx = t268;

    // 0x142419266: shl r8, 0x1a
    r8 = t269;

    // 0x14241926a: or r10, r8
    r10 = v7710;

    // 0x14241926d: mov rax, qword ptr [rbp - 0x50]
    rax = v3854;

    // 0x142419271: shr rax, 0x34
    rax = t270;

    // 0x142419275: mov r8, r15
    r8 = v7503;

    // 0x14241927f: or r14d, eax
    r14 = t271;

    // 0x142419282: mov r15, rax
    r15 = v7726;

    // 0x1424192a7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x1424192ae: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6288;

    // 0x1424192b5: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6625;

    // 0x1424192bd: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6850;

    // 0x1424192c5: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3729;

    // 0x1424192d0: seta al
    rax = t272;

    // 0x1424192da: mov r13, rcx
    r13 = v7824;

    // 0x1424192dd: add edx, ebx
    rdx = t273;

    // 0x1424192df: neg edx
    rdx = t274;

    // 0x1424192e9: sete cl
    rcx = t275;

    // 0x1424192ec: and ecx, ebx
    rcx = t276;

    // 0x1424192ee: or ecx, eax
    rcx = t277;

    // 0x1424192f0: add ecx, r14d
    rcx = t278;

    // 0x1424192f3: add r8d, r15d
    r8 = t279;

    // 0x1424192f6: add r8d, r11d
    r8 = t279;

    // 0x1424192f9: sub r8d, ecx
    r8 = t280;

    // 0x142419306: and rax, r10
    rax = t281;

    // 0x142419309: shl r8, 0x34
    r8 = t282;

    // 0x14241930d: or rax, r8
    rax = t283;

    // 0x142419310: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7415;

    // 0x142419314: sub rax, rcx
    rax = t284;

    // 0x142419317: add rcx, r12
    rcx = t285;

    // 0x14241931a: sub rax, r12
    rax = t286;

    // 0x14241931d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7527;

    // 0x142419324: sub rdx, r12
    rdx = t287;

    // 0x142419327: mov r14, qword ptr [rbp - 0x90]
    r14 = v3684;

    // 0x14241932e: imul rax, r14
    rax = v8019;

    // 0x142419332: add rcx, rax
    rcx = t288;

    // 0x142419335: sub rdx, rax
    rdx = t289;

    // 0x142419338: mov r12, qword ptr [rbp - 0x80]
    r12 = v3657;

    // 0x14241933c: imul rdx, r12
    rdx = t290;

    // 0x142419340: add rdx, rcx
    rdx = t291;

    // 0x142419354: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2805;

    // 0x14241935f: mov r9, qword ptr [rbp - 0x138]
    r9 = v4230;

    // 0x142419366: sub rdx, r9
    rdx = v8088;

    // 0x142419369: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5496;

    // 0x142419371: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6389;

    // 0x142419375: mov r11, qword ptr [rbp - 0x98]
    r11 = v3826;

    // 0x14241937c: imul rsi, r11
    rsi = t292;

    // 0x14241938a: mov rax, rsi
    rax = v8112;

    // 0x14241938d: imul rax, rcx
    rax = t293;

    // 0x142419391: mov rdi, r11
    rdi = v8110;

    // 0x142419394: imul rdi, rcx
    rdi = t294;

    // 0x14241939b: imul rcx, r11
    rcx = t295;

    // 0x14241939f: add rcx, r8
    rcx = v8137;

    // 0x1424193a2: sub r8, r9
    r8 = v8086;

    // 0x1424193a5: add r9, rdx
    r9 = v8104;

    // 0x1424193a8: sub r8, rdx
    r8 = v8149;

    // 0x1424193ab: mov r10, qword ptr [rbp - 0x30]
    r10 = v6921;

    // 0x1424193af: or r10, r14
    r10 = v8173;

    // 0x1424193b2: or r10, r12
    r10 = t296;

    // 0x1424193b5: or r10, qword ptr [rbp - 0x48]
    r10 = t297;

    // 0x1424193bd: add r8, r9
    r8 = v8157;

    // 0x1424193c7: mov r8, qword ptr [rbp - 0x148]
    r8 = v3811;

    // 0x1424193ce: mov r9, qword ptr [rbp - 0x70]
    r9 = v4479;

    // 0x1424193d2: sub r8, r9
    r8 = v8219;

    // 0x1424193d5: mov rdx, r10
    rdx = v8189;

    // 0x1424193d8: mov r15, r10
    r15 = v8189;

    // 0x1424193db: or rdx, rbx
    rdx = v8231;

    // 0x1424193de: imul rdx, r8
    rdx = t298;

    // 0x1424193e2: add rdx, r9
    rdx = v8242;

    // 0x1424193fa: imul r8, r11
    r8 = t299;

    // 0x1424193fe: add rax, r8
    rax = t300;

    // 0x14241940b: imul r8, r11
    r8 = t301;

    // 0x14241940f: imul rsi, rdx
    rsi = t302;

    // 0x14241941d: add rdx, r8
    rdx = t303;

    // 0x142419420: add rdx, rsi
    rdx = t304;

    // 0x142419423: mov r10, qword ptr [rbp - 0x10]
    r10 = v6071;

    // 0x142419427: imul rdx, r10
    rdx = v8301;

    // 0x14241942b: add rax, rdx
    rax = t305;

    // 0x14241942e: sub rsi, rdx
    rsi = t306;

    // 0x142419431: add rdi, rsi
    rdi = t307;

    // 0x142419434: add rcx, rsi
    rcx = t308;

    // 0x142419437: mov rdx, rdi
    rdx = v8331;

    // 0x14241943a: mov r9, qword ptr [rbp - 0x78]
    r9 = v3589;

    // 0x142419442: add rax, rdx
    rax = v8315;

    // 0x142419445: sub rcx, rdx
    rcx = v8339;

    // 0x142419448: sub rdi, rdx
    rdi = v8331;

    // 0x14241944b: imul rcx, r14
    rcx = v8363;

    // 0x14241944f: add rax, rcx
    rax = t309;

    // 0x142419452: sub rdi, rcx
    rdi = t310;

    // 0x142419455: imul rdi, r12
    rdi = t311;

    // 0x142419459: add rdi, rax
    rdi = t312;

    // 0x142419463: mov rax, qword ptr [rbp - 0x108]
    rax = v5479;

    // 0x142419471: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5290;

    // 0x142419478: or r15, rdx
    r15 = t313;

    // 0x14241947b: or r15, rax
    r15 = t314;

    // 0x14241947e: mov rsi, rax
    rsi = v8424;

    // 0x14241948b: imul rax, r15
    rax = t315;

    // 0x142419499: add rcx, rax
    rcx = t316;

    // 0x1424194ab: mov rax, qword ptr [rbp - 0x20]
    rax = v6389;

    // 0x1424194af: or rax, rdx
    rax = t317;

    // 0x1424194b2: or rax, rsi
    rax = t318;

    // 0x1424194b5: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4800;

    // 0x1424194bc: imul rax, rsi
    rax = t319;

    // 0x1424194ca: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3867;

    // 0x1424194d1: imul rcx, rdx
    rcx = t320;

    // 0x1424194d5: sub rcx, rax
    rcx = t321;

    // 0x1424194d8: imul rcx, r10
    rcx = v8510;

    // 0x1424194dc: add rcx, rax
    rcx = t322;

    // 0x1424194e9: imul rax, rdx
    rax = t323;

    // 0x1424194fa: imul rdi, rdx
    rdi = t324;

    // 0x1424194fe: add rax, rcx
    rax = t325;

    // 0x142419501: sub rdi, rcx
    rdi = t326;

    // 0x142419504: mov rdx, rsi
    rdx = v8496;

    // 0x142419507: sub rdx, rcx
    rdx = t327;

    // 0x14241950a: mov rcx, rdi
    rcx = v8557;

    // 0x142419511: add rax, rcx
    rax = v8549;

    // 0x142419514: sub rdx, rcx
    rdx = v8567;

    // 0x142419517: sub rdi, rcx
    rdi = v8557;

    // 0x14241951a: imul rdx, r14
    rdx = v8589;

    // 0x14241951e: add rax, rdx
    rax = t328;

    // 0x142419521: sub rdi, rdx
    rdi = t329;

    // 0x142419524: imul rdi, r12
    rdi = t330;

    // 0x142419528: mov r11, r12
    r11 = v8059;

    // 0x14241952b: add rdi, rax
    rdi = t331;

    // 0x142419535: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5239;

    // 0x14241953c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5933;

    // 0x142419543: sub rdx, rcx
    rdx = t332;

    // 0x142419550: add rax, rdx
    rax = t333;

    // 0x142419553: mov r8, qword ptr [rbp - 0x28]
    r8 = v5983;

    // 0x142419557: imul rax, r8
    rax = t334;

    // 0x14241955b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3744;

    // 0x142419565: add rcx, rax
    rcx = t335;

    // 0x142419572: sub rax, rcx
    rax = t336;

    // 0x142419575: imul rax, r10
    rax = v8698;

    // 0x142419579: add rax, rcx
    rax = t337;

    // 0x142419586: sub rcx, rax
    rcx = t338;

    // 0x142419593: add rdx, rax
    rdx = t339;

    // 0x14241959a: add rdx, rcx
    rdx = v8730;

    // 0x1424195c6: add rcx, rax
    rcx = v8783;

    // 0x14241961b: add rcx, rdx
    rcx = v8850;

    // 0x14241961e: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8852;

    // 0x142419633: imul rsi, r8
    rsi = t340;

    // 0x142419637: sub rdx, rsi
    rdx = t341;

    // 0x142419644: add rdi, rdx
    rdi = t342;

    // 0x142419647: imul rdi, r10
    rdi = v8896;

    // 0x14241964b: sub rdx, rdi
    rdx = t343;

    // 0x142419658: add r8, rdx
    r8 = t344;

    // 0x14241965f: or r11, r14
    r11 = t345;

    // 0x142419662: sub rdx, r8
    rdx = v8908;

    // 0x14241966f: add r9, rdx
    r9 = t346;

    // 0x142419672: imul r9, r11
    r9 = t347;

    // 0x142419676: add rax, qword ptr [rbp - 0xa0]
    rax = v3796;

    // 0x142419680: add rax, rsi
    rax = t348;

    // 0x142419683: add rax, rdi
    rax = t349;

    // 0x142419686: add rax, r8
    rax = v8983;

    // 0x142419689: add rax, r9
    rax = t350;

    // 0x142419696: add rcx, rax
    rcx = t351;

    // 0x142419699: add rcx, qword ptr [rbp - 0x40]
    rcx = t352;

    // 0x14241969d: mov r12, r13
    r12 = v7891;

    // 0x1424196a7: pop rbp
    rbp = v2057;

    // 0x140403a64: mov rsp, r12
    rsp = v9025;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7839;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7852;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7865;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7018;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8065;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8200;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8246;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8403;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8465;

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
    rdx = v8631;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9059;

    // 0x14014ff7b: mov rax, rcx
    rax = v9053;

    // 0x14014ff88: mov r10, rsi
    r10 = v9187;

    // 0x14014ff8b: imul r10, r8
    r10 = t353;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9195;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t354;

    // 0x14014ff96: mov rcx, r10
    rcx = v9195;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t355;

    // 0x14014ff9d: shr rbx, cl
    rbx = t356;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9109;

    // 0x14014ffa3: xor rbx, r10
    rbx = t357;

    // 0x14014ffa6: imul rbx, r8
    rbx = t358;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t359;

    // 0x14014ffad: shl rax, 0x30
    rax = t360;

    // 0x14014ffb1: or rax, r9
    rax = t361;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t362;

    // 0x14014ffc9: neg rcx
    rcx = t363;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t364;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t365;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t366;

    // 0x14014fff8: imul rdx, rbx
    rdx = t367;

    // 0x140150003: sub r9, rdx
    r9 = t368;

    // 0x140150006: mov rdx, rax
    rdx = v9251;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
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
    *(uint8_t*)0x7fff001fee77 = t376;
    *(uint8_t*)0x7fff001fee76 = t377;
    *(uint8_t*)0x7fff001fee75 = t378;
    *(uint8_t*)0x7fff001fee74 = t379;
    *(uint8_t*)0x7fff001fee73 = t380;
    *(uint8_t*)0x7fff001fee72 = t381;
    *(uint8_t*)0x7fff001fee71 = t382;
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
    *(uint8_t*)0x7fff001fee97 = t383;
    *(uint8_t*)0x7fff001fee96 = t384;
    *(uint8_t*)0x7fff001fee95 = t385;
    *(uint8_t*)0x7fff001fee94 = t386;
    *(uint8_t*)0x7fff001fee93 = t387;
    *(uint8_t*)0x7fff001fee92 = t388;
    *(uint8_t*)0x7fff001fee91 = t389;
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
    *(uint8_t*)0x7fff001feecf = t390;
    *(uint8_t*)0x7fff001feece = t391;
    *(uint8_t*)0x7fff001feecd = t392;
    *(uint8_t*)0x7fff001feecc = t393;
    *(uint8_t*)0x7fff001feecb = t394;
    *(uint8_t*)0x7fff001feeca = t395;
    *(uint8_t*)0x7fff001feec9 = t396;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t397;
    *(uint8_t*)0x7fff001fee26 = t398;
    *(uint8_t*)0x7fff001fee25 = t399;
    *(uint8_t*)0x7fff001fee24 = t400;
    *(uint8_t*)0x7fff001fee23 = t401;
    *(uint8_t*)0x7fff001fee22 = t402;
    *(uint8_t*)0x7fff001fee21 = t403;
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
    *(uint8_t*)0x7fff001fef2f = t404;
    *(uint8_t*)0x7fff001fef2e = t405;
    *(uint8_t*)0x7fff001fef2d = t406;
    *(uint8_t*)0x7fff001fef2c = t407;
    *(uint8_t*)0x7fff001fef2b = t408;
    *(uint8_t*)0x7fff001fef2a = t409;
    *(uint8_t*)0x7fff001fef29 = t410;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t411;
    *(uint8_t*)0x7fff001fef3e = t412;
    *(uint8_t*)0x7fff001fef3d = t413;
    *(uint8_t*)0x7fff001fef3c = t414;
    *(uint8_t*)0x7fff001fef3b = t415;
    *(uint8_t*)0x7fff001fef3a = t416;
    *(uint8_t*)0x7fff001fef39 = t417;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t418;
    *(uint8_t*)0x7fff001fef46 = t419;
    *(uint8_t*)0x7fff001fef45 = t420;
    *(uint8_t*)0x7fff001fef44 = t421;
    *(uint8_t*)0x7fff001fef43 = t422;
    *(uint8_t*)0x7fff001fef42 = t423;
    *(uint8_t*)0x7fff001fef41 = t424;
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
    *(uint8_t*)0x7fff001fef67 = t425;
    *(uint8_t*)0x7fff001fef66 = t426;
    *(uint8_t*)0x7fff001fef65 = t427;
    *(uint8_t*)0x7fff001fef64 = t428;
    *(uint8_t*)0x7fff001fef63 = t429;
    *(uint8_t*)0x7fff001fef62 = t430;
    *(uint8_t*)0x7fff001fef61 = t431;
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
    *(uint8_t*)0x7fff001fef97 = t432;
    *(uint8_t*)0x7fff001fef96 = t433;
    *(uint8_t*)0x7fff001fef95 = t434;
    *(uint8_t*)0x7fff001fef94 = t435;
    *(uint8_t*)0x7fff001fef93 = t436;
    *(uint8_t*)0x7fff001fef92 = t437;
    *(uint8_t*)0x7fff001fef91 = t438;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t439;
    *(uint8_t*)0x7fff001fef9e = t440;
    *(uint8_t*)0x7fff001fef9d = t441;
    *(uint8_t*)0x7fff001fef9c = t442;
    *(uint8_t*)0x7fff001fef9b = t443;
    *(uint8_t*)0x7fff001fef9a = t444;
    *(uint8_t*)0x7fff001fef99 = t445;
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
    *(uint8_t*)0x7fff001fefb7 = t446;
    *(uint8_t*)0x7fff001fefb6 = t447;
    *(uint8_t*)0x7fff001fefb5 = t448;
    *(uint8_t*)0x7fff001fefb4 = t449;
    *(uint8_t*)0x7fff001fefb3 = t450;
    *(uint8_t*)0x7fff001fefb2 = t451;
    *(uint8_t*)0x7fff001fefb1 = t452;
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

    // 0x1403ca831: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142866e17: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142866e28: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142418319: push rbp
    *(uint8_t*)0x7fff001fee37 = t425;
    *(uint8_t*)0x7fff001fee36 = t426;
    *(uint8_t*)0x7fff001fee35 = t427;
    *(uint8_t*)0x7fff001fee34 = t428;
    *(uint8_t*)0x7fff001fee33 = t429;
    *(uint8_t*)0x7fff001fee32 = t430;
    *(uint8_t*)0x7fff001fee31 = t431;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14241832c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x142418357: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6df7c28ce76dda47;

    // 0x14241835a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14241836b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6df7c28ce76dda48;

    // 0x14241837c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2853;

    // 0x1424183a6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcbacdf9de9dbf8e;

    // 0x1424183ac: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2927;

    // 0x1424183bd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x303a9395c988d461;

    // 0x1424183d0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x303a9395c988d462;

    // 0x1424183d6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2976;

    // 0x14241844c: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x142418478: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3076;

    // 0x1424184e6: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x142418558: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t453;
    *(uint8_t*)0x7fff001fedee = t454;
    *(uint8_t*)0x7fff001feded = t455;
    *(uint8_t*)0x7fff001fedec = t456;
    *(uint8_t*)0x7fff001fedeb = t457;
    *(uint8_t*)0x7fff001fedea = t458;
    *(uint8_t*)0x7fff001fede9 = t459;
    *(uint64_t*)0x7fff001fede8 = v3295;

    // 0x142418581: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t460;
    *(uint8_t*)0x7fff001fedde = t461;
    *(uint8_t*)0x7fff001feddd = t462;
    *(uint8_t*)0x7fff001feddc = t463;
    *(uint8_t*)0x7fff001feddb = t464;
    *(uint8_t*)0x7fff001fedda = t465;
    *(uint8_t*)0x7fff001fedd9 = t466;
    *(uint64_t*)0x7fff001fedd8 = v3417;

    // 0x1424185d2: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3589;

    // 0x1424185ed: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3629;

    // 0x1424185fa: and edx, esi
    *(bytes<0>*)<sym> = t467;

    // 0x1424185ff: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t468;
    *(uint8_t*)0x7fff001fedb6 = t469;
    *(uint8_t*)0x7fff001fedb5 = t470;
    *(uint8_t*)0x7fff001fedb4 = t471;
    *(uint8_t*)0x7fff001fedb3 = t472;
    *(uint8_t*)0x7fff001fedb2 = t473;
    *(uint8_t*)0x7fff001fedb1 = t474;
    *(uint64_t*)0x7fff001fedb0 = v3657;

    // 0x142418609: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3684;

    // 0x14241863d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t475;
    *(uint8_t*)0x7fff001fecf6 = t476;
    *(uint8_t*)0x7fff001fecf5 = t477;
    *(uint8_t*)0x7fff001fecf4 = t478;
    *(uint8_t*)0x7fff001fecf3 = t479;
    *(uint8_t*)0x7fff001fecf2 = t480;
    *(uint8_t*)0x7fff001fecf1 = t481;
    *(uint64_t*)0x7fff001fecf0 = v3729;

    // 0x142418647: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x29;
    *(uint8_t*)0x7fff001fed76 = 0xea;
    *(uint8_t*)0x7fff001fed75 = 0x8d;
    *(uint8_t*)0x7fff001fed74 = 0xac;
    *(uint8_t*)0x7fff001fed73 = 0x17;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0x1a;
    *(uint64_t*)0x7fff001fed70 = v3744;

    // 0x142418652: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t482;
    *(uint8_t*)0x7fff001fee16 = t483;
    *(uint8_t*)0x7fff001fee15 = t484;
    *(uint8_t*)0x7fff001fee14 = t485;
    *(uint8_t*)0x7fff001fee13 = t486;
    *(uint8_t*)0x7fff001fee12 = t487;
    *(uint8_t*)0x7fff001fee11 = t488;
    *(uint64_t*)0x7fff001fee10 = v3757;

    // 0x14241865a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t489;
    *(uint8_t*)0x7fff001fedce = t490;
    *(uint8_t*)0x7fff001fedcd = t491;
    *(uint8_t*)0x7fff001fedcc = t492;
    *(uint8_t*)0x7fff001fedcb = t493;
    *(uint8_t*)0x7fff001fedca = t494;
    *(uint8_t*)0x7fff001fedc9 = t495;
    *(uint64_t*)0x7fff001fedc8 = v3770;

    // 0x142418665: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t496;
    *(uint8_t*)0x7fff001fee06 = t497;
    *(uint8_t*)0x7fff001fee05 = t498;
    *(uint8_t*)0x7fff001fee04 = t499;
    *(uint8_t*)0x7fff001fee03 = t500;
    *(uint8_t*)0x7fff001fee02 = t501;
    *(uint8_t*)0x7fff001fee01 = t502;
    *(uint64_t*)0x7fff001fee00 = v3783;

    // 0x142418677: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t503;
    *(uint8_t*)0x7fff001fedae = t504;
    *(uint8_t*)0x7fff001fedad = t505;
    *(uint8_t*)0x7fff001fedac = t506;
    *(uint8_t*)0x7fff001fedab = t507;
    *(uint8_t*)0x7fff001fedaa = t508;
    *(uint8_t*)0x7fff001feda9 = t509;
    *(uint64_t*)0x7fff001feda8 = v3798;

    // 0x142418685: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t510;
    *(uint8_t*)0x7fff001fecee = t511;
    *(uint8_t*)0x7fff001feced = t512;
    *(uint8_t*)0x7fff001fecec = t513;
    *(uint8_t*)0x7fff001feceb = t514;
    *(uint8_t*)0x7fff001fecea = t515;
    *(uint8_t*)0x7fff001fece9 = t516;
    *(uint64_t*)0x7fff001fece8 = v3811;

    // 0x14241869a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t517;
    *(uint8_t*)0x7fff001fed9e = t518;
    *(uint8_t*)0x7fff001fed9d = t519;
    *(uint8_t*)0x7fff001fed9c = t520;
    *(uint8_t*)0x7fff001fed9b = t521;
    *(uint8_t*)0x7fff001fed9a = t522;
    *(uint8_t*)0x7fff001fed99 = t523;
    *(uint64_t*)0x7fff001fed98 = v3826;

    // 0x1424186a8: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3839;

    // 0x1424186bd: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t524;
    *(uint8_t*)0x7fff001fede6 = t525;
    *(uint8_t*)0x7fff001fede5 = t526;
    *(uint8_t*)0x7fff001fede4 = t527;
    *(uint8_t*)0x7fff001fede3 = t528;
    *(uint8_t*)0x7fff001fede2 = t529;
    *(uint8_t*)0x7fff001fede1 = t530;
    *(uint64_t*)0x7fff001fede0 = v3854;

    // 0x1424186c8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t531;
    *(uint8_t*)0x7fff001fed86 = t532;
    *(uint8_t*)0x7fff001fed85 = t533;
    *(uint8_t*)0x7fff001fed84 = t534;
    *(uint8_t*)0x7fff001fed83 = t535;
    *(uint8_t*)0x7fff001fed82 = t536;
    *(uint8_t*)0x7fff001fed81 = t537;
    *(uint64_t*)0x7fff001fed80 = v3867;

    // 0x14241872c: mov qword ptr [rbx + rcx], r8
    *(uint64_t*)0x7fff001fecd8 = v3959;

    // 0x14241874e: cmp rbx, r8
    *(bytes<0>*)<sym> = v3987;

    // 0x142418795: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4096;

    // 0x1424187cd: mov qword ptr [rbx + r8], r9
    *(uint64_t*)0x7fff001fecd8 = v4096;

    // 0x14241880c: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4230;

    // 0x142418847: mov dword ptr [rbx + r8], r10d
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x142418875: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3796;

    // 0x1424188e9: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4479;

    // 0x142418911: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t538;
    *(uint8_t*)0x7fff001fed56 = t539;
    *(uint8_t*)0x7fff001fed55 = t540;
    *(uint8_t*)0x7fff001fed54 = t541;
    *(uint8_t*)0x7fff001fed53 = t542;
    *(uint8_t*)0x7fff001fed52 = t543;
    *(uint8_t*)0x7fff001fed51 = t544;
    *(uint64_t*)0x7fff001fed50 = v3824;

    // 0x142418928: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4479;

    // 0x142418961: mov word ptr [rsi + rax], dx
    *(uint8_t*)0x7fff001fecd9 = t545;
    *(uint16_t*)0x7fff001fecd8 = t546;

    // 0x142418a18: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t547;
    *(uint8_t*)0x7fff001fed0e = t548;
    *(uint8_t*)0x7fff001fed0d = t549;
    *(uint8_t*)0x7fff001fed0c = t550;
    *(uint8_t*)0x7fff001fed0b = t551;
    *(uint8_t*)0x7fff001fed0a = t552;
    *(uint8_t*)0x7fff001fed09 = t553;
    *(uint64_t*)0x7fff001fed08 = v4800;

    // 0x142418a84: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xaa;
    *(uint8_t*)0x7fff001fed46 = 0xdd;
    *(uint8_t*)0x7fff001fed45 = 0xa2;
    *(uint8_t*)0x7fff001fed44 = 0x6f;
    *(uint8_t*)0x7fff001fed43 = 0xe9;
    *(uint8_t*)0x7fff001fed42 = 0xd7;
    *(uint8_t*)0x7fff001fed41 = 0x8;
    *(uint64_t*)0x7fff001fed40 = v4935;

    // 0x142418b25: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v5105;

    // 0x142418b91: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x72;
    *(uint8_t*)0x7fff001fed16 = 0x9e;
    *(uint8_t*)0x7fff001fed15 = 0xd0;
    *(uint8_t*)0x7fff001fed14 = 0x83;
    *(uint8_t*)0x7fff001fed13 = 0x22;
    *(uint8_t*)0x7fff001fed12 = 0x46;
    *(uint8_t*)0x7fff001fed11 = 0x47;
    *(uint64_t*)0x7fff001fed10 = v5239;

    // 0x142418bba: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5290;

    // 0x142418c03: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5377;

    // 0x142418c4b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4ec6c1680bbd2df5;

    // 0x142418c51: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5479;

    // 0x142418c65: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5496;

    // 0x142418cd8: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t554;
    *(uint8_t*)0x7fff001fed5e = t555;
    *(uint8_t*)0x7fff001fed5d = t556;
    *(uint8_t*)0x7fff001fed5c = t557;
    *(uint8_t*)0x7fff001fed5b = t558;
    *(uint8_t*)0x7fff001fed5a = t559;
    *(uint8_t*)0x7fff001fed59 = t560;
    *(uint64_t*)0x7fff001fed58 = v5629;

    // 0x142418d1e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t561;
    *(uint8_t*)0x7fff001fed66 = t562;
    *(uint8_t*)0x7fff001fed65 = t563;
    *(uint8_t*)0x7fff001fed64 = t564;
    *(uint8_t*)0x7fff001fed63 = t565;
    *(uint8_t*)0x7fff001fed62 = t566;
    *(uint8_t*)0x7fff001fed61 = t567;
    *(uint64_t*)0x7fff001fed60 = v5709;

    // 0x142418d64: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t568;
    *(uint8_t*)0x7fff001fed6e = t569;
    *(uint8_t*)0x7fff001fed6d = t570;
    *(uint8_t*)0x7fff001fed6c = t571;
    *(uint8_t*)0x7fff001fed6b = t572;
    *(uint8_t*)0x7fff001fed6a = t573;
    *(uint8_t*)0x7fff001fed69 = t574;
    *(uint64_t*)0x7fff001fed68 = v5789;

    // 0x142418d89: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5815;

    // 0x142418dc0: and edx, r15d
    *(bytes<0>*)<sym> = t575;

    // 0x142418dcd: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t576;
    *(uint8_t*)0x7fff001fed36 = t577;
    *(uint8_t*)0x7fff001fed35 = t578;
    *(uint8_t*)0x7fff001fed34 = t579;
    *(uint8_t*)0x7fff001fed33 = t580;
    *(uint8_t*)0x7fff001fed32 = t581;
    *(uint8_t*)0x7fff001fed31 = t582;
    *(uint64_t*)0x7fff001fed30 = v5933;

    // 0x142418e28: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x41;
    *(uint8_t*)0x7fff001fed3e = 0xb3;
    *(uint8_t*)0x7fff001fed3d = 0x76;
    *(uint8_t*)0x7fff001fed3c = 0x6d;
    *(uint8_t*)0x7fff001fed3b = 0x8;
    *(uint8_t*)0x7fff001fed3a = 0xa8;
    *(uint8_t*)0x7fff001fed39 = 0x8b;
    *(uint64_t*)0x7fff001fed38 = v6044;

    // 0x142418e39: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6071;

    // 0x142418ef4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t583;
    *(uint8_t*)0x7fff001fedf6 = t584;
    *(uint8_t*)0x7fff001fedf5 = t585;
    *(uint8_t*)0x7fff001fedf4 = t586;
    *(uint8_t*)0x7fff001fedf3 = t587;
    *(uint8_t*)0x7fff001fedf2 = t588;
    *(uint8_t*)0x7fff001fedf1 = t589;
    *(uint64_t*)0x7fff001fedf0 = v6288;

    // 0x142418f4a: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t590;
    *(uint8_t*)0x7fff001fee0e = t591;
    *(uint8_t*)0x7fff001fee0d = t592;
    *(uint8_t*)0x7fff001fee0c = t593;
    *(uint8_t*)0x7fff001fee0b = t594;
    *(uint8_t*)0x7fff001fee0a = t595;
    *(uint8_t*)0x7fff001fee09 = t596;
    *(uint64_t*)0x7fff001fee08 = v5983;

    // 0x142418f6a: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t597;
    *(uint8_t*)0x7fff001fee16 = t598;
    *(uint8_t*)0x7fff001fee15 = t599;
    *(uint8_t*)0x7fff001fee14 = t600;
    *(uint8_t*)0x7fff001fee13 = t601;
    *(uint8_t*)0x7fff001fee12 = t602;
    *(uint8_t*)0x7fff001fee11 = t603;
    *(uint64_t*)0x7fff001fee10 = v6389;

    // 0x142418fd3: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t604;
    *(uint8_t*)0x7fff001fedde = t605;
    *(uint8_t*)0x7fff001feddd = t606;
    *(uint8_t*)0x7fff001feddc = t607;
    *(uint8_t*)0x7fff001feddb = t608;
    *(uint8_t*)0x7fff001fedda = t609;
    *(uint8_t*)0x7fff001fedd9 = t610;
    *(uint64_t*)0x7fff001fedd8 = v6625;

    // 0x142418fd7: movzx edx, word ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t611;
    *(bytes<0>*)<sym> = t612;

    // 0x14241905f: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t613;
    *(uint8_t*)0x7fff001fedce = t614;
    *(uint8_t*)0x7fff001fedcd = t615;
    *(uint8_t*)0x7fff001fedcc = t616;
    *(uint8_t*)0x7fff001fedcb = t617;
    *(uint8_t*)0x7fff001fedca = t618;
    *(uint8_t*)0x7fff001fedc9 = t619;
    *(uint64_t*)0x7fff001fedc8 = v6850;

    // 0x14241908d: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6921;

    // 0x142419095: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t620;
    *(uint8_t*)0x7fff001fedee = t621;
    *(uint8_t*)0x7fff001feded = t622;
    *(uint8_t*)0x7fff001fedec = t623;
    *(uint8_t*)0x7fff001fedeb = t594;
    *(uint8_t*)0x7fff001fedea = t595;
    *(uint8_t*)0x7fff001fede9 = t596;
    *(uint64_t*)0x7fff001fede8 = v6939;

    // 0x1424190cb: or eax, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x1424190cd: lea r10d, [r14 + rcx]
    *(bytes<0>*)<sym> = t624;

    // 0x1424190e2: and esi, edi
    *(bytes<0>*)<sym> = t625;

    // 0x1424190fb: lea r11d, [rdx + rax]
    *(bytes<0>*)<sym> = t626;

    // 0x1424190ff: or edx, eax
    *(bytes<0>*)<sym> = t626;

    // 0x142419103: cmp r9d, esi
    *(bytes<0>*)<sym> = t627;

    // 0x14241910c: cmp r10d, esi
    *(bytes<0>*)<sym> = t627;

    // 0x142419113: add r11d, ebx
    *(bytes<0>*)<sym> = t628;

    // 0x142419119: and r15d, edi
    *(bytes<0>*)<sym> = t629;

    // 0x14241911c: sub r11d, edx
    *(bytes<0>*)<sym> = t630;

    // 0x14241911f: sub r11d, r9d
    *(bytes<0>*)<sym> = t631;

    // 0x142419122: and edi, r11d
    *(bytes<0>*)<sym> = t632;

    // 0x14241913d: or r12d, r11d
    *(bytes<0>*)<sym> = t633;

    // 0x142419142: cmp r8d, r15d
    *(bytes<0>*)<sym> = t634;

    // 0x142419148: add eax, ebx
    *(bytes<0>*)<sym> = t635;

    // 0x14241914d: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t636;

    // 0x142419156: and r8d, ebx
    *(bytes<0>*)<sym> = t637;

    // 0x142419159: or r8d, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x14241915e: cmp edi, r15d
    *(bytes<0>*)<sym> = t639;

    // 0x142419164: add edx, r9d
    *(bytes<0>*)<sym> = t640;

    // 0x142419167: neg edx
    *(bytes<0>*)<sym> = t641;

    // 0x14241916b: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t642;

    // 0x142419174: and ecx, r9d
    *(bytes<0>*)<sym> = t643;

    // 0x142419177: or ecx, eax
    *(bytes<0>*)<sym> = t644;

    // 0x142419179: add ecx, r12d
    *(bytes<0>*)<sym> = t645;

    // 0x14241917c: add esi, r11d
    *(bytes<0>*)<sym> = t633;

    // 0x14241917f: add esi, r8d
    *(bytes<0>*)<sym> = t646;

    // 0x142419182: sub esi, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x14241919b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t648;
    *(uint8_t*)0x7fff001fedd6 = t649;
    *(uint8_t*)0x7fff001fedd5 = t650;
    *(uint8_t*)0x7fff001fedd4 = t651;
    *(uint8_t*)0x7fff001fedd3 = t652;
    *(uint8_t*)0x7fff001fedd2 = t653;
    *(uint8_t*)0x7fff001fedd1 = t654;
    *(uint64_t*)0x7fff001fedd0 = v7415;

    // 0x1424191d1: movzx r12d, cl
    *(bytes<0>*)<sym> = t655;
    *(bytes<0>*)<sym> = t656;

    // 0x1424191dc: mov eax, edx
    *(bytes<0>*)<sym> = t657;

    // 0x1424191e4: lea r10d, [r14 + rdx]
    *(bytes<0>*)<sym> = t657;

    // 0x1424191f8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t658;
    *(uint8_t*)0x7fff001fedae = t659;
    *(uint8_t*)0x7fff001fedad = t660;
    *(uint8_t*)0x7fff001fedac = t661;
    *(uint8_t*)0x7fff001fedab = t662;
    *(uint8_t*)0x7fff001fedaa = t663;
    *(uint8_t*)0x7fff001feda9 = t664;
    *(uint64_t*)0x7fff001feda8 = v7527;

    // 0x142419208: mov ebx, edx
    *(bytes<0>*)<sym> = t657;

    // 0x14241920a: and ebx, ecx
    *(bytes<0>*)<sym> = t665;

    // 0x14241920c: and esi, ecx
    *(bytes<0>*)<sym> = t666;

    // 0x142419215: mov r11d, edx
    *(bytes<0>*)<sym> = t667;

    // 0x142419218: and r11d, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x142419222: lea r8d, [rdi + rdx]
    *(bytes<0>*)<sym> = t667;

    // 0x142419226: or edx, edi
    *(bytes<0>*)<sym> = t667;

    // 0x14241922b: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142419233: cmp r10d, esi
    *(bytes<0>*)<sym> = t669;

    // 0x142419251: mov qword ptr [rsi + rax], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7654;

    // 0x14241925b: and esi, ecx
    *(bytes<0>*)<sym> = t670;

    // 0x142419260: sub r8d, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x142419263: and ecx, r8d
    *(bytes<0>*)<sym> = t672;

    // 0x14241927f: or r14d, eax
    *(bytes<0>*)<sym> = t673;

    // 0x142419287: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142419293: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424192a5: cmp ecx, esi
    *(bytes<0>*)<sym> = t674;

    // 0x1424192b2: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t675;
    *(uint8_t*)0x7fff001fee46 = t676;
    *(uint8_t*)0x7fff001fee45 = t677;
    *(uint8_t*)0x7fff001fee44 = t678;
    *(uint8_t*)0x7fff001fee43 = t679;
    *(uint8_t*)0x7fff001fee42 = t680;
    *(uint8_t*)0x7fff001fee41 = t681;
    *(uint64_t*)0x7fff001fee40 = v7826;

    // 0x1424192b9: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t682;
    *(uint8_t*)0x7fff001fee4e = t683;
    *(uint8_t*)0x7fff001fee4d = t684;
    *(uint8_t*)0x7fff001fee4c = t685;
    *(uint8_t*)0x7fff001fee4b = t686;
    *(uint8_t*)0x7fff001fee4a = t687;
    *(uint8_t*)0x7fff001fee49 = t688;
    *(uint64_t*)0x7fff001fee48 = v7839;

    // 0x1424192c1: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t689;
    *(uint8_t*)0x7fff001fee76 = t690;
    *(uint8_t*)0x7fff001fee75 = t691;
    *(uint8_t*)0x7fff001fee74 = t692;
    *(uint8_t*)0x7fff001fee73 = t693;
    *(uint8_t*)0x7fff001fee72 = t694;
    *(uint8_t*)0x7fff001fee71 = t695;
    *(uint64_t*)0x7fff001fee70 = v7852;

    // 0x1424192cc: mov qword ptr [rcx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t696;
    *(uint8_t*)0x7fff001fee8e = t697;
    *(uint8_t*)0x7fff001fee8d = t698;
    *(uint8_t*)0x7fff001fee8c = t699;
    *(uint8_t*)0x7fff001fee8b = t700;
    *(uint8_t*)0x7fff001fee8a = t701;
    *(uint8_t*)0x7fff001fee89 = t702;
    *(uint64_t*)0x7fff001fee88 = v7865;

    // 0x1424192d3: mov qword ptr [rcx + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t703;
    *(uint8_t*)0x7fff001feece = t704;
    *(uint8_t*)0x7fff001feecd = t705;
    *(uint8_t*)0x7fff001feecc = t706;
    *(uint8_t*)0x7fff001feecb = t707;
    *(uint8_t*)0x7fff001feeca = t708;
    *(uint8_t*)0x7fff001feec9 = t709;
    *(uint64_t*)0x7fff001feec8 = v7018;

    // 0x1424192dd: add edx, ebx
    *(bytes<0>*)<sym> = t710;

    // 0x1424192df: neg edx
    *(bytes<0>*)<sym> = t711;

    // 0x1424192e3: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t712;

    // 0x1424192ec: and ecx, ebx
    *(bytes<0>*)<sym> = t713;

    // 0x1424192ee: or ecx, eax
    *(bytes<0>*)<sym> = t714;

    // 0x1424192f0: add ecx, r14d
    *(bytes<0>*)<sym> = t715;

    // 0x1424192f3: add r8d, r15d
    *(bytes<0>*)<sym> = t716;

    // 0x1424192f9: sub r8d, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x142419343: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t718;
    *(uint8_t*)0x7fff001fef2e = t719;
    *(uint8_t*)0x7fff001fef2d = t720;
    *(uint8_t*)0x7fff001fef2c = t721;
    *(uint8_t*)0x7fff001fef2b = t722;
    *(uint8_t*)0x7fff001fef2a = t723;
    *(uint8_t*)0x7fff001fef29 = t724;
    *(uint64_t*)0x7fff001fef28 = v8065;

    // 0x1424193c0: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8200;

    // 0x1424193e5: mov qword ptr [r13 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t725;
    *(uint8_t*)0x7fff001fef3e = t726;
    *(uint8_t*)0x7fff001fef3d = t727;
    *(uint8_t*)0x7fff001fef3c = t728;
    *(uint8_t*)0x7fff001fef3b = t729;
    *(uint8_t*)0x7fff001fef3a = t730;
    *(uint8_t*)0x7fff001fef39 = t731;
    *(uint64_t*)0x7fff001fef38 = v8246;

    // 0x14241945c: mov qword ptr [r13 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t732;
    *(uint8_t*)0x7fff001fef66 = t733;
    *(uint8_t*)0x7fff001fef65 = t734;
    *(uint8_t*)0x7fff001fef64 = t735;
    *(uint8_t*)0x7fff001fef63 = t736;
    *(uint8_t*)0x7fff001fef62 = t737;
    *(uint8_t*)0x7fff001fef61 = t738;
    *(uint64_t*)0x7fff001fef60 = v8403;

    // 0x1424194a4: mov qword ptr [r13 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8465;

    // 0x14241952e: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t739;
    *(uint8_t*)0x7fff001fefb6 = t740;
    *(uint8_t*)0x7fff001fefb5 = t741;
    *(uint8_t*)0x7fff001fefb4 = t742;
    *(uint8_t*)0x7fff001fefb3 = t743;
    *(uint8_t*)0x7fff001fefb2 = t744;
    *(uint8_t*)0x7fff001fefb1 = t745;
    *(uint64_t*)0x7fff001fefb0 = v8631;

    // 0x14241959d: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t746;
    *(uint8_t*)0x7fff001fefde = t747;
    *(uint8_t*)0x7fff001fefdd = t748;
    *(uint8_t*)0x7fff001fefdc = t749;
    *(uint8_t*)0x7fff001fefdb = t750;
    *(uint8_t*)0x7fff001fefda = t751;
    *(uint8_t*)0x7fff001fefd9 = t752;
    *(uint64_t*)0x7fff001fefd8 = v8742;

    // 0x1424195c9: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8785;

    // 0x1424195da: mov qword ptr [r13 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8804;

    // 0x1424195ee: mov qword ptr [r13 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8819;

    // 0x140403a67: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x140403a6c;

    // 0x140403a74: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x140403a78;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t753;
    *(uint8_t*)0x7fff001feff6 = t754;
    *(uint8_t*)0x7fff001feff5 = t755;
    *(uint8_t*)0x7fff001feff4 = t756;
    *(uint8_t*)0x7fff001feff3 = t757;
    *(uint8_t*)0x7fff001feff2 = t758;
    *(uint8_t*)0x7fff001feff1 = t759;
    *(uint64_t*)0x7fff001feff0 = v9065;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t760;
    *(uint8_t*)0x7fff001fefee = t761;
    *(uint8_t*)0x7fff001fefed = t762;
    *(uint8_t*)0x7fff001fefec = t763;
    *(uint8_t*)0x7fff001fefeb = t764;
    *(uint8_t*)0x7fff001fefea = t765;
    *(uint8_t*)0x7fff001fefe9 = t766;
    *(uint64_t*)0x7fff001fefe8 = v9073;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t767;
    *(uint8_t*)0x7fff001fefe6 = t768;
    *(uint8_t*)0x7fff001fefe5 = t769;
    *(uint8_t*)0x7fff001fefe4 = t770;
    *(uint8_t*)0x7fff001fefe3 = t771;
    *(uint8_t*)0x7fff001fefe2 = t772;
    *(uint8_t*)0x7fff001fefe1 = t773;
    *(uint64_t*)0x7fff001fefe0 = v9105;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t774;
    *(uint8_t*)0x7fff001fefde = t775;
    *(uint8_t*)0x7fff001fefdd = t776;
    *(uint8_t*)0x7fff001fefdc = t777;
    *(uint8_t*)0x7fff001fefdb = t778;
    *(uint8_t*)0x7fff001fefda = t779;
    *(uint8_t*)0x7fff001fefd9 = t780;
    *(uint64_t*)0x7fff001fefd8 = v9103;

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
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;
```
