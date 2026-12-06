# Devirtualized pseudocode — chain driver_1404232c3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404232c3` |
| seed | `0x32cd9376f1589084` |
| insns_emulated | `3815` |
| expected_insns | `1146` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x801dd040c471c58f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1066 |
| raw mem_writes | 6513 |
| stmts after lifting | 2449 |
| constant-only writes before fold | 1227 |
| constant-only writes after fold  | 1227 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 676 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x801dd040c471b131
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x801dd040c471c591
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v5076 ^ v5072)
    t3 = (v5078 * v5072)
    t4 = (v5089 >> 0x3c)
    t5 = (v5115 >> 0x3e)
    t6 = zext<?>(v5126)
    t7 = (v5119 >> (zext<64>(extract<7:0>(v5091)) & 0x3f))
    t8 = (v5129 ^ v5085)
    t9 = (v5136 * v5072)
   t10 = (v5149 ^ v5147)
   t11 = (v5151 * v5147)
   t12 = (v5162 >> 0x3c)
   t13 = (v5171 >> 0x3e)
   t14 = zext<?>(v5182)
   t15 = (v5175 >> (zext<64>(extract<7:0>(v5164)) & 0x3f))
   t16 = (v5185 ^ v5158)
   t17 = (v5192 * v5147)
   t18 = (v5143 ^ v5199)
   t19 = (v5210 ^ v5203)
   t20 = (v5221 ^ v5219)
   t21 = (v5223 * v5219)
   t22 = (v5234 >> 0x3c)
   t23 = (v5243 >> 0x3e)
   t24 = zext<?>(v5254)
   t25 = (v5247 >> (zext<64>(extract<7:0>(v5236)) & 0x3f))
   t26 = (v5257 ^ v5230)
   t27 = (v5264 * v5219)
   t28 = (v5271 ^ v5199)
   t29 = (v5282 ^ v5275)
   t30 = (v5284 | v5212)
   t31 = concat(0x2081, ((v5336 == 1) ? 0x1 : 0x0))
   t32 = (v5342 ^ v5340)
   t33 = (v5344 * v5340)
   t34 = (v5355 >> 0x3c)
   t35 = (v5364 >> 0x3e)
   t36 = zext<?>(v5375)
   t37 = (v5368 >> (zext<64>(extract<7:0>(v5357)) & 0x3f))
   t38 = (v5378 ^ v5351)
   t39 = (v5395 * v5340)
   t40 = concat(0x0, (0x1 & ((v5336 == 1) ? 0x1 : 0x0)))
   t41 = (v5402 ^ v5199)
   t42 = concat(0x0, ((v5430 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v5437)
   t44 = zext<?>(v5440)
   t45 = (v5463 ^ v5461)
   t46 = (v5465 * v5461)
   t47 = (v5476 >> 0x3c)
   t48 = (v5485 >> 0x3e)
   t49 = zext<?>(v5496)
   t50 = (v5489 >> (zext<64>(extract<7:0>(v5478)) & 0x3f))
   t51 = (v5499 ^ v5472)
   t52 = (v5506 * v5461)
   t53 = (v5513 ^ v5199)
   t54 = (v5543 - v5535)
   t55 = (v5553 + v5545)
   t56 = (v5555 * v5448)
   t57 = (v5563 + v5535)
   t58 = (v5579 ^ v5575)
   t59 = (v5581 * v5575)
   t60 = (v5592 >> 0x3c)
   t61 = (v5618 >> 0x20)
   t62 = zext<?>(v5629)
   t63 = (v5622 >> (zext<64>(extract<7:0>(v5594)) & 0x3f))
   t64 = (v5632 ^ v5588)
   t65 = (v5639 * v5575)
   t66 = (v5652 ^ v5650)
   t67 = (v5656 * v5650)
   t68 = (v5667 >> 0x3c)
   t69 = (v5676 >> 0x20)
   t70 = zext<?>(v5687)
   t71 = (v5680 >> (zext<64>(extract<7:0>(v5669)) & 0x3f))
   t72 = (v5690 ^ v5663)
   t73 = (v5697 * v5650)
   t74 = (v5704 ^ v5646)
   t75 = (v5715 ^ v5708)
   t76 = (v5726 ^ v5724)
   t77 = (v5730 * v5724)
   t78 = (v5741 >> 0x3c)
   t79 = (v5750 >> 0x20)
   t80 = zext<?>(v5761)
   t81 = (v5754 >> (zext<64>(extract<7:0>(v5743)) & 0x3f))
   t82 = (v5764 ^ v5737)
   t83 = (v5771 * v5724)
   t84 = (v5778 ^ v5646)
   t85 = (v5789 ^ v5782)
   t86 = (v5809 - v5567)
   t87 = (v5791 | v5717)
   t88 = concat(extract<63:8>(v5717), ((v5843 == 1) ? 0x1 : 0x0))
   t89 = (v5849 ^ v5847)
   t90 = (v5851 * v5847)
   t91 = (v5862 >> 0x3c)
   t92 = (v5871 >> 0x20)
   t93 = zext<?>(v5882)
   t94 = (v5875 >> (zext<64>(extract<7:0>(v5864)) & 0x3f))
   t95 = concat(extract<63:8>(v5717), (((v5843 == 1) ? 0x1 : 0x0) & 0x1))
   t96 = (v5885 ^ v5858)
   t97 = (v5912 * v5847)
   t98 = (v5919 ^ v5646)
   t99 = concat(0x0, ((v5945 == 1) ? 0x1 : 0x0))
  t100 = (v5953 ^ v5951)
  t101 = (v5955 * v5951)
  t102 = (v5966 >> 0x3c)
  t103 = (v5975 >> 0x20)
  t104 = zext<?>(v5986)
  t105 = (v5979 >> (zext<64>(extract<7:0>(v5968)) & 0x3f))
  t106 = zext<?>(v5997)
  t107 = zext<?>(v6000)
  t108 = (v5989 ^ v5962)
  t109 = (v6021 * v5951)
  t110 = (v6028 ^ v5646)
  t111 = (v6050 - v5567)
  t112 = (v6052 - v5836)
  t113 = (v6081 + v6060)
  t114 = (v6093 ^ v6091)
  t115 = (v6095 * v6091)
  t116 = (v6106 >> 0x3c)
  t117 = (v6134 >> 0x38)
  t118 = zext<?>(v6145)
  t119 = (v6138 >> (zext<64>(extract<7:0>(v6108)) & 0x3f))
  t120 = (v6148 ^ v6102)
  t121 = (v6164 ^ v6162)
  t122 = (v6166 * v6162)
  t123 = (v6177 >> 0x3c)
  t124 = (v6186 >> 0x38)
  t125 = zext<?>(v6197)
  t126 = (v6190 >> (zext<64>(extract<7:0>(v6179)) & 0x3f))
  t127 = (v6155 * v6091)
  t128 = (v6200 ^ v6173)
  t129 = (v6211 * v6162)
  t130 = (v6207 ^ v6218)
  t131 = (v6231 ^ v6229)
  t132 = (v6233 * v6229)
  t133 = (v6244 >> 0x3c)
  t134 = (v6253 >> 0x38)
  t135 = zext<?>(v6264)
  t136 = (v6257 >> (zext<64>(extract<7:0>(v6246)) & 0x3f))
  t137 = (v6274 ^ v6222)
  t138 = (v6267 ^ v6240)
  t139 = (v6283 * v6229)
  t140 = (v6290 ^ v6218)
  t141 = (v6301 ^ v6294)
  t142 = (v6083 * v6008)
  t143 = (v6068 + v6310)
  t144 = (v6325 + v5567)
  t145 = (v6335 - v6327)
  t146 = (v6303 | v6276)
  t147 = concat(0x0, ((v6367 == 1) ? 0x1 : 0x0))
  t148 = (v6373 ^ v6371)
  t149 = (v6375 * v6371)
  t150 = (v6386 >> 0x3c)
  t151 = (v6395 >> 0x38)
  t152 = zext<?>(v6406)
  t153 = (v6399 >> (zext<64>(extract<7:0>(v6388)) & 0x3f))
  t154 = (v6409 ^ v6382)
  t155 = (v6423 * v6371)
  t156 = (v6430 ^ v6218)
  t157 = concat(0x0, ((v6449 == 1) ? 0x1 : 0x0))
  t158 = (v5074 ^ v6466)
  t159 = (v6468 * v6466)
  t160 = (v6479 >> 0x3c)
  t161 = (v6488 >> 0x38)
  t162 = zext<?>(v6499)
  t163 = (v6492 >> (zext<64>(extract<7:0>(v6481)) & 0x3f))
  t164 = (v6502 ^ v6475)
  t165 = (v6509 * v6466)
  t166 = (v6516 ^ v6218)
  t167 = (v6520 - v5567)
  t168 = (v6527 - v5836)
  t169 = (v6535 - v6310)
  t170 = (v6559 + v6551)
  t171 = (v6327 + v2805)
  t172 = (v6585 + v6577)
  t173 = (v6658 | v5299)
  t174 = (v6667 * v6650)
  t175 = (v6694 - v6686)
  t176 = (v6682 + v6706)
  t177 = (v6650 - v6710)
  t178 = (v6726 * v6730)
  t179 = (v6706 + v6686)
  t180 = (v6831 - v6838)
  t181 = (v6863 - v6732)
  t182 = (v6728 - v6732)
  t183 = (v6838 + v6732)
  t184 = (v6972 - v6974)
  t185 = (v6984 * v6976)
  t186 = -(v6974)
  t187 = (v6974 + v6986)
  t188 = (v6990 - v6986)
  t189 = (v6986 + v7014)
  t190 = (v6976 - v7018)
  t191 = (v7036 - v6998)
  t192 = (v6998 + v7014)
  t193 = (v7043 - v7014)
  t194 = (v7067 * v6730)
  t195 = (v7059 - v7069)
  t196 = (v7081 + v7073)
  t197 = (v7051 + v7069)
  t198 = (v7026 - v7069)
  t199 = zext<?>(v7145)
  t200 = zext<?>(v7153)
  t201 = zext<?>(v7168)
  t202 = zext<?>(v7171)
  t203 = zext<?>(v7179)
  t204 = (v7194 >> 0x1f)
  t205 = zext<?>(v7205)
  t206 = zext<?>(v7208)
  t207 = zext<?>(v7225)
  t208 = zext<?>(v7228)
  t209 = concat(0x0, (((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v7280)
  t211 = zext<?>(v7296)
  t212 = zext<?>(v7305)
  t213 = (v7297 << 0x1f)
  t214 = (v7196 >> 0x3e)
  t215 = concat(0x0, extract<7:0>(v7327))
  t216 = concat(extract<63:8>(v7209), 0x0)
  t217 = concat(extract<63:8>(v7306), (((~(v7395) & ~(v7399)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v7440)
  t219 = zext<?>(v7449)
  t220 = concat(extract<63:8>(v7450), ((v7463 == 1) ? 0x1 : 0x0))
  t221 = concat(0x0, ((((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0) & ((v7463 == 1) ? 0x1 : 0x0)))
  t222 = concat(0x0, (((((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0) & ((v7463 == 1) ? 0x1 : 0x0)) | (((~(v7395) & ~(v7399)) == 1) ? 0x1 : 0x0)))
  t223 = concat(0x0, ((((((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0) & ((v7463 == 1) ? 0x1 : 0x0)) | (((~(v7395) & ~(v7399)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7327)))
  t224 = concat(0x0, (extract<7:0>(v7327) - ((((((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0) & ((v7463 == 1) ? 0x1 : 0x0)) | (((~(v7395) & ~(v7399)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7327))))
  t225 = (v7515 & v7320)
  t226 = zext<?>(v7525)
  t227 = (v7526 << 0x3e)
  t228 = (v7517 | v7528)
  t229 = (v7542 - v7535)
  t230 = (v7576 * v7578)
  t231 = (v7599 - v7552)
  t232 = (v7606 - v7580)
  t233 = (v7622 + v7614)
  t234 = (v7662 * v7578)
  t235 = (v7705 * v7578)
  t236 = (v7578 * v7689)
  t237 = -(v7728)
  t238 = (v7728 + v7765)
  t239 = (v7689 - v7769)
  t240 = -(v7713)
  t241 = (v7796 + v7804)
  t242 = (v7796 - v7808)
  t243 = (v7831 + v7823)
  t244 = (v7833 * v7841)
  t245 = (v7823 - v7843)
  t246 = (v7866 + v7858)
  t247 = (v7882 + v7804)
  t248 = (v7947 * v7841)
  t249 = (v7953 - v7742)
  t250 = (v7955 - v7765)
  t251 = (v7963 - v7949)
  t252 = (v7788 - v7949)
  t253 = (v8038 + v8040)
  t254 = (v8044 - v8038)
  t255 = (v8042 + v8058)
  t256 = (v8046 - v8058)
  t257 = (v8080 | v5441)
  t258 = (v8070 * v8101)
  t259 = (v8108 + v8062)
  t260 = (v8145 - v8137)
  t261 = (v8137 + v8155)
  t262 = (v8155 + v8135)
  t263 = -(v8167)
  t264 = (v8175 * v8101)
  t265 = (v8183 + v8159)
  t266 = (v8206 - v8208)
  t267 = (v8094 | v7841)
  t268 = (v8218 * v8210)
  t269 = (v8225 + v8208)
  t270 = (v8248 - v7902)
  t271 = (v8258 + v8250)
  t272 = (v8270 + v8278)
  t273 = (v8303 - v7911)
  t274 = (v8313 + v8305)
  t275 = (v8329 + v8323)
  t276 = (v8356 + v8358)
  t277 = (v8360 + v7949)
  t278 = (v8409 + v6032)
  t279 = (v8417 * v7841)
  t280 = (v8429 + v8425)
  t281 = (v8450 + v5517)
  t282 = (v8452 * v5441)
  t283 = (v8466 + v8460)
  t284 = (v8499 + v7713)
  t285 = (v8507 + v7808)
  t286 = (v8515 + v7843)
  t287 = (v8547 + v8539)
  t288 = (v8549 + v6601)
  t289 = extract<63:56>(v2048)
  t290 = extract<55:48>(v2048)
  t291 = extract<47:40>(v2048)
  t292 = extract<39:32>(v2048)
  t293 = extract<31:24>(v2048)
  t294 = extract<23:16>(v2048)
  t295 = extract<15:8>(v2048)
  t296 = extract<63:56>(v2050)
  t297 = extract<55:48>(v2050)
  t298 = extract<47:40>(v2050)
  t299 = extract<39:32>(v2050)
  t300 = extract<31:24>(v2050)
  t301 = extract<23:16>(v2050)
  t302 = extract<15:8>(v2050)
  t303 = extract<63:56>(v2054)
  t304 = extract<55:48>(v2054)
  t305 = extract<47:40>(v2054)
  t306 = extract<39:32>(v2054)
  t307 = extract<31:24>(v2054)
  t308 = extract<23:16>(v2054)
  t309 = extract<15:8>(v2054)
  t310 = extract<63:56>(v2058)
  t311 = extract<55:48>(v2058)
  t312 = extract<47:40>(v2058)
  t313 = extract<39:32>(v2058)
  t314 = extract<31:24>(v2058)
  t315 = extract<23:16>(v2058)
  t316 = extract<15:8>(v2058)
  t317 = extract<63:56>(v2056)
  t318 = extract<55:48>(v2056)
  t319 = extract<47:40>(v2056)
  t320 = extract<39:32>(v2056)
  t321 = extract<31:24>(v2056)
  t322 = extract<23:16>(v2056)
  t323 = extract<15:8>(v2056)
  t324 = extract<63:56>(v2051)
  t325 = extract<55:48>(v2051)
  t326 = extract<47:40>(v2051)
  t327 = extract<39:32>(v2051)
  t328 = extract<31:24>(v2051)
  t329 = extract<23:16>(v2051)
  t330 = extract<15:8>(v2051)
  t331 = extract<63:56>(v2053)
  t332 = extract<55:48>(v2053)
  t333 = extract<47:40>(v2053)
  t334 = extract<39:32>(v2053)
  t335 = extract<31:24>(v2053)
  t336 = extract<23:16>(v2053)
  t337 = extract<15:8>(v2053)
  t338 = extract<63:56>(v2055)
  t339 = extract<55:48>(v2055)
  t340 = extract<47:40>(v2055)
  t341 = extract<39:32>(v2055)
  t342 = extract<31:24>(v2055)
  t343 = extract<23:16>(v2055)
  t344 = extract<15:8>(v2055)
  t345 = extract<63:56>(v2057)
  t346 = extract<55:48>(v2057)
  t347 = extract<47:40>(v2057)
  t348 = extract<39:32>(v2057)
  t349 = extract<31:24>(v2057)
  t350 = extract<23:16>(v2057)
  t351 = extract<15:8>(v2057)
  t352 = extract<63:56>(v2403)
  t353 = extract<55:48>(v2403)
  t354 = extract<47:40>(v2403)
  t355 = extract<39:32>(v2403)
  t356 = extract<31:24>(v2403)
  t357 = extract<23:16>(v2403)
  t358 = extract<15:8>(v2403)
  t359 = extract<63:56>(v2059)
  t360 = extract<55:48>(v2059)
  t361 = extract<47:40>(v2059)
  t362 = extract<39:32>(v2059)
  t363 = extract<31:24>(v2059)
  t364 = extract<23:16>(v2059)
  t365 = extract<15:8>(v2059)
  t366 = extract<63:56>(v2049)
  t367 = extract<55:48>(v2049)
  t368 = extract<47:40>(v2049)
  t369 = extract<39:32>(v2049)
  t370 = extract<31:24>(v2049)
  t371 = extract<23:16>(v2049)
  t372 = extract<15:8>(v2049)
  t373 = extract<63:56>(v2818)
  t374 = extract<55:48>(v2818)
  t375 = extract<47:40>(v2818)
  t376 = extract<39:32>(v2818)
  t377 = extract<31:24>(v2818)
  t378 = extract<23:16>(v2818)
  t379 = extract<15:8>(v2818)
  t380 = extract<63:56>(v2831)
  t381 = extract<55:48>(v2831)
  t382 = extract<47:40>(v2831)
  t383 = extract<39:32>(v2831)
  t384 = extract<31:24>(v2831)
  t385 = extract<23:16>(v2831)
  t386 = extract<15:8>(v2831)
  t387 = extract<63:56>(v2925)
  t388 = extract<55:48>(v2925)
  t389 = extract<47:40>(v2925)
  t390 = extract<39:32>(v2925)
  t391 = extract<31:24>(v2925)
  t392 = extract<23:16>(v2925)
  t393 = extract<15:8>(v2925)
  t394 = extract<63:56>(v2984)
  t395 = extract<55:48>(v2984)
  t396 = extract<47:40>(v2984)
  t397 = extract<39:32>(v2984)
  t398 = extract<31:24>(v2984)
  t399 = extract<23:16>(v2984)
  t400 = extract<15:8>(v2984)
  t401 = extract<63:56>(v2999)
  t402 = extract<55:48>(v2999)
  t403 = extract<47:40>(v2999)
  t404 = extract<39:32>(v2999)
  t405 = extract<31:24>(v2999)
  t406 = extract<23:16>(v2999)
  t407 = extract<15:8>(v2999)
  t408 = extract<63:56>(v3025)
  t409 = extract<55:48>(v3025)
  t410 = extract<47:40>(v3025)
  t411 = extract<39:32>(v3025)
  t412 = extract<31:24>(v3025)
  t413 = extract<23:16>(v3025)
  t414 = extract<15:8>(v3025)
  t415 = extract<63:56>(v3038)
  t416 = extract<55:48>(v3038)
  t417 = extract<47:40>(v3038)
  t418 = extract<39:32>(v3038)
  t419 = extract<31:24>(v3038)
  t420 = extract<23:16>(v3038)
  t421 = extract<15:8>(v3038)
  t422 = extract<63:56>(v3051)
  t423 = extract<55:48>(v3051)
  t424 = extract<47:40>(v3051)
  t425 = extract<39:32>(v3051)
  t426 = extract<31:24>(v3051)
  t427 = extract<23:16>(v3051)
  t428 = extract<15:8>(v3051)
  t429 = extract<63:56>(v3064)
  t430 = extract<55:48>(v3064)
  t431 = extract<47:40>(v3064)
  t432 = extract<39:32>(v3064)
  t433 = extract<31:24>(v3064)
  t434 = extract<23:16>(v3064)
  t435 = extract<15:8>(v3064)
  t436 = extract<63:56>(v3077)
  t437 = extract<55:48>(v3077)
  t438 = extract<47:40>(v3077)
  t439 = extract<39:32>(v3077)
  t440 = extract<31:24>(v3077)
  t441 = extract<23:16>(v3077)
  t442 = extract<15:8>(v3077)
  t443 = extract<63:56>(v3090)
  t444 = extract<55:48>(v3090)
  t445 = extract<47:40>(v3090)
  t446 = extract<39:32>(v3090)
  t447 = extract<31:24>(v3090)
  t448 = extract<23:16>(v3090)
  t449 = extract<15:8>(v3090)
  t450 = extract<63:56>(v5007)
  t451 = extract<55:48>(v5007)
  t452 = extract<47:40>(v5007)
  t453 = extract<39:32>(v5007)
  t454 = extract<31:24>(v5007)
  t455 = extract<23:16>(v5007)
  t456 = extract<15:8>(v5007)
  t457 = extract<31:0>(v5091)
  t458 = extract<31:0>(v5164)
  t459 = extract<31:0>(v5236)
  t460 = extract<31:0>(v5357)
  t461 = (v5415 - v5422)
  t462 = (0x1 & ((v5336 == 1) ? 0x1 : 0x0))
  t463 = zext<?>(v5436)
  t464 = (extract<31:0>(v5434) & v5437)
  t465 = extract<63:56>(v5441)
  t466 = extract<55:48>(v5441)
  t467 = extract<47:40>(v5441)
  t468 = extract<39:32>(v5441)
  t469 = extract<31:24>(v5440)
  t470 = extract<23:16>(v5440)
  t471 = extract<15:8>(v5440)
  t472 = extract<31:0>(v5478)
  t473 = extract<63:56>(v5517)
  t474 = extract<55:48>(v5517)
  t475 = extract<47:40>(v5517)
  t476 = extract<39:32>(v5517)
  t477 = extract<31:24>(v5517)
  t478 = extract<23:16>(v5517)
  t479 = extract<15:8>(v5517)
  t480 = extract<31:0>(v5594)
  t481 = extract<31:0>(v5669)
  t482 = extract<31:0>(v5743)
  t483 = extract<31:0>(v5864)
  t484 = extract<31:24>(v5892)
  t485 = extract<23:16>(v5892)
  t486 = extract<15:8>(v5892)
  t487 = extract<7:0>(v5892)
  t488 = extract<31:0>(v5892)
  t489 = (v5923 - v5930)
  t490 = extract<31:0>(v5968)
  t491 = (((v5843 == 1) ? 0x1 : 0x0) & 0x1)
  t492 = zext<?>(v5996)
  t493 = (extract<31:0>(v5949) & v5997)
  t494 = extract<63:56>(v6001)
  t495 = extract<55:48>(v6001)
  t496 = extract<47:40>(v6001)
  t497 = extract<39:32>(v6001)
  t498 = extract<31:24>(v6000)
  t499 = extract<23:16>(v6000)
  t500 = extract<15:8>(v6000)
  t501 = extract<63:56>(v6032)
  t502 = extract<55:48>(v6032)
  t503 = extract<47:40>(v6032)
  t504 = extract<39:32>(v6032)
  t505 = extract<31:24>(v6032)
  t506 = extract<23:16>(v6032)
  t507 = extract<15:8>(v6032)
  t508 = extract<63:56>(v5836)
  t509 = extract<55:48>(v5836)
  t510 = extract<47:40>(v5836)
  t511 = extract<39:32>(v5836)
  t512 = extract<31:24>(v5836)
  t513 = extract<23:16>(v5836)
  t514 = extract<15:8>(v5836)
  t515 = extract<31:0>(v6108)
  t516 = extract<31:0>(v6179)
  t517 = extract<31:0>(v6246)
  t518 = extract<31:0>(v6388)
  t519 = (v6434 - v6441)
  t520 = extract<31:0>(v6481)
  t521 = extract<63:56>(v6601)
  t522 = extract<55:48>(v6601)
  t523 = extract<47:40>(v6601)
  t524 = extract<39:32>(v6601)
  t525 = extract<31:24>(v6601)
  t526 = extract<23:16>(v6601)
  t527 = extract<15:8>(v6601)
  t528 = extract<63:56>(v6660)
  t529 = extract<55:48>(v6660)
  t530 = extract<47:40>(v6660)
  t531 = extract<39:32>(v6660)
  t532 = extract<31:24>(v6660)
  t533 = extract<23:16>(v6660)
  t534 = extract<15:8>(v6660)
  t535 = extract<31:0>(v7143)
  t536 = (v7168 & 0x7fffffff)
  t537 = (v7153 & 0x7fffffff)
  t538 = extract<31:0>(v7198)
  t539 = (v7205 & 0x7fffffff)
  t540 = -(v7179)
  t541 = (v7225 & 0x7fffffff)
  t542 = -(extract<31:0>(v7268))
  t543 = (0x7fffffff & v7296)
  t544 = (v7305 - v7280)
  t545 = extract<63:56>(v7403)
  t546 = extract<55:48>(v7403)
  t547 = extract<47:40>(v7403)
  t548 = extract<39:32>(v7403)
  t549 = extract<31:24>(v7403)
  t550 = extract<23:16>(v7403)
  t551 = extract<15:8>(v7403)
  t552 = extract<63:56>(v6932)
  t553 = extract<55:48>(v6932)
  t554 = extract<47:40>(v6932)
  t555 = extract<39:32>(v6932)
  t556 = extract<31:24>(v6932)
  t557 = extract<23:16>(v6932)
  t558 = extract<15:8>(v6932)
  t559 = extract<63:56>(v7131)
  t560 = extract<55:48>(v7131)
  t561 = extract<47:40>(v7131)
  t562 = extract<39:32>(v7131)
  t563 = extract<31:24>(v7131)
  t564 = extract<23:16>(v7131)
  t565 = extract<15:8>(v7131)
  t566 = (v7228 + extract<31:0>(v7268))
  t567 = -(v7440)
  t568 = (v7449 & 0x7fffffff)
  t569 = (extract<7:0>(v7327) - ((((((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0) & ((v7463 == 1) ? 0x1 : 0x0)) | (((~(v7395) & ~(v7399)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7327)))
  t570 = zext<?>(v7524)
  t571 = extract<63:56>(v7535)
  t572 = extract<55:48>(v7535)
  t573 = extract<47:40>(v7535)
  t574 = extract<39:32>(v7535)
  t575 = extract<31:24>(v7535)
  t576 = extract<23:16>(v7535)
  t577 = extract<15:8>(v7535)
  t578 = extract<63:56>(v7544)
  t579 = extract<55:48>(v7544)
  t580 = extract<47:40>(v7544)
  t581 = extract<39:32>(v7544)
  t582 = extract<31:24>(v7544)
  t583 = extract<23:16>(v7544)
  t584 = extract<15:8>(v7544)
  t585 = extract<63:56>(v7580)
  t586 = extract<55:48>(v7580)
  t587 = extract<47:40>(v7580)
  t588 = extract<39:32>(v7580)
  t589 = extract<31:24>(v7580)
  t590 = extract<23:16>(v7580)
  t591 = extract<15:8>(v7580)
  t592 = extract<63:56>(v7624)
  t593 = extract<55:48>(v7624)
  t594 = extract<47:40>(v7624)
  t595 = extract<39:32>(v7624)
  t596 = extract<31:24>(v7624)
  t597 = extract<23:16>(v7624)
  t598 = extract<15:8>(v7624)
  t599 = extract<63:56>(v7670)
  t600 = extract<55:48>(v7670)
  t601 = extract<47:40>(v7670)
  t602 = extract<39:32>(v7670)
  t603 = extract<31:24>(v7670)
  t604 = extract<23:16>(v7670)
  t605 = extract<15:8>(v7670)
  t606 = extract<63:56>(v7713)
  t607 = extract<55:48>(v7713)
  t608 = extract<47:40>(v7713)
  t609 = extract<39:32>(v7713)
  t610 = extract<31:24>(v7713)
  t611 = extract<23:16>(v7713)
  t612 = extract<15:8>(v7713)
  t613 = extract<63:56>(v7742)
  t614 = extract<55:48>(v7742)
  t615 = extract<47:40>(v7742)
  t616 = extract<39:32>(v7742)
  t617 = extract<31:24>(v7742)
  t618 = extract<23:16>(v7742)
  t619 = extract<15:8>(v7742)
  t620 = extract<63:56>(v7765)
  t621 = extract<55:48>(v7765)
  t622 = extract<47:40>(v7765)
  t623 = extract<39:32>(v7765)
  t624 = extract<31:24>(v7765)
  t625 = extract<23:16>(v7765)
  t626 = extract<15:8>(v7765)
  t627 = extract<63:56>(v7808)
  t628 = extract<55:48>(v7808)
  t629 = extract<47:40>(v7808)
  t630 = extract<39:32>(v7808)
  t631 = extract<31:24>(v7808)
  t632 = extract<23:16>(v7808)
  t633 = extract<15:8>(v7808)
  t634 = extract<63:56>(v7843)
  t635 = extract<55:48>(v7843)
  t636 = extract<47:40>(v7843)
  t637 = extract<39:32>(v7843)
  t638 = extract<31:24>(v7843)
  t639 = extract<23:16>(v7843)
  t640 = extract<15:8>(v7843)
  t641 = extract<63:56>(v8112)
  t642 = extract<55:48>(v8112)
  t643 = extract<47:40>(v8112)
  t644 = extract<39:32>(v8112)
  t645 = extract<31:24>(v8112)
  t646 = extract<23:16>(v8112)
  t647 = extract<15:8>(v8112)
  t648 = extract<63:56>(v8187)
  t649 = extract<55:48>(v8187)
  t650 = extract<47:40>(v8187)
  t651 = extract<39:32>(v8187)
  t652 = extract<31:24>(v8187)
  t653 = extract<23:16>(v8187)
  t654 = extract<15:8>(v8187)
  t655 = extract<63:56>(v8229)
  t656 = extract<55:48>(v8229)
  t657 = extract<47:40>(v8229)
  t658 = extract<39:32>(v8229)
  t659 = extract<31:24>(v8229)
  t660 = extract<23:16>(v8229)
  t661 = extract<15:8>(v8229)
  t662 = extract<63:56>(v8282)
  t663 = extract<55:48>(v8282)
  t664 = extract<47:40>(v8282)
  t665 = extract<39:32>(v8282)
  t666 = extract<31:24>(v8282)
  t667 = extract<23:16>(v8282)
  t668 = extract<15:8>(v8282)
  t669 = extract<63:56>(v8337)
  t670 = extract<55:48>(v8337)
  t671 = extract<47:40>(v8337)
  t672 = extract<39:32>(v8337)
  t673 = extract<31:24>(v8337)
  t674 = extract<23:16>(v8337)
  t675 = extract<15:8>(v8337)
  t676 = extract<63:56>(v8386)
  t677 = extract<55:48>(v8386)
  t678 = extract<47:40>(v8386)
  t679 = extract<39:32>(v8386)
  t680 = extract<31:24>(v8386)
  t681 = extract<23:16>(v8386)
  t682 = extract<15:8>(v8386)
  t683 = extract<63:56>(v8431)
  t684 = extract<55:48>(v8431)
  t685 = extract<47:40>(v8431)
  t686 = extract<39:32>(v8431)
  t687 = extract<31:24>(v8431)
  t688 = extract<23:16>(v8431)
  t689 = extract<15:8>(v8431)
  t690 = extract<63:56>(v8474)
  t691 = extract<55:48>(v8474)
  t692 = extract<47:40>(v8474)
  t693 = extract<39:32>(v8474)
  t694 = extract<31:24>(v8474)
  t695 = extract<23:16>(v8474)
  t696 = extract<15:8>(v8474)
  t697 = extract<7:0>(v8623)
  t698 = (0x2 * extract<7:0>(v8623))
  t699 = (0x3 * extract<7:0>(v8623))
  t700 = (0x4 * extract<7:0>(v8623))
  t701 = (0x5 * extract<7:0>(v8623))
  t702 = (0x6 * extract<7:0>(v8623))
  t703 = (0x7 * extract<7:0>(v8623))
  t704 = (0x8 * extract<7:0>(v8623))
  t705 = (0x9 * extract<7:0>(v8623))
  t706 = (0xa * extract<7:0>(v8623))
  t707 = (0xb * extract<7:0>(v8623))
  t708 = (0xc * extract<7:0>(v8623))
  t709 = (0xd * extract<7:0>(v8623))
  t710 = (0xe * extract<7:0>(v8623))
  t711 = (0xf * extract<7:0>(v8623))
  t712 = (0x10 * extract<7:0>(v8623))
  t713 = (0x11 * extract<7:0>(v8623))
  t714 = (0x12 * extract<7:0>(v8623))
  t715 = (0x13 * extract<7:0>(v8623))
  t716 = (0x14 * extract<7:0>(v8623))
  t717 = (0x15 * extract<7:0>(v8623))
  t718 = (0x16 * extract<7:0>(v8623))
  t719 = (0x17 * extract<7:0>(v8623))
  t720 = (0x18 * extract<7:0>(v8623))
  t721 = (0x19 * extract<7:0>(v8623))
  t722 = (0x1a * extract<7:0>(v8623))
  t723 = (0x1b * extract<7:0>(v8623))
  t724 = (0x1c * extract<7:0>(v8623))
  t725 = (0x1d * extract<7:0>(v8623))
  t726 = (0x1e * extract<7:0>(v8623))
  t727 = (0x1f * extract<7:0>(v8623))
  t728 = (0x20 * extract<7:0>(v8623))
  t729 = (0x21 * extract<7:0>(v8623))
  t730 = (0x22 * extract<7:0>(v8623))
  t731 = (0x23 * extract<7:0>(v8623))
  t732 = (0x24 * extract<7:0>(v8623))
  t733 = (0x25 * extract<7:0>(v8623))
  t734 = (0x26 * extract<7:0>(v8623))
  t735 = (0x27 * extract<7:0>(v8623))
  t736 = (0x28 * extract<7:0>(v8623))
  t737 = (0x29 * extract<7:0>(v8623))
  t738 = (0x2a * extract<7:0>(v8623))
  t739 = (0x2b * extract<7:0>(v8623))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14299f9d3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141daff9d: mov rbp, rsp
    rbp = v2783;

    // 0x141daffa7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141daffb2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141daffbb: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141daffd3: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141daffdb: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x141db0002: mov r8, rdx
    r8 = v2887;

    // 0x141db000c: mov rdx, rax
    rdx = v2891;

    // 0x141db000f: mov r15, rax
    r15 = v2891;

    // 0x141db0015: mov rax, rdx
    rax = v2897;

    // 0x141db0028: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141db0034: imul rsi, r8
    rsi = v2917;

    // 0x141db0038: mov rax, r8
    rax = v2889;

    // 0x141db0042: mov r8, rdi
    r8 = v2857;

    // 0x141db004f: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141db005e: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141db0066: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141db0075: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141db0081: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141db0090: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141db009c: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141db00ab: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141db00ba: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141db00c9: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141db00d8: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x141db0116: imul rsi, rax
    rsi = v3150;

    // 0x141db013e: mov r14, rdi
    r14 = v3193;

    // 0x141db014e: mov rdi, r10
    rdi = v2997;

    // 0x141db0174: add rcx, rdx
    rcx = v3258;

    // 0x141db01b5: setb bl
    rbx = t1;

    // 0x141db01b8: mov rcx, r15
    rcx = v2895;

    // 0x141db01be: mov rsi, rcx
    rsi = v3335;

    // 0x141db01d1: or bl, r14b
    rbx = t1;

    // 0x141db01de: add rdx, r8
    rdx = v3376;

    // 0x141db020b: mov rbx, r9
    rbx = v2859;

    // 0x141db020e: mov r8, rcx
    r8 = v3335;

    // 0x141db0228: add rax, r9
    rax = v3454;

    // 0x141db023c: mov r8, rcx
    r8 = v3335;

    // 0x141db0256: add rax, r9
    rax = v3514;

    // 0x141db0281: mov r8, r11
    r8 = v3280;

    // 0x141db02c3: or rax, rdi
    rax = v3584;

    // 0x141db02ef: mov rdi, rax
    rdi = v3680;

    // 0x141db02ff: add rdi, rdx
    rdi = v3752;

    // 0x141db0302: mov r8, rdi
    r8 = v3760;

    // 0x141db0322: imul rdi, qword ptr [rbp - 0x18]
    rdi = v3789;

    // 0x141db0347: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3828;

    // 0x141db037e: add rdi, rsi
    rdi = v3894;

    // 0x141db038d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3012;

    // 0x141db0391: mov r10, rsi
    r10 = v3938;

    // 0x141db03a5: mov rax, r13
    rax = v3963;

    // 0x141db03b3: mov rcx, r9
    rcx = v3976;

    // 0x141db03c5: add rcx, rdx
    rcx = v3989;

    // 0x141db03cf: mov r12, rcx
    r12 = v4004;

    // 0x141db03d2: add rcx, rax
    rcx = v3969;

    // 0x141db042a: mov rdi, rcx
    rdi = v4025;

    // 0x141db043b: mov rax, rcx
    rax = v4025;

    // 0x141db0487: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3012;

    // 0x141db049b: mov rdx, r11
    rdx = v4077;

    // 0x141db050a: mov rax, qword ptr [rbp - 0xe8]
    rax = v2857;

    // 0x141db0511: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4050;

    // 0x141db0532: mov r13, qword ptr [rbp - 0x70]
    r13 = v3428;

    // 0x141db053c: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4563;

    // 0x141db0566: add rax, rsi
    rax = v4622;

    // 0x141db057a: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3103;

    // 0x141db0581: mov r8, r10
    r8 = v4655;

    // 0x141db058b: mov rdx, r8
    rdx = v4666;

    // 0x141db0599: mov rdi, r8
    rdi = v4666;

    // 0x141db05b7: mov r9, r10
    r9 = v4655;

    // 0x141db05c1: mov rdx, r9
    rdx = v4738;

    // 0x141db05c8: mov rsi, r9
    rsi = v4738;

    // 0x141db05f6: mov r8, r10
    r8 = v4655;

    // 0x141db0600: mov rdx, r8
    rdx = v4810;

    // 0x141db0607: mov r9, r8
    r9 = v4810;

    // 0x141db0635: mov r9, r10
    r9 = v4655;

    // 0x141db0638: mov r11, r10
    r11 = v4655;

    // 0x141db0642: mov rdx, r9
    rdx = v4883;

    // 0x141db0649: mov r10, r9
    r10 = v4883;

    // 0x141db0680: mov r9, r11
    r9 = v4874;

    // 0x141db068a: mov rdx, r9
    rdx = v4970;

    // 0x141db0691: mov r10, r9
    r10 = v4970;

    // 0x141db06a8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3462;

    // 0x141db06ac: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3077;

    // 0x141db06d8: mov r11, rax
    r11 = v5052;

    // 0x141db06e9: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2984;

    // 0x141db06f0: mov r8, rbx
    r8 = v5074;

    // 0x141db06f3: xor r8, rsi
    r8 = t2;

    // 0x141db06f6: imul r8, rsi
    r8 = t3;

    // 0x141db06fa: mov rdx, r8
    rdx = v5085;

    // 0x141db06fd: shr rdx, 0x3c
    rdx = t4;

    // 0x141db0708: mov rdi, r8
    rdi = v5085;

    // 0x141db070d: shr rdi, cl
    rdi = t5;

    // 0x141db0710: mov ecx, edx
    rcx = t6;

    // 0x141db0712: shr rdi, cl
    rdi = t7;

    // 0x141db0715: xor rdi, r8
    rdi = t8;

    // 0x141db0718: imul rdi, rsi
    rdi = t9;

    // 0x141db0726: mov r9, rbx
    r9 = v5074;

    // 0x141db0729: xor r9, r8
    r9 = t10;

    // 0x141db072c: imul r9, r8
    r9 = t11;

    // 0x141db0730: mov rdx, r9
    rdx = v5158;

    // 0x141db0733: shr rdx, 0x3c
    rdx = t12;

    // 0x141db0737: mov rsi, r9
    rsi = v5158;

    // 0x141db073c: shr rsi, cl
    rsi = t13;

    // 0x141db073f: mov ecx, edx
    rcx = t14;

    // 0x141db0741: shr rsi, cl
    rsi = t15;

    // 0x141db0744: xor rsi, r9
    rsi = t16;

    // 0x141db0747: imul rsi, r8
    rsi = t17;

    // 0x141db074b: xor rdi, rsi
    rdi = t18;

    // 0x141db0758: xor r8, rdi
    r8 = t19;

    // 0x141db0765: mov r9, rbx
    r9 = v5074;

    // 0x141db0768: xor r9, rdi
    r9 = t20;

    // 0x141db076b: imul r9, rdi
    r9 = t21;

    // 0x141db076f: mov rdx, r9
    rdx = v5230;

    // 0x141db0772: shr rdx, 0x3c
    rdx = t22;

    // 0x141db0776: mov r10, r9
    r10 = v5230;

    // 0x141db077b: shr r10, cl
    r10 = t23;

    // 0x141db077e: mov ecx, edx
    rcx = t24;

    // 0x141db0780: shr r10, cl
    r10 = t25;

    // 0x141db0783: xor r10, r9
    r10 = t26;

    // 0x141db0786: imul r10, rdi
    r10 = t27;

    // 0x141db078a: xor r10, rsi
    r10 = t28;

    // 0x141db0797: xor rcx, r10
    rcx = t29;

    // 0x141db07a1: mov r11, qword ptr [rbp - 0x18]
    r11 = v2889;

    // 0x141db07b6: sub rdi, r15
    rdi = v5317;

    // 0x141db07b9: imul rdi, rdx
    rdi = v5319;

    // 0x141db07bd: or rcx, r8
    rcx = t30;

    // 0x141db07c0: sete r14b
    r14 = t31;

    // 0x141db07ce: mov r9, rbx
    r9 = v5074;

    // 0x141db07d1: xor r9, r8
    r9 = t32;

    // 0x141db07d4: imul r9, r8
    r9 = t33;

    // 0x141db07d8: mov rdx, r9
    rdx = v5351;

    // 0x141db07db: shr rdx, 0x3c
    rdx = t34;

    // 0x141db07df: mov r10, r9
    r10 = v5351;

    // 0x141db07e4: shr r10, cl
    r10 = t35;

    // 0x141db07e7: mov ecx, edx
    rcx = t36;

    // 0x141db07e9: shr r10, cl
    r10 = t37;

    // 0x141db07f6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3522;

    // 0x141db0802: xor r10, r9
    r10 = t38;

    // 0x141db0805: imul r10, r8
    r10 = t39;

    // 0x141db0809: mov r8, r11
    r8 = v5297;

    // 0x141db080c: and r8b, r14b
    r8 = t40;

    // 0x141db080f: xor r10, rsi
    r10 = t41;

    // 0x141db0824: sete dl
    rdx = t42;

    // 0x141db0827: movzx ecx, r8b
    rcx = t43;

    // 0x141db082b: and edx, ecx
    rdx = t44;

    // 0x141db082d: mov r10, rdx
    r10 = v5441;

    // 0x141db083e: mov r9, rbx
    r9 = v5074;

    // 0x141db0841: xor r9, r8
    r9 = t45;

    // 0x141db0844: imul r9, r8
    r9 = t46;

    // 0x141db0848: mov rdx, r9
    rdx = v5472;

    // 0x141db084b: shr rdx, 0x3c
    rdx = t47;

    // 0x141db084f: mov r11, r9
    r11 = v5472;

    // 0x141db0854: shr r11, cl
    r11 = t48;

    // 0x141db0857: mov ecx, edx
    rcx = t49;

    // 0x141db0859: shr r11, cl
    r11 = t50;

    // 0x141db085c: xor r11, r9
    r11 = t51;

    // 0x141db085f: imul r11, r8
    r11 = t52;

    // 0x141db0863: xor r11, rsi
    r11 = t53;

    // 0x141db086a: add rdi, r15
    rdi = v5327;

    // 0x141db086d: mov rax, r11
    rax = v5517;

    // 0x141db0870: sub rax, rdi
    rax = t54;

    // 0x141db087d: add r12, rax
    r12 = t55;

    // 0x141db0880: imul r12, r10
    r12 = t56;

    // 0x141db0884: add r12, rdi
    r12 = t57;

    // 0x141db0891: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3077;

    // 0x141db0898: mov r8, r9
    r8 = v5577;

    // 0x141db089b: xor r8, rsi
    r8 = t58;

    // 0x141db089e: imul r8, rsi
    r8 = t59;

    // 0x141db08a2: mov rdx, r8
    rdx = v5588;

    // 0x141db08a5: shr rdx, 0x3c
    rdx = t60;

    // 0x141db08b0: mov rdi, r8
    rdi = v5588;

    // 0x141db08b5: shr rdi, cl
    rdi = t61;

    // 0x141db08b8: mov ecx, edx
    rcx = t62;

    // 0x141db08ba: shr rdi, cl
    rdi = t63;

    // 0x141db08bd: xor rdi, r8
    rdi = t64;

    // 0x141db08c0: imul rdi, rsi
    rdi = t65;

    // 0x141db08ce: mov r8, r9
    r8 = v5577;

    // 0x141db08d1: mov r10, r9
    r10 = v5577;

    // 0x141db08d4: xor r8, rsi
    r8 = t66;

    // 0x141db08d7: imul r8, rsi
    r8 = t67;

    // 0x141db08db: mov rdx, r8
    rdx = v5663;

    // 0x141db08de: shr rdx, 0x3c
    rdx = t68;

    // 0x141db08e2: mov r9, r8
    r9 = v5663;

    // 0x141db08e7: shr r9, cl
    r9 = t69;

    // 0x141db08ea: mov ecx, edx
    rcx = t70;

    // 0x141db08ec: shr r9, cl
    r9 = t71;

    // 0x141db08ef: xor r9, r8
    r9 = t72;

    // 0x141db08f2: imul r9, rsi
    r9 = t73;

    // 0x141db08f6: xor r9, rdi
    r9 = t74;

    // 0x141db0903: xor rsi, r9
    rsi = t75;

    // 0x141db0910: mov r9, r10
    r9 = v5654;

    // 0x141db0913: mov r14, r10
    r14 = v5654;

    // 0x141db0916: xor r9, r8
    r9 = t76;

    // 0x141db0919: imul r9, r8
    r9 = t77;

    // 0x141db091d: mov rdx, r9
    rdx = v5737;

    // 0x141db0920: shr rdx, 0x3c
    rdx = t78;

    // 0x141db0924: mov r10, r9
    r10 = v5737;

    // 0x141db0929: shr r10, cl
    r10 = t79;

    // 0x141db092c: mov ecx, edx
    rcx = t80;

    // 0x141db092e: shr r10, cl
    r10 = t81;

    // 0x141db0931: xor r10, r9
    r10 = t82;

    // 0x141db0934: imul r10, r8
    r10 = t83;

    // 0x141db0938: xor r10, rdi
    r10 = t84;

    // 0x141db0945: xor rcx, r10
    rcx = t85;

    // 0x141db094b: mov r15, qword ptr [rbp - 0x10]
    r15 = v3308;

    // 0x141db095c: sub r8, r12
    r8 = t86;

    // 0x141db0966: imul r8, rdx
    r8 = v5811;

    // 0x141db096a: mov r13, r8
    r13 = v5832;

    // 0x141db096d: or rcx, rsi
    rcx = t87;

    // 0x141db0970: sete sil
    rsi = t88;

    // 0x141db097e: mov r9, r14
    r9 = v5728;

    // 0x141db0981: xor r9, r8
    r9 = t89;

    // 0x141db0984: imul r9, r8
    r9 = t90;

    // 0x141db0988: mov rdx, r9
    rdx = v5858;

    // 0x141db098b: shr rdx, 0x3c
    rdx = t91;

    // 0x141db098f: mov r10, r9
    r10 = v5858;

    // 0x141db0994: shr r10, cl
    r10 = t92;

    // 0x141db0997: mov ecx, edx
    rcx = t93;

    // 0x141db0999: shr r10, cl
    r10 = t94;

    // 0x141db099c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3038;

    // 0x141db09a7: mov r11, qword ptr [rbp - 0x38]
    r11 = v4033;

    // 0x141db09af: and sil, r15b
    rsi = t95;

    // 0x141db09b2: xor r10, r9
    r10 = t96;

    // 0x141db09b5: imul r10, r8
    r10 = t97;

    // 0x141db09b9: xor r10, rdi
    r10 = t98;

    // 0x141db09cb: sete dl
    rdx = t99;

    // 0x141db09ce: mov r11, rdx
    r11 = v5947;

    // 0x141db09db: mov r9, r14
    r9 = v5728;

    // 0x141db09de: xor r9, r8
    r9 = t100;

    // 0x141db09e1: imul r9, r8
    r9 = t101;

    // 0x141db09e5: mov rdx, r9
    rdx = v5962;

    // 0x141db09e8: shr rdx, 0x3c
    rdx = t102;

    // 0x141db09ec: mov r10, r9
    r10 = v5962;

    // 0x141db09f1: shr r10, cl
    r10 = t103;

    // 0x141db09f4: mov ecx, edx
    rcx = t104;

    // 0x141db09f6: shr r10, cl
    r10 = t105;

    // 0x141db09f9: movzx eax, sil
    rax = t106;

    // 0x141db09fd: and r11d, eax
    r11 = t107;

    // 0x141db0a00: mov r14, r11
    r14 = v6001;

    // 0x141db0a07: xor r10, r9
    r10 = t108;

    // 0x141db0a0a: imul r10, r8
    r10 = t109;

    // 0x141db0a0e: xor r10, rdi
    r10 = t110;

    // 0x141db0a18: mov rax, r10
    rax = v6032;

    // 0x141db0a1b: sub rax, r12
    rax = t111;

    // 0x141db0a1e: sub rax, r13
    rax = t112;

    // 0x141db0a21: mov r15, r13
    r15 = v5836;

    // 0x141db0a35: add r13, rax
    r13 = t113;

    // 0x141db0a42: mov rsi, rbx
    rsi = v5074;

    // 0x141db0a45: xor rsi, r8
    rsi = t114;

    // 0x141db0a48: imul rsi, r8
    rsi = t115;

    // 0x141db0a4c: mov rdx, rsi
    rdx = v6102;

    // 0x141db0a4f: shr rdx, 0x3c
    rdx = t116;

    // 0x141db0a53: mov r11, qword ptr [rbp - 0x70]
    r11 = v3428;

    // 0x141db0a5e: mov rdi, rsi
    rdi = v6102;

    // 0x141db0a63: shr rdi, cl
    rdi = t117;

    // 0x141db0a66: mov ecx, edx
    rcx = t118;

    // 0x141db0a68: shr rdi, cl
    rdi = t119;

    // 0x141db0a6b: xor rdi, rsi
    rdi = t120;

    // 0x141db0a78: mov r10, rbx
    r10 = v5074;

    // 0x141db0a7b: xor r10, r9
    r10 = t121;

    // 0x141db0a7e: imul r10, r9
    r10 = t122;

    // 0x141db0a82: mov rdx, r10
    rdx = v6173;

    // 0x141db0a85: shr rdx, 0x3c
    rdx = t123;

    // 0x141db0a89: mov rsi, r10
    rsi = v6173;

    // 0x141db0a8e: shr rsi, cl
    rsi = t124;

    // 0x141db0a91: mov ecx, edx
    rcx = t125;

    // 0x141db0a93: shr rsi, cl
    rsi = t126;

    // 0x141db0a96: imul rdi, r8
    rdi = t127;

    // 0x141db0a9a: xor rsi, r10
    rsi = t128;

    // 0x141db0a9d: imul rsi, r9
    rsi = t129;

    // 0x141db0aa1: xor rdi, rsi
    rdi = t130;

    // 0x141db0aae: mov r9, rbx
    r9 = v5074;

    // 0x141db0ab1: xor r9, r8
    r9 = t131;

    // 0x141db0ab4: imul r9, r8
    r9 = t132;

    // 0x141db0ab8: mov rdx, r9
    rdx = v6240;

    // 0x141db0abb: shr rdx, 0x3c
    rdx = t133;

    // 0x141db0abf: mov r10, r9
    r10 = v6240;

    // 0x141db0ac4: shr r10, cl
    r10 = t134;

    // 0x141db0ac7: mov ecx, edx
    rcx = t135;

    // 0x141db0ac9: shr r10, cl
    r10 = t136;

    // 0x141db0ad6: xor rcx, rdi
    rcx = t137;

    // 0x141db0ad9: xor r10, r9
    r10 = t138;

    // 0x141db0adc: imul r10, r8
    r10 = t139;

    // 0x141db0ae0: xor r10, rsi
    r10 = t140;

    // 0x141db0aed: xor rdx, r10
    rdx = t141;

    // 0x141db0af0: imul r13, r14
    r13 = t142;

    // 0x141db0af7: mov r10, qword ptr [rbp - 0x28]
    r10 = v3195;

    // 0x141db0afe: lea rdi, [r15 + r13]
    rdi = t143;

    // 0x141db0b02: add rdi, r12
    rdi = t144;

    // 0x141db0b0f: sub r8, rdi
    r8 = t145;

    // 0x141db0b1e: or rdx, rcx
    rdx = t146;

    // 0x141db0b21: sete r9b
    r9 = t147;

    // 0x141db0b2f: mov r14, rbx
    r14 = v5074;

    // 0x141db0b32: xor r14, r11
    r14 = t148;

    // 0x141db0b35: imul r14, r11
    r14 = t149;

    // 0x141db0b39: mov rdx, r14
    rdx = v6382;

    // 0x141db0b3c: shr rdx, 0x3c
    rdx = t150;

    // 0x141db0b40: mov r15, r14
    r15 = v6382;

    // 0x141db0b45: shr r15, cl
    r15 = t151;

    // 0x141db0b48: mov ecx, edx
    rcx = t152;

    // 0x141db0b4a: shr r15, cl
    r15 = t153;

    // 0x141db0b50: xor r15, r14
    r15 = t154;

    // 0x141db0b53: imul r15, r11
    r15 = t155;

    // 0x141db0b57: xor r15, rsi
    r15 = t156;

    // 0x141db0b6c: sete dl
    rdx = t157;

    // 0x141db0b75: mov r11, rdx
    r11 = v6457;

    // 0x141db0b82: xor rbx, r9
    rbx = t158;

    // 0x141db0b85: imul rbx, r9
    rbx = t159;

    // 0x141db0b89: mov rdx, rbx
    rdx = v6475;

    // 0x141db0b8c: shr rdx, 0x3c
    rdx = t160;

    // 0x141db0b90: mov r10, rbx
    r10 = v6475;

    // 0x141db0b95: shr r10, cl
    r10 = t161;

    // 0x141db0b98: mov ecx, edx
    rcx = t162;

    // 0x141db0b9a: shr r10, cl
    r10 = t163;

    // 0x141db0b9d: xor r10, rbx
    r10 = t164;

    // 0x141db0ba0: imul r10, r9
    r10 = t165;

    // 0x141db0ba4: xor r10, rsi
    r10 = t166;

    // 0x141db0ba7: sub r10, r12
    r10 = t167;

    // 0x141db0baa: sub r10, qword ptr [rbp - 0x100]
    r10 = t168;

    // 0x141db0bb1: sub r10, r13
    r10 = t169;

    // 0x141db0bb4: sub r10, r8
    r10 = v6543;

    // 0x141db0bc1: add rax, r10
    rax = t170;

    // 0x141db0bc4: add rdi, qword ptr [rbp - 0xf0]
    rdi = t171;

    // 0x141db0bcb: add rdi, r8
    rdi = v6569;

    // 0x141db0bd8: add rcx, rdi
    rcx = t172;

    // 0x141db0bdf: mov rdi, r11
    rdi = v6464;

    // 0x141db0be2: add rcx, rax
    rcx = v6587;

    // 0x141db0be9: mov r14, qword ptr [rbp - 0x70]
    r14 = v3428;

    // 0x141db0bf6: mov rax, qword ptr [rbp - 0x60]
    rax = v3118;

    // 0x141db0bfd: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2818;

    // 0x141db0c01: sub rsi, rax
    rsi = v6648;

    // 0x141db0c04: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5441;

    // 0x141db0c08: or rdx, qword ptr [rbp - 0x48]
    rdx = t173;

    // 0x141db0c0c: mov rcx, rdx
    rcx = v6660;

    // 0x141db0c0f: mov r12, rdx
    r12 = v6660;

    // 0x141db0c16: imul rcx, rsi
    rcx = t174;

    // 0x141db0c1a: add rax, rcx
    rax = v6682;

    // 0x141db0c1d: mov r13, qword ptr [rbp - 0x58]
    r13 = v3038;

    // 0x141db0c21: sub r13, rax
    r13 = t175;

    // 0x141db0c24: mov r11, qword ptr [rbp - 0x40]
    r11 = v5819;

    // 0x141db0c28: imul r13, r11
    r13 = v6696;

    // 0x141db0c2c: add rcx, r13
    rcx = t176;

    // 0x141db0c2f: sub rsi, rcx
    rsi = t177;

    // 0x141db0c32: mov rdx, rsi
    rdx = v6718;

    // 0x141db0c35: mov r8, rsi
    r8 = v6718;

    // 0x141db0c38: mov r15, qword ptr [rbp - 0x38]
    r15 = v6001;

    // 0x141db0c3c: imul rdx, r15
    rdx = t178;

    // 0x141db0c40: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3280;

    // 0x141db0c54: mov r9, qword ptr [rbp - 0x88]
    r9 = v3604;

    // 0x141db0c66: or rcx, r9
    rcx = v6748;

    // 0x141db0c6f: mov r9, qword ptr [rbp - 0x130]
    r9 = v3694;

    // 0x141db0c85: mov r10, qword ptr [rbp - 0x128]
    r10 = v3917;

    // 0x141db0c8c: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4634;

    // 0x141db0ca4: add r13, rax
    r13 = t179;

    // 0x141db0caf: sub rcx, r13
    rcx = t180;

    // 0x141db0cb2: add rcx, rax
    rcx = v6855;

    // 0x141db0cb5: sub rcx, rdx
    rcx = t181;

    // 0x141db0cb8: sub r8, rdx
    r8 = t182;

    // 0x141db0cbb: add r13, rdx
    r13 = t183;

    // 0x141db0cbe: mov r9, qword ptr [rbp - 0x30]
    r9 = v6345;

    // 0x141db0cc6: sub r8, rcx
    r8 = v6879;

    // 0x141db0cc9: add r13, rcx
    r13 = v6887;

    // 0x141db0cd7: add r13, r8
    r13 = v6909;

    // 0x141db0ce4: mov rsi, r14
    rsi = v6620;

    // 0x141db0cfb: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2831;

    // 0x141db0d02: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2925;

    // 0x141db0d09: sub r14, rdx
    r14 = t184;

    // 0x141db0d0c: mov rax, r12
    rax = v6669;

    // 0x141db0d0f: imul rax, r14
    rax = t185;

    // 0x141db0d13: sub rcx, rdx
    rcx = t186;

    // 0x141db0d16: add rdx, rax
    rdx = t187;

    // 0x141db0d19: sub rcx, rax
    rcx = t188;

    // 0x141db0d1c: imul rcx, r11
    rcx = v7006;

    // 0x141db0d20: add rax, rcx
    rax = t189;

    // 0x141db0d23: sub r14, rax
    r14 = t190;

    // 0x141db0d33: sub rax, rdx
    rax = t191;

    // 0x141db0d36: add rdx, rcx
    rdx = t192;

    // 0x141db0d39: sub rax, rcx
    rax = t193;

    // 0x141db0d3c: mov rcx, r14
    rcx = v7026;

    // 0x141db0d3f: imul rcx, r15
    rcx = t194;

    // 0x141db0d43: sub rax, rcx
    rax = t195;

    // 0x141db0d50: add rsi, rax
    rsi = t196;

    // 0x141db0d53: add rdx, rcx
    rdx = t197;

    // 0x141db0d56: sub r14, rcx
    r14 = t198;

    // 0x141db0d5d: add rdx, rsi
    rdx = v7091;

    // 0x141db0d60: sub r14, rsi
    r14 = v7099;

    // 0x141db0d67: add r14, rdx
    r14 = v7111;

    // 0x141db0d6a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3118;

    // 0x141db0d70: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3064;

    // 0x141db0d77: or ecx, edx
    rcx = t199;

    // 0x141db0d79: lea eax, [rdi + rdx]
    rax = t200;

    // 0x141db0d7c: mov r10d, eax
    r10 = t200;

    // 0x141db0d86: mov esi, edx
    rsi = t201;

    // 0x141db0d88: and esi, ebx
    rsi = t202;

    // 0x141db0d8a: and r10d, ebx
    r10 = t203;

    // 0x141db0d8f: mov rcx, rdx
    rcx = v7143;

    // 0x141db0d92: mov r12, rdx
    r12 = v7143;

    // 0x141db0d95: shr rcx, 0x1f
    rcx = t204;

    // 0x141db0d99: mov r9d, ecx
    r9 = t205;

    // 0x141db0d9c: and r9d, ebx
    r9 = t206;

    // 0x141db0d9f: mov r8, rdi
    r8 = v7139;

    // 0x141db0da6: lea r15d, [r8 + rcx]
    r15 = t207;

    // 0x141db0daa: or ecx, r8d
    rcx = t208;

    // 0x141db0dba: seta sil
    rsi = t209;

    // 0x141db0dbe: add r15d, edx
    r15 = t207;

    // 0x141db0dc1: mov r11d, r15d
    r11 = t207;

    // 0x141db0dc4: and r11d, ebx
    r11 = t210;

    // 0x141db0dca: sub r15d, esi
    r15 = t211;

    // 0x141db0dcd: and ebx, r15d
    rbx = t212;

    // 0x141db0dd0: shl r15, 0x1f
    r15 = t213;

    // 0x141db0dd4: or rax, r15
    rax = v7313;

    // 0x141db0dd7: shr r12, 0x3e
    r12 = t214;

    // 0x141db0de2: mov r15, rdi
    r15 = v7334;

    // 0x141db0de5: or r10b, r12b
    r10 = t215;

    // 0x141db0deb: seta r9b
    r9 = t216;

    // 0x141db0e06: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2673;

    // 0x141db0e0d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6601;

    // 0x141db0e1c: seta bl
    rbx = t217;

    // 0x141db0e1f: add ecx, esi
    rcx = t218;

    // 0x141db0e21: neg ecx
    rcx = t219;

    // 0x141db0e29: sete cl
    rcx = t220;

    // 0x141db0e2c: mov r8, r15
    r8 = v7343;

    // 0x141db0e2f: add r8b, r12b
    r8 = t215;

    // 0x141db0e32: add r8b, dl
    r8 = t215;

    // 0x141db0e35: and sil, cl
    rsi = t221;

    // 0x141db0e38: or sil, bl
    rsi = t222;

    // 0x141db0e3b: add sil, r10b
    rsi = t223;

    // 0x141db0e3e: sub r8b, sil
    r8 = t224;

    // 0x141db0e4b: and rcx, rax
    rcx = t225;

    // 0x141db0e4e: movzx eax, r8b
    rax = t226;

    // 0x141db0e52: shl rax, 0x3e
    rax = t227;

    // 0x141db0e56: or rcx, rax
    rcx = t228;

    // 0x141db0e59: mov rax, qword ptr [rbp - 0xb8]
    rax = v2999;

    // 0x141db0e60: sub rax, rcx
    rax = t229;

    // 0x141db0e63: mov rdx, rcx
    rdx = v7535;

    // 0x141db0e74: mov rcx, rax
    rcx = v7544;

    // 0x141db0e77: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6660;

    // 0x141db0e7b: imul rcx, rdi
    rcx = t230;

    // 0x141db0e8d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3428;

    // 0x141db0e94: sub rax, rdx
    rax = t231;

    // 0x141db0e97: sub rax, rcx
    rax = t232;

    // 0x141db0ea4: add rcx, rax
    rcx = t233;

    // 0x141db0eb8: sub rax, qword ptr [rbp - 0x78]
    rax = v7645;

    // 0x141db0ec9: imul rcx, rdi
    rcx = t234;

    // 0x141db0ed4: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3090;

    // 0x141db0edb: mov rax, qword ptr [rbp - 0x68]
    rax = v3280;

    // 0x141db0edf: sub r12, rax
    r12 = v7685;

    // 0x141db0efb: add rcx, rdx
    rcx = v7703;

    // 0x141db0efe: imul rcx, rdi
    rcx = t235;

    // 0x141db0f09: imul rdi, r12
    rdi = t236;

    // 0x141db0f0d: mov r11, qword ptr [rbp - 0x10]
    r11 = v6953;

    // 0x141db0f11: sub r11, rax
    r11 = v7732;

    // 0x141db0f14: lea rbx, [rdi + rax]
    rbx = v7728;

    // 0x141db0f1c: sub r11, rdi
    r11 = t237;

    // 0x141db0f1f: mov r10, qword ptr [rbp - 0x40]
    r10 = v5819;

    // 0x141db0f23: imul r11, r10
    r11 = v7755;

    // 0x141db0f27: add rdi, r11
    rdi = t238;

    // 0x141db0f2e: sub r12, rdi
    r12 = t239;

    // 0x141db0f31: sub rdx, rcx
    rdx = t240;

    // 0x141db0f3e: lea rax, [rdx + rcx]
    rax = t241;

    // 0x141db0f42: imul rax, r10
    rax = v7806;

    // 0x141db0f4a: sub rdx, rax
    rdx = t242;

    // 0x141db0f57: add rax, rdx
    rax = t243;

    // 0x141db0f5a: mov r13, qword ptr [rbp - 0x38]
    r13 = v6001;

    // 0x141db0f5e: imul rax, r13
    rax = t244;

    // 0x141db0f69: sub rdx, rax
    rdx = t245;

    // 0x141db0f76: add r14, rdx
    r14 = t246;

    // 0x141db0f79: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6345;

    // 0x141db0f81: sub rdx, r14
    rdx = v7858;

    // 0x141db0f84: add rdx, rcx
    rdx = t247;

    // 0x141db0f91: mov rax, rsi
    rax = v7597;

    // 0x141db0fb1: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6599;

    // 0x141db0fb8: or rcx, rsi
    rcx = v7931;

    // 0x141db0fbb: mov r8, r12
    r8 = v7788;

    // 0x141db0fbe: imul r8, r13
    r8 = t248;

    // 0x141db0fc2: mov rax, qword ptr [rbp - 0xc8]
    rax = v2844;

    // 0x141db0fc9: sub rax, rbx
    rax = t249;

    // 0x141db0fcc: sub rax, r11
    rax = t250;

    // 0x141db0fcf: sub rax, r8
    rax = t251;

    // 0x141db0fdd: sub r12, r8
    r12 = t252;

    // 0x141db0fe0: sub r12, rax
    r12 = v7994;

    // 0x141db0ff2: mov rax, rsi
    rax = v7938;

    // 0x141db0ff5: or rax, rdi
    rax = v7876;

    // 0x141db0ff8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7580;

    // 0x141db0ffc: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7535;

    // 0x141db1003: lea rbx, [rsi + rdi]
    rbx = t253;

    // 0x141db1007: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7544;

    // 0x141db100e: sub rdi, rsi
    rdi = t254;

    // 0x141db1011: mov r12, r10
    r12 = v7763;

    // 0x141db1014: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7624;

    // 0x141db1018: imul rsi, r10
    rsi = v8056;

    // 0x141db101c: add rbx, rsi
    rbx = t255;

    // 0x141db101f: sub rdi, rsi
    rdi = t256;

    // 0x141db1022: mov r10, qword ptr [rbp - 0x48]
    r10 = v5299;

    // 0x141db1029: or r10, qword ptr [rbp - 0x18]
    r10 = t257;

    // 0x141db102d: or r10, rax
    r10 = v8087;

    // 0x141db1030: or rax, r13
    rax = v7841;

    // 0x141db1033: imul rdi, rax
    rdi = t258;

    // 0x141db1037: add rdi, rbx
    rdi = t259;

    // 0x141db103a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2673;

    // 0x141db1048: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3012;

    // 0x141db104c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7670;

    // 0x141db1053: add rbx, rdi
    rbx = v8135;

    // 0x141db1056: mov r11, qword ptr [rbp - 0x98]
    r11 = v4523;

    // 0x141db105d: sub r11, rbx
    r11 = t260;

    // 0x141db1060: imul r11, r12
    r11 = v8147;

    // 0x141db1064: add rbx, r11
    rbx = t261;

    // 0x141db1067: add r11, rdi
    r11 = t262;

    // 0x141db106a: neg r11
    r11 = t263;

    // 0x141db106d: imul r11, rax
    r11 = t264;

    // 0x141db1071: add r11, rbx
    r11 = t265;

    // 0x141db107b: mov rax, qword ptr [rbp - 0x138]
    rax = v3025;

    // 0x141db1082: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3103;

    // 0x141db1089: sub rax, rbx
    rax = t266;

    // 0x141db108c: or r10, r13
    r10 = t267;

    // 0x141db108f: imul r10, rax
    r10 = t268;

    // 0x141db1093: add r10, rbx
    r10 = t269;

    // 0x141db109d: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3051;

    // 0x141db10a4: sub rbx, r9
    rbx = t270;

    // 0x141db10b1: add rax, rbx
    rax = t271;

    // 0x141db10c1: imul rax, rcx
    rax = v8260;

    // 0x141db10c5: add rbx, rax
    rbx = t272;

    // 0x141db10cf: mov r12, rsi
    r12 = v8120;

    // 0x141db10d2: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3077;

    // 0x141db10d9: sub rdi, r15
    rdi = t273;

    // 0x141db10e6: add rax, rdi
    rax = t274;

    // 0x141db10e9: imul rax, rcx
    rax = v8315;

    // 0x141db10fa: add rcx, rax
    rcx = t275;

    // 0x141db1104: mov rax, qword ptr [rbp - 0x20]
    rax = v7742;

    // 0x141db1108: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7765;

    // 0x141db110c: add rax, rcx
    rax = t276;

    // 0x141db110f: add rax, r8
    rax = t277;

    // 0x141db1112: add rax, qword ptr [rbp - 0xc8]
    rax = v8368;

    // 0x141db1119: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8010;

    // 0x141db1120: add rcx, rax
    rcx = v8376;

    // 0x141db1134: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2805;

    // 0x141db113e: add rax, qword ptr [rbp - 0x120]
    rax = t278;

    // 0x141db1145: imul rax, r13
    rax = t279;

    // 0x141db1153: add rcx, rax
    rcx = t280;

    // 0x141db1168: add rax, qword ptr [rbp - 0x80]
    rax = t281;

    // 0x141db116c: imul rax, qword ptr [rbp - 0x18]
    rax = t282;

    // 0x141db117e: add rcx, rax
    rcx = t283;

    // 0x141db1198: add rax, qword ptr [rbp - 0xe8]
    rax = v2857;

    // 0x141db119f: add rax, qword ptr [rbp - 0xa0]
    rax = t284;

    // 0x141db11a6: add rax, qword ptr [rbp - 0x68]
    rax = t285;

    // 0x141db11aa: add rax, qword ptr [rbp - 0x90]
    rax = t286;

    // 0x141db11b1: add rax, r14
    rax = v8523;

    // 0x141db11b4: add rax, rdx
    rax = v8531;

    // 0x141db11c1: add rcx, rax
    rcx = t287;

    // 0x141db11c4: add rcx, qword ptr [rbp - 0x28]
    rcx = t288;

    // 0x141db11cf: pop rbp
    rbp = v2057;

    // 0x1403c8cde: mov rsp, r12
    rsp = v8301;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6932;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7131;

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
    r9 = v8112;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8187;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8229;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8282;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8337;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8386;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c8cee: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t289;
    *(uint8_t*)0x7fff001fee4e = t290;
    *(uint8_t*)0x7fff001fee4d = t291;
    *(uint8_t*)0x7fff001fee4c = t292;
    *(uint8_t*)0x7fff001fee4b = t293;
    *(uint8_t*)0x7fff001fee4a = t294;
    *(uint8_t*)0x7fff001fee49 = t295;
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
    *(uint8_t*)0x7fff001fee77 = t296;
    *(uint8_t*)0x7fff001fee76 = t297;
    *(uint8_t*)0x7fff001fee75 = t298;
    *(uint8_t*)0x7fff001fee74 = t299;
    *(uint8_t*)0x7fff001fee73 = t300;
    *(uint8_t*)0x7fff001fee72 = t301;
    *(uint8_t*)0x7fff001fee71 = t302;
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
    *(uint8_t*)0x7fff001fee97 = t303;
    *(uint8_t*)0x7fff001fee96 = t304;
    *(uint8_t*)0x7fff001fee95 = t305;
    *(uint8_t*)0x7fff001fee94 = t306;
    *(uint8_t*)0x7fff001fee93 = t307;
    *(uint8_t*)0x7fff001fee92 = t308;
    *(uint8_t*)0x7fff001fee91 = t309;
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
    *(uint8_t*)0x7fff001feecf = t310;
    *(uint8_t*)0x7fff001feece = t311;
    *(uint8_t*)0x7fff001feecd = t312;
    *(uint8_t*)0x7fff001feecc = t313;
    *(uint8_t*)0x7fff001feecb = t314;
    *(uint8_t*)0x7fff001feeca = t315;
    *(uint8_t*)0x7fff001feec9 = t316;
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
    *(uint8_t*)0x7fff001fee27 = t317;
    *(uint8_t*)0x7fff001fee26 = t318;
    *(uint8_t*)0x7fff001fee25 = t319;
    *(uint8_t*)0x7fff001fee24 = t320;
    *(uint8_t*)0x7fff001fee23 = t321;
    *(uint8_t*)0x7fff001fee22 = t322;
    *(uint8_t*)0x7fff001fee21 = t323;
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
    *(uint8_t*)0x7fff001fef2f = t324;
    *(uint8_t*)0x7fff001fef2e = t325;
    *(uint8_t*)0x7fff001fef2d = t326;
    *(uint8_t*)0x7fff001fef2c = t327;
    *(uint8_t*)0x7fff001fef2b = t328;
    *(uint8_t*)0x7fff001fef2a = t329;
    *(uint8_t*)0x7fff001fef29 = t330;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t331;
    *(uint8_t*)0x7fff001fef3e = t332;
    *(uint8_t*)0x7fff001fef3d = t333;
    *(uint8_t*)0x7fff001fef3c = t334;
    *(uint8_t*)0x7fff001fef3b = t335;
    *(uint8_t*)0x7fff001fef3a = t336;
    *(uint8_t*)0x7fff001fef39 = t337;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t338;
    *(uint8_t*)0x7fff001fef46 = t339;
    *(uint8_t*)0x7fff001fef45 = t340;
    *(uint8_t*)0x7fff001fef44 = t341;
    *(uint8_t*)0x7fff001fef43 = t342;
    *(uint8_t*)0x7fff001fef42 = t343;
    *(uint8_t*)0x7fff001fef41 = t344;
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
    *(uint8_t*)0x7fff001fef67 = t345;
    *(uint8_t*)0x7fff001fef66 = t346;
    *(uint8_t*)0x7fff001fef65 = t347;
    *(uint8_t*)0x7fff001fef64 = t348;
    *(uint8_t*)0x7fff001fef63 = t349;
    *(uint8_t*)0x7fff001fef62 = t350;
    *(uint8_t*)0x7fff001fef61 = t351;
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
    *(uint8_t*)0x7fff001fef97 = t352;
    *(uint8_t*)0x7fff001fef96 = t353;
    *(uint8_t*)0x7fff001fef95 = t354;
    *(uint8_t*)0x7fff001fef94 = t355;
    *(uint8_t*)0x7fff001fef93 = t356;
    *(uint8_t*)0x7fff001fef92 = t357;
    *(uint8_t*)0x7fff001fef91 = t358;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t359;
    *(uint8_t*)0x7fff001fef9e = t360;
    *(uint8_t*)0x7fff001fef9d = t361;
    *(uint8_t*)0x7fff001fef9c = t362;
    *(uint8_t*)0x7fff001fef9b = t363;
    *(uint8_t*)0x7fff001fef9a = t364;
    *(uint8_t*)0x7fff001fef99 = t365;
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
    *(uint8_t*)0x7fff001fefb7 = t366;
    *(uint8_t*)0x7fff001fefb6 = t367;
    *(uint8_t*)0x7fff001fefb5 = t368;
    *(uint8_t*)0x7fff001fefb4 = t369;
    *(uint8_t*)0x7fff001fefb3 = t370;
    *(uint8_t*)0x7fff001fefb2 = t371;
    *(uint8_t*)0x7fff001fefb1 = t372;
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

    // 0x1404232da: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14299f9e4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14299f9f2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14299fa07: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141daff9c: push rbp
    *(uint8_t*)0x7fff001fee37 = t345;
    *(uint8_t*)0x7fff001fee36 = t346;
    *(uint8_t*)0x7fff001fee35 = t347;
    *(uint8_t*)0x7fff001fee34 = t348;
    *(uint8_t*)0x7fff001fee33 = t349;
    *(uint8_t*)0x7fff001fee32 = t350;
    *(uint8_t*)0x7fff001fee31 = t351;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141daffab: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x47;
    *(uint8_t*)0x7fff001fed46 = 0x9e;
    *(uint8_t*)0x7fff001fed45 = 0x9e;
    *(uint8_t*)0x7fff001fed44 = 0xf8;
    *(uint8_t*)0x7fff001fed43 = 0x85;
    *(uint8_t*)0x7fff001fed42 = 0x53;
    *(uint8_t*)0x7fff001fed41 = 0xf1;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x141daffb7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t373;
    *(uint8_t*)0x7fff001fee16 = t374;
    *(uint8_t*)0x7fff001fee15 = t375;
    *(uint8_t*)0x7fff001fee14 = t376;
    *(uint8_t*)0x7fff001fee13 = t377;
    *(uint8_t*)0x7fff001fee12 = t378;
    *(uint8_t*)0x7fff001fee11 = t379;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x141daffc0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t380;
    *(uint8_t*)0x7fff001fed96 = t381;
    *(uint8_t*)0x7fff001fed95 = t382;
    *(uint8_t*)0x7fff001fed94 = t383;
    *(uint8_t*)0x7fff001fed93 = t384;
    *(uint8_t*)0x7fff001fed92 = t385;
    *(uint8_t*)0x7fff001fed91 = t386;
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x141daffcc: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v2844;

    // 0x141dafffc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2d84d39f4eff433a;

    // 0x141db002d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t387;
    *(uint8_t*)0x7fff001feda6 = t388;
    *(uint8_t*)0x7fff001feda5 = t389;
    *(uint8_t*)0x7fff001feda4 = t390;
    *(uint8_t*)0x7fff001feda3 = t391;
    *(uint8_t*)0x7fff001feda2 = t392;
    *(uint8_t*)0x7fff001feda1 = t393;
    *(uint64_t*)0x7fff001feda0 = v2925;

    // 0x141db003b: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2889;

    // 0x141db0045: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2857;

    // 0x141db0057: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t394;
    *(uint8_t*)0x7fff001fed26 = t395;
    *(uint8_t*)0x7fff001fed25 = t396;
    *(uint8_t*)0x7fff001fed24 = t397;
    *(uint8_t*)0x7fff001fed23 = t398;
    *(uint8_t*)0x7fff001fed22 = t399;
    *(uint8_t*)0x7fff001fed21 = t400;
    *(uint64_t*)0x7fff001fed20 = v2984;

    // 0x141db006e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t401;
    *(uint8_t*)0x7fff001fed7e = t402;
    *(uint8_t*)0x7fff001fed7d = t403;
    *(uint8_t*)0x7fff001fed7c = t404;
    *(uint8_t*)0x7fff001fed7b = t405;
    *(uint8_t*)0x7fff001fed7a = t406;
    *(uint8_t*)0x7fff001fed79 = t407;
    *(uint64_t*)0x7fff001fed78 = v2999;

    // 0x141db007d: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3012;

    // 0x141db0089: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t408;
    *(uint8_t*)0x7fff001fecfe = t409;
    *(uint8_t*)0x7fff001fecfd = t410;
    *(uint8_t*)0x7fff001fecfc = t411;
    *(uint8_t*)0x7fff001fecfb = t412;
    *(uint8_t*)0x7fff001fecfa = t413;
    *(uint8_t*)0x7fff001fecf9 = t414;
    *(uint64_t*)0x7fff001fecf8 = v3025;

    // 0x141db0098: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t415;
    *(uint8_t*)0x7fff001fedde = t416;
    *(uint8_t*)0x7fff001feddd = t417;
    *(uint8_t*)0x7fff001feddc = t418;
    *(uint8_t*)0x7fff001feddb = t419;
    *(uint8_t*)0x7fff001fedda = t420;
    *(uint8_t*)0x7fff001fedd9 = t421;
    *(uint64_t*)0x7fff001fedd8 = v3038;

    // 0x141db00a4: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t422;
    *(uint8_t*)0x7fff001fecf6 = t423;
    *(uint8_t*)0x7fff001fecf5 = t424;
    *(uint8_t*)0x7fff001fecf4 = t425;
    *(uint8_t*)0x7fff001fecf3 = t426;
    *(uint8_t*)0x7fff001fecf2 = t427;
    *(uint8_t*)0x7fff001fecf1 = t428;
    *(uint64_t*)0x7fff001fecf0 = v3051;

    // 0x141db00b3: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t429;
    *(uint8_t*)0x7fff001fed8e = t430;
    *(uint8_t*)0x7fff001fed8d = t431;
    *(uint8_t*)0x7fff001fed8c = t432;
    *(uint8_t*)0x7fff001fed8b = t433;
    *(uint8_t*)0x7fff001fed8a = t434;
    *(uint8_t*)0x7fff001fed89 = t435;
    *(uint64_t*)0x7fff001fed88 = v3064;

    // 0x141db00c2: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t436;
    *(uint8_t*)0x7fff001fed86 = t437;
    *(uint8_t*)0x7fff001fed85 = t438;
    *(uint8_t*)0x7fff001fed84 = t439;
    *(uint8_t*)0x7fff001fed83 = t440;
    *(uint8_t*)0x7fff001fed82 = t441;
    *(uint8_t*)0x7fff001fed81 = t442;
    *(uint64_t*)0x7fff001fed80 = v3077;

    // 0x141db00d1: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t443;
    *(uint8_t*)0x7fff001fed76 = t444;
    *(uint8_t*)0x7fff001fed75 = t445;
    *(uint8_t*)0x7fff001fed74 = t446;
    *(uint8_t*)0x7fff001fed73 = t447;
    *(uint8_t*)0x7fff001fed72 = t448;
    *(uint8_t*)0x7fff001fed71 = t449;
    *(uint64_t*)0x7fff001fed70 = v3090;

    // 0x141db00e0: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x7a;
    *(uint8_t*)0x7fff001fed56 = 0x3a;
    *(uint8_t*)0x7fff001fed55 = 0xc3;
    *(uint8_t*)0x7fff001fed54 = 0x5c;
    *(uint8_t*)0x7fff001fed53 = 0x41;
    *(uint8_t*)0x7fff001fed52 = 0x52;
    *(uint8_t*)0x7fff001fed51 = 0x8e;
    *(uint64_t*)0x7fff001fed50 = v3103;

    // 0x141db00f5: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3118;

    // 0x141db0124: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xafc0c81a22418d5b;

    // 0x141db0127: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141db0137: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xafc0c81a22418d5c;

    // 0x141db019e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x19b15f12367dddda;

    // 0x141db01a4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3308;

    // 0x141db01b2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x19b15f12367dddd9;

    // 0x141db022b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3462;

    // 0x141db0259: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3522;

    // 0x141db0274: mov dword ptr [rbp - 0xd0], r8d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141db0284: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3280;

    // 0x141db028c: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3604;

    // 0x141db0299: mov dword ptr [rbp - 0xcc], r9d
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x141db02a6: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x30;

    // 0x141db02b9: mov qword ptr [r8 + rdx], rsi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v3411;

    // 0x141db02cd: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3694;

    // 0x141db02d4: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141db0359: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x5d;
    *(uint8_t*)0x7fff001fedc6 = 0x52;
    *(uint8_t*)0x7fff001fedc5 = 0x8f;
    *(uint8_t*)0x7fff001fedc4 = 0x9;
    *(uint8_t*)0x7fff001fedc3 = 0x12;
    *(uint8_t*)0x7fff001fedc2 = 0xfd;
    *(uint8_t*)0x7fff001fedc1 = 0xf7;
    *(uint64_t*)0x7fff001fedc0 = v3428;

    // 0x141db0376: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3195;

    // 0x141db0381: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x10;
    *(uint8_t*)0x7fff001fed0e = 0xe3;
    *(uint8_t*)0x7fff001fed0d = 0x81;
    *(uint8_t*)0x7fff001fed0c = 0x6c;
    *(uint8_t*)0x7fff001fed0b = 0x3a;
    *(uint8_t*)0x7fff001fed0a = 0x98;
    *(uint8_t*)0x7fff001fed09 = 0xb3;
    *(uint64_t*)0x7fff001fed08 = v3917;

    // 0x141db03c1: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3989;

    // 0x141db03c8: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141db03d9: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4033;

    // 0x141db03ea: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4050;

    // 0x141db0435: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141db044a: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141db0451: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x71b131;

    // 0x141db04a4: cmp qword ptr [rbp - 0x80], r12
    *(bytes<0>*)<sym> = v3989;

    // 0x141db04ab: cmp r11, r12
    *(bytes<0>*)<sym> = v4077;

    // 0x141db04c4: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141db04d2: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141db04de: cmp edi, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x208188;

    // 0x141db0503: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x80;
    *(uint8_t*)0x7fff001fed9e = 0x1d;
    *(uint8_t*)0x7fff001fed9d = 0xd0;
    *(uint8_t*)0x7fff001fed9c = 0x40;
    *(uint8_t*)0x7fff001fed9b = 0xc4;
    *(uint8_t*)0x7fff001fed9a = 0x71;
    *(uint8_t*)0x7fff001fed99 = 0xb1;
    *(uint64_t*)0x7fff001fed98 = v4523;

    // 0x141db0569: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x80;
    *(uint8_t*)0x7fff001fed1e = 0x1d;
    *(uint8_t*)0x7fff001fed1d = 0xd0;
    *(uint8_t*)0x7fff001fed1c = 0x40;
    *(uint8_t*)0x7fff001fed1b = 0xc4;
    *(uint8_t*)0x7fff001fed1a = 0x71;
    *(uint8_t*)0x7fff001fed19 = 0xb1;
    *(uint64_t*)0x7fff001fed18 = v4634;

    // 0x141db06b3: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff027 = t450;
    *(uint8_t*)0x7fff001ff026 = t451;
    *(uint8_t*)0x7fff001ff025 = t452;
    *(uint8_t*)0x7fff001ff024 = t453;
    *(uint8_t*)0x7fff001ff023 = t454;
    *(uint8_t*)0x7fff001ff022 = t455;
    *(uint8_t*)0x7fff001ff021 = t456;
    *(uint64_t*)0x7fff001ff020 = v5007;

    // 0x141db06cb: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd59491883f649bf2;

    // 0x141db06db: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5052;

    // 0x141db0710: mov ecx, edx
    *(bytes<0>*)<sym> = t457;

    // 0x141db073f: mov ecx, edx
    *(bytes<0>*)<sym> = t458;

    // 0x141db077e: mov ecx, edx
    *(bytes<0>*)<sym> = t459;

    // 0x141db07a8: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5299;

    // 0x141db07e7: mov ecx, edx
    *(bytes<0>*)<sym> = t460;

    // 0x141db07fe: mov byte ptr [rcx + rdx], r12b
    *(uint8_t*)0x7fff001ff028 = 0x0;

    // 0x141db081c: cmp r10, rcx
    *(bytes<0>*)<sym> = t461;

    // 0x141db0827: movzx ecx, r8b
    *(bytes<0>*)<sym> = t462;
    *(bytes<0>*)<sym> = t463;

    // 0x141db082b: and edx, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x141db0830: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t465;
    *(uint8_t*)0x7fff001fee1e = t466;
    *(uint8_t*)0x7fff001fee1d = t467;
    *(uint8_t*)0x7fff001fee1c = t468;
    *(uint8_t*)0x7fff001fee1b = t469;
    *(uint8_t*)0x7fff001fee1a = t470;
    *(uint8_t*)0x7fff001fee19 = t471;
    *(uint64_t*)0x7fff001fee18 = v5441;

    // 0x141db0857: mov ecx, edx
    *(bytes<0>*)<sym> = t472;

    // 0x141db0866: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t473;
    *(uint8_t*)0x7fff001fedb6 = t474;
    *(uint8_t*)0x7fff001fedb5 = t475;
    *(uint8_t*)0x7fff001fedb4 = t476;
    *(uint8_t*)0x7fff001fedb3 = t477;
    *(uint8_t*)0x7fff001fedb2 = t478;
    *(uint8_t*)0x7fff001fedb1 = t479;
    *(uint64_t*)0x7fff001fedb0 = v5517;

    // 0x141db08b8: mov ecx, edx
    *(bytes<0>*)<sym> = t480;

    // 0x141db08ea: mov ecx, edx
    *(bytes<0>*)<sym> = t481;

    // 0x141db092c: mov ecx, edx
    *(bytes<0>*)<sym> = t482;

    // 0x141db0962: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5819;

    // 0x141db0997: mov ecx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x141db09ab: mov dword ptr [r11 + rdx], ecx
    *(uint8_t*)0x7fff001fed3b = t484;
    *(uint8_t*)0x7fff001fed3a = t485;
    *(uint8_t*)0x7fff001fed39 = t486;
    *(uint8_t*)0x7fff001fed38 = t487;
    *(uint32_t*)0x7fff001fed38 = t488;

    // 0x141db09c8: cmp r10, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x141db09f4: mov ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x141db09f9: movzx eax, sil
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x141db09fd: and r11d, eax
    *(bytes<0>*)<sym> = t493;

    // 0x141db0a03: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t494;
    *(uint8_t*)0x7fff001fedfe = t495;
    *(uint8_t*)0x7fff001fedfd = t496;
    *(uint8_t*)0x7fff001fedfc = t497;
    *(uint8_t*)0x7fff001fedfb = t498;
    *(uint8_t*)0x7fff001fedfa = t499;
    *(uint8_t*)0x7fff001fedf9 = t500;
    *(uint64_t*)0x7fff001fedf8 = v6001;

    // 0x141db0a11: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t501;
    *(uint8_t*)0x7fff001fed16 = t502;
    *(uint8_t*)0x7fff001fed15 = t503;
    *(uint8_t*)0x7fff001fed14 = t504;
    *(uint8_t*)0x7fff001fed13 = t505;
    *(uint8_t*)0x7fff001fed12 = t506;
    *(uint8_t*)0x7fff001fed11 = t507;
    *(uint64_t*)0x7fff001fed10 = v6032;

    // 0x141db0a24: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t508;
    *(uint8_t*)0x7fff001fed36 = t509;
    *(uint8_t*)0x7fff001fed35 = t510;
    *(uint8_t*)0x7fff001fed34 = t511;
    *(uint8_t*)0x7fff001fed33 = t512;
    *(uint8_t*)0x7fff001fed32 = t513;
    *(uint8_t*)0x7fff001fed31 = t514;
    *(uint64_t*)0x7fff001fed30 = v5836;

    // 0x141db0a66: mov ecx, edx
    *(bytes<0>*)<sym> = t515;

    // 0x141db0a91: mov ecx, edx
    *(bytes<0>*)<sym> = t516;

    // 0x141db0ac7: mov ecx, edx
    *(bytes<0>*)<sym> = t517;

    // 0x141db0b16: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6345;

    // 0x141db0b48: mov ecx, edx
    *(bytes<0>*)<sym> = t518;

    // 0x141db0b64: cmp r15, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x141db0b98: mov ecx, edx
    *(bytes<0>*)<sym> = t520;

    // 0x141db0be5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t521;
    *(uint8_t*)0x7fff001fee0e = t522;
    *(uint8_t*)0x7fff001fee0d = t523;
    *(uint8_t*)0x7fff001fee0c = t524;
    *(uint8_t*)0x7fff001fee0b = t525;
    *(uint8_t*)0x7fff001fee0a = t526;
    *(uint8_t*)0x7fff001fee09 = t527;
    *(uint64_t*)0x7fff001fee08 = v6601;

    // 0x141db0c12: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t528;
    *(uint8_t*)0x7fff001fee16 = t529;
    *(uint8_t*)0x7fff001fee15 = t530;
    *(uint8_t*)0x7fff001fee14 = t531;
    *(uint8_t*)0x7fff001fee13 = t532;
    *(uint8_t*)0x7fff001fee12 = t533;
    *(uint8_t*)0x7fff001fee11 = t534;
    *(uint64_t*)0x7fff001fee10 = v6660;

    // 0x141db0c4e: cmp ecx, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = 0x34;

    // 0x141db0c69: cmp esi, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141db0c93: mov qword ptr [rsi + r10], rbx
    *(uint8_t*)0x7fff001ff00f = 0x80;
    *(uint8_t*)0x7fff001ff00e = 0x1d;
    *(uint8_t*)0x7fff001ff00d = 0xd0;
    *(uint8_t*)0x7fff001ff00c = 0x40;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x71;
    *(uint8_t*)0x7fff001ff009 = 0xb1;
    *(uint64_t*)0x7fff001ff008 = v6816;

    // 0x141db0ccc: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6599;

    // 0x141db0cf7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6953;

    // 0x141db0d77: or ecx, edx
    *(bytes<0>*)<sym> = t535;

    // 0x141db0d79: lea eax, [rdi + rdx]
    *(bytes<0>*)<sym> = t535;

    // 0x141db0d86: mov esi, edx
    *(bytes<0>*)<sym> = t535;

    // 0x141db0d88: and esi, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x141db0d8a: and r10d, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x141db0d99: mov r9d, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x141db0d9c: and r9d, ebx
    *(bytes<0>*)<sym> = t539;

    // 0x141db0da6: lea r15d, [r8 + rcx]
    *(bytes<0>*)<sym> = t538;

    // 0x141db0daa: or ecx, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x141db0daf: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141db0db7: cmp eax, r10d
    *(bytes<0>*)<sym> = t540;

    // 0x141db0dc4: and r11d, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x141db0dca: sub r15d, esi
    *(bytes<0>*)<sym> = t542;

    // 0x141db0dcd: and ebx, r15d
    *(bytes<0>*)<sym> = t543;

    // 0x141db0de8: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141db0df2: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141db0e03: cmp ebx, r11d
    *(bytes<0>*)<sym> = t544;

    // 0x141db0e11: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = t545;
    *(uint8_t*)0x7fff001fee46 = t546;
    *(uint8_t*)0x7fff001fee45 = t547;
    *(uint8_t*)0x7fff001fee44 = t548;
    *(uint8_t*)0x7fff001fee43 = t549;
    *(uint8_t*)0x7fff001fee42 = t550;
    *(uint8_t*)0x7fff001fee41 = t551;
    *(uint64_t*)0x7fff001fee40 = v7403;

    // 0x141db0e14: mov qword ptr [r8 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t552;
    *(uint8_t*)0x7fff001fee4e = t553;
    *(uint8_t*)0x7fff001fee4d = t554;
    *(uint8_t*)0x7fff001fee4c = t555;
    *(uint8_t*)0x7fff001fee4b = t556;
    *(uint8_t*)0x7fff001fee4a = t557;
    *(uint8_t*)0x7fff001fee49 = t558;
    *(uint64_t*)0x7fff001fee48 = v6932;

    // 0x141db0e18: mov qword ptr [r8 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t559;
    *(uint8_t*)0x7fff001fee76 = t560;
    *(uint8_t*)0x7fff001fee75 = t561;
    *(uint8_t*)0x7fff001fee74 = t562;
    *(uint8_t*)0x7fff001fee73 = t563;
    *(uint8_t*)0x7fff001fee72 = t564;
    *(uint8_t*)0x7fff001fee71 = t565;
    *(uint64_t*)0x7fff001fee70 = v7131;

    // 0x141db0e1f: add ecx, esi
    *(bytes<0>*)<sym> = t566;

    // 0x141db0e21: neg ecx
    *(bytes<0>*)<sym> = t567;

    // 0x141db0e23: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t568;

    // 0x141db0e4e: movzx eax, r8b
    *(bytes<0>*)<sym> = t569;
    *(bytes<0>*)<sym> = t570;

    // 0x141db0e66: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t571;
    *(uint8_t*)0x7fff001fedae = t572;
    *(uint8_t*)0x7fff001fedad = t573;
    *(uint8_t*)0x7fff001fedac = t574;
    *(uint8_t*)0x7fff001fedab = t575;
    *(uint8_t*)0x7fff001fedaa = t576;
    *(uint8_t*)0x7fff001feda9 = t577;
    *(uint64_t*)0x7fff001feda8 = v7535;

    // 0x141db0e6d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t578;
    *(uint8_t*)0x7fff001fed7e = t579;
    *(uint8_t*)0x7fff001fed7d = t580;
    *(uint8_t*)0x7fff001fed7c = t581;
    *(uint8_t*)0x7fff001fed7b = t582;
    *(uint8_t*)0x7fff001fed7a = t583;
    *(uint8_t*)0x7fff001fed79 = t584;
    *(uint64_t*)0x7fff001fed78 = v7544;

    // 0x141db0e7f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t585;
    *(uint8_t*)0x7fff001fedd6 = t586;
    *(uint8_t*)0x7fff001fedd5 = t587;
    *(uint8_t*)0x7fff001fedd4 = t588;
    *(uint8_t*)0x7fff001fedd3 = t589;
    *(uint8_t*)0x7fff001fedd2 = t590;
    *(uint8_t*)0x7fff001fedd1 = t591;
    *(uint64_t*)0x7fff001fedd0 = v7580;

    // 0x141db0ea7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t592;
    *(uint8_t*)0x7fff001fedde = t593;
    *(uint8_t*)0x7fff001feddd = t594;
    *(uint8_t*)0x7fff001feddc = t595;
    *(uint8_t*)0x7fff001feddb = t596;
    *(uint8_t*)0x7fff001fedda = t597;
    *(uint8_t*)0x7fff001fedd9 = t598;
    *(uint64_t*)0x7fff001fedd8 = v7624;

    // 0x141db0ecd: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t599;
    *(uint8_t*)0x7fff001fed8e = t600;
    *(uint8_t*)0x7fff001fed8d = t601;
    *(uint8_t*)0x7fff001fed8c = t602;
    *(uint8_t*)0x7fff001fed8b = t603;
    *(uint8_t*)0x7fff001fed8a = t604;
    *(uint8_t*)0x7fff001fed89 = t605;
    *(uint64_t*)0x7fff001fed88 = v7670;

    // 0x141db0f02: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t606;
    *(uint8_t*)0x7fff001fed96 = t607;
    *(uint8_t*)0x7fff001fed95 = t608;
    *(uint8_t*)0x7fff001fed94 = t609;
    *(uint8_t*)0x7fff001fed93 = t610;
    *(uint8_t*)0x7fff001fed92 = t611;
    *(uint8_t*)0x7fff001fed91 = t612;
    *(uint64_t*)0x7fff001fed90 = v7713;

    // 0x141db0f18: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t613;
    *(uint8_t*)0x7fff001fee16 = t614;
    *(uint8_t*)0x7fff001fee15 = t615;
    *(uint8_t*)0x7fff001fee14 = t616;
    *(uint8_t*)0x7fff001fee13 = t617;
    *(uint8_t*)0x7fff001fee12 = t618;
    *(uint8_t*)0x7fff001fee11 = t619;
    *(uint64_t*)0x7fff001fee10 = v7742;

    // 0x141db0f2a: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t620;
    *(uint8_t*)0x7fff001fee26 = t621;
    *(uint8_t*)0x7fff001fee25 = t622;
    *(uint8_t*)0x7fff001fee24 = t623;
    *(uint8_t*)0x7fff001fee23 = t624;
    *(uint8_t*)0x7fff001fee22 = t625;
    *(uint8_t*)0x7fff001fee21 = t626;
    *(uint64_t*)0x7fff001fee20 = v7765;

    // 0x141db0f46: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t627;
    *(uint8_t*)0x7fff001fedce = t628;
    *(uint8_t*)0x7fff001fedcd = t629;
    *(uint8_t*)0x7fff001fedcc = t630;
    *(uint8_t*)0x7fff001fedcb = t631;
    *(uint8_t*)0x7fff001fedca = t632;
    *(uint8_t*)0x7fff001fedc9 = t633;
    *(uint64_t*)0x7fff001fedc8 = v7808;

    // 0x141db0f62: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t634;
    *(uint8_t*)0x7fff001feda6 = t635;
    *(uint8_t*)0x7fff001feda5 = t636;
    *(uint8_t*)0x7fff001feda4 = t637;
    *(uint8_t*)0x7fff001feda3 = t638;
    *(uint8_t*)0x7fff001feda2 = t639;
    *(uint8_t*)0x7fff001feda1 = t640;
    *(uint64_t*)0x7fff001feda0 = v7843;

    // 0x141db0fd6: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7979;

    // 0x141db0fe7: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8010;

    // 0x141db1041: mov qword ptr [rsi + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t641;
    *(uint8_t*)0x7fff001fef2e = t642;
    *(uint8_t*)0x7fff001fef2d = t643;
    *(uint8_t*)0x7fff001fef2c = t644;
    *(uint8_t*)0x7fff001fef2b = t645;
    *(uint8_t*)0x7fff001fef2a = t646;
    *(uint8_t*)0x7fff001fef29 = t647;
    *(uint64_t*)0x7fff001fef28 = v8112;

    // 0x141db1074: mov qword ptr [rsi + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t648;
    *(uint8_t*)0x7fff001fef36 = t649;
    *(uint8_t*)0x7fff001fef35 = t650;
    *(uint8_t*)0x7fff001fef34 = t651;
    *(uint8_t*)0x7fff001fef33 = t652;
    *(uint8_t*)0x7fff001fef32 = t653;
    *(uint8_t*)0x7fff001fef31 = t654;
    *(uint64_t*)0x7fff001fef30 = v8187;

    // 0x141db1096: mov qword ptr [rsi + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t655;
    *(uint8_t*)0x7fff001fef3e = t656;
    *(uint8_t*)0x7fff001fef3d = t657;
    *(uint8_t*)0x7fff001fef3c = t658;
    *(uint8_t*)0x7fff001fef3b = t659;
    *(uint8_t*)0x7fff001fef3a = t660;
    *(uint8_t*)0x7fff001fef39 = t661;
    *(uint64_t*)0x7fff001fef38 = v8229;

    // 0x141db10c8: mov qword ptr [rsi + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t662;
    *(uint8_t*)0x7fff001fef66 = t663;
    *(uint8_t*)0x7fff001fef65 = t664;
    *(uint8_t*)0x7fff001fef64 = t665;
    *(uint8_t*)0x7fff001fef63 = t666;
    *(uint8_t*)0x7fff001fef62 = t667;
    *(uint8_t*)0x7fff001fef61 = t668;
    *(uint64_t*)0x7fff001fef60 = v8282;

    // 0x141db10fd: mov qword ptr [rsi + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t669;
    *(uint8_t*)0x7fff001fef9e = t670;
    *(uint8_t*)0x7fff001fef9d = t671;
    *(uint8_t*)0x7fff001fef9c = t672;
    *(uint8_t*)0x7fff001fef9b = t673;
    *(uint8_t*)0x7fff001fef9a = t674;
    *(uint8_t*)0x7fff001fef99 = t675;
    *(uint64_t*)0x7fff001fef98 = v8337;

    // 0x141db1123: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t676;
    *(uint8_t*)0x7fff001fefb6 = t677;
    *(uint8_t*)0x7fff001fefb5 = t678;
    *(uint8_t*)0x7fff001fefb4 = t679;
    *(uint8_t*)0x7fff001fefb3 = t680;
    *(uint8_t*)0x7fff001fefb2 = t681;
    *(uint8_t*)0x7fff001fefb1 = t682;
    *(uint64_t*)0x7fff001fefb0 = v8386;

    // 0x141db1156: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t683;
    *(uint8_t*)0x7fff001fefde = t684;
    *(uint8_t*)0x7fff001fefdd = t685;
    *(uint8_t*)0x7fff001fefdc = t686;
    *(uint8_t*)0x7fff001fefdb = t687;
    *(uint8_t*)0x7fff001fefda = t688;
    *(uint8_t*)0x7fff001fefd9 = t689;
    *(uint64_t*)0x7fff001fefd8 = v8431;

    // 0x141db1181: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t690;
    *(uint8_t*)0x7fff001fefe6 = t691;
    *(uint8_t*)0x7fff001fefe5 = t692;
    *(uint8_t*)0x7fff001fefe4 = t693;
    *(uint8_t*)0x7fff001fefe3 = t694;
    *(uint8_t*)0x7fff001fefe2 = t695;
    *(uint8_t*)0x7fff001fefe1 = t696;
    *(uint64_t*)0x7fff001fefe0 = v8474;

    // 0x1403c8ce1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x8c;
    *(uint64_t*)0x7fff001fee38 = 0x1403c8ce6;

    // 0x1403c8cee: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x8c;
    *(uint64_t*)0x7fff001feff8 = 0x1403c8cf2;

    // 0x801dd040c471b131: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t697;
    *(uint8_t*)0x801dd040c471b131 = t697;

    // 0x801dd040c471b133: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t698;
    *(uint8_t*)0x801dd040c471b131 = t698;

    // 0x801dd040c471b135: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t699;
    *(uint8_t*)0x801dd040c471b131 = t699;

    // 0x801dd040c471b137: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t700;
    *(uint8_t*)0x801dd040c471b131 = t700;

    // 0x801dd040c471b139: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t701;
    *(uint8_t*)0x801dd040c471b131 = t701;

    // 0x801dd040c471b13b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t702;
    *(uint8_t*)0x801dd040c471b131 = t702;

    // 0x801dd040c471b13d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t703;
    *(uint8_t*)0x801dd040c471b131 = t703;

    // 0x801dd040c471b13f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t704;
    *(uint8_t*)0x801dd040c471b131 = t704;

    // 0x801dd040c471b141: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t705;
    *(uint8_t*)0x801dd040c471b131 = t705;

    // 0x801dd040c471b143: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t706;
    *(uint8_t*)0x801dd040c471b131 = t706;

    // 0x801dd040c471b145: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t707;
    *(uint8_t*)0x801dd040c471b131 = t707;

    // 0x801dd040c471b147: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t708;
    *(uint8_t*)0x801dd040c471b131 = t708;

    // 0x801dd040c471b149: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t709;
    *(uint8_t*)0x801dd040c471b131 = t709;

    // 0x801dd040c471b14b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t710;
    *(uint8_t*)0x801dd040c471b131 = t710;

    // 0x801dd040c471b14d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t711;
    *(uint8_t*)0x801dd040c471b131 = t711;

    // 0x801dd040c471b14f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t712;
    *(uint8_t*)0x801dd040c471b131 = t712;

    // 0x801dd040c471b151: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t713;
    *(uint8_t*)0x801dd040c471b131 = t713;

    // 0x801dd040c471b153: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t714;
    *(uint8_t*)0x801dd040c471b131 = t714;

    // 0x801dd040c471b155: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t715;
    *(uint8_t*)0x801dd040c471b131 = t715;

    // 0x801dd040c471b157: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t716;
    *(uint8_t*)0x801dd040c471b131 = t716;

    // 0x801dd040c471b159: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t717;
    *(uint8_t*)0x801dd040c471b131 = t717;

    // 0x801dd040c471b15b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t718;
    *(uint8_t*)0x801dd040c471b131 = t718;

    // 0x801dd040c471b15d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t719;
    *(uint8_t*)0x801dd040c471b131 = t719;

    // 0x801dd040c471b15f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t720;
    *(uint8_t*)0x801dd040c471b131 = t720;

    // 0x801dd040c471b161: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t721;
    *(uint8_t*)0x801dd040c471b131 = t721;

    // 0x801dd040c471b163: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t722;
    *(uint8_t*)0x801dd040c471b131 = t722;

    // 0x801dd040c471b165: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t723;
    *(uint8_t*)0x801dd040c471b131 = t723;

    // 0x801dd040c471b167: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t724;
    *(uint8_t*)0x801dd040c471b131 = t724;

    // 0x801dd040c471b169: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t725;
    *(uint8_t*)0x801dd040c471b131 = t725;

    // 0x801dd040c471b16b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t726;
    *(uint8_t*)0x801dd040c471b131 = t726;

    // 0x801dd040c471b16d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t727;
    *(uint8_t*)0x801dd040c471b131 = t727;

    // 0x801dd040c471b16f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t728;
    *(uint8_t*)0x801dd040c471b131 = t728;

    // 0x801dd040c471b171: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t729;
    *(uint8_t*)0x801dd040c471b131 = t729;

    // 0x801dd040c471b173: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t730;
    *(uint8_t*)0x801dd040c471b131 = t730;

    // 0x801dd040c471b175: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t731;
    *(uint8_t*)0x801dd040c471b131 = t731;

    // 0x801dd040c471b177: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t732;
    *(uint8_t*)0x801dd040c471b131 = t732;

    // 0x801dd040c471b179: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t733;
    *(uint8_t*)0x801dd040c471b131 = t733;

    // 0x801dd040c471b17b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t734;
    *(uint8_t*)0x801dd040c471b131 = t734;

    // 0x801dd040c471b17d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t735;
    *(uint8_t*)0x801dd040c471b131 = t735;

    // 0x801dd040c471b17f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t736;
    *(uint8_t*)0x801dd040c471b131 = t736;

    // 0x801dd040c471b181: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t737;
    *(uint8_t*)0x801dd040c471b131 = t737;

    // 0x801dd040c471b183: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t738;
    *(uint8_t*)0x801dd040c471b131 = t738;

    // 0x801dd040c471b185: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t739;
    *(uint8_t*)0x801dd040c471b131 = t739;
```
