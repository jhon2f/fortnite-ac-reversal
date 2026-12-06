# Devirtualized pseudocode — chain driver_14045df2e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045df2e` |
| seed | `0xe77b075d637393ba` |
| insns_emulated | `3713` |
| expected_insns | `1013` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x139b1f8ad4c1c986` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 977 |
| raw mem_writes | 6490 |
| stmts after lifting | 2329 |
| constant-only writes before fold | 1263 |
| constant-only writes after fold  | 1263 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 634 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0xae9fbfd374b5c0c0
   rcx = 0x5901f343e73c9783
   rdx = 0x139b1f8ad4c1b520
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x139b1f8ad4c1c988
```

## CSE common sub-expressions

```
    t1 = (v3299 ^ v3297)
    t2 = (v3303 * v3297)
    t3 = (v3314 >> 0x3c)
    t4 = (v3323 >> 0x20)
    t5 = (v3325 >> (zext<64>(extract<7:0>(v3316)) & 0x3f))
    t6 = (v3332 ^ v3310)
    t7 = (v3348 ^ v3346)
    t8 = (v3350 * v3346)
    t9 = (v3361 >> 0x3c)
   t10 = (v3370 >> 0x20)
   t11 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
   t12 = (v3339 * v3297)
   t13 = (v3379 ^ v3357)
   t14 = (v3390 * v3346)
   t15 = (v3386 ^ v3397)
   t16 = (v3410 ^ v3408)
   t17 = (v3423 * v3408)
   t18 = (v3434 >> 0x3c)
   t19 = (v3443 >> 0x20)
   t20 = (v3445 >> (zext<64>(extract<7:0>(v3436)) & 0x3f))
   t21 = (v3459 ^ v3401)
   t22 = (v3452 ^ v3430)
   t23 = (v3468 * v3408)
   t24 = (v3475 ^ v3397)
   t25 = (v3497 ^ v3479)
   t26 = (v3499 | v3461)
   t27 = (v3515 ^ v3513)
   t28 = (v3517 * v3513)
   t29 = (v3528 >> 0x3c)
   t30 = (v3537 >> 0x20)
   t31 = (v3539 >> (zext<64>(extract<7:0>(v3530)) & 0x3f))
   t32 = (v3546 ^ v3524)
   t33 = (v3553 * v3513)
   t34 = (v3560 ^ v3397)
   t35 = (v3571 ^ v3564)
   t36 = (v3573 | v3506)
   t37 = concat(0x0, ((v3623 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3938)
   t39 = (v4016 | v4072)
   t40 = (v4108 * v4090)
   t41 = (v4114 + v4110)
   t42 = (v4124 * v4090)
   t43 = (v4130 + v4126)
   t44 = (v4116 * v2054)
   t45 = (v4132 * v2057)
   t46 = (v4790 * v4777)
   t47 = (v4798 ^ v4796)
   t48 = (v4802 * v4796)
   t49 = (v4813 >> 0x3c)
   t50 = (v4822 >> 0x20)
   t51 = (v4824 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
   t52 = (v4831 ^ v4809)
   t53 = (v4849 ^ v4847)
   t54 = (v4851 * v4847)
   t55 = (v4862 >> 0x3c)
   t56 = (v4871 >> 0x20)
   t57 = (v4873 >> (zext<64>(extract<7:0>(v4864)) & 0x3f))
   t58 = (v4845 * v4796)
   t59 = (v4880 ^ v4858)
   t60 = (v4891 * v4847)
   t61 = (v4904 ^ v4902)
   t62 = (v4908 * v4902)
   t63 = (v4919 >> 0x3c)
   t64 = (v4928 >> 0x20)
   t65 = (v4930 >> (zext<64>(extract<7:0>(v4921)) & 0x3f))
   t66 = (v4937 ^ v4915)
   t67 = (v4944 * v4902)
   t68 = (v4951 ^ v4898)
   t69 = (v4962 ^ v4955)
   t70 = (v4973 ^ v4971)
   t71 = (v4986 * v4971)
   t72 = (v4997 >> 0x3c)
   t73 = (v5006 >> 0x20)
   t74 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
   t75 = (v5015 ^ v4993)
   t76 = (v5022 * v4971)
   t77 = (v5029 ^ v4898)
   t78 = (v5040 ^ v5033)
   t79 = (v4887 ^ v4898)
   t80 = (v5067 + v5049)
   t81 = (v5042 | v4964)
   t82 = concat(0x0, ((v5089 == 1) ? 0x1 : 0x0))
   t83 = (v5095 ^ v5093)
   t84 = (v5097 * v5093)
   t85 = (v5108 >> 0x3c)
   t86 = (v5117 >> 0x20)
   t87 = (v5119 >> (zext<64>(extract<7:0>(v5110)) & 0x3f))
   t88 = (v5126 ^ v5104)
   t89 = (v5133 * v5093)
   t90 = (v5140 ^ v4898)
   t91 = concat(0x0, ((v5159 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v5327)
   t93 = (v5069 * v5335)
   t94 = (v5425 - v5408)
   t95 = (v5435 + v5408)
   t96 = (v5395 - v5439)
   t97 = (v5455 + v5447)
   t98 = (v5467 ^ v5465)
   t99 = (v5469 * v5465)
  t100 = (v5480 >> 0x3c)
  t101 = (v5489 >> 0x20)
  t102 = (v5491 >> (zext<64>(extract<7:0>(v5482)) & 0x3f))
  t103 = (v5498 ^ v5476)
  t104 = (v5517 * v5465)
  t105 = (v5524 ^ v3397)
  t106 = (v5546 - v5509)
  t107 = (v5560 - v5509)
  t108 = (v5562 - v5556)
  t109 = (v5620 + v5570)
  t110 = (v5622 * v3939)
  t111 = (v5556 + v5659)
  t112 = (v5663 + v5509)
  t113 = (v5673 - v5509)
  t114 = (v5675 - v5556)
  t115 = (v5683 - v5659)
  t116 = (v5699 - v5665)
  t117 = (v5721 + v5713)
  t118 = (v5665 + v5161)
  t119 = (v5747 + v5739)
  t120 = (v6395 & v6397)
  t121 = (v6399 + v6399)
  t122 = (v6397 + v6414)
  t123 = (v6416 - v6406)
  t124 = (v6448 - v6432)
  t125 = (v6418 & v6482)
  t126 = (v6491 >> 0x24)
  t127 = (v6397 >> 0x23)
  t128 = zext<?>(v6507)
  t129 = zext<?>(v6523)
  t130 = (v6420 & v6482)
  t131 = zext<?>(v6547)
  t132 = zext<?>(v6602)
  t133 = (v6603 << 0x24)
  t134 = (v6611 + v6532)
  t135 = (v6626 - v6432)
  t136 = (v6474 + v6660)
  t137 = (v6650 - v6660)
  t138 = (v6672 * v6680)
  t139 = (v6682 + v6664)
  t140 = -(v6722)
  t141 = (v6736 - v6722)
  t142 = (v6722 + v6732)
  t143 = (v6738 - v6732)
  t144 = (v6762 | v6658)
  t145 = (v6754 * v6764)
  t146 = (v6771 + v6746)
  t147 = (v6946 * v6954)
  t148 = (v7029 * v7022)
  t149 = (v7051 + v7037)
  t150 = (v7078 * v4777)
  t151 = (v7080 * v6954)
  t152 = (v7084 + v4906)
  t153 = (v7109 * v7111)
  t154 = (v7119 | v7121)
  t155 = (v7123 * v7111)
  t156 = (v7136 * v7134)
  t157 = (v7138 + v7113)
  t158 = (v7130 * v7107)
  t159 = (v7154 * v7111)
  t160 = (v7156 + v7150)
  t161 = (v7134 * v7111)
  t162 = (v7168 + v7150)
  t163 = (v7260 * v7240)
  t164 = (v7266 - v7256)
  t165 = (v7246 - v7256)
  t166 = (v7298 * v7117)
  t167 = (v7274 + v7300)
  t168 = (v7290 - v7300)
  t169 = (v7282 - v7300)
  t170 = (v7512 - v7504)
  t171 = (v7240 - v7504)
  t172 = (v7538 + v7564)
  t173 = (v7554 - v7564)
  t174 = (v7576 * v4072)
  t175 = (v7584 + v7568)
  t176 = (v7609 - v7607)
  t177 = (v7619 + v7611)
  t178 = (v7641 - v7633)
  t179 = (v7651 + v7643)
  t180 = (v7653 * v7304)
  t181 = (v7665 - v7633)
  t182 = (v7633 + v7661)
  t183 = (v7667 - v7661)
  t184 = (v7691 - v7675)
  t185 = (v7715 + v7713)
  t186 = (v7675 + v5161)
  t187 = (v7745 + v7737)
  t188 = (v7774 * v7776)
  t189 = (v7782 * v7776)
  t190 = (v7788 + v7784)
  t191 = (v7784 - v7798)
  t192 = (v7810 + v7802)
  t193 = (v7832 + v7824)
  t194 = (v7824 - v7842)
  t195 = (v7846 + v7854)
  t196 = (v7856 * v7304)
  t197 = (v7846 - v7858)
  t198 = (v7870 + v7862)
  t199 = (v7884 + v7854)
  t200 = (v7778 + v4149)
  t201 = (v7904 + v7798)
  t202 = (v7920 + v7842)
  t203 = (v7928 + v7858)
  t204 = (v7960 + v7952)
  t205 = (v7962 + v5761)
  t206 = (v8118 * v8116)
  t207 = (v8124 >> 0x20)
  t208 = (v8133 >> 0x3c)
  t209 = (v8126 >> (zext<64>(extract<7:0>(v8135)) & 0x3f))
  t210 = (v8142 ^ v8120)
  t211 = (v8149 * v8116)
  t212 = (v8156 ^ v8114)
  t213 = concat(extract<63:8>(v8054), 0x0)
  t214 = (v8171 * v8160)
  t215 = (v8177 ^ v8114)
  t216 = (v8179 ^ v8173)
  t217 = (v8193 * v8160)
  t218 = (v8199 - v8195)
  t219 = extract<63:56>(v2048)
  t220 = extract<55:48>(v2048)
  t221 = extract<47:40>(v2048)
  t222 = extract<39:32>(v2048)
  t223 = extract<31:24>(v2048)
  t224 = extract<23:16>(v2048)
  t225 = extract<15:8>(v2048)
  t226 = extract<63:56>(v2050)
  t227 = extract<55:48>(v2050)
  t228 = extract<47:40>(v2050)
  t229 = extract<39:32>(v2050)
  t230 = extract<31:24>(v2050)
  t231 = extract<23:16>(v2050)
  t232 = extract<15:8>(v2050)
  t233 = extract<63:56>(v2054)
  t234 = extract<55:48>(v2054)
  t235 = extract<47:40>(v2054)
  t236 = extract<39:32>(v2054)
  t237 = extract<31:24>(v2054)
  t238 = extract<23:16>(v2054)
  t239 = extract<15:8>(v2054)
  t240 = extract<63:56>(v2058)
  t241 = extract<55:48>(v2058)
  t242 = extract<47:40>(v2058)
  t243 = extract<39:32>(v2058)
  t244 = extract<31:24>(v2058)
  t245 = extract<23:16>(v2058)
  t246 = extract<15:8>(v2058)
  t247 = extract<63:56>(v2056)
  t248 = extract<55:48>(v2056)
  t249 = extract<47:40>(v2056)
  t250 = extract<39:32>(v2056)
  t251 = extract<31:24>(v2056)
  t252 = extract<23:16>(v2056)
  t253 = extract<15:8>(v2056)
  t254 = extract<63:56>(v2051)
  t255 = extract<55:48>(v2051)
  t256 = extract<47:40>(v2051)
  t257 = extract<39:32>(v2051)
  t258 = extract<31:24>(v2051)
  t259 = extract<23:16>(v2051)
  t260 = extract<15:8>(v2051)
  t261 = extract<63:56>(v2053)
  t262 = extract<55:48>(v2053)
  t263 = extract<47:40>(v2053)
  t264 = extract<39:32>(v2053)
  t265 = extract<31:24>(v2053)
  t266 = extract<23:16>(v2053)
  t267 = extract<15:8>(v2053)
  t268 = extract<63:56>(v2055)
  t269 = extract<55:48>(v2055)
  t270 = extract<47:40>(v2055)
  t271 = extract<39:32>(v2055)
  t272 = extract<31:24>(v2055)
  t273 = extract<23:16>(v2055)
  t274 = extract<15:8>(v2055)
  t275 = extract<63:56>(v2057)
  t276 = extract<55:48>(v2057)
  t277 = extract<47:40>(v2057)
  t278 = extract<39:32>(v2057)
  t279 = extract<31:24>(v2057)
  t280 = extract<23:16>(v2057)
  t281 = extract<15:8>(v2057)
  t282 = extract<63:56>(v2403)
  t283 = extract<55:48>(v2403)
  t284 = extract<47:40>(v2403)
  t285 = extract<39:32>(v2403)
  t286 = extract<31:24>(v2403)
  t287 = extract<23:16>(v2403)
  t288 = extract<15:8>(v2403)
  t289 = extract<63:56>(v2059)
  t290 = extract<55:48>(v2059)
  t291 = extract<47:40>(v2059)
  t292 = extract<39:32>(v2059)
  t293 = extract<31:24>(v2059)
  t294 = extract<23:16>(v2059)
  t295 = extract<15:8>(v2059)
  t296 = extract<63:56>(v2049)
  t297 = extract<55:48>(v2049)
  t298 = extract<47:40>(v2049)
  t299 = extract<39:32>(v2049)
  t300 = extract<31:24>(v2049)
  t301 = extract<23:16>(v2049)
  t302 = extract<15:8>(v2049)
  t303 = extract<63:56>(v3301)
  t304 = extract<55:48>(v3301)
  t305 = extract<47:40>(v3301)
  t306 = extract<39:32>(v3301)
  t307 = extract<31:24>(v3301)
  t308 = extract<23:16>(v3301)
  t309 = extract<15:8>(v3301)
  t310 = extract<63:56>(v3397)
  t311 = extract<55:48>(v3397)
  t312 = extract<47:40>(v3397)
  t313 = extract<39:32>(v3397)
  t314 = extract<31:24>(v3397)
  t315 = extract<23:16>(v3397)
  t316 = extract<15:8>(v3397)
  t317 = (extract<31:0>(v3936) & 0x1)
  t318 = extract<63:56>(v3939)
  t319 = extract<55:48>(v3939)
  t320 = extract<47:40>(v3939)
  t321 = extract<39:32>(v3939)
  t322 = extract<31:24>(v3938)
  t323 = extract<23:16>(v3938)
  t324 = extract<15:8>(v3938)
  t325 = extract<63:56>(v4072)
  t326 = extract<55:48>(v4072)
  t327 = extract<47:40>(v4072)
  t328 = extract<39:32>(v4072)
  t329 = extract<63:56>(v4090)
  t330 = extract<55:48>(v4090)
  t331 = extract<47:40>(v4090)
  t332 = extract<39:32>(v4090)
  t333 = extract<31:24>(v4090)
  t334 = extract<23:16>(v4090)
  t335 = extract<15:8>(v4090)
  t336 = extract<63:56>(v4652)
  t337 = extract<55:48>(v4652)
  t338 = extract<47:40>(v4652)
  t339 = extract<39:32>(v4652)
  t340 = extract<31:24>(v4652)
  t341 = extract<23:16>(v4652)
  t342 = extract<15:8>(v4652)
  t343 = extract<63:56>(v4667)
  t344 = extract<55:48>(v4667)
  t345 = extract<47:40>(v4667)
  t346 = extract<39:32>(v4667)
  t347 = extract<31:24>(v4667)
  t348 = extract<23:16>(v4667)
  t349 = extract<15:8>(v4667)
  t350 = extract<63:56>(v4777)
  t351 = extract<55:48>(v4777)
  t352 = extract<47:40>(v4777)
  t353 = extract<39:32>(v4777)
  t354 = extract<31:24>(v4777)
  t355 = extract<23:16>(v4777)
  t356 = extract<15:8>(v4777)
  t357 = extract<63:56>(v4906)
  t358 = extract<55:48>(v4906)
  t359 = extract<47:40>(v4906)
  t360 = extract<39:32>(v4906)
  t361 = extract<31:24>(v4906)
  t362 = extract<23:16>(v4906)
  t363 = extract<15:8>(v4906)
  t364 = extract<63:56>(v5049)
  t365 = extract<55:48>(v5049)
  t366 = extract<47:40>(v5049)
  t367 = extract<39:32>(v5049)
  t368 = extract<31:24>(v5049)
  t369 = extract<23:16>(v5049)
  t370 = extract<15:8>(v5049)
  t371 = (v5144 - v5151)
  t372 = extract<63:56>(v5174)
  t373 = extract<55:48>(v5174)
  t374 = extract<47:40>(v5174)
  t375 = extract<39:32>(v5174)
  t376 = extract<31:24>(v5174)
  t377 = extract<23:16>(v5174)
  t378 = extract<15:8>(v5174)
  t379 = extract<63:56>(v5187)
  t380 = extract<55:48>(v5187)
  t381 = extract<47:40>(v5187)
  t382 = extract<39:32>(v5187)
  t383 = extract<31:24>(v5187)
  t384 = extract<23:16>(v5187)
  t385 = extract<15:8>(v5187)
  t386 = extract<63:56>(v5200)
  t387 = extract<55:48>(v5200)
  t388 = extract<47:40>(v5200)
  t389 = extract<39:32>(v5200)
  t390 = extract<31:24>(v5200)
  t391 = extract<23:16>(v5200)
  t392 = extract<15:8>(v5200)
  t393 = extract<63:56>(v5213)
  t394 = extract<55:48>(v5213)
  t395 = extract<47:40>(v5213)
  t396 = extract<39:32>(v5213)
  t397 = extract<31:24>(v5213)
  t398 = extract<23:16>(v5213)
  t399 = extract<15:8>(v5213)
  t400 = extract<63:56>(v5226)
  t401 = extract<55:48>(v5226)
  t402 = extract<47:40>(v5226)
  t403 = extract<39:32>(v5226)
  t404 = extract<31:24>(v5226)
  t405 = extract<23:16>(v5226)
  t406 = extract<15:8>(v5226)
  t407 = extract<63:56>(v5239)
  t408 = extract<55:48>(v5239)
  t409 = extract<47:40>(v5239)
  t410 = extract<39:32>(v5239)
  t411 = extract<31:24>(v5239)
  t412 = extract<23:16>(v5239)
  t413 = extract<15:8>(v5239)
  t414 = extract<63:56>(v5278)
  t415 = extract<55:48>(v5278)
  t416 = extract<47:40>(v5278)
  t417 = extract<39:32>(v5278)
  t418 = extract<31:24>(v5278)
  t419 = extract<23:16>(v5278)
  t420 = extract<15:8>(v5278)
  t421 = (extract<31:0>(v5325) & extract<31:0>(v5091))
  t422 = extract<63:56>(v5335)
  t423 = extract<55:48>(v5335)
  t424 = extract<47:40>(v5335)
  t425 = extract<39:32>(v5335)
  t426 = extract<31:24>(v5327)
  t427 = extract<23:16>(v5327)
  t428 = extract<15:8>(v5327)
  t429 = extract<63:56>(v5528)
  t430 = extract<55:48>(v5528)
  t431 = extract<47:40>(v5528)
  t432 = extract<39:32>(v5528)
  t433 = extract<31:24>(v5528)
  t434 = extract<23:16>(v5528)
  t435 = extract<15:8>(v5528)
  t436 = extract<63:56>(v5761)
  t437 = extract<55:48>(v5761)
  t438 = extract<47:40>(v5761)
  t439 = extract<39:32>(v5761)
  t440 = extract<31:24>(v5761)
  t441 = extract<23:16>(v5761)
  t442 = extract<15:8>(v5761)
  t443 = (extract<31:0>(v6500) & 0x12a2513)
  t444 = (v6484 - v6414)
  t445 = (extract<31:0>(v6493) + zext<?>(v6517))
  t446 = (v6484 - v6532)
  t447 = (v6523 - (v6507 + zext<?>(v6541)))
  t448 = (v6547 + 0x8951289)
  t449 = extract<63:56>(v6696)
  t450 = extract<55:48>(v6696)
  t451 = extract<47:40>(v6696)
  t452 = extract<39:32>(v6696)
  t453 = extract<31:24>(v6696)
  t454 = extract<23:16>(v6696)
  t455 = extract<15:8>(v6696)
  t456 = extract<63:56>(v6686)
  t457 = extract<55:48>(v6686)
  t458 = extract<47:40>(v6686)
  t459 = extract<39:32>(v6686)
  t460 = extract<31:24>(v6686)
  t461 = extract<23:16>(v6686)
  t462 = extract<15:8>(v6686)
  t463 = extract<63:56>(v6775)
  t464 = extract<55:48>(v6775)
  t465 = extract<47:40>(v6775)
  t466 = extract<39:32>(v6775)
  t467 = extract<31:24>(v6775)
  t468 = extract<23:16>(v6775)
  t469 = extract<15:8>(v6775)
  t470 = extract<63:56>(v6794)
  t471 = extract<55:48>(v6794)
  t472 = extract<47:40>(v6794)
  t473 = extract<39:32>(v6794)
  t474 = extract<31:24>(v6794)
  t475 = extract<23:16>(v6794)
  t476 = extract<15:8>(v6794)
  t477 = extract<63:56>(v6960)
  t478 = extract<55:48>(v6960)
  t479 = extract<47:40>(v6960)
  t480 = extract<39:32>(v6960)
  t481 = extract<31:24>(v6960)
  t482 = extract<23:16>(v6960)
  t483 = extract<15:8>(v6960)
  t484 = extract<63:56>(v7059)
  t485 = extract<55:48>(v7059)
  t486 = extract<47:40>(v7059)
  t487 = extract<39:32>(v7059)
  t488 = extract<31:24>(v7059)
  t489 = extract<23:16>(v7059)
  t490 = extract<15:8>(v7059)
  t491 = extract<63:56>(v7088)
  t492 = extract<55:48>(v7088)
  t493 = extract<47:40>(v7088)
  t494 = extract<39:32>(v7088)
  t495 = extract<31:24>(v7088)
  t496 = extract<23:16>(v7088)
  t497 = extract<15:8>(v7088)
  t498 = extract<63:56>(v7208)
  t499 = extract<55:48>(v7208)
  t500 = extract<47:40>(v7208)
  t501 = extract<39:32>(v7208)
  t502 = extract<31:24>(v7208)
  t503 = extract<23:16>(v7208)
  t504 = extract<15:8>(v7208)
  t505 = extract<63:56>(v7227)
  t506 = extract<55:48>(v7227)
  t507 = extract<47:40>(v7227)
  t508 = extract<39:32>(v7227)
  t509 = extract<31:24>(v7227)
  t510 = extract<23:16>(v7227)
  t511 = extract<15:8>(v7227)
  t512 = extract<63:56>(v7356)
  t513 = extract<55:48>(v7356)
  t514 = extract<47:40>(v7356)
  t515 = extract<39:32>(v7356)
  t516 = extract<31:24>(v7356)
  t517 = extract<23:16>(v7356)
  t518 = extract<15:8>(v7356)
  t519 = extract<63:56>(v7588)
  t520 = extract<55:48>(v7588)
  t521 = extract<47:40>(v7588)
  t522 = extract<39:32>(v7588)
  t523 = extract<31:24>(v7588)
  t524 = extract<23:16>(v7588)
  t525 = extract<15:8>(v7588)
  t526 = extract<63:56>(v7755)
  t527 = extract<55:48>(v7755)
  t528 = extract<47:40>(v7755)
  t529 = extract<39:32>(v7755)
  t530 = extract<31:24>(v7755)
  t531 = extract<23:16>(v7755)
  t532 = extract<15:8>(v7755)
  t533 = extract<63:56>(v8024)
  t534 = extract<55:48>(v8024)
  t535 = extract<47:40>(v8024)
  t536 = extract<39:32>(v8024)
  t537 = extract<31:24>(v8024)
  t538 = extract<23:16>(v8024)
  t539 = extract<15:8>(v8024)
  t540 = extract<63:56>(v8054)
  t541 = extract<55:48>(v8054)
  t542 = extract<47:40>(v8054)
  t543 = extract<39:32>(v8054)
  t544 = extract<31:24>(v8054)
  t545 = extract<23:16>(v8054)
  t546 = extract<15:8>(v8054)
  t547 = extract<7:0>(v8195)
  t548 = (0x2 * extract<7:0>(v8195))
  t549 = (0x3 * extract<7:0>(v8195))
  t550 = (0x4 * extract<7:0>(v8195))
  t551 = (0x5 * extract<7:0>(v8195))
  t552 = (0x6 * extract<7:0>(v8195))
  t553 = (0x7 * extract<7:0>(v8195))
  t554 = (0x8 * extract<7:0>(v8195))
  t555 = (0x9 * extract<7:0>(v8195))
  t556 = (0xa * extract<7:0>(v8195))
  t557 = (0xb * extract<7:0>(v8195))
  t558 = (0xc * extract<7:0>(v8195))
  t559 = (0xd * extract<7:0>(v8195))
  t560 = (0xe * extract<7:0>(v8195))
  t561 = (0xf * extract<7:0>(v8195))
  t562 = (0x10 * extract<7:0>(v8195))
  t563 = (0x11 * extract<7:0>(v8195))
  t564 = (0x12 * extract<7:0>(v8195))
  t565 = (0x13 * extract<7:0>(v8195))
  t566 = (0x14 * extract<7:0>(v8195))
  t567 = (0x15 * extract<7:0>(v8195))
  t568 = (0x16 * extract<7:0>(v8195))
  t569 = (0x17 * extract<7:0>(v8195))
  t570 = (0x18 * extract<7:0>(v8195))
  t571 = (0x19 * extract<7:0>(v8195))
  t572 = (0x1a * extract<7:0>(v8195))
  t573 = (0x1b * extract<7:0>(v8195))
  t574 = (0x1c * extract<7:0>(v8195))
  t575 = (0x1d * extract<7:0>(v8195))
  t576 = (0x1e * extract<7:0>(v8195))
  t577 = (0x1f * extract<7:0>(v8195))
  t578 = (0x20 * extract<7:0>(v8195))
  t579 = (0x21 * extract<7:0>(v8195))
  t580 = (0x22 * extract<7:0>(v8195))
  t581 = (0x23 * extract<7:0>(v8195))
  t582 = (0x24 * extract<7:0>(v8195))
  t583 = (0x25 * extract<7:0>(v8195))
  t584 = (0x26 * extract<7:0>(v8195))
  t585 = (0x27 * extract<7:0>(v8195))
  t586 = (0x28 * extract<7:0>(v8195))
  t587 = (0x29 * extract<7:0>(v8195))
  t588 = (0x2a * extract<7:0>(v8195))
  t589 = (0x2b * extract<7:0>(v8195))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140015894: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ed0ca2: mov rbp, rsp
    rbp = v2770;

    // 0x140ed0cb1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140ed0ce0: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140ed0cfe: mov rbx, rdx
    rbx = v2870;

    // 0x140ed0d13: mov rsi, rdx
    rsi = v2891;

    // 0x140ed0d41: imul rcx, rsi
    rcx = v2935;

    // 0x140ed0d59: mov rdx, r10
    rdx = v2792;

    // 0x140ed0d63: mov rcx, rdx
    rcx = v2985;

    // 0x140ed0d6a: mov r8, rdx
    r8 = v2985;

    // 0x140ed0d77: mov r11, r8
    r11 = v3014;

    // 0x140ed0d84: mov r9, r10
    r9 = v2792;

    // 0x140ed0d8e: mov rcx, r9
    rcx = v3034;

    // 0x140ed0d95: mov rdx, r9
    rdx = v3034;

    // 0x140ed0d9c: shr rdx, cl
    rdx = v3049;

    // 0x140ed0dbb: mov r8, r10
    r8 = v2792;

    // 0x140ed0dc5: mov rcx, r8
    rcx = v3107;

    // 0x140ed0dcc: mov r9, r8
    r9 = v3107;

    // 0x140ed0dd3: shr r9, cl
    r9 = v3122;

    // 0x140ed0e0b: mov r8, r10
    r8 = v2792;

    // 0x140ed0e15: mov rcx, r8
    rcx = v3201;

    // 0x140ed0e1c: mov r9, r8
    r9 = v3201;

    // 0x140ed0e4e: mov r9, rdx
    r9 = v3291;

    // 0x140ed0e51: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140ed0e63: mov r8, rax
    r8 = v3295;

    // 0x140ed0e66: mov r11, rax
    r11 = v3295;

    // 0x140ed0e69: xor r8, rdx
    r8 = t1;

    // 0x140ed0e6c: imul r8, rdx
    r8 = t2;

    // 0x140ed0e70: mov rcx, r8
    rcx = v3310;

    // 0x140ed0e73: shr rcx, 0x3c
    rcx = t3;

    // 0x140ed0e77: mov rax, r8
    rax = v3310;

    // 0x140ed0e7a: shr rax, 0x20
    rax = t4;

    // 0x140ed0e7e: shr rax, cl
    rax = t5;

    // 0x140ed0e81: xor rax, r8
    rax = t6;

    // 0x140ed0e8e: mov r15, r11
    r15 = v3301;

    // 0x140ed0e91: xor r15, r8
    r15 = t7;

    // 0x140ed0e94: imul r15, r8
    r15 = t8;

    // 0x140ed0e98: mov rcx, r15
    rcx = v3357;

    // 0x140ed0e9b: shr rcx, 0x3c
    rcx = t9;

    // 0x140ed0e9f: mov rdi, r15
    rdi = v3357;

    // 0x140ed0ea2: shr rdi, 0x20
    rdi = t10;

    // 0x140ed0ea6: shr rdi, cl
    rdi = t11;

    // 0x140ed0ea9: imul rax, rdx
    rax = t12;

    // 0x140ed0ead: xor rdi, r15
    rdi = t13;

    // 0x140ed0eb0: imul rdi, r8
    rdi = t14;

    // 0x140ed0eb4: xor rax, rdi
    rax = t15;

    // 0x140ed0ec1: mov r8, r11
    r8 = v3301;

    // 0x140ed0ecb: xor r8, rdx
    r8 = t16;

    // 0x140ed0ece: imul r8, rdx
    r8 = t17;

    // 0x140ed0ed2: mov rcx, r8
    rcx = v3430;

    // 0x140ed0ed5: shr rcx, 0x3c
    rcx = t18;

    // 0x140ed0ed9: mov r15, r8
    r15 = v3430;

    // 0x140ed0edc: shr r15, 0x20
    r15 = t19;

    // 0x140ed0ee0: shr r15, cl
    r15 = t20;

    // 0x140ed0eed: xor rcx, rax
    rcx = t21;

    // 0x140ed0ef0: xor r15, r8
    r15 = t22;

    // 0x140ed0ef3: imul r15, rdx
    r15 = t23;

    // 0x140ed0ef7: xor r15, rdi
    r15 = t24;

    // 0x140ed0f08: xor rax, r15
    rax = t25;

    // 0x140ed0f0b: or rax, rcx
    rax = t26;

    // 0x140ed0f18: mov r8, r11
    r8 = v3301;

    // 0x140ed0f1b: xor r8, rdx
    r8 = t27;

    // 0x140ed0f1e: imul r8, rdx
    r8 = t28;

    // 0x140ed0f22: mov rcx, r8
    rcx = v3524;

    // 0x140ed0f25: shr rcx, 0x3c
    rcx = t29;

    // 0x140ed0f29: mov r15, r8
    r15 = v3524;

    // 0x140ed0f2c: shr r15, 0x20
    r15 = t30;

    // 0x140ed0f30: shr r15, cl
    r15 = t31;

    // 0x140ed0f33: xor r15, r8
    r15 = t32;

    // 0x140ed0f36: imul r15, rdx
    r15 = t33;

    // 0x140ed0f3a: xor r15, rdi
    r15 = t34;

    // 0x140ed0f47: xor rcx, r15
    rcx = t35;

    // 0x140ed0f4d: mov rdi, rsi
    rdi = v2893;

    // 0x140ed0f50: mov r10, r9
    r10 = v3580;

    // 0x140ed0f5e: or rcx, rax
    rcx = t36;

    // 0x140ed0f61: sete sil
    rsi = t37;

    // 0x140ed0f69: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140ed0f7b: mov rsi, r12
    rsi = v2673;

    // 0x140ed0f82: mov r12, rcx
    r12 = v3638;

    // 0x140ed0f85: mov r9, rcx
    r9 = v3638;

    // 0x140ed0f88: xor r12, rax
    r12 = v3640;

    // 0x140ed0f8f: mov rcx, r12
    rcx = v3666;

    // 0x140ed0f96: mov r15, r12
    r15 = v3666;

    // 0x140ed0faa: mov r8, r9
    r8 = v3657;

    // 0x140ed0fad: xor r8, r13
    r8 = v3695;

    // 0x140ed0fb4: mov rcx, r8
    rcx = v3706;

    // 0x140ed0fbb: mov r11, r8
    r11 = v3706;

    // 0x140ed0fed: mov r15, r9
    r15 = v3657;

    // 0x140ed0ff4: xor r15, r8
    r15 = v3773;

    // 0x140ed0ffb: mov rcx, r15
    rcx = v3795;

    // 0x140ed1002: mov r12, r15
    r12 = v3795;

    // 0x140ed1031: mov r12, r9
    r12 = v3657;

    // 0x140ed1034: xor r12, r8
    r12 = v3862;

    // 0x140ed103b: mov rcx, r12
    rcx = v3873;

    // 0x140ed1042: mov r13, r12
    r13 = v3873;

    // 0x140ed1066: mov r8, qword ptr [rbp - 0x40]
    r8 = v3625;

    // 0x140ed106a: and r8d, ebx
    r8 = t38;

    // 0x140ed106d: mov r13, rbx
    r13 = v2872;

    // 0x140ed1074: mov r9, qword ptr [rbp - 0x18]
    r9 = v2827;

    // 0x140ed1089: mov r15, r10
    r15 = v3589;

    // 0x140ed108c: or r15, qword ptr [rbp - 0x38]
    r15 = v3259;

    // 0x140ed109e: mov r10, r15
    r10 = v3983;

    // 0x140ed10bf: or rcx, rax
    rcx = v4034;

    // 0x140ed10c2: or rcx, r8
    rcx = v3939;

    // 0x140ed10c9: or r10, rcx
    r10 = t39;

    // 0x140ed10dd: imul rax, r10
    rax = t40;

    // 0x140ed10eb: add r12, rax
    r12 = t41;

    // 0x140ed10f8: imul rax, r10
    rax = t42;

    // 0x140ed1106: add r11, rax
    r11 = t43;

    // 0x140ed1116: mov r15, qword ptr [rsi + 0xc0]
    r15 = v2390;

    // 0x140ed1127: mov rdx, rcx
    rdx = v4153;

    // 0x140ed113a: imul r8, rdi
    r8 = v4173;

    // 0x140ed1151: mov r10, qword ptr [rbp - 0x20]
    r10 = v2840;

    // 0x140ed1155: mov r8, r10
    r8 = v4210;

    // 0x140ed117b: imul rdx, rdi
    rdx = v4249;

    // 0x140ed119f: imul r8, r13
    r8 = v4279;

    // 0x140ed11d7: imul rax, rdi
    rax = v4365;

    // 0x140ed11fb: imul rdx, r13
    rdx = v4404;

    // 0x140ed11ff: mov r8, r13
    r8 = v3946;

    // 0x140ed1202: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2906;

    // 0x140ed120c: mov rsi, rcx
    rsi = v4428;

    // 0x140ed1222: mov r13, qword ptr [rbp - 0x18]
    r13 = v2827;

    // 0x140ed122a: add rax, rcx
    rax = v4456;

    // 0x140ed125e: imul rsi, rdi
    rsi = v4517;

    // 0x140ed1282: imul rdi, r8
    rdi = v4556;

    // 0x140ed12ca: mov r9, qword ptr [rbp - 0x78]
    r9 = v2673;

    // 0x140ed12ce: imul r12, qword ptr [r9 + 0x50]
    r12 = t44;

    // 0x140ed12da: imul r11, qword ptr [r9 + 0x120]
    r11 = t45;

    // 0x140ed1308: mov r15, r14
    r15 = v2794;

    // 0x140ed132d: mov rcx, qword ptr [r9 + 0xf8]
    rcx = v2053;

    // 0x140ed1345: imul rdi, rcx
    rdi = t46;

    // 0x140ed1353: mov rdx, rdi
    rdx = v4792;

    // 0x140ed1356: mov r10, rdi
    r10 = v4792;

    // 0x140ed1359: xor rdx, rsi
    rdx = t47;

    // 0x140ed135c: imul rdx, rsi
    rdx = t48;

    // 0x140ed1360: mov rcx, rdx
    rcx = v4809;

    // 0x140ed1363: shr rcx, 0x3c
    rcx = t49;

    // 0x140ed1367: mov rdi, rdx
    rdi = v4809;

    // 0x140ed136a: shr rdi, 0x20
    rdi = t50;

    // 0x140ed136e: shr rdi, cl
    rdi = t51;

    // 0x140ed1371: xor rdi, rdx
    rdi = t52;

    // 0x140ed1374: mov r14, rdi
    r14 = v4838;

    // 0x140ed1381: mov r8, r10
    r8 = v4800;

    // 0x140ed1384: xor r8, rdi
    r8 = t53;

    // 0x140ed1387: imul r8, rdi
    r8 = t54;

    // 0x140ed138b: mov rcx, r8
    rcx = v4858;

    // 0x140ed138e: shr rcx, 0x3c
    rcx = t55;

    // 0x140ed1392: mov rdx, r8
    rdx = v4858;

    // 0x140ed1395: shr rdx, 0x20
    rdx = t56;

    // 0x140ed1399: shr rdx, cl
    rdx = t57;

    // 0x140ed139c: imul r14, rsi
    r14 = t58;

    // 0x140ed13a0: xor rdx, r8
    rdx = t59;

    // 0x140ed13a3: imul rdx, rdi
    rdx = t60;

    // 0x140ed13b1: mov rdi, r10
    rdi = v4800;

    // 0x140ed13b4: mov r11, r10
    r11 = v4800;

    // 0x140ed13b7: xor rdi, rsi
    rdi = t61;

    // 0x140ed13ba: imul rdi, rsi
    rdi = t62;

    // 0x140ed13be: mov rcx, rdi
    rcx = v4915;

    // 0x140ed13c1: shr rcx, 0x3c
    rcx = t63;

    // 0x140ed13c5: mov r8, rdi
    r8 = v4915;

    // 0x140ed13c8: shr r8, 0x20
    r8 = t64;

    // 0x140ed13cc: shr r8, cl
    r8 = t65;

    // 0x140ed13cf: xor r8, rdi
    r8 = t66;

    // 0x140ed13d2: imul r8, rsi
    r8 = t67;

    // 0x140ed13d6: xor r8, rdx
    r8 = t68;

    // 0x140ed13e3: xor r10, r8
    r10 = t69;

    // 0x140ed13f0: mov rdi, r11
    rdi = v4906;

    // 0x140ed13fa: xor rdi, rsi
    rdi = t70;

    // 0x140ed13fd: imul rdi, rsi
    rdi = t71;

    // 0x140ed1401: mov rcx, rdi
    rcx = v4993;

    // 0x140ed1404: shr rcx, 0x3c
    rcx = t72;

    // 0x140ed1408: mov r8, rdi
    r8 = v4993;

    // 0x140ed140b: shr r8, 0x20
    r8 = t73;

    // 0x140ed140f: shr r8, cl
    r8 = t74;

    // 0x140ed1412: xor r8, rdi
    r8 = t75;

    // 0x140ed1415: imul r8, rsi
    r8 = t76;

    // 0x140ed1419: xor r8, rdx
    r8 = t77;

    // 0x140ed1426: xor rcx, r8
    rcx = t78;

    // 0x140ed1429: xor r14, rdx
    r14 = t79;

    // 0x140ed143d: add rsi, r14
    rsi = t80;

    // 0x140ed1442: or rcx, r10
    rcx = t81;

    // 0x140ed1445: sete dil
    rdi = t82;

    // 0x140ed1453: mov r10, r11
    r10 = v4906;

    // 0x140ed1456: xor r10, r8
    r10 = t83;

    // 0x140ed1459: imul r10, r8
    r10 = t84;

    // 0x140ed145d: mov rcx, r10
    rcx = v5104;

    // 0x140ed1460: shr rcx, 0x3c
    rcx = t85;

    // 0x140ed1464: mov r14, r10
    r14 = v5104;

    // 0x140ed1467: shr r14, 0x20
    r14 = t86;

    // 0x140ed146b: shr r14, cl
    r14 = t87;

    // 0x140ed146e: xor r14, r10
    r14 = t88;

    // 0x140ed1471: imul r14, r8
    r14 = t89;

    // 0x140ed1475: xor r14, rdx
    r14 = t90;

    // 0x140ed1485: mov r10, qword ptr [r9]
    r10 = v2710;

    // 0x140ed148f: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x140ed149a: mov rax, qword ptr [r9 + 0x30]
    rax = v2050;

    // 0x140ed14a5: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x140ed14b3: mov rax, qword ptr [r9 + 0x100]
    rax = v2055;

    // 0x140ed14c1: mov rax, qword ptr [r9 + 0x150]
    rax = v2403;

    // 0x140ed14cf: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x140ed14f9: mov rdx, qword ptr [r9 + 0x170]
    rdx = v2049;

    // 0x140ed1511: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2955;

    // 0x140ed153a: sete al
    rax = t91;

    // 0x140ed153d: and eax, edi
    rax = t92;

    // 0x140ed153f: mov rdi, rax
    rdi = v5328;

    // 0x140ed154c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2792;

    // 0x140ed1557: mov rcx, rdx
    rcx = v5348;

    // 0x140ed155e: mov r8, rdx
    r8 = v5348;

    // 0x140ed1573: mov rcx, r8
    rcx = v5388;

    // 0x140ed157a: imul rsi, rdi
    rsi = t93;

    // 0x140ed157e: mov r11, rdi
    r11 = v5335;

    // 0x140ed158f: sub rdx, rsi
    rdx = t94;

    // 0x140ed1592: imul rdx, qword ptr [rbp - 0x38]
    rdx = v5427;

    // 0x140ed1597: add rdx, rsi
    rdx = t95;

    // 0x140ed159a: sub rcx, rdx
    rcx = t96;

    // 0x140ed15a7: add rax, rcx
    rax = t97;

    // 0x140ed15b4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3301;

    // 0x140ed15bb: xor rdi, rsi
    rdi = t98;

    // 0x140ed15be: imul rdi, rsi
    rdi = t99;

    // 0x140ed15c2: mov rcx, rdi
    rcx = v5476;

    // 0x140ed15c5: shr rcx, 0x3c
    rcx = t100;

    // 0x140ed15c9: mov r8, rdi
    r8 = v5476;

    // 0x140ed15cc: shr r8, 0x20
    r8 = t101;

    // 0x140ed15d0: shr r8, cl
    r8 = t102;

    // 0x140ed15d8: add rax, rdx
    rax = v5439;

    // 0x140ed15db: xor r8, rdi
    r8 = t103;

    // 0x140ed15de: imul r8, rsi
    r8 = t104;

    // 0x140ed15e2: xor r8, qword ptr [rbp - 0x50]
    r8 = t105;

    // 0x140ed15f4: sub rdx, rax
    rdx = t106;

    // 0x140ed15f7: imul rdx, qword ptr [rbp - 0x70]
    rdx = v5548;

    // 0x140ed15fc: mov rsi, r8
    rsi = v5528;

    // 0x140ed15ff: sub rsi, rax
    rsi = t107;

    // 0x140ed1602: sub rsi, rdx
    rsi = t108;

    // 0x140ed160f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3657;

    // 0x140ed1613: mov r8, rbx
    r8 = v5580;

    // 0x140ed1616: xor r8, rdi
    r8 = v5578;

    // 0x140ed161d: mov rcx, r8
    rcx = v5591;

    // 0x140ed1624: mov r9, r8
    r9 = v5591;

    // 0x140ed1638: add rcx, rsi
    rcx = t109;

    // 0x140ed164a: imul rcx, qword ptr [rbp - 0x40]
    rcx = t110;

    // 0x140ed164f: lea rsi, [rdx + rcx]
    rsi = t111;

    // 0x140ed1653: add rsi, rax
    rsi = t112;

    // 0x140ed1656: mov rdi, r9
    rdi = v5641;

    // 0x140ed1659: sub rdi, rax
    rdi = t113;

    // 0x140ed165c: sub rdi, rdx
    rdi = t114;

    // 0x140ed165f: sub rdi, rcx
    rdi = t115;

    // 0x140ed166c: sub rax, rsi
    rax = t116;

    // 0x140ed1677: sub rdi, rax
    rdi = v5691;

    // 0x140ed1684: add rcx, rdi
    rcx = t117;

    // 0x140ed1687: add rsi, r10
    rsi = t118;

    // 0x140ed168a: add rsi, rax
    rsi = v5731;

    // 0x140ed1697: add rax, rsi
    rax = t119;

    // 0x140ed16a2: add rax, rcx
    rax = v5749;

    // 0x140ed16b2: mov rax, r14
    rax = v5310;

    // 0x140ed16b8: mov rcx, r11
    rcx = v5412;

    // 0x140ed16db: add rdx, rax
    rdx = v5799;

    // 0x140ed16e5: sub rsi, rax
    rsi = v5820;

    // 0x140ed16f4: mov rsi, rbx
    rsi = v5580;

    // 0x140ed16f7: mov rcx, rbx
    rcx = v5580;

    // 0x140ed1716: mov rcx, rdi
    rcx = v5904;

    // 0x140ed1724: mov r15, r11
    r15 = v5917;

    // 0x140ed172b: add r15, rax
    r15 = v5889;

    // 0x140ed172e: mov r12, r15
    r12 = v5930;

    // 0x140ed1731: add r15, rcx
    r15 = v5910;

    // 0x140ed1741: mov r9, r15
    r9 = v5940;

    // 0x140ed1778: mov r10, r9
    r10 = v5959;

    // 0x140ed17b6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3657;

    // 0x140ed1824: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4318;

    // 0x140ed185c: mov r12, qword ptr [rbp - 0x88]
    r12 = v3301;

    // 0x140ed1863: and rcx, r12
    rcx = t120;

    // 0x140ed1866: add rcx, rcx
    rcx = t121;

    // 0x140ed1873: lea rdx, [r12 + r9]
    rdx = t122;

    // 0x140ed1877: mov r10, rdx
    r10 = v6416;

    // 0x140ed187a: sub rdx, rcx
    rdx = t123;

    // 0x140ed187d: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5843;

    // 0x140ed1884: lea rdi, [rbx + r14]
    rdi = v6388;

    // 0x140ed1888: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6430;

    // 0x140ed188d: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5824;

    // 0x140ed1894: add r8, rdi
    r8 = v6432;

    // 0x140ed1897: mov rax, qword ptr [rbp - 0xd8]
    rax = v5174;

    // 0x140ed189e: add rax, rbx
    rax = v6446;

    // 0x140ed18a1: sub rax, rdi
    rax = t124;

    // 0x140ed18a4: mov rcx, rax
    rcx = v6456;

    // 0x140ed18a7: mov r13, rax
    r13 = v6456;

    // 0x140ed18aa: mov r15, qword ptr [rbp - 0x68]
    r15 = v3580;

    // 0x140ed18b2: add r8, rcx
    r8 = v6438;

    // 0x140ed18bf: and r10, r11
    r10 = t125;

    // 0x140ed18c2: mov rsi, r12
    rsi = v6397;

    // 0x140ed18c5: shr rsi, 0x24
    rsi = t126;

    // 0x140ed18c9: shr r12, 0x23
    r12 = t127;

    // 0x140ed18cd: and r12d, 0x12a2513
    r12 = t128;

    // 0x140ed18d7: adc esi, 0
    rsi = t129;

    // 0x140ed18da: and rdx, r11
    rdx = t130;

    // 0x140ed18e0: sbb esi, r12d
    rsi = t131;

    // 0x140ed18ed: mov rax, qword ptr [rbp - 0x138]
    rax = v4470;

    // 0x140ed18f4: mov r10, qword ptr [rbp - 0x108]
    r10 = v4594;

    // 0x140ed1913: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4682;

    // 0x140ed191f: add esi, 0x8951289
    rsi = t132;

    // 0x140ed1925: shl rsi, 0x24
    rsi = t133;

    // 0x140ed1929: add rsi, rdx
    rsi = t134;

    // 0x140ed192c: add rsi, rbx
    rsi = v6618;

    // 0x140ed192f: sub rsi, rdi
    rsi = t135;

    // 0x140ed1932: sub rsi, rcx
    rsi = v6634;

    // 0x140ed1935: sub r13, rcx
    r13 = v6466;

    // 0x140ed1938: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4001;

    // 0x140ed193c: imul rsi, rdi
    rsi = v6642;

    // 0x140ed1940: add r8, rsi
    r8 = t136;

    // 0x140ed1943: sub r13, rsi
    r13 = t137;

    // 0x140ed1946: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4072;

    // 0x140ed194a: imul r13, rsi
    r13 = t138;

    // 0x140ed194e: add r13, r8
    r13 = t139;

    // 0x140ed1951: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x140ed1955: mov rax, qword ptr [rbp - 0x28]
    rax = v5761;

    // 0x140ed1962: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6341;

    // 0x140ed1966: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5226;

    // 0x140ed196d: sub rcx, rdx
    rcx = t140;

    // 0x140ed1970: imul rcx, qword ptr [rbp - 0x180]
    rcx = v6724;

    // 0x140ed1978: mov rax, qword ptr [rbp - 0xe8]
    rax = v5187;

    // 0x140ed197f: sub rax, rdx
    rax = t141;

    // 0x140ed1982: add rdx, rcx
    rdx = t142;

    // 0x140ed1985: sub rax, rcx
    rax = t143;

    // 0x140ed1988: mov rcx, rsi
    rcx = v6680;

    // 0x140ed198b: or rcx, rdi
    rcx = t144;

    // 0x140ed198e: imul rax, rcx
    rax = t145;

    // 0x140ed1992: add rax, rdx
    rax = t146;

    // 0x140ed199a: mov rax, qword ptr [rbp - 0x140]
    rax = v4652;

    // 0x140ed19a6: mov rax, qword ptr [rbp - 0xc8]
    rax = v5310;

    // 0x140ed19ad: mov rdx, rax
    rdx = v6807;

    // 0x140ed19cb: and r9, r10
    r9 = v6831;

    // 0x140ed19eb: or r11, rax
    r11 = v6865;

    // 0x140ed19ee: mov rdx, r11
    rdx = v6903;

    // 0x140ed1a04: add rsi, r11
    rsi = v6903;

    // 0x140ed1a07: mov rax, qword ptr [rbp - 0xf0]
    rax = v5200;

    // 0x140ed1a0e: sub rax, r11
    rax = v6930;

    // 0x140ed1a1f: add rdi, rax
    rdi = v6932;

    // 0x140ed1a22: mov r11, qword ptr [rbp - 0x188]
    r11 = v4090;

    // 0x140ed1a29: imul rdi, r11
    rdi = t147;

    // 0x140ed1a2d: add rdi, rsi
    rdi = v6956;

    // 0x140ed1a42: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2794;

    // 0x140ed1a5c: add rsi, qword ptr [rbp - 0x60]
    rsi = v6992;

    // 0x140ed1a60: mov r10, qword ptr [rbp - 0x38]
    r10 = v3259;

    // 0x140ed1a64: imul r14, r10
    r14 = v7000;

    // 0x140ed1a68: or rcx, r15
    rcx = v6764;

    // 0x140ed1a6e: imul rsi, rcx
    rsi = t148;

    // 0x140ed1a82: add rcx, rsi
    rcx = t149;

    // 0x140ed1a97: imul rcx, qword ptr [rbp - 0x158]
    rcx = t150;

    // 0x140ed1a9f: imul rcx, r11
    rcx = t151;

    // 0x140ed1aa3: add rcx, qword ptr [rbp - 0x110]
    rcx = t152;

    // 0x140ed1ac0: mov rax, qword ptr [rbp - 0x100]
    rax = v5213;

    // 0x140ed1ac7: imul rsi, rax
    rsi = t153;

    // 0x140ed1acb: mov r11, qword ptr [rbp - 0x40]
    r11 = v3939;

    // 0x140ed1acf: mov rdi, r11
    rdi = v7117;

    // 0x140ed1ad2: mov r15, qword ptr [rbp - 0x190]
    r15 = v4016;

    // 0x140ed1ad9: or rdi, r15
    rdi = t154;

    // 0x140ed1adc: imul rdi, rax
    rdi = t155;

    // 0x140ed1aea: mov r8, rdi
    r8 = v7130;

    // 0x140ed1aed: imul r8, rcx
    r8 = t156;

    // 0x140ed1af1: add r8, rsi
    r8 = t157;

    // 0x140ed1af4: imul rdi, rdx
    rdi = t158;

    // 0x140ed1b02: imul rdx, rax
    rdx = t159;

    // 0x140ed1b06: add rdx, rdi
    rdx = t160;

    // 0x140ed1b09: imul rcx, rax
    rcx = t161;

    // 0x140ed1b0d: add rcx, rdi
    rcx = t162;

    // 0x140ed1b10: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4052;

    // 0x140ed1b1b: add r8, rdx
    r8 = v7142;

    // 0x140ed1b1e: sub rcx, rdx
    rcx = v7172;

    // 0x140ed1b21: mov r13, qword ptr [rbp - 0x98]
    r13 = v4034;

    // 0x140ed1b2c: add rcx, r8
    rcx = v7186;

    // 0x140ed1b37: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4667;

    // 0x140ed1b46: mov r8, qword ptr [rbp - 0x130]
    r8 = v5239;

    // 0x140ed1b4d: mov rdx, r8
    rdx = v7240;

    // 0x140ed1b50: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5295;

    // 0x140ed1b57: sub rdx, rsi
    rdx = v7242;

    // 0x140ed1b5a: mov rdi, r15
    rdi = v7121;

    // 0x140ed1b5d: imul rdi, rdx
    rdi = v7246;

    // 0x140ed1b6b: imul rcx, r8
    rcx = t163;

    // 0x140ed1b6f: sub rcx, rsi
    rcx = v7262;

    // 0x140ed1b72: add rsi, rdi
    rsi = v7256;

    // 0x140ed1b75: sub rcx, rdi
    rcx = t164;

    // 0x140ed1b78: sub rdx, rdi
    rdx = t165;

    // 0x140ed1b7b: mov rdi, rcx
    rdi = v7282;

    // 0x140ed1b7e: imul rdi, r11
    rdi = t166;

    // 0x140ed1b82: mov r15, r11
    r15 = v7117;

    // 0x140ed1b85: add rsi, rdi
    rsi = t167;

    // 0x140ed1b88: sub rdx, rdi
    rdx = t168;

    // 0x140ed1b8b: sub rcx, rdi
    rcx = t169;

    // 0x140ed1b92: add rsi, rdx
    rsi = v7306;

    // 0x140ed1b95: sub rcx, rdx
    rcx = v7322;

    // 0x140ed1b98: mov r11, r13
    r11 = v7202;

    // 0x140ed1b9f: add rcx, rsi
    rcx = v7334;

    // 0x140ed1ba2: mov r13, qword ptr [rbp - 0x148]
    r13 = v5265;

    // 0x140ed1bba: mov rdi, qword ptr [rbp - 0x150]
    rdi = v5252;

    // 0x140ed1bea: or rcx, r11
    rcx = v7428;

    // 0x140ed1bed: imul rdi, rcx
    rdi = v7396;

    // 0x140ed1bf1: imul rcx, rsi
    rcx = v7388;

    // 0x140ed1c0d: mov rcx, rax
    rcx = v7111;

    // 0x140ed1c10: mov rax, qword ptr [rbp - 0x10]
    rax = v6341;

    // 0x140ed1c14: sub rcx, rax
    rcx = v7488;

    // 0x140ed1c17: imul rcx, r10
    rcx = v7492;

    // 0x140ed1c1b: add rcx, rax
    rcx = v7500;

    // 0x140ed1c1e: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5278;

    // 0x140ed1c25: sub rdx, rcx
    rdx = t170;

    // 0x140ed1c28: mov rax, rdx
    rax = v7514;

    // 0x140ed1c2b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3580;

    // 0x140ed1c33: sub r8, rcx
    r8 = t171;

    // 0x140ed1c36: add rcx, rax
    rcx = v7504;

    // 0x140ed1c39: sub r8, rax
    r8 = v7530;

    // 0x140ed1c3c: sub rdx, rax
    rdx = v7514;

    // 0x140ed1c3f: mov r9, qword ptr [rbp - 0x70]
    r9 = v4001;

    // 0x140ed1c43: imul r8, r9
    r8 = v7546;

    // 0x140ed1c47: add rcx, r8
    rcx = t172;

    // 0x140ed1c4a: sub rdx, r8
    rdx = t173;

    // 0x140ed1c4d: imul rdx, qword ptr [rbp - 0x80]
    rdx = t174;

    // 0x140ed1c52: add rdx, rcx
    rdx = t175;

    // 0x140ed1c5d: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5049;

    // 0x140ed1c64: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5388;

    // 0x140ed1c68: sub rdx, rcx
    rdx = t176;

    // 0x140ed1c75: add rax, rdx
    rax = t177;

    // 0x140ed1c7c: add rax, rcx
    rax = v7607;

    // 0x140ed1c7f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5528;

    // 0x140ed1c83: sub rdx, rax
    rdx = t178;

    // 0x140ed1c90: add rcx, rdx
    rcx = t179;

    // 0x140ed1c93: imul rcx, r15
    rcx = t180;

    // 0x140ed1c97: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5641;

    // 0x140ed1c9b: sub rdx, rax
    rdx = t181;

    // 0x140ed1c9e: add rax, rcx
    rax = t182;

    // 0x140ed1ca1: sub rdx, rcx
    rdx = t183;

    // 0x140ed1cae: sub rcx, rax
    rcx = t184;

    // 0x140ed1cb5: sub rdx, rcx
    rdx = v7683;

    // 0x140ed1cb8: mov r8, rdx
    r8 = v7705;

    // 0x140ed1cc5: add rdx, r8
    rdx = t185;

    // 0x140ed1cc8: add rax, qword ptr [rbp - 0x120]
    rax = t186;

    // 0x140ed1cd3: add rax, rcx
    rax = v7725;

    // 0x140ed1ce0: add rcx, rax
    rcx = t187;

    // 0x140ed1ce3: add rcx, rdx
    rcx = v7747;

    // 0x140ed1cf8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5335;

    // 0x140ed1cfc: imul rax, rdx
    rax = t188;

    // 0x140ed1d0a: imul rcx, rdx
    rcx = t189;

    // 0x140ed1d18: add rdx, rcx
    rdx = t190;

    // 0x140ed1d1b: imul rdx, r10
    rdx = v7790;

    // 0x140ed1d1f: sub rcx, rdx
    rcx = t191;

    // 0x140ed1d2c: add rsi, rcx
    rsi = t192;

    // 0x140ed1d33: sub rcx, rsi
    rcx = v7802;

    // 0x140ed1d40: add rdi, rcx
    rdi = t193;

    // 0x140ed1d43: imul rdi, r9
    rdi = v7834;

    // 0x140ed1d47: sub rcx, rdi
    rcx = t194;

    // 0x140ed1d54: lea r9, [rcx + r8]
    r9 = t195;

    // 0x140ed1d58: imul r9, r15
    r9 = t196;

    // 0x140ed1d5c: sub rcx, r9
    rcx = t197;

    // 0x140ed1d69: add r10, rcx
    r10 = t198;

    // 0x140ed1d70: sub rcx, r10
    rcx = v7862;

    // 0x140ed1d73: add rcx, r8
    rcx = t199;

    // 0x140ed1d7a: add rax, qword ptr [rbp - 0x198]
    rax = t200;

    // 0x140ed1d81: add rax, rdx
    rax = t201;

    // 0x140ed1d84: add rax, rsi
    rax = v7912;

    // 0x140ed1d87: add rax, rdi
    rax = t202;

    // 0x140ed1d8a: add rax, r9
    rax = t203;

    // 0x140ed1d8d: add rax, r10
    rax = v7936;

    // 0x140ed1d90: add rax, rcx
    rax = v7944;

    // 0x140ed1d9d: add rcx, rax
    rcx = t204;

    // 0x140ed1da0: add rcx, qword ptr [rbp - 0x28]
    rcx = t205;

    // 0x140ed1dab: pop rbp
    rbp = v2057;

    // 0x14042f755: mov rsp, r12
    rsp = v6694;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6686;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6775;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6794;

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
    r9 = v6960;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7059;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7088;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7208;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7227;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7356;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7588;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v8004;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v8004;

    // 0x140016112: imul r9, r8
    r9 = t206;

    // 0x140016116: mov r10, r9
    r10 = v8120;

    // 0x140016119: shr r10, 0x20
    r10 = t207;

    // 0x14001611d: mov rcx, r9
    rcx = v8120;

    // 0x140016120: shr rcx, 0x3c
    rcx = t208;

    // 0x140016124: shr r10, cl
    r10 = t209;

    // 0x140016127: xor r10, r9
    r10 = t210;

    // 0x14001612a: imul r10, r8
    r10 = t211;

    // 0x14001612e: xor r10, rax
    r10 = t212;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t213;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t214;

    // 0x140016155: xor rcx, rax
    rcx = t215;

    // 0x140016158: xor rcx, rdx
    rcx = t216;

    // 0x140016165: imul rax, r10
    rax = t217;

    // 0x140016170: sub rdx, rax
    rdx = t218;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t219;
    *(uint8_t*)0x7fff001fee4e = t220;
    *(uint8_t*)0x7fff001fee4d = t221;
    *(uint8_t*)0x7fff001fee4c = t222;
    *(uint8_t*)0x7fff001fee4b = t223;
    *(uint8_t*)0x7fff001fee4a = t224;
    *(uint8_t*)0x7fff001fee49 = t225;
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
    *(uint8_t*)0x7fff001fee77 = t226;
    *(uint8_t*)0x7fff001fee76 = t227;
    *(uint8_t*)0x7fff001fee75 = t228;
    *(uint8_t*)0x7fff001fee74 = t229;
    *(uint8_t*)0x7fff001fee73 = t230;
    *(uint8_t*)0x7fff001fee72 = t231;
    *(uint8_t*)0x7fff001fee71 = t232;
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
    *(uint8_t*)0x7fff001fee97 = t233;
    *(uint8_t*)0x7fff001fee96 = t234;
    *(uint8_t*)0x7fff001fee95 = t235;
    *(uint8_t*)0x7fff001fee94 = t236;
    *(uint8_t*)0x7fff001fee93 = t237;
    *(uint8_t*)0x7fff001fee92 = t238;
    *(uint8_t*)0x7fff001fee91 = t239;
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
    *(uint8_t*)0x7fff001feecf = t240;
    *(uint8_t*)0x7fff001feece = t241;
    *(uint8_t*)0x7fff001feecd = t242;
    *(uint8_t*)0x7fff001feecc = t243;
    *(uint8_t*)0x7fff001feecb = t244;
    *(uint8_t*)0x7fff001feeca = t245;
    *(uint8_t*)0x7fff001feec9 = t246;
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
    *(uint8_t*)0x7fff001fee27 = t247;
    *(uint8_t*)0x7fff001fee26 = t248;
    *(uint8_t*)0x7fff001fee25 = t249;
    *(uint8_t*)0x7fff001fee24 = t250;
    *(uint8_t*)0x7fff001fee23 = t251;
    *(uint8_t*)0x7fff001fee22 = t252;
    *(uint8_t*)0x7fff001fee21 = t253;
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
    *(uint8_t*)0x7fff001fef2f = t254;
    *(uint8_t*)0x7fff001fef2e = t255;
    *(uint8_t*)0x7fff001fef2d = t256;
    *(uint8_t*)0x7fff001fef2c = t257;
    *(uint8_t*)0x7fff001fef2b = t258;
    *(uint8_t*)0x7fff001fef2a = t259;
    *(uint8_t*)0x7fff001fef29 = t260;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t261;
    *(uint8_t*)0x7fff001fef3e = t262;
    *(uint8_t*)0x7fff001fef3d = t263;
    *(uint8_t*)0x7fff001fef3c = t264;
    *(uint8_t*)0x7fff001fef3b = t265;
    *(uint8_t*)0x7fff001fef3a = t266;
    *(uint8_t*)0x7fff001fef39 = t267;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t268;
    *(uint8_t*)0x7fff001fef46 = t269;
    *(uint8_t*)0x7fff001fef45 = t270;
    *(uint8_t*)0x7fff001fef44 = t271;
    *(uint8_t*)0x7fff001fef43 = t272;
    *(uint8_t*)0x7fff001fef42 = t273;
    *(uint8_t*)0x7fff001fef41 = t274;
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
    *(uint8_t*)0x7fff001fef67 = t275;
    *(uint8_t*)0x7fff001fef66 = t276;
    *(uint8_t*)0x7fff001fef65 = t277;
    *(uint8_t*)0x7fff001fef64 = t278;
    *(uint8_t*)0x7fff001fef63 = t279;
    *(uint8_t*)0x7fff001fef62 = t280;
    *(uint8_t*)0x7fff001fef61 = t281;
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
    *(uint8_t*)0x7fff001fef97 = t282;
    *(uint8_t*)0x7fff001fef96 = t283;
    *(uint8_t*)0x7fff001fef95 = t284;
    *(uint8_t*)0x7fff001fef94 = t285;
    *(uint8_t*)0x7fff001fef93 = t286;
    *(uint8_t*)0x7fff001fef92 = t287;
    *(uint8_t*)0x7fff001fef91 = t288;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t289;
    *(uint8_t*)0x7fff001fef9e = t290;
    *(uint8_t*)0x7fff001fef9d = t291;
    *(uint8_t*)0x7fff001fef9c = t292;
    *(uint8_t*)0x7fff001fef9b = t293;
    *(uint8_t*)0x7fff001fef9a = t294;
    *(uint8_t*)0x7fff001fef99 = t295;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t296;
    *(uint8_t*)0x7fff001fefb6 = t297;
    *(uint8_t*)0x7fff001fefb5 = t298;
    *(uint8_t*)0x7fff001fefb4 = t299;
    *(uint8_t*)0x7fff001fefb3 = t300;
    *(uint8_t*)0x7fff001fefb2 = t301;
    *(uint8_t*)0x7fff001fefb1 = t302;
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

    // 0x14045df45: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400158a5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400158b6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ed0ca1: push rbp
    *(uint8_t*)0x7fff001fee37 = t275;
    *(uint8_t*)0x7fff001fee36 = t276;
    *(uint8_t*)0x7fff001fee35 = t277;
    *(uint8_t*)0x7fff001fee34 = t278;
    *(uint8_t*)0x7fff001fee33 = t279;
    *(uint8_t*)0x7fff001fee32 = t280;
    *(uint8_t*)0x7fff001fee31 = t281;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ed0cc3: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcb00e49e15b052a5;

    // 0x140ed0cc6: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140ed0cd6: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcb00e49e15b052a6;

    // 0x140ed0cdc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2827;

    // 0x140ed0ce8: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2840;

    // 0x140ed0cf8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x16dcac4addbb63c4;

    // 0x140ed0d0d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x59be2fa793ba9fd4;

    // 0x140ed0d2d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2906;

    // 0x140ed0d4b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2955;

    // 0x140ed0db7: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x140ed0ded: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3063;

    // 0x140ed0e42: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3259;

    // 0x140ed0ec4: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t303;
    *(uint8_t*)0x7fff001fedae = t304;
    *(uint8_t*)0x7fff001fedad = t305;
    *(uint8_t*)0x7fff001fedac = t306;
    *(uint8_t*)0x7fff001fedab = t307;
    *(uint8_t*)0x7fff001fedaa = t308;
    *(uint8_t*)0x7fff001feda9 = t309;
    *(uint64_t*)0x7fff001feda8 = v3301;

    // 0x140ed0efa: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t310;
    *(uint8_t*)0x7fff001fede6 = t311;
    *(uint8_t*)0x7fff001fede5 = t312;
    *(uint8_t*)0x7fff001fede4 = t313;
    *(uint8_t*)0x7fff001fede3 = t314;
    *(uint8_t*)0x7fff001fede2 = t315;
    *(uint8_t*)0x7fff001fede1 = t316;
    *(uint64_t*)0x7fff001fede0 = v3397;

    // 0x140ed0f53: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3580;

    // 0x140ed0f65: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3625;

    // 0x140ed0f7e: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140ed0ff0: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3657;

    // 0x140ed1016: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3753;

    // 0x140ed106a: and r8d, ebx
    *(bytes<0>*)<sym> = t317;

    // 0x140ed1070: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t318;
    *(uint8_t*)0x7fff001fedf6 = t319;
    *(uint8_t*)0x7fff001fedf5 = t320;
    *(uint8_t*)0x7fff001fedf4 = t321;
    *(uint8_t*)0x7fff001fedf3 = t322;
    *(uint8_t*)0x7fff001fedf2 = t323;
    *(uint8_t*)0x7fff001fedf1 = t324;
    *(uint64_t*)0x7fff001fedf0 = v3939;

    // 0x140ed1090: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3983;

    // 0x140ed109a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4001;

    // 0x140ed10a4: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4016;

    // 0x140ed10ae: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4034;

    // 0x140ed10b8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4052;

    // 0x140ed10c5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t325;
    *(uint8_t*)0x7fff001fedb6 = t326;
    *(uint8_t*)0x7fff001fedb5 = t327;
    *(uint8_t*)0x7fff001fedb4 = t328;
    *(uint8_t*)0x7fff001fedb3 = t322;
    *(uint8_t*)0x7fff001fedb2 = t323;
    *(uint8_t*)0x7fff001fedb1 = t324;
    *(uint64_t*)0x7fff001fedb0 = v4072;

    // 0x140ed10cc: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = t329;
    *(uint8_t*)0x7fff001fecae = t330;
    *(uint8_t*)0x7fff001fecad = t331;
    *(uint8_t*)0x7fff001fecac = t332;
    *(uint8_t*)0x7fff001fecab = t333;
    *(uint8_t*)0x7fff001fecaa = t334;
    *(uint8_t*)0x7fff001feca9 = t335;
    *(uint64_t*)0x7fff001feca8 = v4090;

    // 0x140ed1195: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x3d;
    *(uint64_t*)0x7fff001fec98 = v4149;

    // 0x140ed11a6: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x2a;
    *(uint8_t*)0x7fff001fed1e = 0x45;
    *(uint8_t*)0x7fff001fed1d = 0xa5;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0xe8;
    *(uint8_t*)0x7fff001fed1a = 0x1b;
    *(uint8_t*)0x7fff001fed19 = 0x27;
    *(uint64_t*)0x7fff001fed18 = v4318;

    // 0x140ed122d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xc;
    *(uint8_t*)0x7fff001fecfe = 0x8f;
    *(uint8_t*)0x7fff001fecfd = 0x81;
    *(uint8_t*)0x7fff001fecfc = 0x34;
    *(uint8_t*)0x7fff001fecfb = 0xe2;
    *(uint8_t*)0x7fff001fecfa = 0xe8;
    *(uint8_t*)0x7fff001fecf9 = 0xb9;
    *(uint64_t*)0x7fff001fecf8 = v4470;

    // 0x140ed129c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x1;
    *(uint8_t*)0x7fff001fed29 = 0x60;
    *(uint64_t*)0x7fff001fed28 = v4594;

    // 0x140ed12d3: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = t336;
    *(uint8_t*)0x7fff001fecf6 = t337;
    *(uint8_t*)0x7fff001fecf5 = t338;
    *(uint8_t*)0x7fff001fecf4 = t339;
    *(uint8_t*)0x7fff001fecf3 = t340;
    *(uint8_t*)0x7fff001fecf2 = t341;
    *(uint8_t*)0x7fff001fecf1 = t342;
    *(uint64_t*)0x7fff001fecf0 = v4652;

    // 0x140ed12e2: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = t343;
    *(uint8_t*)0x7fff001fecc6 = t344;
    *(uint8_t*)0x7fff001fecc5 = t345;
    *(uint8_t*)0x7fff001fecc4 = t346;
    *(uint8_t*)0x7fff001fecc3 = t347;
    *(uint8_t*)0x7fff001fecc2 = t348;
    *(uint8_t*)0x7fff001fecc1 = t349;
    *(uint64_t*)0x7fff001fecc0 = v4667;

    // 0x140ed12ed: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4682;

    // 0x140ed1301: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0xf0;
    *(uint8_t*)0x7fff001fecbe = 0x65;
    *(uint8_t*)0x7fff001fecbd = 0x64;
    *(uint8_t*)0x7fff001fecbc = 0x26;
    *(uint8_t*)0x7fff001fecbb = 0x2e;
    *(uint8_t*)0x7fff001fecba = 0x93;
    *(uint8_t*)0x7fff001fecb9 = 0x8;
    *(uint64_t*)0x7fff001fecb8 = v4699;

    // 0x140ed130b: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0xba;
    *(uint8_t*)0x7fff001fed66 = 0xea;
    *(uint8_t*)0x7fff001fed65 = 0x9e;
    *(uint8_t*)0x7fff001fed64 = 0x39;
    *(uint8_t*)0x7fff001fed63 = 0xb8;
    *(uint8_t*)0x7fff001fed62 = 0xa8;
    *(uint8_t*)0x7fff001fed61 = 0x9c;
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x140ed1321: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x38;
    *(uint8_t*)0x7fff001fee1e = 0x44;
    *(uint8_t*)0x7fff001fee1d = 0x99;
    *(uint8_t*)0x7fff001fee1c = 0x7a;
    *(uint8_t*)0x7fff001fee1b = 0xcd;
    *(uint8_t*)0x7fff001fee1a = 0x50;
    *(uint8_t*)0x7fff001fee19 = 0x4d;
    *(uint64_t*)0x7fff001fee18 = v4739;

    // 0x140ed1329: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4758;

    // 0x140ed1334: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t350;
    *(uint8_t*)0x7fff001fecde = t351;
    *(uint8_t*)0x7fff001fecdd = t352;
    *(uint8_t*)0x7fff001fecdc = t353;
    *(uint8_t*)0x7fff001fecdb = t354;
    *(uint8_t*)0x7fff001fecda = t355;
    *(uint8_t*)0x7fff001fecd9 = t356;
    *(uint64_t*)0x7fff001fecd8 = v4777;

    // 0x140ed13f3: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t357;
    *(uint8_t*)0x7fff001fed26 = t358;
    *(uint8_t*)0x7fff001fed25 = t359;
    *(uint8_t*)0x7fff001fed24 = t360;
    *(uint8_t*)0x7fff001fed23 = t361;
    *(uint8_t*)0x7fff001fed22 = t362;
    *(uint8_t*)0x7fff001fed21 = t363;
    *(uint64_t*)0x7fff001fed20 = v4906;

    // 0x140ed142c: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = t364;
    *(uint8_t*)0x7fff001fecce = t365;
    *(uint8_t*)0x7fff001feccd = t366;
    *(uint8_t*)0x7fff001feccc = t367;
    *(uint8_t*)0x7fff001feccb = t368;
    *(uint8_t*)0x7fff001fecca = t369;
    *(uint8_t*)0x7fff001fecc9 = t370;
    *(uint64_t*)0x7fff001fecc8 = v5049;

    // 0x140ed1482: cmp r14, rcx
    *(bytes<0>*)<sym> = t371;

    // 0x140ed1488: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xd1;
    *(uint8_t*)0x7fff001fed16 = 0x3;
    *(uint8_t*)0x7fff001fed15 = 0x51;
    *(uint8_t*)0x7fff001fed14 = 0x75;
    *(uint8_t*)0x7fff001fed13 = 0x27;
    *(uint8_t*)0x7fff001fed12 = 0xb;
    *(uint8_t*)0x7fff001fed11 = 0x92;
    *(uint64_t*)0x7fff001fed10 = v5161;

    // 0x140ed1493: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t372;
    *(uint8_t*)0x7fff001fed5e = t373;
    *(uint8_t*)0x7fff001fed5d = t374;
    *(uint8_t*)0x7fff001fed5c = t375;
    *(uint8_t*)0x7fff001fed5b = t376;
    *(uint8_t*)0x7fff001fed5a = t377;
    *(uint8_t*)0x7fff001fed59 = t378;
    *(uint64_t*)0x7fff001fed58 = v5174;

    // 0x140ed149e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t379;
    *(uint8_t*)0x7fff001fed4e = t380;
    *(uint8_t*)0x7fff001fed4d = t381;
    *(uint8_t*)0x7fff001fed4c = t382;
    *(uint8_t*)0x7fff001fed4b = t383;
    *(uint8_t*)0x7fff001fed4a = t384;
    *(uint8_t*)0x7fff001fed49 = t385;
    *(uint64_t*)0x7fff001fed48 = v5187;

    // 0x140ed14ac: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t386;
    *(uint8_t*)0x7fff001fed46 = t387;
    *(uint8_t*)0x7fff001fed45 = t388;
    *(uint8_t*)0x7fff001fed44 = t389;
    *(uint8_t*)0x7fff001fed43 = t390;
    *(uint8_t*)0x7fff001fed42 = t391;
    *(uint8_t*)0x7fff001fed41 = t392;
    *(uint64_t*)0x7fff001fed40 = v5200;

    // 0x140ed14ba: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t393;
    *(uint8_t*)0x7fff001fed36 = t394;
    *(uint8_t*)0x7fff001fed35 = t395;
    *(uint8_t*)0x7fff001fed34 = t396;
    *(uint8_t*)0x7fff001fed33 = t397;
    *(uint8_t*)0x7fff001fed32 = t398;
    *(uint8_t*)0x7fff001fed31 = t399;
    *(uint64_t*)0x7fff001fed30 = v5213;

    // 0x140ed14c8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t400;
    *(uint8_t*)0x7fff001fed56 = t401;
    *(uint8_t*)0x7fff001fed55 = t402;
    *(uint8_t*)0x7fff001fed54 = t403;
    *(uint8_t*)0x7fff001fed53 = t404;
    *(uint8_t*)0x7fff001fed52 = t405;
    *(uint8_t*)0x7fff001fed51 = t406;
    *(uint64_t*)0x7fff001fed50 = v5226;

    // 0x140ed14d6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t407;
    *(uint8_t*)0x7fff001fed06 = t408;
    *(uint8_t*)0x7fff001fed05 = t409;
    *(uint8_t*)0x7fff001fed04 = t410;
    *(uint8_t*)0x7fff001fed03 = t411;
    *(uint8_t*)0x7fff001fed02 = t412;
    *(uint8_t*)0x7fff001fed01 = t413;
    *(uint64_t*)0x7fff001fed00 = v5239;

    // 0x140ed14e4: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5252;

    // 0x140ed14f2: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5265;

    // 0x140ed1500: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t414;
    *(uint8_t*)0x7fff001fecd6 = t415;
    *(uint8_t*)0x7fff001fecd5 = t416;
    *(uint8_t*)0x7fff001fecd4 = t417;
    *(uint8_t*)0x7fff001fecd3 = t418;
    *(uint8_t*)0x7fff001fecd2 = t419;
    *(uint8_t*)0x7fff001fecd1 = t420;
    *(uint64_t*)0x7fff001fecd0 = v5278;

    // 0x140ed1519: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5295;

    // 0x140ed152e: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5310;

    // 0x140ed153d: and eax, edi
    *(bytes<0>*)<sym> = t421;

    // 0x140ed1576: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xf0;
    *(uint8_t*)0x7fff001fedde = 0x13;
    *(uint8_t*)0x7fff001feddd = 0x74;
    *(uint8_t*)0x7fff001feddc = 0xc;
    *(uint8_t*)0x7fff001feddb = 0xb3;
    *(uint8_t*)0x7fff001fedda = 0x70;
    *(uint8_t*)0x7fff001fedd9 = 0xfa;
    *(uint64_t*)0x7fff001fedd8 = v5388;

    // 0x140ed1581: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t422;
    *(uint8_t*)0x7fff001fee16 = t423;
    *(uint8_t*)0x7fff001fee15 = t424;
    *(uint8_t*)0x7fff001fee14 = t425;
    *(uint8_t*)0x7fff001fee13 = t426;
    *(uint8_t*)0x7fff001fee12 = t427;
    *(uint8_t*)0x7fff001fee11 = t428;
    *(uint64_t*)0x7fff001fee10 = v5335;

    // 0x140ed15e6: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t429;
    *(uint8_t*)0x7fff001fede6 = t430;
    *(uint8_t*)0x7fff001fede5 = t431;
    *(uint8_t*)0x7fff001fede4 = t432;
    *(uint8_t*)0x7fff001fede3 = t433;
    *(uint8_t*)0x7fff001fede2 = t434;
    *(uint8_t*)0x7fff001fede1 = t435;
    *(uint64_t*)0x7fff001fede0 = v5528;

    // 0x140ed1646: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x1d;
    *(uint8_t*)0x7fff001fedee = 0xf9;
    *(uint8_t*)0x7fff001feded = 0x80;
    *(uint8_t*)0x7fff001fedec = 0xc7;
    *(uint8_t*)0x7fff001fedeb = 0x9c;
    *(uint8_t*)0x7fff001fedea = 0xca;
    *(uint8_t*)0x7fff001fede9 = 0xbf;
    *(uint64_t*)0x7fff001fede8 = v5641;

    // 0x140ed16a5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t436;
    *(uint8_t*)0x7fff001fee0e = t437;
    *(uint8_t*)0x7fff001fee0d = t438;
    *(uint8_t*)0x7fff001fee0c = t439;
    *(uint8_t*)0x7fff001fee0b = t440;
    *(uint8_t*)0x7fff001fee0a = t441;
    *(uint8_t*)0x7fff001fee09 = t442;
    *(uint64_t*)0x7fff001fee08 = v5761;

    // 0x140ed16de: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5824;

    // 0x140ed16e8: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5843;

    // 0x140ed170b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5889;

    // 0x140ed178d: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed1794: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x704208fa;

    // 0x140ed17e6: cmp qword ptr [rbp - 0x10], r12
    *(bytes<0>*)<sym> = v5889;

    // 0x140ed17f2: cmp r12, r9
    *(bytes<0>*)<sym> = v5950;

    // 0x140ed17ff: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed1813: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x4b34ecf2;

    // 0x140ed182f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6341;

    // 0x140ed18cd: and r12d, 0x12a2513
    *(bytes<0>*)<sym> = t443;

    // 0x140ed18d4: cmp r10, r9
    *(bytes<0>*)<sym> = t444;

    // 0x140ed18d7: adc esi, 0
    *(bytes<0>*)<sym> = t445;

    // 0x140ed18dd: cmp r10, rdx
    *(bytes<0>*)<sym> = t446;

    // 0x140ed18e0: sbb esi, r12d
    *(bytes<0>*)<sym> = t447;

    // 0x140ed18fb: mov qword ptr [r9 + rax], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6560;

    // 0x140ed191a: movups xmmword ptr [r9 + rax], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x38;
    *(uint8_t*)0x7fff001fed86 = 0x44;
    *(uint8_t*)0x7fff001fed85 = 0x99;
    *(uint8_t*)0x7fff001fed84 = 0x7a;
    *(uint8_t*)0x7fff001fed83 = 0xcd;
    *(uint8_t*)0x7fff001fed82 = 0x50;
    *(uint8_t*)0x7fff001fed81 = 0x4d;
    *(uint128_t*)0x7fff001fed80 = 0x3844997acd504db6;

    // 0x140ed191f: add esi, 0x8951289
    *(bytes<0>*)<sym> = t448;

    // 0x140ed1959: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t449;
    *(uint8_t*)0x7fff001fee46 = t450;
    *(uint8_t*)0x7fff001fee45 = t451;
    *(uint8_t*)0x7fff001fee44 = t452;
    *(uint8_t*)0x7fff001fee43 = t453;
    *(uint8_t*)0x7fff001fee42 = t454;
    *(uint8_t*)0x7fff001fee41 = t455;
    *(uint64_t*)0x7fff001fee40 = v6696;

    // 0x140ed195d: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t456;
    *(uint8_t*)0x7fff001fee4e = t457;
    *(uint8_t*)0x7fff001fee4d = t458;
    *(uint8_t*)0x7fff001fee4c = t459;
    *(uint8_t*)0x7fff001fee4b = t460;
    *(uint8_t*)0x7fff001fee4a = t461;
    *(uint8_t*)0x7fff001fee49 = t462;
    *(uint64_t*)0x7fff001fee48 = v6686;

    // 0x140ed1995: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t463;
    *(uint8_t*)0x7fff001fee76 = t464;
    *(uint8_t*)0x7fff001fee75 = t465;
    *(uint8_t*)0x7fff001fee74 = t466;
    *(uint8_t*)0x7fff001fee73 = t467;
    *(uint8_t*)0x7fff001fee72 = t468;
    *(uint8_t*)0x7fff001fee71 = t469;
    *(uint64_t*)0x7fff001fee70 = v6775;

    // 0x140ed19a1: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t470;
    *(uint8_t*)0x7fff001fee96 = t471;
    *(uint8_t*)0x7fff001fee95 = t472;
    *(uint8_t*)0x7fff001fee94 = t473;
    *(uint8_t*)0x7fff001fee93 = t474;
    *(uint8_t*)0x7fff001fee92 = t475;
    *(uint8_t*)0x7fff001fee91 = t476;
    *(uint64_t*)0x7fff001fee90 = v6794;

    // 0x140ed19d1: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed19de: cmp r9, rax
    *(bytes<0>*)<sym> = v6833;

    // 0x140ed1a30: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t477;
    *(uint8_t*)0x7fff001fef2e = t478;
    *(uint8_t*)0x7fff001fef2d = t479;
    *(uint8_t*)0x7fff001fef2c = t480;
    *(uint8_t*)0x7fff001fef2b = t481;
    *(uint8_t*)0x7fff001fef2a = t482;
    *(uint8_t*)0x7fff001fef29 = t483;
    *(uint64_t*)0x7fff001fef28 = v6960;

    // 0x140ed1a85: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t484;
    *(uint8_t*)0x7fff001fef36 = t485;
    *(uint8_t*)0x7fff001fef35 = t486;
    *(uint8_t*)0x7fff001fef34 = t487;
    *(uint8_t*)0x7fff001fef33 = t488;
    *(uint8_t*)0x7fff001fef32 = t489;
    *(uint8_t*)0x7fff001fef31 = t490;
    *(uint64_t*)0x7fff001fef30 = v7059;

    // 0x140ed1aaa: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t491;
    *(uint8_t*)0x7fff001fef3e = t492;
    *(uint8_t*)0x7fff001fef3d = t493;
    *(uint8_t*)0x7fff001fef3c = t494;
    *(uint8_t*)0x7fff001fef3b = t495;
    *(uint8_t*)0x7fff001fef3a = t496;
    *(uint8_t*)0x7fff001fef39 = t497;
    *(uint64_t*)0x7fff001fef38 = v7088;

    // 0x140ed1b2f: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t498;
    *(uint8_t*)0x7fff001fef46 = t499;
    *(uint8_t*)0x7fff001fef45 = t500;
    *(uint8_t*)0x7fff001fef44 = t501;
    *(uint8_t*)0x7fff001fef43 = t502;
    *(uint8_t*)0x7fff001fef42 = t503;
    *(uint8_t*)0x7fff001fef41 = t504;
    *(uint64_t*)0x7fff001fef40 = v7208;

    // 0x140ed1b3e: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t505;
    *(uint8_t*)0x7fff001fef66 = t506;
    *(uint8_t*)0x7fff001fef65 = t507;
    *(uint8_t*)0x7fff001fef64 = t508;
    *(uint8_t*)0x7fff001fef63 = t509;
    *(uint8_t*)0x7fff001fef62 = t510;
    *(uint8_t*)0x7fff001fef61 = t511;
    *(uint64_t*)0x7fff001fef60 = v7227;

    // 0x140ed1bd4: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t512;
    *(uint8_t*)0x7fff001fef9e = t513;
    *(uint8_t*)0x7fff001fef9d = t514;
    *(uint8_t*)0x7fff001fef9c = t515;
    *(uint8_t*)0x7fff001fef9b = t516;
    *(uint8_t*)0x7fff001fef9a = t517;
    *(uint8_t*)0x7fff001fef99 = t518;
    *(uint64_t*)0x7fff001fef98 = v7356;

    // 0x140ed1bfd: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7458;

    // 0x140ed1c05: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7450;

    // 0x140ed1c55: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t519;
    *(uint8_t*)0x7fff001fefb6 = t520;
    *(uint8_t*)0x7fff001fefb5 = t521;
    *(uint8_t*)0x7fff001fefb4 = t522;
    *(uint8_t*)0x7fff001fefb3 = t523;
    *(uint8_t*)0x7fff001fefb2 = t524;
    *(uint8_t*)0x7fff001fefb1 = t525;
    *(uint64_t*)0x7fff001fefb0 = v7588;

    // 0x140ed1ce6: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t526;
    *(uint8_t*)0x7fff001fefde = t527;
    *(uint8_t*)0x7fff001fefdd = t528;
    *(uint8_t*)0x7fff001fefdc = t529;
    *(uint8_t*)0x7fff001fefdb = t530;
    *(uint8_t*)0x7fff001fefda = t531;
    *(uint8_t*)0x7fff001fefd9 = t532;
    *(uint64_t*)0x7fff001fefd8 = v7755;

    // 0x14042f758: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x14042f75d;

    // 0x14042f765: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x14042f769;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t533;
    *(uint8_t*)0x7fff001feff6 = t534;
    *(uint8_t*)0x7fff001feff5 = t535;
    *(uint8_t*)0x7fff001feff4 = t536;
    *(uint8_t*)0x7fff001feff3 = t537;
    *(uint8_t*)0x7fff001feff2 = t538;
    *(uint8_t*)0x7fff001feff1 = t539;
    *(uint64_t*)0x7fff001feff0 = v8024;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t540;
    *(uint8_t*)0x7fff001fefee = t541;
    *(uint8_t*)0x7fff001fefed = t542;
    *(uint8_t*)0x7fff001fefec = t543;
    *(uint8_t*)0x7fff001fefeb = t544;
    *(uint8_t*)0x7fff001fefea = t545;
    *(uint8_t*)0x7fff001fefe9 = t546;
    *(uint64_t*)0x7fff001fefe8 = v8054;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x139b1f8ad4c1b520: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t547;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t547;

    // 0x139b1f8ad4c1b522: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t548;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t548;

    // 0x139b1f8ad4c1b524: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t549;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t549;

    // 0x139b1f8ad4c1b526: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t550;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t550;

    // 0x139b1f8ad4c1b528: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t551;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t551;

    // 0x139b1f8ad4c1b52a: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t552;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t552;

    // 0x139b1f8ad4c1b52c: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t553;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t553;

    // 0x139b1f8ad4c1b52e: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t554;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t554;

    // 0x139b1f8ad4c1b530: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t555;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t555;

    // 0x139b1f8ad4c1b532: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t556;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t556;

    // 0x139b1f8ad4c1b534: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t557;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t557;

    // 0x139b1f8ad4c1b536: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t558;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t558;

    // 0x139b1f8ad4c1b538: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t559;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t559;

    // 0x139b1f8ad4c1b53a: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t560;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t560;

    // 0x139b1f8ad4c1b53c: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t561;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t561;

    // 0x139b1f8ad4c1b53e: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t562;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t562;

    // 0x139b1f8ad4c1b540: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t563;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t563;

    // 0x139b1f8ad4c1b542: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t564;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t564;

    // 0x139b1f8ad4c1b544: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t565;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t565;

    // 0x139b1f8ad4c1b546: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t566;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t566;

    // 0x139b1f8ad4c1b548: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t567;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t567;

    // 0x139b1f8ad4c1b54a: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t568;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t568;

    // 0x139b1f8ad4c1b54c: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t569;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t569;

    // 0x139b1f8ad4c1b54e: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t570;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t570;

    // 0x139b1f8ad4c1b550: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t571;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t571;

    // 0x139b1f8ad4c1b552: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t572;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t572;

    // 0x139b1f8ad4c1b554: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t573;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t573;

    // 0x139b1f8ad4c1b556: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t574;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t574;

    // 0x139b1f8ad4c1b558: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t575;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t575;

    // 0x139b1f8ad4c1b55a: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t576;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t576;

    // 0x139b1f8ad4c1b55c: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t577;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t577;

    // 0x139b1f8ad4c1b55e: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t578;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t578;

    // 0x139b1f8ad4c1b560: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t579;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t579;

    // 0x139b1f8ad4c1b562: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t580;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t580;

    // 0x139b1f8ad4c1b564: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t581;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t581;

    // 0x139b1f8ad4c1b566: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t582;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t582;

    // 0x139b1f8ad4c1b568: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t583;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t583;

    // 0x139b1f8ad4c1b56a: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t584;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t584;

    // 0x139b1f8ad4c1b56c: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t585;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t585;

    // 0x139b1f8ad4c1b56e: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t586;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t586;

    // 0x139b1f8ad4c1b570: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t587;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t587;

    // 0x139b1f8ad4c1b572: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t588;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t588;

    // 0x139b1f8ad4c1b574: add byte ptr [rax], al
    *(uint8_t*)0xae9fbfd374b5c0c0 = t589;
    *(uint8_t*)0xae9fbfd374b5c0c0 = t589;
```
