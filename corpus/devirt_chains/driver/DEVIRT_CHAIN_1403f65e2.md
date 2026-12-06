# Devirtualized pseudocode — chain driver_1403f65e2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f65e2` |
| seed | `0xb30c704047ded1ca` |
| insns_emulated | `3998` |
| expected_insns | `1376` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259c8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1325 |
| raw mem_writes | 6514 |
| stmts after lifting | 2873 |
| constant-only writes before fold | 1739 |
| constant-only writes after fold  | 1739 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 1001 |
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
   rip = 0x17d7a31d5cd259ca
```

## CSE common sub-expressions

```
    t1 = (v3393 - v3384)
    t2 = (v3391 - v4166)
    t3 = (v5507 ^ v5505)
    t4 = (v5509 * v5505)
    t5 = (v5520 >> 0x3c)
    t6 = (v5529 >> 0x20)
    t7 = (v5531 >> (zext<64>(extract<7:0>(v5522)) & 0x3f))
    t8 = (v5547 ^ v5545)
    t9 = (v5549 * v5545)
   t10 = (v5560 >> 0x3c)
   t11 = (v5569 >> 0x20)
   t12 = (v5571 >> (zext<64>(extract<7:0>(v5562)) & 0x3f))
   t13 = (v5538 ^ v5516)
   t14 = (v5585 * v5505)
   t15 = (v5578 ^ v5556)
   t16 = (v5596 * v5545)
   t17 = (v5609 ^ v5607)
   t18 = (v5611 * v5607)
   t19 = (v5622 >> 0x3c)
   t20 = (v5631 >> 0x20)
   t21 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
   t22 = (v5640 ^ v5618)
   t23 = (v5647 * v5607)
   t24 = (v5654 ^ v5592)
   t25 = (v5667 ^ v5665)
   t26 = (v5669 * v5665)
   t27 = (v5680 >> 0x3c)
   t28 = (v5689 >> 0x20)
   t29 = (v5691 >> (zext<64>(extract<7:0>(v5682)) & 0x3f))
   t30 = (v5705 ^ v5658)
   t31 = (v5698 ^ v5676)
   t32 = (v5714 * v5665)
   t33 = (v5721 ^ v5592)
   t34 = (v5732 ^ v5725)
   t35 = (v5603 ^ v5592)
   t36 = (v5759 + v5741)
   t37 = (v5734 | v5707)
   t38 = concat(0x0, ((v5781 == 1) ? 0x1 : 0x0))
   t39 = (v5787 ^ v5785)
   t40 = (v5789 * v5785)
   t41 = (v5800 >> 0x3c)
   t42 = (v5809 >> 0x20)
   t43 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
   t44 = (v5818 ^ v5796)
   t45 = (v6028 * v5785)
   t46 = (v6035 ^ v5592)
   t47 = concat(0x0, ((v6061 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v6141)
   t49 = (v5761 * v6142)
   t50 = (v6370 - v6329)
   t51 = (v6602 - v6594)
   t52 = (v6612 + v6604)
   t53 = (v6858 - v6674)
   t54 = (v7096 - v6868)
   t55 = (v7129 ^ v7127)
   t56 = (v7131 * v7127)
   t57 = (v7142 >> 0x3c)
   t58 = (v7151 >> 0x20)
   t59 = (v7153 >> (zext<64>(extract<7:0>(v7144)) & 0x3f))
   t60 = (v7167 + v7117)
   t61 = (v7160 ^ v7138)
   t62 = (v7177 * v7127)
   t63 = (v7190 ^ v7188)
   t64 = (v7194 * v7188)
   t65 = (v7205 >> 0x3c)
   t66 = (v7214 >> 0x20)
   t67 = (v7216 >> (zext<64>(extract<7:0>(v7207)) & 0x3f))
   t68 = (v7223 ^ v7201)
   t69 = (v7230 * v7188)
   t70 = (v7184 ^ v7237)
   t71 = (v7248 ^ v7241)
   t72 = (v5503 ^ v7257)
   t73 = (v7259 * v7257)
   t74 = (v7270 >> 0x3c)
   t75 = (v7279 >> 0x20)
   t76 = (v7281 >> (zext<64>(extract<7:0>(v7272)) & 0x3f))
   t77 = (v7288 ^ v7266)
   t78 = (v7295 * v7257)
   t79 = (v7302 ^ v7237)
   t80 = (v7315 ^ v7313)
   t81 = (v7330 * v7313)
   t82 = (v7341 >> 0x3c)
   t83 = (v7350 >> 0x20)
   t84 = (v7352 >> (zext<64>(extract<7:0>(v7343)) & 0x3f))
   t85 = (v7366 ^ v7306)
   t86 = (v7368 | v7250)
   t87 = (v7359 ^ v7337)
   t88 = (v7382 * v7313)
   t89 = (v7389 ^ v7237)
   t90 = (v7400 ^ v7393)
   t91 = (v7434 - v7426)
   t92 = (v7402 | v7375)
   t93 = concat(0x0, ((v7473 == 1) ? 0x1 : 0x0))
   t94 = (v7536 ^ v7534)
   t95 = (v7538 * v7534)
   t96 = (v7549 >> 0x3c)
   t97 = (v7558 >> 0x20)
   t98 = (v7560 >> (zext<64>(extract<7:0>(v7551)) & 0x3f))
   t99 = (v7567 ^ v7545)
  t100 = (v7598 * v7534)
  t101 = (v7605 ^ v7237)
  t102 = (v7609 - v6868)
  t103 = (v7659 + v7651)
  t104 = (v7426 + v5827)
  t105 = (v7881 - v7883)
  t106 = (0xba442 + (v7958 + v7689))
  t107 = (v8063 * v7879)
  t108 = (v8065 - v7883)
  t109 = (v8069 - v8059)
  t110 = (v8102 + v7883)
  t111 = (v8227 + v8225)
  t112 = (v8229 + v8221)
  t113 = (v8221 - v8246)
  t114 = (v8258 + v8250)
  t115 = (v8231 - v8246)
  t116 = (v8246 + v8276)
  t117 = (v8316 + v8308)
  t118 = (v8397 - v8388)
  t119 = (v8418 & v8409)
  t120 = (v8427 >> 0x24)
  t121 = zext<?>(v8447)
  t122 = zext<?>(v8463)
  t123 = (v8409 & v8399)
  t124 = zext<?>(v8487)
  t125 = (v8488 << 0x24)
  t126 = (v8496 | v8472)
  t127 = (v8510 - v8503)
  t128 = (v8395 & v8536)
  t129 = (v8227 >> 0x27)
  t130 = zext<?>(v8568)
  t131 = zext<?>(v8584)
  t132 = (v8399 & v8536)
  t133 = zext<?>(v8608)
  t134 = (v8609 << 0x27)
  t135 = (v8617 | v8593)
  t136 = (v8631 * v8624)
  t137 = (v8624 - v8532)
  t138 = (v8633 - v8532)
  t139 = (v8939 * v8941)
  t140 = (v8968 - v8964)
  t141 = (v9044 * v9046)
  t142 = (v9046 - v9052)
  t143 = (v9062 + v9052)
  t144 = (v9074 * v9066)
  t145 = (v9080 * v9066)
  t146 = (v9359 - v9361)
  t147 = (v9361 + v9375)
  t148 = (v9393 - v9385)
  t149 = -(v9407)
  t150 = (v9423 + v9415)
  t151 = -(v9437)
  t152 = (v9455 + v9447)
  t153 = (v9473 + v9465)
  t154 = (v9529 + v9375)
  t155 = (v9549 + v9547)
  t156 = (v9698 * v9700)
  t157 = (v9706 * v9700)
  t158 = (v9712 + v9708)
  t159 = (v9734 + v9726)
  t160 = (v9758 + v9748)
  t161 = (v9780 + v9772)
  t162 = (v9802 + v9794)
  t163 = (v9702 + v9592)
  t164 = (v9864 + v9856)
  t165 = (v9866 + v7960)
  t166 = (v10048 * v10046)
  t167 = (v10054 >> 0x20)
  t168 = (v10063 >> 0x3c)
  t169 = (v10056 >> (zext<64>(extract<7:0>(v10065)) & 0x3f))
  t170 = (v10072 ^ v10050)
  t171 = (v10081 * v10046)
  t172 = (v10088 ^ v10042)
  t173 = (v10113 * v10092)
  t174 = -(v10115)
  t175 = (v10131 * v10092)
  t176 = (v10137 ^ v10042)
  t177 = (v10139 ^ v10133)
  t178 = (v10153 * v10092)
  t179 = (v10159 - v10155)
  t180 = extract<63:56>(v2048)
  t181 = extract<55:48>(v2048)
  t182 = extract<47:40>(v2048)
  t183 = extract<39:32>(v2048)
  t184 = extract<31:24>(v2048)
  t185 = extract<23:16>(v2048)
  t186 = extract<15:8>(v2048)
  t187 = extract<63:56>(v2050)
  t188 = extract<55:48>(v2050)
  t189 = extract<47:40>(v2050)
  t190 = extract<39:32>(v2050)
  t191 = extract<31:24>(v2050)
  t192 = extract<23:16>(v2050)
  t193 = extract<15:8>(v2050)
  t194 = extract<63:56>(v2054)
  t195 = extract<55:48>(v2054)
  t196 = extract<47:40>(v2054)
  t197 = extract<39:32>(v2054)
  t198 = extract<31:24>(v2054)
  t199 = extract<23:16>(v2054)
  t200 = extract<15:8>(v2054)
  t201 = extract<63:56>(v2058)
  t202 = extract<55:48>(v2058)
  t203 = extract<47:40>(v2058)
  t204 = extract<39:32>(v2058)
  t205 = extract<31:24>(v2058)
  t206 = extract<23:16>(v2058)
  t207 = extract<15:8>(v2058)
  t208 = extract<63:56>(v2056)
  t209 = extract<55:48>(v2056)
  t210 = extract<47:40>(v2056)
  t211 = extract<39:32>(v2056)
  t212 = extract<31:24>(v2056)
  t213 = extract<23:16>(v2056)
  t214 = extract<15:8>(v2056)
  t215 = extract<63:56>(v2051)
  t216 = extract<55:48>(v2051)
  t217 = extract<47:40>(v2051)
  t218 = extract<39:32>(v2051)
  t219 = extract<31:24>(v2051)
  t220 = extract<23:16>(v2051)
  t221 = extract<15:8>(v2051)
  t222 = extract<63:56>(v2053)
  t223 = extract<55:48>(v2053)
  t224 = extract<47:40>(v2053)
  t225 = extract<39:32>(v2053)
  t226 = extract<31:24>(v2053)
  t227 = extract<23:16>(v2053)
  t228 = extract<15:8>(v2053)
  t229 = extract<63:56>(v2055)
  t230 = extract<55:48>(v2055)
  t231 = extract<47:40>(v2055)
  t232 = extract<39:32>(v2055)
  t233 = extract<31:24>(v2055)
  t234 = extract<23:16>(v2055)
  t235 = extract<15:8>(v2055)
  t236 = extract<63:56>(v2057)
  t237 = extract<55:48>(v2057)
  t238 = extract<47:40>(v2057)
  t239 = extract<39:32>(v2057)
  t240 = extract<31:24>(v2057)
  t241 = extract<23:16>(v2057)
  t242 = extract<15:8>(v2057)
  t243 = extract<63:56>(v2403)
  t244 = extract<55:48>(v2403)
  t245 = extract<47:40>(v2403)
  t246 = extract<39:32>(v2403)
  t247 = extract<31:24>(v2403)
  t248 = extract<23:16>(v2403)
  t249 = extract<15:8>(v2403)
  t250 = extract<63:56>(v2059)
  t251 = extract<55:48>(v2059)
  t252 = extract<47:40>(v2059)
  t253 = extract<39:32>(v2059)
  t254 = extract<31:24>(v2059)
  t255 = extract<23:16>(v2059)
  t256 = extract<15:8>(v2059)
  t257 = extract<63:56>(v2049)
  t258 = extract<55:48>(v2049)
  t259 = extract<47:40>(v2049)
  t260 = extract<39:32>(v2049)
  t261 = extract<31:24>(v2049)
  t262 = extract<23:16>(v2049)
  t263 = extract<15:8>(v2049)
  t264 = extract<63:56>(v5741)
  t265 = extract<55:48>(v5741)
  t266 = extract<47:40>(v5741)
  t267 = extract<39:32>(v5741)
  t268 = extract<31:24>(v5741)
  t269 = extract<23:16>(v5741)
  t270 = extract<15:8>(v5741)
  t271 = extract<63:56>(v5840)
  t272 = extract<55:48>(v5840)
  t273 = extract<47:40>(v5840)
  t274 = extract<39:32>(v5840)
  t275 = extract<31:24>(v5840)
  t276 = extract<23:16>(v5840)
  t277 = extract<15:8>(v5840)
  t278 = extract<63:56>(v5853)
  t279 = extract<55:48>(v5853)
  t280 = extract<47:40>(v5853)
  t281 = extract<39:32>(v5853)
  t282 = extract<31:24>(v5853)
  t283 = extract<23:16>(v5853)
  t284 = extract<15:8>(v5853)
  t285 = extract<63:56>(v5879)
  t286 = extract<55:48>(v5879)
  t287 = extract<47:40>(v5879)
  t288 = extract<39:32>(v5879)
  t289 = extract<31:24>(v5879)
  t290 = extract<23:16>(v5879)
  t291 = extract<15:8>(v5879)
  t292 = extract<63:56>(v5892)
  t293 = extract<55:48>(v5892)
  t294 = extract<47:40>(v5892)
  t295 = extract<39:32>(v5892)
  t296 = extract<31:24>(v5892)
  t297 = extract<23:16>(v5892)
  t298 = extract<15:8>(v5892)
  t299 = extract<63:56>(v5905)
  t300 = extract<55:48>(v5905)
  t301 = extract<47:40>(v5905)
  t302 = extract<39:32>(v5905)
  t303 = extract<31:24>(v5905)
  t304 = extract<23:16>(v5905)
  t305 = extract<15:8>(v5905)
  t306 = extract<63:56>(v5944)
  t307 = extract<55:48>(v5944)
  t308 = extract<47:40>(v5944)
  t309 = extract<39:32>(v5944)
  t310 = extract<31:24>(v5944)
  t311 = extract<23:16>(v5944)
  t312 = extract<15:8>(v5944)
  t313 = extract<63:56>(v5957)
  t314 = extract<55:48>(v5957)
  t315 = extract<47:40>(v5957)
  t316 = extract<39:32>(v5957)
  t317 = extract<31:24>(v5957)
  t318 = extract<23:16>(v5957)
  t319 = extract<15:8>(v5957)
  t320 = extract<63:56>(v5970)
  t321 = extract<55:48>(v5970)
  t322 = extract<47:40>(v5970)
  t323 = extract<39:32>(v5970)
  t324 = extract<31:24>(v5970)
  t325 = extract<23:16>(v5970)
  t326 = extract<15:8>(v5970)
  t327 = (v6039 - v6046)
  t328 = (extract<31:0>(v6097) & extract<31:0>(v5783))
  t329 = extract<63:56>(v6142)
  t330 = extract<55:48>(v6142)
  t331 = extract<47:40>(v6142)
  t332 = extract<39:32>(v6142)
  t333 = extract<31:24>(v6141)
  t334 = extract<23:16>(v6141)
  t335 = extract<15:8>(v6141)
  t336 = extract<63:56>(v6868)
  t337 = extract<55:48>(v6868)
  t338 = extract<47:40>(v6868)
  t339 = extract<39:32>(v6868)
  t340 = extract<31:24>(v6868)
  t341 = extract<23:16>(v6868)
  t342 = extract<15:8>(v6868)
  t343 = extract<63:56>(v7192)
  t344 = extract<55:48>(v7192)
  t345 = extract<47:40>(v7192)
  t346 = extract<39:32>(v7192)
  t347 = extract<31:24>(v7192)
  t348 = extract<23:16>(v7192)
  t349 = extract<15:8>(v7192)
  t350 = extract<63:56>(v7609)
  t351 = extract<55:48>(v7609)
  t352 = extract<47:40>(v7609)
  t353 = extract<39:32>(v7609)
  t354 = extract<31:24>(v7609)
  t355 = extract<23:16>(v7609)
  t356 = extract<15:8>(v7609)
  t357 = extract<63:56>(v7960)
  t358 = extract<55:48>(v7960)
  t359 = extract<47:40>(v7960)
  t360 = extract<39:32>(v7960)
  t361 = extract<31:24>(v7960)
  t362 = extract<23:16>(v7960)
  t363 = extract<15:8>(v7960)
  t364 = extract<63:56>(v8110)
  t365 = extract<55:48>(v8110)
  t366 = extract<47:40>(v8110)
  t367 = extract<39:32>(v8110)
  t368 = extract<31:24>(v8110)
  t369 = extract<23:16>(v8110)
  t370 = extract<15:8>(v8110)
  t371 = extract<63:56>(v8330)
  t372 = extract<55:48>(v8330)
  t373 = extract<47:40>(v8330)
  t374 = extract<39:32>(v8330)
  t375 = extract<31:24>(v8330)
  t376 = extract<23:16>(v8330)
  t377 = extract<15:8>(v8330)
  t378 = extract<63:56>(v8365)
  t379 = extract<55:48>(v8365)
  t380 = extract<47:40>(v8365)
  t381 = extract<39:32>(v8365)
  t382 = extract<31:24>(v8365)
  t383 = extract<23:16>(v8365)
  t384 = extract<15:8>(v8365)
  t385 = extract<31:0>(v8429)
  t386 = (extract<31:0>(v8429) + zext<?>(v8457))
  t387 = (v8420 - v8472)
  t388 = (v8463 - (v8447 + zext<?>(v8481)))
  t389 = extract<31:0>(v8552)
  t390 = (extract<31:0>(v8552) + zext<?>(v8578))
  t391 = (v8545 - v8593)
  t392 = (v8584 - (v8568 + zext<?>(v8602)))
  t393 = extract<63:56>(v8681)
  t394 = extract<55:48>(v8681)
  t395 = extract<47:40>(v8681)
  t396 = extract<39:32>(v8681)
  t397 = extract<31:24>(v8681)
  t398 = extract<23:16>(v8681)
  t399 = extract<15:8>(v8681)
  t400 = extract<63:56>(v8996)
  t401 = extract<55:48>(v8996)
  t402 = extract<47:40>(v8996)
  t403 = extract<39:32>(v8996)
  t404 = extract<31:24>(v8996)
  t405 = extract<23:16>(v8996)
  t406 = extract<15:8>(v8996)
  t407 = extract<63:56>(v9278)
  t408 = extract<55:48>(v9278)
  t409 = extract<47:40>(v9278)
  t410 = extract<39:32>(v9278)
  t411 = extract<31:24>(v9278)
  t412 = extract<23:16>(v9278)
  t413 = extract<15:8>(v9278)
  t414 = extract<63:56>(v9313)
  t415 = extract<55:48>(v9313)
  t416 = extract<47:40>(v9313)
  t417 = extract<39:32>(v9313)
  t418 = extract<31:24>(v9313)
  t419 = extract<23:16>(v9313)
  t420 = extract<15:8>(v9313)
  t421 = extract<63:56>(v9487)
  t422 = extract<55:48>(v9487)
  t423 = extract<47:40>(v9487)
  t424 = extract<39:32>(v9487)
  t425 = extract<31:24>(v9487)
  t426 = extract<23:16>(v9487)
  t427 = extract<15:8>(v9487)
  t428 = extract<63:56>(v9920)
  t429 = extract<55:48>(v9920)
  t430 = extract<47:40>(v9920)
  t431 = extract<39:32>(v9920)
  t432 = extract<31:24>(v9920)
  t433 = extract<23:16>(v9920)
  t434 = extract<15:8>(v9920)
  t435 = extract<63:56>(v9928)
  t436 = extract<55:48>(v9928)
  t437 = extract<47:40>(v9928)
  t438 = extract<39:32>(v9928)
  t439 = extract<31:24>(v9928)
  t440 = extract<23:16>(v9928)
  t441 = extract<15:8>(v9928)
  t442 = extract<63:56>(v9960)
  t443 = extract<55:48>(v9960)
  t444 = extract<47:40>(v9960)
  t445 = extract<39:32>(v9960)
  t446 = extract<31:24>(v9960)
  t447 = extract<23:16>(v9960)
  t448 = extract<15:8>(v9960)
  t449 = extract<63:56>(v9958)
  t450 = extract<55:48>(v9958)
  t451 = extract<47:40>(v9958)
  t452 = extract<39:32>(v9958)
  t453 = extract<31:24>(v9958)
  t454 = extract<23:16>(v9958)
  t455 = extract<15:8>(v9958)
  t456 = extract<7:0>(v10106)
  t457 = (0x2 * extract<7:0>(v10106))
  t458 = (0x3 * extract<7:0>(v10106))
  t459 = (0x4 * extract<7:0>(v10106))
  t460 = (0x5 * extract<7:0>(v10106))
  t461 = (0x6 * extract<7:0>(v10106))
  t462 = (0x7 * extract<7:0>(v10106))
  t463 = (0x8 * extract<7:0>(v10106))
  t464 = (0x9 * extract<7:0>(v10106))
  t465 = (0xa * extract<7:0>(v10106))
  t466 = (0xb * extract<7:0>(v10106))
  t467 = (0xc * extract<7:0>(v10106))
  t468 = (0xd * extract<7:0>(v10106))
  t469 = (0xe * extract<7:0>(v10106))
  t470 = (0xf * extract<7:0>(v10106))
  t471 = (0x10 * extract<7:0>(v10106))
  t472 = (0x11 * extract<7:0>(v10106))
  t473 = (0x12 * extract<7:0>(v10106))
  t474 = (0x13 * extract<7:0>(v10106))
  t475 = (0x14 * extract<7:0>(v10106))
  t476 = (0x15 * extract<7:0>(v10106))
  t477 = (0x16 * extract<7:0>(v10106))
  t478 = (0x17 * extract<7:0>(v10106))
  t479 = (0x18 * extract<7:0>(v10106))
  t480 = (0x19 * extract<7:0>(v10106))
  t481 = (0x1a * extract<7:0>(v10106))
  t482 = (0x1b * extract<7:0>(v10106))
  t483 = (0x1c * extract<7:0>(v10106))
  t484 = (0x1d * extract<7:0>(v10106))
  t485 = (0x1e * extract<7:0>(v10106))
  t486 = (0x1f * extract<7:0>(v10106))
  t487 = (0x20 * extract<7:0>(v10106))
  t488 = (0x21 * extract<7:0>(v10106))
  t489 = (0x22 * extract<7:0>(v10106))
  t490 = (0x23 * extract<7:0>(v10106))
  t491 = (0x24 * extract<7:0>(v10106))
  t492 = (0x25 * extract<7:0>(v10106))
  t493 = (0x26 * extract<7:0>(v10106))
  t494 = (0x27 * extract<7:0>(v10106))
  t495 = (0x28 * extract<7:0>(v10106))
  t496 = (0x29 * extract<7:0>(v10106))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400c1f84: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b89154: mov rbp, rsp
    rbp = v2809;

    // 0x140b8915e: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140b89166: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x140b89200: add r8, rax
    r8 = v2837;

    // 0x140b89229: mov rsi, rdx
    rsi = v3042;

    // 0x140b89240: sub rcx, rax
    rcx = v3066;

    // 0x140b89250: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140b8925f: add r8, rax
    r8 = v3098;

    // 0x140b89262: add r8, rdx
    r8 = v3106;

    // 0x140b89269: mov rsi, rdi
    rsi = v3092;

    // 0x140b8927a: mov rax, rsi
    rax = v3135;

    // 0x140b89280: mov rcx, rax
    rcx = v3146;

    // 0x140b89298: mov r13, rdi
    r13 = v3092;

    // 0x140b892b0: add rax, rcx
    rax = v3151;

    // 0x140b892bf: mov rdi, rax
    rdi = v3206;

    // 0x140b892c5: add rdi, rdi
    rdi = v3226;

    // 0x140b892c8: lea rcx, [rax + rsi]
    rcx = v3222;

    // 0x140b892cc: mov rbx, rcx
    rbx = v3241;

    // 0x140b892cf: sub rcx, rdi
    rcx = v3241;

    // 0x140b892d5: mov r10, rax
    r10 = v3206;

    // 0x140b892ff: mov r11, rcx
    r11 = v3245;

    // 0x140b8932d: mov rdx, r10
    rdx = v3367;

    // 0x140b89337: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x140b8933f: mov rsi, r8
    rsi = v3391;

    // 0x140b89342: sub rsi, rdx
    rsi = t1;

    // 0x140b89345: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140b89379: mov rbx, rdi
    rbx = v3465;

    // 0x140b89383: mov rcx, rbx
    rcx = v3483;

    // 0x140b8938a: mov r11, rbx
    r11 = v3483;

    // 0x140b893a5: mov r14, rdi
    r14 = v3465;

    // 0x140b893af: mov rcx, r14
    rcx = v3534;

    // 0x140b893b6: mov r10, r14
    r10 = v3534;

    // 0x140b893d4: mov r14, rdi
    r14 = v3465;

    // 0x140b893de: mov rcx, r14
    rcx = v3592;

    // 0x140b893e5: mov r15, r14
    r15 = v3592;

    // 0x140b8942c: mov rcx, rdi
    rcx = v3682;

    // 0x140b89433: mov r14, rdi
    r14 = v3682;

    // 0x140b89462: add rax, rdx
    rax = v3384;

    // 0x140b8948e: mov rax, r13
    rax = v3174;

    // 0x140b89491: mov rsi, r13
    rsi = v3174;

    // 0x140b894ac: mov r14, rdi
    r14 = v3838;

    // 0x140b894ba: add r14, rbx
    r14 = v3851;

    // 0x140b894cb: mov rcx, r12
    rcx = v3874;

    // 0x140b894d2: add rcx, r14
    rcx = v3855;

    // 0x140b894ef: mov r15, rcx
    r15 = v3887;

    // 0x140b894f5: add r15, r15
    r15 = v3915;

    // 0x140b894f8: add rcx, r10
    rcx = v3911;

    // 0x140b894fb: mov r11, rcx
    r11 = v3930;

    // 0x140b894fe: sub rcx, r15
    rcx = v3930;

    // 0x140b89536: mov rdi, rsi
    rdi = v3904;

    // 0x140b8956c: mov r10, rcx
    r10 = v3940;

    // 0x140b89580: mov rax, rdi
    rax = v4149;

    // 0x140b895a4: sub r8, rax
    r8 = t2;

    // 0x140b895ae: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3403;

    // 0x140b895b9: mov r10, rsi
    r10 = v4213;

    // 0x140b895df: mov r11, rsi
    r11 = v4271;

    // 0x140b895e9: mov rcx, r11
    rcx = v4289;

    // 0x140b895f0: mov r10, r11
    r10 = v4289;

    // 0x140b8960b: mov rbx, rsi
    rbx = v4271;

    // 0x140b89615: mov rcx, rbx
    rcx = v4340;

    // 0x140b8961c: mov rdi, rbx
    rdi = v4340;

    // 0x140b89623: shr rdi, cl
    rdi = v4355;

    // 0x140b8963a: mov rbx, rsi
    rbx = v4271;

    // 0x140b89644: mov rcx, rbx
    rcx = v4398;

    // 0x140b8964b: mov r14, rbx
    r14 = v4398;

    // 0x140b89692: mov rcx, rsi
    rcx = v4488;

    // 0x140b89699: mov r11, rsi
    r11 = v4488;

    // 0x140b896d0: mov r15, rax
    r15 = v4166;

    // 0x140b896d3: mov rax, qword ptr [rbp - 0xc0]
    rax = v3754;

    // 0x140b896dd: add r15, rdi
    r15 = v4575;

    // 0x140b896e7: sub r15, rdx
    r15 = v4583;

    // 0x140b896ea: add rax, rdx
    rax = v4573;

    // 0x140b896ed: mov r13, qword ptr [rbp - 0x18]
    r13 = v3042;

    // 0x140b896f5: add r15, rax
    r15 = v4610;

    // 0x140b8970c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2890;

    // 0x140b89710: mov rax, rbx
    rax = v4652;

    // 0x140b8972c: imul rcx, rax
    rcx = v4666;

    // 0x140b89730: mov r8, qword ptr [rbp - 0x48]
    r8 = v2831;

    // 0x140b8974e: mov rcx, rbx
    rcx = v4652;

    // 0x140b89761: imul rsi, rax
    rsi = v4739;

    // 0x140b8977f: mov rcx, rbx
    rcx = v4652;

    // 0x140b89792: imul rsi, rax
    rsi = v4799;

    // 0x140b897ad: mov rcx, rbx
    rcx = v4652;

    // 0x140b897c0: imul rsi, rax
    rsi = v4859;

    // 0x140b897db: mov rcx, rbx
    rcx = v4652;

    // 0x140b897ee: imul rsi, rax
    rsi = v4919;

    // 0x140b89810: mov rdi, r12
    rdi = v4211;

    // 0x140b89816: mov rax, r15
    rax = v4971;

    // 0x140b89829: mov r12, qword ptr [rbp - 0x28]
    r12 = v2875;

    // 0x140b8986a: sub rsi, r14
    rsi = v5072;

    // 0x140b8987a: add r14, rcx
    r14 = v4960;

    // 0x140b8987d: mov r11, qword ptr [rbp - 0x10]
    r11 = v2973;

    // 0x140b89895: sub rcx, r10
    rcx = v5121;

    // 0x140b898a8: add r14, r10
    r14 = v5147;

    // 0x140b898af: add r14, rsi
    r14 = v5155;

    // 0x140b898e3: mov r14, r12
    r14 = v4999;

    // 0x140b898ed: sub rsi, r10
    rsi = v5236;

    // 0x140b898fd: add r10, rcx
    r10 = v5188;

    // 0x140b89904: mov r15, r11
    r15 = v5106;

    // 0x140b89917: sub rcx, r8
    rcx = v5285;

    // 0x140b8992a: add r10, r8
    r10 = v5311;

    // 0x140b89931: add r10, rsi
    r10 = v5319;

    // 0x140b89949: sub rax, rcx
    rax = v5040;

    // 0x140b89959: add rdx, rcx
    rdx = v5048;

    // 0x140b89960: add rdx, rsi
    rdx = v5382;

    // 0x140b899a9: add rcx, rsi
    rcx = v5470;

    // 0x140b899b3: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x140b899ba: mov r12, qword ptr [rdx + 0x88]
    r12 = v2058;

    // 0x140b899cb: mov rsi, r12
    rsi = v5503;

    // 0x140b899ce: xor rsi, rax
    rsi = t3;

    // 0x140b899d1: imul rsi, rax
    rsi = t4;

    // 0x140b899d5: mov rcx, rsi
    rcx = v5516;

    // 0x140b899d8: shr rcx, 0x3c
    rcx = t5;

    // 0x140b899dc: mov r9, rsi
    r9 = v5516;

    // 0x140b899df: shr r9, 0x20
    r9 = t6;

    // 0x140b899e3: shr r9, cl
    r9 = t7;

    // 0x140b899f0: mov r10, r12
    r10 = v5503;

    // 0x140b899f3: xor r10, r8
    r10 = t8;

    // 0x140b899f6: imul r10, r8
    r10 = t9;

    // 0x140b899fa: mov rcx, r10
    rcx = v5556;

    // 0x140b899fd: shr rcx, 0x3c
    rcx = t10;

    // 0x140b89a01: mov rbx, r10
    rbx = v5556;

    // 0x140b89a04: shr rbx, 0x20
    rbx = t11;

    // 0x140b89a08: shr rbx, cl
    rbx = t12;

    // 0x140b89a0b: xor r9, rsi
    r9 = t13;

    // 0x140b89a0e: imul r9, rax
    r9 = t14;

    // 0x140b89a12: xor rbx, r10
    rbx = t15;

    // 0x140b89a15: imul rbx, r8
    rbx = t16;

    // 0x140b89a23: mov r8, r12
    r8 = v5503;

    // 0x140b89a26: xor r8, rsi
    r8 = t17;

    // 0x140b89a29: imul r8, rsi
    r8 = t18;

    // 0x140b89a2d: mov rcx, r8
    rcx = v5618;

    // 0x140b89a30: shr rcx, 0x3c
    rcx = t19;

    // 0x140b89a34: mov rax, r8
    rax = v5618;

    // 0x140b89a37: shr rax, 0x20
    rax = t20;

    // 0x140b89a3b: shr rax, cl
    rax = t21;

    // 0x140b89a3e: xor rax, r8
    rax = t22;

    // 0x140b89a41: imul rax, rsi
    rax = t23;

    // 0x140b89a45: xor rax, r9
    rax = t24;

    // 0x140b89a52: mov r8, r12
    r8 = v5503;

    // 0x140b89a55: xor r8, rsi
    r8 = t25;

    // 0x140b89a58: imul r8, rsi
    r8 = t26;

    // 0x140b89a5c: mov rcx, r8
    rcx = v5676;

    // 0x140b89a5f: shr rcx, 0x3c
    rcx = t27;

    // 0x140b89a63: mov r10, r8
    r10 = v5676;

    // 0x140b89a66: shr r10, 0x20
    r10 = t28;

    // 0x140b89a6a: shr r10, cl
    r10 = t29;

    // 0x140b89a77: xor rcx, rax
    rcx = t30;

    // 0x140b89a7a: xor r10, r8
    r10 = t31;

    // 0x140b89a7d: imul r10, rsi
    r10 = t32;

    // 0x140b89a81: xor r10, r9
    r10 = t33;

    // 0x140b89a8e: xor rax, r10
    rax = t34;

    // 0x140b89a91: xor rbx, r9
    rbx = t35;

    // 0x140b89aa5: add r10, rbx
    r10 = t36;

    // 0x140b89aaa: or rax, rcx
    rax = t37;

    // 0x140b89aad: sete sil
    rsi = t38;

    // 0x140b89abb: mov rbx, r12
    rbx = v5503;

    // 0x140b89abe: xor rbx, r8
    rbx = t39;

    // 0x140b89ac1: imul rbx, r8
    rbx = t40;

    // 0x140b89ac5: mov rcx, rbx
    rcx = v5796;

    // 0x140b89ac8: shr rcx, 0x3c
    rcx = t41;

    // 0x140b89acc: mov rax, rbx
    rax = v5796;

    // 0x140b89acf: shr rax, 0x20
    rax = t42;

    // 0x140b89ad3: shr rax, cl
    rax = t43;

    // 0x140b89ad6: mov rcx, rdx
    rcx = v5501;

    // 0x140b89ad9: mov r13, qword ptr [rdx]
    r13 = v2710;

    // 0x140b89ae0: mov rdx, qword ptr [rdx + 8]
    rdx = v2048;

    // 0x140b89aeb: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x140b89afe: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x140b89b09: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x140b89b17: mov r11, qword ptr [rcx + 0xf8]
    r11 = v2053;

    // 0x140b89b41: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x140b89b4f: mov r11, qword ptr [rcx + 0x158]
    r11 = v2059;

    // 0x140b89b5d: mov r11, qword ptr [rcx + 0x170]
    r11 = v2049;

    // 0x140b89b6b: mov rdx, qword ptr [rcx + 0x198]
    rdx = v2729;

    // 0x140b89b72: mov r11, qword ptr [rcx + 0x1a0]
    r11 = v2742;

    // 0x140b89b98: mov r11, qword ptr [rbp - 0x30]
    r11 = v3114;

    // 0x140b89b9c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4624;

    // 0x140b89ba7: xor rax, rbx
    rax = t44;

    // 0x140b89baa: imul rax, r8
    rax = t45;

    // 0x140b89bae: xor rax, r9
    rax = t46;

    // 0x140b89bcb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4699;

    // 0x140b89be7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4759;

    // 0x140b89bf9: sete r8b
    r8 = t47;

    // 0x140b89c07: mov r9, rdx
    r9 = v5983;

    // 0x140b89c0a: mov rdi, rdx
    rdi = v5983;

    // 0x140b89c14: mov rcx, rdi
    rcx = v6112;

    // 0x140b89c1b: mov rdx, rdi
    rdx = v6112;

    // 0x140b89c22: shr rdx, cl
    rdx = v6127;

    // 0x140b89c25: and r8d, esi
    r8 = t48;

    // 0x140b89c40: mov rdi, r9
    rdi = v6101;

    // 0x140b89c4a: mov rcx, rdi
    rcx = v6182;

    // 0x140b89c51: mov rax, rdi
    rax = v6182;

    // 0x140b89c72: mov r11, rcx
    r11 = v6231;

    // 0x140b89c86: mov rsi, r9
    rsi = v6101;

    // 0x140b89c90: mov rcx, rsi
    rcx = v6262;

    // 0x140b89c97: mov rdi, rsi
    rdi = v6262;

    // 0x140b89cbf: imul r10, r8
    r10 = t49;

    // 0x140b89cc3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2833;

    // 0x140b89cd1: mov r13, rcx
    r13 = v6333;

    // 0x140b89ce5: sub rdi, r10
    rdi = t50;

    // 0x140b89cec: mov rcx, r11
    rcx = v6238;

    // 0x140b89cff: mov r8, r9
    r8 = v6101;

    // 0x140b89d02: mov r11, r9
    r11 = v6101;

    // 0x140b89d13: mov rcx, r8
    rcx = v6419;

    // 0x140b89d1a: mov r9, r8
    r9 = v6419;

    // 0x140b89d2e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4819;

    // 0x140b89d65: mov r9, rdx
    r9 = v6505;

    // 0x140b89d76: mov rsi, r11
    rsi = v6399;

    // 0x140b89d80: mov rcx, rsi
    rcx = v6536;

    // 0x140b89d87: mov r8, rsi
    r8 = v6536;

    // 0x140b89da2: add rdi, r10
    rdi = v6329;

    // 0x140b89da5: mov rax, r8
    rax = v6576;

    // 0x140b89da8: sub rax, rdi
    rax = t51;

    // 0x140b89db5: add r10, rax
    r10 = t52;

    // 0x140b89dc2: mov rsi, rbx
    rsi = v6452;

    // 0x140b89dc5: xor rsi, rax
    rsi = v6622;

    // 0x140b89dcc: mov rcx, rsi
    rcx = v6633;

    // 0x140b89dd3: mov rdx, rsi
    rdx = v6633;

    // 0x140b89de1: add r10, rdi
    r10 = v6594;

    // 0x140b89de4: mov r11, r10
    r11 = v6666;

    // 0x140b89df8: mov rdi, rbx
    rdi = v6452;

    // 0x140b89dfb: xor rdi, rsi
    rdi = v6687;

    // 0x140b89e02: mov rcx, rdi
    rcx = v6698;

    // 0x140b89e09: mov rax, rdi
    rax = v6698;

    // 0x140b89e27: mov rdi, rbx
    rdi = v6452;

    // 0x140b89e2a: xor rdi, rsi
    rdi = v6745;

    // 0x140b89e31: mov rcx, rdi
    rcx = v6756;

    // 0x140b89e38: mov r8, rdi
    r8 = v6756;

    // 0x140b89e4f: mov r10, rcx
    r10 = v6787;

    // 0x140b89e77: mov r14, r13
    r14 = v6350;

    // 0x140b89e7d: mov rcx, r15
    rcx = v5274;

    // 0x140b89e8c: sub rdi, r11
    rdi = t53;

    // 0x140b89e8f: mov r13, r11
    r13 = v6674;

    // 0x140b89e9d: mov r11, rdi
    r11 = v6883;

    // 0x140b89ea0: mov rax, r10
    rax = v6794;

    // 0x140b89eb5: mov rdi, rbx
    rdi = v6452;

    // 0x140b89ebf: xor rdi, rsi
    rdi = v6907;

    // 0x140b89ec6: mov rcx, rdi
    rcx = v6929;

    // 0x140b89ecd: mov r15, rdi
    r15 = v6929;

    // 0x140b89ed4: shr r15, cl
    r15 = v6944;

    // 0x140b89efa: mov r8, rcx
    r8 = v7003;

    // 0x140b89f07: mov rdi, rbx
    rdi = v6452;

    // 0x140b89f0a: xor rdi, rsi
    rdi = v7007;

    // 0x140b89f11: mov rcx, rdi
    rcx = v7018;

    // 0x140b89f18: mov r9, rdi
    r9 = v7018;

    // 0x140b89f3d: mov rax, r9
    rax = v7078;

    // 0x140b89f40: sub rax, r13
    rax = t54;

    // 0x140b89f4a: sub rax, r11
    rax = v7098;

    // 0x140b89f4d: mov rbx, r11
    rbx = v6887;

    // 0x140b89f5a: mov r15, r12
    r15 = v5503;

    // 0x140b89f5d: xor r15, rdx
    r15 = t55;

    // 0x140b89f60: imul r15, rdx
    r15 = t56;

    // 0x140b89f64: mov rcx, r15
    rcx = v7138;

    // 0x140b89f67: shr rcx, 0x3c
    rcx = t57;

    // 0x140b89f6b: mov rdi, r15
    rdi = v7138;

    // 0x140b89f6e: shr rdi, 0x20
    rdi = t58;

    // 0x140b89f72: shr rdi, cl
    rdi = t59;

    // 0x140b89f7f: add r8, rax
    r8 = t60;

    // 0x140b89f82: xor rdi, r15
    rdi = t61;

    // 0x140b89f85: imul rdi, rdx
    rdi = t62;

    // 0x140b89f93: mov r15, r12
    r15 = v5503;

    // 0x140b89f96: mov r9, r12
    r9 = v5503;

    // 0x140b89f99: xor r15, rax
    r15 = t63;

    // 0x140b89f9c: imul r15, rax
    r15 = t64;

    // 0x140b89fa0: mov rcx, r15
    rcx = v7201;

    // 0x140b89fa3: shr rcx, 0x3c
    rcx = t65;

    // 0x140b89fa7: mov rdx, r15
    rdx = v7201;

    // 0x140b89faa: shr rdx, 0x20
    rdx = t66;

    // 0x140b89fae: shr rdx, cl
    rdx = t67;

    // 0x140b89fb1: xor rdx, r15
    rdx = t68;

    // 0x140b89fb4: imul rdx, rax
    rdx = t69;

    // 0x140b89fb8: xor rdi, rdx
    rdi = t70;

    // 0x140b89fc5: xor rsi, rdi
    rsi = t71;

    // 0x140b89fd2: xor r12, r15
    r12 = t72;

    // 0x140b89fd5: imul r12, r15
    r12 = t73;

    // 0x140b89fd9: mov rcx, r12
    rcx = v7266;

    // 0x140b89fdc: shr rcx, 0x3c
    rcx = t74;

    // 0x140b89fe0: mov rdi, r12
    rdi = v7266;

    // 0x140b89fe3: shr rdi, 0x20
    rdi = t75;

    // 0x140b89fe7: shr rdi, cl
    rdi = t76;

    // 0x140b89fea: xor rdi, r12
    rdi = t77;

    // 0x140b89fed: imul rdi, r15
    rdi = t78;

    // 0x140b89ff1: xor rdi, rdx
    rdi = t79;

    // 0x140b89ffe: mov rax, r9
    rax = v7192;

    // 0x140b8a001: mov r11, r9
    r11 = v7192;

    // 0x140b8a00b: xor rax, r15
    rax = t80;

    // 0x140b8a00e: imul rax, r15
    rax = t81;

    // 0x140b8a012: mov rcx, rax
    rcx = v7337;

    // 0x140b8a015: shr rcx, 0x3c
    rcx = t82;

    // 0x140b8a019: mov r12, rax
    r12 = v7337;

    // 0x140b8a01c: shr r12, 0x20
    r12 = t83;

    // 0x140b8a020: shr r12, cl
    r12 = t84;

    // 0x140b8a02d: xor rcx, rdi
    rcx = t85;

    // 0x140b8a030: or rcx, rsi
    rcx = t86;

    // 0x140b8a033: xor r12, rax
    r12 = t87;

    // 0x140b8a036: imul r12, r15
    r12 = t88;

    // 0x140b8a03a: xor r12, rdx
    r12 = t89;

    // 0x140b8a047: xor rsi, r12
    rsi = t90;

    // 0x140b8a052: mov r14, qword ptr [rbp - 0x18]
    r14 = v3042;

    // 0x140b8a05d: add r10, r13
    r10 = v6868;

    // 0x140b8a06a: sub rdi, r10
    rdi = t91;

    // 0x140b8a07c: or rsi, rcx
    rsi = t92;

    // 0x140b8a089: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4879;

    // 0x140b8a0a2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4939;

    // 0x140b8a0bb: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5167;

    // 0x140b8a0cd: mov rax, qword ptr [rbp - 0x60]
    rax = v5331;

    // 0x140b8a0d9: sete r13b
    r13 = t93;

    // 0x140b8a0e7: mov r12, r11
    r12 = v7317;

    // 0x140b8a0ea: xor r12, rsi
    r12 = t94;

    // 0x140b8a0ed: imul r12, rsi
    r12 = t95;

    // 0x140b8a0f1: mov rcx, r12
    rcx = v7545;

    // 0x140b8a0f4: shr rcx, 0x3c
    rcx = t96;

    // 0x140b8a0f8: mov rax, r12
    rax = v7545;

    // 0x140b8a0fb: shr rax, 0x20
    rax = t97;

    // 0x140b8a0ff: shr rax, cl
    rax = t98;

    // 0x140b8a10c: mov r15, qword ptr [rbp - 0x68]
    r15 = v5394;

    // 0x140b8a110: mov r11, qword ptr [rbp - 0x130]
    r11 = v5482;

    // 0x140b8a11e: xor rax, r12
    rax = t99;

    // 0x140b8a121: imul rax, rsi
    rax = t100;

    // 0x140b8a125: xor rax, rdx
    rax = t101;

    // 0x140b8a12c: sub rax, qword ptr [rbp - 0xc8]
    rax = t102;

    // 0x140b8a133: sub rax, rbx
    rax = v7627;

    // 0x140b8a136: sub rax, r8
    rax = v7635;

    // 0x140b8a139: sub rax, rdi
    rax = v7643;

    // 0x140b8a146: add rdx, rax
    rdx = t103;

    // 0x140b8a149: add r10, qword ptr [rbp - 0x48]
    r10 = t104;

    // 0x140b8a14d: add r10, rdi
    r10 = v7669;

    // 0x140b8a154: add r10, rdx
    r10 = v7677;

    // 0x140b8a157: mov rax, qword ptr [rbp - 0x58]
    rax = v2833;

    // 0x140b8a163: mov rdx, r9
    rdx = v7513;

    // 0x140b8a169: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5840;

    // 0x140b8a170: sub rdi, rdx
    rdi = v7725;

    // 0x140b8a173: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7049;

    // 0x140b8a177: or rbx, qword ptr [rbp - 0x40]
    rbx = v6870;

    // 0x140b8a17f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6352;

    // 0x140b8a183: or rsi, qword ptr [rbp - 0x20]
    rsi = v6505;

    // 0x140b8a187: or rsi, rbx
    rsi = v7737;

    // 0x140b8a19a: mov r8, r9
    r8 = v7513;

    // 0x140b8a1a0: sub r8, rdx
    r8 = v7805;

    // 0x140b8a1a7: sub r8, rsi
    r8 = v7812;

    // 0x140b8a1aa: sub rdi, rsi
    rdi = v7727;

    // 0x140b8a1b2: add rcx, r8
    rcx = v7838;

    // 0x140b8a1b5: sub rdi, r8
    rdi = v7830;

    // 0x140b8a1bc: add rdi, rcx
    rdi = v7842;

    // 0x140b8a1bf: mov rax, qword ptr [rbp - 0xe0]
    rax = v6985;

    // 0x140b8a1cd: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5944;

    // 0x140b8a1d4: mov r11, r14
    r11 = v7879;

    // 0x140b8a1d7: mov r12, qword ptr [rbp - 0x128]
    r12 = v5853;

    // 0x140b8a1de: sub r11, r12
    r11 = t105;

    // 0x140b8a20a: mov rax, qword ptr [rbp - 0x108]
    rax = v6481;

    // 0x140b8a22b: lea r10, [rcx + r10 + 0xba442]
    r10 = t106;

    // 0x140b8a237: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x140b8a245: mov r10, rcx
    r10 = v7973;

    // 0x140b8a26e: mov r15, qword ptr [rbp - 0x10]
    r15 = v7444;

    // 0x140b8a272: or rdi, r15
    rdi = v8043;

    // 0x140b8a275: imul rdi, r11
    rdi = v7885;

    // 0x140b8a283: imul rdx, r14
    rdx = t107;

    // 0x140b8a287: sub rdx, r12
    rdx = t108;

    // 0x140b8a28a: sub rdx, rdi
    rdx = t109;

    // 0x140b8a28d: mov rax, r13
    rax = v7591;

    // 0x140b8a298: add rdx, rdi
    rdx = v8059;

    // 0x140b8a29b: add rdx, r12
    rdx = t110;

    // 0x140b8a2a9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5866;

    // 0x140b8a2ad: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v7479;

    // 0x140b8a2b4: sub rcx, rdi
    rcx = v8138;

    // 0x140b8a2b7: mov rdx, rax
    rdx = v8085;

    // 0x140b8a2ba: or rdx, r15
    rdx = v8050;

    // 0x140b8a2bd: mov rax, r13
    rax = v8131;

    // 0x140b8a2c0: or rax, rdx
    rax = v8159;

    // 0x140b8a2c3: mov r11, rdx
    r11 = v8152;

    // 0x140b8a2ca: imul rcx, rax
    rcx = v8142;

    // 0x140b8a2ce: mov rdx, rax
    rdx = v8161;

    // 0x140b8a2d5: add rcx, rdi
    rcx = v8181;

    // 0x140b8a2e6: mov rax, qword ptr [rbp - 0xb0]
    rax = v3403;

    // 0x140b8a2fb: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5879;

    // 0x140b8a302: lea r8, [rdi + rbx]
    r8 = t111;

    // 0x140b8a306: add r8, r12
    r8 = t112;

    // 0x140b8a309: or rsi, qword ptr [rbp - 0x20]
    rsi = v7910;

    // 0x140b8a30d: imul rsi, r8
    rsi = v8231;

    // 0x140b8a311: sub r12, rsi
    r12 = t113;

    // 0x140b8a314: add rbx, r9
    rbx = v8225;

    // 0x140b8a317: add rbx, r12
    rbx = t114;

    // 0x140b8a328: sub r8, rsi
    r8 = t115;

    // 0x140b8a32b: add rsi, r12
    rsi = t116;

    // 0x140b8a333: sub r8, rbx
    r8 = v8280;

    // 0x140b8a336: add rsi, rbx
    rsi = v8288;

    // 0x140b8a343: add rbx, rsi
    rbx = t117;

    // 0x140b8a34a: add rbx, r8
    rbx = v8318;

    // 0x140b8a351: mov rax, qword ptr [rbp - 0xd8]
    rax = v7192;

    // 0x140b8a358: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6452;

    // 0x140b8a35f: sub rax, rcx
    rax = v8349;

    // 0x140b8a362: imul rax, rdx
    rax = v8353;

    // 0x140b8a366: add rax, rcx
    rax = v8361;

    // 0x140b8a370: mov r15, r10
    r15 = v7997;

    // 0x140b8a373: mov rbx, r9
    rbx = v7513;

    // 0x140b8a376: or rbx, rdi
    rbx = v8227;

    // 0x140b8a379: lea r8, [r9 + rdi]
    r8 = v8227;

    // 0x140b8a37d: mov rsi, r8
    rsi = v8395;

    // 0x140b8a380: sub rsi, rbx
    rsi = t118;

    // 0x140b8a383: mov rbx, r9
    rbx = v7513;

    // 0x140b8a393: mov r12, r8
    r12 = v8395;

    // 0x140b8a396: and r12, rdx
    r12 = t119;

    // 0x140b8a399: mov rax, rdi
    rax = v8227;

    // 0x140b8a39c: shr rax, 0x24
    rax = t120;

    // 0x140b8a3a0: mov r14, r9
    r14 = v7513;

    // 0x140b8a3aa: or ecx, eax
    rcx = t121;

    // 0x140b8a3af: adc r14d, eax
    r14 = t122;

    // 0x140b8a3b2: and rdx, rsi
    rdx = t123;

    // 0x140b8a3b8: sbb r14d, ecx
    r14 = t124;

    // 0x140b8a3bb: shl r14, 0x24
    r14 = t125;

    // 0x140b8a3bf: or r14, rdx
    r14 = t126;

    // 0x140b8a3c2: mov rax, qword ptr [rbp - 0x148]
    rax = v5892;

    // 0x140b8a3c9: sub rax, r14
    rax = t127;

    // 0x140b8a3d1: add rax, r14
    rax = v8503;

    // 0x140b8a3d4: mov r11, rax
    r11 = v8524;

    // 0x140b8a3d7: mov rax, r9
    rax = v7513;

    // 0x140b8a3e7: and r8, rdx
    r8 = t128;

    // 0x140b8a3ea: shr rdi, 0x27
    rdi = t129;

    // 0x140b8a3f5: or ecx, edi
    rcx = t130;

    // 0x140b8a3fa: adc r9d, edi
    r9 = t131;

    // 0x140b8a3fd: and rsi, rdx
    rsi = t132;

    // 0x140b8a403: sbb r9d, ecx
    r9 = t133;

    // 0x140b8a406: shl r9, 0x27
    r9 = t134;

    // 0x140b8a40a: or r9, rsi
    r9 = t135;

    // 0x140b8a417: imul rax, r9
    rax = t136;

    // 0x140b8a41b: sub r9, r11
    r9 = t137;

    // 0x140b8a41e: mov r10, qword ptr [rbp - 0x10]
    r10 = v7444;

    // 0x140b8a426: sub rax, r11
    rax = t138;

    // 0x140b8a429: add r11, r9
    r11 = v8532;

    // 0x140b8a42c: sub rax, r9
    rax = v8651;

    // 0x140b8a42f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7591;

    // 0x140b8a437: add rax, r11
    rax = v8659;

    // 0x140b8a441: mov r14, r15
    r14 = v8384;

    // 0x140b8a444: mov rbx, qword ptr [rbp - 0x158]
    rbx = v5998;

    // 0x140b8a45b: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3174;

    // 0x140b8a466: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6101;

    // 0x140b8a470: imul rcx, rbx
    rcx = v8728;

    // 0x140b8a493: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3754;

    // 0x140b8a4a2: lea rcx, [rdx + r8]
    rcx = v8760;

    // 0x140b8a4a9: mov r15, qword ptr [rbp - 0x20]
    r15 = v6505;

    // 0x140b8a4b1: add r8, rsi
    r8 = v8786;

    // 0x140b8a4b4: add rdx, r8
    rdx = v8760;

    // 0x140b8a4b7: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v4583;

    // 0x140b8a4be: sub r9, r8
    r9 = v8806;

    // 0x140b8a4c1: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v4556;

    // 0x140b8a4c8: add r11, qword ptr [rbp - 0x1b0]
    r11 = v4166;

    // 0x140b8a4e3: sub rax, rsi
    rax = v8832;

    // 0x140b8a4e6: sub r8, rsi
    r8 = v8840;

    // 0x140b8a4e9: mov r12, qword ptr [rbp - 0x18]
    r12 = v7737;

    // 0x140b8a4f1: add rdx, rax
    rdx = v8798;

    // 0x140b8a4f4: mov rcx, r9
    rcx = v8808;

    // 0x140b8a4f7: sub rcx, rax
    rcx = v8878;

    // 0x140b8a4fa: sub r8, rax
    r8 = v8856;

    // 0x140b8a501: add rdx, rcx
    rdx = v8870;

    // 0x140b8a504: sub r8, rcx
    r8 = v8888;

    // 0x140b8a50b: add r8, rdx
    r8 = v8900;

    // 0x140b8a51f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5905;

    // 0x140b8a526: imul rax, rcx
    rax = t139;

    // 0x140b8a52a: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7496;

    // 0x140b8a531: sub rcx, rdx
    rcx = v8941;

    // 0x140b8a534: or r13, r10
    r13 = v8131;

    // 0x140b8a537: imul r13, rcx
    r13 = v8949;

    // 0x140b8a53b: sub rax, rdx
    rax = v8943;

    // 0x140b8a53e: sub rax, r13
    rax = t140;

    // 0x140b8a545: add rax, r13
    rax = v8964;

    // 0x140b8a548: add rax, rdx
    rax = v8988;

    // 0x140b8a560: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5918;

    // 0x140b8a581: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5970;

    // 0x140b8a588: imul r8, rcx
    r8 = t141;

    // 0x140b8a58c: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5985;

    // 0x140b8a593: sub rcx, rdx
    rcx = t142;

    // 0x140b8a596: imul rcx, rbx
    rcx = v9054;

    // 0x140b8a59a: add rcx, rdx
    rcx = t143;

    // 0x140b8a5a7: imul r9, rcx
    r9 = t144;

    // 0x140b8a5b5: imul rbx, rcx
    rbx = t145;

    // 0x140b8a5b9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7519;

    // 0x140b8a5bd: sub r9, rsi
    r9 = v9076;

    // 0x140b8a5c0: mov r11, qword ptr [rbp - 0x30]
    r11 = v6352;

    // 0x140b8a5cc: sub rbx, r14
    rbx = v9082;

    // 0x140b8a5cf: mov r13, r15
    r13 = v8784;

    // 0x140b8a5d6: sub r8, r14
    r8 = v9048;

    // 0x140b8a5d9: add r14, rbx
    r14 = v9114;

    // 0x140b8a5dc: sub r8, rbx
    r8 = v9118;

    // 0x140b8a5df: add rbx, r9
    rbx = v9098;

    // 0x140b8a5e6: add rbx, r8
    rbx = v9150;

    // 0x140b8a5ec: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8152;

    // 0x140b8a5f4: or rdx, qword ptr [rbp - 0xa0]
    rdx = v8015;

    // 0x140b8a5fb: or rdx, r12
    rdx = v9176;

    // 0x140b8a5fe: mov r10, r12
    r10 = v8864;

    // 0x140b8a601: imul rdx, rdi
    rdx = v9036;

    // 0x140b8a615: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x140b8a62e: mov rcx, qword ptr [rbp - 0x188]
    rcx = v5931;

    // 0x140b8a639: mov r15, qword ptr [rbp - 0x38]
    r15 = v7591;

    // 0x140b8a641: add rax, rcx
    rax = v9229;

    // 0x140b8a64c: mov rax, qword ptr [rbp - 0xb8]
    rax = v5944;

    // 0x140b8a653: mov rcx, qword ptr [rbp - 0x180]
    rcx = v6067;

    // 0x140b8a65a: sub rax, rcx
    rax = v9260;

    // 0x140b8a65d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8161;

    // 0x140b8a661: imul rax, rdx
    rax = v9264;

    // 0x140b8a665: add rax, rcx
    rax = v9274;

    // 0x140b8a670: mov rax, qword ptr [rbp - 0x190]
    rax = v5957;

    // 0x140b8a677: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6084;

    // 0x140b8a67e: sub rax, rcx
    rax = v9297;

    // 0x140b8a681: imul rax, rdx
    rax = v9301;

    // 0x140b8a685: add rax, rcx
    rax = v9309;

    // 0x140b8a690: add r14, r8
    r14 = v9150;

    // 0x140b8a693: add rbx, r14
    rbx = v9332;

    // 0x140b8a6a8: mov rcx, qword ptr [rbp - 0x198]
    rcx = v5741;

    // 0x140b8a6af: sub rax, rcx
    rax = t146;

    // 0x140b8a6b6: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5827;

    // 0x140b8a6ba: add rcx, rdi
    rcx = t147;

    // 0x140b8a6bd: add rcx, rax
    rcx = v9377;

    // 0x140b8a6ca: sub rax, rcx
    rax = t148;

    // 0x140b8a6d1: add rax, rcx
    rax = v9385;

    // 0x140b8a6d4: sub rsi, rax
    rsi = t149;

    // 0x140b8a6e1: add rcx, rsi
    rcx = t150;

    // 0x140b8a6e8: mov rdx, rax
    rdx = v9407;

    // 0x140b8a6eb: neg rdx
    rdx = t151;

    // 0x140b8a6ee: sub rdx, rcx
    rdx = v9439;

    // 0x140b8a6fb: add rsi, rdx
    rsi = t152;

    // 0x140b8a6fe: add rcx, rax
    rcx = v9407;

    // 0x140b8a70b: add rax, rcx
    rax = t153;

    // 0x140b8a712: add rax, rsi
    rax = v9475;

    // 0x140b8a73c: mov rax, qword ptr [rbp - 0x80]
    rax = v7609;

    // 0x140b8a740: add rax, rdi
    rax = t154;

    // 0x140b8a743: sub rax, rcx
    rax = v9531;

    // 0x140b8a746: mov rdx, rax
    rdx = v9539;

    // 0x140b8a753: add rax, rdx
    rax = t155;

    // 0x140b8a760: add rdx, rcx
    rdx = v9559;

    // 0x140b8a767: add rdx, rax
    rdx = v9561;

    // 0x140b8a772: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3403;

    // 0x140b8a78f: sub rax, rcx
    rax = v9594;

    // 0x140b8a7b5: add rax, rcx
    rax = v9640;

    // 0x140b8a7b8: add rax, rdx
    rax = v9642;

    // 0x140b8a7e9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6142;

    // 0x140b8a7f0: imul rax, rcx
    rax = t156;

    // 0x140b8a7fe: imul rsi, rcx
    rsi = t157;

    // 0x140b8a80c: add rdx, rsi
    rdx = t158;

    // 0x140b8a813: sub rsi, rdx
    rsi = v9708;

    // 0x140b8a820: add rcx, rsi
    rcx = t159;

    // 0x140b8a827: sub rsi, rcx
    rsi = v9726;

    // 0x140b8a82a: mov r9, rcx
    r9 = v9744;

    // 0x140b8a837: add rcx, rsi
    rcx = t160;

    // 0x140b8a83e: sub rsi, rcx
    rsi = v9748;

    // 0x140b8a84b: add rdi, rsi
    rdi = t161;

    // 0x140b8a853: sub rsi, rdi
    rsi = v9772;

    // 0x140b8a860: add r8, rsi
    r8 = t162;

    // 0x140b8a867: add rax, rbx
    rax = t163;

    // 0x140b8a86a: add rax, rdx
    rax = v9816;

    // 0x140b8a86d: add rax, r9
    rax = v9824;

    // 0x140b8a870: add rax, rcx
    rax = v9832;

    // 0x140b8a873: add rax, rdi
    rax = v9840;

    // 0x140b8a876: add rax, r8
    rax = v9848;

    // 0x140b8a883: add rcx, rax
    rcx = t164;

    // 0x140b8a886: add rcx, qword ptr [rbp - 0x50]
    rcx = t165;

    // 0x140b8a891: pop rbp
    rbp = v2057;

    // 0x14047c368: mov rsp, r12
    rsp = v9214;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7862;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8110;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8198;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8330;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8365;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8681;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8920;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8996;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9206;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9241;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9278;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9313;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9340;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9914;

    // 0x14014ff7b: mov rax, rcx
    rax = v9908;

    // 0x14014ff88: mov r10, rsi
    r10 = v10042;

    // 0x14014ff8b: imul r10, r8
    r10 = t166;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10050;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t167;

    // 0x14014ff96: mov rcx, r10
    rcx = v10050;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t168;

    // 0x14014ff9d: shr rbx, cl
    rbx = t169;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9964;

    // 0x14014ffa3: xor rbx, r10
    rbx = t170;

    // 0x14014ffa6: imul rbx, r8
    rbx = t171;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t172;

    // 0x14014ffb1: or rax, r9
    rax = v9938;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t173;

    // 0x14014ffc9: neg rcx
    rcx = t174;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t175;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t176;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t177;

    // 0x14014fff8: imul rdx, rbx
    rdx = t178;

    // 0x140150003: sub r9, rdx
    r9 = t179;

    // 0x140150006: mov rdx, rax
    rdx = v10106;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t184;
    *(uint8_t*)0x7fff001fee4a = t185;
    *(uint8_t*)0x7fff001fee49 = t186;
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
    *(uint8_t*)0x7fff001fee77 = t187;
    *(uint8_t*)0x7fff001fee76 = t188;
    *(uint8_t*)0x7fff001fee75 = t189;
    *(uint8_t*)0x7fff001fee74 = t190;
    *(uint8_t*)0x7fff001fee73 = t191;
    *(uint8_t*)0x7fff001fee72 = t192;
    *(uint8_t*)0x7fff001fee71 = t193;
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
    *(uint8_t*)0x7fff001fee97 = t194;
    *(uint8_t*)0x7fff001fee96 = t195;
    *(uint8_t*)0x7fff001fee95 = t196;
    *(uint8_t*)0x7fff001fee94 = t197;
    *(uint8_t*)0x7fff001fee93 = t198;
    *(uint8_t*)0x7fff001fee92 = t199;
    *(uint8_t*)0x7fff001fee91 = t200;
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
    *(uint8_t*)0x7fff001feecf = t201;
    *(uint8_t*)0x7fff001feece = t202;
    *(uint8_t*)0x7fff001feecd = t203;
    *(uint8_t*)0x7fff001feecc = t204;
    *(uint8_t*)0x7fff001feecb = t205;
    *(uint8_t*)0x7fff001feeca = t206;
    *(uint8_t*)0x7fff001feec9 = t207;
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
    *(uint8_t*)0x7fff001fee27 = t208;
    *(uint8_t*)0x7fff001fee26 = t209;
    *(uint8_t*)0x7fff001fee25 = t210;
    *(uint8_t*)0x7fff001fee24 = t211;
    *(uint8_t*)0x7fff001fee23 = t212;
    *(uint8_t*)0x7fff001fee22 = t213;
    *(uint8_t*)0x7fff001fee21 = t214;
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
    *(uint8_t*)0x7fff001fef2f = t215;
    *(uint8_t*)0x7fff001fef2e = t216;
    *(uint8_t*)0x7fff001fef2d = t217;
    *(uint8_t*)0x7fff001fef2c = t218;
    *(uint8_t*)0x7fff001fef2b = t219;
    *(uint8_t*)0x7fff001fef2a = t220;
    *(uint8_t*)0x7fff001fef29 = t221;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t222;
    *(uint8_t*)0x7fff001fef3e = t223;
    *(uint8_t*)0x7fff001fef3d = t224;
    *(uint8_t*)0x7fff001fef3c = t225;
    *(uint8_t*)0x7fff001fef3b = t226;
    *(uint8_t*)0x7fff001fef3a = t227;
    *(uint8_t*)0x7fff001fef39 = t228;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t229;
    *(uint8_t*)0x7fff001fef46 = t230;
    *(uint8_t*)0x7fff001fef45 = t231;
    *(uint8_t*)0x7fff001fef44 = t232;
    *(uint8_t*)0x7fff001fef43 = t233;
    *(uint8_t*)0x7fff001fef42 = t234;
    *(uint8_t*)0x7fff001fef41 = t235;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t236;
    *(uint8_t*)0x7fff001fef66 = t237;
    *(uint8_t*)0x7fff001fef65 = t238;
    *(uint8_t*)0x7fff001fef64 = t239;
    *(uint8_t*)0x7fff001fef63 = t240;
    *(uint8_t*)0x7fff001fef62 = t241;
    *(uint8_t*)0x7fff001fef61 = t242;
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
    *(uint8_t*)0x7fff001fef97 = t243;
    *(uint8_t*)0x7fff001fef96 = t244;
    *(uint8_t*)0x7fff001fef95 = t245;
    *(uint8_t*)0x7fff001fef94 = t246;
    *(uint8_t*)0x7fff001fef93 = t247;
    *(uint8_t*)0x7fff001fef92 = t248;
    *(uint8_t*)0x7fff001fef91 = t249;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t250;
    *(uint8_t*)0x7fff001fef9e = t251;
    *(uint8_t*)0x7fff001fef9d = t252;
    *(uint8_t*)0x7fff001fef9c = t253;
    *(uint8_t*)0x7fff001fef9b = t254;
    *(uint8_t*)0x7fff001fef9a = t255;
    *(uint8_t*)0x7fff001fef99 = t256;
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
    *(uint8_t*)0x7fff001fefb7 = t257;
    *(uint8_t*)0x7fff001fefb6 = t258;
    *(uint8_t*)0x7fff001fefb5 = t259;
    *(uint8_t*)0x7fff001fefb4 = t260;
    *(uint8_t*)0x7fff001fefb3 = t261;
    *(uint8_t*)0x7fff001fefb2 = t262;
    *(uint8_t*)0x7fff001fefb1 = t263;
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

    // 0x1403f65f9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400c1f95: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400c1fa3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400c1fb5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1400c1fc7: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1400c1fdc: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140b89153: push rbp
    *(uint8_t*)0x7fff001fee37 = t236;
    *(uint8_t*)0x7fff001fee36 = t237;
    *(uint8_t*)0x7fff001fee35 = t238;
    *(uint8_t*)0x7fff001fee34 = t239;
    *(uint8_t*)0x7fff001fee33 = t240;
    *(uint8_t*)0x7fff001fee32 = t241;
    *(uint8_t*)0x7fff001fee31 = t242;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b89185: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf31023a337c2c2d3;

    // 0x140b8919b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf31023a337c2c2d4;

    // 0x140b891a2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2875;

    // 0x140b891b0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2890;

    // 0x140b891b4: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x140b891d6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xce43dd8c0abd36e9;

    // 0x140b891e9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xce43dd8c0abd36ea;

    // 0x140b891ef: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2973;

    // 0x140b89223: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6154a9dd495d7dd4;

    // 0x140b8922c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3042;

    // 0x140b89265: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3114;

    // 0x140b892f8: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b89305: cmp rbx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b8934d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3403;

    // 0x140b89362: cmp rcx, r11
    *(bytes<0>*)<sym> = 0xfffffffebfffc23d;

    // 0x140b89451: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4ad2230feecb80ee;

    // 0x140b89465: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xb0;
    *(uint8_t*)0x7fff001fed76 = 0xf;
    *(uint8_t*)0x7fff001fed75 = 0x82;
    *(uint8_t*)0x7fff001fed74 = 0xe5;
    *(uint8_t*)0x7fff001fed73 = 0xf1;
    *(uint8_t*)0x7fff001fed72 = 0x25;
    *(uint8_t*)0x7fff001fed71 = 0xd3;
    *(uint64_t*)0x7fff001fed70 = v3754;

    // 0x140b89497: mov qword ptr [rbp - 0x1b8], r13
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3174;

    // 0x140b894bd: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140b89540: cmp rbx, r14
    *(bytes<0>*)<sym> = v3851;

    // 0x140b89547: cmp rsi, r14
    *(bytes<0>*)<sym> = v3904;

    // 0x140b89566: cmp r11, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b89572: cmp r11, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b895a7: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0xea;
    *(uint8_t*)0x7fff001fec86 = 0x7f;
    *(uint8_t*)0x7fff001fec85 = 0xb1;
    *(uint8_t*)0x7fff001fec84 = 0x87;
    *(uint8_t*)0x7fff001fec83 = 0xb0;
    *(uint8_t*)0x7fff001fec82 = 0x19;
    *(uint8_t*)0x7fff001fec81 = 0x42;
    *(uint64_t*)0x7fff001fec80 = v4166;

    // 0x140b895c9: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x7b01942d4;

    // 0x140b896b7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x555a514a8e7ab884;

    // 0x140b896c9: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4556;

    // 0x140b896e0: mov qword ptr [rbp - 0x1a0], r15
    *(uint8_t*)0x7fff001fec97 = 0x3a;
    *(uint8_t*)0x7fff001fec96 = 0x70;
    *(uint8_t*)0x7fff001fec95 = 0x2e;
    *(uint8_t*)0x7fff001fec94 = 0xa1;
    *(uint8_t*)0x7fff001fec93 = 0xbe;
    *(uint8_t*)0x7fff001fec92 = 0xf3;
    *(uint8_t*)0x7fff001fec91 = 0x6f;
    *(uint64_t*)0x7fff001fec90 = v4583;

    // 0x140b896f8: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v4624;

    // 0x140b8973a: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4699;

    // 0x140b8976b: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4759;

    // 0x140b8979c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4819;

    // 0x140b897ca: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4879;

    // 0x140b897f8: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4939;

    // 0x140b898b2: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v5167;

    // 0x140b89934: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v5331;

    // 0x140b89963: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5394;

    // 0x140b89971: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x2f;
    *(uint8_t*)0x7fff001fedde = 0x82;
    *(uint8_t*)0x7fff001feddd = 0x1b;
    *(uint8_t*)0x7fff001feddc = 0x12;
    *(uint8_t*)0x7fff001feddb = 0x4a;
    *(uint8_t*)0x7fff001fedda = 0x2d;
    *(uint8_t*)0x7fff001fedd9 = 0x8c;
    *(uint64_t*)0x7fff001fedd8 = v2833;

    // 0x140b899ac: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x14;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v5482;

    // 0x140b89a94: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = t264;
    *(uint8_t*)0x7fff001fec9e = t265;
    *(uint8_t*)0x7fff001fec9d = t266;
    *(uint8_t*)0x7fff001fec9c = t267;
    *(uint8_t*)0x7fff001fec9b = t268;
    *(uint8_t*)0x7fff001fec9a = t269;
    *(uint8_t*)0x7fff001fec99 = t270;
    *(uint64_t*)0x7fff001fec98 = v5741;

    // 0x140b89adc: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x33;
    *(uint8_t*)0x7fff001fedee = 0xdb;
    *(uint8_t*)0x7fff001feded = 0xf7;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0xbd;
    *(uint8_t*)0x7fff001fedea = 0xe1;
    *(uint8_t*)0x7fff001fede9 = 0xe7;
    *(uint64_t*)0x7fff001fede8 = v5827;

    // 0x140b89ae4: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t271;
    *(uint8_t*)0x7fff001fed16 = t272;
    *(uint8_t*)0x7fff001fed15 = t273;
    *(uint8_t*)0x7fff001fed14 = t274;
    *(uint8_t*)0x7fff001fed13 = t275;
    *(uint8_t*)0x7fff001fed12 = t276;
    *(uint8_t*)0x7fff001fed11 = t277;
    *(uint64_t*)0x7fff001fed10 = v5840;

    // 0x140b89aef: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t278;
    *(uint8_t*)0x7fff001fed0e = t279;
    *(uint8_t*)0x7fff001fed0d = t280;
    *(uint8_t*)0x7fff001fed0c = t281;
    *(uint8_t*)0x7fff001fed0b = t282;
    *(uint8_t*)0x7fff001fed0a = t283;
    *(uint8_t*)0x7fff001fed09 = t284;
    *(uint64_t*)0x7fff001fed08 = v5853;

    // 0x140b89afa: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5866;

    // 0x140b89b02: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t285;
    *(uint8_t*)0x7fff001fecfe = t286;
    *(uint8_t*)0x7fff001fecfd = t287;
    *(uint8_t*)0x7fff001fecfc = t288;
    *(uint8_t*)0x7fff001fecfb = t289;
    *(uint8_t*)0x7fff001fecfa = t290;
    *(uint8_t*)0x7fff001fecf9 = t291;
    *(uint64_t*)0x7fff001fecf8 = v5879;

    // 0x140b89b10: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t292;
    *(uint8_t*)0x7fff001fecee = t293;
    *(uint8_t*)0x7fff001feced = t294;
    *(uint8_t*)0x7fff001fecec = t295;
    *(uint8_t*)0x7fff001feceb = t296;
    *(uint8_t*)0x7fff001fecea = t297;
    *(uint8_t*)0x7fff001fece9 = t298;
    *(uint64_t*)0x7fff001fece8 = v5892;

    // 0x140b89b1e: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t299;
    *(uint8_t*)0x7fff001fecd6 = t300;
    *(uint8_t*)0x7fff001fecd5 = t301;
    *(uint8_t*)0x7fff001fecd4 = t302;
    *(uint8_t*)0x7fff001fecd3 = t303;
    *(uint8_t*)0x7fff001fecd2 = t304;
    *(uint8_t*)0x7fff001fecd1 = t305;
    *(uint64_t*)0x7fff001fecd0 = v5905;

    // 0x140b89b2c: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5918;

    // 0x140b89b3a: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5931;

    // 0x140b89b48: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t306;
    *(uint8_t*)0x7fff001fed7e = t307;
    *(uint8_t*)0x7fff001fed7d = t308;
    *(uint8_t*)0x7fff001fed7c = t309;
    *(uint8_t*)0x7fff001fed7b = t310;
    *(uint8_t*)0x7fff001fed7a = t311;
    *(uint8_t*)0x7fff001fed79 = t312;
    *(uint64_t*)0x7fff001fed78 = v5944;

    // 0x140b89b56: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = t313;
    *(uint8_t*)0x7fff001feca6 = t314;
    *(uint8_t*)0x7fff001feca5 = t315;
    *(uint8_t*)0x7fff001feca4 = t316;
    *(uint8_t*)0x7fff001feca3 = t317;
    *(uint8_t*)0x7fff001feca2 = t318;
    *(uint8_t*)0x7fff001feca1 = t319;
    *(uint64_t*)0x7fff001feca0 = v5957;

    // 0x140b89b64: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = t320;
    *(uint8_t*)0x7fff001fecc6 = t321;
    *(uint8_t*)0x7fff001fecc5 = t322;
    *(uint8_t*)0x7fff001fecc4 = t323;
    *(uint8_t*)0x7fff001fecc3 = t324;
    *(uint8_t*)0x7fff001fecc2 = t325;
    *(uint8_t*)0x7fff001fecc1 = t326;
    *(uint64_t*)0x7fff001fecc0 = v5970;

    // 0x140b89b79: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0xd;
    *(uint8_t*)0x7fff001fecbe = 0xa9;
    *(uint8_t*)0x7fff001fecbd = 0xc4;
    *(uint8_t*)0x7fff001fecbc = 0x2d;
    *(uint8_t*)0x7fff001fecbb = 0x4c;
    *(uint8_t*)0x7fff001fecba = 0x17;
    *(uint8_t*)0x7fff001fecb9 = 0x16;
    *(uint64_t*)0x7fff001fecb8 = v5985;

    // 0x140b89b87: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xe5;
    *(uint8_t*)0x7fff001fecda = 0xe7;
    *(uint8_t*)0x7fff001fecd9 = 0x3e;
    *(uint64_t*)0x7fff001fecd8 = v5998;

    // 0x140b89ba3: mov qword ptr [rcx + r11], rdi
    *(uint8_t*)0x7fff001ff097 = 0xb0;
    *(uint8_t*)0x7fff001ff096 = 0xf;
    *(uint8_t*)0x7fff001ff095 = 0x82;
    *(uint8_t*)0x7fff001ff094 = 0xe5;
    *(uint8_t*)0x7fff001ff093 = 0xf1;
    *(uint8_t*)0x7fff001ff092 = 0x25;
    *(uint8_t*)0x7fff001ff091 = 0xd3;
    *(uint64_t*)0x7fff001ff090 = v6015;

    // 0x140b89bbe: cmp rax, rcx
    *(bytes<0>*)<sym> = t327;

    // 0x140b89bd6: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6067;

    // 0x140b89bf2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6084;

    // 0x140b89c25: and r8d, esi
    *(bytes<0>*)<sym> = t328;

    // 0x140b89c28: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t329;
    *(uint8_t*)0x7fff001fed9e = t330;
    *(uint8_t*)0x7fff001fed9d = t331;
    *(uint8_t*)0x7fff001fed9c = t332;
    *(uint8_t*)0x7fff001fed9b = t333;
    *(uint8_t*)0x7fff001fed9a = t334;
    *(uint8_t*)0x7fff001fed99 = t335;
    *(uint64_t*)0x7fff001fed98 = v6142;

    // 0x140b89c75: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x72;
    *(uint8_t*)0x7fff001fed26 = 0x21;
    *(uint8_t*)0x7fff001fed25 = 0xfa;
    *(uint8_t*)0x7fff001fed24 = 0x37;
    *(uint8_t*)0x7fff001fed23 = 0xb9;
    *(uint8_t*)0x7fff001fed22 = 0xd2;
    *(uint8_t*)0x7fff001fed21 = 0x51;
    *(uint64_t*)0x7fff001fed20 = v6231;

    // 0x140b89cb8: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xbd;
    *(uint8_t*)0x7fff001fed1e = 0x7d;
    *(uint8_t*)0x7fff001fed1d = 0x30;
    *(uint8_t*)0x7fff001fed1c = 0xca;
    *(uint8_t*)0x7fff001fed1b = 0xde;
    *(uint8_t*)0x7fff001fed1a = 0x32;
    *(uint8_t*)0x7fff001fed19 = 0xc;
    *(uint64_t*)0x7fff001fed18 = v6311;

    // 0x140b89ccc: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xd8;

    // 0x140b89cd7: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6352;

    // 0x140b89d05: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x86;
    *(uint8_t*)0x7fff001fecf6 = 0xc1;
    *(uint8_t*)0x7fff001fecf5 = 0x4d;
    *(uint8_t*)0x7fff001fecf4 = 0xd6;
    *(uint8_t*)0x7fff001fecf3 = 0xb7;
    *(uint8_t*)0x7fff001fecf2 = 0x48;
    *(uint8_t*)0x7fff001fecf1 = 0x57;
    *(uint64_t*)0x7fff001fecf0 = v6101;

    // 0x140b89d50: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xd2;
    *(uint8_t*)0x7fff001fed2e = 0x3e;
    *(uint8_t*)0x7fff001fed2d = 0x11;
    *(uint8_t*)0x7fff001fed2c = 0x84;
    *(uint8_t*)0x7fff001fed2b = 0x2;
    *(uint8_t*)0x7fff001fed2a = 0x36;
    *(uint8_t*)0x7fff001fed29 = 0xf5;
    *(uint64_t*)0x7fff001fed28 = v6481;

    // 0x140b89d68: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6505;

    // 0x140b89d9b: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x14;
    *(uint8_t*)0x7fff001fedae = 0xee;
    *(uint8_t*)0x7fff001fedad = 0x1f;
    *(uint8_t*)0x7fff001fedac = 0xd5;
    *(uint8_t*)0x7fff001fedab = 0xac;
    *(uint8_t*)0x7fff001fedaa = 0x2c;
    *(uint8_t*)0x7fff001feda9 = 0x2e;
    *(uint64_t*)0x7fff001feda8 = v6576;

    // 0x140b89e52: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x5f;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xb1;
    *(uint8_t*)0x7fff001fed44 = 0x32;
    *(uint8_t*)0x7fff001fed43 = 0xf8;
    *(uint8_t*)0x7fff001fed42 = 0xee;
    *(uint8_t*)0x7fff001fed41 = 0xd7;
    *(uint64_t*)0x7fff001fed40 = v6787;

    // 0x140b89e70: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x4d;
    *(uint8_t*)0x7fff001fed4e = 0xe0;
    *(uint8_t*)0x7fff001fed4d = 0xf7;
    *(uint8_t*)0x7fff001fed4c = 0x7e;
    *(uint8_t*)0x7fff001fed4b = 0x77;
    *(uint8_t*)0x7fff001fed4a = 0x53;
    *(uint8_t*)0x7fff001fed49 = 0xca;
    *(uint64_t*)0x7fff001fed48 = v6827;

    // 0x140b89e95: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6870;

    // 0x140b89eb8: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6452;

    // 0x140b89ef0: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x82;
    *(uint8_t*)0x7fff001fed56 = 0x4c;
    *(uint8_t*)0x7fff001fed55 = 0xaa;
    *(uint8_t*)0x7fff001fed54 = 0x8c;
    *(uint8_t*)0x7fff001fed53 = 0x67;
    *(uint8_t*)0x7fff001fed52 = 0xb6;
    *(uint8_t*)0x7fff001fed51 = 0xf5;
    *(uint64_t*)0x7fff001fed50 = v6985;

    // 0x140b89f28: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7049;

    // 0x140b89f36: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x18;
    *(uint8_t*)0x7fff001fece6 = 0x3a;
    *(uint8_t*)0x7fff001fece5 = 0xf3;
    *(uint8_t*)0x7fff001fece4 = 0x6d;
    *(uint8_t*)0x7fff001fece3 = 0xa4;
    *(uint8_t*)0x7fff001fece2 = 0xa2;
    *(uint8_t*)0x7fff001fece1 = 0x64;
    *(uint64_t*)0x7fff001fece0 = v7078;

    // 0x140b89f43: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t336;
    *(uint8_t*)0x7fff001fed6e = t337;
    *(uint8_t*)0x7fff001fed6d = t338;
    *(uint8_t*)0x7fff001fed6c = t339;
    *(uint8_t*)0x7fff001fed6b = t340;
    *(uint8_t*)0x7fff001fed6a = t341;
    *(uint8_t*)0x7fff001fed69 = t342;
    *(uint64_t*)0x7fff001fed68 = v6868;

    // 0x140b8a004: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t343;
    *(uint8_t*)0x7fff001fed5e = t344;
    *(uint8_t*)0x7fff001fed5d = t345;
    *(uint8_t*)0x7fff001fed5c = t346;
    *(uint8_t*)0x7fff001fed5b = t347;
    *(uint8_t*)0x7fff001fed5a = t348;
    *(uint8_t*)0x7fff001fed59 = t349;
    *(uint64_t*)0x7fff001fed58 = v7192;

    // 0x140b8a071: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7444;

    // 0x140b8a091: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7479;

    // 0x140b8a0aa: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7496;

    // 0x140b8a0d5: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7519;

    // 0x140b8a117: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7578;

    // 0x140b8a128: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t350;
    *(uint8_t*)0x7fff001fedb6 = t351;
    *(uint8_t*)0x7fff001fedb5 = t352;
    *(uint8_t*)0x7fff001fedb4 = t353;
    *(uint8_t*)0x7fff001fedb3 = t354;
    *(uint8_t*)0x7fff001fedb2 = t355;
    *(uint8_t*)0x7fff001fedb1 = t356;
    *(uint64_t*)0x7fff001fedb0 = v7609;

    // 0x140b8a17b: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7737;

    // 0x140b8a18a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7764;

    // 0x140b8a233: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t357;
    *(uint8_t*)0x7fff001fede6 = t358;
    *(uint8_t*)0x7fff001fede5 = t359;
    *(uint8_t*)0x7fff001fede4 = t360;
    *(uint8_t*)0x7fff001fede3 = t361;
    *(uint8_t*)0x7fff001fede2 = t362;
    *(uint8_t*)0x7fff001fede1 = t363;
    *(uint64_t*)0x7fff001fede0 = v7960;

    // 0x140b8a23e: mov qword ptr [rcx], r10
    *(uint8_t*)0x7fff001fee47 = t357;
    *(uint8_t*)0x7fff001fee46 = t358;
    *(uint8_t*)0x7fff001fee45 = t359;
    *(uint8_t*)0x7fff001fee44 = t360;
    *(uint8_t*)0x7fff001fee43 = t361;
    *(uint8_t*)0x7fff001fee42 = t362;
    *(uint8_t*)0x7fff001fee41 = t363;
    *(uint64_t*)0x7fff001fee40 = v7960;

    // 0x140b8a241: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7862;

    // 0x140b8a256: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8015;

    // 0x140b8a290: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7591;

    // 0x140b8a29e: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t364;
    *(uint8_t*)0x7fff001fee76 = t365;
    *(uint8_t*)0x7fff001fee75 = t366;
    *(uint8_t*)0x7fff001fee74 = t367;
    *(uint8_t*)0x7fff001fee73 = t368;
    *(uint8_t*)0x7fff001fee72 = t369;
    *(uint8_t*)0x7fff001fee71 = t370;
    *(uint64_t*)0x7fff001fee70 = v8110;

    // 0x140b8a2c6: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8152;

    // 0x140b8a2d1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8161;

    // 0x140b8a2d8: mov qword ptr [r10 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8198;

    // 0x140b8a34d: mov qword ptr [r10 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t371;
    *(uint8_t*)0x7fff001fee96 = t372;
    *(uint8_t*)0x7fff001fee95 = t373;
    *(uint8_t*)0x7fff001fee94 = t374;
    *(uint8_t*)0x7fff001fee93 = t375;
    *(uint8_t*)0x7fff001fee92 = t376;
    *(uint8_t*)0x7fff001fee91 = t377;
    *(uint64_t*)0x7fff001fee90 = v8330;

    // 0x140b8a369: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t378;
    *(uint8_t*)0x7fff001feece = t379;
    *(uint8_t*)0x7fff001feecd = t380;
    *(uint8_t*)0x7fff001feecc = t381;
    *(uint8_t*)0x7fff001feecb = t382;
    *(uint8_t*)0x7fff001feeca = t383;
    *(uint8_t*)0x7fff001feec9 = t384;
    *(uint64_t*)0x7fff001feec8 = v8365;

    // 0x140b8a3aa: or ecx, eax
    *(bytes<0>*)<sym> = t385;

    // 0x140b8a3ac: cmp r12, rbx
    *(bytes<0>*)<sym> = v8420;

    // 0x140b8a3af: adc r14d, eax
    *(bytes<0>*)<sym> = t386;

    // 0x140b8a3b5: cmp r12, rdx
    *(bytes<0>*)<sym> = t387;

    // 0x140b8a3b8: sbb r14d, ecx
    *(bytes<0>*)<sym> = t388;

    // 0x140b8a3f5: or ecx, edi
    *(bytes<0>*)<sym> = t389;

    // 0x140b8a3f7: cmp r8, rax
    *(bytes<0>*)<sym> = v8545;

    // 0x140b8a3fa: adc r9d, edi
    *(bytes<0>*)<sym> = t390;

    // 0x140b8a400: cmp r8, rsi
    *(bytes<0>*)<sym> = t391;

    // 0x140b8a403: sbb r9d, ecx
    *(bytes<0>*)<sym> = t392;

    // 0x140b8a43a: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t393;
    *(uint8_t*)0x7fff001fef2e = t394;
    *(uint8_t*)0x7fff001fef2d = t395;
    *(uint8_t*)0x7fff001fef2c = t396;
    *(uint8_t*)0x7fff001fef2b = t397;
    *(uint8_t*)0x7fff001fef2a = t398;
    *(uint8_t*)0x7fff001fef29 = t399;
    *(uint64_t*)0x7fff001fef28 = v8681;

    // 0x140b8a50e: mov qword ptr [r14 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0xb0;
    *(uint8_t*)0x7fff001fef36 = 0xf;
    *(uint8_t*)0x7fff001fef35 = 0x82;
    *(uint8_t*)0x7fff001fef34 = 0xe5;
    *(uint8_t*)0x7fff001fef33 = 0xf1;
    *(uint8_t*)0x7fff001fef32 = 0x25;
    *(uint8_t*)0x7fff001fef31 = 0xd3;
    *(uint64_t*)0x7fff001fef30 = v8920;

    // 0x140b8a54b: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t400;
    *(uint8_t*)0x7fff001fef3e = t401;
    *(uint8_t*)0x7fff001fef3d = t402;
    *(uint8_t*)0x7fff001fef3c = t403;
    *(uint8_t*)0x7fff001fef3b = t404;
    *(uint8_t*)0x7fff001fef3a = t405;
    *(uint8_t*)0x7fff001fef39 = t406;
    *(uint64_t*)0x7fff001fef38 = v8996;

    // 0x140b8a61c: mov qword ptr [r12 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9206;

    // 0x140b8a644: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9241;

    // 0x140b8a668: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t407;
    *(uint8_t*)0x7fff001fef96 = t408;
    *(uint8_t*)0x7fff001fef95 = t409;
    *(uint8_t*)0x7fff001fef94 = t410;
    *(uint8_t*)0x7fff001fef93 = t411;
    *(uint8_t*)0x7fff001fef92 = t412;
    *(uint8_t*)0x7fff001fef91 = t413;
    *(uint64_t*)0x7fff001fef90 = v9278;

    // 0x140b8a688: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t414;
    *(uint8_t*)0x7fff001fef9e = t415;
    *(uint8_t*)0x7fff001fef9d = t416;
    *(uint8_t*)0x7fff001fef9c = t417;
    *(uint8_t*)0x7fff001fef9b = t418;
    *(uint8_t*)0x7fff001fef9a = t419;
    *(uint8_t*)0x7fff001fef99 = t420;
    *(uint64_t*)0x7fff001fef98 = v9313;

    // 0x140b8a696: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9340;

    // 0x140b8a715: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t421;
    *(uint8_t*)0x7fff001fefde = t422;
    *(uint8_t*)0x7fff001fefdd = t423;
    *(uint8_t*)0x7fff001fefdc = t424;
    *(uint8_t*)0x7fff001fefdb = t425;
    *(uint8_t*)0x7fff001fefda = t426;
    *(uint8_t*)0x7fff001fefd9 = t427;
    *(uint64_t*)0x7fff001fefd8 = v9487;

    // 0x140b8a76a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9573;

    // 0x140b8a7bb: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9650;

    // 0x140b8a7d7: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v9679;

    // 0x14047c36b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xc3;
    *(uint64_t*)0x7fff001fee38 = 0x14047c370;

    // 0x14047c378: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xc3;
    *(uint64_t*)0x7fff001feff8 = 0x14047c37c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t428;
    *(uint8_t*)0x7fff001feff6 = t429;
    *(uint8_t*)0x7fff001feff5 = t430;
    *(uint8_t*)0x7fff001feff4 = t431;
    *(uint8_t*)0x7fff001feff3 = t432;
    *(uint8_t*)0x7fff001feff2 = t433;
    *(uint8_t*)0x7fff001feff1 = t434;
    *(uint64_t*)0x7fff001feff0 = v9920;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t435;
    *(uint8_t*)0x7fff001fefee = t436;
    *(uint8_t*)0x7fff001fefed = t437;
    *(uint8_t*)0x7fff001fefec = t438;
    *(uint8_t*)0x7fff001fefeb = t439;
    *(uint8_t*)0x7fff001fefea = t440;
    *(uint8_t*)0x7fff001fefe9 = t441;
    *(uint64_t*)0x7fff001fefe8 = v9928;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t442;
    *(uint8_t*)0x7fff001fefe6 = t443;
    *(uint8_t*)0x7fff001fefe5 = t444;
    *(uint8_t*)0x7fff001fefe4 = t445;
    *(uint8_t*)0x7fff001fefe3 = t446;
    *(uint8_t*)0x7fff001fefe2 = t447;
    *(uint8_t*)0x7fff001fefe1 = t448;
    *(uint64_t*)0x7fff001fefe0 = v9960;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t449;
    *(uint8_t*)0x7fff001fefde = t450;
    *(uint8_t*)0x7fff001fefdd = t451;
    *(uint8_t*)0x7fff001fefdc = t452;
    *(uint8_t*)0x7fff001fefdb = t453;
    *(uint8_t*)0x7fff001fefda = t454;
    *(uint8_t*)0x7fff001fefd9 = t455;
    *(uint64_t*)0x7fff001fefd8 = v9958;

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
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;
```
