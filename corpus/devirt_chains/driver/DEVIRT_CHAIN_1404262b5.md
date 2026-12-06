# Devirtualized pseudocode — chain driver_1404262b5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404262b5` |
| seed | `0xee0952b7716707ec` |
| insns_emulated | `3904` |
| expected_insns | `1207` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a5e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1174 |
| raw mem_writes | 6511 |
| stmts after lifting | 2573 |
| constant-only writes before fold | 1409 |
| constant-only writes after fold  | 1409 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 825 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a60
```

## CSE common sub-expressions

```
    t1 = (v5128 ^ v5124)
    t2 = (v5130 * v5124)
    t3 = (v5141 >> 0x3c)
    t4 = (v5169 >> 0x20)
    t5 = zext<?>(v5180)
    t6 = (v5173 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
    t7 = (v5183 ^ v5137)
    t8 = (v5199 ^ v5197)
    t9 = (v5201 * v5197)
   t10 = (v5212 >> 0x3c)
   t11 = (v5221 >> 0x20)
   t12 = zext<?>(v5232)
   t13 = (v5225 >> (zext<64>(extract<7:0>(v5214)) & 0x3f))
   t14 = (v5190 * v5124)
   t15 = (v5248 ^ v5246)
   t16 = (v5250 * v5246)
   t17 = (v5261 >> 0x3c)
   t18 = (v5270 >> 0x20)
   t19 = zext<?>(v5281)
   t20 = (v5274 >> (zext<64>(extract<7:0>(v5263)) & 0x3f))
   t21 = (v5235 ^ v5208)
   t22 = (v5291 * v5197)
   t23 = (v5284 ^ v5257)
   t24 = (v5302 * v5246)
   t25 = (v5298 ^ v5242)
   t26 = (v5368 + v5348)
   t27 = (v5309 ^ v5242)
   t28 = (v5393 ^ v5386)
   t29 = concat(0x0, ((v5407 == 0) ? 0x1 : 0x0))
   t30 = (v5424 ^ v5422)
   t31 = (v5426 * v5422)
   t32 = (v5437 >> 0x3c)
   t33 = (v5446 >> 0x20)
   t34 = zext<?>(v5457)
   t35 = (v5450 >> (zext<64>(extract<7:0>(v5439)) & 0x3f))
   t36 = (v5460 ^ v5433)
   t37 = (v5467 * v5422)
   t38 = (v5474 ^ v5242)
   t39 = (v5485 ^ v5478)
   t40 = concat(0x0, ((v5499 == 0) ? 0x1 : 0x0))
   t41 = (v5494 | v5402)
   t42 = concat(0x0, ((v5526 == 1) ? 0x1 : 0x0))
   t43 = (v5532 ^ v5530)
   t44 = (v5534 * v5530)
   t45 = (v5545 >> 0x3c)
   t46 = (v5554 >> 0x20)
   t47 = zext<?>(v5565)
   t48 = (v5558 >> (zext<64>(extract<7:0>(v5547)) & 0x3f))
   t49 = (v5568 ^ v5541)
   t50 = (v5575 * v5530)
   t51 = (v5582 ^ v5242)
   t52 = concat(0x0, ((v5615 == 0) ? 0x1 : 0x0))
   t53 = concat(0x0, ((v5615 == 1) ? 0x1 : 0x0))
   t54 = (v5638 ^ v5634)
   t55 = (v5640 * v5634)
   t56 = (v5651 >> 0x3c)
   t57 = concat(extract<63:8>(v5126), 0xdc)
   t58 = zext<?>(v5664)
   t59 = (v5660 >> 0x1c)
   t60 = zext<?>(v5674)
   t61 = (v5667 >> (zext<64>(extract<7:0>(v5653)) & 0x3f))
   t62 = zext<?>(v5684)
   t63 = (v5707 ^ v5705)
   t64 = (v5711 * v5705)
   t65 = (v5722 >> 0x3c)
   t66 = zext<?>(v5733)
   t67 = (v5731 >> 0x1c)
   t68 = zext<?>(v5743)
   t69 = (v5736 >> (zext<64>(extract<7:0>(v5724)) & 0x3f))
   t70 = (v5677 ^ v5647)
   t71 = (v5753 * v5634)
   t72 = (v5746 ^ v5718)
   t73 = (v5764 * v5705)
   t74 = (v5760 ^ v5771)
   t75 = (v5786 ^ v5782)
   t76 = (v5788 * v5782)
   t77 = (v5799 >> 0x3c)
   t78 = zext<?>(v5810)
   t79 = (v5808 >> 0x1c)
   t80 = zext<?>(v5820)
   t81 = (v5813 >> (zext<64>(extract<7:0>(v5801)) & 0x3f))
   t82 = (v5830 ^ v5775)
   t83 = (v5823 ^ v5795)
   t84 = (v5839 * v5782)
   t85 = (v5846 ^ v5771)
   t86 = (v5857 ^ v5850)
   t87 = (v5384 * v5692)
   t88 = -(v5866)
   t89 = (v5911 + v5903)
   t90 = (v5859 | v5832)
   t91 = concat(extract<63:8>(v5709), ((v5930 == 1) ? 0x1 : 0x0))
   t92 = (v5936 ^ v5934)
   t93 = (v5938 * v5934)
   t94 = (v5949 >> 0x3c)
   t95 = zext<?>(v5960)
   t96 = (v5958 >> 0x1c)
   t97 = zext<?>(v5970)
   t98 = (v5963 >> (zext<64>(extract<7:0>(v5951)) & 0x3f))
   t99 = (v5973 ^ v5945)
  t100 = (v5980 * v5934)
  t101 = (v5987 ^ v5771)
  t102 = concat(0x0, ((v6022 == 1) ? 0x1 : 0x0))
  t103 = (v6030 ^ v6028)
  t104 = (v6032 * v6028)
  t105 = (v6043 >> 0x3c)
  t106 = zext<?>(v6054)
  t107 = (v6052 >> 0x1c)
  t108 = zext<?>(v6064)
  t109 = (v6057 >> (zext<64>(extract<7:0>(v6045)) & 0x3f))
  t110 = (v6067 ^ v6039)
  t111 = (v6094 * v6028)
  t112 = (v6101 ^ v5771)
  t113 = (v5903 + v6105)
  t114 = (v6155 + v6147)
  t115 = (v6212 + v6204)
  t116 = (v6299 + v6226)
  t117 = (v6656 + v5903)
  t118 = (v6703 + v6695)
  t119 = (v6715 + v5866)
  t120 = (v6757 + v6755)
  t121 = (v6838 * v6824)
  t122 = -(v6849)
  t123 = (v6824 - v6886)
  t124 = (v6902 - v6849)
  t125 = (v7007 - v7005)
  t126 = (v7033 * v7009)
  t127 = -(v7005)
  t128 = (v7068 - v7062)
  t129 = (v7009 - v7062)
  t130 = (v7062 + v7005)
  t131 = (v7156 | v5501)
  t132 = (v7163 | v5617)
  t133 = (v7222 * v7204)
  t134 = (v7228 + v7224)
  t135 = (v7230 * v3005)
  t136 = concat(extract<63:8>(v7559), 0x0)
  t137 = (v7723 * v7033)
  t138 = (v7729 - v7725)
  t139 = (v7715 - v7725)
  t140 = (v7822 * v7824)
  t141 = (v7854 + v5348)
  t142 = (v7878 * v7880)
  t143 = (v7936 * v7824)
  t144 = (v7942 * v7950)
  t145 = (v7977 * v7950)
  t146 = (v7864 * v7950)
  t147 = (v8006 * v7950)
  t148 = (v8225 * v7204)
  t149 = (v8231 + v8227)
  t150 = (v8233 * v3033)
  t151 = (v8258 - v7952)
  t152 = (v8268 - v7952)
  t153 = -(v7985)
  t154 = (v7888 - v8408)
  t155 = -(v8014)
  t156 = (v8440 + v8432)
  t157 = (v8498 + v8490)
  t158 = (v8520 + v8512)
  t159 = (v8544 + v8536)
  t160 = (v8567 * v8578)
  t161 = (v8676 - v8678)
  t162 = (v8688 + v8680)
  t163 = (v8710 - v8702)
  t164 = (v8702 + v2941)
  t165 = (v8732 + v8724)
  t166 = (v8769 + v8761)
  t167 = (v8785 + v8014)
  t168 = (v8833 + v6803)
  t169 = (v8849 + v8841)
  t170 = (v9025 * v9023)
  t171 = (v9031 >> 0x20)
  t172 = (v9040 >> 0x3c)
  t173 = (v9033 >> (zext<64>(extract<7:0>(v9042)) & 0x3f))
  t174 = (v9049 ^ v9027)
  t175 = (v9058 * v9023)
  t176 = (v9065 ^ v9019)
  t177 = (v9021 << 0x30)
  t178 = (v9076 | v8915)
  t179 = (v9090 * v9069)
  t180 = -(v9092)
  t181 = (v9108 * v9069)
  t182 = (v9114 ^ v9019)
  t183 = (v9116 ^ v9110)
  t184 = (v9130 * v9069)
  t185 = (v9136 - v9132)
  t186 = extract<63:56>(v2048)
  t187 = extract<55:48>(v2048)
  t188 = extract<47:40>(v2048)
  t189 = extract<39:32>(v2048)
  t190 = extract<31:24>(v2048)
  t191 = extract<23:16>(v2048)
  t192 = extract<15:8>(v2048)
  t193 = extract<63:56>(v2050)
  t194 = extract<55:48>(v2050)
  t195 = extract<47:40>(v2050)
  t196 = extract<39:32>(v2050)
  t197 = extract<31:24>(v2050)
  t198 = extract<23:16>(v2050)
  t199 = extract<15:8>(v2050)
  t200 = extract<63:56>(v2054)
  t201 = extract<55:48>(v2054)
  t202 = extract<47:40>(v2054)
  t203 = extract<39:32>(v2054)
  t204 = extract<31:24>(v2054)
  t205 = extract<23:16>(v2054)
  t206 = extract<15:8>(v2054)
  t207 = extract<63:56>(v2058)
  t208 = extract<55:48>(v2058)
  t209 = extract<47:40>(v2058)
  t210 = extract<39:32>(v2058)
  t211 = extract<31:24>(v2058)
  t212 = extract<23:16>(v2058)
  t213 = extract<15:8>(v2058)
  t214 = extract<63:56>(v2056)
  t215 = extract<55:48>(v2056)
  t216 = extract<47:40>(v2056)
  t217 = extract<39:32>(v2056)
  t218 = extract<31:24>(v2056)
  t219 = extract<23:16>(v2056)
  t220 = extract<15:8>(v2056)
  t221 = extract<63:56>(v2051)
  t222 = extract<55:48>(v2051)
  t223 = extract<47:40>(v2051)
  t224 = extract<39:32>(v2051)
  t225 = extract<31:24>(v2051)
  t226 = extract<23:16>(v2051)
  t227 = extract<15:8>(v2051)
  t228 = extract<63:56>(v2053)
  t229 = extract<55:48>(v2053)
  t230 = extract<47:40>(v2053)
  t231 = extract<39:32>(v2053)
  t232 = extract<31:24>(v2053)
  t233 = extract<23:16>(v2053)
  t234 = extract<15:8>(v2053)
  t235 = extract<63:56>(v2055)
  t236 = extract<55:48>(v2055)
  t237 = extract<47:40>(v2055)
  t238 = extract<39:32>(v2055)
  t239 = extract<31:24>(v2055)
  t240 = extract<23:16>(v2055)
  t241 = extract<15:8>(v2055)
  t242 = extract<63:56>(v2057)
  t243 = extract<55:48>(v2057)
  t244 = extract<47:40>(v2057)
  t245 = extract<39:32>(v2057)
  t246 = extract<31:24>(v2057)
  t247 = extract<23:16>(v2057)
  t248 = extract<15:8>(v2057)
  t249 = extract<63:56>(v2403)
  t250 = extract<55:48>(v2403)
  t251 = extract<47:40>(v2403)
  t252 = extract<39:32>(v2403)
  t253 = extract<31:24>(v2403)
  t254 = extract<23:16>(v2403)
  t255 = extract<15:8>(v2403)
  t256 = extract<63:56>(v2059)
  t257 = extract<55:48>(v2059)
  t258 = extract<47:40>(v2059)
  t259 = extract<39:32>(v2059)
  t260 = extract<31:24>(v2059)
  t261 = extract<23:16>(v2059)
  t262 = extract<15:8>(v2059)
  t263 = extract<63:56>(v2049)
  t264 = extract<55:48>(v2049)
  t265 = extract<47:40>(v2049)
  t266 = extract<39:32>(v2049)
  t267 = extract<31:24>(v2049)
  t268 = extract<23:16>(v2049)
  t269 = extract<15:8>(v2049)
  t270 = extract<63:56>(v2966)
  t271 = extract<55:48>(v2966)
  t272 = extract<47:40>(v2966)
  t273 = extract<39:32>(v2966)
  t274 = extract<31:24>(v2966)
  t275 = extract<23:16>(v2966)
  t276 = extract<15:8>(v2966)
  t277 = extract<63:56>(v2979)
  t278 = extract<55:48>(v2979)
  t279 = extract<47:40>(v2979)
  t280 = extract<39:32>(v2979)
  t281 = extract<31:24>(v2979)
  t282 = extract<23:16>(v2979)
  t283 = extract<15:8>(v2979)
  t284 = extract<63:56>(v3005)
  t285 = extract<55:48>(v3005)
  t286 = extract<47:40>(v3005)
  t287 = extract<39:32>(v3005)
  t288 = extract<31:24>(v3005)
  t289 = extract<23:16>(v3005)
  t290 = extract<15:8>(v3005)
  t291 = extract<63:56>(v3020)
  t292 = extract<55:48>(v3020)
  t293 = extract<47:40>(v3020)
  t294 = extract<39:32>(v3020)
  t295 = extract<31:24>(v3020)
  t296 = extract<23:16>(v3020)
  t297 = extract<15:8>(v3020)
  t298 = extract<63:56>(v3033)
  t299 = extract<55:48>(v3033)
  t300 = extract<47:40>(v3033)
  t301 = extract<39:32>(v3033)
  t302 = extract<31:24>(v3033)
  t303 = extract<23:16>(v3033)
  t304 = extract<15:8>(v3033)
  t305 = extract<63:56>(v3046)
  t306 = extract<55:48>(v3046)
  t307 = extract<47:40>(v3046)
  t308 = extract<39:32>(v3046)
  t309 = extract<31:24>(v3046)
  t310 = extract<23:16>(v3046)
  t311 = extract<15:8>(v3046)
  t312 = extract<63:56>(v3059)
  t313 = extract<55:48>(v3059)
  t314 = extract<47:40>(v3059)
  t315 = extract<39:32>(v3059)
  t316 = extract<31:24>(v3059)
  t317 = extract<23:16>(v3059)
  t318 = extract<15:8>(v3059)
  t319 = extract<63:56>(v3072)
  t320 = extract<55:48>(v3072)
  t321 = extract<47:40>(v3072)
  t322 = extract<39:32>(v3072)
  t323 = extract<31:24>(v3072)
  t324 = extract<23:16>(v3072)
  t325 = extract<15:8>(v3072)
  t326 = extract<31:0>(v5143)
  t327 = extract<31:0>(v5214)
  t328 = extract<31:0>(v5263)
  t329 = extract<63:56>(v5348)
  t330 = extract<55:48>(v5348)
  t331 = extract<47:40>(v5348)
  t332 = extract<39:32>(v5348)
  t333 = extract<31:24>(v5348)
  t334 = extract<23:16>(v5348)
  t335 = extract<15:8>(v5348)
  t336 = extract<31:0>(v5439)
  t337 = extract<31:0>(v5547)
  t338 = (v5586 - v5593)
  t339 = extract<31:0>(v5662)
  t340 = extract<31:0>(v5653)
  t341 = (extract<31:0>(v5632) & extract<31:0>(v5528))
  t342 = extract<63:56>(v5685)
  t343 = extract<55:48>(v5685)
  t344 = extract<47:40>(v5685)
  t345 = extract<39:32>(v5685)
  t346 = extract<31:24>(v5684)
  t347 = extract<23:16>(v5684)
  t348 = extract<15:8>(v5684)
  t349 = extract<31:0>(v5724)
  t350 = extract<31:0>(v5801)
  t351 = extract<63:56>(v5866)
  t352 = extract<55:48>(v5866)
  t353 = extract<47:40>(v5866)
  t354 = extract<39:32>(v5866)
  t355 = extract<31:24>(v5866)
  t356 = extract<23:16>(v5866)
  t357 = extract<15:8>(v5866)
  t358 = extract<31:0>(v5951)
  t359 = (v6000 - v6007)
  t360 = extract<31:0>(v6045)
  t361 = extract<63:56>(v6105)
  t362 = extract<55:48>(v6105)
  t363 = extract<47:40>(v6105)
  t364 = extract<39:32>(v6105)
  t365 = extract<31:24>(v6105)
  t366 = extract<23:16>(v6105)
  t367 = extract<15:8>(v6105)
  t368 = extract<63:56>(v5903)
  t369 = extract<55:48>(v5903)
  t370 = extract<47:40>(v5903)
  t371 = extract<39:32>(v5903)
  t372 = extract<31:24>(v5903)
  t373 = extract<23:16>(v5903)
  t374 = extract<15:8>(v5903)
  t375 = extract<63:56>(v6803)
  t376 = extract<55:48>(v6803)
  t377 = extract<47:40>(v6803)
  t378 = extract<39:32>(v6803)
  t379 = extract<31:24>(v6803)
  t380 = extract<23:16>(v6803)
  t381 = extract<15:8>(v6803)
  t382 = extract<63:56>(v7033)
  t383 = extract<55:48>(v7033)
  t384 = extract<47:40>(v7033)
  t385 = extract<39:32>(v7033)
  t386 = extract<63:56>(v7135)
  t387 = extract<55:48>(v7135)
  t388 = extract<47:40>(v7135)
  t389 = extract<39:32>(v7135)
  t390 = extract<31:24>(v7135)
  t391 = extract<23:16>(v7135)
  t392 = extract<15:8>(v7135)
  t393 = extract<63:56>(v7204)
  t394 = extract<55:48>(v7204)
  t395 = extract<47:40>(v7204)
  t396 = extract<39:32>(v7204)
  t397 = extract<31:24>(v7204)
  t398 = extract<23:16>(v7204)
  t399 = extract<15:8>(v7204)
  t400 = extract<63:56>(v7238)
  t401 = extract<55:48>(v7238)
  t402 = extract<47:40>(v7238)
  t403 = extract<39:32>(v7238)
  t404 = extract<31:24>(v7238)
  t405 = extract<23:16>(v7238)
  t406 = extract<15:8>(v7238)
  t407 = extract<63:56>(v7535)
  t408 = extract<55:48>(v7535)
  t409 = extract<47:40>(v7535)
  t410 = extract<39:32>(v7535)
  t411 = extract<31:24>(v7535)
  t412 = extract<23:16>(v7535)
  t413 = extract<15:8>(v7535)
  t414 = extract<63:56>(v6997)
  t415 = extract<55:48>(v6997)
  t416 = extract<47:40>(v6997)
  t417 = extract<39:32>(v6997)
  t418 = extract<31:24>(v6997)
  t419 = extract<23:16>(v6997)
  t420 = extract<15:8>(v6997)
  t421 = extract<63:56>(v7559)
  t422 = extract<55:48>(v7559)
  t423 = extract<47:40>(v7559)
  t424 = extract<39:32>(v7559)
  t425 = extract<31:24>(v7559)
  t426 = extract<23:16>(v7559)
  t427 = extract<15:8>(v7559)
  t428 = extract<63:56>(v7574)
  t429 = extract<55:48>(v7574)
  t430 = extract<47:40>(v7574)
  t431 = extract<39:32>(v7574)
  t432 = extract<31:24>(v7574)
  t433 = extract<23:16>(v7574)
  t434 = extract<15:8>(v7574)
  t435 = extract<63:56>(v7787)
  t436 = extract<55:48>(v7787)
  t437 = extract<47:40>(v7787)
  t438 = extract<39:32>(v7787)
  t439 = extract<31:24>(v7787)
  t440 = extract<23:16>(v7787)
  t441 = extract<15:8>(v7787)
  t442 = extract<63:56>(v7989)
  t443 = extract<55:48>(v7989)
  t444 = extract<47:40>(v7989)
  t445 = extract<39:32>(v7989)
  t446 = extract<31:24>(v7989)
  t447 = extract<23:16>(v7989)
  t448 = extract<15:8>(v7989)
  t449 = extract<63:56>(v8014)
  t450 = extract<55:48>(v8014)
  t451 = extract<47:40>(v8014)
  t452 = extract<39:32>(v8014)
  t453 = extract<31:24>(v8014)
  t454 = extract<23:16>(v8014)
  t455 = extract<15:8>(v8014)
  t456 = extract<63:56>(v8241)
  t457 = extract<55:48>(v8241)
  t458 = extract<47:40>(v8241)
  t459 = extract<39:32>(v8241)
  t460 = extract<31:24>(v8241)
  t461 = extract<23:16>(v8241)
  t462 = extract<15:8>(v8241)
  t463 = extract<63:56>(v8350)
  t464 = extract<55:48>(v8350)
  t465 = extract<47:40>(v8350)
  t466 = extract<39:32>(v8350)
  t467 = extract<31:24>(v8350)
  t468 = extract<23:16>(v8350)
  t469 = extract<15:8>(v8350)
  t470 = extract<63:56>(v8381)
  t471 = extract<55:48>(v8381)
  t472 = extract<47:40>(v8381)
  t473 = extract<39:32>(v8381)
  t474 = extract<31:24>(v8381)
  t475 = extract<23:16>(v8381)
  t476 = extract<15:8>(v8381)
  t477 = extract<63:56>(v8590)
  t478 = extract<55:48>(v8590)
  t479 = extract<47:40>(v8590)
  t480 = extract<39:32>(v8590)
  t481 = extract<31:24>(v8590)
  t482 = extract<23:16>(v8590)
  t483 = extract<15:8>(v8590)
  t484 = extract<63:56>(v8657)
  t485 = extract<55:48>(v8657)
  t486 = extract<47:40>(v8657)
  t487 = extract<39:32>(v8657)
  t488 = extract<31:24>(v8657)
  t489 = extract<23:16>(v8657)
  t490 = extract<15:8>(v8657)
  t491 = extract<63:56>(v8742)
  t492 = extract<55:48>(v8742)
  t493 = extract<47:40>(v8742)
  t494 = extract<39:32>(v8742)
  t495 = extract<31:24>(v8742)
  t496 = extract<23:16>(v8742)
  t497 = extract<15:8>(v8742)
  t498 = extract<63:56>(v8897)
  t499 = extract<55:48>(v8897)
  t500 = extract<47:40>(v8897)
  t501 = extract<39:32>(v8897)
  t502 = extract<31:24>(v8897)
  t503 = extract<23:16>(v8897)
  t504 = extract<15:8>(v8897)
  t505 = extract<63:56>(v8905)
  t506 = extract<55:48>(v8905)
  t507 = extract<47:40>(v8905)
  t508 = extract<39:32>(v8905)
  t509 = extract<31:24>(v8905)
  t510 = extract<23:16>(v8905)
  t511 = extract<15:8>(v8905)
  t512 = extract<63:56>(v8937)
  t513 = extract<55:48>(v8937)
  t514 = extract<47:40>(v8937)
  t515 = extract<39:32>(v8937)
  t516 = extract<31:24>(v8937)
  t517 = extract<23:16>(v8937)
  t518 = extract<15:8>(v8937)
  t519 = extract<63:56>(v8935)
  t520 = extract<55:48>(v8935)
  t521 = extract<47:40>(v8935)
  t522 = extract<39:32>(v8935)
  t523 = extract<31:24>(v8935)
  t524 = extract<23:16>(v8935)
  t525 = extract<15:8>(v8935)
  t526 = extract<7:0>(v9083)
  t527 = (0x2 * extract<7:0>(v9083))
  t528 = (0x3 * extract<7:0>(v9083))
  t529 = (0x4 * extract<7:0>(v9083))
  t530 = (0x5 * extract<7:0>(v9083))
  t531 = (0x6 * extract<7:0>(v9083))
  t532 = (0x7 * extract<7:0>(v9083))
  t533 = (0x8 * extract<7:0>(v9083))
  t534 = (0x9 * extract<7:0>(v9083))
  t535 = (0xa * extract<7:0>(v9083))
  t536 = (0xb * extract<7:0>(v9083))
  t537 = (0xc * extract<7:0>(v9083))
  t538 = (0xd * extract<7:0>(v9083))
  t539 = (0xe * extract<7:0>(v9083))
  t540 = (0xf * extract<7:0>(v9083))
  t541 = (0x10 * extract<7:0>(v9083))
  t542 = (0x11 * extract<7:0>(v9083))
  t543 = (0x12 * extract<7:0>(v9083))
  t544 = (0x13 * extract<7:0>(v9083))
  t545 = (0x14 * extract<7:0>(v9083))
  t546 = (0x15 * extract<7:0>(v9083))
  t547 = (0x16 * extract<7:0>(v9083))
  t548 = (0x17 * extract<7:0>(v9083))
  t549 = (0x18 * extract<7:0>(v9083))
  t550 = (0x19 * extract<7:0>(v9083))
  t551 = (0x1a * extract<7:0>(v9083))
  t552 = (0x1b * extract<7:0>(v9083))
  t553 = (0x1c * extract<7:0>(v9083))
  t554 = (0x1d * extract<7:0>(v9083))
  t555 = (0x1e * extract<7:0>(v9083))
  t556 = (0x1f * extract<7:0>(v9083))
  t557 = (0x20 * extract<7:0>(v9083))
  t558 = (0x21 * extract<7:0>(v9083))
  t559 = (0x22 * extract<7:0>(v9083))
  t560 = (0x23 * extract<7:0>(v9083))
  t561 = (0x24 * extract<7:0>(v9083))
  t562 = (0x25 * extract<7:0>(v9083))
  t563 = (0x26 * extract<7:0>(v9083))
  t564 = (0x27 * extract<7:0>(v9083))
  t565 = (0x28 * extract<7:0>(v9083))
  t566 = (0x29 * extract<7:0>(v9083))
  t567 = (0x2a * extract<7:0>(v9083))
  t568 = (0x2b * extract<7:0>(v9083))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14000e895: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408ef882: mov rbp, rsp
    rbp = v2770;

    // 0x1408ef88c: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1408ef894: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1408ef8a3: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1408ef8c2: mov rdx, r13
    rdx = v2825;

    // 0x1408ef8d9: mov r14, rdx
    r14 = v2829;

    // 0x1408ef8e4: mov r11, rax
    r11 = v2818;

    // 0x1408ef916: sub r9, r10
    r9 = v2909;

    // 0x1408ef91c: add r8, r10
    r8 = v2925;

    // 0x1408ef91f: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1408ef92e: add r8, r9
    r8 = v2933;

    // 0x1408ef931: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1408ef93a: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1408ef94c: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1408ef958: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1408ef960: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1408ef96f: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1408ef97e: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1408ef98d: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1408ef99c: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1408ef9e9: sub r9, r10
    r9 = v3136;

    // 0x1408ef9ef: mov r14, rbx
    r14 = v2792;

    // 0x1408ef9f2: add r8, r10
    r8 = v3152;

    // 0x1408ef9fd: add r8, r9
    r8 = v3162;

    // 0x1408efa25: mov r8, r13
    r8 = v3217;

    // 0x1408efa49: mov rdi, r14
    rdi = v3160;

    // 0x1408efa4c: mov r8, r14
    r8 = v3160;

    // 0x1408efa60: mov r14, rdi
    r14 = v3273;

    // 0x1408efa6a: sub rbx, r10
    rbx = v3313;

    // 0x1408efaa4: sub rbx, r10
    rbx = v3379;

    // 0x1408efaa7: sub rbx, r11
    rbx = v3387;

    // 0x1408efaba: add r9, r10
    r9 = v3413;

    // 0x1408efabd: add r9, r11
    r9 = v3421;

    // 0x1408efac8: add r9, r14
    r9 = v3429;

    // 0x1408efafc: imul r9, rcx
    r9 = v3483;

    // 0x1408efb38: mov rax, qword ptr [rbp - 0x18]
    rax = v2829;

    // 0x1408efb50: mov r13, rsi
    r13 = v3462;

    // 0x1408efb53: xor r13, r12
    r13 = v3599;

    // 0x1408efb5a: mov rdx, r13
    rdx = v3610;

    // 0x1408efb6a: mov r14, r13
    r14 = v3610;

    // 0x1408efb95: mov r12, rsi
    r12 = v3462;

    // 0x1408efb98: xor r12, rax
    r12 = v3681;

    // 0x1408efb9f: mov rdx, r12
    rdx = v3692;

    // 0x1408efba6: mov r13, r12
    r13 = v3692;

    // 0x1408efbd4: mov rdx, rsi
    rdx = v3462;

    // 0x1408efbde: xor rdx, rax
    rdx = v3752;

    // 0x1408efbe5: mov r15, rdx
    r15 = v3774;

    // 0x1408efbec: mov r13, rdx
    r13 = v3774;

    // 0x1408efc28: mov r12, rsi
    r12 = v3462;

    // 0x1408efc2b: xor r12, r15
    r12 = v3854;

    // 0x1408efc32: mov rdx, r12
    rdx = v3865;

    // 0x1408efc39: mov r13, r12
    r13 = v3865;

    // 0x1408efc7f: mov r15, r10
    r15 = v3935;

    // 0x1408efc82: xor r15, rsi
    r15 = v3946;

    // 0x1408efc89: mov rdx, r15
    rdx = v3957;

    // 0x1408efc90: mov r13, r15
    r13 = v3957;

    // 0x1408efcaa: mov rdx, r10
    rdx = v3935;

    // 0x1408efcad: xor rdx, r15
    rdx = v3997;

    // 0x1408efcb4: mov rax, rdx
    rax = v4008;

    // 0x1408efcbb: mov r12, rdx
    r12 = v4008;

    // 0x1408efce0: mov rsi, r10
    rsi = v3935;

    // 0x1408efce3: xor rsi, rax
    rsi = v4063;

    // 0x1408efcea: mov rdx, rsi
    rdx = v4074;

    // 0x1408efcf1: mov r15, rsi
    r15 = v4074;

    // 0x1408efcfe: shr r15, cl
    r15 = v4095;

    // 0x1408efd40: xor r10, rax
    r10 = v4172;

    // 0x1408efd47: mov rdx, r10
    rdx = v4181;

    // 0x1408efd4e: mov rsi, r10
    rsi = v4181;

    // 0x1408efd85: mov rcx, rax
    rcx = v4262;

    // 0x1408efd88: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3273;

    // 0x1408efd8f: mov rsi, qword ptr [rbp - 8]
    rsi = v3522;

    // 0x1408efd96: sub r11, rdi
    r11 = v4283;

    // 0x1408efdaa: mov r10, rcx
    r10 = v4269;

    // 0x1408efdb1: add rax, r8
    rax = v4301;

    // 0x1408efdbe: mov r11, qword ptr [rbp - 0x40]
    r11 = v2807;

    // 0x1408efdc8: mov r9, qword ptr [rbp - 0x10]
    r9 = v2897;

    // 0x1408efdd3: mov r8, rsi
    r8 = v4281;

    // 0x1408efdd6: sub rcx, rdi
    rcx = v4359;

    // 0x1408efdd9: sub rcx, rax
    rcx = v4369;

    // 0x1408efdf0: add r8, rdi
    r8 = v4395;

    // 0x1408efdf3: add r8, rax
    r8 = v4403;

    // 0x1408efdf6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3360;

    // 0x1408efdfe: add r8, rdx
    r8 = v4411;

    // 0x1408efe12: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2829;

    // 0x1408efe16: mov rcx, rdx
    rcx = v4453;

    // 0x1408efe39: mov r8, rdx
    r8 = v4484;

    // 0x1408efe4e: add rdi, rax
    rdi = v4446;

    // 0x1408efe65: add rax, rdx
    rax = v4526;

    // 0x1408efe7c: sub rcx, rax
    rcx = v4559;

    // 0x1408efe90: add rdi, rax
    rdi = v4585;

    // 0x1408efe97: add rdi, rdx
    rdi = v4593;

    // 0x1408efed0: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2794;

    // 0x1408efed7: mov r12, rbx
    r12 = v4662;

    // 0x1408efedd: mov r13, rbx
    r13 = v4662;

    // 0x1408efeee: mov rax, r11
    rax = v4689;

    // 0x1408efefc: mov r14, r8
    r14 = v4702;

    // 0x1408eff0e: add r14, rdx
    r14 = v4715;

    // 0x1408eff11: mov rdx, r14
    rdx = v4730;

    // 0x1408eff14: add r14, rax
    r14 = v4695;

    // 0x1408eff31: mov rsi, r14
    rsi = v4740;

    // 0x1408eff37: mov r10, r14
    r10 = v4740;

    // 0x1408eff3a: add r14, rax
    r14 = v4764;

    // 0x1408eff3d: add rsi, rsi
    rsi = v4768;

    // 0x1408eff40: mov r15, r14
    r15 = v4777;

    // 0x1408eff43: sub r14, rsi
    r14 = v4777;

    // 0x1408eff92: mov r11, rdi
    r11 = v4757;

    // 0x1408effc2: mov rax, r11
    rax = v4914;

    // 0x1408effe3: add rcx, r9
    rcx = v5057;

    // 0x1408f0008: add rax, rdx
    rax = v5093;

    // 0x1408f001c: mov r15, qword ptr [rbp - 0x98]
    r15 = v3059;

    // 0x1408f0023: mov rax, r15
    rax = v5126;

    // 0x1408f0026: xor rax, r8
    rax = t1;

    // 0x1408f0029: imul rax, r8
    rax = t2;

    // 0x1408f002d: mov rsi, rax
    rsi = v5137;

    // 0x1408f0030: shr rsi, 0x3c
    rsi = t3;

    // 0x1408f0034: mov r14, qword ptr [rbp - 0x40]
    r14 = v2807;

    // 0x1408f0041: mov r10, rax
    r10 = v5137;

    // 0x1408f0046: shr r10, cl
    r10 = t4;

    // 0x1408f0049: mov ecx, esi
    rcx = t5;

    // 0x1408f004b: shr r10, cl
    r10 = t6;

    // 0x1408f004e: xor r10, rax
    r10 = t7;

    // 0x1408f005b: mov rdi, r15
    rdi = v5126;

    // 0x1408f005e: xor rdi, rax
    rdi = t8;

    // 0x1408f0061: imul rdi, rax
    rdi = t9;

    // 0x1408f0065: mov rsi, rdi
    rsi = v5208;

    // 0x1408f0068: shr rsi, 0x3c
    rsi = t10;

    // 0x1408f006c: mov rbx, rdi
    rbx = v5208;

    // 0x1408f0071: shr rbx, cl
    rbx = t11;

    // 0x1408f0074: mov ecx, esi
    rcx = t12;

    // 0x1408f0076: shr rbx, cl
    rbx = t13;

    // 0x1408f0079: imul r10, r8
    r10 = t14;

    // 0x1408f0087: mov r11, r15
    r11 = v5126;

    // 0x1408f008a: xor r11, r9
    r11 = t15;

    // 0x1408f008d: imul r11, r9
    r11 = t16;

    // 0x1408f0091: mov rsi, r11
    rsi = v5257;

    // 0x1408f0094: shr rsi, 0x3c
    rsi = t17;

    // 0x1408f0098: mov r8, r11
    r8 = v5257;

    // 0x1408f009d: shr r8, cl
    r8 = t18;

    // 0x1408f00a0: mov ecx, esi
    rcx = t19;

    // 0x1408f00a2: shr r8, cl
    r8 = t20;

    // 0x1408f00a5: xor rbx, rdi
    rbx = t21;

    // 0x1408f00a8: imul rbx, rax
    rbx = t22;

    // 0x1408f00ac: xor r8, r11
    r8 = t23;

    // 0x1408f00af: imul r8, r9
    r8 = t24;

    // 0x1408f00c5: mov r12, qword ptr [rbp - 0x20]
    r12 = v2866;

    // 0x1408f00e2: xor rbx, r10
    rbx = t25;

    // 0x1408f00f6: add rax, r12
    rax = v5366;

    // 0x1408f00f9: add rax, rbx
    rax = t26;

    // 0x1408f00fc: mov rdi, rax
    rdi = v5376;

    // 0x1408f00ff: xor r8, r10
    r8 = t27;

    // 0x1408f010e: xor rax, r8
    rax = t28;

    // 0x1408f0111: setne cl
    rcx = t29;

    // 0x1408f0122: mov r9, r15
    r9 = v5126;

    // 0x1408f0125: xor r9, r8
    r9 = t30;

    // 0x1408f0128: imul r9, r8
    r9 = t31;

    // 0x1408f012c: mov rsi, r9
    rsi = v5433;

    // 0x1408f012f: shr rsi, 0x3c
    rsi = t32;

    // 0x1408f0133: mov r11, r9
    r11 = v5433;

    // 0x1408f0138: shr r11, cl
    r11 = t33;

    // 0x1408f013b: mov ecx, esi
    rcx = t34;

    // 0x1408f013d: shr r11, cl
    r11 = t35;

    // 0x1408f0140: xor r11, r9
    r11 = t36;

    // 0x1408f0143: imul r11, r8
    r11 = t37;

    // 0x1408f0147: xor r11, r10
    r11 = t38;

    // 0x1408f0156: xor rcx, r11
    rcx = t39;

    // 0x1408f0159: setne sil
    rsi = t40;

    // 0x1408f0164: or rcx, rax
    rcx = t41;

    // 0x1408f0167: sete r11b
    r11 = t42;

    // 0x1408f0175: mov r8, r15
    r8 = v5126;

    // 0x1408f0178: xor r8, rax
    r8 = t43;

    // 0x1408f017b: imul r8, rax
    r8 = t44;

    // 0x1408f017f: mov rsi, r8
    rsi = v5541;

    // 0x1408f0182: shr rsi, 0x3c
    rsi = t45;

    // 0x1408f0186: mov r9, r8
    r9 = v5541;

    // 0x1408f018b: shr r9, cl
    r9 = t46;

    // 0x1408f018e: mov ecx, esi
    rcx = t47;

    // 0x1408f0190: shr r9, cl
    r9 = t48;

    // 0x1408f0193: xor r9, r8
    r9 = t49;

    // 0x1408f0196: imul r9, rax
    r9 = t50;

    // 0x1408f019a: xor r9, r10
    r9 = t51;

    // 0x1408f01ae: setne dl
    rdx = t52;

    // 0x1408f01b8: sete cl
    rcx = t53;

    // 0x1408f01bb: mov r9, rcx
    r9 = v5630;

    // 0x1408f01c8: mov r10, r15
    r10 = v5126;

    // 0x1408f01cb: mov r8, r15
    r8 = v5126;

    // 0x1408f01ce: xor r8, rax
    r8 = t54;

    // 0x1408f01d1: imul r8, rax
    r8 = t55;

    // 0x1408f01d5: mov rdx, r8
    rdx = v5647;

    // 0x1408f01d8: shr rdx, 0x3c
    rdx = t56;

    // 0x1408f01dc: mov rsi, r8
    rsi = v5647;

    // 0x1408f01df: mov r15b, byte ptr [rbp - 0x60]
    r15 = t57;

    // 0x1408f01e3: mov ecx, r15d
    rcx = t58;

    // 0x1408f01e6: shr rsi, cl
    rsi = t59;

    // 0x1408f01e9: mov ecx, edx
    rcx = t60;

    // 0x1408f01eb: shr rsi, cl
    rsi = t61;

    // 0x1408f01ee: and r9d, r11d
    r9 = t62;

    // 0x1408f01f1: mov r13, r9
    r13 = v5685;

    // 0x1408f0202: mov r11, r10
    r11 = v5636;

    // 0x1408f0205: mov rbx, r10
    rbx = v5636;

    // 0x1408f0208: xor r11, r9
    r11 = t63;

    // 0x1408f020b: imul r11, r9
    r11 = t64;

    // 0x1408f020f: mov rdx, r11
    rdx = v5718;

    // 0x1408f0212: shr rdx, 0x3c
    rdx = t65;

    // 0x1408f0216: mov r10, r11
    r10 = v5718;

    // 0x1408f0219: mov ecx, r15d
    rcx = t66;

    // 0x1408f021c: shr r10, cl
    r10 = t67;

    // 0x1408f021f: mov ecx, edx
    rcx = t68;

    // 0x1408f0221: shr r10, cl
    r10 = t69;

    // 0x1408f0224: xor rsi, r8
    rsi = t70;

    // 0x1408f0227: imul rsi, rax
    rsi = t71;

    // 0x1408f022b: xor r10, r11
    r10 = t72;

    // 0x1408f022e: imul r10, r9
    r10 = t73;

    // 0x1408f0232: xor rsi, r10
    rsi = t74;

    // 0x1408f023f: mov r11, rbx
    r11 = v5709;

    // 0x1408f0242: mov r8, rbx
    r8 = v5709;

    // 0x1408f0245: xor r8, rax
    r8 = t75;

    // 0x1408f0248: imul r8, rax
    r8 = t76;

    // 0x1408f024c: mov rdx, r8
    rdx = v5795;

    // 0x1408f024f: shr rdx, 0x3c
    rdx = t77;

    // 0x1408f0253: mov r9, r8
    r9 = v5795;

    // 0x1408f0256: mov ecx, r15d
    rcx = t78;

    // 0x1408f0259: shr r9, cl
    r9 = t79;

    // 0x1408f025c: mov ecx, edx
    rcx = t80;

    // 0x1408f025e: shr r9, cl
    r9 = t81;

    // 0x1408f026b: xor rcx, rsi
    rcx = t82;

    // 0x1408f026e: xor r9, r8
    r9 = t83;

    // 0x1408f0271: imul r9, rax
    r9 = t84;

    // 0x1408f0275: xor r9, r10
    r9 = t85;

    // 0x1408f0282: xor rax, r9
    rax = t86;

    // 0x1408f0285: imul rdi, r13
    rdi = t87;

    // 0x1408f0293: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2897;

    // 0x1408f02a0: sub r12, rdi
    r12 = t88;

    // 0x1408f02ad: add rdi, r12
    rdi = t89;

    // 0x1408f02b4: or rax, rcx
    rax = t90;

    // 0x1408f02b7: sete bl
    rbx = t91;

    // 0x1408f02c4: mov r8, r11
    r8 = v5784;

    // 0x1408f02c7: xor r8, rax
    r8 = t92;

    // 0x1408f02ca: imul r8, rax
    r8 = t93;

    // 0x1408f02ce: mov rdx, r8
    rdx = v5945;

    // 0x1408f02d1: shr rdx, 0x3c
    rdx = t94;

    // 0x1408f02d5: mov r9, r8
    r9 = v5945;

    // 0x1408f02d8: mov ecx, r15d
    rcx = t95;

    // 0x1408f02db: shr r9, cl
    r9 = t96;

    // 0x1408f02de: mov ecx, edx
    rcx = t97;

    // 0x1408f02e0: shr r9, cl
    r9 = t98;

    // 0x1408f02e3: xor r9, r8
    r9 = t99;

    // 0x1408f02e6: imul r9, rax
    r9 = t100;

    // 0x1408f02ee: xor r9, r10
    r9 = t101;

    // 0x1408f0300: sete dl
    rdx = t102;

    // 0x1408f0303: mov rbx, rdx
    rbx = v6024;

    // 0x1408f0310: mov r9, r11
    r9 = v5784;

    // 0x1408f0313: xor r9, r8
    r9 = t103;

    // 0x1408f0316: imul r9, r8
    r9 = t104;

    // 0x1408f031a: mov rdx, r9
    rdx = v6039;

    // 0x1408f031d: shr rdx, 0x3c
    rdx = t105;

    // 0x1408f0321: mov r11, r9
    r11 = v6039;

    // 0x1408f0324: mov ecx, r15d
    rcx = t106;

    // 0x1408f0327: shr r11, cl
    r11 = t107;

    // 0x1408f032a: mov ecx, edx
    rcx = t108;

    // 0x1408f032c: shr r11, cl
    r11 = t109;

    // 0x1408f0338: xor r11, r9
    r11 = t110;

    // 0x1408f033b: imul r11, r8
    r11 = t111;

    // 0x1408f033f: xor r11, r10
    r11 = t112;

    // 0x1408f0350: lea rax, [r12 + r11]
    rax = t113;

    // 0x1408f035b: sub rax, rdi
    rax = v6134;

    // 0x1408f0368: add r10, rax
    r10 = t114;

    // 0x1408f036b: mov rax, qword ptr [rbp - 0x70]
    rax = v4269;

    // 0x1408f0381: mov rbx, r12
    rbx = v5903;

    // 0x1408f0384: sub rbx, rcx
    rbx = v6202;

    // 0x1408f0391: add r13, rbx
    r13 = t115;

    // 0x1408f0398: sub rbx, r13
    rbx = v6204;

    // 0x1408f03a5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2794;

    // 0x1408f03ac: mov r15, rsi
    r15 = v6236;

    // 0x1408f03af: xor r15, r12
    r15 = v6234;

    // 0x1408f03b6: mov rdx, r15
    rdx = v6247;

    // 0x1408f03c0: mov rdi, r14
    rdi = v5150;

    // 0x1408f03c7: mov r14, r15
    r14 = v6247;

    // 0x1408f03de: add r11, rbx
    r11 = t116;

    // 0x1408f03eb: mov rdx, rsi
    rdx = v6236;

    // 0x1408f03ee: xor rdx, rbx
    rdx = v6309;

    // 0x1408f03f5: mov r9, rdx
    r9 = v6320;

    // 0x1408f03fc: mov r8, rdx
    r8 = v6320;

    // 0x1408f040a: xor r14, r15
    r14 = v6247;

    // 0x1408f0411: xor r8, rdx
    r8 = v6320;

    // 0x1408f0425: mov r9, rsi
    r9 = v6236;

    // 0x1408f0428: mov r12, rsi
    r12 = v6236;

    // 0x1408f042b: xor r9, r15
    r9 = v6382;

    // 0x1408f0432: mov rdx, r9
    rdx = v6395;

    // 0x1408f0439: mov rbx, r9
    rbx = v6395;

    // 0x1408f046c: mov r15, qword ptr [rbp - 0x30]
    r15 = v3360;

    // 0x1408f0491: mov r8, r12
    r8 = v6386;

    // 0x1408f0494: xor r8, rsi
    r8 = v6501;

    // 0x1408f049b: mov rdx, r8
    rdx = v6512;

    // 0x1408f04a2: mov r9, r8
    r9 = v6512;

    // 0x1408f04b2: xor r9, r8
    r9 = v6512;

    // 0x1408f04d3: mov rdx, qword ptr [rbp - 8]
    rdx = v4425;

    // 0x1408f04e8: mov r9, rdx
    r9 = v6592;

    // 0x1408f04f5: mov r8, r12
    r8 = v6386;

    // 0x1408f04f8: xor r8, rsi
    r8 = v6601;

    // 0x1408f04ff: mov rdx, r8
    rdx = v6612;

    // 0x1408f0506: mov rbx, r8
    rbx = v6612;

    // 0x1408f051d: add rbx, qword ptr [rbp - 0xe8]
    rbx = t117;

    // 0x1408f0524: sub rbx, qword ptr [rbp - 0xf0]
    rbx = v6663;

    // 0x1408f052b: sub rbx, r10
    rbx = v6671;

    // 0x1408f052e: sub rbx, r13
    rbx = v6679;

    // 0x1408f0531: sub rbx, r11
    rbx = v6687;

    // 0x1408f053e: add rdx, rbx
    rdx = t118;

    // 0x1408f0541: mov rax, qword ptr [rbp - 0x100]
    rax = v5327;

    // 0x1408f0548: add rax, qword ptr [rbp - 0xe0]
    rax = v2941;

    // 0x1408f054f: add rax, qword ptr [rbp - 0xf8]
    rax = t119;

    // 0x1408f0556: add rax, qword ptr [rbp - 0x10]
    rax = v6723;

    // 0x1408f055a: add rax, r13
    rax = v6731;

    // 0x1408f055d: add rax, r11
    rax = v6739;

    // 0x1408f0560: mov rcx, rax
    rcx = v6747;

    // 0x1408f056d: add rax, rcx
    rax = t120;

    // 0x1408f0570: mov rsi, rax
    rsi = v6759;

    // 0x1408f057b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3462;

    // 0x1408f0582: mov rax, r8
    rax = v6786;

    // 0x1408f0588: mov rdi, r9
    rdi = v6599;

    // 0x1408f058f: add rsi, rdx
    rsi = v6767;

    // 0x1408f0596: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2966;

    // 0x1408f059a: sub rdx, rax
    rdx = v6822;

    // 0x1408f059d: mov r10, qword ptr [rbp - 0x68]
    r10 = v5685;

    // 0x1408f05a1: mov rcx, r10
    rcx = v6832;

    // 0x1408f05a4: mov r9, qword ptr [rbp - 0x20]
    r9 = v2866;

    // 0x1408f05a8: or rcx, r9
    rcx = v6834;

    // 0x1408f05ab: imul rcx, rdx
    rcx = t121;

    // 0x1408f05af: add rax, rcx
    rax = v6845;

    // 0x1408f05b2: mov r14, r15
    r14 = v6584;

    // 0x1408f05b9: mov rsi, r15
    rsi = v6584;

    // 0x1408f05bc: sub rsi, rax
    rsi = t122;

    // 0x1408f05bf: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5885;

    // 0x1408f05ca: add rcx, rsi
    rcx = v6845;

    // 0x1408f05cd: sub rdx, rcx
    rdx = t123;

    // 0x1408f05d0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3059;

    // 0x1408f05d7: sub rcx, rax
    rcx = t124;

    // 0x1408f05da: sub rcx, rsi
    rcx = v6904;

    // 0x1408f05dd: add rsi, rax
    rsi = v6849;

    // 0x1408f05e0: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6167;

    // 0x1408f05e4: or rbx, qword ptr [rbp - 0x18]
    rbx = v6076;

    // 0x1408f05e8: mov rax, rbx
    rax = v6930;

    // 0x1408f05ef: sub rcx, rax
    rcx = v6912;

    // 0x1408f05f2: sub rdx, rax
    rdx = v6894;

    // 0x1408f05f5: add rsi, rax
    rsi = v6920;

    // 0x1408f05f8: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6475;

    // 0x1408f0603: mov rax, rdx
    rax = v6951;

    // 0x1408f0606: sub rax, rcx
    rax = v6973;

    // 0x1408f0609: add rsi, rcx
    rsi = v6959;

    // 0x1408f0610: mov r15, rdi
    r15 = v6797;

    // 0x1408f0613: add rsi, rax
    rsi = v6983;

    // 0x1408f0616: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3033;

    // 0x1408f061d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2979;

    // 0x1408f0621: sub rdi, rdx
    rdi = t125;

    // 0x1408f0624: mov rax, r11
    rax = v6880;

    // 0x1408f0627: or rax, r9
    rax = v6836;

    // 0x1408f062a: or rax, r10
    rax = v6832;

    // 0x1408f062d: or rax, rbx
    rax = v7026;

    // 0x1408f0638: imul rax, rdi
    rax = t126;

    // 0x1408f063c: mov rcx, r14
    rcx = v6857;

    // 0x1408f063f: sub rcx, rdx
    rcx = t127;

    // 0x1408f0642: sub rcx, rax
    rcx = t128;

    // 0x1408f0645: sub rdi, rax
    rdi = t129;

    // 0x1408f0648: add rax, rdx
    rax = t130;

    // 0x1408f064f: add rax, rcx
    rax = v7092;

    // 0x1408f0652: sub rdi, rcx
    rdi = v7084;

    // 0x1408f065d: add rdi, rax
    rdi = v7104;

    // 0x1408f0664: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5409;

    // 0x1408f0668: or rcx, r12
    rcx = v7154;

    // 0x1408f066b: or rcx, qword ptr [rbp - 0x78]
    rcx = t131;

    // 0x1408f066f: or rcx, qword ptr [rbp - 0x108]
    rcx = t132;

    // 0x1408f0676: mov rax, rbx
    rax = v6930;

    // 0x1408f0679: or rax, r11
    rax = v6880;

    // 0x1408f0680: or rcx, r15
    rcx = v7170;

    // 0x1408f0683: or rcx, rax
    rcx = v7197;

    // 0x1408f0694: imul rax, rcx
    rax = t133;

    // 0x1408f06a2: add rcx, rax
    rcx = t134;

    // 0x1408f06a5: imul rcx, qword ptr [rbp - 0x80]
    rcx = t135;

    // 0x1408f06ae: mov rcx, r8
    rcx = v6786;

    // 0x1408f06b3: mov r9, qword ptr [rbp - 0x38]
    r9 = v2992;

    // 0x1408f06cb: mov r10, r9
    r10 = v7257;

    // 0x1408f06d7: mov rax, r8
    rax = v6786;

    // 0x1408f06da: mov r9, r8
    r9 = v6786;

    // 0x1408f06e1: mov r14, r10
    r14 = v7282;

    // 0x1408f071b: or rdi, r13
    rdi = v7417;

    // 0x1408f071e: mov r13, r9
    r13 = v7307;

    // 0x1408f0744: mov r10, qword ptr [rbp - 0x120]
    r10 = v4605;

    // 0x1408f074b: mov r9, qword ptr [rbp - 0x110]
    r9 = v5105;

    // 0x1408f0768: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2673;

    // 0x1408f076f: mov rax, qword ptr [rbp - 0x30]
    rax = v6803;

    // 0x1408f077a: mov rax, qword ptr [rbp - 0x50]
    rax = v7135;

    // 0x1408f0782: seta al
    rax = t136;

    // 0x1408f0785: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7238;

    // 0x1408f07c8: or rax, rcx
    rax = v7669;

    // 0x1408f07ea: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3020;

    // 0x1408f07f1: sub rsi, rax
    rsi = v7713;

    // 0x1408f07f4: mov rcx, rsi
    rcx = v7715;

    // 0x1408f07f7: imul rcx, qword ptr [rbp - 0x10]
    rcx = t137;

    // 0x1408f07fc: sub rdx, rax
    rdx = v7694;

    // 0x1408f07ff: add rax, rcx
    rax = v7725;

    // 0x1408f0802: sub rdx, rcx
    rdx = t138;

    // 0x1408f0805: sub rsi, rcx
    rsi = t139;

    // 0x1408f0808: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6475;

    // 0x1408f0813: add rax, rdx
    rax = v7737;

    // 0x1408f0816: sub rsi, rdx
    rsi = v7753;

    // 0x1408f081e: add rsi, rax
    rsi = v7767;

    // 0x1408f083e: mov rax, qword ptr [rbp - 0xd8]
    rax = v3046;

    // 0x1408f0845: imul r11, rax
    r11 = t140;

    // 0x1408f0849: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3195;

    // 0x1408f0850: sub r11, rcx
    r11 = v7826;

    // 0x1408f0853: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2866;

    // 0x1408f085b: add r11, rcx
    r11 = v7830;

    // 0x1408f0868: add rcx, qword ptr [rbp - 0x128]
    rcx = t141;

    // 0x1408f086f: mov r8, rcx
    r8 = v7856;

    // 0x1408f088e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3072;

    // 0x1408f0895: imul r14, rbx
    r14 = t142;

    // 0x1408f0899: mov r10, qword ptr [rbp - 8]
    r10 = v6584;

    // 0x1408f089d: sub rbx, r10
    rbx = v7880;

    // 0x1408f08a0: mov r12, rbx
    r12 = v7888;

    // 0x1408f08a3: mov rdx, rsi
    rdx = v7840;

    // 0x1408f08ce: imul r13, rax
    r13 = t143;

    // 0x1408f08d2: sub r13, r11
    r13 = v7938;

    // 0x1408f08d5: mov rax, qword ptr [rbp - 0x68]
    rax = v5685;

    // 0x1408f08d9: imul r13, rax
    r13 = t144;

    // 0x1408f08dd: mov rcx, r10
    rcx = v7886;

    // 0x1408f08e0: add rcx, r12
    rcx = v7900;

    // 0x1408f08e7: sub r14, rcx
    r14 = v7882;

    // 0x1408f08ea: imul r14, rax
    r14 = t145;

    // 0x1408f08ee: imul r8, rax
    r8 = t146;

    // 0x1408f0903: add rcx, rdx
    rcx = v8004;

    // 0x1408f0906: imul rcx, rax
    rcx = t147;

    // 0x1408f090e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2794;

    // 0x1408f094e: mov r15, rdx
    r15 = v8043;

    // 0x1408f0951: sub r15, rsi
    r15 = v8062;

    // 0x1408f0954: add r15, r8
    r15 = v8055;

    // 0x1408f095c: add r15, r8
    r15 = v8080;

    // 0x1408f095f: add rcx, rsi
    rcx = v8029;

    // 0x1408f0962: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5885;

    // 0x1408f0971: sub rdx, r15
    rdx = v8043;

    // 0x1408f0974: mov r8, rdx
    r8 = v8108;

    // 0x1408f0977: sub r8, rsi
    r8 = v8116;

    // 0x1408f097a: add r8, qword ptr [rbp - 0x130]
    r8 = v5039;

    // 0x1408f0981: add r15, rcx
    r15 = v8090;

    // 0x1408f0984: add rax, rdx
    rax = v8108;

    // 0x1408f098c: sub r8, rax
    r8 = v8126;

    // 0x1408f098f: sub rdx, rax
    rdx = v8108;

    // 0x1408f0992: add r15, rax
    r15 = v8150;

    // 0x1408f0999: sub rdx, r8
    rdx = v8162;

    // 0x1408f099c: add r15, r8
    r15 = v8178;

    // 0x1408f099f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6995;

    // 0x1408f09a7: add r15, rdx
    r15 = v8200;

    // 0x1408f09aa: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2673;

    // 0x1408f09c2: imul rax, qword ptr [rbp - 0x48]
    rax = t148;

    // 0x1408f09d1: add rcx, rax
    rcx = t149;

    // 0x1408f09d4: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t150;

    // 0x1408f09e3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3046;

    // 0x1408f09ea: sub rcx, r11
    rcx = v8256;

    // 0x1408f09ed: mov r15, qword ptr [rbp - 0x50]
    r15 = v7694;

    // 0x1408f09f1: sub r15, r11
    r15 = v8266;

    // 0x1408f09f4: lea rax, [r11 + r13]
    rax = v7952;

    // 0x1408f09f8: sub rcx, r13
    rcx = t151;

    // 0x1408f09fb: sub r15, r13
    r15 = t152;

    // 0x1408f09fe: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7179;

    // 0x1408f0a06: add rax, rdx
    rax = v8276;

    // 0x1408f0a09: sub r15, rdx
    r15 = v8286;

    // 0x1408f0a0c: sub rcx, rdx
    rcx = v8278;

    // 0x1408f0a13: add rax, r15
    rax = v8300;

    // 0x1408f0a16: sub rcx, r15
    rcx = v8316;

    // 0x1408f0a1d: mov r11, rsi
    r11 = v8198;

    // 0x1408f0a20: add rcx, rax
    rcx = v8328;

    // 0x1408f0a2a: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3462;

    // 0x1408f0a31: mov rax, qword ptr [rbp - 8]
    rax = v7958;

    // 0x1408f0a35: sub r13, rax
    r13 = v8369;

    // 0x1408f0a38: add rax, r14
    rax = v7985;

    // 0x1408f0a3f: sub r13, r14
    r13 = t153;

    // 0x1408f0a42: add r14, r12
    r14 = v7985;

    // 0x1408f0a45: sub rbx, r14
    rbx = t154;

    // 0x1408f0a48: mov r14, r13
    r14 = v8400;

    // 0x1408f0a4f: mov r15, qword ptr [rbp - 0x20]
    r15 = v7921;

    // 0x1408f0a53: sub r15, qword ptr [rbp - 0x38]
    r15 = t155;

    // 0x1408f0a61: add rax, r15
    rax = t156;

    // 0x1408f0a68: sub rbx, r14
    rbx = v8416;

    // 0x1408f0a6b: mov r10, qword ptr [rbp - 0x58]
    r10 = v6930;

    // 0x1408f0a73: sub r13, r14
    r13 = v8400;

    // 0x1408f0a76: sub r13, r10
    r13 = v8468;

    // 0x1408f0a7d: mov r8, r9
    r8 = v7761;

    // 0x1408f0a80: sub r15, rax
    r15 = v8432;

    // 0x1408f0a8d: add rsi, r15
    rsi = t157;

    // 0x1408f0a95: sub r15, rsi
    r15 = v8490;

    // 0x1408f0aa2: add rdi, r15
    rdi = t158;

    // 0x1408f0aa5: mov r9, qword ptr [rbp - 0x70]
    r9 = v6167;

    // 0x1408f0aad: sub r15, rdi
    r15 = v8512;

    // 0x1408f0aba: add rdx, r15
    rdx = t159;

    // 0x1408f0abd: mov rcx, r8
    rcx = v8488;

    // 0x1408f0ac4: or rcx, r11
    rcx = v8348;

    // 0x1408f0ac7: or rcx, qword ptr [rbp - 0x10]
    rcx = v7033;

    // 0x1408f0acb: mov r8, qword ptr [rbp - 0x98]
    r8 = v3059;

    // 0x1408f0ad2: mov r12, qword ptr [rbp - 0x148]
    r12 = v3087;

    // 0x1408f0ad9: sub r8, r12
    r8 = v8574;

    // 0x1408f0adc: imul rcx, r8
    rcx = t160;

    // 0x1408f0ae0: add rcx, r12
    rcx = v8586;

    // 0x1408f0ae3: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x1408f0af2: mov rcx, qword ptr [rbp - 8]
    rcx = v8381;

    // 0x1408f0af6: add rcx, r14
    rcx = v8611;

    // 0x1408f0af9: add rcx, r10
    rcx = v8613;

    // 0x1408f0afc: sub rbx, r10
    rbx = v8454;

    // 0x1408f0aff: add rcx, r13
    rcx = v8621;

    // 0x1408f0b02: sub rbx, r13
    rbx = v8629;

    // 0x1408f0b09: add rbx, rcx
    rbx = v8637;

    // 0x1408f0b14: mov r8, qword ptr [rbp - 0x118]
    r8 = v6105;

    // 0x1408f0b1b: mov r10, qword ptr [rbp - 0x88]
    r10 = v7989;

    // 0x1408f0b22: sub r8, r10
    r8 = t161;

    // 0x1408f0b2f: add rcx, r8
    rcx = t162;

    // 0x1408f0b37: add rcx, r10
    rcx = v8678;

    // 0x1408f0b44: sub r8, rcx
    r8 = t163;

    // 0x1408f0b4b: add rcx, qword ptr [rbp - 0xe0]
    rcx = t164;

    // 0x1408f0b5c: add r9, rcx
    r9 = t165;

    // 0x1408f0b5f: add r9, r8
    r9 = v8734;

    // 0x1408f0b6a: sub r15, rdx
    r15 = v8536;

    // 0x1408f0b77: add rcx, r15
    rcx = t166;

    // 0x1408f0b7e: mov r8, qword ptr [rbp - 0x40]
    r8 = v7904;

    // 0x1408f0b82: add r8, qword ptr [rbp - 0xa8]
    r8 = v3018;

    // 0x1408f0b89: add r8, qword ptr [rbp - 0x38]
    r8 = t167;

    // 0x1408f0b8d: add r8, rax
    r8 = v8793;

    // 0x1408f0b90: add r8, rsi
    r8 = v8801;

    // 0x1408f0b93: add r8, rdi
    r8 = v8809;

    // 0x1408f0b96: add r8, rdx
    r8 = v8817;

    // 0x1408f0b99: add r8, rcx
    r8 = v8825;

    // 0x1408f0b9c: add r8, qword ptr [rbp - 0x30]
    r8 = t168;

    // 0x1408f0baa: add rax, r8
    rax = t169;

    // 0x1408f0bb4: pop rbp
    rbp = v2057;

    // 0x140397bab: mov rsp, r12
    rsp = v8598;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6997;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7559;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7574;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7787;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8204;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8241;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8350;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8590;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8657;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8891;

    // 0x14014ff7b: mov rax, rcx
    rax = v8885;

    // 0x14014ff88: mov r10, rsi
    r10 = v9019;

    // 0x14014ff8b: imul r10, r8
    r10 = t170;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9027;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t171;

    // 0x14014ff96: mov rcx, r10
    rcx = v9027;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t172;

    // 0x14014ff9d: shr rbx, cl
    rbx = t173;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8941;

    // 0x14014ffa3: xor rbx, r10
    rbx = t174;

    // 0x14014ffa6: imul rbx, r8
    rbx = t175;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t176;

    // 0x14014ffad: shl rax, 0x30
    rax = t177;

    // 0x14014ffb1: or rax, r9
    rax = t178;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t179;

    // 0x14014ffc9: neg rcx
    rcx = t180;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t181;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t182;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t183;

    // 0x14014fff8: imul rdx, rbx
    rdx = t184;

    // 0x140150003: sub r9, rdx
    r9 = t185;

    // 0x140150006: mov rdx, rax
    rdx = v9083;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t186;
    *(uint8_t*)0x7fff001fee4e = t187;
    *(uint8_t*)0x7fff001fee4d = t188;
    *(uint8_t*)0x7fff001fee4c = t189;
    *(uint8_t*)0x7fff001fee4b = t190;
    *(uint8_t*)0x7fff001fee4a = t191;
    *(uint8_t*)0x7fff001fee49 = t192;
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
    *(uint8_t*)0x7fff001fee77 = t193;
    *(uint8_t*)0x7fff001fee76 = t194;
    *(uint8_t*)0x7fff001fee75 = t195;
    *(uint8_t*)0x7fff001fee74 = t196;
    *(uint8_t*)0x7fff001fee73 = t197;
    *(uint8_t*)0x7fff001fee72 = t198;
    *(uint8_t*)0x7fff001fee71 = t199;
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
    *(uint8_t*)0x7fff001fee97 = t200;
    *(uint8_t*)0x7fff001fee96 = t201;
    *(uint8_t*)0x7fff001fee95 = t202;
    *(uint8_t*)0x7fff001fee94 = t203;
    *(uint8_t*)0x7fff001fee93 = t204;
    *(uint8_t*)0x7fff001fee92 = t205;
    *(uint8_t*)0x7fff001fee91 = t206;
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
    *(uint8_t*)0x7fff001feecf = t207;
    *(uint8_t*)0x7fff001feece = t208;
    *(uint8_t*)0x7fff001feecd = t209;
    *(uint8_t*)0x7fff001feecc = t210;
    *(uint8_t*)0x7fff001feecb = t211;
    *(uint8_t*)0x7fff001feeca = t212;
    *(uint8_t*)0x7fff001feec9 = t213;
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
    *(uint8_t*)0x7fff001fee27 = t214;
    *(uint8_t*)0x7fff001fee26 = t215;
    *(uint8_t*)0x7fff001fee25 = t216;
    *(uint8_t*)0x7fff001fee24 = t217;
    *(uint8_t*)0x7fff001fee23 = t218;
    *(uint8_t*)0x7fff001fee22 = t219;
    *(uint8_t*)0x7fff001fee21 = t220;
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
    *(uint8_t*)0x7fff001fef2f = t221;
    *(uint8_t*)0x7fff001fef2e = t222;
    *(uint8_t*)0x7fff001fef2d = t223;
    *(uint8_t*)0x7fff001fef2c = t224;
    *(uint8_t*)0x7fff001fef2b = t225;
    *(uint8_t*)0x7fff001fef2a = t226;
    *(uint8_t*)0x7fff001fef29 = t227;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t228;
    *(uint8_t*)0x7fff001fef3e = t229;
    *(uint8_t*)0x7fff001fef3d = t230;
    *(uint8_t*)0x7fff001fef3c = t231;
    *(uint8_t*)0x7fff001fef3b = t232;
    *(uint8_t*)0x7fff001fef3a = t233;
    *(uint8_t*)0x7fff001fef39 = t234;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t235;
    *(uint8_t*)0x7fff001fef46 = t236;
    *(uint8_t*)0x7fff001fef45 = t237;
    *(uint8_t*)0x7fff001fef44 = t238;
    *(uint8_t*)0x7fff001fef43 = t239;
    *(uint8_t*)0x7fff001fef42 = t240;
    *(uint8_t*)0x7fff001fef41 = t241;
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
    *(uint8_t*)0x7fff001fef67 = t242;
    *(uint8_t*)0x7fff001fef66 = t243;
    *(uint8_t*)0x7fff001fef65 = t244;
    *(uint8_t*)0x7fff001fef64 = t245;
    *(uint8_t*)0x7fff001fef63 = t246;
    *(uint8_t*)0x7fff001fef62 = t247;
    *(uint8_t*)0x7fff001fef61 = t248;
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
    *(uint8_t*)0x7fff001fef97 = t249;
    *(uint8_t*)0x7fff001fef96 = t250;
    *(uint8_t*)0x7fff001fef95 = t251;
    *(uint8_t*)0x7fff001fef94 = t252;
    *(uint8_t*)0x7fff001fef93 = t253;
    *(uint8_t*)0x7fff001fef92 = t254;
    *(uint8_t*)0x7fff001fef91 = t255;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t256;
    *(uint8_t*)0x7fff001fef9e = t257;
    *(uint8_t*)0x7fff001fef9d = t258;
    *(uint8_t*)0x7fff001fef9c = t259;
    *(uint8_t*)0x7fff001fef9b = t260;
    *(uint8_t*)0x7fff001fef9a = t261;
    *(uint8_t*)0x7fff001fef99 = t262;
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
    *(uint8_t*)0x7fff001fefb7 = t263;
    *(uint8_t*)0x7fff001fefb6 = t264;
    *(uint8_t*)0x7fff001fefb5 = t265;
    *(uint8_t*)0x7fff001fefb4 = t266;
    *(uint8_t*)0x7fff001fefb3 = t267;
    *(uint8_t*)0x7fff001fefb2 = t268;
    *(uint8_t*)0x7fff001fefb1 = t269;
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

    // 0x1404262cc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14000e8a6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14000e8b7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408ef881: push rbp
    *(uint8_t*)0x7fff001fee37 = t242;
    *(uint8_t*)0x7fff001fee36 = t243;
    *(uint8_t*)0x7fff001fee35 = t244;
    *(uint8_t*)0x7fff001fee34 = t245;
    *(uint8_t*)0x7fff001fee33 = t246;
    *(uint8_t*)0x7fff001fee32 = t247;
    *(uint8_t*)0x7fff001fee31 = t248;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408ef89c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x1408ef8dc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2829;

    // 0x1408ef8f1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf37419f587b64c49;

    // 0x1408ef903: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf37419f587b64c4a;

    // 0x1408ef923: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x2c;
    *(uint8_t*)0x7fff001fed56 = 0xaf;
    *(uint8_t*)0x7fff001fed55 = 0x37;
    *(uint8_t*)0x7fff001fed54 = 0xd9;
    *(uint8_t*)0x7fff001fed53 = 0xaa;
    *(uint8_t*)0x7fff001fed52 = 0x40;
    *(uint8_t*)0x7fff001fed51 = 0x7e;
    *(uint64_t*)0x7fff001fed50 = v2941;

    // 0x1408ef936: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t270;
    *(uint8_t*)0x7fff001fedde = t271;
    *(uint8_t*)0x7fff001feddd = t272;
    *(uint8_t*)0x7fff001feddc = t273;
    *(uint8_t*)0x7fff001feddb = t274;
    *(uint8_t*)0x7fff001fedda = t275;
    *(uint8_t*)0x7fff001fedd9 = t276;
    *(uint64_t*)0x7fff001fedd8 = v2966;

    // 0x1408ef93f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t277;
    *(uint8_t*)0x7fff001fede6 = t278;
    *(uint8_t*)0x7fff001fede5 = t279;
    *(uint8_t*)0x7fff001fede4 = t280;
    *(uint8_t*)0x7fff001fede3 = t281;
    *(uint8_t*)0x7fff001fede2 = t282;
    *(uint8_t*)0x7fff001fede1 = t283;
    *(uint64_t*)0x7fff001fede0 = v2979;

    // 0x1408ef948: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2992;

    // 0x1408ef954: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t284;
    *(uint8_t*)0x7fff001fedb6 = t285;
    *(uint8_t*)0x7fff001fedb5 = t286;
    *(uint8_t*)0x7fff001fedb4 = t287;
    *(uint8_t*)0x7fff001fedb3 = t288;
    *(uint8_t*)0x7fff001fedb2 = t289;
    *(uint8_t*)0x7fff001fedb1 = t290;
    *(uint64_t*)0x7fff001fedb0 = v3005;

    // 0x1408ef968: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t291;
    *(uint8_t*)0x7fff001fecfe = t292;
    *(uint8_t*)0x7fff001fecfd = t293;
    *(uint8_t*)0x7fff001fecfc = t294;
    *(uint8_t*)0x7fff001fecfb = t295;
    *(uint8_t*)0x7fff001fecfa = t296;
    *(uint8_t*)0x7fff001fecf9 = t297;
    *(uint64_t*)0x7fff001fecf8 = v3020;

    // 0x1408ef977: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t298;
    *(uint8_t*)0x7fff001fed66 = t299;
    *(uint8_t*)0x7fff001fed65 = t300;
    *(uint8_t*)0x7fff001fed64 = t301;
    *(uint8_t*)0x7fff001fed63 = t302;
    *(uint8_t*)0x7fff001fed62 = t303;
    *(uint8_t*)0x7fff001fed61 = t304;
    *(uint64_t*)0x7fff001fed60 = v3033;

    // 0x1408ef986: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t305;
    *(uint8_t*)0x7fff001fed5e = t306;
    *(uint8_t*)0x7fff001fed5d = t307;
    *(uint8_t*)0x7fff001fed5c = t308;
    *(uint8_t*)0x7fff001fed5b = t309;
    *(uint8_t*)0x7fff001fed5a = t310;
    *(uint8_t*)0x7fff001fed59 = t311;
    *(uint64_t*)0x7fff001fed58 = v3046;

    // 0x1408ef995: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t312;
    *(uint8_t*)0x7fff001fed9e = t313;
    *(uint8_t*)0x7fff001fed9d = t314;
    *(uint8_t*)0x7fff001fed9c = t315;
    *(uint8_t*)0x7fff001fed9b = t316;
    *(uint8_t*)0x7fff001fed9a = t317;
    *(uint8_t*)0x7fff001fed99 = t318;
    *(uint64_t*)0x7fff001fed98 = v3059;

    // 0x1408ef9a4: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t319;
    *(uint8_t*)0x7fff001fedae = t320;
    *(uint8_t*)0x7fff001fedad = t321;
    *(uint8_t*)0x7fff001fedac = t322;
    *(uint8_t*)0x7fff001fedab = t323;
    *(uint8_t*)0x7fff001fedaa = t324;
    *(uint8_t*)0x7fff001feda9 = t325;
    *(uint64_t*)0x7fff001feda8 = v3072;

    // 0x1408ef9b9: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3087;

    // 0x1408ef9de: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2866;

    // 0x1408ef9f9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2897;

    // 0x1408efa0e: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3195;

    // 0x1408efa4f: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3160;

    // 0x1408efa56: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3018;

    // 0x1408efa63: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3273;

    // 0x1408efa8a: cmp r15, rbx
    *(bytes<0>*)<sym> = 0x4081e86cf81fdd7c;

    // 0x1408efac0: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3360;

    // 0x1408efb13: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3522;

    // 0x1408efb34: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x1408efb3f: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1408efbd7: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3462;

    // 0x1408efc5d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xef5937c2d3fff27d;

    // 0x1408efd30: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1408efd6f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xaafffe1c00f8dcf1;

    // 0x1408efdad: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4269;

    // 0x1408efe01: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4425;

    // 0x1408efe9a: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xba;
    *(uint8_t*)0x7fff001fed16 = 0xf;
    *(uint8_t*)0x7fff001fed15 = 0x47;
    *(uint8_t*)0x7fff001fed14 = 0x3d;
    *(uint8_t*)0x7fff001fed13 = 0x4;
    *(uint8_t*)0x7fff001fed12 = 0xa7;
    *(uint8_t*)0x7fff001fed11 = 0x60;
    *(uint64_t*)0x7fff001fed10 = v4605;

    // 0x1408eff0a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4715;

    // 0x1408eff60: cmp r14, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eff9b: cmp qword ptr [rbp - 0x18], rdx
    *(bytes<0>*)<sym> = v4715;

    // 0x1408effa3: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4757;

    // 0x1408effbf: cmp r15, r10
    *(bytes<0>*)<sym> = v4812;

    // 0x1408effd5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x94;
    *(uint8_t*)0x7fff001fed06 = 0xbc;
    *(uint8_t*)0x7fff001fed05 = 0xfb;
    *(uint8_t*)0x7fff001fed04 = 0xc1;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1c;
    *(uint8_t*)0x7fff001fed01 = 0x72;
    *(uint64_t*)0x7fff001fed00 = v5039;

    // 0x1408f000b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v5105;

    // 0x1408f0049: mov ecx, esi
    *(bytes<0>*)<sym> = t326;

    // 0x1408f0074: mov ecx, esi
    *(bytes<0>*)<sym> = t327;

    // 0x1408f00a0: mov ecx, esi
    *(bytes<0>*)<sym> = t328;

    // 0x1408f00cd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5327;

    // 0x1408f00e5: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t329;
    *(uint8_t*)0x7fff001fed0e = t330;
    *(uint8_t*)0x7fff001fed0d = t331;
    *(uint8_t*)0x7fff001fed0c = t332;
    *(uint8_t*)0x7fff001fed0b = t333;
    *(uint8_t*)0x7fff001fed0a = t334;
    *(uint8_t*)0x7fff001fed09 = t335;
    *(uint64_t*)0x7fff001fed08 = v5348;

    // 0x1408f0114: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5409;

    // 0x1408f013b: mov ecx, esi
    *(bytes<0>*)<sym> = t336;

    // 0x1408f015d: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5501;

    // 0x1408f018e: mov ecx, esi
    *(bytes<0>*)<sym> = t337;

    // 0x1408f01ab: cmp r9, rax
    *(bytes<0>*)<sym> = t338;

    // 0x1408f01b1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5617;

    // 0x1408f01e3: mov ecx, r15d
    *(bytes<0>*)<sym> = t339;

    // 0x1408f01e9: mov ecx, edx
    *(bytes<0>*)<sym> = t340;

    // 0x1408f01ee: and r9d, r11d
    *(bytes<0>*)<sym> = t341;

    // 0x1408f01f4: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t342;
    *(uint8_t*)0x7fff001fedce = t343;
    *(uint8_t*)0x7fff001fedcd = t344;
    *(uint8_t*)0x7fff001fedcc = t345;
    *(uint8_t*)0x7fff001fedcb = t346;
    *(uint8_t*)0x7fff001fedca = t347;
    *(uint8_t*)0x7fff001fedc9 = t348;
    *(uint64_t*)0x7fff001fedc8 = v5685;

    // 0x1408f0219: mov ecx, r15d
    *(bytes<0>*)<sym> = t339;

    // 0x1408f021f: mov ecx, edx
    *(bytes<0>*)<sym> = t349;

    // 0x1408f0256: mov ecx, r15d
    *(bytes<0>*)<sym> = t339;

    // 0x1408f025c: mov ecx, edx
    *(bytes<0>*)<sym> = t350;

    // 0x1408f0289: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t351;
    *(uint8_t*)0x7fff001fed3e = t352;
    *(uint8_t*)0x7fff001fed3d = t353;
    *(uint8_t*)0x7fff001fed3c = t354;
    *(uint8_t*)0x7fff001fed3b = t355;
    *(uint8_t*)0x7fff001fed3a = t356;
    *(uint8_t*)0x7fff001fed39 = t357;
    *(uint64_t*)0x7fff001fed38 = v5866;

    // 0x1408f0299: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5885;

    // 0x1408f02d8: mov ecx, r15d
    *(bytes<0>*)<sym> = t339;

    // 0x1408f02de: mov ecx, edx
    *(bytes<0>*)<sym> = t358;

    // 0x1408f02fd: cmp r9, rcx
    *(bytes<0>*)<sym> = t359;

    // 0x1408f0324: mov ecx, r15d
    *(bytes<0>*)<sym> = t339;

    // 0x1408f032a: mov ecx, edx
    *(bytes<0>*)<sym> = t360;

    // 0x1408f0334: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6076;

    // 0x1408f0342: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t361;
    *(uint8_t*)0x7fff001fed1e = t362;
    *(uint8_t*)0x7fff001fed1d = t363;
    *(uint8_t*)0x7fff001fed1c = t364;
    *(uint8_t*)0x7fff001fed1b = t365;
    *(uint8_t*)0x7fff001fed1a = t366;
    *(uint8_t*)0x7fff001fed19 = t367;
    *(uint64_t*)0x7fff001fed18 = v6105;

    // 0x1408f0349: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t368;
    *(uint8_t*)0x7fff001fed4e = t369;
    *(uint8_t*)0x7fff001fed4d = t370;
    *(uint8_t*)0x7fff001fed4c = t371;
    *(uint8_t*)0x7fff001fed4b = t372;
    *(uint8_t*)0x7fff001fed4a = t373;
    *(uint8_t*)0x7fff001fed49 = t374;
    *(uint64_t*)0x7fff001fed48 = v5903;

    // 0x1408f0354: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5921;

    // 0x1408f0371: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6167;

    // 0x1408f037d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6189;

    // 0x1408f0476: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6475;

    // 0x1408f04c6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8ddb554342dc120f;

    // 0x1408f0592: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t375;
    *(uint8_t*)0x7fff001fee06 = t376;
    *(uint8_t*)0x7fff001fee05 = t377;
    *(uint8_t*)0x7fff001fee04 = t378;
    *(uint8_t*)0x7fff001fee03 = t379;
    *(uint8_t*)0x7fff001fee02 = t380;
    *(uint8_t*)0x7fff001fee01 = t381;
    *(uint64_t*)0x7fff001fee00 = v6803;

    // 0x1408f05b5: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v6584;

    // 0x1408f0630: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6930;

    // 0x1408f0634: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t382;
    *(uint8_t*)0x7fff001fee26 = t383;
    *(uint8_t*)0x7fff001fee25 = t384;
    *(uint8_t*)0x7fff001fee24 = t385;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
    *(uint64_t*)0x7fff001fee20 = v7033;

    // 0x1408f0655: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6995;

    // 0x1408f0660: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t386;
    *(uint8_t*)0x7fff001fede6 = t387;
    *(uint8_t*)0x7fff001fede5 = t388;
    *(uint8_t*)0x7fff001fede4 = t389;
    *(uint8_t*)0x7fff001fede3 = t390;
    *(uint8_t*)0x7fff001fede2 = t391;
    *(uint8_t*)0x7fff001fede1 = t392;
    *(uint64_t*)0x7fff001fede0 = v7135;

    // 0x1408f067c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7179;

    // 0x1408f0686: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t393;
    *(uint8_t*)0x7fff001fedee = t394;
    *(uint8_t*)0x7fff001feded = t395;
    *(uint8_t*)0x7fff001fedec = t396;
    *(uint8_t*)0x7fff001fedeb = t397;
    *(uint8_t*)0x7fff001fedea = t398;
    *(uint8_t*)0x7fff001fede9 = t399;
    *(uint64_t*)0x7fff001fede8 = v7204;

    // 0x1408f06aa: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t400;
    *(uint8_t*)0x7fff001fedb6 = t401;
    *(uint8_t*)0x7fff001fedb5 = t402;
    *(uint8_t*)0x7fff001fedb4 = t403;
    *(uint8_t*)0x7fff001fedb3 = t404;
    *(uint8_t*)0x7fff001fedb2 = t405;
    *(uint8_t*)0x7fff001fedb1 = t406;
    *(uint64_t*)0x7fff001fedb0 = v7238;

    // 0x1408f06f7: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f06ff: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1408f0729: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v7440;

    // 0x1408f0733: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f0752: mov qword ptr [r15 + r10], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7481;

    // 0x1408f0758: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f0765: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xfffe8000;

    // 0x1408f0773: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t407;
    *(uint8_t*)0x7fff001fee46 = t408;
    *(uint8_t*)0x7fff001fee45 = t409;
    *(uint8_t*)0x7fff001fee44 = t410;
    *(uint8_t*)0x7fff001fee43 = t411;
    *(uint8_t*)0x7fff001fee42 = t412;
    *(uint8_t*)0x7fff001fee41 = t413;
    *(uint64_t*)0x7fff001fee40 = v7535;

    // 0x1408f0776: mov qword ptr [r8 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t414;
    *(uint8_t*)0x7fff001fee4e = t415;
    *(uint8_t*)0x7fff001fee4d = t416;
    *(uint8_t*)0x7fff001fee4c = t417;
    *(uint8_t*)0x7fff001fee4b = t418;
    *(uint8_t*)0x7fff001fee4a = t419;
    *(uint8_t*)0x7fff001fee49 = t420;
    *(uint64_t*)0x7fff001fee48 = v6997;

    // 0x1408f077e: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t421;
    *(uint8_t*)0x7fff001fee76 = t422;
    *(uint8_t*)0x7fff001fee75 = t423;
    *(uint8_t*)0x7fff001fee74 = t424;
    *(uint8_t*)0x7fff001fee73 = t425;
    *(uint8_t*)0x7fff001fee72 = t426;
    *(uint8_t*)0x7fff001fee71 = t427;
    *(uint64_t*)0x7fff001fee70 = v7559;

    // 0x1408f0789: mov qword ptr [r8 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t428;
    *(uint8_t*)0x7fff001feece = t429;
    *(uint8_t*)0x7fff001feecd = t430;
    *(uint8_t*)0x7fff001feecc = t431;
    *(uint8_t*)0x7fff001feecb = t432;
    *(uint8_t*)0x7fff001feeca = t433;
    *(uint8_t*)0x7fff001feec9 = t434;
    *(uint64_t*)0x7fff001feec8 = v7574;

    // 0x1408f0796: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffe8000;

    // 0x1408f07e6: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xc5;
    *(uint8_t*)0x7fff001fede6 = 0x7f;
    *(uint8_t*)0x7fff001fede5 = 0xd5;
    *(uint8_t*)0x7fff001fede4 = 0xc9;
    *(uint8_t*)0x7fff001fede3 = 0x82;
    *(uint8_t*)0x7fff001fede2 = 0x70;
    *(uint8_t*)0x7fff001fede1 = 0x9c;
    *(uint64_t*)0x7fff001fede0 = v7694;

    // 0x1408f0821: mov qword ptr [r8 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t435;
    *(uint8_t*)0x7fff001fef2e = t436;
    *(uint8_t*)0x7fff001fef2d = t437;
    *(uint8_t*)0x7fff001fef2c = t438;
    *(uint8_t*)0x7fff001fef2b = t439;
    *(uint8_t*)0x7fff001fef2a = t440;
    *(uint8_t*)0x7fff001fef29 = t441;
    *(uint64_t*)0x7fff001fef28 = v7787;

    // 0x1408f0831: mov dword ptr [rbp - 0x24], eax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x1408f08ae: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7904;

    // 0x1408f08c0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7921;

    // 0x1408f08e3: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7958;

    // 0x1408f08f2: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t442;
    *(uint8_t*)0x7fff001fedae = t443;
    *(uint8_t*)0x7fff001fedad = t444;
    *(uint8_t*)0x7fff001fedac = t445;
    *(uint8_t*)0x7fff001fedab = t446;
    *(uint8_t*)0x7fff001fedaa = t447;
    *(uint8_t*)0x7fff001feda9 = t448;
    *(uint64_t*)0x7fff001feda8 = v7989;

    // 0x1408f090a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t449;
    *(uint8_t*)0x7fff001fedfe = t450;
    *(uint8_t*)0x7fff001fedfd = t451;
    *(uint8_t*)0x7fff001fedfc = t452;
    *(uint8_t*)0x7fff001fedfb = t453;
    *(uint8_t*)0x7fff001fedfa = t454;
    *(uint8_t*)0x7fff001fedf9 = t455;
    *(uint64_t*)0x7fff001fedf8 = v8014;

    // 0x1408f09b1: mov qword ptr [rdi + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8204;

    // 0x1408f09dc: mov qword ptr [rdi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t456;
    *(uint8_t*)0x7fff001fef66 = t457;
    *(uint8_t*)0x7fff001fef65 = t458;
    *(uint8_t*)0x7fff001fef64 = t459;
    *(uint8_t*)0x7fff001fef63 = t460;
    *(uint8_t*)0x7fff001fef62 = t461;
    *(uint8_t*)0x7fff001fef61 = t462;
    *(uint64_t*)0x7fff001fef60 = v8241;

    // 0x1408f0a23: mov qword ptr [rdi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t463;
    *(uint8_t*)0x7fff001fef96 = t464;
    *(uint8_t*)0x7fff001fef95 = t465;
    *(uint8_t*)0x7fff001fef94 = t466;
    *(uint8_t*)0x7fff001fef93 = t467;
    *(uint8_t*)0x7fff001fef92 = t468;
    *(uint8_t*)0x7fff001fef91 = t469;
    *(uint64_t*)0x7fff001fef90 = v8350;

    // 0x1408f0a3b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t470;
    *(uint8_t*)0x7fff001fee2e = t471;
    *(uint8_t*)0x7fff001fee2d = t472;
    *(uint8_t*)0x7fff001fee2c = t473;
    *(uint8_t*)0x7fff001fee2b = t474;
    *(uint8_t*)0x7fff001fee2a = t475;
    *(uint8_t*)0x7fff001fee29 = t476;
    *(uint64_t*)0x7fff001fee28 = v8381;

    // 0x1408f0aea: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t477;
    *(uint8_t*)0x7fff001fef9e = t478;
    *(uint8_t*)0x7fff001fef9d = t479;
    *(uint8_t*)0x7fff001fef9c = t480;
    *(uint8_t*)0x7fff001fef9b = t481;
    *(uint8_t*)0x7fff001fef9a = t482;
    *(uint8_t*)0x7fff001fef99 = t483;
    *(uint64_t*)0x7fff001fef98 = v8590;

    // 0x1408f0b0c: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t484;
    *(uint8_t*)0x7fff001fefb6 = t485;
    *(uint8_t*)0x7fff001fefb5 = t486;
    *(uint8_t*)0x7fff001fefb4 = t487;
    *(uint8_t*)0x7fff001fefb3 = t488;
    *(uint8_t*)0x7fff001fefb2 = t489;
    *(uint8_t*)0x7fff001fefb1 = t490;
    *(uint64_t*)0x7fff001fefb0 = v8657;

    // 0x1408f0b62: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t491;
    *(uint8_t*)0x7fff001fefde = t492;
    *(uint8_t*)0x7fff001fefdd = t493;
    *(uint8_t*)0x7fff001fefdc = t494;
    *(uint8_t*)0x7fff001fefdb = t495;
    *(uint8_t*)0x7fff001fefda = t496;
    *(uint8_t*)0x7fff001fefd9 = t497;
    *(uint64_t*)0x7fff001fefd8 = v8742;

    // 0x140397bae: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x7b;
    *(uint64_t*)0x7fff001fee38 = 0x140397bb3;

    // 0x140397bbb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x7b;
    *(uint64_t*)0x7fff001feff8 = 0x140397bbf;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t498;
    *(uint8_t*)0x7fff001feff6 = t499;
    *(uint8_t*)0x7fff001feff5 = t500;
    *(uint8_t*)0x7fff001feff4 = t501;
    *(uint8_t*)0x7fff001feff3 = t502;
    *(uint8_t*)0x7fff001feff2 = t503;
    *(uint8_t*)0x7fff001feff1 = t504;
    *(uint64_t*)0x7fff001feff0 = v8897;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t505;
    *(uint8_t*)0x7fff001fefee = t506;
    *(uint8_t*)0x7fff001fefed = t507;
    *(uint8_t*)0x7fff001fefec = t508;
    *(uint8_t*)0x7fff001fefeb = t509;
    *(uint8_t*)0x7fff001fefea = t510;
    *(uint8_t*)0x7fff001fefe9 = t511;
    *(uint64_t*)0x7fff001fefe8 = v8905;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t512;
    *(uint8_t*)0x7fff001fefe6 = t513;
    *(uint8_t*)0x7fff001fefe5 = t514;
    *(uint8_t*)0x7fff001fefe4 = t515;
    *(uint8_t*)0x7fff001fefe3 = t516;
    *(uint8_t*)0x7fff001fefe2 = t517;
    *(uint8_t*)0x7fff001fefe1 = t518;
    *(uint64_t*)0x7fff001fefe0 = v8937;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t519;
    *(uint8_t*)0x7fff001fefde = t520;
    *(uint8_t*)0x7fff001fefdd = t521;
    *(uint8_t*)0x7fff001fefdc = t522;
    *(uint8_t*)0x7fff001fefdb = t523;
    *(uint8_t*)0x7fff001fefda = t524;
    *(uint8_t*)0x7fff001fefd9 = t525;
    *(uint64_t*)0x7fff001fefd8 = v8935;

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
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;
```
