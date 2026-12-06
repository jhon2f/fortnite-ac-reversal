# Devirtualized pseudocode — chain driver_1404429e2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404429e2` |
| seed | `0x36487c815f852998` |
| insns_emulated | `3736` |
| expected_insns | `1056` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a3c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1019 |
| raw mem_writes | 6533 |
| stmts after lifting | 2474 |
| constant-only writes before fold | 1199 |
| constant-only writes after fold  | 1199 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 654 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a3e
```

## CSE common sub-expressions

```
    t1 = (v3076 ^ v3074)
    t2 = (v3078 * v3074)
    t3 = (v3089 >> 0x3c)
    t4 = (v3098 >> 0x20)
    t5 = (v3100 >> (zext<64>(extract<7:0>(v3091)) & 0x3f))
    t6 = (v3107 ^ v3085)
    t7 = (v3123 ^ v3121)
    t8 = (v3125 * v3121)
    t9 = (v3136 >> 0x3c)
   t10 = (v3145 >> 0x20)
   t11 = (v3147 >> (zext<64>(extract<7:0>(v3138)) & 0x3f))
   t12 = (v3114 * v3074)
   t13 = (v3154 ^ v3132)
   t14 = (v3165 * v3121)
   t15 = (v3172 ^ v3161)
   t16 = (v3196 ^ v3183)
   t17 = (v3198 * v3183)
   t18 = (v3209 >> 0x3c)
   t19 = (v3218 >> 0x20)
   t20 = (v3220 >> (zext<64>(extract<7:0>(v3211)) & 0x3f))
   t21 = (v3234 ^ v3176)
   t22 = (v3227 ^ v3205)
   t23 = (v3243 * v3183)
   t24 = (v3250 ^ v3161)
   t25 = (v3272 ^ v3265)
   t26 = (v3274 | v3236)
   t27 = concat(0x0, ((v3378 == 1) ? 0x1 : 0x0))
   t28 = (v3384 ^ v3382)
   t29 = (v3386 * v3382)
   t30 = (v3397 >> 0x3c)
   t31 = (v3406 >> 0x20)
   t32 = (v3408 >> (zext<64>(extract<7:0>(v3399)) & 0x3f))
   t33 = (v3415 ^ v3393)
   t34 = (v3597 * v3382)
   t35 = (v3604 ^ v3161)
   t36 = concat(0x0, ((v3623 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3629)
   t38 = (v3663 & v3650)
   t39 = (0x18 + v3476)
   t40 = (v3672 & v3650)
   t41 = (v3681 >> 0x23)
   t42 = zext<?>(v3698)
   t43 = (v3699 << 0x23)
   t44 = (v3707 | v3674)
   t45 = (v3804 * v3714)
   t46 = (v3821 * v3806)
   t47 = (v3823 - v3714)
   t48 = (v3846 + v3827)
   t49 = (v4351 >> 0x23)
   t50 = (v4392 & v3650)
   t51 = zext<?>(v4466)
   t52 = (v4481 >> 0x16)
   t53 = zext<?>(v4526)
   t54 = zext<?>(v4534)
   t55 = (v4542 >> 0x17)
   t56 = zext<?>(v4571)
   t57 = concat(0x0, (((~(v4589) & ~(v4593)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4614)
   t59 = zext<?>(v4625)
   t60 = zext<?>(v4649)
   t61 = (v4641 << 0x17)
   t62 = (v4535 | v4657)
   t63 = (v4694 >> 0x2d)
   t64 = (v4717 >> 0x2e)
   t65 = concat(0x0, (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4743)
   t67 = concat(0x0, ((v4764 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4768)
   t69 = zext<?>(v4776)
   t70 = zext<?>(v4919)
   t71 = zext<?>(v4928)
   t72 = (v4945 & v4664)
   t73 = (v4937 << 0x2e)
   t74 = (v4947 | v4954)
   t75 = (v4961 - v4981)
   t76 = (v4999 + v4989)
   t77 = zext<?>(v5050)
   t78 = zext<?>(v5053)
   t79 = (v5061 >> 0x18)
   t80 = concat(0x0, ((v5081 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v5089)
   t82 = (v5098 << 0x18)
   t83 = (v5054 | v5100)
   t84 = (v5114 >> 0x30)
   t85 = concat(0x0, ((v5135 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5139)
   t87 = zext<?>(v5147)
   t88 = (v5156 & v5107)
   t89 = (v5148 << 0x30)
   t90 = (v5158 | v5165)
   t91 = concat(extract<63:8>(v5107), 0x1)
   t92 = (v4799 - v5172)
   t93 = (v5217 ^ v5213)
   t94 = (v5219 * v5213)
   t95 = (v5230 >> 0x3c)
   t96 = (v5239 >> 0x20)
   t97 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
   t98 = (v5248 ^ v5226)
   t99 = (v5255 * v5213)
  t100 = (v5262 ^ v3161)
  t101 = (v5288 ^ v5286)
  t102 = (v5290 * v5286)
  t103 = (v5301 >> 0x3c)
  t104 = (v5310 >> 0x20)
  t105 = (v5312 >> (zext<64>(extract<7:0>(v5303)) & 0x3f))
  t106 = (v5319 ^ v5297)
  t107 = (v5335 ^ v5333)
  t108 = (v5337 * v5333)
  t109 = (v5348 >> 0x3c)
  t110 = (v5357 >> 0x20)
  t111 = (v5359 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
  t112 = (v5326 * v5286)
  t113 = (v5366 ^ v5344)
  t114 = (v5377 * v5333)
  t115 = (v5373 ^ v5384)
  t116 = (v5397 ^ v5395)
  t117 = (v5399 * v5395)
  t118 = (v5410 >> 0x3c)
  t119 = (v5419 >> 0x20)
  t120 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
  t121 = (v5435 ^ v5388)
  t122 = (v5428 ^ v5406)
  t123 = (v5457 * v5395)
  t124 = (v5464 ^ v5384)
  t125 = (v5475 ^ v5468)
  t126 = (v5499 ^ v5497)
  t127 = (v5503 * v5497)
  t128 = (v5514 >> 0x3c)
  t129 = (v5523 >> 0x20)
  t130 = (v5525 >> (zext<64>(extract<7:0>(v5516)) & 0x3f))
  t131 = (v5532 ^ v5510)
  t132 = (v5539 * v5497)
  t133 = (v5546 ^ v5384)
  t134 = (v5557 ^ v5550)
  t135 = (v5598 + v5273)
  t136 = (v5600 * v3630)
  t137 = (v5634 - v5608)
  t138 = (v5648 | v5444)
  t139 = (v5650 | v5566)
  t140 = concat(0x0, ((v5669 == 1) ? 0x1 : 0x0))
  t141 = (v5677 ^ v5675)
  t142 = (v5679 * v5675)
  t143 = (v5690 >> 0x3c)
  t144 = (v5699 >> 0x20)
  t145 = (v5701 >> (zext<64>(extract<7:0>(v5692)) & 0x3f))
  t146 = (v5708 ^ v5686)
  t147 = (v5733 * v5675)
  t148 = (v5740 ^ v5384)
  t149 = (v5770 - v5762)
  t150 = (v5780 + v5772)
  t151 = (v6074 - v5794)
  t152 = (v6076 + 0x60d81)
  t153 = (v6218 - v5794)
  t154 = (v6240 ^ v6236)
  t155 = (v6242 * v6236)
  t156 = (v6253 >> 0x3c)
  t157 = (v6262 >> 0x20)
  t158 = (v6264 >> (zext<64>(extract<7:0>(v6255)) & 0x3f))
  t159 = (v6278 + v6228)
  t160 = (v6271 ^ v6249)
  t161 = (v6288 * v6236)
  t162 = (v6301 ^ v6299)
  t163 = (v6303 * v6299)
  t164 = (v6314 >> 0x3c)
  t165 = (v6323 >> 0x20)
  t166 = (v6325 >> (zext<64>(extract<7:0>(v6316)) & 0x3f))
  t167 = (v6332 ^ v6310)
  t168 = (v6339 * v6299)
  t169 = (v6346 ^ v6295)
  t170 = (v6359 ^ v6357)
  t171 = (v6361 * v6357)
  t172 = (v6372 >> 0x3c)
  t173 = (v6381 >> 0x20)
  t174 = (v6383 >> (zext<64>(extract<7:0>(v6374)) & 0x3f))
  t175 = (v6397 ^ v6350)
  t176 = (v6390 ^ v6368)
  t177 = (v6406 * v6357)
  t178 = (v6413 ^ v6295)
  t179 = (v6424 ^ v6417)
  t180 = (v6426 | v6399)
  t181 = (v6442 ^ v6440)
  t182 = (v6444 * v6440)
  t183 = (v6455 >> 0x3c)
  t184 = (v6464 >> 0x20)
  t185 = (v6466 >> (zext<64>(extract<7:0>(v6457)) & 0x3f))
  t186 = (v6473 ^ v6451)
  t187 = (v6480 * v6440)
  t188 = (v6487 ^ v6295)
  t189 = (v6498 ^ v6491)
  t190 = (v6534 - v6526)
  t191 = (v6500 | v6433)
  t192 = concat(0x0, ((v6562 == 1) ? 0x1 : 0x0))
  t193 = (v6238 ^ v6566)
  t194 = (v6568 * v6566)
  t195 = (v6579 >> 0x3c)
  t196 = (v6588 >> 0x20)
  t197 = (v6590 >> (zext<64>(extract<7:0>(v6581)) & 0x3f))
  t198 = (v6597 ^ v6575)
  t199 = (v6611 * v6566)
  t200 = (v6618 ^ v6295)
  t201 = (v6622 - v5794)
  t202 = (v6672 + v6664)
  t203 = (v6526 + v3424)
  t204 = (v6698 + v6690)
  t205 = (v6763 * v6765)
  t206 = (v6771 * v6808)
  t207 = (v6832 - v6828)
  t208 = (v6922 - v6920)
  t209 = (v7069 * v6808)
  t210 = (v7083 - v7077)
  t211 = -(v7130)
  t212 = (v7165 * v7163)
  t213 = (v7167 + v3714)
  t214 = (v7179 * v7186)
  t215 = (v7186 + v7192)
  t216 = (v7188 + v7192)
  t217 = (v7328 * v7335)
  t218 = (v7417 | v5437)
  t219 = (v7419 | v5477)
  t220 = concat(0x7fff001fee, ((v7446 == 0) ? 0x1 : 0x0))
  t221 = concat(0x7fff001fee, (((v7446 == 0) ? 0x1 : 0x0) | 0x1))
  t222 = concat(0x7fff001fee, ((((v7446 == 0) ? 0x1 : 0x0) | 0x1) & 0xdb))
  t223 = zext<?>(v7554)
  t224 = -(v7572)
  t225 = (v7574 * v7557)
  t226 = (v7586 - v7582)
  t227 = (v7606 + v7572)
  t228 = (v7633 - v7635)
  t229 = (v7668 - v7670)
  t230 = (v7703 - v7705)
  t231 = (v7740 - v7738)
  t232 = (v7810 - v7808)
  t233 = (v7820 + v7812)
  t234 = (v7842 - v7834)
  t235 = (v7856 - v7834)
  t236 = (v7876 + v7874)
  t237 = -(v7834)
  t238 = (v7908 - v7906)
  t239 = (v7924 + v7916)
  t240 = (v7834 + v7906)
  t241 = (v7958 + v7950)
  t242 = (v8021 + v6622)
  t243 = (v8074 * v8078)
  t244 = (v8084 + v8080)
  t245 = (v8076 * v8107)
  t246 = (v8107 + v8113)
  t247 = (v8143 + v8141)
  t248 = (v8109 + v8035)
  t249 = (v8189 + v8181)
  t250 = (v8191 + v7450)
  t251 = (v8375 * v8373)
  t252 = (v8381 >> 0x20)
  t253 = (v8390 >> 0x3c)
  t254 = (v8383 >> (zext<64>(extract<7:0>(v8392)) & 0x3f))
  t255 = (v8399 ^ v8377)
  t256 = (v8408 * v8373)
  t257 = (v8415 ^ v8369)
  t258 = (v8371 << 0x30)
  t259 = (v8440 * v8419)
  t260 = -(v8442)
  t261 = (v8458 * v8419)
  t262 = (v8464 ^ v8369)
  t263 = (v8466 ^ v8460)
  t264 = (v8480 * v8419)
  t265 = (v8486 - v8482)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2054)
  t281 = extract<55:48>(v2054)
  t282 = extract<47:40>(v2054)
  t283 = extract<39:32>(v2054)
  t284 = extract<31:24>(v2054)
  t285 = extract<23:16>(v2054)
  t286 = extract<15:8>(v2054)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2056)
  t295 = extract<55:48>(v2056)
  t296 = extract<47:40>(v2056)
  t297 = extract<39:32>(v2056)
  t298 = extract<31:24>(v2056)
  t299 = extract<23:16>(v2056)
  t300 = extract<15:8>(v2056)
  t301 = extract<63:56>(v2051)
  t302 = extract<55:48>(v2051)
  t303 = extract<47:40>(v2051)
  t304 = extract<39:32>(v2051)
  t305 = extract<31:24>(v2051)
  t306 = extract<23:16>(v2051)
  t307 = extract<15:8>(v2051)
  t308 = extract<63:56>(v2053)
  t309 = extract<55:48>(v2053)
  t310 = extract<47:40>(v2053)
  t311 = extract<39:32>(v2053)
  t312 = extract<31:24>(v2053)
  t313 = extract<23:16>(v2053)
  t314 = extract<15:8>(v2053)
  t315 = extract<63:56>(v2055)
  t316 = extract<55:48>(v2055)
  t317 = extract<47:40>(v2055)
  t318 = extract<39:32>(v2055)
  t319 = extract<31:24>(v2055)
  t320 = extract<23:16>(v2055)
  t321 = extract<15:8>(v2055)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<63:56>(v2403)
  t330 = extract<55:48>(v2403)
  t331 = extract<47:40>(v2403)
  t332 = extract<39:32>(v2403)
  t333 = extract<31:24>(v2403)
  t334 = extract<23:16>(v2403)
  t335 = extract<15:8>(v2403)
  t336 = extract<63:56>(v2059)
  t337 = extract<55:48>(v2059)
  t338 = extract<47:40>(v2059)
  t339 = extract<39:32>(v2059)
  t340 = extract<31:24>(v2059)
  t341 = extract<23:16>(v2059)
  t342 = extract<15:8>(v2059)
  t343 = extract<63:56>(v2049)
  t344 = extract<55:48>(v2049)
  t345 = extract<47:40>(v2049)
  t346 = extract<39:32>(v2049)
  t347 = extract<31:24>(v2049)
  t348 = extract<23:16>(v2049)
  t349 = extract<15:8>(v2049)
  t350 = extract<63:56>(v3072)
  t351 = extract<55:48>(v3072)
  t352 = extract<47:40>(v3072)
  t353 = extract<39:32>(v3072)
  t354 = extract<31:24>(v3072)
  t355 = extract<23:16>(v3072)
  t356 = extract<15:8>(v3072)
  t357 = extract<63:56>(v3161)
  t358 = extract<55:48>(v3161)
  t359 = extract<47:40>(v3161)
  t360 = extract<39:32>(v3161)
  t361 = extract<31:24>(v3161)
  t362 = extract<23:16>(v3161)
  t363 = extract<15:8>(v3161)
  t364 = extract<63:56>(v3437)
  t365 = extract<55:48>(v3437)
  t366 = extract<47:40>(v3437)
  t367 = extract<39:32>(v3437)
  t368 = extract<31:24>(v3437)
  t369 = extract<23:16>(v3437)
  t370 = extract<15:8>(v3437)
  t371 = extract<63:56>(v3450)
  t372 = extract<55:48>(v3450)
  t373 = extract<47:40>(v3450)
  t374 = extract<39:32>(v3450)
  t375 = extract<31:24>(v3450)
  t376 = extract<23:16>(v3450)
  t377 = extract<15:8>(v3450)
  t378 = extract<63:56>(v3491)
  t379 = extract<55:48>(v3491)
  t380 = extract<47:40>(v3491)
  t381 = extract<39:32>(v3491)
  t382 = extract<31:24>(v3491)
  t383 = extract<23:16>(v3491)
  t384 = extract<15:8>(v3491)
  t385 = extract<63:56>(v3517)
  t386 = extract<55:48>(v3517)
  t387 = extract<47:40>(v3517)
  t388 = extract<39:32>(v3517)
  t389 = extract<31:24>(v3517)
  t390 = extract<23:16>(v3517)
  t391 = extract<15:8>(v3517)
  t392 = extract<63:56>(v3530)
  t393 = extract<55:48>(v3530)
  t394 = extract<47:40>(v3530)
  t395 = extract<39:32>(v3530)
  t396 = extract<31:24>(v3530)
  t397 = extract<23:16>(v3530)
  t398 = extract<15:8>(v3530)
  t399 = extract<63:56>(v3543)
  t400 = extract<55:48>(v3543)
  t401 = extract<47:40>(v3543)
  t402 = extract<39:32>(v3543)
  t403 = extract<31:24>(v3543)
  t404 = extract<23:16>(v3543)
  t405 = extract<15:8>(v3543)
  t406 = extract<63:56>(v3556)
  t407 = extract<55:48>(v3556)
  t408 = extract<47:40>(v3556)
  t409 = extract<39:32>(v3556)
  t410 = extract<31:24>(v3556)
  t411 = extract<23:16>(v3556)
  t412 = extract<15:8>(v3556)
  t413 = extract<63:56>(v3569)
  t414 = extract<55:48>(v3569)
  t415 = extract<47:40>(v3569)
  t416 = extract<39:32>(v3569)
  t417 = extract<31:24>(v3569)
  t418 = extract<23:16>(v3569)
  t419 = extract<15:8>(v3569)
  t420 = (v3608 - v3615)
  t421 = (extract<31:0>(v3627) & extract<31:0>(v3380))
  t422 = extract<63:56>(v3630)
  t423 = extract<55:48>(v3630)
  t424 = extract<47:40>(v3630)
  t425 = extract<39:32>(v3630)
  t426 = extract<31:24>(v3629)
  t427 = extract<23:16>(v3629)
  t428 = extract<15:8>(v3629)
  t429 = extract<63:56>(v3476)
  t430 = extract<55:48>(v3476)
  t431 = extract<47:40>(v3476)
  t432 = extract<39:32>(v3476)
  t433 = extract<31:24>(v3476)
  t434 = extract<23:16>(v3476)
  t435 = extract<15:8>(v3476)
  t436 = (v3674 - v3665)
  t437 = (extract<31:0>(v3683) + zext<?>(v3692))
  t438 = extract<63:56>(v3714)
  t439 = extract<55:48>(v3714)
  t440 = extract<47:40>(v3714)
  t441 = extract<39:32>(v3714)
  t442 = extract<31:24>(v3714)
  t443 = extract<23:16>(v3714)
  t444 = extract<15:8>(v3714)
  t445 = extract<63:56>(v3806)
  t446 = extract<55:48>(v3806)
  t447 = extract<47:40>(v3806)
  t448 = extract<39:32>(v3806)
  t449 = extract<31:24>(v3806)
  t450 = extract<23:16>(v3806)
  t451 = extract<15:8>(v3806)
  t452 = extract<63:56>(v3827)
  t453 = extract<55:48>(v3827)
  t454 = extract<47:40>(v3827)
  t455 = extract<39:32>(v3827)
  t456 = extract<31:24>(v3827)
  t457 = extract<23:16>(v3827)
  t458 = extract<15:8>(v3827)
  t459 = extract<63:56>(v3848)
  t460 = extract<55:48>(v3848)
  t461 = extract<47:40>(v3848)
  t462 = extract<39:32>(v3848)
  t463 = extract<31:24>(v3848)
  t464 = extract<23:16>(v3848)
  t465 = extract<15:8>(v3848)
  t466 = extract<31:0>(v4449)
  t467 = (v4466 & 0x7fffff)
  t468 = extract<31:0>(v4546)
  t469 = -(v4526)
  t470 = (v4571 + extract<31:0>(v4595))
  t471 = (v4614 & 0x7fffff)
  t472 = (0x7fffff & v4614)
  t473 = -(v4625)
  t474 = (extract<31:0>(v4546) + extract<31:0>(v4595))
  t475 = (v4743 & 0x7fffff)
  t476 = (extract<31:0>(v4766) & extract<31:0>(v4595))
  t477 = (v4768 | extract<31:0>(v4741))
  t478 = extract<31:0>(v4719)
  t479 = (v4919 + v4776)
  t480 = extract<63:56>(v4961)
  t481 = extract<55:48>(v4961)
  t482 = extract<47:40>(v4961)
  t483 = extract<39:32>(v4961)
  t484 = extract<31:24>(v4961)
  t485 = extract<23:16>(v4961)
  t486 = extract<15:8>(v4961)
  t487 = extract<31:0>((v5048 + v5046))
  t488 = (v5050 & 0xffffff)
  t489 = (v5053 - 0x1d8)
  t490 = (extract<31:0>(v5065) + extract<31:0>(v5087))
  t491 = (v5089 & 0xffffff)
  t492 = (extract<31:0>(v5137) & extract<31:0>(v5087))
  t493 = (v5139 + extract<31:0>(v5116))
  t494 = extract<63:56>(v5198)
  t495 = extract<55:48>(v5198)
  t496 = extract<47:40>(v5198)
  t497 = extract<39:32>(v5198)
  t498 = extract<31:24>(v5198)
  t499 = extract<23:16>(v5198)
  t500 = extract<15:8>(v5198)
  t501 = extract<63:56>(v5266)
  t502 = extract<55:48>(v5266)
  t503 = extract<47:40>(v5266)
  t504 = extract<39:32>(v5266)
  t505 = extract<31:24>(v5266)
  t506 = extract<23:16>(v5266)
  t507 = extract<15:8>(v5266)
  t508 = extract<63:56>(v5437)
  t509 = extract<55:48>(v5437)
  t510 = extract<47:40>(v5437)
  t511 = extract<39:32>(v5437)
  t512 = extract<31:24>(v5437)
  t513 = extract<23:16>(v5437)
  t514 = extract<15:8>(v5437)
  t515 = extract<63:56>(v5477)
  t516 = extract<55:48>(v5477)
  t517 = extract<47:40>(v5477)
  t518 = extract<39:32>(v5477)
  t519 = extract<31:24>(v5477)
  t520 = extract<23:16>(v5477)
  t521 = extract<15:8>(v5477)
  t522 = extract<63:56>(v5559)
  t523 = extract<55:48>(v5559)
  t524 = extract<47:40>(v5559)
  t525 = extract<39:32>(v5559)
  t526 = extract<31:24>(v5559)
  t527 = extract<23:16>(v5559)
  t528 = extract<15:8>(v5559)
  t529 = extract<63:56>(v5744)
  t530 = extract<55:48>(v5744)
  t531 = extract<47:40>(v5744)
  t532 = extract<39:32>(v5744)
  t533 = extract<31:24>(v5744)
  t534 = extract<23:16>(v5744)
  t535 = extract<15:8>(v5744)
  t536 = extract<63:56>(v6622)
  t537 = extract<55:48>(v6622)
  t538 = extract<47:40>(v6622)
  t539 = extract<39:32>(v6622)
  t540 = extract<31:24>(v6622)
  t541 = extract<23:16>(v6622)
  t542 = extract<15:8>(v6622)
  t543 = extract<63:56>(v6744)
  t544 = extract<55:48>(v6744)
  t545 = extract<47:40>(v6744)
  t546 = extract<39:32>(v6744)
  t547 = extract<31:24>(v6744)
  t548 = extract<23:16>(v6744)
  t549 = extract<15:8>(v6744)
  t550 = extract<63:56>(v6950)
  t551 = extract<55:48>(v6950)
  t552 = extract<47:40>(v6950)
  t553 = extract<39:32>(v6950)
  t554 = extract<31:24>(v6950)
  t555 = extract<23:16>(v6950)
  t556 = extract<15:8>(v6950)
  t557 = extract<63:56>(v7111)
  t558 = extract<55:48>(v7111)
  t559 = extract<47:40>(v7111)
  t560 = extract<39:32>(v7111)
  t561 = extract<31:24>(v7111)
  t562 = extract<23:16>(v7111)
  t563 = extract<15:8>(v7111)
  t564 = extract<63:56>(v7144)
  t565 = extract<55:48>(v7144)
  t566 = extract<47:40>(v7144)
  t567 = extract<39:32>(v7144)
  t568 = extract<31:24>(v7144)
  t569 = extract<23:16>(v7144)
  t570 = extract<15:8>(v7144)
  t571 = extract<63:56>(v7450)
  t572 = extract<55:48>(v7450)
  t573 = extract<47:40>(v7450)
  t574 = extract<39:32>(v7450)
  t575 = extract<31:24>(v7450)
  t576 = extract<23:16>(v7450)
  t577 = extract<15:8>(v7450)
  t578 = extract<63:56>(v6882)
  t579 = extract<55:48>(v6882)
  t580 = extract<47:40>(v6882)
  t581 = extract<39:32>(v6882)
  t582 = extract<31:24>(v6882)
  t583 = extract<23:16>(v6882)
  t584 = extract<15:8>(v6882)
  t585 = extract<63:56>(v7474)
  t586 = extract<55:48>(v7474)
  t587 = extract<47:40>(v7474)
  t588 = extract<39:32>(v7474)
  t589 = extract<31:24>(v7474)
  t590 = extract<23:16>(v7474)
  t591 = extract<15:8>(v7474)
  t592 = extract<63:56>(v7487)
  t593 = extract<55:48>(v7487)
  t594 = extract<47:40>(v7487)
  t595 = extract<39:32>(v7487)
  t596 = extract<31:24>(v7487)
  t597 = extract<23:16>(v7487)
  t598 = extract<15:8>(v7487)
  t599 = extract<63:56>(v7500)
  t600 = extract<55:48>(v7500)
  t601 = extract<47:40>(v7500)
  t602 = extract<39:32>(v7500)
  t603 = extract<31:24>(v7500)
  t604 = extract<23:16>(v7500)
  t605 = extract<15:8>(v7500)
  t606 = extract<63:56>(v7286)
  t607 = extract<55:48>(v7286)
  t608 = extract<47:40>(v7286)
  t609 = extract<39:32>(v7286)
  t610 = extract<31:24>(v7286)
  t611 = extract<23:16>(v7286)
  t612 = extract<15:8>(v7286)
  t613 = ((((v7446 == 0) ? 0x1 : 0x0) | 0x1) & 0xdb)
  t614 = zext<?>(v7553)
  t615 = extract<63:56>(v7614)
  t616 = extract<55:48>(v7614)
  t617 = extract<47:40>(v7614)
  t618 = extract<39:32>(v7614)
  t619 = extract<31:24>(v7614)
  t620 = extract<23:16>(v7614)
  t621 = extract<15:8>(v7614)
  t622 = extract<63:56>(v7649)
  t623 = extract<55:48>(v7649)
  t624 = extract<47:40>(v7649)
  t625 = extract<39:32>(v7649)
  t626 = extract<31:24>(v7649)
  t627 = extract<23:16>(v7649)
  t628 = extract<15:8>(v7649)
  t629 = extract<63:56>(v7684)
  t630 = extract<55:48>(v7684)
  t631 = extract<47:40>(v7684)
  t632 = extract<39:32>(v7684)
  t633 = extract<31:24>(v7684)
  t634 = extract<23:16>(v7684)
  t635 = extract<15:8>(v7684)
  t636 = extract<63:56>(v7719)
  t637 = extract<55:48>(v7719)
  t638 = extract<47:40>(v7719)
  t639 = extract<39:32>(v7719)
  t640 = extract<31:24>(v7719)
  t641 = extract<23:16>(v7719)
  t642 = extract<15:8>(v7719)
  t643 = extract<63:56>(v7754)
  t644 = extract<55:48>(v7754)
  t645 = extract<47:40>(v7754)
  t646 = extract<39:32>(v7754)
  t647 = extract<31:24>(v7754)
  t648 = extract<23:16>(v7754)
  t649 = extract<15:8>(v7754)
  t650 = extract<63:56>(v7972)
  t651 = extract<55:48>(v7972)
  t652 = extract<47:40>(v7972)
  t653 = extract<39:32>(v7972)
  t654 = extract<31:24>(v7972)
  t655 = extract<23:16>(v7972)
  t656 = extract<15:8>(v7972)
  t657 = extract<63:56>(v8247)
  t658 = extract<55:48>(v8247)
  t659 = extract<47:40>(v8247)
  t660 = extract<39:32>(v8247)
  t661 = extract<31:24>(v8247)
  t662 = extract<23:16>(v8247)
  t663 = extract<15:8>(v8247)
  t664 = extract<63:56>(v8255)
  t665 = extract<55:48>(v8255)
  t666 = extract<47:40>(v8255)
  t667 = extract<39:32>(v8255)
  t668 = extract<31:24>(v8255)
  t669 = extract<23:16>(v8255)
  t670 = extract<15:8>(v8255)
  t671 = extract<63:56>(v8287)
  t672 = extract<55:48>(v8287)
  t673 = extract<47:40>(v8287)
  t674 = extract<39:32>(v8287)
  t675 = extract<31:24>(v8287)
  t676 = extract<23:16>(v8287)
  t677 = extract<15:8>(v8287)
  t678 = extract<63:56>(v8285)
  t679 = extract<55:48>(v8285)
  t680 = extract<47:40>(v8285)
  t681 = extract<39:32>(v8285)
  t682 = extract<31:24>(v8285)
  t683 = extract<23:16>(v8285)
  t684 = extract<15:8>(v8285)
  t685 = extract<7:0>(v8433)
  t686 = (0x2 * extract<7:0>(v8433))
  t687 = (0x3 * extract<7:0>(v8433))
  t688 = (0x4 * extract<7:0>(v8433))
  t689 = (0x5 * extract<7:0>(v8433))
  t690 = (0x6 * extract<7:0>(v8433))
  t691 = (0x7 * extract<7:0>(v8433))
  t692 = (0x8 * extract<7:0>(v8433))
  t693 = (0x9 * extract<7:0>(v8433))
  t694 = (0xa * extract<7:0>(v8433))
  t695 = (0xb * extract<7:0>(v8433))
  t696 = (0xc * extract<7:0>(v8433))
  t697 = (0xd * extract<7:0>(v8433))
  t698 = (0xe * extract<7:0>(v8433))
  t699 = (0xf * extract<7:0>(v8433))
  t700 = (0x10 * extract<7:0>(v8433))
  t701 = (0x11 * extract<7:0>(v8433))
  t702 = (0x12 * extract<7:0>(v8433))
  t703 = (0x13 * extract<7:0>(v8433))
  t704 = (0x14 * extract<7:0>(v8433))
  t705 = (0x15 * extract<7:0>(v8433))
  t706 = (0x16 * extract<7:0>(v8433))
  t707 = (0x17 * extract<7:0>(v8433))
  t708 = (0x18 * extract<7:0>(v8433))
  t709 = (0x19 * extract<7:0>(v8433))
  t710 = (0x1a * extract<7:0>(v8433))
  t711 = (0x1b * extract<7:0>(v8433))
  t712 = (0x1c * extract<7:0>(v8433))
  t713 = (0x1d * extract<7:0>(v8433))
  t714 = (0x1e * extract<7:0>(v8433))
  t715 = (0x1f * extract<7:0>(v8433))
  t716 = (0x20 * extract<7:0>(v8433))
  t717 = (0x21 * extract<7:0>(v8433))
  t718 = (0x22 * extract<7:0>(v8433))
  t719 = (0x23 * extract<7:0>(v8433))
  t720 = (0x24 * extract<7:0>(v8433))
  t721 = (0x25 * extract<7:0>(v8433))
  t722 = (0x26 * extract<7:0>(v8433))
  t723 = (0x27 * extract<7:0>(v8433))
  t724 = (0x28 * extract<7:0>(v8433))
  t725 = (0x29 * extract<7:0>(v8433))
  t726 = (0x2a * extract<7:0>(v8433))
  t727 = (0x2b * extract<7:0>(v8433))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140192266: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410d88dc: mov rbp, rsp
    rbp = v2770;

    // 0x1410d88e6: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x1410d8902: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1410d89f7: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x1410d8a09: mov r11, r12
    r11 = v3072;

    // 0x1410d8a0c: xor r11, r9
    r11 = t1;

    // 0x1410d8a0f: imul r11, r9
    r11 = t2;

    // 0x1410d8a13: mov rcx, r11
    rcx = v3085;

    // 0x1410d8a16: shr rcx, 0x3c
    rcx = t3;

    // 0x1410d8a1a: mov rsi, r11
    rsi = v3085;

    // 0x1410d8a1d: shr rsi, 0x20
    rsi = t4;

    // 0x1410d8a21: shr rsi, cl
    rsi = t5;

    // 0x1410d8a24: xor rsi, r11
    rsi = t6;

    // 0x1410d8a31: mov r15, r12
    r15 = v3072;

    // 0x1410d8a34: xor r15, rdx
    r15 = t7;

    // 0x1410d8a37: imul r15, rdx
    r15 = t8;

    // 0x1410d8a3b: mov rcx, r15
    rcx = v3132;

    // 0x1410d8a3e: shr rcx, 0x3c
    rcx = t9;

    // 0x1410d8a42: mov r11, r15
    r11 = v3132;

    // 0x1410d8a45: shr r11, 0x20
    r11 = t10;

    // 0x1410d8a49: shr r11, cl
    r11 = t11;

    // 0x1410d8a4c: imul rsi, r9
    rsi = t12;

    // 0x1410d8a50: xor r11, r15
    r11 = t13;

    // 0x1410d8a53: imul r11, rdx
    r11 = t14;

    // 0x1410d8a57: xor r11, rsi
    r11 = t15;

    // 0x1410d8a6b: mov rbx, r12
    rbx = v3072;

    // 0x1410d8a6e: xor rbx, r9
    rbx = t16;

    // 0x1410d8a71: imul rbx, r9
    rbx = t17;

    // 0x1410d8a75: mov rcx, rbx
    rcx = v3205;

    // 0x1410d8a78: shr rcx, 0x3c
    rcx = t18;

    // 0x1410d8a7c: mov r15, rbx
    r15 = v3205;

    // 0x1410d8a7f: shr r15, 0x20
    r15 = t19;

    // 0x1410d8a83: shr r15, cl
    r15 = t20;

    // 0x1410d8a90: xor rcx, r11
    rcx = t21;

    // 0x1410d8a93: xor r15, rbx
    r15 = t22;

    // 0x1410d8a96: imul r15, r9
    r15 = t23;

    // 0x1410d8a9e: xor r15, rsi
    r15 = t24;

    // 0x1410d8aab: xor r9, r15
    r9 = t25;

    // 0x1410d8ab6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2923;

    // 0x1410d8ac2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2961;

    // 0x1410d8ace: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2999;

    // 0x1410d8ae8: or r9, rcx
    r9 = t26;

    // 0x1410d8aeb: sete bl
    rbx = t27;

    // 0x1410d8af8: mov r11, r12
    r11 = v3072;

    // 0x1410d8afb: xor r11, r9
    r11 = t28;

    // 0x1410d8afe: imul r11, r9
    r11 = t29;

    // 0x1410d8b02: mov rcx, r11
    rcx = v3393;

    // 0x1410d8b05: shr rcx, 0x3c
    rcx = t30;

    // 0x1410d8b09: mov r15, r11
    r15 = v3393;

    // 0x1410d8b0c: shr r15, 0x20
    r15 = t31;

    // 0x1410d8b10: shr r15, cl
    r15 = t32;

    // 0x1410d8b13: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2673;

    // 0x1410d8b1a: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x1410d8b24: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x1410d8b2c: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x1410d8b42: mov r13, qword ptr [rdx + 0x50]
    r13 = v2054;

    // 0x1410d8b46: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2390;

    // 0x1410d8b54: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x1410d8b62: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2406;

    // 0x1410d8b70: mov rcx, qword ptr [rdx + 0xf8]
    rcx = v2053;

    // 0x1410d8b7e: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2057;

    // 0x1410d8b8c: mov rcx, qword ptr [rdx + 0x150]
    rcx = v2403;

    // 0x1410d8b9a: mov rcx, qword ptr [rdx + 0x158]
    rcx = v2059;

    // 0x1410d8ba8: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x1410d8bbd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2885;

    // 0x1410d8bc5: xor r15, r11
    r15 = t33;

    // 0x1410d8bc8: imul r15, r9
    r15 = t34;

    // 0x1410d8bcc: xor r15, rsi
    r15 = t35;

    // 0x1410d8be1: sete cl
    rcx = t36;

    // 0x1410d8be4: and ecx, ebx
    rcx = t37;

    // 0x1410d8be6: mov rdx, rcx
    rdx = v3630;

    // 0x1410d8bfe: mov rcx, r13
    rcx = v3476;

    // 0x1410d8c01: and rcx, r15
    rcx = t38;

    // 0x1410d8c04: lea rdi, [r13 + 0x18]
    rdi = t39;

    // 0x1410d8c08: and rdi, r15
    rdi = t40;

    // 0x1410d8c0b: mov rbx, r13
    rbx = v3476;

    // 0x1410d8c0e: shr rbx, 0x23
    rbx = t41;

    // 0x1410d8c15: adc ebx, 0
    rbx = t42;

    // 0x1410d8c18: shl rbx, 0x23
    rbx = t43;

    // 0x1410d8c1c: or rbx, rdi
    rbx = t44;

    // 0x1410d8c43: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3298;

    // 0x1410d8c47: mov rcx, qword ptr [rcx + r12]
    rcx = v3584;

    // 0x1410d8c52: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3315;

    // 0x1410d8c56: mov rcx, qword ptr [rcx + r12]
    rcx = v3584;

    // 0x1410d8c61: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3332;

    // 0x1410d8c65: mov rcx, qword ptr [rcx + r12]
    rcx = v3584;

    // 0x1410d8c70: mov rcx, rdx
    rcx = v3637;

    // 0x1410d8c73: imul rcx, rbx
    rcx = t45;

    // 0x1410d8c88: imul rdx, rcx
    rdx = t46;

    // 0x1410d8c8c: sub rdx, rbx
    rdx = t47;

    // 0x1410d8c96: mov rcx, qword ptr [r14 + r12]
    rcx = v3584;

    // 0x1410d8c9a: add rcx, rdx
    rcx = t48;

    // 0x1410d8ca4: mov r14, qword ptr [rbp - 0x30]
    r14 = v2811;

    // 0x1410d8ce0: mov rdi, rdx
    rdi = v3924;

    // 0x1410d8ce3: mov rcx, r12
    rcx = v3582;

    // 0x1410d8ce6: mov r9, qword ptr [rbp - 0x98]
    r9 = v3478;

    // 0x1410d8cf0: mov rdx, rcx
    rdx = v3932;

    // 0x1410d8d07: mov r11, rdi
    r11 = v3926;

    // 0x1410d8d17: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2813;

    // 0x1410d8d1b: mov rdx, rbx
    rdx = v3975;

    // 0x1410d8d27: sub rdi, rsi
    rdi = v3995;

    // 0x1410d8d3a: add r10, rsi
    r10 = v4021;

    // 0x1410d8d41: add r10, r8
    r10 = v4029;

    // 0x1410d8d80: sub rcx, rsi
    rcx = v4119;

    // 0x1410d8d93: add r10, rsi
    r10 = v4145;

    // 0x1410d8d9a: add r10, rdx
    r10 = v4153;

    // 0x1410d8deb: mov rdi, rax
    rdi = v2792;

    // 0x1410d8df6: mov rax, rsi
    rax = v4257;

    // 0x1410d8e00: sub r12, rcx
    r12 = v4272;

    // 0x1410d8e16: add r14, rcx
    r14 = v4306;

    // 0x1410d8e1d: add r14, rsi
    r14 = v4314;

    // 0x1410d8e20: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3504;

    // 0x1410d8e27: mov rax, rdx
    rax = v4334;

    // 0x1410d8e2e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3530;

    // 0x1410d8e39: mov r13, rcx
    r13 = v4345;

    // 0x1410d8e3c: shr r13, 0x23
    r13 = t49;

    // 0x1410d8e44: add r13, rax
    r13 = v4347;

    // 0x1410d8e58: mov rax, rcx
    rax = v4345;

    // 0x1410d8e5b: and rax, r15
    rax = t50;

    // 0x1410d8e5e: mov rcx, rdx
    rcx = v4334;

    // 0x1410d8e67: mov r12, r13
    r12 = v4364;

    // 0x1410d8e72: add r12, rax
    r12 = v4410;

    // 0x1410d8e7b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3543;

    // 0x1410d8e86: lea r8d, [r12 + rcx]
    r8 = t51;

    // 0x1410d8e8a: mov rdx, rcx
    rdx = v4449;

    // 0x1410d8e8d: mov ecx, r8d
    rcx = t51;

    // 0x1410d8e90: sub r8d, eax
    r8 = t51;

    // 0x1410d8e93: mov rax, rdx
    rax = v4469;

    // 0x1410d8e96: mov rsi, rdx
    rsi = v4469;

    // 0x1410d8e99: shr rax, 0x16
    rax = t52;

    // 0x1410d8e9d: mov rdx, r12
    rdx = v4431;

    // 0x1410d8eb6: and ecx, r11d
    rcx = t53;

    // 0x1410d8eb9: and r8d, r11d
    r8 = t54;

    // 0x1410d8ebc: mov r9, rsi
    r9 = v4483;

    // 0x1410d8ebf: mov rax, rsi
    rax = v4483;

    // 0x1410d8ec2: shr r9, 0x17
    r9 = t55;

    // 0x1410d8ec6: mov rdi, r12
    rdi = v4431;

    // 0x1410d8ed2: add edi, r9d
    rdi = t56;

    // 0x1410d8eda: seta sil
    rsi = t57;

    // 0x1410d8ee8: add edi, esi
    rdi = t58;

    // 0x1410d8eea: mov ecx, edi
    rcx = t58;

    // 0x1410d8eec: and ecx, r11d
    rcx = t59;

    // 0x1410d8eef: sub edi, edx
    rdi = t58;

    // 0x1410d8ef1: sub edi, r15d
    rdi = t58;

    // 0x1410d8ef4: and r11d, edi
    r11 = t60;

    // 0x1410d8ef7: shl rdi, 0x17
    rdi = t61;

    // 0x1410d8efb: or r8, rdi
    r8 = t62;

    // 0x1410d8efe: mov rdi, r12
    rdi = v4431;

    // 0x1410d8f0c: mov rdi, rax
    rdi = v4544;

    // 0x1410d8f0f: shr rdi, 0x2d
    rdi = t63;

    // 0x1410d8f1a: mov rdi, rax
    rdi = v4544;

    // 0x1410d8f1d: shr rdi, 0x2e
    rdi = t64;

    // 0x1410d8f25: seta al
    rax = t65;

    // 0x1410d8f28: add r9d, esi
    r9 = t66;

    // 0x1410d8f34: sete bl
    rbx = t67;

    // 0x1410d8f37: and ebx, esi
    rbx = t68;

    // 0x1410d8f39: or ebx, eax
    rbx = t69;

    // 0x1410d8f47: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3351;

    // 0x1410d8f4b: mov rcx, qword ptr [rcx + r9]
    rcx = v3584;

    // 0x1410d8f53: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3869;

    // 0x1410d8f57: mov rcx, qword ptr [rcx + r9]
    rcx = v3584;

    // 0x1410d8f6c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4041;

    // 0x1410d8fa5: add r13d, edi
    r13 = t70;

    // 0x1410d8fa8: add r13d, ebx
    r13 = t71;

    // 0x1410d8fab: sub r13d, ecx
    r13 = t71;

    // 0x1410d8fb8: and rax, r8
    rax = t72;

    // 0x1410d8fbb: shl r13, 0x2e
    r13 = t73;

    // 0x1410d8fbf: or rax, r13
    rax = t74;

    // 0x1410d8fc6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4374;

    // 0x1410d8fd1: sub rax, rcx
    rax = t75;

    // 0x1410d8fd4: mov rdx, rcx
    rdx = v4981;

    // 0x1410d8fe1: add rcx, rax
    rcx = t76;

    // 0x1410d8ff1: mov r12, qword ptr [rbp - 0x60]
    r12 = v3964;

    // 0x1410d8ff9: add rax, rcx
    rax = v5011;

    // 0x1410d900f: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3476;

    // 0x1410d9016: lea ecx, [rsi + rax]
    rcx = t77;

    // 0x1410d9019: and ecx, 0xffffff
    rcx = t78;

    // 0x1410d901f: mov rdx, rsi
    rdx = v5048;

    // 0x1410d9022: mov rdi, rsi
    rdi = v5048;

    // 0x1410d9025: shr rdx, 0x18
    rdx = t79;

    // 0x1410d902d: setb sil
    rsi = t80;

    // 0x1410d9031: add edx, esi
    rdx = t81;

    // 0x1410d9033: mov rax, rdx
    rax = v5090;

    // 0x1410d9036: shl rax, 0x18
    rax = t82;

    // 0x1410d903a: or rcx, rax
    rcx = t83;

    // 0x1410d903d: mov rax, rdi
    rax = v5063;

    // 0x1410d9040: shr rax, 0x30
    rax = t84;

    // 0x1410d904c: sete dil
    rdi = t85;

    // 0x1410d9050: and edi, esi
    rdi = t86;

    // 0x1410d9052: add edi, eax
    rdi = t87;

    // 0x1410d905e: and rax, rcx
    rax = t88;

    // 0x1410d9061: shl rdi, 0x30
    rdi = t89;

    // 0x1410d9065: or rax, rdi
    rax = t90;

    // 0x1410d9068: mov cl, byte ptr [rbp - 0x18]
    rcx = t91;

    // 0x1410d906b: or cl, byte ptr [rbp - 0x30]
    rcx = t91;

    // 0x1410d906e: sub r9, rax
    r9 = t92;

    // 0x1410d9074: imul r9, rcx
    r9 = v5188;

    // 0x1410d9086: mov r14, qword ptr [rbp - 0x88]
    r14 = v3072;

    // 0x1410d908d: mov rsi, r14
    rsi = v5215;

    // 0x1410d9090: xor rsi, rdx
    rsi = t93;

    // 0x1410d9093: imul rsi, rdx
    rsi = t94;

    // 0x1410d9097: mov rcx, rsi
    rcx = v5226;

    // 0x1410d909a: shr rcx, 0x3c
    rcx = t95;

    // 0x1410d909e: mov rdi, rsi
    rdi = v5226;

    // 0x1410d90a1: shr rdi, 0x20
    rdi = t96;

    // 0x1410d90a5: shr rdi, cl
    rdi = t97;

    // 0x1410d90a8: xor rdi, rsi
    rdi = t98;

    // 0x1410d90ab: imul rdi, rdx
    rdi = t99;

    // 0x1410d90af: xor rdi, qword ptr [rbp - 0x48]
    rdi = t100;

    // 0x1410d90b3: mov r10, rdi
    r10 = v5266;

    // 0x1410d90c4: mov rdx, r14
    rdx = v5215;

    // 0x1410d90c7: xor rdx, rdi
    rdx = t101;

    // 0x1410d90ca: imul rdx, rdi
    rdx = t102;

    // 0x1410d90ce: mov rcx, rdx
    rcx = v5297;

    // 0x1410d90d1: shr rcx, 0x3c
    rcx = t103;

    // 0x1410d90d5: mov rsi, rdx
    rsi = v5297;

    // 0x1410d90d8: shr rsi, 0x20
    rsi = t104;

    // 0x1410d90dc: shr rsi, cl
    rsi = t105;

    // 0x1410d90df: xor rsi, rdx
    rsi = t106;

    // 0x1410d90ec: mov r9, r14
    r9 = v5215;

    // 0x1410d90ef: xor r9, r8
    r9 = t107;

    // 0x1410d90f2: imul r9, r8
    r9 = t108;

    // 0x1410d90f6: mov rcx, r9
    rcx = v5344;

    // 0x1410d90f9: shr rcx, 0x3c
    rcx = t109;

    // 0x1410d90fd: mov rdx, r9
    rdx = v5344;

    // 0x1410d9100: shr rdx, 0x20
    rdx = t110;

    // 0x1410d9104: shr rdx, cl
    rdx = t111;

    // 0x1410d9107: imul rsi, rdi
    rsi = t112;

    // 0x1410d910b: xor rdx, r9
    rdx = t113;

    // 0x1410d910e: imul rdx, r8
    rdx = t114;

    // 0x1410d9112: xor rsi, rdx
    rsi = t115;

    // 0x1410d911f: mov r8, r14
    r8 = v5215;

    // 0x1410d9122: xor r8, rdi
    r8 = t116;

    // 0x1410d9125: imul r8, rdi
    r8 = t117;

    // 0x1410d9129: mov rcx, r8
    rcx = v5406;

    // 0x1410d912c: shr rcx, 0x3c
    rcx = t118;

    // 0x1410d9130: mov r9, r8
    r9 = v5406;

    // 0x1410d9133: shr r9, 0x20
    r9 = t119;

    // 0x1410d9137: shr r9, cl
    r9 = t120;

    // 0x1410d9144: xor rcx, rsi
    rcx = t121;

    // 0x1410d9147: mov r11, rcx
    r11 = v5437;

    // 0x1410d9151: xor r9, r8
    r9 = t122;

    // 0x1410d9154: imul r9, rdi
    r9 = t123;

    // 0x1410d9158: xor r9, rdx
    r9 = t124;

    // 0x1410d9165: xor rcx, r9
    rcx = t125;

    // 0x1410d9168: mov rbx, rcx
    rbx = v5477;

    // 0x1410d917c: mov rdi, r14
    rdi = v5215;

    // 0x1410d917f: mov r13, r14
    r13 = v5215;

    // 0x1410d9182: xor rdi, rsi
    rdi = t126;

    // 0x1410d9185: imul rdi, rsi
    rdi = t127;

    // 0x1410d9189: mov rcx, rdi
    rcx = v5510;

    // 0x1410d918c: shr rcx, 0x3c
    rcx = t128;

    // 0x1410d9190: mov r8, rdi
    r8 = v5510;

    // 0x1410d9193: shr r8, 0x20
    r8 = t129;

    // 0x1410d9197: shr r8, cl
    r8 = t130;

    // 0x1410d919a: xor r8, rdi
    r8 = t131;

    // 0x1410d919d: imul r8, rsi
    r8 = t132;

    // 0x1410d91a1: xor r8, rdx
    r8 = t133;

    // 0x1410d91ae: xor rcx, r8
    rcx = t134;

    // 0x1410d91b1: mov r15, rcx
    r15 = v5559;

    // 0x1410d91bb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2792;

    // 0x1410d91d3: add r8, r10
    r8 = t135;

    // 0x1410d91d6: imul r8, qword ptr [rbp - 0x28]
    r8 = t136;

    // 0x1410d91dd: mov r14, r12
    r14 = v5019;

    // 0x1410d91f1: sub r9, r8
    r9 = t137;

    // 0x1410d91f8: mov rcx, rbx
    rcx = v5484;

    // 0x1410d91fb: or rcx, r11
    rcx = t138;

    // 0x1410d9200: or rcx, r15
    rcx = t139;

    // 0x1410d9203: sete dil
    rdi = t140;

    // 0x1410d9207: mov r11, rdi
    r11 = v5671;

    // 0x1410d9214: mov r10, r13
    r10 = v5501;

    // 0x1410d9217: xor r10, rdi
    r10 = t141;

    // 0x1410d921a: imul r10, rdi
    r10 = t142;

    // 0x1410d921e: mov rcx, r10
    rcx = v5686;

    // 0x1410d9221: shr rcx, 0x3c
    rcx = t143;

    // 0x1410d9225: mov rbx, r10
    rbx = v5686;

    // 0x1410d9228: shr rbx, 0x20
    rbx = t144;

    // 0x1410d922c: shr rbx, cl
    rbx = t145;

    // 0x1410d9236: xor rbx, r10
    rbx = t146;

    // 0x1410d9239: imul rbx, rdi
    rbx = t147;

    // 0x1410d923d: xor rbx, rdx
    rbx = t148;

    // 0x1410d9244: add r9, r8
    r9 = v5608;

    // 0x1410d9247: mov rcx, rbx
    rcx = v5744;

    // 0x1410d924a: sub rcx, r9
    rcx = t149;

    // 0x1410d9257: add r13, rcx
    r13 = t150;

    // 0x1410d925e: add r13, r9
    r13 = v5762;

    // 0x1410d926b: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3463;

    // 0x1410d9272: mov r9, r15
    r9 = v5804;

    // 0x1410d927c: mov rcx, r9
    rcx = v5815;

    // 0x1410d9283: mov rdx, r9
    rdx = v5815;

    // 0x1410d929a: mov r10, r15
    r10 = v5804;

    // 0x1410d92a4: mov rcx, r10
    rcx = v5862;

    // 0x1410d92ab: mov r12, r10
    r12 = v5862;

    // 0x1410d92cd: mov r9, r15
    r9 = v5804;

    // 0x1410d92d7: mov rcx, r9
    rcx = v5924;

    // 0x1410d92de: mov r10, r9
    r10 = v5924;

    // 0x1410d9319: mov r9, r15
    r9 = v5804;

    // 0x1410d9323: mov rcx, r9
    rcx = v6007;

    // 0x1410d932a: mov r10, r9
    r10 = v6007;

    // 0x1410d934b: mov r10, qword ptr [rbp - 0x38]
    r10 = v4257;

    // 0x1410d9360: sub rbx, r13
    rbx = t151;

    // 0x1410d9363: add rbx, 0x60d81
    rbx = t152;

    // 0x1410d938a: mov r9, r15
    r9 = v5804;

    // 0x1410d9394: mov rcx, r9
    rcx = v6136;

    // 0x1410d939b: mov r8, r9
    r8 = v6136;

    // 0x1410d93a5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5198;

    // 0x1410d93c2: mov rsi, r8
    rsi = v6200;

    // 0x1410d93c5: sub rsi, r13
    rsi = t153;

    // 0x1410d93c8: sub rsi, rbx
    rsi = v6220;

    // 0x1410d93d5: mov rax, qword ptr [rbp - 0x88]
    rax = v3072;

    // 0x1410d93dc: mov r9, rax
    r9 = v6238;

    // 0x1410d93df: xor r9, rdx
    r9 = t154;

    // 0x1410d93e2: imul r9, rdx
    r9 = t155;

    // 0x1410d93e6: mov rcx, r9
    rcx = v6249;

    // 0x1410d93e9: shr rcx, 0x3c
    rcx = t156;

    // 0x1410d93ed: mov r12, r9
    r12 = v6249;

    // 0x1410d93f0: shr r12, 0x20
    r12 = t157;

    // 0x1410d93f4: shr r12, cl
    r12 = t158;

    // 0x1410d9401: add r11, rsi
    r11 = t159;

    // 0x1410d9404: xor r12, r9
    r12 = t160;

    // 0x1410d9407: imul r12, rdx
    r12 = t161;

    // 0x1410d9415: mov r9, rax
    r9 = v6238;

    // 0x1410d9418: xor r9, rsi
    r9 = t162;

    // 0x1410d941b: imul r9, rsi
    r9 = t163;

    // 0x1410d941f: mov rcx, r9
    rcx = v6310;

    // 0x1410d9422: shr rcx, 0x3c
    rcx = t164;

    // 0x1410d9426: mov rdx, r9
    rdx = v6310;

    // 0x1410d9429: shr rdx, 0x20
    rdx = t165;

    // 0x1410d942d: shr rdx, cl
    rdx = t166;

    // 0x1410d9430: xor rdx, r9
    rdx = t167;

    // 0x1410d9433: imul rdx, rsi
    rdx = t168;

    // 0x1410d9437: xor rdx, r12
    rdx = t169;

    // 0x1410d9444: mov r9, rax
    r9 = v6238;

    // 0x1410d9447: xor r9, rsi
    r9 = t170;

    // 0x1410d944a: imul r9, rsi
    r9 = t171;

    // 0x1410d944e: mov rcx, r9
    rcx = v6368;

    // 0x1410d9451: shr rcx, 0x3c
    rcx = t172;

    // 0x1410d9455: mov r10, r9
    r10 = v6368;

    // 0x1410d9458: shr r10, 0x20
    r10 = t173;

    // 0x1410d945c: shr r10, cl
    r10 = t174;

    // 0x1410d9469: xor rcx, rdx
    rcx = t175;

    // 0x1410d946c: xor r10, r9
    r10 = t176;

    // 0x1410d946f: imul r10, rsi
    r10 = t177;

    // 0x1410d9473: xor r10, r12
    r10 = t178;

    // 0x1410d9480: xor rsi, r10
    rsi = t179;

    // 0x1410d9483: or rsi, rcx
    rsi = t180;

    // 0x1410d9490: mov r9, rax
    r9 = v6238;

    // 0x1410d9493: xor r9, rdx
    r9 = t181;

    // 0x1410d9496: imul r9, rdx
    r9 = t182;

    // 0x1410d949a: mov rcx, r9
    rcx = v6451;

    // 0x1410d949d: shr rcx, 0x3c
    rcx = t183;

    // 0x1410d94a1: mov r10, r9
    r10 = v6451;

    // 0x1410d94a4: shr r10, 0x20
    r10 = t184;

    // 0x1410d94a8: shr r10, cl
    r10 = t185;

    // 0x1410d94ab: xor r10, r9
    r10 = t186;

    // 0x1410d94ae: imul r10, rdx
    r10 = t187;

    // 0x1410d94b2: xor r10, r12
    r10 = t188;

    // 0x1410d94bf: xor rcx, r10
    rcx = t189;

    // 0x1410d94c6: mov r10, qword ptr [rbp - 0x50]
    r10 = v2792;

    // 0x1410d94cd: mov r8, qword ptr [rbp - 0x30]
    r8 = v2811;

    // 0x1410d94d8: add r9, r13
    r9 = v5794;

    // 0x1410d94e5: sub r14, r9
    r14 = t190;

    // 0x1410d94f2: or rcx, rsi
    rcx = t191;

    // 0x1410d94f5: sete dil
    rdi = t192;

    // 0x1410d9503: xor rax, rdx
    rax = t193;

    // 0x1410d9506: imul rax, rdx
    rax = t194;

    // 0x1410d950a: mov rcx, rax
    rcx = v6575;

    // 0x1410d950d: shr rcx, 0x3c
    rcx = t195;

    // 0x1410d9511: mov rsi, rax
    rsi = v6575;

    // 0x1410d9514: shr rsi, 0x20
    rsi = t196;

    // 0x1410d9518: shr rsi, cl
    rsi = t197;

    // 0x1410d951e: xor rsi, rax
    rsi = t198;

    // 0x1410d9521: imul rsi, rdx
    rsi = t199;

    // 0x1410d9525: xor rsi, r12
    rsi = t200;

    // 0x1410d952c: sub rsi, r13
    rsi = t201;

    // 0x1410d952f: sub rsi, rbx
    rsi = v6640;

    // 0x1410d9532: sub rsi, r11
    rsi = v6648;

    // 0x1410d9535: sub rsi, r14
    rsi = v6656;

    // 0x1410d9542: add rdx, rsi
    rdx = t202;

    // 0x1410d9545: add r9, qword ptr [rbp - 0xd8]
    r9 = t203;

    // 0x1410d954c: add r9, r14
    r9 = v6682;

    // 0x1410d9559: add rax, r9
    rax = t204;

    // 0x1410d955c: mov rsi, rax
    rsi = v6700;

    // 0x1410d955f: mov r9, rdi
    r9 = v6604;

    // 0x1410d956f: mov r8, qword ptr [rbp - 0x10]
    r8 = v4835;

    // 0x1410d9573: mov rax, r8
    rax = v6733;

    // 0x1410d9579: add rsi, rdx
    rsi = v6708;

    // 0x1410d958d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3437;

    // 0x1410d9591: imul rsi, rcx
    rsi = t205;

    // 0x1410d9595: sub rcx, rax
    rcx = v6765;

    // 0x1410d9598: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5616;

    // 0x1410d959c: or rdi, qword ptr [rbp - 0x40]
    rdi = v6092;

    // 0x1410d95a0: mov r11, qword ptr [rbp - 0x38]
    r11 = v6171;

    // 0x1410d95a4: mov r10, r11
    r10 = v6788;

    // 0x1410d95a7: or r10, qword ptr [rbp - 0x48]
    r10 = v5715;

    // 0x1410d95ab: mov r14, qword ptr [rbp - 0x28]
    r14 = v3630;

    // 0x1410d95af: or r14, rdi
    r14 = v6799;

    // 0x1410d95b2: or r14, r10
    r14 = v6801;

    // 0x1410d95b5: mov r12, r10
    r12 = v6792;

    // 0x1410d95bc: imul rcx, r14
    rcx = t206;

    // 0x1410d95c0: sub rsi, rax
    rsi = v6767;

    // 0x1410d95c3: add rax, rcx
    rax = v6828;

    // 0x1410d95c6: sub rsi, rcx
    rsi = t207;

    // 0x1410d95c9: mov r10, r9
    r10 = v6710;

    // 0x1410d95cc: mov r13, r9
    r13 = v6710;

    // 0x1410d95d6: or r10, r15
    r10 = v6544;

    // 0x1410d95dd: add rsi, rax
    rsi = v6840;

    // 0x1410d95e0: or rdi, r15
    rdi = v6544;

    // 0x1410d95e3: mov rcx, r8
    rcx = v6733;

    // 0x1410d95e6: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3463;

    // 0x1410d95ed: or rcx, rbx
    rcx = v6899;

    // 0x1410d95f0: lea rax, [r8 + rbx]
    rax = v6899;

    // 0x1410d95f4: mov r9, rax
    r9 = v6908;

    // 0x1410d95fa: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3517;

    // 0x1410d9601: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3450;

    // 0x1410d9608: sub rdx, rcx
    rdx = t208;

    // 0x1410d960b: or rdi, r13
    rdi = v6858;

    // 0x1410d960e: or rdi, r12
    rdi = v6815;

    // 0x1410d9615: add rdx, rcx
    rdx = v6920;

    // 0x1410d961f: mov rdx, rbx
    rdx = v6899;

    // 0x1410d9632: mov r15, rbx
    r15 = v6899;

    // 0x1410d9639: mov r13, r8
    r13 = v6733;

    // 0x1410d9659: or r13, rax
    r13 = v7030;

    // 0x1410d965c: mov rax, rbx
    rax = v6899;

    // 0x1410d965f: sub rax, r13
    rax = v7067;

    // 0x1410d9662: imul rax, r14
    rax = t209;

    // 0x1410d9666: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4803;

    // 0x1410d966a: sub rcx, r13
    rcx = v7081;

    // 0x1410d966d: sub rcx, rax
    rcx = t210;

    // 0x1410d9670: add rax, r13
    rax = v7077;

    // 0x1410d9677: add rcx, rax
    rcx = v7099;

    // 0x1410d967e: mov rax, qword ptr [rbp - 0xa0]
    rax = v3476;

    // 0x1410d9685: sub r8, rax
    r8 = t211;

    // 0x1410d968c: add r8, rax
    r8 = v7130;

    // 0x1410d969d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3806;

    // 0x1410d96a4: imul rcx, r15
    rcx = t212;

    // 0x1410d96a8: add rcx, qword ptr [rbp - 0x120]
    rcx = t213;

    // 0x1410d96b2: mov rax, qword ptr [rbp - 0x88]
    rax = v3072;

    // 0x1410d96b9: imul r15, rax
    r15 = t214;

    // 0x1410d96bd: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3827;

    // 0x1410d96c4: add rax, rdx
    rax = t215;

    // 0x1410d96c7: add r15, rdx
    r15 = t216;

    // 0x1410d96ca: mov r12, qword ptr [rbp - 0x48]
    r12 = v5715;

    // 0x1410d96ce: mov r9, r12
    r9 = v7210;

    // 0x1410d96d1: or r9, qword ptr [rbp - 0x18]
    r9 = v5616;

    // 0x1410d96d9: add rcx, rax
    rcx = v7171;

    // 0x1410d96dc: sub r15, rax
    r15 = v7202;

    // 0x1410d96df: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3848;

    // 0x1410d96e6: sub rbx, rax
    rbx = v7241;

    // 0x1410d96e9: mov r14, r11
    r14 = v6788;

    // 0x1410d96ec: mov r8, qword ptr [rbp - 0x40]
    r8 = v6092;

    // 0x1410d96f0: or r14, r8
    r14 = v7253;

    // 0x1410d96f7: add rcx, r15
    rcx = v7225;

    // 0x1410d96fa: sub rbx, r15
    rbx = v7243;

    // 0x1410d9701: add rbx, rcx
    rbx = v7266;

    // 0x1410d9704: mov rcx, r13
    rcx = v7060;

    // 0x1410d9728: add rcx, r13
    rcx = v7060;

    // 0x1410d972b: sub rdx, r13
    rdx = v7302;

    // 0x1410d9731: mov r15, qword ptr [rbp - 0x138]
    r15 = v3491;

    // 0x1410d9738: imul rax, r15
    rax = t217;

    // 0x1410d973c: add r15, rdx
    r15 = v7335;

    // 0x1410d973f: add rax, rdx
    rax = v7337;

    // 0x1410d9746: add rcx, r9
    rcx = v7357;

    // 0x1410d9749: sub rax, r9
    rax = v7349;

    // 0x1410d974c: sub r15, r9
    r15 = v7341;

    // 0x1410d9753: add rcx, rax
    rcx = v7385;

    // 0x1410d9756: sub r15, rax
    r15 = v7377;

    // 0x1410d975d: add r15, rcx
    r15 = v7389;

    // 0x1410d9760: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5559;

    // 0x1410d9767: or rcx, qword ptr [rbp - 0x100]
    rcx = t218;

    // 0x1410d976e: mov r11, qword ptr [rbp - 0x50]
    r11 = v2792;

    // 0x1410d977c: or rcx, qword ptr [rbp - 0x108]
    rcx = t219;

    // 0x1410d9783: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x1410d978a: mov r13, qword ptr [rbp - 0xe8]
    r13 = v6744;

    // 0x1410d9798: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6950;

    // 0x1410d97a3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7111;

    // 0x1410d97ab: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7144;

    // 0x1410d97c1: mov r15, rcx
    r15 = v7448;

    // 0x1410d97c4: setne cl
    rcx = t220;

    // 0x1410d97c7: or cl, dl
    rcx = t221;

    // 0x1410d97c9: and cl, al
    rcx = t222;

    // 0x1410d97cb: movzx eax, cl
    rax = t223;

    // 0x1410d97ce: or rax, r14
    rax = v7555;

    // 0x1410d97db: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3504;

    // 0x1410d97e6: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4961;

    // 0x1410d97ea: sub rdx, rsi
    rdx = t224;

    // 0x1410d97ed: imul rdx, rax
    rdx = t225;

    // 0x1410d97f1: sub rcx, rsi
    rcx = t224;

    // 0x1410d97f4: sub rcx, rdx
    rcx = t226;

    // 0x1410d97fb: add rcx, rdx
    rcx = v7582;

    // 0x1410d97fe: add rcx, rsi
    rcx = t227;

    // 0x1410d9808: mov rax, qword ptr [rbp - 0x110]
    rax = v4818;

    // 0x1410d980f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3517;

    // 0x1410d9816: sub rax, rcx
    rax = t228;

    // 0x1410d981d: add rax, rcx
    rax = v7635;

    // 0x1410d9827: mov rax, qword ptr [rbp - 0x140]
    rax = v3776;

    // 0x1410d982e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3530;

    // 0x1410d9835: sub rax, rcx
    rax = t229;

    // 0x1410d983c: add rax, rcx
    rax = v7670;

    // 0x1410d9846: mov rax, qword ptr [rbp - 0x148]
    rax = v3761;

    // 0x1410d984d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3543;

    // 0x1410d9854: sub rax, rcx
    rax = t230;

    // 0x1410d985b: add rax, rcx
    rax = v7705;

    // 0x1410d9865: mov rax, qword ptr [rbp - 0x158]
    rax = v3556;

    // 0x1410d986c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3791;

    // 0x1410d9873: sub rcx, rax
    rcx = t231;

    // 0x1410d987a: add rcx, rax
    rcx = v7738;

    // 0x1410d9884: mov rax, qword ptr [rbp - 0x160]
    rax = v3569;

    // 0x1410d988b: mov r9, qword ptr [rbp - 0x78]
    r9 = v4850;

    // 0x1410d988f: sub rax, r9
    rax = v7773;

    // 0x1410d9896: add rax, r9
    rax = v7775;

    // 0x1410d98a0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5266;

    // 0x1410d98a4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5744;

    // 0x1410d98a8: sub rdx, rcx
    rdx = t232;

    // 0x1410d98b5: add rax, rdx
    rax = t233;

    // 0x1410d98bc: add rax, rcx
    rax = v7808;

    // 0x1410d98c9: sub rcx, rax
    rcx = t234;

    // 0x1410d98d0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6200;

    // 0x1410d98d4: sub rdx, rax
    rdx = t235;

    // 0x1410d98d7: sub rdx, rcx
    rdx = v7858;

    // 0x1410d98da: mov rsi, rdx
    rsi = v7866;

    // 0x1410d98e7: add rdx, rsi
    rdx = t236;

    // 0x1410d98ef: sub r9, rax
    r9 = t237;

    // 0x1410d98f2: sub r9, rcx
    r9 = v7890;

    // 0x1410d98f5: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3424;

    // 0x1410d98fc: sub r9, rdx
    r9 = v7898;

    // 0x1410d98ff: sub r9, rdi
    r9 = t238;

    // 0x1410d990c: add rsi, r9
    rsi = t239;

    // 0x1410d990f: add rax, rdi
    rax = t240;

    // 0x1410d9912: add rax, rcx
    rax = v7934;

    // 0x1410d9915: add rax, rdx
    rax = v7942;

    // 0x1410d9922: add rcx, rax
    rcx = t241;

    // 0x1410d9929: add rcx, rsi
    rcx = v7960;

    // 0x1410d995e: add rax, qword ptr [rbp - 0x30]
    rax = t242;

    // 0x1410d996a: mov r9, qword ptr [rbp - 0x98]
    r9 = v3478;

    // 0x1410d9981: add rcx, rax
    rcx = v8047;

    // 0x1410d998b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3630;

    // 0x1410d998f: mov rax, rsi
    rax = v8074;

    // 0x1410d999c: imul rsi, rcx
    rsi = t243;

    // 0x1410d99aa: add rcx, rsi
    rcx = t244;

    // 0x1410d99b2: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6792;

    // 0x1410d99b6: or rdi, r8
    rdi = v7253;

    // 0x1410d99c3: imul rax, rdx
    rax = t245;

    // 0x1410d99c7: sub rsi, rcx
    rsi = v8080;

    // 0x1410d99ca: add rdx, rsi
    rdx = t246;

    // 0x1410d99d1: sub rsi, rdx
    rsi = v8113;

    // 0x1410d99d4: mov rdi, rsi
    rdi = v8133;

    // 0x1410d99e1: add rsi, rdi
    rsi = t247;

    // 0x1410d99e8: add rax, r9
    rax = t248;

    // 0x1410d99eb: add rax, rcx
    rax = v8157;

    // 0x1410d99ee: add rax, rdx
    rax = v8165;

    // 0x1410d99f1: add rax, rsi
    rax = v8173;

    // 0x1410d99fe: add rcx, rax
    rcx = t249;

    // 0x1410d9a01: add rcx, r13
    rcx = t250;

    // 0x1410d9a04: mov r12, r15
    r12 = v7535;

    // 0x1410d9a0e: pop rbp
    rbp = v2057;

    // 0x1403d7a0c: mov rsp, r12
    rsp = v8207;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6882;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7474;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7487;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7500;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7286;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7409;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7614;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7649;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7684;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7719;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7754;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7789;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8241;

    // 0x14014ff7b: mov rax, rcx
    rax = v8235;

    // 0x14014ff88: mov r10, rsi
    r10 = v8369;

    // 0x14014ff8b: imul r10, r8
    r10 = t251;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8377;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t252;

    // 0x14014ff96: mov rcx, r10
    rcx = v8377;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t253;

    // 0x14014ff9d: shr rbx, cl
    rbx = t254;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8291;

    // 0x14014ffa3: xor rbx, r10
    rbx = t255;

    // 0x14014ffa6: imul rbx, r8
    rbx = t256;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t257;

    // 0x14014ffad: shl rax, 0x30
    rax = t258;

    // 0x14014ffb1: or rax, r9
    rax = v8426;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t259;

    // 0x14014ffc9: neg rcx
    rcx = t260;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t261;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t262;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t263;

    // 0x14014fff8: imul rdx, rbx
    rdx = t264;

    // 0x140150003: sub r9, rdx
    r9 = t265;

    // 0x140150006: mov rdx, rax
    rdx = v8433;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee77 = t273;
    *(uint8_t*)0x7fff001fee76 = t274;
    *(uint8_t*)0x7fff001fee75 = t275;
    *(uint8_t*)0x7fff001fee74 = t276;
    *(uint8_t*)0x7fff001fee73 = t277;
    *(uint8_t*)0x7fff001fee72 = t278;
    *(uint8_t*)0x7fff001fee71 = t279;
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
    *(uint8_t*)0x7fff001fee97 = t280;
    *(uint8_t*)0x7fff001fee96 = t281;
    *(uint8_t*)0x7fff001fee95 = t282;
    *(uint8_t*)0x7fff001fee94 = t283;
    *(uint8_t*)0x7fff001fee93 = t284;
    *(uint8_t*)0x7fff001fee92 = t285;
    *(uint8_t*)0x7fff001fee91 = t286;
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
    *(uint8_t*)0x7fff001feecf = t287;
    *(uint8_t*)0x7fff001feece = t288;
    *(uint8_t*)0x7fff001feecd = t289;
    *(uint8_t*)0x7fff001feecc = t290;
    *(uint8_t*)0x7fff001feecb = t291;
    *(uint8_t*)0x7fff001feeca = t292;
    *(uint8_t*)0x7fff001feec9 = t293;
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
    *(uint8_t*)0x7fff001fee27 = t294;
    *(uint8_t*)0x7fff001fee26 = t295;
    *(uint8_t*)0x7fff001fee25 = t296;
    *(uint8_t*)0x7fff001fee24 = t297;
    *(uint8_t*)0x7fff001fee23 = t298;
    *(uint8_t*)0x7fff001fee22 = t299;
    *(uint8_t*)0x7fff001fee21 = t300;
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
    *(uint8_t*)0x7fff001fef2f = t301;
    *(uint8_t*)0x7fff001fef2e = t302;
    *(uint8_t*)0x7fff001fef2d = t303;
    *(uint8_t*)0x7fff001fef2c = t304;
    *(uint8_t*)0x7fff001fef2b = t305;
    *(uint8_t*)0x7fff001fef2a = t306;
    *(uint8_t*)0x7fff001fef29 = t307;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t308;
    *(uint8_t*)0x7fff001fef3e = t309;
    *(uint8_t*)0x7fff001fef3d = t310;
    *(uint8_t*)0x7fff001fef3c = t311;
    *(uint8_t*)0x7fff001fef3b = t312;
    *(uint8_t*)0x7fff001fef3a = t313;
    *(uint8_t*)0x7fff001fef39 = t314;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t315;
    *(uint8_t*)0x7fff001fef46 = t316;
    *(uint8_t*)0x7fff001fef45 = t317;
    *(uint8_t*)0x7fff001fef44 = t318;
    *(uint8_t*)0x7fff001fef43 = t319;
    *(uint8_t*)0x7fff001fef42 = t320;
    *(uint8_t*)0x7fff001fef41 = t321;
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
    *(uint8_t*)0x7fff001fef67 = t322;
    *(uint8_t*)0x7fff001fef66 = t323;
    *(uint8_t*)0x7fff001fef65 = t324;
    *(uint8_t*)0x7fff001fef64 = t325;
    *(uint8_t*)0x7fff001fef63 = t326;
    *(uint8_t*)0x7fff001fef62 = t327;
    *(uint8_t*)0x7fff001fef61 = t328;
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
    *(uint8_t*)0x7fff001fef97 = t329;
    *(uint8_t*)0x7fff001fef96 = t330;
    *(uint8_t*)0x7fff001fef95 = t331;
    *(uint8_t*)0x7fff001fef94 = t332;
    *(uint8_t*)0x7fff001fef93 = t333;
    *(uint8_t*)0x7fff001fef92 = t334;
    *(uint8_t*)0x7fff001fef91 = t335;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t336;
    *(uint8_t*)0x7fff001fef9e = t337;
    *(uint8_t*)0x7fff001fef9d = t338;
    *(uint8_t*)0x7fff001fef9c = t339;
    *(uint8_t*)0x7fff001fef9b = t340;
    *(uint8_t*)0x7fff001fef9a = t341;
    *(uint8_t*)0x7fff001fef99 = t342;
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
    *(uint8_t*)0x7fff001fefb7 = t343;
    *(uint8_t*)0x7fff001fefb6 = t344;
    *(uint8_t*)0x7fff001fefb5 = t345;
    *(uint8_t*)0x7fff001fefb4 = t346;
    *(uint8_t*)0x7fff001fefb3 = t347;
    *(uint8_t*)0x7fff001fefb2 = t348;
    *(uint8_t*)0x7fff001fefb1 = t349;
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

    // 0x1404429f9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140192277: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140192288: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410d88db: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410d88fb: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x42278b7f0dc13c2a;

    // 0x1410d890a: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1410d8911: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v2813;

    // 0x1410d8956: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2885;

    // 0x1410d8977: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2923;

    // 0x1410d8998: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2961;

    // 0x1410d89b9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2999;

    // 0x1410d8a64: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t350;
    *(uint8_t*)0x7fff001fedae = t351;
    *(uint8_t*)0x7fff001fedad = t352;
    *(uint8_t*)0x7fff001fedac = t353;
    *(uint8_t*)0x7fff001fedab = t354;
    *(uint8_t*)0x7fff001fedaa = t355;
    *(uint8_t*)0x7fff001feda9 = t356;
    *(uint64_t*)0x7fff001feda8 = v3072;

    // 0x1410d8a9a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t357;
    *(uint8_t*)0x7fff001fedee = t358;
    *(uint8_t*)0x7fff001feded = t359;
    *(uint8_t*)0x7fff001fedec = t360;
    *(uint8_t*)0x7fff001fedeb = t361;
    *(uint8_t*)0x7fff001fedea = t362;
    *(uint8_t*)0x7fff001fede9 = t363;
    *(uint64_t*)0x7fff001fede8 = v3161;

    // 0x1410d8aae: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2811;

    // 0x1410d8abe: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3298;

    // 0x1410d8aca: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3315;

    // 0x1410d8ad6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3332;

    // 0x1410d8ae2: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3351;

    // 0x1410d8b1d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xc6;
    *(uint8_t*)0x7fff001fed5e = 0x14;
    *(uint8_t*)0x7fff001fed5d = 0x7b;
    *(uint8_t*)0x7fff001fed5c = 0x8d;
    *(uint8_t*)0x7fff001fed5b = 0xc0;
    *(uint8_t*)0x7fff001fed5a = 0x70;
    *(uint8_t*)0x7fff001fed59 = 0x6;
    *(uint64_t*)0x7fff001fed58 = v3424;

    // 0x1410d8b28: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t364;
    *(uint8_t*)0x7fff001fedb6 = t365;
    *(uint8_t*)0x7fff001fedb5 = t366;
    *(uint8_t*)0x7fff001fedb4 = t367;
    *(uint8_t*)0x7fff001fedb3 = t368;
    *(uint8_t*)0x7fff001fedb2 = t369;
    *(uint8_t*)0x7fff001fedb1 = t370;
    *(uint64_t*)0x7fff001fedb0 = v3437;

    // 0x1410d8b30: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t371;
    *(uint8_t*)0x7fff001feda6 = t372;
    *(uint8_t*)0x7fff001feda5 = t373;
    *(uint8_t*)0x7fff001feda4 = t374;
    *(uint8_t*)0x7fff001feda3 = t375;
    *(uint8_t*)0x7fff001feda2 = t376;
    *(uint8_t*)0x7fff001feda1 = t377;
    *(uint64_t*)0x7fff001feda0 = v3450;

    // 0x1410d8b3b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v3463;

    // 0x1410d8b4d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3478;

    // 0x1410d8b5b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t378;
    *(uint8_t*)0x7fff001fecfe = t379;
    *(uint8_t*)0x7fff001fecfd = t380;
    *(uint8_t*)0x7fff001fecfc = t381;
    *(uint8_t*)0x7fff001fecfb = t382;
    *(uint8_t*)0x7fff001fecfa = t383;
    *(uint8_t*)0x7fff001fecf9 = t384;
    *(uint64_t*)0x7fff001fecf8 = v3491;

    // 0x1410d8b69: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3504;

    // 0x1410d8b77: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t385;
    *(uint8_t*)0x7fff001fed66 = t386;
    *(uint8_t*)0x7fff001fed65 = t387;
    *(uint8_t*)0x7fff001fed64 = t388;
    *(uint8_t*)0x7fff001fed63 = t389;
    *(uint8_t*)0x7fff001fed62 = t390;
    *(uint8_t*)0x7fff001fed61 = t391;
    *(uint64_t*)0x7fff001fed60 = v3517;

    // 0x1410d8b85: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t392;
    *(uint8_t*)0x7fff001fed6e = t393;
    *(uint8_t*)0x7fff001fed6d = t394;
    *(uint8_t*)0x7fff001fed6c = t395;
    *(uint8_t*)0x7fff001fed6b = t396;
    *(uint8_t*)0x7fff001fed6a = t397;
    *(uint8_t*)0x7fff001fed69 = t398;
    *(uint64_t*)0x7fff001fed68 = v3530;

    // 0x1410d8b93: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t399;
    *(uint8_t*)0x7fff001fed86 = t400;
    *(uint8_t*)0x7fff001fed85 = t401;
    *(uint8_t*)0x7fff001fed84 = t402;
    *(uint8_t*)0x7fff001fed83 = t403;
    *(uint8_t*)0x7fff001fed82 = t404;
    *(uint8_t*)0x7fff001fed81 = t405;
    *(uint64_t*)0x7fff001fed80 = v3543;

    // 0x1410d8ba1: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t406;
    *(uint8_t*)0x7fff001fecde = t407;
    *(uint8_t*)0x7fff001fecdd = t408;
    *(uint8_t*)0x7fff001fecdc = t409;
    *(uint8_t*)0x7fff001fecdb = t410;
    *(uint8_t*)0x7fff001fecda = t411;
    *(uint8_t*)0x7fff001fecd9 = t412;
    *(uint64_t*)0x7fff001fecd8 = v3556;

    // 0x1410d8baf: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t413;
    *(uint8_t*)0x7fff001fecd6 = t414;
    *(uint8_t*)0x7fff001fecd5 = t415;
    *(uint8_t*)0x7fff001fecd4 = t416;
    *(uint8_t*)0x7fff001fecd3 = t417;
    *(uint8_t*)0x7fff001fecd2 = t418;
    *(uint8_t*)0x7fff001fecd1 = t419;
    *(uint64_t*)0x7fff001fecd0 = v3569;

    // 0x1410d8bc1: mov qword ptr [r10 + r12], rcx
    *(uint8_t*)0x7fff001fed57 = 0x3d;
    *(uint8_t*)0x7fff001fed56 = 0x60;
    *(uint8_t*)0x7fff001fed55 = 0x31;
    *(uint8_t*)0x7fff001fed54 = 0x7;
    *(uint8_t*)0x7fff001fed53 = 0xa4;
    *(uint8_t*)0x7fff001fed52 = 0xdb;
    *(uint8_t*)0x7fff001fed51 = 0x37;
    *(uint64_t*)0x7fff001fed50 = v3584;

    // 0x1410d8bd9: cmp r15, rcx
    *(bytes<0>*)<sym> = t420;

    // 0x1410d8be4: and ecx, ebx
    *(bytes<0>*)<sym> = t421;

    // 0x1410d8be9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t422;
    *(uint8_t*)0x7fff001fee0e = t423;
    *(uint8_t*)0x7fff001fee0d = t424;
    *(uint8_t*)0x7fff001fee0c = t425;
    *(uint8_t*)0x7fff001fee0b = t426;
    *(uint8_t*)0x7fff001fee0a = t427;
    *(uint8_t*)0x7fff001fee09 = t428;
    *(uint64_t*)0x7fff001fee08 = v3630;

    // 0x1410d8bf7: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t429;
    *(uint8_t*)0x7fff001fed96 = t430;
    *(uint8_t*)0x7fff001fed95 = t431;
    *(uint8_t*)0x7fff001fed94 = t432;
    *(uint8_t*)0x7fff001fed93 = t433;
    *(uint8_t*)0x7fff001fed92 = t434;
    *(uint8_t*)0x7fff001fed91 = t435;
    *(uint64_t*)0x7fff001fed90 = v3476;

    // 0x1410d8c12: cmp rdi, rcx
    *(bytes<0>*)<sym> = t436;

    // 0x1410d8c15: adc ebx, 0
    *(bytes<0>*)<sym> = t437;

    // 0x1410d8c1f: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t438;
    *(uint8_t*)0x7fff001fed16 = t439;
    *(uint8_t*)0x7fff001fed15 = t440;
    *(uint8_t*)0x7fff001fed14 = t441;
    *(uint8_t*)0x7fff001fed13 = t442;
    *(uint8_t*)0x7fff001fed12 = t443;
    *(uint8_t*)0x7fff001fed11 = t444;
    *(uint64_t*)0x7fff001fed10 = v3714;

    // 0x1410d8c4b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x3d;
    *(uint8_t*)0x7fff001fecee = 0x60;
    *(uint8_t*)0x7fff001feced = 0x31;
    *(uint8_t*)0x7fff001fecec = 0x7;
    *(uint8_t*)0x7fff001feceb = 0xa4;
    *(uint8_t*)0x7fff001fecea = 0xdb;
    *(uint8_t*)0x7fff001fece9 = 0x37;
    *(uint64_t*)0x7fff001fece8 = v3761;

    // 0x1410d8c5a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x3d;
    *(uint8_t*)0x7fff001fecf6 = 0x60;
    *(uint8_t*)0x7fff001fecf5 = 0x31;
    *(uint8_t*)0x7fff001fecf4 = 0x7;
    *(uint8_t*)0x7fff001fecf3 = 0xa4;
    *(uint8_t*)0x7fff001fecf2 = 0xdb;
    *(uint8_t*)0x7fff001fecf1 = 0x37;
    *(uint64_t*)0x7fff001fecf0 = v3776;

    // 0x1410d8c69: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x3d;
    *(uint8_t*)0x7fff001fece6 = 0x60;
    *(uint8_t*)0x7fff001fece5 = 0x31;
    *(uint8_t*)0x7fff001fece4 = 0x7;
    *(uint8_t*)0x7fff001fece3 = 0xa4;
    *(uint8_t*)0x7fff001fece2 = 0xdb;
    *(uint8_t*)0x7fff001fece1 = 0x37;
    *(uint64_t*)0x7fff001fece0 = v3791;

    // 0x1410d8c77: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t445;
    *(uint8_t*)0x7fff001fed1e = t446;
    *(uint8_t*)0x7fff001fed1d = t447;
    *(uint8_t*)0x7fff001fed1c = t448;
    *(uint8_t*)0x7fff001fed1b = t449;
    *(uint8_t*)0x7fff001fed1a = t450;
    *(uint8_t*)0x7fff001fed19 = t451;
    *(uint64_t*)0x7fff001fed18 = v3806;

    // 0x1410d8c8f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t452;
    *(uint8_t*)0x7fff001fed0e = t453;
    *(uint8_t*)0x7fff001fed0d = t454;
    *(uint8_t*)0x7fff001fed0c = t455;
    *(uint8_t*)0x7fff001fed0b = t456;
    *(uint8_t*)0x7fff001fed0a = t457;
    *(uint8_t*)0x7fff001fed09 = t458;
    *(uint64_t*)0x7fff001fed08 = v3827;

    // 0x1410d8c9d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t459;
    *(uint8_t*)0x7fff001fed06 = t460;
    *(uint8_t*)0x7fff001fed05 = t461;
    *(uint8_t*)0x7fff001fed04 = t462;
    *(uint8_t*)0x7fff001fed03 = t463;
    *(uint8_t*)0x7fff001fed02 = t464;
    *(uint8_t*)0x7fff001fed01 = t465;
    *(uint64_t*)0x7fff001fed00 = v3848;

    // 0x1410d8cac: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3869;

    // 0x1410d8cc7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xa2a5bff496b1cc0f;

    // 0x1410d8cca: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1410d8cda: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xa2a5bff496b1cc10;

    // 0x1410d8d44: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4041;

    // 0x1410d8d75: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3964;

    // 0x1410d8dd5: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x75bfad3383a40b33;

    // 0x1410d8de8: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x75bfad3383a40b34;

    // 0x1410d8dee: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x3a;
    *(uint8_t*)0x7fff001fede6 = 0xe;
    *(uint8_t*)0x7fff001fede5 = 0x12;
    *(uint8_t*)0x7fff001fede4 = 0xb0;
    *(uint8_t*)0x7fff001fede3 = 0xcc;
    *(uint8_t*)0x7fff001fede2 = 0xfb;
    *(uint8_t*)0x7fff001fede1 = 0x90;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1410d8df9: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4257;

    // 0x1410d8e54: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4374;

    // 0x1410d8e86: lea r8d, [r12 + rcx]
    *(bytes<0>*)<sym> = t466;

    // 0x1410d8eb6: and ecx, r11d
    *(bytes<0>*)<sym> = t467;

    // 0x1410d8eb9: and r8d, r11d
    *(bytes<0>*)<sym> = t467;

    // 0x1410d8ed2: add edi, r9d
    *(bytes<0>*)<sym> = t468;

    // 0x1410d8ed7: cmp r15d, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x1410d8ee1: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410d8ee8: add edi, esi
    *(bytes<0>*)<sym> = t470;

    // 0x1410d8eec: and ecx, r11d
    *(bytes<0>*)<sym> = t471;

    // 0x1410d8ef4: and r11d, edi
    *(bytes<0>*)<sym> = t472;

    // 0x1410d8f23: cmp ebx, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x1410d8f28: add r9d, esi
    *(bytes<0>*)<sym> = t474;

    // 0x1410d8f2d: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t475;

    // 0x1410d8f37: and ebx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x1410d8f39: or ebx, eax
    *(bytes<0>*)<sym> = t477;

    // 0x1410d8f3d: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410d8f4f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4803;

    // 0x1410d8f5b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x3d;
    *(uint8_t*)0x7fff001fed26 = 0x60;
    *(uint8_t*)0x7fff001fed25 = 0x31;
    *(uint8_t*)0x7fff001fed24 = 0x7;
    *(uint8_t*)0x7fff001fed23 = 0xa4;
    *(uint8_t*)0x7fff001fed22 = 0xdb;
    *(uint8_t*)0x7fff001fed21 = 0x37;
    *(uint64_t*)0x7fff001fed20 = v4818;

    // 0x1410d8f74: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4835;

    // 0x1410d8f86: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4850;

    // 0x1410d8f94: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410d8fa5: add r13d, edi
    *(bytes<0>*)<sym> = t478;

    // 0x1410d8fa8: add r13d, ebx
    *(bytes<0>*)<sym> = t479;

    // 0x1410d8fc2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t480;
    *(uint8_t*)0x7fff001fedc6 = t481;
    *(uint8_t*)0x7fff001fedc5 = t482;
    *(uint8_t*)0x7fff001fedc4 = t483;
    *(uint8_t*)0x7fff001fedc3 = t484;
    *(uint8_t*)0x7fff001fedc2 = t485;
    *(uint8_t*)0x7fff001fedc1 = t486;
    *(uint64_t*)0x7fff001fedc0 = v4961;

    // 0x1410d9006: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5025;

    // 0x1410d9016: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t487;

    // 0x1410d9019: and ecx, 0xffffff
    *(bytes<0>*)<sym> = t488;

    // 0x1410d902b: cmp ecx, eax
    *(bytes<0>*)<sym> = t489;

    // 0x1410d9031: add edx, esi
    *(bytes<0>*)<sym> = t490;

    // 0x1410d9046: test edx, 0xffffff
    *(bytes<0>*)<sym> = t491;

    // 0x1410d9050: and edi, esi
    *(bytes<0>*)<sym> = t492;

    // 0x1410d9052: add edi, eax
    *(bytes<0>*)<sym> = t493;

    // 0x1410d9078: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t494;
    *(uint8_t*)0x7fff001fedde = t495;
    *(uint8_t*)0x7fff001feddd = t496;
    *(uint8_t*)0x7fff001feddc = t497;
    *(uint8_t*)0x7fff001feddb = t498;
    *(uint8_t*)0x7fff001fedda = t499;
    *(uint8_t*)0x7fff001fedd9 = t500;
    *(uint64_t*)0x7fff001fedd8 = v5198;

    // 0x1410d90b6: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t501;
    *(uint8_t*)0x7fff001fedce = t502;
    *(uint8_t*)0x7fff001fedcd = t503;
    *(uint8_t*)0x7fff001fedcc = t504;
    *(uint8_t*)0x7fff001fedcb = t505;
    *(uint8_t*)0x7fff001fedca = t506;
    *(uint8_t*)0x7fff001fedc9 = t507;
    *(uint64_t*)0x7fff001fedc8 = v5266;

    // 0x1410d914a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t508;
    *(uint8_t*)0x7fff001fed36 = t509;
    *(uint8_t*)0x7fff001fed35 = t510;
    *(uint8_t*)0x7fff001fed34 = t511;
    *(uint8_t*)0x7fff001fed33 = t512;
    *(uint8_t*)0x7fff001fed32 = t513;
    *(uint8_t*)0x7fff001fed31 = t514;
    *(uint64_t*)0x7fff001fed30 = v5437;

    // 0x1410d916b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t515;
    *(uint8_t*)0x7fff001fed2e = t516;
    *(uint8_t*)0x7fff001fed2d = t517;
    *(uint8_t*)0x7fff001fed2c = t518;
    *(uint8_t*)0x7fff001fed2b = t519;
    *(uint8_t*)0x7fff001fed2a = t520;
    *(uint8_t*)0x7fff001fed29 = t521;
    *(uint64_t*)0x7fff001fed28 = v5477;

    // 0x1410d91b4: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t522;
    *(uint8_t*)0x7fff001fed3e = t523;
    *(uint8_t*)0x7fff001fed3d = t524;
    *(uint8_t*)0x7fff001fed3c = t525;
    *(uint8_t*)0x7fff001fed3b = t526;
    *(uint8_t*)0x7fff001fed3a = t527;
    *(uint8_t*)0x7fff001fed39 = t528;
    *(uint64_t*)0x7fff001fed38 = v5559;

    // 0x1410d91e3: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5616;

    // 0x1410d9232: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5715;

    // 0x1410d9240: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t529;
    *(uint8_t*)0x7fff001fedd6 = t530;
    *(uint8_t*)0x7fff001fedd5 = t531;
    *(uint8_t*)0x7fff001fedd4 = t532;
    *(uint8_t*)0x7fff001fedd3 = t533;
    *(uint8_t*)0x7fff001fedd2 = t534;
    *(uint8_t*)0x7fff001fedd1 = t535;
    *(uint64_t*)0x7fff001fedd0 = v5744;

    // 0x1410d936e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6092;

    // 0x1410d93b0: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6171;

    // 0x1410d93be: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xaa;
    *(uint8_t*)0x7fff001fedde = 0x7e;
    *(uint8_t*)0x7fff001feddd = 0x8;
    *(uint8_t*)0x7fff001feddc = 0x1a;
    *(uint8_t*)0x7fff001feddb = 0x5a;
    *(uint8_t*)0x7fff001fedda = 0x96;
    *(uint8_t*)0x7fff001fedd9 = 0x68;
    *(uint64_t*)0x7fff001fedd8 = v6200;

    // 0x1410d9528: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t536;
    *(uint8_t*)0x7fff001fee06 = t537;
    *(uint8_t*)0x7fff001fee05 = t538;
    *(uint8_t*)0x7fff001fee04 = t539;
    *(uint8_t*)0x7fff001fee03 = t540;
    *(uint8_t*)0x7fff001fee02 = t541;
    *(uint8_t*)0x7fff001fee01 = t542;
    *(uint64_t*)0x7fff001fee00 = v6622;

    // 0x1410d957c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t543;
    *(uint8_t*)0x7fff001fed4e = t544;
    *(uint8_t*)0x7fff001fed4d = t545;
    *(uint8_t*)0x7fff001fed4c = t546;
    *(uint8_t*)0x7fff001fed4b = t547;
    *(uint8_t*)0x7fff001fed4a = t548;
    *(uint8_t*)0x7fff001fed49 = t549;
    *(uint64_t*)0x7fff001fed48 = v6744;

    // 0x1410d95b8: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6792;

    // 0x1410d95cf: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6710;

    // 0x1410d9618: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t550;
    *(uint8_t*)0x7fff001feda6 = t551;
    *(uint8_t*)0x7fff001feda5 = t552;
    *(uint8_t*)0x7fff001feda4 = t553;
    *(uint8_t*)0x7fff001feda3 = t554;
    *(uint8_t*)0x7fff001feda2 = t555;
    *(uint8_t*)0x7fff001feda1 = t556;
    *(uint64_t*)0x7fff001feda0 = v6950;

    // 0x1410d9646: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410d964f: cmp r9, rax
    *(bytes<0>*)<sym> = v6980;

    // 0x1410d967a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t557;
    *(uint8_t*)0x7fff001fee16 = t558;
    *(uint8_t*)0x7fff001fee15 = t559;
    *(uint8_t*)0x7fff001fee14 = t560;
    *(uint8_t*)0x7fff001fee13 = t561;
    *(uint8_t*)0x7fff001fee12 = t562;
    *(uint8_t*)0x7fff001fee11 = t563;
    *(uint64_t*)0x7fff001fee10 = v7111;

    // 0x1410d968f: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t564;
    *(uint8_t*)0x7fff001fee26 = t565;
    *(uint8_t*)0x7fff001fee25 = t566;
    *(uint8_t*)0x7fff001fee24 = t567;
    *(uint8_t*)0x7fff001fee23 = t568;
    *(uint8_t*)0x7fff001fee22 = t569;
    *(uint8_t*)0x7fff001fee21 = t570;
    *(uint64_t*)0x7fff001fee20 = v7144;

    // 0x1410d9791: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = t571;
    *(uint8_t*)0x7fff001fee46 = t572;
    *(uint8_t*)0x7fff001fee45 = t573;
    *(uint8_t*)0x7fff001fee44 = t574;
    *(uint8_t*)0x7fff001fee43 = t575;
    *(uint8_t*)0x7fff001fee42 = t576;
    *(uint8_t*)0x7fff001fee41 = t577;
    *(uint64_t*)0x7fff001fee40 = v7450;

    // 0x1410d9794: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t578;
    *(uint8_t*)0x7fff001fee4e = t579;
    *(uint8_t*)0x7fff001fee4d = t580;
    *(uint8_t*)0x7fff001fee4c = t581;
    *(uint8_t*)0x7fff001fee4b = t582;
    *(uint8_t*)0x7fff001fee4a = t583;
    *(uint8_t*)0x7fff001fee49 = t584;
    *(uint64_t*)0x7fff001fee48 = v6882;

    // 0x1410d979f: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t585;
    *(uint8_t*)0x7fff001fee76 = t586;
    *(uint8_t*)0x7fff001fee75 = t587;
    *(uint8_t*)0x7fff001fee74 = t588;
    *(uint8_t*)0x7fff001fee73 = t589;
    *(uint8_t*)0x7fff001fee72 = t590;
    *(uint8_t*)0x7fff001fee71 = t591;
    *(uint64_t*)0x7fff001fee70 = v7474;

    // 0x1410d97a7: mov qword ptr [rcx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t592;
    *(uint8_t*)0x7fff001fee8e = t593;
    *(uint8_t*)0x7fff001fee8d = t594;
    *(uint8_t*)0x7fff001fee8c = t595;
    *(uint8_t*)0x7fff001fee8b = t596;
    *(uint8_t*)0x7fff001fee8a = t597;
    *(uint8_t*)0x7fff001fee89 = t598;
    *(uint64_t*)0x7fff001fee88 = v7487;

    // 0x1410d97af: mov qword ptr [rcx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t599;
    *(uint8_t*)0x7fff001fee96 = t600;
    *(uint8_t*)0x7fff001fee95 = t601;
    *(uint8_t*)0x7fff001fee94 = t602;
    *(uint8_t*)0x7fff001fee93 = t603;
    *(uint8_t*)0x7fff001fee92 = t604;
    *(uint8_t*)0x7fff001fee91 = t605;
    *(uint64_t*)0x7fff001fee90 = v7500;

    // 0x1410d97b3: mov qword ptr [rcx + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t606;
    *(uint8_t*)0x7fff001feece = t607;
    *(uint8_t*)0x7fff001feecd = t608;
    *(uint8_t*)0x7fff001feecc = t609;
    *(uint8_t*)0x7fff001feecb = t610;
    *(uint8_t*)0x7fff001feeca = t611;
    *(uint8_t*)0x7fff001feec9 = t612;
    *(uint64_t*)0x7fff001feec8 = v7286;

    // 0x1410d97ba: mov qword ptr [rcx + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7409;

    // 0x1410d97cb: movzx eax, cl
    *(bytes<0>*)<sym> = t613;
    *(bytes<0>*)<sym> = t614;

    // 0x1410d9801: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t615;
    *(uint8_t*)0x7fff001fef36 = t616;
    *(uint8_t*)0x7fff001fef35 = t617;
    *(uint8_t*)0x7fff001fef34 = t618;
    *(uint8_t*)0x7fff001fef33 = t619;
    *(uint8_t*)0x7fff001fef32 = t620;
    *(uint8_t*)0x7fff001fef31 = t621;
    *(uint64_t*)0x7fff001fef30 = v7614;

    // 0x1410d9820: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t622;
    *(uint8_t*)0x7fff001fef3e = t623;
    *(uint8_t*)0x7fff001fef3d = t624;
    *(uint8_t*)0x7fff001fef3c = t625;
    *(uint8_t*)0x7fff001fef3b = t626;
    *(uint8_t*)0x7fff001fef3a = t627;
    *(uint8_t*)0x7fff001fef39 = t628;
    *(uint64_t*)0x7fff001fef38 = v7649;

    // 0x1410d983f: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t629;
    *(uint8_t*)0x7fff001fef66 = t630;
    *(uint8_t*)0x7fff001fef65 = t631;
    *(uint8_t*)0x7fff001fef64 = t632;
    *(uint8_t*)0x7fff001fef63 = t633;
    *(uint8_t*)0x7fff001fef62 = t634;
    *(uint8_t*)0x7fff001fef61 = t635;
    *(uint64_t*)0x7fff001fef60 = v7684;

    // 0x1410d985e: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t636;
    *(uint8_t*)0x7fff001fef96 = t637;
    *(uint8_t*)0x7fff001fef95 = t638;
    *(uint8_t*)0x7fff001fef94 = t639;
    *(uint8_t*)0x7fff001fef93 = t640;
    *(uint8_t*)0x7fff001fef92 = t641;
    *(uint8_t*)0x7fff001fef91 = t642;
    *(uint64_t*)0x7fff001fef90 = v7719;

    // 0x1410d987d: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t643;
    *(uint8_t*)0x7fff001fef9e = t644;
    *(uint8_t*)0x7fff001fef9d = t645;
    *(uint8_t*)0x7fff001fef9c = t646;
    *(uint8_t*)0x7fff001fef9b = t647;
    *(uint8_t*)0x7fff001fef9a = t648;
    *(uint8_t*)0x7fff001fef99 = t649;
    *(uint64_t*)0x7fff001fef98 = v7754;

    // 0x1410d9899: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7789;

    // 0x1410d992c: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t650;
    *(uint8_t*)0x7fff001fefde = t651;
    *(uint8_t*)0x7fff001fefdd = t652;
    *(uint8_t*)0x7fff001fefdc = t653;
    *(uint8_t*)0x7fff001fefdb = t654;
    *(uint8_t*)0x7fff001fefda = t655;
    *(uint8_t*)0x7fff001fefd9 = t656;
    *(uint64_t*)0x7fff001fefd8 = v7972;

    // 0x1410d994d: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8002;

    // 0x1410d9984: mov qword ptr [r15 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8055;

    // 0x1403d7a0f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x7a;
    *(uint64_t*)0x7fff001fee38 = 0x1403d7a14;

    // 0x1403d7a1c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x7a;
    *(uint64_t*)0x7fff001feff8 = 0x1403d7a20;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t657;
    *(uint8_t*)0x7fff001feff6 = t658;
    *(uint8_t*)0x7fff001feff5 = t659;
    *(uint8_t*)0x7fff001feff4 = t660;
    *(uint8_t*)0x7fff001feff3 = t661;
    *(uint8_t*)0x7fff001feff2 = t662;
    *(uint8_t*)0x7fff001feff1 = t663;
    *(uint64_t*)0x7fff001feff0 = v8247;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t664;
    *(uint8_t*)0x7fff001fefee = t665;
    *(uint8_t*)0x7fff001fefed = t666;
    *(uint8_t*)0x7fff001fefec = t667;
    *(uint8_t*)0x7fff001fefeb = t668;
    *(uint8_t*)0x7fff001fefea = t669;
    *(uint8_t*)0x7fff001fefe9 = t670;
    *(uint64_t*)0x7fff001fefe8 = v8255;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t671;
    *(uint8_t*)0x7fff001fefe6 = t672;
    *(uint8_t*)0x7fff001fefe5 = t673;
    *(uint8_t*)0x7fff001fefe4 = t674;
    *(uint8_t*)0x7fff001fefe3 = t675;
    *(uint8_t*)0x7fff001fefe2 = t676;
    *(uint8_t*)0x7fff001fefe1 = t677;
    *(uint64_t*)0x7fff001fefe0 = v8287;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t678;
    *(uint8_t*)0x7fff001fefde = t679;
    *(uint8_t*)0x7fff001fefdd = t680;
    *(uint8_t*)0x7fff001fefdc = t681;
    *(uint8_t*)0x7fff001fefdb = t682;
    *(uint8_t*)0x7fff001fefda = t683;
    *(uint8_t*)0x7fff001fefd9 = t684;
    *(uint64_t*)0x7fff001fefd8 = v8285;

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
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;
```
