# Devirtualized pseudocode — chain driver_14043df57

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043df57` |
| seed | `0xe81d3b283d6f3b8e` |
| insns_emulated | `1594` |
| expected_insns | `1533` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140395c00` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1387 |
| raw mem_writes | 1874 |
| stmts after lifting | 3261 |
| constant-only writes before fold | 1714 |
| constant-only writes after fold  | 1714 |
| byte-stores coalesced | 193 |
| stmts killed by DCE | 1211 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3375 - v3570)
    t2 = (v3585 + v3577)
    t3 = (v4357 ^ v4353)
    t4 = (v4359 * v4353)
    t5 = (v4370 >> 0x3c)
    t6 = (v4379 >> 0x20)
    t7 = (v4381 >> (zext<64>(extract<7:0>(v4372)) & 0x3f))
    t8 = (v4397 ^ v4395)
    t9 = (v4399 * v4395)
   t10 = (v4410 >> 0x3c)
   t11 = (v4419 >> 0x20)
   t12 = (v4421 >> (zext<64>(extract<7:0>(v4412)) & 0x3f))
   t13 = (v4388 ^ v4366)
   t14 = (v4435 * v4353)
   t15 = (v4428 ^ v4406)
   t16 = (v4446 * v4395)
   t17 = (v4442 ^ v4453)
   t18 = (v4464 + v4457)
   t19 = (v4487 ^ v4485)
   t20 = (v4489 * v4485)
   t21 = (v4500 >> 0x3c)
   t22 = (v4509 >> 0x20)
   t23 = (v4511 >> (zext<64>(extract<7:0>(v4502)) & 0x3f))
   t24 = (v4518 ^ v4496)
   t25 = (v4525 * v4485)
   t26 = (v4532 ^ v4453)
   t27 = (v4543 ^ v4536)
   t28 = (v4554 ^ v4552)
   t29 = (v4556 * v4552)
   t30 = (v4567 >> 0x3c)
   t31 = (v4576 >> 0x20)
   t32 = (v4578 >> (zext<64>(extract<7:0>(v4569)) & 0x3f))
   t33 = (v4585 ^ v4563)
   t34 = (v4592 * v4552)
   t35 = (v4599 ^ v4453)
   t36 = (v4610 ^ v4603)
   t37 = (v4612 | v4545)
   t38 = concat(0x0, ((v4728 == 1) ? 0x1 : 0x0))
   t39 = (v4734 ^ v4732)
   t40 = (v4736 * v4732)
   t41 = (v4747 >> 0x3c)
   t42 = (v4756 >> 0x20)
   t43 = zext<?>(v4765)
   t44 = (v4758 >> (zext<64>(extract<7:0>(v4749)) & 0x3f))
   t45 = (v4768 ^ v4743)
   t46 = (v4799 * v4732)
   t47 = (v4806 ^ v4453)
   t48 = concat(0x0, ((v4825 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4831)
   t50 = (v4832 * v4466)
   t51 = (v4882 ^ v4878)
   t52 = (v4884 * v4878)
   t53 = (v4895 >> 0x3c)
   t54 = (v4904 >> 0x20)
   t55 = (v4906 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
   t56 = (v4913 ^ v4891)
   t57 = (v4931 * v4878)
   t58 = (v4944 ^ v4942)
   t59 = (v4948 * v4942)
   t60 = (v4959 >> 0x3c)
   t61 = (v4968 >> 0x20)
   t62 = (v4970 >> (zext<64>(extract<7:0>(v4961)) & 0x3f))
   t63 = (v4977 ^ v4955)
   t64 = (v4984 * v4942)
   t65 = (v4991 ^ v4938)
   t66 = (v5002 ^ v4995)
   t67 = (v5026 ^ v5024)
   t68 = (v5028 * v5024)
   t69 = (v5039 >> 0x3c)
   t70 = (v5048 >> 0x20)
   t71 = (v5050 >> (zext<64>(extract<7:0>(v5041)) & 0x3f))
   t72 = (v5057 ^ v5035)
   t73 = (v5064 * v5024)
   t74 = (v5071 ^ v4938)
   t75 = (v5082 ^ v5075)
   t76 = (v5148 - v4843)
   t77 = (v5175 | v5084)
   t78 = concat(extract<63:8>(v5084), ((v5182 == 1) ? 0x1 : 0x0))
   t79 = (v5188 ^ v5186)
   t80 = (v5192 * v5186)
   t81 = (v5203 >> 0x3c)
   t82 = (v5212 >> 0x20)
   t83 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t84 = (v5221 ^ v5199)
   t85 = (v5245 * v5186)
   t86 = concat(0x0, (0x1 & ((v5182 == 1) ? 0x1 : 0x0)))
   t87 = (v5252 ^ v4938)
   t88 = (v5270 ^ v5263)
   t89 = concat(0x0, ((v5277 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v5295)
   t91 = zext<?>(v5298)
   t92 = (v5321 ^ v5319)
   t93 = (v5323 * v5319)
   t94 = (v5334 >> 0x3c)
   t95 = (v5343 >> 0x20)
   t96 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
   t97 = (v5352 ^ v5330)
   t98 = (v5359 * v5319)
   t99 = (v5366 ^ v4938)
  t100 = (v5150 + v5171)
  t101 = (v5390 - v5388)
  t102 = (v5400 + v5392)
  t103 = (v5414 ^ v5410)
  t104 = (v5416 * v5410)
  t105 = (v5427 >> 0x3c)
  t106 = (v5436 >> 0x20)
  t107 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
  t108 = (v5445 ^ v5423)
  t109 = (v5461 ^ v5459)
  t110 = (v5463 * v5459)
  t111 = (v5474 >> 0x3c)
  t112 = (v5483 >> 0x20)
  t113 = (v5485 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
  t114 = (v5452 * v5410)
  t115 = (v5492 ^ v5470)
  t116 = (v5503 * v5459)
  t117 = (v5510 ^ v5499)
  t118 = (v5523 ^ v5521)
  t119 = (v5525 * v5521)
  t120 = (v5536 >> 0x3c)
  t121 = (v5545 >> 0x20)
  t122 = (v5547 >> (zext<64>(extract<7:0>(v5538)) & 0x3f))
  t123 = (v5561 ^ v5514)
  t124 = (v5554 ^ v5532)
  t125 = (v5570 * v5521)
  t126 = (v5577 ^ v5499)
  t127 = (v5588 ^ v5581)
  t128 = (v5590 | v5563)
  t129 = (v5606 ^ v5604)
  t130 = (v5608 * v5604)
  t131 = (v5619 >> 0x3c)
  t132 = (v5628 >> 0x20)
  t133 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
  t134 = (v5637 ^ v5615)
  t135 = (v5644 * v5604)
  t136 = (v5651 ^ v5499)
  t137 = (v5662 ^ v5655)
  t138 = (v5402 * v5306)
  t139 = (v5388 + v5671)
  t140 = (v5694 - v5686)
  t141 = (v5664 | v5597)
  t142 = concat(0x0, ((v5744 == 0) ? 0x1 : 0x0))
  t143 = zext<?>(v5797)
  t144 = zext<?>(v5805)
  t145 = (v5671 + v5171)
  t146 = (v5835 - v4843)
  t147 = (v5858 - v5842)
  t148 = (v5860 - v5728)
  t149 = (v5868 + v5876)
  t150 = (v5890 ^ v5886)
  t151 = (v5892 * v5886)
  t152 = (v5903 >> 0x3c)
  t153 = (v5912 >> 0x20)
  t154 = (v5914 >> (zext<64>(extract<7:0>(v5905)) & 0x3f))
  t155 = (v5878 * v5806)
  t156 = (v5728 + v5928)
  t157 = (v5934 - v5686)
  t158 = (v5936 - v5932)
  t159 = (v5921 ^ v5899)
  t160 = (v5952 * v5886)
  t161 = (v5965 ^ v5963)
  t162 = (v5967 * v5963)
  t163 = (v5978 >> 0x3c)
  t164 = (v5987 >> 0x20)
  t165 = (v5989 >> (zext<64>(extract<7:0>(v5980)) & 0x3f))
  t166 = (v5996 ^ v5974)
  t167 = (v6003 * v5963)
  t168 = (v6010 ^ v5959)
  t169 = (v6021 ^ v6014)
  t170 = (v6032 ^ v6030)
  t171 = (v6034 * v6030)
  t172 = (v6045 >> 0x3c)
  t173 = (v6054 >> 0x20)
  t174 = (v6056 >> (zext<64>(extract<7:0>(v6047)) & 0x3f))
  t175 = (v6063 ^ v6041)
  t176 = (v6070 * v6030)
  t177 = (v6077 ^ v5959)
  t178 = (v6088 ^ v6081)
  t179 = (v6090 | v6023)
  t180 = concat(0x0, ((v6132 == 1) ? 0x1 : 0x0))
  t181 = (v6145 ^ v6143)
  t182 = (v6147 * v6143)
  t183 = (v6158 >> 0x3c)
  t184 = (v6167 >> 0x20)
  t185 = (v6169 >> (zext<64>(extract<7:0>(v6160)) & 0x3f))
  t186 = (v6176 ^ v6154)
  t187 = (v6183 * v6143)
  t188 = (v6190 ^ v5959)
  t189 = concat(0x0, ((v6216 == 1) ? 0x1 : 0x0))
  t190 = (v5888 ^ v6222)
  t191 = (v6224 * v6222)
  t192 = (v6235 >> 0x3c)
  t193 = (v6244 >> 0x20)
  t194 = (v6246 >> (zext<64>(extract<7:0>(v6237)) & 0x3f))
  t195 = (v6253 ^ v6231)
  t196 = (v6269 * v6222)
  t197 = (v6276 ^ v5959)
  t198 = (v6287 - v5686)
  t199 = (v6289 - v5728)
  t200 = (v6297 - v5928)
  t201 = (v6321 + v6313)
  t202 = (v6331 + v6333)
  t203 = (v5842 + v6335)
  t204 = (v6354 + v5932)
  t205 = (v6370 + v6384)
  t206 = (v6417 * v6474)
  t207 = (v6517 - v6515)
  t208 = (v6519 - v6508)
  t209 = (v6537 + v6535)
  t210 = (v6539 * v6474)
  t211 = (v6557 + v6565)
  t212 = (v6597 - v6599)
  t213 = (v6609 * v6601)
  t214 = (v6628 - v6599)
  t215 = (v6635 - v6620)
  t216 = (v6651 + v6643)
  t217 = (v6703 - v6696)
  t218 = (v6713 + v6705)
  t219 = (v6715 * v6474)
  t220 = (v6729 + v6723)
  t221 = (v6769 + v6599)
  t222 = (v6794 | v5004)
  t223 = (v6796 | v5084)
  t224 = concat(extract<63:8>(v6777), ((v6829 == 0) ? 0x1 : 0x0))
  t225 = concat(extract<63:8>(v6777), (((v6829 == 0) ? 0x1 : 0x0) & 0xc4))
  t226 = zext<?>(v6933)
  t227 = zext<?>(v6938)
  t228 = (v6939 * v6805)
  t229 = (v6952 + v6280)
  t230 = (v6960 - v6946)
  t231 = (v6978 + v6976)
  t232 = (v6946 + v6787)
  t233 = (v6996 + v6988)
  t234 = (v7033 - v4843)
  t235 = (v7043 + v7035)
  t236 = (v7035 + v5370)
  t237 = (v7053 - v7063)
  t238 = (v7075 + v7067)
  t239 = (v7077 * v7085)
  t240 = (v5850 - v7063)
  t241 = (v7091 - v7087)
  t242 = (v7099 + v7107)
  t243 = (v7063 + v6335)
  t244 = (v7117 + v7087)
  t245 = (v7133 + v7125)
  t246 = (v7109 * v6936)
  t247 = (v7135 + v7143)
  t248 = (v7166 | v7061)
  t249 = (v7175 * v7168)
  t250 = (v7183 * v7168)
  t251 = (v7195 + v7191)
  t252 = (v7191 - v7205)
  t253 = (v7217 * v6936)
  t254 = (v7209 - v7219)
  t255 = (v7231 + v7223)
  t256 = (v7245 + v7253)
  t257 = (v7255 + 0x2d0b)
  t258 = (v7177 + v7031)
  t259 = (v7275 + v7205)
  t260 = (v7283 + v7219)
  t261 = (v7315 + v7307)
  t262 = (v7317 + v6833)
  t263 = concat(0x0, (((~(v7385) & ~(v7389)) == 1) ? 0x1 : 0x0))
  t264 = (v7393 ^ v7372)
  t265 = (v7395 + v7404)
  t266 = (v7420 + v7412)
  t267 = (v7432 ^ v7372)
  t268 = (v7441 + v7434)
  t269 = (v7462 ^ v7372)
  t270 = (v7464 + v7404)
  t271 = (v7530 + v7482)
  t272 = (v7430 * v7391)
  t273 = (v7540 * v7391)
  t274 = zext<?>(v8085)
  t275 = zext<?>(v8088)
  t276 = (v8098 * v8089)
  t277 = (v8342 - v8106)
  t278 = (v8358 + v8350)
  t279 = (v8370 + v8106)
  t280 = (v8386 + v8378)
  t281 = (v8172 - v8408)
  t282 = (v8410 * v8418)
  t283 = (v8425 + v8408)
  t284 = (v8470 ^ v7372)
  t285 = (v8479 + v8472)
  t286 = (v8368 + v8504)
  t287 = (v8514 + v8506)
  t288 = (v8543 * v8418)
  t289 = (v8545 + v8504)
  t290 = (v8557 + v8549)
  t291 = (v8559 + v8400)
  t292 = (v6914 + v8587)
  t293 = zext<?>(v8673)
  t294 = zext<?>(v8734)
  t295 = zext<?>(v8825)
  t296 = zext<?>(v8886)
  t297 = zext<?>(v8917)
  t298 = zext<?>(v8948)
  t299 = zext<?>(v9129)
  t300 = zext<?>(v9220)
  t301 = zext<?>(v9281)
  t302 = zext<?>(v9372)
  t303 = (v8593 + v8587)
  t304 = (v9395 & 0xfffffffffffffff0)
  t305 = (v9406 - 0x8)
  t306 = (v9425 + v9423)
  t307 = (v9446 + v9423)
  t308 = (v9427 + 0x140003dc3)
  t309 = (v9475 + v9467)
  t310 = (v9413 - 0x8)
  t311 = (v9487 - 0x48)
  t312 = concat(0x0, (((~(v9526) & ~(v9530)) == 1) ? 0x1 : 0x0))
  t313 = (v9534 ^ v9513)
  t314 = (0xffffffffffffffb8 + v9499)
  t315 = (v9509 - v9543)
  t316 = (v9536 + v9545)
  t317 = (v9561 + v9553)
  t318 = (v9573 ^ v9513)
  t319 = (v9582 + v9575)
  t320 = (v9603 ^ v9513)
  t321 = (v9605 + v9545)
  t322 = (v9671 + v9623)
  t323 = (v9571 * v9532)
  t324 = (v9681 * v9532)
  t325 = zext<?>(v10226)
  t326 = zext<?>(v10229)
  t327 = (v10239 * v10230)
  t328 = (v10483 - v10247)
  t329 = (v10499 + v10491)
  t330 = (v10511 + v10247)
  t331 = (v10527 + v10519)
  t332 = (v10551 * v10559)
  t333 = (v10611 ^ v9513)
  t334 = (v10620 + v10613)
  t335 = (v10509 + v10645)
  t336 = (v10655 + v10647)
  t337 = (v10684 * v10559)
  t338 = (v10686 + v10645)
  t339 = (v10698 + v10690)
  t340 = (v10700 + v10541)
  t341 = (v9501 + 0x48)
  t342 = (v10716 + 0x8)
  t343 = (v10728 - 0x8)
  t344 = (v10730 + 0x8)
  t345 = (0x1c0 + v10805)
  t346 = (v10806 + 0x8)
  t347 = extract<63:56>(v2048)
  t348 = extract<55:48>(v2048)
  t349 = extract<47:40>(v2048)
  t350 = extract<39:32>(v2048)
  t351 = extract<31:24>(v2048)
  t352 = extract<23:16>(v2048)
  t353 = extract<15:8>(v2048)
  t354 = extract<63:56>(v2050)
  t355 = extract<55:48>(v2050)
  t356 = extract<47:40>(v2050)
  t357 = extract<39:32>(v2050)
  t358 = extract<31:24>(v2050)
  t359 = extract<23:16>(v2050)
  t360 = extract<15:8>(v2050)
  t361 = extract<63:56>(v2054)
  t362 = extract<55:48>(v2054)
  t363 = extract<47:40>(v2054)
  t364 = extract<39:32>(v2054)
  t365 = extract<31:24>(v2054)
  t366 = extract<23:16>(v2054)
  t367 = extract<15:8>(v2054)
  t368 = extract<63:56>(v2058)
  t369 = extract<55:48>(v2058)
  t370 = extract<47:40>(v2058)
  t371 = extract<39:32>(v2058)
  t372 = extract<31:24>(v2058)
  t373 = extract<23:16>(v2058)
  t374 = extract<15:8>(v2058)
  t375 = extract<63:56>(v2056)
  t376 = extract<55:48>(v2056)
  t377 = extract<47:40>(v2056)
  t378 = extract<39:32>(v2056)
  t379 = extract<31:24>(v2056)
  t380 = extract<23:16>(v2056)
  t381 = extract<15:8>(v2056)
  t382 = extract<63:56>(v2051)
  t383 = extract<55:48>(v2051)
  t384 = extract<47:40>(v2051)
  t385 = extract<39:32>(v2051)
  t386 = extract<31:24>(v2051)
  t387 = extract<23:16>(v2051)
  t388 = extract<15:8>(v2051)
  t389 = extract<63:56>(v2053)
  t390 = extract<55:48>(v2053)
  t391 = extract<47:40>(v2053)
  t392 = extract<39:32>(v2053)
  t393 = extract<31:24>(v2053)
  t394 = extract<23:16>(v2053)
  t395 = extract<15:8>(v2053)
  t396 = extract<63:56>(v2055)
  t397 = extract<55:48>(v2055)
  t398 = extract<47:40>(v2055)
  t399 = extract<39:32>(v2055)
  t400 = extract<31:24>(v2055)
  t401 = extract<23:16>(v2055)
  t402 = extract<15:8>(v2055)
  t403 = extract<63:56>(v2057)
  t404 = extract<55:48>(v2057)
  t405 = extract<47:40>(v2057)
  t406 = extract<39:32>(v2057)
  t407 = extract<31:24>(v2057)
  t408 = extract<23:16>(v2057)
  t409 = extract<15:8>(v2057)
  t410 = extract<63:56>(v2403)
  t411 = extract<55:48>(v2403)
  t412 = extract<47:40>(v2403)
  t413 = extract<39:32>(v2403)
  t414 = extract<31:24>(v2403)
  t415 = extract<23:16>(v2403)
  t416 = extract<15:8>(v2403)
  t417 = extract<63:56>(v2059)
  t418 = extract<55:48>(v2059)
  t419 = extract<47:40>(v2059)
  t420 = extract<39:32>(v2059)
  t421 = extract<31:24>(v2059)
  t422 = extract<23:16>(v2059)
  t423 = extract<15:8>(v2059)
  t424 = extract<63:56>(v2049)
  t425 = extract<55:48>(v2049)
  t426 = extract<47:40>(v2049)
  t427 = extract<39:32>(v2049)
  t428 = extract<31:24>(v2049)
  t429 = extract<23:16>(v2049)
  t430 = extract<15:8>(v2049)
  t431 = extract<63:56>(v3349)
  t432 = extract<55:48>(v3349)
  t433 = extract<47:40>(v3349)
  t434 = extract<39:32>(v3349)
  t435 = extract<31:24>(v3349)
  t436 = extract<23:16>(v3349)
  t437 = extract<15:8>(v3349)
  t438 = extract<63:56>(v3362)
  t439 = extract<55:48>(v3362)
  t440 = extract<47:40>(v3362)
  t441 = extract<39:32>(v3362)
  t442 = extract<31:24>(v3362)
  t443 = extract<23:16>(v3362)
  t444 = extract<15:8>(v3362)
  t445 = extract<63:56>(v3375)
  t446 = extract<55:48>(v3375)
  t447 = extract<47:40>(v3375)
  t448 = extract<39:32>(v3375)
  t449 = extract<31:24>(v3375)
  t450 = extract<23:16>(v3375)
  t451 = extract<15:8>(v3375)
  t452 = extract<63:56>(v3390)
  t453 = extract<55:48>(v3390)
  t454 = extract<47:40>(v3390)
  t455 = extract<39:32>(v3390)
  t456 = extract<31:24>(v3390)
  t457 = extract<23:16>(v3390)
  t458 = extract<15:8>(v3390)
  t459 = extract<63:56>(v3403)
  t460 = extract<55:48>(v3403)
  t461 = extract<47:40>(v3403)
  t462 = extract<39:32>(v3403)
  t463 = extract<31:24>(v3403)
  t464 = extract<23:16>(v3403)
  t465 = extract<15:8>(v3403)
  t466 = extract<63:56>(v3416)
  t467 = extract<55:48>(v3416)
  t468 = extract<47:40>(v3416)
  t469 = extract<39:32>(v3416)
  t470 = extract<31:24>(v3416)
  t471 = extract<23:16>(v3416)
  t472 = extract<15:8>(v3416)
  t473 = extract<63:56>(v4466)
  t474 = extract<55:48>(v4466)
  t475 = extract<47:40>(v4466)
  t476 = extract<39:32>(v4466)
  t477 = extract<31:24>(v4466)
  t478 = extract<23:16>(v4466)
  t479 = extract<15:8>(v4466)
  t480 = extract<31:0>(v4749)
  t481 = (v4810 - v4817)
  t482 = (extract<31:0>(v4829) & extract<31:0>(v4730))
  t483 = extract<63:56>(v5004)
  t484 = extract<55:48>(v5004)
  t485 = extract<47:40>(v5004)
  t486 = extract<39:32>(v5004)
  t487 = extract<31:24>(v5004)
  t488 = extract<23:16>(v5004)
  t489 = extract<15:8>(v5004)
  t490 = extract<63:56>(v5084)
  t491 = extract<55:48>(v5084)
  t492 = extract<47:40>(v5084)
  t493 = extract<39:32>(v5084)
  t494 = extract<31:24>(v5084)
  t495 = extract<23:16>(v5084)
  t496 = extract<15:8>(v5084)
  t497 = extract<63:56>(v4843)
  t498 = extract<55:48>(v4843)
  t499 = extract<47:40>(v4843)
  t500 = extract<39:32>(v4843)
  t501 = extract<31:24>(v4843)
  t502 = extract<23:16>(v4843)
  t503 = extract<15:8>(v4843)
  t504 = extract<63:56>(v5272)
  t505 = extract<55:48>(v5272)
  t506 = extract<47:40>(v5272)
  t507 = extract<39:32>(v5272)
  t508 = extract<31:24>(v5272)
  t509 = extract<23:16>(v5272)
  t510 = extract<15:8>(v5272)
  t511 = (0x1 & ((v5182 == 1) ? 0x1 : 0x0))
  t512 = zext<?>(v5294)
  t513 = (extract<31:0>(v5292) & v5295)
  t514 = extract<63:56>(v5299)
  t515 = extract<55:48>(v5299)
  t516 = extract<47:40>(v5299)
  t517 = extract<39:32>(v5299)
  t518 = extract<31:24>(v5298)
  t519 = extract<23:16>(v5298)
  t520 = extract<15:8>(v5298)
  t521 = extract<63:56>(v5370)
  t522 = extract<55:48>(v5370)
  t523 = extract<47:40>(v5370)
  t524 = extract<39:32>(v5370)
  t525 = extract<31:24>(v5370)
  t526 = extract<23:16>(v5370)
  t527 = extract<15:8>(v5370)
  t528 = extract<63:56>(v5686)
  t529 = extract<55:48>(v5686)
  t530 = extract<47:40>(v5686)
  t531 = extract<39:32>(v5686)
  t532 = extract<31:24>(v5686)
  t533 = extract<23:16>(v5686)
  t534 = extract<15:8>(v5686)
  t535 = (extract<31:0>(v5746) & 0x1)
  t536 = (v5797 & 0x1)
  t537 = extract<63:56>(v5806)
  t538 = extract<55:48>(v5806)
  t539 = extract<47:40>(v5806)
  t540 = extract<39:32>(v5806)
  t541 = extract<31:24>(v5805)
  t542 = extract<23:16>(v5805)
  t543 = extract<15:8>(v5805)
  t544 = (v6194 - v6201)
  t545 = extract<63:56>(v6335)
  t546 = extract<55:48>(v6335)
  t547 = extract<47:40>(v6335)
  t548 = extract<39:32>(v6335)
  t549 = extract<31:24>(v6335)
  t550 = extract<23:16>(v6335)
  t551 = extract<15:8>(v6335)
  t552 = extract<63:56>(v6394)
  t553 = extract<55:48>(v6394)
  t554 = extract<47:40>(v6394)
  t555 = extract<39:32>(v6394)
  t556 = extract<31:24>(v6394)
  t557 = extract<23:16>(v6394)
  t558 = extract<15:8>(v6394)
  t559 = extract<63:56>(v6485)
  t560 = extract<55:48>(v6485)
  t561 = extract<47:40>(v6485)
  t562 = extract<39:32>(v6485)
  t563 = extract<31:24>(v6485)
  t564 = extract<23:16>(v6485)
  t565 = extract<15:8>(v6485)
  t566 = extract<63:56>(v6833)
  t567 = extract<55:48>(v6833)
  t568 = extract<47:40>(v6833)
  t569 = extract<39:32>(v6833)
  t570 = extract<31:24>(v6833)
  t571 = extract<23:16>(v6833)
  t572 = extract<15:8>(v6833)
  t573 = extract<63:56>(v6846)
  t574 = extract<55:48>(v6846)
  t575 = extract<47:40>(v6846)
  t576 = extract<39:32>(v6846)
  t577 = extract<31:24>(v6846)
  t578 = extract<23:16>(v6846)
  t579 = extract<15:8>(v6846)
  t580 = extract<63:56>(v6569)
  t581 = extract<55:48>(v6569)
  t582 = extract<47:40>(v6569)
  t583 = extract<39:32>(v6569)
  t584 = extract<31:24>(v6569)
  t585 = extract<23:16>(v6569)
  t586 = extract<15:8>(v6569)
  t587 = extract<63:56>(v6761)
  t588 = extract<55:48>(v6761)
  t589 = extract<47:40>(v6761)
  t590 = extract<39:32>(v6761)
  t591 = extract<31:24>(v6761)
  t592 = extract<23:16>(v6761)
  t593 = extract<15:8>(v6761)
  t594 = extract<63:56>(v6737)
  t595 = extract<55:48>(v6737)
  t596 = extract<47:40>(v6737)
  t597 = extract<39:32>(v6737)
  t598 = extract<31:24>(v6737)
  t599 = extract<23:16>(v6737)
  t600 = extract<15:8>(v6737)
  t601 = extract<63:56>(v6777)
  t602 = extract<55:48>(v6777)
  t603 = extract<47:40>(v6777)
  t604 = extract<39:32>(v6777)
  t605 = extract<31:24>(v6777)
  t606 = extract<23:16>(v6777)
  t607 = extract<15:8>(v6777)
  t608 = (((v6829 == 0) ? 0x1 : 0x0) & 0xc4)
  t609 = zext<?>(v6932)
  t610 = (v6933 | v5805)
  t611 = extract<63:56>(v7012)
  t612 = extract<55:48>(v7012)
  t613 = extract<47:40>(v7012)
  t614 = extract<39:32>(v7012)
  t615 = extract<31:24>(v7012)
  t616 = extract<23:16>(v7012)
  t617 = extract<15:8>(v7012)
  t618 = extract<63:56>(v7147)
  t619 = extract<55:48>(v7147)
  t620 = extract<47:40>(v7147)
  t621 = extract<39:32>(v7147)
  t622 = extract<31:24>(v7147)
  t623 = extract<23:16>(v7147)
  t624 = extract<15:8>(v7147)
  t625 = extract<63:56>(v7341)
  t626 = extract<55:48>(v7341)
  t627 = extract<47:40>(v7341)
  t628 = extract<39:32>(v7341)
  t629 = extract<31:24>(v7341)
  t630 = extract<23:16>(v7341)
  t631 = extract<15:8>(v7341)
  t632 = (v7372 - v7374)
  t633 = extract<63:56>(v7443)
  t634 = extract<55:48>(v7443)
  t635 = extract<47:40>(v7443)
  t636 = extract<39:32>(v7443)
  t637 = extract<31:24>(v7443)
  t638 = extract<23:16>(v7443)
  t639 = extract<15:8>(v7443)
  t640 = extract<63:56>(v7372)
  t641 = extract<55:48>(v7372)
  t642 = extract<47:40>(v7372)
  t643 = extract<39:32>(v7372)
  t644 = extract<31:24>(v7372)
  t645 = extract<23:16>(v7372)
  t646 = extract<15:8>(v7372)
  t647 = extract<63:56>(v7735)
  t648 = extract<55:48>(v7735)
  t649 = extract<47:40>(v7735)
  t650 = extract<39:32>(v7735)
  t651 = extract<31:24>(v7735)
  t652 = extract<23:16>(v7735)
  t653 = extract<15:8>(v7735)
  t654 = extract<63:56>(v7750)
  t655 = extract<55:48>(v7750)
  t656 = extract<47:40>(v7750)
  t657 = extract<39:32>(v7750)
  t658 = extract<31:24>(v7750)
  t659 = extract<23:16>(v7750)
  t660 = extract<15:8>(v7750)
  t661 = extract<31:0>(v7372)
  t662 = (v8085 & extract<31:0>(v7391))
  t663 = extract<63:56>(v8159)
  t664 = extract<55:48>(v8159)
  t665 = extract<47:40>(v8159)
  t666 = extract<39:32>(v8159)
  t667 = extract<31:24>(v8159)
  t668 = extract<23:16>(v8159)
  t669 = extract<15:8>(v8159)
  t670 = extract<63:56>(v8187)
  t671 = extract<55:48>(v8187)
  t672 = extract<47:40>(v8187)
  t673 = extract<39:32>(v8187)
  t674 = extract<31:24>(v8187)
  t675 = extract<23:16>(v8187)
  t676 = extract<15:8>(v8187)
  t677 = extract<63:56>(v8202)
  t678 = extract<55:48>(v8202)
  t679 = extract<47:40>(v8202)
  t680 = extract<39:32>(v8202)
  t681 = extract<31:24>(v8202)
  t682 = extract<23:16>(v8202)
  t683 = extract<15:8>(v8202)
  t684 = extract<63:56>(v8400)
  t685 = extract<55:48>(v8400)
  t686 = extract<47:40>(v8400)
  t687 = extract<39:32>(v8400)
  t688 = extract<31:24>(v8400)
  t689 = extract<23:16>(v8400)
  t690 = extract<15:8>(v8400)
  t691 = extract<63:56>(v8429)
  t692 = extract<55:48>(v8429)
  t693 = extract<47:40>(v8429)
  t694 = extract<39:32>(v8429)
  t695 = extract<31:24>(v8429)
  t696 = extract<23:16>(v8429)
  t697 = extract<15:8>(v8429)
  t698 = extract<63:56>(v8481)
  t699 = extract<55:48>(v8481)
  t700 = extract<47:40>(v8481)
  t701 = extract<39:32>(v8481)
  t702 = extract<31:24>(v8481)
  t703 = extract<23:16>(v8481)
  t704 = extract<15:8>(v8481)
  t705 = extract<63:56>(v8524)
  t706 = extract<55:48>(v8524)
  t707 = extract<47:40>(v8524)
  t708 = extract<39:32>(v8524)
  t709 = extract<31:24>(v8524)
  t710 = extract<23:16>(v8524)
  t711 = extract<15:8>(v8524)
  t712 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v6904, v6905, v6906, v6907, v6908, v6909, v6910, v6911)
  t713 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t714 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t715 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t716 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v6893, v6894, v6895, v6896, v6897, v6898, v6899, v6900)
  t717 = concat(v6882, v6883, v6884, v6885, v6886, v6887, v6888, v6889, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t718 = concat(v8449, v8450, v8451, v8452, v8453, v8454, v8455, v8456, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t719 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t720 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v6860, v6861, v6862, v6863, v6864, v6865, v6866, v6867)
  t721 = concat(v6849, v6850, v6851, v6852, v6853, v6854, v6855, v6856, v8438, v8439, v8440, v8441, v8442, v8443, v8444, v8445)
  t722 = extract<63:56>(v9427)
  t723 = extract<55:48>(v9427)
  t724 = extract<47:40>(v9427)
  t725 = extract<39:32>(v9427)
  t726 = extract<31:24>(v9427)
  t727 = extract<23:16>(v9427)
  t728 = extract<15:8>(v9427)
  t729 = extract<63:56>(v9448)
  t730 = extract<55:48>(v9448)
  t731 = extract<47:40>(v9448)
  t732 = extract<39:32>(v9448)
  t733 = extract<31:24>(v9448)
  t734 = extract<23:16>(v9448)
  t735 = extract<15:8>(v9448)
  t736 = extract<63:56>(v8583)
  t737 = extract<55:48>(v8583)
  t738 = extract<47:40>(v8583)
  t739 = extract<39:32>(v8583)
  t740 = extract<31:24>(v8583)
  t741 = extract<23:16>(v8583)
  t742 = extract<15:8>(v8583)
  t743 = (v9513 - v9515)
  t744 = extract<63:56>(v9584)
  t745 = extract<55:48>(v9584)
  t746 = extract<47:40>(v9584)
  t747 = extract<39:32>(v9584)
  t748 = extract<31:24>(v9584)
  t749 = extract<23:16>(v9584)
  t750 = extract<15:8>(v9584)
  t751 = extract<63:56>(v9513)
  t752 = extract<55:48>(v9513)
  t753 = extract<47:40>(v9513)
  t754 = extract<39:32>(v9513)
  t755 = extract<31:24>(v9513)
  t756 = extract<23:16>(v9513)
  t757 = extract<15:8>(v9513)
  t758 = extract<63:56>(v9876)
  t759 = extract<55:48>(v9876)
  t760 = extract<47:40>(v9876)
  t761 = extract<39:32>(v9876)
  t762 = extract<31:24>(v9876)
  t763 = extract<23:16>(v9876)
  t764 = extract<15:8>(v9876)
  t765 = extract<63:56>(v9891)
  t766 = extract<55:48>(v9891)
  t767 = extract<47:40>(v9891)
  t768 = extract<39:32>(v9891)
  t769 = extract<31:24>(v9891)
  t770 = extract<23:16>(v9891)
  t771 = extract<15:8>(v9891)
  t772 = extract<31:0>(v9513)
  t773 = (v10226 & extract<31:0>(v9532))
  t774 = extract<63:56>(v10300)
  t775 = extract<55:48>(v10300)
  t776 = extract<47:40>(v10300)
  t777 = extract<39:32>(v10300)
  t778 = extract<31:24>(v10300)
  t779 = extract<23:16>(v10300)
  t780 = extract<15:8>(v10300)
  t781 = extract<63:56>(v10343)
  t782 = extract<55:48>(v10343)
  t783 = extract<47:40>(v10343)
  t784 = extract<39:32>(v10343)
  t785 = extract<31:24>(v10343)
  t786 = extract<23:16>(v10343)
  t787 = extract<15:8>(v10343)
  t788 = extract<63:56>(v10541)
  t789 = extract<55:48>(v10541)
  t790 = extract<47:40>(v10541)
  t791 = extract<39:32>(v10541)
  t792 = extract<31:24>(v10541)
  t793 = extract<23:16>(v10541)
  t794 = extract<15:8>(v10541)
  t795 = extract<63:56>(v10570)
  t796 = extract<55:48>(v10570)
  t797 = extract<47:40>(v10570)
  t798 = extract<39:32>(v10570)
  t799 = extract<31:24>(v10570)
  t800 = extract<23:16>(v10570)
  t801 = extract<15:8>(v10570)
  t802 = extract<63:56>(v10404)
  t803 = extract<55:48>(v10404)
  t804 = extract<47:40>(v10404)
  t805 = extract<39:32>(v10404)
  t806 = extract<31:24>(v10404)
  t807 = extract<23:16>(v10404)
  t808 = extract<15:8>(v10404)
  t809 = extract<63:56>(v10622)
  t810 = extract<55:48>(v10622)
  t811 = extract<47:40>(v10622)
  t812 = extract<39:32>(v10622)
  t813 = extract<31:24>(v10622)
  t814 = extract<23:16>(v10622)
  t815 = extract<15:8>(v10622)
  t816 = extract<63:56>(v10665)
  t817 = extract<55:48>(v10665)
  t818 = extract<47:40>(v10665)
  t819 = extract<39:32>(v10665)
  t820 = extract<31:24>(v10665)
  t821 = extract<23:16>(v10665)
  t822 = extract<15:8>(v10665)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412b0d81: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e051ae: mov rbp, rsp
    rbp = v2770;

    // 0x140e051b8: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x140e051c0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140e051cf: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140e0520c: mov r10, rcx
    r10 = v2841;

    // 0x140e0520f: mov r11, rcx
    r11 = v2841;

    // 0x140e05212: xor r10, r8
    r10 = v2843;

    // 0x140e05219: mov rcx, r10
    rcx = v2856;

    // 0x140e05220: mov rsi, r10
    rsi = v2856;

    // 0x140e05241: mov r10, r11
    r10 = v2847;

    // 0x140e05244: mov r14, r11
    r14 = v2847;

    // 0x140e05247: xor r10, r8
    r10 = v2912;

    // 0x140e0524e: mov rcx, r10
    rcx = v2925;

    // 0x140e05255: mov r11, r10
    r11 = v2925;

    // 0x140e05285: mov r8, r14
    r8 = v2916;

    // 0x140e0528c: xor r8, rsi
    r8 = v2991;

    // 0x140e05293: mov rcx, r8
    rcx = v3013;

    // 0x140e0529a: mov r10, r8
    r10 = v3013;

    // 0x140e052db: mov r8, r14
    r8 = v2916;

    // 0x140e052de: xor r8, rsi
    r8 = v3101;

    // 0x140e052e5: mov rcx, r8
    rcx = v3112;

    // 0x140e052ec: mov r10, r8
    r10 = v3112;

    // 0x140e0531f: imul rdx, rsi
    rdx = v2893;

    // 0x140e05323: mov r11, rsi
    r11 = v3182;

    // 0x140e0534b: mov r8, rsi
    r8 = v3231;

    // 0x140e05388: add rdi, rax
    rdi = v3296;

    // 0x140e0538b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e05396: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140e053a2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140e053ae: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x140e053bd: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140e053c5: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140e053d1: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140e053dd: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140e05418: mov rax, rsi
    rax = v3455;

    // 0x140e0541b: mov r13, rsi
    r13 = v3455;

    // 0x140e0542e: mov rax, rdx
    rax = v3388;

    // 0x140e05437: mov rsi, rax
    rsi = v3487;

    // 0x140e05447: imul rdi, r11
    rdi = v3477;

    // 0x140e0544b: mov r14, r11
    r14 = v3193;

    // 0x140e05451: imul rax, r8
    rax = v3521;

    // 0x140e05482: sub r10, rcx
    r10 = t1;

    // 0x140e0548f: add r11, r10
    r11 = t2;

    // 0x140e054a7: add r10, r11
    r10 = v3597;

    // 0x140e054c9: mov rdi, r9
    rdi = v2807;

    // 0x140e05503: mov r10, r13
    r10 = v3465;

    // 0x140e05506: mov rbx, r13
    rbx = v3465;

    // 0x140e0551d: mov rcx, rsi
    rcx = v3503;

    // 0x140e05534: mov r13, r14
    r13 = v3519;

    // 0x140e05537: imul r11, r14
    r11 = v3760;

    // 0x140e0553e: mov r10, qword ptr [rbp - 0x28]
    r10 = v3231;

    // 0x140e05542: imul rsi, r10
    rsi = v3805;

    // 0x140e0554a: mov rdx, r12
    rdx = v3673;

    // 0x140e0556e: mov r14, rdi
    r14 = v3671;

    // 0x140e055a9: mov r11, rbx
    r11 = v3737;

    // 0x140e055cc: imul rbx, r13
    rbx = v3950;

    // 0x140e055e0: mov r15, qword ptr [rbp - 0x88]
    r15 = v2792;

    // 0x140e055e7: mov rdx, r15
    rdx = v3997;

    // 0x140e055f7: mov rdi, r10
    rdi = v3813;

    // 0x140e055fa: imul r11, r10
    r11 = v3980;

    // 0x140e0560e: mov r10, rcx
    r10 = v4035;

    // 0x140e05628: imul r9, r13
    r9 = v3700;

    // 0x140e05637: add r8, rax
    r8 = v4090;

    // 0x140e0564b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3465;

    // 0x140e0565f: imul rcx, r13
    rcx = v4138;

    // 0x140e05663: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3503;

    // 0x140e05698: imul rdx, rdi
    rdx = v4170;

    // 0x140e056f1: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3212;

    // 0x140e056f9: add rcx, rdx
    rcx = v4320;

    // 0x140e0570a: mov r13, qword ptr [rbp - 0x38]
    r13 = v3403;

    // 0x140e0570e: mov rsi, r13
    rsi = v4355;

    // 0x140e05711: xor rsi, rdi
    rsi = t3;

    // 0x140e05714: imul rsi, rdi
    rsi = t4;

    // 0x140e05718: mov rcx, rsi
    rcx = v4366;

    // 0x140e0571b: shr rcx, 0x3c
    rcx = t5;

    // 0x140e0571f: mov rax, rsi
    rax = v4366;

    // 0x140e05722: shr rax, 0x20
    rax = t6;

    // 0x140e05726: shr rax, cl
    rax = t7;

    // 0x140e05733: mov r8, r13
    r8 = v4355;

    // 0x140e05736: xor r8, r9
    r8 = t8;

    // 0x140e05739: imul r8, r9
    r8 = t9;

    // 0x140e0573d: mov rcx, r8
    rcx = v4406;

    // 0x140e05740: shr rcx, 0x3c
    rcx = t10;

    // 0x140e05744: mov rdx, r8
    rdx = v4406;

    // 0x140e05747: shr rdx, 0x20
    rdx = t11;

    // 0x140e0574b: shr rdx, cl
    rdx = t12;

    // 0x140e0574e: xor rax, rsi
    rax = t13;

    // 0x140e05751: imul rax, rdi
    rax = t14;

    // 0x140e05755: xor rdx, r8
    rdx = t15;

    // 0x140e05758: imul rdx, r9
    rdx = t16;

    // 0x140e0575c: xor rax, rdx
    rax = t17;

    // 0x140e05769: add rcx, rax
    rcx = t18;

    // 0x140e0577a: mov rsi, r13
    rsi = v4355;

    // 0x140e0577d: xor rsi, rax
    rsi = t19;

    // 0x140e05780: imul rsi, rax
    rsi = t20;

    // 0x140e05784: mov rcx, rsi
    rcx = v4496;

    // 0x140e05787: shr rcx, 0x3c
    rcx = t21;

    // 0x140e0578b: mov rdi, rsi
    rdi = v4496;

    // 0x140e0578e: shr rdi, 0x20
    rdi = t22;

    // 0x140e05792: shr rdi, cl
    rdi = t23;

    // 0x140e05795: xor rdi, rsi
    rdi = t24;

    // 0x140e05798: imul rdi, rax
    rdi = t25;

    // 0x140e0579c: xor rdi, rdx
    rdi = t26;

    // 0x140e057a9: xor r9, rdi
    r9 = t27;

    // 0x140e057b6: mov rsi, r13
    rsi = v4355;

    // 0x140e057b9: xor rsi, rax
    rsi = t28;

    // 0x140e057bc: imul rsi, rax
    rsi = t29;

    // 0x140e057c0: mov rcx, rsi
    rcx = v4563;

    // 0x140e057c3: shr rcx, 0x3c
    rcx = t30;

    // 0x140e057c7: mov rdi, rsi
    rdi = v4563;

    // 0x140e057ca: shr rdi, 0x20
    rdi = t31;

    // 0x140e057ce: shr rdi, cl
    rdi = t32;

    // 0x140e057d1: xor rdi, rsi
    rdi = t33;

    // 0x140e057d4: imul rdi, rax
    rdi = t34;

    // 0x140e057d8: xor rdi, rdx
    rdi = t35;

    // 0x140e057e5: xor rcx, rdi
    rcx = t36;

    // 0x140e057e8: mov rax, rbx
    rax = v4328;

    // 0x140e057eb: mov r15, qword ptr [rbp - 0x68]
    r15 = v3850;

    // 0x140e057f3: mov r12, qword ptr [rbp - 0x60]
    r12 = v3910;

    // 0x140e05810: add r12, rsi
    r12 = v4635;

    // 0x140e05813: mov r8, r10
    r8 = v4043;

    // 0x140e0581a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4055;

    // 0x140e05825: add rdi, rsi
    rdi = v4635;

    // 0x140e05837: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4255;

    // 0x140e05845: or rcx, r9
    rcx = t37;

    // 0x140e05848: sete sil
    rsi = t38;

    // 0x140e05856: mov r9, r13
    r9 = v4355;

    // 0x140e05859: xor r9, r10
    r9 = t39;

    // 0x140e0585c: imul r9, r10
    r9 = t40;

    // 0x140e05860: mov rax, r9
    rax = v4743;

    // 0x140e05863: shr rax, 0x3c
    rax = t41;

    // 0x140e05867: mov r13, r9
    r13 = v4743;

    // 0x140e0586a: shr r13, 0x20
    r13 = t42;

    // 0x140e0586e: mov ecx, eax
    rcx = t43;

    // 0x140e05870: shr r13, cl
    r13 = t44;

    // 0x140e0587f: xor r13, r9
    r13 = t45;

    // 0x140e05882: imul r13, r10
    r13 = t46;

    // 0x140e05886: xor r13, rdx
    r13 = t47;

    // 0x140e0589b: sete cl
    rcx = t48;

    // 0x140e0589e: and ecx, esi
    rcx = t49;

    // 0x140e058a0: imul rcx, qword ptr [rbp - 0x20]
    rcx = t50;

    // 0x140e058a5: mov r9, rcx
    r9 = v4839;

    // 0x140e058d7: mov r8, qword ptr [rbp - 0x80]
    r8 = v3390;

    // 0x140e058db: mov rdi, r8
    rdi = v4880;

    // 0x140e058de: xor rdi, rax
    rdi = t51;

    // 0x140e058e1: imul rdi, rax
    rdi = t52;

    // 0x140e058e5: mov rcx, rdi
    rcx = v4891;

    // 0x140e058e8: shr rcx, 0x3c
    rcx = t53;

    // 0x140e058ec: mov rdx, rdi
    rdx = v4891;

    // 0x140e058ef: shr rdx, 0x20
    rdx = t54;

    // 0x140e058f3: shr rdx, cl
    rdx = t55;

    // 0x140e05900: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4098;

    // 0x140e05907: xor rdx, rdi
    rdx = t56;

    // 0x140e0590a: imul rdx, rax
    rdx = t57;

    // 0x140e05918: mov rsi, r8
    rsi = v4880;

    // 0x140e0591b: mov rbx, r8
    rbx = v4880;

    // 0x140e0591e: xor rsi, rax
    rsi = t58;

    // 0x140e05921: imul rsi, rax
    rsi = t59;

    // 0x140e05925: mov rcx, rsi
    rcx = v4955;

    // 0x140e05928: shr rcx, 0x3c
    rcx = t60;

    // 0x140e0592c: mov rdi, rsi
    rdi = v4955;

    // 0x140e0592f: shr rdi, 0x20
    rdi = t61;

    // 0x140e05933: shr rdi, cl
    rdi = t62;

    // 0x140e05936: xor rdi, rsi
    rdi = t63;

    // 0x140e05939: imul rdi, rax
    rdi = t64;

    // 0x140e0593d: xor rdi, rdx
    rdi = t65;

    // 0x140e0594a: xor rax, rdi
    rax = t66;

    // 0x140e0594d: mov r8, rax
    r8 = v5004;

    // 0x140e0595e: mov rsi, rbx
    rsi = v4946;

    // 0x140e05961: xor rsi, rax
    rsi = t67;

    // 0x140e05964: imul rsi, rax
    rsi = t68;

    // 0x140e05968: mov rcx, rsi
    rcx = v5035;

    // 0x140e0596b: shr rcx, 0x3c
    rcx = t69;

    // 0x140e0596f: mov rdi, rsi
    rdi = v5035;

    // 0x140e05972: shr rdi, 0x20
    rdi = t70;

    // 0x140e05976: shr rdi, cl
    rdi = t71;

    // 0x140e05979: xor rdi, rsi
    rdi = t72;

    // 0x140e0597c: imul rdi, rax
    rdi = t73;

    // 0x140e05980: xor rdi, rdx
    rdi = t74;

    // 0x140e0598d: xor rsi, rdi
    rsi = t75;

    // 0x140e059a0: mov r12, r14
    r12 = v3871;

    // 0x140e059bb: mov r10, r9
    r10 = v4843;

    // 0x140e059c2: sub rax, r9
    rax = t76;

    // 0x140e059c5: imul rax, rcx
    rax = v5163;

    // 0x140e059c9: mov rcx, r8
    rcx = v5011;

    // 0x140e059cc: or rcx, rsi
    rcx = t77;

    // 0x140e059cf: sete sil
    rsi = t78;

    // 0x140e059dd: mov r8, rbx
    r8 = v4946;

    // 0x140e059e0: mov r13, rbx
    r13 = v4946;

    // 0x140e059e3: xor r8, rdi
    r8 = t79;

    // 0x140e059e6: imul r8, rdi
    r8 = t80;

    // 0x140e059ea: mov rcx, r8
    rcx = v5199;

    // 0x140e059ed: shr rcx, 0x3c
    rcx = t81;

    // 0x140e059f1: mov r9, r8
    r9 = v5199;

    // 0x140e059f4: shr r9, 0x20
    r9 = t82;

    // 0x140e059f8: shr r9, cl
    r9 = t83;

    // 0x140e059fb: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4226;

    // 0x140e059ff: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4334;

    // 0x140e05a03: mov r14, qword ptr [rbp - 0x10]
    r14 = v4701;

    // 0x140e05a0b: xor r9, r8
    r9 = t84;

    // 0x140e05a0e: imul r9, rdi
    r9 = t85;

    // 0x140e05a12: and r11b, sil
    r11 = t86;

    // 0x140e05a15: xor r9, rdx
    r9 = t87;

    // 0x140e05a22: xor rcx, r9
    rcx = t88;

    // 0x140e05a2e: sete sil
    rsi = t89;

    // 0x140e05a32: movzx ecx, r11b
    rcx = t90;

    // 0x140e05a36: and esi, ecx
    rsi = t91;

    // 0x140e05a38: mov r15, rsi
    r15 = v5299;

    // 0x140e05a4c: mov rdi, r13
    rdi = v5190;

    // 0x140e05a4f: xor rdi, rsi
    rdi = t92;

    // 0x140e05a52: imul rdi, rsi
    rdi = t93;

    // 0x140e05a56: mov rcx, rdi
    rcx = v5330;

    // 0x140e05a59: shr rcx, 0x3c
    rcx = t94;

    // 0x140e05a5d: mov r8, rdi
    r8 = v5330;

    // 0x140e05a60: shr r8, 0x20
    r8 = t95;

    // 0x140e05a64: shr r8, cl
    r8 = t96;

    // 0x140e05a67: xor r8, rdi
    r8 = t97;

    // 0x140e05a6a: imul r8, rsi
    r8 = t98;

    // 0x140e05a6e: xor r8, rdx
    r8 = t99;

    // 0x140e05a75: lea r13, [r10 + rax]
    r13 = t100;

    // 0x140e05a79: mov rcx, r8
    rcx = v5370;

    // 0x140e05a7c: sub rcx, r13
    rcx = t101;

    // 0x140e05a89: add r11, rcx
    r11 = t102;

    // 0x140e05a96: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3375;

    // 0x140e05a9d: mov rdi, r8
    rdi = v5412;

    // 0x140e05aa0: xor rdi, rsi
    rdi = t103;

    // 0x140e05aa3: imul rdi, rsi
    rdi = t104;

    // 0x140e05aa7: mov rcx, rdi
    rcx = v5423;

    // 0x140e05aaa: shr rcx, 0x3c
    rcx = t105;

    // 0x140e05aae: mov rdx, rdi
    rdx = v5423;

    // 0x140e05ab1: shr rdx, 0x20
    rdx = t106;

    // 0x140e05ab5: shr rdx, cl
    rdx = t107;

    // 0x140e05ab8: xor rdx, rdi
    rdx = t108;

    // 0x140e05ac5: mov rbx, r8
    rbx = v5412;

    // 0x140e05ac8: xor rbx, r9
    rbx = t109;

    // 0x140e05acb: imul rbx, r9
    rbx = t110;

    // 0x140e05acf: mov rcx, rbx
    rcx = v5470;

    // 0x140e05ad2: shr rcx, 0x3c
    rcx = t111;

    // 0x140e05ad6: mov rdi, rbx
    rdi = v5470;

    // 0x140e05ad9: shr rdi, 0x20
    rdi = t112;

    // 0x140e05add: shr rdi, cl
    rdi = t113;

    // 0x140e05ae0: imul rdx, rsi
    rdx = t114;

    // 0x140e05ae4: xor rdi, rbx
    rdi = t115;

    // 0x140e05ae7: imul rdi, r9
    rdi = t116;

    // 0x140e05aeb: xor rdi, rdx
    rdi = t117;

    // 0x140e05af8: mov r9, r8
    r9 = v5412;

    // 0x140e05afb: xor r9, rsi
    r9 = t118;

    // 0x140e05afe: imul r9, rsi
    r9 = t119;

    // 0x140e05b02: mov rcx, r9
    rcx = v5532;

    // 0x140e05b05: shr rcx, 0x3c
    rcx = t120;

    // 0x140e05b09: mov rbx, r9
    rbx = v5532;

    // 0x140e05b0c: shr rbx, 0x20
    rbx = t121;

    // 0x140e05b10: shr rbx, cl
    rbx = t122;

    // 0x140e05b1d: xor rcx, rdi
    rcx = t123;

    // 0x140e05b20: xor rbx, r9
    rbx = t124;

    // 0x140e05b23: imul rbx, rsi
    rbx = t125;

    // 0x140e05b27: xor rbx, rdx
    rbx = t126;

    // 0x140e05b34: xor rsi, rbx
    rsi = t127;

    // 0x140e05b37: or rsi, rcx
    rsi = t128;

    // 0x140e05b44: mov r9, r8
    r9 = v5412;

    // 0x140e05b47: xor r9, rdi
    r9 = t129;

    // 0x140e05b4a: imul r9, rdi
    r9 = t130;

    // 0x140e05b4e: mov rcx, r9
    rcx = v5615;

    // 0x140e05b51: shr rcx, 0x3c
    rcx = t131;

    // 0x140e05b55: mov rbx, r9
    rbx = v5615;

    // 0x140e05b58: shr rbx, 0x20
    rbx = t132;

    // 0x140e05b5c: shr rbx, cl
    rbx = t133;

    // 0x140e05b5f: xor rbx, r9
    rbx = t134;

    // 0x140e05b62: imul rbx, rdi
    rbx = t135;

    // 0x140e05b66: xor rbx, rdx
    rbx = t136;

    // 0x140e05b73: xor rcx, rbx
    rcx = t137;

    // 0x140e05b76: imul r11, r15
    r11 = t138;

    // 0x140e05b7a: mov r8, qword ptr [rbp - 0x28]
    r8 = v3231;

    // 0x140e05b84: add r13, r11
    r13 = t139;

    // 0x140e05b91: sub r12, r13
    r12 = t140;

    // 0x140e05ba5: imul r12, rdx
    r12 = v5696;

    // 0x140e05bac: or rcx, rsi
    rcx = t141;

    // 0x140e05baf: setne r9b
    r9 = t142;

    // 0x140e05bc6: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2916;

    // 0x140e05bca: xor rsi, rdx
    rsi = v5757;

    // 0x140e05bd1: mov rcx, rsi
    rcx = v5768;

    // 0x140e05bd8: mov r10, rsi
    r10 = v5768;

    // 0x140e05be2: and r9d, dword ptr [rbp - 0x98]
    r9 = t143;

    // 0x140e05be9: and r9d, edi
    r9 = t144;

    // 0x140e05bfb: add r11, rax
    r11 = t145;

    // 0x140e05bfe: sub r10, qword ptr [rbp - 0x18]
    r10 = t146;

    // 0x140e05c02: mov r15, r10
    r15 = v5850;

    // 0x140e05c05: sub r15, r11
    r15 = t147;

    // 0x140e05c08: sub r15, r12
    r15 = t148;

    // 0x140e05c15: add r15, rax
    r15 = t149;

    // 0x140e05c22: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3390;

    // 0x140e05c26: mov rbx, rsi
    rbx = v5888;

    // 0x140e05c29: xor rbx, rdx
    rbx = t150;

    // 0x140e05c2c: imul rbx, rdx
    rbx = t151;

    // 0x140e05c30: mov rcx, rbx
    rcx = v5899;

    // 0x140e05c33: shr rcx, 0x3c
    rcx = t152;

    // 0x140e05c37: mov rax, rbx
    rax = v5899;

    // 0x140e05c3a: shr rax, 0x20
    rax = t153;

    // 0x140e05c3e: shr rax, cl
    rax = t154;

    // 0x140e05c41: imul r15, r9
    r15 = t155;

    // 0x140e05c45: lea r9, [r12 + r15]
    r9 = t156;

    // 0x140e05c53: sub rdi, r13
    rdi = t157;

    // 0x140e05c56: sub rdi, r9
    rdi = t158;

    // 0x140e05c59: xor rax, rbx
    rax = t159;

    // 0x140e05c5c: imul rax, rdx
    rax = t160;

    // 0x140e05c6a: mov rbx, rsi
    rbx = v5888;

    // 0x140e05c6d: xor rbx, rdx
    rbx = t161;

    // 0x140e05c70: imul rbx, rdx
    rbx = t162;

    // 0x140e05c74: mov rcx, rbx
    rcx = v5974;

    // 0x140e05c77: shr rcx, 0x3c
    rcx = t163;

    // 0x140e05c7b: mov r14, rbx
    r14 = v5974;

    // 0x140e05c7e: shr r14, 0x20
    r14 = t164;

    // 0x140e05c82: shr r14, cl
    r14 = t165;

    // 0x140e05c85: xor r14, rbx
    r14 = t166;

    // 0x140e05c88: imul r14, rdx
    r14 = t167;

    // 0x140e05c8c: xor r14, rax
    r14 = t168;

    // 0x140e05c99: xor rdx, r14
    rdx = t169;

    // 0x140e05ca6: mov r14, rsi
    r14 = v5888;

    // 0x140e05ca9: xor r14, rbx
    r14 = t170;

    // 0x140e05cac: imul r14, rbx
    r14 = t171;

    // 0x140e05cb0: mov rcx, r14
    rcx = v6041;

    // 0x140e05cb3: shr rcx, 0x3c
    rcx = t172;

    // 0x140e05cb7: mov r13, r14
    r13 = v6041;

    // 0x140e05cba: shr r13, 0x20
    r13 = t173;

    // 0x140e05cbe: shr r13, cl
    r13 = t174;

    // 0x140e05cc1: xor r13, r14
    r13 = t175;

    // 0x140e05cc4: imul r13, rbx
    r13 = t176;

    // 0x140e05cc8: xor r13, rax
    r13 = t177;

    // 0x140e05cd5: xor rcx, r13
    rcx = t178;

    // 0x140e05cd8: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3871;

    // 0x140e05ce2: mov r8, qword ptr [rbp - 0x30]
    r8 = v3212;

    // 0x140e05cf4: or rcx, rdx
    rcx = t179;

    // 0x140e05cf7: sete bl
    rbx = t180;

    // 0x140e05d07: mov r13, rsi
    r13 = v5888;

    // 0x140e05d0a: xor r13, rdx
    r13 = t181;

    // 0x140e05d0d: imul r13, rdx
    r13 = t182;

    // 0x140e05d11: mov rcx, r13
    rcx = v6154;

    // 0x140e05d14: shr rcx, 0x3c
    rcx = t183;

    // 0x140e05d18: mov r14, r13
    r14 = v6154;

    // 0x140e05d1b: shr r14, 0x20
    r14 = t184;

    // 0x140e05d1f: shr r14, cl
    r14 = t185;

    // 0x140e05d22: xor r14, r13
    r14 = t186;

    // 0x140e05d25: imul r14, rdx
    r14 = t187;

    // 0x140e05d29: xor r14, rax
    r14 = t188;

    // 0x140e05d3b: sete dl
    rdx = t189;

    // 0x140e05d3e: mov r13, rdx
    r13 = v6218;

    // 0x140e05d4b: xor rsi, r14
    rsi = t190;

    // 0x140e05d4e: imul rsi, r14
    rsi = t191;

    // 0x140e05d52: mov rcx, rsi
    rcx = v6231;

    // 0x140e05d55: shr rcx, 0x3c
    rcx = t192;

    // 0x140e05d59: mov r8, rsi
    r8 = v6231;

    // 0x140e05d5c: shr r8, 0x20
    r8 = t193;

    // 0x140e05d60: shr r8, cl
    r8 = t194;

    // 0x140e05d69: xor r8, rsi
    r8 = t195;

    // 0x140e05d6c: imul r8, r14
    r8 = t196;

    // 0x140e05d70: xor r8, rax
    r8 = t197;

    // 0x140e05d73: mov rax, r8
    rax = v6280;

    // 0x140e05d76: sub rax, qword ptr [rbp - 0xd0]
    rax = t198;

    // 0x140e05d7d: sub rax, r12
    rax = t199;

    // 0x140e05d80: sub rax, r15
    rax = t200;

    // 0x140e05d83: sub rax, rdi
    rax = v6305;

    // 0x140e05d90: add rcx, rax
    rcx = t201;

    // 0x140e05d93: mov rax, qword ptr [rbp - 0xc0]
    rax = v3336;

    // 0x140e05d9a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4843;

    // 0x140e05d9e: add rax, rdx
    rax = t202;

    // 0x140e05da5: add r11, rax
    r11 = t203;

    // 0x140e05da8: add r11, r9
    r11 = t204;

    // 0x140e05dab: add r11, rdi
    r11 = v6362;

    // 0x140e05db2: mov r9, r13
    r9 = v6262;

    // 0x140e05dbf: add r11, rax
    r11 = t205;

    // 0x140e05dc2: add r11, rcx
    r11 = v6386;

    // 0x140e05dc9: mov rax, qword ptr [rbp - 0x90]
    rax = v3349;

    // 0x140e05dd0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3431;

    // 0x140e05dd7: sub rax, rdx
    rax = v6413;

    // 0x140e05de6: mov r14, rdi
    r14 = v6436;

    // 0x140e05de9: mov r15, qword ptr [rbp - 0x28]
    r15 = v6110;

    // 0x140e05ded: or r14, r15
    r14 = v6445;

    // 0x140e05df0: or r14, r13
    r14 = v6262;

    // 0x140e05df7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5806;

    // 0x140e05dfb: or r14, rsi
    r14 = v6472;

    // 0x140e05dfe: imul rax, r14
    rax = t206;

    // 0x140e05e02: add rax, rdx
    rax = v6481;

    // 0x140e05e16: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3871;

    // 0x140e05e20: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x140e05e27: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3362;

    // 0x140e05e2e: sub rcx, rdx
    rcx = t207;

    // 0x140e05e31: sub rcx, rax
    rcx = t208;

    // 0x140e05e34: mov rbx, rcx
    rbx = v6527;

    // 0x140e05e41: add rcx, rbx
    rcx = t209;

    // 0x140e05e54: imul rcx, r14
    rcx = t210;

    // 0x140e05e58: add rbx, rcx
    rbx = t211;

    // 0x140e05e5b: mov rax, qword ptr [rbp - 0x108]
    rax = v2794;

    // 0x140e05e76: mov rax, qword ptr [rbp - 0x100]
    rax = v3416;

    // 0x140e05e7d: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3375;

    // 0x140e05e84: sub rax, r13
    rax = t212;

    // 0x140e05e87: or rdi, rsi
    rdi = v6472;

    // 0x140e05e8e: imul rdi, rax
    rdi = t213;

    // 0x140e05e92: mov rdx, rax
    rdx = v6601;

    // 0x140e05ea2: sub rcx, r13
    rcx = t214;

    // 0x140e05ea5: sub rcx, rdi
    rcx = t215;

    // 0x140e05eb2: add rax, rcx
    rax = t216;

    // 0x140e05eb5: mov rsi, r9
    rsi = v6382;

    // 0x140e05eb8: or rsi, r15
    rsi = v6445;

    // 0x140e05ebb: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4055;

    // 0x140e05ec2: sub r9, r12
    r9 = v6670;

    // 0x140e05edb: mov rcx, r11
    rcx = v6506;

    // 0x140e05ee1: mov r11, qword ptr [rbp - 0x80]
    r11 = v3390;

    // 0x140e05ee5: sub r11, rdx
    r11 = t217;

    // 0x140e05ef2: add r15, r11
    r15 = t218;

    // 0x140e05ef5: imul r15, r14
    r15 = t219;

    // 0x140e05f06: add r14, r15
    r14 = t220;

    // 0x140e05f09: add r12, qword ptr [rbp - 0x68]
    r12 = v4635;

    // 0x140e05f0d: add r12, r9
    r12 = v6680;

    // 0x140e05f10: add rsi, r13
    rsi = v6599;

    // 0x140e05f13: add rax, rdi
    rax = v6620;

    // 0x140e05f16: add rax, r13
    rax = t221;

    // 0x140e05f26: mov r11, qword ptr [rbp - 0x40]
    r11 = v5272;

    // 0x140e05f2a: or r11, qword ptr [rbp - 0x50]
    r11 = t222;

    // 0x140e05f45: or r11, qword ptr [rbp - 0x20]
    r11 = t223;

    // 0x140e05f49: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2673;

    // 0x140e05f50: mov r11, qword ptr [rbp - 0x78]
    r11 = v6394;

    // 0x140e05f57: mov r13, qword ptr [rbp - 0x90]
    r13 = v6485;

    // 0x140e05f82: mov r12, r15
    r12 = v6831;

    // 0x140e05f85: setne al
    rax = t224;

    // 0x140e05f88: or al, r9b
    rax = t224;

    // 0x140e05f8b: and al, cl
    rax = t225;

    // 0x140e05f8d: movzx eax, al
    rax = t226;

    // 0x140e05f90: mov r14, qword ptr [rbp - 0x10]
    r14 = v5806;

    // 0x140e05f94: or eax, r14d
    rax = t227;

    // 0x140e05f97: imul rax, rdx
    rax = t228;

    // 0x140e05f9b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3336;

    // 0x140e05fa5: add rcx, r8
    rcx = t229;

    // 0x140e05fa8: sub rcx, rax
    rcx = t230;

    // 0x140e05fab: mov rdx, rcx
    rdx = v6968;

    // 0x140e05fb8: add rcx, rdx
    rcx = t231;

    // 0x140e05fbb: add rax, rdi
    rax = t232;

    // 0x140e05fc8: add rdx, rax
    rdx = t233;

    // 0x140e05fcb: mov r9, qword ptr [rbp - 0x70]
    r9 = v6262;

    // 0x140e05fd3: add rdx, rcx
    rdx = v6998;

    // 0x140e05fdd: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2792;

    // 0x140e05fe4: mov rcx, rbx
    rcx = v7031;

    // 0x140e05fe7: sub rcx, qword ptr [rbp - 0x18]
    rcx = t234;

    // 0x140e05ff5: add rax, rcx
    rax = t235;

    // 0x140e05ff8: add rcx, qword ptr [rbp - 0x48]
    rcx = t236;

    // 0x140e05ffc: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5130;

    // 0x140e06000: imul rax, rsi
    rax = v7045;

    // 0x140e06004: sub rcx, rax
    rcx = t237;

    // 0x140e06011: add rdx, rcx
    rdx = t238;

    // 0x140e06014: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5299;

    // 0x140e0601b: imul rdx, rdi
    rdx = t239;

    // 0x140e0601f: sub r10, rax
    r10 = t240;

    // 0x140e06022: sub r10, rdx
    r10 = t241;

    // 0x140e0602f: add r10, rcx
    r10 = t242;

    // 0x140e06032: add rax, qword ptr [rbp - 0x30]
    rax = t243;

    // 0x140e06036: add rax, rdx
    rax = t244;

    // 0x140e06043: add rcx, rax
    rcx = t245;

    // 0x140e06046: imul r10, r14
    r10 = t246;

    // 0x140e0604a: add rcx, r10
    rcx = t247;

    // 0x140e06054: mov rcx, rdi
    rcx = v7085;

    // 0x140e06057: or rcx, rsi
    rcx = t248;

    // 0x140e06064: imul rax, rcx
    rax = t249;

    // 0x140e06079: imul rdi, rcx
    rdi = t250;

    // 0x140e06087: add rcx, rdi
    rcx = t251;

    // 0x140e0608a: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v7197;

    // 0x140e06092: sub rdi, rcx
    rdi = t252;

    // 0x140e06095: mov rdx, rdi
    rdx = v7209;

    // 0x140e06098: imul rdx, r14
    rdx = t253;

    // 0x140e0609c: sub rdi, rdx
    rdi = t254;

    // 0x140e060a9: add rsi, rdi
    rsi = t255;

    // 0x140e060b1: sub rdi, rsi
    rdi = v7223;

    // 0x140e060be: add rdi, r8
    rdi = t256;

    // 0x140e060c1: add rdi, 0x2d0b
    rdi = t257;

    // 0x140e060cc: add rax, rbx
    rax = t258;

    // 0x140e060cf: add rax, rcx
    rax = t259;

    // 0x140e060d2: add rax, rdx
    rax = t260;

    // 0x140e060d5: add rax, rsi
    rax = v7291;

    // 0x140e060d8: add rax, rdi
    rax = v7299;

    // 0x140e060e5: add rcx, rax
    rcx = t261;

    // 0x140e060e8: add rcx, r11
    rcx = t262;

    // 0x140e060f2: pop rbp
    rbp = v2057;

    // 0x140216fbf: mov rbp, rsp
    rbp = v7346;

    // 0x140216fc6: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140216fce: mov r15, qword ptr [r12 + 0xf0]
    r15 = v6753;

    // 0x140216fd6: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v7147;

    // 0x140216fed: seta dil
    rdi = t263;

    // 0x140216ffb: xor rcx, rdx
    rcx = t264;

    // 0x140217005: add rcx, rax
    rcx = t265;

    // 0x140217012: add rsi, rcx
    rsi = t266;

    // 0x140217015: mov r9, rsi
    r9 = v7422;

    // 0x140217022: xor rcx, rdx
    rcx = t267;

    // 0x14021702f: add rsi, rcx
    rsi = t268;

    // 0x140217040: xor rsi, rdx
    rsi = t269;

    // 0x140217047: add rsi, rax
    rsi = t270;

    // 0x140217054: mov r11, r15
    r11 = v7370;

    // 0x140217057: xor r11, r8
    r11 = v7490;

    // 0x14021705e: mov rcx, r11
    rcx = v7501;

    // 0x140217065: mov rax, r11
    rax = v7501;

    // 0x140217079: add rcx, rsi
    rcx = t271;

    // 0x14021707c: mov r10, rcx
    r10 = v7532;

    // 0x140217090: mov r8, r15
    r8 = v7370;

    // 0x140217093: xor r8, rsi
    r8 = v7553;

    // 0x14021709a: mov rcx, r8
    rcx = v7564;

    // 0x1402170a1: mov r11, r8
    r11 = v7564;

    // 0x1402170a8: shr r11, cl
    r11 = v7579;

    // 0x1402170bf: mov r14, r15
    r14 = v7370;

    // 0x1402170c2: xor r14, rbx
    r14 = v7611;

    // 0x1402170c9: mov rcx, r14
    rcx = v7622;

    // 0x1402170d0: mov r8, r14
    r8 = v7622;

    // 0x1402170fb: mov rbx, r15
    rbx = v7370;

    // 0x1402170fe: xor rbx, r11
    rbx = v7679;

    // 0x140217105: mov rcx, rbx
    rcx = v7690;

    // 0x14021710c: mov r14, rbx
    r14 = v7690;

    // 0x140217126: imul r9, rdi
    r9 = t272;

    // 0x14021712e: imul r10, rdi
    r10 = t273;

    // 0x140217160: mov r11, r15
    r11 = v7370;

    // 0x140217163: xor r11, r8
    r11 = v7812;

    // 0x14021716a: mov rcx, r11
    rcx = v7823;

    // 0x140217171: mov r14, r11
    r14 = v7823;

    // 0x1402171a6: mov r8, r15
    r8 = v7370;

    // 0x1402171a9: xor r8, rax
    r8 = v7896;

    // 0x1402171b0: mov rcx, r8
    rcx = v7907;

    // 0x1402171b7: mov r14, r8
    r14 = v7907;

    // 0x1402171d6: mov rsi, r15
    rsi = v7370;

    // 0x1402171d9: xor rsi, rax
    rsi = v7951;

    // 0x1402171e0: mov rcx, rsi
    rcx = v7962;

    // 0x1402171e7: mov r8, rsi
    r8 = v7962;

    // 0x140217212: mov r8, r15
    r8 = v7370;

    // 0x140217215: xor r8, rsi
    r8 = v8018;

    // 0x14021721c: mov rcx, r8
    rcx = v8029;

    // 0x140217223: mov rbx, r8
    rbx = v8029;

    // 0x140217244: mov ebx, edx
    rbx = t274;

    // 0x140217246: and ebx, edi
    rbx = t275;

    // 0x140217252: sub rsi, r11
    rsi = v8096;

    // 0x140217255: imul rsi, rbx
    rsi = t276;

    // 0x14021726a: mov r10, r15
    r10 = v7370;

    // 0x14021726d: xor r10, rdi
    r10 = v8119;

    // 0x140217274: mov rcx, r10
    rcx = v8130;

    // 0x14021727b: mov rdx, r10
    rdx = v8130;

    // 0x140217285: mov rax, qword ptr [r12]
    rax = v6833;

    // 0x14021728d: mov rax, qword ptr [r12 + 0x88]
    rax = v6761;

    // 0x140217295: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1402172a1: mov rcx, qword ptr [r12 + 0x198]
    rcx = v7012;

    // 0x1402172b1: mov r9, qword ptr [rbp - 0x40]
    r9 = v7443;

    // 0x1402172b5: mov r13, qword ptr [rbp - 0x30]
    r13 = v7735;

    // 0x1402172c5: mov r10, qword ptr [rbp - 8]
    r10 = v7391;

    // 0x1402172df: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7750;

    // 0x1402172fc: xor r15, rdx
    r15 = v8276;

    // 0x140217303: mov rcx, r15
    rcx = v8285;

    // 0x14021730a: mov rdi, r15
    rdi = v8285;

    // 0x14021732b: sub rdi, r11
    rdi = v8325;

    // 0x14021732e: sub rdi, rsi
    rdi = t277;

    // 0x14021733b: add r10, rdi
    r10 = t278;

    // 0x14021733e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8159;

    // 0x140217342: add r11, rdi
    r11 = v8368;

    // 0x140217345: add r11, rsi
    r11 = t279;

    // 0x140217352: add rcx, r11
    rcx = t280;

    // 0x140217359: add rcx, r10
    rcx = v8388;

    // 0x14021735c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8187;

    // 0x140217360: sub rax, rsi
    rax = t281;

    // 0x140217363: or rbx, r9
    rbx = v8089;

    // 0x140217366: imul rax, rbx
    rax = t282;

    // 0x14021736a: add rax, rsi
    rax = t283;

    // 0x14021738b: xor rax, qword ptr [rbp - 0x28]
    rax = t284;

    // 0x140217399: add rsi, rax
    rsi = t285;

    // 0x1402173a8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8174;

    // 0x1402173ac: add rdi, rsi
    rdi = t286;

    // 0x1402173b9: add rax, rdi
    rax = t287;

    // 0x1402173bc: add rax, rdx
    rax = v8516;

    // 0x1402173d1: imul rax, rbx
    rax = t288;

    // 0x1402173d5: add rax, rsi
    rax = t289;

    // 0x1402173e2: add rdx, rax
    rdx = t290;

    // 0x1402173e5: add rdx, rcx
    rdx = t291;

    // 0x1402173ec: pop rbp
    rbp = v7341;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8481;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v8524;

    // 0x14038d65a: mov rsp, r12
    rsp = v6914;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t292;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t293;
    zmm0 = t294;
    zmm0 = t295;
    zmm0 = t296;
    zmm0 = t297;
    zmm0 = t298;
    zmm0 = t299;
    zmm0 = t300;
    zmm0 = t301;
    zmm0 = t302;

    // 0x14038d675: add rsp, rax
    rsp = t303;

    // 0x14038d691: mov r12, rsp
    r12 = v9395;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t304;

    // 0x14038d698: sub rsp, 8
    rsp = t305;

    // 0x14003ab85: mov rax, qword ptr [r12]
    rax = v8400;

    // 0x14003ab93: add rcx, rax
    rcx = t306;

    // 0x14003aba4: add rdx, rax
    rdx = t307;

    // 0x14003abaf: add rcx, qword ptr [r12 + 0xc0]
    rcx = t308;

    // 0x14003abc1: add rax, rcx
    rax = t309;

    // 0x140216fbe: push rbp
    rsp = t310;

    // 0x140216fbf: mov rbp, rsp
    rbp = v9487;

    // 0x140216fc2: sub rsp, 0x48
    rsp = t311;

    // 0x140216fd6: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v9448;

    // 0x140216fed: seta dil
    rdi = t312;

    // 0x140216ffb: xor rcx, rdx
    rcx = t313;

    // 0x140216ffe: lea rsi, [rbp - 0x48]
    rsi = t314;

    // 0x140217002: sub rax, rsi
    rax = t315;

    // 0x140217005: add rcx, rax
    rcx = t316;

    // 0x140217012: add rsi, rcx
    rsi = t317;

    // 0x140217015: mov r9, rsi
    r9 = v9563;

    // 0x140217022: xor rcx, rdx
    rcx = t318;

    // 0x14021702f: add rsi, rcx
    rsi = t319;

    // 0x140217040: xor rsi, rdx
    rsi = t320;

    // 0x140217047: add rsi, rax
    rsi = t321;

    // 0x140217054: mov r11, r15
    r11 = v9511;

    // 0x140217057: xor r11, r8
    r11 = v9631;

    // 0x14021705e: mov rcx, r11
    rcx = v9642;

    // 0x140217065: mov rax, r11
    rax = v9642;

    // 0x140217079: add rcx, rsi
    rcx = t322;

    // 0x14021707c: mov r10, rcx
    r10 = v9673;

    // 0x140217090: mov r8, r15
    r8 = v9511;

    // 0x140217093: xor r8, rsi
    r8 = v9694;

    // 0x14021709a: mov rcx, r8
    rcx = v9705;

    // 0x1402170a1: mov r11, r8
    r11 = v9705;

    // 0x1402170a8: shr r11, cl
    r11 = v9720;

    // 0x1402170bf: mov r14, r15
    r14 = v9511;

    // 0x1402170c2: xor r14, rbx
    r14 = v9752;

    // 0x1402170c9: mov rcx, r14
    rcx = v9763;

    // 0x1402170d0: mov r8, r14
    r8 = v9763;

    // 0x1402170fb: mov rbx, r15
    rbx = v9511;

    // 0x1402170fe: xor rbx, r11
    rbx = v9820;

    // 0x140217105: mov rcx, rbx
    rcx = v9831;

    // 0x14021710c: mov r14, rbx
    r14 = v9831;

    // 0x140217126: imul r9, rdi
    r9 = t323;

    // 0x14021712e: imul r10, rdi
    r10 = t324;

    // 0x140217160: mov r11, r15
    r11 = v9511;

    // 0x140217163: xor r11, r8
    r11 = v9953;

    // 0x14021716a: mov rcx, r11
    rcx = v9964;

    // 0x140217171: mov r14, r11
    r14 = v9964;

    // 0x1402171a6: mov r8, r15
    r8 = v9511;

    // 0x1402171a9: xor r8, rax
    r8 = v10037;

    // 0x1402171b0: mov rcx, r8
    rcx = v10048;

    // 0x1402171b7: mov r14, r8
    r14 = v10048;

    // 0x1402171d6: mov rsi, r15
    rsi = v9511;

    // 0x1402171d9: xor rsi, rax
    rsi = v10092;

    // 0x1402171e0: mov rcx, rsi
    rcx = v10103;

    // 0x1402171e7: mov r8, rsi
    r8 = v10103;

    // 0x140217212: mov r8, r15
    r8 = v9511;

    // 0x140217215: xor r8, rsi
    r8 = v10159;

    // 0x14021721c: mov rcx, r8
    rcx = v10170;

    // 0x140217223: mov rbx, r8
    rbx = v10170;

    // 0x140217244: mov ebx, edx
    rbx = t325;

    // 0x140217246: and ebx, edi
    rbx = t326;

    // 0x140217252: sub rsi, r11
    rsi = v10237;

    // 0x140217255: imul rsi, rbx
    rsi = t327;

    // 0x14021726a: mov r10, r15
    r10 = v9511;

    // 0x14021726d: xor r10, rdi
    r10 = v10260;

    // 0x140217274: mov rcx, r10
    rcx = v10271;

    // 0x14021727b: mov rdx, r10
    rdx = v10271;

    // 0x140217285: mov rax, qword ptr [r12]
    rax = v9427;

    // 0x14021728d: mov rax, qword ptr [r12 + 0x88]
    rax = v8429;

    // 0x1402172ad: lea rcx, [rbp - 0x48]
    rcx = t314;

    // 0x1402172b1: mov r9, qword ptr [rbp - 0x40]
    r9 = v9584;

    // 0x1402172b5: mov r13, qword ptr [rbp - 0x30]
    r13 = v9876;

    // 0x1402172c5: mov r10, qword ptr [rbp - 8]
    r10 = v9532;

    // 0x1402172df: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9891;

    // 0x1402172e3: mov r8, qword ptr [rdx + rcx]
    r8 = v10343;

    // 0x1402172fc: xor r15, rdx
    r15 = v10417;

    // 0x140217303: mov rcx, r15
    rcx = v10426;

    // 0x14021730a: mov rdi, r15
    rdi = v10426;

    // 0x14021732b: sub rdi, r11
    rdi = v10466;

    // 0x14021732e: sub rdi, rsi
    rdi = t328;

    // 0x14021733b: add r10, rdi
    r10 = t329;

    // 0x14021733e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10300;

    // 0x140217342: add r11, rdi
    r11 = v10509;

    // 0x140217345: add r11, rsi
    r11 = t330;

    // 0x140217352: add rcx, r11
    rcx = t331;

    // 0x140217359: add rcx, r10
    rcx = v10529;

    // 0x14021735c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10328;

    // 0x140217360: sub rax, rsi
    rax = v10313;

    // 0x140217363: or rbx, r9
    rbx = v10230;

    // 0x140217366: imul rax, rbx
    rax = t332;

    // 0x14021736a: add rax, rsi
    rax = v10566;

    // 0x14021738b: xor rax, qword ptr [rbp - 0x28]
    rax = t333;

    // 0x140217399: add rsi, rax
    rsi = t334;

    // 0x1402173a8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10315;

    // 0x1402173ac: add rdi, rsi
    rdi = t335;

    // 0x1402173b9: add rax, rdi
    rax = t336;

    // 0x1402173bc: add rax, rdx
    rax = v10657;

    // 0x1402173d1: imul rax, rbx
    rax = t337;

    // 0x1402173d5: add rax, rsi
    rax = t338;

    // 0x1402173e2: add rdx, rax
    rdx = t339;

    // 0x1402173e5: add rdx, rcx
    rdx = t340;

    // 0x1402173e8: add rsp, 0x48
    rsp = t341;

    // 0x1402173ec: pop rbp
    rbp = v8583;
    rsp = t342;

    // 0x140395bf0: mov rsp, r12
    rsp = v9404;

    // 0x140395bf3: call 0x14038d18e
    rsp = t343;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6846;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6569;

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
    rsi = v10570;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6737;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = 0x0;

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
    rdx = v6777;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t344;

    // 0x140395bf8: lea rsp, [rsp + 0x1c0]
    rsp = t345;

    // 0x140395c00: ret
    rsp = t346;

    // 0x14043df5f: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xdf;
    *(uint64_t*)0x7fff001fee38 = 0x14043df64;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t347;
    *(uint8_t*)0x7fff001fee4e = t348;
    *(uint8_t*)0x7fff001fee4d = t349;
    *(uint8_t*)0x7fff001fee4c = t350;
    *(uint8_t*)0x7fff001fee4b = t351;
    *(uint8_t*)0x7fff001fee4a = t352;
    *(uint8_t*)0x7fff001fee49 = t353;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t354;
    *(uint8_t*)0x7fff001fee76 = t355;
    *(uint8_t*)0x7fff001fee75 = t356;
    *(uint8_t*)0x7fff001fee74 = t357;
    *(uint8_t*)0x7fff001fee73 = t358;
    *(uint8_t*)0x7fff001fee72 = t359;
    *(uint8_t*)0x7fff001fee71 = t360;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t361;
    *(uint8_t*)0x7fff001fee96 = t362;
    *(uint8_t*)0x7fff001fee95 = t363;
    *(uint8_t*)0x7fff001fee94 = t364;
    *(uint8_t*)0x7fff001fee93 = t365;
    *(uint8_t*)0x7fff001fee92 = t366;
    *(uint8_t*)0x7fff001fee91 = t367;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t368;
    *(uint8_t*)0x7fff001feece = t369;
    *(uint8_t*)0x7fff001feecd = t370;
    *(uint8_t*)0x7fff001feecc = t371;
    *(uint8_t*)0x7fff001feecb = t372;
    *(uint8_t*)0x7fff001feeca = t373;
    *(uint8_t*)0x7fff001feec9 = t374;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t375;
    *(uint8_t*)0x7fff001fee26 = t376;
    *(uint8_t*)0x7fff001fee25 = t377;
    *(uint8_t*)0x7fff001fee24 = t378;
    *(uint8_t*)0x7fff001fee23 = t379;
    *(uint8_t*)0x7fff001fee22 = t380;
    *(uint8_t*)0x7fff001fee21 = t381;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t382;
    *(uint8_t*)0x7fff001fef2e = t383;
    *(uint8_t*)0x7fff001fef2d = t384;
    *(uint8_t*)0x7fff001fef2c = t385;
    *(uint8_t*)0x7fff001fef2b = t386;
    *(uint8_t*)0x7fff001fef2a = t387;
    *(uint8_t*)0x7fff001fef29 = t388;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t389;
    *(uint8_t*)0x7fff001fef3e = t390;
    *(uint8_t*)0x7fff001fef3d = t391;
    *(uint8_t*)0x7fff001fef3c = t392;
    *(uint8_t*)0x7fff001fef3b = t393;
    *(uint8_t*)0x7fff001fef3a = t394;
    *(uint8_t*)0x7fff001fef39 = t395;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t396;
    *(uint8_t*)0x7fff001fef46 = t397;
    *(uint8_t*)0x7fff001fef45 = t398;
    *(uint8_t*)0x7fff001fef44 = t399;
    *(uint8_t*)0x7fff001fef43 = t400;
    *(uint8_t*)0x7fff001fef42 = t401;
    *(uint8_t*)0x7fff001fef41 = t402;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t403;
    *(uint8_t*)0x7fff001fef66 = t404;
    *(uint8_t*)0x7fff001fef65 = t405;
    *(uint8_t*)0x7fff001fef64 = t406;
    *(uint8_t*)0x7fff001fef63 = t407;
    *(uint8_t*)0x7fff001fef62 = t408;
    *(uint8_t*)0x7fff001fef61 = t409;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t410;
    *(uint8_t*)0x7fff001fef96 = t411;
    *(uint8_t*)0x7fff001fef95 = t412;
    *(uint8_t*)0x7fff001fef94 = t413;
    *(uint8_t*)0x7fff001fef93 = t414;
    *(uint8_t*)0x7fff001fef92 = t415;
    *(uint8_t*)0x7fff001fef91 = t416;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t417;
    *(uint8_t*)0x7fff001fef9e = t418;
    *(uint8_t*)0x7fff001fef9d = t419;
    *(uint8_t*)0x7fff001fef9c = t420;
    *(uint8_t*)0x7fff001fef9b = t421;
    *(uint8_t*)0x7fff001fef9a = t422;
    *(uint8_t*)0x7fff001fef99 = t423;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t424;
    *(uint8_t*)0x7fff001fefb6 = t425;
    *(uint8_t*)0x7fff001fefb5 = t426;
    *(uint8_t*)0x7fff001fefb4 = t427;
    *(uint8_t*)0x7fff001fefb3 = t428;
    *(uint8_t*)0x7fff001fefb2 = t429;
    *(uint8_t*)0x7fff001fefb1 = t430;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14043df6e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412b0d92: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412b0da3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e051ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t403;
    *(uint8_t*)0x7fff001fee36 = t404;
    *(uint8_t*)0x7fff001fee35 = t405;
    *(uint8_t*)0x7fff001fee34 = t406;
    *(uint8_t*)0x7fff001fee33 = t407;
    *(uint8_t*)0x7fff001fee32 = t408;
    *(uint8_t*)0x7fff001fee31 = t409;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e051c8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x140e051f1: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x140e05275: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e05288: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v2916;

    // 0x140e052ae: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v2961;

    // 0x140e052bc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e052cb: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x140e0530a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e05315: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x140e05332: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xda33178b6fbbffe6;

    // 0x140e05344: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x203f3f87df5aca88;

    // 0x140e0534e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3231;

    // 0x140e0535c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x203f3f87df5aca87;

    // 0x140e05380: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3311;

    // 0x140e0538f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xb0;
    *(uint8_t*)0x7fff001fed76 = 0xeb;
    *(uint8_t*)0x7fff001fed75 = 0x7c;
    *(uint8_t*)0x7fff001fed74 = 0xef;
    *(uint8_t*)0x7fff001fed73 = 0x29;
    *(uint8_t*)0x7fff001fed72 = 0xb9;
    *(uint8_t*)0x7fff001fed71 = 0x1d;
    *(uint64_t*)0x7fff001fed70 = v3336;

    // 0x140e0539b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t431;
    *(uint8_t*)0x7fff001feda6 = t432;
    *(uint8_t*)0x7fff001feda5 = t433;
    *(uint8_t*)0x7fff001feda4 = t434;
    *(uint8_t*)0x7fff001feda3 = t435;
    *(uint8_t*)0x7fff001feda2 = t436;
    *(uint8_t*)0x7fff001feda1 = t437;
    *(uint64_t*)0x7fff001feda0 = v3349;

    // 0x140e053a7: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t438;
    *(uint8_t*)0x7fff001fed46 = t439;
    *(uint8_t*)0x7fff001fed45 = t440;
    *(uint8_t*)0x7fff001fed44 = t441;
    *(uint8_t*)0x7fff001fed43 = t442;
    *(uint8_t*)0x7fff001fed42 = t443;
    *(uint8_t*)0x7fff001fed41 = t444;
    *(uint64_t*)0x7fff001fed40 = v3362;

    // 0x140e053b6: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t445;
    *(uint8_t*)0x7fff001fed8e = t446;
    *(uint8_t*)0x7fff001fed8d = t447;
    *(uint8_t*)0x7fff001fed8c = t448;
    *(uint8_t*)0x7fff001fed8b = t449;
    *(uint8_t*)0x7fff001fed8a = t450;
    *(uint8_t*)0x7fff001fed89 = t451;
    *(uint64_t*)0x7fff001fed88 = v3375;

    // 0x140e053cd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t452;
    *(uint8_t*)0x7fff001fedb6 = t453;
    *(uint8_t*)0x7fff001fedb5 = t454;
    *(uint8_t*)0x7fff001fedb4 = t455;
    *(uint8_t*)0x7fff001fedb3 = t456;
    *(uint8_t*)0x7fff001fedb2 = t457;
    *(uint8_t*)0x7fff001fedb1 = t458;
    *(uint64_t*)0x7fff001fedb0 = v3390;

    // 0x140e053d9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t459;
    *(uint8_t*)0x7fff001fedfe = t460;
    *(uint8_t*)0x7fff001fedfd = t461;
    *(uint8_t*)0x7fff001fedfc = t462;
    *(uint8_t*)0x7fff001fedfb = t463;
    *(uint8_t*)0x7fff001fedfa = t464;
    *(uint8_t*)0x7fff001fedf9 = t465;
    *(uint64_t*)0x7fff001fedf8 = v3403;

    // 0x140e053e5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t466;
    *(uint8_t*)0x7fff001fed36 = t467;
    *(uint8_t*)0x7fff001fed35 = t468;
    *(uint8_t*)0x7fff001fed34 = t469;
    *(uint8_t*)0x7fff001fed33 = t470;
    *(uint8_t*)0x7fff001fed32 = t471;
    *(uint8_t*)0x7fff001fed31 = t472;
    *(uint64_t*)0x7fff001fed30 = v3416;

    // 0x140e053fa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3431;

    // 0x140e0549f: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3212;

    // 0x140e054b1: mov qword ptr [rdi + rax], r10
    *(uint64_t*)0x7fff001fed20 = v3620;

    // 0x140e054b5: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x140e05509: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3465;

    // 0x140e05520: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3503;

    // 0x140e05546: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3815;

    // 0x140e05560: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3850;

    // 0x140e05584: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x33;
    *(uint8_t*)0x7fff001fed86 = 0x41;
    *(uint8_t*)0x7fff001fed85 = 0xef;
    *(uint8_t*)0x7fff001fed84 = 0x8f;
    *(uint8_t*)0x7fff001fed83 = 0xc9;
    *(uint8_t*)0x7fff001fed82 = 0xaf;
    *(uint8_t*)0x7fff001fed81 = 0xc2;
    *(uint64_t*)0x7fff001fed80 = v3873;

    // 0x140e05598: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x4f;
    *(uint8_t*)0x7fff001fedd6 = 0x3e;
    *(uint8_t*)0x7fff001fedd5 = 0x1b;
    *(uint8_t*)0x7fff001fedd4 = 0xa8;
    *(uint8_t*)0x7fff001fedd3 = 0xfc;
    *(uint8_t*)0x7fff001fedd2 = 0xc9;
    *(uint8_t*)0x7fff001fedd1 = 0x8c;
    *(uint64_t*)0x7fff001fedd0 = v3910;

    // 0x140e05621: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x6d;
    *(uint8_t*)0x7fff001fed7e = 0x42;
    *(uint8_t*)0x7fff001fed7d = 0x23;
    *(uint8_t*)0x7fff001fed7c = 0xa7;
    *(uint8_t*)0x7fff001fed7b = 0xfa;
    *(uint8_t*)0x7fff001fed7a = 0x3;
    *(uint8_t*)0x7fff001fed79 = 0x3f;
    *(uint64_t*)0x7fff001fed78 = v4055;

    // 0x140e0563a: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4098;

    // 0x140e0569f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4226;

    // 0x140e056b3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4255;

    // 0x140e056fc: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4334;

    // 0x140e0576c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t473;
    *(uint8_t*)0x7fff001fee16 = t474;
    *(uint8_t*)0x7fff001fee15 = t475;
    *(uint8_t*)0x7fff001fee14 = t476;
    *(uint8_t*)0x7fff001fee13 = t477;
    *(uint8_t*)0x7fff001fee12 = t478;
    *(uint8_t*)0x7fff001fee11 = t479;
    *(uint64_t*)0x7fff001fee10 = v4466;

    // 0x140e0580c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4635;

    // 0x140e0583f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4701;

    // 0x140e0586e: mov ecx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x140e05877: mov qword ptr [r15 + rax], r12
    *(uint64_t*)0x7fff001fed20 = v4654;

    // 0x140e0587b: mov qword ptr [r8 + r11], rdi
    *(uint64_t*)0x7fff001fed20 = v4674;

    // 0x140e05893: cmp r13, rcx
    *(bytes<0>*)<sym> = t481;

    // 0x140e0589e: and ecx, esi
    *(bytes<0>*)<sym> = t482;

    // 0x140e058b2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9942777f36319499;

    // 0x140e058c6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9942777f3631949a;

    // 0x140e05904: mov dword ptr [rcx + rsi], ebx
    *(uint32_t*)0x7fff001fed20 = 0xdbba0;

    // 0x140e05950: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t483;
    *(uint8_t*)0x7fff001fede6 = t484;
    *(uint8_t*)0x7fff001fede5 = t485;
    *(uint8_t*)0x7fff001fede4 = t486;
    *(uint8_t*)0x7fff001fede3 = t487;
    *(uint8_t*)0x7fff001fede2 = t488;
    *(uint8_t*)0x7fff001fede1 = t489;
    *(uint64_t*)0x7fff001fede0 = v5004;

    // 0x140e05990: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t490;
    *(uint8_t*)0x7fff001fee16 = t491;
    *(uint8_t*)0x7fff001fee15 = t492;
    *(uint8_t*)0x7fff001fee14 = t493;
    *(uint8_t*)0x7fff001fee13 = t494;
    *(uint8_t*)0x7fff001fee12 = t495;
    *(uint8_t*)0x7fff001fee11 = t496;
    *(uint64_t*)0x7fff001fee10 = v5084;

    // 0x140e059a3: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0xab;
    *(uint8_t*)0x7fff001fed96 = 0x84;
    *(uint8_t*)0x7fff001fed95 = 0x39;
    *(uint8_t*)0x7fff001fed94 = 0xd7;
    *(uint8_t*)0x7fff001fed93 = 0x92;
    *(uint8_t*)0x7fff001fed92 = 0x1;
    *(uint8_t*)0x7fff001fed91 = 0xb4;
    *(uint64_t*)0x7fff001fed90 = v3871;

    // 0x140e059ad: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5130;

    // 0x140e059be: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t497;
    *(uint8_t*)0x7fff001fee1e = t498;
    *(uint8_t*)0x7fff001fee1d = t499;
    *(uint8_t*)0x7fff001fee1c = t500;
    *(uint8_t*)0x7fff001fee1b = t501;
    *(uint8_t*)0x7fff001fee1a = t502;
    *(uint8_t*)0x7fff001fee19 = t503;
    *(uint64_t*)0x7fff001fee18 = v4843;

    // 0x140e05a07: mov qword ptr [r14 + rcx], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x1c;
    *(uint8_t*)0x7fff001fed21 = 0x7;
    *(uint64_t*)0x7fff001fed20 = v5230;

    // 0x140e05a25: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t504;
    *(uint8_t*)0x7fff001fedf6 = t505;
    *(uint8_t*)0x7fff001fedf5 = t506;
    *(uint8_t*)0x7fff001fedf4 = t507;
    *(uint8_t*)0x7fff001fedf3 = t508;
    *(uint8_t*)0x7fff001fedf2 = t509;
    *(uint8_t*)0x7fff001fedf1 = t510;
    *(uint64_t*)0x7fff001fedf0 = v5272;

    // 0x140e05a32: movzx ecx, r11b
    *(bytes<0>*)<sym> = t511;
    *(bytes<0>*)<sym> = t512;

    // 0x140e05a36: and esi, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x140e05a3b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t514;
    *(uint8_t*)0x7fff001fed5e = t515;
    *(uint8_t*)0x7fff001fed5d = t516;
    *(uint8_t*)0x7fff001fed5c = t517;
    *(uint8_t*)0x7fff001fed5b = t518;
    *(uint8_t*)0x7fff001fed5a = t519;
    *(uint8_t*)0x7fff001fed59 = t520;
    *(uint64_t*)0x7fff001fed58 = v5299;

    // 0x140e05a71: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t521;
    *(uint8_t*)0x7fff001fedee = t522;
    *(uint8_t*)0x7fff001feded = t523;
    *(uint8_t*)0x7fff001fedec = t524;
    *(uint8_t*)0x7fff001fedeb = t525;
    *(uint8_t*)0x7fff001fedea = t526;
    *(uint8_t*)0x7fff001fede9 = t527;
    *(uint64_t*)0x7fff001fede8 = v5370;

    // 0x140e05b94: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t528;
    *(uint8_t*)0x7fff001fed66 = t529;
    *(uint8_t*)0x7fff001fed65 = t530;
    *(uint8_t*)0x7fff001fed64 = t531;
    *(uint8_t*)0x7fff001fed63 = t532;
    *(uint8_t*)0x7fff001fed62 = t533;
    *(uint8_t*)0x7fff001fed61 = t534;
    *(uint64_t*)0x7fff001fed60 = v5686;

    // 0x140e05b9e: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5715;

    // 0x140e05be2: and r9d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t535;

    // 0x140e05be9: and r9d, edi
    *(bytes<0>*)<sym> = t536;

    // 0x140e05bec: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t537;
    *(uint8_t*)0x7fff001fee26 = t538;
    *(uint8_t*)0x7fff001fee25 = t539;
    *(uint8_t*)0x7fff001fee24 = t540;
    *(uint8_t*)0x7fff001fee23 = t541;
    *(uint8_t*)0x7fff001fee22 = t542;
    *(uint8_t*)0x7fff001fee21 = t543;
    *(uint64_t*)0x7fff001fee20 = v5806;

    // 0x140e05cec: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v6110;

    // 0x140e05d38: cmp r14, rcx
    *(bytes<0>*)<sym> = t544;

    // 0x140e05da1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t545;
    *(uint8_t*)0x7fff001fee06 = t546;
    *(uint8_t*)0x7fff001fee05 = t547;
    *(uint8_t*)0x7fff001fee04 = t548;
    *(uint8_t*)0x7fff001fee03 = t549;
    *(uint8_t*)0x7fff001fee02 = t550;
    *(uint8_t*)0x7fff001fee01 = t551;
    *(uint64_t*)0x7fff001fee00 = v6335;

    // 0x140e05dc5: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t552;
    *(uint8_t*)0x7fff001fedbe = t553;
    *(uint8_t*)0x7fff001fedbd = t554;
    *(uint8_t*)0x7fff001fedbc = t555;
    *(uint8_t*)0x7fff001fedbb = t556;
    *(uint8_t*)0x7fff001fedba = t557;
    *(uint8_t*)0x7fff001fedb9 = t558;
    *(uint64_t*)0x7fff001fedb8 = v6394;

    // 0x140e05df3: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6262;

    // 0x140e05e05: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t559;
    *(uint8_t*)0x7fff001feda6 = t560;
    *(uint8_t*)0x7fff001feda5 = t561;
    *(uint8_t*)0x7fff001feda4 = t562;
    *(uint8_t*)0x7fff001feda3 = t563;
    *(uint8_t*)0x7fff001feda2 = t564;
    *(uint8_t*)0x7fff001feda1 = t565;
    *(uint64_t*)0x7fff001feda0 = v6485;

    // 0x140e05f54: mov qword ptr [r15], r11
    *(uint8_t*)0x7fff001fee47 = t566;
    *(uint8_t*)0x7fff001fee46 = t567;
    *(uint8_t*)0x7fff001fee45 = t568;
    *(uint8_t*)0x7fff001fee44 = t569;
    *(uint8_t*)0x7fff001fee43 = t570;
    *(uint8_t*)0x7fff001fee42 = t571;
    *(uint8_t*)0x7fff001fee41 = t572;
    *(uint64_t*)0x7fff001fee40 = v6833;

    // 0x140e05f5e: mov qword ptr [r15 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t573;
    *(uint8_t*)0x7fff001fee4e = t574;
    *(uint8_t*)0x7fff001fee4d = t575;
    *(uint8_t*)0x7fff001fee4c = t576;
    *(uint8_t*)0x7fff001fee4b = t577;
    *(uint8_t*)0x7fff001fee4a = t578;
    *(uint8_t*)0x7fff001fee49 = t579;
    *(uint64_t*)0x7fff001fee48 = v6846;

    // 0x140e05f62: mov qword ptr [r15 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t580;
    *(uint8_t*)0x7fff001fee76 = t581;
    *(uint8_t*)0x7fff001fee75 = t582;
    *(uint8_t*)0x7fff001fee74 = t583;
    *(uint8_t*)0x7fff001fee73 = t584;
    *(uint8_t*)0x7fff001fee72 = t585;
    *(uint8_t*)0x7fff001fee71 = t586;
    *(uint64_t*)0x7fff001fee70 = v6569;

    // 0x140e05f66: mov qword ptr [r15 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t587;
    *(uint8_t*)0x7fff001feece = t588;
    *(uint8_t*)0x7fff001feecd = t589;
    *(uint8_t*)0x7fff001feecc = t590;
    *(uint8_t*)0x7fff001feecb = t591;
    *(uint8_t*)0x7fff001feeca = t592;
    *(uint8_t*)0x7fff001feec9 = t593;
    *(uint64_t*)0x7fff001feec8 = v6761;

    // 0x140e05f6d: mov qword ptr [r15 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t594;
    *(uint8_t*)0x7fff001fef2e = t595;
    *(uint8_t*)0x7fff001fef2d = t596;
    *(uint8_t*)0x7fff001fef2c = t597;
    *(uint8_t*)0x7fff001fef2b = t598;
    *(uint8_t*)0x7fff001fef2a = t599;
    *(uint8_t*)0x7fff001fef29 = t600;
    *(uint64_t*)0x7fff001fef28 = v6737;

    // 0x140e05f74: mov qword ptr [r15 + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v6753;

    // 0x140e05f7b: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t601;
    *(uint8_t*)0x7fff001fefb6 = t602;
    *(uint8_t*)0x7fff001fefb5 = t603;
    *(uint8_t*)0x7fff001fefb4 = t604;
    *(uint8_t*)0x7fff001fefb3 = t605;
    *(uint8_t*)0x7fff001fefb2 = t606;
    *(uint8_t*)0x7fff001fefb1 = t607;
    *(uint64_t*)0x7fff001fefb0 = v6777;

    // 0x140e05f8d: movzx eax, al
    *(bytes<0>*)<sym> = t608;
    *(bytes<0>*)<sym> = t609;

    // 0x140e05f94: or eax, r14d
    *(bytes<0>*)<sym> = t610;

    // 0x140e05fd6: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t611;
    *(uint8_t*)0x7fff001fefde = t612;
    *(uint8_t*)0x7fff001fefdd = t613;
    *(uint8_t*)0x7fff001fefdc = t614;
    *(uint8_t*)0x7fff001fefdb = t615;
    *(uint8_t*)0x7fff001fefda = t616;
    *(uint8_t*)0x7fff001fefd9 = t617;
    *(uint64_t*)0x7fff001fefd8 = v7012;

    // 0x140e0604d: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t618;
    *(uint8_t*)0x7fff001fefe6 = t619;
    *(uint8_t*)0x7fff001fefe5 = t620;
    *(uint8_t*)0x7fff001fefe4 = t621;
    *(uint8_t*)0x7fff001fefe3 = t622;
    *(uint8_t*)0x7fff001fefe2 = t623;
    *(uint8_t*)0x7fff001fefe1 = t624;
    *(uint64_t*)0x7fff001fefe0 = v7147;

    // 0x140216fbe: push rbp
    *(uint8_t*)0x7fff001fee37 = t625;
    *(uint8_t*)0x7fff001fee36 = t626;
    *(uint8_t*)0x7fff001fee35 = t627;
    *(uint8_t*)0x7fff001fee34 = t628;
    *(uint8_t*)0x7fff001fee33 = t629;
    *(uint8_t*)0x7fff001fee32 = t630;
    *(uint8_t*)0x7fff001fee31 = t631;
    *(uint64_t*)0x7fff001fee30 = v7341;

    // 0x140216fea: cmp rdx, rcx
    *(bytes<0>*)<sym> = t632;

    // 0x140217032: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t633;
    *(uint8_t*)0x7fff001fedf6 = t634;
    *(uint8_t*)0x7fff001fedf5 = t635;
    *(uint8_t*)0x7fff001fedf4 = t636;
    *(uint8_t*)0x7fff001fedf3 = t637;
    *(uint8_t*)0x7fff001fedf2 = t638;
    *(uint8_t*)0x7fff001fedf1 = t639;
    *(uint64_t*)0x7fff001fedf0 = v7443;

    // 0x140217043: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t640;
    *(uint8_t*)0x7fff001fee0e = t641;
    *(uint8_t*)0x7fff001fee0d = t642;
    *(uint8_t*)0x7fff001fee0c = t643;
    *(uint8_t*)0x7fff001fee0b = t644;
    *(uint8_t*)0x7fff001fee0a = t645;
    *(uint8_t*)0x7fff001fee09 = t646;
    *(uint64_t*)0x7fff001fee08 = v7372;

    // 0x14021712a: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t647;
    *(uint8_t*)0x7fff001fee06 = t648;
    *(uint8_t*)0x7fff001fee05 = t649;
    *(uint8_t*)0x7fff001fee04 = t650;
    *(uint8_t*)0x7fff001fee03 = t651;
    *(uint8_t*)0x7fff001fee02 = t652;
    *(uint8_t*)0x7fff001fee01 = t653;
    *(uint64_t*)0x7fff001fee00 = v7735;

    // 0x140217132: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t654;
    *(uint8_t*)0x7fff001fedfe = t655;
    *(uint8_t*)0x7fff001fedfd = t656;
    *(uint8_t*)0x7fff001fedfc = t657;
    *(uint8_t*)0x7fff001fedfb = t658;
    *(uint8_t*)0x7fff001fedfa = t659;
    *(uint8_t*)0x7fff001fedf9 = t660;
    *(uint64_t*)0x7fff001fedf8 = v7750;

    // 0x140217136: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7391;

    // 0x140217192: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3439e41992c3f028;

    // 0x140217244: mov ebx, edx
    *(bytes<0>*)<sym> = t661;

    // 0x140217246: and ebx, edi
    *(bytes<0>*)<sym> = t662;

    // 0x140217289: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t663;
    *(uint8_t*)0x7fff001fee26 = t664;
    *(uint8_t*)0x7fff001fee25 = t665;
    *(uint8_t*)0x7fff001fee24 = t666;
    *(uint8_t*)0x7fff001fee23 = t667;
    *(uint8_t*)0x7fff001fee22 = t668;
    *(uint8_t*)0x7fff001fee21 = t669;
    *(uint64_t*)0x7fff001fee20 = v8159;

    // 0x14021729d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v8174;

    // 0x1402172a9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t670;
    *(uint8_t*)0x7fff001fee1e = t671;
    *(uint8_t*)0x7fff001fee1d = t672;
    *(uint8_t*)0x7fff001fee1c = t673;
    *(uint8_t*)0x7fff001fee1b = t674;
    *(uint8_t*)0x7fff001fee1a = t675;
    *(uint8_t*)0x7fff001fee19 = t676;
    *(uint64_t*)0x7fff001fee18 = v8187;

    // 0x1402172b9: mov qword ptr [r13 + rcx], r9
    *(uint8_t*)0x7fff001ff06f = t677;
    *(uint8_t*)0x7fff001ff06e = t678;
    *(uint8_t*)0x7fff001ff06d = t679;
    *(uint8_t*)0x7fff001ff06c = t680;
    *(uint8_t*)0x7fff001ff06b = t681;
    *(uint8_t*)0x7fff001ff06a = t682;
    *(uint8_t*)0x7fff001ff069 = t683;
    *(uint64_t*)0x7fff001ff068 = v8202;

    // 0x1402172dc: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x145a8f47efc4932a;

    // 0x14021736d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t684;
    *(uint8_t*)0x7fff001fee46 = t685;
    *(uint8_t*)0x7fff001fee45 = t686;
    *(uint8_t*)0x7fff001fee44 = t687;
    *(uint8_t*)0x7fff001fee43 = t688;
    *(uint8_t*)0x7fff001fee42 = t689;
    *(uint8_t*)0x7fff001fee41 = t690;
    *(uint64_t*)0x7fff001fee40 = v8400;

    // 0x140217371: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t691;
    *(uint8_t*)0x7fff001feece = t692;
    *(uint8_t*)0x7fff001feecd = t693;
    *(uint8_t*)0x7fff001feecc = t694;
    *(uint8_t*)0x7fff001feecb = t695;
    *(uint8_t*)0x7fff001feeca = t696;
    *(uint8_t*)0x7fff001feec9 = t697;
    *(uint64_t*)0x7fff001feec8 = v8429;

    // 0x140217379: mov qword ptr [r12 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v8263;

    // 0x14021739c: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t698;
    *(uint8_t*)0x7fff001fefe6 = t699;
    *(uint8_t*)0x7fff001fefe5 = t700;
    *(uint8_t*)0x7fff001fefe4 = t701;
    *(uint8_t*)0x7fff001fefe3 = t702;
    *(uint8_t*)0x7fff001fefe2 = t703;
    *(uint8_t*)0x7fff001fefe1 = t704;
    *(uint64_t*)0x7fff001fefe0 = v8481;

    // 0x1402173bf: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t705;
    *(uint8_t*)0x7fff001fefee = t706;
    *(uint8_t*)0x7fff001fefed = t707;
    *(uint8_t*)0x7fff001fefec = t708;
    *(uint8_t*)0x7fff001fefeb = t709;
    *(uint8_t*)0x7fff001fefea = t710;
    *(uint8_t*)0x7fff001fefe9 = t711;
    *(uint64_t*)0x7fff001fefe8 = v8524;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v8587;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t712;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v6904;
    *(uint8_t*)0x7fff001ff02e = v6905;
    *(uint8_t*)0x7fff001ff02d = v6906;
    *(uint8_t*)0x7fff001ff02c = v6907;
    *(uint8_t*)0x7fff001ff02b = v6908;
    *(uint8_t*)0x7fff001ff02a = v6909;
    *(uint8_t*)0x7fff001ff029 = v6910;
    *(uint128_t*)0x7fff001ff028 = v8673;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t713;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2595;
    *(uint8_t*)0x7fff001ff016 = v2596;
    *(uint8_t*)0x7fff001ff015 = v2597;
    *(uint8_t*)0x7fff001ff014 = v2598;
    *(uint8_t*)0x7fff001ff013 = v2599;
    *(uint8_t*)0x7fff001ff012 = v2600;
    *(uint8_t*)0x7fff001ff011 = v2601;
    *(uint8_t*)0x7fff001ff010 = v2602;
    *(uint8_t*)0x7fff001ff00f = v2584;
    *(uint8_t*)0x7fff001ff00e = v2585;
    *(uint8_t*)0x7fff001ff00d = v2586;
    *(uint8_t*)0x7fff001ff00c = v2587;
    *(uint8_t*)0x7fff001ff00b = v2588;
    *(uint8_t*)0x7fff001ff00a = v2589;
    *(uint8_t*)0x7fff001ff009 = v2590;
    *(uint128_t*)0x7fff001ff008 = v8734;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t714;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v8825;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t715;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v2483;
    *(uint8_t*)0x7fff001fefbe = v2484;
    *(uint8_t*)0x7fff001fefbd = v2485;
    *(uint8_t*)0x7fff001fefbc = v2486;
    *(uint8_t*)0x7fff001fefbb = v2487;
    *(uint8_t*)0x7fff001fefba = v2488;
    *(uint8_t*)0x7fff001fefb9 = v2489;
    *(uint128_t*)0x7fff001fefb8 = v8886;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t716;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v6893;
    *(uint8_t*)0x7fff001fefae = v6894;
    *(uint8_t*)0x7fff001fefad = v6895;
    *(uint8_t*)0x7fff001fefac = v6896;
    *(uint8_t*)0x7fff001fefab = v6897;
    *(uint8_t*)0x7fff001fefaa = v6898;
    *(uint8_t*)0x7fff001fefa9 = v6899;
    *(uint128_t*)0x7fff001fefa8 = v8917;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t717;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v6882;
    *(uint8_t*)0x7fff001fefa6 = v6883;
    *(uint8_t*)0x7fff001fefa5 = v6884;
    *(uint8_t*)0x7fff001fefa4 = v6885;
    *(uint8_t*)0x7fff001fefa3 = v6886;
    *(uint8_t*)0x7fff001fefa2 = v6887;
    *(uint8_t*)0x7fff001fefa1 = v6888;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v8948;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t718;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v8449;
    *(uint8_t*)0x7fff001fef46 = v8450;
    *(uint8_t*)0x7fff001fef45 = v8451;
    *(uint8_t*)0x7fff001fef44 = v8452;
    *(uint8_t*)0x7fff001fef43 = v8453;
    *(uint8_t*)0x7fff001fef42 = v8454;
    *(uint8_t*)0x7fff001fef41 = v8455;
    *(uint8_t*)0x7fff001fef3f = v2214;
    *(uint8_t*)0x7fff001fef3e = v2215;
    *(uint8_t*)0x7fff001fef3d = v2216;
    *(uint8_t*)0x7fff001fef3c = v2217;
    *(uint8_t*)0x7fff001fef3b = v2218;
    *(uint8_t*)0x7fff001fef3a = v2219;
    *(uint8_t*)0x7fff001fef39 = v2220;
    *(uint128_t*)0x7fff001fef38 = v9129;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t719;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2184;
    *(uint8_t*)0x7fff001fef16 = v2185;
    *(uint8_t*)0x7fff001fef15 = v2186;
    *(uint8_t*)0x7fff001fef14 = v2187;
    *(uint8_t*)0x7fff001fef13 = v2188;
    *(uint8_t*)0x7fff001fef12 = v2189;
    *(uint8_t*)0x7fff001fef11 = v2190;
    *(uint8_t*)0x7fff001fef10 = v2191;
    *(uint8_t*)0x7fff001fef0f = v2165;
    *(uint8_t*)0x7fff001fef0e = v2166;
    *(uint8_t*)0x7fff001fef0d = v2167;
    *(uint8_t*)0x7fff001fef0c = v2168;
    *(uint8_t*)0x7fff001fef0b = v2169;
    *(uint8_t*)0x7fff001fef0a = v2170;
    *(uint8_t*)0x7fff001fef09 = v2171;
    *(uint128_t*)0x7fff001fef08 = v9220;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x60;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x4;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t720;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v6860;
    *(uint8_t*)0x7fff001feeee = v6861;
    *(uint8_t*)0x7fff001feeed = v6862;
    *(uint8_t*)0x7fff001feeec = v6863;
    *(uint8_t*)0x7fff001feeeb = v6864;
    *(uint8_t*)0x7fff001feeea = v6865;
    *(uint8_t*)0x7fff001feee9 = v6866;
    *(uint128_t*)0x7fff001feee8 = v9281;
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
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t721;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v6849;
    *(uint8_t*)0x7fff001feec6 = v6850;
    *(uint8_t*)0x7fff001feec5 = v6851;
    *(uint8_t*)0x7fff001feec4 = v6852;
    *(uint8_t*)0x7fff001feec3 = v6853;
    *(uint8_t*)0x7fff001feec2 = v6854;
    *(uint8_t*)0x7fff001feec1 = v6855;
    *(uint8_t*)0x7fff001feec0 = v6856;
    *(uint8_t*)0x7fff001feebf = v8438;
    *(uint8_t*)0x7fff001feebe = v8439;
    *(uint8_t*)0x7fff001feebd = v8440;
    *(uint8_t*)0x7fff001feebc = v8441;
    *(uint8_t*)0x7fff001feebb = v8442;
    *(uint8_t*)0x7fff001feeba = v8443;
    *(uint8_t*)0x7fff001feeb9 = v8444;
    *(uint128_t*)0x7fff001feeb8 = v9372;

    // 0x14003ab96: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feebf = t722;
    *(uint8_t*)0x7fff001feebe = t723;
    *(uint8_t*)0x7fff001feebd = t724;
    *(uint8_t*)0x7fff001feebc = t725;
    *(uint8_t*)0x7fff001feebb = t726;
    *(uint8_t*)0x7fff001feeba = t727;
    *(uint8_t*)0x7fff001feeb9 = t728;
    *(uint64_t*)0x7fff001feeb8 = v9427;

    // 0x14003aba7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = t729;
    *(uint8_t*)0x7fff001ff05e = t730;
    *(uint8_t*)0x7fff001ff05d = t731;
    *(uint8_t*)0x7fff001ff05c = t732;
    *(uint8_t*)0x7fff001ff05b = t733;
    *(uint8_t*)0x7fff001ff05a = t734;
    *(uint8_t*)0x7fff001ff059 = t735;
    *(uint64_t*)0x7fff001ff058 = v9448;

    // 0x140216fbe: push rbp
    *(uint8_t*)0x7fff001feea7 = t736;
    *(uint8_t*)0x7fff001feea6 = t737;
    *(uint8_t*)0x7fff001feea5 = t738;
    *(uint8_t*)0x7fff001feea4 = t739;
    *(uint8_t*)0x7fff001feea3 = t740;
    *(uint8_t*)0x7fff001feea2 = t741;
    *(uint8_t*)0x7fff001feea1 = t742;
    *(uint64_t*)0x7fff001feea0 = v8583;

    // 0x140216fea: cmp rdx, rcx
    *(bytes<0>*)<sym> = t743;

    // 0x140217032: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fee67 = t744;
    *(uint8_t*)0x7fff001fee66 = t745;
    *(uint8_t*)0x7fff001fee65 = t746;
    *(uint8_t*)0x7fff001fee64 = t747;
    *(uint8_t*)0x7fff001fee63 = t748;
    *(uint8_t*)0x7fff001fee62 = t749;
    *(uint8_t*)0x7fff001fee61 = t750;
    *(uint64_t*)0x7fff001fee60 = v9584;

    // 0x140217043: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee7f = t751;
    *(uint8_t*)0x7fff001fee7e = t752;
    *(uint8_t*)0x7fff001fee7d = t753;
    *(uint8_t*)0x7fff001fee7c = t754;
    *(uint8_t*)0x7fff001fee7b = t755;
    *(uint8_t*)0x7fff001fee7a = t756;
    *(uint8_t*)0x7fff001fee79 = t757;
    *(uint64_t*)0x7fff001fee78 = v9513;

    // 0x14021712a: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t758;
    *(uint8_t*)0x7fff001fee76 = t759;
    *(uint8_t*)0x7fff001fee75 = t760;
    *(uint8_t*)0x7fff001fee74 = t761;
    *(uint8_t*)0x7fff001fee73 = t762;
    *(uint8_t*)0x7fff001fee72 = t763;
    *(uint8_t*)0x7fff001fee71 = t764;
    *(uint64_t*)0x7fff001fee70 = v9876;

    // 0x140217132: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fee6f = t765;
    *(uint8_t*)0x7fff001fee6e = t766;
    *(uint8_t*)0x7fff001fee6d = t767;
    *(uint8_t*)0x7fff001fee6c = t768;
    *(uint8_t*)0x7fff001fee6b = t769;
    *(uint8_t*)0x7fff001fee6a = t770;
    *(uint8_t*)0x7fff001fee69 = t771;
    *(uint64_t*)0x7fff001fee68 = v9891;

    // 0x140217136: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v9532;

    // 0x140217192: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3439e41992c3f028;

    // 0x140217244: mov ebx, edx
    *(bytes<0>*)<sym> = t772;

    // 0x140217246: and ebx, edi
    *(bytes<0>*)<sym> = t773;

    // 0x140217289: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee97 = t774;
    *(uint8_t*)0x7fff001fee96 = t775;
    *(uint8_t*)0x7fff001fee95 = t776;
    *(uint8_t*)0x7fff001fee94 = t777;
    *(uint8_t*)0x7fff001fee93 = t778;
    *(uint8_t*)0x7fff001fee92 = t779;
    *(uint8_t*)0x7fff001fee91 = t780;
    *(uint64_t*)0x7fff001fee90 = v10300;

    // 0x14021729d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x40;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x3d;
    *(uint64_t*)0x7fff001fee80 = v10315;

    // 0x1402172a9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v10328;

    // 0x1402172b9: mov qword ptr [r13 + rcx], r9
    *(uint8_t*)0x7fff001fee5f = t781;
    *(uint8_t*)0x7fff001fee5e = t782;
    *(uint8_t*)0x7fff001fee5d = t783;
    *(uint8_t*)0x7fff001fee5c = t784;
    *(uint8_t*)0x7fff001fee5b = t785;
    *(uint8_t*)0x7fff001fee5a = t786;
    *(uint8_t*)0x7fff001fee59 = t787;
    *(uint64_t*)0x7fff001fee58 = v10343;

    // 0x1402172dc: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x145a8f47efc4932a;

    // 0x14021736d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feebf = t788;
    *(uint8_t*)0x7fff001feebe = t789;
    *(uint8_t*)0x7fff001feebd = t790;
    *(uint8_t*)0x7fff001feebc = t791;
    *(uint8_t*)0x7fff001feebb = t792;
    *(uint8_t*)0x7fff001feeba = t793;
    *(uint8_t*)0x7fff001feeb9 = t794;
    *(uint64_t*)0x7fff001feeb8 = v10541;

    // 0x140217371: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001fef47 = t795;
    *(uint8_t*)0x7fff001fef46 = t796;
    *(uint8_t*)0x7fff001fef45 = t797;
    *(uint8_t*)0x7fff001fef44 = t798;
    *(uint8_t*)0x7fff001fef43 = t799;
    *(uint8_t*)0x7fff001fef42 = t800;
    *(uint8_t*)0x7fff001fef41 = t801;
    *(uint64_t*)0x7fff001fef40 = v10570;

    // 0x140217379: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001ff057 = t802;
    *(uint8_t*)0x7fff001ff056 = t803;
    *(uint8_t*)0x7fff001ff055 = t804;
    *(uint8_t*)0x7fff001ff054 = t805;
    *(uint8_t*)0x7fff001ff053 = t806;
    *(uint8_t*)0x7fff001ff052 = t807;
    *(uint8_t*)0x7fff001ff051 = t808;
    *(uint64_t*)0x7fff001ff050 = v10404;

    // 0x14021739c: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff05f = t809;
    *(uint8_t*)0x7fff001ff05e = t810;
    *(uint8_t*)0x7fff001ff05d = t811;
    *(uint8_t*)0x7fff001ff05c = t812;
    *(uint8_t*)0x7fff001ff05b = t813;
    *(uint8_t*)0x7fff001ff05a = t814;
    *(uint8_t*)0x7fff001ff059 = t815;
    *(uint64_t*)0x7fff001ff058 = v10622;

    // 0x1402173bf: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001ff067 = t816;
    *(uint8_t*)0x7fff001ff066 = t817;
    *(uint8_t*)0x7fff001ff065 = t818;
    *(uint8_t*)0x7fff001ff064 = t819;
    *(uint8_t*)0x7fff001ff063 = t820;
    *(uint8_t*)0x7fff001ff062 = t821;
    *(uint8_t*)0x7fff001ff061 = t822;
    *(uint64_t*)0x7fff001ff060 = v10665;

    // 0x140395bf3: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x39;
    *(uint8_t*)0x7fff001feeb1 = 0x5b;
    *(uint64_t*)0x7fff001feeb0 = 0x140395bf8;
```
