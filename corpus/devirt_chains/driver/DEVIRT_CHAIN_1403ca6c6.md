# Devirtualized pseudocode — chain driver_1403ca6c6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ca6c6` |
| seed | `0x7a92c63fc6d5e67` |
| insns_emulated | `3572` |
| expected_insns | `1070` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1310` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1008 |
| raw mem_writes | 6084 |
| stmts after lifting | 2296 |
| constant-only writes before fold | 1240 |
| constant-only writes after fold  | 1240 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 588 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1312
```

## CSE common sub-expressions

```
    t1 = (v3674 - v3676)
    t2 = (v3764 - v3772)
    t3 = (v3797 + v3789)
    t4 = (v3772 + v3676)
    t5 = (v4055 ^ v4051)
    t6 = (v4057 * v4051)
    t7 = (v4068 >> 0x3c)
    t8 = (v4077 >> 0x20)
    t9 = (v4079 >> (zext<64>(extract<7:0>(v4070)) & 0x3f))
   t10 = (v4086 ^ v4064)
   t11 = (v4103 * v4051)
   t12 = (v4116 ^ v4114)
   t13 = (v4118 * v4114)
   t14 = (v4129 >> 0x3c)
   t15 = (v4138 >> 0x20)
   t16 = (v4140 >> (zext<64>(extract<7:0>(v4131)) & 0x3f))
   t17 = (v4147 ^ v4125)
   t18 = (v4165 ^ v4163)
   t19 = (v4167 * v4163)
   t20 = (v4178 >> 0x3c)
   t21 = (v4187 >> 0x20)
   t22 = (v4189 >> (zext<64>(extract<7:0>(v4180)) & 0x3f))
   t23 = (v4161 * v4114)
   t24 = (v4196 ^ v4174)
   t25 = (v4207 * v4163)
   t26 = (v4214 ^ v4110)
   t27 = (v4227 ^ v4225)
   t28 = (v4229 * v4225)
   t29 = (v4240 >> 0x3c)
   t30 = (v4249 >> 0x20)
   t31 = (v4251 >> (zext<64>(extract<7:0>(v4242)) & 0x3f))
   t32 = (v4265 ^ v4218)
   t33 = (v4258 ^ v4236)
   t34 = (v4274 * v4225)
   t35 = (v4281 ^ v4110)
   t36 = (v4292 ^ v4285)
   t37 = (v4203 ^ v4110)
   t38 = (v4368 + v4350)
   t39 = (v4294 | v4267)
   t40 = concat(0x0, ((v4390 == 1) ? 0x1 : 0x0))
   t41 = (v4396 ^ v4394)
   t42 = (v4398 * v4394)
   t43 = (v4409 >> 0x3c)
   t44 = (v4418 >> 0x20)
   t45 = (v4420 >> (zext<64>(extract<7:0>(v4411)) & 0x3f))
   t46 = (v4427 ^ v4405)
   t47 = (v4434 * v4394)
   t48 = (v4441 ^ v4110)
   t49 = concat(0x0, ((v4460 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4466)
   t51 = (v4370 * v4467)
   t52 = (v4823 - v4508)
   t53 = (v4849 + v4841)
   t54 = (v5163 ^ v5159)
   t55 = (v5165 * v5159)
   t56 = (v5176 >> 0x3c)
   t57 = (v5185 >> 0x20)
   t58 = (v5187 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
   t59 = (v5194 ^ v5172)
   t60 = (v5213 * v5159)
   t61 = (v5226 ^ v5224)
   t62 = (v5228 * v5224)
   t63 = (v5239 >> 0x3c)
   t64 = (v5248 >> 0x20)
   t65 = (v5250 >> (zext<64>(extract<7:0>(v5241)) & 0x3f))
   t66 = (v5257 ^ v5235)
   t67 = (v5264 * v5224)
   t68 = (v5308 - v5205)
   t69 = (v5271 ^ v5220)
   t70 = (v5329 ^ v5322)
   t71 = concat(0x0, ((v5343 == 0) ? 0x1 : 0x0))
   t72 = (v5360 ^ v5358)
   t73 = (v5362 * v5358)
   t74 = (v5373 >> 0x3c)
   t75 = (v5382 >> 0x20)
   t76 = (v5384 >> (zext<64>(extract<7:0>(v5375)) & 0x3f))
   t77 = (v5391 ^ v5369)
   t78 = (v5398 * v5358)
   t79 = (v5405 ^ v5220)
   t80 = (v5416 ^ v5409)
   t81 = concat(0x0, ((v5430 == 0) ? 0x1 : 0x0))
   t82 = (v5447 ^ v5445)
   t83 = (v5449 * v5445)
   t84 = (v5460 >> 0x3c)
   t85 = (v5469 >> 0x20)
   t86 = (v5471 >> (zext<64>(extract<7:0>(v5462)) & 0x3f))
   t87 = (v5478 ^ v5456)
   t88 = (v5485 * v5445)
   t89 = (v5492 ^ v5220)
   t90 = (v5503 ^ v5496)
   t91 = concat(0x0, ((v5517 == 0) ? 0x1 : 0x0))
   t92 = (v5425 | v5338)
   t93 = (v5532 | v5512)
   t94 = concat(0x0, ((v5551 == 1) ? 0x1 : 0x0))
   t95 = (v5559 ^ v5557)
   t96 = (v5561 * v5557)
   t97 = (v5572 >> 0x3c)
   t98 = (v5581 >> 0x20)
   t99 = (v5583 >> (zext<64>(extract<7:0>(v5574)) & 0x3f))
  t100 = zext<?>(v5597)
  t101 = (v5590 ^ v5568)
  t102 = (v5616 * v5557)
  t103 = (v5623 ^ v5220)
  t104 = (v5645 - v5205)
  t105 = (v5647 - v5318)
  t106 = (v5663 + v5655)
  t107 = (v5665 * v5598)
  t108 = (v5318 + v5673)
  t109 = (v5688 + v5205)
  t110 = (v5709 - v5701)
  t111 = (v5746 ^ v5744)
  t112 = (v5748 * v5744)
  t113 = (v5759 >> 0x3c)
  t114 = (v5768 >> 0x20)
  t115 = (v5770 >> (zext<64>(extract<7:0>(v5761)) & 0x3f))
  t116 = (v5784 - v5736)
  t117 = (v5777 ^ v5755)
  t118 = (v5794 * v5744)
  t119 = (v5807 ^ v5805)
  t120 = (v5809 * v5805)
  t121 = (v5820 >> 0x3c)
  t122 = (v5829 >> 0x20)
  t123 = (v5831 >> (zext<64>(extract<7:0>(v5822)) & 0x3f))
  t124 = (v5838 ^ v5816)
  t125 = (v5845 * v5805)
  t126 = (v5801 ^ v5852)
  t127 = (v5865 ^ v5863)
  t128 = (v5867 * v5863)
  t129 = (v5878 >> 0x3c)
  t130 = (v5887 >> 0x20)
  t131 = (v5889 >> (zext<64>(extract<7:0>(v5880)) & 0x3f))
  t132 = (v5903 ^ v5856)
  t133 = (v5896 ^ v5874)
  t134 = (v5912 * v5863)
  t135 = (v5919 ^ v5852)
  t136 = (v5930 ^ v5923)
  t137 = (v5932 | v5905)
  t138 = (v5948 ^ v5946)
  t139 = (v5950 * v5946)
  t140 = (v5961 >> 0x3c)
  t141 = (v5970 >> 0x20)
  t142 = (v5972 >> (zext<64>(extract<7:0>(v5963)) & 0x3f))
  t143 = (v5979 ^ v5957)
  t144 = (v5986 * v5946)
  t145 = (v5993 ^ v5852)
  t146 = (v6004 ^ v5997)
  t147 = (v6006 | v5939)
  t148 = concat(0x0, ((v6037 == 1) ? 0x1 : 0x0))
  t149 = (v6054 ^ v6052)
  t150 = (v6056 * v6052)
  t151 = (v6067 >> 0x3c)
  t152 = (v6076 >> 0x20)
  t153 = (v6078 >> (zext<64>(extract<7:0>(v6069)) & 0x3f))
  t154 = (v6085 ^ v6063)
  t155 = (v6092 * v6052)
  t156 = (v6099 ^ v5852)
  t157 = (v6103 - v5205)
  t158 = (v6110 - v5318)
  t159 = (v6118 - v5673)
  t160 = (v6150 + v6142)
  t161 = (v5205 + v2792)
  t162 = (v6160 + v5688)
  t163 = (v6192 + v6184)
  t164 = (v6242 + v6259)
  t165 = (v6261 * v6252)
  t166 = (v6269 | v5290)
  t167 = (v6278 + v6242)
  t168 = (v6280 - v6263)
  t169 = (v6299 * v6271)
  t170 = (v6379 - v6263)
  t171 = (v6397 * v6259)
  t172 = (v6389 - v6307)
  t173 = (v6399 + v6242)
  t174 = (v6411 - v6263)
  t175 = (v6419 - v6307)
  t176 = (v6263 + v6321)
  t177 = (v6435 + v6307)
  t178 = (v6403 + v6240)
  t179 = (v6523 * v6525)
  t180 = (v6531 * v6527)
  t181 = (v6533 + v6525)
  t182 = (v6545 - v6525)
  t183 = (v6555 * v6527)
  t184 = (v6547 + v6557)
  t185 = (v6267 * v6653)
  t186 = (v6659 * v6655)
  t187 = (v6661 + v6653)
  t188 = -(v6653)
  t189 = (v6683 * v6655)
  t190 = (v6685 + v6675)
  t191 = concat(extract<63:8>(v6971), 0x0)
  t192 = -(v7052)
  t193 = (v6252 | v7142)
  t194 = (v7151 * v7134)
  t195 = (v7157 - v7153)
  t196 = (v7165 * v7173)
  t197 = (v7134 - v7153)
  t198 = (v7179 - v7175)
  t199 = (v7153 + v6313)
  t200 = (v7195 + v7175)
  t201 = -(v7234)
  t202 = (v7269 | v5345)
  t203 = (v7278 | v7271)
  t204 = (v7312 * v7305)
  t205 = (v7318 + v7314)
  t206 = (v7343 * v7345)
  t207 = (v7351 + v7347)
  t208 = (v7386 + v7378)
  t209 = (v7415 | v7173)
  t210 = (v7436 - v7438)
  t211 = (v7448 | v7429)
  t212 = (v7429 | v7345)
  t213 = (v7464 * v7440)
  t214 = (v7471 + v7438)
  t215 = (v7450 | v7498)
  t216 = (v7512 * v7505)
  t217 = (v7518 + v7514)
  t218 = (v7520 * v3068)
  t219 = (v7543 * v7545)
  t220 = (v7545 + v7551)
  t221 = (v7547 + v7551)
  t222 = (v7144 * v7553)
  t223 = (v7573 - v7569)
  t224 = (v7561 - v7569)
  t225 = (v7591 * v7173)
  t226 = (v7583 - v7599)
  t227 = (v7603 + v7611)
  t228 = (v7553 - v7569)
  t229 = (v7569 + v6313)
  t230 = (v7621 - v7599)
  t231 = (v7629 + v7599)
  t232 = (v7755 + v4350)
  t233 = (v7763 * v4467)
  t234 = (v7741 - v7771)
  t235 = (v7783 + v7775)
  t236 = (v7805 + v7797)
  t237 = (v7807 * v7815)
  t238 = (v7751 - v7771)
  t239 = (v7829 - v7817)
  t240 = (v7845 + v7837)
  t241 = (v7857 + v7771)
  t242 = (v7873 + v7817)
  t243 = (v7889 + v7881)
  t244 = (v7966 * v7815)
  t245 = (v7992 + v8002)
  t246 = (v8040 + v5627)
  t247 = (v8067 * v4467)
  t248 = (v7378 - v8073)
  t249 = (v8083 + v8075)
  t250 = (v8085 * v8000)
  t251 = (v8075 - v8093)
  t252 = (v8105 + v8097)
  t253 = (v8127 + v8119)
  t254 = (v8149 + v8141)
  t255 = (v8069 + v7855)
  t256 = (v8171 + v8073)
  t257 = (v8179 + v8093)
  t258 = (v8219 + v8211)
  t259 = (v8221 + v6206)
  t260 = extract<63:56>(v2048)
  t261 = extract<55:48>(v2048)
  t262 = extract<47:40>(v2048)
  t263 = extract<39:32>(v2048)
  t264 = extract<31:24>(v2048)
  t265 = extract<23:16>(v2048)
  t266 = extract<15:8>(v2048)
  t267 = extract<63:56>(v2050)
  t268 = extract<55:48>(v2050)
  t269 = extract<47:40>(v2050)
  t270 = extract<39:32>(v2050)
  t271 = extract<31:24>(v2050)
  t272 = extract<23:16>(v2050)
  t273 = extract<15:8>(v2050)
  t274 = extract<63:56>(v2054)
  t275 = extract<55:48>(v2054)
  t276 = extract<47:40>(v2054)
  t277 = extract<39:32>(v2054)
  t278 = extract<31:24>(v2054)
  t279 = extract<23:16>(v2054)
  t280 = extract<15:8>(v2054)
  t281 = extract<63:56>(v2058)
  t282 = extract<55:48>(v2058)
  t283 = extract<47:40>(v2058)
  t284 = extract<39:32>(v2058)
  t285 = extract<31:24>(v2058)
  t286 = extract<23:16>(v2058)
  t287 = extract<15:8>(v2058)
  t288 = extract<63:56>(v2056)
  t289 = extract<55:48>(v2056)
  t290 = extract<47:40>(v2056)
  t291 = extract<39:32>(v2056)
  t292 = extract<31:24>(v2056)
  t293 = extract<23:16>(v2056)
  t294 = extract<15:8>(v2056)
  t295 = extract<63:56>(v2051)
  t296 = extract<55:48>(v2051)
  t297 = extract<47:40>(v2051)
  t298 = extract<39:32>(v2051)
  t299 = extract<31:24>(v2051)
  t300 = extract<23:16>(v2051)
  t301 = extract<15:8>(v2051)
  t302 = extract<63:56>(v2053)
  t303 = extract<55:48>(v2053)
  t304 = extract<47:40>(v2053)
  t305 = extract<39:32>(v2053)
  t306 = extract<31:24>(v2053)
  t307 = extract<23:16>(v2053)
  t308 = extract<15:8>(v2053)
  t309 = extract<63:56>(v2055)
  t310 = extract<55:48>(v2055)
  t311 = extract<47:40>(v2055)
  t312 = extract<39:32>(v2055)
  t313 = extract<31:24>(v2055)
  t314 = extract<23:16>(v2055)
  t315 = extract<15:8>(v2055)
  t316 = extract<63:56>(v2057)
  t317 = extract<55:48>(v2057)
  t318 = extract<47:40>(v2057)
  t319 = extract<39:32>(v2057)
  t320 = extract<31:24>(v2057)
  t321 = extract<23:16>(v2057)
  t322 = extract<15:8>(v2057)
  t323 = extract<63:56>(v2403)
  t324 = extract<55:48>(v2403)
  t325 = extract<47:40>(v2403)
  t326 = extract<39:32>(v2403)
  t327 = extract<31:24>(v2403)
  t328 = extract<23:16>(v2403)
  t329 = extract<15:8>(v2403)
  t330 = extract<63:56>(v2059)
  t331 = extract<55:48>(v2059)
  t332 = extract<47:40>(v2059)
  t333 = extract<39:32>(v2059)
  t334 = extract<31:24>(v2059)
  t335 = extract<23:16>(v2059)
  t336 = extract<15:8>(v2059)
  t337 = extract<63:56>(v2049)
  t338 = extract<55:48>(v2049)
  t339 = extract<47:40>(v2049)
  t340 = extract<39:32>(v2049)
  t341 = extract<31:24>(v2049)
  t342 = extract<23:16>(v2049)
  t343 = extract<15:8>(v2049)
  t344 = extract<63:56>(v2805)
  t345 = extract<55:48>(v2805)
  t346 = extract<47:40>(v2805)
  t347 = extract<39:32>(v2805)
  t348 = extract<31:24>(v2805)
  t349 = extract<23:16>(v2805)
  t350 = extract<15:8>(v2805)
  t351 = extract<63:56>(v2818)
  t352 = extract<55:48>(v2818)
  t353 = extract<47:40>(v2818)
  t354 = extract<39:32>(v2818)
  t355 = extract<31:24>(v2818)
  t356 = extract<23:16>(v2818)
  t357 = extract<15:8>(v2818)
  t358 = extract<63:56>(v2975)
  t359 = extract<55:48>(v2975)
  t360 = extract<47:40>(v2975)
  t361 = extract<39:32>(v2975)
  t362 = extract<31:24>(v2975)
  t363 = extract<23:16>(v2975)
  t364 = extract<15:8>(v2975)
  t365 = extract<63:56>(v2988)
  t366 = extract<55:48>(v2988)
  t367 = extract<47:40>(v2988)
  t368 = extract<39:32>(v2988)
  t369 = extract<31:24>(v2988)
  t370 = extract<23:16>(v2988)
  t371 = extract<15:8>(v2988)
  t372 = extract<63:56>(v3003)
  t373 = extract<55:48>(v3003)
  t374 = extract<47:40>(v3003)
  t375 = extract<39:32>(v3003)
  t376 = extract<31:24>(v3003)
  t377 = extract<23:16>(v3003)
  t378 = extract<15:8>(v3003)
  t379 = extract<63:56>(v3029)
  t380 = extract<55:48>(v3029)
  t381 = extract<47:40>(v3029)
  t382 = extract<39:32>(v3029)
  t383 = extract<31:24>(v3029)
  t384 = extract<23:16>(v3029)
  t385 = extract<15:8>(v3029)
  t386 = extract<63:56>(v3055)
  t387 = extract<55:48>(v3055)
  t388 = extract<47:40>(v3055)
  t389 = extract<39:32>(v3055)
  t390 = extract<31:24>(v3055)
  t391 = extract<23:16>(v3055)
  t392 = extract<15:8>(v3055)
  t393 = extract<63:56>(v3068)
  t394 = extract<55:48>(v3068)
  t395 = extract<47:40>(v3068)
  t396 = extract<39:32>(v3068)
  t397 = extract<31:24>(v3068)
  t398 = extract<23:16>(v3068)
  t399 = extract<15:8>(v3068)
  t400 = extract<63:56>(v3081)
  t401 = extract<55:48>(v3081)
  t402 = extract<47:40>(v3081)
  t403 = extract<39:32>(v3081)
  t404 = extract<31:24>(v3081)
  t405 = extract<23:16>(v3081)
  t406 = extract<15:8>(v3081)
  t407 = extract<63:56>(v4350)
  t408 = extract<55:48>(v4350)
  t409 = extract<47:40>(v4350)
  t410 = extract<39:32>(v4350)
  t411 = extract<31:24>(v4350)
  t412 = extract<23:16>(v4350)
  t413 = extract<15:8>(v4350)
  t414 = (v4445 - v4452)
  t415 = (extract<31:0>(v4464) & extract<31:0>(v4392))
  t416 = extract<63:56>(v4467)
  t417 = extract<55:48>(v4467)
  t418 = extract<47:40>(v4467)
  t419 = extract<39:32>(v4467)
  t420 = extract<31:24>(v4466)
  t421 = extract<23:16>(v4466)
  t422 = extract<15:8>(v4466)
  t423 = (extract<31:0>(v5555) & 0x1)
  t424 = extract<63:56>(v5598)
  t425 = extract<55:48>(v5598)
  t426 = extract<47:40>(v5598)
  t427 = extract<39:32>(v5598)
  t428 = extract<31:24>(v5597)
  t429 = extract<23:16>(v5597)
  t430 = extract<15:8>(v5597)
  t431 = extract<63:56>(v5627)
  t432 = extract<55:48>(v5627)
  t433 = extract<47:40>(v5627)
  t434 = extract<39:32>(v5627)
  t435 = extract<31:24>(v5627)
  t436 = extract<23:16>(v5627)
  t437 = extract<15:8>(v5627)
  t438 = extract<63:56>(v5688)
  t439 = extract<55:48>(v5688)
  t440 = extract<47:40>(v5688)
  t441 = extract<39:32>(v5688)
  t442 = extract<31:24>(v5688)
  t443 = extract<23:16>(v5688)
  t444 = extract<15:8>(v5688)
  t445 = extract<63:56>(v6206)
  t446 = extract<55:48>(v6206)
  t447 = extract<47:40>(v6206)
  t448 = extract<39:32>(v6206)
  t449 = extract<31:24>(v6206)
  t450 = extract<23:16>(v6206)
  t451 = extract<15:8>(v6206)
  t452 = extract<63:56>(v6971)
  t453 = extract<55:48>(v6971)
  t454 = extract<47:40>(v6971)
  t455 = extract<39:32>(v6971)
  t456 = extract<31:24>(v6971)
  t457 = extract<23:16>(v6971)
  t458 = extract<15:8>(v6971)
  t459 = extract<63:56>(v6515)
  t460 = extract<55:48>(v6515)
  t461 = extract<47:40>(v6515)
  t462 = extract<39:32>(v6515)
  t463 = extract<31:24>(v6515)
  t464 = extract<23:16>(v6515)
  t465 = extract<15:8>(v6515)
  t466 = extract<63:56>(v6645)
  t467 = extract<55:48>(v6645)
  t468 = extract<47:40>(v6645)
  t469 = extract<39:32>(v6645)
  t470 = extract<31:24>(v6645)
  t471 = extract<23:16>(v6645)
  t472 = extract<15:8>(v6645)
  t473 = extract<63:56>(v6728)
  t474 = extract<55:48>(v6728)
  t475 = extract<47:40>(v6728)
  t476 = extract<39:32>(v6728)
  t477 = extract<31:24>(v6728)
  t478 = extract<23:16>(v6728)
  t479 = extract<15:8>(v6728)
  t480 = extract<63:56>(v7105)
  t481 = extract<55:48>(v7105)
  t482 = extract<47:40>(v7105)
  t483 = extract<39:32>(v7105)
  t484 = extract<31:24>(v7105)
  t485 = extract<23:16>(v7105)
  t486 = extract<15:8>(v7105)
  t487 = extract<63:56>(v7215)
  t488 = extract<55:48>(v7215)
  t489 = extract<47:40>(v7215)
  t490 = extract<39:32>(v7215)
  t491 = extract<31:24>(v7215)
  t492 = extract<23:16>(v7215)
  t493 = extract<15:8>(v7215)
  t494 = extract<63:56>(v7250)
  t495 = extract<55:48>(v7250)
  t496 = extract<47:40>(v7250)
  t497 = extract<39:32>(v7250)
  t498 = extract<31:24>(v7250)
  t499 = extract<23:16>(v7250)
  t500 = extract<15:8>(v7250)
  t501 = extract<63:56>(v7398)
  t502 = extract<55:48>(v7398)
  t503 = extract<47:40>(v7398)
  t504 = extract<39:32>(v7398)
  t505 = extract<31:24>(v7398)
  t506 = extract<23:16>(v7398)
  t507 = extract<15:8>(v7398)
  t508 = extract<63:56>(v7475)
  t509 = extract<55:48>(v7475)
  t510 = extract<47:40>(v7475)
  t511 = extract<39:32>(v7475)
  t512 = extract<31:24>(v7475)
  t513 = extract<23:16>(v7475)
  t514 = extract<15:8>(v7475)
  t515 = extract<63:56>(v7528)
  t516 = extract<55:48>(v7528)
  t517 = extract<47:40>(v7528)
  t518 = extract<39:32>(v7528)
  t519 = extract<31:24>(v7528)
  t520 = extract<23:16>(v7528)
  t521 = extract<15:8>(v7528)
  t522 = extract<63:56>(v7709)
  t523 = extract<55:48>(v7709)
  t524 = extract<47:40>(v7709)
  t525 = extract<39:32>(v7709)
  t526 = extract<31:24>(v7709)
  t527 = extract<23:16>(v7709)
  t528 = extract<15:8>(v7709)
  t529 = extract<63:56>(v7903)
  t530 = extract<55:48>(v7903)
  t531 = extract<47:40>(v7903)
  t532 = extract<39:32>(v7903)
  t533 = extract<31:24>(v7903)
  t534 = extract<23:16>(v7903)
  t535 = extract<15:8>(v7903)
  t536 = extract<63:56>(v8006)
  t537 = extract<55:48>(v8006)
  t538 = extract<47:40>(v8006)
  t539 = extract<39:32>(v8006)
  t540 = extract<31:24>(v8006)
  t541 = extract<23:16>(v8006)
  t542 = extract<15:8>(v8006)
  t543 = extract<63:56>(v8048)
  t544 = extract<55:48>(v8048)
  t545 = extract<47:40>(v8048)
  t546 = extract<39:32>(v8048)
  t547 = extract<31:24>(v8048)
  t548 = extract<23:16>(v8048)
  t549 = extract<15:8>(v8048)
  t550 = extract<7:0>(v8295)
  t551 = (0x2 * extract<7:0>(v8295))
  t552 = (0x3 * extract<7:0>(v8295))
  t553 = (0x4 * extract<7:0>(v8295))
  t554 = (0x5 * extract<7:0>(v8295))
  t555 = (0x6 * extract<7:0>(v8295))
  t556 = (0x7 * extract<7:0>(v8295))
  t557 = (0x8 * extract<7:0>(v8295))
  t558 = (0x9 * extract<7:0>(v8295))
  t559 = (0xa * extract<7:0>(v8295))
  t560 = (0xb * extract<7:0>(v8295))
  t561 = (0xc * extract<7:0>(v8295))
  t562 = (0xd * extract<7:0>(v8295))
  t563 = (0xe * extract<7:0>(v8295))
  t564 = (0xf * extract<7:0>(v8295))
  t565 = (0x10 * extract<7:0>(v8295))
  t566 = (0x11 * extract<7:0>(v8295))
  t567 = (0x12 * extract<7:0>(v8295))
  t568 = (0x13 * extract<7:0>(v8295))
  t569 = (0x14 * extract<7:0>(v8295))
  t570 = (0x15 * extract<7:0>(v8295))
  t571 = (0x16 * extract<7:0>(v8295))
  t572 = (0x17 * extract<7:0>(v8295))
  t573 = (0x18 * extract<7:0>(v8295))
  t574 = (0x19 * extract<7:0>(v8295))
  t575 = (0x1a * extract<7:0>(v8295))
  t576 = (0x1b * extract<7:0>(v8295))
  t577 = (0x1c * extract<7:0>(v8295))
  t578 = (0x1d * extract<7:0>(v8295))
  t579 = (0x1e * extract<7:0>(v8295))
  t580 = (0x1f * extract<7:0>(v8295))
  t581 = (0x20 * extract<7:0>(v8295))
  t582 = (0x21 * extract<7:0>(v8295))
  t583 = (0x22 * extract<7:0>(v8295))
  t584 = (0x23 * extract<7:0>(v8295))
  t585 = (0x24 * extract<7:0>(v8295))
  t586 = (0x25 * extract<7:0>(v8295))
  t587 = (0x26 * extract<7:0>(v8295))
  t588 = (0x27 * extract<7:0>(v8295))
  t589 = (0x28 * extract<7:0>(v8295))
  t590 = (0x29 * extract<7:0>(v8295))
  t591 = (0x2a * extract<7:0>(v8295))
  t592 = (0x2b * extract<7:0>(v8295))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424b236a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428717c3: mov rbp, rsp
    rbp = v2770;

    // 0x1428717cd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1428717d8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1428717e4: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1428717f0: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1428717fc: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x142871827: mov r8, rdx
    r8 = v2877;

    // 0x14287187f: mov rdi, r8
    rdi = v2879;

    // 0x142871882: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14287188b: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142871897: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x14287189f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1428718ae: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1428718bd: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1428718db: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1428718ea: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1428718f9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142871923: mov r11, r8
    r11 = v3107;

    // 0x142871933: mov r15, rax
    r15 = v3094;

    // 0x142871936: xor r15, r14
    r15 = v3125;

    // 0x14287193d: mov rcx, r15
    rcx = v3136;

    // 0x142871944: mov rbx, r15
    rbx = v3136;

    // 0x14287196c: mov r15, rax
    r15 = v3094;

    // 0x14287196f: xor r15, r14
    r15 = v3186;

    // 0x142871976: mov rcx, r15
    rcx = v3197;

    // 0x14287197d: mov r11, r15
    r11 = v3197;

    // 0x14287199b: mov r15, rax
    r15 = v3094;

    // 0x14287199e: xor r15, r14
    r15 = v3244;

    // 0x1428719a5: mov rcx, r15
    rcx = v3255;

    // 0x1428719b3: mov r12, r15
    r12 = v3255;

    // 0x1428719ee: mov r15, rax
    r15 = v3094;

    // 0x1428719f1: xor r15, r14
    r15 = v3338;

    // 0x1428719f8: mov rcx, r15
    rcx = v3349;

    // 0x1428719ff: mov r12, r15
    r12 = v3349;

    // 0x142871a28: mov rcx, r13
    rcx = v3001;

    // 0x142871a45: mov r11, rax
    r11 = v3094;

    // 0x142871a4c: mov r14, rax
    r14 = v3094;

    // 0x142871a57: mov r12, rax
    r12 = v3094;

    // 0x142871a8c: mov r14, r12
    r14 = v3480;

    // 0x142871acd: mov r15, rax
    r15 = v3652;

    // 0x142871ad0: add r11, rdx
    r11 = v3609;

    // 0x142871ad3: mov r13, rdi
    r13 = v2973;

    // 0x142871ada: mov r10, qword ptr [rbp - 0x88]
    r10 = v3068;

    // 0x142871ae8: sub r10, rdi
    r10 = t1;

    // 0x142871b13: mov rax, rsi
    rax = v2844;

    // 0x142871b39: imul r10, rdx
    r10 = v3678;

    // 0x142871b3d: mov r12, rdx
    r12 = v3735;

    // 0x142871b44: sub rbx, r10
    rbx = t2;

    // 0x142871b51: add rcx, rbx
    rcx = t3;

    // 0x142871b5c: add rcx, r14
    rcx = v3799;

    // 0x142871b72: add r10, rdi
    r10 = t4;

    // 0x142871b75: mov r9, rdi
    r9 = v3676;

    // 0x142871b8d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2892;

    // 0x142871bae: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2831;

    // 0x142871bd3: imul rsi, r12
    rsi = v3893;

    // 0x142871bf5: add rsi, r10
    rsi = v3989;

    // 0x142871bf8: mov r14, rsi
    r14 = v4001;

    // 0x142871c08: mov r12, rax
    r12 = v3733;

    // 0x142871c0f: sub rdi, r11
    rdi = v4022;

    // 0x142871c12: mov rax, r11
    rax = v3870;

    // 0x142871c26: mov r9, qword ptr [rbp - 0x30]
    r9 = v2988;

    // 0x142871c2a: mov r10, r9
    r10 = v4053;

    // 0x142871c2d: xor r10, r8
    r10 = t5;

    // 0x142871c30: imul r10, r8
    r10 = t6;

    // 0x142871c34: mov rcx, r10
    rcx = v4064;

    // 0x142871c37: shr rcx, 0x3c
    rcx = t7;

    // 0x142871c3b: mov rsi, r10
    rsi = v4064;

    // 0x142871c3e: shr rsi, 0x20
    rsi = t8;

    // 0x142871c42: shr rsi, cl
    rsi = t9;

    // 0x142871c52: xor rsi, r10
    rsi = t10;

    // 0x142871c55: imul rsi, r8
    rsi = t11;

    // 0x142871c63: mov r8, r9
    r8 = v4053;

    // 0x142871c66: xor r8, rdi
    r8 = t12;

    // 0x142871c69: imul r8, rdi
    r8 = t13;

    // 0x142871c6d: mov rcx, r8
    rcx = v4125;

    // 0x142871c70: shr rcx, 0x3c
    rcx = t14;

    // 0x142871c74: mov r10, r8
    r10 = v4125;

    // 0x142871c77: shr r10, 0x20
    r10 = t15;

    // 0x142871c7b: shr r10, cl
    r10 = t16;

    // 0x142871c7e: xor r10, r8
    r10 = t17;

    // 0x142871c81: mov rbx, r10
    rbx = v4154;

    // 0x142871c8e: mov r11, r9
    r11 = v4053;

    // 0x142871c91: xor r11, r10
    r11 = t18;

    // 0x142871c94: imul r11, r10
    r11 = t19;

    // 0x142871c98: mov rcx, r11
    rcx = v4174;

    // 0x142871c9b: shr rcx, 0x3c
    rcx = t20;

    // 0x142871c9f: mov r8, r11
    r8 = v4174;

    // 0x142871ca2: shr r8, 0x20
    r8 = t21;

    // 0x142871ca6: shr r8, cl
    r8 = t22;

    // 0x142871ca9: imul rbx, rdi
    rbx = t23;

    // 0x142871cad: xor r8, r11
    r8 = t24;

    // 0x142871cb0: imul r8, r10
    r8 = t25;

    // 0x142871cb4: xor r8, rsi
    r8 = t26;

    // 0x142871cc1: mov r10, r9
    r10 = v4053;

    // 0x142871cc4: xor r10, rdi
    r10 = t27;

    // 0x142871cc7: imul r10, rdi
    r10 = t28;

    // 0x142871ccb: mov rcx, r10
    rcx = v4236;

    // 0x142871cce: shr rcx, 0x3c
    rcx = t29;

    // 0x142871cd2: mov r11, r10
    r11 = v4236;

    // 0x142871cd5: shr r11, 0x20
    r11 = t30;

    // 0x142871cd9: shr r11, cl
    r11 = t31;

    // 0x142871ce6: xor rcx, r8
    rcx = t32;

    // 0x142871ce9: xor r11, r10
    r11 = t33;

    // 0x142871cec: imul r11, rdi
    r11 = t34;

    // 0x142871cf0: xor r11, rsi
    r11 = t35;

    // 0x142871cfd: xor r8, r11
    r8 = t36;

    // 0x142871d13: add r15, rax
    r15 = v4038;

    // 0x142871d1d: xor rbx, rsi
    rbx = t37;

    // 0x142871d31: add rdi, rbx
    rdi = t38;

    // 0x142871d36: or r8, rcx
    r8 = t39;

    // 0x142871d39: sete bl
    rbx = t40;

    // 0x142871d46: mov r10, r9
    r10 = v4053;

    // 0x142871d49: xor r10, r8
    r10 = t41;

    // 0x142871d4c: imul r10, r8
    r10 = t42;

    // 0x142871d50: mov rcx, r10
    rcx = v4405;

    // 0x142871d53: shr rcx, 0x3c
    rcx = t43;

    // 0x142871d57: mov r11, r10
    r11 = v4405;

    // 0x142871d5a: shr r11, 0x20
    r11 = t44;

    // 0x142871d5e: shr r11, cl
    r11 = t45;

    // 0x142871d61: xor r11, r10
    r11 = t46;

    // 0x142871d64: imul r11, r8
    r11 = t47;

    // 0x142871d68: xor r11, rsi
    r11 = t48;

    // 0x142871d7d: sete al
    rax = t49;

    // 0x142871d80: and eax, ebx
    rax = t50;

    // 0x142871da4: imul rdi, rax
    rdi = t51;

    // 0x142871dad: mov r8, qword ptr [rbp - 0x58]
    r8 = v2956;

    // 0x142871dbd: mov r14, r8
    r14 = v4514;

    // 0x142871dc0: mov r9, r8
    r9 = v4514;

    // 0x142871dcd: mov r8, rcx
    r8 = v4504;

    // 0x142871dec: mov r11, r9
    r11 = v4536;

    // 0x142871e39: mov rsi, rax
    rsi = v4712;

    // 0x142871e43: mov rcx, rsi
    rcx = v4730;

    // 0x142871e4a: mov r9, rsi
    r9 = v4730;

    // 0x142871e61: mov r11, rax
    r11 = v4712;

    // 0x142871e6b: mov rcx, r11
    rcx = v4777;

    // 0x142871e72: mov rsi, r11
    rsi = v4777;

    // 0x142871e87: mov rcx, r9
    rcx = v4806;

    // 0x142871e94: sub rcx, rdi
    rcx = t52;

    // 0x142871ea1: add r14, rcx
    r14 = t53;

    // 0x142871eae: mov r10, rax
    r10 = v4712;

    // 0x142871eb8: mov rcx, r10
    rcx = v4870;

    // 0x142871ebf: mov r11, r10
    r11 = v4870;

    // 0x142871ef6: mov r11, rax
    r11 = v4712;

    // 0x142871f00: mov rcx, r11
    rcx = v4957;

    // 0x142871f07: mov rbx, r11
    rbx = v4957;

    // 0x142871f4f: mov rcx, rax
    rcx = v5058;

    // 0x142871f56: mov r10, rax
    r10 = v5058;

    // 0x142871f8d: mov r9, rax
    r9 = v5139;

    // 0x142871f9e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2975;

    // 0x142871fa2: mov r8, rbx
    r8 = v5161;

    // 0x142871fa5: xor r8, rsi
    r8 = t54;

    // 0x142871fa8: imul r8, rsi
    r8 = t55;

    // 0x142871fac: mov rcx, r8
    rcx = v5172;

    // 0x142871faf: shr rcx, 0x3c
    rcx = t56;

    // 0x142871fb3: mov rax, r8
    rax = v5172;

    // 0x142871fb6: shr rax, 0x20
    rax = t57;

    // 0x142871fba: shr rax, cl
    rax = t58;

    // 0x142871fc1: add r14, rdi
    r14 = v4508;

    // 0x142871fc4: xor rax, r8
    rax = t59;

    // 0x142871fc7: imul rax, rsi
    rax = t60;

    // 0x142871fd5: mov rdi, rbx
    rdi = v5161;

    // 0x142871fd8: xor rdi, rsi
    rdi = t61;

    // 0x142871fdb: imul rdi, rsi
    rdi = t62;

    // 0x142871fdf: mov rcx, rdi
    rcx = v5235;

    // 0x142871fe2: shr rcx, 0x3c
    rcx = t63;

    // 0x142871fe6: mov r10, rdi
    r10 = v5235;

    // 0x142871fe9: shr r10, 0x20
    r10 = t64;

    // 0x142871fed: shr r10, cl
    r10 = t65;

    // 0x142871ff0: xor r10, rdi
    r10 = t66;

    // 0x142871ff3: imul r10, rsi
    r10 = t67;

    // 0x142871ffe: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3735;

    // 0x142872012: sub r8, r14
    r8 = t68;

    // 0x142872015: imul r8, rcx
    r8 = v5310;

    // 0x142872019: xor r10, rax
    r10 = t69;

    // 0x142872028: xor rsi, r10
    rsi = t70;

    // 0x14287202b: setne cl
    rcx = t71;

    // 0x14287203f: mov r10, rbx
    r10 = v5161;

    // 0x142872042: xor r10, rdi
    r10 = t72;

    // 0x142872045: imul r10, rdi
    r10 = t73;

    // 0x142872049: mov rcx, r10
    rcx = v5369;

    // 0x14287204c: shr rcx, 0x3c
    rcx = t74;

    // 0x142872050: mov r11, r10
    r11 = v5369;

    // 0x142872053: shr r11, 0x20
    r11 = t75;

    // 0x142872057: shr r11, cl
    r11 = t76;

    // 0x14287205a: xor r11, r10
    r11 = t77;

    // 0x14287205d: imul r11, rdi
    r11 = t78;

    // 0x142872061: xor r11, rax
    r11 = t79;

    // 0x142872070: xor rdi, r11
    rdi = t80;

    // 0x142872073: setne cl
    rcx = t81;

    // 0x142872087: mov r11, rbx
    r11 = v5161;

    // 0x14287208a: xor r11, r10
    r11 = t82;

    // 0x14287208d: imul r11, r10
    r11 = t83;

    // 0x142872091: mov rcx, r11
    rcx = v5456;

    // 0x142872094: shr rcx, 0x3c
    rcx = t84;

    // 0x142872098: mov r15, r11
    r15 = v5456;

    // 0x14287209b: shr r15, 0x20
    r15 = t85;

    // 0x14287209f: shr r15, cl
    r15 = t86;

    // 0x1428720a2: xor r15, r11
    r15 = t87;

    // 0x1428720a5: imul r15, r10
    r15 = t88;

    // 0x1428720a9: xor r15, rax
    r15 = t89;

    // 0x1428720b9: xor rcx, r15
    rcx = t90;

    // 0x1428720bc: setne r9b
    r9 = t91;

    // 0x1428720c7: or rdi, rsi
    rdi = t92;

    // 0x1428720cc: or rdi, rcx
    rdi = t93;

    // 0x1428720cf: sete sil
    rsi = t94;

    // 0x1428720d3: mov r9, rsi
    r9 = v5553;

    // 0x1428720e0: mov rdi, rbx
    rdi = v5161;

    // 0x1428720e3: xor rdi, rsi
    rdi = t95;

    // 0x1428720e6: imul rdi, rsi
    rdi = t96;

    // 0x1428720ea: mov rcx, rdi
    rcx = v5568;

    // 0x1428720ed: shr rcx, 0x3c
    rcx = t97;

    // 0x1428720f1: mov r10, rdi
    r10 = v5568;

    // 0x1428720f4: shr r10, 0x20
    r10 = t98;

    // 0x1428720f8: shr r10, cl
    r10 = t99;

    // 0x1428720fb: and r9d, edx
    r9 = t100;

    // 0x142872102: xor r10, rdi
    r10 = t101;

    // 0x142872105: imul r10, rsi
    r10 = t102;

    // 0x142872109: xor r10, rax
    r10 = t103;

    // 0x142872113: mov rax, r10
    rax = v5627;

    // 0x142872116: sub rax, r14
    rax = t104;

    // 0x142872119: sub rax, r8
    rax = t105;

    // 0x142872126: add rdi, rax
    rdi = t106;

    // 0x142872129: imul rdi, r9
    rdi = t107;

    // 0x14287212d: mov r11, qword ptr [rbp - 0x18]
    r11 = v3668;

    // 0x142872137: lea rax, [r8 + rdi]
    rax = t108;

    // 0x14287213f: add rax, r14
    rax = t109;

    // 0x14287214c: sub rsi, rax
    rsi = t110;

    // 0x14287215a: add rax, rsi
    rax = v5701;

    // 0x142872167: mov r15, rbx
    r15 = v5161;

    // 0x14287216a: xor r15, r10
    r15 = t111;

    // 0x14287216d: imul r15, r10
    r15 = t112;

    // 0x142872171: mov rcx, r15
    rcx = v5755;

    // 0x142872174: shr rcx, 0x3c
    rcx = t113;

    // 0x142872178: mov r12, r15
    r12 = v5755;

    // 0x14287217b: shr r12, 0x20
    r12 = t114;

    // 0x14287217f: shr r12, cl
    r12 = t115;

    // 0x14287218c: sub rdx, rax
    rdx = t116;

    // 0x14287218f: xor r12, r15
    r12 = t117;

    // 0x142872192: imul r12, r10
    r12 = t118;

    // 0x1428721a0: mov r15, rbx
    r15 = v5161;

    // 0x1428721a3: xor r15, r10
    r15 = t119;

    // 0x1428721a6: imul r15, r10
    r15 = t120;

    // 0x1428721aa: mov rcx, r15
    rcx = v5816;

    // 0x1428721ad: shr rcx, 0x3c
    rcx = t121;

    // 0x1428721b1: mov rax, r15
    rax = v5816;

    // 0x1428721b4: shr rax, 0x20
    rax = t122;

    // 0x1428721b8: shr rax, cl
    rax = t123;

    // 0x1428721bb: xor rax, r15
    rax = t124;

    // 0x1428721be: imul rax, r10
    rax = t125;

    // 0x1428721c2: xor r12, rax
    r12 = t126;

    // 0x1428721cf: mov r15, rbx
    r15 = v5161;

    // 0x1428721d2: xor r15, r10
    r15 = t127;

    // 0x1428721d5: imul r15, r10
    r15 = t128;

    // 0x1428721d9: mov rcx, r15
    rcx = v5874;

    // 0x1428721dc: shr rcx, 0x3c
    rcx = t129;

    // 0x1428721e0: mov r13, r15
    r13 = v5874;

    // 0x1428721e3: shr r13, 0x20
    r13 = t130;

    // 0x1428721e7: shr r13, cl
    r13 = t131;

    // 0x1428721f4: xor rcx, r12
    rcx = t132;

    // 0x1428721f7: xor r13, r15
    r13 = t133;

    // 0x1428721fa: imul r13, r10
    r13 = t134;

    // 0x1428721fe: xor r13, rax
    r13 = t135;

    // 0x14287220b: xor r10, r13
    r10 = t136;

    // 0x14287220e: or r10, rcx
    r10 = t137;

    // 0x14287221b: mov r12, rbx
    r12 = v5161;

    // 0x14287221e: xor r12, r15
    r12 = t138;

    // 0x142872221: imul r12, r15
    r12 = t139;

    // 0x142872225: mov rcx, r12
    rcx = v5957;

    // 0x142872228: shr rcx, 0x3c
    rcx = t140;

    // 0x14287222c: mov r13, r12
    r13 = v5957;

    // 0x14287222f: shr r13, 0x20
    r13 = t141;

    // 0x142872233: shr r13, cl
    r13 = t142;

    // 0x142872236: xor r13, r12
    r13 = t143;

    // 0x142872239: imul r13, r15
    r13 = t144;

    // 0x14287223d: xor r13, rax
    r13 = t145;

    // 0x14287224a: xor rcx, r13
    rcx = t146;

    // 0x14287224d: mov r9, qword ptr [rbp - 0x50]
    r9 = v3658;

    // 0x14287225f: mov r13, r9
    r13 = v6024;

    // 0x142872262: or rcx, r10
    rcx = t147;

    // 0x14287226a: sete cl
    rcx = t148;

    // 0x142872270: mov r11, rcx
    r11 = v6043;

    // 0x14287227d: mov r9, rbx
    r9 = v5161;

    // 0x142872280: xor r9, r10
    r9 = t149;

    // 0x142872283: imul r9, r10
    r9 = t150;

    // 0x142872287: mov rcx, r9
    rcx = v6063;

    // 0x14287228a: shr rcx, 0x3c
    rcx = t151;

    // 0x14287228e: mov r15, r9
    r15 = v6063;

    // 0x142872291: shr r15, 0x20
    r15 = t152;

    // 0x142872295: shr r15, cl
    r15 = t153;

    // 0x142872298: xor r15, r9
    r15 = t154;

    // 0x14287229b: imul r15, r10
    r15 = t155;

    // 0x14287229f: xor r15, rax
    r15 = t156;

    // 0x1428722a2: sub r15, r14
    r15 = t157;

    // 0x1428722a5: sub r15, r8
    r15 = t158;

    // 0x1428722a8: sub r15, rdi
    r15 = t159;

    // 0x1428722ab: sub r15, rsi
    r15 = v6126;

    // 0x1428722ae: sub r15, rdx
    r15 = v6134;

    // 0x1428722bb: add rax, r15
    rax = t160;

    // 0x1428722be: add r14, qword ptr [rbp - 0x90]
    r14 = t161;

    // 0x1428722c5: add r14, qword ptr [rbp - 0x38]
    r14 = t162;

    // 0x1428722c9: add r14, rsi
    r14 = v6168;

    // 0x1428722cc: add r14, rdx
    r14 = v6176;

    // 0x1428722d9: add rcx, r14
    rcx = t163;

    // 0x1428722e0: add rcx, rax
    rcx = v6194;

    // 0x1428722f1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4020;

    // 0x142872302: mov r8, rax
    r8 = v6236;

    // 0x142872305: mov rbx, rax
    rbx = v6236;

    // 0x14287230b: mov r14, qword ptr [rbp - 0x78]
    r14 = v5139;

    // 0x14287230f: or r14, qword ptr [rbp - 0x10]
    r14 = v4467;

    // 0x142872313: mov r9, qword ptr [rbp - 0x118]
    r9 = v2805;

    // 0x14287231a: lea r12, [r8 + r9]
    r12 = t164;

    // 0x14287231e: imul r12, r14
    r12 = t165;

    // 0x142872322: mov r10, qword ptr [rbp - 0x20]
    r10 = v5598;

    // 0x142872326: mov rax, r10
    rax = v6267;

    // 0x142872329: or rax, qword ptr [rbp - 0x70]
    rax = t166;

    // 0x14287232d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2988;

    // 0x142872331: add rdi, r8
    rdi = t167;

    // 0x142872338: sub rdi, r12
    rdi = t168;

    // 0x14287233b: imul rdi, rax
    rdi = t169;

    // 0x14287234c: mov r15, rax
    r15 = v6313;

    // 0x142872365: mov rax, qword ptr [rbp - 0x48]
    rax = v3843;

    // 0x14287236c: mov rcx, rdx
    rcx = v6334;

    // 0x14287236f: sub rcx, r12
    rcx = t170;

    // 0x142872372: add rcx, rax
    rcx = v6381;

    // 0x14287237f: imul rax, r9
    rax = t171;

    // 0x142872383: sub rcx, rdi
    rcx = t172;

    // 0x142872386: add rax, r8
    rax = t173;

    // 0x142872389: sub rax, r12
    rax = t174;

    // 0x14287238c: sub rax, rdi
    rax = t175;

    // 0x14287238f: add r12, r15
    r12 = t176;

    // 0x142872392: add r12, rdi
    r12 = t177;

    // 0x142872395: add rcx, rbx
    rcx = t178;

    // 0x142872398: mov rdx, rcx
    rdx = v6451;

    // 0x14287239b: mov r9, qword ptr [rbp - 0x28]
    r9 = v5719;

    // 0x1428723a3: sub rax, rdx
    rax = v6427;

    // 0x1428723a6: sub rcx, rdx
    rcx = v6451;

    // 0x1428723a9: add r12, rdx
    r12 = v6443;

    // 0x1428723b0: sub rcx, rax
    rcx = v6475;

    // 0x1428723b3: add r12, rax
    r12 = v6483;

    // 0x1428723ba: add r12, rcx
    r12 = v6503;

    // 0x1428723bd: mov rcx, r10
    rcx = v6267;

    // 0x1428723c0: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2818;

    // 0x1428723c7: imul rcx, rdx
    rcx = t179;

    // 0x1428723d5: imul rax, rcx
    rax = t180;

    // 0x1428723d9: add rax, rdx
    rax = t181;

    // 0x1428723dc: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2956;

    // 0x1428723e0: sub rdi, rdx
    rdi = t182;

    // 0x1428723ed: imul rdx, rcx
    rdx = t183;

    // 0x1428723f1: add rdi, rdx
    rdi = t184;

    // 0x1428723f4: mov rcx, rdi
    rcx = v6561;

    // 0x1428723fb: add rax, rcx
    rax = v6537;

    // 0x1428723fe: sub rdx, rcx
    rdx = v6557;

    // 0x142872401: sub rdi, rcx
    rdi = v6561;

    // 0x14287240f: add rax, rdx
    rax = v6575;

    // 0x142872412: sub rdi, rdx
    rdi = v6591;

    // 0x14287241d: add rdi, rax
    rdi = v6614;

    // 0x142872420: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2988;

    // 0x142872424: imul r10, rdx
    r10 = t185;

    // 0x142872432: imul rcx, r10
    rcx = t186;

    // 0x142872436: add rcx, rdx
    rcx = t187;

    // 0x142872439: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3094;

    // 0x142872440: sub rsi, rdx
    rsi = t188;

    // 0x14287244d: imul r8, r10
    r8 = t189;

    // 0x142872451: add r8, rsi
    r8 = t190;

    // 0x142872454: or r13, r11
    r13 = v6050;

    // 0x14287245b: mov r11, r13
    r11 = v6697;

    // 0x14287245e: or r11, r9
    r11 = v6461;

    // 0x142872465: add r8, rcx
    r8 = v6665;

    // 0x142872468: mov r9, qword ptr [rbp - 0x48]
    r9 = v3843;

    // 0x142872476: mov r15, r9
    r15 = v6736;

    // 0x1428724a1: mov rax, qword ptr [rbp - 0xe0]
    rax = v3960;

    // 0x1428724a8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4312;

    // 0x1428724af: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4331;

    // 0x1428724dd: or r9, rsi
    r9 = v6875;

    // 0x14287250c: mov r15, qword ptr [rbp - 0x128]
    r15 = v2673;

    // 0x142872513: mov rax, qword ptr [rbp - 0x40]
    rax = v6206;

    // 0x142872522: seta al
    rax = t191;

    // 0x14287252c: or al, dl
    rax = t191;

    // 0x142872546: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3003;

    // 0x14287254d: sub rcx, rdx
    rcx = t192;

    // 0x142872550: add rcx, rax
    rcx = v7054;

    // 0x142872553: mov rax, qword ptr [rbp - 0x50]
    rax = v3658;

    // 0x14287255f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5719;

    // 0x142872565: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6050;

    // 0x14287256f: add rax, rdx
    rax = v7052;

    // 0x142872583: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3016;

    // 0x14287258e: mov r8, qword ptr [rbp - 0x38]
    r8 = v6242;

    // 0x142872592: add rcx, r8
    rcx = v7132;

    // 0x142872595: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5290;

    // 0x142872599: or r14, rsi
    r14 = t193;

    // 0x14287259c: mov rdx, r14
    rdx = v7144;

    // 0x14287259f: imul rdx, rcx
    rdx = t194;

    // 0x1428725a3: add rax, r8
    rax = v7132;

    // 0x1428725a6: sub rax, rdx
    rax = t195;

    // 0x1428725a9: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5598;

    // 0x1428725ad: imul rax, rbx
    rax = t196;

    // 0x1428725b1: sub rcx, rdx
    rcx = t197;

    // 0x1428725b4: sub rcx, rax
    rcx = t198;

    // 0x1428725b7: add rdx, qword ptr [rbp - 0x60]
    rdx = t199;

    // 0x1428725bb: add rdx, rax
    rdx = t200;

    // 0x1428725c2: add rdx, rcx
    rdx = v7203;

    // 0x1428725cc: mov rax, qword ptr [rbp - 0x158]
    rax = v3029;

    // 0x1428725d3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3830;

    // 0x1428725da: sub rcx, rax
    rcx = t201;

    // 0x1428725e1: add rcx, rax
    rcx = v7234;

    // 0x1428725eb: mov rax, qword ptr [rbp - 0xb8]
    rax = v5432;

    // 0x1428725f2: or rax, qword ptr [rbp - 0xc0]
    rax = t202;

    // 0x1428725f9: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5519;

    // 0x142872600: or rcx, rax
    rcx = t203;

    // 0x142872603: or rcx, qword ptr [rbp - 0x120]
    rcx = v7280;

    // 0x14287260a: or rcx, rdi
    rcx = v7287;

    // 0x14287260d: mov r8, rdi
    r8 = v7083;

    // 0x142872610: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6697;

    // 0x142872614: or rcx, rdx
    rcx = v7294;

    // 0x142872621: imul rax, rcx
    rax = t204;

    // 0x14287262f: add rcx, rax
    rcx = t205;

    // 0x14287264b: mov r9, qword ptr [rbp - 0x10]
    r9 = v4467;

    // 0x14287264f: imul rdi, r9
    rdi = t206;

    // 0x14287265d: add rax, rdi
    rax = t207;

    // 0x142872660: mov r11, qword ptr [rbp - 0x78]
    r11 = v5139;

    // 0x14287266c: sub rdi, rax
    rdi = v7347;

    // 0x142872679: add rax, rdi
    rax = t208;

    // 0x14287267c: mov rcx, rsi
    rcx = v7142;

    // 0x14287267f: imul rax, rsi
    rax = v7388;

    // 0x142872687: mov rax, r8
    rax = v7301;

    // 0x14287268a: or rcx, r8
    rcx = v7396;

    // 0x14287268d: or rcx, rbx
    rcx = t209;

    // 0x142872690: or rcx, rdx
    rcx = v7422;

    // 0x142872693: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3055;

    // 0x14287269a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2956;

    // 0x14287269e: sub rdx, rsi
    rdx = t210;

    // 0x1428726a1: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4933;

    // 0x1428726a8: or r8, rcx
    r8 = t211;

    // 0x1428726ab: or rcx, r9
    rcx = t212;

    // 0x1428726ae: or rcx, r11
    rcx = v7457;

    // 0x1428726b1: imul rcx, rdx
    rcx = t213;

    // 0x1428726b5: add rcx, rsi
    rcx = t214;

    // 0x1428726b8: mov r12, r15
    r12 = v6969;

    // 0x1428726c2: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5020;

    // 0x1428726d0: or r8, rcx
    r8 = t215;

    // 0x1428726dd: imul rcx, r8
    rcx = t216;

    // 0x1428726eb: add rdx, rcx
    rdx = t217;

    // 0x1428726ee: imul rdx, qword ptr [rbp - 0x88]
    rdx = t218;

    // 0x142872707: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3081;

    // 0x14287270e: imul rcx, rdx
    rcx = t219;

    // 0x142872712: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6242;

    // 0x142872716: add rdx, rsi
    rdx = t220;

    // 0x142872719: add rcx, rsi
    rcx = t221;

    // 0x14287271c: imul r14, rdx
    r14 = t222;

    // 0x142872720: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6334;

    // 0x142872727: sub rsi, r14
    rsi = t223;

    // 0x14287272a: add rsi, qword ptr [rbp - 0x138]
    rsi = v7575;

    // 0x142872731: sub rcx, r14
    rcx = t224;

    // 0x142872734: imul rcx, rbx
    rcx = t225;

    // 0x142872738: sub rsi, rcx
    rsi = t226;

    // 0x142872745: add rsi, r8
    rsi = t227;

    // 0x142872748: sub rdx, r14
    rdx = t228;

    // 0x14287274b: add r14, qword ptr [rbp - 0x60]
    r14 = t229;

    // 0x14287274f: sub rdx, rcx
    rdx = t230;

    // 0x142872752: add r14, rcx
    r14 = t231;

    // 0x142872755: mov rcx, rsi
    rcx = v7613;

    // 0x14287275c: sub rdx, rcx
    rdx = v7637;

    // 0x14287275f: sub rsi, rcx
    rsi = v7613;

    // 0x142872762: add r14, rcx
    r14 = v7645;

    // 0x142872765: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6030;

    // 0x142872770: sub rsi, rdx
    rsi = v7667;

    // 0x142872773: add r14, rdx
    r14 = v7675;

    // 0x14287277b: add r14, rsi
    r14 = v7697;

    // 0x142872793: mov r15, qword ptr [rbp - 0x168]
    r15 = v3432;

    // 0x14287279a: mov rdx, r15
    rdx = v7737;

    // 0x1428727a0: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2792;

    // 0x1428727b8: add r8, qword ptr [rbp - 0x140]
    r8 = t232;

    // 0x1428727bf: imul r8, qword ptr [rbp - 0x10]
    r8 = t233;

    // 0x1428727c4: sub rdx, r8
    rdx = t234;

    // 0x1428727d1: add r9, rdx
    r9 = t235;

    // 0x1428727d8: sub rdx, r9
    rdx = v7775;

    // 0x1428727e5: add r10, rdx
    r10 = t236;

    // 0x1428727e8: mov rax, qword ptr [rbp - 0x20]
    rax = v5598;

    // 0x1428727ec: imul r10, rax
    r10 = t237;

    // 0x1428727f0: sub rsi, r8
    rsi = t238;

    // 0x1428727f3: sub rsi, r9
    rsi = v7821;

    // 0x1428727f6: sub rsi, r10
    rsi = t239;

    // 0x142872803: add rdx, rsi
    rdx = t240;

    // 0x142872806: mov r14, qword ptr [rbp - 0x80]
    r14 = v3001;

    // 0x14287280d: add rcx, r8
    rcx = t241;

    // 0x142872810: add rcx, r9
    rcx = v7865;

    // 0x142872813: add rcx, r10
    rcx = t242;

    // 0x142872820: add rsi, rcx
    rsi = t243;

    // 0x142872827: add rsi, rdx
    rsi = v7891;

    // 0x142872832: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4823;

    // 0x14287284d: mov rsi, r15
    rsi = v7737;

    // 0x142872850: sub rsi, rcx
    rsi = v7946;

    // 0x142872863: add rcx, rbx
    rcx = v7749;

    // 0x142872876: mov r9, rax
    r9 = v7815;

    // 0x142872879: imul rdx, rax
    rdx = t244;

    // 0x14287287d: add rsi, rdx
    rsi = t245;

    // 0x1428728a7: add rcx, qword ptr [rbp - 0xd8]
    rcx = t246;

    // 0x1428728c0: imul rcx, qword ptr [rbp - 0x10]
    rcx = t247;

    // 0x1428728c5: mov rax, qword ptr [rbp - 0x48]
    rax = v7398;

    // 0x1428728c9: sub rdi, rax
    rdi = t248;

    // 0x1428728d6: add rdx, rdi
    rdx = t249;

    // 0x1428728d9: imul rdx, r9
    rdx = t250;

    // 0x1428728dd: sub rdi, rdx
    rdi = t251;

    // 0x1428728ea: add rsi, rdi
    rsi = t252;

    // 0x1428728f2: sub rdi, rsi
    rdi = v8097;

    // 0x1428728ff: add r8, rdi
    r8 = t253;

    // 0x142872906: sub rdi, r8
    rdi = v8119;

    // 0x142872913: add r9, rdi
    r9 = t254;

    // 0x14287291b: add rcx, r14
    rcx = t255;

    // 0x14287291e: add rcx, qword ptr [rbp - 0x50]
    rcx = v8163;

    // 0x142872922: add rcx, rax
    rcx = t256;

    // 0x142872925: add rcx, rdx
    rcx = t257;

    // 0x142872928: add rcx, rsi
    rcx = v8187;

    // 0x14287292b: add rcx, r8
    rcx = v8195;

    // 0x14287292e: add rcx, r9
    rcx = v8203;

    // 0x14287293b: add rax, rcx
    rax = t258;

    // 0x14287293e: add rax, qword ptr [rbp - 0x40]
    rax = t259;

    // 0x142872949: pop rbp
    rbp = v2057;

    // 0x1403b6657: mov rsp, r12
    rsp = v7483;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6515;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6645;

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
    rsi = v6728;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7105;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7215;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7250;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7328;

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
    rbx = v7475;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7528;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7709;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b6667: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t260;
    *(uint8_t*)0x7fff001fee4e = t261;
    *(uint8_t*)0x7fff001fee4d = t262;
    *(uint8_t*)0x7fff001fee4c = t263;
    *(uint8_t*)0x7fff001fee4b = t264;
    *(uint8_t*)0x7fff001fee4a = t265;
    *(uint8_t*)0x7fff001fee49 = t266;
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
    *(uint8_t*)0x7fff001fee77 = t267;
    *(uint8_t*)0x7fff001fee76 = t268;
    *(uint8_t*)0x7fff001fee75 = t269;
    *(uint8_t*)0x7fff001fee74 = t270;
    *(uint8_t*)0x7fff001fee73 = t271;
    *(uint8_t*)0x7fff001fee72 = t272;
    *(uint8_t*)0x7fff001fee71 = t273;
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
    *(uint8_t*)0x7fff001fee97 = t274;
    *(uint8_t*)0x7fff001fee96 = t275;
    *(uint8_t*)0x7fff001fee95 = t276;
    *(uint8_t*)0x7fff001fee94 = t277;
    *(uint8_t*)0x7fff001fee93 = t278;
    *(uint8_t*)0x7fff001fee92 = t279;
    *(uint8_t*)0x7fff001fee91 = t280;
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
    *(uint8_t*)0x7fff001feecf = t281;
    *(uint8_t*)0x7fff001feece = t282;
    *(uint8_t*)0x7fff001feecd = t283;
    *(uint8_t*)0x7fff001feecc = t284;
    *(uint8_t*)0x7fff001feecb = t285;
    *(uint8_t*)0x7fff001feeca = t286;
    *(uint8_t*)0x7fff001feec9 = t287;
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
    *(uint8_t*)0x7fff001fee27 = t288;
    *(uint8_t*)0x7fff001fee26 = t289;
    *(uint8_t*)0x7fff001fee25 = t290;
    *(uint8_t*)0x7fff001fee24 = t291;
    *(uint8_t*)0x7fff001fee23 = t292;
    *(uint8_t*)0x7fff001fee22 = t293;
    *(uint8_t*)0x7fff001fee21 = t294;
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
    *(uint8_t*)0x7fff001fef2f = t295;
    *(uint8_t*)0x7fff001fef2e = t296;
    *(uint8_t*)0x7fff001fef2d = t297;
    *(uint8_t*)0x7fff001fef2c = t298;
    *(uint8_t*)0x7fff001fef2b = t299;
    *(uint8_t*)0x7fff001fef2a = t300;
    *(uint8_t*)0x7fff001fef29 = t301;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t302;
    *(uint8_t*)0x7fff001fef3e = t303;
    *(uint8_t*)0x7fff001fef3d = t304;
    *(uint8_t*)0x7fff001fef3c = t305;
    *(uint8_t*)0x7fff001fef3b = t306;
    *(uint8_t*)0x7fff001fef3a = t307;
    *(uint8_t*)0x7fff001fef39 = t308;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t309;
    *(uint8_t*)0x7fff001fef46 = t310;
    *(uint8_t*)0x7fff001fef45 = t311;
    *(uint8_t*)0x7fff001fef44 = t312;
    *(uint8_t*)0x7fff001fef43 = t313;
    *(uint8_t*)0x7fff001fef42 = t314;
    *(uint8_t*)0x7fff001fef41 = t315;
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
    *(uint8_t*)0x7fff001fef67 = t316;
    *(uint8_t*)0x7fff001fef66 = t317;
    *(uint8_t*)0x7fff001fef65 = t318;
    *(uint8_t*)0x7fff001fef64 = t319;
    *(uint8_t*)0x7fff001fef63 = t320;
    *(uint8_t*)0x7fff001fef62 = t321;
    *(uint8_t*)0x7fff001fef61 = t322;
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
    *(uint8_t*)0x7fff001fef97 = t323;
    *(uint8_t*)0x7fff001fef96 = t324;
    *(uint8_t*)0x7fff001fef95 = t325;
    *(uint8_t*)0x7fff001fef94 = t326;
    *(uint8_t*)0x7fff001fef93 = t327;
    *(uint8_t*)0x7fff001fef92 = t328;
    *(uint8_t*)0x7fff001fef91 = t329;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t330;
    *(uint8_t*)0x7fff001fef9e = t331;
    *(uint8_t*)0x7fff001fef9d = t332;
    *(uint8_t*)0x7fff001fef9c = t333;
    *(uint8_t*)0x7fff001fef9b = t334;
    *(uint8_t*)0x7fff001fef9a = t335;
    *(uint8_t*)0x7fff001fef99 = t336;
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
    *(uint8_t*)0x7fff001fefb7 = t337;
    *(uint8_t*)0x7fff001fefb6 = t338;
    *(uint8_t*)0x7fff001fefb5 = t339;
    *(uint8_t*)0x7fff001fefb4 = t340;
    *(uint8_t*)0x7fff001fefb3 = t341;
    *(uint8_t*)0x7fff001fefb2 = t342;
    *(uint8_t*)0x7fff001fefb1 = t343;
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

    // 0x1403ca6dd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424b237b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424b238c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428717c2: push rbp
    *(uint8_t*)0x7fff001fee37 = t316;
    *(uint8_t*)0x7fff001fee36 = t317;
    *(uint8_t*)0x7fff001fee35 = t318;
    *(uint8_t*)0x7fff001fee34 = t319;
    *(uint8_t*)0x7fff001fee33 = t320;
    *(uint8_t*)0x7fff001fee32 = t321;
    *(uint8_t*)0x7fff001fee31 = t322;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428717d1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x47;
    *(uint8_t*)0x7fff001feda6 = 0xd3;
    *(uint8_t*)0x7fff001feda5 = 0xa6;
    *(uint8_t*)0x7fff001feda4 = 0x67;
    *(uint8_t*)0x7fff001feda3 = 0xc7;
    *(uint8_t*)0x7fff001feda2 = 0x1b;
    *(uint8_t*)0x7fff001feda1 = 0xa2;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1428717dd: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t344;
    *(uint8_t*)0x7fff001fed1e = t345;
    *(uint8_t*)0x7fff001fed1d = t346;
    *(uint8_t*)0x7fff001fed1c = t347;
    *(uint8_t*)0x7fff001fed1b = t348;
    *(uint8_t*)0x7fff001fed1a = t349;
    *(uint8_t*)0x7fff001fed19 = t350;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x1428717e9: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t351;
    *(uint8_t*)0x7fff001fed06 = t352;
    *(uint8_t*)0x7fff001fed05 = t353;
    *(uint8_t*)0x7fff001fed04 = t354;
    *(uint8_t*)0x7fff001fed03 = t355;
    *(uint8_t*)0x7fff001fed02 = t356;
    *(uint8_t*)0x7fff001fed01 = t357;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x1428717f8: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2831;

    // 0x14287180e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf327930b42ce54c1;

    // 0x142871811: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142871821: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf327930b42ce54c2;

    // 0x142871844: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2892;

    // 0x142871877: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v2956;

    // 0x142871887: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t358;
    *(uint8_t*)0x7fff001fedf6 = t359;
    *(uint8_t*)0x7fff001fedf5 = t360;
    *(uint8_t*)0x7fff001fedf4 = t361;
    *(uint8_t*)0x7fff001fedf3 = t362;
    *(uint8_t*)0x7fff001fedf2 = t363;
    *(uint8_t*)0x7fff001fedf1 = t364;
    *(uint64_t*)0x7fff001fedf0 = v2975;

    // 0x142871893: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t365;
    *(uint8_t*)0x7fff001fee06 = t366;
    *(uint8_t*)0x7fff001fee05 = t367;
    *(uint8_t*)0x7fff001fee04 = t368;
    *(uint8_t*)0x7fff001fee03 = t369;
    *(uint8_t*)0x7fff001fee02 = t370;
    *(uint8_t*)0x7fff001fee01 = t371;
    *(uint64_t*)0x7fff001fee00 = v2988;

    // 0x1428718a7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t372;
    *(uint8_t*)0x7fff001fecee = t373;
    *(uint8_t*)0x7fff001feced = t374;
    *(uint8_t*)0x7fff001fecec = t375;
    *(uint8_t*)0x7fff001feceb = t376;
    *(uint8_t*)0x7fff001fecea = t377;
    *(uint8_t*)0x7fff001fece9 = t378;
    *(uint64_t*)0x7fff001fece8 = v3003;

    // 0x1428718b6: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3016;

    // 0x1428718c5: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t379;
    *(uint8_t*)0x7fff001fecde = t380;
    *(uint8_t*)0x7fff001fecdd = t381;
    *(uint8_t*)0x7fff001fecdc = t382;
    *(uint8_t*)0x7fff001fecdb = t383;
    *(uint8_t*)0x7fff001fecda = t384;
    *(uint8_t*)0x7fff001fecd9 = t385;
    *(uint64_t*)0x7fff001fecd8 = v3029;

    // 0x1428718d4: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3042;

    // 0x1428718e3: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t386;
    *(uint8_t*)0x7fff001fecc6 = t387;
    *(uint8_t*)0x7fff001fecc5 = t388;
    *(uint8_t*)0x7fff001fecc4 = t389;
    *(uint8_t*)0x7fff001fecc3 = t390;
    *(uint8_t*)0x7fff001fecc2 = t391;
    *(uint8_t*)0x7fff001fecc1 = t392;
    *(uint64_t*)0x7fff001fecc0 = v3055;

    // 0x1428718f2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t393;
    *(uint8_t*)0x7fff001fedae = t394;
    *(uint8_t*)0x7fff001fedad = t395;
    *(uint8_t*)0x7fff001fedac = t396;
    *(uint8_t*)0x7fff001fedab = t397;
    *(uint8_t*)0x7fff001fedaa = t398;
    *(uint8_t*)0x7fff001feda9 = t399;
    *(uint64_t*)0x7fff001feda8 = v3068;

    // 0x142871901: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t400;
    *(uint8_t*)0x7fff001fecbe = t401;
    *(uint8_t*)0x7fff001fecbd = t402;
    *(uint8_t*)0x7fff001fecbc = t403;
    *(uint8_t*)0x7fff001fecbb = t404;
    *(uint8_t*)0x7fff001fecba = t405;
    *(uint8_t*)0x7fff001fecb9 = t406;
    *(uint64_t*)0x7fff001fecb8 = v3081;

    // 0x1428719ac: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x142871a24: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3001;

    // 0x142871a38: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xfe;
    *(uint8_t*)0x7fff001feccb = 0xbf;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xc2;
    *(uint64_t*)0x7fff001fecc8 = v3432;

    // 0x142871a5a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3094;

    // 0x142871a6c: cmp r15d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x142871a77: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142871af7: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x6a0649b74ac1653;

    // 0x142871afd: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3703;

    // 0x142871b10: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0x6a0649b74ac1654;

    // 0x142871b40: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3735;

    // 0x142871b54: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3658;

    // 0x142871b63: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3830;

    // 0x142871b6e: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3843;

    // 0x142871bda: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3960;

    // 0x142871c15: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3870;

    // 0x142871d00: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3668;

    // 0x142871d08: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4312;

    // 0x142871d16: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4331;

    // 0x142871d20: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t407;
    *(uint8_t*)0x7fff001fecf6 = t408;
    *(uint8_t*)0x7fff001fecf5 = t409;
    *(uint8_t*)0x7fff001fecf4 = t410;
    *(uint8_t*)0x7fff001fecf3 = t411;
    *(uint8_t*)0x7fff001fecf2 = t412;
    *(uint8_t*)0x7fff001fecf1 = t413;
    *(uint64_t*)0x7fff001fecf0 = v4350;

    // 0x142871d75: cmp r11, rcx
    *(bytes<0>*)<sym> = t414;

    // 0x142871d80: and eax, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x142871d82: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
    *(uint64_t*)0x7fff001fee20 = v4467;

    // 0x142871dd6: cmp r11d, esi
    *(bytes<0>*)<sym> = 0xfcaf5000;

    // 0x142871dfd: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xff649502;

    // 0x142871e07: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x9b6afe;

    // 0x142871e8d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xd9;
    *(uint8_t*)0x7fff001fed2e = 0x6a;
    *(uint8_t*)0x7fff001fed2d = 0xa1;
    *(uint8_t*)0x7fff001fed2c = 0xcc;
    *(uint8_t*)0x7fff001fed2b = 0x34;
    *(uint8_t*)0x7fff001fed2a = 0xab;
    *(uint8_t*)0x7fff001fed29 = 0xe8;
    *(uint64_t*)0x7fff001fed28 = v4823;

    // 0x142871ee5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4933;

    // 0x142871f2f: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5020;

    // 0x142871f76: cmp r10, rax
    *(bytes<0>*)<sym> = 0x39217c7f8afa2116;

    // 0x142871f7c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5122;

    // 0x142871f90: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5139;

    // 0x142871ff7: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x3f;
    *(uint8_t*)0x7fff001fedce = 0x6a;
    *(uint8_t*)0x7fff001fedcd = 0x9c;
    *(uint8_t*)0x7fff001fedcc = 0x26;
    *(uint8_t*)0x7fff001fedcb = 0x23;
    *(uint8_t*)0x7fff001fedca = 0x73;
    *(uint8_t*)0x7fff001fedc9 = 0x32;
    *(uint64_t*)0x7fff001fedc8 = v4020;

    // 0x142872004: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5290;

    // 0x14287202e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5345;

    // 0x142872076: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5432;

    // 0x1428720c0: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5519;

    // 0x1428720fb: and r9d, edx
    *(bytes<0>*)<sym> = t423;

    // 0x1428720fe: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t424;
    *(uint8_t*)0x7fff001fee16 = t425;
    *(uint8_t*)0x7fff001fee15 = t426;
    *(uint8_t*)0x7fff001fee14 = t427;
    *(uint8_t*)0x7fff001fee13 = t428;
    *(uint8_t*)0x7fff001fee12 = t429;
    *(uint8_t*)0x7fff001fee11 = t430;
    *(uint64_t*)0x7fff001fee10 = v5598;

    // 0x14287210c: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t431;
    *(uint8_t*)0x7fff001fed5e = t432;
    *(uint8_t*)0x7fff001fed5d = t433;
    *(uint8_t*)0x7fff001fed5c = t434;
    *(uint8_t*)0x7fff001fed5b = t435;
    *(uint8_t*)0x7fff001fed5a = t436;
    *(uint8_t*)0x7fff001fed59 = t437;
    *(uint64_t*)0x7fff001fed58 = v5627;

    // 0x14287213b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t438;
    *(uint8_t*)0x7fff001fedfe = t439;
    *(uint8_t*)0x7fff001fedfd = t440;
    *(uint8_t*)0x7fff001fedfc = t441;
    *(uint8_t*)0x7fff001fedfb = t442;
    *(uint8_t*)0x7fff001fedfa = t443;
    *(uint8_t*)0x7fff001fedf9 = t444;
    *(uint64_t*)0x7fff001fedf8 = v5688;

    // 0x142872152: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5719;

    // 0x1428722e3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t445;
    *(uint8_t*)0x7fff001fedf6 = t446;
    *(uint8_t*)0x7fff001fedf5 = t447;
    *(uint8_t*)0x7fff001fedf4 = t448;
    *(uint8_t*)0x7fff001fedf3 = t449;
    *(uint8_t*)0x7fff001fedf2 = t450;
    *(uint8_t*)0x7fff001fedf1 = t451;
    *(uint64_t*)0x7fff001fedf0 = v6206;

    // 0x142872334: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x14;
    *(uint8_t*)0x7fff001fedfe = 0x31;
    *(uint8_t*)0x7fff001fedfd = 0x27;
    *(uint8_t*)0x7fff001fedfc = 0xed;
    *(uint8_t*)0x7fff001fedfb = 0x73;
    *(uint8_t*)0x7fff001fedfa = 0x59;
    *(uint8_t*)0x7fff001fedf9 = 0x6c;
    *(uint64_t*)0x7fff001fedf8 = v6242;

    // 0x14287234f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xeb;
    *(uint8_t*)0x7fff001fedd6 = 0xce;
    *(uint8_t*)0x7fff001fedd5 = 0xd8;
    *(uint8_t*)0x7fff001fedd4 = 0x12;
    *(uint8_t*)0x7fff001fedd3 = 0x8c;
    *(uint8_t*)0x7fff001fedd2 = 0xa6;
    *(uint8_t*)0x7fff001fedd1 = 0x93;
    *(uint64_t*)0x7fff001fedd0 = v6313;

    // 0x142872356: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x78;
    *(uint8_t*)0x7fff001fed8e = 0xc2;
    *(uint8_t*)0x7fff001fed8d = 0xfc;
    *(uint8_t*)0x7fff001fed8c = 0xd;
    *(uint8_t*)0x7fff001fed8b = 0x62;
    *(uint8_t*)0x7fff001fed8a = 0xd6;
    *(uint8_t*)0x7fff001fed89 = 0x39;
    *(uint64_t*)0x7fff001fed88 = v6334;

    // 0x142872408: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6030;

    // 0x142872415: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6050;

    // 0x142872457: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6697;

    // 0x142872490: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287249c: cmp esi, eax
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1428724b6: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6818;

    // 0x1428724e0: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428724ee: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428724fe: test r13d, 0xff00001
    *(bytes<0>*)<sym> = 0xff00001;

    // 0x14287250a: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x142872517: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t452;
    *(uint8_t*)0x7fff001fee46 = t453;
    *(uint8_t*)0x7fff001fee45 = t454;
    *(uint8_t*)0x7fff001fee44 = t455;
    *(uint8_t*)0x7fff001fee43 = t456;
    *(uint8_t*)0x7fff001fee42 = t457;
    *(uint8_t*)0x7fff001fee41 = t458;
    *(uint64_t*)0x7fff001fee40 = v6971;

    // 0x14287251a: mov qword ptr [r15 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t459;
    *(uint8_t*)0x7fff001fee4e = t460;
    *(uint8_t*)0x7fff001fee4d = t461;
    *(uint8_t*)0x7fff001fee4c = t462;
    *(uint8_t*)0x7fff001fee4b = t463;
    *(uint8_t*)0x7fff001fee4a = t464;
    *(uint8_t*)0x7fff001fee49 = t465;
    *(uint64_t*)0x7fff001fee48 = v6515;

    // 0x14287251e: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t466;
    *(uint8_t*)0x7fff001fee76 = t467;
    *(uint8_t*)0x7fff001fee75 = t468;
    *(uint8_t*)0x7fff001fee74 = t469;
    *(uint8_t*)0x7fff001fee73 = t470;
    *(uint8_t*)0x7fff001fee72 = t471;
    *(uint8_t*)0x7fff001fee71 = t472;
    *(uint64_t*)0x7fff001fee70 = v6645;

    // 0x142872525: mov qword ptr [r15 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t473;
    *(uint8_t*)0x7fff001feece = t474;
    *(uint8_t*)0x7fff001feecd = t475;
    *(uint8_t*)0x7fff001feecc = t476;
    *(uint8_t*)0x7fff001feecb = t477;
    *(uint8_t*)0x7fff001feeca = t478;
    *(uint8_t*)0x7fff001feec9 = t479;
    *(uint64_t*)0x7fff001feec8 = v6728;

    // 0x142872572: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t480;
    *(uint8_t*)0x7fff001fef2e = t481;
    *(uint8_t*)0x7fff001fef2d = t482;
    *(uint8_t*)0x7fff001fef2c = t483;
    *(uint8_t*)0x7fff001fef2b = t484;
    *(uint8_t*)0x7fff001fef2a = t485;
    *(uint8_t*)0x7fff001fef29 = t486;
    *(uint64_t*)0x7fff001fef28 = v7105;

    // 0x1428725c5: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t487;
    *(uint8_t*)0x7fff001fef36 = t488;
    *(uint8_t*)0x7fff001fef35 = t489;
    *(uint8_t*)0x7fff001fef34 = t490;
    *(uint8_t*)0x7fff001fef33 = t491;
    *(uint8_t*)0x7fff001fef32 = t492;
    *(uint8_t*)0x7fff001fef31 = t493;
    *(uint64_t*)0x7fff001fef30 = v7215;

    // 0x1428725e4: mov qword ptr [r15 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t494;
    *(uint8_t*)0x7fff001fef3e = t495;
    *(uint8_t*)0x7fff001fef3d = t496;
    *(uint8_t*)0x7fff001fef3c = t497;
    *(uint8_t*)0x7fff001fef3b = t498;
    *(uint8_t*)0x7fff001fef3a = t499;
    *(uint8_t*)0x7fff001fef39 = t500;
    *(uint64_t*)0x7fff001fef38 = v7250;

    // 0x14287263a: mov qword ptr [r15 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7328;

    // 0x142872668: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7363;

    // 0x142872683: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t501;
    *(uint8_t*)0x7fff001fedee = t502;
    *(uint8_t*)0x7fff001feded = t503;
    *(uint8_t*)0x7fff001fedec = t504;
    *(uint8_t*)0x7fff001fedeb = t505;
    *(uint8_t*)0x7fff001fedea = t506;
    *(uint8_t*)0x7fff001fede9 = t507;
    *(uint64_t*)0x7fff001fede8 = v7398;

    // 0x1428726bb: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t508;
    *(uint8_t*)0x7fff001fef96 = t509;
    *(uint8_t*)0x7fff001fef95 = t510;
    *(uint8_t*)0x7fff001fef94 = t511;
    *(uint8_t*)0x7fff001fef93 = t512;
    *(uint8_t*)0x7fff001fef92 = t513;
    *(uint8_t*)0x7fff001fef91 = t514;
    *(uint64_t*)0x7fff001fef90 = v7475;

    // 0x1428726f6: mov qword ptr [r15 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t515;
    *(uint8_t*)0x7fff001fef9e = t516;
    *(uint8_t*)0x7fff001fef9d = t517;
    *(uint8_t*)0x7fff001fef9c = t518;
    *(uint8_t*)0x7fff001fef9b = t519;
    *(uint8_t*)0x7fff001fef9a = t520;
    *(uint8_t*)0x7fff001fef99 = t521;
    *(uint64_t*)0x7fff001fef98 = v7528;

    // 0x14287277e: mov qword ptr [r15 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t522;
    *(uint8_t*)0x7fff001fefb6 = t523;
    *(uint8_t*)0x7fff001fefb5 = t524;
    *(uint8_t*)0x7fff001fefb4 = t525;
    *(uint8_t*)0x7fff001fefb3 = t526;
    *(uint8_t*)0x7fff001fefb2 = t527;
    *(uint8_t*)0x7fff001fefb1 = t528;
    *(uint64_t*)0x7fff001fefb0 = v7709;

    // 0x14287282a: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t529;
    *(uint8_t*)0x7fff001fefde = t530;
    *(uint8_t*)0x7fff001fefdd = t531;
    *(uint8_t*)0x7fff001fefdc = t532;
    *(uint8_t*)0x7fff001fefdb = t533;
    *(uint8_t*)0x7fff001fefda = t534;
    *(uint8_t*)0x7fff001fefd9 = t535;
    *(uint64_t*)0x7fff001fefd8 = v7903;

    // 0x142872880: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t536;
    *(uint8_t*)0x7fff001fefe6 = t537;
    *(uint8_t*)0x7fff001fefe5 = t538;
    *(uint8_t*)0x7fff001fefe4 = t539;
    *(uint8_t*)0x7fff001fefe3 = t540;
    *(uint8_t*)0x7fff001fefe2 = t541;
    *(uint8_t*)0x7fff001fefe1 = t542;
    *(uint64_t*)0x7fff001fefe0 = v8006;

    // 0x142872892: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xc2;
    *(uint8_t*)0x7fff001fefee = 0xd1;
    *(uint8_t*)0x7fff001fefed = 0xd6;
    *(uint8_t*)0x7fff001fefec = 0x67;
    *(uint8_t*)0x7fff001fefeb = 0xf7;
    *(uint8_t*)0x7fff001fefea = 0xa2;
    *(uint8_t*)0x7fff001fefe9 = 0x9f;
    *(uint64_t*)0x7fff001fefe8 = v8025;

    // 0x1428728ae: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t543;
    *(uint8_t*)0x7fff001feff6 = t544;
    *(uint8_t*)0x7fff001feff5 = t545;
    *(uint8_t*)0x7fff001feff4 = t546;
    *(uint8_t*)0x7fff001feff3 = t547;
    *(uint8_t*)0x7fff001feff2 = t548;
    *(uint8_t*)0x7fff001feff1 = t549;
    *(uint64_t*)0x7fff001feff0 = v8048;

    // 0x1403b665a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x66;
    *(uint64_t*)0x7fff001fee38 = 0x1403b665f;

    // 0x1403b6667: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x66;
    *(uint64_t*)0x7fff001feff8 = 0x1403b666b;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;
```
