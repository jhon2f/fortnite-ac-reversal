# Devirtualized pseudocode — chain driver_1403aa48a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aa48a` |
| seed | `0x32600ff153545372` |
| insns_emulated | `4000` |
| expected_insns | `1314` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8b3d6333f4072d5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1228 |
| raw mem_writes | 6655 |
| stmts after lifting | 7883 |
| constant-only writes before fold | 6807 |
| constant-only writes after fold  | 6807 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 6111 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x8b3d6333f405e55
   rcx = 0xff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8b3d6333f4072d7
```

## CSE common sub-expressions

```
    t1 = (v4376 - v3848)
    t2 = (v4389 - v4133)
    t3 = (v4405 + v4397)
    t4 = (v5330 ^ v5326)
    t5 = (v5332 * v5326)
    t6 = (v5343 >> 0x3c)
    t7 = (v5352 >> 0x20)
    t8 = (v5354 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
    t9 = (v5361 ^ v5339)
   t10 = (v5377 ^ v5375)
   t11 = (v5379 * v5375)
   t12 = (v5390 >> 0x3c)
   t13 = (v5399 >> 0x20)
   t14 = (v5401 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t15 = (v5368 * v5326)
   t16 = (v5408 ^ v5386)
   t17 = (v5419 * v5375)
   t18 = (v5415 ^ v5426)
   t19 = (v5439 ^ v5437)
   t20 = (v5441 * v5437)
   t21 = (v5452 >> 0x3c)
   t22 = (v5461 >> 0x20)
   t23 = (v5463 >> (zext<64>(extract<7:0>(v5454)) & 0x3f))
   t24 = (v5477 + v5430)
   t25 = (v5470 ^ v5448)
   t26 = (v5487 * v5437)
   t27 = (v5494 ^ v5426)
   t28 = (v5505 ^ v5498)
   t29 = (v5516 ^ v5514)
   t30 = (v5518 * v5514)
   t31 = (v5529 >> 0x3c)
   t32 = (v5538 >> 0x20)
   t33 = (v5540 >> (zext<64>(extract<7:0>(v5531)) & 0x3f))
   t34 = (v5547 ^ v5525)
   t35 = (v5554 * v5514)
   t36 = (v5561 ^ v5426)
   t37 = (v5572 ^ v5565)
   t38 = (v5574 | v5507)
   t39 = concat(0x0, ((v5593 == 1) ? 0x1 : 0x0))
   t40 = (v5599 ^ v5597)
   t41 = (v5601 * v5597)
   t42 = (v5612 >> 0x3c)
   t43 = (v5621 >> 0x20)
   t44 = (v5623 >> (zext<64>(extract<7:0>(v5614)) & 0x3f))
   t45 = (v5630 ^ v5608)
   t46 = (v5637 * v5597)
   t47 = (v5644 ^ v5426)
   t48 = concat(0x0, ((v5663 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5669)
   t50 = (v5479 * v5677)
   t51 = (v5964 - v5951)
   t52 = (v5987 + v5951)
   t53 = (v6073 - v6080)
   t54 = (v6096 + v6088)
   t55 = (v6114 ^ v6110)
   t56 = (v6116 * v6110)
   t57 = (v6127 >> 0x3c)
   t58 = (v6136 >> 0x20)
   t59 = (v6138 >> (zext<64>(extract<7:0>(v6129)) & 0x3f))
   t60 = (v6145 ^ v6123)
   t61 = (v6160 * v6110)
   t62 = (v6173 ^ v6171)
   t63 = (v6175 * v6171)
   t64 = (v6186 >> 0x3c)
   t65 = (v6195 >> 0x20)
   t66 = (v6197 >> (zext<64>(extract<7:0>(v6188)) & 0x3f))
   t67 = (v6204 ^ v6182)
   t68 = (v6211 * v6171)
   t69 = (v6167 ^ v6218)
   t70 = (v6229 ^ v6222)
   t71 = (v6240 ^ v6238)
   t72 = (v6242 * v6238)
   t73 = (v6253 >> 0x3c)
   t74 = (v6262 >> 0x20)
   t75 = (v6264 >> (zext<64>(extract<7:0>(v6255)) & 0x3f))
   t76 = (v6271 ^ v6249)
   t77 = (v6278 * v6238)
   t78 = (v6285 ^ v6218)
   t79 = (v6298 ^ v6296)
   t80 = (v6302 * v6296)
   t81 = (v6313 >> 0x3c)
   t82 = (v6322 >> 0x20)
   t83 = (v6324 >> (zext<64>(extract<7:0>(v6315)) & 0x3f))
   t84 = (v6338 ^ v6289)
   t85 = (v6340 | v6231)
   t86 = (v6331 ^ v6309)
   t87 = (v6354 * v6296)
   t88 = (v6361 ^ v6218)
   t89 = (v6372 ^ v6365)
   t90 = (v6392 - v6152)
   t91 = (v6374 | v6347)
   t92 = concat(0x0, ((v6431 == 1) ? 0x1 : 0x0))
   t93 = (v6439 ^ v6437)
   t94 = (v6441 * v6437)
   t95 = (v6452 >> 0x3c)
   t96 = (v6461 >> 0x20)
   t97 = (v6463 >> (zext<64>(extract<7:0>(v6454)) & 0x3f))
   t98 = (v6470 ^ v6448)
   t99 = (v6495 * v6437)
  t100 = (v6502 ^ v6218)
  t101 = (v6524 - v6152)
  t102 = (v6584 + v6534)
  t103 = (v6705 - v6697)
  t104 = (v6970 - v6152)
  t105 = (v7004 + v6996)
  t106 = (v6697 + v3065)
  t107 = (v7030 + v7022)
  t108 = (v7129 - v7122)
  t109 = (v7131 + v7139)
  t110 = (v7265 + v3195)
  t111 = (v7299 + v7272)
  t112 = zext<?>(v7321)
  t113 = (v7322 - v7215)
  t114 = (v7340 + v7139)
  t115 = (v7442 - v7435)
  t116 = (v7444 + v7452)
  t117 = zext<?>(v7546)
  t118 = zext<?>(v7549)
  t119 = zext<?>(v7557)
  t120 = zext<?>(v7560)
  t121 = zext<?>(v7568)
  t122 = zext<?>(v7577)
  t123 = zext<?>(v7580)
  t124 = zext<?>(v7588)
  t125 = zext<?>(v7597)
  t126 = zext<?>(v7600)
  t127 = zext<?>(v7609)
  t128 = (v7617 >> 0x18)
  t129 = zext<?>(v7626)
  t130 = zext<?>(v7629)
  t131 = (v7637 >> 0x17)
  t132 = zext<?>(v7646)
  t133 = concat(0x0, (((~(v7663) & ~(v7667)) == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v7679)
  t135 = zext<?>(v7690)
  t136 = zext<?>(v7699)
  t137 = (v7700 << 0x18)
  t138 = (v7610 | v7710)
  t139 = zext<?>(v7733)
  t140 = zext<?>(v7742)
  t141 = zext<?>(v7750)
  t142 = zext<?>(v7758)
  t143 = zext<?>(v7767)
  t144 = zext<?>(v7776)
  t145 = (v7784 >> 0x30)
  t146 = (v7793 >> 0x2f)
  t147 = zext<?>(v7802)
  t148 = concat(0x0, ((v7823 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v7827)
  t150 = concat(0x0, (((~(v7844) & ~(v7848)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v7869)
  t152 = zext<?>(v7877)
  t153 = concat(extract<63:16>(v7786), (extract<15:0>(v7786) + zext<?>(v7888)))
  t154 = zext<?>(v7930)
  t155 = (v7939 & v7717)
  t156 = zext<?>(v7948)
  t157 = (v7949 << 0x30)
  t158 = (v7957 + v7964)
  t159 = (v7941 - v7479)
  t160 = (v7966 + v7992)
  t161 = (v8134 * v8117)
  t162 = (v8142 * v8136)
  t163 = (v8144 + v8128)
  t164 = (v8136 * v8124)
  t165 = (v8160 + v8156)
  t166 = (v8181 + v8164)
  t167 = (v8148 + v8191)
  t168 = (v8164 + v8207)
  t169 = (v8214 - v8191)
  t170 = (v8183 - v8191)
  t171 = (v8222 + v8238)
  t172 = (v7544 - v8313)
  t173 = (v8366 + v8313)
  t174 = (v8400 - v8393)
  t175 = (v8410 + v8402)
  t176 = (v8422 + v8430)
  t177 = (v8464 - v8457)
  t178 = (v8474 + v8466)
  t179 = (v8803 - v7272)
  t180 = (v8813 + v8805)
  t181 = (v8834 + v7301)
  t182 = (v8859 - v8857)
  t183 = (v8869 + v8857)
  t184 = (v8892 - v8894)
  t185 = (v8904 + v8894)
  t186 = (v9065 * v8857)
  t187 = (v9071 * v8622)
  t188 = (v9081 * v9079)
  t189 = (v9083 + v9067)
  t190 = (v9075 * v9063)
  t191 = (v9099 * v9073)
  t192 = (v9073 * v9079)
  t193 = (v9101 + v9095)
  t194 = (v9095 - v9125)
  t195 = (v9129 + v9105)
  t196 = (v9145 * v8622)
  t197 = (v9153 + v9149)
  t198 = (v9149 - v9163)
  t199 = (v9175 + v9167)
  t200 = (v8207 + v9109)
  t201 = (v9195 - v9125)
  t202 = (v9211 + v9219)
  t203 = (v9087 + v9125)
  t204 = (v9278 >> 0x2c)
  t205 = (v9280 + v9109)
  t206 = (v9287 - v9125)
  t207 = (v9400 + v6506)
  t208 = (v9475 * v9147)
  t209 = (v9489 + v9481)
  t210 = (v9511 + v9503)
  t211 = (v9533 + v9525)
  t212 = (v9555 + v9547)
  t213 = (v9477 + v3143)
  t214 = (v9569 + v9163)
  t215 = (v9625 + v9617)
  t216 = (v9627 + v7080)
  t217 = extract<63:56>(v2048)
  t218 = extract<55:48>(v2048)
  t219 = extract<47:40>(v2048)
  t220 = extract<39:32>(v2048)
  t221 = extract<31:24>(v2048)
  t222 = extract<23:16>(v2048)
  t223 = extract<15:8>(v2048)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2054)
  t232 = extract<55:48>(v2054)
  t233 = extract<47:40>(v2054)
  t234 = extract<39:32>(v2054)
  t235 = extract<31:24>(v2054)
  t236 = extract<23:16>(v2054)
  t237 = extract<15:8>(v2054)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2053)
  t260 = extract<55:48>(v2053)
  t261 = extract<47:40>(v2053)
  t262 = extract<39:32>(v2053)
  t263 = extract<31:24>(v2053)
  t264 = extract<23:16>(v2053)
  t265 = extract<15:8>(v2053)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2057)
  t274 = extract<55:48>(v2057)
  t275 = extract<47:40>(v2057)
  t276 = extract<39:32>(v2057)
  t277 = extract<31:24>(v2057)
  t278 = extract<23:16>(v2057)
  t279 = extract<15:8>(v2057)
  t280 = extract<63:56>(v2403)
  t281 = extract<55:48>(v2403)
  t282 = extract<47:40>(v2403)
  t283 = extract<39:32>(v2403)
  t284 = extract<31:24>(v2403)
  t285 = extract<23:16>(v2403)
  t286 = extract<15:8>(v2403)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v3078)
  t302 = extract<55:48>(v3078)
  t303 = extract<47:40>(v3078)
  t304 = extract<39:32>(v3078)
  t305 = extract<31:24>(v3078)
  t306 = extract<23:16>(v3078)
  t307 = extract<15:8>(v3078)
  t308 = extract<63:56>(v3091)
  t309 = extract<55:48>(v3091)
  t310 = extract<47:40>(v3091)
  t311 = extract<39:32>(v3091)
  t312 = extract<31:24>(v3091)
  t313 = extract<23:16>(v3091)
  t314 = extract<15:8>(v3091)
  t315 = extract<63:56>(v3117)
  t316 = extract<55:48>(v3117)
  t317 = extract<47:40>(v3117)
  t318 = extract<39:32>(v3117)
  t319 = extract<31:24>(v3117)
  t320 = extract<23:16>(v3117)
  t321 = extract<15:8>(v3117)
  t322 = extract<63:56>(v3130)
  t323 = extract<55:48>(v3130)
  t324 = extract<47:40>(v3130)
  t325 = extract<39:32>(v3130)
  t326 = extract<31:24>(v3130)
  t327 = extract<23:16>(v3130)
  t328 = extract<15:8>(v3130)
  t329 = extract<63:56>(v3156)
  t330 = extract<55:48>(v3156)
  t331 = extract<47:40>(v3156)
  t332 = extract<39:32>(v3156)
  t333 = extract<31:24>(v3156)
  t334 = extract<23:16>(v3156)
  t335 = extract<15:8>(v3156)
  t336 = extract<63:56>(v3182)
  t337 = extract<55:48>(v3182)
  t338 = extract<47:40>(v3182)
  t339 = extract<39:32>(v3182)
  t340 = extract<31:24>(v3182)
  t341 = extract<23:16>(v3182)
  t342 = extract<15:8>(v3182)
  t343 = extract<63:56>(v3195)
  t344 = extract<55:48>(v3195)
  t345 = extract<47:40>(v3195)
  t346 = extract<39:32>(v3195)
  t347 = extract<31:24>(v3195)
  t348 = extract<23:16>(v3195)
  t349 = extract<15:8>(v3195)
  t350 = extract<63:56>(v3208)
  t351 = extract<55:48>(v3208)
  t352 = extract<47:40>(v3208)
  t353 = extract<39:32>(v3208)
  t354 = extract<31:24>(v3208)
  t355 = extract<23:16>(v3208)
  t356 = extract<15:8>(v3208)
  t357 = extract<63:56>(v3221)
  t358 = extract<55:48>(v3221)
  t359 = extract<47:40>(v3221)
  t360 = extract<39:32>(v3221)
  t361 = extract<31:24>(v3221)
  t362 = extract<23:16>(v3221)
  t363 = extract<15:8>(v3221)
  t364 = extract<63:56>(v3234)
  t365 = extract<55:48>(v3234)
  t366 = extract<47:40>(v3234)
  t367 = extract<39:32>(v3234)
  t368 = extract<31:24>(v3234)
  t369 = extract<23:16>(v3234)
  t370 = extract<15:8>(v3234)
  t371 = extract<63:56>(v3273)
  t372 = extract<55:48>(v3273)
  t373 = extract<47:40>(v3273)
  t374 = extract<39:32>(v3273)
  t375 = extract<31:24>(v3273)
  t376 = extract<23:16>(v3273)
  t377 = extract<15:8>(v3273)
  t378 = extract<63:56>(v3676)
  t379 = extract<55:48>(v3676)
  t380 = extract<47:40>(v3676)
  t381 = extract<39:32>(v3676)
  t382 = extract<31:24>(v3676)
  t383 = extract<23:16>(v3676)
  t384 = extract<15:8>(v3676)
  t385 = extract<63:56>(v3740)
  t386 = extract<55:48>(v3740)
  t387 = extract<47:40>(v3740)
  t388 = extract<39:32>(v3740)
  t389 = extract<31:24>(v3740)
  t390 = extract<23:16>(v3740)
  t391 = extract<15:8>(v3740)
  t392 = extract<63:56>(v3804)
  t393 = extract<55:48>(v3804)
  t394 = extract<47:40>(v3804)
  t395 = extract<39:32>(v3804)
  t396 = extract<31:24>(v3804)
  t397 = extract<23:16>(v3804)
  t398 = extract<15:8>(v3804)
  t399 = extract<63:56>(v3868)
  t400 = extract<55:48>(v3868)
  t401 = extract<47:40>(v3868)
  t402 = extract<39:32>(v3868)
  t403 = extract<31:24>(v3868)
  t404 = extract<23:16>(v3868)
  t405 = extract<15:8>(v3868)
  t406 = (v5648 - v5655)
  t407 = (extract<31:0>(v5667) & extract<31:0>(v5595))
  t408 = extract<63:56>(v5670)
  t409 = extract<55:48>(v5670)
  t410 = extract<47:40>(v5670)
  t411 = extract<39:32>(v5670)
  t412 = extract<31:24>(v5669)
  t413 = extract<23:16>(v5669)
  t414 = extract<15:8>(v5669)
  t415 = extract<63:56>(v6506)
  t416 = extract<55:48>(v6506)
  t417 = extract<47:40>(v6506)
  t418 = extract<39:32>(v6506)
  t419 = extract<31:24>(v6506)
  t420 = extract<23:16>(v6506)
  t421 = extract<15:8>(v6506)
  t422 = extract<63:56>(v7080)
  t423 = extract<55:48>(v7080)
  t424 = extract<47:40>(v7080)
  t425 = extract<39:32>(v7080)
  t426 = extract<31:24>(v7080)
  t427 = extract<23:16>(v7080)
  t428 = extract<15:8>(v7080)
  t429 = extract<63:56>(v7272)
  t430 = extract<55:48>(v7272)
  t431 = extract<47:40>(v7272)
  t432 = extract<39:32>(v7272)
  t433 = extract<31:24>(v7272)
  t434 = extract<23:16>(v7272)
  t435 = extract<15:8>(v7272)
  t436 = extract<63:56>(v7301)
  t437 = extract<55:48>(v7301)
  t438 = extract<47:40>(v7301)
  t439 = extract<39:32>(v7301)
  t440 = extract<31:24>(v7301)
  t441 = extract<23:16>(v7301)
  t442 = extract<15:8>(v7301)
  t443 = extract<7:0>(v7301)
  t444 = zext<?>(v7320)
  t445 = extract<31:0>(v7544)
  t446 = (v7546 & 0xffffff)
  t447 = (v7557 & 0x1763bc)
  t448 = (v7560 + v7560)
  t449 = extract<31:0>((0xffffffffff9763bc + v7544))
  t450 = (v7577 & 0xffffff)
  t451 = -(v7568)
  t452 = extract<31:0>((v7544 + v7589))
  t453 = (v7597 + 0xff9763bc)
  t454 = (v7600 & 0xffffff)
  t455 = extract<31:0>(v7619)
  t456 = (v7626 & 0xffffff)
  t457 = (extract<31:0>(v7639) & 0xffc7d2cd)
  t458 = (v7609 - v7580)
  t459 = (v7580 - v7549)
  t460 = ((extract<31:0>(v7619) + 0xffe3e966) + zext<?>(v7673))
  t461 = (v7679 - v7646)
  t462 = (v7690 - extract<31:0>(v7669))
  t463 = (0x283feb3b + v7646)
  t464 = (v7699 & 0xffffff)
  t465 = (v7679 & 0xffffff)
  t466 = (v7733 + extract<31:0>(v7669))
  t467 = -(v7758)
  t468 = (v7767 & 0xffffff)
  t469 = (extract<31:0>(v7795) & 0x1a211)
  t470 = (v7776 - 0x13519)
  t471 = (extract<31:0>(v7825) & extract<31:0>(v7669))
  t472 = (v7742 - v7750)
  t473 = (extract<31:0>(v7850) | v7827)
  t474 = (v7869 + v7802)
  t475 = (v7750 - v7629)
  t476 = extract<63:56>(v7896)
  t477 = extract<55:48>(v7896)
  t478 = extract<47:40>(v7896)
  t479 = extract<39:32>(v7896)
  t480 = extract<31:24>(v7896)
  t481 = extract<23:16>(v7896)
  t482 = extract<15:8>(v7896)
  t483 = (extract<31:0>(v7922) - v7877)
  t484 = (v7930 + 0x5108)
  t485 = extract<63:56>(v8294)
  t486 = extract<55:48>(v8294)
  t487 = extract<47:40>(v8294)
  t488 = extract<39:32>(v8294)
  t489 = extract<31:24>(v8294)
  t490 = extract<23:16>(v8294)
  t491 = extract<15:8>(v8294)
  t492 = extract<63:56>(v8370)
  t493 = extract<55:48>(v8370)
  t494 = extract<47:40>(v8370)
  t495 = extract<39:32>(v8370)
  t496 = extract<31:24>(v8370)
  t497 = extract<23:16>(v8370)
  t498 = extract<15:8>(v8370)
  t499 = extract<63:56>(v8436)
  t500 = extract<55:48>(v8436)
  t501 = extract<47:40>(v8436)
  t502 = extract<39:32>(v8436)
  t503 = extract<31:24>(v8436)
  t504 = extract<23:16>(v8436)
  t505 = extract<15:8>(v8436)
  t506 = extract<63:56>(v8838)
  t507 = extract<55:48>(v8838)
  t508 = extract<47:40>(v8838)
  t509 = extract<39:32>(v8838)
  t510 = extract<31:24>(v8838)
  t511 = extract<23:16>(v8838)
  t512 = extract<15:8>(v8838)
  t513 = extract<63:56>(v8873)
  t514 = extract<55:48>(v8873)
  t515 = extract<47:40>(v8873)
  t516 = extract<39:32>(v8873)
  t517 = extract<31:24>(v8873)
  t518 = extract<23:16>(v8873)
  t519 = extract<15:8>(v8873)
  t520 = extract<63:56>(v8916)
  t521 = extract<55:48>(v8916)
  t522 = extract<47:40>(v8916)
  t523 = extract<39:32>(v8916)
  t524 = extract<31:24>(v8916)
  t525 = extract<23:16>(v8916)
  t526 = extract<15:8>(v8916)
  t527 = extract<63:56>(v9379)
  t528 = extract<55:48>(v9379)
  t529 = extract<47:40>(v9379)
  t530 = extract<39:32>(v9379)
  t531 = extract<31:24>(v9379)
  t532 = extract<23:16>(v9379)
  t533 = extract<15:8>(v9379)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414413f7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428a581d: mov rbp, rsp
    rbp = v2770;

    // 0x1428a5827: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1428a588d: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1428a58a7: mov rdi, rdx
    rdi = v2922;

    // 0x1428a58c0: mov r9, rdx
    r9 = v2954;

    // 0x1428a58de: mov rcx, rax
    rcx = v2980;

    // 0x1428a58f1: or rdi, r9
    rdi = v2956;

    // 0x1428a58fb: add rdx, r8
    rdx = v3019;

    // 0x1428a590d: mov r9, r12
    r9 = v2673;

    // 0x1428a5917: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1428a5922: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1428a592e: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1428a5946: mov r10, qword ptr [r9 + 0x50]
    r10 = v2054;

    // 0x1428a594e: mov rcx, qword ptr [r9 + 0x88]
    rcx = v2058;

    // 0x1428a595c: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2390;

    // 0x1428a596a: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x1428a5978: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2406;

    // 0x1428a5983: mov r11, qword ptr [r9 + 0xf8]
    r11 = v2053;

    // 0x1428a5991: mov rcx, qword ptr [r9 + 0x100]
    rcx = v2055;

    // 0x1428a599c: mov r8, qword ptr [r9 + 0x120]
    r8 = v2057;

    // 0x1428a59aa: mov r8, qword ptr [r9 + 0x150]
    r8 = v2403;

    // 0x1428a59b8: mov r8, qword ptr [r9 + 0x158]
    r8 = v2059;

    // 0x1428a59df: mov r8, qword ptr [r9 + 0x170]
    r8 = v2049;

    // 0x1428a5a08: mov r8, rax
    r8 = v2980;

    // 0x1428a5a22: add rdx, r9
    rdx = v3328;

    // 0x1428a5a4f: mov rdx, rax
    rdx = v2980;

    // 0x1428a5a62: or r14, r15
    r14 = v2871;

    // 0x1428a5a65: imul r8, r14
    r8 = v3391;

    // 0x1428a5a8a: mov r8, rax
    r8 = v2980;

    // 0x1428a5a9d: imul r9, r14
    r9 = v3460;

    // 0x1428a5ac2: mov r8, rax
    r8 = v2980;

    // 0x1428a5ad5: imul r9, r14
    r9 = v3522;

    // 0x1428a5afa: mov r8, rax
    r8 = v2980;

    // 0x1428a5b0d: imul r9, r14
    r9 = v3584;

    // 0x1428a5b32: mov r8, rax
    r8 = v2980;

    // 0x1428a5b45: imul r9, r14
    r9 = v3646;

    // 0x1428a5b59: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3130;

    // 0x1428a5b71: mov r8, rax
    r8 = v2980;

    // 0x1428a5b84: imul r9, r14
    r9 = v3710;

    // 0x1428a5b98: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3234;

    // 0x1428a5bad: mov rdi, rax
    rdi = v2980;

    // 0x1428a5bc0: imul r8, r14
    r8 = v3774;

    // 0x1428a5bd4: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3208;

    // 0x1428a5bfc: imul rdi, r14
    rdi = v3836;

    // 0x1428a5c00: mov r11, rsi
    r11 = v2903;

    // 0x1428a5c13: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3221;

    // 0x1428a5c1e: mov rax, rsi
    rax = v2903;

    // 0x1428a5c7a: mov r9, rcx
    r9 = v3972;

    // 0x1428a5cea: mov r12, r10
    r12 = v3883;

    // 0x1428a5d0b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2954;

    // 0x1428a5d23: sub r8, r9
    r8 = v4167;

    // 0x1428a5d6e: add rbx, r14
    rbx = v4231;

    // 0x1428a5d71: add r9, r12
    r9 = v4129;

    // 0x1428a5d9d: mov r10, qword ptr [rbp - 0x98]
    r10 = v3143;

    // 0x1428a5da4: mov r8, r10
    r8 = v4305;

    // 0x1428a5dbe: mov rbx, rcx
    rbx = v4152;

    // 0x1428a5dd1: sub r8, rdx
    r8 = v4350;

    // 0x1428a5de1: mov r8, qword ptr [rbp - 0x20]
    r8 = v3195;

    // 0x1428a5de9: sub r8, r11
    r8 = t1;

    // 0x1428a5dec: sub r8, rdi
    r8 = t2;

    // 0x1428a5df9: add rdi, r8
    rdi = t3;

    // 0x1428a5dfc: add rdx, r12
    rdx = v4129;

    // 0x1428a5e11: add rdi, rsi
    rdi = v4431;

    // 0x1428a5e89: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4072;

    // 0x1428a5f6d: mov r14, qword ptr [rbp - 0x18]
    r14 = v2841;

    // 0x1428a5f71: imul rdx, r14
    rdx = v4830;

    // 0x1428a5fa8: mov r9, rbx
    r9 = v4339;

    // 0x1428a5faf: add r12, rdx
    r12 = v4844;

    // 0x1428a5fb9: sub rcx, rdx
    rcx = v4896;

    // 0x1428a5fc9: mov rsi, rax
    rsi = v4939;

    // 0x1428a5fcc: mov r8, qword ptr [rbp - 0x50]
    r8 = v3169;

    // 0x1428a5fd0: mov rcx, r8
    rcx = v4949;

    // 0x1428a5fe1: mov rax, rcx
    rax = v4953;

    // 0x1428a5fe7: mov rdi, rax
    rdi = v4964;

    // 0x1428a600e: mov rbx, r8
    rbx = v4949;

    // 0x1428a601e: add rax, rdi
    rax = v4969;

    // 0x1428a602d: lea rcx, [rax + rdi]
    rcx = v5043;

    // 0x1428a6034: add rdi, rdi
    rdi = v5047;

    // 0x1428a6037: mov rsi, rcx
    rsi = v5045;

    // 0x1428a603a: sub rcx, rdi
    rcx = v5045;

    // 0x1428a603d: mov rdi, rax
    rdi = v5027;

    // 0x1428a6053: mov r8, rax
    r8 = v5027;

    // 0x1428a60a2: mov rax, r10
    rax = v4305;

    // 0x1428a60a8: mov rsi, rdx
    rsi = v5197;

    // 0x1428a60c9: mov r12, r9
    r12 = v4904;

    // 0x1428a60cc: sub rdx, rcx
    rdx = v5263;

    // 0x1428a60e0: add rdi, rsi
    rdi = v5233;

    // 0x1428a60e3: add rdi, rcx
    rdi = v5299;

    // 0x1428a60f7: mov r11, qword ptr [rbp - 0x70]
    r11 = v3117;

    // 0x1428a60fb: mov rdi, r11
    rdi = v5328;

    // 0x1428a60fe: xor rdi, rax
    rdi = t4;

    // 0x1428a6101: imul rdi, rax
    rdi = t5;

    // 0x1428a6105: mov rcx, rdi
    rcx = v5339;

    // 0x1428a6108: shr rcx, 0x3c
    rcx = t6;

    // 0x1428a610c: mov rdx, rdi
    rdx = v5339;

    // 0x1428a610f: shr rdx, 0x20
    rdx = t7;

    // 0x1428a6113: shr rdx, cl
    rdx = t8;

    // 0x1428a6116: xor rdx, rdi
    rdx = t9;

    // 0x1428a6123: mov r9, r11
    r9 = v5328;

    // 0x1428a6126: xor r9, r8
    r9 = t10;

    // 0x1428a6129: imul r9, r8
    r9 = t11;

    // 0x1428a612d: mov rcx, r9
    rcx = v5386;

    // 0x1428a6130: shr rcx, 0x3c
    rcx = t12;

    // 0x1428a6134: mov rdi, r9
    rdi = v5386;

    // 0x1428a6137: shr rdi, 0x20
    rdi = t13;

    // 0x1428a613b: shr rdi, cl
    rdi = t14;

    // 0x1428a613e: imul rdx, rax
    rdx = t15;

    // 0x1428a6142: xor rdi, r9
    rdi = t16;

    // 0x1428a6145: imul rdi, r8
    rdi = t17;

    // 0x1428a6149: xor rdx, rdi
    rdx = t18;

    // 0x1428a6156: mov r9, r11
    r9 = v5328;

    // 0x1428a6159: xor r9, r8
    r9 = t19;

    // 0x1428a615c: imul r9, r8
    r9 = t20;

    // 0x1428a6160: mov rcx, r9
    rcx = v5448;

    // 0x1428a6163: shr rcx, 0x3c
    rcx = t21;

    // 0x1428a6167: mov r10, r9
    r10 = v5448;

    // 0x1428a616a: shr r10, 0x20
    r10 = t22;

    // 0x1428a616e: shr r10, cl
    r10 = t23;

    // 0x1428a617b: add rax, rdx
    rax = t24;

    // 0x1428a617e: xor r10, r9
    r10 = t25;

    // 0x1428a6181: imul r10, r8
    r10 = t26;

    // 0x1428a6185: xor r10, rdi
    r10 = t27;

    // 0x1428a6192: xor r8, r10
    r8 = t28;

    // 0x1428a619f: mov r9, r11
    r9 = v5328;

    // 0x1428a61a2: xor r9, rdx
    r9 = t29;

    // 0x1428a61a5: imul r9, rdx
    r9 = t30;

    // 0x1428a61a9: mov rcx, r9
    rcx = v5525;

    // 0x1428a61ac: shr rcx, 0x3c
    rcx = t31;

    // 0x1428a61b0: mov r10, r9
    r10 = v5525;

    // 0x1428a61b3: shr r10, 0x20
    r10 = t32;

    // 0x1428a61b7: shr r10, cl
    r10 = t33;

    // 0x1428a61ba: xor r10, r9
    r10 = t34;

    // 0x1428a61bd: imul r10, rdx
    r10 = t35;

    // 0x1428a61c1: xor r10, rdi
    r10 = t36;

    // 0x1428a61ce: xor rcx, r10
    rcx = t37;

    // 0x1428a61d3: or rcx, r8
    rcx = t38;

    // 0x1428a61d6: sete dl
    rdx = t39;

    // 0x1428a61e3: mov r9, r11
    r9 = v5328;

    // 0x1428a61e6: xor r9, r8
    r9 = t40;

    // 0x1428a61e9: imul r9, r8
    r9 = t41;

    // 0x1428a61ed: mov rcx, r9
    rcx = v5608;

    // 0x1428a61f0: shr rcx, 0x3c
    rcx = t42;

    // 0x1428a61f4: mov r10, r9
    r10 = v5608;

    // 0x1428a61f7: shr r10, 0x20
    r10 = t43;

    // 0x1428a61fb: shr r10, cl
    r10 = t44;

    // 0x1428a61fe: xor r10, r9
    r10 = t45;

    // 0x1428a6201: imul r10, r8
    r10 = t46;

    // 0x1428a6205: xor r10, rdi
    r10 = t47;

    // 0x1428a621a: sete cl
    rcx = t48;

    // 0x1428a621d: and ecx, edx
    rcx = t49;

    // 0x1428a621f: mov rsi, rcx
    rsi = v5670;

    // 0x1428a6233: mov rdi, rbx
    rdi = v5018;

    // 0x1428a6236: xor rdi, r8
    rdi = v5690;

    // 0x1428a623d: mov rcx, rdi
    rcx = v5701;

    // 0x1428a6244: mov rdx, rdi
    rdx = v5701;

    // 0x1428a625b: mov r10, rbx
    r10 = v5018;

    // 0x1428a625e: mov r15, rbx
    r15 = v5018;

    // 0x1428a6261: xor r10, r9
    r10 = v5737;

    // 0x1428a6268: mov rcx, r10
    rcx = v5750;

    // 0x1428a626f: mov rdi, r10
    rdi = v5750;

    // 0x1428a6291: mov r9, rbx
    r9 = v5018;

    // 0x1428a6294: xor r9, r8
    r9 = v5801;

    // 0x1428a629b: mov rcx, r9
    rcx = v5812;

    // 0x1428a62a2: mov r10, r9
    r10 = v5812;

    // 0x1428a62dd: mov r9, rbx
    r9 = v5018;

    // 0x1428a62e0: xor r9, rdx
    r9 = v5884;

    // 0x1428a62e7: mov rcx, r9
    rcx = v5895;

    // 0x1428a62ee: mov r10, r9
    r10 = v5895;

    // 0x1428a630f: imul rax, rsi
    rax = t50;

    // 0x1428a6323: sub rdx, rax
    rdx = t51;

    // 0x1428a632d: imul rdx, rsi
    rdx = v5966;

    // 0x1428a633f: mov rsi, rcx
    rsi = v6002;

    // 0x1428a6350: mov r9, r15
    r9 = v5741;

    // 0x1428a6353: xor r9, r8
    r9 = v6022;

    // 0x1428a635a: mov rcx, r9
    rcx = v6033;

    // 0x1428a6361: mov r10, r9
    r10 = v6033;

    // 0x1428a6375: add rdx, rax
    rdx = t52;

    // 0x1428a6378: sub r10, rdx
    r10 = t53;

    // 0x1428a6385: add rdi, r10
    rdi = t54;

    // 0x1428a6396: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3156;

    // 0x1428a639d: mov r9, rsi
    r9 = v6112;

    // 0x1428a63a0: xor r9, rax
    r9 = t55;

    // 0x1428a63a3: imul r9, rax
    r9 = t56;

    // 0x1428a63a7: mov rcx, r9
    rcx = v6123;

    // 0x1428a63aa: shr rcx, 0x3c
    rcx = t57;

    // 0x1428a63ae: mov r8, r9
    r8 = v6123;

    // 0x1428a63b1: shr r8, 0x20
    r8 = t58;

    // 0x1428a63b5: shr r8, cl
    r8 = t59;

    // 0x1428a63b8: add rdi, rdx
    rdi = v6080;

    // 0x1428a63bb: xor r8, r9
    r8 = t60;

    // 0x1428a63be: imul r8, rax
    r8 = t61;

    // 0x1428a63cc: mov r9, rsi
    r9 = v6112;

    // 0x1428a63cf: xor r9, rdx
    r9 = t62;

    // 0x1428a63d2: imul r9, rdx
    r9 = t63;

    // 0x1428a63d6: mov rcx, r9
    rcx = v6182;

    // 0x1428a63d9: shr rcx, 0x3c
    rcx = t64;

    // 0x1428a63dd: mov rax, r9
    rax = v6182;

    // 0x1428a63e0: shr rax, 0x20
    rax = t65;

    // 0x1428a63e4: shr rax, cl
    rax = t66;

    // 0x1428a63e7: xor rax, r9
    rax = t67;

    // 0x1428a63ea: imul rax, rdx
    rax = t68;

    // 0x1428a63ee: xor r8, rax
    r8 = t69;

    // 0x1428a63fb: xor rdx, r8
    rdx = t70;

    // 0x1428a6408: mov r10, rsi
    r10 = v6112;

    // 0x1428a640b: xor r10, r9
    r10 = t71;

    // 0x1428a640e: imul r10, r9
    r10 = t72;

    // 0x1428a6412: mov rcx, r10
    rcx = v6249;

    // 0x1428a6415: shr rcx, 0x3c
    rcx = t73;

    // 0x1428a6419: mov r8, r10
    r8 = v6249;

    // 0x1428a641c: shr r8, 0x20
    r8 = t74;

    // 0x1428a6420: shr r8, cl
    r8 = t75;

    // 0x1428a6423: xor r8, r10
    r8 = t76;

    // 0x1428a6426: imul r8, r9
    r8 = t77;

    // 0x1428a642a: xor r8, rax
    r8 = t78;

    // 0x1428a6437: mov r10, rsi
    r10 = v6112;

    // 0x1428a643a: mov r11, rsi
    r11 = v6112;

    // 0x1428a643d: xor r10, r9
    r10 = t79;

    // 0x1428a6440: imul r10, r9
    r10 = t80;

    // 0x1428a6444: mov rcx, r10
    rcx = v6309;

    // 0x1428a6447: shr rcx, 0x3c
    rcx = t81;

    // 0x1428a644b: mov rbx, r10
    rbx = v6309;

    // 0x1428a644e: shr rbx, 0x20
    rbx = t82;

    // 0x1428a6452: shr rbx, cl
    rbx = t83;

    // 0x1428a645f: xor rcx, r8
    rcx = t84;

    // 0x1428a6462: or rcx, rdx
    rcx = t85;

    // 0x1428a6465: xor rbx, r10
    rbx = t86;

    // 0x1428a6468: imul rbx, r9
    rbx = t87;

    // 0x1428a646c: xor rbx, rax
    rbx = t88;

    // 0x1428a6479: xor rdx, rbx
    rdx = t89;

    // 0x1428a647c: mov rsi, r12
    rsi = v5275;

    // 0x1428a648e: sub r9, rdi
    r9 = t90;

    // 0x1428a64a0: or rdx, rcx
    rdx = t91;

    // 0x1428a64a3: sete r8b
    r8 = t92;

    // 0x1428a64a7: mov rbx, r8
    rbx = v6433;

    // 0x1428a64b4: mov r8, r11
    r8 = v6300;

    // 0x1428a64b7: xor r8, rdx
    r8 = t93;

    // 0x1428a64ba: imul r8, rdx
    r8 = t94;

    // 0x1428a64be: mov rcx, r8
    rcx = v6448;

    // 0x1428a64c1: shr rcx, 0x3c
    rcx = t95;

    // 0x1428a64c5: mov r10, r8
    r10 = v6448;

    // 0x1428a64c8: shr r10, 0x20
    r10 = t96;

    // 0x1428a64cc: shr r10, cl
    r10 = t97;

    // 0x1428a64d5: xor r10, r8
    r10 = t98;

    // 0x1428a64d8: imul r10, rdx
    r10 = t99;

    // 0x1428a64dc: xor r10, rax
    r10 = t100;

    // 0x1428a64e6: mov rax, r10
    rax = v6506;

    // 0x1428a64e9: sub rax, rdi
    rax = t101;

    // 0x1428a64ec: sub rax, r9
    rax = v6526;

    // 0x1428a64f9: mov rsi, r15
    rsi = v5741;

    // 0x1428a64fc: mov r8, r15
    r8 = v5741;

    // 0x1428a64ff: xor r8, rdx
    r8 = v6542;

    // 0x1428a6506: mov rcx, r8
    rcx = v6555;

    // 0x1428a650d: mov r12, r8
    r12 = v6555;

    // 0x1428a6521: add r15, rax
    r15 = t102;

    // 0x1428a6535: mov rdx, rsi
    rdx = v6544;

    // 0x1428a6538: xor rdx, rax
    rdx = v6605;

    // 0x1428a653f: mov rcx, rdx
    rcx = v6616;

    // 0x1428a6546: mov r8, rdx
    r8 = v6616;

    // 0x1428a6567: mov r11, qword ptr [rbp - 0x68]
    r11 = v2901;

    // 0x1428a6575: add r13, rdi
    r13 = v6152;

    // 0x1428a6582: sub r14, r13
    r14 = t103;

    // 0x1428a65ae: mov rax, rsi
    rax = v6544;

    // 0x1428a65b1: mov r8, rsi
    r8 = v6544;

    // 0x1428a65b4: xor r8, rdx
    r8 = v6753;

    // 0x1428a65bb: mov rcx, r8
    rcx = v6766;

    // 0x1428a65c2: mov r10, r8
    r10 = v6766;

    // 0x1428a65f5: mov r8, rax
    r8 = v6755;

    // 0x1428a65f8: xor r8, rdx
    r8 = v6829;

    // 0x1428a65ff: mov rcx, r8
    rcx = v6840;

    // 0x1428a6606: mov r10, r8
    r10 = v6840;

    // 0x1428a6637: xor rax, rdx
    rax = v6903;

    // 0x1428a663e: mov rcx, rax
    rcx = v6912;

    // 0x1428a6645: mov r10, rax
    r10 = v6912;

    // 0x1428a6660: mov rcx, r10
    rcx = v6952;

    // 0x1428a6663: sub rcx, rdi
    rcx = t104;

    // 0x1428a6666: sub rcx, r9
    rcx = v6972;

    // 0x1428a6669: sub rcx, r15
    rcx = v6980;

    // 0x1428a666c: sub rcx, r14
    rcx = v6988;

    // 0x1428a6679: add rdx, rcx
    rdx = t105;

    // 0x1428a667c: add r13, qword ptr [rbp - 0xc8]
    r13 = t106;

    // 0x1428a6683: add r13, r14
    r13 = v7014;

    // 0x1428a6690: add rdi, r13
    rdi = t107;

    // 0x1428a66a5: mov r15, rcx
    r15 = v7056;

    // 0x1428a66ac: add rdi, rdx
    rdi = v7032;

    // 0x1428a66bd: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2792;

    // 0x1428a66de: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3078;

    // 0x1428a66e5: sub rdx, r10
    rdx = t108;

    // 0x1428a66f2: add rdx, rdi
    rdx = t109;

    // 0x1428a6707: mov r8, qword ptr [rbp - 0x58]
    r8 = v2922;

    // 0x1428a670b: or r8, rax
    r8 = v7162;

    // 0x1428a670e: or r8, qword ptr [rbp - 0x18]
    r8 = v6002;

    // 0x1428a6712: mov rax, r8
    rax = v7189;

    // 0x1428a6715: mov r14, r8
    r14 = v7189;

    // 0x1428a6720: add r10, rax
    r10 = v7122;

    // 0x1428a6723: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3848;

    // 0x1428a672d: mov r9, qword ptr [rbp - 0x40]
    r9 = v6402;

    // 0x1428a6735: add rax, rcx
    rax = v7243;

    // 0x1428a6738: sub rdx, rax
    rdx = v7141;

    // 0x1428a6748: add rsi, qword ptr [rbp - 0x20]
    rsi = t110;

    // 0x1428a6750: mov rax, rdx
    rax = v7255;

    // 0x1428a6753: mov r11, qword ptr [rbp - 0x10]
    r11 = v6477;

    // 0x1428a6765: add r8, rsi
    r8 = t111;

    // 0x1428a676c: movzx esi, r8b
    rsi = t112;

    // 0x1428a6770: sub rsi, r10
    rsi = t113;

    // 0x1428a6773: sub rsi, rcx
    rsi = v7324;

    // 0x1428a6776: sub rsi, rax
    rsi = v7332;

    // 0x1428a6779: add rsi, rdi
    rsi = t114;

    // 0x1428a677c: add rcx, r10
    rcx = v7215;

    // 0x1428a677f: sub rdx, rax
    rdx = v7255;

    // 0x1428a6782: add rcx, rax
    rcx = v7356;

    // 0x1428a678a: sub rdx, rsi
    rdx = v7364;

    // 0x1428a678d: add rcx, rsi
    rcx = v7372;

    // 0x1428a67a1: add rax, rdx
    rax = v7402;

    // 0x1428a67b8: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3091;

    // 0x1428a67bf: sub r13, r12
    r13 = t115;

    // 0x1428a67cc: add r13, rax
    r13 = t116;

    // 0x1428a67cf: mov rax, r14
    rax = v7198;

    // 0x1428a67e3: mov r15, rbx
    r15 = v7101;

    // 0x1428a67e6: add r12, rax
    r12 = v7435;

    // 0x1428a67fd: add rax, rsi
    rax = v7505;

    // 0x1428a6800: sub r13, rax
    r13 = v7454;

    // 0x1428a6803: mov rax, r13
    rax = v7517;

    // 0x1428a6817: mov r9, qword ptr [rbp - 0x70]
    r9 = v3117;

    // 0x1428a681b: mov edx, r9d
    rdx = t117;

    // 0x1428a681e: and edx, r8d
    rdx = t118;

    // 0x1428a6821: mov eax, r9d
    rax = t119;

    // 0x1428a6824: and eax, 0x1763bc
    rax = t120;

    // 0x1428a6829: add eax, eax
    rax = t121;

    // 0x1428a682b: lea ebx, [r9 - 0x689c44]
    rbx = t122;

    // 0x1428a6832: and ebx, r8d
    rbx = t123;

    // 0x1428a6835: neg eax
    rax = t124;

    // 0x1428a6837: lea r14d, [r9 + rax]
    r14 = t125;

    // 0x1428a683b: add r14d, 0xff9763bc
    r14 = t126;

    // 0x1428a6842: and r14d, r8d
    r14 = t127;

    // 0x1428a6845: mov r10, r9
    r10 = v7544;

    // 0x1428a6848: shr r10, 0x18
    r10 = t128;

    // 0x1428a684c: mov r11d, r10d
    r11 = t129;

    // 0x1428a684f: and r11d, r8d
    r11 = t130;

    // 0x1428a6852: mov rcx, r9
    rcx = v7544;

    // 0x1428a6855: shr rcx, 0x17
    rcx = t131;

    // 0x1428a6859: and ecx, 0xffc7d2cd
    rcx = t132;

    // 0x1428a6864: seta dil
    rdi = t133;

    // 0x1428a686a: adc r10d, 0xffe3e966
    r10 = t134;

    // 0x1428a6871: mov edx, r10d
    rdx = t134;

    // 0x1428a6874: sub edx, ecx
    rdx = t135;

    // 0x1428a6876: sub edx, edi
    rdx = t136;

    // 0x1428a6878: mov ebx, edx
    rbx = t136;

    // 0x1428a687a: shl rdx, 0x18
    rdx = t137;

    // 0x1428a687e: or r14, rdx
    r14 = t138;

    // 0x1428a6889: add eax, ecx
    rax = t139;

    // 0x1428a688b: and ebx, r8d
    rbx = t140;

    // 0x1428a688e: and r10d, r8d
    r10 = t141;

    // 0x1428a6891: add eax, edi
    rax = t142;

    // 0x1428a6893: neg eax
    rax = t143;

    // 0x1428a6895: and eax, r8d
    rax = t144;

    // 0x1428a6898: mov rdx, r9
    rdx = v7544;

    // 0x1428a689b: shr rdx, 0x30
    rdx = t145;

    // 0x1428a689f: mov rcx, r9
    rcx = v7544;

    // 0x1428a68a2: shr rcx, 0x2f
    rcx = t146;

    // 0x1428a68a6: and ecx, 0x1a211
    rcx = t147;

    // 0x1428a68b4: sete r8b
    r8 = t148;

    // 0x1428a68b8: and r8d, edi
    r8 = t149;

    // 0x1428a68c0: seta al
    rax = t150;

    // 0x1428a68c3: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4910;

    // 0x1428a68ca: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4983;

    // 0x1428a68d1: mov r15, qword ptr [rbp - 0xf8]
    r15 = v5307;

    // 0x1428a68dc: or eax, r8d
    rax = t151;

    // 0x1428a68df: add eax, ecx
    rax = t152;

    // 0x1428a68e4: mov r15, qword ptr [rbp - 0x90]
    r15 = v2673;

    // 0x1428a68eb: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7080;

    // 0x1428a68f2: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v7414;

    // 0x1428a68fd: adc dx, 0
    rdx = t153;

    // 0x1428a6901: sub edx, eax
    rdx = t154;

    // 0x1428a690d: and rax, r14
    rax = t155;

    // 0x1428a6910: add edx, 0x5108
    rdx = t156;

    // 0x1428a6916: shl rdx, 0x30
    rdx = t157;

    // 0x1428a6924: add rdx, rcx
    rdx = t158;

    // 0x1428a6927: sub rax, r12
    rax = t159;

    // 0x1428a692a: sub rax, rsi
    rax = v7974;

    // 0x1428a692d: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7527;

    // 0x1428a6934: sub rax, rcx
    rax = v7982;

    // 0x1428a6937: add rdx, rax
    rdx = t160;

    // 0x1428a693a: add rsi, r12
    rsi = v7479;

    // 0x1428a693d: sub r13, rcx
    r13 = v7517;

    // 0x1428a6940: add rsi, rcx
    rsi = v8008;

    // 0x1428a6943: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6715;

    // 0x1428a694b: sub r13, rdx
    r13 = v8016;

    // 0x1428a694e: add rsi, rdx
    rsi = v8024;

    // 0x1428a695e: mov r14, qword ptr [rbp - 0x60]
    r14 = v7056;

    // 0x1428a6966: add rax, r13
    rax = v8056;

    // 0x1428a6976: mov r10, qword ptr [rbp - 0x128]
    r10 = v3104;

    // 0x1428a697d: mov rax, r10
    rax = v8106;

    // 0x1428a699b: mov r12, qword ptr [rbp - 0xe8]
    r12 = v5670;

    // 0x1428a69a2: mov rax, r12
    rax = v8132;

    // 0x1428a69a5: imul rax, rdx
    rax = t161;

    // 0x1428a69b7: imul rcx, rax
    rcx = t162;

    // 0x1428a69bb: add rcx, rdi
    rcx = t163;

    // 0x1428a69c2: imul rax, rsi
    rax = t164;

    // 0x1428a69c6: add rax, rdx
    rax = t165;

    // 0x1428a69c9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6002;

    // 0x1428a69cd: or rdx, qword ptr [rbp - 0x78]
    rdx = v5974;

    // 0x1428a69d1: mov rsi, r10
    rsi = v8106;

    // 0x1428a69d4: add rsi, rax
    rsi = t166;

    // 0x1428a69d7: imul rdx, rsi
    rdx = v8183;

    // 0x1428a69db: add rcx, rdx
    rcx = t167;

    // 0x1428a69e8: mov r8, qword ptr [rbp - 0x48]
    r8 = v2792;

    // 0x1428a69ef: add rax, r13
    rax = t168;

    // 0x1428a69f2: sub rax, rdx
    rax = t169;

    // 0x1428a69f5: sub rsi, rdx
    rsi = t170;

    // 0x1428a6a02: add rax, rdx
    rax = t171;

    // 0x1428a6a05: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6402;

    // 0x1428a6a0d: add rcx, rax
    rcx = v8195;

    // 0x1428a6a10: mov rdx, rsi
    rdx = v8230;

    // 0x1428a6a13: sub rdx, rax
    rdx = v8262;

    // 0x1428a6a16: mov rax, r14
    rax = v8064;

    // 0x1428a6a19: or rax, rbx
    rax = v8032;

    // 0x1428a6a1c: mov r10, qword ptr [rbp - 0x10]
    r10 = v6477;

    // 0x1428a6a20: or rax, r10
    rax = v8281;

    // 0x1428a6a27: add rdx, rcx
    rdx = v8254;

    // 0x1428a6a2e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3078;

    // 0x1428a6a35: sub r9, rcx
    r9 = t172;

    // 0x1428a6a38: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7162;

    // 0x1428a6a3c: or rdx, r14
    rdx = v8064;

    // 0x1428a6a43: mov r11, qword ptr [rbp - 0x130]
    r11 = v2871;

    // 0x1428a6a4a: or r11, rbx
    r11 = v8343;

    // 0x1428a6a4d: or r11, r10
    r11 = v8345;

    // 0x1428a6a50: or r11, rdx
    r11 = v8352;

    // 0x1428a6a53: imul r9, r11
    r9 = v8315;

    // 0x1428a6a57: add r9, rcx
    r9 = t173;

    // 0x1428a6a68: mov r9, r8
    r9 = v8205;

    // 0x1428a6a6e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3130;

    // 0x1428a6a75: sub rsi, rcx
    rsi = t174;

    // 0x1428a6a82: add rdx, rsi
    rdx = t175;

    // 0x1428a6a92: imul rdx, r11
    rdx = v8412;

    // 0x1428a6a96: mov r8, r11
    r8 = v8359;

    // 0x1428a6a99: add rsi, rdx
    rsi = t176;

    // 0x1428a6ab0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3156;

    // 0x1428a6ab7: sub rdx, rsi
    rdx = t177;

    // 0x1428a6ac4: add rcx, rdx
    rcx = t178;

    // 0x1428a6ac7: mov rdx, rdi
    rdx = v8248;

    // 0x1428a6aca: mov r11, rdi
    r11 = v8248;

    // 0x1428a6acd: or rdx, r10
    rdx = v8281;

    // 0x1428a6ad0: or rdx, qword ptr [rbp - 0x58]
    rdx = v7189;

    // 0x1428a6ae8: sub rdi, rdx
    rdi = v8515;

    // 0x1428a6b09: sub rcx, rdx
    rcx = v8476;

    // 0x1428a6b0c: sub rcx, r9
    rcx = v8555;

    // 0x1428a6b0f: add rdx, r10
    rdx = v8543;

    // 0x1428a6b12: add rdx, r9
    rdx = v8551;

    // 0x1428a6b19: add rdx, rcx
    rdx = v8587;

    // 0x1428a6b31: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3169;

    // 0x1428a6b39: mov rsi, r12
    rsi = v8132;

    // 0x1428a6b3c: mov r14, r12
    r14 = v8132;

    // 0x1428a6b4d: mov rcx, rsi
    rcx = v8624;

    // 0x1428a6b54: add rcx, rdi
    rcx = v8616;

    // 0x1428a6b67: mov r9, qword ptr [rbp - 0x118]
    r9 = v5197;

    // 0x1428a6b6e: add r9, rdx
    r9 = v8658;

    // 0x1428a6b71: add rdx, qword ptr [rbp - 0x120]
    rdx = v4431;

    // 0x1428a6b78: add r9, rsi
    r9 = v8660;

    // 0x1428a6b7b: mov r12, qword ptr [rbp - 0x78]
    r12 = v5974;

    // 0x1428a6b7f: imul r9, r12
    r9 = v8676;

    // 0x1428a6b83: add rdx, rsi
    rdx = v8668;

    // 0x1428a6b89: add rsi, rbx
    rsi = v8698;

    // 0x1428a6b8c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6002;

    // 0x1428a6b94: sub rdx, rdi
    rdx = v8690;

    // 0x1428a6b9e: sub rsi, rdi
    rsi = v8706;

    // 0x1428a6ba1: sub rsi, rdx
    rsi = v8740;

    // 0x1428a6ba8: add r9, rcx
    r9 = v8686;

    // 0x1428a6bab: add r9, rdi
    r9 = v8760;

    // 0x1428a6bae: add r9, rdx
    r9 = v8768;

    // 0x1428a6bb1: add r9, rsi
    r9 = v8776;

    // 0x1428a6bbb: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3182;

    // 0x1428a6bc2: sub rcx, qword ptr [rbp - 0x38]
    rcx = t179;

    // 0x1428a6bd0: add rax, rcx
    rax = t180;

    // 0x1428a6bd3: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2811;

    // 0x1428a6bda: mov rcx, rdx
    rcx = v8823;

    // 0x1428a6bdd: or rcx, qword ptr [rbp - 0x28]
    rcx = v8825;

    // 0x1428a6be1: imul rcx, rax
    rcx = v8815;

    // 0x1428a6be5: add rcx, qword ptr [rbp - 0x20]
    rcx = t181;

    // 0x1428a6bf0: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3273;

    // 0x1428a6bf7: mov rax, qword ptr [rbp - 0xb8]
    rax = v3208;

    // 0x1428a6bfe: sub rax, rdi
    rax = t182;

    // 0x1428a6c01: imul rax, r8
    rax = v8861;

    // 0x1428a6c05: add rax, rdi
    rax = t183;

    // 0x1428a6c0f: mov rax, qword ptr [rbp - 0xa8]
    rax = v3221;

    // 0x1428a6c16: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3091;

    // 0x1428a6c1d: sub rax, rcx
    rax = t184;

    // 0x1428a6c20: imul rax, r8
    rax = v8896;

    // 0x1428a6c24: add rax, rcx
    rax = t185;

    // 0x1428a6c27: mov r9, rax
    r9 = v8908;

    // 0x1428a6c2a: mov r11, qword ptr [rbp - 0x160]
    r11 = v3260;

    // 0x1428a6c42: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3247;

    // 0x1428a6c7e: or rcx, rdx
    rcx = v9003;

    // 0x1428a6c85: imul rcx, rax
    rcx = v8942;

    // 0x1428a6cb3: imul rsi, rdi
    rsi = t186;

    // 0x1428a6cb7: mov rax, rdi
    rax = v8857;

    // 0x1428a6cba: mov r11, rdi
    r11 = v8857;

    // 0x1428a6cbd: imul rax, r14
    rax = t187;

    // 0x1428a6ccb: mov rdx, rax
    rdx = v9075;

    // 0x1428a6cce: imul rdx, r9
    rdx = t188;

    // 0x1428a6cd2: add rdx, rsi
    rdx = t189;

    // 0x1428a6cd5: imul rax, rcx
    rax = t190;

    // 0x1428a6cdd: imul rdi, r11
    rdi = t191;

    // 0x1428a6ce1: imul r11, r9
    r11 = t192;

    // 0x1428a6ce5: add rdi, rax
    rdi = t193;

    // 0x1428a6ce8: add r10, rdi
    r10 = v9109;

    // 0x1428a6ceb: imul r10, r12
    r10 = v9117;

    // 0x1428a6cef: sub rax, r10
    rax = t194;

    // 0x1428a6cf2: add rax, r11
    rax = t195;

    // 0x1428a6cff: mov rbx, r14
    rbx = v8622;

    // 0x1428a6d02: imul r15, r14
    r15 = t196;

    // 0x1428a6d10: add r14, r15
    r14 = t197;

    // 0x1428a6d13: imul r14, r12
    r14 = v9155;

    // 0x1428a6d17: sub r15, r14
    r15 = t198;

    // 0x1428a6d24: add r12, r15
    r12 = t199;

    // 0x1428a6d27: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6002;

    // 0x1428a6d33: add r13, rdi
    r13 = t200;

    // 0x1428a6d36: sub r13, r10
    r13 = t201;

    // 0x1428a6d39: sub r13, rsi
    r13 = v9203;

    // 0x1428a6d46: add r13, rcx
    r13 = t202;

    // 0x1428a6d49: add rdx, r10
    rdx = t203;

    // 0x1428a6d4c: mov r9, qword ptr [rbp - 0x40]
    r9 = v6402;

    // 0x1428a6d58: add rdx, rcx
    rdx = v9229;

    // 0x1428a6d5b: sub rax, rcx
    rax = v9137;

    // 0x1428a6d5e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2792;

    // 0x1428a6d68: mov r11, qword ptr [rbp - 0x20]
    r11 = v7301;

    // 0x1428a6d6c: shr r11, cl
    r11 = t204;

    // 0x1428a6d6f: add r11, rdi
    r11 = t205;

    // 0x1428a6d72: sub r11, r10
    r11 = t206;

    // 0x1428a6d75: sub r11, rsi
    r11 = v9295;

    // 0x1428a6d78: sub r11, r13
    r11 = v9303;

    // 0x1428a6d7b: mov rcx, rax
    rcx = v9253;

    // 0x1428a6d7e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6477;

    // 0x1428a6d86: add rdx, rcx
    rdx = v9245;

    // 0x1428a6d89: sub r11, rcx
    r11 = v9311;

    // 0x1428a6d8c: sub rax, rcx
    rax = v9253;

    // 0x1428a6d8f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6715;

    // 0x1428a6d97: add rdx, r11
    rdx = v9327;

    // 0x1428a6d9a: sub rax, r11
    rax = v9343;

    // 0x1428a6d9d: mov r8, qword ptr [rbp - 0x60]
    r8 = v7056;

    // 0x1428a6da5: add rax, rdx
    rax = v9357;

    // 0x1428a6da8: mov r10, qword ptr [rbp - 0x90]
    r10 = v2673;

    // 0x1428a6dc0: add rax, qword ptr [rbp - 0x108]
    rax = t207;

    // 0x1428a6dcb: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6952;

    // 0x1428a6dd2: sub rdx, rax
    rdx = v9414;

    // 0x1428a6de2: add rax, qword ptr [rbp - 0xc8]
    rax = v3065;

    // 0x1428a6dfa: add rdx, rcx
    rdx = v9444;

    // 0x1428a6e0e: imul rax, rbx
    rax = t208;

    // 0x1428a6e12: sub r15, r12
    r15 = v9167;

    // 0x1428a6e1f: add rcx, r15
    rcx = t209;

    // 0x1428a6e26: sub r15, rcx
    r15 = v9481;

    // 0x1428a6e33: add rdx, r15
    rdx = t210;

    // 0x1428a6e3a: sub r15, rdx
    r15 = v9503;

    // 0x1428a6e47: add rsi, r15
    rsi = t211;

    // 0x1428a6e4e: sub r15, rsi
    r15 = v9525;

    // 0x1428a6e5b: add rdi, r15
    rdi = t212;

    // 0x1428a6e62: add rax, qword ptr [rbp - 0x98]
    rax = t213;

    // 0x1428a6e69: add rax, r14
    rax = t214;

    // 0x1428a6e6c: add rax, r12
    rax = v9577;

    // 0x1428a6e6f: add rax, rcx
    rax = v9585;

    // 0x1428a6e72: add rax, rdx
    rax = v9593;

    // 0x1428a6e75: add rax, rsi
    rax = v9601;

    // 0x1428a6e78: add rax, rdi
    rax = v9609;

    // 0x1428a6e85: add rcx, rax
    rcx = t215;

    // 0x1428a6e88: add rcx, qword ptr [rbp - 0x80]
    rcx = t216;

    // 0x1428a6e8c: mov r12, r10
    r12 = v9387;

    // 0x1428a6e96: pop rbp
    rbp = v2057;

    // 0x1403b022c: mov rsp, r12
    rsp = v9643;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7909;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8070;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8294;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8370;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8436;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8591;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8784;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8838;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8873;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8916;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9379;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b023c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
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
    *(uint8_t*)0x7fff001fee77 = t224;
    *(uint8_t*)0x7fff001fee76 = t225;
    *(uint8_t*)0x7fff001fee75 = t226;
    *(uint8_t*)0x7fff001fee74 = t227;
    *(uint8_t*)0x7fff001fee73 = t228;
    *(uint8_t*)0x7fff001fee72 = t229;
    *(uint8_t*)0x7fff001fee71 = t230;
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
    *(uint8_t*)0x7fff001fee97 = t231;
    *(uint8_t*)0x7fff001fee96 = t232;
    *(uint8_t*)0x7fff001fee95 = t233;
    *(uint8_t*)0x7fff001fee94 = t234;
    *(uint8_t*)0x7fff001fee93 = t235;
    *(uint8_t*)0x7fff001fee92 = t236;
    *(uint8_t*)0x7fff001fee91 = t237;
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
    *(uint8_t*)0x7fff001feecf = t238;
    *(uint8_t*)0x7fff001feece = t239;
    *(uint8_t*)0x7fff001feecd = t240;
    *(uint8_t*)0x7fff001feecc = t241;
    *(uint8_t*)0x7fff001feecb = t242;
    *(uint8_t*)0x7fff001feeca = t243;
    *(uint8_t*)0x7fff001feec9 = t244;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t259;
    *(uint8_t*)0x7fff001fef3e = t260;
    *(uint8_t*)0x7fff001fef3d = t261;
    *(uint8_t*)0x7fff001fef3c = t262;
    *(uint8_t*)0x7fff001fef3b = t263;
    *(uint8_t*)0x7fff001fef3a = t264;
    *(uint8_t*)0x7fff001fef39 = t265;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t266;
    *(uint8_t*)0x7fff001fef46 = t267;
    *(uint8_t*)0x7fff001fef45 = t268;
    *(uint8_t*)0x7fff001fef44 = t269;
    *(uint8_t*)0x7fff001fef43 = t270;
    *(uint8_t*)0x7fff001fef42 = t271;
    *(uint8_t*)0x7fff001fef41 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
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
    *(uint8_t*)0x7fff001fef97 = t280;
    *(uint8_t*)0x7fff001fef96 = t281;
    *(uint8_t*)0x7fff001fef95 = t282;
    *(uint8_t*)0x7fff001fef94 = t283;
    *(uint8_t*)0x7fff001fef93 = t284;
    *(uint8_t*)0x7fff001fef92 = t285;
    *(uint8_t*)0x7fff001fef91 = t286;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t287;
    *(uint8_t*)0x7fff001fef9e = t288;
    *(uint8_t*)0x7fff001fef9d = t289;
    *(uint8_t*)0x7fff001fef9c = t290;
    *(uint8_t*)0x7fff001fef9b = t291;
    *(uint8_t*)0x7fff001fef9a = t292;
    *(uint8_t*)0x7fff001fef99 = t293;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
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

    // 0x1403aa4a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141441408: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141441419: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428a581c: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428a583b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7c97dd84aebfe6ff;

    // 0x1428a5841: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2811;

    // 0x1428a5854: cmp r13, rax
    *(bytes<0>*)<sym> = 0x125ae57c70b21d2;

    // 0x1428a585a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2841;

    // 0x1428a586b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe3364b11b7474d87;

    // 0x1428a5872: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2871;

    // 0x1428a5886: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7c97dd84aebfe700;

    // 0x1428a58a1: cmp r13, rax
    *(bytes<0>*)<sym> = 0x125ae57c70b21d1;

    // 0x1428a58aa: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2922;

    // 0x1428a58ba: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe3364b11b7474d88;

    // 0x1428a58c3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2954;

    // 0x1428a5910: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1428a591b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x3d;
    *(uint8_t*)0x7fff001fed6e = 0x35;
    *(uint8_t*)0x7fff001fed6d = 0xfe;
    *(uint8_t*)0x7fff001fed6c = 0x20;
    *(uint8_t*)0x7fff001fed6b = 0x14;
    *(uint8_t*)0x7fff001fed6a = 0xfa;
    *(uint8_t*)0x7fff001fed69 = 0xb2;
    *(uint64_t*)0x7fff001fed68 = v3065;

    // 0x1428a5927: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t301;
    *(uint8_t*)0x7fff001fed86 = t302;
    *(uint8_t*)0x7fff001fed85 = t303;
    *(uint8_t*)0x7fff001fed84 = t304;
    *(uint8_t*)0x7fff001fed83 = t305;
    *(uint8_t*)0x7fff001fed82 = t306;
    *(uint8_t*)0x7fff001fed81 = t307;
    *(uint64_t*)0x7fff001fed80 = v3078;

    // 0x1428a5933: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t308;
    *(uint8_t*)0x7fff001fed76 = t309;
    *(uint8_t*)0x7fff001fed75 = t310;
    *(uint8_t*)0x7fff001fed74 = t311;
    *(uint8_t*)0x7fff001fed73 = t312;
    *(uint8_t*)0x7fff001fed72 = t313;
    *(uint8_t*)0x7fff001fed71 = t314;
    *(uint64_t*)0x7fff001fed70 = v3091;

    // 0x1428a593f: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3104;

    // 0x1428a594a: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t315;
    *(uint8_t*)0x7fff001fedc6 = t316;
    *(uint8_t*)0x7fff001fedc5 = t317;
    *(uint8_t*)0x7fff001fedc4 = t318;
    *(uint8_t*)0x7fff001fedc3 = t319;
    *(uint8_t*)0x7fff001fedc2 = t320;
    *(uint8_t*)0x7fff001fedc1 = t321;
    *(uint64_t*)0x7fff001fedc0 = v3117;

    // 0x1428a5955: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t322;
    *(uint8_t*)0x7fff001fed96 = t323;
    *(uint8_t*)0x7fff001fed95 = t324;
    *(uint8_t*)0x7fff001fed94 = t325;
    *(uint8_t*)0x7fff001fed93 = t326;
    *(uint8_t*)0x7fff001fed92 = t327;
    *(uint8_t*)0x7fff001fed91 = t328;
    *(uint64_t*)0x7fff001fed90 = v3130;

    // 0x1428a5963: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3143;

    // 0x1428a5971: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t329;
    *(uint8_t*)0x7fff001fedae = t330;
    *(uint8_t*)0x7fff001fedad = t331;
    *(uint8_t*)0x7fff001fedac = t332;
    *(uint8_t*)0x7fff001fedab = t333;
    *(uint8_t*)0x7fff001fedaa = t334;
    *(uint8_t*)0x7fff001feda9 = t335;
    *(uint64_t*)0x7fff001feda8 = v3156;

    // 0x1428a597f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3169;

    // 0x1428a598a: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t336;
    *(uint8_t*)0x7fff001fece6 = t337;
    *(uint8_t*)0x7fff001fece5 = t338;
    *(uint8_t*)0x7fff001fece4 = t339;
    *(uint8_t*)0x7fff001fece3 = t340;
    *(uint8_t*)0x7fff001fece2 = t341;
    *(uint8_t*)0x7fff001fece1 = t342;
    *(uint64_t*)0x7fff001fece0 = v3182;

    // 0x1428a5998: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t343;
    *(uint8_t*)0x7fff001fee16 = t344;
    *(uint8_t*)0x7fff001fee15 = t345;
    *(uint8_t*)0x7fff001fee14 = t346;
    *(uint8_t*)0x7fff001fee13 = t347;
    *(uint8_t*)0x7fff001fee12 = t348;
    *(uint8_t*)0x7fff001fee11 = t349;
    *(uint64_t*)0x7fff001fee10 = v3195;

    // 0x1428a59a3: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t350;
    *(uint8_t*)0x7fff001fed7e = t351;
    *(uint8_t*)0x7fff001fed7d = t352;
    *(uint8_t*)0x7fff001fed7c = t353;
    *(uint8_t*)0x7fff001fed7b = t354;
    *(uint8_t*)0x7fff001fed7a = t355;
    *(uint8_t*)0x7fff001fed79 = t356;
    *(uint64_t*)0x7fff001fed78 = v3208;

    // 0x1428a59b1: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t357;
    *(uint8_t*)0x7fff001fed8e = t358;
    *(uint8_t*)0x7fff001fed8d = t359;
    *(uint8_t*)0x7fff001fed8c = t360;
    *(uint8_t*)0x7fff001fed8b = t361;
    *(uint8_t*)0x7fff001fed8a = t362;
    *(uint8_t*)0x7fff001fed89 = t363;
    *(uint64_t*)0x7fff001fed88 = v3221;

    // 0x1428a59bf: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t364;
    *(uint8_t*)0x7fff001fee26 = t365;
    *(uint8_t*)0x7fff001fee25 = t366;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint8_t*)0x7fff001fee23 = t368;
    *(uint8_t*)0x7fff001fee22 = t369;
    *(uint8_t*)0x7fff001fee21 = t370;
    *(uint64_t*)0x7fff001fee20 = v3234;

    // 0x1428a59ca: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3247;

    // 0x1428a59d8: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3260;

    // 0x1428a59e6: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t371;
    *(uint8_t*)0x7fff001fecde = t372;
    *(uint8_t*)0x7fff001fecdd = t373;
    *(uint8_t*)0x7fff001fecdc = t374;
    *(uint8_t*)0x7fff001fecdb = t375;
    *(uint8_t*)0x7fff001fecda = t376;
    *(uint8_t*)0x7fff001fecd9 = t377;
    *(uint64_t*)0x7fff001fecd8 = v3273;

    // 0x1428a59f7: mov dword ptr [r8 + rdx], ebx
    *(uint8_t*)0x7fff001ff02b = 0x80;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x80000000;

    // 0x1428a5a3e: mov dword ptr [r8 + rdx], edi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x2;
    *(uint8_t*)0x7fff001ff020 = 0x4;
    *(uint32_t*)0x7fff001ff020 = 0x204;

    // 0x1428a5a79: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001fecb7 = t343;
    *(uint8_t*)0x7fff001fecb6 = t344;
    *(uint8_t*)0x7fff001fecb5 = t345;
    *(uint8_t*)0x7fff001fecb4 = t346;
    *(uint8_t*)0x7fff001fecb3 = t347;
    *(uint8_t*)0x7fff001fecb2 = t348;
    *(uint8_t*)0x7fff001fecb1 = t349;
    *(uint64_t*)0x7fff001fecb0 = v3195;

    // 0x1428a5ab1: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x7fff001fecb7 = t315;
    *(uint8_t*)0x7fff001fecb6 = t316;
    *(uint8_t*)0x7fff001fecb5 = t317;
    *(uint8_t*)0x7fff001fecb4 = t318;
    *(uint8_t*)0x7fff001fecb3 = t319;
    *(uint8_t*)0x7fff001fecb2 = t320;
    *(uint8_t*)0x7fff001fecb1 = t321;
    *(uint64_t*)0x7fff001fecb0 = v3117;

    // 0x1428a5ae9: mov qword ptr [r8 + rdi], r11
    *(uint8_t*)0x7fff001fecb7 = t336;
    *(uint8_t*)0x7fff001fecb6 = t337;
    *(uint8_t*)0x7fff001fecb5 = t338;
    *(uint8_t*)0x7fff001fecb4 = t339;
    *(uint8_t*)0x7fff001fecb3 = t340;
    *(uint8_t*)0x7fff001fecb2 = t341;
    *(uint8_t*)0x7fff001fecb1 = t342;
    *(uint64_t*)0x7fff001fecb0 = v3182;

    // 0x1428a5b21: mov qword ptr [r8 + rdi], r12
    *(uint64_t*)0x7fff001fecb0 = v3104;

    // 0x1428a5b60: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001fecb7 = t378;
    *(uint8_t*)0x7fff001fecb6 = t379;
    *(uint8_t*)0x7fff001fecb5 = t380;
    *(uint8_t*)0x7fff001fecb4 = t381;
    *(uint8_t*)0x7fff001fecb3 = t382;
    *(uint8_t*)0x7fff001fecb2 = t383;
    *(uint8_t*)0x7fff001fecb1 = t384;
    *(uint64_t*)0x7fff001fecb0 = v3676;

    // 0x1428a5b9c: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001fecb7 = t385;
    *(uint8_t*)0x7fff001fecb6 = t386;
    *(uint8_t*)0x7fff001fecb5 = t387;
    *(uint8_t*)0x7fff001fecb4 = t388;
    *(uint8_t*)0x7fff001fecb3 = t389;
    *(uint8_t*)0x7fff001fecb2 = t390;
    *(uint8_t*)0x7fff001fecb1 = t391;
    *(uint64_t*)0x7fff001fecb0 = v3740;

    // 0x1428a5bdb: mov qword ptr [rdi + rcx], r8
    *(uint8_t*)0x7fff001fecb7 = t392;
    *(uint8_t*)0x7fff001fecb6 = t393;
    *(uint8_t*)0x7fff001fecb5 = t394;
    *(uint8_t*)0x7fff001fecb4 = t395;
    *(uint8_t*)0x7fff001fecb3 = t396;
    *(uint8_t*)0x7fff001fecb2 = t397;
    *(uint8_t*)0x7fff001fecb1 = t398;
    *(uint64_t*)0x7fff001fecb0 = v3804;

    // 0x1428a5c1a: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fecb7 = t399;
    *(uint8_t*)0x7fff001fecb6 = t400;
    *(uint8_t*)0x7fff001fecb5 = t401;
    *(uint8_t*)0x7fff001fecb4 = t402;
    *(uint8_t*)0x7fff001fecb3 = t403;
    *(uint8_t*)0x7fff001fecb2 = t404;
    *(uint8_t*)0x7fff001fecb1 = t405;
    *(uint64_t*)0x7fff001fecb0 = v3868;

    // 0x1428a5c59: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x45;
    *(uint8_t*)0x7fff001fecfe = 0xbc;
    *(uint8_t*)0x7fff001fecfd = 0xef;
    *(uint8_t*)0x7fff001fecfc = 0xe5;
    *(uint8_t*)0x7fff001fecfb = 0x13;
    *(uint8_t*)0x7fff001fecfa = 0x4d;
    *(uint8_t*)0x7fff001fecf9 = 0x47;
    *(uint64_t*)0x7fff001fecf8 = v3926;

    // 0x1428a5c6f: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xc3;
    *(uint8_t*)0x7fff001fecf6 = 0x90;
    *(uint8_t*)0x7fff001fecf5 = 0x8a;
    *(uint8_t*)0x7fff001fecf4 = 0x35;
    *(uint8_t*)0x7fff001fecf3 = 0x8d;
    *(uint8_t*)0x7fff001fecf2 = 0xc0;
    *(uint8_t*)0x7fff001fecf1 = 0xe0;
    *(uint64_t*)0x7fff001fecf0 = v3953;

    // 0x1428a5c7d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v3972;

    // 0x1428a5cd6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4072;

    // 0x1428a5ce4: movdqu xmmword ptr [r8 + r10], xmm0
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint8_t*)0x7fff001fecb8 = 0xff;
    *(uint128_t*)0x7fff001fecb0 = 0xffffffffffffffffc3908a358dc0e0d4;

    // 0x1428a5d78: mov qword ptr [r10 + r9], rbx
    *(uint64_t*)0x7fff001fecb0 = v4243;

    // 0x1428a5de5: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3848;

    // 0x1428a5e0a: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xde;
    *(uint8_t*)0x7fff001fed16 = 0xd3;
    *(uint8_t*)0x7fff001fed15 = 0x3f;
    *(uint8_t*)0x7fff001fed14 = 0xd4;
    *(uint8_t*)0x7fff001fed13 = 0xc1;
    *(uint8_t*)0x7fff001fed12 = 0x28;
    *(uint8_t*)0x7fff001fed11 = 0x41;
    *(uint64_t*)0x7fff001fed10 = v4431;

    // 0x1428a5e14: mov qword ptr [r9 + rdx], rdi
    *(uint8_t*)0x7fff001fecb7 = 0xde;
    *(uint8_t*)0x7fff001fecb6 = 0xd3;
    *(uint8_t*)0x7fff001fecb5 = 0x3f;
    *(uint8_t*)0x7fff001fecb4 = 0xd4;
    *(uint64_t*)0x7fff001fecb0 = v4450;

    // 0x1428a5e8d: mov dword ptr [rcx + r12], edx
    *(uint8_t*)0x7fff001fecb3 = 0x6a;
    *(uint8_t*)0x7fff001fecb2 = 0xc1;
    *(uint32_t*)0x7fff001fecb0 = 0x6ac12159;

    // 0x1428a5eef: mov word ptr [rdx + r12], cx
    *(uint8_t*)0x7fff001fecb1 = 0x21;
    *(uint16_t*)0x7fff001fecb0 = 0x21c6;

    // 0x1428a5fb2: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v4910;

    // 0x1428a5ff6: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4983;

    // 0x1428a5ffd: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2901;

    // 0x1428a606a: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a6073: cmp rsi, r8
    *(bytes<0>*)<sym> = v5106;

    // 0x1428a60ab: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x8;
    *(uint8_t*)0x7fff001fed1e = 0xb3;
    *(uint8_t*)0x7fff001fed1d = 0xd6;
    *(uint8_t*)0x7fff001fed1c = 0x33;
    *(uint8_t*)0x7fff001fed1b = 0x3f;
    *(uint8_t*)0x7fff001fed1a = 0x40;
    *(uint8_t*)0x7fff001fed19 = 0x5e;
    *(uint64_t*)0x7fff001fed18 = v5197;

    // 0x1428a60e6: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x8;
    *(uint8_t*)0x7fff001fed3e = 0xb3;
    *(uint8_t*)0x7fff001fed3d = 0xd6;
    *(uint8_t*)0x7fff001fed3c = 0x33;
    *(uint8_t*)0x7fff001fed3b = 0x3f;
    *(uint8_t*)0x7fff001fed3a = 0x40;
    *(uint8_t*)0x7fff001fed39 = 0x5e;
    *(uint64_t*)0x7fff001fed38 = v5307;

    // 0x1428a6212: cmp r10, rcx
    *(bytes<0>*)<sym> = t406;

    // 0x1428a621d: and ecx, edx
    *(bytes<0>*)<sym> = t407;

    // 0x1428a6222: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t408;
    *(uint8_t*)0x7fff001fed4e = t409;
    *(uint8_t*)0x7fff001fed4d = t410;
    *(uint8_t*)0x7fff001fed4c = t411;
    *(uint8_t*)0x7fff001fed4b = t412;
    *(uint8_t*)0x7fff001fed4a = t413;
    *(uint8_t*)0x7fff001fed49 = t414;
    *(uint64_t*)0x7fff001fed48 = v5670;

    // 0x1428a6329: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5974;

    // 0x1428a6342: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6002;

    // 0x1428a6495: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6402;

    // 0x1428a64d1: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6477;

    // 0x1428a64df: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t415;
    *(uint8_t*)0x7fff001fed2e = t416;
    *(uint8_t*)0x7fff001fed2d = t417;
    *(uint8_t*)0x7fff001fed2c = t418;
    *(uint8_t*)0x7fff001fed2b = t419;
    *(uint8_t*)0x7fff001fed2a = t420;
    *(uint8_t*)0x7fff001fed29 = t421;
    *(uint64_t*)0x7fff001fed28 = v6506;

    // 0x1428a655b: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0xa;
    *(uint8_t*)0x7fff001fedee = 0xc9;
    *(uint8_t*)0x7fff001feded = 0x6d;
    *(uint8_t*)0x7fff001fedec = 0x40;
    *(uint8_t*)0x7fff001fedeb = 0x28;
    *(uint8_t*)0x7fff001fedea = 0x18;
    *(uint8_t*)0x7fff001fede9 = 0x6e;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1428a6588: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6715;

    // 0x1428a659d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe13b661052a72a49;

    // 0x1428a65a0: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1428a65e0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdf8edfe971b50fd0;

    // 0x1428a65e7: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1428a6624: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5e49c7f18558209f;

    // 0x1428a662a: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1428a6659: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x94;
    *(uint8_t*)0x7fff001fed46 = 0xb3;
    *(uint8_t*)0x7fff001fed45 = 0x27;
    *(uint8_t*)0x7fff001fed44 = 0x20;
    *(uint8_t*)0x7fff001fed43 = 0x2e;
    *(uint8_t*)0x7fff001fed42 = 0x6e;
    *(uint8_t*)0x7fff001fed41 = 0xbc;
    *(uint64_t*)0x7fff001fed40 = v6952;

    // 0x1428a66a8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7056;

    // 0x1428a66af: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t422;
    *(uint8_t*)0x7fff001fedb6 = t423;
    *(uint8_t*)0x7fff001fedb5 = t424;
    *(uint8_t*)0x7fff001fedb4 = t425;
    *(uint8_t*)0x7fff001fedb3 = t426;
    *(uint8_t*)0x7fff001fedb2 = t427;
    *(uint8_t*)0x7fff001fedb1 = t428;
    *(uint64_t*)0x7fff001fedb0 = v7080;

    // 0x1428a66f9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7149;

    // 0x1428a6703: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7162;

    // 0x1428a6718: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7189;

    // 0x1428a674c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t429;
    *(uint8_t*)0x7fff001fedfe = t430;
    *(uint8_t*)0x7fff001fedfd = t431;
    *(uint8_t*)0x7fff001fedfc = t432;
    *(uint8_t*)0x7fff001fedfb = t433;
    *(uint8_t*)0x7fff001fedfa = t434;
    *(uint8_t*)0x7fff001fedf9 = t435;
    *(uint64_t*)0x7fff001fedf8 = v7272;

    // 0x1428a6768: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t436;
    *(uint8_t*)0x7fff001fee16 = t437;
    *(uint8_t*)0x7fff001fee15 = t438;
    *(uint8_t*)0x7fff001fee14 = t439;
    *(uint8_t*)0x7fff001fee13 = t440;
    *(uint8_t*)0x7fff001fee12 = t441;
    *(uint8_t*)0x7fff001fee11 = t442;
    *(uint64_t*)0x7fff001fee10 = v7301;

    // 0x1428a676c: movzx esi, r8b
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x1428a67a4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7414;

    // 0x1428a680a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7527;

    // 0x1428a681b: mov edx, r9d
    *(bytes<0>*)<sym> = t445;

    // 0x1428a681e: and edx, r8d
    *(bytes<0>*)<sym> = t446;

    // 0x1428a6821: mov eax, r9d
    *(bytes<0>*)<sym> = t445;

    // 0x1428a6824: and eax, 0x1763bc
    *(bytes<0>*)<sym> = t447;

    // 0x1428a6829: add eax, eax
    *(bytes<0>*)<sym> = t448;

    // 0x1428a682b: lea ebx, [r9 - 0x689c44]
    *(bytes<0>*)<sym> = t449;

    // 0x1428a6832: and ebx, r8d
    *(bytes<0>*)<sym> = t450;

    // 0x1428a6835: neg eax
    *(bytes<0>*)<sym> = t451;

    // 0x1428a6837: lea r14d, [r9 + rax]
    *(bytes<0>*)<sym> = t452;

    // 0x1428a683b: add r14d, 0xff9763bc
    *(bytes<0>*)<sym> = t453;

    // 0x1428a6842: and r14d, r8d
    *(bytes<0>*)<sym> = t454;

    // 0x1428a684c: mov r11d, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x1428a684f: and r11d, r8d
    *(bytes<0>*)<sym> = t456;

    // 0x1428a6859: and ecx, 0xffc7d2cd
    *(bytes<0>*)<sym> = t457;

    // 0x1428a6861: cmp r14d, ebx
    *(bytes<0>*)<sym> = t458;

    // 0x1428a6868: cmp ebx, edx
    *(bytes<0>*)<sym> = t459;

    // 0x1428a686a: adc r10d, 0xffe3e966
    *(bytes<0>*)<sym> = t460;

    // 0x1428a6874: sub edx, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x1428a6876: sub edx, edi
    *(bytes<0>*)<sym> = t462;

    // 0x1428a6889: add eax, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x1428a688b: and ebx, r8d
    *(bytes<0>*)<sym> = t464;

    // 0x1428a688e: and r10d, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x1428a6891: add eax, edi
    *(bytes<0>*)<sym> = t466;

    // 0x1428a6893: neg eax
    *(bytes<0>*)<sym> = t467;

    // 0x1428a6895: and eax, r8d
    *(bytes<0>*)<sym> = t468;

    // 0x1428a68a6: and ecx, 0x1a211
    *(bytes<0>*)<sym> = t469;

    // 0x1428a68af: cmp eax, 0x13519
    *(bytes<0>*)<sym> = t470;

    // 0x1428a68b8: and r8d, edi
    *(bytes<0>*)<sym> = t471;

    // 0x1428a68bd: cmp ebx, r10d
    *(bytes<0>*)<sym> = t472;

    // 0x1428a68d8: mov qword ptr [rbx + rdi], r15
    *(uint8_t*)0x7fff001ff00f = 0x8;
    *(uint8_t*)0x7fff001ff00e = 0xb3;
    *(uint8_t*)0x7fff001ff00d = 0xd6;
    *(uint8_t*)0x7fff001ff00c = 0x33;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0x40;
    *(uint8_t*)0x7fff001ff009 = 0x5e;
    *(uint64_t*)0x7fff001ff008 = v7856;

    // 0x1428a68dc: or eax, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x1428a68df: add eax, ecx
    *(bytes<0>*)<sym> = t474;

    // 0x1428a68e1: cmp r10d, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x1428a68ef: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = t476;
    *(uint8_t*)0x7fff001fee46 = t477;
    *(uint8_t*)0x7fff001fee45 = t478;
    *(uint8_t*)0x7fff001fee44 = t479;
    *(uint8_t*)0x7fff001fee43 = t480;
    *(uint8_t*)0x7fff001fee42 = t481;
    *(uint8_t*)0x7fff001fee41 = t482;
    *(uint64_t*)0x7fff001fee40 = v7896;

    // 0x1428a68f9: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7909;

    // 0x1428a6901: sub edx, eax
    *(bytes<0>*)<sym> = t483;

    // 0x1428a6910: add edx, 0x5108
    *(bytes<0>*)<sym> = t484;

    // 0x1428a6969: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0xff;
    *(uint8_t*)0x7fff001fee72 = 0xff;
    *(uint8_t*)0x7fff001fee71 = 0xff;
    *(uint64_t*)0x7fff001fee70 = v8070;

    // 0x1428a696f: cmp dword ptr [rbp - 0x50], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a6a2a: mov qword ptr [r15 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t485;
    *(uint8_t*)0x7fff001fee8e = t486;
    *(uint8_t*)0x7fff001fee8d = t487;
    *(uint8_t*)0x7fff001fee8c = t488;
    *(uint8_t*)0x7fff001fee8b = t489;
    *(uint8_t*)0x7fff001fee8a = t490;
    *(uint8_t*)0x7fff001fee89 = t491;
    *(uint64_t*)0x7fff001fee88 = v8294;

    // 0x1428a6a3f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8325;

    // 0x1428a6a5a: mov qword ptr [r15 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t492;
    *(uint8_t*)0x7fff001fee96 = t493;
    *(uint8_t*)0x7fff001fee95 = t494;
    *(uint8_t*)0x7fff001fee94 = t495;
    *(uint8_t*)0x7fff001fee93 = t496;
    *(uint8_t*)0x7fff001fee92 = t497;
    *(uint8_t*)0x7fff001fee91 = t498;
    *(uint64_t*)0x7fff001fee90 = v8370;

    // 0x1428a6a9c: mov qword ptr [r15 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t499;
    *(uint8_t*)0x7fff001feece = t500;
    *(uint8_t*)0x7fff001feecd = t501;
    *(uint8_t*)0x7fff001feecc = t502;
    *(uint8_t*)0x7fff001feecb = t503;
    *(uint8_t*)0x7fff001feeca = t504;
    *(uint8_t*)0x7fff001feec9 = t505;
    *(uint64_t*)0x7fff001feec8 = v8436;

    // 0x1428a6b1c: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8591;

    // 0x1428a6bb4: mov qword ptr [r15 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x8;
    *(uint8_t*)0x7fff001fef36 = 0xb3;
    *(uint8_t*)0x7fff001fef35 = 0xd6;
    *(uint8_t*)0x7fff001fef34 = 0x33;
    *(uint8_t*)0x7fff001fef33 = 0x3f;
    *(uint8_t*)0x7fff001fef32 = 0x40;
    *(uint8_t*)0x7fff001fef31 = 0x5e;
    *(uint64_t*)0x7fff001fef30 = v8784;

    // 0x1428a6be9: mov qword ptr [r15 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t506;
    *(uint8_t*)0x7fff001fef3e = t507;
    *(uint8_t*)0x7fff001fef3d = t508;
    *(uint8_t*)0x7fff001fef3c = t509;
    *(uint8_t*)0x7fff001fef3b = t510;
    *(uint8_t*)0x7fff001fef3a = t511;
    *(uint8_t*)0x7fff001fef39 = t512;
    *(uint64_t*)0x7fff001fef38 = v8838;

    // 0x1428a6c08: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t513;
    *(uint8_t*)0x7fff001fef66 = t514;
    *(uint8_t*)0x7fff001fef65 = t515;
    *(uint8_t*)0x7fff001fef64 = t516;
    *(uint8_t*)0x7fff001fef63 = t517;
    *(uint8_t*)0x7fff001fef62 = t518;
    *(uint8_t*)0x7fff001fef61 = t519;
    *(uint64_t*)0x7fff001fef60 = v8873;

    // 0x1428a6c5c: mov qword ptr [r15 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t520;
    *(uint8_t*)0x7fff001fef96 = t521;
    *(uint8_t*)0x7fff001fef95 = t522;
    *(uint8_t*)0x7fff001fef94 = t523;
    *(uint8_t*)0x7fff001fef93 = t524;
    *(uint8_t*)0x7fff001fef92 = t525;
    *(uint8_t*)0x7fff001fef91 = t526;
    *(uint64_t*)0x7fff001fef90 = v8916;

    // 0x1428a6c97: mov qword ptr [r15 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9033;

    // 0x1428a6c9e: mov qword ptr [r15 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9025;

    // 0x1428a6daf: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t527;
    *(uint8_t*)0x7fff001fefb6 = t528;
    *(uint8_t*)0x7fff001fefb5 = t529;
    *(uint8_t*)0x7fff001fefb4 = t530;
    *(uint8_t*)0x7fff001fefb3 = t531;
    *(uint8_t*)0x7fff001fefb2 = t532;
    *(uint8_t*)0x7fff001fefb1 = t533;
    *(uint64_t*)0x7fff001fefb0 = v9379;

    // 0x1428a6dfd: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x73;
    *(uint8_t*)0x7fff001fefde = 0x98;
    *(uint8_t*)0x7fff001fefdd = 0x99;
    *(uint8_t*)0x7fff001fefdc = 0xf7;
    *(uint8_t*)0x7fff001fefdb = 0x29;
    *(uint8_t*)0x7fff001fefda = 0xda;
    *(uint8_t*)0x7fff001fefd9 = 0x86;
    *(uint64_t*)0x7fff001fefd8 = v9456;

    // 0x1403b022f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x2;
    *(uint64_t*)0x7fff001fee38 = 0x1403b0234;

    // 0x1403b023c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x2;
    *(uint64_t*)0x7fff001feff8 = 0x1403b0240;

    // 0x8b3d6333f4072d5: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = 0x95;
```
