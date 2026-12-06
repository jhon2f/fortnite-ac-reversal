# Devirtualized pseudocode — chain driver_14044bd8a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044bd8a` |
| seed | `0x6c73fc3e71bf56d7` |
| insns_emulated | `3727` |
| expected_insns | `1035` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a54` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1017 |
| raw mem_writes | 6338 |
| stmts after lifting | 2253 |
| constant-only writes before fold | 1304 |
| constant-only writes after fold  | 1304 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 669 |
| CSE duplicate RHS avoided | 51 |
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
   rip = 0x17d7a31d5cd25a56
```

## CSE common sub-expressions

```
    t1 = (v5030 ^ v5026)
    t2 = (v5032 * v5026)
    t3 = (v5043 >> 0x3c)
    t4 = (v5052 >> 0x20)
    t5 = (v5054 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
    t6 = (v5061 ^ v5039)
    t7 = (v5076 * v5026)
    t8 = (v5089 ^ v5087)
    t9 = (v5091 * v5087)
   t10 = (v5102 >> 0x3c)
   t11 = (v5111 >> 0x20)
   t12 = (v5113 >> (zext<64>(extract<7:0>(v5104)) & 0x3f))
   t13 = (v5120 ^ v5098)
   t14 = (v5127 * v5087)
   t15 = (v5134 ^ v5083)
   t16 = (v5145 ^ v5138)
   t17 = (v5169 ^ v5167)
   t18 = (v5171 * v5167)
   t19 = (v5182 >> 0x3c)
   t20 = (v5191 >> 0x20)
   t21 = (v5193 >> (zext<64>(extract<7:0>(v5184)) & 0x3f))
   t22 = (v5200 ^ v5178)
   t23 = (v5207 * v5167)
   t24 = (v5214 ^ v5083)
   t25 = (v5225 ^ v5218)
   t26 = (v5283 | v5227)
   t27 = concat(0xc53b80bede410a, ((v5290 == 1) ? 0x1 : 0x0))
   t28 = (v5303 ^ v5301)
   t29 = (v5305 * v5301)
   t30 = (v5316 >> 0x3c)
   t31 = (v5325 >> 0x20)
   t32 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
   t33 = (v5334 ^ v5312)
   t34 = (v5341 * v5301)
   t35 = (v5348 ^ v5083)
   t36 = (v5359 ^ v5352)
   t37 = concat(0x0, ((v5366 == 1) ? 0x1 : 0x0))
   t38 = (v5394 ^ v5392)
   t39 = (v5396 * v5392)
   t40 = (v5407 >> 0x3c)
   t41 = (v5416 >> 0x20)
   t42 = (v5418 >> (zext<64>(extract<7:0>(v5409)) & 0x3f))
   t43 = (v5425 ^ v5403)
   t44 = (v5432 * v5392)
   t45 = (v5439 ^ v5083)
   t46 = (v5443 - v5068)
   t47 = (v5466 + v5458)
   t48 = (v5480 ^ v5476)
   t49 = (v5482 * v5476)
   t50 = (v5493 >> 0x3c)
   t51 = (v5502 >> 0x20)
   t52 = (v5504 >> (zext<64>(extract<7:0>(v5495)) & 0x3f))
   t53 = (v5511 ^ v5489)
   t54 = (v5527 ^ v5525)
   t55 = (v5529 * v5525)
   t56 = (v5540 >> 0x3c)
   t57 = (v5549 >> 0x20)
   t58 = (v5551 >> (zext<64>(extract<7:0>(v5542)) & 0x3f))
   t59 = (v5518 * v5476)
   t60 = (v5558 ^ v5536)
   t61 = (v5569 * v5525)
   t62 = (v5565 ^ v5576)
   t63 = (v5589 ^ v5587)
   t64 = (v5591 * v5587)
   t65 = (v5602 >> 0x3c)
   t66 = (v5611 >> 0x20)
   t67 = (v5613 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
   t68 = (v5627 ^ v5580)
   t69 = (v5620 ^ v5598)
   t70 = (v5636 * v5587)
   t71 = (v5643 ^ v5576)
   t72 = (v5654 ^ v5647)
   t73 = (v5656 | v5629)
   t74 = (v5672 ^ v5670)
   t75 = (v5674 * v5670)
   t76 = (v5685 >> 0x3c)
   t77 = (v5694 >> 0x20)
   t78 = (v5696 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
   t79 = (v5703 ^ v5681)
   t80 = (v5710 * v5670)
   t81 = (v5717 ^ v5576)
   t82 = (v5728 ^ v5721)
   t83 = (v5730 | v5663)
   t84 = concat(0x0, ((v5814 == 1) ? 0x1 : 0x0))
   t85 = (v5820 ^ v5818)
   t86 = (v5822 * v5818)
   t87 = (v5833 >> 0x3c)
   t88 = (v5829 >> 0x20)
   t89 = (v5844 >> (zext<64>(extract<7:0>(v5837)) & 0x3f))
   t90 = (v5851 ^ v5835)
   t91 = (v5865 * v5818)
   t92 = (v5872 ^ v5576)
   t93 = (v5876 - v5068)
   t94 = (v5915 + v5907)
   t95 = -(v6013)
   t96 = (v6023 + v6013)
   t97 = (v6057 ^ v6084)
   t98 = (v6076 ^ v6084)
   t99 = (v6100 - v6027)
  t100 = (v6086 - v6027)
  t101 = (v6093 - v6027)
  t102 = (v6419 - v6421)
  t103 = (v6680 - v6536)
  t104 = (v6718 + v6711)
  t105 = (v6880 - v7117)
  t106 = (v7119 + v7110)
  t107 = (v7250 | v5227)
  t108 = (v7252 | v5147)
  t109 = concat(0x0, ((v7284 == 0) ? 0x1 : 0x0))
  t110 = concat(0x0, (((v7284 == 0) ? 0x1 : 0x0) | 0x1))
  t111 = concat(0x0, ((((v7284 == 0) ? 0x1 : 0x0) | 0x1) & 0xa3))
  t112 = zext<?>(v7340)
  t113 = (v7343 * v7242)
  t114 = (v7350 + v7356)
  t115 = (v7364 + v7220)
  t116 = (v7418 & v7416)
  t117 = (v7406 & v7416)
  t118 = (v7395 >> 0x27)
  t119 = zext<?>(v7450)
  t120 = zext<?>(v7466)
  t121 = zext<?>(v7490)
  t122 = (v7491 << 0x27)
  t123 = (v7554 - v7506)
  t124 = (v7633 - v7220)
  t125 = (v7635 - v7626)
  t126 = (v7653 + v7651)
  t127 = (v7679 + v7685)
  t128 = (v7693 + v7220)
  t129 = (v8234 * v8232)
  t130 = (v8240 >> 0x20)
  t131 = (v8249 >> 0x3c)
  t132 = (v8242 >> (zext<64>(extract<7:0>(v8251)) & 0x3f))
  t133 = (v8258 ^ v8236)
  t134 = (v8267 * v8232)
  t135 = (v8274 ^ v8228)
  t136 = (v8230 << 0x30)
  t137 = (v8285 | v8124)
  t138 = (v8299 * v8278)
  t139 = -(v8301)
  t140 = (v8317 * v8278)
  t141 = (v8323 ^ v8228)
  t142 = (v8325 ^ v8319)
  t143 = (v8339 * v8278)
  t144 = (v8345 - v8341)
  t145 = extract<63:56>(v2048)
  t146 = extract<55:48>(v2048)
  t147 = extract<47:40>(v2048)
  t148 = extract<39:32>(v2048)
  t149 = extract<31:24>(v2048)
  t150 = extract<23:16>(v2048)
  t151 = extract<15:8>(v2048)
  t152 = extract<63:56>(v2050)
  t153 = extract<55:48>(v2050)
  t154 = extract<47:40>(v2050)
  t155 = extract<39:32>(v2050)
  t156 = extract<31:24>(v2050)
  t157 = extract<23:16>(v2050)
  t158 = extract<15:8>(v2050)
  t159 = extract<63:56>(v2054)
  t160 = extract<55:48>(v2054)
  t161 = extract<47:40>(v2054)
  t162 = extract<39:32>(v2054)
  t163 = extract<31:24>(v2054)
  t164 = extract<23:16>(v2054)
  t165 = extract<15:8>(v2054)
  t166 = extract<63:56>(v2058)
  t167 = extract<55:48>(v2058)
  t168 = extract<47:40>(v2058)
  t169 = extract<39:32>(v2058)
  t170 = extract<31:24>(v2058)
  t171 = extract<23:16>(v2058)
  t172 = extract<15:8>(v2058)
  t173 = extract<63:56>(v2056)
  t174 = extract<55:48>(v2056)
  t175 = extract<47:40>(v2056)
  t176 = extract<39:32>(v2056)
  t177 = extract<31:24>(v2056)
  t178 = extract<23:16>(v2056)
  t179 = extract<15:8>(v2056)
  t180 = extract<63:56>(v2051)
  t181 = extract<55:48>(v2051)
  t182 = extract<47:40>(v2051)
  t183 = extract<39:32>(v2051)
  t184 = extract<31:24>(v2051)
  t185 = extract<23:16>(v2051)
  t186 = extract<15:8>(v2051)
  t187 = extract<63:56>(v2053)
  t188 = extract<55:48>(v2053)
  t189 = extract<47:40>(v2053)
  t190 = extract<39:32>(v2053)
  t191 = extract<31:24>(v2053)
  t192 = extract<23:16>(v2053)
  t193 = extract<15:8>(v2053)
  t194 = extract<63:56>(v2055)
  t195 = extract<55:48>(v2055)
  t196 = extract<47:40>(v2055)
  t197 = extract<39:32>(v2055)
  t198 = extract<31:24>(v2055)
  t199 = extract<23:16>(v2055)
  t200 = extract<15:8>(v2055)
  t201 = extract<63:56>(v2057)
  t202 = extract<55:48>(v2057)
  t203 = extract<47:40>(v2057)
  t204 = extract<39:32>(v2057)
  t205 = extract<31:24>(v2057)
  t206 = extract<23:16>(v2057)
  t207 = extract<15:8>(v2057)
  t208 = extract<63:56>(v2403)
  t209 = extract<55:48>(v2403)
  t210 = extract<47:40>(v2403)
  t211 = extract<39:32>(v2403)
  t212 = extract<31:24>(v2403)
  t213 = extract<23:16>(v2403)
  t214 = extract<15:8>(v2403)
  t215 = extract<63:56>(v2059)
  t216 = extract<55:48>(v2059)
  t217 = extract<47:40>(v2059)
  t218 = extract<39:32>(v2059)
  t219 = extract<31:24>(v2059)
  t220 = extract<23:16>(v2059)
  t221 = extract<15:8>(v2059)
  t222 = extract<63:56>(v2049)
  t223 = extract<55:48>(v2049)
  t224 = extract<47:40>(v2049)
  t225 = extract<39:32>(v2049)
  t226 = extract<31:24>(v2049)
  t227 = extract<23:16>(v2049)
  t228 = extract<15:8>(v2049)
  t229 = extract<63:56>(v2985)
  t230 = extract<55:48>(v2985)
  t231 = extract<47:40>(v2985)
  t232 = extract<39:32>(v2985)
  t233 = extract<31:24>(v2985)
  t234 = extract<23:16>(v2985)
  t235 = extract<15:8>(v2985)
  t236 = extract<31:0>(v2053)
  t237 = extract<63:56>(v3006)
  t238 = extract<55:48>(v3006)
  t239 = extract<47:40>(v3006)
  t240 = extract<39:32>(v3006)
  t241 = extract<31:24>(v3006)
  t242 = extract<23:16>(v3006)
  t243 = extract<15:8>(v3006)
  t244 = extract<63:56>(v3032)
  t245 = extract<55:48>(v3032)
  t246 = extract<47:40>(v3032)
  t247 = extract<39:32>(v3032)
  t248 = extract<31:24>(v3032)
  t249 = extract<23:16>(v3032)
  t250 = extract<15:8>(v3032)
  t251 = extract<63:56>(v3045)
  t252 = extract<55:48>(v3045)
  t253 = extract<47:40>(v3045)
  t254 = extract<39:32>(v3045)
  t255 = extract<31:24>(v3045)
  t256 = extract<23:16>(v3045)
  t257 = extract<15:8>(v3045)
  t258 = extract<63:56>(v3071)
  t259 = extract<55:48>(v3071)
  t260 = extract<47:40>(v3071)
  t261 = extract<39:32>(v3071)
  t262 = extract<31:24>(v3071)
  t263 = extract<23:16>(v3071)
  t264 = extract<15:8>(v3071)
  t265 = extract<63:56>(v3097)
  t266 = extract<55:48>(v3097)
  t267 = extract<47:40>(v3097)
  t268 = extract<39:32>(v3097)
  t269 = extract<31:24>(v3097)
  t270 = extract<23:16>(v3097)
  t271 = extract<15:8>(v3097)
  t272 = extract<63:56>(v3110)
  t273 = extract<55:48>(v3110)
  t274 = extract<47:40>(v3110)
  t275 = extract<39:32>(v3110)
  t276 = extract<31:24>(v3110)
  t277 = extract<23:16>(v3110)
  t278 = extract<15:8>(v3110)
  t279 = extract<63:56>(v3123)
  t280 = extract<55:48>(v3123)
  t281 = extract<47:40>(v3123)
  t282 = extract<39:32>(v3123)
  t283 = extract<31:24>(v3123)
  t284 = extract<23:16>(v3123)
  t285 = extract<15:8>(v3123)
  t286 = extract<63:56>(v3136)
  t287 = extract<55:48>(v3136)
  t288 = extract<47:40>(v3136)
  t289 = extract<39:32>(v3136)
  t290 = extract<31:24>(v3136)
  t291 = extract<23:16>(v3136)
  t292 = extract<15:8>(v3136)
  t293 = extract<63:56>(v3149)
  t294 = extract<55:48>(v3149)
  t295 = extract<47:40>(v3149)
  t296 = extract<39:32>(v3149)
  t297 = extract<31:24>(v3149)
  t298 = extract<23:16>(v3149)
  t299 = extract<15:8>(v3149)
  t300 = ((v3003 == 0) ? 0x1 : 0x0)
  t301 = extract<63:56>(v5147)
  t302 = extract<55:48>(v5147)
  t303 = extract<47:40>(v5147)
  t304 = extract<39:32>(v5147)
  t305 = extract<31:24>(v5147)
  t306 = extract<23:16>(v5147)
  t307 = extract<15:8>(v5147)
  t308 = extract<63:56>(v5227)
  t309 = extract<55:48>(v5227)
  t310 = extract<47:40>(v5227)
  t311 = extract<39:32>(v5227)
  t312 = extract<31:24>(v5227)
  t313 = extract<23:16>(v5227)
  t314 = extract<15:8>(v5227)
  t315 = extract<63:56>(v5361)
  t316 = extract<55:48>(v5361)
  t317 = extract<47:40>(v5361)
  t318 = extract<39:32>(v5361)
  t319 = extract<31:24>(v5361)
  t320 = extract<23:16>(v5361)
  t321 = extract<15:8>(v5361)
  t322 = extract<63:56>(v6423)
  t323 = extract<55:48>(v6423)
  t324 = extract<47:40>(v6423)
  t325 = extract<39:32>(v6423)
  t326 = extract<31:24>(v6423)
  t327 = extract<23:16>(v6423)
  t328 = extract<15:8>(v6423)
  t329 = extract<63:56>(v6528)
  t330 = extract<55:48>(v6528)
  t331 = extract<47:40>(v6528)
  t332 = extract<39:32>(v6528)
  t333 = extract<31:24>(v6528)
  t334 = extract<23:16>(v6528)
  t335 = extract<15:8>(v6528)
  t336 = extract<63:56>(v6228)
  t337 = extract<55:48>(v6228)
  t338 = extract<47:40>(v6228)
  t339 = extract<39:32>(v6228)
  t340 = extract<31:24>(v6228)
  t341 = extract<23:16>(v6228)
  t342 = extract<15:8>(v6228)
  t343 = extract<63:56>(v7205)
  t344 = extract<55:48>(v7205)
  t345 = extract<47:40>(v7205)
  t346 = extract<39:32>(v7205)
  t347 = extract<31:24>(v7205)
  t348 = extract<23:16>(v7205)
  t349 = extract<15:8>(v7205)
  t350 = ((((v7284 == 0) ? 0x1 : 0x0) | 0x1) & 0xa3)
  t351 = zext<?>(v7339)
  t352 = extract<63:56>(v7372)
  t353 = extract<55:48>(v7372)
  t354 = extract<47:40>(v7372)
  t355 = extract<39:32>(v7372)
  t356 = extract<31:24>(v7372)
  t357 = extract<23:16>(v7372)
  t358 = extract<15:8>(v7372)
  t359 = extract<31:0>(v7434)
  t360 = (v7427 - v7420)
  t361 = (extract<31:0>(v7434) + zext<?>(v7460))
  t362 = (v7466 - (v7450 + zext<?>(v7484)))
  t363 = extract<63:56>(v7570)
  t364 = extract<55:48>(v7570)
  t365 = extract<47:40>(v7570)
  t366 = extract<39:32>(v7570)
  t367 = extract<31:24>(v7570)
  t368 = extract<23:16>(v7570)
  t369 = extract<15:8>(v7570)
  t370 = extract<63:56>(v7701)
  t371 = extract<55:48>(v7701)
  t372 = extract<47:40>(v7701)
  t373 = extract<39:32>(v7701)
  t374 = extract<31:24>(v7701)
  t375 = extract<23:16>(v7701)
  t376 = extract<15:8>(v7701)
  t377 = extract<63:56>(v8106)
  t378 = extract<55:48>(v8106)
  t379 = extract<47:40>(v8106)
  t380 = extract<39:32>(v8106)
  t381 = extract<31:24>(v8106)
  t382 = extract<23:16>(v8106)
  t383 = extract<15:8>(v8106)
  t384 = extract<63:56>(v8114)
  t385 = extract<55:48>(v8114)
  t386 = extract<47:40>(v8114)
  t387 = extract<39:32>(v8114)
  t388 = extract<31:24>(v8114)
  t389 = extract<23:16>(v8114)
  t390 = extract<15:8>(v8114)
  t391 = extract<63:56>(v8146)
  t392 = extract<55:48>(v8146)
  t393 = extract<47:40>(v8146)
  t394 = extract<39:32>(v8146)
  t395 = extract<31:24>(v8146)
  t396 = extract<23:16>(v8146)
  t397 = extract<15:8>(v8146)
  t398 = extract<63:56>(v8144)
  t399 = extract<55:48>(v8144)
  t400 = extract<47:40>(v8144)
  t401 = extract<39:32>(v8144)
  t402 = extract<31:24>(v8144)
  t403 = extract<23:16>(v8144)
  t404 = extract<15:8>(v8144)
  t405 = extract<7:0>(v8292)
  t406 = (0x2 * extract<7:0>(v8292))
  t407 = (0x3 * extract<7:0>(v8292))
  t408 = (0x4 * extract<7:0>(v8292))
  t409 = (0x5 * extract<7:0>(v8292))
  t410 = (0x6 * extract<7:0>(v8292))
  t411 = (0x7 * extract<7:0>(v8292))
  t412 = (0x8 * extract<7:0>(v8292))
  t413 = (0x9 * extract<7:0>(v8292))
  t414 = (0xa * extract<7:0>(v8292))
  t415 = (0xb * extract<7:0>(v8292))
  t416 = (0xc * extract<7:0>(v8292))
  t417 = (0xd * extract<7:0>(v8292))
  t418 = (0xe * extract<7:0>(v8292))
  t419 = (0xf * extract<7:0>(v8292))
  t420 = (0x10 * extract<7:0>(v8292))
  t421 = (0x11 * extract<7:0>(v8292))
  t422 = (0x12 * extract<7:0>(v8292))
  t423 = (0x13 * extract<7:0>(v8292))
  t424 = (0x14 * extract<7:0>(v8292))
  t425 = (0x15 * extract<7:0>(v8292))
  t426 = (0x16 * extract<7:0>(v8292))
  t427 = (0x17 * extract<7:0>(v8292))
  t428 = (0x18 * extract<7:0>(v8292))
  t429 = (0x19 * extract<7:0>(v8292))
  t430 = (0x1a * extract<7:0>(v8292))
  t431 = (0x1b * extract<7:0>(v8292))
  t432 = (0x1c * extract<7:0>(v8292))
  t433 = (0x1d * extract<7:0>(v8292))
  t434 = (0x1e * extract<7:0>(v8292))
  t435 = (0x1f * extract<7:0>(v8292))
  t436 = (0x20 * extract<7:0>(v8292))
  t437 = (0x21 * extract<7:0>(v8292))
  t438 = (0x22 * extract<7:0>(v8292))
  t439 = (0x23 * extract<7:0>(v8292))
  t440 = (0x24 * extract<7:0>(v8292))
  t441 = (0x25 * extract<7:0>(v8292))
  t442 = (0x26 * extract<7:0>(v8292))
  t443 = (0x27 * extract<7:0>(v8292))
  t444 = (0x28 * extract<7:0>(v8292))
  t445 = (0x29 * extract<7:0>(v8292))
  t446 = (0x2a * extract<7:0>(v8292))
  t447 = (0x2b * extract<7:0>(v8292))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fa560f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141550286: mov rbp, rsp
    rbp = v2770;

    // 0x141550290: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14155029b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1415502d3: mov r11, rdx
    r11 = v2847;

    // 0x1415502f0: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141550315: mov rdi, rdx
    rdi = v2924;

    // 0x14155031b: mov rsi, rdi
    rsi = v2928;

    // 0x14155032e: mov rsi, rax
    rsi = v2911;

    // 0x141550331: or rsi, r11
    rsi = v2849;

    // 0x14155033b: add rcx, r9
    rcx = v2969;

    // 0x14155033e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141550350: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141550365: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14155036e: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14155037d: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14155038c: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14155039b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1415503a7: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1415503b6: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1415503c2: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1415503ce: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1415503da: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141550405: mov r9, rdi
    r9 = v2928;

    // 0x14155041f: add rcx, r11
    rcx = v3201;

    // 0x14155043d: mov rcx, rdi
    rcx = v2928;

    // 0x141550465: mov r12, r15
    r12 = v3219;

    // 0x141550468: xor r12, r14
    r12 = v3254;

    // 0x14155046f: mov rcx, r12
    rcx = v3276;

    // 0x141550476: mov rbx, r12
    rbx = v3276;

    // 0x141550483: add r9, r11
    r9 = v3305;

    // 0x141550497: mov r12, r15
    r12 = v3219;

    // 0x14155049a: xor r12, r14
    r12 = v3332;

    // 0x1415504a1: mov rcx, r12
    rcx = v3343;

    // 0x1415504a8: mov r11, r12
    r11 = v3343;

    // 0x1415504c6: mov r13, r15
    r13 = v3219;

    // 0x1415504c9: xor r13, r12
    r13 = v3390;

    // 0x1415504d0: mov rcx, r13
    rcx = v3401;

    // 0x1415504d7: mov r14, r13
    r14 = v3401;

    // 0x141550502: xor r15, rbx
    r15 = v3457;

    // 0x141550509: mov rcx, r15
    rcx = v3466;

    // 0x141550510: mov r12, r15
    r12 = v3466;

    // 0x141550517: shr r12, cl
    r12 = v3481;

    // 0x141550527: or rcx, rax
    rcx = v3432;

    // 0x141550541: or rax, rcx
    rax = v3504;

    // 0x141550560: mov rcx, rdi
    rcx = v2928;

    // 0x14155057a: add rax, r9
    rax = v3584;

    // 0x1415505bd: add rax, rcx
    rax = v3646;

    // 0x1415505db: mov r9, qword ptr [rbp - 0x90]
    r9 = v3058;

    // 0x1415505e5: mov rcx, rdx
    rcx = v2924;

    // 0x1415505fc: add rdi, rax
    rdi = v3697;

    // 0x14155061e: mov rsi, r9
    rsi = v3695;

    // 0x141550621: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3019;

    // 0x141550665: mov r14, qword ptr [rbp - 0x28]
    r14 = v2879;

    // 0x141550669: imul rdi, r14
    rdi = v3819;

    // 0x141550680: mov r11, rdi
    r11 = v3833;

    // 0x141550690: imul rcx, r14
    rcx = v3783;

    // 0x14155069d: mov r13, qword ptr [rbp - 0x10]
    r13 = v2847;

    // 0x1415506d6: mov rbx, rdi
    rbx = v3955;

    // 0x1415506f4: sub rax, rsi
    rax = v3981;

    // 0x141550707: add r11, rsi
    r11 = v4007;

    // 0x141550712: add r11, rcx
    r11 = v4015;

    // 0x141550750: mov rax, r9
    rax = v3695;

    // 0x141550753: sub rax, rdi
    rax = v4095;

    // 0x141550759: imul rcx, r14
    rcx = v4105;

    // 0x141550773: add rcx, rdi
    rcx = v4113;

    // 0x14155077a: add rcx, rdx
    rcx = v4150;

    // 0x14155077d: sub rsi, rdx
    rsi = v4142;

    // 0x141550791: add rax, rcx
    rax = v4162;

    // 0x1415507a5: mov r15, qword ptr [rbp - 0x58]
    r15 = v3084;

    // 0x1415507a9: mov rdi, r15
    rdi = v4213;

    // 0x1415507ac: xor rdi, rdx
    rdi = v4211;

    // 0x1415507b3: mov rcx, rdi
    rcx = v4224;

    // 0x1415507ba: mov rsi, rdi
    rsi = v4224;

    // 0x1415507ce: mov r9, r15
    r9 = v4213;

    // 0x1415507d1: xor r9, rax
    r9 = v4253;

    // 0x1415507d8: mov rcx, r9
    rcx = v4264;

    // 0x1415507df: mov r11, r9
    r11 = v4264;

    // 0x141550811: mov rdi, r15
    rdi = v4213;

    // 0x141550814: xor rdi, rax
    rdi = v4332;

    // 0x14155081b: mov rcx, rdi
    rcx = v4343;

    // 0x141550822: mov r9, rdi
    r9 = v4343;

    // 0x14155084d: mov r9, r15
    r9 = v4213;

    // 0x141550850: xor r9, rdi
    r9 = v4399;

    // 0x141550857: mov rcx, r9
    rcx = v4410;

    // 0x14155085e: mov r11, r9
    r11 = v4410;

    // 0x141550892: mov r9, r15
    r9 = v4213;

    // 0x141550895: xor r9, rax
    r9 = v4482;

    // 0x14155089c: mov rcx, r9
    rcx = v4493;

    // 0x1415508a3: mov r11, r9
    r11 = v4493;

    // 0x1415508c9: mov r8, rcx
    r8 = v4557;

    // 0x1415508d6: mov rsi, r15
    rsi = v4213;

    // 0x1415508d9: xor rsi, rax
    rsi = v4561;

    // 0x1415508e0: mov rcx, rsi
    rcx = v4572;

    // 0x1415508e7: mov r9, rsi
    r9 = v4572;

    // 0x14155090c: mov rdi, r15
    rdi = v4213;

    // 0x14155090f: xor rdi, rax
    rdi = v4630;

    // 0x141550916: mov rcx, rdi
    rcx = v4641;

    // 0x14155091d: mov rsi, rdi
    rsi = v4641;

    // 0x14155093b: mov rdi, r15
    rdi = v4213;

    // 0x14155093e: xor rdi, rax
    rdi = v4688;

    // 0x141550945: mov rcx, rdi
    rcx = v4699;

    // 0x14155094c: mov r11, rdi
    r11 = v4699;

    // 0x14155099b: sub rdi, rdx
    rdi = v4801;

    // 0x14155099e: imul rdi, r8
    rdi = v4803;

    // 0x1415509b2: mov r8, r15
    r8 = v4213;

    // 0x1415509b5: mov r11, r15
    r11 = v4213;

    // 0x1415509b8: xor r11, r9
    r11 = v4824;

    // 0x1415509bf: mov rcx, r11
    rcx = v4837;

    // 0x1415509c6: mov rbx, r11
    rbx = v4837;

    // 0x1415509f8: mov r9, rcx
    r9 = v4907;

    // 0x141550a09: xor r8, rax
    r8 = v4927;

    // 0x141550a10: mov rcx, r8
    rcx = v4936;

    // 0x141550a17: mov r11, r8
    r11 = v4936;

    // 0x141550a32: add rdi, rdx
    rdi = v4811;

    // 0x141550a35: mov rcx, r11
    rcx = v4976;

    // 0x141550a56: mov r12, qword ptr [rbp - 0x30]
    r12 = v3136;

    // 0x141550a5a: mov r8, r12
    r8 = v5028;

    // 0x141550a5d: xor r8, rdx
    r8 = t1;

    // 0x141550a60: imul r8, rdx
    r8 = t2;

    // 0x141550a64: mov rcx, r8
    rcx = v5039;

    // 0x141550a67: shr rcx, 0x3c
    rcx = t3;

    // 0x141550a6b: mov rsi, r8
    rsi = v5039;

    // 0x141550a6e: shr rsi, 0x20
    rsi = t4;

    // 0x141550a72: shr rsi, cl
    rsi = t5;

    // 0x141550a75: add r15, rdi
    r15 = v4994;

    // 0x141550a78: xor rsi, r8
    rsi = t6;

    // 0x141550a7b: imul rsi, rdx
    rsi = t7;

    // 0x141550a89: mov rdi, r12
    rdi = v5028;

    // 0x141550a8c: xor rdi, rdx
    rdi = t8;

    // 0x141550a8f: imul rdi, rdx
    rdi = t9;

    // 0x141550a93: mov rcx, rdi
    rcx = v5098;

    // 0x141550a96: shr rcx, 0x3c
    rcx = t10;

    // 0x141550a9a: mov r8, rdi
    r8 = v5098;

    // 0x141550a9d: shr r8, 0x20
    r8 = t11;

    // 0x141550aa1: shr r8, cl
    r8 = t12;

    // 0x141550aa4: xor r8, rdi
    r8 = t13;

    // 0x141550aa7: imul r8, rdx
    r8 = t14;

    // 0x141550aab: xor r8, rsi
    r8 = t15;

    // 0x141550ab8: xor rcx, r8
    rcx = t16;

    // 0x141550abb: mov r9, rcx
    r9 = v5147;

    // 0x141550acf: mov rdi, r12
    rdi = v5028;

    // 0x141550ad2: xor rdi, rdx
    rdi = t17;

    // 0x141550ad5: imul rdi, rdx
    rdi = t18;

    // 0x141550ad9: mov rcx, rdi
    rcx = v5178;

    // 0x141550adc: shr rcx, 0x3c
    rcx = t19;

    // 0x141550ae0: mov r8, rdi
    r8 = v5178;

    // 0x141550ae3: shr r8, 0x20
    r8 = t20;

    // 0x141550ae7: shr r8, cl
    r8 = t21;

    // 0x141550aea: xor r8, rdi
    r8 = t22;

    // 0x141550aed: imul r8, rdx
    r8 = t23;

    // 0x141550af1: xor r8, rsi
    r8 = t24;

    // 0x141550afe: xor rdi, r8
    rdi = t25;

    // 0x141550b0b: mov r14, r10
    r14 = v2805;

    // 0x141550b29: mov rcx, r9
    rcx = v5154;

    // 0x141550b2c: or rcx, rdi
    rcx = t26;

    // 0x141550b2f: sete bl
    rbx = t27;

    // 0x141550b3f: mov r8, r12
    r8 = v5028;

    // 0x141550b42: xor r8, rdi
    r8 = t28;

    // 0x141550b45: imul r8, rdi
    r8 = t29;

    // 0x141550b49: mov rcx, r8
    rcx = v5312;

    // 0x141550b4c: shr rcx, 0x3c
    rcx = t30;

    // 0x141550b50: mov r9, r8
    r9 = v5312;

    // 0x141550b53: shr r9, 0x20
    r9 = t31;

    // 0x141550b57: shr r9, cl
    r9 = t32;

    // 0x141550b5a: xor r9, r8
    r9 = t33;

    // 0x141550b5d: imul r9, rdi
    r9 = t34;

    // 0x141550b61: xor r9, rsi
    r9 = t35;

    // 0x141550b6e: xor rax, r9
    rax = t36;

    // 0x141550b7e: sete r10b
    r10 = t37;

    // 0x141550b92: mov r8, r12
    r8 = v5028;

    // 0x141550b95: xor r8, rdi
    r8 = t38;

    // 0x141550b98: imul r8, rdi
    r8 = t39;

    // 0x141550b9c: mov rcx, r8
    rcx = v5403;

    // 0x141550b9f: shr rcx, 0x3c
    rcx = t40;

    // 0x141550ba3: mov r9, r8
    r9 = v5403;

    // 0x141550ba6: shr r9, 0x20
    r9 = t41;

    // 0x141550baa: shr r9, cl
    r9 = t42;

    // 0x141550bad: xor r9, r8
    r9 = t43;

    // 0x141550bb0: imul r9, rdi
    r9 = t44;

    // 0x141550bb4: xor r9, rsi
    r9 = t45;

    // 0x141550bb7: sub r9, r15
    r9 = t46;

    // 0x141550bba: sub r9, rdx
    r9 = v5450;

    // 0x141550bc7: add rsi, r9
    rsi = t47;

    // 0x141550bd4: mov r13, qword ptr [rbp - 0x18]
    r13 = v3032;

    // 0x141550bd8: mov rdi, r13
    rdi = v5478;

    // 0x141550bdb: xor rdi, r9
    rdi = t48;

    // 0x141550bde: imul rdi, r9
    rdi = t49;

    // 0x141550be2: mov rcx, rdi
    rcx = v5489;

    // 0x141550be5: shr rcx, 0x3c
    rcx = t50;

    // 0x141550be9: mov r8, rdi
    r8 = v5489;

    // 0x141550bec: shr r8, 0x20
    r8 = t51;

    // 0x141550bf0: shr r8, cl
    r8 = t52;

    // 0x141550bf3: xor r8, rdi
    r8 = t53;

    // 0x141550c00: mov rbx, r13
    rbx = v5478;

    // 0x141550c03: xor rbx, r11
    rbx = t54;

    // 0x141550c06: imul rbx, r11
    rbx = t55;

    // 0x141550c0a: mov rcx, rbx
    rcx = v5536;

    // 0x141550c0d: shr rcx, 0x3c
    rcx = t56;

    // 0x141550c11: mov rdi, rbx
    rdi = v5536;

    // 0x141550c14: shr rdi, 0x20
    rdi = t57;

    // 0x141550c18: shr rdi, cl
    rdi = t58;

    // 0x141550c1b: imul r8, r9
    r8 = t59;

    // 0x141550c1f: xor rdi, rbx
    rdi = t60;

    // 0x141550c22: imul rdi, r11
    rdi = t61;

    // 0x141550c26: xor r8, rdi
    r8 = t62;

    // 0x141550c33: mov r11, r13
    r11 = v5478;

    // 0x141550c36: xor r11, r9
    r11 = t63;

    // 0x141550c39: imul r11, r9
    r11 = t64;

    // 0x141550c3d: mov rcx, r11
    rcx = v5598;

    // 0x141550c40: shr rcx, 0x3c
    rcx = t65;

    // 0x141550c44: mov rbx, r11
    rbx = v5598;

    // 0x141550c47: shr rbx, 0x20
    rbx = t66;

    // 0x141550c4b: shr rbx, cl
    rbx = t67;

    // 0x141550c58: xor rcx, r8
    rcx = t68;

    // 0x141550c5b: xor rbx, r11
    rbx = t69;

    // 0x141550c5e: imul rbx, r9
    rbx = t70;

    // 0x141550c62: xor rbx, rdi
    rbx = t71;

    // 0x141550c6f: xor r11, rbx
    r11 = t72;

    // 0x141550c72: or r11, rcx
    r11 = t73;

    // 0x141550c7f: mov r9, r13
    r9 = v5478;

    // 0x141550c82: xor r9, r8
    r9 = t74;

    // 0x141550c85: imul r9, r8
    r9 = t75;

    // 0x141550c89: mov rcx, r9
    rcx = v5681;

    // 0x141550c8c: shr rcx, 0x3c
    rcx = t76;

    // 0x141550c90: mov rbx, r9
    rbx = v5681;

    // 0x141550c93: shr rbx, 0x20
    rbx = t77;

    // 0x141550c97: shr rbx, cl
    rbx = t78;

    // 0x141550c9a: xor rbx, r9
    rbx = t79;

    // 0x141550c9d: imul rbx, r8
    rbx = t80;

    // 0x141550ca1: xor rbx, rdi
    rbx = t81;

    // 0x141550cae: xor rcx, rbx
    rcx = t82;

    // 0x141550cb1: mov r12, r10
    r12 = v5385;

    // 0x141550cbf: mov rax, qword ptr [rbp - 0x38]
    rax = v3957;

    // 0x141550ccc: add r8, r15
    r8 = v5068;

    // 0x141550ceb: or rcx, r11
    rcx = t83;

    // 0x141550cee: sete r10b
    r10 = t84;

    // 0x141550cfc: mov rbx, r13
    rbx = v5478;

    // 0x141550cff: xor rbx, r11
    rbx = t85;

    // 0x141550d02: imul rbx, r11
    rbx = t86;

    // 0x141550d06: mov rcx, rbx
    rcx = v5829;

    // 0x141550d09: mov r13, rbx
    r13 = v5829;

    // 0x141550d0c: shr rcx, 0x3c
    rcx = t87;

    // 0x141550d10: shr rbx, 0x20
    rbx = t88;

    // 0x141550d14: shr rbx, cl
    rbx = t89;

    // 0x141550d1a: xor rbx, r13
    rbx = t90;

    // 0x141550d1d: imul rbx, r11
    rbx = t91;

    // 0x141550d21: xor rbx, rdi
    rbx = t92;

    // 0x141550d24: sub rbx, r15
    rbx = t93;

    // 0x141550d27: sub rbx, rdx
    rbx = v5883;

    // 0x141550d2a: sub rbx, rsi
    rbx = v5891;

    // 0x141550d2d: sub rbx, r9
    rbx = v5899;

    // 0x141550d3a: add rdx, rbx
    rdx = t94;

    // 0x141550d44: add r8, r9
    r8 = v5925;

    // 0x141550d54: mov rsi, rax
    rsi = v5943;

    // 0x141550d68: mov rax, qword ptr [rbp - 0x80]
    rax = v3739;

    // 0x141550d6f: add rsi, rdx
    rsi = v5951;

    // 0x141550d76: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3110;

    // 0x141550d7a: sub rax, rcx
    rax = t95;

    // 0x141550d7d: imul rax, qword ptr [rbp - 0x78]
    rax = v6015;

    // 0x141550d82: add rax, rcx
    rax = t96;

    // 0x141550dc0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3123;

    // 0x141550dc4: xor r11, rdx
    r11 = t97;

    // 0x141550dc7: xor rcx, rdx
    rcx = t98;

    // 0x141550dca: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2985;

    // 0x141550dce: sub rsi, rax
    rsi = t99;

    // 0x141550dd1: mov r13, qword ptr [rbp - 0x70]
    r13 = v4907;

    // 0x141550dd5: mov rdx, r13
    rdx = v6110;

    // 0x141550ddc: or r12, qword ptr [rbp - 0x28]
    r12 = v5266;

    // 0x141550de4: sub r11, rax
    r11 = t100;

    // 0x141550de7: sub r11, rdx
    r11 = v6136;

    // 0x141550dee: sub rcx, rax
    rcx = t101;

    // 0x141550df1: sub rcx, rdx
    rcx = v6156;

    // 0x141550df4: sub rcx, r11
    rcx = v6164;

    // 0x141550df7: add r11, rdx
    r11 = v6114;

    // 0x141550dfa: sub rsi, r11
    rsi = v6102;

    // 0x141550dfd: add r11, rax
    r11 = v6027;

    // 0x141550e05: sub rsi, rcx
    rsi = v6188;

    // 0x141550e08: add r11, rcx
    r11 = v6196;

    // 0x141550e0f: add r11, rsi
    r11 = v6216;

    // 0x141550e17: mov r15, qword ptr [rbp - 0x58]
    r15 = v3084;

    // 0x141550e1b: mov r10, r15
    r10 = v6238;

    // 0x141550e21: mov rbx, r15
    rbx = v6238;

    // 0x141550e32: mov rcx, r8
    rcx = v6265;

    // 0x141550e40: mov r9, rax
    r9 = v6278;

    // 0x141550e4e: add r9, rdx
    r9 = v6291;

    // 0x141550e51: mov rsi, r9
    rsi = v6295;

    // 0x141550e54: add r9, rcx
    r9 = v6271;

    // 0x141550e61: mov r14, r9
    r14 = v6305;

    // 0x141550e67: add r14, r14
    r14 = v6317;

    // 0x141550e74: add rdi, r9
    rdi = v6332;

    // 0x141550e77: mov rcx, rdi
    rcx = v6334;

    // 0x141550e7a: sub rdi, r14
    rdi = v6334;

    // 0x141550e91: mov rbx, r15
    rbx = v6238;

    // 0x141550eaa: mov r10, qword ptr [rbp - 0x60]
    r10 = v3006;

    // 0x141550eae: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3136;

    // 0x141550eb2: sub r10, rbx
    r10 = t102;

    // 0x141550eca: mov r8, qword ptr [rbp - 0x68]
    r8 = v2911;

    // 0x141550ece: or r8, r14
    r8 = v6455;

    // 0x141550ed5: mov r12, r8
    r12 = v6475;

    // 0x141550ed8: or r12, r13
    r12 = v6110;

    // 0x141550eea: add rbx, r12
    rbx = v6421;

    // 0x141550eed: mov r12, rbx
    r12 = v6528;

    // 0x141550f04: mov rbx, r9
    rbx = v6305;

    // 0x141550f17: mov r8, r10
    r8 = v6558;

    // 0x141550f61: sub rdi, r12
    rdi = t103;

    // 0x141550f64: add rdi, r8
    rdi = t104;

    // 0x141550f6c: mov rsi, r15
    rsi = v6238;

    // 0x141550f72: mov rdx, r15
    rdx = v6238;

    // 0x141550f83: mov rcx, r9
    rcx = v6761;

    // 0x141550f91: mov rax, r8
    rax = v6774;

    // 0x141550f9f: add rax, r12
    rax = v6787;

    // 0x141550fa2: mov r13, rax
    r13 = v6791;

    // 0x141550fa5: add rax, rcx
    rax = v6767;

    // 0x141550fb8: mov rbx, rax
    rbx = v6801;

    // 0x141550fc8: mov r14, rax
    r14 = v6801;

    // 0x141550fcb: add rax, r10
    rax = v6827;

    // 0x141550fce: add rbx, rbx
    rbx = v6829;

    // 0x141550fd1: mov r10, rax
    r10 = v6838;

    // 0x141550fd4: sub rax, rbx
    rax = v6838;

    // 0x141551020: mov rdx, rcx
    rdx = v6818;

    // 0x14155105e: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4038;

    // 0x141551065: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4192;

    // 0x14155107d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6528;

    // 0x141551081: sub rax, rcx
    rax = t105;

    // 0x141551084: add rax, rdx
    rax = t106;

    // 0x141551087: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6423;

    // 0x14155108b: sub rdx, qword ptr [rbp - 0xa0]
    rdx = v7135;

    // 0x141551092: add rcx, rdi
    rcx = v7117;

    // 0x141551095: sub rax, rdi
    rax = v7127;

    // 0x141551098: sub rdx, rdi
    rdx = v7137;

    // 0x14155109b: mov r15, qword ptr [rbp - 0x10]
    r15 = v5785;

    // 0x1415510a3: add rcx, rax
    rcx = v7145;

    // 0x1415510a6: sub rdx, rax
    rdx = v7161;

    // 0x1415510a9: mov r13, qword ptr [rbp - 0x38]
    r13 = v5858;

    // 0x1415510b1: add rdx, rcx
    rdx = v7175;

    // 0x1415510b4: mov rdi, rdx
    rdi = v7197;

    // 0x1415510c1: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5247;

    // 0x1415510cb: mov rax, qword ptr [rbp - 0x88]
    rax = v3019;

    // 0x1415510d2: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2892;

    // 0x1415510df: mov rdx, rax
    rdx = v7230;

    // 0x1415510ef: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5361;

    // 0x1415510f6: or r8, qword ptr [rbp - 0xc0]
    r8 = t107;

    // 0x1415510fd: mov rdx, r13
    rdx = v7191;

    // 0x141551100: or rdx, r15
    rdx = v7169;

    // 0x141551107: mov r10, qword ptr [rbp - 0x40]
    r10 = v6442;

    // 0x14155110e: or r8, qword ptr [rbp - 0xc8]
    r8 = t108;

    // 0x141551115: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x14155111c: mov r8, qword ptr [rbp - 0x18]
    r8 = v5994;

    // 0x14155112e: setne bl
    rbx = t109;

    // 0x141551131: or bl, sil
    rbx = t110;

    // 0x141551134: and bl, r10b
    rbx = t111;

    // 0x141551137: movzx esi, bl
    rsi = t112;

    // 0x14155113a: or rsi, rdx
    rsi = v7341;

    // 0x14155113d: imul rsi, rax
    rsi = t113;

    // 0x14155114e: add rsi, rax
    rsi = t114;

    // 0x141551151: add rsi, r9
    rsi = t115;

    // 0x141551159: mov r10, qword ptr [rbp - 0x80]
    r10 = v3739;

    // 0x14155115d: mov rcx, r10
    rcx = v7391;

    // 0x141551160: mov r8, qword ptr [rbp - 0x118]
    r8 = v3045;

    // 0x141551167: or rcx, r8
    rcx = v7395;

    // 0x14155116a: lea rdx, [r10 + r8]
    rdx = v7395;

    // 0x14155116e: mov rsi, rdx
    rsi = v7404;

    // 0x14155117e: mov rdi, r8
    rdi = v7395;

    // 0x141551181: and rdi, rcx
    rdi = t116;

    // 0x141551184: and rsi, rcx
    rsi = t117;

    // 0x141551187: shr r8, 0x27
    r8 = t118;

    // 0x141551192: or ebx, r8d
    rbx = t119;

    // 0x141551198: adc r10d, r8d
    r10 = t120;

    // 0x1415511a1: sbb r10d, ebx
    r10 = t121;

    // 0x1415511a4: shl r10, 0x27
    r10 = t122;

    // 0x1415511a8: or r10, rdx
    r10 = v7499;

    // 0x1415511ab: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6475;

    // 0x1415511af: or rcx, r15
    rcx = v7169;

    // 0x1415511b2: or rcx, qword ptr [rbp - 0x28]
    rcx = v5266;

    // 0x1415511b6: mov r11, qword ptr [rbp - 0x70]
    r11 = v4907;

    // 0x1415511ba: or rcx, r11
    rcx = v7529;

    // 0x1415511bd: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5385;

    // 0x1415511c4: or rdx, r13
    rdx = v7191;

    // 0x1415511c7: or rdx, rcx
    rdx = v7531;

    // 0x1415511ca: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3071;

    // 0x1415511d1: sub rcx, r10
    rcx = t123;

    // 0x1415511d8: mov rsi, rdx
    rsi = v7547;

    // 0x1415511db: add rcx, r10
    rcx = v7506;

    // 0x1415511e6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3084;

    // 0x1415511ea: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3602;

    // 0x1415511f1: sub rcx, rdx
    rcx = v7589;

    // 0x1415511f8: add rcx, rdx
    rcx = v7591;

    // 0x141551210: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3097;

    // 0x141551217: sub rdx, r9
    rdx = t124;

    // 0x14155121a: sub rdx, rcx
    rdx = t125;

    // 0x14155121d: mov rsi, rdx
    rsi = v7643;

    // 0x14155122a: add rdx, rsi
    rdx = t126;

    // 0x14155122d: mov r8, qword ptr [rbp - 0x100]
    r8 = v3925;

    // 0x141551234: or r8, qword ptr [rbp - 0x48]
    r8 = v7663;

    // 0x141551238: or r8, r13
    r8 = v7665;

    // 0x14155123b: imul r8, rdx
    r8 = v7655;

    // 0x14155124c: add r8, rdx
    r8 = t127;

    // 0x14155124f: add r8, r9
    r8 = t128;

    // 0x14155125a: mov rcx, r9
    rcx = v7220;

    // 0x14155125d: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3959;

    // 0x141551264: sub rcx, rdi
    rcx = v7720;

    // 0x14155126d: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3149;

    // 0x141551274: sub rsi, rdi
    rsi = v7748;

    // 0x141551277: mov r9, qword ptr [rbp - 0x50]
    r9 = v6495;

    // 0x14155127f: sub rax, r9
    rax = v7732;

    // 0x141551282: mov r8, qword ptr [rbp - 0x20]
    r8 = v6118;

    // 0x14155128a: sub rcx, r9
    rcx = v7740;

    // 0x14155128d: mov rdx, rcx
    rdx = v7778;

    // 0x141551294: sub rdx, rax
    rdx = v7786;

    // 0x141551297: add rdi, rcx
    rdi = v7788;

    // 0x14155129a: sub rsi, rcx
    rsi = v7750;

    // 0x1415512a1: add rdi, rdx
    rdi = v7814;

    // 0x1415512a4: sub rsi, rdx
    rsi = v7806;

    // 0x1415512ab: add rsi, rdi
    rsi = v7818;

    // 0x1415512e0: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4601;

    // 0x141551303: add rcx, rdx
    rcx = v7900;

    // 0x141551306: imul rcx, qword ptr [rbp - 0x78]
    rcx = v7902;

    // 0x14155131f: sub rdx, rsi
    rdx = v7914;

    // 0x141551333: sub rdx, rdi
    rdx = v7936;

    // 0x141551347: sub rdx, r8
    rdx = v7958;

    // 0x14155135b: add rax, qword ptr [rbp - 0x90]
    rax = v3058;

    // 0x141551365: add rax, rsi
    rax = v8010;

    // 0x141551368: add rax, rdi
    rax = v8018;

    // 0x14155136b: add rax, r8
    rax = v8026;

    // 0x14155136e: add rax, r9
    rax = v8034;

    // 0x141551389: pop rbp
    rbp = v2057;

    // 0x1403f869a: mov rsp, r12
    rsp = v7286;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6228;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7205;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7372;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v7570;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7605;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7701;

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
    rdx = v7838;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8100;

    // 0x14014ff7b: mov rax, rcx
    rax = v8094;

    // 0x14014ff88: mov r10, rsi
    r10 = v8228;

    // 0x14014ff8b: imul r10, r8
    r10 = t129;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8236;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t130;

    // 0x14014ff96: mov rcx, r10
    rcx = v8236;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t131;

    // 0x14014ff9d: shr rbx, cl
    rbx = t132;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8150;

    // 0x14014ffa3: xor rbx, r10
    rbx = t133;

    // 0x14014ffa6: imul rbx, r8
    rbx = t134;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t135;

    // 0x14014ffad: shl rax, 0x30
    rax = t136;

    // 0x14014ffb1: or rax, r9
    rax = t137;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t138;

    // 0x14014ffc9: neg rcx
    rcx = t139;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t140;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t141;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t142;

    // 0x14014fff8: imul rdx, rbx
    rdx = t143;

    // 0x140150003: sub r9, rdx
    r9 = t144;

    // 0x140150006: mov rdx, rax
    rdx = v8292;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t145;
    *(uint8_t*)0x7fff001fee4e = t146;
    *(uint8_t*)0x7fff001fee4d = t147;
    *(uint8_t*)0x7fff001fee4c = t148;
    *(uint8_t*)0x7fff001fee4b = t149;
    *(uint8_t*)0x7fff001fee4a = t150;
    *(uint8_t*)0x7fff001fee49 = t151;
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
    *(uint8_t*)0x7fff001fee77 = t152;
    *(uint8_t*)0x7fff001fee76 = t153;
    *(uint8_t*)0x7fff001fee75 = t154;
    *(uint8_t*)0x7fff001fee74 = t155;
    *(uint8_t*)0x7fff001fee73 = t156;
    *(uint8_t*)0x7fff001fee72 = t157;
    *(uint8_t*)0x7fff001fee71 = t158;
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
    *(uint8_t*)0x7fff001fee97 = t159;
    *(uint8_t*)0x7fff001fee96 = t160;
    *(uint8_t*)0x7fff001fee95 = t161;
    *(uint8_t*)0x7fff001fee94 = t162;
    *(uint8_t*)0x7fff001fee93 = t163;
    *(uint8_t*)0x7fff001fee92 = t164;
    *(uint8_t*)0x7fff001fee91 = t165;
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
    *(uint8_t*)0x7fff001feecf = t166;
    *(uint8_t*)0x7fff001feece = t167;
    *(uint8_t*)0x7fff001feecd = t168;
    *(uint8_t*)0x7fff001feecc = t169;
    *(uint8_t*)0x7fff001feecb = t170;
    *(uint8_t*)0x7fff001feeca = t171;
    *(uint8_t*)0x7fff001feec9 = t172;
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
    *(uint8_t*)0x7fff001fee27 = t173;
    *(uint8_t*)0x7fff001fee26 = t174;
    *(uint8_t*)0x7fff001fee25 = t175;
    *(uint8_t*)0x7fff001fee24 = t176;
    *(uint8_t*)0x7fff001fee23 = t177;
    *(uint8_t*)0x7fff001fee22 = t178;
    *(uint8_t*)0x7fff001fee21 = t179;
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
    *(uint8_t*)0x7fff001fef2f = t180;
    *(uint8_t*)0x7fff001fef2e = t181;
    *(uint8_t*)0x7fff001fef2d = t182;
    *(uint8_t*)0x7fff001fef2c = t183;
    *(uint8_t*)0x7fff001fef2b = t184;
    *(uint8_t*)0x7fff001fef2a = t185;
    *(uint8_t*)0x7fff001fef29 = t186;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t187;
    *(uint8_t*)0x7fff001fef3e = t188;
    *(uint8_t*)0x7fff001fef3d = t189;
    *(uint8_t*)0x7fff001fef3c = t190;
    *(uint8_t*)0x7fff001fef3b = t191;
    *(uint8_t*)0x7fff001fef3a = t192;
    *(uint8_t*)0x7fff001fef39 = t193;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t194;
    *(uint8_t*)0x7fff001fef46 = t195;
    *(uint8_t*)0x7fff001fef45 = t196;
    *(uint8_t*)0x7fff001fef44 = t197;
    *(uint8_t*)0x7fff001fef43 = t198;
    *(uint8_t*)0x7fff001fef42 = t199;
    *(uint8_t*)0x7fff001fef41 = t200;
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
    *(uint8_t*)0x7fff001fef67 = t201;
    *(uint8_t*)0x7fff001fef66 = t202;
    *(uint8_t*)0x7fff001fef65 = t203;
    *(uint8_t*)0x7fff001fef64 = t204;
    *(uint8_t*)0x7fff001fef63 = t205;
    *(uint8_t*)0x7fff001fef62 = t206;
    *(uint8_t*)0x7fff001fef61 = t207;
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
    *(uint8_t*)0x7fff001fef97 = t208;
    *(uint8_t*)0x7fff001fef96 = t209;
    *(uint8_t*)0x7fff001fef95 = t210;
    *(uint8_t*)0x7fff001fef94 = t211;
    *(uint8_t*)0x7fff001fef93 = t212;
    *(uint8_t*)0x7fff001fef92 = t213;
    *(uint8_t*)0x7fff001fef91 = t214;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t215;
    *(uint8_t*)0x7fff001fef9e = t216;
    *(uint8_t*)0x7fff001fef9d = t217;
    *(uint8_t*)0x7fff001fef9c = t218;
    *(uint8_t*)0x7fff001fef9b = t219;
    *(uint8_t*)0x7fff001fef9a = t220;
    *(uint8_t*)0x7fff001fef99 = t221;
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
    *(uint8_t*)0x7fff001fefb7 = t222;
    *(uint8_t*)0x7fff001fefb6 = t223;
    *(uint8_t*)0x7fff001fefb5 = t224;
    *(uint8_t*)0x7fff001fefb4 = t225;
    *(uint8_t*)0x7fff001fefb3 = t226;
    *(uint8_t*)0x7fff001fefb2 = t227;
    *(uint8_t*)0x7fff001fefb1 = t228;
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

    // 0x14044bda1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fa5620: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fa5631: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141550285: push rbp
    *(uint8_t*)0x7fff001fee37 = t201;
    *(uint8_t*)0x7fff001fee36 = t202;
    *(uint8_t*)0x7fff001fee35 = t203;
    *(uint8_t*)0x7fff001fee34 = t204;
    *(uint8_t*)0x7fff001fee33 = t205;
    *(uint8_t*)0x7fff001fee32 = t206;
    *(uint8_t*)0x7fff001fee31 = t207;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141550294: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xe1;
    *(uint8_t*)0x7fff001fed9e = 0x7a;
    *(uint8_t*)0x7fff001fed9d = 0x4d;
    *(uint8_t*)0x7fff001fed9c = 0x7e;
    *(uint8_t*)0x7fff001fed9b = 0xd5;
    *(uint8_t*)0x7fff001fed9a = 0x1b;
    *(uint8_t*)0x7fff001fed99 = 0xae;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1415502ba: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe8409abe6e3f61b3;

    // 0x1415502bd: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1415502cd: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe8409abe6e3f61b4;

    // 0x1415502d6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2847;

    // 0x1415502e6: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xabef29a5fbb8c98;

    // 0x1415502ec: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2879;

    // 0x141550304: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xabef29a5fbb8c97;

    // 0x14155030a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2911;

    // 0x141550343: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t229;
    *(uint8_t*)0x7fff001fee16 = t230;
    *(uint8_t*)0x7fff001fee15 = t231;
    *(uint8_t*)0x7fff001fee14 = t232;
    *(uint8_t*)0x7fff001fee13 = t233;
    *(uint8_t*)0x7fff001fee12 = t234;
    *(uint8_t*)0x7fff001fee11 = t235;
    *(uint64_t*)0x7fff001fee10 = v2985;

    // 0x141550347: cmp dword ptr [r12 + 0xf8], 0
    *(bytes<0>*)<sym> = t236;

    // 0x141550355: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t237;
    *(uint8_t*)0x7fff001fedd6 = t238;
    *(uint8_t*)0x7fff001fedd5 = t239;
    *(uint8_t*)0x7fff001fedd4 = t240;
    *(uint8_t*)0x7fff001fedd3 = t241;
    *(uint8_t*)0x7fff001fedd2 = t242;
    *(uint8_t*)0x7fff001fedd1 = t243;
    *(uint64_t*)0x7fff001fedd0 = v3006;

    // 0x14155035e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v3019;

    // 0x14155036a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t244;
    *(uint8_t*)0x7fff001fee1e = t245;
    *(uint8_t*)0x7fff001fee1d = t246;
    *(uint8_t*)0x7fff001fee1c = t247;
    *(uint8_t*)0x7fff001fee1b = t248;
    *(uint8_t*)0x7fff001fee1a = t249;
    *(uint8_t*)0x7fff001fee19 = t250;
    *(uint64_t*)0x7fff001fee18 = v3032;

    // 0x141550376: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t251;
    *(uint8_t*)0x7fff001fed1e = t252;
    *(uint8_t*)0x7fff001fed1d = t253;
    *(uint8_t*)0x7fff001fed1c = t254;
    *(uint8_t*)0x7fff001fed1b = t255;
    *(uint8_t*)0x7fff001fed1a = t256;
    *(uint8_t*)0x7fff001fed19 = t257;
    *(uint64_t*)0x7fff001fed18 = v3045;

    // 0x141550385: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3058;

    // 0x141550394: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t258;
    *(uint8_t*)0x7fff001fed16 = t259;
    *(uint8_t*)0x7fff001fed15 = t260;
    *(uint8_t*)0x7fff001fed14 = t261;
    *(uint8_t*)0x7fff001fed13 = t262;
    *(uint8_t*)0x7fff001fed12 = t263;
    *(uint8_t*)0x7fff001fed11 = t264;
    *(uint64_t*)0x7fff001fed10 = v3071;

    // 0x1415503a3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3084;

    // 0x1415503af: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t265;
    *(uint8_t*)0x7fff001fed0e = t266;
    *(uint8_t*)0x7fff001fed0d = t267;
    *(uint8_t*)0x7fff001fed0c = t268;
    *(uint8_t*)0x7fff001fed0b = t269;
    *(uint8_t*)0x7fff001fed0a = t270;
    *(uint8_t*)0x7fff001fed09 = t271;
    *(uint64_t*)0x7fff001fed08 = v3097;

    // 0x1415503be: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t272;
    *(uint8_t*)0x7fff001fedee = t273;
    *(uint8_t*)0x7fff001feded = t274;
    *(uint8_t*)0x7fff001fedec = t275;
    *(uint8_t*)0x7fff001fedeb = t276;
    *(uint8_t*)0x7fff001fedea = t277;
    *(uint8_t*)0x7fff001fede9 = t278;
    *(uint64_t*)0x7fff001fede8 = v3110;

    // 0x1415503ca: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t279;
    *(uint8_t*)0x7fff001fede6 = t280;
    *(uint8_t*)0x7fff001fede5 = t281;
    *(uint8_t*)0x7fff001fede4 = t282;
    *(uint8_t*)0x7fff001fede3 = t283;
    *(uint8_t*)0x7fff001fede2 = t284;
    *(uint8_t*)0x7fff001fede1 = t285;
    *(uint64_t*)0x7fff001fede0 = v3123;

    // 0x1415503d6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t286;
    *(uint8_t*)0x7fff001fee06 = t287;
    *(uint8_t*)0x7fff001fee05 = t288;
    *(uint8_t*)0x7fff001fee04 = t289;
    *(uint8_t*)0x7fff001fee03 = t290;
    *(uint8_t*)0x7fff001fee02 = t291;
    *(uint8_t*)0x7fff001fee01 = t292;
    *(uint64_t*)0x7fff001fee00 = v3136;

    // 0x1415503e2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t293;
    *(uint8_t*)0x7fff001fed06 = t294;
    *(uint8_t*)0x7fff001fed05 = t295;
    *(uint8_t*)0x7fff001fed04 = t296;
    *(uint8_t*)0x7fff001fed03 = t297;
    *(uint8_t*)0x7fff001fed02 = t298;
    *(uint8_t*)0x7fff001fed01 = t299;
    *(uint64_t*)0x7fff001fed00 = v3149;

    // 0x1415503f3: setns byte ptr [r9 + rcx]
    *(uint8_t*)0x7fff001ff03d = t300;
    *(uint8_t*)0x7fff001ff03d = t300;

    // 0x14155045e: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x14155054e: setne byte ptr [rax + r9]
    *(uint8_t*)0x7fff001ff03c = 0x0;

    // 0x14155058b: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3602;

    // 0x1415505b6: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2892;

    // 0x1415505ca: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v3602;

    // 0x14155060d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3739;

    // 0x1415506b5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5e41f942a465020f;

    // 0x1415506bc: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3925;

    // 0x1415506cf: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5e41f942a4650210;

    // 0x1415506dd: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3959;

    // 0x14155070e: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3957;

    // 0x141550715: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xe1;
    *(uint8_t*)0x7fff001fed4e = 0x79;
    *(uint8_t*)0x7fff001fed4d = 0xe0;
    *(uint8_t*)0x7fff001fed4c = 0xce;
    *(uint8_t*)0x7fff001fed4b = 0xe9;
    *(uint8_t*)0x7fff001fed4a = 0x18;
    *(uint8_t*)0x7fff001fed49 = 0xdb;
    *(uint64_t*)0x7fff001fed48 = v4038;

    // 0x141550794: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x14;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v4192;

    // 0x1415508c3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4d8ee3b1094fa100;

    // 0x1415508f4: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4601;

    // 0x14155098d: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4783;

    // 0x1415509e7: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbf56712c0a268219;

    // 0x1415509fb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4907;

    // 0x141550a2b: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x17;
    *(uint8_t*)0x7fff001fed66 = 0x8b;
    *(uint8_t*)0x7fff001fed65 = 0x4b;
    *(uint8_t*)0x7fff001fed64 = 0x80;
    *(uint8_t*)0x7fff001fed63 = 0xa2;
    *(uint8_t*)0x7fff001fed62 = 0x24;
    *(uint8_t*)0x7fff001fed61 = 0xe1;
    *(uint64_t*)0x7fff001fed60 = v4976;

    // 0x141550abe: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t301;
    *(uint8_t*)0x7fff001fed6e = t302;
    *(uint8_t*)0x7fff001fed6d = t303;
    *(uint8_t*)0x7fff001fed6c = t304;
    *(uint8_t*)0x7fff001fed6b = t305;
    *(uint8_t*)0x7fff001fed6a = t306;
    *(uint8_t*)0x7fff001fed69 = t307;
    *(uint64_t*)0x7fff001fed68 = v5147;

    // 0x141550b01: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t308;
    *(uint8_t*)0x7fff001fed76 = t309;
    *(uint8_t*)0x7fff001fed75 = t310;
    *(uint8_t*)0x7fff001fed74 = t311;
    *(uint8_t*)0x7fff001fed73 = t312;
    *(uint8_t*)0x7fff001fed72 = t313;
    *(uint8_t*)0x7fff001fed71 = t314;
    *(uint64_t*)0x7fff001fed70 = v5227;

    // 0x141550b21: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5266;

    // 0x141550b71: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t315;
    *(uint8_t*)0x7fff001fed7e = t316;
    *(uint8_t*)0x7fff001fed7d = t317;
    *(uint8_t*)0x7fff001fed7c = t318;
    *(uint8_t*)0x7fff001fed7b = t319;
    *(uint8_t*)0x7fff001fed7a = t320;
    *(uint8_t*)0x7fff001fed79 = t321;
    *(uint64_t*)0x7fff001fed78 = v5361;

    // 0x141550cb4: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5385;

    // 0x141550ce0: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5785;

    // 0x141550d5b: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5858;

    // 0x141550d72: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x4d;
    *(uint8_t*)0x7fff001fee1e = 0xfe;
    *(uint8_t*)0x7fff001fee1d = 0xe4;
    *(uint8_t*)0x7fff001fee1c = 0x45;
    *(uint8_t*)0x7fff001fee1b = 0x89;
    *(uint8_t*)0x7fff001fee1a = 0xf7;
    *(uint8_t*)0x7fff001fee19 = 0x25;
    *(uint64_t*)0x7fff001fee18 = v5994;

    // 0x141550d92: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x24;
    *(uint8_t*)0x7fff001fed8e = 0x7e;
    *(uint8_t*)0x7fff001fed8d = 0x9c;
    *(uint8_t*)0x7fff001fed8c = 0xcc;
    *(uint8_t*)0x7fff001fed8b = 0x29;
    *(uint8_t*)0x7fff001fed8a = 0xa6;
    *(uint8_t*)0x7fff001fed89 = 0xc4;
    *(uint64_t*)0x7fff001fed88 = v5247;

    // 0x141550de0: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6118;

    // 0x141550eb5: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t322;
    *(uint8_t*)0x7fff001fedd6 = t323;
    *(uint8_t*)0x7fff001fedd5 = t324;
    *(uint8_t*)0x7fff001fedd4 = t325;
    *(uint8_t*)0x7fff001fedd3 = t326;
    *(uint8_t*)0x7fff001fedd2 = t327;
    *(uint8_t*)0x7fff001fedd1 = t328;
    *(uint64_t*)0x7fff001fedd0 = v6423;

    // 0x141550ebe: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6442;

    // 0x141550ec6: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6455;

    // 0x141550ed1: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6475;

    // 0x141550edb: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6495;

    // 0x141550ee3: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6513;

    // 0x141550ef0: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t329;
    *(uint8_t*)0x7fff001fee06 = t330;
    *(uint8_t*)0x7fff001fee05 = t331;
    *(uint8_t*)0x7fff001fee04 = t332;
    *(uint8_t*)0x7fff001fee03 = t333;
    *(uint8_t*)0x7fff001fee02 = t334;
    *(uint8_t*)0x7fff001fee01 = t335;
    *(uint64_t*)0x7fff001fee00 = v6528;

    // 0x141550f21: cmp rdx, rsi
    *(bytes<0>*)<sym> = v6291;

    // 0x141550f28: cmp r10, rsi
    *(bytes<0>*)<sym> = v6558;

    // 0x141550f47: cmp rcx, rbx
    *(bytes<0>*)<sym> = v6576;

    // 0x141550f50: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141550ff1: cmp rax, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141551029: cmp r12, r13
    *(bytes<0>*)<sym> = v6787;

    // 0x141551030: cmp rcx, r13
    *(bytes<0>*)<sym> = v6818;

    // 0x14155104e: cmp r10, r14
    *(bytes<0>*)<sym> = v6873;

    // 0x14155106c: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7079;

    // 0x141551120: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0x4d;
    *(uint8_t*)0x7fff001fee46 = 0xfe;
    *(uint8_t*)0x7fff001fee45 = 0xe4;
    *(uint8_t*)0x7fff001fee44 = 0x45;
    *(uint8_t*)0x7fff001fee43 = 0x89;
    *(uint8_t*)0x7fff001fee42 = 0xf7;
    *(uint8_t*)0x7fff001fee41 = 0x25;
    *(uint64_t*)0x7fff001fee40 = v7288;

    // 0x141551124: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t336;
    *(uint8_t*)0x7fff001fee4e = t337;
    *(uint8_t*)0x7fff001fee4d = t338;
    *(uint8_t*)0x7fff001fee4c = t339;
    *(uint8_t*)0x7fff001fee4b = t340;
    *(uint8_t*)0x7fff001fee4a = t341;
    *(uint8_t*)0x7fff001fee49 = t342;
    *(uint64_t*)0x7fff001fee48 = v6228;

    // 0x141551129: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t343;
    *(uint8_t*)0x7fff001fee76 = t344;
    *(uint8_t*)0x7fff001fee75 = t345;
    *(uint8_t*)0x7fff001fee74 = t346;
    *(uint8_t*)0x7fff001fee73 = t347;
    *(uint8_t*)0x7fff001fee72 = t348;
    *(uint8_t*)0x7fff001fee71 = t349;
    *(uint64_t*)0x7fff001fee70 = v7205;

    // 0x141551137: movzx esi, bl
    *(bytes<0>*)<sym> = t350;
    *(bytes<0>*)<sym> = t351;

    // 0x141551154: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t352;
    *(uint8_t*)0x7fff001fee8e = t353;
    *(uint8_t*)0x7fff001fee8d = t354;
    *(uint8_t*)0x7fff001fee8c = t355;
    *(uint8_t*)0x7fff001fee8b = t356;
    *(uint8_t*)0x7fff001fee8a = t357;
    *(uint8_t*)0x7fff001fee89 = t358;
    *(uint64_t*)0x7fff001fee88 = v7372;

    // 0x141551192: or ebx, r8d
    *(bytes<0>*)<sym> = t359;

    // 0x141551195: cmp rsi, rdi
    *(bytes<0>*)<sym> = t360;

    // 0x141551198: adc r10d, r8d
    *(bytes<0>*)<sym> = t361;

    // 0x14155119e: cmp rsi, rdx
    *(bytes<0>*)<sym> = v7427;

    // 0x1415511a1: sbb r10d, ebx
    *(bytes<0>*)<sym> = t362;

    // 0x1415511de: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t363;
    *(uint8_t*)0x7fff001fef2e = t364;
    *(uint8_t*)0x7fff001fef2d = t365;
    *(uint8_t*)0x7fff001fef2c = t366;
    *(uint8_t*)0x7fff001fef2b = t367;
    *(uint8_t*)0x7fff001fef2a = t368;
    *(uint8_t*)0x7fff001fef29 = t369;
    *(uint64_t*)0x7fff001fef28 = v7570;

    // 0x1415511fb: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7605;

    // 0x141551252: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t370;
    *(uint8_t*)0x7fff001fef46 = t371;
    *(uint8_t*)0x7fff001fef45 = t372;
    *(uint8_t*)0x7fff001fef44 = t373;
    *(uint8_t*)0x7fff001fef43 = t374;
    *(uint8_t*)0x7fff001fef42 = t375;
    *(uint8_t*)0x7fff001fef41 = t376;
    *(uint64_t*)0x7fff001fef40 = v7701;

    // 0x1415512ae: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7838;

    // 0x1415512ce: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7867;

    // 0x1403f869d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x86;
    *(uint64_t*)0x7fff001fee38 = 0x1403f86a2;

    // 0x1403f86aa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x86;
    *(uint64_t*)0x7fff001feff8 = 0x1403f86ae;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t377;
    *(uint8_t*)0x7fff001feff6 = t378;
    *(uint8_t*)0x7fff001feff5 = t379;
    *(uint8_t*)0x7fff001feff4 = t380;
    *(uint8_t*)0x7fff001feff3 = t381;
    *(uint8_t*)0x7fff001feff2 = t382;
    *(uint8_t*)0x7fff001feff1 = t383;
    *(uint64_t*)0x7fff001feff0 = v8106;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t384;
    *(uint8_t*)0x7fff001fefee = t385;
    *(uint8_t*)0x7fff001fefed = t386;
    *(uint8_t*)0x7fff001fefec = t387;
    *(uint8_t*)0x7fff001fefeb = t388;
    *(uint8_t*)0x7fff001fefea = t389;
    *(uint8_t*)0x7fff001fefe9 = t390;
    *(uint64_t*)0x7fff001fefe8 = v8114;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t391;
    *(uint8_t*)0x7fff001fefe6 = t392;
    *(uint8_t*)0x7fff001fefe5 = t393;
    *(uint8_t*)0x7fff001fefe4 = t394;
    *(uint8_t*)0x7fff001fefe3 = t395;
    *(uint8_t*)0x7fff001fefe2 = t396;
    *(uint8_t*)0x7fff001fefe1 = t397;
    *(uint64_t*)0x7fff001fefe0 = v8146;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t398;
    *(uint8_t*)0x7fff001fefde = t399;
    *(uint8_t*)0x7fff001fefdd = t400;
    *(uint8_t*)0x7fff001fefdc = t401;
    *(uint8_t*)0x7fff001fefdb = t402;
    *(uint8_t*)0x7fff001fefda = t403;
    *(uint8_t*)0x7fff001fefd9 = t404;
    *(uint64_t*)0x7fff001fefd8 = v8144;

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
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;
```
