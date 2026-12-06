# Devirtualized pseudocode — chain driver_14046c6af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046c6af` |
| seed | `0x5cfed849f900e5fa` |
| insns_emulated | `4000` |
| expected_insns | `6398` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf2f3326b645f5d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1417 |
| raw mem_writes | 6383 |
| stmts after lifting | 3040 |
| constant-only writes before fold | 1749 |
| constant-only writes after fold  | 1749 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 1001 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.25 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x12a79bce1fb4ac33
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xf2f3326b645f5d4
```

## CSE common sub-expressions

```
    t1 = (v2919 - v2883)
    t2 = (v2931 - v2889)
    t3 = (v2941 + v2933)
    t4 = (v2953 + v2883)
    t5 = (v3404 - v3397)
    t6 = (v3414 + v3406)
    t7 = (v3397 + v2883)
    t8 = concat(extract<63:8>(v3447), 0x0)
    t9 = (v2923 - v3461)
   t10 = (v3476 + v3468)
   t11 = (v3461 + v2883)
   t12 = (v3559 - v3557)
   t13 = (v3550 + v3561)
   t14 = (v3588 + v3580)
   t15 = (v4044 - v4028)
   t16 = (v4028 + v4034)
   t17 = (v4034 - v2883)
   t18 = (v4106 - v4091)
   t19 = (v4127 + v4119)
   t20 = (v4137 - v4032)
   t21 = (v4139 + v4091)
   t22 = (v4155 + v4147)
   t23 = zext<?>(v4167)
   t24 = (v4129 * v4168)
   t25 = (v4157 + v4175)
   t26 = (v4213 + v2883)
   t27 = (v4280 + v2883)
   t28 = (v4282 + v4273)
   t29 = (v4311 + v4098)
   t30 = (v4330 * v4168)
   t31 = (v4332 + v4234)
   t32 = (v4338 + v4336)
   t33 = (v4354 - v4356)
   t34 = (v4372 - v4368)
   t35 = (v4346 - v4368)
   t36 = (v4368 + v4356)
   t37 = (v4468 + v4336)
   t38 = (v4485 + v4477)
   t39 = (v4499 - v4495)
   t40 = (v4495 + v4356)
   t41 = (v4525 + v4475)
   t42 = (v4551 + v4543)
   t43 = (v4594 * v4168)
   t44 = (v4625 + v4602)
   t45 = (v4645 - v4641)
   t46 = (v4633 - v4641)
   t47 = (v4641 + v4356)
   t48 = (v4685 + v4677)
   t49 = (v5030 + v5037)
   t50 = (v5047 + v5039)
   t51 = (v5063 - v5059)
   t52 = (v5059 + v5073)
   t53 = (v5152 * v5160)
   t54 = (v5166 + v5162)
   t55 = (v5174 - v5182)
   t56 = (v5245 + v5237)
   t57 = (v5268 + v5037)
   t58 = (v5283 + v5275)
   t59 = (v5304 - v5295)
   t60 = (v5314 + v5306)
   t61 = (v5316 * v5160)
   t62 = (v5295 + v5037)
   t63 = (v5330 + v5326)
   t64 = (v5352 - v5348)
   t65 = (v5340 - v5348)
   t66 = (v5348 + v5073)
   t67 = (v5409 + v5401)
   t68 = (v5421 + v5338)
   t69 = (v5436 + v5428)
   t70 = (v5455 - v5448)
   t71 = (v5465 + v5457)
   t72 = (v5448 + v5338)
   t73 = (v5467 * v5324)
   t74 = (v5475 + v5483)
   t75 = (v5499 - v5495)
   t76 = (v5487 - v5495)
   t77 = (v5495 + v5073)
   t78 = (v5556 + v5548)
   t79 = (v5577 * v5324)
   t80 = (v5601 + v5585)
   t81 = (v5609 - v5617)
   t82 = (v6284 ^ v6280)
   t83 = (v6286 * v6280)
   t84 = (v6297 >> 0x3c)
   t85 = (v6323 >> 0x1c)
   t86 = zext<?>(v6334)
   t87 = (v6327 >> (zext<64>(extract<7:0>(v6299)) & 0x3f))
   t88 = (v6337 ^ v6293)
   t89 = (v6344 * v6280)
   t90 = (v6357 ^ v6355)
   t91 = (v6359 * v6355)
   t92 = (v6370 >> 0x3c)
   t93 = (v6379 >> 0x1c)
   t94 = zext<?>(v6390)
   t95 = (v6383 >> (zext<64>(extract<7:0>(v6372)) & 0x3f))
   t96 = (v6393 ^ v6366)
   t97 = (v6400 * v6355)
   t98 = (v6351 ^ v6407)
   t99 = concat(0x0, ((v6475 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v6479)
  t101 = (v6491 ^ v6489)
  t102 = (v6495 * v6489)
  t103 = (v6506 >> 0x3c)
  t104 = (v6515 >> 0x1c)
  t105 = zext<?>(v6526)
  t106 = (v6519 >> (zext<64>(extract<7:0>(v6508)) & 0x3f))
  t107 = (v6529 ^ v6502)
  t108 = (v6536 * v6489)
  t109 = (v6543 ^ v6407)
  t110 = concat(0x0, ((v6578 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v6582)
  t112 = (v6594 ^ v6592)
  t113 = (v6596 * v6592)
  t114 = (v6607 >> 0x3c)
  t115 = (v6616 >> 0x1c)
  t116 = zext<?>(v6627)
  t117 = (v6620 >> (zext<64>(extract<7:0>(v6609)) & 0x3f))
  t118 = (v6630 ^ v6603)
  t119 = (v6637 * v6592)
  t120 = (v6644 ^ v6407)
  t121 = concat(0x0, ((v6663 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v6678)
  t123 = (v6690 ^ v6688)
  t124 = (v6692 * v6688)
  t125 = (v6703 >> 0x3c)
  t126 = (v6712 >> 0x1c)
  t127 = zext<?>(v6723)
  t128 = (v6716 >> (zext<64>(extract<7:0>(v6705)) & 0x3f))
  t129 = (v6726 ^ v6699)
  t130 = (v6753 * v6688)
  t131 = (v6760 ^ v6407)
  t132 = (v6790 - v6782)
  t133 = (v6800 + v6792)
  t134 = (v7300 ^ v7296)
  t135 = (v7302 * v7296)
  t136 = (v7313 >> 0x3c)
  t137 = (v7339 >> 0x34)
  t138 = zext<?>(v7350)
  t139 = (v7343 >> (zext<64>(extract<7:0>(v7315)) & 0x3f))
  t140 = (v7353 ^ v7309)
  t141 = (v7378 * v7296)
  t142 = (v7391 ^ v7389)
  t143 = (v7393 * v7389)
  t144 = (v7404 >> 0x3c)
  t145 = (v7413 >> 0x34)
  t146 = zext<?>(v7424)
  t147 = (v7417 >> (zext<64>(extract<7:0>(v7406)) & 0x3f))
  t148 = (v7427 ^ v7400)
  t149 = (v7434 * v7389)
  t150 = concat(extract<63:8>(v7445), 0x0)
  t151 = (v7385 ^ v7441)
  t152 = concat(0x0, ((v7495 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v7499)
  t154 = (v7511 ^ v7509)
  t155 = (v7515 * v7509)
  t156 = (v7526 >> 0x3c)
  t157 = (v7535 >> 0x34)
  t158 = zext<?>(v7546)
  t159 = (v7539 >> (zext<64>(extract<7:0>(v7528)) & 0x3f))
  t160 = (v7549 ^ v7522)
  t161 = (v7573 * v7509)
  t162 = (v7580 ^ v7441)
  t163 = concat(0x0, ((v7613 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v7651)
  t165 = (v7663 ^ v7661)
  t166 = (v7665 * v7661)
  t167 = (v7676 >> 0x3c)
  t168 = (v7685 >> 0x34)
  t169 = zext<?>(v7696)
  t170 = (v7689 >> (zext<64>(extract<7:0>(v7678)) & 0x3f))
  t171 = (v7699 ^ v7672)
  t172 = (v7723 * v7661)
  t173 = (v7730 ^ v7441)
  t174 = concat(0x0, ((v7749 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v7764)
  t176 = (v7513 ^ v7774)
  t177 = (v7776 * v7774)
  t178 = (v7787 >> 0x3c)
  t179 = (v7796 >> 0x34)
  t180 = zext<?>(v7807)
  t181 = (v7800 >> (zext<64>(extract<7:0>(v7789)) & 0x3f))
  t182 = (v7810 ^ v7783)
  t183 = (v7824 * v7774)
  t184 = (v7831 ^ v7441)
  t185 = (v7853 - v7250)
  t186 = (v7879 + v7871)
  t187 = (v7961 >> 0x14)
  t188 = (v7970 * v7972)
  t189 = (v7980 * v7978)
  t190 = (v7963 + v7984)
  t191 = (v8098 * v7982)
  t192 = (v7984 - v7998)
  t193 = (v8090 + v8109)
  t194 = (v8105 - v7998)
  t195 = (v7998 + v7974)
  t196 = (v8555 - v8557)
  t197 = (v8606 + v8557)
  t198 = -(v8629)
  t199 = (v8629 + v8639)
  t200 = (v8686 - v8678)
  t201 = (v8688 + v8647)
  t202 = (v8671 - v8678)
  t203 = -(v8718)
  t204 = (v8758 + v8756)
  t205 = zext<?>(v9100)
  t206 = (v9119 * v9121)
  t207 = (v9129 * v9127)
  t208 = (v9135 * v9121)
  t209 = (v9101 + v9131)
  t210 = (v9159 + v9131)
  t211 = (v9123 + v9186)
  t212 = (v9166 - v9186)
  t213 = (v9178 - v9186)
  t214 = zext<?>(v9295)
  t215 = zext<?>(v9305)
  t216 = zext<?>(v9308)
  t217 = zext<?>(v9422)
  t218 = zext<?>(v9432)
  t219 = zext<?>(v9435)
  t220 = (v9452 + v7835)
  t221 = zext<?>(v9484)
  t222 = zext<?>(v9487)
  t223 = (v9460 >> 0x20)
  t224 = zext<?>(v9656)
  t225 = (v10004 + v6764)
  t226 = zext<?>(v10027)
  t227 = zext<?>(v10040)
  t228 = (v10012 >> 0x20)
  t229 = (v10450 << 0x28)
  t230 = (v10474 * v10472)
  t231 = (v10480 >> 0x20)
  t232 = (v10489 >> 0x3c)
  t233 = (v10482 >> (zext<64>(extract<7:0>(v10491)) & 0x3f))
  t234 = (v10498 ^ v10476)
  t235 = (v10509 * v10472)
  t236 = (v10516 ^ v10463)
  t237 = (v10538 * v10520)
  t238 = (v10544 ^ v10540)
  t239 = (v10505 * v10520)
  t240 = (v10557 ^ v10507)
  t241 = zext<?>(v10568)
  t242 = (v10584 * v10520)
  t243 = (v10590 ^ v10463)
  t244 = (v10592 ^ v10586)
  t245 = (v10606 * v10520)
  t246 = (v10612 - v10608)
  t247 = extract<63:56>(v2048)
  t248 = extract<55:48>(v2048)
  t249 = extract<47:40>(v2048)
  t250 = extract<39:32>(v2048)
  t251 = extract<31:24>(v2048)
  t252 = extract<23:16>(v2048)
  t253 = extract<15:8>(v2048)
  t254 = extract<63:56>(v2050)
  t255 = extract<55:48>(v2050)
  t256 = extract<47:40>(v2050)
  t257 = extract<39:32>(v2050)
  t258 = extract<31:24>(v2050)
  t259 = extract<23:16>(v2050)
  t260 = extract<15:8>(v2050)
  t261 = extract<63:56>(v2054)
  t262 = extract<55:48>(v2054)
  t263 = extract<47:40>(v2054)
  t264 = extract<39:32>(v2054)
  t265 = extract<31:24>(v2054)
  t266 = extract<23:16>(v2054)
  t267 = extract<15:8>(v2054)
  t268 = extract<63:56>(v2058)
  t269 = extract<55:48>(v2058)
  t270 = extract<47:40>(v2058)
  t271 = extract<39:32>(v2058)
  t272 = extract<31:24>(v2058)
  t273 = extract<23:16>(v2058)
  t274 = extract<15:8>(v2058)
  t275 = extract<63:56>(v2056)
  t276 = extract<55:48>(v2056)
  t277 = extract<47:40>(v2056)
  t278 = extract<39:32>(v2056)
  t279 = extract<31:24>(v2056)
  t280 = extract<23:16>(v2056)
  t281 = extract<15:8>(v2056)
  t282 = extract<63:56>(v2051)
  t283 = extract<55:48>(v2051)
  t284 = extract<47:40>(v2051)
  t285 = extract<39:32>(v2051)
  t286 = extract<31:24>(v2051)
  t287 = extract<23:16>(v2051)
  t288 = extract<15:8>(v2051)
  t289 = extract<63:56>(v2053)
  t290 = extract<55:48>(v2053)
  t291 = extract<47:40>(v2053)
  t292 = extract<39:32>(v2053)
  t293 = extract<31:24>(v2053)
  t294 = extract<23:16>(v2053)
  t295 = extract<15:8>(v2053)
  t296 = extract<63:56>(v2055)
  t297 = extract<55:48>(v2055)
  t298 = extract<47:40>(v2055)
  t299 = extract<39:32>(v2055)
  t300 = extract<31:24>(v2055)
  t301 = extract<23:16>(v2055)
  t302 = extract<15:8>(v2055)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2403)
  t311 = extract<55:48>(v2403)
  t312 = extract<47:40>(v2403)
  t313 = extract<39:32>(v2403)
  t314 = extract<31:24>(v2403)
  t315 = extract<23:16>(v2403)
  t316 = extract<15:8>(v2403)
  t317 = extract<63:56>(v2059)
  t318 = extract<55:48>(v2059)
  t319 = extract<47:40>(v2059)
  t320 = extract<39:32>(v2059)
  t321 = extract<31:24>(v2059)
  t322 = extract<23:16>(v2059)
  t323 = extract<15:8>(v2059)
  t324 = extract<63:56>(v2049)
  t325 = extract<55:48>(v2049)
  t326 = extract<47:40>(v2049)
  t327 = extract<39:32>(v2049)
  t328 = extract<31:24>(v2049)
  t329 = extract<23:16>(v2049)
  t330 = extract<15:8>(v2049)
  t331 = extract<63:56>(v2844)
  t332 = extract<55:48>(v2844)
  t333 = extract<47:40>(v2844)
  t334 = extract<39:32>(v2844)
  t335 = extract<31:24>(v2844)
  t336 = extract<23:16>(v2844)
  t337 = extract<15:8>(v2844)
  t338 = extract<63:56>(v2857)
  t339 = extract<55:48>(v2857)
  t340 = extract<47:40>(v2857)
  t341 = extract<39:32>(v2857)
  t342 = extract<31:24>(v2857)
  t343 = extract<23:16>(v2857)
  t344 = extract<15:8>(v2857)
  t345 = extract<63:56>(v2972)
  t346 = extract<55:48>(v2972)
  t347 = extract<47:40>(v2972)
  t348 = extract<39:32>(v2972)
  t349 = extract<31:24>(v2972)
  t350 = extract<23:16>(v2972)
  t351 = extract<15:8>(v2972)
  t352 = extract<63:56>(v2989)
  t353 = extract<55:48>(v2989)
  t354 = extract<47:40>(v2989)
  t355 = extract<39:32>(v2989)
  t356 = extract<31:24>(v2989)
  t357 = extract<23:16>(v2989)
  t358 = extract<15:8>(v2989)
  t359 = extract<63:56>(v3028)
  t360 = extract<55:48>(v3028)
  t361 = extract<47:40>(v3028)
  t362 = extract<39:32>(v3028)
  t363 = extract<31:24>(v3028)
  t364 = extract<23:16>(v3028)
  t365 = extract<15:8>(v3028)
  t366 = extract<63:56>(v3054)
  t367 = extract<55:48>(v3054)
  t368 = extract<47:40>(v3054)
  t369 = extract<39:32>(v3054)
  t370 = extract<31:24>(v3054)
  t371 = extract<23:16>(v3054)
  t372 = extract<15:8>(v3054)
  t373 = extract<63:56>(v3067)
  t374 = extract<55:48>(v3067)
  t375 = extract<47:40>(v3067)
  t376 = extract<39:32>(v3067)
  t377 = extract<31:24>(v3067)
  t378 = extract<23:16>(v3067)
  t379 = extract<15:8>(v3067)
  t380 = extract<63:56>(v3080)
  t381 = extract<55:48>(v3080)
  t382 = extract<47:40>(v3080)
  t383 = extract<39:32>(v3080)
  t384 = extract<31:24>(v3080)
  t385 = extract<23:16>(v3080)
  t386 = extract<15:8>(v3080)
  t387 = extract<63:56>(v3561)
  t388 = extract<55:48>(v3561)
  t389 = extract<47:40>(v3561)
  t390 = extract<39:32>(v3561)
  t391 = extract<31:24>(v3561)
  t392 = extract<23:16>(v3561)
  t393 = extract<15:8>(v3561)
  t394 = extract<63:56>(v4098)
  t395 = extract<55:48>(v4098)
  t396 = extract<47:40>(v4098)
  t397 = extract<39:32>(v4098)
  t398 = extract<31:24>(v4098)
  t399 = extract<23:16>(v4098)
  t400 = extract<15:8>(v4098)
  t401 = (extract<31:0>(v4165) & 0x1)
  t402 = extract<63:56>(v4168)
  t403 = extract<55:48>(v4168)
  t404 = extract<47:40>(v4168)
  t405 = extract<39:32>(v4168)
  t406 = extract<31:24>(v4167)
  t407 = extract<23:16>(v4167)
  t408 = extract<15:8>(v4167)
  t409 = extract<63:56>(v2883)
  t410 = extract<55:48>(v2883)
  t411 = extract<47:40>(v2883)
  t412 = extract<39:32>(v2883)
  t413 = extract<31:24>(v2883)
  t414 = extract<23:16>(v2883)
  t415 = extract<15:8>(v2883)
  t416 = extract<63:56>(v4232)
  t417 = extract<55:48>(v4232)
  t418 = extract<47:40>(v4232)
  t419 = extract<39:32>(v4232)
  t420 = extract<31:24>(v4232)
  t421 = extract<23:16>(v4232)
  t422 = extract<15:8>(v4232)
  t423 = extract<63:56>(v4290)
  t424 = extract<55:48>(v4290)
  t425 = extract<47:40>(v4290)
  t426 = extract<39:32>(v4290)
  t427 = extract<31:24>(v4290)
  t428 = extract<23:16>(v4290)
  t429 = extract<15:8>(v4290)
  t430 = extract<63:56>(v5247)
  t431 = extract<55:48>(v5247)
  t432 = extract<47:40>(v5247)
  t433 = extract<39:32>(v5247)
  t434 = extract<31:24>(v5247)
  t435 = extract<23:16>(v5247)
  t436 = extract<15:8>(v5247)
  t437 = extract<63:56>(v5382)
  t438 = extract<55:48>(v5382)
  t439 = extract<47:40>(v5382)
  t440 = extract<39:32>(v5382)
  t441 = extract<31:24>(v5382)
  t442 = extract<23:16>(v5382)
  t443 = extract<15:8>(v5382)
  t444 = extract<63:56>(v5529)
  t445 = extract<55:48>(v5529)
  t446 = extract<47:40>(v5529)
  t447 = extract<39:32>(v5529)
  t448 = extract<31:24>(v5529)
  t449 = extract<23:16>(v5529)
  t450 = extract<15:8>(v5529)
  t451 = extract<63:56>(v5558)
  t452 = extract<55:48>(v5558)
  t453 = extract<47:40>(v5558)
  t454 = extract<39:32>(v5558)
  t455 = extract<31:24>(v5558)
  t456 = extract<23:16>(v5558)
  t457 = extract<15:8>(v5558)
  t458 = extract<31:0>(v6299)
  t459 = extract<31:0>(v6372)
  t460 = (v6453 - v6460)
  t461 = extract<31:0>(v6477)
  t462 = ((v6475 == 1) ? 0x1 : 0x0)
  t463 = extract<31:0>(v6508)
  t464 = (v6556 - v6563)
  t465 = extract<31:0>(v6580)
  t466 = extract<31:0>(v6609)
  t467 = (v6648 - v6655)
  t468 = extract<31:0>(v6667)
  t469 = (v6582 & extract<31:0>(v6667))
  t470 = extract<31:0>(v6705)
  t471 = extract<63:56>(v6764)
  t472 = extract<55:48>(v6764)
  t473 = extract<47:40>(v6764)
  t474 = extract<39:32>(v6764)
  t475 = extract<31:24>(v6764)
  t476 = extract<23:16>(v6764)
  t477 = extract<15:8>(v6764)
  t478 = extract<31:0>(v7315)
  t479 = extract<31:0>(v7406)
  t480 = (v7473 - v7480)
  t481 = extract<31:0>(v7497)
  t482 = extract<31:0>(v7528)
  t483 = (v7591 - v7598)
  t484 = extract<31:0>(v7649)
  t485 = extract<31:0>(v7678)
  t486 = (v7734 - v7741)
  t487 = extract<31:0>(v7753)
  t488 = (v7651 & extract<31:0>(v7753))
  t489 = extract<31:0>(v7789)
  t490 = extract<63:56>(v7835)
  t491 = extract<55:48>(v7835)
  t492 = extract<47:40>(v7835)
  t493 = extract<39:32>(v7835)
  t494 = extract<31:24>(v7835)
  t495 = extract<23:16>(v7835)
  t496 = extract<15:8>(v7835)
  t497 = extract<63:56>(v8277)
  t498 = extract<55:48>(v8277)
  t499 = extract<47:40>(v8277)
  t500 = extract<39:32>(v8277)
  t501 = extract<31:24>(v8277)
  t502 = extract<23:16>(v8277)
  t503 = extract<15:8>(v8277)
  t504 = extract<63:56>(v8610)
  t505 = extract<55:48>(v8610)
  t506 = extract<47:40>(v8610)
  t507 = extract<39:32>(v8610)
  t508 = extract<31:24>(v8610)
  t509 = extract<23:16>(v8610)
  t510 = extract<15:8>(v8610)
  t511 = extract<63:56>(v8820)
  t512 = extract<55:48>(v8820)
  t513 = extract<47:40>(v8820)
  t514 = extract<39:32>(v8820)
  t515 = extract<31:24>(v8820)
  t516 = extract<23:16>(v8820)
  t517 = extract<15:8>(v8820)
  t518 = (extract<31:0>(v9098) & 0xfffff)
  t519 = extract<63:56>(v9266)
  t520 = extract<55:48>(v9266)
  t521 = extract<47:40>(v9266)
  t522 = extract<39:32>(v9266)
  t523 = extract<31:24>(v9266)
  t524 = extract<23:16>(v9266)
  t525 = extract<15:8>(v9266)
  t526 = (v9305 & extract<31:0>(v6580))
  t527 = (v9432 & extract<31:0>(v7753))
  t528 = extract<31:0>(v9460)
  t529 = (v9484 - 0x88db23b9)
  t530 = (extract<31:0>(v9649) - 0xa23709bf)
  t531 = (0xbdb1ad3f - extract<31:0>(v10012))
  t532 = extract<31:0>(v10012)
  t533 = extract<31:24>(v10012)
  t534 = extract<23:16>(v10012)
  t535 = extract<15:8>(v10012)
  t536 = extract<31:24>(v10056)
  t537 = extract<23:16>(v10056)
  t538 = extract<15:8>(v10056)
  t539 = extract<7:0>(v10056)
  t540 = extract<31:0>(v10056)
  t541 = extract<63:56>(v10304)
  t542 = extract<55:48>(v10304)
  t543 = extract<47:40>(v10304)
  t544 = extract<39:32>(v10304)
  t545 = extract<31:24>(v10304)
  t546 = extract<23:16>(v10304)
  t547 = extract<15:8>(v10304)
  t548 = extract<63:56>(v10280)
  t549 = extract<55:48>(v10280)
  t550 = extract<47:40>(v10280)
  t551 = extract<39:32>(v10280)
  t552 = extract<31:24>(v10280)
  t553 = extract<23:16>(v10280)
  t554 = extract<15:8>(v10280)
  t555 = extract<63:56>(v10302)
  t556 = extract<55:48>(v10302)
  t557 = extract<47:40>(v10302)
  t558 = extract<39:32>(v10302)
  t559 = extract<31:24>(v10302)
  t560 = extract<23:16>(v10302)
  t561 = extract<15:8>(v10302)
  t562 = extract<63:56>(v10288)
  t563 = extract<55:48>(v10288)
  t564 = extract<47:40>(v10288)
  t565 = extract<39:32>(v10288)
  t566 = extract<31:24>(v10288)
  t567 = extract<23:16>(v10288)
  t568 = extract<15:8>(v10288)
  t569 = extract<63:56>(v10320)
  t570 = extract<55:48>(v10320)
  t571 = extract<47:40>(v10320)
  t572 = extract<39:32>(v10320)
  t573 = extract<31:24>(v10320)
  t574 = extract<23:16>(v10320)
  t575 = extract<15:8>(v10320)
  t576 = extract<63:56>(v10310)
  t577 = extract<55:48>(v10310)
  t578 = extract<47:40>(v10310)
  t579 = extract<39:32>(v10310)
  t580 = extract<31:24>(v10310)
  t581 = extract<23:16>(v10310)
  t582 = extract<15:8>(v10310)
  t583 = extract<63:56>(v10318)
  t584 = extract<55:48>(v10318)
  t585 = extract<47:40>(v10318)
  t586 = extract<39:32>(v10318)
  t587 = extract<31:24>(v10318)
  t588 = extract<23:16>(v10318)
  t589 = extract<15:8>(v10318)
  t590 = extract<31:0>(v10561)
  t591 = extract<7:0>(v10608)
  t592 = (0x2 * extract<7:0>(v10608))
  t593 = (0x3 * extract<7:0>(v10608))
  t594 = (0x4 * extract<7:0>(v10608))
  t595 = (0x5 * extract<7:0>(v10608))
  t596 = (0x6 * extract<7:0>(v10608))
  t597 = (0x7 * extract<7:0>(v10608))
  t598 = (0x8 * extract<7:0>(v10608))
  t599 = (0x9 * extract<7:0>(v10608))
  t600 = (0xa * extract<7:0>(v10608))
  t601 = (0xb * extract<7:0>(v10608))
  t602 = (0xc * extract<7:0>(v10608))
  t603 = (0xd * extract<7:0>(v10608))
  t604 = (0xe * extract<7:0>(v10608))
  t605 = (0xf * extract<7:0>(v10608))
  t606 = (0x10 * extract<7:0>(v10608))
  t607 = (0x11 * extract<7:0>(v10608))
  t608 = (0x12 * extract<7:0>(v10608))
  t609 = (0x13 * extract<7:0>(v10608))
  t610 = (0x14 * extract<7:0>(v10608))
  t611 = (0x15 * extract<7:0>(v10608))
  t612 = (0x16 * extract<7:0>(v10608))
  t613 = (0x17 * extract<7:0>(v10608))
  t614 = (0x18 * extract<7:0>(v10608))
  t615 = (0x19 * extract<7:0>(v10608))
  t616 = (0x1a * extract<7:0>(v10608))
  t617 = (0x1b * extract<7:0>(v10608))
  t618 = (0x1c * extract<7:0>(v10608))
  t619 = (0x1d * extract<7:0>(v10608))
  t620 = (0x1e * extract<7:0>(v10608))
  t621 = (0x1f * extract<7:0>(v10608))
  t622 = (0x20 * extract<7:0>(v10608))
  t623 = (0x21 * extract<7:0>(v10608))
  t624 = (0x22 * extract<7:0>(v10608))
  t625 = (0x23 * extract<7:0>(v10608))
  t626 = (0x24 * extract<7:0>(v10608))
  t627 = (0x25 * extract<7:0>(v10608))
  t628 = (0x26 * extract<7:0>(v10608))
  t629 = (0x27 * extract<7:0>(v10608))
  t630 = (0x28 * extract<7:0>(v10608))
  t631 = (0x29 * extract<7:0>(v10608))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b45791: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bc5c6d: mov rbp, rsp
    rbp = v2809;

    // 0x140bc5c77: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140bc5c82: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140bc5c8e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140bc5ca6: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x140bc5cae: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x140bc5cd5: mov r10, rdx
    r10 = v2913;

    // 0x140bc5cdf: mov rax, rdx
    rax = v2917;

    // 0x140bc5ce2: mov r15, rdx
    r15 = v2917;

    // 0x140bc5ce5: sub rax, r14
    rax = t1;

    // 0x140bc5ce8: mov rdx, rax
    rdx = v2923;

    // 0x140bc5ceb: sub rdx, rcx
    rdx = t2;

    // 0x140bc5cf8: add rsi, rdx
    rsi = t3;

    // 0x140bc5d0c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140bc5d1c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140bc5d2b: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140bc5d37: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140bc5d46: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140bc5d55: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140bc5d64: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140bc5d70: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140bc5d7f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140bc5d8e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x140bc5d9d: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x140bc5dac: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2755;

    // 0x140bc5dbb: lea rcx, [rdx + r14]
    rcx = t4;

    // 0x140bc5dcd: mov rsi, rcx
    rsi = v3134;

    // 0x140bc5ddf: mov r8, rsi
    r8 = v3173;

    // 0x140bc5de6: or rdx, r8
    rdx = v3140;

    // 0x140bc5de9: mov r8, rcx
    r8 = v3134;

    // 0x140bc5e14: or rdx, r9
    rdx = v3246;

    // 0x140bc5e17: mov rsi, r15
    rsi = v2921;

    // 0x140bc5e7a: mov rsi, rax
    rsi = v2923;

    // 0x140bc5e7d: sub rsi, rdx
    rsi = t5;

    // 0x140bc5e8a: add rdi, rsi
    rdi = t6;

    // 0x140bc5e95: add rdx, r14
    rdx = t7;

    // 0x140bc5e98: add rdx, rdi
    rdx = v3439;

    // 0x140bc5ea5: mov dl, byte ptr [rsi + rdx]
    rdx = t8;

    // 0x140bc5eb5: sub rax, rsi
    rax = t9;

    // 0x140bc5ec2: add rdi, rax
    rdi = t10;

    // 0x140bc5ec9: add rsi, r14
    rsi = t11;

    // 0x140bc5ecc: add rsi, rdi
    rsi = v3490;

    // 0x140bc5f02: mov rax, r14
    rax = v2883;

    // 0x140bc5f05: sub rax, rsi
    rax = t12;

    // 0x140bc5f0c: add rcx, rax
    rcx = t13;

    // 0x140bc5f19: add rax, rcx
    rax = t14;

    // 0x140bc5f1c: shr dl, 4
    rdx = t8;

    // 0x140bc5f2d: mov rdi, r11
    rdi = v3605;

    // 0x140bc5f30: xor rdi, rsi
    rdi = v3607;

    // 0x140bc5f37: mov rdx, rdi
    rdx = v3618;

    // 0x140bc5f47: mov r8, rdi
    r8 = v3618;

    // 0x140bc5f57: mov r10, r8
    r10 = v3668;

    // 0x140bc5f64: mov r8, r11
    r8 = v3605;

    // 0x140bc5f67: xor r8, rdi
    r8 = v3677;

    // 0x140bc5f6e: mov rdx, r8
    rdx = v3688;

    // 0x140bc5f75: mov r9, r8
    r9 = v3688;

    // 0x140bc5fba: mov rdi, r11
    rdi = v3605;

    // 0x140bc5fbd: xor rdi, rsi
    rdi = v3772;

    // 0x140bc5fc4: mov rdx, rdi
    rdx = v3794;

    // 0x140bc5fcb: mov r9, rdi
    r9 = v3794;

    // 0x140bc6004: or rcx, r8
    rcx = v3752;

    // 0x140bc6015: xor r11, rdi
    r11 = v3905;

    // 0x140bc601c: mov rdx, r11
    rdx = v3914;

    // 0x140bc6023: mov r9, r11
    r9 = v3914;

    // 0x140bc6068: imul rax, rcx
    rax = v3590;

    // 0x140bc606c: mov rbx, r15
    rbx = v2921;

    // 0x140bc6079: mov rcx, r15
    rcx = v4036;

    // 0x140bc607c: sub rcx, rax
    rcx = t15;

    // 0x140bc607f: add rax, rdi
    rax = t16;

    // 0x140bc6082: mov r11, qword ptr [rbp - 0x68]
    r11 = v2915;

    // 0x140bc60af: sub rdi, r14
    rdi = t17;

    // 0x140bc60b2: mov rcx, rdi
    rcx = v4098;

    // 0x140bc60bc: sub rcx, rax
    rcx = t18;

    // 0x140bc60c9: add rdx, rcx
    rdx = t19;

    // 0x140bc60cc: mov rcx, r14
    rcx = v2883;

    // 0x140bc60cf: sub rcx, rbx
    rcx = t20;

    // 0x140bc60d2: add rcx, rax
    rcx = t21;

    // 0x140bc60df: add rsi, rcx
    rsi = t22;

    // 0x140bc60e2: mov r12, qword ptr [rbp - 0x20]
    r12 = v3054;

    // 0x140bc60e6: and r12d, 1
    r12 = t23;

    // 0x140bc60ea: imul rdx, r12
    rdx = t24;

    // 0x140bc60f2: add rsi, rdx
    rsi = t25;

    // 0x140bc611a: lea rcx, [rdx + r14]
    rcx = t26;

    // 0x140bc611e: mov r9, rdx
    r9 = v4213;

    // 0x140bc612c: mov rsi, rcx
    rsi = v4232;

    // 0x140bc614a: add rdx, r14
    rdx = t27;

    // 0x140bc614d: add rdx, rcx
    rdx = t28;

    // 0x140bc616b: lea rax, [rcx + rdi]
    rax = t29;

    // 0x140bc616f: imul rax, r12
    rax = t30;

    // 0x140bc6173: mov r14, qword ptr [rbp - 8]
    r14 = v3561;

    // 0x140bc6177: add rax, r9
    rax = t31;

    // 0x140bc617a: add rax, r14
    rax = t32;

    // 0x140bc617d: mov rcx, rdx
    rcx = v4290;

    // 0x140bc6187: sub rcx, r9
    rcx = t33;

    // 0x140bc618a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4010;

    // 0x140bc618e: imul rcx, rbx
    rcx = v4358;

    // 0x140bc6192: mov rdx, r15
    rdx = v4036;

    // 0x140bc6195: sub rdx, rcx
    rdx = t34;

    // 0x140bc6198: sub rax, rcx
    rax = t35;

    // 0x140bc619b: add rcx, r9
    rcx = t36;

    // 0x140bc61a2: add rcx, rdx
    rcx = v4390;

    // 0x140bc61a5: sub rax, rdx
    rax = v4382;

    // 0x140bc61ac: mov rdx, rsi
    rdx = v4258;

    // 0x140bc61af: sub rdx, r10
    rdx = v4422;

    // 0x140bc61ba: add rdx, r10
    rdx = v4068;

    // 0x140bc61ce: mov rdx, r14
    rdx = v4336;

    // 0x140bc61d1: add rax, r14
    rax = t37;

    // 0x140bc61de: add rcx, rax
    rcx = t38;

    // 0x140bc61e1: imul rcx, rbx
    rcx = v4487;

    // 0x140bc61e5: mov rax, r15
    rax = v4036;

    // 0x140bc61e8: sub rax, rcx
    rax = t39;

    // 0x140bc61eb: add rcx, r9
    rcx = t40;

    // 0x140bc6207: add rcx, rdx
    rcx = t41;

    // 0x140bc6214: add rax, rcx
    rax = t42;

    // 0x140bc6224: mov r12, r9
    r12 = v4356;

    // 0x140bc6227: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3002;

    // 0x140bc622e: mov rdx, r12
    rdx = v4574;

    // 0x140bc6241: imul rsi, qword ptr [rbp - 0x38]
    rsi = t43;

    // 0x140bc6250: add rcx, rsi
    rcx = t44;

    // 0x140bc6253: imul rax, rbx
    rax = v4553;

    // 0x140bc6257: mov rdx, r15
    rdx = v4036;

    // 0x140bc625a: sub rdx, rax
    rdx = t45;

    // 0x140bc625d: sub rcx, rax
    rcx = t46;

    // 0x140bc6260: lea rbx, [rax + r9]
    rbx = t47;

    // 0x140bc6268: add rbx, rdx
    rbx = v4663;

    // 0x140bc626b: sub rcx, rdx
    rcx = v4655;

    // 0x140bc6278: add r9, rcx
    r9 = t48;

    // 0x140bc628f: mov r8, r10
    r8 = v4068;

    // 0x140bc62a0: mov r13, r14
    r13 = v4521;

    // 0x140bc62c2: or rax, r8
    rax = v4799;

    // 0x140bc62c5: mov rcx, r14
    rcx = v4521;

    // 0x140bc62ff: or rax, rsi
    rax = v4901;

    // 0x140bc6302: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2870;

    // 0x140bc6309: mov rcx, rsi
    rcx = v4915;

    // 0x140bc632d: or rdx, rcx
    rdx = v4968;

    // 0x140bc6337: mov rcx, rdx
    rcx = v4975;

    // 0x140bc633a: sub rcx, rax
    rcx = v4993;

    // 0x140bc6342: add rcx, rax
    rcx = v4908;

    // 0x140bc6353: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2885;

    // 0x140bc635a: mov r13, qword ptr [rbp - 8]
    r13 = v3561;

    // 0x140bc635e: add rax, r13
    rax = t49;

    // 0x140bc636b: add rcx, rax
    rcx = t50;

    // 0x140bc636e: mov r10, qword ptr [rbp - 0x10]
    r10 = v4010;

    // 0x140bc6372: imul rcx, r10
    rcx = v5049;

    // 0x140bc6376: mov rax, r15
    rax = v4036;

    // 0x140bc6379: sub rax, rcx
    rax = t51;

    // 0x140bc6383: add rcx, r11
    rcx = t52;

    // 0x140bc6386: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2915;

    // 0x140bc63a6: mov r9, qword ptr [rbp - 0x18]
    r9 = v4606;

    // 0x140bc63c7: mov rdx, r12
    rdx = v4574;

    // 0x140bc63da: mov r14, qword ptr [rbp - 0x38]
    r14 = v4168;

    // 0x140bc63de: imul rsi, r14
    rsi = t53;

    // 0x140bc63e5: add rcx, rsi
    rcx = t54;

    // 0x140bc63e8: imul rax, r10
    rax = v5123;

    // 0x140bc63ec: mov rdx, r15
    rdx = v4036;

    // 0x140bc63f2: sub rcx, rax
    rcx = t55;

    // 0x140bc63fc: mov r9, rdi
    r9 = v5083;

    // 0x140bc63ff: add rax, rdx
    rax = v5204;

    // 0x140bc6409: sub rcx, rdx
    rcx = v5196;

    // 0x140bc6416: add rax, rcx
    rax = t56;

    // 0x140bc642a: add rcx, r13
    rcx = t57;

    // 0x140bc6437: add rax, rcx
    rax = t58;

    // 0x140bc6447: mov r8, qword ptr [rbp - 0x90]
    r8 = v4098;

    // 0x140bc644e: mov rdx, r8
    rdx = v5302;

    // 0x140bc6451: sub rdx, rcx
    rdx = t59;

    // 0x140bc645e: add rsi, rdx
    rsi = t60;

    // 0x140bc6461: mov rdi, r14
    rdi = v5160;

    // 0x140bc6464: imul rsi, r14
    rsi = t61;

    // 0x140bc6468: add rcx, r13
    rcx = t62;

    // 0x140bc646b: mov r14, r13
    r14 = v5037;

    // 0x140bc646e: add rcx, rsi
    rcx = t63;

    // 0x140bc6471: imul rax, r10
    rax = v5285;

    // 0x140bc6475: mov rdx, r15
    rdx = v4036;

    // 0x140bc6478: sub rdx, rax
    rdx = t64;

    // 0x140bc647b: sub rcx, rax
    rcx = t65;

    // 0x140bc647e: add rax, r11
    rax = t66;

    // 0x140bc6485: add rax, rdx
    rax = v5370;

    // 0x140bc648c: sub rcx, rdx
    rcx = v5362;

    // 0x140bc6499: add r13, rcx
    r13 = t67;

    // 0x140bc64a9: add rcx, r14
    rcx = t68;

    // 0x140bc64b6: add rax, rcx
    rax = t69;

    // 0x140bc64c6: mov rsi, r8
    rsi = v5302;

    // 0x140bc64c9: sub rsi, rcx
    rsi = t70;

    // 0x140bc64d6: add rdx, rsi
    rdx = t71;

    // 0x140bc64d9: add rcx, r14
    rcx = t72;

    // 0x140bc64dc: imul rdx, rdi
    rdx = t73;

    // 0x140bc64e0: add rcx, rdx
    rcx = t74;

    // 0x140bc64e3: imul rax, r10
    rax = v5438;

    // 0x140bc64e7: mov rdx, r15
    rdx = v4036;

    // 0x140bc64ea: sub rdx, rax
    rdx = t75;

    // 0x140bc64ed: sub rcx, rax
    rcx = t76;

    // 0x140bc64f0: add rax, r11
    rax = t77;

    // 0x140bc64f7: add rax, rdx
    rax = v5517;

    // 0x140bc64fe: sub rcx, rdx
    rcx = v5509;

    // 0x140bc650b: add rax, rcx
    rax = t78;

    // 0x140bc6519: imul r12, rdi
    r12 = t79;

    // 0x140bc651d: mov r14, qword ptr [rbp - 0x18]
    r14 = v4606;

    // 0x140bc6521: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2953;

    // 0x140bc652f: add r14, r12
    r14 = t80;

    // 0x140bc6532: imul rdx, r10
    rdx = v5593;

    // 0x140bc653c: sub r14, rdx
    r14 = t81;

    // 0x140bc6543: add r11, r15
    r11 = v5621;

    // 0x140bc654d: sub r14, r15
    r14 = v5637;

    // 0x140bc656a: mov r12, rbx
    r12 = v5028;

    // 0x140bc6591: mov r9, rdx
    r9 = v5724;

    // 0x140bc659e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3605;

    // 0x140bc65a5: xor rcx, rsi
    rcx = v5734;

    // 0x140bc65ac: mov rdx, rcx
    rdx = v5745;

    // 0x140bc65b3: mov rdi, rcx
    rdi = v5745;

    // 0x140bc65b6: mov r8, rcx
    r8 = v5745;

    // 0x140bc65c6: mov r10, qword ptr [rbp - 0x60]
    r10 = v4087;

    // 0x140bc65ce: add r9, rax
    r9 = v5732;

    // 0x140bc65ed: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4521;

    // 0x140bc65f4: mov r9, rsi
    r9 = v5827;

    // 0x140bc65f7: xor r9, r8
    r9 = v5825;

    // 0x140bc65fe: mov rdx, r9
    rdx = v5838;

    // 0x140bc6605: mov rax, r9
    rax = v5838;

    // 0x140bc6630: mov r8, rsi
    r8 = v5827;

    // 0x140bc6633: xor r8, rdi
    r8 = v5892;

    // 0x140bc663a: mov rdx, r8
    rdx = v5903;

    // 0x140bc6641: mov r9, r8
    r9 = v5903;

    // 0x140bc6655: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5247;

    // 0x140bc6661: mov r11, qword ptr [rbp - 0x100]
    r11 = v5089;

    // 0x140bc6668: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4232;

    // 0x140bc666c: sub rdx, r11
    rdx = v5966;

    // 0x140bc6673: add rdx, r11
    rdx = v5964;

    // 0x140bc6685: mov rdx, qword ptr [rbp - 8]
    rdx = v5558;

    // 0x140bc66bf: mov r9, rsi
    r9 = v5827;

    // 0x140bc66c2: xor r9, r8
    r9 = v6082;

    // 0x140bc66c9: mov rdx, r9
    rdx = v6093;

    // 0x140bc66d0: mov r10, r9
    r10 = v6093;

    // 0x140bc66fe: mov rcx, rsi
    rcx = v5827;

    // 0x140bc6701: xor rcx, r9
    rcx = v6153;

    // 0x140bc6708: mov rdx, rcx
    rdx = v6164;

    // 0x140bc670f: mov r10, rcx
    r10 = v6164;

    // 0x140bc6712: mov rsi, rcx
    rsi = v6164;

    // 0x140bc674b: mov rsi, rax
    rsi = v6260;

    // 0x140bc675c: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3067;

    // 0x140bc6763: mov r8, r11
    r8 = v6282;

    // 0x140bc6766: xor r8, rdi
    r8 = t82;

    // 0x140bc6769: imul r8, rdi
    r8 = t83;

    // 0x140bc676d: mov rdx, r8
    rdx = v6293;

    // 0x140bc6770: shr rdx, 0x3c
    rdx = t84;

    // 0x140bc677b: mov r9, r8
    r9 = v6293;

    // 0x140bc6780: shr r9, cl
    r9 = t85;

    // 0x140bc6783: mov ecx, edx
    rcx = t86;

    // 0x140bc6785: shr r9, cl
    r9 = t87;

    // 0x140bc6788: xor r9, r8
    r9 = t88;

    // 0x140bc678b: imul r9, rdi
    r9 = t89;

    // 0x140bc6799: mov r10, r11
    r10 = v6282;

    // 0x140bc679c: xor r10, rdi
    r10 = t90;

    // 0x140bc679f: imul r10, rdi
    r10 = t91;

    // 0x140bc67a3: mov rdx, r10
    rdx = v6366;

    // 0x140bc67a6: shr rdx, 0x3c
    rdx = t92;

    // 0x140bc67aa: mov r8, r10
    r8 = v6366;

    // 0x140bc67af: shr r8, cl
    r8 = t93;

    // 0x140bc67b2: mov ecx, edx
    rcx = t94;

    // 0x140bc67b4: shr r8, cl
    r8 = t95;

    // 0x140bc67b7: xor r8, r10
    r8 = t96;

    // 0x140bc67ba: imul r8, rdi
    r8 = t97;

    // 0x140bc67be: imul r15, rsi
    r15 = v5873;

    // 0x140bc67c5: mov r13, r12
    r13 = v5694;

    // 0x140bc67c8: mov r14, qword ptr [rbp - 0x68]
    r14 = v2915;

    // 0x140bc67e4: xor r9, r8
    r9 = t98;

    // 0x140bc67f6: sete dl
    rdx = t99;

    // 0x140bc67f9: mov ebx, edx
    rbx = t100;

    // 0x140bc6808: mov r10, r11
    r10 = v6282;

    // 0x140bc680b: mov r9, r11
    r9 = v6282;

    // 0x140bc680e: xor r10, r12
    r10 = t101;

    // 0x140bc6811: imul r10, r12
    r10 = t102;

    // 0x140bc6815: mov rdx, r10
    rdx = v6502;

    // 0x140bc6818: shr rdx, 0x3c
    rdx = t103;

    // 0x140bc681c: mov r11, r10
    r11 = v6502;

    // 0x140bc6821: shr r11, cl
    r11 = t104;

    // 0x140bc6824: mov ecx, edx
    rcx = t105;

    // 0x140bc6826: shr r11, cl
    r11 = t106;

    // 0x140bc6829: xor r11, r10
    r11 = t107;

    // 0x140bc682c: imul r11, r12
    r11 = t108;

    // 0x140bc6833: mov r12, r14
    r12 = v6419;

    // 0x140bc6836: xor r11, r8
    r11 = t109;

    // 0x140bc6848: sete dl
    rdx = t110;

    // 0x140bc684b: mov r14d, edx
    r14 = t111;

    // 0x140bc685e: mov r10, r9
    r10 = v6493;

    // 0x140bc6861: xor r10, rsi
    r10 = t112;

    // 0x140bc6864: imul r10, rsi
    r10 = t113;

    // 0x140bc6868: mov rdx, r10
    rdx = v6603;

    // 0x140bc686b: shr rdx, 0x3c
    rdx = t114;

    // 0x140bc686f: mov r11, r10
    r11 = v6603;

    // 0x140bc6874: shr r11, cl
    r11 = t115;

    // 0x140bc6877: mov ecx, edx
    rcx = t116;

    // 0x140bc6879: shr r11, cl
    r11 = t117;

    // 0x140bc687c: xor r11, r10
    r11 = t118;

    // 0x140bc687f: imul r11, rsi
    r11 = t119;

    // 0x140bc6883: xor r11, r8
    r11 = t120;

    // 0x140bc6898: sete cl
    rcx = t121;

    // 0x140bc68a1: mov edx, r14d
    rdx = t111;

    // 0x140bc68a4: and edx, ecx
    rdx = t122;

    // 0x140bc68a6: mov r14, rdx
    r14 = v6679;

    // 0x140bc68b3: mov r10, r9
    r10 = v6493;

    // 0x140bc68b6: xor r10, rsi
    r10 = t123;

    // 0x140bc68b9: imul r10, rsi
    r10 = t124;

    // 0x140bc68bd: mov rdx, r10
    rdx = v6699;

    // 0x140bc68c0: shr rdx, 0x3c
    rdx = t125;

    // 0x140bc68c4: mov r11, r10
    r11 = v6699;

    // 0x140bc68c9: shr r11, cl
    r11 = t126;

    // 0x140bc68cc: mov ecx, edx
    rcx = t127;

    // 0x140bc68ce: shr r11, cl
    r11 = t128;

    // 0x140bc68d4: mov r9, r14
    r9 = v6733;

    // 0x140bc68de: xor r11, r10
    r11 = t129;

    // 0x140bc68e1: imul r11, rsi
    r11 = t130;

    // 0x140bc68e5: xor r11, r8
    r11 = t131;

    // 0x140bc68ef: add rdi, r15
    rdi = v6411;

    // 0x140bc68f2: mov rcx, r11
    rcx = v6764;

    // 0x140bc68f5: sub rcx, rdi
    rcx = t132;

    // 0x140bc6902: add rsi, rcx
    rsi = t133;

    // 0x140bc690f: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3119;

    // 0x140bc6916: mov r8, r14
    r8 = v6812;

    // 0x140bc6920: mov rdx, r8
    rdx = v6823;

    // 0x140bc6927: mov r10, r8
    r10 = v6823;

    // 0x140bc6931: shr r10, cl
    r10 = v6840;

    // 0x140bc6941: mov rbx, r14
    rbx = v6812;

    // 0x140bc694b: mov rdx, rbx
    rdx = v6874;

    // 0x140bc6952: mov r8, rbx
    r8 = v6874;

    // 0x140bc698f: mov r11, r14
    r11 = v6812;

    // 0x140bc6992: mov r10, r14
    r10 = v6812;

    // 0x140bc699c: mov rdx, r11
    rdx = v6965;

    // 0x140bc69a3: mov r14, r11
    r14 = v6965;

    // 0x140bc69d9: mov r11, r10
    r11 = v6956;

    // 0x140bc69e3: mov rdx, r11
    rdx = v7053;

    // 0x140bc69ea: mov r14, r11
    r14 = v7053;

    // 0x140bc6a18: mov r11, rcx
    r11 = v7118;

    // 0x140bc6a25: mov r14, r10
    r14 = v6956;

    // 0x140bc6a2f: mov rdx, r14
    rdx = v7138;

    // 0x140bc6a36: mov r10, r14
    r10 = v7138;

    // 0x140bc6a5b: add rsi, rdi
    rsi = v6782;

    // 0x140bc6a5e: mov rax, r10
    rax = v7200;

    // 0x140bc6a75: add r12, rsi
    r12 = v7218;

    // 0x140bc6a7b: mov r15, qword ptr [rbp - 0x60]
    r15 = v4087;

    // 0x140bc6aa4: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2972;

    // 0x140bc6aab: mov r10, rbx
    r10 = v7298;

    // 0x140bc6aae: xor r10, r9
    r10 = t134;

    // 0x140bc6ab1: imul r10, r9
    r10 = t135;

    // 0x140bc6ab5: mov rdx, r10
    rdx = v7309;

    // 0x140bc6ab8: shr rdx, 0x3c
    rdx = t136;

    // 0x140bc6ac3: mov r8, r10
    r8 = v7309;

    // 0x140bc6ac8: shr r8, cl
    r8 = t137;

    // 0x140bc6acb: mov ecx, edx
    rcx = t138;

    // 0x140bc6acd: shr r8, cl
    r8 = t139;

    // 0x140bc6add: sub rdi, r11
    rdi = v7362;

    // 0x140bc6ae0: xor r8, r10
    r8 = t140;

    // 0x140bc6ae3: imul r8, r9
    r8 = t141;

    // 0x140bc6af1: mov r10, rbx
    r10 = v7298;

    // 0x140bc6af4: xor r10, r9
    r10 = t142;

    // 0x140bc6af7: imul r10, r9
    r10 = t143;

    // 0x140bc6afb: mov rdx, r10
    rdx = v7400;

    // 0x140bc6afe: shr rdx, 0x3c
    rdx = t144;

    // 0x140bc6b02: mov r13, r10
    r13 = v7400;

    // 0x140bc6b07: shr r13, cl
    r13 = t145;

    // 0x140bc6b0a: mov ecx, edx
    rcx = t146;

    // 0x140bc6b0c: shr r13, cl
    r13 = t147;

    // 0x140bc6b0f: xor r13, r10
    r13 = t148;

    // 0x140bc6b12: imul r13, r9
    r13 = t149;

    // 0x140bc6b16: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3054;

    // 0x140bc6b1a: and cl, r15b
    rcx = t150;

    // 0x140bc6b1d: mov rsi, r15
    rsi = v7260;

    // 0x140bc6b2b: xor r8, r13
    r8 = t151;

    // 0x140bc6b3d: sete dl
    rdx = t152;

    // 0x140bc6b40: mov r10d, edx
    r10 = t153;

    // 0x140bc6b53: mov r9, rbx
    r9 = v7298;

    // 0x140bc6b56: mov r8, rbx
    r8 = v7298;

    // 0x140bc6b59: xor r9, r14
    r9 = t154;

    // 0x140bc6b5c: imul r9, r14
    r9 = t155;

    // 0x140bc6b60: mov rdx, r9
    rdx = v7522;

    // 0x140bc6b63: shr rdx, 0x3c
    rdx = t156;

    // 0x140bc6b67: mov r15, r9
    r15 = v7522;

    // 0x140bc6b6c: shr r15, cl
    r15 = t157;

    // 0x140bc6b6f: mov ecx, edx
    rcx = t158;

    // 0x140bc6b71: shr r15, cl
    r15 = t159;

    // 0x140bc6b74: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5218;

    // 0x140bc6b7b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5949;

    // 0x140bc6b7f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5980;

    // 0x140bc6b87: xor r15, r9
    r15 = t160;

    // 0x140bc6b8a: imul r15, r14
    r15 = t161;

    // 0x140bc6b91: xor r15, r13
    r15 = t162;

    // 0x140bc6ba3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5382;

    // 0x140bc6ba7: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5999;

    // 0x140bc6bb6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5529;

    // 0x140bc6bba: mov rsi, qword ptr [rbp - 8]
    rsi = v6016;

    // 0x140bc6bc6: sete dl
    rdx = t163;

    // 0x140bc6bc9: mov r14d, edx
    r14 = t164;

    // 0x140bc6bd9: mov rdx, r8
    rdx = v7513;

    // 0x140bc6bdc: xor rdx, rsi
    rdx = t165;

    // 0x140bc6bdf: imul rdx, rsi
    rdx = t166;

    // 0x140bc6be3: mov r9, rdx
    r9 = v7672;

    // 0x140bc6be6: shr r9, 0x3c
    r9 = t167;

    // 0x140bc6bea: mov r15, rdx
    r15 = v7672;

    // 0x140bc6bef: shr r15, cl
    r15 = t168;

    // 0x140bc6bf2: mov ecx, r9d
    rcx = t169;

    // 0x140bc6bf5: shr r15, cl
    r15 = t170;

    // 0x140bc6bf8: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5649;

    // 0x140bc6bff: mov r9, qword ptr [rbp - 0x140]
    r9 = v5788;

    // 0x140bc6c06: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6031;

    // 0x140bc6c0e: xor r15, rdx
    r15 = t171;

    // 0x140bc6c11: imul r15, rsi
    r15 = t172;

    // 0x140bc6c15: xor r15, r13
    r15 = t173;

    // 0x140bc6c2a: sete dl
    rdx = t174;

    // 0x140bc6c30: mov ecx, r14d
    rcx = t164;

    // 0x140bc6c33: and ecx, edx
    rcx = t175;

    // 0x140bc6c35: mov r14, rcx
    r14 = v7765;

    // 0x140bc6c42: xor r8, rsi
    r8 = t176;

    // 0x140bc6c45: imul r8, rsi
    r8 = t177;

    // 0x140bc6c49: mov rdx, r8
    rdx = v7783;

    // 0x140bc6c4c: shr rdx, 0x3c
    rdx = t178;

    // 0x140bc6c50: mov rbx, r8
    rbx = v7783;

    // 0x140bc6c55: shr rbx, cl
    rbx = t179;

    // 0x140bc6c58: mov ecx, edx
    rcx = t180;

    // 0x140bc6c5a: shr rbx, cl
    rbx = t181;

    // 0x140bc6c60: xor rbx, r8
    rbx = t182;

    // 0x140bc6c63: imul rbx, rsi
    rbx = t183;

    // 0x140bc6c67: xor rbx, r13
    rbx = t184;

    // 0x140bc6c71: mov rax, rbx
    rax = v7835;

    // 0x140bc6c74: sub rax, r12
    rax = t185;

    // 0x140bc6c77: sub rax, r11
    rax = v7855;

    // 0x140bc6c7a: sub rax, rdi
    rax = v7863;

    // 0x140bc6c87: add rcx, rax
    rcx = t186;

    // 0x140bc6c91: add r12, r11
    r12 = v7889;

    // 0x140bc6c94: add r12, rdi
    r12 = v7897;

    // 0x140bc6ca8: mov r9, r14
    r9 = v7817;

    // 0x140bc6cab: add rax, rcx
    rax = v7915;

    // 0x140bc6cae: mov rbx, rax
    rbx = v7929;

    // 0x140bc6cb8: mov rax, qword ptr [rbp - 0x58]
    rax = v2885;

    // 0x140bc6cc1: mov rax, qword ptr [rbp - 0x110]
    rax = v4290;

    // 0x140bc6cc8: shr rax, cl
    rax = t187;

    // 0x140bc6cd5: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2844;

    // 0x140bc6cdc: imul rsi, rdi
    rsi = t188;

    // 0x140bc6cea: mov rdx, rdi
    rdx = v7972;

    // 0x140bc6ced: mov r14, rdi
    r14 = v7972;

    // 0x140bc6cf0: imul rdx, rcx
    rdx = t189;

    // 0x140bc6cf4: add rax, rdx
    rax = t190;

    // 0x140bc6cf7: mov r12, qword ptr [rbp - 0x48]
    r12 = v6260;

    // 0x140bc6cfb: imul rax, r12
    rax = v7988;

    // 0x140bc6d0c: mov rdi, r10
    rdi = v8002;

    // 0x140bc6d43: add rdi, r11
    rdi = v8060;

    // 0x140bc6d49: imul rcx, r14
    rcx = t191;

    // 0x140bc6d4d: sub rdx, rax
    rdx = t192;

    // 0x140bc6d50: add rdi, rdx
    rdi = t193;

    // 0x140bc6d53: mov r15, qword ptr [rbp - 0x50]
    r15 = v6421;

    // 0x140bc6d5b: sub rcx, rax
    rcx = t194;

    // 0x140bc6d5e: sub rcx, rdi
    rcx = v8131;

    // 0x140bc6d61: add rax, rsi
    rax = t195;

    // 0x140bc6d64: mov r10, qword ptr [rbp - 0x30]
    r10 = v7619;

    // 0x140bc6d68: add rdx, r10
    rdx = v8109;

    // 0x140bc6d6b: sub rdx, rdi
    rdx = v8157;

    // 0x140bc6d6e: add rax, rdi
    rax = v8147;

    // 0x140bc6d71: mov r11, qword ptr [rbp - 0x38]
    r11 = v7171;

    // 0x140bc6d75: mov rdi, qword ptr [rbp - 0x130]
    rdi = v6733;

    // 0x140bc6d7c: or r11, rdi
    r11 = v8183;

    // 0x140bc6d83: mov rsi, rcx
    rsi = v8139;

    // 0x140bc6d8a: sub rdx, rsi
    rdx = v8165;

    // 0x140bc6d8d: sub rcx, rsi
    rcx = v8139;

    // 0x140bc6d90: add rax, rsi
    rax = v8173;

    // 0x140bc6d98: sub rcx, rdx
    rcx = v8217;

    // 0x140bc6d9b: add rax, rdx
    rax = v8225;

    // 0x140bc6d9e: mov r14, r9
    r14 = v7927;

    // 0x140bc6da5: or r14, qword ptr [rbp - 0x20]
    r14 = v7456;

    // 0x140bc6dad: add rax, rcx
    rax = v8245;

    // 0x140bc6db0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2673;

    // 0x140bc6dbe: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2857;

    // 0x140bc6dc5: sub rdx, r10
    rdx = v8309;

    // 0x140bc6dd5: mov r10, qword ptr [rbp - 0x158]
    r10 = v6069;

    // 0x140bc6ddf: mov rax, qword ptr [rbp - 0x160]
    rax = v3876;

    // 0x140bc6de6: or rax, qword ptr [rbp - 0xc0]
    rax = v3759;

    // 0x140bc6df7: mov r11, r12
    r11 = v7996;

    // 0x140bc6dfa: imul rbx, r12
    rbx = v8354;

    // 0x140bc6e16: sub rbx, rsi
    rbx = v8358;

    // 0x140bc6e38: or rdi, r15
    rdi = v8125;

    // 0x140bc6e3b: mov r12, rdi
    r12 = v8431;

    // 0x140bc6e3e: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7171;

    // 0x140bc6e42: or r12, rbx
    r12 = v8440;

    // 0x140bc6e45: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3993;

    // 0x140bc6e4c: or rsi, r12
    rsi = v8442;

    // 0x140bc6e4f: or rsi, rax
    rsi = v8347;

    // 0x140bc6e52: or rsi, r10
    rsi = v8338;

    // 0x140bc6e59: mov r8, qword ptr [rbp - 0x78]
    r8 = v7636;

    // 0x140bc6e5d: mov rcx, r8
    rcx = v8476;

    // 0x140bc6e60: mov rax, qword ptr [rbp - 0x30]
    rax = v7619;

    // 0x140bc6e64: sub rcx, rax
    rcx = v8478;

    // 0x140bc6e6b: sub rcx, rsi
    rcx = v8482;

    // 0x140bc6e6e: sub rdx, rsi
    rdx = v8311;

    // 0x140bc6e71: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7279;

    // 0x140bc6e79: add r10, rcx
    r10 = v8510;

    // 0x140bc6e7c: sub rdx, rcx
    rdx = v8500;

    // 0x140bc6e83: add rdx, r10
    rdx = v8514;

    // 0x140bc6e86: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2673;

    // 0x140bc6e91: mov rax, qword ptr [rbp - 0x180]
    rax = v2989;

    // 0x140bc6e98: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3067;

    // 0x140bc6e9f: sub rax, rdx
    rax = t196;

    // 0x140bc6ea2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7456;

    // 0x140bc6ea6: or rcx, rsi
    rcx = v8508;

    // 0x140bc6ea9: or rcx, r9
    rcx = v7927;

    // 0x140bc6eac: or rcx, rdi
    rcx = v8431;

    // 0x140bc6eaf: or rcx, rbx
    rcx = v8440;

    // 0x140bc6eb2: mov rsi, r11
    rsi = v8356;

    // 0x140bc6eb5: or rcx, r11
    rcx = v8356;

    // 0x140bc6eb8: imul rcx, rax
    rcx = v8559;

    // 0x140bc6ebc: add rcx, rdx
    rcx = t197;

    // 0x140bc6ec6: mov rax, qword ptr [rbp - 0x188]
    rax = v3028;

    // 0x140bc6ecd: sub r8, rax
    r8 = t198;

    // 0x140bc6ed0: imul r8, r11
    r8 = v8631;

    // 0x140bc6ede: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2885;

    // 0x140bc6eeb: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3093;

    // 0x140bc6ef5: add rax, r8
    rax = t199;

    // 0x140bc6ef8: mov rcx, qword ptr [rbp - 0x170]
    rcx = v2883;

    // 0x140bc6eff: sub rcx, rax
    rcx = t200;

    // 0x140bc6f02: add rcx, r10
    rcx = t201;

    // 0x140bc6f05: sub r11, rax
    r11 = t202;

    // 0x140bc6f08: mov rdx, rax
    rdx = v8678;

    // 0x140bc6f0f: add r8, r11
    r8 = v8639;

    // 0x140bc6f12: neg r8
    r8 = t203;

    // 0x140bc6f15: mov rax, qword ptr [rbp - 0x80]
    rax = v8185;

    // 0x140bc6f1d: sub rcx, r11
    rcx = v8696;

    // 0x140bc6f20: sub rcx, rax
    rcx = v8740;

    // 0x140bc6f23: mov r10, rcx
    r10 = v8748;

    // 0x140bc6f30: add rcx, r10
    rcx = t204;

    // 0x140bc6f33: add r11, rdx
    r11 = v8712;

    // 0x140bc6f36: sub r8, rax
    r8 = v8726;

    // 0x140bc6f39: add r11, rax
    r11 = v8768;

    // 0x140bc6f3c: mov r9, qword ptr [rbp - 0x10]
    r9 = v7279;

    // 0x140bc6f44: sub r8, rcx
    r8 = v8776;

    // 0x140bc6f47: add r11, rcx
    r11 = v8784;

    // 0x140bc6f4e: mov r15, r14
    r15 = v8266;

    // 0x140bc6f51: add r11, r8
    r11 = v8806;

    // 0x140bc6f54: mov rdx, r13
    rdx = v8542;

    // 0x140bc6f68: mov r11, qword ptr [rbp - 0x190]
    r11 = v3041;

    // 0x140bc6f7d: mov r10, r11
    r10 = v8843;

    // 0x140bc6f84: mov rax, qword ptr [rbp - 0x100]
    rax = v5089;

    // 0x140bc6f8b: add rax, r10
    rax = v8853;

    // 0x140bc6f92: mov r14, rsi
    r14 = v8597;

    // 0x140bc6f95: add rcx, rax
    rcx = v8867;

    // 0x140bc6f9f: mov rsi, r11
    rsi = v8843;

    // 0x140bc6fa2: sub r8, rax
    r8 = v8888;

    // 0x140bc6fbb: add rax, rdi
    rax = v8902;

    // 0x140bc6fbe: sub r10, rax
    r10 = v8853;

    // 0x140bc6fc1: add r11, r10
    r11 = v8908;

    // 0x140bc6fc4: add r10, qword ptr [rbp - 0x168]
    r10 = v4975;

    // 0x140bc6fd9: sub r13, rax
    r13 = v8946;

    // 0x140bc6fdc: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7171;

    // 0x140bc6fe4: add rdi, r11
    rdi = v8960;

    // 0x140bc6fe7: sub r10, r11
    r10 = v8936;

    // 0x140bc6fea: sub r13, r11
    r13 = v8950;

    // 0x140bc6fed: add rcx, rdi
    rcx = v8964;

    // 0x140bc6ff0: sub r8, rdi
    r8 = v8894;

    // 0x140bc6ff3: mov rsi, r9
    rsi = v8792;

    // 0x140bc6ffa: add rcx, r10
    rcx = v9006;

    // 0x140bc6ffd: sub r13, r10
    r13 = v8980;

    // 0x140bc7000: sub r8, r10
    r8 = v8996;

    // 0x140bc7008: add rcx, r13
    rcx = v9034;

    // 0x140bc700b: sub r8, r13
    r8 = v9026;

    // 0x140bc7013: add r8, rcx
    r8 = v9038;

    // 0x140bc701d: mov r9, rdx
    r9 = v8828;

    // 0x140bc7020: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2885;

    // 0x140bc7032: mov rax, qword ptr [rbp - 0x110]
    rax = v4290;

    // 0x140bc7039: and eax, ecx
    rax = t205;

    // 0x140bc7054: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3080;

    // 0x140bc705b: imul r8, rdx
    r8 = t206;

    // 0x140bc7069: mov r11, rdx
    r11 = v9121;

    // 0x140bc706c: imul r11, r10
    r11 = t207;

    // 0x140bc7079: mov r13, qword ptr [rbp - 0x108]
    r13 = v2870;

    // 0x140bc7083: imul r10, rdx
    r10 = t208;

    // 0x140bc7087: add rax, r11
    rax = t209;

    // 0x140bc708a: add r13, r11
    r13 = t210;

    // 0x140bc708d: imul rax, r14
    rax = v9170;

    // 0x140bc7091: add r8, rax
    r8 = t211;

    // 0x140bc7094: sub r10, rax
    r10 = t212;

    // 0x140bc7097: sub r13, rax
    r13 = t213;

    // 0x140bc709e: add r8, r12
    r8 = v9190;

    // 0x140bc70a1: sub r13, r12
    r13 = v9206;

    // 0x140bc70a4: sub r10, r12
    r10 = v9198;

    // 0x140bc70ab: add r8, r13
    r8 = v9218;

    // 0x140bc70ae: sub r10, r13
    r10 = v9234;

    // 0x140bc70b5: add r10, r8
    r10 = v9246;

    // 0x140bc70cc: mov edx, dword ptr [rbp - 0xa0]
    rdx = t214;

    // 0x140bc70d5: mov r13d, dword ptr [rbp - 0x24]
    r13 = t215;

    // 0x140bc70d9: and r13d, dword ptr [rbp - 0xa8]
    r13 = t216;

    // 0x140bc70ed: mov r11, qword ptr [rbp - 0x120]
    r11 = v2831;

    // 0x140bc70f7: mov rax, qword ptr [rbp - 0x70]
    rax = v3002;

    // 0x140bc7106: mov r14, qword ptr [rbp - 0x50]
    r14 = v6421;

    // 0x140bc7110: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3093;

    // 0x140bc7138: mov eax, dword ptr [rbp - 0x40]
    rax = t217;

    // 0x140bc713e: mov r15d, dword ptr [rbp - 0x90]
    r15 = t218;

    // 0x140bc7145: and r15d, dword ptr [rbp - 8]
    r15 = t219;

    // 0x140bc7159: add rsi, qword ptr [rbp - 0x88]
    rsi = t220;

    // 0x140bc7166: mov rdx, rbx
    rdx = v8958;

    // 0x140bc716d: mov ebx, esi
    rbx = t221;

    // 0x140bc716f: sub ebx, r10d
    rbx = t222;

    // 0x140bc7175: sub ebx, r9d
    rbx = t222;

    // 0x140bc7181: mov rax, qword ptr [rbp - 0x20]
    rax = v7456;

    // 0x140bc718c: sub ebx, r9d
    rbx = t222;

    // 0x140bc7196: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2673;

    // 0x140bc71a8: mov r9, qword ptr [rbp - 0x70]
    r9 = v9337;

    // 0x140bc71d3: mov r9, rdx
    r9 = v9478;

    // 0x140bc71d6: shr rsi, 0x20
    rsi = t223;

    // 0x140bc71da: sub esi, r12d
    rsi = t224;

    // 0x140bc71e1: sub esi, r8d
    rsi = t224;

    // 0x140bc71f0: sub esi, ebx
    rsi = t224;

    // 0x140bc71f8: mov r12, r10
    r12 = v9556;

    // 0x140bc7202: mov r8, qword ptr [rbp - 0x118]
    r8 = v3106;

    // 0x140bc722b: mov rsi, r8
    rsi = v9726;

    // 0x140bc724d: mov r10, qword ptr [rbp - 0x128]
    r10 = v3015;

    // 0x140bc7264: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3119;

    // 0x140bc728d: mov rcx, rdx
    rcx = v9864;

    // 0x140bc729a: mov r8, rcx
    r8 = v9941;

    // 0x140bc72ce: add rsi, qword ptr [rbp - 0xb0]
    rsi = t225;

    // 0x140bc72d9: sub ecx, esi
    rcx = t226;

    // 0x140bc72de: add ecx, esi
    rcx = t227;

    // 0x140bc72e8: shr rsi, 0x20
    rsi = t228;

    // 0x140bc72fe: imul rcx, qword ptr [rbp - 0x48]
    rcx = v10070;

    // 0x140bc7303: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8387;

    // 0x140bc730a: mov r11, qword ptr [rbp - 0xc0]
    r11 = v8416;

    // 0x140bc7311: sub rdx, r11
    rdx = v10076;

    // 0x140bc7325: sub rdx, rsi
    rdx = v10080;

    // 0x140bc733a: sub rdx, rdi
    rdx = v10102;

    // 0x140bc734e: sub rdx, r8
    rdx = v10124;

    // 0x140bc7366: add rcx, qword ptr [rbp - 0xd0]
    rcx = v10168;

    // 0x140bc736d: add rcx, r11
    rcx = v10176;

    // 0x140bc7370: add rcx, rsi
    rcx = v10184;

    // 0x140bc7373: add rcx, rdi
    rcx = v10192;

    // 0x140bc7376: add rcx, r8
    rcx = v10200;

    // 0x140bc7379: add rcx, r9
    rcx = v10208;

    // 0x140bc7397: pop rbp
    rbp = v2057;

    // 0x1404810b1: mov rsp, r12
    rsp = v9717;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8277;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8534;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8610;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8820;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9058;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v9266;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14015fd25: mov r12, r9
    r12 = v10298;

    // 0x14015fd28: mov rsi, r8
    rsi = v10274;

    // 0x14015fd2b: mov rdi, rdx
    rdi = v10324;

    // 0x14015fd2e: shl r12, 0x28
    r12 = t229;

    // 0x14015fd32: or r12, qword ptr [rsp + 0x90]
    r12 = v10456;

    // 0x14015fd3a: mov rbx, rcx
    rbx = v10268;

    // 0x14015fd47: mov r8, r12
    r8 = v10463;

    // 0x14015fd4a: imul r8, rdx
    r8 = t230;

    // 0x14015fd4e: mov rbp, r8
    rbp = v10476;

    // 0x14015fd51: shr rbp, 0x20
    rbp = t231;

    // 0x14015fd55: mov rcx, r8
    rcx = v10476;

    // 0x14015fd58: shr rcx, 0x3c
    rcx = t232;

    // 0x14015fd5c: shr rbp, cl
    rbp = t233;

    // 0x14015fd73: xor rbp, r8
    rbp = t234;

    // 0x14015fd76: imul rbp, rdx
    rbp = t235;

    // 0x14015fd7a: xor rbp, r12
    rbp = t236;

    // 0x14015fd95: imul rcx, rbp
    rcx = t237;

    // 0x14015fda3: xor rdx, rcx
    rdx = t238;

    // 0x14015fdaa: imul r14, rbp
    r14 = t239;

    // 0x14015fdae: xor r14, rax
    r14 = t240;

    // 0x14015fdb1: mov ecx, r14d
    rcx = t241;

    // 0x14015fdb4: shr r15, cl
    r15 = 0x0;

    // 0x14015fdba: imul rdx, r15
    rdx = 0x0;

    // 0x14015fdc8: imul rax, rbp
    rax = t242;

    // 0x14015fdd6: xor rcx, r12
    rcx = t243;

    // 0x14015fdd9: xor rcx, rax
    rcx = t244;

    // 0x14015fde6: imul rax, rbp
    rax = t245;

    // 0x14015fdf1: sub r8, rax
    r8 = t246;

    // 0x14015fdf4: call r8
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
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
    *(uint8_t*)0x7fff001fee77 = t254;
    *(uint8_t*)0x7fff001fee76 = t255;
    *(uint8_t*)0x7fff001fee75 = t256;
    *(uint8_t*)0x7fff001fee74 = t257;
    *(uint8_t*)0x7fff001fee73 = t258;
    *(uint8_t*)0x7fff001fee72 = t259;
    *(uint8_t*)0x7fff001fee71 = t260;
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
    *(uint8_t*)0x7fff001fee97 = t261;
    *(uint8_t*)0x7fff001fee96 = t262;
    *(uint8_t*)0x7fff001fee95 = t263;
    *(uint8_t*)0x7fff001fee94 = t264;
    *(uint8_t*)0x7fff001fee93 = t265;
    *(uint8_t*)0x7fff001fee92 = t266;
    *(uint8_t*)0x7fff001fee91 = t267;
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
    *(uint8_t*)0x7fff001feecf = t268;
    *(uint8_t*)0x7fff001feece = t269;
    *(uint8_t*)0x7fff001feecd = t270;
    *(uint8_t*)0x7fff001feecc = t271;
    *(uint8_t*)0x7fff001feecb = t272;
    *(uint8_t*)0x7fff001feeca = t273;
    *(uint8_t*)0x7fff001feec9 = t274;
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
    *(uint8_t*)0x7fff001fee27 = t275;
    *(uint8_t*)0x7fff001fee26 = t276;
    *(uint8_t*)0x7fff001fee25 = t277;
    *(uint8_t*)0x7fff001fee24 = t278;
    *(uint8_t*)0x7fff001fee23 = t279;
    *(uint8_t*)0x7fff001fee22 = t280;
    *(uint8_t*)0x7fff001fee21 = t281;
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
    *(uint8_t*)0x7fff001fef2f = t282;
    *(uint8_t*)0x7fff001fef2e = t283;
    *(uint8_t*)0x7fff001fef2d = t284;
    *(uint8_t*)0x7fff001fef2c = t285;
    *(uint8_t*)0x7fff001fef2b = t286;
    *(uint8_t*)0x7fff001fef2a = t287;
    *(uint8_t*)0x7fff001fef29 = t288;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t289;
    *(uint8_t*)0x7fff001fef3e = t290;
    *(uint8_t*)0x7fff001fef3d = t291;
    *(uint8_t*)0x7fff001fef3c = t292;
    *(uint8_t*)0x7fff001fef3b = t293;
    *(uint8_t*)0x7fff001fef3a = t294;
    *(uint8_t*)0x7fff001fef39 = t295;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t296;
    *(uint8_t*)0x7fff001fef46 = t297;
    *(uint8_t*)0x7fff001fef45 = t298;
    *(uint8_t*)0x7fff001fef44 = t299;
    *(uint8_t*)0x7fff001fef43 = t300;
    *(uint8_t*)0x7fff001fef42 = t301;
    *(uint8_t*)0x7fff001fef41 = t302;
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
    *(uint8_t*)0x7fff001fef67 = t303;
    *(uint8_t*)0x7fff001fef66 = t304;
    *(uint8_t*)0x7fff001fef65 = t305;
    *(uint8_t*)0x7fff001fef64 = t306;
    *(uint8_t*)0x7fff001fef63 = t307;
    *(uint8_t*)0x7fff001fef62 = t308;
    *(uint8_t*)0x7fff001fef61 = t309;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t310;
    *(uint8_t*)0x7fff001fef96 = t311;
    *(uint8_t*)0x7fff001fef95 = t312;
    *(uint8_t*)0x7fff001fef94 = t313;
    *(uint8_t*)0x7fff001fef93 = t314;
    *(uint8_t*)0x7fff001fef92 = t315;
    *(uint8_t*)0x7fff001fef91 = t316;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t317;
    *(uint8_t*)0x7fff001fef9e = t318;
    *(uint8_t*)0x7fff001fef9d = t319;
    *(uint8_t*)0x7fff001fef9c = t320;
    *(uint8_t*)0x7fff001fef9b = t321;
    *(uint8_t*)0x7fff001fef9a = t322;
    *(uint8_t*)0x7fff001fef99 = t323;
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
    *(uint8_t*)0x7fff001fefb7 = t324;
    *(uint8_t*)0x7fff001fefb6 = t325;
    *(uint8_t*)0x7fff001fefb5 = t326;
    *(uint8_t*)0x7fff001fefb4 = t327;
    *(uint8_t*)0x7fff001fefb3 = t328;
    *(uint8_t*)0x7fff001fefb2 = t329;
    *(uint8_t*)0x7fff001fefb1 = t330;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046c6c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b457a2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b457b0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142b457c2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142b457d4: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x142b457e9: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140bc5c6c: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bc5c7b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x3c;
    *(uint8_t*)0x7fff001fed16 = 0x91;
    *(uint8_t*)0x7fff001fed15 = 0xbc;
    *(uint8_t*)0x7fff001fed14 = 0xe5;
    *(uint8_t*)0x7fff001fed13 = 0x1c;
    *(uint8_t*)0x7fff001fed12 = 0xc0;
    *(uint8_t*)0x7fff001fed11 = 0xc;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x140bc5c87: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t331;
    *(uint8_t*)0x7fff001fed6e = t332;
    *(uint8_t*)0x7fff001fed6d = t333;
    *(uint8_t*)0x7fff001fed6c = t334;
    *(uint8_t*)0x7fff001fed6b = t335;
    *(uint8_t*)0x7fff001fed6a = t336;
    *(uint8_t*)0x7fff001fed69 = t337;
    *(uint64_t*)0x7fff001fed68 = v2844;

    // 0x140bc5c93: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t338;
    *(uint8_t*)0x7fff001fed66 = t339;
    *(uint8_t*)0x7fff001fed65 = t340;
    *(uint8_t*)0x7fff001fed64 = t341;
    *(uint8_t*)0x7fff001fed63 = t342;
    *(uint8_t*)0x7fff001fed62 = t343;
    *(uint8_t*)0x7fff001fed61 = t344;
    *(uint64_t*)0x7fff001fed60 = v2857;

    // 0x140bc5c9f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v2870;

    // 0x140bc5ccf: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd7b533594c62c5ee;

    // 0x140bc5d08: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2953;

    // 0x140bc5d11: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t345;
    *(uint8_t*)0x7fff001fed7e = t346;
    *(uint8_t*)0x7fff001fed7d = t347;
    *(uint8_t*)0x7fff001fed7c = t348;
    *(uint8_t*)0x7fff001fed7b = t349;
    *(uint8_t*)0x7fff001fed7a = t350;
    *(uint8_t*)0x7fff001fed79 = t351;
    *(uint64_t*)0x7fff001fed78 = v2972;

    // 0x140bc5d24: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t352;
    *(uint8_t*)0x7fff001fecb6 = t353;
    *(uint8_t*)0x7fff001fecb5 = t354;
    *(uint8_t*)0x7fff001fecb4 = t355;
    *(uint8_t*)0x7fff001fecb3 = t356;
    *(uint8_t*)0x7fff001fecb2 = t357;
    *(uint8_t*)0x7fff001fecb1 = t358;
    *(uint64_t*)0x7fff001fecb0 = v2989;

    // 0x140bc5d33: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3002;

    // 0x140bc5d3f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3015;

    // 0x140bc5d4e: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t359;
    *(uint8_t*)0x7fff001fecae = t360;
    *(uint8_t*)0x7fff001fecad = t361;
    *(uint8_t*)0x7fff001fecac = t362;
    *(uint8_t*)0x7fff001fecab = t363;
    *(uint8_t*)0x7fff001fecaa = t364;
    *(uint8_t*)0x7fff001feca9 = t365;
    *(uint64_t*)0x7fff001feca8 = v3028;

    // 0x140bc5d5d: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3041;

    // 0x140bc5d6c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t366;
    *(uint8_t*)0x7fff001fee16 = t367;
    *(uint8_t*)0x7fff001fee15 = t368;
    *(uint8_t*)0x7fff001fee14 = t369;
    *(uint8_t*)0x7fff001fee13 = t370;
    *(uint8_t*)0x7fff001fee12 = t371;
    *(uint8_t*)0x7fff001fee11 = t372;
    *(uint64_t*)0x7fff001fee10 = v3054;

    // 0x140bc5d78: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t373;
    *(uint8_t*)0x7fff001fed46 = t374;
    *(uint8_t*)0x7fff001fed45 = t375;
    *(uint8_t*)0x7fff001fed44 = t376;
    *(uint8_t*)0x7fff001fed43 = t377;
    *(uint8_t*)0x7fff001fed42 = t378;
    *(uint8_t*)0x7fff001fed41 = t379;
    *(uint64_t*)0x7fff001fed40 = v3067;

    // 0x140bc5d87: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t380;
    *(uint8_t*)0x7fff001fec9e = t381;
    *(uint8_t*)0x7fff001fec9d = t382;
    *(uint8_t*)0x7fff001fec9c = t383;
    *(uint8_t*)0x7fff001fec9b = t384;
    *(uint8_t*)0x7fff001fec9a = t385;
    *(uint8_t*)0x7fff001fec99 = t386;
    *(uint64_t*)0x7fff001fec98 = v3080;

    // 0x140bc5d96: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xb4;
    *(uint8_t*)0x7fff001fed56 = 0x26;
    *(uint8_t*)0x7fff001fed55 = 0x4c;
    *(uint8_t*)0x7fff001fed54 = 0xe;
    *(uint8_t*)0x7fff001fed53 = 0x93;
    *(uint8_t*)0x7fff001fed52 = 0x53;
    *(uint8_t*)0x7fff001fed51 = 0x97;
    *(uint64_t*)0x7fff001fed50 = v3093;

    // 0x140bc5da5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xfb;
    *(uint8_t*)0x7fff001fed1e = 0x30;
    *(uint8_t*)0x7fff001fed1d = 0x58;
    *(uint8_t*)0x7fff001fed1c = 0xa6;
    *(uint8_t*)0x7fff001fed1b = 0x9e;
    *(uint8_t*)0x7fff001fed1a = 0x41;
    *(uint8_t*)0x7fff001fed19 = 0x48;
    *(uint64_t*)0x7fff001fed18 = v3106;

    // 0x140bc5db4: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x8e;
    *(uint8_t*)0x7fff001fed3e = 0x22;
    *(uint8_t*)0x7fff001fed3d = 0xa7;
    *(uint8_t*)0x7fff001fed3c = 0xb9;
    *(uint8_t*)0x7fff001fed3b = 0x2f;
    *(uint8_t*)0x7fff001fed3a = 0x86;
    *(uint8_t*)0x7fff001fed39 = 0x50;
    *(uint64_t*)0x7fff001fed38 = v3119;

    // 0x140bc5dd6: cmp edx, 0x78
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc5df3: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc5e3b: cmp r11w, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc5e53: cmp bx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc5e6a: mov dword ptr [rsi + rdx], edi
    *(uint8_t*)0x7b = 0x0;
    *(uint8_t*)0x7a = 0x0;
    *(uint8_t*)0x79 = 0x0;
    *(uint8_t*)0x78 = 0x1;
    *(uint32_t*)0x78 = 0x1;

    // 0x140bc5e8d: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2915;

    // 0x140bc5eeb: mov dword ptr [rcx + rsi], eax
    *(uint8_t*)0x5ab = 0x0;
    *(uint8_t*)0x5aa = 0x0;
    *(uint8_t*)0x5a9 = 0x0;
    *(uint8_t*)0x5a8 = 0x1;
    *(uint32_t*)0x5a8 = 0x1;

    // 0x140bc5f08: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t387;
    *(uint8_t*)0x7fff001fee2e = t388;
    *(uint8_t*)0x7fff001fee2d = t389;
    *(uint8_t*)0x7fff001fee2c = t390;
    *(uint8_t*)0x7fff001fee2b = t391;
    *(uint8_t*)0x7fff001fee2a = t392;
    *(uint8_t*)0x7fff001fee29 = t393;
    *(uint64_t*)0x7fff001fee28 = v3561;

    // 0x140bc5fa2: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3759;

    // 0x140bc5fb3: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v3605;

    // 0x140bc5fe5: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3721;

    // 0x140bc5ffb: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3876;

    // 0x140bc6046: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140bc604d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc6053: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3993;

    // 0x140bc6064: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4010;

    // 0x140bc609b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcd5df9abb9997d84;

    // 0x140bc60b5: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t394;
    *(uint8_t*)0x7fff001feda6 = t395;
    *(uint8_t*)0x7fff001feda5 = t396;
    *(uint8_t*)0x7fff001feda4 = t397;
    *(uint8_t*)0x7fff001feda3 = t398;
    *(uint8_t*)0x7fff001feda2 = t399;
    *(uint8_t*)0x7fff001feda1 = t400;
    *(uint64_t*)0x7fff001feda0 = v4098;

    // 0x140bc60e6: and r12d, 1
    *(bytes<0>*)<sym> = t401;

    // 0x140bc60ee: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t402;
    *(uint8_t*)0x7fff001fedfe = t403;
    *(uint8_t*)0x7fff001fedfd = t404;
    *(uint8_t*)0x7fff001fedfc = t405;
    *(uint8_t*)0x7fff001fedfb = t406;
    *(uint8_t*)0x7fff001fedfa = t407;
    *(uint8_t*)0x7fff001fedf9 = t408;
    *(uint64_t*)0x7fff001fedf8 = v4168;

    // 0x140bc6113: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = t409;
    *(uint8_t*)0x7fff001fecc6 = t410;
    *(uint8_t*)0x7fff001fecc5 = t411;
    *(uint8_t*)0x7fff001fecc4 = t412;
    *(uint8_t*)0x7fff001fecc3 = t413;
    *(uint8_t*)0x7fff001fecc2 = t414;
    *(uint8_t*)0x7fff001fecc1 = t415;
    *(uint64_t*)0x7fff001fecc0 = v2883;

    // 0x140bc6121: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xa5;
    *(uint8_t*)0x7fff001fed8e = 0xd6;
    *(uint8_t*)0x7fff001fed8d = 0x43;
    *(uint8_t*)0x7fff001fed8c = 0x67;
    *(uint64_t*)0x7fff001fed88 = v4213;

    // 0x140bc6128: mov qword ptr [rsi + rbx], rcx
    *(uint8_t*)0x7fff001fec97 = t416;
    *(uint8_t*)0x7fff001fec96 = t417;
    *(uint8_t*)0x7fff001fec95 = t418;
    *(uint8_t*)0x7fff001fec94 = t419;
    *(uint8_t*)0x7fff001fec93 = t420;
    *(uint8_t*)0x7fff001fec92 = t421;
    *(uint8_t*)0x7fff001fec91 = t422;
    *(uint64_t*)0x7fff001fec90 = v4232;

    // 0x140bc612f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t416;
    *(uint8_t*)0x7fff001fedf6 = t417;
    *(uint8_t*)0x7fff001fedf5 = t418;
    *(uint8_t*)0x7fff001fedf4 = t419;
    *(uint8_t*)0x7fff001fedf3 = t420;
    *(uint8_t*)0x7fff001fedf2 = t421;
    *(uint8_t*)0x7fff001fedf1 = t422;
    *(uint64_t*)0x7fff001fedf0 = v4232;

    // 0x140bc6150: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t423;
    *(uint8_t*)0x7fff001fed26 = t424;
    *(uint8_t*)0x7fff001fed25 = t425;
    *(uint8_t*)0x7fff001fed24 = t426;
    *(uint8_t*)0x7fff001fed23 = t427;
    *(uint8_t*)0x7fff001fed22 = t428;
    *(uint8_t*)0x7fff001fed21 = t429;
    *(uint64_t*)0x7fff001fed20 = v4290;

    // 0x140bc6164: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x5a;
    *(uint8_t*)0x7fff001fed96 = 0x29;
    *(uint8_t*)0x7fff001fed95 = 0xbc;
    *(uint8_t*)0x7fff001fed94 = 0x98;
    *(uint64_t*)0x7fff001fed90 = v4311;

    // 0x140bc61b6: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4087;

    // 0x140bc61bd: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x457 = 0x0;
    *(uint8_t*)0x456 = 0x0;
    *(uint8_t*)0x455 = 0x0;
    *(uint8_t*)0x454 = 0x0;
    *(uint8_t*)0x453 = 0x0;
    *(uint8_t*)0x452 = 0x0;
    *(uint8_t*)0x451 = 0x0;
    *(uint64_t*)0x450 = v4447;

    // 0x140bc6203: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x20;
    *(uint8_t*)0x7fff001fedde = 0xa4;
    *(uint8_t*)0x7fff001feddd = 0x3a;
    *(uint8_t*)0x7fff001feddc = 0x1c;
    *(uint8_t*)0x7fff001feddb = 0x77;
    *(uint8_t*)0x7fff001fedda = 0xa0;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v2885;

    // 0x140bc6249: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4606;

    // 0x140bc62a3: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v4521;

    // 0x140bc62b0: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc62d5: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc62dc: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc6330: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v4975;

    // 0x140bc6345: mov qword ptr [r9 + rbx], rcx
    *(uint8_t*)0x45f = 0x0;
    *(uint8_t*)0x45e = 0x0;
    *(uint8_t*)0x45d = 0x0;
    *(uint8_t*)0x45c = 0x0;
    *(uint8_t*)0x45b = 0x0;
    *(uint8_t*)0x45a = 0x0;
    *(uint8_t*)0x459 = 0x0;
    *(uint64_t*)0x458 = v5007;

    // 0x140bc6392: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5089;

    // 0x140bc6402: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5218;

    // 0x140bc6419: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t430;
    *(uint8_t*)0x7fff001fee06 = t431;
    *(uint8_t*)0x7fff001fee05 = t432;
    *(uint8_t*)0x7fff001fee04 = t433;
    *(uint8_t*)0x7fff001fee03 = t434;
    *(uint8_t*)0x7fff001fee02 = t435;
    *(uint8_t*)0x7fff001fee01 = t436;
    *(uint64_t*)0x7fff001fee00 = v5247;

    // 0x140bc6488: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t437;
    *(uint8_t*)0x7fff001fedb6 = t438;
    *(uint8_t*)0x7fff001fedb5 = t439;
    *(uint8_t*)0x7fff001fedb4 = t440;
    *(uint8_t*)0x7fff001fedb3 = t441;
    *(uint8_t*)0x7fff001fedb2 = t442;
    *(uint8_t*)0x7fff001fedb1 = t443;
    *(uint64_t*)0x7fff001fedb0 = v5382;

    // 0x140bc64fa: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t444;
    *(uint8_t*)0x7fff001fedbe = t445;
    *(uint8_t*)0x7fff001fedbd = t446;
    *(uint8_t*)0x7fff001fedbc = t447;
    *(uint8_t*)0x7fff001fedbb = t448;
    *(uint8_t*)0x7fff001fedba = t449;
    *(uint8_t*)0x7fff001fedb9 = t450;
    *(uint64_t*)0x7fff001fedb8 = v5529;

    // 0x140bc650e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t451;
    *(uint8_t*)0x7fff001fee2e = t452;
    *(uint8_t*)0x7fff001fee2d = t453;
    *(uint8_t*)0x7fff001fee2c = t454;
    *(uint8_t*)0x7fff001fee2b = t455;
    *(uint8_t*)0x7fff001fee2a = t456;
    *(uint8_t*)0x7fff001fee29 = t457;
    *(uint64_t*)0x7fff001fee28 = v5558;

    // 0x140bc6546: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v5649;

    // 0x140bc65d1: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x15;
    *(uint8_t*)0x7fff001fecf1 = 0xfd;
    *(uint64_t*)0x7fff001fecf0 = v5788;

    // 0x140bc665d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5949;

    // 0x140bc6676: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5980;

    // 0x140bc667e: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5999;

    // 0x140bc668d: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6016;

    // 0x140bc6695: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v6031;

    // 0x140bc66ae: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6069;

    // 0x140bc6739: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x3f;
    *(uint8_t*)0x7fff001fece6 = 0x65;
    *(uint8_t*)0x7fff001fece5 = 0xb3;
    *(uint8_t*)0x7fff001fece4 = 0xfa;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0x7f;
    *(uint8_t*)0x7fff001fece1 = 0x7e;
    *(uint64_t*)0x7fff001fece0 = v6226;

    // 0x140bc674e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6260;

    // 0x140bc6783: mov ecx, edx
    *(bytes<0>*)<sym> = t458;

    // 0x140bc67b2: mov ecx, edx
    *(bytes<0>*)<sym> = t459;

    // 0x140bc67cf: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6421;

    // 0x140bc67f3: cmp r9, rcx
    *(bytes<0>*)<sym> = t460;

    // 0x140bc67f9: mov ebx, edx
    *(bytes<0>*)<sym> = t461;

    // 0x140bc67fb: mov dword ptr [rbp - 0x24], edx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = t462;
    *(uint32_t*)0x7fff001fee0c = t461;

    // 0x140bc6824: mov ecx, edx
    *(bytes<0>*)<sym> = t463;

    // 0x140bc6845: cmp r11, rcx
    *(bytes<0>*)<sym> = t464;

    // 0x140bc684b: mov r14d, edx
    *(bytes<0>*)<sym> = t465;

    // 0x140bc684e: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = t465;

    // 0x140bc6877: mov ecx, edx
    *(bytes<0>*)<sym> = t466;

    // 0x140bc6890: cmp r11, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x140bc689b: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = t468;

    // 0x140bc68a4: and edx, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x140bc68cc: mov ecx, edx
    *(bytes<0>*)<sym> = t470;

    // 0x140bc68d7: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6733;

    // 0x140bc68e8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t471;
    *(uint8_t*)0x7fff001fed86 = t472;
    *(uint8_t*)0x7fff001fed85 = t473;
    *(uint8_t*)0x7fff001fed84 = t474;
    *(uint8_t*)0x7fff001fed83 = t475;
    *(uint8_t*)0x7fff001fed82 = t476;
    *(uint8_t*)0x7fff001fed81 = t477;
    *(uint64_t*)0x7fff001fed80 = v6764;

    // 0x140bc697e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc5fcb2193ebdabbe;

    // 0x140bc69c9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8e324f8d031fdaec;

    // 0x140bc6a0b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe532ca65ebf69e39;

    // 0x140bc6a46: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7171;

    // 0x140bc6a54: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x70;
    *(uint8_t*)0x7fff001fed9e = 0x31;
    *(uint8_t*)0x7fff001fed9d = 0x5a;
    *(uint8_t*)0x7fff001fed9c = 0x8f;
    *(uint8_t*)0x7fff001fed9b = 0xf;
    *(uint8_t*)0x7fff001fed9a = 0x29;
    *(uint8_t*)0x7fff001fed99 = 0x6f;
    *(uint64_t*)0x7fff001fed98 = v7200;

    // 0x140bc6a92: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7279;

    // 0x140bc6acb: mov ecx, edx
    *(bytes<0>*)<sym> = t478;

    // 0x140bc6b0a: mov ecx, edx
    *(bytes<0>*)<sym> = t479;

    // 0x140bc6b23: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7456;

    // 0x140bc6b3a: cmp r8, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x140bc6b40: mov r10d, edx
    *(bytes<0>*)<sym> = t481;

    // 0x140bc6b43: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = t481;

    // 0x140bc6b6f: mov ecx, edx
    *(bytes<0>*)<sym> = t482;

    // 0x140bc6b83: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v7560;

    // 0x140bc6ba0: cmp r15, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x140bc6bb2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7619;

    // 0x140bc6bc2: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7636;

    // 0x140bc6bc9: mov r14d, edx
    *(bytes<0>*)<sym> = t484;

    // 0x140bc6bcc: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t484;

    // 0x140bc6bf2: mov ecx, r9d
    *(bytes<0>*)<sym> = t485;

    // 0x140bc6c0a: mov qword ptr [rbx + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0xfd;
    *(uint64_t*)0x7fff001ff008 = v7708;

    // 0x140bc6c22: cmp r15, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x140bc6c2d: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = t487;

    // 0x140bc6c33: and ecx, edx
    *(bytes<0>*)<sym> = t488;

    // 0x140bc6c58: mov ecx, edx
    *(bytes<0>*)<sym> = t489;

    // 0x140bc6c6a: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t490;
    *(uint8_t*)0x7fff001fedae = t491;
    *(uint8_t*)0x7fff001fedad = t492;
    *(uint8_t*)0x7fff001fedac = t493;
    *(uint8_t*)0x7fff001fedab = t494;
    *(uint8_t*)0x7fff001fedaa = t495;
    *(uint8_t*)0x7fff001feda9 = t496;
    *(uint64_t*)0x7fff001feda8 = v7835;

    // 0x140bc6cb1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xbe;
    *(uint8_t*)0x7fff001fed7e = 0xe0;
    *(uint8_t*)0x7fff001fed7d = 0x24;
    *(uint8_t*)0x7fff001fed7c = 0x7a;
    *(uint8_t*)0x7fff001fed7b = 0xdb;
    *(uint8_t*)0x7fff001fed7a = 0x9f;
    *(uint8_t*)0x7fff001fed79 = 0x3a;
    *(uint64_t*)0x7fff001fed78 = v7929;

    // 0x140bc6d25: cmp r10, r11
    *(bytes<0>*)<sym> = 0x935397ba;

    // 0x140bc6d39: cmp r10, r11
    *(bytes<0>*)<sym> = 0x9357ffff;

    // 0x140bc6d7f: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8185;

    // 0x140bc6da1: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7927;

    // 0x140bc6db7: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = 0xbe;
    *(uint8_t*)0x7fff001fee46 = 0xe0;
    *(uint8_t*)0x7fff001fee45 = 0x24;
    *(uint8_t*)0x7fff001fee44 = 0x7a;
    *(uint8_t*)0x7fff001fee43 = 0xdb;
    *(uint8_t*)0x7fff001fee42 = 0x9f;
    *(uint8_t*)0x7fff001fee41 = 0x3a;
    *(uint64_t*)0x7fff001fee40 = v7937;

    // 0x140bc6dba: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t497;
    *(uint8_t*)0x7fff001fee4e = t498;
    *(uint8_t*)0x7fff001fee4d = t499;
    *(uint8_t*)0x7fff001fee4c = t500;
    *(uint8_t*)0x7fff001fee4b = t501;
    *(uint8_t*)0x7fff001fee4a = t502;
    *(uint8_t*)0x7fff001fee49 = t503;
    *(uint64_t*)0x7fff001fee48 = v8277;

    // 0x140bc6dca: cmp qword ptr [rbp - 0x150], 0
    *(bytes<0>*)<sym> = v6226;

    // 0x140bc6e0f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8372;

    // 0x140bc6e19: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x89;
    *(uint8_t*)0x7fff001fed6e = 0x38;
    *(uint8_t*)0x7fff001fed6d = 0x92;
    *(uint8_t*)0x7fff001fed6c = 0x24;
    *(uint8_t*)0x7fff001fed6b = 0x3e;
    *(uint8_t*)0x7fff001fed6a = 0x62;
    *(uint8_t*)0x7fff001fed69 = 0x75;
    *(uint64_t*)0x7fff001fed68 = v8387;

    // 0x140bc6e31: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8416;

    // 0x140bc6e8d: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8534;

    // 0x140bc6ebf: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t504;
    *(uint8_t*)0x7fff001feece = t505;
    *(uint8_t*)0x7fff001feecd = t506;
    *(uint8_t*)0x7fff001feecc = t507;
    *(uint8_t*)0x7fff001feecb = t508;
    *(uint8_t*)0x7fff001feeca = t509;
    *(uint8_t*)0x7fff001feec9 = t510;
    *(uint64_t*)0x7fff001feec8 = v8610;

    // 0x140bc6f57: mov qword ptr [r13 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t511;
    *(uint8_t*)0x7fff001fef2e = t512;
    *(uint8_t*)0x7fff001fef2d = t513;
    *(uint8_t*)0x7fff001fef2c = t514;
    *(uint8_t*)0x7fff001fef2b = t515;
    *(uint8_t*)0x7fff001fef2a = t516;
    *(uint8_t*)0x7fff001fef29 = t517;
    *(uint64_t*)0x7fff001fef28 = v8820;

    // 0x140bc7016: mov qword ptr [rdx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9058;

    // 0x140bc7039: and eax, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x140bc70b8: mov qword ptr [r9 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t519;
    *(uint8_t*)0x7fff001fefb6 = t520;
    *(uint8_t*)0x7fff001fefb5 = t521;
    *(uint8_t*)0x7fff001fefb4 = t522;
    *(uint8_t*)0x7fff001fefb3 = t523;
    *(uint8_t*)0x7fff001fefb2 = t524;
    *(uint8_t*)0x7fff001fefb1 = t525;
    *(uint64_t*)0x7fff001fefb0 = v9266;

    // 0x140bc70cc: mov edx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t468;

    // 0x140bc70d5: mov r13d, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t461;

    // 0x140bc70d9: and r13d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t526;

    // 0x140bc70fe: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xec;
    *(uint8_t*)0x7fff001fedc6 = 0x77;
    *(uint8_t*)0x7fff001fedc5 = 0xb1;
    *(uint8_t*)0x7fff001fedc4 = 0xbc;
    *(uint8_t*)0x7fff001fedc3 = 0xa1;
    *(uint8_t*)0x7fff001fedc2 = 0xe1;
    *(uint8_t*)0x7fff001fedc1 = 0xa0;
    *(uint64_t*)0x7fff001fedc0 = v9337;

    // 0x140bc7138: mov eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t484;

    // 0x140bc713e: mov r15d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t481;

    // 0x140bc7145: and r15d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t527;

    // 0x140bc716d: mov ebx, esi
    *(bytes<0>*)<sym> = t528;

    // 0x140bc716f: sub ebx, r10d
    *(bytes<0>*)<sym> = t529;

    // 0x140bc719d: mov dword ptr [r10 + 0x198], ebx
    *(uint32_t*)0x7fff001fefd8 = 0x88db23b9;

    // 0x140bc71da: sub esi, r12d
    *(bytes<0>*)<sym> = t530;

    // 0x140bc71fb: mov dword ptr [r10 + 0x19c], esi
    *(uint32_t*)0x7fff001fefdc = 0xa23709bf;

    // 0x140bc7220: mov dword ptr [r10 + 0x1a0], edi
    *(uint32_t*)0x7fff001fefe0 = 0xa1c1b02c;

    // 0x140bc7246: mov dword ptr [r10 + 0x1a4], ecx
    *(uint32_t*)0x7fff001fefe4 = 0xec7731bd;

    // 0x140bc7281: mov dword ptr [r12 + 0x1a8], edi
    *(uint32_t*)0x7fff001fefe8 = 0x403ab9c2;

    // 0x140bc72b9: mov dword ptr [r12 + 0x1ac], edi
    *(uint32_t*)0x7fff001fefec = 0x1;

    // 0x140bc72d9: sub ecx, esi
    *(bytes<0>*)<sym> = t531;

    // 0x140bc72de: add ecx, esi
    *(bytes<0>*)<sym> = t532;

    // 0x140bc72e0: mov dword ptr [r12 + 0x1b0], ecx
    *(uint8_t*)0x7fff001feff3 = t533;
    *(uint8_t*)0x7fff001feff2 = t534;
    *(uint8_t*)0x7fff001feff1 = t535;
    *(uint32_t*)0x7fff001feff0 = v10040;

    // 0x140bc72ec: mov dword ptr [r12 + 0x1b4], esi
    *(uint8_t*)0x7fff001feff7 = t536;
    *(uint8_t*)0x7fff001feff6 = t537;
    *(uint8_t*)0x7fff001feff5 = t538;
    *(uint8_t*)0x7fff001feff4 = t539;
    *(uint32_t*)0x7fff001feff4 = t540;

    // 0x1404810b4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x1404810b9;

    // 0x1404810c1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x1404810c5;

    // 0x14015fd15: push r15
    *(uint8_t*)0x7fff001feff7 = t541;
    *(uint8_t*)0x7fff001feff6 = t542;
    *(uint8_t*)0x7fff001feff5 = t543;
    *(uint8_t*)0x7fff001feff4 = t544;
    *(uint8_t*)0x7fff001feff3 = t545;
    *(uint8_t*)0x7fff001feff2 = t546;
    *(uint8_t*)0x7fff001feff1 = t547;
    *(uint64_t*)0x7fff001feff0 = v10304;

    // 0x14015fd17: push r14
    *(uint8_t*)0x7fff001fefef = t548;
    *(uint8_t*)0x7fff001fefee = t549;
    *(uint8_t*)0x7fff001fefed = t550;
    *(uint8_t*)0x7fff001fefec = t551;
    *(uint8_t*)0x7fff001fefeb = t552;
    *(uint8_t*)0x7fff001fefea = t553;
    *(uint8_t*)0x7fff001fefe9 = t554;
    *(uint64_t*)0x7fff001fefe8 = v10280;

    // 0x14015fd19: push r13
    *(uint8_t*)0x7fff001fefe7 = t555;
    *(uint8_t*)0x7fff001fefe6 = t556;
    *(uint8_t*)0x7fff001fefe5 = t557;
    *(uint8_t*)0x7fff001fefe4 = t558;
    *(uint8_t*)0x7fff001fefe3 = t559;
    *(uint8_t*)0x7fff001fefe2 = t560;
    *(uint8_t*)0x7fff001fefe1 = t561;
    *(uint64_t*)0x7fff001fefe0 = v10302;

    // 0x14015fd1b: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10278;

    // 0x14015fd1d: push rsi
    *(uint8_t*)0x7fff001fefd7 = t562;
    *(uint8_t*)0x7fff001fefd6 = t563;
    *(uint8_t*)0x7fff001fefd5 = t564;
    *(uint8_t*)0x7fff001fefd4 = t565;
    *(uint8_t*)0x7fff001fefd3 = t566;
    *(uint8_t*)0x7fff001fefd2 = t567;
    *(uint8_t*)0x7fff001fefd1 = t568;
    *(uint64_t*)0x7fff001fefd0 = v10288;

    // 0x14015fd1e: push rdi
    *(uint8_t*)0x7fff001fefcf = t569;
    *(uint8_t*)0x7fff001fefce = t570;
    *(uint8_t*)0x7fff001fefcd = t571;
    *(uint8_t*)0x7fff001fefcc = t572;
    *(uint8_t*)0x7fff001fefcb = t573;
    *(uint8_t*)0x7fff001fefca = t574;
    *(uint8_t*)0x7fff001fefc9 = t575;
    *(uint64_t*)0x7fff001fefc8 = v10320;

    // 0x14015fd1f: push rbp
    *(uint8_t*)0x7fff001fefc7 = t576;
    *(uint8_t*)0x7fff001fefc6 = t577;
    *(uint8_t*)0x7fff001fefc5 = t578;
    *(uint8_t*)0x7fff001fefc4 = t579;
    *(uint8_t*)0x7fff001fefc3 = t580;
    *(uint8_t*)0x7fff001fefc2 = t581;
    *(uint8_t*)0x7fff001fefc1 = t582;
    *(uint64_t*)0x7fff001fefc0 = v10310;

    // 0x14015fd20: push rbx
    *(uint8_t*)0x7fff001fefbf = t583;
    *(uint8_t*)0x7fff001fefbe = t584;
    *(uint8_t*)0x7fff001fefbd = t585;
    *(uint8_t*)0x7fff001fefbc = t586;
    *(uint8_t*)0x7fff001fefbb = t587;
    *(uint8_t*)0x7fff001fefba = t588;
    *(uint8_t*)0x7fff001fefb9 = t589;
    *(uint64_t*)0x7fff001fefb8 = v10318;

    // 0x14015fd81: cmp r15, qword ptr [rsi + 0x10]
    *(bytes<0>*)<sym> = v10527;

    // 0x14015fdb1: mov ecx, r14d
    *(bytes<0>*)<sym> = t590;

    // 0x14015fdf4: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x15;
    *(uint8_t*)0x7fff001fef89 = 0xfd;
    *(uint64_t*)0x7fff001fef88 = 0x14015fdf7;

    // 0xf2f3326b645e2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xf2f3326b645e2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xf2f3326b645e2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xf2f3326b645e2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xf2f3326b645e2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xf2f3326b645e2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xf2f3326b645e2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xf2f3326b645e2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xf2f3326b645e2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xf2f3326b645e2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xf2f3326b645e2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xf2f3326b645e300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xf2f3326b645e302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xf2f3326b645e304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xf2f3326b645e306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xf2f3326b645e308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xf2f3326b645e30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xf2f3326b645e30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xf2f3326b645e30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xf2f3326b645e310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xf2f3326b645e312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xf2f3326b645e314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0xf2f3326b645e316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0xf2f3326b645e318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0xf2f3326b645e31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0xf2f3326b645e31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xf2f3326b645e31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xf2f3326b645e320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xf2f3326b645e322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0xf2f3326b645e324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xf2f3326b645e326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xf2f3326b645e328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xf2f3326b645e32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xf2f3326b645e32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xf2f3326b645e32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0xf2f3326b645e330: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0xf2f3326b645e332: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0xf2f3326b645e334: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xf2f3326b645e336: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0xf2f3326b645e338: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0xf2f3326b645e33a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;
```
