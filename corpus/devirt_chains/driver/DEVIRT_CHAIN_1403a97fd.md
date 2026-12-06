# Devirtualized pseudocode — chain driver_1403a97fd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a97fd` |
| seed | `0x1a414df05f44d616` |
| insns_emulated | `3788` |
| expected_insns | `1292` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x68b8593b3d2b670e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1204 |
| raw mem_writes | 6407 |
| stmts after lifting | 2881 |
| constant-only writes before fold | 1633 |
| constant-only writes after fold  | 1633 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 882 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x598286230c4c21a0
   rcx = 0xed06cddff31ffb24
   rdx = 0x68b8593b3d2b5440
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x68b8593b3d2b6710
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = zext<?>(v3278)
    t3 = concat(extract<63:8>(v3279), 0x1)
    t4 = (v4330 - v4309)
    t5 = (v4287 + v4343)
    t6 = (v4852 - v4359)
    t7 = (v6039 ^ v6035)
    t8 = (v6041 * v6035)
    t9 = (v6052 >> 0x3c)
   t10 = (v6061 >> 0x20)
   t11 = (v6063 >> (zext<64>(extract<7:0>(v6054)) & 0x3f))
   t12 = (v6070 ^ v6048)
   t13 = (v6086 ^ v6084)
   t14 = (v6090 * v6084)
   t15 = (v6101 >> 0x3c)
   t16 = (v6110 >> 0x20)
   t17 = (v6112 >> (zext<64>(extract<7:0>(v6103)) & 0x3f))
   t18 = (v6077 * v6035)
   t19 = (v6119 ^ v6097)
   t20 = (v6130 * v6084)
   t21 = (v6126 ^ v6137)
   t22 = (v6150 ^ v6148)
   t23 = (v6152 * v6148)
   t24 = (v6163 >> 0x3c)
   t25 = (v6172 >> 0x20)
   t26 = (v6174 >> (zext<64>(extract<7:0>(v6165)) & 0x3f))
   t27 = (v6188 ^ v6141)
   t28 = (v6181 ^ v6159)
   t29 = (v6210 * v6148)
   t30 = (v6217 ^ v6137)
   t31 = (v6228 ^ v6221)
   t32 = (v6252 ^ v6250)
   t33 = (v6254 * v6250)
   t34 = (v6265 >> 0x3c)
   t35 = (v6274 >> 0x20)
   t36 = (v6276 >> (zext<64>(extract<7:0>(v6267)) & 0x3f))
   t37 = (v6283 ^ v6261)
   t38 = (v6290 * v6250)
   t39 = (v6297 ^ v6137)
   t40 = (v6308 ^ v6301)
   t41 = (v6354 | v6197)
   t42 = (v6356 | v6310)
   t43 = concat(0x0, ((v6375 == 1) ? 0x1 : 0x0))
   t44 = (v6381 ^ v6379)
   t45 = (v6383 * v6379)
   t46 = (v6394 >> 0x3c)
   t47 = (v6403 >> 0x20)
   t48 = (v6405 >> (zext<64>(extract<7:0>(v6396)) & 0x3f))
   t49 = (v6412 ^ v6390)
   t50 = (v6419 * v6379)
   t51 = (v6426 ^ v6137)
   t52 = (v6448 - v5934)
   t53 = (v6450 - v6003)
   t54 = (v6469 - v6350)
   t55 = (v6496 + v6488)
   t56 = zext<?>(v6506)
   t57 = (v6498 * v6507)
   t58 = (v6542 + v6525)
   t59 = (v6558 - v6550)
   t60 = (v6950 + v6952)
   t61 = (v7065 - v6525)
   t62 = (v7073 - v7081)
   t63 = (v7091 + v7083)
   t64 = (v7109 + v6525)
   t65 = (v7117 + v7081)
   t66 = (v7133 + v7125)
   t67 = zext<?>(v7190)
   t68 = zext<?>(v7193)
   t69 = zext<?>(v7201)
   t70 = zext<?>(v7210)
   t71 = zext<?>(v7215)
   t72 = zext<?>(v7223)
   t73 = zext<?>(v7232)
   t74 = zext<?>(v7241)
   t75 = zext<?>(v7250)
   t76 = (v7260 >> 0x19)
   t77 = (v7269 >> 0x18)
   t78 = zext<?>(v7278)
   t79 = concat(0x0, ((v7295 == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, (((~(v7312) & ~(v7316)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v7320)
   t82 = zext<?>(v7331)
   t83 = zext<?>(v7336)
   t84 = zext<?>(v7344)
   t85 = zext<?>(v7353)
   t86 = zext<?>(v7362)
   t87 = (v7354 << 0x19)
   t88 = (v7251 | v7370)
   t89 = (v7384 >> 0x32)
   t90 = (v7393 >> 0x31)
   t91 = zext<?>(v7402)
   t92 = concat(0x0, ((v7419 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, ((v7439 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v7443)
   t95 = zext<?>(v7451)
   t96 = zext<?>(v7466)
   t97 = concat(0x0, ((v7472 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v7476)
   t99 = concat(0x0, (((~(v7493) & ~(v7497)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v7501)
  t101 = zext<?>(v7509)
  t102 = zext<?>(v7517)
  t103 = zext<?>(v7526)
  t104 = (v7377 & v7535)
  t105 = zext<?>(v7544)
  t106 = (v7545 << 0x32)
  t107 = (v7537 | v7553)
  t108 = (v7567 * v7569)
  t109 = (v7571 - v7560)
  t110 = (v7583 + v7560)
  t111 = (v7569 - v7587)
  t112 = (v7609 - v7587)
  t113 = (v7595 - v7633)
  t114 = (v7619 - v7629)
  t115 = (v7658 - v7654)
  t116 = (v7674 & v7188)
  t117 = (v7676 + v7676)
  t118 = (v7691 + v7188)
  t119 = (v7693 - v7683)
  t120 = (v7633 + v7587)
  t121 = (v7666 * v6507)
  t122 = (v7654 + v7713)
  t123 = (v7705 + v7717)
  t124 = (v7695 & v7727)
  t125 = (v7736 >> 0x29)
  t126 = (v7745 >> 0x28)
  t127 = zext<?>(v7754)
  t128 = zext<?>(v7770)
  t129 = (v7697 & v7727)
  t130 = zext<?>(v7794)
  t131 = (v7779 - v7587)
  t132 = zext<?>(v7811)
  t133 = (v7812 << 0x29)
  t134 = (v7803 + v7820)
  t135 = (v7835 - v7629)
  t136 = (v7843 - v7654)
  t137 = (v7851 - v7713)
  t138 = (v7867 - v7717)
  t139 = (v7719 + v7879)
  t140 = (v7869 - v7879)
  t141 = (v7943 - v7935)
  t142 = (v7953 + v7945)
  t143 = (v7963 | v6190)
  t144 = (v7965 | v6230)
  t145 = concat(0x91a668, ((v8010 == 0) ? 0x1 : 0x0))
  t146 = zext<?>(v8022)
  t147 = zext<?>(v8025)
  t148 = (v8026 | v7978)
  t149 = (v7955 * v8033)
  t150 = (v8042 + v8050)
  t151 = zext<?>(v8075)
  t152 = zext<?>(v8078)
  t153 = zext<?>(v8086)
  t154 = zext<?>(v8095)
  t155 = zext<?>(v8100)
  t156 = zext<?>(v8108)
  t157 = zext<?>(v8117)
  t158 = zext<?>(v8120)
  t159 = zext<?>(v8129)
  t160 = (v8137 >> 0x17)
  t161 = (v8146 >> 0x16)
  t162 = zext<?>(v8155)
  t163 = concat(0x0, ((v8172 == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, (((~(v8189) & ~(v8193)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v8197)
  t166 = zext<?>(v8208)
  t167 = zext<?>(v8213)
  t168 = zext<?>(v8221)
  t169 = zext<?>(v8230)
  t170 = zext<?>(v8239)
  t171 = (v8231 << 0x17)
  t172 = (v8130 | v8247)
  t173 = (v8261 >> 0x2e)
  t174 = (v7188 >> 0x2d)
  t175 = zext<?>(v8277)
  t176 = concat(0x0, ((v8297 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v8301)
  t178 = concat(0x0, ((v8318 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v8326)
  t180 = zext<?>(v8334)
  t181 = zext<?>(v8342)
  t182 = concat(0x0, ((v8363 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v8367)
  t184 = concat(0x0, (((~(v8384) & ~(v8388)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v8392)
  t186 = zext<?>(v8400)
  t187 = zext<?>(v8408)
  t188 = zext<?>(v8417)
  t189 = (v8426 & v8254)
  t190 = zext<?>(v8435)
  t191 = (v8436 << 0x2e)
  t192 = (v8428 | v8444)
  t193 = (v8458 - v8451)
  t194 = (v8460 * v8033)
  t195 = (v8506 | v8517)
  t196 = (v8524 | v8531)
  t197 = (v8540 * v8533)
  t198 = (v8546 + v8542)
  t199 = (v8548 * v4464)
  t200 = (v8560 * v8533)
  t201 = (v8566 + v8562)
  t202 = (v8576 | v8517)
  t203 = (v8590 - v8592)
  t204 = (v8583 | v8531)
  t205 = (v8594 * v8602)
  t206 = (v8609 + v8592)
  t207 = (v8625 * v8602)
  t208 = (v8468 + v8451)
  t209 = zext<?>(v8824)
  t210 = zext<?>(v8846)
  t211 = (v8858 * v8681)
  t212 = extract<127:64>((zext<?>(v8858) * 0x3a596281ac6711a4))
  t213 = (v8860 + v3499)
  t214 = ((v8865 + v3518) + zext<?>(v8875))
  t215 = concat(extract<63:8>(v8873), 0x0)
  t216 = (v8451 - v9045)
  t217 = (v9047 * v9036)
  t218 = (v9059 - v9045)
  t219 = (v9061 - v9055)
  t220 = (v9079 + v9055)
  t221 = (v9045 + v9083)
  t222 = -(v9083)
  t223 = (v9194 - v9160)
  t224 = (v9196 - v9190)
  t225 = (v9214 + v9212)
  t226 = (v9216 * v9043)
  t227 = (v9238 - v9224)
  t228 = (v9256 + v9254)
  t229 = (v9274 + v9224)
  t230 = (v9290 + v9282)
  t231 = (v9405 * v9043)
  t232 = (v9395 - v9413)
  t233 = (v9425 + v9417)
  t234 = (v9417 - v9435)
  t235 = (v9447 + v9439)
  t236 = (v9485 + v9413)
  t237 = (v9493 + v9435)
  t238 = (v9517 + v9509)
  t239 = (v9519 + v8900)
  t240 = zext<?>(v9615)
  t241 = (v9676 * v9674)
  t242 = (v9682 >> 0x20)
  t243 = (v9691 >> 0x3c)
  t244 = (v9684 >> (zext<64>(extract<7:0>(v9693)) & 0x3f))
  t245 = (v9700 ^ v9678)
  t246 = (v9707 * v9674)
  t247 = (v9714 ^ v9672)
  t248 = concat(extract<63:8>(v9611), 0x0)
  t249 = (v9729 * v9718)
  t250 = (v9735 ^ v9672)
  t251 = (v9737 ^ v9731)
  t252 = (v9751 * v9718)
  t253 = (v9757 - v9753)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2050)
  t262 = extract<55:48>(v2050)
  t263 = extract<47:40>(v2050)
  t264 = extract<39:32>(v2050)
  t265 = extract<31:24>(v2050)
  t266 = extract<23:16>(v2050)
  t267 = extract<15:8>(v2050)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2058)
  t276 = extract<55:48>(v2058)
  t277 = extract<47:40>(v2058)
  t278 = extract<39:32>(v2058)
  t279 = extract<31:24>(v2058)
  t280 = extract<23:16>(v2058)
  t281 = extract<15:8>(v2058)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2051)
  t290 = extract<55:48>(v2051)
  t291 = extract<47:40>(v2051)
  t292 = extract<39:32>(v2051)
  t293 = extract<31:24>(v2051)
  t294 = extract<23:16>(v2051)
  t295 = extract<15:8>(v2051)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = extract<63:56>(v2403)
  t318 = extract<55:48>(v2403)
  t319 = extract<47:40>(v2403)
  t320 = extract<39:32>(v2403)
  t321 = extract<31:24>(v2403)
  t322 = extract<23:16>(v2403)
  t323 = extract<15:8>(v2403)
  t324 = extract<63:56>(v2059)
  t325 = extract<55:48>(v2059)
  t326 = extract<47:40>(v2059)
  t327 = extract<39:32>(v2059)
  t328 = extract<31:24>(v2059)
  t329 = extract<23:16>(v2059)
  t330 = extract<15:8>(v2059)
  t331 = extract<63:56>(v2049)
  t332 = extract<55:48>(v2049)
  t333 = extract<47:40>(v2049)
  t334 = extract<39:32>(v2049)
  t335 = extract<31:24>(v2049)
  t336 = extract<23:16>(v2049)
  t337 = extract<15:8>(v2049)
  t338 = extract<31:0>(v3221)
  t339 = extract<63:56>(v4330)
  t340 = extract<55:48>(v4330)
  t341 = extract<47:40>(v4330)
  t342 = extract<39:32>(v4330)
  t343 = extract<31:24>(v4330)
  t344 = extract<23:16>(v4330)
  t345 = extract<15:8>(v4330)
  t346 = extract<63:56>(v4359)
  t347 = extract<55:48>(v4359)
  t348 = extract<47:40>(v4359)
  t349 = extract<39:32>(v4359)
  t350 = extract<31:24>(v4359)
  t351 = extract<23:16>(v4359)
  t352 = extract<15:8>(v4359)
  t353 = extract<63:56>(v4412)
  t354 = extract<55:48>(v4412)
  t355 = extract<47:40>(v4412)
  t356 = extract<39:32>(v4412)
  t357 = extract<31:24>(v4412)
  t358 = extract<23:16>(v4412)
  t359 = extract<15:8>(v4412)
  t360 = extract<63:56>(v4425)
  t361 = extract<55:48>(v4425)
  t362 = extract<47:40>(v4425)
  t363 = extract<39:32>(v4425)
  t364 = extract<31:24>(v4425)
  t365 = extract<23:16>(v4425)
  t366 = extract<15:8>(v4425)
  t367 = extract<63:56>(v4438)
  t368 = extract<55:48>(v4438)
  t369 = extract<47:40>(v4438)
  t370 = extract<39:32>(v4438)
  t371 = extract<31:24>(v4438)
  t372 = extract<23:16>(v4438)
  t373 = extract<15:8>(v4438)
  t374 = extract<63:56>(v4451)
  t375 = extract<55:48>(v4451)
  t376 = extract<47:40>(v4451)
  t377 = extract<39:32>(v4451)
  t378 = extract<31:24>(v4451)
  t379 = extract<23:16>(v4451)
  t380 = extract<15:8>(v4451)
  t381 = extract<63:56>(v4490)
  t382 = extract<55:48>(v4490)
  t383 = extract<47:40>(v4490)
  t384 = extract<39:32>(v4490)
  t385 = extract<31:24>(v4490)
  t386 = extract<23:16>(v4490)
  t387 = extract<15:8>(v4490)
  t388 = extract<63:56>(v4503)
  t389 = extract<55:48>(v4503)
  t390 = extract<47:40>(v4503)
  t391 = extract<39:32>(v4503)
  t392 = extract<31:24>(v4503)
  t393 = extract<23:16>(v4503)
  t394 = extract<15:8>(v4503)
  t395 = extract<63:56>(v4542)
  t396 = extract<55:48>(v4542)
  t397 = extract<47:40>(v4542)
  t398 = extract<39:32>(v4542)
  t399 = extract<31:24>(v4542)
  t400 = extract<23:16>(v4542)
  t401 = extract<15:8>(v4542)
  t402 = extract<63:56>(v4868)
  t403 = extract<55:48>(v4868)
  t404 = extract<47:40>(v4868)
  t405 = extract<39:32>(v4868)
  t406 = extract<31:24>(v4868)
  t407 = extract<23:16>(v4868)
  t408 = extract<15:8>(v4868)
  t409 = extract<63:56>(v6190)
  t410 = extract<55:48>(v6190)
  t411 = extract<47:40>(v6190)
  t412 = extract<39:32>(v6190)
  t413 = extract<31:24>(v6190)
  t414 = extract<23:16>(v6190)
  t415 = extract<15:8>(v6190)
  t416 = extract<63:56>(v6230)
  t417 = extract<55:48>(v6230)
  t418 = extract<47:40>(v6230)
  t419 = extract<39:32>(v6230)
  t420 = extract<31:24>(v6230)
  t421 = extract<23:16>(v6230)
  t422 = extract<15:8>(v6230)
  t423 = extract<63:56>(v6310)
  t424 = extract<55:48>(v6310)
  t425 = extract<47:40>(v6310)
  t426 = extract<39:32>(v6310)
  t427 = extract<31:24>(v6310)
  t428 = extract<23:16>(v6310)
  t429 = extract<15:8>(v6310)
  t430 = extract<63:56>(v6430)
  t431 = extract<55:48>(v6430)
  t432 = extract<47:40>(v6430)
  t433 = extract<39:32>(v6430)
  t434 = extract<31:24>(v6430)
  t435 = extract<23:16>(v6430)
  t436 = extract<15:8>(v6430)
  t437 = (extract<31:0>(v6377) & 0x1)
  t438 = extract<63:56>(v6507)
  t439 = extract<55:48>(v6507)
  t440 = extract<47:40>(v6507)
  t441 = extract<39:32>(v6507)
  t442 = extract<31:24>(v6506)
  t443 = extract<23:16>(v6506)
  t444 = extract<15:8>(v6506)
  t445 = extract<63:56>(v6698)
  t446 = extract<55:48>(v6698)
  t447 = extract<47:40>(v6698)
  t448 = extract<39:32>(v6698)
  t449 = extract<31:24>(v6698)
  t450 = extract<23:16>(v6698)
  t451 = extract<15:8>(v6698)
  t452 = extract<63:56>(v7167)
  t453 = extract<55:48>(v7167)
  t454 = extract<47:40>(v7167)
  t455 = extract<39:32>(v7167)
  t456 = extract<31:24>(v7167)
  t457 = extract<23:16>(v7167)
  t458 = extract<15:8>(v7167)
  t459 = extract<31:0>(v7188)
  t460 = (v7190 & 0x6799ba)
  t461 = (v7193 + v7193)
  t462 = extract<31:0>((v7186 + v7188))
  t463 = (v7210 & 0x1ffffff)
  t464 = -(v7201)
  t465 = (v7223 + extract<31:0>(v7188))
  t466 = (v7232 + 0x6799ba)
  t467 = (v7241 & 0x1ffffff)
  t468 = (extract<31:0>(v7271) & 0x6f2d38)
  t469 = (v7215 - 0x6799ba)
  t470 = (v7250 - v7215)
  t471 = (extract<31:0>(v7262) + extract<31:0>(v7301))
  t472 = extract<31:0>((v7321 + v7329))
  t473 = (v7331 & 0x1ffffff)
  t474 = (v7331 - v7278)
  t475 = (v7344 - extract<31:0>(v7318))
  t476 = (0x1ffffff & v7353)
  t477 = (extract<31:0>(v7395) & 0x776)
  t478 = (v7336 - 0x37969c)
  t479 = (v7320 & 0x1ffffff)
  t480 = (extract<31:0>(v7441) & extract<31:0>(v7301))
  t481 = (v7443 | extract<31:0>(v7425))
  t482 = (v7278 | extract<31:0>(v7318))
  t483 = (extract<31:0>(v7474) & extract<31:0>(v7318))
  t484 = (v7362 - v7336)
  t485 = (extract<31:0>(v7499) | v7476)
  t486 = (v7501 | v7402)
  t487 = (v7451 + extract<31:0>(v7386))
  t488 = (v7517 - v7509)
  t489 = (v7526 + 0x3bb)
  t490 = extract<63:56>(v7635)
  t491 = extract<55:48>(v7635)
  t492 = extract<47:40>(v7635)
  t493 = extract<39:32>(v7635)
  t494 = extract<31:24>(v7635)
  t495 = extract<23:16>(v7635)
  t496 = extract<15:8>(v7635)
  t497 = (extract<31:0>(v7747) & 0x7f2b65)
  t498 = (v7729 - v7691)
  t499 = (extract<31:0>(v7738) + zext<?>(v7764))
  t500 = (v7729 - v7779)
  t501 = (v7770 - (v7754 + zext<?>(v7788)))
  t502 = (v7794 + 0x3f95b2)
  t503 = extract<63:56>(v7905)
  t504 = extract<55:48>(v7905)
  t505 = extract<47:40>(v7905)
  t506 = extract<39:32>(v7905)
  t507 = extract<31:24>(v7905)
  t508 = extract<23:16>(v7905)
  t509 = extract<15:8>(v7905)
  t510 = ((v8010 == 0) ? 0x1 : 0x0)
  t511 = zext<?>(v8021)
  t512 = (v8022 & 0xa7)
  t513 = extract<63:56>(v8054)
  t514 = extract<55:48>(v8054)
  t515 = extract<47:40>(v8054)
  t516 = extract<39:32>(v8054)
  t517 = extract<31:24>(v8054)
  t518 = extract<23:16>(v8054)
  t519 = extract<15:8>(v8054)
  t520 = (v8075 & 0x1e6957)
  t521 = (v8078 + v8078)
  t522 = extract<31:0>((v8073 + v7188))
  t523 = (v8095 & 0x7fffff)
  t524 = -(v8086)
  t525 = extract<31:0>((v8109 + v7188))
  t526 = (v8117 + 0x1e6957)
  t527 = (v8120 & 0x7fffff)
  t528 = (extract<31:0>(v8148) & 0x6a5f24)
  t529 = (v8100 - 0x1e6957)
  t530 = (v8129 - v8100)
  t531 = (extract<31:0>(v8139) + extract<31:0>(v8178))
  t532 = extract<31:0>((v8198 + v8206))
  t533 = (v8208 & 0x7fffff)
  t534 = (v8208 - v8155)
  t535 = (v8221 - extract<31:0>(v8195))
  t536 = (0x7fffff & v8230)
  t537 = (extract<31:0>(v8270) & 0x36836)
  t538 = (v8197 & 0x7fffff)
  t539 = (extract<31:0>(v8299) & extract<31:0>(v8178))
  t540 = (v8213 - 0x352f92)
  t541 = (extract<31:0>(v8324) | v8301)
  t542 = (v8155 | extract<31:0>(v8195))
  t543 = -(v8334)
  t544 = (v8342 & 0x7fffff)
  t545 = (extract<31:0>(v8365) & extract<31:0>(v8195))
  t546 = (v8239 - v8213)
  t547 = (extract<31:0>(v8390) | v8367)
  t548 = (v8392 | v8277)
  t549 = (v8326 + extract<31:0>(v8263))
  t550 = (v8408 - v8400)
  t551 = (v8417 + 0x1b41b)
  t552 = (v6506 | 0x1)
  t553 = (0x1 | v8824)
  t554 = extract<63:56>(v8900)
  t555 = extract<55:48>(v8900)
  t556 = extract<47:40>(v8900)
  t557 = extract<39:32>(v8900)
  t558 = extract<31:24>(v8900)
  t559 = extract<23:16>(v8900)
  t560 = extract<15:8>(v8900)
  t561 = extract<63:56>(v8913)
  t562 = extract<55:48>(v8913)
  t563 = extract<47:40>(v8913)
  t564 = extract<39:32>(v8913)
  t565 = extract<31:24>(v8913)
  t566 = extract<23:16>(v8913)
  t567 = extract<15:8>(v8913)
  t568 = extract<63:56>(v8926)
  t569 = extract<55:48>(v8926)
  t570 = extract<47:40>(v8926)
  t571 = extract<39:32>(v8926)
  t572 = extract<31:24>(v8926)
  t573 = extract<23:16>(v8926)
  t574 = extract<15:8>(v8926)
  t575 = extract<63:56>(v8649)
  t576 = extract<55:48>(v8649)
  t577 = extract<47:40>(v8649)
  t578 = extract<39:32>(v8649)
  t579 = extract<31:24>(v8649)
  t580 = extract<23:16>(v8649)
  t581 = extract<15:8>(v8649)
  t582 = extract<63:56>(v8556)
  t583 = extract<55:48>(v8556)
  t584 = extract<47:40>(v8556)
  t585 = extract<39:32>(v8556)
  t586 = extract<31:24>(v8556)
  t587 = extract<23:16>(v8556)
  t588 = extract<15:8>(v8556)
  t589 = extract<63:56>(v8613)
  t590 = extract<55:48>(v8613)
  t591 = extract<47:40>(v8613)
  t592 = extract<39:32>(v8613)
  t593 = extract<31:24>(v8613)
  t594 = extract<23:16>(v8613)
  t595 = extract<15:8>(v8613)
  t596 = extract<63:56>(v8641)
  t597 = extract<55:48>(v8641)
  t598 = extract<47:40>(v8641)
  t599 = extract<39:32>(v8641)
  t600 = extract<31:24>(v8641)
  t601 = extract<23:16>(v8641)
  t602 = extract<15:8>(v8641)
  t603 = extract<63:56>(v8881)
  t604 = extract<55:48>(v8881)
  t605 = extract<47:40>(v8881)
  t606 = extract<39:32>(v8881)
  t607 = extract<31:24>(v8881)
  t608 = extract<23:16>(v8881)
  t609 = extract<15:8>(v8881)
  t610 = extract<63:56>(v8873)
  t611 = extract<55:48>(v8873)
  t612 = extract<47:40>(v8873)
  t613 = extract<39:32>(v8873)
  t614 = extract<31:24>(v8873)
  t615 = extract<23:16>(v8873)
  t616 = extract<15:8>(v8873)
  t617 = extract<63:56>(v9113)
  t618 = extract<55:48>(v9113)
  t619 = extract<47:40>(v9113)
  t620 = extract<39:32>(v9113)
  t621 = extract<31:24>(v9113)
  t622 = extract<23:16>(v9113)
  t623 = extract<15:8>(v9113)
  t624 = extract<63:56>(v9304)
  t625 = extract<55:48>(v9304)
  t626 = extract<47:40>(v9304)
  t627 = extract<39:32>(v9304)
  t628 = extract<31:24>(v9304)
  t629 = extract<23:16>(v9304)
  t630 = extract<15:8>(v9304)
  t631 = concat(v8995, v8996, v8997, v8998, v8999, v9000, v9001, v9002, v9006, v9007, v9008, v9009, v9010, v9011, v9012, v9013)
  t632 = extract<63:56>(v9581)
  t633 = extract<55:48>(v9581)
  t634 = extract<47:40>(v9581)
  t635 = extract<39:32>(v9581)
  t636 = extract<31:24>(v9581)
  t637 = extract<23:16>(v9581)
  t638 = extract<15:8>(v9581)
  t639 = extract<63:56>(v9611)
  t640 = extract<55:48>(v9611)
  t641 = extract<47:40>(v9611)
  t642 = extract<39:32>(v9611)
  t643 = extract<31:24>(v9611)
  t644 = extract<23:16>(v9611)
  t645 = extract<15:8>(v9611)
  t646 = extract<7:0>(v9753)
  t647 = (0x2 * extract<7:0>(v9753))
  t648 = (0x3 * extract<7:0>(v9753))
  t649 = (0x4 * extract<7:0>(v9753))
  t650 = (0x5 * extract<7:0>(v9753))
  t651 = (0x6 * extract<7:0>(v9753))
  t652 = (0x7 * extract<7:0>(v9753))
  t653 = (0x8 * extract<7:0>(v9753))
  t654 = (0x9 * extract<7:0>(v9753))
  t655 = (0xa * extract<7:0>(v9753))
  t656 = (0xb * extract<7:0>(v9753))
  t657 = (0xc * extract<7:0>(v9753))
  t658 = (0xd * extract<7:0>(v9753))
  t659 = (0xe * extract<7:0>(v9753))
  t660 = (0xf * extract<7:0>(v9753))
  t661 = (0x10 * extract<7:0>(v9753))
  t662 = (0x11 * extract<7:0>(v9753))
  t663 = (0x12 * extract<7:0>(v9753))
  t664 = (0x13 * extract<7:0>(v9753))
  t665 = (0x14 * extract<7:0>(v9753))
  t666 = (0x15 * extract<7:0>(v9753))
  t667 = (0x16 * extract<7:0>(v9753))
  t668 = (0x17 * extract<7:0>(v9753))
  t669 = (0x18 * extract<7:0>(v9753))
  t670 = (0x19 * extract<7:0>(v9753))
  t671 = (0x1a * extract<7:0>(v9753))
  t672 = (0x1b * extract<7:0>(v9753))
  t673 = (0x1c * extract<7:0>(v9753))
  t674 = (0x1d * extract<7:0>(v9753))
  t675 = (0x1e * extract<7:0>(v9753))
  t676 = (0x1f * extract<7:0>(v9753))
  t677 = (0x20 * extract<7:0>(v9753))
  t678 = (0x21 * extract<7:0>(v9753))
  t679 = (0x22 * extract<7:0>(v9753))
  t680 = (0x23 * extract<7:0>(v9753))
  t681 = (0x24 * extract<7:0>(v9753))
  t682 = (0x25 * extract<7:0>(v9753))
  t683 = (0x26 * extract<7:0>(v9753))
  t684 = (0x27 * extract<7:0>(v9753))
  t685 = (0x28 * extract<7:0>(v9753))
  t686 = (0x29 * extract<7:0>(v9753))
  t687 = (0x2a * extract<7:0>(v9753))
  t688 = (0x2b * extract<7:0>(v9753))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142550b1c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14195a1dc: mov rbp, rsp
    rbp = v2770;

    // 0x14195a1e6: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x14195a201: mov r10, r12
    r10 = v2673;

    // 0x14195a20b: mov r15, r9
    r15 = v2792;

    // 0x14195a21f: mov r11, rdx
    r11 = v2814;

    // 0x14195a229: mov rdx, rcx
    rdx = v2878;

    // 0x14195a230: or r11, rdx
    r11 = v2874;

    // 0x14195a233: mov rdx, r9
    rdx = v2792;

    // 0x14195a23a: mov rsi, rdx
    rsi = v2898;

    // 0x14195a24c: mov r14, rsi
    r14 = v2905;

    // 0x14195a26a: mov rdi, r9
    rdi = v2792;

    // 0x14195a26d: xor rdi, rsi
    rdi = v2956;

    // 0x14195a274: mov rcx, rdi
    rcx = v2967;

    // 0x14195a27b: mov rax, rdi
    rax = v2967;

    // 0x14195a285: or r11, rdx
    r11 = v2949;

    // 0x14195a299: mov rsi, r9
    rsi = v2792;

    // 0x14195a29c: xor rsi, rdx
    rsi = v3014;

    // 0x14195a2a3: mov rcx, rsi
    rcx = v3025;

    // 0x14195a2aa: mov rdi, rsi
    rdi = v3025;

    // 0x14195a2be: mov r8, rdi
    r8 = v3061;

    // 0x14195a2f2: mov rdx, r9
    rdx = v2792;

    // 0x14195a2f5: xor rdx, rax
    rdx = v3122;

    // 0x14195a2fc: mov rcx, rdx
    rcx = v3133;

    // 0x14195a303: mov rsi, rdx
    rsi = v3133;

    // 0x14195a30a: shr rsi, cl
    rsi = v3148;

    // 0x14195a334: sete bl
    rbx = t1;

    // 0x14195a344: mov rdx, r9
    rdx = v2792;

    // 0x14195a347: xor rdx, rax
    rdx = v3227;

    // 0x14195a34e: mov rcx, rdx
    rcx = v3238;

    // 0x14195a355: mov rsi, rdx
    rsi = v3238;

    // 0x14195a366: mov eax, ebx
    rax = t2;

    // 0x14195a368: and al, dil
    rax = t3;

    // 0x14195a3a3: mov rcx, r12
    rcx = v3345;

    // 0x14195a3ad: imul rcx, r13
    rcx = v3360;

    // 0x14195a3b1: mov rsi, rcx
    rsi = v3368;

    // 0x14195a3b8: mov rdi, qword ptr [r10 + 0x198]
    rdi = v2731;

    // 0x14195a3ed: mov rax, rdx
    rax = v3431;

    // 0x14195a3f0: mov rbx, rdx
    rbx = v3431;

    // 0x14195a3f9: imul rax, rcx
    rax = v3445;

    // 0x14195a401: mov rsi, rcx
    rsi = v3429;

    // 0x14195a452: mov r10, rdi
    r10 = v3565;

    // 0x14195a459: or rdx, r10
    rdx = v3541;

    // 0x14195a46c: mov rcx, r14
    rcx = v2938;

    // 0x14195a487: or rdx, r10
    rdx = v3636;

    // 0x14195a48a: mov r14, r12
    r14 = v3345;

    // 0x14195a490: imul r14, r13
    r14 = v3652;

    // 0x14195a494: mov r11, rbx
    r11 = v3435;

    // 0x14195a49d: imul r11, rsi
    r11 = v3674;

    // 0x14195a4b6: mov r8, r15
    r8 = v2836;

    // 0x14195a4bd: mov r15, rbx
    r15 = v3712;

    // 0x14195a4c4: or rax, r15
    rax = v3688;

    // 0x14195a4e1: or rax, r15
    rax = v3781;

    // 0x14195a4eb: mov r10, r12
    r10 = v3345;

    // 0x14195a4f1: imul r10, r13
    r10 = v3808;

    // 0x14195a503: mov rdi, rcx
    rdi = v3831;

    // 0x14195a50c: imul rdi, rsi
    rdi = v3843;

    // 0x14195a514: mov rdi, r12
    rdi = v3345;

    // 0x14195a517: sub rdi, r9
    rdi = v3866;

    // 0x14195a51a: imul rdi, r13
    rdi = v3868;

    // 0x14195a51e: mov r10, rcx
    r10 = v3831;

    // 0x14195a521: sub r10, r9
    r10 = v3880;

    // 0x14195a527: add rdi, r9
    rdi = v3876;

    // 0x14195a52e: imul r10, rsi
    r10 = v3890;

    // 0x14195a536: mov rcx, rsi
    rcx = v3468;

    // 0x14195a55e: or rdi, r10
    rdi = v3949;

    // 0x14195a56a: mov r8, qword ptr [rbp - 0x70]
    r8 = v2938;

    // 0x14195a589: or rdi, rax
    rdi = v4032;

    // 0x14195a593: mov rax, r12
    rax = v3345;

    // 0x14195a59d: imul rax, r13
    rax = v4059;

    // 0x14195a5b5: imul r10, rcx
    r10 = v4103;

    // 0x14195a5b9: mov rbx, rcx
    rbx = v3932;

    // 0x14195a5ca: mov r10, qword ptr [rbp - 0x28]
    r10 = v3385;

    // 0x14195a5e7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2836;

    // 0x14195a5f4: or rdi, rcx
    rdi = v4166;

    // 0x14195a5fd: mov rax, qword ptr [rbp - 0x40]
    rax = v2996;

    // 0x14195a601: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3368;

    // 0x14195a62e: or rdi, rdx
    rdi = v4260;

    // 0x14195a63b: mov r14, r10
    r14 = v4139;

    // 0x14195a64e: mov r9, r12
    r9 = v3345;

    // 0x14195a654: imul r9, r13
    r9 = v4297;

    // 0x14195a65f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2673;

    // 0x14195a666: mov rdx, qword ptr [r10 + 0x158]
    rdx = v2059;

    // 0x14195a671: sub rdx, r9
    rdx = t4;

    // 0x14195a674: add rsi, rdx
    rsi = t5;

    // 0x14195a677: imul rsi, rbx
    rsi = v4351;

    // 0x14195a6a2: mov rdx, r10
    rdx = v4328;

    // 0x14195a6a5: mov rsi, qword ptr [r10]
    rsi = v2710;

    // 0x14195a6ac: mov rsi, qword ptr [r10 + 8]
    rsi = v2048;

    // 0x14195a6b4: mov rsi, qword ptr [r10 + 0x30]
    rsi = v2050;

    // 0x14195a6bf: mov rsi, qword ptr [r10 + 0x50]
    rsi = v2054;

    // 0x14195a6ca: mov rsi, qword ptr [r10 + 0x88]
    rsi = v2058;

    // 0x14195a6d8: mov r10, qword ptr [r10 + 0xa8]
    r10 = v2315;

    // 0x14195a6e3: mov rsi, qword ptr [rdx + 0xc0]
    rsi = v2390;

    // 0x14195a6ee: mov rsi, qword ptr [rdx + 0x100]
    rsi = v2055;

    // 0x14195a6fc: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x14195a726: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x14195a734: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3453;

    // 0x14195a74f: mov rdx, r14
    rdx = v4276;

    // 0x14195a758: mov rcx, r12
    rcx = v4608;

    // 0x14195a785: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2792;

    // 0x14195a78c: mov r10, rbx
    r10 = v4655;

    // 0x14195a78f: xor r10, rdx
    r10 = v4653;

    // 0x14195a796: mov rcx, r10
    rcx = v4666;

    // 0x14195a79d: mov r13, r10
    r13 = v4666;

    // 0x14195a7c5: mov r8, rbx
    r8 = v4655;

    // 0x14195a7c8: xor r8, rdx
    r8 = v4716;

    // 0x14195a7cf: mov rcx, r8
    rcx = v4727;

    // 0x14195a7d6: mov r10, r8
    r10 = v4727;

    // 0x14195a801: mov r10, rbx
    r10 = v4655;

    // 0x14195a804: xor r10, r8
    r10 = v4783;

    // 0x14195a80b: mov rcx, r10
    rcx = v4794;

    // 0x14195a812: mov r11, r10
    r11 = v4794;

    // 0x14195a83e: sub r8, qword ptr [rbp - 0x50]
    r8 = t6;

    // 0x14195a842: imul r8, r15
    r8 = v4860;

    // 0x14195a84d: mov r8, rbx
    r8 = v4655;

    // 0x14195a85a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3932;

    // 0x14195a861: imul r8, r11
    r8 = v4896;

    // 0x14195a86f: mov r12, qword ptr [rbp - 0x80]
    r12 = v3338;

    // 0x14195a873: imul rsi, r12
    rsi = v4628;

    // 0x14195a879: or rcx, rdx
    rcx = v4776;

    // 0x14195a897: mov r8, rbx
    r8 = v4655;

    // 0x14195a89a: xor r8, rdx
    r8 = v4969;

    // 0x14195a8a1: mov rcx, r8
    rcx = v4980;

    // 0x14195a8a8: mov r10, r8
    r10 = v4980;

    // 0x14195a8e6: imul r9, rax
    r9 = v4697;

    // 0x14195a90b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3385;

    // 0x14195a915: sub rcx, rax
    rcx = v5136;

    // 0x14195a929: add rsi, rax
    rsi = v5162;

    // 0x14195a933: imul rdx, r15
    rdx = v5154;

    // 0x14195a96b: imul rsi, r11
    rsi = v5240;

    // 0x14195a96f: mov r14, r11
    r14 = v4904;

    // 0x14195a9a6: mov r8, rcx
    r8 = v5307;

    // 0x14195a9b3: mov rsi, rbx
    rsi = v4655;

    // 0x14195a9b6: xor rsi, rax
    rsi = v5317;

    // 0x14195a9bd: mov rcx, rsi
    rcx = v5328;

    // 0x14195a9c4: mov rdi, rsi
    rdi = v5328;

    // 0x14195a9ce: imul rdx, r15
    rdx = v5281;

    // 0x14195a9ed: mov rdx, rbx
    rdx = v4655;

    // 0x14195a9f0: mov r15, rbx
    r15 = v4655;

    // 0x14195a9f3: xor rdx, rax
    rdx = v5391;

    // 0x14195a9fa: mov rcx, rdx
    rcx = v5404;

    // 0x14195aa01: mov rsi, rdx
    rsi = v5404;

    // 0x14195aa27: mov r8, rbx
    r8 = v4655;

    // 0x14195aa2a: xor r8, rax
    r8 = v5462;

    // 0x14195aa31: mov rcx, r8
    rcx = v5473;

    // 0x14195aa38: mov rdx, r8
    rdx = v5473;

    // 0x14195aa56: imul rax, r12
    rax = v5515;

    // 0x14195aa7c: mov r8, rbx
    r8 = v4655;

    // 0x14195aa7f: xor r8, rsi
    r8 = v5550;

    // 0x14195aa86: mov rcx, r8
    rcx = v5561;

    // 0x14195aa8d: mov r9, r8
    r9 = v5561;

    // 0x14195aab0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3788;

    // 0x14195aab7: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3816;

    // 0x14195aad8: mov r8, r15
    r8 = v5395;

    // 0x14195aadb: xor r8, rdi
    r8 = v5642;

    // 0x14195aae2: mov rcx, r8
    rcx = v5653;

    // 0x14195aae9: mov r9, r8
    r9 = v5653;

    // 0x14195aaf3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3851;

    // 0x14195aafb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3898;

    // 0x14195aaff: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3917;

    // 0x14195ab3a: mov rdi, r15
    rdi = v5395;

    // 0x14195ab3d: xor rdi, rsi
    rdi = v5779;

    // 0x14195ab44: mov rcx, rdi
    rcx = v5790;

    // 0x14195ab4b: mov r8, rdi
    r8 = v5790;

    // 0x14195ab66: mov rcx, r8
    rcx = v5830;

    // 0x14195ab7f: mov rdi, rcx
    rdi = v5870;

    // 0x14195ab90: mov rsi, r15
    rsi = v5395;

    // 0x14195ab93: xor rsi, rdx
    rsi = v5890;

    // 0x14195ab9a: mov rcx, rsi
    rcx = v5901;

    // 0x14195aba1: mov r8, rsi
    r8 = v5901;

    // 0x14195aba8: shr r8, cl
    r8 = v5916;

    // 0x14195abaf: add r11, rax
    r11 = v5523;

    // 0x14195abc3: mov rax, qword ptr [rbp - 0x28]
    rax = v3385;

    // 0x14195abc7: mov r12, r14
    r12 = v5252;

    // 0x14195abde: imul r14, rax
    r14 = v5995;

    // 0x14195abe2: mov rax, r8
    rax = v5953;

    // 0x14195ac02: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4451;

    // 0x14195ac09: mov rax, r8
    rax = v6037;

    // 0x14195ac0c: xor rax, rsi
    rax = t7;

    // 0x14195ac0f: imul rax, rsi
    rax = t8;

    // 0x14195ac13: mov rcx, rax
    rcx = v6048;

    // 0x14195ac16: shr rcx, 0x3c
    rcx = t9;

    // 0x14195ac1a: mov rdx, rax
    rdx = v6048;

    // 0x14195ac1d: shr rdx, 0x20
    rdx = t10;

    // 0x14195ac21: shr rdx, cl
    rdx = t11;

    // 0x14195ac24: xor rdx, rax
    rdx = t12;

    // 0x14195ac31: mov r10, r8
    r10 = v6037;

    // 0x14195ac34: mov r13, r8
    r13 = v6037;

    // 0x14195ac37: xor r10, rdi
    r10 = t13;

    // 0x14195ac3a: imul r10, rdi
    r10 = t14;

    // 0x14195ac3e: mov rcx, r10
    rcx = v6097;

    // 0x14195ac41: shr rcx, 0x3c
    rcx = t15;

    // 0x14195ac45: mov rax, r10
    rax = v6097;

    // 0x14195ac48: shr rax, 0x20
    rax = t16;

    // 0x14195ac4c: shr rax, cl
    rax = t17;

    // 0x14195ac4f: imul rdx, rsi
    rdx = t18;

    // 0x14195ac53: xor rax, r10
    rax = t19;

    // 0x14195ac56: imul rax, rdi
    rax = t20;

    // 0x14195ac5a: xor rdx, rax
    rdx = t21;

    // 0x14195ac67: mov rdi, r8
    rdi = v6037;

    // 0x14195ac6a: xor rdi, rsi
    rdi = t22;

    // 0x14195ac6d: imul rdi, rsi
    rdi = t23;

    // 0x14195ac71: mov rcx, rdi
    rcx = v6159;

    // 0x14195ac74: shr rcx, 0x3c
    rcx = t24;

    // 0x14195ac78: mov r10, rdi
    r10 = v6159;

    // 0x14195ac7b: shr r10, 0x20
    r10 = t25;

    // 0x14195ac7f: shr r10, cl
    r10 = t26;

    // 0x14195ac8c: xor rcx, rdx
    rcx = t27;

    // 0x14195ac8f: mov r9, rcx
    r9 = v6190;

    // 0x14195ac99: xor r10, rdi
    r10 = t28;

    // 0x14195ac9c: imul r10, rsi
    r10 = t29;

    // 0x14195aca0: xor r10, rax
    r10 = t30;

    // 0x14195acad: xor rcx, r10
    rcx = t31;

    // 0x14195acb0: mov r8, rcx
    r8 = v6230;

    // 0x14195acc4: mov rsi, r13
    rsi = v6088;

    // 0x14195acc7: xor rsi, rdx
    rsi = t32;

    // 0x14195acca: imul rsi, rdx
    rsi = t33;

    // 0x14195acce: mov rcx, rsi
    rcx = v6261;

    // 0x14195acd1: shr rcx, 0x3c
    rcx = t34;

    // 0x14195acd5: mov rdi, rsi
    rdi = v6261;

    // 0x14195acd8: shr rdi, 0x20
    rdi = t35;

    // 0x14195acdc: shr rdi, cl
    rdi = t36;

    // 0x14195acdf: xor rdi, rsi
    rdi = t37;

    // 0x14195ace2: imul rdi, rdx
    rdi = t38;

    // 0x14195ace6: xor rdi, rax
    rdi = t39;

    // 0x14195acf3: xor rdx, rdi
    rdx = t40;

    // 0x14195acfd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5073;

    // 0x14195ad01: mov rdi, r12
    rdi = v5973;

    // 0x14195ad0a: imul rbx, rcx
    rbx = v6027;

    // 0x14195ad0e: mov rcx, r8
    rcx = v6237;

    // 0x14195ad11: or rcx, r9
    rcx = t41;

    // 0x14195ad17: or rcx, rdx
    rcx = t42;

    // 0x14195ad1a: sete r8b
    r8 = t43;

    // 0x14195ad28: mov rsi, r13
    rsi = v6088;

    // 0x14195ad2b: xor rsi, rdx
    rsi = t44;

    // 0x14195ad2e: imul rsi, rdx
    rsi = t45;

    // 0x14195ad32: mov rcx, rsi
    rcx = v6390;

    // 0x14195ad35: shr rcx, 0x3c
    rcx = t46;

    // 0x14195ad39: mov r10, rsi
    r10 = v6390;

    // 0x14195ad3c: shr r10, 0x20
    r10 = t47;

    // 0x14195ad40: shr r10, cl
    r10 = t48;

    // 0x14195ad43: xor r10, rsi
    r10 = t49;

    // 0x14195ad46: imul r10, rdx
    r10 = t50;

    // 0x14195ad4a: xor r10, rax
    r10 = t51;

    // 0x14195ad54: mov rax, r10
    rax = v6430;

    // 0x14195ad57: sub rax, r11
    rax = t52;

    // 0x14195ad61: sub rax, r14
    rax = t53;

    // 0x14195ad6b: sub rax, rbx
    rax = t54;

    // 0x14195ad78: add r9, rax
    r9 = t55;

    // 0x14195ad7b: and r8d, edi
    r8 = t56;

    // 0x14195ad82: imul r9, r8
    r9 = t57;

    // 0x14195ad94: add rax, r9
    rax = t58;

    // 0x14195ada1: sub rcx, rax
    rcx = t59;

    // 0x14195ada4: mov rsi, rcx
    rsi = v6560;

    // 0x14195adb1: mov rdi, r15
    rdi = v5395;

    // 0x14195adb4: mov r10, r15
    r10 = v5395;

    // 0x14195adb7: xor r10, r8
    r10 = v6570;

    // 0x14195adbe: mov rcx, r10
    rcx = v6583;

    // 0x14195adc5: mov rdx, r10
    rdx = v6583;

    // 0x14195addc: mov rax, r15
    rax = v5395;

    // 0x14195addf: xor rax, r10
    rax = v6619;

    // 0x14195ade6: mov rcx, rax
    rcx = v6630;

    // 0x14195aded: mov r12, rax
    r12 = v6630;

    // 0x14195ae02: mov rax, qword ptr [rbp - 0x28]
    rax = v3385;

    // 0x14195ae06: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4576;

    // 0x14195ae17: imul rsi, rax
    rsi = v6568;

    // 0x14195ae4a: mov r8, r15
    r8 = v5395;

    // 0x14195ae4d: xor r8, rax
    r8 = v6748;

    // 0x14195ae54: mov rcx, r8
    rcx = v6759;

    // 0x14195ae5b: mov r10, r8
    r10 = v6759;

    // 0x14195ae65: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4039;

    // 0x14195ae6c: mov r15, qword ptr [rbp - 0x88]
    r15 = v4078;

    // 0x14195ae76: mov r15, qword ptr [rbp - 0x178]
    r15 = v4111;

    // 0x14195aeaf: mov r8, rdi
    r8 = v6572;

    // 0x14195aeb2: xor r8, rax
    r8 = v6842;

    // 0x14195aeb9: mov rcx, r8
    rcx = v6853;

    // 0x14195aec0: mov r10, r8
    r10 = v6853;

    // 0x14195aeca: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4267;

    // 0x14195aed1: mov r15, qword ptr [rbp - 0x20]
    r15 = v3453;

    // 0x14195aed5: mov r12, qword ptr [rbp - 0x170]
    r12 = v4226;

    // 0x14195af01: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4309;

    // 0x14195af05: mov r8, qword ptr [rbp - 0x50]
    r8 = v4359;

    // 0x14195af09: lea r8, [rcx + r8]
    r8 = t60;

    // 0x14195af21: xor rdi, r10
    rdi = v6965;

    // 0x14195af28: mov rcx, rdi
    rcx = v6974;

    // 0x14195af2f: mov r14, rdi
    r14 = v6974;

    // 0x14195af39: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4868;

    // 0x14195af40: mov r15, qword ptr [rbp - 0x160]
    r15 = v4910;

    // 0x14195af59: mov rcx, r14
    rcx = v7029;

    // 0x14195af6d: sub rcx, r9
    rcx = t61;

    // 0x14195af70: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6698;

    // 0x14195af77: sub rcx, rdi
    rcx = t62;

    // 0x14195af84: add rdx, rcx
    rdx = t63;

    // 0x14195af92: add r11, r9
    r11 = t64;

    // 0x14195af95: add r11, rdi
    r11 = t65;

    // 0x14195afa2: add rcx, r11
    rcx = t66;

    // 0x14195afb2: add rcx, rdx
    rcx = v7135;

    // 0x14195afbe: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4451;

    // 0x14195afc5: mov eax, r13d
    rax = t67;

    // 0x14195afc8: and eax, ecx
    rax = t68;

    // 0x14195afca: add eax, eax
    rax = t69;

    // 0x14195afcc: lea r8d, [rcx + r13]
    r8 = t70;

    // 0x14195afd5: and r8d, edx
    r8 = t71;

    // 0x14195afd8: neg eax
    rax = t72;

    // 0x14195afda: add eax, r13d
    rax = t73;

    // 0x14195afdd: add eax, 0x6799ba
    rax = t74;

    // 0x14195afe2: and eax, edx
    rax = t75;

    // 0x14195afea: mov rdi, r13
    rdi = v7188;

    // 0x14195afed: shr rdi, 0x19
    rdi = t76;

    // 0x14195aff1: mov rdx, r13
    rdx = v7188;

    // 0x14195aff4: shr rdx, 0x18
    rdx = t77;

    // 0x14195aff8: and edx, 0x6f2d38
    rdx = t78;

    // 0x14195b003: setb bl
    rbx = t79;

    // 0x14195b00b: seta sil
    rsi = t80;

    // 0x14195b00f: add edi, ebx
    rdi = t81;

    // 0x14195b017: lea ecx, [rdi + r9]
    rcx = t82;

    // 0x14195b01b: mov r8d, ecx
    r8 = t82;

    // 0x14195b01e: and r8d, r14d
    r8 = t83;

    // 0x14195b021: sub ecx, edx
    rcx = t84;

    // 0x14195b023: sub ecx, esi
    rcx = t85;

    // 0x14195b025: and r14d, ecx
    r14 = t86;

    // 0x14195b028: shl rcx, 0x19
    rcx = t87;

    // 0x14195b02c: or rax, rcx
    rax = t88;

    // 0x14195b02f: mov rcx, r13
    rcx = v7188;

    // 0x14195b032: shr rcx, 0x32
    rcx = t89;

    // 0x14195b036: mov r10, r13
    r10 = v7188;

    // 0x14195b039: shr r10, 0x31
    r10 = t90;

    // 0x14195b03d: and r10d, 0x776
    r10 = t91;

    // 0x14195b04a: setb r11b
    r11 = t92;

    // 0x14195b057: sete r9b
    r9 = t93;

    // 0x14195b05b: and r9d, ebx
    r9 = t94;

    // 0x14195b05e: or r9d, r11d
    r9 = t95;

    // 0x14195b063: or edx, esi
    rdx = t96;

    // 0x14195b065: sete dil
    rdi = t97;

    // 0x14195b069: and edi, esi
    rdi = t98;

    // 0x14195b070: seta dl
    rdx = t99;

    // 0x14195b073: or edx, edi
    rdx = t100;

    // 0x14195b075: or edx, r10d
    rdx = t101;

    // 0x14195b078: add r9d, ecx
    r9 = t102;

    // 0x14195b07b: sub r9d, edx
    r9 = t103;

    // 0x14195b088: and rax, rcx
    rax = t104;

    // 0x14195b08b: add r9d, 0x3bb
    r9 = t105;

    // 0x14195b092: shl r9, 0x32
    r9 = t106;

    // 0x14195b096: or rax, r9
    rax = t107;

    // 0x14195b0a3: mov r9, qword ptr [rbp - 0x18]
    r9 = v4412;

    // 0x14195b0a7: imul rdx, r9
    rdx = t108;

    // 0x14195b0ab: sub rdx, rax
    rdx = t109;

    // 0x14195b0ae: imul rdx, qword ptr [rbp - 0x80]
    rdx = v7575;

    // 0x14195b0b3: add rdx, rax
    rdx = t110;

    // 0x14195b0b6: sub r9, rdx
    r9 = t111;

    // 0x14195b0b9: mov r10, r9
    r10 = v7595;

    // 0x14195b0c1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4330;

    // 0x14195b0c5: sub rsi, rdx
    rsi = t112;

    // 0x14195b0c8: sub rsi, r10
    rsi = v7611;

    // 0x14195b0cb: mov r8, rsi
    r8 = v7619;

    // 0x14195b0ce: imul r8, qword ptr [rbp - 0x30]
    r8 = v7627;

    // 0x14195b0d3: lea rdi, [r10 + r8]
    rdi = v7629;

    // 0x14195b0d7: sub r9, rdi
    r9 = t113;

    // 0x14195b0de: imul r9, qword ptr [rbp - 0x10]
    r9 = v7635;

    // 0x14195b0e3: sub rsi, r8
    rsi = t114;

    // 0x14195b0e6: sub rsi, r9
    rsi = t115;

    // 0x14195b0f3: and rcx, r13
    rcx = t116;

    // 0x14195b0f6: add rcx, rcx
    rcx = t117;

    // 0x14195b103: lea rbx, [r15 + r13]
    rbx = t118;

    // 0x14195b107: mov r11, rbx
    r11 = v7693;

    // 0x14195b10a: sub rbx, rcx
    rbx = t119;

    // 0x14195b10d: add rdi, rdx
    rdi = t120;

    // 0x14195b110: imul rsi, qword ptr [rbp - 0x60]
    rsi = t121;

    // 0x14195b115: lea r12, [r9 + rsi]
    r12 = t122;

    // 0x14195b119: add rdi, r12
    rdi = t123;

    // 0x14195b126: and r11, rcx
    r11 = t124;

    // 0x14195b129: mov r14, r13
    r14 = v7188;

    // 0x14195b12c: shr r14, 0x29
    r14 = t125;

    // 0x14195b130: mov rax, r13
    rax = v7188;

    // 0x14195b133: shr rax, 0x28
    rax = t126;

    // 0x14195b137: and eax, 0x7f2b65
    rax = t127;

    // 0x14195b13f: adc r14d, 0
    r14 = t128;

    // 0x14195b143: and rbx, rcx
    rbx = t129;

    // 0x14195b149: sbb r14d, eax
    r14 = t130;

    // 0x14195b14c: sub rbx, rdx
    rbx = t131;

    // 0x14195b14f: add r14d, 0x3f95b2
    r14 = t132;

    // 0x14195b156: shl r14, 0x29
    r14 = t133;

    // 0x14195b15a: add rbx, r14
    rbx = t134;

    // 0x14195b15d: sub rbx, r10
    rbx = v7827;

    // 0x14195b160: sub rbx, r8
    rbx = t135;

    // 0x14195b163: sub rbx, r9
    rbx = t136;

    // 0x14195b166: sub rbx, rsi
    rbx = t137;

    // 0x14195b169: mov rax, qword ptr [rbp - 0x18]
    rax = v7635;

    // 0x14195b16d: sub rax, r12
    rax = t138;

    // 0x14195b170: mov r8, qword ptr [rbp - 0x48]
    r8 = v6685;

    // 0x14195b174: imul rbx, r8
    rbx = v7859;

    // 0x14195b178: add rdi, rbx
    rdi = t139;

    // 0x14195b17b: sub rax, rbx
    rax = t140;

    // 0x14195b17e: mov r9, qword ptr [rbp - 0x20]
    r9 = v7145;

    // 0x14195b186: add rax, rdi
    rax = v7883;

    // 0x14195b197: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3385;

    // 0x14195b1a2: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4425;

    // 0x14195b1a9: sub rcx, rax
    rcx = t141;

    // 0x14195b1b6: add rdx, rcx
    rdx = t142;

    // 0x14195b1b9: mov r10, qword ptr [rbp - 0x148]
    r10 = v6310;

    // 0x14195b1c0: or r10, qword ptr [rbp - 0x150]
    r10 = t143;

    // 0x14195b1cb: mov rsi, r9
    rsi = v7899;

    // 0x14195b1ce: or rsi, r8
    rsi = v7877;

    // 0x14195b1d1: mov rbx, r8
    rbx = v7877;

    // 0x14195b1e1: or r10, qword ptr [rbp - 0x158]
    r10 = t144;

    // 0x14195b1e8: setne cl
    rcx = t145;

    // 0x14195b1eb: or cl, r8b
    rcx = t145;

    // 0x14195b1ee: movzx ecx, cl
    rcx = t146;

    // 0x14195b1f1: and ecx, edi
    rcx = t147;

    // 0x14195b1f3: or rcx, rsi
    rcx = t148;

    // 0x14195b203: imul rdx, rcx
    rdx = t149;

    // 0x14195b207: add rsi, rdx
    rsi = t150;

    // 0x14195b217: mov eax, r13d
    rax = t151;

    // 0x14195b21a: and eax, r8d
    rax = t152;

    // 0x14195b21d: add eax, eax
    rax = t153;

    // 0x14195b21f: lea r9d, [r8 + r13]
    r9 = t154;

    // 0x14195b228: and r9d, esi
    r9 = t155;

    // 0x14195b22b: neg eax
    rax = t156;

    // 0x14195b22d: lea edx, [rax + r13]
    rdx = t157;

    // 0x14195b231: add edx, 0x1e6957
    rdx = t158;

    // 0x14195b237: and edx, esi
    rdx = t159;

    // 0x14195b239: mov r12, r13
    r12 = v7188;

    // 0x14195b23c: shr r12, 0x17
    r12 = t160;

    // 0x14195b240: mov rdi, r13
    rdi = v7188;

    // 0x14195b243: shr rdi, 0x16
    rdi = t161;

    // 0x14195b247: and edi, 0x6a5f24
    rdi = t162;

    // 0x14195b252: setb al
    rax = t163;

    // 0x14195b25b: seta r8b
    r8 = t164;

    // 0x14195b25f: add r12d, eax
    r12 = t165;

    // 0x14195b268: lea r10d, [r12 + r11]
    r10 = t166;

    // 0x14195b26c: mov r9d, r10d
    r9 = t166;

    // 0x14195b26f: and r9d, esi
    r9 = t167;

    // 0x14195b272: sub r10d, edi
    r10 = t168;

    // 0x14195b275: sub r10d, r8d
    r10 = t169;

    // 0x14195b278: and esi, r10d
    rsi = t170;

    // 0x14195b27b: shl r10, 0x17
    r10 = t171;

    // 0x14195b27f: or rdx, r10
    rdx = t172;

    // 0x14195b282: mov r10, r13
    r10 = v7188;

    // 0x14195b285: shr r10, 0x2e
    r10 = t173;

    // 0x14195b289: shr r13, 0x2d
    r13 = t174;

    // 0x14195b28d: and r13d, 0x36836
    r13 = t175;

    // 0x14195b29e: sete r14b
    r14 = t176;

    // 0x14195b2a2: and r14d, eax
    r14 = t177;

    // 0x14195b2aa: setb al
    rax = t178;

    // 0x14195b2ad: or eax, r14d
    rax = t179;

    // 0x14195b2b0: or edi, r8d
    rdi = t180;

    // 0x14195b2b3: neg edi
    rdi = t181;

    // 0x14195b2be: sete r11b
    r11 = t182;

    // 0x14195b2c2: and r11d, r8d
    r11 = t183;

    // 0x14195b2ca: seta dil
    rdi = t184;

    // 0x14195b2ce: or edi, r11d
    rdi = t185;

    // 0x14195b2d1: or edi, r13d
    rdi = t186;

    // 0x14195b2d4: add eax, r10d
    rax = t187;

    // 0x14195b2d7: sub eax, edi
    rax = t188;

    // 0x14195b2e3: and r8, rdx
    r8 = t189;

    // 0x14195b2e6: add eax, 0x1b41b
    rax = t190;

    // 0x14195b2eb: shl rax, 0x2e
    rax = t191;

    // 0x14195b2ef: or r8, rax
    r8 = t192;

    // 0x14195b2f2: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v4438;

    // 0x14195b2f9: sub r15, r8
    r15 = t193;

    // 0x14195b2fc: imul r15, rcx
    r15 = t194;

    // 0x14195b300: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3312;

    // 0x14195b307: or rax, qword ptr [rbp - 0x1f8]
    rax = v3098;

    // 0x14195b30e: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v3208;

    // 0x14195b315: or rsi, rax
    rsi = v8474;

    // 0x14195b318: mov rax, qword ptr [rbp - 0x30]
    rax = v5975;

    // 0x14195b31f: or rax, qword ptr [rbp - 0x38]
    rax = v8492;

    // 0x14195b323: or rsi, rax
    rsi = v8499;

    // 0x14195b326: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6507;

    // 0x14195b32a: mov rcx, rbx
    rcx = v8513;

    // 0x14195b32d: or rcx, qword ptr [rbp - 0x20]
    rcx = v8515;

    // 0x14195b331: or rsi, rcx
    rsi = t195;

    // 0x14195b334: mov r9, qword ptr [rbp - 0x10]
    r9 = v6332;

    // 0x14195b338: or rsi, r9
    rsi = t196;

    // 0x14195b345: imul rdx, rsi
    rdx = t197;

    // 0x14195b353: add r10, rdx
    r10 = t198;

    // 0x14195b356: imul r10, qword ptr [rbp - 0x68]
    r10 = t199;

    // 0x14195b365: imul rdx, rsi
    rdx = t200;

    // 0x14195b373: add rdi, rdx
    rdi = t201;

    // 0x14195b37a: or rax, rcx
    rax = t202;

    // 0x14195b37d: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v4490;

    // 0x14195b384: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4267;

    // 0x14195b38b: sub r11, rcx
    r11 = t203;

    // 0x14195b38e: or rax, r9
    rax = t204;

    // 0x14195b391: imul r11, rax
    r11 = t205;

    // 0x14195b395: add r11, rcx
    r11 = t206;

    // 0x14195b398: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2792;

    // 0x14195b39f: mov r9, qword ptr [rbp - 0x70]
    r9 = v4330;

    // 0x14195b3a3: sub r9, rcx
    r9 = v8623;

    // 0x14195b3a6: imul r9, rax
    r9 = t207;

    // 0x14195b3ae: add r9, rcx
    r9 = v8633;

    // 0x14195b3b1: add r15, r8
    r15 = t208;

    // 0x14195b3b4: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v4529;

    // 0x14195b3cc: mov r14, qword ptr [rbp - 0x1c8]
    r14 = v4516;

    // 0x14195b3f0: mov rcx, qword ptr [rbp - 0x190]
    rcx = v5193;

    // 0x14195b3f7: mov r12, qword ptr [rbp - 0x188]
    r12 = v5361;

    // 0x14195b402: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3932;

    // 0x14195b40b: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4576;

    // 0x14195b467: or r12d, ebx
    r12 = t56;

    // 0x14195b46a: or r12d, ecx
    r12 = t209;

    // 0x14195b479: or esi, r12d
    rsi = t210;

    // 0x14195b480: mov rax, rsi
    rax = v8847;

    // 0x14195b483: mul rdx
    rax = t211;
    rdx = t212;

    // 0x14195b486: add rdx, r14
    rdx = v8861;

    // 0x14195b489: add rax, qword ptr [rbp - 0x108]
    rax = t213;

    // 0x14195b490: adc rdx, qword ptr [rbp - 0x100]
    rdx = t214;

    // 0x14195b497: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v5036;

    // 0x14195b49e: or rcx, qword ptr [rbp - 0x1b0]
    rcx = v4942;

    // 0x14195b4a5: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x14195b4ac: mov r14, qword ptr [rbp - 0x50]
    r14 = v7167;

    // 0x14195b4b4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7905;

    // 0x14195b4bd: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8054;

    // 0x14195b4fe: setne al
    rax = t215;

    // 0x14195b501: or al, byte ptr [rbp - 1]
    rax = t215;

    // 0x14195b507: mov r9, qword ptr [rbp - 0x30]
    r9 = v5975;

    // 0x14195b50e: or eax, ebx
    rax = t56;

    // 0x14195b510: mov r10, rbx
    r10 = v8513;

    // 0x14195b513: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v4542;

    // 0x14195b51a: sub r8, rcx
    r8 = t216;

    // 0x14195b51d: imul r8, rax
    r8 = t217;

    // 0x14195b521: mov rax, qword ptr [rbp - 0x1d8]
    rax = v4503;

    // 0x14195b528: sub rax, rcx
    rax = t218;

    // 0x14195b52b: sub rax, r8
    rax = t219;

    // 0x14195b52e: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6685;

    // 0x14195b532: imul rax, rbx
    rax = v9069;

    // 0x14195b536: add rax, r8
    rax = t220;

    // 0x14195b539: add rcx, rax
    rcx = t221;

    // 0x14195b53c: neg rax
    rax = t222;

    // 0x14195b53f: mov r11, qword ptr [rbp - 0x20]
    r11 = v7145;

    // 0x14195b547: add rax, rcx
    rax = v9091;

    // 0x14195b552: mov rcx, qword ptr [rbp - 0x198]
    rcx = v5433;

    // 0x14195b559: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5830;

    // 0x14195b570: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5870;

    // 0x14195b578: add rax, rcx
    rax = v9132;

    // 0x14195b57b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5953;

    // 0x14195b592: mov r15, qword ptr [rbp - 0x10]
    r15 = v6332;

    // 0x14195b596: imul rcx, r15
    rcx = v9180;

    // 0x14195b59a: mov rdx, qword ptr [rbp - 0x180]
    rdx = v6430;

    // 0x14195b5a1: sub rdx, rax
    rdx = t223;

    // 0x14195b5a4: sub rdx, rcx
    rdx = t224;

    // 0x14195b5a7: mov rsi, rdx
    rsi = v9204;

    // 0x14195b5b4: add rdx, rsi
    rdx = t225;

    // 0x14195b5b7: imul rdx, r10
    rdx = t226;

    // 0x14195b5bb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7029;

    // 0x14195b5c5: sub rsi, rdx
    rsi = t227;

    // 0x14195b5c8: mov r8, rsi
    r8 = v9246;

    // 0x14195b5d5: add rsi, r8
    rsi = t228;

    // 0x14195b5df: add rax, rdx
    rax = t229;

    // 0x14195b5ec: add rcx, rax
    rcx = t230;

    // 0x14195b5f3: add rcx, rsi
    rcx = v9292;

    // 0x14195b608: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3338;

    // 0x14195b60c: imul rax, rcx
    rax = v9323;

    // 0x14195b61a: imul rdx, rcx
    rdx = v9331;

    // 0x14195b62f: sub rdx, rcx
    rdx = v9333;

    // 0x14195b63f: imul rsi, r9
    rsi = v9361;

    // 0x14195b653: imul rdi, r15
    rdi = v9383;

    // 0x14195b667: imul r8, r10
    r8 = t231;

    // 0x14195b66b: sub rdx, r8
    rdx = t232;

    // 0x14195b678: add r9, rdx
    r9 = t233;

    // 0x14195b67b: imul r9, rbx
    r9 = v9427;

    // 0x14195b67f: sub rdx, r9
    rdx = t234;

    // 0x14195b68c: add r10, rdx
    r10 = t235;

    // 0x14195b697: add rax, rcx
    rax = v9461;

    // 0x14195b6a0: add rax, r8
    rax = t236;

    // 0x14195b6a3: add rax, r9
    rax = t237;

    // 0x14195b6a6: add rax, r10
    rax = v9501;

    // 0x14195b6b3: add rcx, rax
    rcx = t238;

    // 0x14195b6b6: add rcx, r14
    rcx = t239;

    // 0x14195b6c0: pop rbp
    rbp = v2057;

    // 0x14044dc45: mov rsp, r12
    rsp = v8898;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8913;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8926;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8649;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8637;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8613;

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
    rdi = v8641;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t240;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9113;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v9561;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v9561;

    // 0x140016112: imul r9, r8
    r9 = t241;

    // 0x140016116: mov r10, r9
    r10 = v9678;

    // 0x140016119: shr r10, 0x20
    r10 = t242;

    // 0x14001611d: mov rcx, r9
    rcx = v9678;

    // 0x140016120: shr rcx, 0x3c
    rcx = t243;

    // 0x140016124: shr r10, cl
    r10 = t244;

    // 0x140016127: xor r10, r9
    r10 = t245;

    // 0x14001612a: imul r10, r8
    r10 = t246;

    // 0x14001612e: xor r10, rax
    r10 = t247;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t248;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t249;

    // 0x140016155: xor rcx, rax
    rcx = t250;

    // 0x140016158: xor rcx, rdx
    rcx = t251;

    // 0x140016165: imul rax, r10
    rax = t252;

    // 0x140016170: sub rdx, rax
    rdx = t253;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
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
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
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
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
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
    *(uint8_t*)0x7fff001feecf = t275;
    *(uint8_t*)0x7fff001feece = t276;
    *(uint8_t*)0x7fff001feecd = t277;
    *(uint8_t*)0x7fff001feecc = t278;
    *(uint8_t*)0x7fff001feecb = t279;
    *(uint8_t*)0x7fff001feeca = t280;
    *(uint8_t*)0x7fff001feec9 = t281;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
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
    *(uint8_t*)0x7fff001fef2f = t289;
    *(uint8_t*)0x7fff001fef2e = t290;
    *(uint8_t*)0x7fff001fef2d = t291;
    *(uint8_t*)0x7fff001fef2c = t292;
    *(uint8_t*)0x7fff001fef2b = t293;
    *(uint8_t*)0x7fff001fef2a = t294;
    *(uint8_t*)0x7fff001fef29 = t295;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t296;
    *(uint8_t*)0x7fff001fef3e = t297;
    *(uint8_t*)0x7fff001fef3d = t298;
    *(uint8_t*)0x7fff001fef3c = t299;
    *(uint8_t*)0x7fff001fef3b = t300;
    *(uint8_t*)0x7fff001fef3a = t301;
    *(uint8_t*)0x7fff001fef39 = t302;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t303;
    *(uint8_t*)0x7fff001fef46 = t304;
    *(uint8_t*)0x7fff001fef45 = t305;
    *(uint8_t*)0x7fff001fef44 = t306;
    *(uint8_t*)0x7fff001fef43 = t307;
    *(uint8_t*)0x7fff001fef42 = t308;
    *(uint8_t*)0x7fff001fef41 = t309;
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
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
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
    *(uint8_t*)0x7fff001fef97 = t317;
    *(uint8_t*)0x7fff001fef96 = t318;
    *(uint8_t*)0x7fff001fef95 = t319;
    *(uint8_t*)0x7fff001fef94 = t320;
    *(uint8_t*)0x7fff001fef93 = t321;
    *(uint8_t*)0x7fff001fef92 = t322;
    *(uint8_t*)0x7fff001fef91 = t323;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t324;
    *(uint8_t*)0x7fff001fef9e = t325;
    *(uint8_t*)0x7fff001fef9d = t326;
    *(uint8_t*)0x7fff001fef9c = t327;
    *(uint8_t*)0x7fff001fef9b = t328;
    *(uint8_t*)0x7fff001fef9a = t329;
    *(uint8_t*)0x7fff001fef99 = t330;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t331;
    *(uint8_t*)0x7fff001fefb6 = t332;
    *(uint8_t*)0x7fff001fefb5 = t333;
    *(uint8_t*)0x7fff001fefb4 = t334;
    *(uint8_t*)0x7fff001fefb3 = t335;
    *(uint8_t*)0x7fff001fefb2 = t336;
    *(uint8_t*)0x7fff001fefb1 = t337;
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

    // 0x1403a9814: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142550b2d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142550b3e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14195a1db: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14195a1f8: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14195a204: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x14195a217: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14195a21c: cmp edx, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195a23f: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195a2cf: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195a2d6: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3098;

    // 0x14195a2e2: mov dword ptr [rbp - 0xc4], edx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x14195a317: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3072;

    // 0x14195a327: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195a32d: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3208;

    // 0x14195a337: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14195a366: mov eax, ebx
    *(bytes<0>*)<sym> = t338;

    // 0x14195a37a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195a380: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3312;

    // 0x14195a38f: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x1;
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x14195a3a6: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2996;

    // 0x14195a3b4: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3368;

    // 0x14195a3c9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x377e8df3b5ba73d7;

    // 0x14195a3cc: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14195a3dc: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x377e8df3b5ba73d8;

    // 0x14195a3df: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xaa;
    *(uint8_t*)0x7fff001fee0e = 0x33;
    *(uint8_t*)0x7fff001fee0d = 0x95;
    *(uint8_t*)0x7fff001fee0c = 0x14;
    *(uint8_t*)0x7fff001fee0b = 0x91;
    *(uint8_t*)0x7fff001fee0a = 0xa6;
    *(uint8_t*)0x7fff001fee09 = 0x68;
    *(uint64_t*)0x7fff001fee08 = v3385;

    // 0x14195a3fd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3453;

    // 0x14195a411: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x71;
    *(uint8_t*)0x7fff001fec4e = 0x53;
    *(uint8_t*)0x7fff001fec4d = 0x59;
    *(uint8_t*)0x7fff001fec4c = 0x96;
    *(uint8_t*)0x7fff001fec4b = 0x3d;
    *(uint8_t*)0x7fff001fec4a = 0x61;
    *(uint8_t*)0x7fff001fec49 = 0xdb;
    *(uint64_t*)0x7fff001fec48 = v3472;

    // 0x14195a427: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xc5;
    *(uint8_t*)0x7fff001fed2e = 0xa6;
    *(uint8_t*)0x7fff001fed2d = 0x9d;
    *(uint8_t*)0x7fff001fed2c = 0x7e;
    *(uint8_t*)0x7fff001fed2b = 0x53;
    *(uint8_t*)0x7fff001fed2a = 0x98;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v3499;

    // 0x14195a432: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v3518;

    // 0x14195a448: cmp edx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195a45f: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195a46f: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v2938;

    // 0x14195a4ab: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195a4b9: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v2836;

    // 0x14195a4ca: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195a4e4: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3788;

    // 0x14195a4f5: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3816;

    // 0x14195a510: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3851;

    // 0x14195a52a: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3898;

    // 0x14195a532: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3917;

    // 0x14195a53d: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x14195a54e: cmp edi, esi
    *(bytes<0>*)<sym> = 0x38;

    // 0x14195a567: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195a58c: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4039;

    // 0x14195a599: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3338;

    // 0x14195a5a1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint64_t*)0x7fff001feda8 = v4078;

    // 0x14195a5bc: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3932;

    // 0x14195a5c3: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4111;

    // 0x14195a5d5: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0xbf;

    // 0x14195a5e5: cmp edi, esi
    *(bytes<0>*)<sym> = 0x28;

    // 0x14195a5fa: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195a609: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xec;
    *(uint64_t*)0x7fff001fecc0 = v4226;

    // 0x14195a65b: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4309;

    // 0x14195a66d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t339;
    *(uint8_t*)0x7fff001fedc6 = t340;
    *(uint8_t*)0x7fff001fedc5 = t341;
    *(uint8_t*)0x7fff001fedc4 = t342;
    *(uint8_t*)0x7fff001fedc3 = t343;
    *(uint8_t*)0x7fff001fedc2 = t344;
    *(uint8_t*)0x7fff001fedc1 = t345;
    *(uint64_t*)0x7fff001fedc0 = v4330;

    // 0x14195a67b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t346;
    *(uint8_t*)0x7fff001fede6 = t347;
    *(uint8_t*)0x7fff001fede5 = t348;
    *(uint8_t*)0x7fff001fede4 = t349;
    *(uint8_t*)0x7fff001fede3 = t350;
    *(uint8_t*)0x7fff001fede2 = t351;
    *(uint8_t*)0x7fff001fede1 = t352;
    *(uint64_t*)0x7fff001fede0 = v4359;

    // 0x14195a68c: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf0a7e899021e504;

    // 0x14195a6a8: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x2d;
    *(uint8_t*)0x7fff001fedbe = 0x5b;
    *(uint8_t*)0x7fff001fedbd = 0xa5;
    *(uint8_t*)0x7fff001fedbc = 0xdf;
    *(uint8_t*)0x7fff001fedbb = 0x42;
    *(uint8_t*)0x7fff001fedba = 0xfd;
    *(uint8_t*)0x7fff001fedb9 = 0x30;
    *(uint64_t*)0x7fff001fedb8 = v4399;

    // 0x14195a6b0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t353;
    *(uint8_t*)0x7fff001fee1e = t354;
    *(uint8_t*)0x7fff001fee1d = t355;
    *(uint8_t*)0x7fff001fee1c = t356;
    *(uint8_t*)0x7fff001fee1b = t357;
    *(uint8_t*)0x7fff001fee1a = t358;
    *(uint8_t*)0x7fff001fee19 = t359;
    *(uint64_t*)0x7fff001fee18 = v4412;

    // 0x14195a6b8: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t360;
    *(uint8_t*)0x7fff001fed8e = t361;
    *(uint8_t*)0x7fff001fed8d = t362;
    *(uint8_t*)0x7fff001fed8c = t363;
    *(uint8_t*)0x7fff001fed8b = t364;
    *(uint8_t*)0x7fff001fed8a = t365;
    *(uint8_t*)0x7fff001fed89 = t366;
    *(uint64_t*)0x7fff001fed88 = v4425;

    // 0x14195a6c3: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t367;
    *(uint8_t*)0x7fff001fec96 = t368;
    *(uint8_t*)0x7fff001fec95 = t369;
    *(uint8_t*)0x7fff001fec94 = t370;
    *(uint8_t*)0x7fff001fec93 = t371;
    *(uint8_t*)0x7fff001fec92 = t372;
    *(uint8_t*)0x7fff001fec91 = t373;
    *(uint64_t*)0x7fff001fec90 = v4438;

    // 0x14195a6d1: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t374;
    *(uint8_t*)0x7fff001fed66 = t375;
    *(uint8_t*)0x7fff001fed65 = t376;
    *(uint8_t*)0x7fff001fed64 = t377;
    *(uint8_t*)0x7fff001fed63 = t378;
    *(uint8_t*)0x7fff001fed62 = t379;
    *(uint8_t*)0x7fff001fed61 = t380;
    *(uint64_t*)0x7fff001fed60 = v4451;

    // 0x14195a6df: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v4464;

    // 0x14195a6ea: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v4477;

    // 0x14195a6f5: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t381;
    *(uint8_t*)0x7fff001fec7e = t382;
    *(uint8_t*)0x7fff001fec7d = t383;
    *(uint8_t*)0x7fff001fec7c = t384;
    *(uint8_t*)0x7fff001fec7b = t385;
    *(uint8_t*)0x7fff001fec7a = t386;
    *(uint8_t*)0x7fff001fec79 = t387;
    *(uint64_t*)0x7fff001fec78 = v4490;

    // 0x14195a703: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = t388;
    *(uint8_t*)0x7fff001fec5e = t389;
    *(uint8_t*)0x7fff001fec5d = t390;
    *(uint8_t*)0x7fff001fec5c = t391;
    *(uint8_t*)0x7fff001fec5b = t392;
    *(uint8_t*)0x7fff001fec5a = t393;
    *(uint8_t*)0x7fff001fec59 = t394;
    *(uint64_t*)0x7fff001fec58 = v4503;

    // 0x14195a711: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4516;

    // 0x14195a71f: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4529;

    // 0x14195a72d: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t395;
    *(uint8_t*)0x7fff001fec66 = t396;
    *(uint8_t*)0x7fff001fec65 = t397;
    *(uint8_t*)0x7fff001fec64 = t398;
    *(uint8_t*)0x7fff001fec63 = t399;
    *(uint8_t*)0x7fff001fec62 = t400;
    *(uint8_t*)0x7fff001fec61 = t401;
    *(uint64_t*)0x7fff001fec60 = v4542;

    // 0x14195a846: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t402;
    *(uint8_t*)0x7fff001fecce = t403;
    *(uint8_t*)0x7fff001feccd = t404;
    *(uint8_t*)0x7fff001feccc = t405;
    *(uint8_t*)0x7fff001feccb = t406;
    *(uint8_t*)0x7fff001fecca = t407;
    *(uint8_t*)0x7fff001fecc9 = t408;
    *(uint64_t*)0x7fff001fecc8 = v4868;

    // 0x14195a850: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4267;

    // 0x14195a868: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4910;

    // 0x14195a87c: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4942;

    // 0x14195a887: mov dword ptr [rbp - 0xbc], edi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint32_t*)0x7fff001fed74 = 0x1;

    // 0x14195a8cb: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5036;

    // 0x14195a8d5: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x1;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x14195a8e2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5073;

    // 0x14195a92c: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4576;

    // 0x14195a93a: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x3;
    *(uint8_t*)0x7fff001feca6 = 0xb8;
    *(uint8_t*)0x7fff001feca5 = 0xcf;
    *(uint8_t*)0x7fff001feca4 = 0xd4;
    *(uint8_t*)0x7fff001feca3 = 0xbe;
    *(uint8_t*)0x7fff001feca2 = 0x46;
    *(uint8_t*)0x7fff001feca1 = 0x66;
    *(uint64_t*)0x7fff001feca0 = v5193;

    // 0x14195a9d5: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x1;
    *(uint8_t*)0x7fff001feca9 = 0x60;
    *(uint64_t*)0x7fff001feca8 = v5361;

    // 0x14195aa0f: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x66;
    *(uint8_t*)0x7fff001fec9e = 0xb0;
    *(uint8_t*)0x7fff001fec9d = 0x8;
    *(uint8_t*)0x7fff001fec9c = 0x7d;
    *(uint8_t*)0x7fff001fec9b = 0x94;
    *(uint8_t*)0x7fff001fec9a = 0xf0;
    *(uint8_t*)0x7fff001fec99 = 0x20;
    *(uint64_t*)0x7fff001fec98 = v5433;

    // 0x14195aa67: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xebb002346185fb71;

    // 0x14195aa6e: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14195aaad: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x29454f7633f878c1;

    // 0x14195aac8: mov dword ptr [rbp - 0xb4], edi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x14195ab03: movups xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint8_t*)0x7fff001fed18 = 0xff;
    *(uint128_t*)0x7fff001fed10 = 0xffffffffffffffffc5a69d7e5398ee5c;

    // 0x14195ab20: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6d26067e8a78b960;

    // 0x14195ab2a: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14195ab5f: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x91;
    *(uint8_t*)0x7fff001fed96 = 0xe2;
    *(uint8_t*)0x7fff001fed95 = 0x10;
    *(uint8_t*)0x7fff001fed94 = 0x82;
    *(uint8_t*)0x7fff001fed93 = 0xcd;
    *(uint8_t*)0x7fff001fed92 = 0x8d;
    *(uint8_t*)0x7fff001fed91 = 0x56;
    *(uint64_t*)0x7fff001fed90 = v5830;

    // 0x14195ab82: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5870;

    // 0x14195abbc: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x8e;
    *(uint8_t*)0x7fff001fed9e = 0x96;
    *(uint8_t*)0x7fff001fed9d = 0xfb;
    *(uint8_t*)0x7fff001fed9c = 0xb2;
    *(uint8_t*)0x7fff001fed9b = 0x9d;
    *(uint8_t*)0x7fff001fed9a = 0xd2;
    *(uint8_t*)0x7fff001fed99 = 0xac;
    *(uint64_t*)0x7fff001fed98 = v5953;

    // 0x14195abcd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5975;

    // 0x14195ac92: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t409;
    *(uint8_t*)0x7fff001fece6 = t410;
    *(uint8_t*)0x7fff001fece5 = t411;
    *(uint8_t*)0x7fff001fece4 = t412;
    *(uint8_t*)0x7fff001fece3 = t413;
    *(uint8_t*)0x7fff001fece2 = t414;
    *(uint8_t*)0x7fff001fece1 = t415;
    *(uint64_t*)0x7fff001fece0 = v6190;

    // 0x14195acb3: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t416;
    *(uint8_t*)0x7fff001fecde = t417;
    *(uint8_t*)0x7fff001fecdd = t418;
    *(uint8_t*)0x7fff001fecdc = t419;
    *(uint8_t*)0x7fff001fecdb = t420;
    *(uint8_t*)0x7fff001fecda = t421;
    *(uint8_t*)0x7fff001fecd9 = t422;
    *(uint64_t*)0x7fff001fecd8 = v6230;

    // 0x14195acf6: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t423;
    *(uint8_t*)0x7fff001fecee = t424;
    *(uint8_t*)0x7fff001feced = t425;
    *(uint8_t*)0x7fff001fecec = t426;
    *(uint8_t*)0x7fff001feceb = t427;
    *(uint8_t*)0x7fff001fecea = t428;
    *(uint8_t*)0x7fff001fece9 = t429;
    *(uint64_t*)0x7fff001fece8 = v6310;

    // 0x14195ad06: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6332;

    // 0x14195ad4d: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t430;
    *(uint8_t*)0x7fff001fecb6 = t431;
    *(uint8_t*)0x7fff001fecb5 = t432;
    *(uint8_t*)0x7fff001fecb4 = t433;
    *(uint8_t*)0x7fff001fecb3 = t434;
    *(uint8_t*)0x7fff001fecb2 = t435;
    *(uint8_t*)0x7fff001fecb1 = t436;
    *(uint64_t*)0x7fff001fecb0 = v6430;

    // 0x14195ad5a: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x23;
    *(uint8_t*)0x7fff001fed06 = 0xc5;
    *(uint8_t*)0x7fff001fed05 = 0xbd;
    *(uint8_t*)0x7fff001fed04 = 0xda;
    *(uint8_t*)0x7fff001fed03 = 0x73;
    *(uint8_t*)0x7fff001fed02 = 0x4e;
    *(uint8_t*)0x7fff001fed01 = 0xb5;
    *(uint64_t*)0x7fff001fed00 = v6003;

    // 0x14195ad64: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0xd2;
    *(uint8_t*)0x7fff001fecfe = 0x37;
    *(uint8_t*)0x7fff001fecfd = 0x23;
    *(uint8_t*)0x7fff001fecfc = 0x29;
    *(uint8_t*)0x7fff001fecfb = 0xc3;
    *(uint8_t*)0x7fff001fecfa = 0x19;
    *(uint8_t*)0x7fff001fecf9 = 0xbe;
    *(uint64_t*)0x7fff001fecf8 = v6350;

    // 0x14195ad7b: and r8d, edi
    *(bytes<0>*)<sym> = t437;

    // 0x14195ad7e: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t438;
    *(uint8_t*)0x7fff001fedd6 = t439;
    *(uint8_t*)0x7fff001fedd5 = t440;
    *(uint8_t*)0x7fff001fedd4 = t441;
    *(uint8_t*)0x7fff001fedd3 = t442;
    *(uint8_t*)0x7fff001fedd2 = t443;
    *(uint8_t*)0x7fff001fedd1 = t444;
    *(uint64_t*)0x7fff001fedd0 = v6507;

    // 0x14195ad8a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xf5;
    *(uint8_t*)0x7fff001fecf6 = 0xfc;
    *(uint8_t*)0x7fff001fecf5 = 0xe1;
    *(uint8_t*)0x7fff001fecf4 = 0x4;
    *(uint8_t*)0x7fff001fecf3 = 0x36;
    *(uint8_t*)0x7fff001fecf2 = 0x68;
    *(uint8_t*)0x7fff001fecf1 = 0x73;
    *(uint64_t*)0x7fff001fecf0 = v6529;

    // 0x14195ae13: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6685;

    // 0x14195ae1b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t445;
    *(uint8_t*)0x7fff001fed0e = t446;
    *(uint8_t*)0x7fff001fed0d = t447;
    *(uint8_t*)0x7fff001fed0c = t448;
    *(uint8_t*)0x7fff001fed0b = t449;
    *(uint8_t*)0x7fff001fed0a = t450;
    *(uint8_t*)0x7fff001fed09 = t451;
    *(uint64_t*)0x7fff001fed08 = v6698;

    // 0x14195ae31: cmp r12, rax
    *(bytes<0>*)<sym> = 0x31cdb5b34a29c7fd;

    // 0x14195ae3a: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x14195ae99: cmp r10, rax
    *(bytes<0>*)<sym> = 0x50c6a6ab60c01b76;

    // 0x14195aedc: mov qword ptr [r15 + r12], rcx
    *(uint64_t*)0x7fff001fed10 = v6882;

    // 0x14195aefe: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8923ecd1939acb2f;

    // 0x14195af11: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14195af47: mov qword ptr [rcx + r8], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7005;

    // 0x14195af55: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0xf4;
    *(uint8_t*)0x7fff001fedde = 0xf8;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x10;
    *(uint8_t*)0x7fff001feddb = 0xfb;
    *(uint8_t*)0x7fff001fedda = 0x8e;
    *(uint8_t*)0x7fff001fedd9 = 0xc9;
    *(uint64_t*)0x7fff001fedd8 = v7029;

    // 0x14195afaa: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7145;

    // 0x14195afb5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t452;
    *(uint8_t*)0x7fff001fede6 = t453;
    *(uint8_t*)0x7fff001fede5 = t454;
    *(uint8_t*)0x7fff001fede4 = t455;
    *(uint8_t*)0x7fff001fede3 = t456;
    *(uint8_t*)0x7fff001fede2 = t457;
    *(uint8_t*)0x7fff001fede1 = t458;
    *(uint64_t*)0x7fff001fede0 = v7167;

    // 0x14195afc5: mov eax, r13d
    *(bytes<0>*)<sym> = t459;

    // 0x14195afc8: and eax, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x14195afca: add eax, eax
    *(bytes<0>*)<sym> = t461;

    // 0x14195afcc: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t462;

    // 0x14195afd5: and r8d, edx
    *(bytes<0>*)<sym> = t463;

    // 0x14195afd8: neg eax
    *(bytes<0>*)<sym> = t464;

    // 0x14195afda: add eax, r13d
    *(bytes<0>*)<sym> = t465;

    // 0x14195afdd: add eax, 0x6799ba
    *(bytes<0>*)<sym> = t466;

    // 0x14195afe2: and eax, edx
    *(bytes<0>*)<sym> = t467;

    // 0x14195aff8: and edx, 0x6f2d38
    *(bytes<0>*)<sym> = t468;

    // 0x14195b000: cmp r8d, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x14195b008: cmp eax, r8d
    *(bytes<0>*)<sym> = t470;

    // 0x14195b00f: add edi, ebx
    *(bytes<0>*)<sym> = t471;

    // 0x14195b017: lea ecx, [rdi + r9]
    *(bytes<0>*)<sym> = t472;

    // 0x14195b01e: and r8d, r14d
    *(bytes<0>*)<sym> = t473;

    // 0x14195b021: sub ecx, edx
    *(bytes<0>*)<sym> = t474;

    // 0x14195b023: sub ecx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x14195b025: and r14d, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x14195b03d: and r10d, 0x776
    *(bytes<0>*)<sym> = t477;

    // 0x14195b047: cmp r8d, r9d
    *(bytes<0>*)<sym> = t478;

    // 0x14195b051: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t479;

    // 0x14195b05b: and r9d, ebx
    *(bytes<0>*)<sym> = t480;

    // 0x14195b05e: or r9d, r11d
    *(bytes<0>*)<sym> = t481;

    // 0x14195b063: or edx, esi
    *(bytes<0>*)<sym> = t482;

    // 0x14195b069: and edi, esi
    *(bytes<0>*)<sym> = t483;

    // 0x14195b06d: cmp r14d, r8d
    *(bytes<0>*)<sym> = t484;

    // 0x14195b073: or edx, edi
    *(bytes<0>*)<sym> = t485;

    // 0x14195b075: or edx, r10d
    *(bytes<0>*)<sym> = t486;

    // 0x14195b078: add r9d, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x14195b07b: sub r9d, edx
    *(bytes<0>*)<sym> = t488;

    // 0x14195b08b: add r9d, 0x3bb
    *(bytes<0>*)<sym> = t489;

    // 0x14195b0da: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t490;
    *(uint8_t*)0x7fff001fee1e = t491;
    *(uint8_t*)0x7fff001fee1d = t492;
    *(uint8_t*)0x7fff001fee1c = t493;
    *(uint8_t*)0x7fff001fee1b = t494;
    *(uint8_t*)0x7fff001fee1a = t495;
    *(uint8_t*)0x7fff001fee19 = t496;
    *(uint64_t*)0x7fff001fee18 = v7635;

    // 0x14195b137: and eax, 0x7f2b65
    *(bytes<0>*)<sym> = t497;

    // 0x14195b13c: cmp r11, r15
    *(bytes<0>*)<sym> = t498;

    // 0x14195b13f: adc r14d, 0
    *(bytes<0>*)<sym> = t499;

    // 0x14195b146: cmp r11, rbx
    *(bytes<0>*)<sym> = t500;

    // 0x14195b149: sbb r14d, eax
    *(bytes<0>*)<sym> = t501;

    // 0x14195b14f: add r14d, 0x3f95b2
    *(bytes<0>*)<sym> = t502;

    // 0x14195b189: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t503;
    *(uint8_t*)0x7fff001fee1e = t504;
    *(uint8_t*)0x7fff001fee1d = t505;
    *(uint8_t*)0x7fff001fee1c = t506;
    *(uint8_t*)0x7fff001fee1b = t507;
    *(uint8_t*)0x7fff001fee1a = t508;
    *(uint8_t*)0x7fff001fee19 = t509;
    *(uint64_t*)0x7fff001fee18 = v7905;

    // 0x14195b1ee: movzx ecx, cl
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x14195b1f1: and ecx, edi
    *(bytes<0>*)<sym> = t512;

    // 0x14195b20a: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t513;
    *(uint8_t*)0x7fff001fed8e = t514;
    *(uint8_t*)0x7fff001fed8d = t515;
    *(uint8_t*)0x7fff001fed8c = t516;
    *(uint8_t*)0x7fff001fed8b = t517;
    *(uint8_t*)0x7fff001fed8a = t518;
    *(uint8_t*)0x7fff001fed89 = t519;
    *(uint64_t*)0x7fff001fed88 = v8054;

    // 0x14195b217: mov eax, r13d
    *(bytes<0>*)<sym> = t459;

    // 0x14195b21a: and eax, r8d
    *(bytes<0>*)<sym> = t520;

    // 0x14195b21d: add eax, eax
    *(bytes<0>*)<sym> = t521;

    // 0x14195b21f: lea r9d, [r8 + r13]
    *(bytes<0>*)<sym> = t522;

    // 0x14195b228: and r9d, esi
    *(bytes<0>*)<sym> = t523;

    // 0x14195b22b: neg eax
    *(bytes<0>*)<sym> = t524;

    // 0x14195b22d: lea edx, [rax + r13]
    *(bytes<0>*)<sym> = t525;

    // 0x14195b231: add edx, 0x1e6957
    *(bytes<0>*)<sym> = t526;

    // 0x14195b237: and edx, esi
    *(bytes<0>*)<sym> = t527;

    // 0x14195b247: and edi, 0x6a5f24
    *(bytes<0>*)<sym> = t528;

    // 0x14195b24f: cmp r9d, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x14195b258: cmp edx, r9d
    *(bytes<0>*)<sym> = t530;

    // 0x14195b25f: add r12d, eax
    *(bytes<0>*)<sym> = t531;

    // 0x14195b268: lea r10d, [r12 + r11]
    *(bytes<0>*)<sym> = t532;

    // 0x14195b26f: and r9d, esi
    *(bytes<0>*)<sym> = t533;

    // 0x14195b272: sub r10d, edi
    *(bytes<0>*)<sym> = t534;

    // 0x14195b275: sub r10d, r8d
    *(bytes<0>*)<sym> = t535;

    // 0x14195b278: and esi, r10d
    *(bytes<0>*)<sym> = t536;

    // 0x14195b28d: and r13d, 0x36836
    *(bytes<0>*)<sym> = t537;

    // 0x14195b297: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = t538;

    // 0x14195b2a2: and r14d, eax
    *(bytes<0>*)<sym> = t539;

    // 0x14195b2a7: cmp r9d, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x14195b2ad: or eax, r14d
    *(bytes<0>*)<sym> = t541;

    // 0x14195b2b0: or edi, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x14195b2b3: neg edi
    *(bytes<0>*)<sym> = t543;

    // 0x14195b2b8: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t544;

    // 0x14195b2c2: and r11d, r8d
    *(bytes<0>*)<sym> = t545;

    // 0x14195b2c7: cmp esi, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x14195b2ce: or edi, r11d
    *(bytes<0>*)<sym> = t547;

    // 0x14195b2d1: or edi, r13d
    *(bytes<0>*)<sym> = t548;

    // 0x14195b2d4: add eax, r10d
    *(bytes<0>*)<sym> = t549;

    // 0x14195b2d7: sub eax, edi
    *(bytes<0>*)<sym> = t550;

    // 0x14195b2e6: add eax, 0x1b41b
    *(bytes<0>*)<sym> = t551;

    // 0x14195b3fe: mov qword ptr [rax + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v8701;

    // 0x14195b46a: or r12d, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x14195b479: or esi, r12d
    *(bytes<0>*)<sym> = t553;

    // 0x14195b4b0: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t554;
    *(uint8_t*)0x7fff001fee46 = t555;
    *(uint8_t*)0x7fff001fee45 = t556;
    *(uint8_t*)0x7fff001fee44 = t557;
    *(uint8_t*)0x7fff001fee43 = t558;
    *(uint8_t*)0x7fff001fee42 = t559;
    *(uint8_t*)0x7fff001fee41 = t560;
    *(uint64_t*)0x7fff001fee40 = v8900;

    // 0x14195b4b8: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t561;
    *(uint8_t*)0x7fff001fee4e = t562;
    *(uint8_t*)0x7fff001fee4d = t563;
    *(uint8_t*)0x7fff001fee4c = t564;
    *(uint8_t*)0x7fff001fee4b = t565;
    *(uint8_t*)0x7fff001fee4a = t566;
    *(uint8_t*)0x7fff001fee49 = t567;
    *(uint64_t*)0x7fff001fee48 = v8913;

    // 0x14195b4c4: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t568;
    *(uint8_t*)0x7fff001fee76 = t569;
    *(uint8_t*)0x7fff001fee75 = t570;
    *(uint8_t*)0x7fff001fee74 = t571;
    *(uint8_t*)0x7fff001fee73 = t572;
    *(uint8_t*)0x7fff001fee72 = t573;
    *(uint8_t*)0x7fff001fee71 = t574;
    *(uint64_t*)0x7fff001fee70 = v8926;

    // 0x14195b4c9: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t575;
    *(uint8_t*)0x7fff001fee96 = t576;
    *(uint8_t*)0x7fff001fee95 = t577;
    *(uint8_t*)0x7fff001fee94 = t578;
    *(uint8_t*)0x7fff001fee93 = t579;
    *(uint8_t*)0x7fff001fee92 = t580;
    *(uint8_t*)0x7fff001fee91 = t581;
    *(uint64_t*)0x7fff001fee90 = v8649;

    // 0x14195b4ce: mov qword ptr [r12 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = t582;
    *(uint8_t*)0x7fff001feeee = t583;
    *(uint8_t*)0x7fff001feeed = t584;
    *(uint8_t*)0x7fff001feeec = t585;
    *(uint8_t*)0x7fff001feeeb = t586;
    *(uint8_t*)0x7fff001feeea = t587;
    *(uint8_t*)0x7fff001feee9 = t588;
    *(uint64_t*)0x7fff001feee8 = v8556;

    // 0x14195b4d6: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8637;

    // 0x14195b4de: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t589;
    *(uint8_t*)0x7fff001fef46 = t590;
    *(uint8_t*)0x7fff001fef45 = t591;
    *(uint8_t*)0x7fff001fef44 = t592;
    *(uint8_t*)0x7fff001fef43 = t593;
    *(uint8_t*)0x7fff001fef42 = t594;
    *(uint8_t*)0x7fff001fef41 = t595;
    *(uint64_t*)0x7fff001fef40 = v8613;

    // 0x14195b4e6: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t596;
    *(uint8_t*)0x7fff001fef9e = t597;
    *(uint8_t*)0x7fff001fef9d = t598;
    *(uint8_t*)0x7fff001fef9c = t599;
    *(uint8_t*)0x7fff001fef9b = t600;
    *(uint8_t*)0x7fff001fef9a = t601;
    *(uint8_t*)0x7fff001fef99 = t602;
    *(uint64_t*)0x7fff001fef98 = v8641;

    // 0x14195b4ee: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t603;
    *(uint8_t*)0x7fff001fefae = t604;
    *(uint8_t*)0x7fff001fefad = t605;
    *(uint8_t*)0x7fff001fefac = t606;
    *(uint8_t*)0x7fff001fefab = t607;
    *(uint8_t*)0x7fff001fefaa = t608;
    *(uint8_t*)0x7fff001fefa9 = t609;
    *(uint64_t*)0x7fff001fefa8 = v8881;

    // 0x14195b4f6: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t610;
    *(uint8_t*)0x7fff001fefa6 = t611;
    *(uint8_t*)0x7fff001fefa5 = t612;
    *(uint8_t*)0x7fff001fefa4 = t613;
    *(uint8_t*)0x7fff001fefa3 = t614;
    *(uint8_t*)0x7fff001fefa2 = t615;
    *(uint8_t*)0x7fff001fefa1 = t616;
    *(uint64_t*)0x7fff001fefa0 = v8873;

    // 0x14195b54a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t617;
    *(uint8_t*)0x7fff001fefb6 = t618;
    *(uint8_t*)0x7fff001fefb5 = t619;
    *(uint8_t*)0x7fff001fefb4 = t620;
    *(uint8_t*)0x7fff001fefb3 = t621;
    *(uint8_t*)0x7fff001fefb2 = t622;
    *(uint8_t*)0x7fff001fefb1 = t623;
    *(uint64_t*)0x7fff001fefb0 = v9113;

    // 0x14195b5f6: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t624;
    *(uint8_t*)0x7fff001fefde = t625;
    *(uint8_t*)0x7fff001fefdd = t626;
    *(uint8_t*)0x7fff001fefdc = t627;
    *(uint8_t*)0x7fff001fefdb = t628;
    *(uint8_t*)0x7fff001fefda = t629;
    *(uint8_t*)0x7fff001fefd9 = t630;
    *(uint64_t*)0x7fff001fefd8 = v9304;

    // 0x14044dc48: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xdc;
    *(uint64_t*)0x7fff001fee38 = 0x14044dc4d;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t631;

    // 0x14044dc55: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xdc;
    *(uint64_t*)0x7fff001feff8 = 0x14044dc59;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t632;
    *(uint8_t*)0x7fff001feff6 = t633;
    *(uint8_t*)0x7fff001feff5 = t634;
    *(uint8_t*)0x7fff001feff4 = t635;
    *(uint8_t*)0x7fff001feff3 = t636;
    *(uint8_t*)0x7fff001feff2 = t637;
    *(uint8_t*)0x7fff001feff1 = t638;
    *(uint64_t*)0x7fff001feff0 = v9581;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t639;
    *(uint8_t*)0x7fff001fefee = t640;
    *(uint8_t*)0x7fff001fefed = t641;
    *(uint8_t*)0x7fff001fefec = t642;
    *(uint8_t*)0x7fff001fefeb = t643;
    *(uint8_t*)0x7fff001fefea = t644;
    *(uint8_t*)0x7fff001fefe9 = t645;
    *(uint64_t*)0x7fff001fefe8 = v9611;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x68b8593b3d2b5440: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t646;
    *(uint8_t*)0x598286230c4c21a0 = t646;

    // 0x68b8593b3d2b5442: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t647;
    *(uint8_t*)0x598286230c4c21a0 = t647;

    // 0x68b8593b3d2b5444: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t648;
    *(uint8_t*)0x598286230c4c21a0 = t648;

    // 0x68b8593b3d2b5446: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t649;
    *(uint8_t*)0x598286230c4c21a0 = t649;

    // 0x68b8593b3d2b5448: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t650;
    *(uint8_t*)0x598286230c4c21a0 = t650;

    // 0x68b8593b3d2b544a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t651;
    *(uint8_t*)0x598286230c4c21a0 = t651;

    // 0x68b8593b3d2b544c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t652;
    *(uint8_t*)0x598286230c4c21a0 = t652;

    // 0x68b8593b3d2b544e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t653;
    *(uint8_t*)0x598286230c4c21a0 = t653;

    // 0x68b8593b3d2b5450: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t654;
    *(uint8_t*)0x598286230c4c21a0 = t654;

    // 0x68b8593b3d2b5452: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t655;
    *(uint8_t*)0x598286230c4c21a0 = t655;

    // 0x68b8593b3d2b5454: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t656;
    *(uint8_t*)0x598286230c4c21a0 = t656;

    // 0x68b8593b3d2b5456: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t657;
    *(uint8_t*)0x598286230c4c21a0 = t657;

    // 0x68b8593b3d2b5458: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t658;
    *(uint8_t*)0x598286230c4c21a0 = t658;

    // 0x68b8593b3d2b545a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t659;
    *(uint8_t*)0x598286230c4c21a0 = t659;

    // 0x68b8593b3d2b545c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t660;
    *(uint8_t*)0x598286230c4c21a0 = t660;

    // 0x68b8593b3d2b545e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t661;
    *(uint8_t*)0x598286230c4c21a0 = t661;

    // 0x68b8593b3d2b5460: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t662;
    *(uint8_t*)0x598286230c4c21a0 = t662;

    // 0x68b8593b3d2b5462: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t663;
    *(uint8_t*)0x598286230c4c21a0 = t663;

    // 0x68b8593b3d2b5464: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t664;
    *(uint8_t*)0x598286230c4c21a0 = t664;

    // 0x68b8593b3d2b5466: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t665;
    *(uint8_t*)0x598286230c4c21a0 = t665;

    // 0x68b8593b3d2b5468: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t666;
    *(uint8_t*)0x598286230c4c21a0 = t666;

    // 0x68b8593b3d2b546a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t667;
    *(uint8_t*)0x598286230c4c21a0 = t667;

    // 0x68b8593b3d2b546c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t668;
    *(uint8_t*)0x598286230c4c21a0 = t668;

    // 0x68b8593b3d2b546e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t669;
    *(uint8_t*)0x598286230c4c21a0 = t669;

    // 0x68b8593b3d2b5470: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t670;
    *(uint8_t*)0x598286230c4c21a0 = t670;

    // 0x68b8593b3d2b5472: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t671;
    *(uint8_t*)0x598286230c4c21a0 = t671;

    // 0x68b8593b3d2b5474: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t672;
    *(uint8_t*)0x598286230c4c21a0 = t672;

    // 0x68b8593b3d2b5476: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t673;
    *(uint8_t*)0x598286230c4c21a0 = t673;

    // 0x68b8593b3d2b5478: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t674;
    *(uint8_t*)0x598286230c4c21a0 = t674;

    // 0x68b8593b3d2b547a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t675;
    *(uint8_t*)0x598286230c4c21a0 = t675;

    // 0x68b8593b3d2b547c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t676;
    *(uint8_t*)0x598286230c4c21a0 = t676;

    // 0x68b8593b3d2b547e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t677;
    *(uint8_t*)0x598286230c4c21a0 = t677;

    // 0x68b8593b3d2b5480: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t678;
    *(uint8_t*)0x598286230c4c21a0 = t678;

    // 0x68b8593b3d2b5482: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t679;
    *(uint8_t*)0x598286230c4c21a0 = t679;

    // 0x68b8593b3d2b5484: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t680;
    *(uint8_t*)0x598286230c4c21a0 = t680;

    // 0x68b8593b3d2b5486: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t681;
    *(uint8_t*)0x598286230c4c21a0 = t681;

    // 0x68b8593b3d2b5488: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t682;
    *(uint8_t*)0x598286230c4c21a0 = t682;

    // 0x68b8593b3d2b548a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t683;
    *(uint8_t*)0x598286230c4c21a0 = t683;

    // 0x68b8593b3d2b548c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t684;
    *(uint8_t*)0x598286230c4c21a0 = t684;

    // 0x68b8593b3d2b548e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t685;
    *(uint8_t*)0x598286230c4c21a0 = t685;

    // 0x68b8593b3d2b5490: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t686;
    *(uint8_t*)0x598286230c4c21a0 = t686;

    // 0x68b8593b3d2b5492: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t687;
    *(uint8_t*)0x598286230c4c21a0 = t687;

    // 0x68b8593b3d2b5494: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t688;
    *(uint8_t*)0x598286230c4c21a0 = t688;
```
