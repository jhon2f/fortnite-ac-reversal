# Devirtualized pseudocode — chain driver_1403aa856

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aa856` |
| seed | `0x33ce775c031d6f6d` |
| insns_emulated | `1013` |
| expected_insns | `8602` |
| halt_reason | `cpu_fault=3 (disasm='rdmsr' va=0x14041e362)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14041e362` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 904 |
| raw mem_writes | 1065 |
| stmts after lifting | 1969 |
| constant-only writes before fold | 1070 |
| constant-only writes after fold  | 1070 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 524 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x14041e352
   rcx = 0xc80
   rdx = 0x6f401d5aa4d2b457
   r12 = 0x7fff001fee40
   r13 = 0x1
   rsp = 0x7fff001fee38
   rip = 0x14041e362
```

## CSE common sub-expressions

```
    t1 = (v2832 - v2828)
    t2 = (v2852 * v2850)
    t3 = (v2854 + v2051)
    t4 = (v2834 - v2879)
    t5 = (v2894 + v2886)
    t6 = (v2879 + v2828)
    t7 = (v2921 + v2917)
    t8 = (v2830 - v2805)
    t9 = (v3053 - v3025)
   t10 = (v3063 + v3055)
   t11 = (v3073 + v2805)
   t12 = (v3077 + v3025)
   t13 = (v3119 - v3101)
   t14 = (v3129 + v3121)
   t15 = (v3150 + v3043)
   t16 = (v3154 + v3101)
   t17 = (v3198 - v3178)
   t18 = (v3208 + v3200)
   t19 = (v3178 + v3043)
   t20 = (v3222 + v3218)
   t21 = (v3499 - v3043)
   t22 = (v3489 + v3045)
   t23 = (v3586 - v3594)
   t24 = (v3480 + v3043)
   t25 = (v3617 + v3594)
   t26 = (v3625 + v3635)
   t27 = (v4122 ^ v4120)
   t28 = (v4124 * v4120)
   t29 = (v4135 >> 0x3c)
   t30 = (v4144 >> 0x20)
   t31 = (v4146 >> (zext<64>(extract<7:0>(v4137)) & 0x3f))
   t32 = (v4162 ^ v4160)
   t33 = (v4164 * v4160)
   t34 = (v4175 >> 0x3c)
   t35 = (v4184 >> 0x20)
   t36 = (v4186 >> (zext<64>(extract<7:0>(v4177)) & 0x3f))
   t37 = (v4153 ^ v4131)
   t38 = (v4200 * v4120)
   t39 = (v4193 ^ v4171)
   t40 = (v4211 * v4160)
   t41 = (v4207 ^ v4218)
   t42 = concat(0x0, ((v4290 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4294)
   t44 = (v4306 ^ v4304)
   t45 = (v4308 * v4304)
   t46 = (v4319 >> 0x3c)
   t47 = (v4328 >> 0x20)
   t48 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t49 = (v4337 ^ v4315)
   t50 = (v4344 * v4304)
   t51 = zext<?>(v4355)
   t52 = (v4351 ^ v4218)
   t53 = concat(0x0, ((v4385 == 1) ? 0x1 : 0x0))
   t54 = (v4398 ^ v4396)
   t55 = (v4400 * v4396)
   t56 = (v4411 >> 0x3c)
   t57 = (v4420 >> 0x20)
   t58 = (v4422 >> (zext<64>(extract<7:0>(v4413)) & 0x3f))
   t59 = (v4429 ^ v4407)
   t60 = (v4436 * v4396)
   t61 = (v4443 ^ v4218)
   t62 = concat(0x0, ((v4462 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4475)
   t64 = zext<?>(v4483)
   t65 = (v2828 ^ v4504)
   t66 = (v4506 * v4504)
   t67 = (v4517 >> 0x3c)
   t68 = (v4526 >> 0x20)
   t69 = (v4528 >> (zext<64>(extract<7:0>(v4519)) & 0x3f))
   t70 = (v4535 ^ v4513)
   t71 = (v4542 * v4504)
   t72 = (v4549 ^ v4218)
   t73 = (v4571 - v4112)
   t74 = (v4589 + v4581)
   t75 = (v4591 * v4491)
   t76 = (v4626 + v4112)
   t77 = (v4649 - v4641)
   t78 = (v5109 - v4599)
   t79 = (v5117 - v4792)
   t80 = (v5133 + v5125)
   t81 = (v5147 ^ v5143)
   t82 = (v5149 * v5143)
   t83 = (v5160 >> 0x3c)
   t84 = (v5169 >> 0x20)
   t85 = (v5171 >> (zext<64>(extract<7:0>(v5162)) & 0x3f))
   t86 = (v5178 ^ v5156)
   t87 = (v5194 ^ v5192)
   t88 = (v5196 * v5192)
   t89 = (v5207 >> 0x3c)
   t90 = (v5216 >> 0x20)
   t91 = (v5218 >> (zext<64>(extract<7:0>(v5209)) & 0x3f))
   t92 = (v5185 * v5143)
   t93 = (v5225 ^ v5203)
   t94 = (v5236 * v5192)
   t95 = (v5232 ^ v5243)
   t96 = (v5274 ^ v5272)
   t97 = (v5276 * v5272)
   t98 = (v5287 >> 0x3c)
   t99 = (v5296 >> 0x20)
  t100 = (v5298 >> (zext<64>(extract<7:0>(v5289)) & 0x3f))
  t101 = (v5305 ^ v5283)
  t102 = (v5312 * v5272)
  t103 = (v5319 ^ v5243)
  t104 = concat(extract<63:8>(v5203), ((v5338 == 1) ? 0x1 : 0x0))
  t105 = (v5348 ^ v5346)
  t106 = (v5350 * v5346)
  t107 = (v5361 >> 0x3c)
  t108 = (v5370 >> 0x20)
  t109 = (v5372 >> (zext<64>(extract<7:0>(v5363)) & 0x3f))
  t110 = (v5379 ^ v5357)
  t111 = (v5386 * v5346)
  t112 = (v5393 ^ v5243)
  t113 = concat(extract<63:8>(v5397), ((v5412 == 1) ? 0x1 : 0x0))
  t114 = (v5145 ^ v5420)
  t115 = (v5422 * v5420)
  t116 = (v5433 >> 0x3c)
  t117 = (v5442 >> 0x20)
  t118 = (v5444 >> (zext<64>(extract<7:0>(v5435)) & 0x3f))
  t119 = (v5451 ^ v5429)
  t120 = (v5464 * v5420)
  t121 = (v5471 ^ v5243)
  t122 = (v5486 + v5475)
  t123 = (v5475 - v4112)
  t124 = (v5521 - v4628)
  t125 = (v5529 - v4792)
  t126 = (v5537 - v5247)
  t127 = (v5553 + v5545)
  t128 = (v5563 + v4626)
  t129 = (v5571 + v4792)
  t130 = (v5579 + v5247)
  t131 = (v5595 + v5587)
  t132 = concat(extract<63:8>(v5203), (((v5338 == 1) ? 0x1 : 0x0) & ((v5266 == 1) ? 0x1 : 0x0)))
  t133 = concat(extract<63:8>(v5203), ((((v5338 == 1) ? 0x1 : 0x0) & ((v5266 == 1) ? 0x1 : 0x0)) & ((v5412 == 1) ? 0x1 : 0x0)))
  t134 = zext<?>(v5620)
  t135 = zext<?>(v5623)
  t136 = (v5555 * v5624)
  t137 = (v5597 + v5642)
  t138 = -(v5704)
  t139 = (v5728 | v4228)
  t140 = (v5692 - v5720)
  t141 = (v5737 * v5730)
  t142 = (v5764 - v5720)
  t143 = (v5779 - v5756)
  t144 = (v5835 + v5787)
  t145 = (v5929 - v5720)
  t146 = (v5952 - v5756)
  t147 = (v5756 + v5962)
  t148 = (v5966 - v5962)
  t149 = (v5984 + v5976)
  t150 = (v5936 + v5974)
  t151 = (v6002 - v5974)
  t152 = (v5994 + v6014)
  t153 = (v6004 - v6014)
  t154 = (v6026 * v6034)
  t155 = (v6036 + v6018)
  t156 = (v6074 + v2858)
  t157 = (v6086 * v6093)
  t158 = (v6095 + v3025)
  t159 = (v6099 - v6111)
  t160 = (v6125 + v6123)
  t161 = (v6137 | v6034)
  t162 = (v6153 | v6012)
  t163 = (v6155 | v6151)
  t164 = (v6171 * v6093)
  t165 = (v6076 - v6111)
  t166 = (v6111 + v6173)
  t167 = (v6215 + v6207)
  t168 = (v6199 * v6169)
  t169 = (v6217 + v6225)
  t170 = (v6248 * v6093)
  t171 = (v6256 * v6254)
  t172 = (v6262 * v6093)
  t173 = (v6269 + v3101)
  t174 = (v6285 + v6258)
  t175 = (v6273 - v6299)
  t176 = (v6311 + v6303)
  t177 = -(v6325)
  t178 = (v6339 + v6258)
  t179 = (v6287 - v6325)
  t180 = (v6363 * v5730)
  t181 = (v6347 - v6365)
  t182 = (v6369 + v6281)
  t183 = (v6534 | v5624)
  t184 = (v6355 - v6365)
  t185 = (v6558 - v6468)
  t186 = (v6566 * v6551)
  t187 = (v6325 + v6250)
  t188 = (v6578 + v6365)
  t189 = (v6586 + v6468)
  t190 = (v6602 + v6594)
  t191 = (v6604 + v6574)
  t192 = (v6700 & 0xffffffffffffff00)
  t193 = (v6709 | v6702)
  t194 = (v6720 * v6718)
  t195 = (v6722 + v6698)
  t196 = (v6738 * v6711)
  t197 = (v6745 - v6734)
  t198 = (v6726 - v6734)
  t199 = (v6771 * v6169)
  t200 = (v6964 * v6711)
  t201 = (v6966 + v6734)
  t202 = (v6779 + v6978)
  t203 = zext<?>(v7036)
  t204 = zext<?>(v7039)
  t205 = zext<?>(v7047)
  t206 = zext<?>(v7050)
  t207 = zext<?>(v7058)
  t208 = (v7070 + v4553)
  t209 = zext<?>(v7118)
  t210 = zext<?>(v7121)
  t211 = zext<?>(v7130)
  t212 = zext<?>(v7135)
  t213 = concat(0x0, ((v5338 == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, (((v5338 == 1) ? 0x1 : 0x0) & ((v5412 == 1) ? 0x1 : 0x0)))
  t215 = concat(0x0, ((((v5338 == 1) ? 0x1 : 0x0) & ((v5412 == 1) ? 0x1 : 0x0)) & ((v5266 == 1) ? 0x1 : 0x0)))
  t216 = zext<?>(v7206)
  t217 = zext<?>(v7209)
  t218 = zext<?>(v7229)
  t219 = zext<?>(v7246)
  t220 = zext<?>(v7255)
  t221 = zext<?>(v7264)
  t222 = zext<?>(v7280)
  t223 = zext<?>(v7283)
  t224 = zext<?>(v7296)
  t225 = zext<?>(v7305)
  t226 = zext<?>(v7314)
  t227 = zext<?>(v7323)
  t228 = zext<?>(v7328)
  t229 = (v7078 >> 0x20)
  t230 = zext<?>(v7388)
  t231 = zext<?>(v7397)
  t232 = zext<?>(v7402)
  t233 = zext<?>(v7418)
  t234 = zext<?>(v7463)
  t235 = zext<?>(v7472)
  t236 = zext<?>(v7481)
  t237 = zext<?>(v7488)
  t238 = zext<?>(v7497)
  t239 = zext<?>(v7506)
  t240 = zext<?>(v7515)
  t241 = zext<?>(v7524)
  t242 = zext<?>(v7529)
  t243 = zext<?>(v7564)
  t244 = zext<?>(v7569)
  t245 = (v7612 * v5624)
  t246 = (v7658 + v7620)
  t247 = (v7674 + v7666)
  t248 = (v7676 + v5646)
  t249 = concat(v7579, v7580, v7581, v7582, v7541, v7542, v7543, v7544)
  t250 = extract<63:56>(v2048)
  t251 = extract<55:48>(v2048)
  t252 = extract<47:40>(v2048)
  t253 = extract<39:32>(v2048)
  t254 = extract<31:24>(v2048)
  t255 = extract<23:16>(v2048)
  t256 = extract<15:8>(v2048)
  t257 = extract<63:56>(v2050)
  t258 = extract<55:48>(v2050)
  t259 = extract<47:40>(v2050)
  t260 = extract<39:32>(v2050)
  t261 = extract<31:24>(v2050)
  t262 = extract<23:16>(v2050)
  t263 = extract<15:8>(v2050)
  t264 = extract<63:56>(v2054)
  t265 = extract<55:48>(v2054)
  t266 = extract<47:40>(v2054)
  t267 = extract<39:32>(v2054)
  t268 = extract<31:24>(v2054)
  t269 = extract<23:16>(v2054)
  t270 = extract<15:8>(v2054)
  t271 = extract<63:56>(v2058)
  t272 = extract<55:48>(v2058)
  t273 = extract<47:40>(v2058)
  t274 = extract<39:32>(v2058)
  t275 = extract<31:24>(v2058)
  t276 = extract<23:16>(v2058)
  t277 = extract<15:8>(v2058)
  t278 = extract<63:56>(v2056)
  t279 = extract<55:48>(v2056)
  t280 = extract<47:40>(v2056)
  t281 = extract<39:32>(v2056)
  t282 = extract<31:24>(v2056)
  t283 = extract<23:16>(v2056)
  t284 = extract<15:8>(v2056)
  t285 = extract<63:56>(v2051)
  t286 = extract<55:48>(v2051)
  t287 = extract<47:40>(v2051)
  t288 = extract<39:32>(v2051)
  t289 = extract<31:24>(v2051)
  t290 = extract<23:16>(v2051)
  t291 = extract<15:8>(v2051)
  t292 = extract<63:56>(v2053)
  t293 = extract<55:48>(v2053)
  t294 = extract<47:40>(v2053)
  t295 = extract<39:32>(v2053)
  t296 = extract<31:24>(v2053)
  t297 = extract<23:16>(v2053)
  t298 = extract<15:8>(v2053)
  t299 = extract<63:56>(v2055)
  t300 = extract<55:48>(v2055)
  t301 = extract<47:40>(v2055)
  t302 = extract<39:32>(v2055)
  t303 = extract<31:24>(v2055)
  t304 = extract<23:16>(v2055)
  t305 = extract<15:8>(v2055)
  t306 = extract<63:56>(v2057)
  t307 = extract<55:48>(v2057)
  t308 = extract<47:40>(v2057)
  t309 = extract<39:32>(v2057)
  t310 = extract<31:24>(v2057)
  t311 = extract<23:16>(v2057)
  t312 = extract<15:8>(v2057)
  t313 = extract<63:56>(v2403)
  t314 = extract<55:48>(v2403)
  t315 = extract<47:40>(v2403)
  t316 = extract<39:32>(v2403)
  t317 = extract<31:24>(v2403)
  t318 = extract<23:16>(v2403)
  t319 = extract<15:8>(v2403)
  t320 = extract<63:56>(v2059)
  t321 = extract<55:48>(v2059)
  t322 = extract<47:40>(v2059)
  t323 = extract<39:32>(v2059)
  t324 = extract<31:24>(v2059)
  t325 = extract<23:16>(v2059)
  t326 = extract<15:8>(v2059)
  t327 = extract<63:56>(v2049)
  t328 = extract<55:48>(v2049)
  t329 = extract<47:40>(v2049)
  t330 = extract<39:32>(v2049)
  t331 = extract<31:24>(v2049)
  t332 = extract<23:16>(v2049)
  t333 = extract<15:8>(v2049)
  t334 = extract<63:56>(v2858)
  t335 = extract<55:48>(v2858)
  t336 = extract<47:40>(v2858)
  t337 = extract<39:32>(v2858)
  t338 = extract<31:24>(v2858)
  t339 = extract<23:16>(v2858)
  t340 = extract<15:8>(v2858)
  t341 = extract<63:56>(v2904)
  t342 = extract<55:48>(v2904)
  t343 = extract<47:40>(v2904)
  t344 = extract<39:32>(v2904)
  t345 = extract<31:24>(v2904)
  t346 = extract<23:16>(v2904)
  t347 = extract<15:8>(v2904)
  t348 = extract<63:56>(v2937)
  t349 = extract<55:48>(v2937)
  t350 = extract<47:40>(v2937)
  t351 = extract<39:32>(v2937)
  t352 = extract<31:24>(v2937)
  t353 = extract<23:16>(v2937)
  t354 = extract<15:8>(v2937)
  t355 = extract<63:56>(v3002)
  t356 = extract<55:48>(v3002)
  t357 = extract<47:40>(v3002)
  t358 = extract<39:32>(v3002)
  t359 = extract<31:24>(v3002)
  t360 = extract<23:16>(v3002)
  t361 = extract<15:8>(v3002)
  t362 = extract<63:56>(v3043)
  t363 = extract<55:48>(v3043)
  t364 = extract<47:40>(v3043)
  t365 = extract<39:32>(v3043)
  t366 = extract<31:24>(v3043)
  t367 = extract<23:16>(v3043)
  t368 = extract<15:8>(v3043)
  t369 = extract<63:56>(v3639)
  t370 = extract<55:48>(v3639)
  t371 = extract<47:40>(v3639)
  t372 = extract<39:32>(v3639)
  t373 = extract<31:24>(v3639)
  t374 = extract<23:16>(v3639)
  t375 = extract<15:8>(v3639)
  t376 = (v4268 - v4275)
  t377 = extract<31:0>(v4292)
  t378 = ((v4290 == 1) ? 0x1 : 0x0)
  t379 = (v4294 & 0x1)
  t380 = (v4363 - v4370)
  t381 = ((v4385 == 1) ? 0x1 : 0x0)
  t382 = extract<31:0>(v4387)
  t383 = (v4447 - v4454)
  t384 = ((v4462 == 1) ? 0x1 : 0x0)
  t385 = extract<31:0>(v4466)
  t386 = (extract<31:0>(v4387) & extract<31:0>(v4466))
  t387 = (v4475 & v4355)
  t388 = extract<63:56>(v4484)
  t389 = extract<55:48>(v4484)
  t390 = extract<47:40>(v4484)
  t391 = extract<39:32>(v4484)
  t392 = extract<31:24>(v4483)
  t393 = extract<23:16>(v4483)
  t394 = extract<15:8>(v4483)
  t395 = extract<63:56>(v4553)
  t396 = extract<55:48>(v4553)
  t397 = extract<47:40>(v4553)
  t398 = extract<39:32>(v4553)
  t399 = extract<31:24>(v4553)
  t400 = extract<23:16>(v4553)
  t401 = extract<15:8>(v4553)
  t402 = extract<63:56>(v4626)
  t403 = extract<55:48>(v4626)
  t404 = extract<47:40>(v4626)
  t405 = extract<39:32>(v4626)
  t406 = extract<31:24>(v4626)
  t407 = extract<23:16>(v4626)
  t408 = extract<15:8>(v4626)
  t409 = (v5251 - v5258)
  t410 = ((v5266 == 1) ? 0x1 : 0x0)
  t411 = (v5323 - v5330)
  t412 = ((v5338 == 1) ? 0x1 : 0x0)
  t413 = (v5397 - v5404)
  t414 = ((v5412 == 1) ? 0x1 : 0x0)
  t415 = extract<63:56>(v5494)
  t416 = extract<55:48>(v5494)
  t417 = extract<47:40>(v5494)
  t418 = extract<39:32>(v5494)
  t419 = extract<31:24>(v5494)
  t420 = extract<23:16>(v5494)
  t421 = extract<15:8>(v5494)
  t422 = ((((v5338 == 1) ? 0x1 : 0x0) & ((v5266 == 1) ? 0x1 : 0x0)) & ((v5412 == 1) ? 0x1 : 0x0))
  t423 = zext<?>(v5619)
  t424 = (v5620 & 0x1)
  t425 = extract<63:56>(v5624)
  t426 = extract<55:48>(v5624)
  t427 = extract<47:40>(v5624)
  t428 = extract<39:32>(v5624)
  t429 = extract<31:24>(v5623)
  t430 = extract<23:16>(v5623)
  t431 = extract<15:8>(v5623)
  t432 = extract<63:56>(v5646)
  t433 = extract<55:48>(v5646)
  t434 = extract<47:40>(v5646)
  t435 = extract<39:32>(v5646)
  t436 = extract<31:24>(v5646)
  t437 = extract<23:16>(v5646)
  t438 = extract<15:8>(v5646)
  t439 = extract<63:56>(v5737)
  t440 = extract<55:48>(v5737)
  t441 = extract<47:40>(v5737)
  t442 = extract<39:32>(v5737)
  t443 = extract<31:24>(v5737)
  t444 = extract<23:16>(v5737)
  t445 = extract<15:8>(v5737)
  t446 = extract<63:56>(v6050)
  t447 = extract<55:48>(v6050)
  t448 = extract<47:40>(v6050)
  t449 = extract<39:32>(v6050)
  t450 = extract<31:24>(v6050)
  t451 = extract<23:16>(v6050)
  t452 = extract<15:8>(v6050)
  t453 = extract<63:56>(v6040)
  t454 = extract<55:48>(v6040)
  t455 = extract<47:40>(v6040)
  t456 = extract<39:32>(v6040)
  t457 = extract<31:24>(v6040)
  t458 = extract<23:16>(v6040)
  t459 = extract<15:8>(v6040)
  t460 = extract<63:56>(v6229)
  t461 = extract<55:48>(v6229)
  t462 = extract<47:40>(v6229)
  t463 = extract<39:32>(v6229)
  t464 = extract<31:24>(v6229)
  t465 = extract<23:16>(v6229)
  t466 = extract<15:8>(v6229)
  t467 = extract<63:56>(v6612)
  t468 = extract<55:48>(v6612)
  t469 = extract<47:40>(v6612)
  t470 = extract<39:32>(v6612)
  t471 = extract<31:24>(v6612)
  t472 = extract<23:16>(v6612)
  t473 = extract<15:8>(v6612)
  t474 = extract<63:56>(v6986)
  t475 = extract<55:48>(v6986)
  t476 = extract<47:40>(v6986)
  t477 = extract<39:32>(v6986)
  t478 = extract<31:24>(v6986)
  t479 = extract<23:16>(v6986)
  t480 = extract<15:8>(v6986)
  t481 = (v7036 & 0x1)
  t482 = (v7047 & extract<31:0>(v4292))
  t483 = (v7050 & v7039)
  t484 = extract<31:0>(v7078)
  t485 = (v7118 - 0x95e8ef97)
  t486 = (v7121 * v7058)
  t487 = (v7130 + 0x95e8ef97)
  t488 = ((((v5338 == 1) ? 0x1 : 0x0) & ((v5412 == 1) ? 0x1 : 0x0)) & ((v5266 == 1) ? 0x1 : 0x0))
  t489 = zext<?>(v7205)
  t490 = (v7206 & 0x1)
  t491 = (0xec4c8b29 - v7135)
  t492 = -(v7135)
  t493 = (v7246 - v7229)
  t494 = (v7229 + v7135)
  t495 = extract<31:0>((v7256 + v7273))
  t496 = (v7280 + 0xcfeaa0fa)
  t497 = (v7255 - v7283)
  t498 = (v7264 + v7283)
  t499 = (v7296 + 0x7f546f4e)
  t500 = (v7314 * v7209)
  t501 = (v7305 + v7323)
  t502 = extract<31:24>(v7328)
  t503 = extract<23:16>(v7328)
  t504 = extract<15:8>(v7328)
  t505 = (extract<31:0>(v7381) - 0xf71944cc)
  t506 = (v7388 * v7058)
  t507 = (v7397 + 0xf71944cc)
  t508 = (0x7eda1325 - v7402)
  t509 = -(v7402)
  t510 = (v7463 - v7418)
  t511 = extract<31:0>((v7473 + v7453))
  t512 = (v7418 + v7402)
  t513 = (v7472 - v7481)
  t514 = (v7488 + v7481)
  t515 = (v7497 + 0x6b094f5b)
  t516 = (v7515 * v7209)
  t517 = (v7506 + v7524)
  t518 = extract<31:24>(v7529)
  t519 = extract<23:16>(v7529)
  t520 = extract<15:8>(v7529)
  t521 = extract<7:0>(v7529)
  t522 = (0x51c1f282 * v7209)
  t523 = (v7564 + 0x1)
  t524 = extract<31:24>(v7569)
  t525 = extract<23:16>(v7569)
  t526 = extract<15:8>(v7569)
  t527 = extract<7:0>(v7569)
  t528 = extract<63:56>(v7585)
  t529 = extract<55:48>(v7585)
  t530 = extract<47:40>(v7585)
  t531 = extract<39:32>(v7585)
  t532 = extract<31:24>(v7585)
  t533 = extract<23:16>(v7585)
  t534 = extract<15:8>(v7585)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401febcf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fd1365: mov rbp, rsp
    rbp = v2770;

    // 0x140fd136f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140fd1377: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x140fd137f: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140fd1399: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x140fd13a8: mov rcx, rdi
    rcx = v2830;

    // 0x140fd13ab: sub rcx, r13
    rcx = t1;

    // 0x140fd13ae: mov rax, rdx
    rax = v2826;

    // 0x140fd13b1: mov r11, rdx
    r11 = v2826;

    // 0x140fd13b4: imul rax, rcx
    rax = v2834;

    // 0x140fd13c2: mov r8, rbx
    r8 = v2805;

    // 0x140fd13c5: imul r8, rdx
    r8 = t2;

    // 0x140fd13c9: add r8, qword ptr [r12 + 0xe8]
    r8 = t3;

    // 0x140fd13e2: sub rcx, rdx
    rcx = t4;

    // 0x140fd13ef: add r8, rcx
    r8 = t5;

    // 0x140fd13f2: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140fd13fb: imul r8, r11
    r8 = v2896;

    // 0x140fd13ff: add rdx, r13
    rdx = t6;

    // 0x140fd1402: add rdx, r8
    rdx = t7;

    // 0x140fd1405: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140fd140e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140fd141d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140fd1447: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140fd1472: mov r10, r9
    r10 = v2807;

    // 0x140fd147f: mov r8, rbx
    r8 = v2805;

    // 0x140fd1482: sub rdi, rbx
    rdi = t8;

    // 0x140fd1485: mov rdx, rdi
    rdx = v3045;

    // 0x140fd1488: sub rdx, r14
    rdx = t9;

    // 0x140fd1495: add r9, rdx
    r9 = t10;

    // 0x140fd1498: imul r9, r11
    r9 = v3065;

    // 0x140fd149c: add r9, rbx
    r9 = t11;

    // 0x140fd149f: add r9, r14
    r9 = t12;

    // 0x140fd14c4: mov rdx, rdi
    rdx = v3045;

    // 0x140fd14c7: sub rdx, rbx
    rdx = t13;

    // 0x140fd14d4: add r9, rdx
    r9 = t14;

    // 0x140fd14de: imul r9, r11
    r9 = v3131;

    // 0x140fd14e2: add r9, r8
    r9 = t15;

    // 0x140fd14e5: add r9, rbx
    r9 = t16;

    // 0x140fd1503: mov rax, r10
    rax = v3023;

    // 0x140fd150a: mov rdx, rdi
    rdx = v3045;

    // 0x140fd150d: sub rdx, rcx
    rdx = t17;

    // 0x140fd151a: add r9, rdx
    r9 = t18;

    // 0x140fd151d: imul r9, r11
    r9 = v3210;

    // 0x140fd1521: add rcx, r8
    rcx = t19;

    // 0x140fd1524: add rcx, r9
    rcx = t20;

    // 0x140fd153f: mov r11, r10
    r11 = v3240;

    // 0x140fd1542: xor r11, rdx
    r11 = v3242;

    // 0x140fd1549: mov rcx, r11
    rcx = v3253;

    // 0x140fd1550: mov r9, r11
    r9 = v3253;

    // 0x140fd1567: mov r14, r10
    r14 = v3240;

    // 0x140fd156a: xor r14, r11
    r14 = v3289;

    // 0x140fd1571: mov rcx, r14
    rcx = v3300;

    // 0x140fd1578: mov rbx, r14
    rbx = v3300;

    // 0x140fd159a: mov r14, r10
    r14 = v3240;

    // 0x140fd159d: xor r14, rdx
    r14 = v3351;

    // 0x140fd15a4: mov rcx, r14
    rcx = v3362;

    // 0x140fd15ab: mov r15, r14
    r15 = v3362;

    // 0x140fd15e3: mov r14, r10
    r14 = v3240;

    // 0x140fd15e6: xor r14, rdx
    r14 = v3427;

    // 0x140fd15ed: mov rcx, r14
    rcx = v3438;

    // 0x140fd15f4: mov r15, r14
    r15 = v3438;

    // 0x140fd1630: sub r14, r8
    r14 = t21;

    // 0x140fd164f: or rbx, r11
    rbx = v3393;

    // 0x140fd1659: add rcx, rdi
    rcx = t22;

    // 0x140fd165c: imul r14, rax
    r14 = v3518;

    // 0x140fd1667: sub rcx, r14
    rcx = t23;

    // 0x140fd166a: add rdx, r8
    rdx = t24;

    // 0x140fd166d: add rdx, r14
    rdx = t25;

    // 0x140fd1670: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2844;

    // 0x140fd1677: imul rcx, r15
    rcx = v3609;

    // 0x140fd167b: add rdx, rcx
    rdx = t26;

    // 0x140fd168c: xor r10, r11
    r10 = v3658;

    // 0x140fd1693: mov rcx, r10
    rcx = v3667;

    // 0x140fd169a: mov rdi, r10
    rdi = v3667;

    // 0x140fd16a7: mov r8, rdi
    r8 = v3696;

    // 0x140fd16b4: mov rbx, rsi
    rbx = v3015;

    // 0x140fd16b7: xor rbx, r10
    rbx = v3705;

    // 0x140fd16be: mov rcx, rbx
    rcx = v3716;

    // 0x140fd16c5: mov rdi, rbx
    rdi = v3716;

    // 0x140fd16cc: shr rdi, cl
    rdi = v3731;

    // 0x140fd16ee: mov r11, rsi
    r11 = v3015;

    // 0x140fd16f1: xor r11, r10
    r11 = v3778;

    // 0x140fd16f8: mov rcx, r11
    rcx = v3789;

    // 0x140fd16ff: mov r9, r11
    r9 = v3789;

    // 0x140fd171d: mov r11, rsi
    r11 = v3015;

    // 0x140fd1720: xor r11, r10
    r11 = v3836;

    // 0x140fd1727: mov rcx, r11
    rcx = v3847;

    // 0x140fd172e: mov rbx, r11
    rbx = v3847;

    // 0x140fd1769: imul r9, rax
    r9 = v3914;

    // 0x140fd177f: mov r11, rsi
    r11 = v3015;

    // 0x140fd1782: xor r11, r10
    r11 = v3942;

    // 0x140fd1789: mov rcx, r11
    rcx = v3953;

    // 0x140fd1790: mov r14, r11
    r14 = v3953;

    // 0x140fd17bb: mov r8, rax
    r8 = v4014;

    // 0x140fd17cc: xor rsi, r10
    rsi = v4034;

    // 0x140fd17d3: mov rcx, rsi
    rcx = v4043;

    // 0x140fd17da: mov r11, rsi
    r11 = v4043;

    // 0x140fd17e1: shr r11, cl
    r11 = v4058;

    // 0x140fd1802: add rax, r9
    rax = v3922;

    // 0x140fd180f: mov r11, r13
    r11 = v2828;

    // 0x140fd1812: xor r11, r10
    r11 = t27;

    // 0x140fd1815: imul r11, r10
    r11 = t28;

    // 0x140fd1819: mov rcx, r11
    rcx = v4131;

    // 0x140fd181c: shr rcx, 0x3c
    rcx = t29;

    // 0x140fd1820: mov r9, r11
    r9 = v4131;

    // 0x140fd1823: shr r9, 0x20
    r9 = t30;

    // 0x140fd1827: shr r9, cl
    r9 = t31;

    // 0x140fd1834: mov r14, r13
    r14 = v2828;

    // 0x140fd1837: xor r14, rbx
    r14 = t32;

    // 0x140fd183a: imul r14, rbx
    r14 = t33;

    // 0x140fd183e: mov rcx, r14
    rcx = v4171;

    // 0x140fd1841: shr rcx, 0x3c
    rcx = t34;

    // 0x140fd1845: mov rdi, r14
    rdi = v4171;

    // 0x140fd1848: shr rdi, 0x20
    rdi = t35;

    // 0x140fd184c: shr rdi, cl
    rdi = t36;

    // 0x140fd184f: xor r9, r11
    r9 = t37;

    // 0x140fd1852: imul r9, r10
    r9 = t38;

    // 0x140fd1856: xor rdi, r14
    rdi = t39;

    // 0x140fd1859: imul rdi, rbx
    rdi = t40;

    // 0x140fd185d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3023;

    // 0x140fd1863: mov r8, r15
    r8 = v3633;

    // 0x140fd1885: xor r9, rdi
    r9 = t41;

    // 0x140fd1897: sete sil
    rsi = t42;

    // 0x140fd189b: mov ebx, esi
    rbx = t43;

    // 0x140fd18ad: mov r10, r13
    r10 = v2828;

    // 0x140fd18b0: xor r10, r9
    r10 = t44;

    // 0x140fd18b3: imul r10, r9
    r10 = t45;

    // 0x140fd18b7: mov rcx, r10
    rcx = v4315;

    // 0x140fd18ba: shr rcx, 0x3c
    rcx = t46;

    // 0x140fd18be: mov r11, r10
    r11 = v4315;

    // 0x140fd18c1: shr r11, 0x20
    r11 = t47;

    // 0x140fd18c5: shr r11, cl
    r11 = t48;

    // 0x140fd18c8: xor r11, r10
    r11 = t49;

    // 0x140fd18cb: imul r11, r9
    r11 = t50;

    // 0x140fd18cf: and ebx, r8d
    rbx = t51;

    // 0x140fd18d2: xor r11, rdi
    r11 = t52;

    // 0x140fd18e4: sete sil
    rsi = t53;

    // 0x140fd18f8: mov r10, r13
    r10 = v2828;

    // 0x140fd18fb: xor r10, r9
    r10 = t54;

    // 0x140fd18fe: imul r10, r9
    r10 = t55;

    // 0x140fd1902: mov rcx, r10
    rcx = v4407;

    // 0x140fd1905: shr rcx, 0x3c
    rcx = t56;

    // 0x140fd1909: mov r11, r10
    r11 = v4407;

    // 0x140fd190c: shr r11, 0x20
    r11 = t57;

    // 0x140fd1910: shr r11, cl
    r11 = t58;

    // 0x140fd1913: xor r11, r10
    r11 = t59;

    // 0x140fd1916: imul r11, r9
    r11 = t60;

    // 0x140fd191a: xor r11, rdi
    r11 = t61;

    // 0x140fd192f: sete cl
    rcx = t62;

    // 0x140fd1938: and esi, ecx
    rsi = t63;

    // 0x140fd193a: and esi, ebx
    rsi = t64;

    // 0x140fd193c: mov r8, rsi
    r8 = v4484;

    // 0x140fd194d: xor r13, r9
    r13 = t65;

    // 0x140fd1950: imul r13, r9
    r13 = t66;

    // 0x140fd1954: mov rcx, r13
    rcx = v4513;

    // 0x140fd1957: shr rcx, 0x3c
    rcx = t67;

    // 0x140fd195b: mov rsi, r13
    rsi = v4513;

    // 0x140fd195e: shr rsi, 0x20
    rsi = t68;

    // 0x140fd1962: shr rsi, cl
    rsi = t69;

    // 0x140fd1965: xor rsi, r13
    rsi = t70;

    // 0x140fd1968: imul rsi, r9
    rsi = t71;

    // 0x140fd196c: xor rsi, rdi
    rsi = t72;

    // 0x140fd1976: mov rcx, rsi
    rcx = v4553;

    // 0x140fd1979: sub rcx, rax
    rcx = t73;

    // 0x140fd197c: sub rcx, r14
    rcx = v4573;

    // 0x140fd1989: add r15, rcx
    r15 = t74;

    // 0x140fd198c: imul r15, r8
    r15 = t75;

    // 0x140fd199c: mov r13, rdx
    r13 = v4222;

    // 0x140fd19a9: lea rcx, [r14 + r15]
    rcx = v4599;

    // 0x140fd19ad: mov rdx, r15
    rdx = v4599;

    // 0x140fd19b4: add rcx, rax
    rcx = t76;

    // 0x140fd19c1: sub r12, rcx
    r12 = t77;

    // 0x140fd19d1: mov r10, rsi
    r10 = v4659;

    // 0x140fd19d4: xor r10, r9
    r10 = v4661;

    // 0x140fd19db: mov rcx, r10
    rcx = v4672;

    // 0x140fd19e2: mov rdi, r10
    rdi = v4672;

    // 0x140fd19f9: mov r11, rsi
    r11 = v4659;

    // 0x140fd19fc: xor r11, r10
    r11 = v4708;

    // 0x140fd1a03: mov rcx, r11
    rcx = v4719;

    // 0x140fd1a0a: mov rbx, r11
    rbx = v4719;

    // 0x140fd1a30: imul r12, rcx
    r12 = v4651;

    // 0x140fd1a5f: mov r10, rsi
    r10 = v4659;

    // 0x140fd1a62: xor r10, r9
    r10 = v4831;

    // 0x140fd1a69: mov rcx, r10
    rcx = v4842;

    // 0x140fd1a70: mov r11, r10
    r11 = v4842;

    // 0x140fd1aac: mov r10, rsi
    r10 = v4659;

    // 0x140fd1aaf: xor r10, r9
    r10 = v4924;

    // 0x140fd1ab6: mov rcx, r10
    rcx = v4935;

    // 0x140fd1abd: mov r11, r10
    r11 = v4935;

    // 0x140fd1af9: mov r10, rsi
    r10 = v4659;

    // 0x140fd1afc: xor r10, r9
    r10 = v5012;

    // 0x140fd1b03: mov rcx, r10
    rcx = v5023;

    // 0x140fd1b0a: mov r11, r10
    r11 = v5023;

    // 0x140fd1b2f: mov rcx, r11
    rcx = v5081;

    // 0x140fd1b35: sub rcx, r14
    rcx = v5101;

    // 0x140fd1b38: sub rcx, r15
    rcx = t78;

    // 0x140fd1b3b: sub rcx, r12
    rcx = t79;

    // 0x140fd1b48: add r15, rcx
    r15 = t80;

    // 0x140fd1b55: mov r13, qword ptr [rbp - 0x30]
    r13 = v2937;

    // 0x140fd1b59: mov r9, r13
    r9 = v5145;

    // 0x140fd1b5c: xor r9, r10
    r9 = t81;

    // 0x140fd1b5f: imul r9, r10
    r9 = t82;

    // 0x140fd1b63: mov rcx, r9
    rcx = v5156;

    // 0x140fd1b66: shr rcx, 0x3c
    rcx = t83;

    // 0x140fd1b6a: mov rdi, r9
    rdi = v5156;

    // 0x140fd1b6d: shr rdi, 0x20
    rdi = t84;

    // 0x140fd1b71: shr rdi, cl
    rdi = t85;

    // 0x140fd1b74: xor rdi, r9
    rdi = t86;

    // 0x140fd1b81: mov rbx, r13
    rbx = v5145;

    // 0x140fd1b84: xor rbx, r11
    rbx = t87;

    // 0x140fd1b87: imul rbx, r11
    rbx = t88;

    // 0x140fd1b8b: mov rcx, rbx
    rcx = v5203;

    // 0x140fd1b8e: shr rcx, 0x3c
    rcx = t89;

    // 0x140fd1b92: mov r9, rbx
    r9 = v5203;

    // 0x140fd1b95: shr r9, 0x20
    r9 = t90;

    // 0x140fd1b99: shr r9, cl
    r9 = t91;

    // 0x140fd1b9c: imul rdi, r10
    rdi = t92;

    // 0x140fd1ba0: xor r9, rbx
    r9 = t93;

    // 0x140fd1ba3: imul r9, r11
    r9 = t94;

    // 0x140fd1ba7: imul r15, r8
    r15 = v5135;

    // 0x140fd1bab: xor rdi, r9
    rdi = t95;

    // 0x140fd1bc9: mov r10, r13
    r10 = v5145;

    // 0x140fd1bcc: xor r10, rdi
    r10 = t96;

    // 0x140fd1bcf: imul r10, rdi
    r10 = t97;

    // 0x140fd1bd3: mov rcx, r10
    rcx = v5283;

    // 0x140fd1bd6: shr rcx, 0x3c
    rcx = t98;

    // 0x140fd1bda: mov r11, r10
    r11 = v5283;

    // 0x140fd1bdd: shr r11, 0x20
    r11 = t99;

    // 0x140fd1be1: shr r11, cl
    r11 = t100;

    // 0x140fd1be4: xor r11, r10
    r11 = t101;

    // 0x140fd1be7: imul r11, rdi
    r11 = t102;

    // 0x140fd1beb: xor r11, r9
    r11 = t103;

    // 0x140fd1bfb: sete bl
    rbx = t104;

    // 0x140fd1c0b: mov r10, r13
    r10 = v5145;

    // 0x140fd1c0e: xor r10, rdi
    r10 = t105;

    // 0x140fd1c11: imul r10, rdi
    r10 = t106;

    // 0x140fd1c15: mov rcx, r10
    rcx = v5357;

    // 0x140fd1c18: shr rcx, 0x3c
    rcx = t107;

    // 0x140fd1c1c: mov r11, r10
    r11 = v5357;

    // 0x140fd1c1f: shr r11, 0x20
    r11 = t108;

    // 0x140fd1c23: shr r11, cl
    r11 = t109;

    // 0x140fd1c26: xor r11, r10
    r11 = t110;

    // 0x140fd1c29: imul r11, rdi
    r11 = t111;

    // 0x140fd1c2d: xor r11, r9
    r11 = t112;

    // 0x140fd1c3d: sete r11b
    r11 = t113;

    // 0x140fd1c4f: xor r13, r10
    r13 = t114;

    // 0x140fd1c52: imul r13, r10
    r13 = t115;

    // 0x140fd1c56: mov rcx, r13
    rcx = v5429;

    // 0x140fd1c59: shr rcx, 0x3c
    rcx = t116;

    // 0x140fd1c5d: mov rdi, r13
    rdi = v5429;

    // 0x140fd1c60: shr rdi, 0x20
    rdi = t117;

    // 0x140fd1c64: shr rdi, cl
    rdi = t118;

    // 0x140fd1c71: mov r8, qword ptr [rbp - 0x60]
    r8 = v3639;

    // 0x140fd1c79: xor rdi, r13
    rdi = t119;

    // 0x140fd1c7c: imul rdi, r10
    rdi = t120;

    // 0x140fd1c80: xor rdi, r9
    rdi = t121;

    // 0x140fd1c8d: mov r9, qword ptr [rbp - 0x58]
    r9 = v2792;

    // 0x140fd1c94: add r8, rdi
    r8 = t122;

    // 0x140fd1c9b: sub rdi, rax
    rdi = t123;

    // 0x140fd1c9e: sub rdi, r14
    rdi = v5513;

    // 0x140fd1ca1: sub rdi, rdx
    rdi = t124;

    // 0x140fd1ca4: sub rdi, r12
    rdi = t125;

    // 0x140fd1ca7: sub rdi, r15
    rdi = t126;

    // 0x140fd1cb4: add rdx, rdi
    rdx = t127;

    // 0x140fd1cba: add rax, qword ptr [rbp - 0x18]
    rax = t128;

    // 0x140fd1cbe: add rax, r12
    rax = t129;

    // 0x140fd1cc1: add rax, r15
    rax = t130;

    // 0x140fd1cce: add rdi, rax
    rdi = t131;

    // 0x140fd1cd1: and bl, byte ptr [rbp - 1]
    rbx = t132;

    // 0x140fd1cd4: and bl, r11b
    rbx = t133;

    // 0x140fd1cd7: movzx eax, bl
    rax = t134;

    // 0x140fd1cda: and eax, dword ptr [rbp - 0x24]
    rax = t135;

    // 0x140fd1ce1: imul rdx, rax
    rdx = t136;

    // 0x140fd1ce5: add rdi, rdx
    rdi = t137;

    // 0x140fd1d04: mov r10, rcx
    r10 = v5462;

    // 0x140fd1d12: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2904;

    // 0x140fd1d16: add rdi, r10
    rdi = v5690;

    // 0x140fd1d19: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3579;

    // 0x140fd1d20: mov rcx, rbx
    rcx = v5700;

    // 0x140fd1d23: imul rcx, rdi
    rcx = v5692;

    // 0x140fd1d27: sub r9, rcx
    r9 = t138;

    // 0x140fd1d2f: add r9, rcx
    r9 = v5704;

    // 0x140fd1d32: mov r15, qword ptr [rbp - 0x40]
    r15 = v4484;

    // 0x140fd1d36: or r15, qword ptr [rbp - 0x48]
    r15 = t139;

    // 0x140fd1d3a: sub rdi, r9
    rdi = t140;

    // 0x140fd1d41: imul rdi, r15
    rdi = t141;

    // 0x140fd1d4f: mov rax, qword ptr [rbp - 0x10]
    rax = v3023;

    // 0x140fd1d56: sub r8, r9
    r8 = t142;

    // 0x140fd1d59: add r8, r10
    r8 = v5771;

    // 0x140fd1d5c: sub r8, rdi
    r8 = t143;

    // 0x140fd1d69: mov r12, rsi
    r12 = v4659;

    // 0x140fd1d6c: xor r12, r11
    r12 = v5795;

    // 0x140fd1d73: mov rcx, r12
    rcx = v5806;

    // 0x140fd1d7a: mov r14, r12
    r14 = v5806;

    // 0x140fd1d8e: add r13, r8
    r13 = t144;

    // 0x140fd1d9b: mov rax, rsi
    rax = v4659;

    // 0x140fd1d9e: xor rax, r8
    rax = v5845;

    // 0x140fd1da5: mov rcx, rax
    rcx = v5856;

    // 0x140fd1dac: mov rsi, rax
    rsi = v5856;

    // 0x140fd1db3: shr rsi, cl
    rsi = v5871;

    // 0x140fd1dcb: mov rcx, r14
    rcx = v5892;

    // 0x140fd1dde: add rdx, r9
    rdx = v5720;

    // 0x140fd1de1: sub rsi, r9
    rsi = t145;

    // 0x140fd1de4: add rsi, r10
    rsi = v5944;

    // 0x140fd1de7: mov r8, qword ptr [rbp - 0x38]
    r8 = v4779;

    // 0x140fd1deb: imul r13, r8
    r13 = v5837;

    // 0x140fd1def: sub rsi, rdi
    rsi = t146;

    // 0x140fd1df2: lea rax, [rdi + r13]
    rax = t147;

    // 0x140fd1df6: sub rsi, r13
    rsi = t148;

    // 0x140fd1e03: add rcx, rsi
    rcx = t149;

    // 0x140fd1e06: add rdx, rax
    rdx = t150;

    // 0x140fd1e09: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5737;

    // 0x140fd1e0d: sub rsi, rax
    rsi = t151;

    // 0x140fd1e10: mov r9, qword ptr [rbp - 0x98]
    r9 = v5052;

    // 0x140fd1e17: imul rcx, r9
    rcx = v5986;

    // 0x140fd1e1b: add rdx, rcx
    rdx = t152;

    // 0x140fd1e1e: sub rsi, rcx
    rsi = t153;

    // 0x140fd1e21: mov r11, qword ptr [rbp - 0x18]
    r11 = v5624;

    // 0x140fd1e25: imul rsi, r11
    rsi = t154;

    // 0x140fd1e29: add rsi, rdx
    rsi = t155;

    // 0x140fd1e2c: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x140fd1e30: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5646;

    // 0x140fd1e47: add rax, qword ptr [rbp - 0x68]
    rax = t156;

    // 0x140fd1e58: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3043;

    // 0x140fd1e5f: imul rdx, rdi
    rdx = t157;

    // 0x140fd1e63: add rdx, qword ptr [rbp - 0xd8]
    rdx = t158;

    // 0x140fd1e6a: mov r10, rbx
    r10 = v5700;

    // 0x140fd1e6d: mov rcx, rbx
    rcx = v5700;

    // 0x140fd1e70: imul rcx, rax
    rcx = v6076;

    // 0x140fd1e74: sub rdx, rcx
    rdx = t159;

    // 0x140fd1e77: mov rsi, rdx
    rsi = v6115;

    // 0x140fd1e84: add rdx, rsi
    rdx = t160;

    // 0x140fd1e87: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4228;

    // 0x140fd1e8b: or rsi, r8
    rsi = v6135;

    // 0x140fd1e8e: or rsi, r11
    rsi = t161;

    // 0x140fd1e91: mov r8, rsi
    r8 = v6144;

    // 0x140fd1e94: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4484;

    // 0x140fd1e98: or rsi, r9
    rsi = t162;

    // 0x140fd1e9b: or rsi, r8
    rsi = t163;

    // 0x140fd1e9e: mov rbx, rsi
    rbx = v6162;

    // 0x140fd1eab: imul rsi, rdi
    rsi = t164;

    // 0x140fd1eaf: sub rax, rcx
    rax = t165;

    // 0x140fd1eb2: add rcx, rsi
    rcx = t166;

    // 0x140fd1eb5: mov r11, qword ptr [rbp - 0x70]
    r11 = v4014;

    // 0x140fd1ebd: sub rax, rdx
    rax = v6177;

    // 0x140fd1ec0: add rcx, rdx
    rcx = v6185;

    // 0x140fd1ecd: add rdx, rcx
    rdx = t167;

    // 0x140fd1ed0: imul rax, rbx
    rax = t168;

    // 0x140fd1ed4: add rdx, rax
    rdx = t169;

    // 0x140fd1ee9: imul r8, rdi
    r8 = t170;

    // 0x140fd1ef7: mov rdx, rdi
    rdx = v6093;

    // 0x140fd1efa: imul rdx, rax
    rdx = t171;

    // 0x140fd1f01: imul rax, rdi
    rax = t172;

    // 0x140fd1f05: add rax, qword ptr [rbp - 0xe0]
    rax = t173;

    // 0x140fd1f16: mov r9, qword ptr [rbp - 0x50]
    r9 = v2963;

    // 0x140fd1f1a: lea rcx, [r9 + rsi]
    rcx = v6281;

    // 0x140fd1f1e: add rcx, rdx
    rcx = t174;

    // 0x140fd1f21: mov rdi, r10
    rdi = v6107;

    // 0x140fd1f24: mov r12, r10
    r12 = v6107;

    // 0x140fd1f27: imul rdi, rcx
    rdi = v6287;

    // 0x140fd1f2b: sub rax, rdi
    rax = t175;

    // 0x140fd1f38: add r13, rax
    r13 = t176;

    // 0x140fd1f3f: add r13, rdi
    r13 = v6299;

    // 0x140fd1f50: sub rax, r13
    rax = t177;

    // 0x140fd1f53: add rax, rdx
    rax = t178;

    // 0x140fd1f56: sub rcx, r13
    rcx = t179;

    // 0x140fd1f59: mov rdx, rcx
    rdx = v6355;

    // 0x140fd1f5c: imul rdx, r15
    rdx = t180;

    // 0x140fd1f60: sub rax, rdx
    rax = t181;

    // 0x140fd1f63: add rax, rsi
    rax = t182;

    // 0x140fd1f70: imul rsi, r10
    rsi = v6385;

    // 0x140fd1f74: mov rdi, r10
    rdi = v6107;

    // 0x140fd1f81: imul rdi, r9
    rdi = v6393;

    // 0x140fd1f9e: sub rsi, rdi
    rsi = v6387;

    // 0x140fd1fac: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4779;

    // 0x140fd1fb0: imul rax, rdi
    rax = v6377;

    // 0x140fd1fb4: sub rsi, r9
    rsi = v6435;

    // 0x140fd1fc4: imul r9, rdi
    r9 = v6482;

    // 0x140fd1fe0: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5052;

    // 0x140fd1fe7: imul rdi, rsi
    rdi = v6526;

    // 0x140fd1fef: or rsi, qword ptr [rbp - 0x18]
    rsi = t183;

    // 0x140fd1ff3: sub rcx, rdx
    rcx = t184;

    // 0x140fd1ff6: sub rcx, rax
    rcx = t185;

    // 0x140fd1ff9: imul rcx, rsi
    rcx = t186;

    // 0x140fd1ffd: add r13, r8
    r13 = t187;

    // 0x140fd2000: add r13, rdx
    r13 = t188;

    // 0x140fd2003: add r13, rax
    r13 = t189;

    // 0x140fd2010: add rax, r13
    rax = t190;

    // 0x140fd2013: add rax, rcx
    rax = t191;

    // 0x140fd2016: mov r9, qword ptr [rbp - 0x78]
    r9 = v2673;

    // 0x140fd202b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2976;

    // 0x140fd2036: mov rdx, r10
    rdx = v6107;

    // 0x140fd204b: add rax, rcx
    rax = v6637;

    // 0x140fd206a: add rsi, rcx
    rsi = v6663;

    // 0x140fd206d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3023;

    // 0x140fd2077: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3002;

    // 0x140fd207e: mov rdx, rdi
    rdx = v6698;

    // 0x140fd2081: and rdx, 0xffffffffffffff00
    rdx = t192;

    // 0x140fd208c: or r11, rdx
    r11 = t193;

    // 0x140fd2099: mov rcx, r11
    rcx = v6711;

    // 0x140fd209c: imul rcx, r13
    rcx = t194;

    // 0x140fd20a0: add rcx, rdi
    rcx = t195;

    // 0x140fd20a3: imul r10, rcx
    r10 = v6726;

    // 0x140fd20aa: imul r13, r11
    r13 = t196;

    // 0x140fd20ae: sub r13, r10
    r13 = t197;

    // 0x140fd20b1: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4014;

    // 0x140fd20b9: sub rcx, r10
    rcx = t198;

    // 0x140fd20bc: sub rcx, r13
    rcx = v6763;

    // 0x140fd20bf: imul rcx, rbx
    rcx = t199;

    // 0x140fd20c3: mov r8, rbx
    r8 = v6169;

    // 0x140fd20c6: or r8, rdx
    r8 = v6783;

    // 0x140fd20cd: add rsi, rax
    rsi = v6653;

    // 0x140fd20e1: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x140fd2107: shr rbx, 0x20
    rbx = 0x83ceb203;

    // 0x140fd2116: mov rdx, r12
    rdx = v6297;

    // 0x140fd2123: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2989;

    // 0x140fd2140: add rax, rsi
    rax = v6899;

    // 0x140fd215f: add r12, rsi
    r12 = v6923;

    // 0x140fd2166: add r12, rax
    r12 = v6913;

    // 0x140fd217a: imul rax, r11
    rax = t200;

    // 0x140fd217e: add rax, r10
    rax = t201;

    // 0x140fd2181: add rax, r13
    rax = v6970;

    // 0x140fd2184: add rcx, rax
    rcx = t202;

    // 0x140fd218e: mov rax, qword ptr [rbp - 0x10]
    rax = v3023;

    // 0x140fd219c: mov rax, qword ptr [rbp - 0xa0]
    rax = v2844;

    // 0x140fd21a3: and r13d, eax
    r13 = 0x1;

    // 0x140fd21a6: mov ecx, dword ptr [rbp - 0x8c]
    rcx = t203;

    // 0x140fd21ac: and ecx, eax
    rcx = t204;

    // 0x140fd21ae: mov r12d, dword ptr [rbp - 0x88]
    r12 = t205;

    // 0x140fd21b5: and r12d, dword ptr [rbp - 0x90]
    r12 = t206;

    // 0x140fd21bc: and r12d, ecx
    r12 = t207;

    // 0x140fd21c9: mov r11, qword ptr [rbp - 0x58]
    r11 = v2792;

    // 0x140fd21d0: add rdx, qword ptr [rbp - 0xc0]
    rdx = t208;

    // 0x140fd21ef: mov esi, edx
    rsi = t209;

    // 0x140fd21f1: sub esi, eax
    rsi = t210;

    // 0x140fd21f3: imul esi, r12d
    rsi = t211;

    // 0x140fd21f7: add esi, eax
    rsi = t212;

    // 0x140fd220c: and r10d, ecx
    r10 = 0x1;

    // 0x140fd220f: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5903;

    // 0x140fd2219: mov cl, byte ptr [rbp - 3]
    rcx = t213;

    // 0x140fd221c: and cl, byte ptr [rbp - 2]
    rcx = t214;

    // 0x140fd221f: and cl, byte ptr [rbp - 1]
    rcx = t215;

    // 0x140fd2222: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7007;

    // 0x140fd2228: movzx ecx, cl
    rcx = t216;

    // 0x140fd222b: and ecx, eax
    rcx = t217;

    // 0x140fd223d: sub eax, esi
    rax = t218;

    // 0x140fd223f: imul eax, edi
    rax = t218;

    // 0x140fd2242: mov r11, rdi
    r11 = v7198;

    // 0x140fd2245: mov edi, esi
    rdi = t212;

    // 0x140fd2247: neg edi
    rdi = t219;

    // 0x140fd2249: sub edi, eax
    rdi = t220;

    // 0x140fd224b: add eax, esi
    rax = t221;

    // 0x140fd2254: lea esi, [rdi + r9]
    rsi = t222;

    // 0x140fd2258: add esi, 0xcfeaa0fa
    rsi = t223;

    // 0x140fd225e: imul esi, r10d
    rsi = t223;

    // 0x140fd2262: sub edi, esi
    rdi = t224;

    // 0x140fd2264: add eax, esi
    rax = t225;

    // 0x140fd2266: add edi, 0x7f546f4e
    rdi = t226;

    // 0x140fd226c: imul edi, ecx
    rdi = t227;

    // 0x140fd226f: add eax, edi
    rax = t228;

    // 0x140fd2271: mov r9, qword ptr [rbp - 0x78]
    r9 = v2673;

    // 0x140fd227c: add r15d, ebx
    r15 = 0x5ac3b935;

    // 0x140fd228d: shr rdx, 0x20
    rdx = t229;

    // 0x140fd2291: sub edx, r8d
    rdx = t230;

    // 0x140fd2294: imul edx, r12d
    rdx = t231;

    // 0x140fd2298: add edx, r8d
    rdx = t232;

    // 0x140fd229f: sub r14d, edx
    r14 = t233;

    // 0x140fd22a2: imul r14d, r11d
    r14 = t233;

    // 0x140fd22a6: mov r8, qword ptr [rbp - 0x100]
    r8 = v2950;

    // 0x140fd22ad: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x140fd22c8: mov eax, edx
    rax = t232;

    // 0x140fd22ca: neg eax
    rax = t234;

    // 0x140fd22cc: sub eax, r14d
    rax = t235;

    // 0x140fd22cf: lea edi, [rax + rsi]
    rdi = t236;

    // 0x140fd22d2: imul edi, r10d
    rdi = t236;

    // 0x140fd22d6: add r14d, edx
    r14 = t237;

    // 0x140fd22d9: sub eax, edi
    rax = t238;

    // 0x140fd22db: add r14d, edi
    r14 = t239;

    // 0x140fd22de: add eax, 0x6b094f5b
    rax = t240;

    // 0x140fd22e3: imul eax, ecx
    rax = t241;

    // 0x140fd22e6: add r14d, eax
    r14 = t242;

    // 0x140fd22e9: mov r12, r9
    r12 = v7337;

    // 0x140fd22f3: shr rsi, 0x20
    rsi = 0x1;

    // 0x140fd22fe: imul eax, ecx
    rax = t243;

    // 0x140fd2301: add eax, esi
    rax = t244;

    // 0x140fd230a: mov rax, qword ptr [rbp - 0x60]
    rax = v5494;

    // 0x140fd2315: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6536;

    // 0x140fd2319: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6505;

    // 0x140fd232d: imul rax, qword ptr [rbp - 0x18]
    rax = t245;

    // 0x140fd2332: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6395;

    // 0x140fd2339: add rcx, qword ptr [rbp - 0x50]
    rcx = v7626;

    // 0x140fd233d: add rcx, qword ptr [rbp - 0x48]
    rcx = v7634;

    // 0x140fd2348: add rcx, rax
    rcx = t246;

    // 0x140fd2355: add rax, rcx
    rax = t247;

    // 0x140fd2358: add rax, qword ptr [rbp - 0x30]
    rax = t248;

    // 0x140fd2363: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x14041e352: mov rbp, qword ptr [r12 + 0x19c]
    rbp = t249;

    // 0x14041e35a: mov ecx, dword ptr [r12 + 0x198]
    rcx = t228;

    // 0x1403aa85e: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x1403aa863;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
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
    *(uint8_t*)0x7fff001fee77 = t257;
    *(uint8_t*)0x7fff001fee76 = t258;
    *(uint8_t*)0x7fff001fee75 = t259;
    *(uint8_t*)0x7fff001fee74 = t260;
    *(uint8_t*)0x7fff001fee73 = t261;
    *(uint8_t*)0x7fff001fee72 = t262;
    *(uint8_t*)0x7fff001fee71 = t263;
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
    *(uint8_t*)0x7fff001fee97 = t264;
    *(uint8_t*)0x7fff001fee96 = t265;
    *(uint8_t*)0x7fff001fee95 = t266;
    *(uint8_t*)0x7fff001fee94 = t267;
    *(uint8_t*)0x7fff001fee93 = t268;
    *(uint8_t*)0x7fff001fee92 = t269;
    *(uint8_t*)0x7fff001fee91 = t270;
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
    *(uint8_t*)0x7fff001feecf = t271;
    *(uint8_t*)0x7fff001feece = t272;
    *(uint8_t*)0x7fff001feecd = t273;
    *(uint8_t*)0x7fff001feecc = t274;
    *(uint8_t*)0x7fff001feecb = t275;
    *(uint8_t*)0x7fff001feeca = t276;
    *(uint8_t*)0x7fff001feec9 = t277;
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
    *(uint8_t*)0x7fff001fee27 = t278;
    *(uint8_t*)0x7fff001fee26 = t279;
    *(uint8_t*)0x7fff001fee25 = t280;
    *(uint8_t*)0x7fff001fee24 = t281;
    *(uint8_t*)0x7fff001fee23 = t282;
    *(uint8_t*)0x7fff001fee22 = t283;
    *(uint8_t*)0x7fff001fee21 = t284;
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
    *(uint8_t*)0x7fff001fef2f = t285;
    *(uint8_t*)0x7fff001fef2e = t286;
    *(uint8_t*)0x7fff001fef2d = t287;
    *(uint8_t*)0x7fff001fef2c = t288;
    *(uint8_t*)0x7fff001fef2b = t289;
    *(uint8_t*)0x7fff001fef2a = t290;
    *(uint8_t*)0x7fff001fef29 = t291;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t292;
    *(uint8_t*)0x7fff001fef3e = t293;
    *(uint8_t*)0x7fff001fef3d = t294;
    *(uint8_t*)0x7fff001fef3c = t295;
    *(uint8_t*)0x7fff001fef3b = t296;
    *(uint8_t*)0x7fff001fef3a = t297;
    *(uint8_t*)0x7fff001fef39 = t298;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t299;
    *(uint8_t*)0x7fff001fef46 = t300;
    *(uint8_t*)0x7fff001fef45 = t301;
    *(uint8_t*)0x7fff001fef44 = t302;
    *(uint8_t*)0x7fff001fef43 = t303;
    *(uint8_t*)0x7fff001fef42 = t304;
    *(uint8_t*)0x7fff001fef41 = t305;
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
    *(uint8_t*)0x7fff001fef67 = t306;
    *(uint8_t*)0x7fff001fef66 = t307;
    *(uint8_t*)0x7fff001fef65 = t308;
    *(uint8_t*)0x7fff001fef64 = t309;
    *(uint8_t*)0x7fff001fef63 = t310;
    *(uint8_t*)0x7fff001fef62 = t311;
    *(uint8_t*)0x7fff001fef61 = t312;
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
    *(uint8_t*)0x7fff001fef97 = t313;
    *(uint8_t*)0x7fff001fef96 = t314;
    *(uint8_t*)0x7fff001fef95 = t315;
    *(uint8_t*)0x7fff001fef94 = t316;
    *(uint8_t*)0x7fff001fef93 = t317;
    *(uint8_t*)0x7fff001fef92 = t318;
    *(uint8_t*)0x7fff001fef91 = t319;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t320;
    *(uint8_t*)0x7fff001fef9e = t321;
    *(uint8_t*)0x7fff001fef9d = t322;
    *(uint8_t*)0x7fff001fef9c = t323;
    *(uint8_t*)0x7fff001fef9b = t324;
    *(uint8_t*)0x7fff001fef9a = t325;
    *(uint8_t*)0x7fff001fef99 = t326;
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
    *(uint8_t*)0x7fff001fefb7 = t327;
    *(uint8_t*)0x7fff001fefb6 = t328;
    *(uint8_t*)0x7fff001fefb5 = t329;
    *(uint8_t*)0x7fff001fefb4 = t330;
    *(uint8_t*)0x7fff001fefb3 = t331;
    *(uint8_t*)0x7fff001fefb2 = t332;
    *(uint8_t*)0x7fff001fefb1 = t333;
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

    // 0x1403aa86d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401febe0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401febf1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fd1364: push rbp
    *(uint8_t*)0x7fff001fee37 = t306;
    *(uint8_t*)0x7fff001fee36 = t307;
    *(uint8_t*)0x7fff001fee35 = t308;
    *(uint8_t*)0x7fff001fee34 = t309;
    *(uint8_t*)0x7fff001fee33 = t310;
    *(uint8_t*)0x7fff001fee32 = t311;
    *(uint8_t*)0x7fff001fee31 = t312;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fd1373: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xdd;
    *(uint8_t*)0x7fff001fedde = 0xfe;
    *(uint8_t*)0x7fff001feddd = 0x9f;
    *(uint8_t*)0x7fff001feddc = 0x23;
    *(uint8_t*)0x7fff001feddb = 0xd;
    *(uint8_t*)0x7fff001fedda = 0xa1;
    *(uint8_t*)0x7fff001fedd9 = 0x13;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x140fd1393: cmp r9, rax
    *(bytes<0>*)<sym> = 0x89a1bddb77c9aa86;

    // 0x140fd13d1: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t334;
    *(uint8_t*)0x7fff001fedce = t335;
    *(uint8_t*)0x7fff001fedcd = t336;
    *(uint8_t*)0x7fff001fedcc = t337;
    *(uint8_t*)0x7fff001fedcb = t338;
    *(uint8_t*)0x7fff001fedca = t339;
    *(uint8_t*)0x7fff001fedc9 = t340;
    *(uint64_t*)0x7fff001fedc8 = v2858;

    // 0x140fd13f7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t341;
    *(uint8_t*)0x7fff001fee16 = t342;
    *(uint8_t*)0x7fff001fee15 = t343;
    *(uint8_t*)0x7fff001fee14 = t344;
    *(uint8_t*)0x7fff001fee13 = t345;
    *(uint8_t*)0x7fff001fee12 = t346;
    *(uint8_t*)0x7fff001fee11 = t347;
    *(uint64_t*)0x7fff001fee10 = v2904;

    // 0x140fd140a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t348;
    *(uint8_t*)0x7fff001fee06 = t349;
    *(uint8_t*)0x7fff001fee05 = t350;
    *(uint8_t*)0x7fff001fee04 = t351;
    *(uint8_t*)0x7fff001fee03 = t352;
    *(uint8_t*)0x7fff001fee02 = t353;
    *(uint8_t*)0x7fff001fee01 = t354;
    *(uint64_t*)0x7fff001fee00 = v2937;

    // 0x140fd1416: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v2950;

    // 0x140fd1425: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2963;

    // 0x140fd1431: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2976;

    // 0x140fd1440: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2989;

    // 0x140fd144f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t355;
    *(uint8_t*)0x7fff001fed46 = t356;
    *(uint8_t*)0x7fff001fed45 = t357;
    *(uint8_t*)0x7fff001fed44 = t358;
    *(uint8_t*)0x7fff001fed43 = t359;
    *(uint8_t*)0x7fff001fed42 = t360;
    *(uint8_t*)0x7fff001fed41 = t361;
    *(uint64_t*)0x7fff001fed40 = v3002;

    // 0x140fd1478: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x20;
    *(uint8_t*)0x7fff001fed5e = 0x35;
    *(uint8_t*)0x7fff001fed5d = 0xcd;
    *(uint8_t*)0x7fff001fed5c = 0x3e;
    *(uint8_t*)0x7fff001fed5b = 0xf7;
    *(uint8_t*)0x7fff001fed5a = 0x4b;
    *(uint8_t*)0x7fff001fed59 = 0x96;
    *(uint64_t*)0x7fff001fed58 = v3025;

    // 0x140fd14bd: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x7d;
    *(uint8_t*)0x7fff001fed56 = 0xae;
    *(uint8_t*)0x7fff001fed55 = 0x93;
    *(uint8_t*)0x7fff001fed54 = 0xee;
    *(uint8_t*)0x7fff001fed53 = 0x10;
    *(uint8_t*)0x7fff001fed52 = 0xc;
    *(uint8_t*)0x7fff001fed51 = 0x3c;
    *(uint64_t*)0x7fff001fed50 = v3101;

    // 0x140fd14d7: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2844;

    // 0x140fd14f2: mov byte ptr [rdx + r9], cl
    *(uint8_t*)0x7fff001fed20 = 0x0;

    // 0x140fd1506: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3023;

    // 0x140fd1629: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t362;
    *(uint8_t*)0x7fff001fed6e = t363;
    *(uint8_t*)0x7fff001fed6d = t364;
    *(uint8_t*)0x7fff001fed6c = t365;
    *(uint8_t*)0x7fff001fed6b = t366;
    *(uint8_t*)0x7fff001fed6a = t367;
    *(uint8_t*)0x7fff001fed69 = t368;
    *(uint64_t*)0x7fff001fed68 = v3043;

    // 0x140fd1636: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140fd1646: cmp r15, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd1660: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3579;

    // 0x140fd167e: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t369;
    *(uint8_t*)0x7fff001fedd6 = t370;
    *(uint8_t*)0x7fff001fedd5 = t371;
    *(uint8_t*)0x7fff001fedd4 = t372;
    *(uint8_t*)0x7fff001fedd3 = t373;
    *(uint8_t*)0x7fff001fedd2 = t374;
    *(uint8_t*)0x7fff001fedd1 = t375;
    *(uint64_t*)0x7fff001fedd0 = v3639;

    // 0x140fd16d6: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xd4;
    *(uint8_t*)0x7fff001fed66 = 0x6a;
    *(uint8_t*)0x7fff001fed65 = 0xf1;
    *(uint8_t*)0x7fff001fed64 = 0xc0;
    *(uint8_t*)0x7fff001fed63 = 0x6c;
    *(uint8_t*)0x7fff001fed62 = 0x29;
    *(uint8_t*)0x7fff001fed61 = 0x64;
    *(uint64_t*)0x7fff001fed60 = v3749;

    // 0x140fd17ae: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb442c3cb972bbef;

    // 0x140fd17be: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4014;

    // 0x140fd1869: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4228;

    // 0x140fd1894: cmp r9, rcx
    *(bytes<0>*)<sym> = t376;

    // 0x140fd189b: mov ebx, esi
    *(bytes<0>*)<sym> = t377;

    // 0x140fd189d: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t378;
    *(uint32_t*)0x7fff001feda0 = t377;

    // 0x140fd18cf: and ebx, r8d
    *(bytes<0>*)<sym> = t379;

    // 0x140fd18e1: cmp r11, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x140fd18e8: mov dword ptr [rbp - 0x8c], esi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t381;
    *(uint32_t*)0x7fff001feda4 = t382;

    // 0x140fd1927: cmp r11, rcx
    *(bytes<0>*)<sym> = t383;

    // 0x140fd1932: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = t384;
    *(uint32_t*)0x7fff001feda8 = t385;

    // 0x140fd1938: and esi, ecx
    *(bytes<0>*)<sym> = t386;

    // 0x140fd193a: and esi, ebx
    *(bytes<0>*)<sym> = t387;

    // 0x140fd193f: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t388;
    *(uint8_t*)0x7fff001fedf6 = t389;
    *(uint8_t*)0x7fff001fedf5 = t390;
    *(uint8_t*)0x7fff001fedf4 = t391;
    *(uint8_t*)0x7fff001fedf3 = t392;
    *(uint8_t*)0x7fff001fedf2 = t393;
    *(uint8_t*)0x7fff001fedf1 = t394;
    *(uint64_t*)0x7fff001fedf0 = v4484;

    // 0x140fd196f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t395;
    *(uint8_t*)0x7fff001fed76 = t396;
    *(uint8_t*)0x7fff001fed75 = t397;
    *(uint8_t*)0x7fff001fed74 = t398;
    *(uint8_t*)0x7fff001fed73 = t399;
    *(uint8_t*)0x7fff001fed72 = t400;
    *(uint8_t*)0x7fff001fed71 = t401;
    *(uint64_t*)0x7fff001fed70 = v4553;

    // 0x140fd199f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x19d7af0619a2894;

    // 0x140fd19b0: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t402;
    *(uint8_t*)0x7fff001fee1e = t403;
    *(uint8_t*)0x7fff001fee1d = t404;
    *(uint8_t*)0x7fff001fee1c = t405;
    *(uint8_t*)0x7fff001fee1b = t406;
    *(uint8_t*)0x7fff001fee1a = t407;
    *(uint8_t*)0x7fff001fee19 = t408;
    *(uint64_t*)0x7fff001fee18 = v4626;

    // 0x140fd1a22: mov dword ptr [rbp - 0x24], r8d
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x140fd1a2c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4779;

    // 0x140fd1a44: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd1a4e: mov dword ptr [rbp - 0x84], r9d
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x140fd1a94: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd1a9e: mov dword ptr [rbp - 0x80], r9d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x1;
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x140fd1adb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd1ae6: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x140fd1b17: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5052;

    // 0x140fd1b28: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x40;
    *(uint8_t*)0x7fff001fed86 = 0x74;
    *(uint8_t*)0x7fff001fed85 = 0x74;
    *(uint8_t*)0x7fff001fed84 = 0x51;
    *(uint8_t*)0x7fff001fed83 = 0x99;
    *(uint8_t*)0x7fff001fed82 = 0x8d;
    *(uint8_t*)0x7fff001fed81 = 0x82;
    *(uint64_t*)0x7fff001fed80 = v5081;

    // 0x140fd1bb8: cmp rdi, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x140fd1bbb: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t410;
    *(uint8_t*)0x7fff001fee2f = t410;

    // 0x140fd1bf8: cmp r11, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x140fd1bfe: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t412;
    *(uint8_t*)0x7fff001fee2d = t412;

    // 0x140fd1c3a: cmp r11, rcx
    *(bytes<0>*)<sym> = t413;

    // 0x140fd1c41: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = t414;
    *(uint8_t*)0x7fff001fee2e = t414;

    // 0x140fd1c97: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t415;
    *(uint8_t*)0x7fff001fedd6 = t416;
    *(uint8_t*)0x7fff001fedd5 = t417;
    *(uint8_t*)0x7fff001fedd4 = t418;
    *(uint8_t*)0x7fff001fedd3 = t419;
    *(uint8_t*)0x7fff001fedd2 = t420;
    *(uint8_t*)0x7fff001fedd1 = t421;
    *(uint64_t*)0x7fff001fedd0 = v5494;

    // 0x140fd1cd7: movzx eax, bl
    *(bytes<0>*)<sym> = t422;
    *(bytes<0>*)<sym> = t423;

    // 0x140fd1cda: and eax, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t424;

    // 0x140fd1cdd: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t425;
    *(uint8_t*)0x7fff001fee1e = t426;
    *(uint8_t*)0x7fff001fee1d = t427;
    *(uint8_t*)0x7fff001fee1c = t428;
    *(uint8_t*)0x7fff001fee1b = t429;
    *(uint8_t*)0x7fff001fee1a = t430;
    *(uint8_t*)0x7fff001fee19 = t431;
    *(uint64_t*)0x7fff001fee18 = v5624;

    // 0x140fd1ce8: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t432;
    *(uint8_t*)0x7fff001fee06 = t433;
    *(uint8_t*)0x7fff001fee05 = t434;
    *(uint8_t*)0x7fff001fee04 = t435;
    *(uint8_t*)0x7fff001fee03 = t436;
    *(uint8_t*)0x7fff001fee02 = t437;
    *(uint8_t*)0x7fff001fee01 = t438;
    *(uint64_t*)0x7fff001fee00 = v5646;

    // 0x140fd1d3d: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t439;
    *(uint8_t*)0x7fff001fee16 = t440;
    *(uint8_t*)0x7fff001fee15 = t441;
    *(uint8_t*)0x7fff001fee14 = t442;
    *(uint8_t*)0x7fff001fee13 = t443;
    *(uint8_t*)0x7fff001fee12 = t444;
    *(uint8_t*)0x7fff001fee11 = t445;
    *(uint64_t*)0x7fff001fee10 = v5737;

    // 0x140fd1dc4: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xaa;
    *(uint8_t*)0x7fff001fed8e = 0x3a;
    *(uint8_t*)0x7fff001fed8d = 0xb6;
    *(uint8_t*)0x7fff001fed8c = 0x61;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0x83;
    *(uint8_t*)0x7fff001fed89 = 0xc;
    *(uint64_t*)0x7fff001fed88 = v5903;

    // 0x140fd1e34: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t446;
    *(uint8_t*)0x7fff001fee46 = t447;
    *(uint8_t*)0x7fff001fee45 = t448;
    *(uint8_t*)0x7fff001fee44 = t449;
    *(uint8_t*)0x7fff001fee43 = t450;
    *(uint8_t*)0x7fff001fee42 = t451;
    *(uint8_t*)0x7fff001fee41 = t452;
    *(uint64_t*)0x7fff001fee40 = v6050;

    // 0x140fd1e38: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t453;
    *(uint8_t*)0x7fff001fee76 = t454;
    *(uint8_t*)0x7fff001fee75 = t455;
    *(uint8_t*)0x7fff001fee74 = t456;
    *(uint8_t*)0x7fff001fee73 = t457;
    *(uint8_t*)0x7fff001fee72 = t458;
    *(uint8_t*)0x7fff001fee71 = t459;
    *(uint64_t*)0x7fff001fee70 = v6040;

    // 0x140fd1ed7: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t460;
    *(uint8_t*)0x7fff001fef2e = t461;
    *(uint8_t*)0x7fff001fef2d = t462;
    *(uint8_t*)0x7fff001fef2c = t463;
    *(uint8_t*)0x7fff001fef2b = t464;
    *(uint8_t*)0x7fff001fef2a = t465;
    *(uint8_t*)0x7fff001fef29 = t466;
    *(uint64_t*)0x7fff001fef28 = v6229;

    // 0x140fd1f85: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0xe3;
    *(uint8_t*)0x7fff001fee16 = 0x1;
    *(uint8_t*)0x7fff001fee15 = 0x5b;
    *(uint8_t*)0x7fff001fee14 = 0x4a;
    *(uint8_t*)0x7fff001fee13 = 0x7a;
    *(uint8_t*)0x7fff001fee12 = 0xf7;
    *(uint8_t*)0x7fff001fee11 = 0x78;
    *(uint64_t*)0x7fff001fee10 = v6395;

    // 0x140fd1f9a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6420;

    // 0x140fd1fa8: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6451;

    // 0x140fd1fc8: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x93;
    *(uint8_t*)0x7fff001fedf6 = 0x27;
    *(uint8_t*)0x7fff001fedf5 = 0x72;
    *(uint8_t*)0x7fff001fedf4 = 0x16;
    *(uint8_t*)0x7fff001fedf3 = 0xf5;
    *(uint8_t*)0x7fff001fedf2 = 0x83;
    *(uint8_t*)0x7fff001fedf1 = 0x4a;
    *(uint64_t*)0x7fff001fedf0 = v6490;

    // 0x140fd1fcf: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x89;
    *(uint8_t*)0x7fff001fedfe = 0xd7;
    *(uint8_t*)0x7fff001fedfd = 0x32;
    *(uint8_t*)0x7fff001fedfc = 0x9e;
    *(uint8_t*)0x7fff001fedfb = 0x8f;
    *(uint8_t*)0x7fff001fedfa = 0x85;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v6505;

    // 0x140fd1feb: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x6f;
    *(uint8_t*)0x7fff001fedce = 0x40;
    *(uint8_t*)0x7fff001fedcd = 0x1d;
    *(uint8_t*)0x7fff001fedcc = 0x5a;
    *(uint8_t*)0x7fff001fedcb = 0xa4;
    *(uint8_t*)0x7fff001fedca = 0xd2;
    *(uint8_t*)0x7fff001fedc9 = 0xb4;
    *(uint64_t*)0x7fff001fedc8 = v6536;

    // 0x140fd201a: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t467;
    *(uint8_t*)0x7fff001fef36 = t468;
    *(uint8_t*)0x7fff001fef35 = t469;
    *(uint8_t*)0x7fff001fef34 = t470;
    *(uint8_t*)0x7fff001fef33 = t471;
    *(uint8_t*)0x7fff001fef32 = t472;
    *(uint8_t*)0x7fff001fef31 = t473;
    *(uint64_t*)0x7fff001fef30 = v6612;

    // 0x140fd20d0: mov qword ptr [r9 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6796;

    // 0x140fd2169: mov qword ptr [r9 + 0x128], r12
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6945;

    // 0x140fd2187: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t474;
    *(uint8_t*)0x7fff001fefb6 = t475;
    *(uint8_t*)0x7fff001fefb5 = t476;
    *(uint8_t*)0x7fff001fefb4 = t477;
    *(uint8_t*)0x7fff001fefb3 = t478;
    *(uint8_t*)0x7fff001fefb2 = t479;
    *(uint8_t*)0x7fff001fefb1 = t480;
    *(uint64_t*)0x7fff001fefb0 = v6986;

    // 0x140fd2195: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7007;

    // 0x140fd21a6: mov ecx, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t382;

    // 0x140fd21ac: and ecx, eax
    *(bytes<0>*)<sym> = t481;

    // 0x140fd21ae: mov r12d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t385;

    // 0x140fd21b5: and r12d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t482;

    // 0x140fd21bc: and r12d, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x140fd21ef: mov esi, edx
    *(bytes<0>*)<sym> = t484;

    // 0x140fd21f1: sub esi, eax
    *(bytes<0>*)<sym> = t485;

    // 0x140fd21f3: imul esi, r12d
    *(bytes<0>*)<sym> = t486;

    // 0x140fd21f7: add esi, eax
    *(bytes<0>*)<sym> = t487;

    // 0x140fd2228: movzx ecx, cl
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x140fd222b: and ecx, eax
    *(bytes<0>*)<sym> = t490;

    // 0x140fd223d: sub eax, esi
    *(bytes<0>*)<sym> = t491;

    // 0x140fd2247: neg edi
    *(bytes<0>*)<sym> = t492;

    // 0x140fd2249: sub edi, eax
    *(bytes<0>*)<sym> = t493;

    // 0x140fd224b: add eax, esi
    *(bytes<0>*)<sym> = t494;

    // 0x140fd2254: lea esi, [rdi + r9]
    *(bytes<0>*)<sym> = t495;

    // 0x140fd2258: add esi, 0xcfeaa0fa
    *(bytes<0>*)<sym> = t496;

    // 0x140fd2262: sub edi, esi
    *(bytes<0>*)<sym> = t497;

    // 0x140fd2264: add eax, esi
    *(bytes<0>*)<sym> = t498;

    // 0x140fd2266: add edi, 0x7f546f4e
    *(bytes<0>*)<sym> = t499;

    // 0x140fd226c: imul edi, ecx
    *(bytes<0>*)<sym> = t500;

    // 0x140fd226f: add eax, edi
    *(bytes<0>*)<sym> = t501;

    // 0x140fd2275: mov dword ptr [r9 + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t502;
    *(uint8_t*)0x7fff001fefda = t503;
    *(uint8_t*)0x7fff001fefd9 = t504;
    *(uint32_t*)0x7fff001fefd8 = v7328;

    // 0x140fd2291: sub edx, r8d
    *(bytes<0>*)<sym> = t505;

    // 0x140fd2294: imul edx, r12d
    *(bytes<0>*)<sym> = t506;

    // 0x140fd2298: add edx, r8d
    *(bytes<0>*)<sym> = t507;

    // 0x140fd229f: sub r14d, edx
    *(bytes<0>*)<sym> = t508;

    // 0x140fd22ca: neg eax
    *(bytes<0>*)<sym> = t509;

    // 0x140fd22cc: sub eax, r14d
    *(bytes<0>*)<sym> = t510;

    // 0x140fd22cf: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t511;

    // 0x140fd22d6: add r14d, edx
    *(bytes<0>*)<sym> = t512;

    // 0x140fd22d9: sub eax, edi
    *(bytes<0>*)<sym> = t513;

    // 0x140fd22db: add r14d, edi
    *(bytes<0>*)<sym> = t514;

    // 0x140fd22de: add eax, 0x6b094f5b
    *(bytes<0>*)<sym> = t515;

    // 0x140fd22e3: imul eax, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x140fd22e6: add r14d, eax
    *(bytes<0>*)<sym> = t517;

    // 0x140fd22ec: mov dword ptr [r9 + 0x19c], r14d
    *(uint8_t*)0x7fff001fefdf = t518;
    *(uint8_t*)0x7fff001fefde = t519;
    *(uint8_t*)0x7fff001fefdd = t520;
    *(uint8_t*)0x7fff001fefdc = t521;
    *(uint32_t*)0x7fff001fefdc = v7529;

    // 0x140fd22fe: imul eax, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x140fd2301: add eax, esi
    *(bytes<0>*)<sym> = t523;

    // 0x140fd2303: mov dword ptr [r9 + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = t524;
    *(uint8_t*)0x7fff001fefe2 = t525;
    *(uint8_t*)0x7fff001fefe1 = t526;
    *(uint8_t*)0x7fff001fefe0 = t527;
    *(uint32_t*)0x7fff001fefe0 = v7569;

    // 0x140fd230e: mov qword ptr [r9 + 0x1a4], rax
    *(uint8_t*)0x7fff001fefeb = t528;
    *(uint8_t*)0x7fff001fefea = t529;
    *(uint8_t*)0x7fff001fefe9 = t530;
    *(uint8_t*)0x7fff001fefe8 = t531;
    *(uint8_t*)0x7fff001fefe7 = t532;
    *(uint8_t*)0x7fff001fefe6 = t533;
    *(uint8_t*)0x7fff001fefe5 = t534;
    *(uint64_t*)0x7fff001fefe4 = v7585;
```
