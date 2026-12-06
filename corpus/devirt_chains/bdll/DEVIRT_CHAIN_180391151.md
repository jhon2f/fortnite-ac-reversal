# Devirtualized pseudocode — chain bdll_180391151

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180391151` |
| seed | `0x6eb9333086a8280b` |
| insns_emulated | `3033` |
| expected_insns | `963` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd226` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 960 |
| raw mem_writes | 5113 |
| stmts after lifting | 2241 |
| constant-only writes before fold | 1096 |
| constant-only writes after fold  | 1096 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 535 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.76 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd228
```

## CSE common sub-expressions

```
    t1 = (v3400 ^ v3398)
    t2 = (v3402 * v3398)
    t3 = (v3413 >> 0x3c)
    t4 = (v3422 >> 0x20)
    t5 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
    t6 = (v3431 ^ v3409)
    t7 = (v3446 * v3398)
    t8 = (v3461 ^ v3459)
    t9 = (v3463 * v3459)
   t10 = (v3474 >> 0x3c)
   t11 = (v3483 >> 0x20)
   t12 = (v3485 >> (zext<64>(extract<7:0>(v3476)) & 0x3f))
   t13 = (v3492 ^ v3470)
   t14 = (v3508 ^ v3506)
   t15 = (v3510 * v3506)
   t16 = (v3521 >> 0x3c)
   t17 = (v3530 >> 0x20)
   t18 = (v3532 >> (zext<64>(extract<7:0>(v3523)) & 0x3f))
   t19 = (v3499 * v3459)
   t20 = (v3539 ^ v3517)
   t21 = (v3550 * v3506)
   t22 = (v3557 ^ v3546)
   t23 = (v3570 ^ v3568)
   t24 = (v3572 * v3568)
   t25 = (v3583 >> 0x3c)
   t26 = (v3592 >> 0x20)
   t27 = (v3594 >> (zext<64>(extract<7:0>(v3585)) & 0x3f))
   t28 = (v3608 ^ v3561)
   t29 = (v3601 ^ v3579)
   t30 = (v3617 * v3568)
   t31 = (v3624 ^ v3546)
   t32 = (v3635 ^ v3628)
   t33 = (v3457 ^ v3546)
   t34 = (v3692 + v3674)
   t35 = (v3637 | v3610)
   t36 = concat(0x0, ((v3714 == 1) ? 0x1 : 0x0))
   t37 = (v3169 ^ v3718)
   t38 = (v3720 * v3718)
   t39 = (v3731 >> 0x3c)
   t40 = (v3740 >> 0x20)
   t41 = (v3742 >> (zext<64>(extract<7:0>(v3733)) & 0x3f))
   t42 = (v3749 ^ v3727)
   t43 = (v3756 * v3718)
   t44 = (v3763 ^ v3546)
   t45 = concat(0x0, ((v3782 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3788)
   t47 = (v3694 * v3789)
   t48 = (v4018 - v3994)
   t49 = (v4222 - v4214)
   t50 = (v4232 + v4224)
   t51 = (v4258 ^ v4254)
   t52 = (v4260 * v4254)
   t53 = (v4271 >> 0x3c)
   t54 = (v4280 >> 0x20)
   t55 = (v4282 >> (zext<64>(extract<7:0>(v4273)) & 0x3f))
   t56 = (v4289 ^ v4267)
   t57 = (v4305 ^ v4303)
   t58 = (v4307 * v4303)
   t59 = (v4318 >> 0x3c)
   t60 = (v4327 >> 0x20)
   t61 = (v4329 >> (zext<64>(extract<7:0>(v4320)) & 0x3f))
   t62 = (v4296 * v4254)
   t63 = (v4336 ^ v4314)
   t64 = (v4347 * v4303)
   t65 = (v4354 ^ v4343)
   t66 = (v4367 ^ v4365)
   t67 = (v4371 * v4365)
   t68 = (v4382 >> 0x3c)
   t69 = (v4391 >> 0x20)
   t70 = (v4393 >> (zext<64>(extract<7:0>(v4384)) & 0x3f))
   t71 = (v4407 ^ v4358)
   t72 = (v4400 ^ v4378)
   t73 = (v4416 * v4365)
   t74 = (v4423 ^ v4343)
   t75 = (v4434 ^ v4427)
   t76 = (v4454 - v4246)
   t77 = (v4436 | v4409)
   t78 = concat(0x0, ((v4486 == 1) ? 0x1 : 0x0))
   t79 = (v4503 ^ v4501)
   t80 = (v4507 * v4501)
   t81 = (v4518 >> 0x3c)
   t82 = (v4527 >> 0x20)
   t83 = (v4529 >> (zext<64>(extract<7:0>(v4520)) & 0x3f))
   t84 = (v4536 ^ v4514)
   t85 = (v4556 * v4501)
   t86 = (v4563 ^ v4343)
   t87 = (v4574 ^ v4567)
   t88 = concat(0x0, ((v4581 == 1) ? 0x1 : 0x0))
   t89 = (v4622 ^ v4620)
   t90 = (v4624 * v4620)
   t91 = (v4635 >> 0x3c)
   t92 = (v4644 >> 0x20)
   t93 = (v4646 >> (zext<64>(extract<7:0>(v4637)) & 0x3f))
   t94 = (v4653 ^ v4631)
   t95 = (v4660 * v4620)
   t96 = (v4667 ^ v4343)
   t97 = (v4689 - v4246)
   t98 = (v4707 + v4699)
   t99 = (v4931 - v4923)
  t100 = (v5126 - v4246)
  t101 = (v5160 + v5152)
  t102 = (v4923 + v3079)
  t103 = (v5186 + v5178)
  t104 = zext<?>(v5249)
  t105 = zext<?>(v5252)
  t106 = (v5260 - v5253)
  t107 = (v5356 - v5253)
  t108 = (v5253 + v5352)
  t109 = (v5358 - v5352)
  t110 = (v5350 - v5352)
  t111 = (v5483 * v5475)
  t112 = zext<?>(v5493)
  t113 = zext<?>(v5496)
  t114 = zext<?>(v5504)
  t115 = zext<?>(v5513)
  t116 = zext<?>(v5518)
  t117 = zext<?>(v5526)
  t118 = zext<?>(v5535)
  t119 = zext<?>(v5544)
  t120 = zext<?>(v5553)
  t121 = (v5561 >> 0x18)
  t122 = (v5570 >> 0x17)
  t123 = zext<?>(v5579)
  t124 = concat(0x0, ((v5596 == 1) ? 0x1 : 0x0))
  t125 = concat(0x0, (((~(v5613) & ~(v5617)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5621)
  t127 = zext<?>(v5632)
  t128 = zext<?>(v5637)
  t129 = zext<?>(v5646)
  t130 = (v5647 << 0x18)
  t131 = (v5554 | v5657)
  t132 = zext<?>(v5671)
  t133 = zext<?>(v5679)
  t134 = (v5687 >> 0x30)
  t135 = (v5491 >> 0x2f)
  t136 = zext<?>(v5703)
  t137 = concat(0x0, ((v5720 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, ((v5740 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5744)
  t140 = zext<?>(v5752)
  t141 = zext<?>(v5760)
  t142 = zext<?>(v5768)
  t143 = concat(0x0, ((v5789 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5793)
  t145 = concat(0x0, (((~(v5810) & ~(v5814)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v5818)
  t147 = zext<?>(v5826)
  t148 = zext<?>(v5834)
  t149 = zext<?>(v5843)
  t150 = zext<?>(v5852)
  t151 = (v5853 << 0x30)
  t152 = (v5664 & v5868)
  t153 = (v5870 | v5861)
  t154 = (v5475 - v5485)
  t155 = (v5877 - v5894)
  t156 = zext<?>(v5941)
  t157 = zext<?>(v5949)
  t158 = zext<?>(v5985)
  t159 = zext<?>(v5988)
  t160 = zext<?>(v5996)
  t161 = (v6020 >> 0x18)
  t162 = zext<?>(v6029)
  t163 = zext<?>(v6032)
  t164 = zext<?>(v6040)
  t165 = zext<?>(v6043)
  t166 = concat(0x0, (((~(v6077) & ~(v6081)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v6095)
  t168 = zext<?>(v6111)
  t169 = zext<?>(v6120)
  t170 = (v6112 << 0x18)
  t171 = (v6149 >> 0x30)
  t172 = zext<?>(v6160)
  t173 = concat(0x0, (((~(v6232) & ~(v6236)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v6240)
  t175 = zext<?>(v6249)
  t176 = concat(0x0, ((v6270 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v6274)
  t178 = zext<?>(v6282)
  t179 = zext<?>(v6290)
  t180 = zext<?>(v6299)
  t181 = zext<?>(v6316)
  t182 = (v6135 & v6325)
  t183 = (v6317 << 0x30)
  t184 = (v6327 | v6334)
  t185 = (v5939 - v6341)
  t186 = (v6404 + v6341)
  t187 = (v6341 - v6427)
  t188 = (v6499 - v6492)
  t189 = (v6509 + v6501)
  t190 = (v6519 * v6511)
  t191 = (v6492 + v6521)
  t192 = (v6527 - v6534)
  t193 = (v6550 + v6542)
  t194 = (v6511 - v6564)
  t195 = (v6590 - v6534)
  t196 = (v6621 + v6613)
  t197 = (v6675 + v6667)
  t198 = (v6725 >> 0x9)
  t199 = (v6734 - v6727)
  t200 = (v6752 * v6754)
  t201 = zext<?>(v6760)
  t202 = (v6761 - v6727)
  t203 = (v6763 - v6748)
  t204 = (v6736 - v6748)
  t205 = (v6748 + v6727)
  t206 = (v6723 - v6727)
  t207 = (v6867 + v6727)
  t208 = (v7005 | v4481)
  t209 = concat(extract<63:8>(v6879), ((v7012 == 0) ? 0x1 : 0x0))
  t210 = concat(extract<63:8>(v6879), (((v7012 == 0) ? 0x1 : 0x0) | 0x1))
  t211 = concat(extract<63:8>(v6879), ((((v7012 == 0) ? 0x1 : 0x0) | 0x1) & 0xaf))
  t212 = (v7128 * v6754)
  t213 = zext<?>(v7135)
  t214 = (v7130 * v7138)
  t215 = (v7145 + v6756)
  t216 = (v7428 - v7426)
  t217 = (v7438 + v7430)
  t218 = (v7452 * v7454)
  t219 = (v7456 + v7460)
  t220 = (v7460 - v7426)
  t221 = (v7488 + v7480)
  t222 = (v7470 + v5108)
  t223 = (v7526 + v7518)
  t224 = (v7540 + v7170)
  t225 = (v7566 + v7558)
  t226 = (v7595 * v7454)
  t227 = (v7601 + v7597)
  t228 = (v7623 + v7615)
  t229 = (v7645 + v7637)
  t230 = (v7667 + v7659)
  t231 = (v7689 + v7681)
  t232 = (v7743 + v7735)
  t233 = (v7745 + v5211)
  t234 = (v7951 * v7949)
  t235 = (v7957 >> 0x20)
  t236 = (v7966 >> 0x3c)
  t237 = (v7959 >> (zext<64>(extract<7:0>(v7968)) & 0x3f))
  t238 = (v7975 ^ v7953)
  t239 = (v7982 * v7949)
  t240 = (v7989 ^ v7947)
  t241 = (v8000 * v7993)
  t242 = -(v8002)
  t243 = (v8018 * v7993)
  t244 = -(v8020)
  t245 = (v8036 * v7993)
  t246 = -(v8038)
  t247 = (v8054 * v7993)
  t248 = -(v8056)
  t249 = (v8072 * v7993)
  t250 = (v8078 ^ v7947)
  t251 = (v8080 ^ v8074)
  t252 = (v8094 * v7993)
  t253 = (v8100 - v8096)
  t254 = extract<63:56>(v2059)
  t255 = extract<55:48>(v2059)
  t256 = extract<47:40>(v2059)
  t257 = extract<39:32>(v2059)
  t258 = extract<31:24>(v2059)
  t259 = extract<23:16>(v2059)
  t260 = extract<15:8>(v2059)
  t261 = extract<63:56>(v2050)
  t262 = extract<55:48>(v2050)
  t263 = extract<47:40>(v2050)
  t264 = extract<39:32>(v2050)
  t265 = extract<31:24>(v2050)
  t266 = extract<23:16>(v2050)
  t267 = extract<15:8>(v2050)
  t268 = extract<63:56>(v2056)
  t269 = extract<55:48>(v2056)
  t270 = extract<47:40>(v2056)
  t271 = extract<39:32>(v2056)
  t272 = extract<31:24>(v2056)
  t273 = extract<23:16>(v2056)
  t274 = extract<15:8>(v2056)
  t275 = extract<63:56>(v2048)
  t276 = extract<55:48>(v2048)
  t277 = extract<47:40>(v2048)
  t278 = extract<39:32>(v2048)
  t279 = extract<31:24>(v2048)
  t280 = extract<23:16>(v2048)
  t281 = extract<15:8>(v2048)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<63:56>(v2055)
  t290 = extract<55:48>(v2055)
  t291 = extract<47:40>(v2055)
  t292 = extract<39:32>(v2055)
  t293 = extract<31:24>(v2055)
  t294 = extract<23:16>(v2055)
  t295 = extract<15:8>(v2055)
  t296 = extract<63:56>(v2054)
  t297 = extract<55:48>(v2054)
  t298 = extract<47:40>(v2054)
  t299 = extract<39:32>(v2054)
  t300 = extract<31:24>(v2054)
  t301 = extract<23:16>(v2054)
  t302 = extract<15:8>(v2054)
  t303 = extract<63:56>(v2051)
  t304 = extract<55:48>(v2051)
  t305 = extract<47:40>(v2051)
  t306 = extract<39:32>(v2051)
  t307 = extract<31:24>(v2051)
  t308 = extract<23:16>(v2051)
  t309 = extract<15:8>(v2051)
  t310 = extract<63:56>(v2247)
  t311 = extract<55:48>(v2247)
  t312 = extract<47:40>(v2247)
  t313 = extract<39:32>(v2247)
  t314 = extract<31:24>(v2247)
  t315 = extract<23:16>(v2247)
  t316 = extract<15:8>(v2247)
  t317 = extract<63:56>(v2058)
  t318 = extract<55:48>(v2058)
  t319 = extract<47:40>(v2058)
  t320 = extract<39:32>(v2058)
  t321 = extract<31:24>(v2058)
  t322 = extract<23:16>(v2058)
  t323 = extract<15:8>(v2058)
  t324 = extract<63:56>(v2053)
  t325 = extract<55:48>(v2053)
  t326 = extract<47:40>(v2053)
  t327 = extract<39:32>(v2053)
  t328 = extract<31:24>(v2053)
  t329 = extract<23:16>(v2053)
  t330 = extract<15:8>(v2053)
  t331 = extract<63:56>(v2057)
  t332 = extract<55:48>(v2057)
  t333 = extract<47:40>(v2057)
  t334 = extract<39:32>(v2057)
  t335 = extract<31:24>(v2057)
  t336 = extract<23:16>(v2057)
  t337 = extract<15:8>(v2057)
  t338 = extract<63:56>(v3117)
  t339 = extract<55:48>(v3117)
  t340 = extract<47:40>(v3117)
  t341 = extract<39:32>(v3117)
  t342 = extract<31:24>(v3117)
  t343 = extract<23:16>(v3117)
  t344 = extract<15:8>(v3117)
  t345 = extract<63:56>(v3130)
  t346 = extract<55:48>(v3130)
  t347 = extract<47:40>(v3130)
  t348 = extract<39:32>(v3130)
  t349 = extract<31:24>(v3130)
  t350 = extract<23:16>(v3130)
  t351 = extract<15:8>(v3130)
  t352 = extract<63:56>(v3143)
  t353 = extract<55:48>(v3143)
  t354 = extract<47:40>(v3143)
  t355 = extract<39:32>(v3143)
  t356 = extract<31:24>(v3143)
  t357 = extract<23:16>(v3143)
  t358 = extract<15:8>(v3143)
  t359 = extract<63:56>(v3156)
  t360 = extract<55:48>(v3156)
  t361 = extract<47:40>(v3156)
  t362 = extract<39:32>(v3156)
  t363 = extract<31:24>(v3156)
  t364 = extract<23:16>(v3156)
  t365 = extract<15:8>(v3156)
  t366 = extract<63:56>(v3171)
  t367 = extract<55:48>(v3171)
  t368 = extract<47:40>(v3171)
  t369 = extract<39:32>(v3171)
  t370 = extract<31:24>(v3171)
  t371 = extract<23:16>(v3171)
  t372 = extract<15:8>(v3171)
  t373 = extract<63:56>(v3184)
  t374 = extract<55:48>(v3184)
  t375 = extract<47:40>(v3184)
  t376 = extract<39:32>(v3184)
  t377 = extract<31:24>(v3184)
  t378 = extract<23:16>(v3184)
  t379 = extract<15:8>(v3184)
  t380 = extract<63:56>(v3197)
  t381 = extract<55:48>(v3197)
  t382 = extract<47:40>(v3197)
  t383 = extract<39:32>(v3197)
  t384 = extract<31:24>(v3197)
  t385 = extract<23:16>(v3197)
  t386 = extract<15:8>(v3197)
  t387 = extract<63:56>(v3223)
  t388 = extract<55:48>(v3223)
  t389 = extract<47:40>(v3223)
  t390 = extract<39:32>(v3223)
  t391 = extract<31:24>(v3223)
  t392 = extract<23:16>(v3223)
  t393 = extract<15:8>(v3223)
  t394 = extract<63:56>(v3674)
  t395 = extract<55:48>(v3674)
  t396 = extract<47:40>(v3674)
  t397 = extract<39:32>(v3674)
  t398 = extract<31:24>(v3674)
  t399 = extract<23:16>(v3674)
  t400 = extract<15:8>(v3674)
  t401 = (v3767 - v3774)
  t402 = (extract<31:0>(v3786) & extract<31:0>(v3716))
  t403 = extract<63:56>(v3789)
  t404 = extract<55:48>(v3789)
  t405 = extract<47:40>(v3789)
  t406 = extract<39:32>(v3789)
  t407 = extract<31:24>(v3788)
  t408 = extract<23:16>(v3788)
  t409 = extract<15:8>(v3788)
  t410 = extract<63:56>(v4481)
  t411 = extract<55:48>(v4481)
  t412 = extract<47:40>(v4481)
  t413 = extract<39:32>(v4481)
  t414 = extract<31:24>(v4481)
  t415 = extract<23:16>(v4481)
  t416 = extract<15:8>(v4481)
  t417 = extract<63:56>(v4576)
  t418 = extract<55:48>(v4576)
  t419 = extract<47:40>(v4576)
  t420 = extract<39:32>(v4576)
  t421 = extract<31:24>(v4576)
  t422 = extract<23:16>(v4576)
  t423 = extract<15:8>(v4576)
  t424 = extract<63:56>(v4671)
  t425 = extract<55:48>(v4671)
  t426 = extract<47:40>(v4671)
  t427 = extract<39:32>(v4671)
  t428 = extract<31:24>(v4671)
  t429 = extract<23:16>(v4671)
  t430 = extract<15:8>(v4671)
  t431 = extract<63:56>(v5211)
  t432 = extract<55:48>(v5211)
  t433 = extract<47:40>(v5211)
  t434 = extract<39:32>(v5211)
  t435 = extract<31:24>(v5211)
  t436 = extract<23:16>(v5211)
  t437 = extract<15:8>(v5211)
  t438 = extract<31:0>(v5247)
  t439 = (v5249 & 0x4f1699bf)
  t440 = extract<63:56>(v5454)
  t441 = extract<55:48>(v5454)
  t442 = extract<47:40>(v5454)
  t443 = extract<39:32>(v5454)
  t444 = extract<31:24>(v5454)
  t445 = extract<23:16>(v5454)
  t446 = extract<15:8>(v5454)
  t447 = extract<31:0>(v5491)
  t448 = (v5493 & 0x715064)
  t449 = (v5496 + v5496)
  t450 = extract<31:0>((v5491 + v5489))
  t451 = (v5513 & 0xffffff)
  t452 = -(v5504)
  t453 = (v5526 + extract<31:0>(v5491))
  t454 = (v5535 + 0x715064)
  t455 = (v5544 & 0xffffff)
  t456 = (extract<31:0>(v5572) & 0xfff1da8a)
  t457 = (v5518 - 0x715064)
  t458 = (v5553 - v5518)
  t459 = (extract<31:0>(v5563) + extract<31:0>(v5602))
  t460 = extract<31:0>((v5622 + v5630))
  t461 = (v5632 - v5579)
  t462 = (v5637 - extract<31:0>(v5619))
  t463 = (v5632 & 0xffffff)
  t464 = (v5646 & 0xffffff)
  t465 = (extract<31:0>(v5696) & 0x18a58)
  t466 = (v5671 - 0x78ed45)
  t467 = (v5621 & 0xffffff)
  t468 = (extract<31:0>(v5742) & extract<31:0>(v5602))
  t469 = (v5744 | extract<31:0>(v5726))
  t470 = (v5579 | extract<31:0>(v5619))
  t471 = -(v5760)
  t472 = (v5768 & 0xffffff)
  t473 = (extract<31:0>(v5791) & extract<31:0>(v5619))
  t474 = (v5679 - v5671)
  t475 = (extract<31:0>(v5816) | v5793)
  t476 = (v5818 | v5703)
  t477 = (v5752 + extract<31:0>(v5689))
  t478 = (v5834 - v5826)
  t479 = (v5843 + 0x452c)
  t480 = extract<63:56>(v5918)
  t481 = extract<55:48>(v5918)
  t482 = extract<47:40>(v5918)
  t483 = extract<39:32>(v5918)
  t484 = extract<31:24>(v5918)
  t485 = extract<23:16>(v5918)
  t486 = extract<15:8>(v5918)
  t487 = extract<31:0>(v5939)
  t488 = extract<63:56>(v5966)
  t489 = extract<55:48>(v5966)
  t490 = extract<47:40>(v5966)
  t491 = extract<39:32>(v5966)
  t492 = extract<31:24>(v5966)
  t493 = extract<23:16>(v5966)
  t494 = extract<15:8>(v5966)
  t495 = (v5985 & 0xffffff)
  t496 = (v5949 & 0xffffff)
  t497 = extract<31:0>(v6022)
  t498 = (v6029 & 0xffffff)
  t499 = -(v5996)
  t500 = (v6040 & 0xffffff)
  t501 = -(extract<31:0>(v6083))
  t502 = (0xffffff & v6111)
  t503 = extract<31:0>(v6151)
  t504 = (v6120 - v6095)
  t505 = (v6043 + extract<31:0>(v6083))
  t506 = -(v6240)
  t507 = (v6249 & 0xffffff)
  t508 = (extract<31:0>(v6272) & extract<31:0>(v6083))
  t509 = (v6274 | extract<31:0>(v6238))
  t510 = (v6282 + v6160)
  t511 = (v6299 - v6290)
  t512 = extract<63:56>(v6408)
  t513 = extract<55:48>(v6408)
  t514 = extract<47:40>(v6408)
  t515 = extract<39:32>(v6408)
  t516 = extract<31:24>(v6408)
  t517 = extract<23:16>(v6408)
  t518 = extract<15:8>(v6408)
  t519 = extract<63:56>(v6469)
  t520 = extract<55:48>(v6469)
  t521 = extract<47:40>(v6469)
  t522 = extract<39:32>(v6469)
  t523 = extract<31:24>(v6469)
  t524 = extract<23:16>(v6469)
  t525 = extract<15:8>(v6469)
  t526 = extract<31:0>(v6756)
  t527 = extract<63:56>(v7016)
  t528 = extract<55:48>(v7016)
  t529 = extract<47:40>(v7016)
  t530 = extract<39:32>(v7016)
  t531 = extract<31:24>(v7016)
  t532 = extract<23:16>(v7016)
  t533 = extract<15:8>(v7016)
  t534 = extract<63:56>(v7029)
  t535 = extract<55:48>(v7029)
  t536 = extract<47:40>(v7029)
  t537 = extract<39:32>(v7029)
  t538 = extract<31:24>(v7029)
  t539 = extract<23:16>(v7029)
  t540 = extract<15:8>(v7029)
  t541 = extract<63:56>(v7042)
  t542 = extract<55:48>(v7042)
  t543 = extract<47:40>(v7042)
  t544 = extract<39:32>(v7042)
  t545 = extract<31:24>(v7042)
  t546 = extract<23:16>(v7042)
  t547 = extract<15:8>(v7042)
  t548 = extract<63:56>(v6689)
  t549 = extract<55:48>(v6689)
  t550 = extract<47:40>(v6689)
  t551 = extract<39:32>(v6689)
  t552 = extract<31:24>(v6689)
  t553 = extract<23:16>(v6689)
  t554 = extract<15:8>(v6689)
  t555 = extract<63:56>(v6821)
  t556 = extract<55:48>(v6821)
  t557 = extract<47:40>(v6821)
  t558 = extract<39:32>(v6821)
  t559 = extract<31:24>(v6821)
  t560 = extract<23:16>(v6821)
  t561 = extract<15:8>(v6821)
  t562 = extract<63:56>(v7077)
  t563 = extract<55:48>(v7077)
  t564 = extract<47:40>(v7077)
  t565 = extract<39:32>(v7077)
  t566 = extract<31:24>(v7077)
  t567 = extract<23:16>(v7077)
  t568 = extract<15:8>(v7077)
  t569 = extract<63:56>(v6879)
  t570 = extract<55:48>(v6879)
  t571 = extract<47:40>(v6879)
  t572 = extract<39:32>(v6879)
  t573 = extract<31:24>(v6879)
  t574 = extract<23:16>(v6879)
  t575 = extract<15:8>(v6879)
  t576 = ((((v7012 == 0) ? 0x1 : 0x0) | 0x1) & 0xaf)
  t577 = zext<?>(v7134)
  t578 = extract<63:56>(v7149)
  t579 = extract<55:48>(v7149)
  t580 = extract<47:40>(v7149)
  t581 = extract<39:32>(v7149)
  t582 = extract<31:24>(v7149)
  t583 = extract<23:16>(v7149)
  t584 = extract<15:8>(v7149)
  t585 = extract<63:56>(v7576)
  t586 = extract<55:48>(v7576)
  t587 = extract<47:40>(v7576)
  t588 = extract<39:32>(v7576)
  t589 = extract<31:24>(v7576)
  t590 = extract<23:16>(v7576)
  t591 = extract<15:8>(v7576)
  t592 = extract<63:56>(v7809)
  t593 = extract<55:48>(v7809)
  t594 = extract<47:40>(v7809)
  t595 = extract<39:32>(v7809)
  t596 = extract<31:24>(v7809)
  t597 = extract<23:16>(v7809)
  t598 = extract<15:8>(v7809)
  t599 = extract<63:56>(v7813)
  t600 = extract<55:48>(v7813)
  t601 = extract<47:40>(v7813)
  t602 = extract<39:32>(v7813)
  t603 = extract<31:24>(v7813)
  t604 = extract<23:16>(v7813)
  t605 = extract<15:8>(v7813)
  t606 = extract<63:56>(v7829)
  t607 = extract<55:48>(v7829)
  t608 = extract<47:40>(v7829)
  t609 = extract<39:32>(v7829)
  t610 = extract<31:24>(v7829)
  t611 = extract<23:16>(v7829)
  t612 = extract<15:8>(v7829)
  t613 = extract<63:56>(v7787)
  t614 = extract<55:48>(v7787)
  t615 = extract<47:40>(v7787)
  t616 = extract<39:32>(v7787)
  t617 = extract<31:24>(v7787)
  t618 = extract<23:16>(v7787)
  t619 = extract<15:8>(v7787)
  t620 = extract<63:56>(v7821)
  t621 = extract<55:48>(v7821)
  t622 = extract<47:40>(v7821)
  t623 = extract<39:32>(v7821)
  t624 = extract<31:24>(v7821)
  t625 = extract<23:16>(v7821)
  t626 = extract<15:8>(v7821)
  t627 = extract<7:0>(v8096)
  t628 = (0x2 * extract<7:0>(v8096))
  t629 = (0x3 * extract<7:0>(v8096))
  t630 = (0x4 * extract<7:0>(v8096))
  t631 = (0x5 * extract<7:0>(v8096))
  t632 = (0x6 * extract<7:0>(v8096))
  t633 = (0x7 * extract<7:0>(v8096))
  t634 = (0x8 * extract<7:0>(v8096))
  t635 = (0x9 * extract<7:0>(v8096))
  t636 = (0xa * extract<7:0>(v8096))
  t637 = (0xb * extract<7:0>(v8096))
  t638 = (0xc * extract<7:0>(v8096))
  t639 = (0xd * extract<7:0>(v8096))
  t640 = (0xe * extract<7:0>(v8096))
  t641 = (0xf * extract<7:0>(v8096))
  t642 = (0x10 * extract<7:0>(v8096))
  t643 = (0x11 * extract<7:0>(v8096))
  t644 = (0x12 * extract<7:0>(v8096))
  t645 = (0x13 * extract<7:0>(v8096))
  t646 = (0x14 * extract<7:0>(v8096))
  t647 = (0x15 * extract<7:0>(v8096))
  t648 = (0x16 * extract<7:0>(v8096))
  t649 = (0x17 * extract<7:0>(v8096))
  t650 = (0x18 * extract<7:0>(v8096))
  t651 = (0x19 * extract<7:0>(v8096))
  t652 = (0x1a * extract<7:0>(v8096))
  t653 = (0x1b * extract<7:0>(v8096))
  t654 = (0x1c * extract<7:0>(v8096))
  t655 = (0x1d * extract<7:0>(v8096))
  t656 = (0x1e * extract<7:0>(v8096))
  t657 = (0x1f * extract<7:0>(v8096))
  t658 = (0x20 * extract<7:0>(v8096))
  t659 = (0x21 * extract<7:0>(v8096))
  t660 = (0x22 * extract<7:0>(v8096))
  t661 = (0x23 * extract<7:0>(v8096))
  t662 = (0x24 * extract<7:0>(v8096))
  t663 = (0x25 * extract<7:0>(v8096))
  t664 = (0x26 * extract<7:0>(v8096))
  t665 = (0x27 * extract<7:0>(v8096))
  t666 = (0x28 * extract<7:0>(v8096))
  t667 = (0x29 * extract<7:0>(v8096))
  t668 = (0x2a * extract<7:0>(v8096))
  t669 = (0x2b * extract<7:0>(v8096))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814f378f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b8ee1f: mov rbp, rsp
    rbp = v2770;

    // 0x180b8ee29: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180b8ee31: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180b8ee7e: mov rdx, rdi
    rdx = v2856;

    // 0x180b8ee91: mov r8, rsi
    r8 = v2876;

    // 0x180b8eeac: mov rbx, r10
    rbx = v2907;

    // 0x180b8eecc: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x180b8eeee: sub r11, r8
    r11 = v2990;

    // 0x180b8ef14: sub rsi, r8
    rsi = v2876;

    // 0x180b8ef1a: add rcx, r8
    rcx = v3047;

    // 0x180b8ef1d: sub rsi, r10
    rsi = v3039;

    // 0x180b8ef20: add rcx, r10
    rcx = v3055;

    // 0x180b8ef23: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x180b8ef32: mov r11, rdx
    r11 = v3037;

    // 0x180b8ef39: add rcx, rsi
    rcx = v3071;

    // 0x180b8ef3c: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180b8ef45: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180b8ef4e: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180b8ef57: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180b8ef66: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x180b8ef6e: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180b8ef7d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180b8ef89: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180b8ef95: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180b8efa1: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x180b8efd2: mov rcx, rdi
    rcx = v2856;

    // 0x180b8efe5: mov r10, rbx
    r10 = v2909;

    // 0x180b8efe8: or r10, r11
    r10 = v3280;

    // 0x180b8efeb: imul r8, r10
    r8 = v3272;

    // 0x180b8f023: mov rdx, r15
    rdx = v2794;

    // 0x180b8f036: imul rsi, r10
    rsi = v3378;

    // 0x180b8f047: mov rdi, r14
    rdi = v3169;

    // 0x180b8f04a: xor rdi, rax
    rdi = t1;

    // 0x180b8f04d: imul rdi, rax
    rdi = t2;

    // 0x180b8f051: mov rcx, rdi
    rcx = v3409;

    // 0x180b8f054: shr rcx, 0x3c
    rcx = t3;

    // 0x180b8f058: mov r10, rdi
    r10 = v3409;

    // 0x180b8f05b: shr r10, 0x20
    r10 = t4;

    // 0x180b8f05f: shr r10, cl
    r10 = t5;

    // 0x180b8f065: xor r10, rdi
    r10 = t6;

    // 0x180b8f068: imul r10, rax
    r10 = t7;

    // 0x180b8f06c: mov r15, r10
    r15 = v3453;

    // 0x180b8f079: mov rsi, r14
    rsi = v3169;

    // 0x180b8f07c: xor rsi, rax
    rsi = t8;

    // 0x180b8f07f: imul rsi, rax
    rsi = t9;

    // 0x180b8f083: mov rcx, rsi
    rcx = v3470;

    // 0x180b8f086: shr rcx, 0x3c
    rcx = t10;

    // 0x180b8f08a: mov rdi, rsi
    rdi = v3470;

    // 0x180b8f08d: shr rdi, 0x20
    rdi = t11;

    // 0x180b8f091: shr rdi, cl
    rdi = t12;

    // 0x180b8f094: xor rdi, rsi
    rdi = t13;

    // 0x180b8f0a1: mov r11, r14
    r11 = v3169;

    // 0x180b8f0a4: xor r11, r10
    r11 = t14;

    // 0x180b8f0a7: imul r11, r10
    r11 = t15;

    // 0x180b8f0ab: mov rcx, r11
    rcx = v3517;

    // 0x180b8f0ae: shr rcx, 0x3c
    rcx = t16;

    // 0x180b8f0b2: mov rsi, r11
    rsi = v3517;

    // 0x180b8f0b5: shr rsi, 0x20
    rsi = t17;

    // 0x180b8f0b9: shr rsi, cl
    rsi = t18;

    // 0x180b8f0bc: imul rdi, rax
    rdi = t19;

    // 0x180b8f0c0: xor rsi, r11
    rsi = t20;

    // 0x180b8f0c3: imul rsi, r10
    rsi = t21;

    // 0x180b8f0c7: xor rsi, rdi
    rsi = t22;

    // 0x180b8f0d4: mov r10, r14
    r10 = v3169;

    // 0x180b8f0d7: xor r10, rax
    r10 = t23;

    // 0x180b8f0da: imul r10, rax
    r10 = t24;

    // 0x180b8f0de: mov rcx, r10
    rcx = v3579;

    // 0x180b8f0e1: shr rcx, 0x3c
    rcx = t25;

    // 0x180b8f0e5: mov r11, r10
    r11 = v3579;

    // 0x180b8f0e8: shr r11, 0x20
    r11 = t26;

    // 0x180b8f0ec: shr r11, cl
    r11 = t27;

    // 0x180b8f0f9: xor rcx, rsi
    rcx = t28;

    // 0x180b8f0fc: xor r11, r10
    r11 = t29;

    // 0x180b8f0ff: imul r11, rax
    r11 = t30;

    // 0x180b8f103: xor r11, rdi
    r11 = t31;

    // 0x180b8f110: xor r10, r11
    r10 = t32;

    // 0x180b8f113: mov rax, rdx
    rax = v3366;

    // 0x180b8f125: xor r15, rdi
    r15 = t33;

    // 0x180b8f139: add r8, r15
    r8 = t34;

    // 0x180b8f13e: or r10, rcx
    r10 = t35;

    // 0x180b8f141: sete sil
    rsi = t36;

    // 0x180b8f14f: xor r14, r10
    r14 = t37;

    // 0x180b8f152: imul r14, r10
    r14 = t38;

    // 0x180b8f156: mov rcx, r14
    rcx = v3727;

    // 0x180b8f159: shr rcx, 0x3c
    rcx = t39;

    // 0x180b8f15d: mov r11, r14
    r11 = v3727;

    // 0x180b8f160: shr r11, 0x20
    r11 = t40;

    // 0x180b8f164: shr r11, cl
    r11 = t41;

    // 0x180b8f167: xor r11, r14
    r11 = t42;

    // 0x180b8f16a: imul r11, r10
    r11 = t43;

    // 0x180b8f16e: xor r11, rdi
    r11 = t44;

    // 0x180b8f183: sete dl
    rdx = t45;

    // 0x180b8f186: and edx, esi
    rdx = t46;

    // 0x180b8f196: mov r15, qword ptr [rbp - 0x40]
    r15 = v3210;

    // 0x180b8f19a: mov rdi, r15
    rdi = v3809;

    // 0x180b8f19d: xor rdi, r10
    rdi = v3807;

    // 0x180b8f1a4: mov rcx, rdi
    rcx = v3820;

    // 0x180b8f1ab: mov rsi, rdi
    rsi = v3820;

    // 0x180b8f1c2: mov r14, r15
    r14 = v3809;

    // 0x180b8f1c5: xor r14, r11
    r14 = v3856;

    // 0x180b8f1cc: mov rcx, r14
    rcx = v3867;

    // 0x180b8f1d3: mov rdi, r14
    rdi = v3867;

    // 0x180b8f1f5: mov r11, r15
    r11 = v3809;

    // 0x180b8f1f8: xor r11, r10
    r11 = v3918;

    // 0x180b8f1ff: mov rcx, r11
    rcx = v3929;

    // 0x180b8f206: mov r14, r11
    r14 = v3929;

    // 0x180b8f234: imul r8, rdx
    r8 = t47;

    // 0x180b8f24b: sub r14, r8
    r14 = t48;

    // 0x180b8f263: mov r11, r15
    r11 = v3809;

    // 0x180b8f266: mov rax, r15
    rax = v3809;

    // 0x180b8f269: xor r11, r10
    r11 = v4041;

    // 0x180b8f270: mov rcx, r11
    rcx = v4054;

    // 0x180b8f277: mov r15, r11
    r15 = v4054;

    // 0x180b8f2ae: xor rax, r9
    rax = v4129;

    // 0x180b8f2b5: mov rcx, rax
    rcx = v4138;

    // 0x180b8f2bc: mov r11, rax
    r11 = v4138;

    // 0x180b8f2dd: add r14, r8
    r14 = v3994;

    // 0x180b8f2e0: mov rax, r11
    rax = v4196;

    // 0x180b8f2e3: sub rax, r14
    rax = t49;

    // 0x180b8f2f0: add r9, rax
    r9 = t50;

    // 0x180b8f2f7: add r9, r14
    r9 = v4214;

    // 0x180b8f304: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3197;

    // 0x180b8f308: mov rsi, rdx
    rsi = v4256;

    // 0x180b8f30b: xor rsi, rax
    rsi = t51;

    // 0x180b8f30e: imul rsi, rax
    rsi = t52;

    // 0x180b8f312: mov rcx, rsi
    rcx = v4267;

    // 0x180b8f315: shr rcx, 0x3c
    rcx = t53;

    // 0x180b8f319: mov r14, rsi
    r14 = v4267;

    // 0x180b8f31c: shr r14, 0x20
    r14 = t54;

    // 0x180b8f320: shr r14, cl
    r14 = t55;

    // 0x180b8f323: xor r14, rsi
    r14 = t56;

    // 0x180b8f330: mov r10, rdx
    r10 = v4256;

    // 0x180b8f333: xor r10, rdi
    r10 = t57;

    // 0x180b8f336: imul r10, rdi
    r10 = t58;

    // 0x180b8f33a: mov rcx, r10
    rcx = v4314;

    // 0x180b8f33d: shr rcx, 0x3c
    rcx = t59;

    // 0x180b8f341: mov rsi, r10
    rsi = v4314;

    // 0x180b8f344: shr rsi, 0x20
    rsi = t60;

    // 0x180b8f348: shr rsi, cl
    rsi = t61;

    // 0x180b8f34b: imul r14, rax
    r14 = t62;

    // 0x180b8f34f: xor rsi, r10
    rsi = t63;

    // 0x180b8f352: imul rsi, rdi
    rsi = t64;

    // 0x180b8f356: xor rsi, r14
    rsi = t65;

    // 0x180b8f363: mov rdi, rdx
    rdi = v4256;

    // 0x180b8f366: mov r11, rdx
    r11 = v4256;

    // 0x180b8f369: xor rdi, rax
    rdi = t66;

    // 0x180b8f36c: imul rdi, rax
    rdi = t67;

    // 0x180b8f370: mov rcx, rdi
    rcx = v4378;

    // 0x180b8f373: shr rcx, 0x3c
    rcx = t68;

    // 0x180b8f377: mov r10, rdi
    r10 = v4378;

    // 0x180b8f37a: shr r10, 0x20
    r10 = t69;

    // 0x180b8f37e: shr r10, cl
    r10 = t70;

    // 0x180b8f38b: xor rcx, rsi
    rcx = t71;

    // 0x180b8f38e: xor r10, rdi
    r10 = t72;

    // 0x180b8f391: imul r10, rax
    r10 = t73;

    // 0x180b8f395: xor r10, r14
    r10 = t74;

    // 0x180b8f3a2: xor rdx, r10
    rdx = t75;

    // 0x180b8f3a5: mov rsi, qword ptr [rbp - 8]
    rsi = v2939;

    // 0x180b8f3b8: sub r15, r9
    r15 = t76;

    // 0x180b8f3c6: or rdx, rcx
    rdx = t77;

    // 0x180b8f3d0: sete al
    rax = t78;

    // 0x180b8f3dd: mov r10, r11
    r10 = v4369;

    // 0x180b8f3e0: mov rdi, r11
    rdi = v4369;

    // 0x180b8f3e3: xor r10, rdx
    r10 = t79;

    // 0x180b8f3e6: imul r10, rdx
    r10 = t80;

    // 0x180b8f3ea: mov rcx, r10
    rcx = v4514;

    // 0x180b8f3ed: shr rcx, 0x3c
    rcx = t81;

    // 0x180b8f3f1: mov r11, r10
    r11 = v4514;

    // 0x180b8f3f4: shr r11, 0x20
    r11 = t82;

    // 0x180b8f3f8: shr r11, cl
    r11 = t83;

    // 0x180b8f40c: xor r11, r10
    r11 = t84;

    // 0x180b8f40f: imul r11, rdx
    r11 = t85;

    // 0x180b8f413: xor r11, r14
    r11 = t86;

    // 0x180b8f420: xor rcx, r11
    rcx = t87;

    // 0x180b8f42f: sete cl
    rcx = t88;

    // 0x180b8f437: mov rsi, rcx
    rsi = v4600;

    // 0x180b8f44b: mov rdx, rdi
    rdx = v4505;

    // 0x180b8f44e: xor rdx, rax
    rdx = t89;

    // 0x180b8f451: imul rdx, rax
    rdx = t90;

    // 0x180b8f455: mov rcx, rdx
    rcx = v4631;

    // 0x180b8f458: shr rcx, 0x3c
    rcx = t91;

    // 0x180b8f45c: mov rdi, rdx
    rdi = v4631;

    // 0x180b8f45f: shr rdi, 0x20
    rdi = t92;

    // 0x180b8f463: shr rdi, cl
    rdi = t93;

    // 0x180b8f466: xor rdi, rdx
    rdi = t94;

    // 0x180b8f469: imul rdi, rax
    rdi = t95;

    // 0x180b8f46d: xor rdi, r14
    rdi = t96;

    // 0x180b8f477: mov rax, rdi
    rax = v4671;

    // 0x180b8f47a: sub rax, r9
    rax = t97;

    // 0x180b8f47d: sub rax, r15
    rax = v4691;

    // 0x180b8f48a: add rbx, rax
    rbx = t98;

    // 0x180b8f497: mov r11, qword ptr [rbp - 0x40]
    r11 = v3210;

    // 0x180b8f49b: mov rdx, r11
    rdx = v4719;

    // 0x180b8f49e: xor rdx, rdi
    rdx = v4717;

    // 0x180b8f4a5: mov rcx, rdx
    rcx = v4730;

    // 0x180b8f4ac: mov rax, rdx
    rax = v4730;

    // 0x180b8f4c3: mov r10, r11
    r10 = v4719;

    // 0x180b8f4c6: xor r10, r8
    r10 = v4766;

    // 0x180b8f4cd: mov rcx, r10
    rcx = v4777;

    // 0x180b8f4d4: mov rdx, r10
    rdx = v4777;

    // 0x180b8f4f6: mov r8, r11
    r8 = v4719;

    // 0x180b8f4f9: xor r8, rdi
    r8 = v4828;

    // 0x180b8f500: mov rcx, r8
    rcx = v4839;

    // 0x180b8f507: mov r10, r8
    r10 = v4839;

    // 0x180b8f539: mov r13, qword ptr [rbp - 0x30]
    r13 = v3366;

    // 0x180b8f540: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3037;

    // 0x180b8f54b: add r14, r9
    r14 = v4246;

    // 0x180b8f558: sub rax, r14
    rax = t99;

    // 0x180b8f57b: mov r10, r11
    r10 = v4719;

    // 0x180b8f57e: mov rsi, r11
    rsi = v4719;

    // 0x180b8f581: xor r10, r8
    r10 = v4974;

    // 0x180b8f588: mov rcx, r10
    rcx = v4987;

    // 0x180b8f58f: mov r11, r10
    r11 = v4987;

    // 0x180b8f5c1: mov r10, r8
    r10 = v5050;

    // 0x180b8f5ce: xor rsi, rdi
    rsi = v5059;

    // 0x180b8f5d5: mov rcx, rsi
    rcx = v5068;

    // 0x180b8f5dc: mov r11, rsi
    r11 = v5068;

    // 0x180b8f5f7: mov rcx, r11
    rcx = v5108;

    // 0x180b8f5fa: sub rcx, r9
    rcx = t100;

    // 0x180b8f5fd: sub rcx, r15
    rcx = v5128;

    // 0x180b8f600: sub rcx, rbx
    rcx = v5136;

    // 0x180b8f603: sub rcx, rax
    rcx = v5144;

    // 0x180b8f610: add rdx, rcx
    rdx = t101;

    // 0x180b8f613: add r14, qword ptr [rbp - 0xa8]
    r14 = t102;

    // 0x180b8f61a: add r14, rax
    r14 = v5170;

    // 0x180b8f627: add rax, r14
    rax = t103;

    // 0x180b8f632: add rax, rdx
    rax = v5188;

    // 0x180b8f646: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3197;

    // 0x180b8f64a: mov ecx, esi
    rcx = t104;

    // 0x180b8f64c: and ecx, eax
    rcx = t105;

    // 0x180b8f64e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3130;

    // 0x180b8f652: sub rdx, rcx
    rdx = t106;

    // 0x180b8f672: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2822;

    // 0x180b8f679: or rdi, rax
    rdi = v5321;

    // 0x180b8f67c: or rdi, qword ptr [rbp - 0x20]
    rdi = v5323;

    // 0x180b8f687: mov rax, rdx
    rax = v5262;

    // 0x180b8f68a: mov r13, rdx
    r13 = v5262;

    // 0x180b8f68d: imul rax, rdi
    rax = v5348;

    // 0x180b8f691: mov rdx, rsi
    rdx = v5247;

    // 0x180b8f694: sub rdx, rcx
    rdx = t107;

    // 0x180b8f697: add rcx, rax
    rcx = t108;

    // 0x180b8f69a: sub rdx, rax
    rdx = t109;

    // 0x180b8f69d: sub r13, rax
    r13 = t110;

    // 0x180b8f6a5: add rcx, rdx
    rcx = v5366;

    // 0x180b8f6a8: mov rax, r13
    rax = v5382;

    // 0x180b8f6ab: sub rax, rdx
    rax = v5402;

    // 0x180b8f6ae: or r10, qword ptr [rbp - 0x88]
    r10 = v4600;

    // 0x180b8f6b9: mov rdx, r10
    rdx = v5412;

    // 0x180b8f6bc: or rdx, qword ptr [rbp - 8]
    rdx = v4941;

    // 0x180b8f6cb: add rax, rcx
    rax = v5394;

    // 0x180b8f6d2: mov r12, qword ptr [rbp - 0x18]
    r12 = v3143;

    // 0x180b8f6d6: sub r12, qword ptr [rbp - 0x90]
    r12 = v5473;

    // 0x180b8f6dd: mov r8, qword ptr [rbp - 0x58]
    r8 = v3789;

    // 0x180b8f6e1: imul r8, r12
    r8 = t111;

    // 0x180b8f6ea: mov r15, qword ptr [rbp - 0x28]
    r15 = v3117;

    // 0x180b8f6ee: mov ecx, r15d
    rcx = t112;

    // 0x180b8f6f1: and ecx, eax
    rcx = t113;

    // 0x180b8f6f3: add ecx, ecx
    rcx = t114;

    // 0x180b8f6f5: lea edx, [r15 + rax]
    rdx = t115;

    // 0x180b8f6ff: and edx, r9d
    rdx = t116;

    // 0x180b8f702: neg ecx
    rcx = t117;

    // 0x180b8f704: add ecx, r15d
    rcx = t118;

    // 0x180b8f707: add ecx, 0x715064
    rcx = t119;

    // 0x180b8f70d: and ecx, r9d
    rcx = t120;

    // 0x180b8f710: mov r11, r15
    r11 = v5491;

    // 0x180b8f713: shr r11, 0x18
    r11 = t121;

    // 0x180b8f717: mov rsi, r15
    rsi = v5491;

    // 0x180b8f71a: shr rsi, 0x17
    rsi = t122;

    // 0x180b8f71e: and esi, 0xfff1da8a
    rsi = t123;

    // 0x180b8f729: setb r13b
    r13 = t124;

    // 0x180b8f731: seta dil
    rdi = t125;

    // 0x180b8f735: add r11d, r13d
    r11 = t126;

    // 0x180b8f73d: lea r10d, [r11 + rax]
    r10 = t127;

    // 0x180b8f741: mov edx, r10d
    rdx = t127;

    // 0x180b8f744: sub r10d, esi
    r10 = t128;

    // 0x180b8f747: sub r10d, edi
    r10 = t129;

    // 0x180b8f74a: mov ebx, r10d
    rbx = t129;

    // 0x180b8f74d: shl r10, 0x18
    r10 = t130;

    // 0x180b8f751: or rcx, r10
    rcx = t131;

    // 0x180b8f754: and edx, r9d
    rdx = t132;

    // 0x180b8f757: and ebx, r9d
    rbx = t133;

    // 0x180b8f75a: mov r10, r15
    r10 = v5491;

    // 0x180b8f75d: shr r10, 0x30
    r10 = t134;

    // 0x180b8f761: shr r15, 0x2f
    r15 = t135;

    // 0x180b8f765: and r15d, 0x18a58
    r15 = t136;

    // 0x180b8f771: setb r14b
    r14 = t137;

    // 0x180b8f77e: sete al
    rax = t138;

    // 0x180b8f781: and eax, r13d
    rax = t139;

    // 0x180b8f784: or eax, r14d
    rax = t140;

    // 0x180b8f787: or esi, edi
    rsi = t141;

    // 0x180b8f789: neg esi
    rsi = t142;

    // 0x180b8f794: sete r11b
    r11 = t143;

    // 0x180b8f798: and r11d, edi
    r11 = t144;

    // 0x180b8f79f: seta sil
    rsi = t145;

    // 0x180b8f7a3: or esi, r11d
    rsi = t146;

    // 0x180b8f7a6: or esi, r15d
    rsi = t147;

    // 0x180b8f7a9: add eax, r10d
    rax = t148;

    // 0x180b8f7ac: sub eax, esi
    rax = t149;

    // 0x180b8f7ae: add eax, 0x452c
    rax = t150;

    // 0x180b8f7b3: shl rax, 0x30
    rax = t151;

    // 0x180b8f7c1: and rcx, rdx
    rcx = t152;

    // 0x180b8f7c4: or rcx, rax
    rcx = t153;

    // 0x180b8f7c7: sub r12, r8
    r12 = t154;

    // 0x180b8f7ca: mov r14, qword ptr [rbp - 0x90]
    r14 = v3238;

    // 0x180b8f7d1: lea rdx, [r8 + r14]
    rdx = v5485;

    // 0x180b8f7d5: sub rcx, rdx
    rcx = t155;

    // 0x180b8f7dd: add rdx, rcx
    rdx = v5894;

    // 0x180b8f7e0: mov rdi, rdx
    rdi = v5908;

    // 0x180b8f7e3: sub r12, rcx
    r12 = v5884;

    // 0x180b8f7ed: mov r15, qword ptr [rbp - 0x68]
    r15 = v3184;

    // 0x180b8f7f1: or eax, r15d
    rax = t156;

    // 0x180b8f7f4: lea r10d, [r14 + r15]
    r10 = t157;

    // 0x180b8f7f8: mov ecx, r10d
    rcx = t157;

    // 0x180b8f803: add rdi, r12
    rdi = v5916;

    // 0x180b8f80a: mov eax, r15d
    rax = t158;

    // 0x180b8f80d: and eax, r9d
    rax = t159;

    // 0x180b8f810: and ecx, r9d
    rcx = t160;

    // 0x180b8f816: mov r11, r14
    r11 = v5892;

    // 0x180b8f81d: mov rsi, r15
    rsi = v5939;

    // 0x180b8f820: shr rsi, 0x18
    rsi = t161;

    // 0x180b8f824: mov edx, esi
    rdx = t162;

    // 0x180b8f826: and edx, r9d
    rdx = t163;

    // 0x180b8f829: lea ebx, [r11 + rsi]
    rbx = t164;

    // 0x180b8f82d: or esi, r11d
    rsi = t165;

    // 0x180b8f83e: seta dil
    rdi = t166;

    // 0x180b8f842: add ebx, r8d
    rbx = t164;

    // 0x180b8f845: mov r13d, ebx
    r13 = t164;

    // 0x180b8f848: and r13d, r9d
    r13 = t167;

    // 0x180b8f84d: sub ebx, edi
    rbx = t168;

    // 0x180b8f84f: and r9d, ebx
    r9 = t169;

    // 0x180b8f852: shl rbx, 0x18
    rbx = t170;

    // 0x180b8f856: or r10, rbx
    r10 = v6128;

    // 0x180b8f85d: mov rbx, r15
    rbx = v5939;

    // 0x180b8f860: shr rbx, 0x30
    rbx = t171;

    // 0x180b8f867: or ecx, ebx
    rcx = t172;

    // 0x180b8f88a: seta al
    rax = t173;

    // 0x180b8f88d: add esi, edi
    rsi = t174;

    // 0x180b8f88f: neg esi
    rsi = t175;

    // 0x180b8f89a: sete r8b
    r8 = t176;

    // 0x180b8f89e: and r8d, edi
    r8 = t177;

    // 0x180b8f8a1: or r8d, eax
    r8 = t178;

    // 0x180b8f8a4: add r8d, ecx
    r8 = t179;

    // 0x180b8f8a7: add r14d, ebx
    r14 = t180;

    // 0x180b8f8aa: add r14d, edx
    r14 = t180;

    // 0x180b8f8ad: sub r14d, r8d
    r14 = t181;

    // 0x180b8f8ba: and r10, rcx
    r10 = t182;

    // 0x180b8f8bd: shl r14, 0x30
    r14 = t183;

    // 0x180b8f8c1: or r10, r14
    r10 = t184;

    // 0x180b8f8c4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5918;

    // 0x180b8f8c8: sub rdx, r12
    rdx = v6348;

    // 0x180b8f8cb: mov rax, qword ptr [rbp - 8]
    rax = v4941;

    // 0x180b8f8cf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5292;

    // 0x180b8f8d3: or rcx, rax
    rcx = v6358;

    // 0x180b8f8da: mov rax, qword ptr [rbp - 0x98]
    rax = v2907;

    // 0x180b8f8e1: or rax, rcx
    rax = v6380;

    // 0x180b8f8e4: or rax, qword ptr [rbp - 0x70]
    rax = v6382;

    // 0x180b8f8e8: sub r15, r10
    r15 = t185;

    // 0x180b8f8eb: imul r15, rax
    r15 = v6396;

    // 0x180b8f8ef: add r15, r10
    r15 = t186;

    // 0x180b8f8f6: mov rax, qword ptr [rbp - 0x28]
    rax = v5966;

    // 0x180b8f8fa: sub r10, rax
    r10 = t187;

    // 0x180b8f8fd: mov r12, qword ptr [rbp - 0x50]
    r12 = v4464;

    // 0x180b8f905: add rax, r10
    rax = v6427;

    // 0x180b8f908: mov rcx, rax
    rcx = v6443;

    // 0x180b8f90b: mov rax, rdx
    rax = v6350;

    // 0x180b8f90e: sub rax, r10
    rax = v6453;

    // 0x180b8f911: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5432;

    // 0x180b8f91c: add rax, rcx
    rax = v6451;

    // 0x180b8f92d: mov r9, qword ptr [rbp - 0x30]
    r9 = v3366;

    // 0x180b8f934: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3156;

    // 0x180b8f93b: sub rdx, rcx
    rdx = t188;

    // 0x180b8f948: add rax, rdx
    rax = t189;

    // 0x180b8f94b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3789;

    // 0x180b8f94f: imul rdx, rax
    rdx = t190;

    // 0x180b8f960: add rcx, rdx
    rcx = t191;

    // 0x180b8f963: sub rsi, rcx
    rsi = t192;

    // 0x180b8f970: add rdi, rsi
    rdi = t193;

    // 0x180b8f978: add rdx, rdi
    rdx = v6521;

    // 0x180b8f97b: sub rax, rdx
    rax = t194;

    // 0x180b8f97e: mov r14, qword ptr [rbp - 0x20]
    r14 = v4167;

    // 0x180b8f982: mov rdx, r14
    rdx = v6580;

    // 0x180b8f996: sub rsi, rcx
    rsi = t195;

    // 0x180b8f999: sub rsi, rdi
    rsi = v6597;

    // 0x180b8f99c: sub rsi, rdx
    rsi = v6605;

    // 0x180b8f9a9: add r8, rsi
    r8 = t196;

    // 0x180b8f9ac: add rdi, rcx
    rdi = v6534;

    // 0x180b8f9af: sub rax, rdx
    rax = v6572;

    // 0x180b8f9b2: add rdi, rdx
    rdi = v6631;

    // 0x180b8f9b9: sub rax, r8
    rax = v6639;

    // 0x180b8f9bc: add rdi, r8
    rdi = v6647;

    // 0x180b8f9c9: add r10, rdi
    r10 = t197;

    // 0x180b8f9d0: add r10, rax
    r10 = v6677;

    // 0x180b8f9e9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3197;

    // 0x180b8f9ed: mov rsi, rdx
    rsi = v6723;

    // 0x180b8f9f0: shr rsi, cl
    rsi = t198;

    // 0x180b8f9f3: mov r11, qword ptr [rbp - 0x108]
    r11 = v3171;

    // 0x180b8f9fa: sub r11, rsi
    r11 = t199;

    // 0x180b8f9fd: mov rdi, r11
    rdi = v6736;

    // 0x180b8fa00: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5330;

    // 0x180b8fa07: imul rdi, r15
    rdi = v6744;

    // 0x180b8fa15: mov r13, qword ptr [rbp - 0x110]
    r13 = v3223;

    // 0x180b8fa1c: imul r9, r13
    r9 = t200;

    // 0x180b8fa20: mov r8d, r9d
    r8 = t201;

    // 0x180b8fa23: sub r8, rsi
    r8 = t202;

    // 0x180b8fa26: sub r8, rdi
    r8 = t203;

    // 0x180b8fa29: sub r11, rdi
    r11 = t204;

    // 0x180b8fa2c: add rdi, rsi
    rdi = t205;

    // 0x180b8fa2f: mov rcx, r12
    rcx = v6437;

    // 0x180b8fa36: add rdi, r8
    rdi = v6787;

    // 0x180b8fa39: sub r11, r8
    r11 = v6779;

    // 0x180b8fa40: add r11, rdi
    r11 = v6801;

    // 0x180b8fa43: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2822;

    // 0x180b8fa4a: or r8, r12
    r8 = v6829;

    // 0x180b8fa4d: or r8, qword ptr [rbp - 0x10]
    r8 = v6831;

    // 0x180b8fa51: or r8, r14
    r8 = v6838;

    // 0x180b8fa54: or r8, qword ptr [rbp - 0x70]
    r8 = v6845;

    // 0x180b8fa58: sub rdx, rsi
    rdx = t206;

    // 0x180b8fa5b: imul r8, rdx
    r8 = v6859;

    // 0x180b8fa5f: add r8, rsi
    r8 = t207;

    // 0x180b8fa62: mov rdx, r8
    rdx = v6871;

    // 0x180b8fa65: mov r8, qword ptr [rbp - 0x40]
    r8 = v3210;

    // 0x180b8fa69: mov rsi, r8
    rsi = v6881;

    // 0x180b8fa7c: imul r15, rsi
    r15 = v6895;

    // 0x180b8fa83: mov r12, r15
    r12 = v6903;

    // 0x180b8fa86: mov r15, qword ptr [rbp - 0x100]
    r15 = v3326;

    // 0x180b8fa9a: sub rsi, r15
    rsi = v6935;

    // 0x180b8faa1: add r15, rax
    r15 = v6907;

    // 0x180b8fab1: add rdi, rsi
    rdi = v6955;

    // 0x180b8fab4: mov r15, qword ptr [rbp - 0x78]
    r15 = v5050;

    // 0x180b8fab8: or r15, qword ptr [rbp - 8]
    r15 = v4941;

    // 0x180b8fabc: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2907;

    // 0x180b8fac3: mov rax, qword ptr [rbp - 0xc8]
    rax = v5279;

    // 0x180b8facd: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4576;

    // 0x180b8fad4: or r14, qword ptr [rbp - 0xe0]
    r14 = t208;

    // 0x180b8fadb: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x180b8fae2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5211;

    // 0x180b8faea: mov r14, qword ptr [rbp - 0x48]
    r14 = v5454;

    // 0x180b8faf3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6469;

    // 0x180b8fb0c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6408;

    // 0x180b8fb28: setne dl
    rdx = t209;

    // 0x180b8fb2b: or dl, sil
    rdx = t210;

    // 0x180b8fb2e: and dl, al
    rdx = t211;

    // 0x180b8fb3a: imul rsi, r13
    rsi = t212;

    // 0x180b8fb3e: movzx edx, dl
    rdx = t213;

    // 0x180b8fb41: or rdx, r15
    rdx = v7136;

    // 0x180b8fb44: imul rsi, rdx
    rsi = t214;

    // 0x180b8fb48: add rsi, r9
    rsi = t215;

    // 0x180b8fb5d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3079;

    // 0x180b8fb6e: mov rax, qword ptr [rbp - 0x20]
    rax = v4167;

    // 0x180b8fb80: sub rdx, rcx
    rdx = v7194;

    // 0x180b8fb83: mov r14, qword ptr [rbp - 0x88]
    r14 = v4600;

    // 0x180b8fb8e: mov rdi, r8
    rdi = v6881;

    // 0x180b8fb9b: mov r11, r8
    r11 = v6881;

    // 0x180b8fbb0: mov r9, r8
    r9 = v7262;

    // 0x180b8fbb7: or rsi, r9
    rsi = v7272;

    // 0x180b8fbed: or r8, rsi
    r8 = v7345;

    // 0x180b8fbf0: sub r8, rcx
    r8 = v7352;

    // 0x180b8fbf3: sub r8, rdx
    r8 = v7359;

    // 0x180b8fc00: add rsi, r8
    rsi = v7375;

    // 0x180b8fc03: add rdx, rcx
    rdx = v7190;

    // 0x180b8fc10: add rcx, rdx
    rcx = v7393;

    // 0x180b8fc17: add rcx, rsi
    rcx = v7395;

    // 0x180b8fc22: mov r9, qword ptr [rbp - 0x118]
    r9 = v3674;

    // 0x180b8fc29: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4671;

    // 0x180b8fc30: sub rcx, r9
    rcx = t216;

    // 0x180b8fc3d: add rdx, rcx
    rdx = t217;

    // 0x180b8fc4e: mov r11, qword ptr [rbp - 0x58]
    r11 = v3789;

    // 0x180b8fc52: imul rcx, r11
    rcx = t218;

    // 0x180b8fc56: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2952;

    // 0x180b8fc5d: add rcx, rsi
    rcx = t219;

    // 0x180b8fc60: sub rsi, r9
    rsi = t220;

    // 0x180b8fc63: mov rdi, rsi
    rdi = v7470;

    // 0x180b8fc66: sub rdi, rdx
    rdi = v7478;

    // 0x180b8fc73: add r8, rdi
    r8 = t221;

    // 0x180b8fc7b: add rsi, qword ptr [rbp - 0xd8]
    rsi = t222;

    // 0x180b8fc82: sub rsi, rdx
    rsi = v7502;

    // 0x180b8fc85: sub rsi, r8
    rsi = v7510;

    // 0x180b8fc92: add rdi, rsi
    rdi = t223;

    // 0x180b8fc9a: mov rsi, r9
    rsi = v7426;

    // 0x180b8fc9d: add rsi, r10
    rsi = t224;

    // 0x180b8fca0: add rsi, rdx
    rsi = v7542;

    // 0x180b8fca3: add rsi, r8
    rsi = v7550;

    // 0x180b8fcb0: add rdx, rsi
    rdx = t225;

    // 0x180b8fcb3: add rdx, rdi
    rdx = v7568;

    // 0x180b8fcc8: imul rdx, r11
    rdx = t226;

    // 0x180b8fcd6: add rsi, rdx
    rsi = t227;

    // 0x180b8fcde: sub rdx, rsi
    rdx = v7597;

    // 0x180b8fceb: add rdi, rdx
    rdi = t228;

    // 0x180b8fcf2: sub rdx, rdi
    rdx = v7615;

    // 0x180b8fcff: add r8, rdx
    r8 = t229;

    // 0x180b8fd07: sub rdx, r8
    rdx = v7637;

    // 0x180b8fd14: add r9, rdx
    r9 = t230;

    // 0x180b8fd1b: sub rdx, r9
    rdx = v7659;

    // 0x180b8fd28: add r10, rdx
    r10 = t231;

    // 0x180b8fd2f: add rcx, rsi
    rcx = v7462;

    // 0x180b8fd32: add rcx, rdi
    rcx = v7703;

    // 0x180b8fd35: add rcx, r8
    rcx = v7711;

    // 0x180b8fd38: add rcx, r9
    rcx = v7719;

    // 0x180b8fd3b: add rcx, r10
    rcx = v7727;

    // 0x180b8fd48: add rax, rcx
    rax = t232;

    // 0x180b8fd4b: add rax, qword ptr [rbp - 0x80]
    rax = t233;

    // 0x180b8fd56: pop rbp
    rbp = v2057;

    // 0x1803c438a: mov rsp, r12
    rsp = v7014;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7029;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7042;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6689;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6821;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7077;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6879;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6977;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7149;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v7803;

    // 0x180185aa0: mov rbx, rcx
    rbx = v7801;

    // 0x180185aad: mov rdx, rcx
    rdx = v7801;

    // 0x180185ab0: imul rdx, rax
    rdx = t234;

    // 0x180185ab4: mov r15, rdx
    r15 = v7953;

    // 0x180185ab7: shr r15, 0x20
    r15 = t235;

    // 0x180185abb: mov rcx, rdx
    rcx = v7953;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t236;

    // 0x180185ac2: shr r15, cl
    r15 = t237;

    // 0x180185ac5: xor r15, rdx
    r15 = t238;

    // 0x180185ac8: imul r15, rax
    r15 = t239;

    // 0x180185acc: xor r15, rbx
    r15 = t240;

    // 0x180185ad9: imul rax, r15
    rax = t241;

    // 0x180185ae4: neg rax
    rax = t242;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t243;

    // 0x180185b00: neg rax
    rax = t244;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t245;

    // 0x180185b1c: neg rax
    rax = t246;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t247;

    // 0x180185b38: neg rax
    rax = t248;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t249;

    // 0x180185b57: xor r8, rbx
    r8 = t250;

    // 0x180185b5a: xor r8, rax
    r8 = t251;

    // 0x180185b67: imul rax, r15
    rax = t252;

    // 0x180185b72: sub r9, rax
    r9 = t253;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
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
    *(uint8_t*)0x7fff001fee7f = t261;
    *(uint8_t*)0x7fff001fee7e = t262;
    *(uint8_t*)0x7fff001fee7d = t263;
    *(uint8_t*)0x7fff001fee7c = t264;
    *(uint8_t*)0x7fff001fee7b = t265;
    *(uint8_t*)0x7fff001fee7a = t266;
    *(uint8_t*)0x7fff001fee79 = t267;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t268;
    *(uint8_t*)0x7fff001fee26 = t269;
    *(uint8_t*)0x7fff001fee25 = t270;
    *(uint8_t*)0x7fff001fee24 = t271;
    *(uint8_t*)0x7fff001fee23 = t272;
    *(uint8_t*)0x7fff001fee22 = t273;
    *(uint8_t*)0x7fff001fee21 = t274;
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
    *(uint8_t*)0x7fff001feebf = t275;
    *(uint8_t*)0x7fff001feebe = t276;
    *(uint8_t*)0x7fff001feebd = t277;
    *(uint8_t*)0x7fff001feebc = t278;
    *(uint8_t*)0x7fff001feebb = t279;
    *(uint8_t*)0x7fff001feeba = t280;
    *(uint8_t*)0x7fff001feeb9 = t281;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t282;
    *(uint8_t*)0x7fff001feec6 = t283;
    *(uint8_t*)0x7fff001feec5 = t284;
    *(uint8_t*)0x7fff001feec4 = t285;
    *(uint8_t*)0x7fff001feec3 = t286;
    *(uint8_t*)0x7fff001feec2 = t287;
    *(uint8_t*)0x7fff001feec1 = t288;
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
    *(uint8_t*)0x7fff001feee7 = t289;
    *(uint8_t*)0x7fff001feee6 = t290;
    *(uint8_t*)0x7fff001feee5 = t291;
    *(uint8_t*)0x7fff001feee4 = t292;
    *(uint8_t*)0x7fff001feee3 = t293;
    *(uint8_t*)0x7fff001feee2 = t294;
    *(uint8_t*)0x7fff001feee1 = t295;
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
    *(uint8_t*)0x7fff001feeff = t296;
    *(uint8_t*)0x7fff001feefe = t297;
    *(uint8_t*)0x7fff001feefd = t298;
    *(uint8_t*)0x7fff001feefc = t299;
    *(uint8_t*)0x7fff001feefb = t300;
    *(uint8_t*)0x7fff001feefa = t301;
    *(uint8_t*)0x7fff001feef9 = t302;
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
    *(uint8_t*)0x7fff001fef0f = t303;
    *(uint8_t*)0x7fff001fef0e = t304;
    *(uint8_t*)0x7fff001fef0d = t305;
    *(uint8_t*)0x7fff001fef0c = t306;
    *(uint8_t*)0x7fff001fef0b = t307;
    *(uint8_t*)0x7fff001fef0a = t308;
    *(uint8_t*)0x7fff001fef09 = t309;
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
    *(uint8_t*)0x7fff001fef37 = t310;
    *(uint8_t*)0x7fff001fef36 = t311;
    *(uint8_t*)0x7fff001fef35 = t312;
    *(uint8_t*)0x7fff001fef34 = t313;
    *(uint8_t*)0x7fff001fef33 = t314;
    *(uint8_t*)0x7fff001fef32 = t315;
    *(uint8_t*)0x7fff001fef31 = t316;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t317;
    *(uint8_t*)0x7fff001fef66 = t318;
    *(uint8_t*)0x7fff001fef65 = t319;
    *(uint8_t*)0x7fff001fef64 = t320;
    *(uint8_t*)0x7fff001fef63 = t321;
    *(uint8_t*)0x7fff001fef62 = t322;
    *(uint8_t*)0x7fff001fef61 = t323;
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
    *(uint8_t*)0x7fff001fef7f = t324;
    *(uint8_t*)0x7fff001fef7e = t325;
    *(uint8_t*)0x7fff001fef7d = t326;
    *(uint8_t*)0x7fff001fef7c = t327;
    *(uint8_t*)0x7fff001fef7b = t328;
    *(uint8_t*)0x7fff001fef7a = t329;
    *(uint8_t*)0x7fff001fef79 = t330;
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
    *(uint8_t*)0x7fff001fefbf = t331;
    *(uint8_t*)0x7fff001fefbe = t332;
    *(uint8_t*)0x7fff001fefbd = t333;
    *(uint8_t*)0x7fff001fefbc = t334;
    *(uint8_t*)0x7fff001fefbb = t335;
    *(uint8_t*)0x7fff001fefba = t336;
    *(uint8_t*)0x7fff001fefb9 = t337;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180391168: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814f37a0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814f37b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b8ee1e: push rbp
    *(uint8_t*)0x7fff001fee37 = t331;
    *(uint8_t*)0x7fff001fee36 = t332;
    *(uint8_t*)0x7fff001fee35 = t333;
    *(uint8_t*)0x7fff001fee34 = t334;
    *(uint8_t*)0x7fff001fee33 = t335;
    *(uint8_t*)0x7fff001fee32 = t336;
    *(uint8_t*)0x7fff001fee31 = t337;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b8ee52: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfdfb9c6404af0789;

    // 0x180b8ee59: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2822;

    // 0x180b8ee6d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfdfb9c6404af078a;

    // 0x180b8eea5: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x9461003b0b0d6099;

    // 0x180b8eeaf: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2907;

    // 0x180b8eec2: cmp r15, r10
    *(bytes<0>*)<sym> = 0x9461003b0b0d609a;

    // 0x180b8eec8: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2939;

    // 0x180b8eed1: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v2952;

    // 0x180b8ef0e: cmp r15, r11
    *(bytes<0>*)<sym> = 0x792fce8e3bb19bbc;

    // 0x180b8ef27: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xae;
    *(uint8_t*)0x7fff001fed8e = 0x8e;
    *(uint8_t*)0x7fff001fed8d = 0x23;
    *(uint8_t*)0x7fff001fed8c = 0xe3;
    *(uint8_t*)0x7fff001fed8b = 0x5b;
    *(uint8_t*)0x7fff001fed8a = 0x8e;
    *(uint8_t*)0x7fff001fed89 = 0x11;
    *(uint64_t*)0x7fff001fed88 = v3079;

    // 0x180b8ef35: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3037;

    // 0x180b8ef41: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t338;
    *(uint8_t*)0x7fff001fee0e = t339;
    *(uint8_t*)0x7fff001fee0d = t340;
    *(uint8_t*)0x7fff001fee0c = t341;
    *(uint8_t*)0x7fff001fee0b = t342;
    *(uint8_t*)0x7fff001fee0a = t343;
    *(uint8_t*)0x7fff001fee09 = t344;
    *(uint64_t*)0x7fff001fee08 = v3117;

    // 0x180b8ef4a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t345;
    *(uint8_t*)0x7fff001fedee = t346;
    *(uint8_t*)0x7fff001feded = t347;
    *(uint8_t*)0x7fff001fedec = t348;
    *(uint8_t*)0x7fff001fedeb = t349;
    *(uint8_t*)0x7fff001fedea = t350;
    *(uint8_t*)0x7fff001fede9 = t351;
    *(uint64_t*)0x7fff001fede8 = v3130;

    // 0x180b8ef53: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t352;
    *(uint8_t*)0x7fff001fee1e = t353;
    *(uint8_t*)0x7fff001fee1d = t354;
    *(uint8_t*)0x7fff001fee1c = t355;
    *(uint8_t*)0x7fff001fee1b = t356;
    *(uint8_t*)0x7fff001fee1a = t357;
    *(uint8_t*)0x7fff001fee19 = t358;
    *(uint64_t*)0x7fff001fee18 = v3143;

    // 0x180b8ef5f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t359;
    *(uint8_t*)0x7fff001fed3e = t360;
    *(uint8_t*)0x7fff001fed3d = t361;
    *(uint8_t*)0x7fff001fed3c = t362;
    *(uint8_t*)0x7fff001fed3b = t363;
    *(uint8_t*)0x7fff001fed3a = t364;
    *(uint8_t*)0x7fff001fed39 = t365;
    *(uint64_t*)0x7fff001fed38 = v3156;

    // 0x180b8ef76: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t366;
    *(uint8_t*)0x7fff001fed2e = t367;
    *(uint8_t*)0x7fff001fed2d = t368;
    *(uint8_t*)0x7fff001fed2c = t369;
    *(uint8_t*)0x7fff001fed2b = t370;
    *(uint8_t*)0x7fff001fed2a = t371;
    *(uint8_t*)0x7fff001fed29 = t372;
    *(uint64_t*)0x7fff001fed28 = v3171;

    // 0x180b8ef85: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t373;
    *(uint8_t*)0x7fff001fedce = t374;
    *(uint8_t*)0x7fff001fedcd = t375;
    *(uint8_t*)0x7fff001fedcc = t376;
    *(uint8_t*)0x7fff001fedcb = t377;
    *(uint8_t*)0x7fff001fedca = t378;
    *(uint8_t*)0x7fff001fedc9 = t379;
    *(uint64_t*)0x7fff001fedc8 = v3184;

    // 0x180b8ef91: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t380;
    *(uint8_t*)0x7fff001fedfe = t381;
    *(uint8_t*)0x7fff001fedfd = t382;
    *(uint8_t*)0x7fff001fedfc = t383;
    *(uint8_t*)0x7fff001fedfb = t384;
    *(uint8_t*)0x7fff001fedfa = t385;
    *(uint8_t*)0x7fff001fedf9 = t386;
    *(uint64_t*)0x7fff001fedf8 = v3197;

    // 0x180b8ef9d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3210;

    // 0x180b8efa9: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t387;
    *(uint8_t*)0x7fff001fed26 = t388;
    *(uint8_t*)0x7fff001fed25 = t389;
    *(uint8_t*)0x7fff001fed24 = t390;
    *(uint8_t*)0x7fff001fed23 = t391;
    *(uint8_t*)0x7fff001fed22 = t392;
    *(uint8_t*)0x7fff001fed21 = t393;
    *(uint64_t*)0x7fff001fed20 = v3223;

    // 0x180b8efbe: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3238;

    // 0x180b8f001: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3326;

    // 0x180b8f012: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3326;

    // 0x180b8f116: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x4c;
    *(uint8_t*)0x7fff001fee06 = 0x13;
    *(uint8_t*)0x7fff001fee05 = 0xb3;
    *(uint8_t*)0x7fff001fee04 = 0x8c;
    *(uint8_t*)0x7fff001fee03 = 0xac;
    *(uint8_t*)0x7fff001fee02 = 0xe0;
    *(uint8_t*)0x7fff001fee01 = 0x5b;
    *(uint64_t*)0x7fff001fee00 = v3366;

    // 0x180b8f128: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t394;
    *(uint8_t*)0x7fff001fed1e = t395;
    *(uint8_t*)0x7fff001fed1d = t396;
    *(uint8_t*)0x7fff001fed1c = t397;
    *(uint8_t*)0x7fff001fed1b = t398;
    *(uint8_t*)0x7fff001fed1a = t399;
    *(uint8_t*)0x7fff001fed19 = t400;
    *(uint64_t*)0x7fff001fed18 = v3674;

    // 0x180b8f17b: cmp r11, rcx
    *(bytes<0>*)<sym> = t401;

    // 0x180b8f186: and edx, esi
    *(bytes<0>*)<sym> = t402;

    // 0x180b8f188: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t403;
    *(uint8_t*)0x7fff001fedde = t404;
    *(uint8_t*)0x7fff001feddd = t405;
    *(uint8_t*)0x7fff001feddc = t406;
    *(uint8_t*)0x7fff001feddb = t407;
    *(uint8_t*)0x7fff001fedda = t408;
    *(uint8_t*)0x7fff001fedd9 = t409;
    *(uint64_t*)0x7fff001fedd8 = v3789;

    // 0x180b8f23d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4000;

    // 0x180b8f29a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x22f94fbbd01bba46;

    // 0x180b8f2c8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4167;

    // 0x180b8f2d6: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x56;
    *(uint8_t*)0x7fff001fed46 = 0xec;
    *(uint8_t*)0x7fff001fed45 = 0xe7;
    *(uint8_t*)0x7fff001fed44 = 0x26;
    *(uint8_t*)0x7fff001fed43 = 0x2f;
    *(uint8_t*)0x7fff001fed42 = 0xc1;
    *(uint8_t*)0x7fff001fed41 = 0xf7;
    *(uint64_t*)0x7fff001fed40 = v4196;

    // 0x180b8f3be: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4464;

    // 0x180b8f3c9: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t410;
    *(uint8_t*)0x7fff001fed56 = t411;
    *(uint8_t*)0x7fff001fed55 = t412;
    *(uint8_t*)0x7fff001fed54 = t413;
    *(uint8_t*)0x7fff001fed53 = t414;
    *(uint8_t*)0x7fff001fed52 = t415;
    *(uint8_t*)0x7fff001fed51 = t416;
    *(uint64_t*)0x7fff001fed50 = v4481;

    // 0x180b8f423: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t417;
    *(uint8_t*)0x7fff001fed66 = t418;
    *(uint8_t*)0x7fff001fed65 = t419;
    *(uint8_t*)0x7fff001fed64 = t420;
    *(uint8_t*)0x7fff001fed63 = t421;
    *(uint8_t*)0x7fff001fed62 = t422;
    *(uint8_t*)0x7fff001fed61 = t423;
    *(uint64_t*)0x7fff001fed60 = v4576;

    // 0x180b8f43a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4600;

    // 0x180b8f470: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t424;
    *(uint8_t*)0x7fff001fed4e = t425;
    *(uint8_t*)0x7fff001fed4d = t426;
    *(uint8_t*)0x7fff001fed4c = t427;
    *(uint8_t*)0x7fff001fed4b = t428;
    *(uint8_t*)0x7fff001fed4a = t429;
    *(uint8_t*)0x7fff001fed49 = t430;
    *(uint64_t*)0x7fff001fed48 = v4671;

    // 0x180b8f55f: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4941;

    // 0x180b8f5ad: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5a19f097dda018c4;

    // 0x180b8f5f0: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x60;
    *(uint8_t*)0x7fff001fed5e = 0xe1;
    *(uint8_t*)0x7fff001fed5d = 0x91;
    *(uint8_t*)0x7fff001fed5c = 0xeb;
    *(uint8_t*)0x7fff001fed5b = 0xef;
    *(uint8_t*)0x7fff001fed5a = 0xeb;
    *(uint8_t*)0x7fff001fed59 = 0x6e;
    *(uint64_t*)0x7fff001fed58 = v5108;

    // 0x180b8f62a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5050;

    // 0x180b8f635: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t431;
    *(uint8_t*)0x7fff001fedb6 = t432;
    *(uint8_t*)0x7fff001fedb5 = t433;
    *(uint8_t*)0x7fff001fedb4 = t434;
    *(uint8_t*)0x7fff001fedb3 = t435;
    *(uint8_t*)0x7fff001fedb2 = t436;
    *(uint8_t*)0x7fff001fedb1 = t437;
    *(uint64_t*)0x7fff001fedb0 = v5211;

    // 0x180b8f64a: mov ecx, esi
    *(bytes<0>*)<sym> = t438;

    // 0x180b8f64c: and ecx, eax
    *(bytes<0>*)<sym> = t439;

    // 0x180b8f65d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5279;

    // 0x180b8f667: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5292;

    // 0x180b8f66b: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180b8f680: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5330;

    // 0x180b8f6b5: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5412;

    // 0x180b8f6c0: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5432;

    // 0x180b8f6ce: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t440;
    *(uint8_t*)0x7fff001fedee = t441;
    *(uint8_t*)0x7fff001feded = t442;
    *(uint8_t*)0x7fff001fedec = t443;
    *(uint8_t*)0x7fff001fedeb = t444;
    *(uint8_t*)0x7fff001fedea = t445;
    *(uint8_t*)0x7fff001fede9 = t446;
    *(uint64_t*)0x7fff001fede8 = v5454;

    // 0x180b8f6ee: mov ecx, r15d
    *(bytes<0>*)<sym> = t447;

    // 0x180b8f6f1: and ecx, eax
    *(bytes<0>*)<sym> = t448;

    // 0x180b8f6f3: add ecx, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x180b8f6f5: lea edx, [r15 + rax]
    *(bytes<0>*)<sym> = t450;

    // 0x180b8f6ff: and edx, r9d
    *(bytes<0>*)<sym> = t451;

    // 0x180b8f702: neg ecx
    *(bytes<0>*)<sym> = t452;

    // 0x180b8f704: add ecx, r15d
    *(bytes<0>*)<sym> = t453;

    // 0x180b8f707: add ecx, 0x715064
    *(bytes<0>*)<sym> = t454;

    // 0x180b8f70d: and ecx, r9d
    *(bytes<0>*)<sym> = t455;

    // 0x180b8f71e: and esi, 0xfff1da8a
    *(bytes<0>*)<sym> = t456;

    // 0x180b8f727: cmp edx, eax
    *(bytes<0>*)<sym> = t457;

    // 0x180b8f72f: cmp ecx, edx
    *(bytes<0>*)<sym> = t458;

    // 0x180b8f735: add r11d, r13d
    *(bytes<0>*)<sym> = t459;

    // 0x180b8f73d: lea r10d, [r11 + rax]
    *(bytes<0>*)<sym> = t460;

    // 0x180b8f744: sub r10d, esi
    *(bytes<0>*)<sym> = t461;

    // 0x180b8f747: sub r10d, edi
    *(bytes<0>*)<sym> = t462;

    // 0x180b8f754: and edx, r9d
    *(bytes<0>*)<sym> = t463;

    // 0x180b8f757: and ebx, r9d
    *(bytes<0>*)<sym> = t464;

    // 0x180b8f765: and r15d, 0x18a58
    *(bytes<0>*)<sym> = t465;

    // 0x180b8f76f: cmp edx, eax
    *(bytes<0>*)<sym> = t466;

    // 0x180b8f777: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t467;

    // 0x180b8f781: and eax, r13d
    *(bytes<0>*)<sym> = t468;

    // 0x180b8f784: or eax, r14d
    *(bytes<0>*)<sym> = t469;

    // 0x180b8f787: or esi, edi
    *(bytes<0>*)<sym> = t470;

    // 0x180b8f789: neg esi
    *(bytes<0>*)<sym> = t471;

    // 0x180b8f78e: test esi, 0xffffff
    *(bytes<0>*)<sym> = t472;

    // 0x180b8f798: and r11d, edi
    *(bytes<0>*)<sym> = t473;

    // 0x180b8f79d: cmp ebx, edx
    *(bytes<0>*)<sym> = t474;

    // 0x180b8f7a3: or esi, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x180b8f7a6: or esi, r15d
    *(bytes<0>*)<sym> = t476;

    // 0x180b8f7a9: add eax, r10d
    *(bytes<0>*)<sym> = t477;

    // 0x180b8f7ac: sub eax, esi
    *(bytes<0>*)<sym> = t478;

    // 0x180b8f7ae: add eax, 0x452c
    *(bytes<0>*)<sym> = t479;

    // 0x180b8f7e6: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t480;
    *(uint8_t*)0x7fff001fee1e = t481;
    *(uint8_t*)0x7fff001fee1d = t482;
    *(uint8_t*)0x7fff001fee1c = t483;
    *(uint8_t*)0x7fff001fee1b = t484;
    *(uint8_t*)0x7fff001fee1a = t485;
    *(uint8_t*)0x7fff001fee19 = t486;
    *(uint64_t*)0x7fff001fee18 = v5918;

    // 0x180b8f7f1: or eax, r15d
    *(bytes<0>*)<sym> = t487;

    // 0x180b8f7f4: lea r10d, [r14 + r15]
    *(bytes<0>*)<sym> = t487;

    // 0x180b8f806: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t488;
    *(uint8_t*)0x7fff001fee0e = t489;
    *(uint8_t*)0x7fff001fee0d = t490;
    *(uint8_t*)0x7fff001fee0c = t491;
    *(uint8_t*)0x7fff001fee0b = t492;
    *(uint8_t*)0x7fff001fee0a = t493;
    *(uint8_t*)0x7fff001fee09 = t494;
    *(uint64_t*)0x7fff001fee08 = v5966;

    // 0x180b8f80a: mov eax, r15d
    *(bytes<0>*)<sym> = t487;

    // 0x180b8f80d: and eax, r9d
    *(bytes<0>*)<sym> = t495;

    // 0x180b8f810: and ecx, r9d
    *(bytes<0>*)<sym> = t496;

    // 0x180b8f824: mov edx, esi
    *(bytes<0>*)<sym> = t497;

    // 0x180b8f826: and edx, r9d
    *(bytes<0>*)<sym> = t498;

    // 0x180b8f829: lea ebx, [r11 + rsi]
    *(bytes<0>*)<sym> = t497;

    // 0x180b8f82d: or esi, r11d
    *(bytes<0>*)<sym> = t497;

    // 0x180b8f833: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b8f83b: cmp r10d, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x180b8f848: and r13d, r9d
    *(bytes<0>*)<sym> = t500;

    // 0x180b8f84d: sub ebx, edi
    *(bytes<0>*)<sym> = t501;

    // 0x180b8f84f: and r9d, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x180b8f867: or ecx, ebx
    *(bytes<0>*)<sym> = t503;

    // 0x180b8f86b: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b8f876: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b8f887: cmp r9d, r13d
    *(bytes<0>*)<sym> = t504;

    // 0x180b8f88d: add esi, edi
    *(bytes<0>*)<sym> = t505;

    // 0x180b8f88f: neg esi
    *(bytes<0>*)<sym> = t506;

    // 0x180b8f894: test esi, 0xffffff
    *(bytes<0>*)<sym> = t507;

    // 0x180b8f89e: and r8d, edi
    *(bytes<0>*)<sym> = t508;

    // 0x180b8f8a1: or r8d, eax
    *(bytes<0>*)<sym> = t509;

    // 0x180b8f8a4: add r8d, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x180b8f8a7: add r14d, ebx
    *(bytes<0>*)<sym> = t503;

    // 0x180b8f8ad: sub r14d, r8d
    *(bytes<0>*)<sym> = t511;

    // 0x180b8f8d6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6362;

    // 0x180b8f8f2: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t512;
    *(uint8_t*)0x7fff001fedce = t513;
    *(uint8_t*)0x7fff001fedcd = t514;
    *(uint8_t*)0x7fff001fedcc = t515;
    *(uint8_t*)0x7fff001fedcb = t516;
    *(uint8_t*)0x7fff001fedca = t517;
    *(uint8_t*)0x7fff001fedc9 = t518;
    *(uint64_t*)0x7fff001fedc8 = v6408;

    // 0x180b8f91f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t519;
    *(uint8_t*)0x7fff001fee1e = t520;
    *(uint8_t*)0x7fff001fee1d = t521;
    *(uint8_t*)0x7fff001fee1c = t522;
    *(uint8_t*)0x7fff001fee1b = t523;
    *(uint8_t*)0x7fff001fee1a = t524;
    *(uint8_t*)0x7fff001fee19 = t525;
    *(uint64_t*)0x7fff001fee18 = v6469;

    // 0x180b8fa20: mov r8d, r9d
    *(bytes<0>*)<sym> = t526;

    // 0x180b8fae6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t527;
    *(uint8_t*)0x7fff001fee46 = t528;
    *(uint8_t*)0x7fff001fee45 = t529;
    *(uint8_t*)0x7fff001fee44 = t530;
    *(uint8_t*)0x7fff001fee43 = t531;
    *(uint8_t*)0x7fff001fee42 = t532;
    *(uint8_t*)0x7fff001fee41 = t533;
    *(uint64_t*)0x7fff001fee40 = v7016;

    // 0x180b8faee: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t534;
    *(uint8_t*)0x7fff001fee7e = t535;
    *(uint8_t*)0x7fff001fee7d = t536;
    *(uint8_t*)0x7fff001fee7c = t537;
    *(uint8_t*)0x7fff001fee7b = t538;
    *(uint8_t*)0x7fff001fee7a = t539;
    *(uint8_t*)0x7fff001fee79 = t540;
    *(uint64_t*)0x7fff001fee78 = v7029;

    // 0x180b8faf7: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t541;
    *(uint8_t*)0x7fff001feebe = t542;
    *(uint8_t*)0x7fff001feebd = t543;
    *(uint8_t*)0x7fff001feebc = t544;
    *(uint8_t*)0x7fff001feebb = t545;
    *(uint8_t*)0x7fff001feeba = t546;
    *(uint8_t*)0x7fff001feeb9 = t547;
    *(uint64_t*)0x7fff001feeb8 = v7042;

    // 0x180b8fafc: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t548;
    *(uint8_t*)0x7fff001feec6 = t549;
    *(uint8_t*)0x7fff001feec5 = t550;
    *(uint8_t*)0x7fff001feec4 = t551;
    *(uint8_t*)0x7fff001feec3 = t552;
    *(uint8_t*)0x7fff001feec2 = t553;
    *(uint8_t*)0x7fff001feec1 = t554;
    *(uint64_t*)0x7fff001feec0 = v6689;

    // 0x180b8fb04: mov qword ptr [r12 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t555;
    *(uint8_t*)0x7fff001fef0e = t556;
    *(uint8_t*)0x7fff001fef0d = t557;
    *(uint8_t*)0x7fff001fef0c = t558;
    *(uint8_t*)0x7fff001fef0b = t559;
    *(uint8_t*)0x7fff001fef0a = t560;
    *(uint8_t*)0x7fff001fef09 = t561;
    *(uint64_t*)0x7fff001fef08 = v6821;

    // 0x180b8fb10: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t562;
    *(uint8_t*)0x7fff001fef36 = t563;
    *(uint8_t*)0x7fff001fef35 = t564;
    *(uint8_t*)0x7fff001fef34 = t565;
    *(uint8_t*)0x7fff001fef33 = t566;
    *(uint8_t*)0x7fff001fef32 = t567;
    *(uint8_t*)0x7fff001fef31 = t568;
    *(uint64_t*)0x7fff001fef30 = v7077;

    // 0x180b8fb18: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t569;
    *(uint8_t*)0x7fff001fef66 = t570;
    *(uint8_t*)0x7fff001fef65 = t571;
    *(uint8_t*)0x7fff001fef64 = t572;
    *(uint8_t*)0x7fff001fef63 = t573;
    *(uint8_t*)0x7fff001fef62 = t574;
    *(uint8_t*)0x7fff001fef61 = t575;
    *(uint64_t*)0x7fff001fef60 = v6879;

    // 0x180b8fb20: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6977;

    // 0x180b8fb3e: movzx edx, dl
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x180b8fb4b: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t578;
    *(uint8_t*)0x7fff001fefbe = t579;
    *(uint8_t*)0x7fff001fefbd = t580;
    *(uint8_t*)0x7fff001fefbc = t581;
    *(uint8_t*)0x7fff001fefbb = t582;
    *(uint8_t*)0x7fff001fefba = t583;
    *(uint8_t*)0x7fff001fefb9 = t584;
    *(uint64_t*)0x7fff001fefb8 = v7149;

    // 0x180b8fba4: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b8fbbe: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b8fc1a: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7407;

    // 0x180b8fcb6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t585;
    *(uint8_t*)0x7fff001fefe6 = t586;
    *(uint8_t*)0x7fff001fefe5 = t587;
    *(uint8_t*)0x7fff001fefe4 = t588;
    *(uint8_t*)0x7fff001fefe3 = t589;
    *(uint8_t*)0x7fff001fefe2 = t590;
    *(uint8_t*)0x7fff001fefe1 = t591;
    *(uint64_t*)0x7fff001fefe0 = v7576;

    // 0x1803c438d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x43;
    *(uint64_t*)0x7fff001fee38 = 0x1803c4392;

    // 0x1803c439a: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x43;
    *(uint64_t*)0x7fff001feff8 = 0x1803c439f;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t592;
    *(uint8_t*)0x7fff001feff6 = t593;
    *(uint8_t*)0x7fff001feff5 = t594;
    *(uint8_t*)0x7fff001feff4 = t595;
    *(uint8_t*)0x7fff001feff3 = t596;
    *(uint8_t*)0x7fff001feff2 = t597;
    *(uint8_t*)0x7fff001feff1 = t598;
    *(uint64_t*)0x7fff001feff0 = v7809;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t599;
    *(uint8_t*)0x7fff001fefee = t600;
    *(uint8_t*)0x7fff001fefed = t601;
    *(uint8_t*)0x7fff001fefec = t602;
    *(uint8_t*)0x7fff001fefeb = t603;
    *(uint8_t*)0x7fff001fefea = t604;
    *(uint8_t*)0x7fff001fefe9 = t605;
    *(uint64_t*)0x7fff001fefe8 = v7813;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7823;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t606;
    *(uint8_t*)0x7fff001fefde = t607;
    *(uint8_t*)0x7fff001fefdd = t608;
    *(uint8_t*)0x7fff001fefdc = t609;
    *(uint8_t*)0x7fff001fefdb = t610;
    *(uint8_t*)0x7fff001fefda = t611;
    *(uint8_t*)0x7fff001fefd9 = t612;
    *(uint64_t*)0x7fff001fefd8 = v7829;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t613;
    *(uint8_t*)0x7fff001fefd6 = t614;
    *(uint8_t*)0x7fff001fefd5 = t615;
    *(uint8_t*)0x7fff001fefd4 = t616;
    *(uint8_t*)0x7fff001fefd3 = t617;
    *(uint8_t*)0x7fff001fefd2 = t618;
    *(uint8_t*)0x7fff001fefd1 = t619;
    *(uint64_t*)0x7fff001fefd0 = v7787;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t620;
    *(uint8_t*)0x7fff001fefce = t621;
    *(uint8_t*)0x7fff001fefcd = t622;
    *(uint8_t*)0x7fff001fefcc = t623;
    *(uint8_t*)0x7fff001fefcb = t624;
    *(uint8_t*)0x7fff001fefca = t625;
    *(uint8_t*)0x7fff001fefc9 = t626;
    *(uint64_t*)0x7fff001fefc8 = v7821;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;
```
