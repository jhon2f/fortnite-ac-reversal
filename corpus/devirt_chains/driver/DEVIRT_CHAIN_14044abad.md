# Devirtualized pseudocode — chain driver_14044abad

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044abad` |
| seed | `0xa1e785984ddb7900` |
| insns_emulated | `3752` |
| expected_insns | `1094` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1448` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1024 |
| raw mem_writes | 6449 |
| stmts after lifting | 2365 |
| constant-only writes before fold | 1191 |
| constant-only writes after fold  | 1191 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 625 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x144a
```

## CSE common sub-expressions

```
    t1 = (v2972 * v2792)
    t2 = zext<?>(v2982)
    t3 = zext<?>(v2985)
    t4 = zext<?>(v2993)
    t5 = zext<?>(v2996)
    t6 = (v3004 >> 0x17)
    t7 = zext<?>(v3024)
    t8 = zext<?>(v3027)
    t9 = (v3035 >> 0x17)
   t10 = concat(0x0, (((~(v3053) & ~(v3057)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3061)
   t12 = zext<?>(v3070)
   t13 = (v3071 << 0x17)
   t14 = (v2997 | v3081)
   t15 = (v2978 >> 0x2e)
   t16 = (v2974 >> 0x2e)
   t17 = zext<?>(v3109)
   t18 = zext<?>(v3118)
   t19 = concat(0x0, (((~(v3135) & ~(v3139)) == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, ((v3155 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3159)
   t22 = zext<?>(v3167)
   t23 = zext<?>(v3175)
   t24 = (v3088 & v3184)
   t25 = (v3195 + v3186)
   t26 = (v3176 << 0x2e)
   t27 = (v3203 + v3211)
   t28 = (v3218 - v2924)
   t29 = (v3256 * v3269)
   t30 = (v3271 + v2050)
   t31 = (v4273 & v4269)
   t32 = (v4320 >> 0x15)
   t33 = (v4324 & v4269)
   t34 = (v4466 >> 0x2a)
   t35 = zext<?>(v4477)
   t36 = zext<?>(v4480)
   t37 = zext<?>(v4512)
   t38 = zext<?>(v4523)
   t39 = (v4428 & v4557)
   t40 = (v4559 >> 0x24)
   t41 = (v4780 >> 0x23)
   t42 = (v4430 & v4557)
   t43 = zext<?>(v4813)
   t44 = (v4458 & v4830)
   t45 = zext<?>(v4847)
   t46 = (v4848 << 0x24)
   t47 = (v4856 | v4832)
   t48 = (v4863 - v4885)
   t49 = (v4901 + v4893)
   t50 = (v4922 - v4932)
   t51 = (v4944 + v4936)
   t52 = (v4932 + v4885)
   t53 = (v4962 + v4954)
   t54 = (v5070 ^ v5066)
   t55 = (v5072 * v5066)
   t56 = (v5083 >> 0x3c)
   t57 = (v5092 >> 0x20)
   t58 = (v5094 >> (zext<64>(extract<7:0>(v5085)) & 0x3f))
   t59 = (v5101 ^ v5079)
   t60 = (v5117 ^ v5115)
   t61 = (v5119 * v5115)
   t62 = (v5130 >> 0x3c)
   t63 = (v5139 >> 0x20)
   t64 = (v5141 >> (zext<64>(extract<7:0>(v5132)) & 0x3f))
   t65 = (v5108 * v5066)
   t66 = (v5148 ^ v5126)
   t67 = (v5159 * v5115)
   t68 = (v5155 ^ v5166)
   t69 = (v5179 ^ v5177)
   t70 = (v5181 * v5177)
   t71 = (v5192 >> 0x3c)
   t72 = (v5201 >> 0x20)
   t73 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
   t74 = (v5217 ^ v5170)
   t75 = (v5210 ^ v5188)
   t76 = (v5226 * v5177)
   t77 = (v5233 ^ v5166)
   t78 = (v5244 ^ v5237)
   t79 = (v5246 | v5219)
   t80 = (v5262 ^ v5260)
   t81 = (v5264 * v5260)
   t82 = (v5275 >> 0x3c)
   t83 = (v5284 >> 0x20)
   t84 = (v5286 >> (zext<64>(extract<7:0>(v5277)) & 0x3f))
   t85 = (v5293 ^ v5271)
   t86 = (v5300 * v5260)
   t87 = (v5307 ^ v5166)
   t88 = (v5318 ^ v5311)
   t89 = (v5320 | v5253)
   t90 = concat(0x0, ((v5342 == 0) ? 0x1 : 0x0))
   t91 = zext<?>(v5348)
   t92 = (v5371 ^ v5369)
   t93 = (v5373 * v5369)
   t94 = (v5384 >> 0x3c)
   t95 = (v5393 >> 0x20)
   t96 = (v5395 >> (zext<64>(extract<7:0>(v5386)) & 0x3f))
   t97 = (v5402 ^ v5380)
   t98 = (v5418 ^ v5416)
   t99 = (v5420 * v5416)
  t100 = (v5431 >> 0x3c)
  t101 = (v5440 >> 0x20)
  t102 = (v5442 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
  t103 = (v5409 * v5369)
  t104 = (v5449 ^ v5427)
  t105 = (v5460 * v5416)
  t106 = (v5467 ^ v5456)
  t107 = (v5480 ^ v5478)
  t108 = (v5482 * v5478)
  t109 = (v5493 >> 0x3c)
  t110 = (v5502 >> 0x20)
  t111 = (v5504 >> (zext<64>(extract<7:0>(v5495)) & 0x3f))
  t112 = (v5518 ^ v5471)
  t113 = (v5511 ^ v5489)
  t114 = (v5527 * v5478)
  t115 = (v5534 ^ v5456)
  t116 = (v5545 ^ v5538)
  t117 = (v5547 | v5520)
  t118 = (v5563 ^ v5561)
  t119 = (v5565 * v5561)
  t120 = (v5576 >> 0x3c)
  t121 = (v5585 >> 0x20)
  t122 = (v5587 >> (zext<64>(extract<7:0>(v5578)) & 0x3f))
  t123 = (v5594 ^ v5572)
  t124 = (v5601 * v5561)
  t125 = (v5608 ^ v5456)
  t126 = (v5619 ^ v5612)
  t127 = (v5329 * v5356)
  t128 = (v5665 - v5628)
  t129 = (v5621 | v5554)
  t130 = concat(0x0, ((v5691 == 1) ? 0x1 : 0x0))
  t131 = (v5699 ^ v5697)
  t132 = (v5701 * v5697)
  t133 = (v5712 >> 0x3c)
  t134 = (v5721 >> 0x20)
  t135 = (v5723 >> (zext<64>(extract<7:0>(v5714)) & 0x3f))
  t136 = zext<?>(v5737)
  t137 = (v5730 ^ v5708)
  t138 = (v5756 * v5697)
  t139 = (v5763 ^ v5456)
  t140 = (v5675 + v5628)
  t141 = (v5793 - v5785)
  t142 = (v5803 + v5795)
  t143 = (v5805 * v5738)
  t144 = (v5813 + v5785)
  t145 = (v6049 - v5817)
  t146 = (v6254 - v5817)
  t147 = (v6272 + v6264)
  t148 = (v6284 ^ v6282)
  t149 = (v6286 * v6282)
  t150 = (v6297 >> 0x3c)
  t151 = (v6306 >> 0x20)
  t152 = (v6308 >> (zext<64>(extract<7:0>(v6299)) & 0x3f))
  t153 = (v6315 ^ v6293)
  t154 = (v6331 ^ v6329)
  t155 = (v6333 * v6329)
  t156 = (v6344 >> 0x3c)
  t157 = (v6353 >> 0x20)
  t158 = (v6355 >> (zext<64>(extract<7:0>(v6346)) & 0x3f))
  t159 = (v6322 * v6282)
  t160 = (v6362 ^ v6340)
  t161 = (v6373 * v6329)
  t162 = (v6369 ^ v6380)
  t163 = (v6393 ^ v6391)
  t164 = (v6395 * v6391)
  t165 = (v6406 >> 0x3c)
  t166 = (v6415 >> 0x20)
  t167 = (v6417 >> (zext<64>(extract<7:0>(v6408)) & 0x3f))
  t168 = (v6431 ^ v6384)
  t169 = (v6424 ^ v6402)
  t170 = (v6440 * v6391)
  t171 = (v6447 ^ v6380)
  t172 = (v6458 ^ v6451)
  t173 = (v6460 | v6433)
  t174 = (v6476 ^ v6474)
  t175 = (v6478 * v6474)
  t176 = (v6489 >> 0x3c)
  t177 = (v6498 >> 0x20)
  t178 = (v6500 >> (zext<64>(extract<7:0>(v6491)) & 0x3f))
  t179 = (v6507 ^ v6485)
  t180 = (v6514 * v6474)
  t181 = (v6521 ^ v6380)
  t182 = (v6532 ^ v6525)
  t183 = (v6579 - v6571)
  t184 = (v6534 | v6467)
  t185 = concat(0x0, ((v6611 == 1) ? 0x1 : 0x0))
  t186 = (v5068 ^ v6630)
  t187 = (v6632 * v6630)
  t188 = (v6643 >> 0x3c)
  t189 = (v6652 >> 0x20)
  t190 = (v6654 >> (zext<64>(extract<7:0>(v6645)) & 0x3f))
  t191 = (v6661 ^ v6639)
  t192 = (v6668 * v6630)
  t193 = (v6675 ^ v6380)
  t194 = (v6697 - v5817)
  t195 = (v6731 + v6723)
  t196 = (v6571 + v3302)
  t197 = (v6803 * v6795)
  t198 = (v6811 - v6809)
  t199 = (v6805 + v6821)
  t200 = (v6795 - v6825)
  t201 = -(v6809)
  t202 = (v6869 - v6821)
  t203 = (v6821 + v6809)
  t204 = (v6922 * v6913)
  t205 = (v6877 - v6924)
  t206 = (v6920 - v6924)
  t207 = (v6885 + v6924)
  t208 = concat(extract<63:8>(v6924), 0x1)
  t209 = concat(extract<63:8>(v6924), 0x85)
  t210 = (v7108 * v3256)
  t211 = (v7145 + v7110)
  t212 = -(v7589)
  t213 = (v7574 * v7591)
  t214 = (v7589 + v7599)
  t215 = (v7603 - v7599)
  t216 = (v7591 - v7599)
  t217 = concat(extract<63:8>(v7420), 0x1)
  t218 = (0x2da1a + (v7731 + v7733))
  t219 = concat(extract<63:8>(v7663), 0x1)
  t220 = (v6913 | v7897)
  t221 = (v7906 * v7889)
  t222 = (v7938 * v3256)
  t223 = (v7949 + v7110)
  t224 = (v7899 | v7984)
  t225 = (v7986 * v7976)
  t226 = -(v7993)
  t227 = (v7976 - v7993)
  t228 = (v8078 - v8076)
  t229 = (v8088 + v8080)
  t230 = (v8090 * v8098)
  t231 = (v8100 + v8076)
  t232 = (v8112 - v8104)
  t233 = (v8126 - v8104)
  t234 = (v8146 + v8144)
  t235 = (v8160 - v8104)
  t236 = (v8188 + v8186)
  t237 = (v8104 + v3302)
  t238 = (v8222 + v8214)
  t239 = (v8255 * v7984)
  t240 = (v8261 * v7984)
  t241 = (v8267 + v8263)
  t242 = (v8263 - v8277)
  t243 = (v8281 + v7731)
  t244 = (v8289 * v8098)
  t245 = (v8281 - v8291)
  t246 = (v8303 + v8295)
  t247 = (v8325 + v8317)
  t248 = (v8339 + v7731)
  t249 = (v8257 + v3341)
  t250 = (v8359 + v8277)
  t251 = (v8367 + v8291)
  t252 = (v8407 + v8399)
  t253 = (v8409 + v7735)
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
  t338 = extract<63:56>(v2792)
  t339 = extract<55:48>(v2792)
  t340 = extract<47:40>(v2792)
  t341 = extract<39:32>(v2792)
  t342 = extract<31:24>(v2792)
  t343 = extract<23:16>(v2792)
  t344 = extract<15:8>(v2792)
  t345 = extract<31:0>(v2978)
  t346 = (v2982 & 0x7fffff)
  t347 = extract<31:0>((v2974 + v2978))
  t348 = (v2993 & 0x7fffff)
  t349 = extract<63:56>(v2978)
  t350 = extract<55:48>(v2978)
  t351 = extract<47:40>(v2978)
  t352 = extract<39:32>(v2978)
  t353 = extract<31:24>(v2978)
  t354 = extract<23:16>(v2978)
  t355 = extract<15:8>(v2978)
  t356 = extract<31:0>(v3017)
  t357 = (v3024 & 0x7fffff)
  t358 = (v2985 - v2996)
  t359 = (extract<31:0>(v3037) + extract<31:0>(v3059))
  t360 = (extract<31:0>(v3017) + v3061)
  t361 = (extract<31:0>(v3102) + extract<31:0>(v3095))
  t362 = (v3070 & 0x7fffff)
  t363 = (v3027 - v3118)
  t364 = (v3061 & 0x7fffff)
  t365 = (extract<31:0>(v3157) & extract<31:0>(v3059))
  t366 = (v3159 | extract<31:0>(v3141))
  t367 = (v3167 + v3109)
  t368 = extract<63:56>(v3256)
  t369 = extract<55:48>(v3256)
  t370 = extract<47:40>(v3256)
  t371 = extract<39:32>(v3256)
  t372 = extract<31:24>(v3256)
  t373 = extract<23:16>(v3256)
  t374 = extract<15:8>(v3256)
  t375 = extract<63:56>(v3275)
  t376 = extract<55:48>(v3275)
  t377 = extract<47:40>(v3275)
  t378 = extract<39:32>(v3275)
  t379 = extract<31:24>(v3275)
  t380 = extract<23:16>(v3275)
  t381 = extract<15:8>(v3275)
  t382 = extract<63:56>(v3315)
  t383 = extract<55:48>(v3315)
  t384 = extract<47:40>(v3315)
  t385 = extract<39:32>(v3315)
  t386 = extract<31:24>(v3315)
  t387 = extract<23:16>(v3315)
  t388 = extract<15:8>(v3315)
  t389 = extract<63:56>(v3354)
  t390 = extract<55:48>(v3354)
  t391 = extract<47:40>(v3354)
  t392 = extract<39:32>(v3354)
  t393 = extract<31:24>(v3354)
  t394 = extract<23:16>(v3354)
  t395 = extract<15:8>(v3354)
  t396 = extract<63:56>(v3380)
  t397 = extract<55:48>(v3380)
  t398 = extract<47:40>(v3380)
  t399 = extract<39:32>(v3380)
  t400 = extract<31:24>(v3380)
  t401 = extract<23:16>(v3380)
  t402 = extract<15:8>(v3380)
  t403 = extract<63:56>(v3393)
  t404 = extract<55:48>(v3393)
  t405 = extract<47:40>(v3393)
  t406 = extract<39:32>(v3393)
  t407 = extract<31:24>(v3393)
  t408 = extract<23:16>(v3393)
  t409 = extract<15:8>(v3393)
  t410 = extract<63:56>(v3406)
  t411 = extract<55:48>(v3406)
  t412 = extract<47:40>(v3406)
  t413 = extract<39:32>(v3406)
  t414 = extract<31:24>(v3406)
  t415 = extract<23:16>(v3406)
  t416 = extract<15:8>(v3406)
  t417 = extract<63:56>(v3419)
  t418 = extract<55:48>(v3419)
  t419 = extract<47:40>(v3419)
  t420 = extract<39:32>(v3419)
  t421 = extract<31:24>(v3419)
  t422 = extract<23:16>(v3419)
  t423 = extract<15:8>(v3419)
  t424 = extract<63:56>(v4430)
  t425 = extract<55:48>(v4430)
  t426 = extract<47:40>(v4430)
  t427 = extract<39:32>(v4430)
  t428 = extract<31:24>(v4430)
  t429 = extract<23:16>(v4430)
  t430 = extract<15:8>(v4430)
  t431 = extract<31:0>(v4468)
  t432 = (v4477 & 0x1fffff)
  t433 = extract<31:0>(v4331)
  t434 = (extract<31:0>(v4468) >> 0x15)
  t435 = extract<63:56>(v4561)
  t436 = extract<55:48>(v4561)
  t437 = extract<47:40>(v4561)
  t438 = extract<39:32>(v4561)
  t439 = extract<31:24>(v4561)
  t440 = extract<23:16>(v4561)
  t441 = extract<15:8>(v4561)
  t442 = extract<63:56>((v4430 & v4557))
  t443 = extract<55:48>((v4430 & v4557))
  t444 = extract<47:40>((v4430 & v4557))
  t445 = extract<39:32>((v4430 & v4557))
  t446 = extract<31:24>((v4430 & v4557))
  t447 = extract<23:16>((v4430 & v4557))
  t448 = extract<15:8>((v4430 & v4557))
  t449 = extract<63:56>(v4595)
  t450 = extract<55:48>(v4595)
  t451 = extract<47:40>(v4595)
  t452 = extract<39:32>(v4595)
  t453 = extract<31:24>(v4595)
  t454 = extract<23:16>(v4595)
  t455 = extract<15:8>(v4595)
  t456 = (v4803 - v4561)
  t457 = (extract<31:0>(v4595) + zext<?>(v4807))
  t458 = (v4803 - v4832)
  t459 = (v4813 - zext<?>(v4841))
  t460 = extract<63:56>(v4863)
  t461 = extract<55:48>(v4863)
  t462 = extract<47:40>(v4863)
  t463 = extract<39:32>(v4863)
  t464 = extract<31:24>(v4863)
  t465 = extract<23:16>(v4863)
  t466 = extract<15:8>(v4863)
  t467 = extract<63:56>(v4976)
  t468 = extract<55:48>(v4976)
  t469 = extract<47:40>(v4976)
  t470 = extract<39:32>(v4976)
  t471 = extract<31:24>(v4976)
  t472 = extract<23:16>(v4976)
  t473 = extract<15:8>(v4976)
  t474 = (extract<31:0>(v5346) & 0x1)
  t475 = extract<63:56>(v5349)
  t476 = extract<55:48>(v5349)
  t477 = extract<47:40>(v5349)
  t478 = extract<39:32>(v5349)
  t479 = extract<31:24>(v5348)
  t480 = extract<23:16>(v5348)
  t481 = extract<15:8>(v5348)
  t482 = (extract<31:0>(v5695) & 0x1)
  t483 = extract<63:56>(v5738)
  t484 = extract<55:48>(v5738)
  t485 = extract<47:40>(v5738)
  t486 = extract<39:32>(v5738)
  t487 = extract<31:24>(v5737)
  t488 = extract<23:16>(v5737)
  t489 = extract<15:8>(v5737)
  t490 = extract<63:56>(v5767)
  t491 = extract<55:48>(v5767)
  t492 = extract<47:40>(v5767)
  t493 = extract<39:32>(v5767)
  t494 = extract<31:24>(v5767)
  t495 = extract<23:16>(v5767)
  t496 = extract<15:8>(v5767)
  t497 = extract<63:56>(v6679)
  t498 = extract<55:48>(v6679)
  t499 = extract<47:40>(v6679)
  t500 = extract<39:32>(v6679)
  t501 = extract<31:24>(v6679)
  t502 = extract<23:16>(v6679)
  t503 = extract<15:8>(v6679)
  t504 = extract<63:56>(v6763)
  t505 = extract<55:48>(v6763)
  t506 = extract<47:40>(v6763)
  t507 = extract<39:32>(v6763)
  t508 = extract<31:24>(v6763)
  t509 = extract<23:16>(v6763)
  t510 = extract<15:8>(v6763)
  t511 = extract<63:56>(v7066)
  t512 = extract<55:48>(v7066)
  t513 = extract<47:40>(v7066)
  t514 = extract<39:32>(v7066)
  t515 = extract<31:24>(v7066)
  t516 = extract<23:16>(v7066)
  t517 = extract<15:8>(v7066)
  t518 = extract<63:56>(v7110)
  t519 = extract<55:48>(v7110)
  t520 = extract<47:40>(v7110)
  t521 = extract<39:32>(v7110)
  t522 = extract<31:24>(v7110)
  t523 = extract<23:16>(v7110)
  t524 = extract<15:8>(v7110)
  t525 = extract<63:56>(v7149)
  t526 = extract<55:48>(v7149)
  t527 = extract<47:40>(v7149)
  t528 = extract<39:32>(v7149)
  t529 = extract<31:24>(v7149)
  t530 = extract<23:16>(v7149)
  t531 = extract<15:8>(v7149)
  t532 = extract<63:56>(v7420)
  t533 = extract<55:48>(v7420)
  t534 = extract<47:40>(v7420)
  t535 = extract<39:32>(v7420)
  t536 = extract<31:24>(v7420)
  t537 = extract<23:16>(v7420)
  t538 = extract<15:8>(v7420)
  t539 = extract<63:56>(v7735)
  t540 = extract<55:48>(v7735)
  t541 = extract<47:40>(v7735)
  t542 = extract<39:32>(v7735)
  t543 = extract<31:24>(v7735)
  t544 = extract<23:16>(v7735)
  t545 = extract<15:8>(v7735)
  t546 = extract<63:56>(v6989)
  t547 = extract<55:48>(v6989)
  t548 = extract<47:40>(v6989)
  t549 = extract<39:32>(v6989)
  t550 = extract<31:24>(v6989)
  t551 = extract<23:16>(v6989)
  t552 = extract<15:8>(v6989)
  t553 = extract<63:56>(v7772)
  t554 = extract<55:48>(v7772)
  t555 = extract<47:40>(v7772)
  t556 = extract<39:32>(v7772)
  t557 = extract<31:24>(v7772)
  t558 = extract<23:16>(v7772)
  t559 = extract<15:8>(v7772)
  t560 = extract<63:56>(v7785)
  t561 = extract<55:48>(v7785)
  t562 = extract<47:40>(v7785)
  t563 = extract<39:32>(v7785)
  t564 = extract<31:24>(v7785)
  t565 = extract<23:16>(v7785)
  t566 = extract<15:8>(v7785)
  t567 = extract<63:56>(v7550)
  t568 = extract<55:48>(v7550)
  t569 = extract<47:40>(v7550)
  t570 = extract<39:32>(v7550)
  t571 = extract<31:24>(v7550)
  t572 = extract<23:16>(v7550)
  t573 = extract<15:8>(v7550)
  t574 = extract<63:56>(v7663)
  t575 = extract<55:48>(v7663)
  t576 = extract<47:40>(v7663)
  t577 = extract<39:32>(v7663)
  t578 = extract<31:24>(v7663)
  t579 = extract<23:16>(v7663)
  t580 = extract<15:8>(v7663)
  t581 = extract<63:56>(v7704)
  t582 = extract<55:48>(v7704)
  t583 = extract<47:40>(v7704)
  t584 = extract<39:32>(v7704)
  t585 = extract<31:24>(v7704)
  t586 = extract<23:16>(v7704)
  t587 = extract<15:8>(v7704)
  t588 = extract<63:56>(v7872)
  t589 = extract<55:48>(v7872)
  t590 = extract<47:40>(v7872)
  t591 = extract<39:32>(v7872)
  t592 = extract<31:24>(v7872)
  t593 = extract<23:16>(v7872)
  t594 = extract<15:8>(v7872)
  t595 = extract<63:56>(v7917)
  t596 = extract<55:48>(v7917)
  t597 = extract<47:40>(v7917)
  t598 = extract<39:32>(v7917)
  t599 = extract<31:24>(v7917)
  t600 = extract<23:16>(v7917)
  t601 = extract<15:8>(v7917)
  t602 = extract<63:56>(v7953)
  t603 = extract<55:48>(v7953)
  t604 = extract<47:40>(v7953)
  t605 = extract<39:32>(v7953)
  t606 = extract<31:24>(v7953)
  t607 = extract<23:16>(v7953)
  t608 = extract<15:8>(v7953)
  t609 = extract<63:56>(v8057)
  t610 = extract<55:48>(v8057)
  t611 = extract<47:40>(v8057)
  t612 = extract<39:32>(v8057)
  t613 = extract<31:24>(v8057)
  t614 = extract<23:16>(v8057)
  t615 = extract<15:8>(v8057)
  t616 = extract<63:56>(v8236)
  t617 = extract<55:48>(v8236)
  t618 = extract<47:40>(v8236)
  t619 = extract<39:32>(v8236)
  t620 = extract<31:24>(v8236)
  t621 = extract<23:16>(v8236)
  t622 = extract<15:8>(v8236)
  t623 = extract<7:0>(v8483)
  t624 = (0x2 * extract<7:0>(v8483))
  t625 = (0x3 * extract<7:0>(v8483))
  t626 = (0x4 * extract<7:0>(v8483))
  t627 = (0x5 * extract<7:0>(v8483))
  t628 = (0x6 * extract<7:0>(v8483))
  t629 = (0x7 * extract<7:0>(v8483))
  t630 = (0x8 * extract<7:0>(v8483))
  t631 = (0x9 * extract<7:0>(v8483))
  t632 = (0xa * extract<7:0>(v8483))
  t633 = (0xb * extract<7:0>(v8483))
  t634 = (0xc * extract<7:0>(v8483))
  t635 = (0xd * extract<7:0>(v8483))
  t636 = (0xe * extract<7:0>(v8483))
  t637 = (0xf * extract<7:0>(v8483))
  t638 = (0x10 * extract<7:0>(v8483))
  t639 = (0x11 * extract<7:0>(v8483))
  t640 = (0x12 * extract<7:0>(v8483))
  t641 = (0x13 * extract<7:0>(v8483))
  t642 = (0x14 * extract<7:0>(v8483))
  t643 = (0x15 * extract<7:0>(v8483))
  t644 = (0x16 * extract<7:0>(v8483))
  t645 = (0x17 * extract<7:0>(v8483))
  t646 = (0x18 * extract<7:0>(v8483))
  t647 = (0x19 * extract<7:0>(v8483))
  t648 = (0x1a * extract<7:0>(v8483))
  t649 = (0x1b * extract<7:0>(v8483))
  t650 = (0x1c * extract<7:0>(v8483))
  t651 = (0x1d * extract<7:0>(v8483))
  t652 = (0x1e * extract<7:0>(v8483))
  t653 = (0x1f * extract<7:0>(v8483))
  t654 = (0x20 * extract<7:0>(v8483))
  t655 = (0x21 * extract<7:0>(v8483))
  t656 = (0x22 * extract<7:0>(v8483))
  t657 = (0x23 * extract<7:0>(v8483))
  t658 = (0x24 * extract<7:0>(v8483))
  t659 = (0x25 * extract<7:0>(v8483))
  t660 = (0x26 * extract<7:0>(v8483))
  t661 = (0x27 * extract<7:0>(v8483))
  t662 = (0x28 * extract<7:0>(v8483))
  t663 = (0x29 * extract<7:0>(v8483))
  t664 = (0x2a * extract<7:0>(v8483))
  t665 = (0x2b * extract<7:0>(v8483))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14017a1cc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141eb61b2: mov rbp, rsp
    rbp = v2770;

    // 0x141eb61bc: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141eb61cb: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141eb61d7: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141eb621b: mov rax, rdx
    rax = v2887;

    // 0x141eb623d: imul rdi, rax
    rdi = v2922;

    // 0x141eb6277: imul rax, r8
    rax = t1;

    // 0x141eb627b: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141eb6286: mov r14d, esi
    r14 = t2;

    // 0x141eb6289: and r14d, r13d
    r14 = t3;

    // 0x141eb628c: lea r8d, [rax + rsi]
    r8 = t4;

    // 0x141eb6290: and r8d, r13d
    r8 = t5;

    // 0x141eb6293: mov r15, rsi
    r15 = v2978;

    // 0x141eb629a: shr r15, 0x17
    r15 = t6;

    // 0x141eb629e: mov r10d, r15d
    r10 = t7;

    // 0x141eb62a1: and r10d, r13d
    r10 = t8;

    // 0x141eb62a4: mov r9, rax
    r9 = v2974;

    // 0x141eb62a7: shr r9, 0x17
    r9 = t9;

    // 0x141eb62b0: seta bl
    rbx = t10;

    // 0x141eb62b3: add r9d, ebx
    r9 = t11;

    // 0x141eb62b6: add r15d, r9d
    r15 = t12;

    // 0x141eb62b9: mov r14d, r15d
    r14 = t12;

    // 0x141eb62bc: shl r15, 0x17
    r15 = t13;

    // 0x141eb62c0: or r8, r15
    r8 = t14;

    // 0x141eb62c3: shr rsi, 0x2e
    rsi = t15;

    // 0x141eb62c7: shr rax, 0x2e
    rax = t16;

    // 0x141eb62cb: add eax, esi
    rax = t17;

    // 0x141eb62cd: and r14d, r13d
    r14 = t18;

    // 0x141eb62d6: seta r15b
    r15 = t19;

    // 0x141eb62e4: sete r10b
    r10 = t20;

    // 0x141eb62e8: and r10d, ebx
    r10 = t21;

    // 0x141eb62eb: or r10d, r15d
    r10 = t22;

    // 0x141eb62ee: add r10d, eax
    r10 = t23;

    // 0x141eb62fb: and r8, rax
    r8 = t24;

    // 0x141eb62fe: mov r13, qword ptr [rbp - 0x10]
    r13 = v2805;

    // 0x141eb6305: add rdx, r8
    rdx = t25;

    // 0x141eb6308: shl r10, 0x2e
    r10 = t26;

    // 0x141eb630c: add rdx, r10
    rdx = t27;

    // 0x141eb630f: sub rdx, rdi
    rdx = t28;

    // 0x141eb6318: mov r9, qword ptr [rbp - 0x20]
    r9 = v2959;

    // 0x141eb6320: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141eb6339: imul rax, rdi
    rax = t29;

    // 0x141eb633d: add rax, qword ptr [r12 + 0x30]
    rax = t30;

    // 0x141eb6349: add rcx, rdx
    rcx = v3242;

    // 0x141eb634c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141eb6357: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141eb636f: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141eb637e: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141eb638d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141eb6399: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141eb63a8: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141eb63b7: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141eb63c6: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141eb63f4: mov r15, qword ptr [rbp - 0x30]
    r15 = v2818;

    // 0x141eb63fb: mov rcx, r11
    rcx = v2904;

    // 0x141eb640e: imul rdx, qword ptr [rbp - 0x18]
    rdx = v3470;

    // 0x141eb6443: add rax, r8
    rax = v3541;

    // 0x141eb645e: mov r8, rax
    r8 = v3563;

    // 0x141eb6461: mov r10, rax
    r10 = v3563;

    // 0x141eb6464: xor r8, rdx
    r8 = v3565;

    // 0x141eb646b: mov rcx, r8
    rcx = v3578;

    // 0x141eb6472: mov rax, r8
    rax = v3578;

    // 0x141eb6489: mov r9, r10
    r9 = v3569;

    // 0x141eb648c: xor r9, r8
    r9 = v3614;

    // 0x141eb6493: mov rcx, r9
    rcx = v3625;

    // 0x141eb649a: mov rsi, r9
    rsi = v3625;

    // 0x141eb64bc: mov r8, r10
    r8 = v3569;

    // 0x141eb64c6: xor r8, rdx
    r8 = v3676;

    // 0x141eb64cd: mov rcx, r8
    rcx = v3698;

    // 0x141eb64d4: mov r9, r8
    r9 = v3698;

    // 0x141eb652c: or r8, rcx
    r8 = v3729;

    // 0x141eb653c: mov r9, r10
    r9 = v3569;

    // 0x141eb653f: xor r9, r8
    r9 = v3819;

    // 0x141eb6546: mov rcx, r9
    rcx = v3830;

    // 0x141eb654d: mov r10, r9
    r10 = v3830;

    // 0x141eb657c: imul r8, rcx
    r8 = v3898;

    // 0x141eb6580: mov r10, rcx
    r10 = v3891;

    // 0x141eb659a: mov rsi, r15
    rsi = v3449;

    // 0x141eb65a6: mov r9, qword ptr [rbp - 0x18]
    r9 = v2887;

    // 0x141eb65aa: imul rax, r9
    rax = v3925;

    // 0x141eb65c4: mov r15, qword ptr [rbp - 0x20]
    r15 = v2959;

    // 0x141eb65cc: add r8, rcx
    r8 = v4000;

    // 0x141eb65f0: imul r14, r10
    r14 = v4052;

    // 0x141eb6601: mov r10, rsi
    r10 = v3943;

    // 0x141eb6618: imul rax, r9
    rax = v4087;

    // 0x141eb6664: sub rcx, r11
    rcx = v4188;

    // 0x141eb667d: add r8, r11
    r8 = v4230;

    // 0x141eb6684: add r8, rdx
    r8 = v4238;

    // 0x141eb6693: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3406;

    // 0x141eb669a: mov r11, rcx
    r11 = v4271;

    // 0x141eb669d: and r11, rax
    r11 = t31;

    // 0x141eb66a0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3367;

    // 0x141eb66a4: mov r9, rdx
    r9 = v4282;

    // 0x141eb66b1: mov r12, rdx
    r12 = v4282;

    // 0x141eb66bb: mov r13, rcx
    r13 = v4271;

    // 0x141eb66be: mov rdx, rcx
    rdx = v4271;

    // 0x141eb66c1: shr r13, 0x15
    r13 = t32;

    // 0x141eb66c5: and r13, rax
    r13 = t33;

    // 0x141eb66c8: mov rcx, r11
    rcx = v4275;

    // 0x141eb66d6: mov r15, r11
    r15 = v4275;

    // 0x141eb66dd: mov rax, r15
    rax = v4357;

    // 0x141eb66e4: add rax, rcx
    rax = v4340;

    // 0x141eb66e7: mov r8, r13
    r8 = v4331;

    // 0x141eb66ee: mov rcx, r8
    rcx = v4380;

    // 0x141eb66f5: add rcx, rax
    rcx = v4370;

    // 0x141eb670c: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3393;

    // 0x141eb6713: lea r14, [rcx + r10]
    r14 = v4428;

    // 0x141eb671a: add rcx, rcx
    rcx = v4432;

    // 0x141eb6721: sub r14, rcx
    r14 = v4430;

    // 0x141eb6724: mov rax, rdx
    rax = v4322;

    // 0x141eb6727: shr rax, 0x2a
    rax = t34;

    // 0x141eb6730: mov ecx, eax
    rcx = t35;

    // 0x141eb6732: and ecx, edx
    rcx = t36;

    // 0x141eb6738: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3367;

    // 0x141eb6746: mov ebx, r13d
    rbx = t37;

    // 0x141eb6751: shr eax, 0x15
    rax = t38;

    // 0x141eb6754: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3367;

    // 0x141eb6777: mov rax, r10
    rax = v4428;

    // 0x141eb677a: and r10, rsi
    r10 = t39;

    // 0x141eb6785: shr rax, 0x24
    rax = t40;

    // 0x141eb678d: mov r10, rdi
    r10 = v4421;

    // 0x141eb67ac: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4403;

    // 0x141eb67e4: mov rax, qword ptr [rbp - 0xb0]
    rax = v3393;

    // 0x141eb67eb: shr rax, 0x23
    rax = t41;

    // 0x141eb67f4: mov rax, qword ptr [rbp - 0x10]
    rax = t42;

    // 0x141eb67fc: adc r10d, dword ptr [rbp - 0x70]
    r10 = t43;

    // 0x141eb6800: add r10d, ecx
    r10 = t43;

    // 0x141eb680d: and r14, rcx
    r14 = t44;

    // 0x141eb6813: sbb r10d, edi
    r10 = t45;

    // 0x141eb6816: shl r10, 0x24
    r10 = t46;

    // 0x141eb681a: or r10, r14
    r10 = t47;

    // 0x141eb6824: mov rax, qword ptr [rbp - 0xe0]
    rax = v3341;

    // 0x141eb682b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4539;

    // 0x141eb6832: sub r10, rax
    r10 = t48;

    // 0x141eb683f: add rdx, r10
    rdx = t49;

    // 0x141eb684c: mov r14, qword ptr [rbp - 0x30]
    r14 = v2818;

    // 0x141eb6856: mov r11, qword ptr [rbp - 0x18]
    r11 = v2887;

    // 0x141eb685a: imul rdx, r11
    rdx = v4903;

    // 0x141eb685e: sub rcx, rdx
    rcx = t50;

    // 0x141eb686b: add rsi, rcx
    rsi = t51;

    // 0x141eb686e: add rdx, rax
    rdx = t52;

    // 0x141eb687b: add rax, rdx
    rax = t53;

    // 0x141eb6883: add rax, rsi
    rax = v4964;

    // 0x141eb6894: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3569;

    // 0x141eb689b: xor rdx, rax
    rdx = v4995;

    // 0x141eb68a2: mov rcx, rdx
    rcx = v5006;

    // 0x141eb68a9: mov rsi, rdx
    rsi = v5006;

    // 0x141eb68be: mov r9, rsi
    r9 = v5046;

    // 0x141eb68cf: mov r13, qword ptr [rbp - 0x68]
    r13 = v2978;

    // 0x141eb68d3: mov rax, r13
    rax = v5068;

    // 0x141eb68d6: xor rax, rsi
    rax = t54;

    // 0x141eb68d9: imul rax, rsi
    rax = t55;

    // 0x141eb68dd: mov rcx, rax
    rcx = v5079;

    // 0x141eb68e0: shr rcx, 0x3c
    rcx = t56;

    // 0x141eb68e4: mov rdx, rax
    rdx = v5079;

    // 0x141eb68e7: shr rdx, 0x20
    rdx = t57;

    // 0x141eb68eb: shr rdx, cl
    rdx = t58;

    // 0x141eb68ee: xor rdx, rax
    rdx = t59;

    // 0x141eb68fb: mov r8, r13
    r8 = v5068;

    // 0x141eb68fe: xor r8, rdi
    r8 = t60;

    // 0x141eb6901: imul r8, rdi
    r8 = t61;

    // 0x141eb6905: mov rcx, r8
    rcx = v5126;

    // 0x141eb6908: shr rcx, 0x3c
    rcx = t62;

    // 0x141eb690c: mov rax, r8
    rax = v5126;

    // 0x141eb690f: shr rax, 0x20
    rax = t63;

    // 0x141eb6913: shr rax, cl
    rax = t64;

    // 0x141eb6916: imul rdx, rsi
    rdx = t65;

    // 0x141eb691a: xor rax, r8
    rax = t66;

    // 0x141eb691d: imul rax, rdi
    rax = t67;

    // 0x141eb6921: xor rdx, rax
    rdx = t68;

    // 0x141eb692e: mov rdi, r13
    rdi = v5068;

    // 0x141eb6931: xor rdi, rsi
    rdi = t69;

    // 0x141eb6934: imul rdi, rsi
    rdi = t70;

    // 0x141eb6938: mov rcx, rdi
    rcx = v5188;

    // 0x141eb693b: shr rcx, 0x3c
    rcx = t71;

    // 0x141eb693f: mov r8, rdi
    r8 = v5188;

    // 0x141eb6942: shr r8, 0x20
    r8 = t72;

    // 0x141eb6946: shr r8, cl
    r8 = t73;

    // 0x141eb6953: xor rcx, rdx
    rcx = t74;

    // 0x141eb6956: xor r8, rdi
    r8 = t75;

    // 0x141eb6959: imul r8, rsi
    r8 = t76;

    // 0x141eb695d: xor r8, rax
    r8 = t77;

    // 0x141eb696a: xor rdx, r8
    rdx = t78;

    // 0x141eb696d: or rdx, rcx
    rdx = t79;

    // 0x141eb697a: mov rdi, r13
    rdi = v5068;

    // 0x141eb697d: xor rdi, rsi
    rdi = t80;

    // 0x141eb6980: imul rdi, rsi
    rdi = t81;

    // 0x141eb6984: mov rcx, rdi
    rcx = v5271;

    // 0x141eb6987: shr rcx, 0x3c
    rcx = t82;

    // 0x141eb698b: mov r8, rdi
    r8 = v5271;

    // 0x141eb698e: shr r8, 0x20
    r8 = t83;

    // 0x141eb6992: shr r8, cl
    r8 = t84;

    // 0x141eb6995: xor r8, rdi
    r8 = t85;

    // 0x141eb6998: imul r8, rsi
    r8 = t86;

    // 0x141eb699c: xor r8, rax
    r8 = t87;

    // 0x141eb69a9: xor rax, r8
    rax = t88;

    // 0x141eb69b9: or rax, rdx
    rax = t89;

    // 0x141eb69c1: setne al
    rax = t90;

    // 0x141eb69c4: and eax, dword ptr [rbp - 0x50]
    rax = t91;

    // 0x141eb69c7: mov r10, rax
    r10 = v5349;

    // 0x141eb69d8: mov rdi, r13
    rdi = v5068;

    // 0x141eb69db: xor rdi, rax
    rdi = t92;

    // 0x141eb69de: imul rdi, rax
    rdi = t93;

    // 0x141eb69e2: mov rcx, rdi
    rcx = v5380;

    // 0x141eb69e5: shr rcx, 0x3c
    rcx = t94;

    // 0x141eb69e9: mov rdx, rdi
    rdx = v5380;

    // 0x141eb69ec: shr rdx, 0x20
    rdx = t95;

    // 0x141eb69f0: shr rdx, cl
    rdx = t96;

    // 0x141eb69f3: xor rdx, rdi
    rdx = t97;

    // 0x141eb6a00: mov r9, r13
    r9 = v5068;

    // 0x141eb6a03: xor r9, r8
    r9 = t98;

    // 0x141eb6a06: imul r9, r8
    r9 = t99;

    // 0x141eb6a0a: mov rcx, r9
    rcx = v5427;

    // 0x141eb6a0d: shr rcx, 0x3c
    rcx = t100;

    // 0x141eb6a11: mov rdi, r9
    rdi = v5427;

    // 0x141eb6a14: shr rdi, 0x20
    rdi = t101;

    // 0x141eb6a18: shr rdi, cl
    rdi = t102;

    // 0x141eb6a1b: imul rdx, rax
    rdx = t103;

    // 0x141eb6a1f: xor rdi, r9
    rdi = t104;

    // 0x141eb6a22: imul rdi, r8
    rdi = t105;

    // 0x141eb6a26: xor rdi, rdx
    rdi = t106;

    // 0x141eb6a33: mov r8, r13
    r8 = v5068;

    // 0x141eb6a36: xor r8, rax
    r8 = t107;

    // 0x141eb6a39: imul r8, rax
    r8 = t108;

    // 0x141eb6a3d: mov rcx, r8
    rcx = v5489;

    // 0x141eb6a40: shr rcx, 0x3c
    rcx = t109;

    // 0x141eb6a44: mov r9, r8
    r9 = v5489;

    // 0x141eb6a47: shr r9, 0x20
    r9 = t110;

    // 0x141eb6a4b: shr r9, cl
    r9 = t111;

    // 0x141eb6a58: xor rcx, rdi
    rcx = t112;

    // 0x141eb6a5b: xor r9, r8
    r9 = t113;

    // 0x141eb6a5e: imul r9, rax
    r9 = t114;

    // 0x141eb6a62: xor r9, rdx
    r9 = t115;

    // 0x141eb6a6f: xor rax, r9
    rax = t116;

    // 0x141eb6a72: or rax, rcx
    rax = t117;

    // 0x141eb6a7f: mov r8, r13
    r8 = v5068;

    // 0x141eb6a82: xor r8, rdi
    r8 = t118;

    // 0x141eb6a85: imul r8, rdi
    r8 = t119;

    // 0x141eb6a89: mov rcx, r8
    rcx = v5572;

    // 0x141eb6a8c: shr rcx, 0x3c
    rcx = t120;

    // 0x141eb6a90: mov r9, r8
    r9 = v5572;

    // 0x141eb6a93: shr r9, 0x20
    r9 = t121;

    // 0x141eb6a97: shr r9, cl
    r9 = t122;

    // 0x141eb6a9a: xor r9, r8
    r9 = t123;

    // 0x141eb6a9d: imul r9, rdi
    r9 = t124;

    // 0x141eb6aa1: xor r9, rdx
    r9 = t125;

    // 0x141eb6aae: xor rcx, r9
    rcx = t126;

    // 0x141eb6ab1: imul rsi, r10
    rsi = t127;

    // 0x141eb6ad2: sub rdi, rsi
    rdi = t128;

    // 0x141eb6ad5: imul rdi, r8
    rdi = v5667;

    // 0x141eb6adc: or rcx, rax
    rcx = t129;

    // 0x141eb6adf: sete r8b
    r8 = t130;

    // 0x141eb6ae3: mov r9, r8
    r9 = v5693;

    // 0x141eb6af0: mov r8, r13
    r8 = v5068;

    // 0x141eb6af3: xor r8, rax
    r8 = t131;

    // 0x141eb6af6: imul r8, rax
    r8 = t132;

    // 0x141eb6afa: mov rcx, r8
    rcx = v5708;

    // 0x141eb6afd: shr rcx, 0x3c
    rcx = t133;

    // 0x141eb6b01: mov r10, r8
    r10 = v5708;

    // 0x141eb6b04: shr r10, 0x20
    r10 = t134;

    // 0x141eb6b08: shr r10, cl
    r10 = t135;

    // 0x141eb6b0b: and r9d, r11d
    r9 = t136;

    // 0x141eb6b12: xor r10, r8
    r10 = t137;

    // 0x141eb6b15: imul r10, rax
    r10 = t138;

    // 0x141eb6b19: xor r10, rdx
    r10 = t139;

    // 0x141eb6b20: add rdi, rsi
    rdi = t140;

    // 0x141eb6b23: mov rcx, r10
    rcx = v5767;

    // 0x141eb6b26: sub rcx, rdi
    rcx = t141;

    // 0x141eb6b33: add r15, rcx
    r15 = t142;

    // 0x141eb6b36: imul r15, r9
    r15 = t143;

    // 0x141eb6b3a: add r15, rdi
    r15 = t144;

    // 0x141eb6b47: mov rax, qword ptr [rbp - 0x28]
    rax = v3367;

    // 0x141eb6b4b: mov rdx, rax
    rdx = v5827;

    // 0x141eb6b4e: xor rdx, rdi
    rdx = v5825;

    // 0x141eb6b55: mov rcx, rdx
    rcx = v5838;

    // 0x141eb6b5c: mov rsi, rdx
    rsi = v5838;

    // 0x141eb6b73: mov r9, rax
    r9 = v5827;

    // 0x141eb6b76: xor r9, r8
    r9 = v5874;

    // 0x141eb6b7d: mov rcx, r9
    rcx = v5885;

    // 0x141eb6b84: mov rdx, r9
    rdx = v5885;

    // 0x141eb6ba6: mov r8, rax
    r8 = v5827;

    // 0x141eb6ba9: xor r8, rdi
    r8 = v5936;

    // 0x141eb6bb0: mov rcx, r8
    rcx = v5947;

    // 0x141eb6bb7: mov r9, r8
    r9 = v5947;

    // 0x141eb6bce: mov r11, rcx
    r11 = v5978;

    // 0x141eb6bf9: mov r8, r14
    r8 = v4913;

    // 0x141eb6bfc: mov r10, qword ptr [rbp - 0x40]
    r10 = v4130;

    // 0x141eb6c0d: sub r12, r15
    r12 = t145;

    // 0x141eb6c1b: mov rcx, r11
    rcx = v5985;

    // 0x141eb6c2e: mov rdi, rax
    rdi = v5827;

    // 0x141eb6c31: xor rdi, rsi
    rdi = v6087;

    // 0x141eb6c38: mov rcx, rdi
    rcx = v6098;

    // 0x141eb6c3f: mov r9, rdi
    r9 = v6098;

    // 0x141eb6c78: mov rbx, rsi
    rbx = v6178;

    // 0x141eb6c85: xor rax, rsi
    rax = v6187;

    // 0x141eb6c8c: mov rcx, rax
    rcx = v6196;

    // 0x141eb6c93: mov r9, rax
    r9 = v6196;

    // 0x141eb6c9a: shr r9, cl
    r9 = v6211;

    // 0x141eb6cab: mov rcx, r9
    rcx = v6236;

    // 0x141eb6cae: sub rcx, r15
    rcx = t146;

    // 0x141eb6cb1: sub rcx, r12
    rcx = v6256;

    // 0x141eb6cbe: add r14, rcx
    r14 = t147;

    // 0x141eb6ccb: mov rdx, r13
    rdx = v5068;

    // 0x141eb6cce: xor rdx, r9
    rdx = t148;

    // 0x141eb6cd1: imul rdx, r9
    rdx = t149;

    // 0x141eb6cd5: mov rcx, rdx
    rcx = v6293;

    // 0x141eb6cd8: shr rcx, 0x3c
    rcx = t150;

    // 0x141eb6cdc: mov rsi, rdx
    rsi = v6293;

    // 0x141eb6cdf: shr rsi, 0x20
    rsi = t151;

    // 0x141eb6ce3: shr rsi, cl
    rsi = t152;

    // 0x141eb6ce6: xor rsi, rdx
    rsi = t153;

    // 0x141eb6cf3: mov r11, r13
    r11 = v5068;

    // 0x141eb6cf6: xor r11, r10
    r11 = t154;

    // 0x141eb6cf9: imul r11, r10
    r11 = t155;

    // 0x141eb6cfd: mov rcx, r11
    rcx = v6340;

    // 0x141eb6d00: shr rcx, 0x3c
    rcx = t156;

    // 0x141eb6d04: mov rdx, r11
    rdx = v6340;

    // 0x141eb6d07: shr rdx, 0x20
    rdx = t157;

    // 0x141eb6d0b: shr rdx, cl
    rdx = t158;

    // 0x141eb6d0e: imul rsi, r9
    rsi = t159;

    // 0x141eb6d12: xor rdx, r11
    rdx = t160;

    // 0x141eb6d15: imul rdx, r10
    rdx = t161;

    // 0x141eb6d19: xor rsi, rdx
    rsi = t162;

    // 0x141eb6d26: mov r10, r13
    r10 = v5068;

    // 0x141eb6d29: xor r10, r9
    r10 = t163;

    // 0x141eb6d2c: imul r10, r9
    r10 = t164;

    // 0x141eb6d30: mov rcx, r10
    rcx = v6402;

    // 0x141eb6d33: shr rcx, 0x3c
    rcx = t165;

    // 0x141eb6d37: mov r11, r10
    r11 = v6402;

    // 0x141eb6d3a: shr r11, 0x20
    r11 = t166;

    // 0x141eb6d3e: shr r11, cl
    r11 = t167;

    // 0x141eb6d4b: xor rcx, rsi
    rcx = t168;

    // 0x141eb6d4e: xor r11, r10
    r11 = t169;

    // 0x141eb6d51: imul r11, r9
    r11 = t170;

    // 0x141eb6d55: xor r11, rdx
    r11 = t171;

    // 0x141eb6d62: xor r9, r11
    r9 = t172;

    // 0x141eb6d65: or r9, rcx
    r9 = t173;

    // 0x141eb6d72: mov r10, r13
    r10 = v5068;

    // 0x141eb6d75: xor r10, rsi
    r10 = t174;

    // 0x141eb6d78: imul r10, rsi
    r10 = t175;

    // 0x141eb6d7c: mov rcx, r10
    rcx = v6485;

    // 0x141eb6d7f: shr rcx, 0x3c
    rcx = t176;

    // 0x141eb6d83: mov r11, r10
    r11 = v6485;

    // 0x141eb6d86: shr r11, 0x20
    r11 = t177;

    // 0x141eb6d8a: shr r11, cl
    r11 = t178;

    // 0x141eb6d8d: xor r11, r10
    r11 = t179;

    // 0x141eb6d90: imul r11, rsi
    r11 = t180;

    // 0x141eb6d94: xor r11, rdx
    r11 = t181;

    // 0x141eb6da1: xor rcx, r11
    rcx = t182;

    // 0x141eb6da4: mov r11, rbx
    r11 = v6185;

    // 0x141eb6db2: mov r10, qword ptr [rbp - 0x20]
    r10 = v2959;

    // 0x141eb6dc0: add rdi, r15
    rdi = v5817;

    // 0x141eb6dcd: sub rsi, rdi
    rsi = t183;

    // 0x141eb6ddb: or rcx, r9
    rcx = t184;

    // 0x141eb6de8: mov r9, qword ptr [rbp - 0x38]
    r9 = v4014;

    // 0x141eb6df6: sete r8b
    r8 = t185;

    // 0x141eb6e07: xor r13, r9
    r13 = t186;

    // 0x141eb6e0a: imul r13, r9
    r13 = t187;

    // 0x141eb6e0e: mov rcx, r13
    rcx = v6639;

    // 0x141eb6e11: shr rcx, 0x3c
    rcx = t188;

    // 0x141eb6e15: mov rax, r13
    rax = v6639;

    // 0x141eb6e18: shr rax, 0x20
    rax = t189;

    // 0x141eb6e1c: shr rax, cl
    rax = t190;

    // 0x141eb6e1f: xor rax, r13
    rax = t191;

    // 0x141eb6e22: imul rax, r9
    rax = t192;

    // 0x141eb6e26: xor rax, rdx
    rax = t193;

    // 0x141eb6e2d: mov rcx, rax
    rcx = v6679;

    // 0x141eb6e30: sub rcx, r15
    rcx = t194;

    // 0x141eb6e33: sub rcx, r12
    rcx = v6699;

    // 0x141eb6e36: sub rcx, r14
    rcx = v6707;

    // 0x141eb6e39: sub rcx, rsi
    rcx = v6715;

    // 0x141eb6e46: add rax, rcx
    rax = t195;

    // 0x141eb6e49: add rdi, qword ptr [rbp - 0xd8]
    rdi = t196;

    // 0x141eb6e50: add rdi, rsi
    rdi = v6741;

    // 0x141eb6e57: mov r9, r8
    r9 = v6623;

    // 0x141eb6e5a: add rdi, rax
    rdi = v6749;

    // 0x141eb6e64: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3315;

    // 0x141eb6e72: sub rdi, rbx
    rdi = v6782;

    // 0x141eb6e75: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5349;

    // 0x141eb6e79: imul rsi, rdi
    rsi = t197;

    // 0x141eb6e7d: lea rax, [rbx + rsi]
    rax = v6805;

    // 0x141eb6e81: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3380;

    // 0x141eb6e88: sub r15, rax
    r15 = t198;

    // 0x141eb6e8b: imul r15, qword ptr [rbp - 0x50]
    r15 = v6813;

    // 0x141eb6e90: add rsi, r15
    rsi = t199;

    // 0x141eb6e93: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2818;

    // 0x141eb6e9d: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3569;

    // 0x141eb6ea4: mov rdx, r8
    rdx = v6850;

    // 0x141eb6eaa: sub rdi, rsi
    rdi = t200;

    // 0x141eb6ead: sub rdx, rax
    rdx = t201;

    // 0x141eb6eb0: sub rdx, r15
    rdx = t202;

    // 0x141eb6eb3: add r15, rax
    r15 = t203;

    // 0x141eb6eb6: mov r13, r11
    r13 = v6541;

    // 0x141eb6eb9: or r13, qword ptr [rbp - 0x48]
    r13 = v6059;

    // 0x141eb6ec1: or r13, qword ptr [rbp - 0x18]
    r13 = v5738;

    // 0x141eb6ec5: mov rcx, rdi
    rcx = v6861;

    // 0x141eb6ec8: mov rax, rdi
    rax = v6861;

    // 0x141eb6ecb: imul rax, r13
    rax = t204;

    // 0x141eb6ecf: sub rdx, rax
    rdx = t205;

    // 0x141eb6ed2: sub rcx, rax
    rcx = t206;

    // 0x141eb6ed5: add r15, rax
    r15 = t207;

    // 0x141eb6edd: sub rcx, rdx
    rcx = v6936;

    // 0x141eb6ee0: add r15, rdx
    r15 = v6944;

    // 0x141eb6ee3: mov rdx, r9
    rdx = v6761;

    // 0x141eb6eee: add r15, rcx
    r15 = v6964;

    // 0x141eb6ef5: mov al, byte ptr [rbp - 0x98]
    rax = t208;

    // 0x141eb6efb: or al, cl
    rax = t209;

    // 0x141eb6efd: mov r9, rcx
    r9 = v6997;

    // 0x141eb6f0d: or rcx, rdx
    rcx = v7023;

    // 0x141eb6f1a: imul rax, rcx
    rax = v7037;

    // 0x141eb6f1e: mov rsi, rcx
    rsi = v7030;

    // 0x141eb6f32: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v2792;

    // 0x141eb6f41: mov rax, r8
    rax = v6850;

    // 0x141eb6f46: mov r12, qword ptr [rbp - 0x128]
    r12 = v3328;

    // 0x141eb6f54: mov rdi, r8
    rdi = v6850;

    // 0x141eb6f65: imul r8, qword ptr [rbp - 0xd0]
    r8 = t210;

    // 0x141eb6f7c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3275;

    // 0x141eb6f83: imul rcx, rsi
    rcx = v7143;

    // 0x141eb6f87: add rcx, r8
    rcx = t211;

    // 0x141eb6fa4: mov rsi, r12
    rsi = v7085;

    // 0x141eb6fab: mov rcx, rdi
    rcx = v7096;

    // 0x141eb6fe6: or rdx, r9
    rdx = v7305;

    // 0x141eb6fe9: mov rax, rdi
    rax = v7096;

    // 0x141eb702c: mov r8, qword ptr [rbp - 0x118]
    r8 = v4250;

    // 0x141eb7033: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4976;

    // 0x141eb706d: or rdx, rax
    rdx = v7520;

    // 0x141eb7070: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3354;

    // 0x141eb7077: sub rdi, rdx
    rdi = v7534;

    // 0x141eb707a: mov r11, qword ptr [rbp - 0x58]
    r11 = v7030;

    // 0x141eb707e: imul rdi, r11
    rdi = v7536;

    // 0x141eb7082: add rdi, rdx
    rdi = v7546;

    // 0x141eb7085: mov rsi, qword ptr [rbp - 0x148]
    rsi = v2846;

    // 0x141eb708c: or rsi, qword ptr [rbp - 0x98]
    rsi = v7125;

    // 0x141eb7093: or rsi, qword ptr [rbp - 0x18]
    rsi = v5738;

    // 0x141eb7097: or rsi, qword ptr [rbp - 0x20]
    rsi = v7567;

    // 0x141eb70a5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3367;

    // 0x141eb70ad: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4863;

    // 0x141eb70b4: sub rcx, rdx
    rcx = t212;

    // 0x141eb70b7: imul rsi, rcx
    rsi = t213;

    // 0x141eb70bb: sub rax, rdx
    rax = t212;

    // 0x141eb70be: add rdx, rsi
    rdx = t214;

    // 0x141eb70c1: sub rax, rsi
    rax = t215;

    // 0x141eb70c4: sub rcx, rsi
    rcx = t216;

    // 0x141eb70c7: mov r14, qword ptr [rbp - 0x40]
    r14 = v6589;

    // 0x141eb70cf: add rdx, rax
    rdx = v7611;

    // 0x141eb70d2: sub rcx, rax
    rcx = v7627;

    // 0x141eb70d5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6761;

    // 0x141eb70dd: add rcx, rdx
    rcx = v7641;

    // 0x141eb70e0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6154;

    // 0x141eb70ee: mov r8, qword ptr [rbp - 0x138]
    r8 = v3434;

    // 0x141eb70f5: mov rax, qword ptr [rbp - 0xc8]
    rax = v3380;

    // 0x141eb70fc: sub rax, r8
    rax = v7682;

    // 0x141eb70ff: imul rax, r11
    rax = v7684;

    // 0x141eb7103: add rax, r8
    rax = v7692;

    // 0x141eb7106: mov r9, rax
    r9 = v7696;

    // 0x141eb7109: or rsi, r14
    rsi = v7635;

    // 0x141eb710c: mov bl, byte ptr [rbp - 1]
    rbx = t217;

    // 0x141eb710f: mov rax, qword ptr [rbp - 0x90]
    rax = v6997;

    // 0x141eb7129: mov r10, qword ptr [rbp - 0xe8]
    r10 = v6763;

    // 0x141eb7130: lea r10, [rdx + r10 + 0x2da1a]
    r10 = t218;

    // 0x141eb713c: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x141eb714c: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7149;

    // 0x141eb7158: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7066;

    // 0x141eb717f: setne cl
    rcx = t219;

    // 0x141eb7182: or cl, bl
    rcx = t219;

    // 0x141eb7184: and cl, al
    rcx = t219;

    // 0x141eb7189: or rcx, rsi
    rcx = v7847;

    // 0x141eb7196: imul rdi, rcx
    rdi = v7856;

    // 0x141eb71a7: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v3393;

    // 0x141eb71b7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3406;

    // 0x141eb71be: sub rcx, r8
    rcx = v7887;

    // 0x141eb71c1: mov r10, qword ptr [rbp - 0x50]
    r10 = v5647;

    // 0x141eb71c5: or r13, r10
    r13 = t220;

    // 0x141eb71c8: or rsi, r13
    rsi = v7899;

    // 0x141eb71cb: imul rsi, rcx
    rsi = t221;

    // 0x141eb71cf: add rsi, r8
    rsi = v7913;

    // 0x141eb71e7: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t222;

    // 0x141eb71ef: imul rcx, r11
    rcx = v7945;

    // 0x141eb71f3: add rcx, qword ptr [rbp - 0x30]
    rcx = t223;

    // 0x141eb71ff: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3419;

    // 0x141eb7206: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3569;

    // 0x141eb720d: sub rsi, rcx
    rsi = v7972;

    // 0x141eb7210: mov r9, qword ptr [rbp - 0x10]
    r9 = v5349;

    // 0x141eb7214: or r13, r9
    r13 = t224;

    // 0x141eb7217: imul r13, rsi
    r13 = t225;

    // 0x141eb721b: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v6617;

    // 0x141eb7222: sub rdi, rcx
    rdi = v7997;

    // 0x141eb7225: add rcx, r13
    rcx = v7993;

    // 0x141eb7228: sub rdi, r13
    rdi = t226;

    // 0x141eb722b: sub rsi, r13
    rsi = t227;

    // 0x141eb7232: add rcx, rdi
    rcx = v8007;

    // 0x141eb7235: sub rsi, rdi
    rsi = v8023;

    // 0x141eb7238: mov rax, qword ptr [rbp - 0x38]
    rax = v6761;

    // 0x141eb7240: add rsi, rcx
    rsi = v8035;

    // 0x141eb724b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5046;

    // 0x141eb724f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5767;

    // 0x141eb7253: sub rdi, rsi
    rdi = t228;

    // 0x141eb7260: add rcx, rdi
    rcx = t229;

    // 0x141eb7263: mov r11, qword ptr [rbp - 0x18]
    r11 = v5738;

    // 0x141eb7267: imul rcx, r11
    rcx = t230;

    // 0x141eb726b: add rcx, rsi
    rcx = t231;

    // 0x141eb7278: sub rsi, rcx
    rsi = t232;

    // 0x141eb7280: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6236;

    // 0x141eb7284: sub rdi, rcx
    rdi = t233;

    // 0x141eb7287: sub rdi, rsi
    rdi = v8128;

    // 0x141eb728a: mov r8, rdi
    r8 = v8136;

    // 0x141eb7297: add rdi, r8
    rdi = t234;

    // 0x141eb72a2: mov r8, qword ptr [rbp - 0x68]
    r8 = v6679;

    // 0x141eb72a6: sub r8, rcx
    r8 = t235;

    // 0x141eb72a9: sub r8, rsi
    r8 = v8162;

    // 0x141eb72ac: sub r8, rdi
    r8 = v8170;

    // 0x141eb72af: mov rbx, r8
    rbx = v8178;

    // 0x141eb72bc: add r8, rbx
    r8 = t236;

    // 0x141eb72bf: add rcx, qword ptr [rbp - 0xd8]
    rcx = t237;

    // 0x141eb72c6: add rcx, rsi
    rcx = v8198;

    // 0x141eb72c9: add rcx, rdi
    rcx = v8206;

    // 0x141eb72d6: add rsi, rcx
    rsi = t238;

    // 0x141eb72dd: add rsi, r8
    rsi = v8224;

    // 0x141eb72f2: imul rcx, r9
    rcx = t239;

    // 0x141eb7300: imul rsi, r9
    rsi = t240;

    // 0x141eb730e: add rdi, rsi
    rdi = t241;

    // 0x141eb7311: imul rdi, r10
    rdi = v8269;

    // 0x141eb7315: sub rsi, rdi
    rsi = t242;

    // 0x141eb7318: lea r8, [rsi + rdx]
    r8 = t243;

    // 0x141eb731c: imul r8, r11
    r8 = t244;

    // 0x141eb7320: sub rsi, r8
    rsi = t245;

    // 0x141eb732d: add r9, rsi
    r9 = t246;

    // 0x141eb7335: sub rsi, r9
    rsi = v8295;

    // 0x141eb7342: add r10, rsi
    r10 = t247;

    // 0x141eb7349: sub rsi, r10
    rsi = v8317;

    // 0x141eb734c: add rsi, rdx
    rsi = t248;

    // 0x141eb7353: add rcx, qword ptr [rbp - 0xe0]
    rcx = t249;

    // 0x141eb735a: add rcx, rdi
    rcx = t250;

    // 0x141eb735d: add rcx, r8
    rcx = t251;

    // 0x141eb7360: add rcx, r9
    rcx = v8375;

    // 0x141eb7363: add rcx, r10
    rcx = v8383;

    // 0x141eb7366: add rcx, rsi
    rcx = v8391;

    // 0x141eb7373: add rdx, rcx
    rdx = t252;

    // 0x141eb7376: add rdx, qword ptr [rbp - 0x28]
    rdx = t253;

    // 0x141eb7381: pop rbp
    rbp = v2057;

    // 0x1404919d1: mov rsp, r12
    rsp = v7748;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6989;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7772;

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
    rsi = v7785;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7550;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7663;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7704;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7872;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7917;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7953;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8057;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404919e1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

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

    // 0x14044abc4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14017a1dd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14017a1ee: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141eb61b1: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141eb61c4: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t338;
    *(uint8_t*)0x7fff001fed96 = t339;
    *(uint8_t*)0x7fff001fed95 = t340;
    *(uint8_t*)0x7fff001fed94 = t341;
    *(uint8_t*)0x7fff001fed93 = t342;
    *(uint8_t*)0x7fff001fed92 = t343;
    *(uint8_t*)0x7fff001fed91 = t344;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x141eb61d3: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x141eb61f8: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5e082a80ba00c16d;

    // 0x141eb61fe: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2846;

    // 0x141eb6211: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5e082a80ba00c16e;

    // 0x141eb6214: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x141eb621e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2887;

    // 0x141eb624b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xcc6fa9649e0a0141;

    // 0x141eb6262: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xcc6fa9649e0a0142;

    // 0x141eb6269: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2959;

    // 0x141eb6286: mov r14d, esi
    *(bytes<0>*)<sym> = t345;

    // 0x141eb6289: and r14d, r13d
    *(bytes<0>*)<sym> = t346;

    // 0x141eb628c: lea r8d, [rax + rsi]
    *(bytes<0>*)<sym> = t347;

    // 0x141eb6290: and r8d, r13d
    *(bytes<0>*)<sym> = t348;

    // 0x141eb6296: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t349;
    *(uint8_t*)0x7fff001fedce = t350;
    *(uint8_t*)0x7fff001fedcd = t351;
    *(uint8_t*)0x7fff001fedcc = t352;
    *(uint8_t*)0x7fff001fedcb = t353;
    *(uint8_t*)0x7fff001fedca = t354;
    *(uint8_t*)0x7fff001fedc9 = t355;
    *(uint64_t*)0x7fff001fedc8 = v2978;

    // 0x141eb629e: mov r10d, r15d
    *(bytes<0>*)<sym> = t356;

    // 0x141eb62a1: and r10d, r13d
    *(bytes<0>*)<sym> = t357;

    // 0x141eb62ad: cmp r14d, r8d
    *(bytes<0>*)<sym> = t358;

    // 0x141eb62b3: add r9d, ebx
    *(bytes<0>*)<sym> = t359;

    // 0x141eb62b6: add r15d, r9d
    *(bytes<0>*)<sym> = t360;

    // 0x141eb62cb: add eax, esi
    *(bytes<0>*)<sym> = t361;

    // 0x141eb62cd: and r14d, r13d
    *(bytes<0>*)<sym> = t362;

    // 0x141eb62d3: cmp r10d, r14d
    *(bytes<0>*)<sym> = t363;

    // 0x141eb62dd: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t364;

    // 0x141eb62e8: and r10d, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x141eb62eb: or r10d, r15d
    *(bytes<0>*)<sym> = t366;

    // 0x141eb62ee: add r10d, eax
    *(bytes<0>*)<sym> = t367;

    // 0x141eb6328: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t368;
    *(uint8_t*)0x7fff001fed66 = t369;
    *(uint8_t*)0x7fff001fed65 = t370;
    *(uint8_t*)0x7fff001fed64 = t371;
    *(uint8_t*)0x7fff001fed63 = t372;
    *(uint8_t*)0x7fff001fed62 = t373;
    *(uint8_t*)0x7fff001fed61 = t374;
    *(uint64_t*)0x7fff001fed60 = v3256;

    // 0x141eb6342: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t375;
    *(uint8_t*)0x7fff001fed76 = t376;
    *(uint8_t*)0x7fff001fed75 = t377;
    *(uint8_t*)0x7fff001fed74 = t378;
    *(uint8_t*)0x7fff001fed73 = t379;
    *(uint8_t*)0x7fff001fed72 = t380;
    *(uint8_t*)0x7fff001fed71 = t381;
    *(uint64_t*)0x7fff001fed70 = v3275;

    // 0x141eb6350: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x4d;
    *(uint8_t*)0x7fff001fed5e = 0x7c;
    *(uint8_t*)0x7fff001fed5d = 0xf0;
    *(uint8_t*)0x7fff001fed5c = 0xf5;
    *(uint8_t*)0x7fff001fed5b = 0x2e;
    *(uint8_t*)0x7fff001fed5a = 0x15;
    *(uint8_t*)0x7fff001fed59 = 0x1d;
    *(uint64_t*)0x7fff001fed58 = v3302;

    // 0x141eb635c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t382;
    *(uint8_t*)0x7fff001feda6 = t383;
    *(uint8_t*)0x7fff001feda5 = t384;
    *(uint8_t*)0x7fff001feda4 = t385;
    *(uint8_t*)0x7fff001feda3 = t386;
    *(uint8_t*)0x7fff001feda2 = t387;
    *(uint8_t*)0x7fff001feda1 = t388;
    *(uint64_t*)0x7fff001feda0 = v3315;

    // 0x141eb6368: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3328;

    // 0x141eb6377: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3341;

    // 0x141eb6386: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t389;
    *(uint8_t*)0x7fff001fed06 = t390;
    *(uint8_t*)0x7fff001fed05 = t391;
    *(uint8_t*)0x7fff001fed04 = t392;
    *(uint8_t*)0x7fff001fed03 = t393;
    *(uint8_t*)0x7fff001fed02 = t394;
    *(uint8_t*)0x7fff001fed01 = t395;
    *(uint64_t*)0x7fff001fed00 = v3354;

    // 0x141eb6395: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3367;

    // 0x141eb63a1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t396;
    *(uint8_t*)0x7fff001fed6e = t397;
    *(uint8_t*)0x7fff001fed6d = t398;
    *(uint8_t*)0x7fff001fed6c = t399;
    *(uint8_t*)0x7fff001fed6b = t400;
    *(uint8_t*)0x7fff001fed6a = t401;
    *(uint8_t*)0x7fff001fed69 = t402;
    *(uint64_t*)0x7fff001fed68 = v3380;

    // 0x141eb63b0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t403;
    *(uint8_t*)0x7fff001fed86 = t404;
    *(uint8_t*)0x7fff001fed85 = t405;
    *(uint8_t*)0x7fff001fed84 = t406;
    *(uint8_t*)0x7fff001fed83 = t407;
    *(uint8_t*)0x7fff001fed82 = t408;
    *(uint8_t*)0x7fff001fed81 = t409;
    *(uint64_t*)0x7fff001fed80 = v3393;

    // 0x141eb63bf: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t410;
    *(uint8_t*)0x7fff001fed7e = t411;
    *(uint8_t*)0x7fff001fed7d = t412;
    *(uint8_t*)0x7fff001fed7c = t413;
    *(uint8_t*)0x7fff001fed7b = t414;
    *(uint8_t*)0x7fff001fed7a = t415;
    *(uint8_t*)0x7fff001fed79 = t416;
    *(uint64_t*)0x7fff001fed78 = v3406;

    // 0x141eb63ce: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t417;
    *(uint8_t*)0x7fff001fecf6 = t418;
    *(uint8_t*)0x7fff001fecf5 = t419;
    *(uint8_t*)0x7fff001fecf4 = t420;
    *(uint8_t*)0x7fff001fecf3 = t421;
    *(uint8_t*)0x7fff001fecf2 = t422;
    *(uint8_t*)0x7fff001fecf1 = t423;
    *(uint64_t*)0x7fff001fecf0 = v3419;

    // 0x141eb63e3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3434;

    // 0x141eb64bf: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3569;

    // 0x141eb64f5: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3665;

    // 0x141eb656b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eb6583: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3891;

    // 0x141eb65cf: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4014;

    // 0x141eb6626: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xe67c77b3d464e485;

    // 0x141eb6629: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141eb6639: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xe67c77b3d464e486;

    // 0x141eb6640: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4130;

    // 0x141eb6687: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x4e;
    *(uint8_t*)0x7fff001fed1e = 0x31;
    *(uint8_t*)0x7fff001fed1d = 0x11;
    *(uint8_t*)0x7fff001fed1c = 0xf3;
    *(uint8_t*)0x7fff001fed1b = 0x24;
    *(uint8_t*)0x7fff001fed1a = 0x29;
    *(uint8_t*)0x7fff001fed19 = 0x92;
    *(uint64_t*)0x7fff001fed18 = v4250;

    // 0x141eb66aa: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x141eb66cf: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4340;

    // 0x141eb6705: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4403;

    // 0x141eb671d: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t424;
    *(uint8_t*)0x7fff001fee26 = t425;
    *(uint8_t*)0x7fff001fee25 = t426;
    *(uint8_t*)0x7fff001fee24 = t427;
    *(uint8_t*)0x7fff001fee23 = t428;
    *(uint8_t*)0x7fff001fee22 = t429;
    *(uint8_t*)0x7fff001fee21 = t430;
    *(uint64_t*)0x7fff001fee20 = v4430;

    // 0x141eb6730: mov ecx, eax
    *(bytes<0>*)<sym> = t431;

    // 0x141eb6732: and ecx, edx
    *(bytes<0>*)<sym> = t432;

    // 0x141eb6746: mov ebx, r13d
    *(bytes<0>*)<sym> = t433;

    // 0x141eb6751: shr eax, 0x15
    *(bytes<0>*)<sym> = t434;

    // 0x141eb6769: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4539;

    // 0x141eb677d: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t435;
    *(uint8_t*)0x7fff001fedd6 = t436;
    *(uint8_t*)0x7fff001fedd5 = t437;
    *(uint8_t*)0x7fff001fedd4 = t438;
    *(uint8_t*)0x7fff001fedd3 = t439;
    *(uint8_t*)0x7fff001fedd2 = t440;
    *(uint8_t*)0x7fff001fedd1 = t441;
    *(uint64_t*)0x7fff001fedd0 = v4561;

    // 0x141eb6781: and qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t442;
    *(uint8_t*)0x7fff001fee26 = t443;
    *(uint8_t*)0x7fff001fee25 = t444;
    *(uint8_t*)0x7fff001fee24 = t445;
    *(uint8_t*)0x7fff001fee23 = t446;
    *(uint8_t*)0x7fff001fee22 = t447;
    *(uint8_t*)0x7fff001fee21 = t448;
    *(uint64_t*)0x7fff001fee20 = t42;

    // 0x141eb6789: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t449;
    *(uint8_t*)0x7fff001fedc6 = t450;
    *(uint8_t*)0x7fff001fedc5 = t451;
    *(uint8_t*)0x7fff001fedc4 = t452;
    *(uint8_t*)0x7fff001fedc3 = t453;
    *(uint8_t*)0x7fff001fedc2 = t454;
    *(uint8_t*)0x7fff001fedc1 = t455;
    *(uint64_t*)0x7fff001fedc0 = v4595;

    // 0x141eb67b0: cmp qword ptr [rbp - 0x88], rsi
    *(bytes<0>*)<sym> = v4340;

    // 0x141eb67d1: cmp rdi, rsi
    *(bytes<0>*)<sym> = v4421;

    // 0x141eb67f8: cmp rax, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t456;

    // 0x141eb67fc: adc r10d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t457;

    // 0x141eb6810: cmp rax, r14
    *(bytes<0>*)<sym> = t458;

    // 0x141eb6813: sbb r10d, edi
    *(bytes<0>*)<sym> = t459;

    // 0x141eb681d: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t460;
    *(uint8_t*)0x7fff001fedae = t461;
    *(uint8_t*)0x7fff001fedad = t462;
    *(uint8_t*)0x7fff001fedac = t463;
    *(uint8_t*)0x7fff001fedab = t464;
    *(uint8_t*)0x7fff001fedaa = t465;
    *(uint8_t*)0x7fff001feda9 = t466;
    *(uint64_t*)0x7fff001feda8 = v4863;

    // 0x141eb6886: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t467;
    *(uint8_t*)0x7fff001fedbe = t468;
    *(uint8_t*)0x7fff001fedbd = t469;
    *(uint8_t*)0x7fff001fedbc = t470;
    *(uint8_t*)0x7fff001fedbb = t471;
    *(uint8_t*)0x7fff001fedba = t472;
    *(uint8_t*)0x7fff001fedb9 = t473;
    *(uint64_t*)0x7fff001fedb8 = v4976;

    // 0x141eb68c1: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xcc;
    *(uint8_t*)0x7fff001fedb6 = 0x34;
    *(uint8_t*)0x7fff001fedb5 = 0xb8;
    *(uint8_t*)0x7fff001fedb4 = 0x3e;
    *(uint8_t*)0x7fff001fedb3 = 0x88;
    *(uint8_t*)0x7fff001fedb2 = 0xce;
    *(uint8_t*)0x7fff001fedb1 = 0x9;
    *(uint64_t*)0x7fff001fedb0 = v5046;

    // 0x141eb69c4: and eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t474;

    // 0x141eb69ca: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t479;
    *(uint8_t*)0x7fff001fee22 = t480;
    *(uint8_t*)0x7fff001fee21 = t481;
    *(uint64_t*)0x7fff001fee20 = v5349;

    // 0x141eb6ac4: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5647;

    // 0x141eb6b0b: and r9d, r11d
    *(bytes<0>*)<sym> = t482;

    // 0x141eb6b0e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t483;
    *(uint8_t*)0x7fff001fee1e = t484;
    *(uint8_t*)0x7fff001fee1d = t485;
    *(uint8_t*)0x7fff001fee1c = t486;
    *(uint8_t*)0x7fff001fee1b = t487;
    *(uint8_t*)0x7fff001fee1a = t488;
    *(uint8_t*)0x7fff001fee19 = t489;
    *(uint64_t*)0x7fff001fee18 = v5738;

    // 0x141eb6b1c: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t490;
    *(uint8_t*)0x7fff001fedc6 = t491;
    *(uint8_t*)0x7fff001fedc5 = t492;
    *(uint8_t*)0x7fff001fedc4 = t493;
    *(uint8_t*)0x7fff001fedc3 = t494;
    *(uint8_t*)0x7fff001fedc2 = t495;
    *(uint8_t*)0x7fff001fedc1 = t496;
    *(uint64_t*)0x7fff001fedc0 = v5767;

    // 0x141eb6bd1: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x7e;
    *(uint8_t*)0x7fff001fed2e = 0xa0;
    *(uint8_t*)0x7fff001fed2d = 0x7a;
    *(uint8_t*)0x7fff001fed2c = 0x9c;
    *(uint8_t*)0x7fff001fed2b = 0x82;
    *(uint8_t*)0x7fff001fed2a = 0xfd;
    *(uint8_t*)0x7fff001fed29 = 0x9e;
    *(uint64_t*)0x7fff001fed28 = v5978;

    // 0x141eb6bef: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x1c;
    *(uint8_t*)0x7fff001fed26 = 0x5f;
    *(uint8_t*)0x7fff001fed25 = 0xc0;
    *(uint8_t*)0x7fff001fed24 = 0xbd;
    *(uint8_t*)0x7fff001fed23 = 0x67;
    *(uint8_t*)0x7fff001fed22 = 0xd9;
    *(uint8_t*)0x7fff001fed21 = 0xd8;
    *(uint64_t*)0x7fff001fed20 = v6018;

    // 0x141eb6c13: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6059;

    // 0x141eb6c63: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xe1;
    *(uint8_t*)0x7fff001fed36 = 0xe3;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0x2a;
    *(uint8_t*)0x7fff001fed33 = 0xb6;
    *(uint8_t*)0x7fff001fed32 = 0x3a;
    *(uint8_t*)0x7fff001fed31 = 0x60;
    *(uint64_t*)0x7fff001fed30 = v6154;

    // 0x141eb6ca7: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0xb1;
    *(uint8_t*)0x7fff001fedd6 = 0x7;
    *(uint8_t*)0x7fff001fedd5 = 0xb8;
    *(uint8_t*)0x7fff001fedd4 = 0x5f;
    *(uint8_t*)0x7fff001fedd3 = 0xd;
    *(uint8_t*)0x7fff001fedd2 = 0x67;
    *(uint8_t*)0x7fff001fedd1 = 0x2f;
    *(uint64_t*)0x7fff001fedd0 = v6236;

    // 0x141eb6da7: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6185;

    // 0x141eb6dd3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6589;

    // 0x141eb6e29: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t497;
    *(uint8_t*)0x7fff001fedce = t498;
    *(uint8_t*)0x7fff001fedcd = t499;
    *(uint8_t*)0x7fff001fedcc = t500;
    *(uint8_t*)0x7fff001fedcb = t501;
    *(uint8_t*)0x7fff001fedca = t502;
    *(uint8_t*)0x7fff001fedc9 = t503;
    *(uint64_t*)0x7fff001fedc8 = v6679;

    // 0x141eb6e5d: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t504;
    *(uint8_t*)0x7fff001fed4e = t505;
    *(uint8_t*)0x7fff001fed4d = t506;
    *(uint8_t*)0x7fff001fed4c = t507;
    *(uint8_t*)0x7fff001fed4b = t508;
    *(uint8_t*)0x7fff001fed4a = t509;
    *(uint8_t*)0x7fff001fed49 = t510;
    *(uint64_t*)0x7fff001fed48 = v6763;

    // 0x141eb6e6b: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6617;

    // 0x141eb6ebd: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6895;

    // 0x141eb6ee6: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6761;

    // 0x141eb6f00: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6997;

    // 0x141eb6f21: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7030;

    // 0x141eb6f3a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t511;
    *(uint8_t*)0x7fff001fed96 = t512;
    *(uint8_t*)0x7fff001fed95 = t513;
    *(uint8_t*)0x7fff001fed94 = t514;
    *(uint8_t*)0x7fff001fed93 = t515;
    *(uint8_t*)0x7fff001fed92 = t516;
    *(uint8_t*)0x7fff001fed91 = t517;
    *(uint64_t*)0x7fff001fed90 = v7066;

    // 0x141eb6f6d: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t518;
    *(uint8_t*)0x7fff001fee06 = t519;
    *(uint8_t*)0x7fff001fee05 = t520;
    *(uint8_t*)0x7fff001fee04 = t521;
    *(uint8_t*)0x7fff001fee03 = t522;
    *(uint8_t*)0x7fff001fee02 = t523;
    *(uint8_t*)0x7fff001fee01 = t524;
    *(uint64_t*)0x7fff001fee00 = v7110;

    // 0x141eb6f75: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7125;

    // 0x141eb6f8a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t525;
    *(uint8_t*)0x7fff001fed76 = t526;
    *(uint8_t*)0x7fff001fed75 = t527;
    *(uint8_t*)0x7fff001fed74 = t528;
    *(uint8_t*)0x7fff001fed73 = t529;
    *(uint8_t*)0x7fff001fed72 = t530;
    *(uint8_t*)0x7fff001fed71 = t531;
    *(uint64_t*)0x7fff001fed70 = v7149;

    // 0x141eb6fc1: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141eb6fca: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141eb6ffc: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xffc00000;

    // 0x141eb7009: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x141eb701b: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0xffc00000;

    // 0x141eb7037: mov qword ptr [rdi + r8], rbx
    *(uint8_t*)0x7fff001ff00f = t532;
    *(uint8_t*)0x7fff001ff00e = t533;
    *(uint8_t*)0x7fff001ff00d = t534;
    *(uint8_t*)0x7fff001ff00c = t535;
    *(uint8_t*)0x7fff001ff00b = t536;
    *(uint8_t*)0x7fff001ff00a = t537;
    *(uint8_t*)0x7fff001ff009 = t538;
    *(uint64_t*)0x7fff001ff008 = v7420;

    // 0x141eb7042: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x141eb7138: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t539;
    *(uint8_t*)0x7fff001fee0e = t540;
    *(uint8_t*)0x7fff001fee0d = t541;
    *(uint8_t*)0x7fff001fee0c = t542;
    *(uint8_t*)0x7fff001fee0b = t543;
    *(uint8_t*)0x7fff001fee0a = t544;
    *(uint8_t*)0x7fff001fee09 = t545;
    *(uint64_t*)0x7fff001fee08 = v7735;

    // 0x141eb7143: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t539;
    *(uint8_t*)0x7fff001fee46 = t540;
    *(uint8_t*)0x7fff001fee45 = t541;
    *(uint8_t*)0x7fff001fee44 = t542;
    *(uint8_t*)0x7fff001fee43 = t543;
    *(uint8_t*)0x7fff001fee42 = t544;
    *(uint8_t*)0x7fff001fee41 = t545;
    *(uint64_t*)0x7fff001fee40 = v7735;

    // 0x141eb7147: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t546;
    *(uint8_t*)0x7fff001fee4e = t547;
    *(uint8_t*)0x7fff001fee4d = t548;
    *(uint8_t*)0x7fff001fee4c = t549;
    *(uint8_t*)0x7fff001fee4b = t550;
    *(uint8_t*)0x7fff001fee4a = t551;
    *(uint8_t*)0x7fff001fee49 = t552;
    *(uint64_t*)0x7fff001fee48 = v6989;

    // 0x141eb7153: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t553;
    *(uint8_t*)0x7fff001fee76 = t554;
    *(uint8_t*)0x7fff001fee75 = t555;
    *(uint8_t*)0x7fff001fee74 = t556;
    *(uint8_t*)0x7fff001fee73 = t557;
    *(uint8_t*)0x7fff001fee72 = t558;
    *(uint8_t*)0x7fff001fee71 = t559;
    *(uint64_t*)0x7fff001fee70 = v7772;

    // 0x141eb715f: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t560;
    *(uint8_t*)0x7fff001feece = t561;
    *(uint8_t*)0x7fff001feecd = t562;
    *(uint8_t*)0x7fff001feecc = t563;
    *(uint8_t*)0x7fff001feecb = t564;
    *(uint8_t*)0x7fff001feeca = t565;
    *(uint8_t*)0x7fff001feec9 = t566;
    *(uint64_t*)0x7fff001feec8 = v7785;

    // 0x141eb7167: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t567;
    *(uint8_t*)0x7fff001fef2e = t568;
    *(uint8_t*)0x7fff001fef2d = t569;
    *(uint8_t*)0x7fff001fef2c = t570;
    *(uint8_t*)0x7fff001fef2b = t571;
    *(uint8_t*)0x7fff001fef2a = t572;
    *(uint8_t*)0x7fff001fef29 = t573;
    *(uint64_t*)0x7fff001fef28 = v7550;

    // 0x141eb716f: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t574;
    *(uint8_t*)0x7fff001fef36 = t575;
    *(uint8_t*)0x7fff001fef35 = t576;
    *(uint8_t*)0x7fff001fef34 = t577;
    *(uint8_t*)0x7fff001fef33 = t578;
    *(uint8_t*)0x7fff001fef32 = t579;
    *(uint8_t*)0x7fff001fef31 = t580;
    *(uint64_t*)0x7fff001fef30 = v7663;

    // 0x141eb7177: mov qword ptr [r12 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t581;
    *(uint8_t*)0x7fff001fef46 = t582;
    *(uint8_t*)0x7fff001fef45 = t583;
    *(uint8_t*)0x7fff001fef44 = t584;
    *(uint8_t*)0x7fff001fef43 = t585;
    *(uint8_t*)0x7fff001fef42 = t586;
    *(uint8_t*)0x7fff001fef41 = t587;
    *(uint64_t*)0x7fff001fef40 = v7704;

    // 0x141eb71af: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t588;
    *(uint8_t*)0x7fff001fef66 = t589;
    *(uint8_t*)0x7fff001fef65 = t590;
    *(uint8_t*)0x7fff001fef64 = t591;
    *(uint8_t*)0x7fff001fef63 = t592;
    *(uint8_t*)0x7fff001fef62 = t593;
    *(uint8_t*)0x7fff001fef61 = t594;
    *(uint64_t*)0x7fff001fef60 = v7872;

    // 0x141eb71d2: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t595;
    *(uint8_t*)0x7fff001fef96 = t596;
    *(uint8_t*)0x7fff001fef95 = t597;
    *(uint8_t*)0x7fff001fef94 = t598;
    *(uint8_t*)0x7fff001fef93 = t599;
    *(uint8_t*)0x7fff001fef92 = t600;
    *(uint8_t*)0x7fff001fef91 = t601;
    *(uint64_t*)0x7fff001fef90 = v7917;

    // 0x141eb71f7: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t602;
    *(uint8_t*)0x7fff001fef9e = t603;
    *(uint8_t*)0x7fff001fef9d = t604;
    *(uint8_t*)0x7fff001fef9c = t605;
    *(uint8_t*)0x7fff001fef9b = t606;
    *(uint8_t*)0x7fff001fef9a = t607;
    *(uint8_t*)0x7fff001fef99 = t608;
    *(uint64_t*)0x7fff001fef98 = v7953;

    // 0x141eb7243: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t609;
    *(uint8_t*)0x7fff001fefb6 = t610;
    *(uint8_t*)0x7fff001fefb5 = t611;
    *(uint8_t*)0x7fff001fefb4 = t612;
    *(uint8_t*)0x7fff001fefb3 = t613;
    *(uint8_t*)0x7fff001fefb2 = t614;
    *(uint8_t*)0x7fff001fefb1 = t615;
    *(uint64_t*)0x7fff001fefb0 = v8057;

    // 0x141eb72e0: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t616;
    *(uint8_t*)0x7fff001fefde = t617;
    *(uint8_t*)0x7fff001fefdd = t618;
    *(uint8_t*)0x7fff001fefdc = t619;
    *(uint8_t*)0x7fff001fefdb = t620;
    *(uint8_t*)0x7fff001fefda = t621;
    *(uint8_t*)0x7fff001fefd9 = t622;
    *(uint64_t*)0x7fff001fefd8 = v8236;

    // 0x1404919d4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x1404919d9;

    // 0x1404919e1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x1404919e5;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;
```
