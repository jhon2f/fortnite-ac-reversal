# Devirtualized pseudocode — chain driver_140390ef3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140390ef3` |
| seed | `0x5597fe0b7dce1c95` |
| insns_emulated | `3882` |
| expected_insns | `1417` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12c6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1302 |
| raw mem_writes | 6308 |
| stmts after lifting | 2884 |
| constant-only writes before fold | 1620 |
| constant-only writes after fold  | 1620 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 880 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff0f0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12c8
```

## CSE common sub-expressions

```
    t1 = (v4369 * v4371)
    t2 = (v4401 * v4371)
    t3 = (v4403 + v4306)
    t4 = (v4588 - v4578)
    t5 = (v4675 - v4306)
    t6 = (v4677 - v4671)
    t7 = (v4922 ^ v4947)
    t8 = (v4949 - v4939)
    t9 = (v4964 + v4956)
   t10 = (v5238 ^ v4947)
   t11 = (v5830 - v5823)
   t12 = (v5840 + v5823)
   t13 = (v5852 - v5844)
   t14 = (v5868 - v5844)
   t15 = (v6269 ^ v6265)
   t16 = (v6271 * v6265)
   t17 = (v6282 >> 0x3c)
   t18 = (v6291 >> 0x20)
   t19 = (v6293 >> (zext<64>(extract<7:0>(v6284)) & 0x3f))
   t20 = (v6300 ^ v6278)
   t21 = (v6317 * v6265)
   t22 = (v6330 ^ v6328)
   t23 = (v6332 * v6328)
   t24 = (v6343 >> 0x3c)
   t25 = (v6352 >> 0x20)
   t26 = (v6354 >> (zext<64>(extract<7:0>(v6345)) & 0x3f))
   t27 = (v6361 ^ v6339)
   t28 = (v6368 * v6328)
   t29 = (v6375 ^ v6324)
   t30 = (v6388 ^ v6386)
   t31 = (v6390 * v6386)
   t32 = (v6401 >> 0x3c)
   t33 = (v6410 >> 0x20)
   t34 = (v6412 >> (zext<64>(extract<7:0>(v6403)) & 0x3f))
   t35 = (v6426 + v6379)
   t36 = (v6419 ^ v6397)
   t37 = (v6436 * v6386)
   t38 = (v6443 ^ v6324)
   t39 = (v6456 ^ v6454)
   t40 = (v6458 * v6454)
   t41 = (v6469 >> 0x3c)
   t42 = (v6478 >> 0x20)
   t43 = (v6480 >> (zext<64>(extract<7:0>(v6471)) & 0x3f))
   t44 = (v6494 ^ v6447)
   t45 = (v6487 ^ v6465)
   t46 = (v6503 * v6454)
   t47 = (v6510 ^ v6324)
   t48 = (v6521 ^ v6514)
   t49 = (v6523 | v6496)
   t50 = concat(0x0, ((v6557 == 1) ? 0x1 : 0x0))
   t51 = (v6563 ^ v6561)
   t52 = (v6565 * v6561)
   t53 = (v6576 >> 0x3c)
   t54 = (v6585 >> 0x20)
   t55 = (v6587 >> (zext<64>(extract<7:0>(v6578)) & 0x3f))
   t56 = (v6594 ^ v6572)
   t57 = (v6601 * v6561)
   t58 = (v6608 ^ v6324)
   t59 = concat(0x0, ((v6634 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v6638)
   t61 = (v6639 * v6428)
   t62 = (v6654 ^ v6650)
   t63 = (v6656 * v6650)
   t64 = (v6667 >> 0x3c)
   t65 = (v6676 >> 0x20)
   t66 = (v6678 >> (zext<64>(extract<7:0>(v6669)) & 0x3f))
   t67 = (v6694 ^ v6692)
   t68 = (v6696 * v6692)
   t69 = (v6707 >> 0x3c)
   t70 = (v6716 >> 0x20)
   t71 = (v6718 >> (zext<64>(extract<7:0>(v6709)) & 0x3f))
   t72 = (v6685 ^ v6663)
   t73 = (v6732 * v6650)
   t74 = (v6725 ^ v6703)
   t75 = (v6743 * v6692)
   t76 = (v6776 - v6646)
   t77 = (v6778 + 0x8326)
   t78 = (v6750 ^ v6739)
   t79 = concat(0x0, ((v6820 == 1) ? 0x1 : 0x0))
   t80 = (v6833 ^ v6831)
   t81 = (v6835 * v6831)
   t82 = (v6846 >> 0x3c)
   t83 = (v6855 >> 0x20)
   t84 = (v6857 >> (zext<64>(extract<7:0>(v6848)) & 0x3f))
   t85 = (v6864 ^ v6842)
   t86 = (v6871 * v6831)
   t87 = (v6878 ^ v6739)
   t88 = concat(extract<63:8>(v6703), ((v6897 == 1) ? 0x1 : 0x0))
   t89 = (v6907 ^ v6905)
   t90 = (v6909 * v6905)
   t91 = (v6920 >> 0x3c)
   t92 = (v6929 >> 0x20)
   t93 = (v6931 >> (zext<64>(extract<7:0>(v6922)) & 0x3f))
   t94 = (v6938 ^ v6916)
   t95 = (v6945 * v6905)
   t96 = zext<?>(v6956)
   t97 = concat(extract<63:8>(v6957), (((v6820 == 1) ? 0x1 : 0x0) & ((v6897 == 1) ? 0x1 : 0x0)))
   t98 = concat(extract<63:8>(v6957), ((((v6820 == 1) ? 0x1 : 0x0) & ((v6897 == 1) ? 0x1 : 0x0)) & 0x1))
   t99 = (v6952 ^ v6739)
  t100 = concat(0x0, ((v6995 == 1) ? 0x1 : 0x0))
  t101 = (v7008 ^ v7006)
  t102 = (v7010 * v7006)
  t103 = (v7021 >> 0x3c)
  t104 = (v7030 >> 0x20)
  t105 = (v7032 >> (zext<64>(extract<7:0>(v7023)) & 0x3f))
  t106 = (v7039 ^ v7017)
  t107 = (v7046 * v7006)
  t108 = (v7053 ^ v6739)
  t109 = (v7075 + v6646)
  t110 = (v6646 + v6794)
  t111 = (v7104 - v7096)
  t112 = (v7114 + v7106)
  t113 = (v7126 ^ v7124)
  t114 = (v7128 * v7124)
  t115 = (v7139 >> 0x3c)
  t116 = (v7148 >> 0x20)
  t117 = (v7150 >> (zext<64>(extract<7:0>(v7141)) & 0x3f))
  t118 = (v7166 ^ v7164)
  t119 = (v7168 * v7164)
  t120 = (v7179 >> 0x3c)
  t121 = (v7188 >> 0x20)
  t122 = (v7190 >> (zext<64>(extract<7:0>(v7181)) & 0x3f))
  t123 = (v7157 ^ v7135)
  t124 = (v7204 * v7124)
  t125 = (v7197 ^ v7175)
  t126 = (v7215 * v7164)
  t127 = zext<?>(v7227)
  t128 = zext<?>(v7230)
  t129 = (v7249 * v7231)
  t130 = (v7096 + v7251)
  t131 = (v7285 - v7277)
  t132 = -(v7277)
  t133 = (v7211 ^ v7222)
  t134 = concat(0x0, ((v7342 == 1) ? 0x1 : 0x0))
  t135 = (v7355 ^ v7353)
  t136 = (v7357 * v7353)
  t137 = (v7368 >> 0x3c)
  t138 = (v7377 >> 0x20)
  t139 = (v7379 >> (zext<64>(extract<7:0>(v7370)) & 0x3f))
  t140 = (v7386 ^ v7364)
  t141 = (v7393 * v7353)
  t142 = (v7400 ^ v7222)
  t143 = concat(extract<63:8>(v6957), ((v7419 == 1) ? 0x1 : 0x0))
  t144 = (v7429 ^ v7427)
  t145 = (v7431 * v7427)
  t146 = (v7442 >> 0x3c)
  t147 = (v7451 >> 0x20)
  t148 = (v7453 >> (zext<64>(extract<7:0>(v7444)) & 0x3f))
  t149 = (v7460 ^ v7438)
  t150 = (v7484 * v7427)
  t151 = zext<?>(v7495)
  t152 = concat(extract<63:8>(v7496), (((v7342 == 1) ? 0x1 : 0x0) & ((v7419 == 1) ? 0x1 : 0x0)))
  t153 = concat(extract<63:8>(v7496), 0x0)
  t154 = (v7491 ^ v7222)
  t155 = concat(0x0, ((v7534 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v7544)
  t157 = (v6652 ^ v7554)
  t158 = (v7556 * v7554)
  t159 = (v7567 >> 0x3c)
  t160 = (v7576 >> 0x20)
  t161 = (v7578 >> (zext<64>(extract<7:0>(v7569)) & 0x3f))
  t162 = (v7585 ^ v7563)
  t163 = (v7592 * v7554)
  t164 = (v7599 ^ v7222)
  t165 = (v7653 + v7610)
  t166 = (v7655 + v7645)
  t167 = (v7702 + v7694)
  t168 = (v8138 + v8146)
  t169 = (v6794 + v7077)
  t170 = (v8162 + v7251)
  t171 = (v8194 + v8186)
  t172 = (v8290 * v8272)
  t173 = (v8298 - v8292)
  t174 = (v8260 - v8292)
  t175 = (v8432 * v8470)
  t176 = (v8468 | v6758)
  t177 = (v8538 * v8523)
  t178 = (v8506 - v8540)
  t179 = (v8519 - v8556)
  t180 = (v8564 - v8502)
  t181 = (v8556 + v8502)
  t182 = (v8523 - v8556)
  t183 = (v8647 * v8531)
  t184 = (v8665 - v8653)
  t185 = (v8677 + v8669)
  t186 = (v8687 * v8661)
  t187 = (v8689 - v8653)
  t188 = (v8639 - v8721)
  t189 = (v8796 - v8798)
  t190 = (v8800 * v8808)
  t191 = (v8815 + v8798)
  t192 = zext<?>(v8864)
  t193 = concat(extract<63:8>(v8865), (((v7534 == 1) ? 0x1 : 0x0) & ((v7419 == 1) ? 0x1 : 0x0)))
  t194 = concat(extract<63:8>(v8865), 0x0)
  t195 = zext<?>(v8901)
  t196 = concat(extract<63:8>(v8902), (((v6995 == 1) ? 0x1 : 0x0) & 0x1))
  t197 = concat(extract<63:8>(v8902), ((((v6995 == 1) ? 0x1 : 0x0) & 0x1) & ((v6897 == 1) ? 0x1 : 0x0)))
  t198 = zext<?>(v8919)
  t199 = zext<?>(v8922)
  t200 = zext<?>(v8925)
  t201 = zext<?>(v8942)
  t202 = zext<?>(v8952)
  t203 = (v9003 * v8833)
  t204 = extract<127:64>((zext<?>(v9003) * 0xe921b400a014e60a))
  t205 = (v8845 * v8996)
  t206 = (v9006 + v9010)
  t207 = (v9005 + v8829)
  t208 = (v9014 + zext<?>(v9024))
  t209 = (v8470 * v3370)
  t210 = zext<?>(v9087)
  t211 = (v9092 - v9088)
  t212 = (v9102 + v9088)
  t213 = -(v9106)
  t214 = (v9122 * v9130)
  t215 = (v9106 + v9132)
  t216 = (v9136 - v9132)
  t217 = (v9187 * v8808)
  t218 = (v9218 - v9220)
  t219 = (v9222 * v8808)
  t220 = (v9230 + v9220)
  t221 = (v9341 - v9343)
  t222 = (v9345 * v8808)
  t223 = (v9353 + v9343)
  t224 = (v9376 - v9378)
  t225 = (v9380 * v8808)
  t226 = (v9388 + v9378)
  t227 = (v9402 * v8996)
  t228 = (v9410 * v9408)
  t229 = extract<127:64>((zext<?>(v9410) * 0x2fa85cf14e13e0ba))
  t230 = (v9413 + v9404)
  t231 = (v9412 + v9425)
  t232 = ((v9435 + v9417) + zext<?>(v9429))
  t233 = (v9511 * v9513)
  t234 = (v9537 * v9521)
  t235 = (v9529 - v9539)
  t236 = (v9521 - v9539)
  t237 = (v9612 * v8996)
  t238 = (v9620 * v9618)
  t239 = extract<127:64>((zext<?>(v9620) * 0xd2518091b7d060e2))
  t240 = (v9623 + v9614)
  t241 = (v9627 + v9637)
  t242 = ((v9647 + v9629) + zext<?>(v9641))
  t243 = (v9714 + v7057)
  t244 = (v9716 + v9728)
  t245 = (v9736 * v9130)
  t246 = (v9728 - v9744)
  t247 = (v9764 + v9756)
  t248 = (v9794 + v7603)
  t249 = (v9796 + v9786)
  t250 = (v9832 + v9824)
  t251 = (v9901 + v7077)
  t252 = (v9944 * v9130)
  t253 = (v9938 - v9952)
  t254 = (v9964 + v9956)
  t255 = (v9986 + v9978)
  t256 = (v10010 + v10008)
  t257 = (v10024 + v9952)
  t258 = (v10056 + v8217)
  t259 = (v10072 + v10064)
  t260 = zext<?>(v10136)
  t261 = extract<63:56>(v2048)
  t262 = extract<55:48>(v2048)
  t263 = extract<47:40>(v2048)
  t264 = extract<39:32>(v2048)
  t265 = extract<31:24>(v2048)
  t266 = extract<23:16>(v2048)
  t267 = extract<15:8>(v2048)
  t268 = extract<63:56>(v2050)
  t269 = extract<55:48>(v2050)
  t270 = extract<47:40>(v2050)
  t271 = extract<39:32>(v2050)
  t272 = extract<31:24>(v2050)
  t273 = extract<23:16>(v2050)
  t274 = extract<15:8>(v2050)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2056)
  t290 = extract<55:48>(v2056)
  t291 = extract<47:40>(v2056)
  t292 = extract<39:32>(v2056)
  t293 = extract<31:24>(v2056)
  t294 = extract<23:16>(v2056)
  t295 = extract<15:8>(v2056)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2055)
  t311 = extract<55:48>(v2055)
  t312 = extract<47:40>(v2055)
  t313 = extract<39:32>(v2055)
  t314 = extract<31:24>(v2055)
  t315 = extract<23:16>(v2055)
  t316 = extract<15:8>(v2055)
  t317 = extract<63:56>(v2057)
  t318 = extract<55:48>(v2057)
  t319 = extract<47:40>(v2057)
  t320 = extract<39:32>(v2057)
  t321 = extract<31:24>(v2057)
  t322 = extract<23:16>(v2057)
  t323 = extract<15:8>(v2057)
  t324 = extract<63:56>(v2403)
  t325 = extract<55:48>(v2403)
  t326 = extract<47:40>(v2403)
  t327 = extract<39:32>(v2403)
  t328 = extract<31:24>(v2403)
  t329 = extract<23:16>(v2403)
  t330 = extract<15:8>(v2403)
  t331 = extract<63:56>(v2059)
  t332 = extract<55:48>(v2059)
  t333 = extract<47:40>(v2059)
  t334 = extract<39:32>(v2059)
  t335 = extract<31:24>(v2059)
  t336 = extract<23:16>(v2059)
  t337 = extract<15:8>(v2059)
  t338 = extract<63:56>(v2049)
  t339 = extract<55:48>(v2049)
  t340 = extract<47:40>(v2049)
  t341 = extract<39:32>(v2049)
  t342 = extract<31:24>(v2049)
  t343 = extract<23:16>(v2049)
  t344 = extract<15:8>(v2049)
  t345 = extract<63:56>(v3058)
  t346 = extract<55:48>(v3058)
  t347 = extract<47:40>(v3058)
  t348 = extract<39:32>(v3058)
  t349 = extract<31:24>(v3058)
  t350 = extract<23:16>(v3058)
  t351 = extract<15:8>(v3058)
  t352 = extract<63:56>(v3071)
  t353 = extract<55:48>(v3071)
  t354 = extract<47:40>(v3071)
  t355 = extract<39:32>(v3071)
  t356 = extract<31:24>(v3071)
  t357 = extract<23:16>(v3071)
  t358 = extract<15:8>(v3071)
  t359 = extract<63:56>(v3097)
  t360 = extract<55:48>(v3097)
  t361 = extract<47:40>(v3097)
  t362 = extract<39:32>(v3097)
  t363 = extract<31:24>(v3097)
  t364 = extract<23:16>(v3097)
  t365 = extract<15:8>(v3097)
  t366 = extract<63:56>(v3110)
  t367 = extract<55:48>(v3110)
  t368 = extract<47:40>(v3110)
  t369 = extract<39:32>(v3110)
  t370 = extract<31:24>(v3110)
  t371 = extract<23:16>(v3110)
  t372 = extract<15:8>(v3110)
  t373 = extract<63:56>(v3175)
  t374 = extract<55:48>(v3175)
  t375 = extract<47:40>(v3175)
  t376 = extract<39:32>(v3175)
  t377 = extract<31:24>(v3175)
  t378 = extract<23:16>(v3175)
  t379 = extract<15:8>(v3175)
  t380 = extract<63:56>(v3188)
  t381 = extract<55:48>(v3188)
  t382 = extract<47:40>(v3188)
  t383 = extract<39:32>(v3188)
  t384 = extract<31:24>(v3188)
  t385 = extract<23:16>(v3188)
  t386 = extract<15:8>(v3188)
  t387 = extract<63:56>(v3214)
  t388 = extract<55:48>(v3214)
  t389 = extract<47:40>(v3214)
  t390 = extract<39:32>(v3214)
  t391 = extract<31:24>(v3214)
  t392 = extract<23:16>(v3214)
  t393 = extract<15:8>(v3214)
  t394 = extract<63:56>(v3227)
  t395 = extract<55:48>(v3227)
  t396 = extract<47:40>(v3227)
  t397 = extract<39:32>(v3227)
  t398 = extract<31:24>(v3227)
  t399 = extract<23:16>(v3227)
  t400 = extract<15:8>(v3227)
  t401 = extract<63:56>(v3266)
  t402 = extract<55:48>(v3266)
  t403 = extract<47:40>(v3266)
  t404 = extract<39:32>(v3266)
  t405 = extract<31:24>(v3266)
  t406 = extract<23:16>(v3266)
  t407 = extract<15:8>(v3266)
  t408 = extract<63:56>(v3370)
  t409 = extract<55:48>(v3370)
  t410 = extract<47:40>(v3370)
  t411 = extract<39:32>(v3370)
  t412 = extract<31:24>(v3370)
  t413 = extract<23:16>(v3370)
  t414 = extract<15:8>(v3370)
  t415 = extract<63:56>(v4373)
  t416 = extract<55:48>(v4373)
  t417 = extract<47:40>(v4373)
  t418 = extract<39:32>(v4373)
  t419 = extract<31:24>(v4373)
  t420 = extract<23:16>(v4373)
  t421 = extract<15:8>(v4373)
  t422 = (v6612 - v6619)
  t423 = (extract<31:0>(v6636) & extract<31:0>(v6559))
  t424 = (v6798 - v6805)
  t425 = ((v6820 == 1) ? 0x1 : 0x0)
  t426 = extract<31:0>(v6822)
  t427 = (v6882 - v6889)
  t428 = ((v6897 == 1) ? 0x1 : 0x0)
  t429 = (v6973 - v6980)
  t430 = ((v6995 == 1) ? 0x1 : 0x0)
  t431 = extract<31:0>(v6997)
  t432 = extract<63:56>(v7057)
  t433 = extract<55:48>(v7057)
  t434 = extract<47:40>(v7057)
  t435 = extract<39:32>(v7057)
  t436 = extract<31:24>(v7057)
  t437 = extract<23:16>(v7057)
  t438 = extract<15:8>(v7057)
  t439 = extract<63:56>(v7077)
  t440 = extract<55:48>(v7077)
  t441 = extract<47:40>(v7077)
  t442 = extract<39:32>(v7077)
  t443 = extract<31:24>(v7077)
  t444 = extract<23:16>(v7077)
  t445 = extract<15:8>(v7077)
  t446 = ((((v6820 == 1) ? 0x1 : 0x0) & ((v6897 == 1) ? 0x1 : 0x0)) & 0x1)
  t447 = zext<?>(v7226)
  t448 = (v7227 & extract<31:0>(v6997))
  t449 = extract<63:56>(v7231)
  t450 = extract<55:48>(v7231)
  t451 = extract<47:40>(v7231)
  t452 = extract<39:32>(v7231)
  t453 = extract<31:24>(v7230)
  t454 = extract<23:16>(v7230)
  t455 = extract<15:8>(v7230)
  t456 = extract<63:56>(v7251)
  t457 = extract<55:48>(v7251)
  t458 = extract<47:40>(v7251)
  t459 = extract<39:32>(v7251)
  t460 = extract<31:24>(v7251)
  t461 = extract<23:16>(v7251)
  t462 = extract<15:8>(v7251)
  t463 = (v7320 - v7327)
  t464 = ((v7342 == 1) ? 0x1 : 0x0)
  t465 = extract<31:0>(v7344)
  t466 = (v7404 - v7411)
  t467 = ((v7419 == 1) ? 0x1 : 0x0)
  t468 = (v7512 - v7519)
  t469 = extract<31:0>(v7542)
  t470 = extract<63:56>(v7603)
  t471 = extract<55:48>(v7603)
  t472 = extract<47:40>(v7603)
  t473 = extract<39:32>(v7603)
  t474 = extract<31:24>(v7603)
  t475 = extract<23:16>(v7603)
  t476 = extract<15:8>(v7603)
  t477 = extract<63:56>(v8217)
  t478 = extract<55:48>(v8217)
  t479 = extract<47:40>(v8217)
  t480 = extract<39:32>(v8217)
  t481 = extract<31:24>(v8217)
  t482 = extract<23:16>(v8217)
  t483 = extract<15:8>(v8217)
  t484 = extract<63:56>(v8272)
  t485 = extract<55:48>(v8272)
  t486 = extract<47:40>(v8272)
  t487 = extract<39:32>(v8272)
  t488 = extract<63:56>(v8411)
  t489 = extract<55:48>(v8411)
  t490 = extract<47:40>(v8411)
  t491 = extract<39:32>(v8411)
  t492 = extract<31:24>(v8411)
  t493 = extract<23:16>(v8411)
  t494 = extract<15:8>(v8411)
  t495 = extract<63:56>(v8481)
  t496 = extract<55:48>(v8481)
  t497 = extract<47:40>(v8481)
  t498 = extract<39:32>(v8481)
  t499 = extract<31:24>(v8481)
  t500 = extract<23:16>(v8481)
  t501 = extract<15:8>(v8481)
  t502 = extract<63:56>(v8616)
  t503 = extract<55:48>(v8616)
  t504 = extract<47:40>(v8616)
  t505 = extract<39:32>(v8616)
  t506 = extract<31:24>(v8616)
  t507 = extract<23:16>(v8616)
  t508 = extract<15:8>(v8616)
  t509 = extract<63:56>(v8761)
  t510 = extract<55:48>(v8761)
  t511 = extract<47:40>(v8761)
  t512 = extract<39:32>(v8761)
  t513 = extract<31:24>(v8761)
  t514 = extract<23:16>(v8761)
  t515 = extract<15:8>(v8761)
  t516 = extract<63:56>(v8819)
  t517 = extract<55:48>(v8819)
  t518 = extract<47:40>(v8819)
  t519 = extract<39:32>(v8819)
  t520 = extract<31:24>(v8819)
  t521 = extract<23:16>(v8819)
  t522 = extract<15:8>(v8819)
  t523 = ((((v6995 == 1) ? 0x1 : 0x0) & 0x1) & ((v6897 == 1) ? 0x1 : 0x0))
  t524 = zext<?>(v8918)
  t525 = (v8922 & v8919)
  t526 = (v8925 | 0x1)
  t527 = extract<63:56>(v9022)
  t528 = extract<55:48>(v9022)
  t529 = extract<47:40>(v9022)
  t530 = extract<39:32>(v9022)
  t531 = extract<31:24>(v9022)
  t532 = extract<23:16>(v9022)
  t533 = extract<15:8>(v9022)
  t534 = extract<63:56>(v9030)
  t535 = extract<55:48>(v9030)
  t536 = extract<47:40>(v9030)
  t537 = extract<39:32>(v9030)
  t538 = extract<31:24>(v9030)
  t539 = extract<23:16>(v9030)
  t540 = extract<15:8>(v9030)
  t541 = extract<63:56>(v9066)
  t542 = extract<55:48>(v9066)
  t543 = extract<47:40>(v9066)
  t544 = extract<39:32>(v9066)
  t545 = extract<31:24>(v9066)
  t546 = extract<23:16>(v9066)
  t547 = extract<15:8>(v9066)
  t548 = (extract<31:0>(v9085) * 0x77ebbac3)
  t549 = extract<63:56>(v9164)
  t550 = extract<55:48>(v9164)
  t551 = extract<47:40>(v9164)
  t552 = extract<39:32>(v9164)
  t553 = extract<31:24>(v9164)
  t554 = extract<23:16>(v9164)
  t555 = extract<15:8>(v9164)
  t556 = extract<63:56>(v9199)
  t557 = extract<55:48>(v9199)
  t558 = extract<47:40>(v9199)
  t559 = extract<39:32>(v9199)
  t560 = extract<31:24>(v9199)
  t561 = extract<23:16>(v9199)
  t562 = extract<15:8>(v9199)
  t563 = extract<63:56>(v9234)
  t564 = extract<55:48>(v9234)
  t565 = extract<47:40>(v9234)
  t566 = extract<39:32>(v9234)
  t567 = extract<31:24>(v9234)
  t568 = extract<23:16>(v9234)
  t569 = extract<15:8>(v9234)
  t570 = extract<63:56>(v9357)
  t571 = extract<55:48>(v9357)
  t572 = extract<47:40>(v9357)
  t573 = extract<39:32>(v9357)
  t574 = extract<31:24>(v9357)
  t575 = extract<23:16>(v9357)
  t576 = extract<15:8>(v9357)
  t577 = extract<63:56>(v9400)
  t578 = extract<55:48>(v9400)
  t579 = extract<47:40>(v9400)
  t580 = extract<39:32>(v9400)
  t581 = extract<31:24>(v9400)
  t582 = extract<23:16>(v9400)
  t583 = extract<15:8>(v9400)
  t584 = extract<63:56>(v9593)
  t585 = extract<55:48>(v9593)
  t586 = extract<47:40>(v9593)
  t587 = extract<39:32>(v9593)
  t588 = extract<31:24>(v9593)
  t589 = extract<23:16>(v9593)
  t590 = extract<15:8>(v9593)
  t591 = extract<63:56>(v9848)
  t592 = extract<55:48>(v9848)
  t593 = extract<47:40>(v9848)
  t594 = extract<39:32>(v9848)
  t595 = extract<31:24>(v9848)
  t596 = extract<23:16>(v9848)
  t597 = extract<15:8>(v9848)
  t598 = extract<63:56>(v9909)
  t599 = extract<55:48>(v9909)
  t600 = extract<47:40>(v9909)
  t601 = extract<39:32>(v9909)
  t602 = extract<31:24>(v9909)
  t603 = extract<23:16>(v9909)
  t604 = extract<15:8>(v9909)
  t605 = concat(v9050, v9051, v9052, v9053, v9054, v9055, v9056, v9057, v9039, v9040, v9041, v9042, v9043, v9044, v9045, v9046)
  t606 = extract<7:0>(v10141)
  t607 = (0x2 * extract<7:0>(v10141))
  t608 = (0x3 * extract<7:0>(v10141))
  t609 = (0x4 * extract<7:0>(v10141))
  t610 = (0x5 * extract<7:0>(v10141))
  t611 = (0x6 * extract<7:0>(v10141))
  t612 = (0x7 * extract<7:0>(v10141))
  t613 = (0x8 * extract<7:0>(v10141))
  t614 = (0x9 * extract<7:0>(v10141))
  t615 = (0xa * extract<7:0>(v10141))
  t616 = (0xb * extract<7:0>(v10141))
  t617 = (0xc * extract<7:0>(v10141))
  t618 = (0xd * extract<7:0>(v10141))
  t619 = (0xe * extract<7:0>(v10141))
  t620 = (0xf * extract<7:0>(v10141))
  t621 = (0x10 * extract<7:0>(v10141))
  t622 = (0x11 * extract<7:0>(v10141))
  t623 = (0x12 * extract<7:0>(v10141))
  t624 = (0x13 * extract<7:0>(v10141))
  t625 = (0x14 * extract<7:0>(v10141))
  t626 = (0x15 * extract<7:0>(v10141))
  t627 = (0x16 * extract<7:0>(v10141))
  t628 = (0x17 * extract<7:0>(v10141))
  t629 = (0x18 * extract<7:0>(v10141))
  t630 = (0x19 * extract<7:0>(v10141))
  t631 = (0x1a * extract<7:0>(v10141))
  t632 = (0x1b * extract<7:0>(v10141))
  t633 = (0x1c * extract<7:0>(v10141))
  t634 = (0x1d * extract<7:0>(v10141))
  t635 = (0x1e * extract<7:0>(v10141))
  t636 = (0x1f * extract<7:0>(v10141))
  t637 = (0x20 * extract<7:0>(v10141))
  t638 = (0x21 * extract<7:0>(v10141))
  t639 = (0x22 * extract<7:0>(v10141))
  t640 = (0x23 * extract<7:0>(v10141))
  t641 = (0x24 * extract<7:0>(v10141))
  t642 = (0x25 * extract<7:0>(v10141))
  t643 = (0x26 * extract<7:0>(v10141))
  t644 = (0x27 * extract<7:0>(v10141))
  t645 = (0x28 * extract<7:0>(v10141))
  t646 = (0x29 * extract<7:0>(v10141))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401ddfbb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142775819: mov rbp, rsp
    rbp = v2770;

    // 0x142775823: mov rdx, r12
    rdx = v2673;

    // 0x142775826: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x142775843: mov r8, r10
    r8 = v2794;

    // 0x14277586a: mov r11, r10
    r11 = v2794;

    // 0x142775876: mov r13, r11
    r13 = v2890;

    // 0x142775891: or rsi, rdi
    rsi = v2928;

    // 0x142775894: mov rax, qword ptr [rdx + 0x198]
    rax = v2731;

    // 0x1427758c0: mov rdi, rax
    rdi = v2942;

    // 0x1427758c6: mov rax, rcx
    rax = v2993;

    // 0x1427758d6: mov r14, rdi
    r14 = v2991;

    // 0x1427758f1: mov r11, r15
    r11 = v3029;

    // 0x1427758f7: imul r11, rcx
    r11 = v3033;

    // 0x1427758fb: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x142775905: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x14277590d: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x142775923: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2054;

    // 0x14277592e: mov rcx, qword ptr [rdx + 0x88]
    rcx = v2058;

    // 0x14277593c: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2390;

    // 0x142775966: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2406;

    // 0x142775974: mov rcx, qword ptr [rdx + 0xf8]
    rcx = v2053;

    // 0x142775982: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2057;

    // 0x14277599e: mov rcx, qword ptr [rdx + 0x150]
    rcx = v2403;

    // 0x1427759ac: mov rcx, qword ptr [rdx + 0x158]
    rcx = v2059;

    // 0x1427759d6: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x142775a07: mov rbx, qword ptr [rdx + 0xe8]
    rbx = v2051;

    // 0x142775a37: add rbx, rcx
    rbx = v3316;

    // 0x142775a5e: mov r14, r11
    r14 = v3419;

    // 0x142775a80: mov rdi, r9
    rdi = v2926;

    // 0x142775a86: or rsi, r14
    rsi = v3477;

    // 0x142775a89: mov r9, r15
    r9 = v3029;

    // 0x142775a8c: mov rbx, r15
    rbx = v3029;

    // 0x142775a92: imul rbx, rax
    rbx = v3495;

    // 0x142775ad5: or r11, rsi
    r11 = v3588;

    // 0x142775ad8: mov rsi, r9
    rsi = v3491;

    // 0x142775ade: imul rsi, rax
    rsi = v3604;

    // 0x142775ae2: mov rcx, qword ptr [rsi + r11]
    rcx = v3021;

    // 0x142775b0a: mov r14, r11
    r14 = v3659;

    // 0x142775b2f: or rsi, r14
    rsi = v3715;

    // 0x142775b32: mov rbx, r9
    rbx = v3491;

    // 0x142775b38: imul rbx, rax
    rbx = v3731;

    // 0x142775b6b: mov rcx, qword ptr [rbx + rsi]
    rcx = v3021;

    // 0x142775b7e: mov rdx, rdi
    rdx = v3475;

    // 0x142775b84: or r11, rsi
    r11 = v3837;

    // 0x142775b87: mov rsi, r9
    rsi = v3491;

    // 0x142775b8d: imul rsi, rax
    rsi = v3853;

    // 0x142775b91: mov rcx, qword ptr [rsi + r11]
    rcx = v3021;

    // 0x142775be5: or rsi, r11
    rsi = v3979;

    // 0x142775be8: mov r11, r9
    r11 = v3491;

    // 0x142775bee: imul r11, rax
    r11 = v3995;

    // 0x142775c2e: or r14, rbx
    r14 = v4106;

    // 0x142775c31: mov r15, r9
    r15 = v3491;

    // 0x142775c37: mov r13, rax
    r13 = v2995;

    // 0x142775c3a: imul r13, r15
    r13 = v4122;

    // 0x142775c48: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2991;

    // 0x142775c64: mov r12, rdx
    r12 = v4167;

    // 0x142775c74: mov rax, r10
    rax = v2794;

    // 0x142775c95: add rdx, rcx
    rdx = v4216;

    // 0x142775caa: mov rsi, qword ptr [r11 + rsi]
    rsi = v3021;

    // 0x142775cb8: sub r15, rcx
    r15 = v4262;

    // 0x142775cbf: mov r14, rax
    r14 = v4247;

    // 0x142775cc2: mov rax, qword ptr [r15 + rdx]
    rax = v3021;

    // 0x142775cda: mov r15, r9
    r15 = v3491;

    // 0x142775cdd: mov rsi, r9
    rsi = v3491;

    // 0x142775ce3: mov rcx, rsi
    rcx = v4310;

    // 0x142775cf9: mov r9, r14
    r9 = v4282;

    // 0x142775cff: imul r11, rcx
    r11 = v4330;

    // 0x142775d13: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3058;

    // 0x142775d17: imul rdx, rbx
    rdx = t1;

    // 0x142775d3a: imul rax, rbx
    rax = t2;

    // 0x142775d3e: add rax, r15
    rax = t3;

    // 0x142775d41: imul rax, rcx
    rax = v4407;

    // 0x142775d77: mov rax, qword ptr [rbp - 0x10]
    rax = v2907;

    // 0x142775d93: or r11, rax
    r11 = v4521;

    // 0x142775db0: mov rax, r10
    rax = v2794;

    // 0x142775db9: mov r8, qword ptr [rbp - 0x80]
    r8 = v2995;

    // 0x142775dbd: imul rcx, r8
    rcx = v4564;

    // 0x142775dc4: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3071;

    // 0x142775dcb: mov rax, rbx
    rax = v4586;

    // 0x142775dce: sub rax, rcx
    rax = t4;

    // 0x142775dd5: mov r11, r15
    r11 = v4306;

    // 0x142775ddb: sub r11, rax
    r11 = v4604;

    // 0x142775dde: add rax, rcx
    rax = v4578;

    // 0x142775de9: mov r13, r10
    r13 = v2794;

    // 0x142775e0c: imul rcx, r8
    rcx = v4663;

    // 0x142775e10: mov r11, rbx
    r11 = v4586;

    // 0x142775e13: sub r11, r15
    r11 = t5;

    // 0x142775e16: sub r11, rcx
    r11 = t6;

    // 0x142775e1d: add r11, rcx
    r11 = v4671;

    // 0x142775e2a: mov rcx, rdx
    rcx = v4632;

    // 0x142775e48: mov r14, rdx
    r14 = v4632;

    // 0x142775e61: sub rbx, rdx
    rbx = v4718;

    // 0x142775e64: add rbx, r14
    rbx = v4790;

    // 0x142775e6b: add rbx, rdx
    rbx = v4632;

    // 0x142775e8f: imul rcx, r8
    rcx = v4848;

    // 0x142775e93: mov r14, r8
    r14 = v4572;

    // 0x142775ea3: mov r15, rdi
    r15 = v4138;

    // 0x142775ebd: add r11, rcx
    r11 = v4856;

    // 0x142775eea: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3188;

    // 0x142775ef1: xor rcx, rdi
    rcx = t7;

    // 0x142775ef4: sub rcx, rax
    rcx = t8;

    // 0x142775f01: add rbx, rcx
    rbx = t9;

    // 0x142775f25: mov r8, r9
    r8 = v4345;

    // 0x142775f34: add rbx, rcx
    rbx = v4976;

    // 0x142775f48: mov rcx, rsi
    rcx = v4310;

    // 0x142775f5b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2961;

    // 0x142775f5f: or rbx, r12
    rbx = v4169;

    // 0x142775f69: add rax, r11
    rax = v5095;

    // 0x142775fa4: imul rcx, r14
    rcx = v5164;

    // 0x142775fa8: mov r9, r14
    r9 = v4860;

    // 0x142775fcb: mov r13, r12
    r13 = v4169;

    // 0x142775fd2: add r11, rcx
    r11 = v5172;

    // 0x142776012: xor rcx, rdi
    rcx = t10;

    // 0x142776015: add rcx, qword ptr [rbp - 0x88]
    rcx = v5289;

    // 0x142776020: add rcx, rdx
    rcx = v5248;

    // 0x142776034: mov rcx, rsi
    rcx = v4310;

    // 0x14277604e: add rax, rdi
    rax = v5360;

    // 0x142776074: mov rcx, rsi
    rcx = v4310;

    // 0x14277608e: add rax, rdi
    rax = v5432;

    // 0x1427760d1: add rax, rcx
    rax = v5505;

    // 0x142776105: mov r8, qword ptr [rbp - 0x20]
    r8 = v2820;

    // 0x14277611f: mov r12, qword ptr [rbp - 0x10]
    r12 = v2907;

    // 0x14277613e: or rsi, rax
    rsi = v5636;

    // 0x142776162: mov rax, r10
    rax = v2794;

    // 0x14277616b: imul r11, r9
    r11 = v5690;

    // 0x142776176: mov rax, rbx
    rax = v5702;

    // 0x1427761d0: or rdi, rax
    rdi = v5807;

    // 0x1427761d3: mov rax, qword ptr [rbp - 0xf0]
    rax = v3110;

    // 0x1427761da: sub rax, rdi
    rax = t11;

    // 0x1427761dd: imul rax, r9
    rax = v5832;

    // 0x1427761e1: add rax, rdi
    rax = t12;

    // 0x1427761e4: mov rcx, rbx
    rcx = v5702;

    // 0x1427761e7: sub rcx, rax
    rcx = t13;

    // 0x1427761ee: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3084;

    // 0x1427761f5: mov rdx, rsi
    rdx = v5866;

    // 0x1427761f8: sub rdx, rax
    rdx = t14;

    // 0x1427761fb: add rax, rcx
    rax = v5844;

    // 0x1427761fe: sub rdx, rcx
    rdx = v5870;

    // 0x142776201: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4345;

    // 0x14277621a: mov r11, qword ptr [rbp - 0x40]
    r11 = v4636;

    // 0x14277622e: imul rcx, r9
    rcx = v5923;

    // 0x142776267: add rax, rdx
    rax = v5986;

    // 0x14277626e: sub rsi, rdx
    rsi = v5978;

    // 0x142776271: mov rdx, rsi
    rdx = v6022;

    // 0x142776281: sub rax, r8
    rax = v6034;

    // 0x142776299: mov r9, rdi
    r9 = v5894;

    // 0x1427762a0: add rcx, r8
    rcx = v5900;

    // 0x1427762ad: mov rax, r8
    rax = v5900;

    // 0x1427762c6: mov rdi, rax
    rdi = v6134;

    // 0x1427762cd: or rdx, rdi
    rdx = v6090;

    // 0x1427762d0: mov rdi, r8
    rdi = v5900;

    // 0x1427762fa: sub rax, rcx
    rax = v6193;

    // 0x1427762fd: add rax, rdx
    rax = v6209;

    // 0x142776304: add rax, rcx
    rax = v6080;

    // 0x142776325: mov rax, qword ptr [rbp - 0xd0]
    rax = v3266;

    // 0x14277632c: mov r10, rax
    r10 = v6267;

    // 0x14277632f: xor r10, r8
    r10 = t15;

    // 0x142776332: imul r10, r8
    r10 = t16;

    // 0x142776336: mov rcx, r10
    rcx = v6278;

    // 0x142776339: shr rcx, 0x3c
    rcx = t17;

    // 0x14277633d: mov rdx, r10
    rdx = v6278;

    // 0x142776340: shr rdx, 0x20
    rdx = t18;

    // 0x142776344: shr rdx, cl
    rdx = t19;

    // 0x142776354: xor rdx, r10
    rdx = t20;

    // 0x142776357: imul rdx, r8
    rdx = t21;

    // 0x142776365: mov r8, rax
    r8 = v6267;

    // 0x142776368: xor r8, rdi
    r8 = t22;

    // 0x14277636b: imul r8, rdi
    r8 = t23;

    // 0x14277636f: mov rcx, r8
    rcx = v6339;

    // 0x142776372: shr rcx, 0x3c
    rcx = t24;

    // 0x142776376: mov r10, r8
    r10 = v6339;

    // 0x142776379: shr r10, 0x20
    r10 = t25;

    // 0x14277637d: shr r10, cl
    r10 = t26;

    // 0x142776380: xor r10, r8
    r10 = t27;

    // 0x142776383: imul r10, rdi
    r10 = t28;

    // 0x142776387: xor r10, rdx
    r10 = t29;

    // 0x142776394: mov rbx, rax
    rbx = v6267;

    // 0x142776397: xor rbx, r11
    rbx = t30;

    // 0x14277639a: imul rbx, r11
    rbx = t31;

    // 0x14277639e: mov rcx, rbx
    rcx = v6397;

    // 0x1427763a1: shr rcx, 0x3c
    rcx = t32;

    // 0x1427763a5: mov r8, rbx
    r8 = v6397;

    // 0x1427763a8: shr r8, 0x20
    r8 = t33;

    // 0x1427763ac: shr r8, cl
    r8 = t34;

    // 0x1427763b9: add rdi, r10
    rdi = t35;

    // 0x1427763bc: xor r8, rbx
    r8 = t36;

    // 0x1427763bf: imul r8, r11
    r8 = t37;

    // 0x1427763c3: xor r8, rdx
    r8 = t38;

    // 0x1427763d0: mov r11, rax
    r11 = v6267;

    // 0x1427763d3: xor r11, r10
    r11 = t39;

    // 0x1427763d6: imul r11, r10
    r11 = t40;

    // 0x1427763da: mov rcx, r11
    rcx = v6465;

    // 0x1427763dd: shr rcx, 0x3c
    rcx = t41;

    // 0x1427763e1: mov rbx, r11
    rbx = v6465;

    // 0x1427763e4: shr rbx, 0x20
    rbx = t42;

    // 0x1427763e8: shr rbx, cl
    rbx = t43;

    // 0x1427763f5: xor rcx, r8
    rcx = t44;

    // 0x1427763f8: xor rbx, r11
    rbx = t45;

    // 0x1427763fb: imul rbx, r10
    rbx = t46;

    // 0x1427763ff: xor rbx, rdx
    rbx = t47;

    // 0x14277640c: xor r8, rbx
    r8 = t48;

    // 0x142776419: or r8, rcx
    r8 = t49;

    // 0x14277641c: sete bl
    rbx = t50;

    // 0x142776429: mov r10, rax
    r10 = v6267;

    // 0x14277642c: xor r10, r8
    r10 = t51;

    // 0x14277642f: imul r10, r8
    r10 = t52;

    // 0x142776433: mov rcx, r10
    rcx = v6572;

    // 0x142776436: shr rcx, 0x3c
    rcx = t53;

    // 0x14277643a: mov r11, r10
    r11 = v6572;

    // 0x14277643d: shr r11, 0x20
    r11 = t54;

    // 0x142776441: shr r11, cl
    r11 = t55;

    // 0x142776444: xor r11, r10
    r11 = t56;

    // 0x142776447: imul r11, r8
    r11 = t57;

    // 0x14277644b: xor r11, rdx
    r11 = t58;

    // 0x14277645e: sete r13b
    r13 = t59;

    // 0x142776462: and r13d, ebx
    r13 = t60;

    // 0x142776465: imul r13, rdi
    r13 = t61;

    // 0x142776473: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3227;

    // 0x14277647a: mov r8, r9
    r8 = v6652;

    // 0x14277647d: xor r8, rdi
    r8 = t62;

    // 0x142776480: imul r8, rdi
    r8 = t63;

    // 0x142776484: mov rcx, r8
    rcx = v6663;

    // 0x142776487: shr rcx, 0x3c
    rcx = t64;

    // 0x14277648b: mov rdx, r8
    rdx = v6663;

    // 0x14277648e: shr rdx, 0x20
    rdx = t65;

    // 0x142776492: shr rdx, cl
    rdx = t66;

    // 0x14277649f: mov r11, r9
    r11 = v6652;

    // 0x1427764a2: xor r11, r10
    r11 = t67;

    // 0x1427764a5: imul r11, r10
    r11 = t68;

    // 0x1427764a9: mov rcx, r11
    rcx = v6703;

    // 0x1427764ac: shr rcx, 0x3c
    rcx = t69;

    // 0x1427764b0: mov rbx, r11
    rbx = v6703;

    // 0x1427764b3: shr rbx, 0x20
    rbx = t70;

    // 0x1427764b7: shr rbx, cl
    rbx = t71;

    // 0x1427764ba: xor rdx, r8
    rdx = t72;

    // 0x1427764bd: imul rdx, rdi
    rdx = t73;

    // 0x1427764c1: xor rbx, r11
    rbx = t74;

    // 0x1427764c4: imul rbx, r10
    rbx = t75;

    // 0x1427764cb: mov rax, qword ptr [rbp - 0x80]
    rax = v2995;

    // 0x1427764df: sub r15, r13
    r15 = t76;

    // 0x1427764e2: add r15, 0x8326
    r15 = t77;

    // 0x1427764e9: imul r15, rcx
    r15 = v6786;

    // 0x1427764ed: xor rbx, rdx
    rbx = t78;

    // 0x1427764ff: sete sil
    rsi = t79;

    // 0x142776513: mov r8, r9
    r8 = v6652;

    // 0x142776516: xor r8, rdi
    r8 = t80;

    // 0x142776519: imul r8, rdi
    r8 = t81;

    // 0x14277651d: mov rcx, r8
    rcx = v6842;

    // 0x142776520: shr rcx, 0x3c
    rcx = t82;

    // 0x142776524: mov r10, r8
    r10 = v6842;

    // 0x142776527: shr r10, 0x20
    r10 = t83;

    // 0x14277652b: shr r10, cl
    r10 = t84;

    // 0x14277652e: xor r10, r8
    r10 = t85;

    // 0x142776531: imul r10, rdi
    r10 = t86;

    // 0x142776535: xor r10, rdx
    r10 = t87;

    // 0x142776545: sete r11b
    r11 = t88;

    // 0x142776557: mov r8, r9
    r8 = v6652;

    // 0x14277655a: xor r8, rdi
    r8 = t89;

    // 0x14277655d: imul r8, rdi
    r8 = t90;

    // 0x142776561: mov rcx, r8
    rcx = v6916;

    // 0x142776564: shr rcx, 0x3c
    rcx = t91;

    // 0x142776568: mov r10, r8
    r10 = v6916;

    // 0x14277656b: shr r10, 0x20
    r10 = t92;

    // 0x14277656f: shr r10, cl
    r10 = t93;

    // 0x142776572: xor r10, r8
    r10 = t94;

    // 0x142776575: imul r10, rdi
    r10 = t95;

    // 0x142776579: mov ebx, esi
    rbx = t96;

    // 0x14277657b: and bl, r11b
    rbx = t97;

    // 0x14277657e: and bl, al
    rbx = t98;

    // 0x142776580: xor r10, rdx
    r10 = t99;

    // 0x142776593: sete r12b
    r12 = t100;

    // 0x1427765a8: mov r8, r9
    r8 = v6652;

    // 0x1427765ab: xor r8, rdi
    r8 = t101;

    // 0x1427765ae: imul r8, rdi
    r8 = t102;

    // 0x1427765b2: mov rcx, r8
    rcx = v7017;

    // 0x1427765b5: shr rcx, 0x3c
    rcx = t103;

    // 0x1427765b9: mov rsi, r8
    rsi = v7017;

    // 0x1427765bc: shr rsi, 0x20
    rsi = t104;

    // 0x1427765c0: shr rsi, cl
    rsi = t105;

    // 0x1427765c3: xor rsi, r8
    rsi = t106;

    // 0x1427765c6: imul rsi, rdi
    rsi = t107;

    // 0x1427765ca: xor rsi, rdx
    rsi = t108;

    // 0x1427765d4: mov rax, qword ptr [rbp - 0xf8]
    rax = v3045;

    // 0x1427765db: add rax, r13
    rax = t109;

    // 0x1427765e2: add r13, r15
    r13 = t110;

    // 0x1427765e5: mov rcx, rsi
    rcx = v7057;

    // 0x1427765e8: sub rcx, r13
    rcx = t111;

    // 0x1427765f5: add r8, rcx
    r8 = t112;

    // 0x142776602: mov r11, r9
    r11 = v6652;

    // 0x142776605: xor r11, r10
    r11 = t113;

    // 0x142776608: imul r11, r10
    r11 = t114;

    // 0x14277660c: mov rcx, r11
    rcx = v7135;

    // 0x14277660f: shr rcx, 0x3c
    rcx = t115;

    // 0x142776613: mov rdi, r11
    rdi = v7135;

    // 0x142776616: shr rdi, 0x20
    rdi = t116;

    // 0x14277661a: shr rdi, cl
    rdi = t117;

    // 0x142776627: mov rdx, r9
    rdx = v6652;

    // 0x14277662a: xor rdx, rax
    rdx = t118;

    // 0x14277662d: imul rdx, rax
    rdx = t119;

    // 0x142776631: mov rcx, rdx
    rcx = v7175;

    // 0x142776634: shr rcx, 0x3c
    rcx = t120;

    // 0x142776638: mov rsi, rdx
    rsi = v7175;

    // 0x14277663b: shr rsi, 0x20
    rsi = t121;

    // 0x14277663f: shr rsi, cl
    rsi = t122;

    // 0x142776642: xor rdi, r11
    rdi = t123;

    // 0x142776645: imul rdi, r10
    rdi = t124;

    // 0x142776649: xor rsi, rdx
    rsi = t125;

    // 0x14277664c: imul rsi, rax
    rsi = t126;

    // 0x142776650: movzx eax, bl
    rax = t127;

    // 0x142776653: and eax, r12d
    rax = t128;

    // 0x14277665d: mov rcx, r8
    rcx = v7116;

    // 0x142776660: imul rcx, rax
    rcx = t129;

    // 0x142776668: mov rax, qword ptr [rbp - 0x28]
    rax = v2991;

    // 0x14277666c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5213;

    // 0x142776676: add r13, rcx
    r13 = t130;

    // 0x142776683: sub r10, r13
    r10 = t131;

    // 0x142776686: neg r13
    r13 = t132;

    // 0x142776694: xor rdi, rsi
    rdi = t133;

    // 0x1427766a7: sete r14b
    r14 = t134;

    // 0x1427766bc: mov rdx, r9
    rdx = v6652;

    // 0x1427766bf: xor rdx, rax
    rdx = t135;

    // 0x1427766c2: imul rdx, rax
    rdx = t136;

    // 0x1427766c6: mov rcx, rdx
    rcx = v7364;

    // 0x1427766c9: shr rcx, 0x3c
    rcx = t137;

    // 0x1427766cd: mov rdi, rdx
    rdi = v7364;

    // 0x1427766d0: shr rdi, 0x20
    rdi = t138;

    // 0x1427766d4: shr rdi, cl
    rdi = t139;

    // 0x1427766d7: xor rdi, rdx
    rdi = t140;

    // 0x1427766da: imul rdi, rax
    rdi = t141;

    // 0x1427766de: xor rdi, rsi
    rdi = t142;

    // 0x1427766ee: sete bl
    rbx = t143;

    // 0x1427766fe: mov rdx, r9
    rdx = v6652;

    // 0x142776701: xor rdx, rax
    rdx = t144;

    // 0x142776704: imul rdx, rax
    rdx = t145;

    // 0x142776708: mov rcx, rdx
    rcx = v7438;

    // 0x14277670b: shr rcx, 0x3c
    rcx = t146;

    // 0x14277670f: mov rdi, rdx
    rdi = v7438;

    // 0x142776712: shr rdi, 0x20
    rdi = t147;

    // 0x142776716: shr rdi, cl
    rdi = t148;

    // 0x142776719: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6003;

    // 0x14277671d: mov r11, qword ptr [rbp - 0x20]
    r11 = v6059;

    // 0x142776721: mov r12, qword ptr [rbp - 0x68]
    r12 = v6229;

    // 0x142776729: xor rdi, rdx
    rdi = t149;

    // 0x14277672c: imul rdi, rax
    rdi = t150;

    // 0x142776730: mov eax, r14d
    rax = t151;

    // 0x142776733: and al, bl
    rax = t152;

    // 0x142776735: and al, r8b
    rax = t153;

    // 0x142776738: xor rdi, rsi
    rdi = t154;

    // 0x142776751: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6530;

    // 0x14277675a: sete dl
    rdx = t155;

    // 0x14277675d: mov ebx, edx
    rbx = t156;

    // 0x14277676c: xor r9, rdx
    r9 = t157;

    // 0x14277676f: imul r9, rdx
    r9 = t158;

    // 0x142776773: mov rcx, r9
    rcx = v7563;

    // 0x142776776: shr rcx, 0x3c
    rcx = t159;

    // 0x14277677a: mov r8, r9
    r8 = v7563;

    // 0x14277677d: shr r8, 0x20
    r8 = t160;

    // 0x142776781: shr r8, cl
    r8 = t161;

    // 0x142776784: xor r8, r9
    r8 = t162;

    // 0x142776787: imul r8, rdx
    r8 = t163;

    // 0x14277678b: xor r8, rsi
    r8 = t164;

    // 0x14277678e: mov rcx, r8
    rcx = v7603;

    // 0x14277679e: mov r8, r13
    r8 = v7295;

    // 0x1427767a1: sub r8, r10
    r8 = v7643;

    // 0x1427767ae: add rdi, rcx
    rdi = t165;

    // 0x1427767b1: add rdi, r8
    rdi = t166;

    // 0x1427767b8: add r10, rdi
    r10 = v7671;

    // 0x1427767bf: sub r13, r10
    r13 = v7295;

    // 0x1427767cc: add r11, r13
    r11 = t167;

    // 0x1427767d9: mov rdx, r14
    rdx = v7540;

    // 0x1427767dc: mov rax, r14
    rax = v7540;

    // 0x1427767e6: mov rcx, rax
    rcx = v7725;

    // 0x1427767ed: mov r9, rax
    r9 = v7725;

    // 0x142776804: mov r13, rdx
    r13 = v7714;

    // 0x14277680e: mov rcx, r13
    rcx = v7772;

    // 0x142776815: mov rsi, r13
    rsi = v7772;

    // 0x14277681c: shr rsi, cl
    rsi = v7787;

    // 0x14277682a: mov rax, qword ptr [rbp - 0x28]
    rax = v2991;

    // 0x142776830: mov r10, qword ptr [rbp - 0x78]
    r10 = v4345;

    // 0x14277684f: mov r12, qword ptr [rbp - 0x150]
    r12 = v2792;

    // 0x14277686f: mov r14, rdx
    r14 = v7714;

    // 0x142776879: mov rcx, r14
    rcx = v7896;

    // 0x142776880: mov r13, r14
    r13 = v7896;

    // 0x1427768b1: mov r13, rdx
    r13 = v7714;

    // 0x1427768c2: mov rcx, r13
    rcx = v7981;

    // 0x1427768c9: mov r14, r13
    r14 = v7981;

    // 0x142776911: mov rcx, rdx
    rcx = v8081;

    // 0x142776918: mov rax, rdx
    rax = v8081;

    // 0x14277692c: sub r8, rdi
    r8 = v7645;

    // 0x14277693c: sub r8, r11
    r8 = v8128;

    // 0x14277693f: add rcx, r8
    rcx = t168;

    // 0x142776942: add r15, qword ptr [rbp - 0x30]
    r15 = t169;

    // 0x142776946: add r15, qword ptr [rbp - 0x60]
    r15 = t170;

    // 0x14277694a: add r15, qword ptr [rbp - 0x58]
    r15 = v8170;

    // 0x14277694e: add r15, r11
    r15 = v8178;

    // 0x14277695b: add rax, r15
    rax = t171;

    // 0x142776969: add rax, rcx
    rax = v8196;

    // 0x142776970: mov rax, qword ptr [rbp - 0x28]
    rax = v2991;

    // 0x14277697e: or r8, qword ptr [rbp - 0x38]
    r8 = v2961;

    // 0x142776982: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3058;

    // 0x142776986: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5784;

    // 0x14277698d: sub rcx, rdi
    rcx = v8256;

    // 0x142776990: mov rdx, r8
    rdx = v8249;

    // 0x142776993: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7231;

    // 0x14277699a: or rdx, rsi
    rdx = v8270;

    // 0x1427769a1: mov rax, rcx
    rax = v8260;

    // 0x1427769a4: imul rax, rdx
    rax = t172;

    // 0x1427769a8: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4373;

    // 0x1427769af: sub rdx, rdi
    rdx = v8296;

    // 0x1427769b2: sub rdx, rax
    rdx = t173;

    // 0x1427769b5: sub rcx, rax
    rcx = t174;

    // 0x1427769b8: add rax, rdi
    rax = v8292;

    // 0x1427769bb: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7625;

    // 0x1427769bf: mov r11, rbx
    r11 = v8330;

    // 0x1427769c2: mov r15, qword ptr [rbp - 0x40]
    r15 = v7303;

    // 0x1427769c6: or r11, r15
    r11 = v8334;

    // 0x1427769d1: add rax, rdx
    rax = v8322;

    // 0x1427769d4: sub rcx, rdx
    rcx = v8314;

    // 0x1427769db: mov r11, r13
    r11 = v8206;

    // 0x1427769de: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7829;

    // 0x1427769e2: or r11, rdx
    r11 = v8387;

    // 0x1427769ed: add rcx, rax
    rcx = v8358;

    // 0x1427769f5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3071;

    // 0x1427769fc: add rcx, qword ptr [rbp - 0x88]
    rcx = v8430;

    // 0x142776a03: or r13, rbx
    r13 = v8330;

    // 0x142776a06: or r8, r15
    r8 = v8334;

    // 0x142776a09: or r8, rdx
    r8 = v8387;

    // 0x142776a0c: or r8, rsi
    r8 = v8270;

    // 0x142776a0f: mov r11, rsi
    r11 = v8270;

    // 0x142776a12: or r8, r13
    r8 = v8461;

    // 0x142776a15: imul rcx, r8
    rcx = t175;

    // 0x142776a19: add rcx, qword ptr [rbp - 0x48]
    rcx = v8477;

    // 0x142776a2c: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4284;

    // 0x142776a33: mov rdx, rsi
    rdx = v8502;

    // 0x142776a3d: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3084;

    // 0x142776a4b: or r11, qword ptr [rbp - 0x18]
    r11 = t176;

    // 0x142776a4f: mov r10, r11
    r10 = v8531;

    // 0x142776a52: imul r10, r9
    r10 = t177;

    // 0x142776a56: sub rdx, r10
    rdx = t178;

    // 0x142776a5d: add rdx, r10
    rdx = v8540;

    // 0x142776a60: sub rcx, rdx
    rcx = t179;

    // 0x142776a63: sub rcx, rsi
    rcx = t180;

    // 0x142776a66: lea r10, [rdx + rsi]
    r10 = t181;

    // 0x142776a6a: sub r9, rdx
    r9 = t182;

    // 0x142776a71: add r10, rcx
    r10 = v8580;

    // 0x142776a74: sub r9, rcx
    r9 = v8582;

    // 0x142776a77: mov rax, qword ptr [rbp - 0x38]
    rax = v8389;

    // 0x142776a7f: add r9, r10
    r9 = v8594;

    // 0x142776a87: mov r14, qword ptr [rbp - 0x160]
    r14 = v3097;

    // 0x142776a8e: mov rcx, r14
    rcx = v8635;

    // 0x142776a91: sub rcx, rdi
    rcx = v8637;

    // 0x142776a94: mov rdx, rcx
    rdx = v8639;

    // 0x142776a97: imul rdx, r11
    rdx = t183;

    // 0x142776a9b: add rdi, rdx
    rdi = v8649;

    // 0x142776aa8: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2794;

    // 0x142776ab3: sub rsi, rdi
    rsi = t184;

    // 0x142776ac0: add r10, rsi
    r10 = t185;

    // 0x142776ac3: mov rsi, r14
    rsi = v8635;

    // 0x142776ac6: imul rsi, r9
    rsi = t186;

    // 0x142776ace: sub rsi, rdi
    rsi = t187;

    // 0x142776ad1: add rdi, r10
    rdi = v8653;

    // 0x142776ad4: sub rsi, r10
    rsi = v8697;

    // 0x142776ad7: add r10, rdx
    r10 = v8649;

    // 0x142776ada: sub rcx, r10
    rcx = t188;

    // 0x142776ae1: add rdi, rsi
    rdi = v8705;

    // 0x142776ae4: sub rcx, rsi
    rcx = v8729;

    // 0x142776aeb: add rcx, rdi
    rcx = v8741;

    // 0x142776af3: mov r9, qword ptr [rbp - 0x10]
    r9 = v7829;

    // 0x142776af7: or r9, r15
    r9 = v8334;

    // 0x142776afa: or r9, r13
    r9 = v8440;

    // 0x142776afd: mov rax, qword ptr [rbp - 0xf0]
    rax = v3110;

    // 0x142776b04: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4249;

    // 0x142776b0b: sub rax, rcx
    rax = t189;

    // 0x142776b0e: or r11, r9
    r11 = v8531;

    // 0x142776b11: imul rax, r11
    rax = t190;

    // 0x142776b15: add rax, rcx
    rax = t191;

    // 0x142776b22: mov r10, qword ptr [rbp - 0x178]
    r10 = v3149;

    // 0x142776b31: mov r14, qword ptr [rbp - 0x180]
    r14 = v3136;

    // 0x142776b43: mov edi, dword ptr [rbp - 0x68]
    rdi = t192;

    // 0x142776b46: and dil, byte ptr [rbp - 2]
    rdi = t193;

    // 0x142776b4a: mov rax, qword ptr [rbp - 0xc0]
    rax = v5213;

    // 0x142776b51: and dil, al
    rdi = t194;

    // 0x142776b54: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4345;

    // 0x142776b5b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2995;

    // 0x142776b61: mov ecx, dword ptr [rbp - 0x94]
    rcx = t195;

    // 0x142776b67: and cl, dl
    rcx = t196;

    // 0x142776b69: and cl, byte ptr [rbp - 3]
    rcx = t197;

    // 0x142776b6c: movzx edx, cl
    rdx = t198;

    // 0x142776b6f: mov ecx, dword ptr [rbp - 0x98]
    rcx = t199;

    // 0x142776b75: and ecx, edx
    rcx = t200;

    // 0x142776b7d: or ecx, eax
    rcx = t201;

    // 0x142776b83: mov edx, dword ptr [rbp - 0x90]
    rdx = t202;

    // 0x142776b8b: or edx, ecx
    rdx = t201;

    // 0x142776b9c: mov r13, qword ptr [rbp - 0x100]
    r13 = v7872;

    // 0x142776ba6: or r13d, edx
    r13 = t201;

    // 0x142776ba9: mov rax, r13
    rax = v8996;

    // 0x142776bac: mul r10
    rax = t203;
    rdx = t204;

    // 0x142776baf: imul r14, r13
    r14 = t205;

    // 0x142776bb3: add rdx, r14
    rdx = t206;

    // 0x142776bb6: add rax, rbx
    rax = t207;

    // 0x142776bb9: adc rdx, r15
    rdx = t208;

    // 0x142776bcc: imul r8, qword ptr [rbp - 0x190]
    r8 = t209;

    // 0x142776bd4: mov r10, qword ptr [rbp - 0x48]
    r10 = v5248;

    // 0x142776bd8: add r8, r10
    r8 = v9060;

    // 0x142776be3: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3175;

    // 0x142776bea: imul eax, edx, 0x77ebbac3
    rax = t210;

    // 0x142776bf0: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4976;

    // 0x142776bf7: sub rcx, rax
    rcx = t211;

    // 0x142776bfa: imul rcx, qword ptr [rbp - 0x18]
    rcx = v9094;

    // 0x142776bff: add rcx, rax
    rcx = t212;

    // 0x142776c0c: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v3162;

    // 0x142776c17: sub rax, rcx
    rax = t213;

    // 0x142776c1a: mov r14, qword ptr [rbp - 0xb8]
    r14 = v7231;

    // 0x142776c21: imul rax, r14
    rax = t214;

    // 0x142776c25: sub r8, rcx
    r8 = t213;

    // 0x142776c28: add rcx, rax
    rcx = t215;

    // 0x142776c2b: sub r8, rax
    r8 = t216;

    // 0x142776c32: add r8, rcx
    r8 = v9144;

    // 0x142776c3d: mov rax, rdx
    rax = v9085;

    // 0x142776c40: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4632;

    // 0x142776c47: sub rax, rcx
    rax = v9183;

    // 0x142776c4a: imul rax, r11
    rax = t217;

    // 0x142776c4e: add rax, rcx
    rax = v9195;

    // 0x142776c59: mov rax, qword ptr [rbp - 0xe8]
    rax = v3188;

    // 0x142776c60: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3813;

    // 0x142776c67: sub rax, rcx
    rax = t218;

    // 0x142776c6a: imul rax, r11
    rax = t219;

    // 0x142776c6e: add rax, rcx
    rax = t220;

    // 0x142776c79: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3201;

    // 0x142776c80: mov rax, rdx
    rax = v9253;

    // 0x142776c89: add rax, qword ptr [rbp - 0x108]
    rax = v7714;

    // 0x142776c9e: sub rcx, rdx
    rcx = v9274;

    // 0x142776ca1: mov r8, qword ptr [rbp - 0x10]
    r8 = v7829;

    // 0x142776ca9: sub rax, rdx
    rax = v9264;

    // 0x142776cac: add rdx, rcx
    rdx = v9288;

    // 0x142776caf: sub rax, rcx
    rax = v9292;

    // 0x142776cb2: mov r15, qword ptr [rbp - 0x58]
    r15 = v8206;

    // 0x142776cba: add rax, rdx
    rax = v9300;

    // 0x142776cc5: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3214;

    // 0x142776ccc: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3616;

    // 0x142776cd3: sub rax, rcx
    rax = t221;

    // 0x142776cd6: imul rax, r11
    rax = t222;

    // 0x142776cda: add rax, rcx
    rax = t223;

    // 0x142776ce5: mov rax, qword ptr [rbp - 0xd8]
    rax = v3227;

    // 0x142776cec: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3865;

    // 0x142776cf3: sub rax, rcx
    rax = t224;

    // 0x142776cf6: imul rax, r11
    rax = t225;

    // 0x142776cfa: add rax, rcx
    rax = t226;

    // 0x142776cfd: mov rsi, rax
    rsi = v9392;

    // 0x142776d0a: imul rcx, r13
    rcx = t227;

    // 0x142776d18: mov rax, r13
    rax = v8996;

    // 0x142776d1b: mul rdx
    rax = t228;
    rdx = t229;

    // 0x142776d1e: add rdx, rcx
    rdx = t230;

    // 0x142776d2b: add rax, rcx
    rax = t231;

    // 0x142776d38: adc rcx, rdx
    rcx = t232;

    // 0x142776d43: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3253;

    // 0x142776d4e: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v3240;

    // 0x142776d5c: add rdx, rsi
    rdx = v9464;

    // 0x142776d5f: add rdx, rcx
    rdx = v9458;

    // 0x142776d7c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3266;

    // 0x142776d83: imul rax, rcx
    rax = t233;

    // 0x142776d87: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3351;

    // 0x142776d8e: add rcx, rdx
    rcx = v9513;

    // 0x142776d91: add rax, rdx
    rax = v9515;

    // 0x142776d94: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8272;

    // 0x142776d98: imul rdx, rcx
    rdx = t234;

    // 0x142776d9c: sub rax, rdx
    rax = t235;

    // 0x142776d9f: mov r11, qword ptr [rbp - 0x50]
    r11 = v8336;

    // 0x142776da7: sub rcx, rdx
    rcx = t236;

    // 0x142776daa: sub rcx, rax
    rcx = v9557;

    // 0x142776db2: add rdx, r10
    rdx = v9539;

    // 0x142776db5: add rdx, rax
    rdx = v9577;

    // 0x142776db8: add rdx, rcx
    rdx = v9585;

    // 0x142776dcd: imul rsi, r13
    rsi = t237;

    // 0x142776ddb: mov rax, r13
    rax = v8996;

    // 0x142776dde: mul rcx
    rax = t238;
    rdx = t239;

    // 0x142776de1: mov rcx, rax
    rcx = v9622;

    // 0x142776de4: add rdx, rsi
    rdx = t240;

    // 0x142776df1: add rcx, rax
    rcx = t241;

    // 0x142776dfe: adc rsi, rdx
    rsi = t242;

    // 0x142776e01: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v3292;

    // 0x142776e0c: mov rax, rcx
    rax = v9639;

    // 0x142776e12: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v3279;

    // 0x142776e1d: add rdx, rdi
    rdx = v9672;

    // 0x142776e20: add rdx, rsi
    rdx = v9659;

    // 0x142776e3d: add rax, qword ptr [rbp - 0x118]
    rax = t243;

    // 0x142776e44: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3045;

    // 0x142776e4b: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5900;

    // 0x142776e52: sub rcx, rdx
    rcx = v9724;

    // 0x142776e55: add rax, rcx
    rax = t244;

    // 0x142776e58: imul rax, r14
    rax = t245;

    // 0x142776e5c: add rdx, rax
    rdx = v9744;

    // 0x142776e5f: sub rcx, rax
    rcx = t246;

    // 0x142776e6c: add rax, rcx
    rax = t247;

    // 0x142776e74: add rdx, rax
    rdx = v9748;

    // 0x142776e77: sub rcx, rax
    rcx = v9756;

    // 0x142776e84: add rax, qword ptr [rbp - 0x70]
    rax = t248;

    // 0x142776e88: add rax, rcx
    rax = t249;

    // 0x142776e90: add rdx, rax
    rdx = v9778;

    // 0x142776e93: sub rcx, rax
    rcx = v9786;

    // 0x142776ea0: add rax, rcx
    rax = t250;

    // 0x142776ea3: mov r10, r8
    r10 = v9286;

    // 0x142776eaa: add rax, rdx
    rax = v9816;

    // 0x142776ee2: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v3123;

    // 0x142776eec: add rax, qword ptr [rbp - 0x30]
    rax = t251;

    // 0x142776f02: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6758;

    // 0x142776f06: imul rax, rdi
    rax = v9928;

    // 0x142776f14: imul rdi, rcx
    rdi = v9936;

    // 0x142776f25: imul rcx, r14
    rcx = t252;

    // 0x142776f29: sub rdi, rcx
    rdi = t253;

    // 0x142776f36: add rdx, rdi
    rdx = t254;

    // 0x142776f3d: sub rdi, rdx
    rdi = v9956;

    // 0x142776f4a: add rsi, rdi
    rsi = t255;

    // 0x142776f51: sub rdi, rsi
    rdi = v9978;

    // 0x142776f54: mov r9, rdi
    r9 = v10000;

    // 0x142776f61: add rdi, r9
    rdi = t256;

    // 0x142776f6b: add rax, rcx
    rax = t257;

    // 0x142776f6e: add rax, rdx
    rax = v10032;

    // 0x142776f71: add rax, rsi
    rax = v10040;

    // 0x142776f74: add rax, rdi
    rax = v10048;

    // 0x142776f77: add rax, qword ptr [r12]
    rax = t258;

    // 0x142776f85: add rcx, rax
    rcx = t259;

    // 0x142776f8f: pop rbp
    rbp = v2057;

    // 0x140395969: mov rsp, r12
    rsp = v7855;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8411;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8481;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8616;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8761;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8819;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t260;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9066;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9164;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9199;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9234;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9322;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9357;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9400;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9593;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140395979: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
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
    *(uint8_t*)0x7fff001fee77 = t268;
    *(uint8_t*)0x7fff001fee76 = t269;
    *(uint8_t*)0x7fff001fee75 = t270;
    *(uint8_t*)0x7fff001fee74 = t271;
    *(uint8_t*)0x7fff001fee73 = t272;
    *(uint8_t*)0x7fff001fee72 = t273;
    *(uint8_t*)0x7fff001fee71 = t274;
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
    *(uint8_t*)0x7fff001fee97 = t275;
    *(uint8_t*)0x7fff001fee96 = t276;
    *(uint8_t*)0x7fff001fee95 = t277;
    *(uint8_t*)0x7fff001fee94 = t278;
    *(uint8_t*)0x7fff001fee93 = t279;
    *(uint8_t*)0x7fff001fee92 = t280;
    *(uint8_t*)0x7fff001fee91 = t281;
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
    *(uint8_t*)0x7fff001feecf = t282;
    *(uint8_t*)0x7fff001feece = t283;
    *(uint8_t*)0x7fff001feecd = t284;
    *(uint8_t*)0x7fff001feecc = t285;
    *(uint8_t*)0x7fff001feecb = t286;
    *(uint8_t*)0x7fff001feeca = t287;
    *(uint8_t*)0x7fff001feec9 = t288;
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
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t296;
    *(uint8_t*)0x7fff001fef2e = t297;
    *(uint8_t*)0x7fff001fef2d = t298;
    *(uint8_t*)0x7fff001fef2c = t299;
    *(uint8_t*)0x7fff001fef2b = t300;
    *(uint8_t*)0x7fff001fef2a = t301;
    *(uint8_t*)0x7fff001fef29 = t302;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t303;
    *(uint8_t*)0x7fff001fef3e = t304;
    *(uint8_t*)0x7fff001fef3d = t305;
    *(uint8_t*)0x7fff001fef3c = t306;
    *(uint8_t*)0x7fff001fef3b = t307;
    *(uint8_t*)0x7fff001fef3a = t308;
    *(uint8_t*)0x7fff001fef39 = t309;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t310;
    *(uint8_t*)0x7fff001fef46 = t311;
    *(uint8_t*)0x7fff001fef45 = t312;
    *(uint8_t*)0x7fff001fef44 = t313;
    *(uint8_t*)0x7fff001fef43 = t314;
    *(uint8_t*)0x7fff001fef42 = t315;
    *(uint8_t*)0x7fff001fef41 = t316;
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
    *(uint8_t*)0x7fff001fef67 = t317;
    *(uint8_t*)0x7fff001fef66 = t318;
    *(uint8_t*)0x7fff001fef65 = t319;
    *(uint8_t*)0x7fff001fef64 = t320;
    *(uint8_t*)0x7fff001fef63 = t321;
    *(uint8_t*)0x7fff001fef62 = t322;
    *(uint8_t*)0x7fff001fef61 = t323;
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
    *(uint8_t*)0x7fff001fef97 = t324;
    *(uint8_t*)0x7fff001fef96 = t325;
    *(uint8_t*)0x7fff001fef95 = t326;
    *(uint8_t*)0x7fff001fef94 = t327;
    *(uint8_t*)0x7fff001fef93 = t328;
    *(uint8_t*)0x7fff001fef92 = t329;
    *(uint8_t*)0x7fff001fef91 = t330;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t331;
    *(uint8_t*)0x7fff001fef9e = t332;
    *(uint8_t*)0x7fff001fef9d = t333;
    *(uint8_t*)0x7fff001fef9c = t334;
    *(uint8_t*)0x7fff001fef9b = t335;
    *(uint8_t*)0x7fff001fef9a = t336;
    *(uint8_t*)0x7fff001fef99 = t337;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x140390f0a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401ddfcc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401ddfdd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142775818: push rbp
    *(uint8_t*)0x7fff001fee37 = t317;
    *(uint8_t*)0x7fff001fee36 = t318;
    *(uint8_t*)0x7fff001fee35 = t319;
    *(uint8_t*)0x7fff001fee34 = t320;
    *(uint8_t*)0x7fff001fee33 = t321;
    *(uint8_t*)0x7fff001fee32 = t322;
    *(uint8_t*)0x7fff001fee31 = t323;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142775851: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x3fff80;

    // 0x142775854: cmp esi, edi
    *(bytes<0>*)<sym> = 0x1f8;

    // 0x142775871: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427758a7: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x4c5d403dcf0b1a03;

    // 0x1427758ad: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2961;

    // 0x1427758bd: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x4c5d403dcf0b1a04;

    // 0x1427758d9: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xa1;
    *(uint8_t*)0x7fff001fee0e = 0xa1;
    *(uint8_t*)0x7fff001fee0d = 0x5e;
    *(uint8_t*)0x7fff001fee0c = 0xa6;
    *(uint8_t*)0x7fff001fee0b = 0x91;
    *(uint8_t*)0x7fff001fee0a = 0x81;
    *(uint8_t*)0x7fff001fee09 = 0xe;
    *(uint64_t*)0x7fff001fee08 = v2991;

    // 0x1427758fe: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x6a;
    *(uint8_t*)0x7fff001fed3e = 0xa1;
    *(uint8_t*)0x7fff001fed3d = 0xd1;
    *(uint8_t*)0x7fff001fed3c = 0x35;
    *(uint8_t*)0x7fff001fed3b = 0xcf;
    *(uint8_t*)0x7fff001fed3a = 0xbc;
    *(uint8_t*)0x7fff001fed39 = 0xa5;
    *(uint64_t*)0x7fff001fed38 = v3045;

    // 0x142775909: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t345;
    *(uint8_t*)0x7fff001fede6 = t346;
    *(uint8_t*)0x7fff001fede5 = t347;
    *(uint8_t*)0x7fff001fede4 = t348;
    *(uint8_t*)0x7fff001fede3 = t349;
    *(uint8_t*)0x7fff001fede2 = t350;
    *(uint8_t*)0x7fff001fede1 = t351;
    *(uint64_t*)0x7fff001fede0 = v3058;

    // 0x142775911: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t352;
    *(uint8_t*)0x7fff001fed56 = t353;
    *(uint8_t*)0x7fff001fed55 = t354;
    *(uint8_t*)0x7fff001fed54 = t355;
    *(uint8_t*)0x7fff001fed53 = t356;
    *(uint8_t*)0x7fff001fed52 = t357;
    *(uint8_t*)0x7fff001fed51 = t358;
    *(uint64_t*)0x7fff001fed50 = v3071;

    // 0x14277591c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3084;

    // 0x142775927: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t359;
    *(uint8_t*)0x7fff001fecd6 = t360;
    *(uint8_t*)0x7fff001fecd5 = t361;
    *(uint8_t*)0x7fff001fecd4 = t362;
    *(uint8_t*)0x7fff001fecd3 = t363;
    *(uint8_t*)0x7fff001fecd2 = t364;
    *(uint8_t*)0x7fff001fecd1 = t365;
    *(uint64_t*)0x7fff001fecd0 = v3097;

    // 0x142775935: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t366;
    *(uint8_t*)0x7fff001fed46 = t367;
    *(uint8_t*)0x7fff001fed45 = t368;
    *(uint8_t*)0x7fff001fed44 = t369;
    *(uint8_t*)0x7fff001fed43 = t370;
    *(uint8_t*)0x7fff001fed42 = t371;
    *(uint8_t*)0x7fff001fed41 = t372;
    *(uint64_t*)0x7fff001fed40 = v3110;

    // 0x142775943: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x40;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x3d;
    *(uint64_t*)0x7fff001fec58 = v3123;

    // 0x142775951: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3136;

    // 0x14277595f: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3149;

    // 0x14277596d: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3162;

    // 0x14277597b: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t373;
    *(uint8_t*)0x7fff001fec9e = t374;
    *(uint8_t*)0x7fff001fec9d = t375;
    *(uint8_t*)0x7fff001fec9c = t376;
    *(uint8_t*)0x7fff001fec9b = t377;
    *(uint8_t*)0x7fff001fec9a = t378;
    *(uint8_t*)0x7fff001fec99 = t379;
    *(uint64_t*)0x7fff001fec98 = v3175;

    // 0x142775989: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t380;
    *(uint8_t*)0x7fff001fed4e = t381;
    *(uint8_t*)0x7fff001fed4d = t382;
    *(uint8_t*)0x7fff001fed4c = t383;
    *(uint8_t*)0x7fff001fed4b = t384;
    *(uint8_t*)0x7fff001fed4a = t385;
    *(uint8_t*)0x7fff001fed49 = t386;
    *(uint64_t*)0x7fff001fed48 = v3188;

    // 0x142775997: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3201;

    // 0x1427759a5: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t387;
    *(uint8_t*)0x7fff001fec86 = t388;
    *(uint8_t*)0x7fff001fec85 = t389;
    *(uint8_t*)0x7fff001fec84 = t390;
    *(uint8_t*)0x7fff001fec83 = t391;
    *(uint8_t*)0x7fff001fec82 = t392;
    *(uint8_t*)0x7fff001fec81 = t393;
    *(uint64_t*)0x7fff001fec80 = v3214;

    // 0x1427759b3: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t394;
    *(uint8_t*)0x7fff001fed5e = t395;
    *(uint8_t*)0x7fff001fed5d = t396;
    *(uint8_t*)0x7fff001fed5c = t397;
    *(uint8_t*)0x7fff001fed5b = t398;
    *(uint8_t*)0x7fff001fed5a = t399;
    *(uint8_t*)0x7fff001fed59 = t400;
    *(uint64_t*)0x7fff001fed58 = v3227;

    // 0x1427759c1: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3240;

    // 0x1427759cf: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3253;

    // 0x1427759dd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t401;
    *(uint8_t*)0x7fff001fed66 = t402;
    *(uint8_t*)0x7fff001fed65 = t403;
    *(uint8_t*)0x7fff001fed64 = t404;
    *(uint8_t*)0x7fff001fed63 = t405;
    *(uint8_t*)0x7fff001fed62 = t406;
    *(uint8_t*)0x7fff001fed61 = t407;
    *(uint64_t*)0x7fff001fed60 = v3266;

    // 0x1427759eb: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3279;

    // 0x1427759f9: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x142775a00: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3292;

    // 0x142775a0e: mov qword ptr [r11 + rsi], rdi
    *(uint64_t*)0x7fff001fed80 = v3021;

    // 0x142775a1f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3331;

    // 0x142775a30: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3351;

    // 0x142775a3a: mov qword ptr [rbp - 0x190], rbx
    *(uint8_t*)0x7fff001feca7 = t408;
    *(uint8_t*)0x7fff001feca6 = t409;
    *(uint8_t*)0x7fff001feca5 = t410;
    *(uint8_t*)0x7fff001feca4 = t411;
    *(uint8_t*)0x7fff001feca3 = t412;
    *(uint8_t*)0x7fff001feca2 = t413;
    *(uint8_t*)0x7fff001feca1 = t414;
    *(uint64_t*)0x7fff001feca0 = v3370;

    // 0x142775a54: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x142775a6b: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x142775aa0: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x258;

    // 0x142775aba: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142775ae6: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x16;
    *(uint8_t*)0x7fff001fecae = 0xde;
    *(uint8_t*)0x7fff001fecad = 0x4b;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x5f;
    *(uint8_t*)0x7fff001fecaa = 0xeb;
    *(uint8_t*)0x7fff001feca9 = 0x19;
    *(uint64_t*)0x7fff001feca8 = v3616;

    // 0x142775b00: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x142775b17: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x142775b46: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x268;

    // 0x142775b5d: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142775b6f: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x16;
    *(uint8_t*)0x7fff001fecce = 0xde;
    *(uint8_t*)0x7fff001feccd = 0x4b;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x5f;
    *(uint8_t*)0x7fff001fecca = 0xeb;
    *(uint8_t*)0x7fff001fecc9 = 0x19;
    *(uint64_t*)0x7fff001fecc8 = v3813;

    // 0x142775b95: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x16;
    *(uint8_t*)0x7fff001fecc6 = 0xde;
    *(uint8_t*)0x7fff001fecc5 = 0x4b;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x5f;
    *(uint8_t*)0x7fff001fecc2 = 0xeb;
    *(uint8_t*)0x7fff001fecc1 = 0x19;
    *(uint64_t*)0x7fff001fecc0 = v3865;

    // 0x142775baa: mov dword ptr [rbp - 0x30], r12d
    *(uint32_t*)0x7fff001fee00 = 0x1ff000;

    // 0x142775bae: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x270;

    // 0x142775bcc: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142775bd2: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2907;

    // 0x142775bf2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2995;

    // 0x142775c00: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x278;

    // 0x142775c06: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x142775c1a: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142775c4c: cmp rdi, rbx
    *(bytes<0>*)<sym> = 0xd6867cb4673a0c9f;

    // 0x142775c5e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd6867cb4673a0ca0;

    // 0x142775ca4: cmp rdi, r14
    *(bytes<0>*)<sym> = 0xb7c3a9f6d6fe6d80;

    // 0x142775cae: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x16;
    *(uint8_t*)0x7fff001fecde = 0xde;
    *(uint8_t*)0x7fff001fecdd = 0x4b;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x5f;
    *(uint8_t*)0x7fff001fecda = 0xeb;
    *(uint8_t*)0x7fff001fecd9 = 0x19;
    *(uint64_t*)0x7fff001fecd8 = v4249;

    // 0x142775cc6: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x16;
    *(uint8_t*)0x7fff001fecf6 = 0xde;
    *(uint8_t*)0x7fff001fecf5 = 0x4b;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x5f;
    *(uint8_t*)0x7fff001fecf2 = 0xeb;
    *(uint8_t*)0x7fff001fecf1 = 0x19;
    *(uint64_t*)0x7fff001fecf0 = v4284;

    // 0x142775d25: mov qword ptr [r11 + rax], rdx
    *(uint8_t*)0x7fff001fed87 = t415;
    *(uint8_t*)0x7fff001fed86 = t416;
    *(uint8_t*)0x7fff001fed85 = t417;
    *(uint8_t*)0x7fff001fed84 = t418;
    *(uint8_t*)0x7fff001fed83 = t419;
    *(uint8_t*)0x7fff001fed82 = t420;
    *(uint8_t*)0x7fff001fed81 = t421;
    *(uint64_t*)0x7fff001fed80 = v4373;

    // 0x142775d29: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t415;
    *(uint8_t*)0x7fff001fed06 = t416;
    *(uint8_t*)0x7fff001fed05 = t417;
    *(uint8_t*)0x7fff001fed04 = t418;
    *(uint8_t*)0x7fff001fed03 = t419;
    *(uint8_t*)0x7fff001fed02 = t420;
    *(uint8_t*)0x7fff001fed01 = t421;
    *(uint64_t*)0x7fff001fed00 = v4373;

    // 0x142775d5f: cmp r11d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x280;

    // 0x142775d74: cmp ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142775e4f: cmp rbx, rcx
    *(bytes<0>*)<sym> = v4718;

    // 0x142775e5a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4632;

    // 0x142775e6e: mov qword ptr [r11 + rax], rbx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4810;

    // 0x142775f11: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v4976;

    // 0x142775f28: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4345;

    // 0x142775f37: mov qword ptr [r11 + rax], rbx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v5034;

    // 0x142775f7f: mov byte ptr [r11 + rax], cl
    *(uint8_t*)0x7fff001ff050 = 0x1;

    // 0x142775f90: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v4636;

    // 0x142775ffd: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5248;

    // 0x142776023: mov qword ptr [r11 + rax], rcx
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v5308;

    // 0x142776064: mov byte ptr [rdi + rax], cl
    *(uint8_t*)0x7fff001ff040 = 0x0;

    // 0x1427760aa: mov dword ptr [rdi + rax], ecx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x1427760ed: mov dword ptr [rsi + rax], ecx
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x10;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint32_t*)0x7fff001ff030 = 0x1000;

    // 0x142776102: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x288;

    // 0x14277611d: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14277615b: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v2794;

    // 0x142776193: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x290;

    // 0x1427761a4: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427761af: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5784;

    // 0x14277625c: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5213;

    // 0x14277626a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6003;

    // 0x142776295: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6059;

    // 0x1427762b0: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5900;

    // 0x1427762bd: cmp edx, 0x45
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427762d7: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142776307: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6229;

    // 0x142776413: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v6530;

    // 0x14277645b: cmp r11, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x142776462: and r13d, ebx
    *(bytes<0>*)<sym> = t423;

    // 0x1427764d1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6758;

    // 0x1427764fc: cmp rbx, rcx
    *(bytes<0>*)<sym> = t424;

    // 0x142776503: mov dword ptr [rbp - 0x98], esi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t425;
    *(uint32_t*)0x7fff001fed98 = t426;

    // 0x142776542: cmp r10, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x142776549: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t428;
    *(uint8_t*)0x7fff001fee2d = t428;

    // 0x142776579: mov ebx, esi
    *(bytes<0>*)<sym> = t426;

    // 0x142776590: cmp r10, rcx
    *(bytes<0>*)<sym> = t429;

    // 0x142776597: mov dword ptr [rbp - 0x94], r12d
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t430;
    *(uint32_t*)0x7fff001fed9c = t431;

    // 0x1427765cd: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t432;
    *(uint8_t*)0x7fff001fed1e = t433;
    *(uint8_t*)0x7fff001fed1d = t434;
    *(uint8_t*)0x7fff001fed1c = t435;
    *(uint8_t*)0x7fff001fed1b = t436;
    *(uint8_t*)0x7fff001fed1a = t437;
    *(uint8_t*)0x7fff001fed19 = t438;
    *(uint64_t*)0x7fff001fed18 = v7057;

    // 0x1427765de: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t439;
    *(uint8_t*)0x7fff001fee06 = t440;
    *(uint8_t*)0x7fff001fee05 = t441;
    *(uint8_t*)0x7fff001fee04 = t442;
    *(uint8_t*)0x7fff001fee03 = t443;
    *(uint8_t*)0x7fff001fee02 = t444;
    *(uint8_t*)0x7fff001fee01 = t445;
    *(uint64_t*)0x7fff001fee00 = v7077;

    // 0x142776650: movzx eax, bl
    *(bytes<0>*)<sym> = t446;
    *(bytes<0>*)<sym> = t447;

    // 0x142776653: and eax, r12d
    *(bytes<0>*)<sym> = t448;

    // 0x142776656: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t449;
    *(uint8_t*)0x7fff001fed7e = t450;
    *(uint8_t*)0x7fff001fed7d = t451;
    *(uint8_t*)0x7fff001fed7c = t452;
    *(uint8_t*)0x7fff001fed7b = t453;
    *(uint8_t*)0x7fff001fed7a = t454;
    *(uint8_t*)0x7fff001fed79 = t455;
    *(uint64_t*)0x7fff001fed78 = v7231;

    // 0x142776664: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t456;
    *(uint8_t*)0x7fff001fedd6 = t457;
    *(uint8_t*)0x7fff001fedd5 = t458;
    *(uint8_t*)0x7fff001fedd4 = t459;
    *(uint8_t*)0x7fff001fedd3 = t460;
    *(uint8_t*)0x7fff001fedd2 = t461;
    *(uint8_t*)0x7fff001fedd1 = t462;
    *(uint64_t*)0x7fff001fedd0 = v7251;

    // 0x14277668c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7303;

    // 0x1427766a4: cmp rdi, rax
    *(bytes<0>*)<sym> = t463;

    // 0x1427766ab: mov dword ptr [rbp - 0x90], r14d
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t464;
    *(uint32_t*)0x7fff001feda0 = t465;

    // 0x1427766eb: cmp rdi, rax
    *(bytes<0>*)<sym> = t466;

    // 0x1427766f1: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t467;
    *(uint8_t*)0x7fff001fee2e = t467;

    // 0x142776725: mov qword ptr [r11 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7471;

    // 0x142776730: mov eax, r14d
    *(bytes<0>*)<sym> = t465;

    // 0x142776747: cmp rdi, rcx
    *(bytes<0>*)<sym> = t468;

    // 0x14277675d: mov ebx, edx
    *(bytes<0>*)<sym> = t469;

    // 0x14277675f: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = t469;

    // 0x142776791: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t470;
    *(uint8_t*)0x7fff001fedc6 = t471;
    *(uint8_t*)0x7fff001fedc5 = t472;
    *(uint8_t*)0x7fff001fedc4 = t473;
    *(uint8_t*)0x7fff001fedc3 = t474;
    *(uint8_t*)0x7fff001fedc2 = t475;
    *(uint8_t*)0x7fff001fedc1 = t476;
    *(uint64_t*)0x7fff001fedc0 = v7603;

    // 0x14277679a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7625;

    // 0x1427767bb: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v7675;

    // 0x14277683a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7829;

    // 0x142776858: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x853368283436336b;

    // 0x14277685e: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7872;

    // 0x14277689e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9b6d3f88434850;

    // 0x1427768a4: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1427768b4: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7714;

    // 0x1427768f2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb774c5ddc115d6dc;

    // 0x1427768fa: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x14277696c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t477;
    *(uint8_t*)0x7fff001fee46 = t478;
    *(uint8_t*)0x7fff001fee45 = t479;
    *(uint8_t*)0x7fff001fee44 = t480;
    *(uint8_t*)0x7fff001fee43 = t481;
    *(uint8_t*)0x7fff001fee42 = t482;
    *(uint8_t*)0x7fff001fee41 = t483;
    *(uint64_t*)0x7fff001fee40 = v8217;

    // 0x14277699d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t484;
    *(uint8_t*)0x7fff001fedd6 = t485;
    *(uint8_t*)0x7fff001fedd5 = t486;
    *(uint8_t*)0x7fff001fedd4 = t487;
    *(uint8_t*)0x7fff001fedd3 = t453;
    *(uint8_t*)0x7fff001fedd2 = t454;
    *(uint8_t*)0x7fff001fedd1 = t455;
    *(uint64_t*)0x7fff001fedd0 = v8272;

    // 0x1427769c9: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8336;

    // 0x1427769d7: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8206;

    // 0x1427769e5: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8389;

    // 0x1427769f0: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t488;
    *(uint8_t*)0x7fff001fee4e = t489;
    *(uint8_t*)0x7fff001fee4d = t490;
    *(uint8_t*)0x7fff001fee4c = t491;
    *(uint8_t*)0x7fff001fee4b = t492;
    *(uint8_t*)0x7fff001fee4a = t493;
    *(uint8_t*)0x7fff001fee49 = t494;
    *(uint64_t*)0x7fff001fee48 = v8411;

    // 0x142776a1d: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t495;
    *(uint8_t*)0x7fff001fee76 = t496;
    *(uint8_t*)0x7fff001fee75 = t497;
    *(uint8_t*)0x7fff001fee74 = t498;
    *(uint8_t*)0x7fff001fee73 = t499;
    *(uint8_t*)0x7fff001fee72 = t500;
    *(uint8_t*)0x7fff001fee71 = t501;
    *(uint64_t*)0x7fff001fee70 = v8481;

    // 0x142776a82: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t502;
    *(uint8_t*)0x7fff001fee8e = t503;
    *(uint8_t*)0x7fff001fee8d = t504;
    *(uint8_t*)0x7fff001fee8c = t505;
    *(uint8_t*)0x7fff001fee8b = t506;
    *(uint8_t*)0x7fff001fee8a = t507;
    *(uint8_t*)0x7fff001fee89 = t508;
    *(uint64_t*)0x7fff001fee88 = v8616;

    // 0x142776aee: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t509;
    *(uint8_t*)0x7fff001fee96 = t510;
    *(uint8_t*)0x7fff001fee95 = t511;
    *(uint8_t*)0x7fff001fee94 = t512;
    *(uint8_t*)0x7fff001fee93 = t513;
    *(uint8_t*)0x7fff001fee92 = t514;
    *(uint8_t*)0x7fff001fee91 = t515;
    *(uint64_t*)0x7fff001fee90 = v8761;

    // 0x142776b3b: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t516;
    *(uint8_t*)0x7fff001feece = t517;
    *(uint8_t*)0x7fff001feecd = t518;
    *(uint8_t*)0x7fff001feecc = t519;
    *(uint8_t*)0x7fff001feecb = t520;
    *(uint8_t*)0x7fff001feeca = t521;
    *(uint8_t*)0x7fff001feec9 = t522;
    *(uint64_t*)0x7fff001feec8 = v8819;

    // 0x142776b43: mov edi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t469;

    // 0x142776b61: mov ecx, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t431;

    // 0x142776b6c: movzx edx, cl
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x142776b6f: mov ecx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t426;

    // 0x142776b75: and ecx, edx
    *(bytes<0>*)<sym> = t525;

    // 0x142776b7d: or ecx, eax
    *(bytes<0>*)<sym> = t526;

    // 0x142776b83: mov edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t465;

    // 0x142776bbc: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = t527;
    *(uint8_t*)0x7fff001fef1e = t528;
    *(uint8_t*)0x7fff001fef1d = t529;
    *(uint8_t*)0x7fff001fef1c = t530;
    *(uint8_t*)0x7fff001fef1b = t531;
    *(uint8_t*)0x7fff001fef1a = t532;
    *(uint8_t*)0x7fff001fef19 = t533;
    *(uint64_t*)0x7fff001fef18 = v9022;

    // 0x142776bc4: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = t534;
    *(uint8_t*)0x7fff001fef26 = t535;
    *(uint8_t*)0x7fff001fef25 = t536;
    *(uint8_t*)0x7fff001fef24 = t537;
    *(uint8_t*)0x7fff001fef23 = t538;
    *(uint8_t*)0x7fff001fef22 = t539;
    *(uint8_t*)0x7fff001fef21 = t540;
    *(uint64_t*)0x7fff001fef20 = v9030;

    // 0x142776bdb: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t541;
    *(uint8_t*)0x7fff001fef2e = t542;
    *(uint8_t*)0x7fff001fef2d = t543;
    *(uint8_t*)0x7fff001fef2c = t544;
    *(uint8_t*)0x7fff001fef2b = t545;
    *(uint8_t*)0x7fff001fef2a = t546;
    *(uint8_t*)0x7fff001fef29 = t547;
    *(uint64_t*)0x7fff001fef28 = v9066;

    // 0x142776bea: imul eax, edx, 0x77ebbac3
    *(bytes<0>*)<sym> = t548;

    // 0x142776c35: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t549;
    *(uint8_t*)0x7fff001fef36 = t550;
    *(uint8_t*)0x7fff001fef35 = t551;
    *(uint8_t*)0x7fff001fef34 = t552;
    *(uint8_t*)0x7fff001fef33 = t553;
    *(uint8_t*)0x7fff001fef32 = t554;
    *(uint8_t*)0x7fff001fef31 = t555;
    *(uint64_t*)0x7fff001fef30 = v9164;

    // 0x142776c51: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t556;
    *(uint8_t*)0x7fff001fef3e = t557;
    *(uint8_t*)0x7fff001fef3d = t558;
    *(uint8_t*)0x7fff001fef3c = t559;
    *(uint8_t*)0x7fff001fef3b = t560;
    *(uint8_t*)0x7fff001fef3a = t561;
    *(uint8_t*)0x7fff001fef39 = t562;
    *(uint64_t*)0x7fff001fef38 = v9199;

    // 0x142776c71: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t563;
    *(uint8_t*)0x7fff001fef66 = t564;
    *(uint8_t*)0x7fff001fef65 = t565;
    *(uint8_t*)0x7fff001fef64 = t566;
    *(uint8_t*)0x7fff001fef63 = t567;
    *(uint8_t*)0x7fff001fef62 = t568;
    *(uint8_t*)0x7fff001fef61 = t569;
    *(uint64_t*)0x7fff001fef60 = v9234;

    // 0x142776cbd: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9322;

    // 0x142776cdd: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t570;
    *(uint8_t*)0x7fff001fef96 = t571;
    *(uint8_t*)0x7fff001fef95 = t572;
    *(uint8_t*)0x7fff001fef94 = t573;
    *(uint8_t*)0x7fff001fef93 = t574;
    *(uint8_t*)0x7fff001fef92 = t575;
    *(uint8_t*)0x7fff001fef91 = t576;
    *(uint64_t*)0x7fff001fef90 = v9357;

    // 0x142776d3b: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t577;
    *(uint8_t*)0x7fff001fef9e = t578;
    *(uint8_t*)0x7fff001fef9d = t579;
    *(uint8_t*)0x7fff001fef9c = t580;
    *(uint8_t*)0x7fff001fef9b = t581;
    *(uint8_t*)0x7fff001fef9a = t582;
    *(uint8_t*)0x7fff001fef99 = t583;
    *(uint64_t*)0x7fff001fef98 = v9400;

    // 0x142776d62: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9468;

    // 0x142776d6a: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9481;

    // 0x142776dbb: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t584;
    *(uint8_t*)0x7fff001fefb6 = t585;
    *(uint8_t*)0x7fff001fefb5 = t586;
    *(uint8_t*)0x7fff001fefb4 = t587;
    *(uint8_t*)0x7fff001fefb3 = t588;
    *(uint8_t*)0x7fff001fefb2 = t589;
    *(uint8_t*)0x7fff001fefb1 = t590;
    *(uint64_t*)0x7fff001fefb0 = v9593;

    // 0x142776e23: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9665;

    // 0x142776e2b: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9684;

    // 0x142776ead: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t591;
    *(uint8_t*)0x7fff001fefde = t592;
    *(uint8_t*)0x7fff001fefdd = t593;
    *(uint8_t*)0x7fff001fefdc = t594;
    *(uint8_t*)0x7fff001fefdb = t595;
    *(uint8_t*)0x7fff001fefda = t596;
    *(uint8_t*)0x7fff001fefd9 = t597;
    *(uint64_t*)0x7fff001fefd8 = v9848;

    // 0x142776ed0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x2c;
    *(uint8_t*)0x7fff001fefe6 = 0xe1;
    *(uint8_t*)0x7fff001fefe5 = 0xb3;
    *(uint8_t*)0x7fff001fefe4 = 0xff;
    *(uint8_t*)0x7fff001fefe3 = 0x60;
    *(uint8_t*)0x7fff001fefe2 = 0x18;
    *(uint8_t*)0x7fff001fefe1 = 0xdc;
    *(uint64_t*)0x7fff001fefe0 = v9878;

    // 0x142776ef0: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t598;
    *(uint8_t*)0x7fff001fefee = t599;
    *(uint8_t*)0x7fff001fefed = t600;
    *(uint8_t*)0x7fff001fefec = t601;
    *(uint8_t*)0x7fff001fefeb = t602;
    *(uint8_t*)0x7fff001fefea = t603;
    *(uint8_t*)0x7fff001fefe9 = t604;
    *(uint64_t*)0x7fff001fefe8 = v9909;

    // 0x14039596c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x140395971;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t605;

    // 0x140395979: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x14039597d;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t606;
    *(uint8_t*)0x7fff001ff0f0 = t606;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t607;
    *(uint8_t*)0x7fff001ff0f0 = t607;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t608;
    *(uint8_t*)0x7fff001ff0f0 = t608;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t609;
    *(uint8_t*)0x7fff001ff0f0 = t609;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t610;
    *(uint8_t*)0x7fff001ff0f0 = t610;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t611;
    *(uint8_t*)0x7fff001ff0f0 = t611;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t612;
    *(uint8_t*)0x7fff001ff0f0 = t612;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t613;
    *(uint8_t*)0x7fff001ff0f0 = t613;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t614;
    *(uint8_t*)0x7fff001ff0f0 = t614;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t615;
    *(uint8_t*)0x7fff001ff0f0 = t615;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t616;
    *(uint8_t*)0x7fff001ff0f0 = t616;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t617;
    *(uint8_t*)0x7fff001ff0f0 = t617;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t618;
    *(uint8_t*)0x7fff001ff0f0 = t618;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t619;
    *(uint8_t*)0x7fff001ff0f0 = t619;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t620;
    *(uint8_t*)0x7fff001ff0f0 = t620;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t621;
    *(uint8_t*)0x7fff001ff0f0 = t621;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t622;
    *(uint8_t*)0x7fff001ff0f0 = t622;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t623;
    *(uint8_t*)0x7fff001ff0f0 = t623;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t624;
    *(uint8_t*)0x7fff001ff0f0 = t624;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t625;
    *(uint8_t*)0x7fff001ff0f0 = t625;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t626;
    *(uint8_t*)0x7fff001ff0f0 = t626;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t627;
    *(uint8_t*)0x7fff001ff0f0 = t627;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t628;
    *(uint8_t*)0x7fff001ff0f0 = t628;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t629;
    *(uint8_t*)0x7fff001ff0f0 = t629;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t630;
    *(uint8_t*)0x7fff001ff0f0 = t630;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t631;
    *(uint8_t*)0x7fff001ff0f0 = t631;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t632;
    *(uint8_t*)0x7fff001ff0f0 = t632;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t633;
    *(uint8_t*)0x7fff001ff0f0 = t633;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t634;
    *(uint8_t*)0x7fff001ff0f0 = t634;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t635;
    *(uint8_t*)0x7fff001ff0f0 = t635;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t636;
    *(uint8_t*)0x7fff001ff0f0 = t636;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t637;
    *(uint8_t*)0x7fff001ff0f0 = t637;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t638;
    *(uint8_t*)0x7fff001ff0f0 = t638;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t639;
    *(uint8_t*)0x7fff001ff0f0 = t639;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t640;
    *(uint8_t*)0x7fff001ff0f0 = t640;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t641;
    *(uint8_t*)0x7fff001ff0f0 = t641;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t642;
    *(uint8_t*)0x7fff001ff0f0 = t642;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t643;
    *(uint8_t*)0x7fff001ff0f0 = t643;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t644;
    *(uint8_t*)0x7fff001ff0f0 = t644;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t645;
    *(uint8_t*)0x7fff001ff0f0 = t645;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t646;
    *(uint8_t*)0x7fff001ff0f0 = t646;
```
