# Devirtualized pseudocode — chain driver_140482762

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140482762` |
| seed | `0x41fd358721454243` |
| insns_emulated | `3678` |
| expected_insns | `1006` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4942c9ebb2af44af` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 961 |
| raw mem_writes | 6278 |
| stmts after lifting | 2103 |
| constant-only writes before fold | 1092 |
| constant-only writes after fold  | 1092 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 587 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x4942c9ebb2af304b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4942c9ebb2af44b1
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2831)
    t2 = (v2863 + v2856)
    t3 = (v2890 + v2882)
    t4 = (v2938 - v2831)
    t5 = (v2940 - v2904)
    t6 = zext<?>(v3050)
    t7 = zext<?>(v3053)
    t8 = zext<?>(v3061)
    t9 = zext<?>(v3064)
   t10 = (v3072 >> 0x16)
   t11 = zext<?>(v3081)
   t12 = zext<?>(v3084)
   t13 = zext<?>(v3100)
   t14 = zext<?>(v3109)
   t15 = (v3101 << 0x16)
   t16 = (v3065 | v3117)
   t17 = (v3131 >> 0x2c)
   t18 = zext<?>(v3148)
   t19 = (v3157 & v3124)
   t20 = (v3180 + v3159)
   t21 = (v3149 << 0x2c)
   t22 = (v3188 + v3196)
   t23 = (v3227 - v3213)
   t24 = (v3243 + v3213)
   t25 = (v3251 + v3261)
   t26 = (v4256 ^ v4254)
   t27 = (v4260 * v4254)
   t28 = (v4271 >> 0x3c)
   t29 = (v4280 >> 0x20)
   t30 = (v4282 >> (zext<64>(extract<7:0>(v4273)) & 0x3f))
   t31 = (v4298 ^ v4296)
   t32 = (v4300 * v4296)
   t33 = (v4311 >> 0x3c)
   t34 = (v4320 >> 0x20)
   t35 = (v4322 >> (zext<64>(extract<7:0>(v4313)) & 0x3f))
   t36 = (v4289 ^ v4267)
   t37 = (v4336 * v4254)
   t38 = (v4329 ^ v4307)
   t39 = (v4347 * v4296)
   t40 = (v4360 ^ v4358)
   t41 = (v4362 * v4358)
   t42 = (v4373 >> 0x3c)
   t43 = (v4382 >> 0x20)
   t44 = (v4384 >> (zext<64>(extract<7:0>(v4375)) & 0x3f))
   t45 = (v4391 ^ v4369)
   t46 = (v4398 * v4358)
   t47 = (v4405 ^ v4343)
   t48 = (v4418 ^ v4416)
   t49 = (v4420 * v4416)
   t50 = (v4431 >> 0x3c)
   t51 = (v4440 >> 0x20)
   t52 = (v4442 >> (zext<64>(extract<7:0>(v4433)) & 0x3f))
   t53 = (v4456 ^ v4409)
   t54 = (v4449 ^ v4427)
   t55 = (v4465 * v4416)
   t56 = (v4472 ^ v4343)
   t57 = (v4483 ^ v4476)
   t58 = (v4354 ^ v4343)
   t59 = (v4510 + v4492)
   t60 = (v4485 | v4458)
   t61 = concat(0x0, ((v4532 == 1) ? 0x1 : 0x0))
   t62 = (v4538 ^ v4536)
   t63 = (v4540 * v4536)
   t64 = (v4551 >> 0x3c)
   t65 = (v4560 >> 0x20)
   t66 = (v4562 >> (zext<64>(extract<7:0>(v4553)) & 0x3f))
   t67 = (v4569 ^ v4547)
   t68 = (v4576 * v4536)
   t69 = (v4583 ^ v4343)
   t70 = concat(0x0, ((v4609 == 1) ? 0x1 : 0x0))
   t71 = (v4617 ^ v4615)
   t72 = (v4619 * v4615)
   t73 = (v4630 >> 0x3c)
   t74 = (v4639 >> 0x20)
   t75 = (v4641 >> (zext<64>(extract<7:0>(v4632)) & 0x3f))
   t76 = (v4655 + v4657)
   t77 = zext<?>(v4768)
   t78 = (v4648 ^ v4626)
   t79 = (v4787 * v4615)
   t80 = (v4800 ^ v4798)
   t81 = (v4802 * v4798)
   t82 = (v4813 >> 0x3c)
   t83 = (v4822 >> 0x20)
   t84 = (v4824 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
   t85 = (v4831 ^ v4809)
   t86 = (v4838 * v4798)
   t87 = (v4845 ^ v4794)
   t88 = (v4858 ^ v4856)
   t89 = (v4860 * v4856)
   t90 = (v4871 >> 0x3c)
   t91 = (v4880 >> 0x20)
   t92 = (v4882 >> (zext<64>(extract<7:0>(v4873)) & 0x3f))
   t93 = (v4896 ^ v4849)
   t94 = (v4889 ^ v4867)
   t95 = (v4905 * v4856)
   t96 = (v4912 ^ v4794)
   t97 = (v4923 ^ v4916)
   t98 = (v4512 * v4769)
   t99 = (v4960 - v4932)
  t100 = (v4925 | v4898)
  t101 = concat(extract<63:8>(v4974), ((v4979 == 1) ? 0x1 : 0x0))
  t102 = concat(extract<63:8>(v4974), (((v4979 == 1) ? 0x1 : 0x0) & 0x1))
  t103 = (v4992 ^ v4990)
  t104 = (v4994 * v4990)
  t105 = (v5005 >> 0x3c)
  t106 = (v5014 >> 0x20)
  t107 = (v5016 >> (zext<64>(extract<7:0>(v5007)) & 0x3f))
  t108 = (v5023 ^ v5001)
  t109 = (v5030 * v4990)
  t110 = (v5037 ^ v4794)
  t111 = concat(0x0, ((v5056 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5063)
  t113 = zext<?>(v5066)
  t114 = (v3046 ^ v5087)
  t115 = (v5089 * v5087)
  t116 = (v5100 >> 0x3c)
  t117 = (v5109 >> 0x20)
  t118 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
  t119 = (v5118 ^ v5096)
  t120 = (v5125 * v5087)
  t121 = (v5132 ^ v4794)
  t122 = (v4970 + v4932)
  t123 = (v5136 - v5143)
  t124 = (v5159 + v5151)
  t125 = (v5161 * v5074)
  t126 = (v5169 + v5143)
  t127 = (v5183 ^ v5181)
  t128 = (v5185 * v5181)
  t129 = (v5196 >> 0x3c)
  t130 = (v5205 >> 0x20)
  t131 = (v5207 >> (zext<64>(extract<7:0>(v5198)) & 0x3f))
  t132 = (v5223 ^ v5221)
  t133 = (v5225 * v5221)
  t134 = (v5236 >> 0x3c)
  t135 = (v5245 >> 0x20)
  t136 = (v5247 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
  t137 = (v5214 ^ v5192)
  t138 = (v5261 * v5181)
  t139 = (v5254 ^ v5232)
  t140 = (v5272 * v5221)
  t141 = (v5279 ^ v5268)
  t142 = (v5290 ^ v5283)
  t143 = (v5301 ^ v5299)
  t144 = (v5303 * v5299)
  t145 = (v5314 >> 0x3c)
  t146 = (v5323 >> 0x20)
  t147 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
  t148 = (v5332 ^ v5310)
  t149 = (v5339 * v5299)
  t150 = (v5346 ^ v5268)
  t151 = (v5357 ^ v5350)
  t152 = (v5368 ^ v5366)
  t153 = (v5381 * v5366)
  t154 = (v5392 >> 0x3c)
  t155 = (v5401 >> 0x20)
  t156 = (v5403 >> (zext<64>(extract<7:0>(v5394)) & 0x3f))
  t157 = (v5359 | v5292)
  t158 = (v5410 ^ v5388)
  t159 = (v5424 * v5366)
  t160 = (v5431 ^ v5268)
  t161 = (v5442 ^ v5435)
  t162 = (v5462 - v5173)
  t163 = (v5444 | v5417)
  t164 = concat(0x0, ((v5494 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v5500)
  t166 = (v5523 ^ v5521)
  t167 = (v5525 * v5521)
  t168 = (v5536 >> 0x3c)
  t169 = (v5545 >> 0x20)
  t170 = (v5547 >> (zext<64>(extract<7:0>(v5538)) & 0x3f))
  t171 = (v5554 ^ v5532)
  t172 = (v5561 * v5521)
  t173 = (v5568 ^ v5268)
  t174 = (v5590 - v5173)
  t175 = (v5592 - v5485)
  t176 = (v5608 + v5600)
  t177 = (v5610 * v5508)
  t178 = (v5485 + v5807)
  t179 = (v5822 + v5173)
  t180 = (v5832 - v5824)
  t181 = (v6044 - v5173)
  t182 = (v6046 - v5485)
  t183 = (v6054 - v5807)
  t184 = (v6062 - v5855)
  t185 = (v6078 + v6070)
  t186 = (v5824 + v4669)
  t187 = (v6088 + v5855)
  t188 = (v6096 + v6152)
  t189 = (v6213 | v4942)
  t190 = (v6236 | v5472)
  t191 = (v6255 * v6238)
  t192 = (v6263 - v6257)
  t193 = (v6247 - v6257)
  t194 = (v6279 - v6297)
  t195 = (v6287 + v6297)
  t196 = (v6329 - v6331)
  t197 = (v6333 + v6108)
  t198 = (v6351 + v6349)
  t199 = (v6361 | v6238)
  t200 = (v6353 * v6226)
  t201 = (v6379 - v6331)
  t202 = (v6381 - v6375)
  t203 = (v6389 * v6368)
  t204 = (v6397 + v6375)
  t205 = (v6412 + v6331)
  t206 = (v6368 | v6226)
  t207 = (v6530 * v6511)
  t208 = (v6561 * v6226)
  t209 = (v7254 + v6117)
  t210 = (v7266 - v7256)
  t211 = (v7250 + v7268)
  t212 = -(v7256)
  t213 = (v7292 - v7286)
  t214 = (v7300 + v7264)
  t215 = (v7268 + v4163)
  t216 = (v7316 - v7286)
  t217 = (v7286 + v7256)
  t218 = (v7340 * v7342)
  t219 = (v7324 - v7344)
  t220 = (v7308 - v7344)
  t221 = (v7332 + v7344)
  t222 = (v7356 - v7374)
  t223 = (v7364 + v7374)
  t224 = (v7394 + v7386)
  t225 = (v7463 * v6368)
  t226 = (v7496 + v7494)
  t227 = (v7500 - v7498)
  t228 = (v6586 - v7498)
  t229 = (v7514 - v7510)
  t230 = (v7530 + v7522)
  t231 = (v7494 + v7510)
  t232 = (v6037 - v7540)
  t233 = (v7532 * v7342)
  t234 = (v7548 - v7556)
  t235 = (v7568 + v7560)
  t236 = (v7510 + v7498)
  t237 = (v7578 + v7556)
  t238 = (v7594 + v7586)
  t239 = (v7633 + v5572)
  t240 = (v7641 * v7342)
  t241 = (v7651 + v7659)
  t242 = (v7682 * v7684)
  t243 = (v7690 * v7684)
  t244 = (v7696 + v7692)
  t245 = (v7692 - v7706)
  t246 = (v7718 + v7710)
  t247 = (v7720 * v5067)
  t248 = (v7710 - v7728)
  t249 = (v7740 + v7732)
  t250 = (v7742 + 0x11bfc)
  t251 = (v7732 - v7758)
  t252 = (v7770 + v7762)
  t253 = (v7772 * v7342)
  t254 = (v7762 - v7780)
  t255 = (v7792 + v7784)
  t256 = (v7784 - v7802)
  t257 = (v7814 + v7806)
  t258 = (v7686 + v7631)
  t259 = (v7828 + v7706)
  t260 = (v7836 + v7728)
  t261 = (v7844 + v7758)
  t262 = (v7852 + v7780)
  t263 = (v7860 + v7802)
  t264 = (v7884 + v7876)
  t265 = (v7886 + v7182)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2054)
  t281 = extract<55:48>(v2054)
  t282 = extract<47:40>(v2054)
  t283 = extract<39:32>(v2054)
  t284 = extract<31:24>(v2054)
  t285 = extract<23:16>(v2054)
  t286 = extract<15:8>(v2054)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2056)
  t295 = extract<55:48>(v2056)
  t296 = extract<47:40>(v2056)
  t297 = extract<39:32>(v2056)
  t298 = extract<31:24>(v2056)
  t299 = extract<23:16>(v2056)
  t300 = extract<15:8>(v2056)
  t301 = extract<63:56>(v2051)
  t302 = extract<55:48>(v2051)
  t303 = extract<47:40>(v2051)
  t304 = extract<39:32>(v2051)
  t305 = extract<31:24>(v2051)
  t306 = extract<23:16>(v2051)
  t307 = extract<15:8>(v2051)
  t308 = extract<63:56>(v2053)
  t309 = extract<55:48>(v2053)
  t310 = extract<47:40>(v2053)
  t311 = extract<39:32>(v2053)
  t312 = extract<31:24>(v2053)
  t313 = extract<23:16>(v2053)
  t314 = extract<15:8>(v2053)
  t315 = extract<63:56>(v2055)
  t316 = extract<55:48>(v2055)
  t317 = extract<47:40>(v2055)
  t318 = extract<39:32>(v2055)
  t319 = extract<31:24>(v2055)
  t320 = extract<23:16>(v2055)
  t321 = extract<15:8>(v2055)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<63:56>(v2403)
  t330 = extract<55:48>(v2403)
  t331 = extract<47:40>(v2403)
  t332 = extract<39:32>(v2403)
  t333 = extract<31:24>(v2403)
  t334 = extract<23:16>(v2403)
  t335 = extract<15:8>(v2403)
  t336 = extract<63:56>(v2059)
  t337 = extract<55:48>(v2059)
  t338 = extract<47:40>(v2059)
  t339 = extract<39:32>(v2059)
  t340 = extract<31:24>(v2059)
  t341 = extract<23:16>(v2059)
  t342 = extract<15:8>(v2059)
  t343 = extract<63:56>(v2049)
  t344 = extract<55:48>(v2049)
  t345 = extract<47:40>(v2049)
  t346 = extract<39:32>(v2049)
  t347 = extract<31:24>(v2049)
  t348 = extract<23:16>(v2049)
  t349 = extract<15:8>(v2049)
  t350 = extract<63:56>(v2831)
  t351 = extract<55:48>(v2831)
  t352 = extract<47:40>(v2831)
  t353 = extract<39:32>(v2831)
  t354 = extract<31:24>(v2831)
  t355 = extract<23:16>(v2831)
  t356 = extract<15:8>(v2831)
  t357 = extract<63:56>(v2900)
  t358 = extract<55:48>(v2900)
  t359 = extract<47:40>(v2900)
  t360 = extract<39:32>(v2900)
  t361 = extract<31:24>(v2900)
  t362 = extract<23:16>(v2900)
  t363 = extract<15:8>(v2900)
  t364 = extract<63:56>(v2956)
  t365 = extract<55:48>(v2956)
  t366 = extract<47:40>(v2956)
  t367 = extract<39:32>(v2956)
  t368 = extract<31:24>(v2956)
  t369 = extract<23:16>(v2956)
  t370 = extract<15:8>(v2956)
  t371 = extract<31:0>(v3046)
  t372 = (v3050 & 0x3fffff)
  t373 = extract<31:0>((0x598 + v3046))
  t374 = (v3061 & 0x3fffff)
  t375 = extract<31:0>(v3074)
  t376 = (v3081 & 0x3fffff)
  t377 = (v3064 - v3053)
  t378 = (extract<31:0>(v3074) + zext<?>(v3094))
  t379 = (0x3fffff & v3100)
  t380 = (v3109 - v3084)
  t381 = (extract<31:0>(v3133) + zext<?>(v3142))
  t382 = extract<63:56>(v3265)
  t383 = extract<55:48>(v3265)
  t384 = extract<47:40>(v3265)
  t385 = extract<39:32>(v3265)
  t386 = extract<31:24>(v3265)
  t387 = extract<23:16>(v3265)
  t388 = extract<15:8>(v3265)
  t389 = extract<63:56>(v4492)
  t390 = extract<55:48>(v4492)
  t391 = extract<47:40>(v4492)
  t392 = extract<39:32>(v4492)
  t393 = extract<31:24>(v4492)
  t394 = extract<23:16>(v4492)
  t395 = extract<15:8>(v4492)
  t396 = (v4587 - v4594)
  t397 = extract<63:56>(v4682)
  t398 = extract<55:48>(v4682)
  t399 = extract<47:40>(v4682)
  t400 = extract<39:32>(v4682)
  t401 = extract<31:24>(v4682)
  t402 = extract<23:16>(v4682)
  t403 = extract<15:8>(v4682)
  t404 = extract<63:56>(v4695)
  t405 = extract<55:48>(v4695)
  t406 = extract<47:40>(v4695)
  t407 = extract<39:32>(v4695)
  t408 = extract<31:24>(v4695)
  t409 = extract<23:16>(v4695)
  t410 = extract<15:8>(v4695)
  t411 = extract<63:56>(v4708)
  t412 = extract<55:48>(v4708)
  t413 = extract<47:40>(v4708)
  t414 = extract<39:32>(v4708)
  t415 = extract<31:24>(v4708)
  t416 = extract<23:16>(v4708)
  t417 = extract<15:8>(v4708)
  t418 = extract<63:56>(v4721)
  t419 = extract<55:48>(v4721)
  t420 = extract<47:40>(v4721)
  t421 = extract<39:32>(v4721)
  t422 = extract<31:24>(v4721)
  t423 = extract<23:16>(v4721)
  t424 = extract<15:8>(v4721)
  t425 = extract<63:56>(v4734)
  t426 = extract<55:48>(v4734)
  t427 = extract<47:40>(v4734)
  t428 = extract<39:32>(v4734)
  t429 = extract<31:24>(v4734)
  t430 = extract<23:16>(v4734)
  t431 = extract<15:8>(v4734)
  t432 = (extract<31:0>(v4613) & extract<31:0>(v4534))
  t433 = extract<63:56>(v4769)
  t434 = extract<55:48>(v4769)
  t435 = extract<47:40>(v4769)
  t436 = extract<39:32>(v4769)
  t437 = extract<31:24>(v4768)
  t438 = extract<23:16>(v4768)
  t439 = extract<15:8>(v4768)
  t440 = (v5041 - v5048)
  t441 = (((v4979 == 1) ? 0x1 : 0x0) & 0x1)
  t442 = zext<?>(v5062)
  t443 = (extract<31:0>(v5060) & v5063)
  t444 = extract<63:56>(v5067)
  t445 = extract<55:48>(v5067)
  t446 = extract<47:40>(v5067)
  t447 = extract<39:32>(v5067)
  t448 = extract<31:24>(v5066)
  t449 = extract<23:16>(v5066)
  t450 = extract<15:8>(v5066)
  t451 = extract<63:56>(v4258)
  t452 = extract<55:48>(v4258)
  t453 = extract<47:40>(v4258)
  t454 = extract<39:32>(v4258)
  t455 = extract<31:24>(v4258)
  t456 = extract<23:16>(v4258)
  t457 = extract<15:8>(v4258)
  t458 = (extract<31:0>(v5498) & 0x1)
  t459 = extract<63:56>(v5501)
  t460 = extract<55:48>(v5501)
  t461 = extract<47:40>(v5501)
  t462 = extract<39:32>(v5501)
  t463 = extract<31:24>(v5500)
  t464 = extract<23:16>(v5500)
  t465 = extract<15:8>(v5500)
  t466 = extract<63:56>(v5572)
  t467 = extract<55:48>(v5572)
  t468 = extract<47:40>(v5572)
  t469 = extract<39:32>(v5572)
  t470 = extract<31:24>(v5572)
  t471 = extract<23:16>(v5572)
  t472 = extract<15:8>(v5572)
  t473 = extract<63:56>(v6186)
  t474 = extract<55:48>(v6186)
  t475 = extract<47:40>(v6186)
  t476 = extract<39:32>(v6186)
  t477 = extract<31:24>(v6186)
  t478 = extract<23:16>(v6186)
  t479 = extract<15:8>(v6186)
  t480 = extract<63:56>(v6368)
  t481 = extract<55:48>(v6368)
  t482 = extract<47:40>(v6368)
  t483 = extract<39:32>(v6368)
  t484 = extract<31:24>(v6368)
  t485 = extract<23:16>(v6368)
  t486 = extract<15:8>(v6368)
  t487 = extract<63:56>(v6420)
  t488 = extract<55:48>(v6420)
  t489 = extract<47:40>(v6420)
  t490 = extract<39:32>(v6420)
  t491 = extract<31:24>(v6420)
  t492 = extract<23:16>(v6420)
  t493 = extract<15:8>(v6420)
  t494 = extract<63:56>(v6226)
  t495 = extract<55:48>(v6226)
  t496 = extract<47:40>(v6226)
  t497 = extract<39:32>(v6226)
  t498 = extract<31:24>(v6226)
  t499 = extract<23:16>(v6226)
  t500 = extract<15:8>(v6226)
  t501 = extract<63:56>(v6569)
  t502 = extract<55:48>(v6569)
  t503 = extract<47:40>(v6569)
  t504 = extract<39:32>(v6569)
  t505 = extract<31:24>(v6569)
  t506 = extract<23:16>(v6569)
  t507 = extract<15:8>(v6569)
  t508 = extract<63:56>(v7182)
  t509 = extract<55:48>(v7182)
  t510 = extract<47:40>(v7182)
  t511 = extract<39:32>(v7182)
  t512 = extract<31:24>(v7182)
  t513 = extract<23:16>(v7182)
  t514 = extract<15:8>(v7182)
  t515 = extract<63:56>(v6321)
  t516 = extract<55:48>(v6321)
  t517 = extract<47:40>(v6321)
  t518 = extract<39:32>(v6321)
  t519 = extract<31:24>(v6321)
  t520 = extract<23:16>(v6321)
  t521 = extract<15:8>(v6321)
  t522 = extract<63:56>(v7206)
  t523 = extract<55:48>(v7206)
  t524 = extract<47:40>(v7206)
  t525 = extract<39:32>(v7206)
  t526 = extract<31:24>(v7206)
  t527 = extract<23:16>(v7206)
  t528 = extract<15:8>(v7206)
  t529 = extract<63:56>(v6541)
  t530 = extract<55:48>(v6541)
  t531 = extract<47:40>(v6541)
  t532 = extract<39:32>(v6541)
  t533 = extract<31:24>(v6541)
  t534 = extract<23:16>(v6541)
  t535 = extract<15:8>(v6541)
  t536 = extract<63:56>(v7410)
  t537 = extract<55:48>(v7410)
  t538 = extract<47:40>(v7410)
  t539 = extract<39:32>(v7410)
  t540 = extract<31:24>(v7410)
  t541 = extract<23:16>(v7410)
  t542 = extract<15:8>(v7410)
  t543 = extract<63:56>(v7475)
  t544 = extract<55:48>(v7475)
  t545 = extract<47:40>(v7475)
  t546 = extract<39:32>(v7475)
  t547 = extract<31:24>(v7475)
  t548 = extract<23:16>(v7475)
  t549 = extract<15:8>(v7475)
  t550 = extract<63:56>(v7610)
  t551 = extract<55:48>(v7610)
  t552 = extract<47:40>(v7610)
  t553 = extract<39:32>(v7610)
  t554 = extract<31:24>(v7610)
  t555 = extract<23:16>(v7610)
  t556 = extract<15:8>(v7610)
  t557 = extract<63:56>(v7663)
  t558 = extract<55:48>(v7663)
  t559 = extract<47:40>(v7663)
  t560 = extract<39:32>(v7663)
  t561 = extract<31:24>(v7663)
  t562 = extract<23:16>(v7663)
  t563 = extract<15:8>(v7663)
  t564 = extract<7:0>(v7962)
  t565 = (0x2 * extract<7:0>(v7962))
  t566 = (0x3 * extract<7:0>(v7962))
  t567 = (0x4 * extract<7:0>(v7962))
  t568 = (0x5 * extract<7:0>(v7962))
  t569 = (0x6 * extract<7:0>(v7962))
  t570 = (0x7 * extract<7:0>(v7962))
  t571 = (0x8 * extract<7:0>(v7962))
  t572 = (0x9 * extract<7:0>(v7962))
  t573 = (0xa * extract<7:0>(v7962))
  t574 = (0xb * extract<7:0>(v7962))
  t575 = (0xc * extract<7:0>(v7962))
  t576 = (0xd * extract<7:0>(v7962))
  t577 = (0xe * extract<7:0>(v7962))
  t578 = (0xf * extract<7:0>(v7962))
  t579 = (0x10 * extract<7:0>(v7962))
  t580 = (0x11 * extract<7:0>(v7962))
  t581 = (0x12 * extract<7:0>(v7962))
  t582 = (0x13 * extract<7:0>(v7962))
  t583 = (0x14 * extract<7:0>(v7962))
  t584 = (0x15 * extract<7:0>(v7962))
  t585 = (0x16 * extract<7:0>(v7962))
  t586 = (0x17 * extract<7:0>(v7962))
  t587 = (0x18 * extract<7:0>(v7962))
  t588 = (0x19 * extract<7:0>(v7962))
  t589 = (0x1a * extract<7:0>(v7962))
  t590 = (0x1b * extract<7:0>(v7962))
  t591 = (0x1c * extract<7:0>(v7962))
  t592 = (0x1d * extract<7:0>(v7962))
  t593 = (0x1e * extract<7:0>(v7962))
  t594 = (0x1f * extract<7:0>(v7962))
  t595 = (0x20 * extract<7:0>(v7962))
  t596 = (0x21 * extract<7:0>(v7962))
  t597 = (0x22 * extract<7:0>(v7962))
  t598 = (0x23 * extract<7:0>(v7962))
  t599 = (0x24 * extract<7:0>(v7962))
  t600 = (0x25 * extract<7:0>(v7962))
  t601 = (0x26 * extract<7:0>(v7962))
  t602 = (0x27 * extract<7:0>(v7962))
  t603 = (0x28 * extract<7:0>(v7962))
  t604 = (0x29 * extract<7:0>(v7962))
  t605 = (0x2a * extract<7:0>(v7962))
  t606 = (0x2b * extract<7:0>(v7962))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414d79ef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a8befd: mov rbp, rsp
    rbp = v2783;

    // 0x141a8bf07: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141a8bf13: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141a8bf1f: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141a8bf27: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141a8bf50: sub rcx, rsi
    rcx = t1;

    // 0x141a8bf57: add rcx, rax
    rcx = t2;

    // 0x141a8bf64: add rax, rcx
    rax = t3;

    // 0x141a8bf67: imul rax, r10
    rax = v2892;

    // 0x141a8bf6b: mov rdi, rax
    rdi = v2900;

    // 0x141a8bf8d: mov rax, rcx
    rax = v2936;

    // 0x141a8bf90: sub rax, rsi
    rax = t4;

    // 0x141a8bf93: sub rax, rdi
    rax = t5;

    // 0x141a8bf96: imul rax, r11
    rax = v2948;

    // 0x141a8bfd1: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x141a8bfde: mov esi, r13d
    rsi = t6;

    // 0x141a8bfe1: and esi, edx
    rsi = t7;

    // 0x141a8bfe3: lea eax, [r13 + 0x598]
    rax = t8;

    // 0x141a8bfea: and eax, edx
    rax = t9;

    // 0x141a8bfec: mov rdi, r13
    rdi = v3046;

    // 0x141a8bfef: shr rdi, 0x16
    rdi = t10;

    // 0x141a8bff3: mov ebx, edi
    rbx = t11;

    // 0x141a8bff5: and ebx, edx
    rbx = t12;

    // 0x141a8bff9: adc edi, 0
    rdi = t13;

    // 0x141a8bffc: and edx, edi
    rdx = t14;

    // 0x141a8bffe: shl rdi, 0x16
    rdi = t15;

    // 0x141a8c002: or rax, rdi
    rax = t16;

    // 0x141a8c005: mov rsi, r13
    rsi = v3046;

    // 0x141a8c008: shr rsi, 0x2c
    rsi = t17;

    // 0x141a8c00e: adc esi, 0
    rsi = t18;

    // 0x141a8c01b: and rdx, rax
    rdx = t19;

    // 0x141a8c02b: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141a8c033: mov r8, rdi
    r8 = v3168;

    // 0x141a8c039: add r8, rdx
    r8 = t20;

    // 0x141a8c03c: shl rsi, 0x2c
    rsi = t21;

    // 0x141a8c040: add r8, rsi
    r8 = t22;

    // 0x141a8c043: mov rbx, r10
    rbx = v2852;

    // 0x141a8c046: imul r8, r10
    r8 = v3203;

    // 0x141a8c04a: mov rax, rcx
    rax = v2936;

    // 0x141a8c053: sub rdi, r8
    rdi = t23;

    // 0x141a8c059: add r15, r8
    r15 = t24;

    // 0x141a8c05c: mov r10, r11
    r10 = v2934;

    // 0x141a8c05f: imul rdi, r11
    rdi = v3235;

    // 0x141a8c063: add r15, rdi
    r15 = t25;

    // 0x141a8c084: mov r15, qword ptr [rbp - 0x48]
    r15 = v2805;

    // 0x141a8c088: mov rdi, r15
    rdi = v3302;

    // 0x141a8c0b5: imul r8, rbx
    r8 = v3343;

    // 0x141a8c0b9: mov r11, rbx
    r11 = v3211;

    // 0x141a8c0cf: imul rdi, r10
    rdi = v3392;

    // 0x141a8c105: imul rdx, rbx
    rdx = v3460;

    // 0x141a8c13e: mov r8, r11
    r8 = v3372;

    // 0x141a8c145: imul rsi, r11
    rsi = v3546;

    // 0x141a8c15f: imul rax, r10
    rax = v3597;

    // 0x141a8c189: imul rdx, rbx
    rdx = v3636;

    // 0x141a8c1c5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2818;

    // 0x141a8c1c9: mov rcx, rdi
    rcx = v3730;

    // 0x141a8c1da: mov rax, rcx
    rax = v3734;

    // 0x141a8c1e0: mov rsi, rax
    rsi = v3745;

    // 0x141a8c205: mov r9, rdx
    r9 = v3776;

    // 0x141a8c208: imul r15, r8
    r15 = v3722;

    // 0x141a8c20c: add rax, rsi
    rax = v3750;

    // 0x141a8c23d: mov rdx, rax
    rdx = v3786;

    // 0x141a8c244: mov r14, rax
    r14 = v3786;

    // 0x141a8c287: mov r8, rax
    r8 = v3786;

    // 0x141a8c2fe: mov rax, rcx
    rax = v4163;

    // 0x141a8c31e: imul rcx, qword ptr [rbp - 8]
    rcx = v4209;

    // 0x141a8c32d: mov r11, qword ptr [rbp - 0x78]
    r11 = v2673;

    // 0x141a8c331: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x141a8c33f: mov rsi, rcx
    rsi = v4252;

    // 0x141a8c342: mov r14, rcx
    r14 = v4252;

    // 0x141a8c345: xor rsi, rax
    rsi = t26;

    // 0x141a8c348: imul rsi, rax
    rsi = t27;

    // 0x141a8c34c: mov rcx, rsi
    rcx = v4267;

    // 0x141a8c34f: shr rcx, 0x3c
    rcx = t28;

    // 0x141a8c353: mov rdx, rsi
    rdx = v4267;

    // 0x141a8c356: shr rdx, 0x20
    rdx = t29;

    // 0x141a8c35a: shr rdx, cl
    rdx = t30;

    // 0x141a8c367: mov r8, r14
    r8 = v4258;

    // 0x141a8c36a: xor r8, rdi
    r8 = t31;

    // 0x141a8c36d: imul r8, rdi
    r8 = t32;

    // 0x141a8c371: mov rcx, r8
    rcx = v4307;

    // 0x141a8c374: shr rcx, 0x3c
    rcx = t33;

    // 0x141a8c378: mov r9, r8
    r9 = v4307;

    // 0x141a8c37b: shr r9, 0x20
    r9 = t34;

    // 0x141a8c37f: shr r9, cl
    r9 = t35;

    // 0x141a8c382: xor rdx, rsi
    rdx = t36;

    // 0x141a8c385: imul rdx, rax
    rdx = t37;

    // 0x141a8c389: xor r9, r8
    r9 = t38;

    // 0x141a8c38c: imul r9, rdi
    r9 = t39;

    // 0x141a8c39a: mov rdi, r14
    rdi = v4258;

    // 0x141a8c39d: xor rdi, rsi
    rdi = t40;

    // 0x141a8c3a0: imul rdi, rsi
    rdi = t41;

    // 0x141a8c3a4: mov rcx, rdi
    rcx = v4369;

    // 0x141a8c3a7: shr rcx, 0x3c
    rcx = t42;

    // 0x141a8c3ab: mov rax, rdi
    rax = v4369;

    // 0x141a8c3ae: shr rax, 0x20
    rax = t43;

    // 0x141a8c3b2: shr rax, cl
    rax = t44;

    // 0x141a8c3b5: xor rax, rdi
    rax = t45;

    // 0x141a8c3b8: imul rax, rsi
    rax = t46;

    // 0x141a8c3bc: xor rax, rdx
    rax = t47;

    // 0x141a8c3c9: mov rdi, r14
    rdi = v4258;

    // 0x141a8c3cc: xor rdi, rsi
    rdi = t48;

    // 0x141a8c3cf: imul rdi, rsi
    rdi = t49;

    // 0x141a8c3d3: mov rcx, rdi
    rcx = v4427;

    // 0x141a8c3d6: shr rcx, 0x3c
    rcx = t50;

    // 0x141a8c3da: mov r8, rdi
    r8 = v4427;

    // 0x141a8c3dd: shr r8, 0x20
    r8 = t51;

    // 0x141a8c3e1: shr r8, cl
    r8 = t52;

    // 0x141a8c3ee: xor rcx, rax
    rcx = t53;

    // 0x141a8c3f1: xor r8, rdi
    r8 = t54;

    // 0x141a8c3f4: imul r8, rsi
    r8 = t55;

    // 0x141a8c3f8: xor r8, rdx
    r8 = t56;

    // 0x141a8c405: xor rdi, r8
    rdi = t57;

    // 0x141a8c408: xor r9, rdx
    r9 = t58;

    // 0x141a8c41c: add rax, r9
    rax = t59;

    // 0x141a8c421: or rdi, rcx
    rdi = t60;

    // 0x141a8c424: sete sil
    rsi = t61;

    // 0x141a8c432: mov r8, r14
    r8 = v4258;

    // 0x141a8c435: xor r8, rdi
    r8 = t62;

    // 0x141a8c438: imul r8, rdi
    r8 = t63;

    // 0x141a8c43c: mov rcx, r8
    rcx = v4547;

    // 0x141a8c43f: shr rcx, 0x3c
    rcx = t64;

    // 0x141a8c443: mov r9, r8
    r9 = v4547;

    // 0x141a8c446: shr r9, 0x20
    r9 = t65;

    // 0x141a8c44a: shr r9, cl
    r9 = t66;

    // 0x141a8c44d: xor r9, r8
    r9 = t67;

    // 0x141a8c450: imul r9, rdi
    r9 = t68;

    // 0x141a8c454: xor r9, rdx
    r9 = t69;

    // 0x141a8c466: sete dl
    rdx = t70;

    // 0x141a8c469: mov r10, rdx
    r10 = v4611;

    // 0x141a8c476: mov r8, r13
    r8 = v3046;

    // 0x141a8c479: xor r8, rdi
    r8 = t71;

    // 0x141a8c47c: imul r8, rdi
    r8 = t72;

    // 0x141a8c480: mov rcx, r8
    rcx = v4626;

    // 0x141a8c483: shr rcx, 0x3c
    rcx = t73;

    // 0x141a8c487: mov rdx, r8
    rdx = v4626;

    // 0x141a8c48a: shr rdx, 0x20
    rdx = t74;

    // 0x141a8c48e: shr rdx, cl
    rdx = t75;

    // 0x141a8c491: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2831;

    // 0x141a8c495: mov r9, qword ptr [rbp - 0x38]
    r9 = v2900;

    // 0x141a8c499: add rcx, r9
    rcx = t76;

    // 0x141a8c49c: mov r9, r11
    r9 = v4250;

    // 0x141a8c49f: mov r11, qword ptr [r11]
    r11 = v2710;

    // 0x141a8c4a6: mov r11, qword ptr [r9 + 8]
    r11 = v2048;

    // 0x141a8c4b1: mov r11, qword ptr [r9 + 0x30]
    r11 = v2050;

    // 0x141a8c4b9: mov r11, qword ptr [r9 + 0x88]
    r11 = v2058;

    // 0x141a8c4c7: mov r11, qword ptr [r9 + 0xe8]
    r11 = v2051;

    // 0x141a8c4d5: mov r11, qword ptr [r9 + 0x170]
    r11 = v2049;

    // 0x141a8c4e3: mov r9, qword ptr [r9 + 0x198]
    r9 = v2729;

    // 0x141a8c4f1: mov r9, qword ptr [rbp - 0x40]
    r9 = v2956;

    // 0x141a8c4fc: and r10d, esi
    r10 = t77;

    // 0x141a8c506: xor rdx, r8
    rdx = t78;

    // 0x141a8c509: imul rdx, rdi
    rdx = t79;

    // 0x141a8c517: mov r8, r13
    r8 = v3046;

    // 0x141a8c51a: xor r8, rdi
    r8 = t80;

    // 0x141a8c51d: imul r8, rdi
    r8 = t81;

    // 0x141a8c521: mov rcx, r8
    rcx = v4809;

    // 0x141a8c524: shr rcx, 0x3c
    rcx = t82;

    // 0x141a8c528: mov rsi, r8
    rsi = v4809;

    // 0x141a8c52b: shr rsi, 0x20
    rsi = t83;

    // 0x141a8c52f: shr rsi, cl
    rsi = t84;

    // 0x141a8c532: xor rsi, r8
    rsi = t85;

    // 0x141a8c535: imul rsi, rdi
    rsi = t86;

    // 0x141a8c539: xor rsi, rdx
    rsi = t87;

    // 0x141a8c546: mov r8, r13
    r8 = v3046;

    // 0x141a8c549: xor r8, rdi
    r8 = t88;

    // 0x141a8c54c: imul r8, rdi
    r8 = t89;

    // 0x141a8c550: mov rcx, r8
    rcx = v4867;

    // 0x141a8c553: shr rcx, 0x3c
    rcx = t90;

    // 0x141a8c557: mov r9, r8
    r9 = v4867;

    // 0x141a8c55a: shr r9, 0x20
    r9 = t91;

    // 0x141a8c55e: shr r9, cl
    r9 = t92;

    // 0x141a8c56b: xor rcx, rsi
    rcx = t93;

    // 0x141a8c56e: xor r9, r8
    r9 = t94;

    // 0x141a8c571: imul r9, rdi
    r9 = t95;

    // 0x141a8c575: xor r9, rdx
    r9 = t96;

    // 0x141a8c582: xor rdi, r9
    rdi = t97;

    // 0x141a8c585: imul rax, r10
    rax = t98;

    // 0x141a8c589: mov r9, qword ptr [rbp - 0x28]
    r9 = v3372;

    // 0x141a8c590: mov r15, qword ptr [rbp - 0x18]
    r15 = v2833;

    // 0x141a8c5a5: sub rsi, rax
    rsi = t99;

    // 0x141a8c5a8: imul rsi, r8
    rsi = v4962;

    // 0x141a8c5ac: or rdi, rcx
    rdi = t100;

    // 0x141a8c5af: sete dil
    rdi = t101;

    // 0x141a8c5b3: and dil, r9b
    rdi = t102;

    // 0x141a8c5c0: mov r9, r13
    r9 = v3046;

    // 0x141a8c5c3: xor r9, r8
    r9 = t103;

    // 0x141a8c5c6: imul r9, r8
    r9 = t104;

    // 0x141a8c5ca: mov rcx, r9
    rcx = v5001;

    // 0x141a8c5cd: shr rcx, 0x3c
    rcx = t105;

    // 0x141a8c5d1: mov r10, r9
    r10 = v5001;

    // 0x141a8c5d4: shr r10, 0x20
    r10 = t106;

    // 0x141a8c5d8: shr r10, cl
    r10 = t107;

    // 0x141a8c5db: xor r10, r9
    r10 = t108;

    // 0x141a8c5de: imul r10, r8
    r10 = t109;

    // 0x141a8c5e2: xor r10, rdx
    r10 = t110;

    // 0x141a8c5f8: sete r8b
    r8 = t111;

    // 0x141a8c5fc: movzx ecx, dil
    rcx = t112;

    // 0x141a8c600: and r8d, ecx
    r8 = t113;

    // 0x141a8c603: mov r9, r8
    r9 = v5067;

    // 0x141a8c614: xor r13, rdi
    r13 = t114;

    // 0x141a8c617: imul r13, rdi
    r13 = t115;

    // 0x141a8c61b: mov rcx, r13
    rcx = v5096;

    // 0x141a8c61e: shr rcx, 0x3c
    rcx = t116;

    // 0x141a8c622: mov r8, r13
    r8 = v5096;

    // 0x141a8c625: shr r8, 0x20
    r8 = t117;

    // 0x141a8c629: shr r8, cl
    r8 = t118;

    // 0x141a8c62c: xor r8, r13
    r8 = t119;

    // 0x141a8c62f: imul r8, rdi
    r8 = t120;

    // 0x141a8c633: xor r8, rdx
    r8 = t121;

    // 0x141a8c636: add rsi, rax
    rsi = t122;

    // 0x141a8c639: sub r8, rsi
    r8 = t123;

    // 0x141a8c646: add rdi, r8
    rdi = t124;

    // 0x141a8c649: imul rdi, r9
    rdi = t125;

    // 0x141a8c64d: add rdi, rsi
    rdi = t126;

    // 0x141a8c65a: mov rsi, r14
    rsi = v4258;

    // 0x141a8c65d: xor rsi, rdx
    rsi = t127;

    // 0x141a8c660: imul rsi, rdx
    rsi = t128;

    // 0x141a8c664: mov rcx, rsi
    rcx = v5192;

    // 0x141a8c667: shr rcx, 0x3c
    rcx = t129;

    // 0x141a8c66b: mov rax, rsi
    rax = v5192;

    // 0x141a8c66e: shr rax, 0x20
    rax = t130;

    // 0x141a8c672: shr rax, cl
    rax = t131;

    // 0x141a8c67f: mov r9, r14
    r9 = v4258;

    // 0x141a8c682: xor r9, r8
    r9 = t132;

    // 0x141a8c685: imul r9, r8
    r9 = t133;

    // 0x141a8c689: mov rcx, r9
    rcx = v5232;

    // 0x141a8c68c: shr rcx, 0x3c
    rcx = t134;

    // 0x141a8c690: mov r10, r9
    r10 = v5232;

    // 0x141a8c693: shr r10, 0x20
    r10 = t135;

    // 0x141a8c697: shr r10, cl
    r10 = t136;

    // 0x141a8c69a: xor rax, rsi
    rax = t137;

    // 0x141a8c69d: imul rax, rdx
    rax = t138;

    // 0x141a8c6a1: xor r10, r9
    r10 = t139;

    // 0x141a8c6a4: imul r10, r8
    r10 = t140;

    // 0x141a8c6a8: xor r10, rax
    r10 = t141;

    // 0x141a8c6b5: xor rdx, r10
    rdx = t142;

    // 0x141a8c6c2: mov r8, r14
    r8 = v4258;

    // 0x141a8c6c5: xor r8, rsi
    r8 = t143;

    // 0x141a8c6c8: imul r8, rsi
    r8 = t144;

    // 0x141a8c6cc: mov rcx, r8
    rcx = v5310;

    // 0x141a8c6cf: shr rcx, 0x3c
    rcx = t145;

    // 0x141a8c6d3: mov r9, r8
    r9 = v5310;

    // 0x141a8c6d6: shr r9, 0x20
    r9 = t146;

    // 0x141a8c6da: shr r9, cl
    r9 = t147;

    // 0x141a8c6dd: xor r9, r8
    r9 = t148;

    // 0x141a8c6e0: imul r9, rsi
    r9 = t149;

    // 0x141a8c6e4: xor r9, rax
    r9 = t150;

    // 0x141a8c6f1: xor r8, r9
    r8 = t151;

    // 0x141a8c6fe: mov r9, r14
    r9 = v4258;

    // 0x141a8c708: xor r9, rsi
    r9 = t152;

    // 0x141a8c70b: imul r9, rsi
    r9 = t153;

    // 0x141a8c70f: mov rcx, r9
    rcx = v5388;

    // 0x141a8c712: shr rcx, 0x3c
    rcx = t154;

    // 0x141a8c716: mov r10, r9
    r10 = v5388;

    // 0x141a8c719: shr r10, 0x20
    r10 = t155;

    // 0x141a8c71d: shr r10, cl
    r10 = t156;

    // 0x141a8c720: or r8, rdx
    r8 = t157;

    // 0x141a8c723: xor r10, r9
    r10 = t158;

    // 0x141a8c726: imul r10, rsi
    r10 = t159;

    // 0x141a8c72a: xor r10, rax
    r10 = t160;

    // 0x141a8c737: xor rcx, r10
    rcx = t161;

    // 0x141a8c73a: mov r9, qword ptr [rbp - 0x20]
    r9 = v3259;

    // 0x141a8c74e: sub rsi, rdi
    rsi = t162;

    // 0x141a8c758: imul rsi, rdx
    rsi = v5464;

    // 0x141a8c75c: or rcx, r8
    rcx = t163;

    // 0x141a8c764: sete cl
    rcx = t164;

    // 0x141a8c767: and ecx, r9d
    rcx = t165;

    // 0x141a8c76a: mov rbx, rcx
    rbx = v5501;

    // 0x141a8c77b: mov r8, r14
    r8 = v4258;

    // 0x141a8c77e: xor r8, rdx
    r8 = t166;

    // 0x141a8c781: imul r8, rdx
    r8 = t167;

    // 0x141a8c785: mov rcx, r8
    rcx = v5532;

    // 0x141a8c788: shr rcx, 0x3c
    rcx = t168;

    // 0x141a8c78c: mov r9, r8
    r9 = v5532;

    // 0x141a8c78f: shr r9, 0x20
    r9 = t169;

    // 0x141a8c793: shr r9, cl
    r9 = t170;

    // 0x141a8c796: xor r9, r8
    r9 = t171;

    // 0x141a8c799: imul r9, rdx
    r9 = t172;

    // 0x141a8c79d: xor r9, rax
    r9 = t173;

    // 0x141a8c7a7: mov rax, r9
    rax = v5572;

    // 0x141a8c7aa: sub rax, rdi
    rax = t174;

    // 0x141a8c7ad: sub rax, rsi
    rax = t175;

    // 0x141a8c7ba: add r12, rax
    r12 = t176;

    // 0x141a8c7c7: mov r11, qword ptr [rbp - 0x60]
    r11 = v2818;

    // 0x141a8c7cb: mov r8, r11
    r8 = v5620;

    // 0x141a8c7ce: xor r8, rdx
    r8 = v5618;

    // 0x141a8c7d5: mov rcx, r8
    rcx = v5631;

    // 0x141a8c7dc: mov rax, r8
    rax = v5631;

    // 0x141a8c7e3: shr rax, cl
    rax = v5646;

    // 0x141a8c7f0: mov r10, r11
    r10 = v5620;

    // 0x141a8c7f3: mov r14, r11
    r14 = v5620;

    // 0x141a8c7f6: xor r10, r9
    r10 = v5660;

    // 0x141a8c7fd: mov rcx, r10
    rcx = v5673;

    // 0x141a8c804: mov r11, r10
    r11 = v5673;

    // 0x141a8c836: mov r9, r14
    r9 = v5664;

    // 0x141a8c839: xor r9, rdx
    r9 = v5740;

    // 0x141a8c840: mov rcx, r9
    rcx = v5751;

    // 0x141a8c847: mov r10, r9
    r10 = v5751;

    // 0x141a8c868: imul r12, rbx
    r12 = t177;

    // 0x141a8c86f: mov r10, qword ptr [rbp - 8]
    r10 = v3432;

    // 0x141a8c876: lea rbx, [rsi + r12]
    rbx = t178;

    // 0x141a8c87a: add rbx, rdi
    rbx = t179;

    // 0x141a8c887: sub rdx, rbx
    rdx = t180;

    // 0x141a8c892: imul rdx, r9
    rdx = v5834;

    // 0x141a8c8aa: mov r9, r14
    r9 = v5664;

    // 0x141a8c8ad: xor r9, r8
    r9 = v5875;

    // 0x141a8c8b4: mov rcx, r9
    rcx = v5886;

    // 0x141a8c8bb: mov r10, r9
    r10 = v5886;

    // 0x141a8c8c2: shr r10, cl
    r10 = v5901;

    // 0x141a8c8e9: mov r8, qword ptr [rbp - 0x58]
    r8 = v3265;

    // 0x141a8c8fb: mov r8, qword ptr [rbp - 0x50]
    r8 = v3499;

    // 0x141a8c90b: mov r10, r9
    r10 = v5973;

    // 0x141a8c918: mov r9, r14
    r9 = v5664;

    // 0x141a8c91b: xor r9, r8
    r9 = v5977;

    // 0x141a8c922: mov rcx, r9
    rcx = v5988;

    // 0x141a8c929: mov r14, r9
    r14 = v5988;

    // 0x141a8c944: mov rcx, r14
    rcx = v6037;

    // 0x141a8c947: sub rcx, rdi
    rcx = t181;

    // 0x141a8c94a: sub rcx, rsi
    rcx = t182;

    // 0x141a8c94d: sub rcx, r12
    rcx = t183;

    // 0x141a8c950: sub rcx, rdx
    rcx = t184;

    // 0x141a8c95d: add rax, rcx
    rax = t185;

    // 0x141a8c960: add rbx, qword ptr [rbp - 0x38]
    rbx = t186;

    // 0x141a8c964: add rbx, rdx
    rbx = t187;

    // 0x141a8c971: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2833;

    // 0x141a8c985: mov r9, rdx
    r9 = v6117;

    // 0x141a8c9a1: add rbx, rdx
    rbx = t188;

    // 0x141a8c9aa: mov rdx, r13
    rdx = v5954;

    // 0x141a8c9b0: add rbx, rax
    rbx = v6154;

    // 0x141a8c9b7: sub r15, rdx
    r15 = v5960;

    // 0x141a8c9ba: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5067;

    // 0x141a8c9be: or rcx, qword ptr [rbp - 0x40]
    rcx = t189;

    // 0x141a8c9c6: mov r8, rcx
    r8 = v6215;

    // 0x141a8c9c9: add r15, rdx
    r15 = v6179;

    // 0x141a8c9cc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5501;

    // 0x141a8c9d0: or rcx, qword ptr [rbp - 0x28]
    rcx = t190;

    // 0x141a8c9d4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4682;

    // 0x141a8c9db: sub rdx, r15
    rdx = v6245;

    // 0x141a8c9de: mov r11, rdx
    r11 = v6247;

    // 0x141a8c9e1: imul r11, rcx
    r11 = t191;

    // 0x141a8c9e5: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4708;

    // 0x141a8c9ec: sub rdi, r15
    rdi = v6261;

    // 0x141a8c9ef: sub rdi, r11
    rdi = t192;

    // 0x141a8c9f2: sub rdx, r11
    rdx = t193;

    // 0x141a8c9f5: add r11, r15
    r11 = v6257;

    // 0x141a8c9f8: mov r15, qword ptr [rbp - 0x70]
    r15 = v5842;

    // 0x141a8c9fc: imul rdi, r15
    rdi = v6271;

    // 0x141a8ca00: sub rdx, rdi
    rdx = t194;

    // 0x141a8ca03: add r11, rdi
    r11 = t195;

    // 0x141a8ca0a: add r11, rdx
    r11 = v6309;

    // 0x141a8ca0d: mov rax, qword ptr [rbp - 0x48]
    rax = v2805;

    // 0x141a8ca11: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4258;

    // 0x141a8ca18: sub rax, rdi
    rax = t196;

    // 0x141a8ca1b: add rax, rsi
    rax = t197;

    // 0x141a8ca1e: mov rdx, rax
    rdx = v6341;

    // 0x141a8ca2b: add rax, rdx
    rax = t198;

    // 0x141a8ca2e: or r15, r10
    r15 = v6295;

    // 0x141a8ca31: or r15, rcx
    r15 = t199;

    // 0x141a8ca34: imul rax, r8
    rax = t200;

    // 0x141a8ca38: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4695;

    // 0x141a8ca3c: sub rdx, rdi
    rdx = t201;

    // 0x141a8ca3f: sub rdx, rax
    rdx = t202;

    // 0x141a8ca42: imul rdx, r15
    rdx = t203;

    // 0x141a8ca4a: add rdx, rax
    rdx = t204;

    // 0x141a8ca4d: add rdx, rdi
    rdx = t205;

    // 0x141a8ca5b: mov rax, r13
    rax = v5954;

    // 0x141a8ca80: or rcx, rax
    rcx = v6486;

    // 0x141a8ca83: mov rax, qword ptr [rbp - 0xb0]
    rax = v4721;

    // 0x141a8ca8a: sub rax, rcx
    rax = v6509;

    // 0x141a8ca91: or r15, r8
    r15 = t206;

    // 0x141a8ca94: imul r15, rax
    r15 = t207;

    // 0x141a8ca98: add r15, rcx
    r15 = v6537;

    // 0x141a8ca9b: mov rax, qword ptr [rbp - 0x68]
    rax = v2982;

    // 0x141a8caaf: imul rax, r8
    rax = t208;

    // 0x141a8cabc: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4747;

    // 0x141a8cacb: mov rcx, qword ptr [rbp - 8]
    rcx = v5960;

    // 0x141a8cadb: mov rsi, r12
    rsi = v6586;

    // 0x141a8cae8: mov rdi, rcx
    rdi = v6599;

    // 0x141a8cb19: mov r8, r12
    r8 = v6586;

    // 0x141a8cb20: mov rsi, rcx
    rsi = v6599;

    // 0x141a8cb78: mov rsi, rbx
    rsi = v6885;

    // 0x141a8cb82: mov rcx, rsi
    rcx = v6903;

    // 0x141a8cb89: mov rdx, rsi
    rdx = v6903;

    // 0x141a8cb9d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3664;

    // 0x141a8cba4: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4231;

    // 0x141a8cbc0: mov rsi, rbx
    rsi = v6885;

    // 0x141a8cbca: mov rcx, rsi
    rcx = v6971;

    // 0x141a8cbd1: mov rdi, rsi
    rdi = v6971;

    // 0x141a8cbfc: mov rsi, rbx
    rsi = v6885;

    // 0x141a8cc06: mov rcx, rsi
    rcx = v7038;

    // 0x141a8cc0d: mov r8, rsi
    r8 = v7038;

    // 0x141a8cc3f: mov rcx, rbx
    rcx = v7103;

    // 0x141a8cc46: mov r8, rbx
    r8 = v7103;

    // 0x141a8cc6f: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x141a8cc73: mov r13, qword ptr [rbp - 0x50]
    r13 = v6186;

    // 0x141a8cc7e: mov rax, qword ptr [rbp - 0x10]
    rax = v6420;

    // 0x141a8cc90: mov rax, r12
    rax = v6586;

    // 0x141a8cc99: or rcx, rax
    rcx = v7234;

    // 0x141a8ccaa: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6569;

    // 0x141a8ccae: add rdx, qword ptr [rbp - 0x88]
    rdx = t209;

    // 0x141a8ccbf: mov rcx, rdi
    rcx = v7264;

    // 0x141a8ccc2: sub rcx, rdx
    rcx = t210;

    // 0x141a8ccc5: add rax, rcx
    rax = t211;

    // 0x141a8ccc8: mov r8, qword ptr [rbp - 0x28]
    r8 = v5472;

    // 0x141a8cccc: imul rax, r8
    rax = v7276;

    // 0x141a8ccd0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2818;

    // 0x141a8ccd4: sub rsi, rdx
    rsi = t212;

    // 0x141a8ccd7: sub rsi, rax
    rsi = t213;

    // 0x141a8ccda: add rsi, rdi
    rsi = t214;

    // 0x141a8ccdd: add rcx, qword ptr [rbp - 0xe8]
    rcx = t215;

    // 0x141a8cce4: sub rcx, rax
    rcx = t216;

    // 0x141a8cce7: add rax, rdx
    rax = t217;

    // 0x141a8ccea: mov rdx, rsi
    rdx = v7308;

    // 0x141a8cced: mov r9, qword ptr [rbp - 0x20]
    r9 = v5501;

    // 0x141a8ccf1: imul rdx, r9
    rdx = t218;

    // 0x141a8ccf5: sub rcx, rdx
    rcx = t219;

    // 0x141a8ccf8: sub rsi, rdx
    rsi = t220;

    // 0x141a8ccfb: add rax, rdx
    rax = t221;

    // 0x141a8ccfe: mov r15, qword ptr [rbp - 0x70]
    r15 = v5842;

    // 0x141a8cd02: imul rcx, r15
    rcx = v7348;

    // 0x141a8cd06: sub rsi, rcx
    rsi = t222;

    // 0x141a8cd09: add rax, rcx
    rax = t223;

    // 0x141a8cd16: add rcx, rax
    rcx = t224;

    // 0x141a8cd19: mov r10, qword ptr [rbp - 0x58]
    r10 = v6019;

    // 0x141a8cd21: add rcx, rsi
    rcx = v7396;

    // 0x141a8cd2b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5954;

    // 0x141a8cd32: mov rax, qword ptr [rbp - 8]
    rax = v5960;

    // 0x141a8cd36: sub rdx, rax
    rdx = v7429;

    // 0x141a8cd3e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4734;

    // 0x141a8cd45: sub rcx, rax
    rcx = v7445;

    // 0x141a8cd48: add rax, rdx
    rax = v7441;

    // 0x141a8cd4b: sub rcx, rdx
    rcx = v7447;

    // 0x141a8cd4e: imul rcx, qword ptr [rbp - 0x48]
    rcx = t225;

    // 0x141a8cd53: add rcx, rax
    rcx = v7471;

    // 0x141a8cd5d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4492;

    // 0x141a8cd64: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4669;

    // 0x141a8cd68: lea rcx, [rdi + rsi]
    rcx = t226;

    // 0x141a8cd76: sub rax, rcx
    rax = t227;

    // 0x141a8cd79: imul rax, r8
    rax = v7502;

    // 0x141a8cd7d: sub r12, rcx
    r12 = t228;

    // 0x141a8cd80: sub r12, rax
    r12 = t229;

    // 0x141a8cd8d: add rdx, r12
    rdx = t230;

    // 0x141a8cd90: add rsi, rax
    rsi = t231;

    // 0x141a8cd93: sub r14, rsi
    r14 = t232;

    // 0x141a8cd96: imul rdx, r9
    rdx = t233;

    // 0x141a8cd9a: sub r14, rdx
    r14 = t234;

    // 0x141a8cda7: add rsi, r14
    rsi = t235;

    // 0x141a8cdaa: add rax, rcx
    rax = t236;

    // 0x141a8cdad: add rax, rdx
    rax = t237;

    // 0x141a8cdba: add rcx, rax
    rcx = t238;

    // 0x141a8cdc1: mov r14, r10
    r14 = v7404;

    // 0x141a8cdc4: add rcx, rsi
    rcx = v7596;

    // 0x141a8cdd8: mov r11, qword ptr [rbp - 0x80]
    r11 = v3176;

    // 0x141a8cddf: add rax, qword ptr [rbp - 0xc0]
    rax = t239;

    // 0x141a8cdf3: imul rax, r9
    rax = t240;

    // 0x141a8cdf7: add rcx, rax
    rcx = t241;

    // 0x141a8ce0b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4769;

    // 0x141a8ce12: imul rax, rcx
    rax = t242;

    // 0x141a8ce20: imul rdx, rcx
    rdx = t243;

    // 0x141a8ce2e: add rcx, rdx
    rcx = t244;

    // 0x141a8ce31: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7698;

    // 0x141a8ce36: sub rdx, rcx
    rdx = t245;

    // 0x141a8ce43: add rsi, rdx
    rsi = t246;

    // 0x141a8ce46: imul rsi, qword ptr [rbp - 0x30]
    rsi = t247;

    // 0x141a8ce4b: sub rdx, rsi
    rdx = t248;

    // 0x141a8ce58: add rdi, rdx
    rdi = t249;

    // 0x141a8ce5b: add rdi, 0x11bfc
    rdi = t250;

    // 0x141a8ce62: imul rdi, r8
    rdi = v7750;

    // 0x141a8ce66: sub rdx, rdi
    rdx = t251;

    // 0x141a8ce73: add r8, rdx
    r8 = t252;

    // 0x141a8ce76: imul r8, r9
    r8 = t253;

    // 0x141a8ce7a: sub rdx, r8
    rdx = t254;

    // 0x141a8ce87: add r9, rdx
    r9 = t255;

    // 0x141a8ce8a: imul r9, r15
    r9 = v7794;

    // 0x141a8ce8e: sub rdx, r9
    rdx = t256;

    // 0x141a8ce9b: add r10, rdx
    r10 = t257;

    // 0x141a8cea2: add rax, r11
    rax = t258;

    // 0x141a8cea5: add rax, rcx
    rax = t259;

    // 0x141a8cea8: add rax, rsi
    rax = t260;

    // 0x141a8ceab: add rax, rdi
    rax = t261;

    // 0x141a8ceae: add rax, r8
    rax = t262;

    // 0x141a8ceb1: add rax, r9
    rax = t263;

    // 0x141a8ceb4: add rax, r10
    rax = v7868;

    // 0x141a8cec1: add rcx, rax
    rcx = t264;

    // 0x141a8cec4: add rcx, r13
    rcx = t265;

    // 0x141a8cec7: mov r12, rbx
    r12 = v7180;

    // 0x141a8ced1: pop rbp
    rbp = v2057;

    // 0x1403ca806: mov rsp, r12
    rsp = v7902;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6321;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7206;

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
    r9 = v6541;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7410;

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
    rdx = v7475;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ca816: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee77 = t273;
    *(uint8_t*)0x7fff001fee76 = t274;
    *(uint8_t*)0x7fff001fee75 = t275;
    *(uint8_t*)0x7fff001fee74 = t276;
    *(uint8_t*)0x7fff001fee73 = t277;
    *(uint8_t*)0x7fff001fee72 = t278;
    *(uint8_t*)0x7fff001fee71 = t279;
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
    *(uint8_t*)0x7fff001fee97 = t280;
    *(uint8_t*)0x7fff001fee96 = t281;
    *(uint8_t*)0x7fff001fee95 = t282;
    *(uint8_t*)0x7fff001fee94 = t283;
    *(uint8_t*)0x7fff001fee93 = t284;
    *(uint8_t*)0x7fff001fee92 = t285;
    *(uint8_t*)0x7fff001fee91 = t286;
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
    *(uint8_t*)0x7fff001feecf = t287;
    *(uint8_t*)0x7fff001feece = t288;
    *(uint8_t*)0x7fff001feecd = t289;
    *(uint8_t*)0x7fff001feecc = t290;
    *(uint8_t*)0x7fff001feecb = t291;
    *(uint8_t*)0x7fff001feeca = t292;
    *(uint8_t*)0x7fff001feec9 = t293;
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
    *(uint8_t*)0x7fff001fee27 = t294;
    *(uint8_t*)0x7fff001fee26 = t295;
    *(uint8_t*)0x7fff001fee25 = t296;
    *(uint8_t*)0x7fff001fee24 = t297;
    *(uint8_t*)0x7fff001fee23 = t298;
    *(uint8_t*)0x7fff001fee22 = t299;
    *(uint8_t*)0x7fff001fee21 = t300;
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
    *(uint8_t*)0x7fff001fef2f = t301;
    *(uint8_t*)0x7fff001fef2e = t302;
    *(uint8_t*)0x7fff001fef2d = t303;
    *(uint8_t*)0x7fff001fef2c = t304;
    *(uint8_t*)0x7fff001fef2b = t305;
    *(uint8_t*)0x7fff001fef2a = t306;
    *(uint8_t*)0x7fff001fef29 = t307;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t308;
    *(uint8_t*)0x7fff001fef3e = t309;
    *(uint8_t*)0x7fff001fef3d = t310;
    *(uint8_t*)0x7fff001fef3c = t311;
    *(uint8_t*)0x7fff001fef3b = t312;
    *(uint8_t*)0x7fff001fef3a = t313;
    *(uint8_t*)0x7fff001fef39 = t314;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t315;
    *(uint8_t*)0x7fff001fef46 = t316;
    *(uint8_t*)0x7fff001fef45 = t317;
    *(uint8_t*)0x7fff001fef44 = t318;
    *(uint8_t*)0x7fff001fef43 = t319;
    *(uint8_t*)0x7fff001fef42 = t320;
    *(uint8_t*)0x7fff001fef41 = t321;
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
    *(uint8_t*)0x7fff001fef67 = t322;
    *(uint8_t*)0x7fff001fef66 = t323;
    *(uint8_t*)0x7fff001fef65 = t324;
    *(uint8_t*)0x7fff001fef64 = t325;
    *(uint8_t*)0x7fff001fef63 = t326;
    *(uint8_t*)0x7fff001fef62 = t327;
    *(uint8_t*)0x7fff001fef61 = t328;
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
    *(uint8_t*)0x7fff001fef97 = t329;
    *(uint8_t*)0x7fff001fef96 = t330;
    *(uint8_t*)0x7fff001fef95 = t331;
    *(uint8_t*)0x7fff001fef94 = t332;
    *(uint8_t*)0x7fff001fef93 = t333;
    *(uint8_t*)0x7fff001fef92 = t334;
    *(uint8_t*)0x7fff001fef91 = t335;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t336;
    *(uint8_t*)0x7fff001fef9e = t337;
    *(uint8_t*)0x7fff001fef9d = t338;
    *(uint8_t*)0x7fff001fef9c = t339;
    *(uint8_t*)0x7fff001fef9b = t340;
    *(uint8_t*)0x7fff001fef9a = t341;
    *(uint8_t*)0x7fff001fef99 = t342;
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
    *(uint8_t*)0x7fff001fefb7 = t343;
    *(uint8_t*)0x7fff001fefb6 = t344;
    *(uint8_t*)0x7fff001fefb5 = t345;
    *(uint8_t*)0x7fff001fefb4 = t346;
    *(uint8_t*)0x7fff001fefb3 = t347;
    *(uint8_t*)0x7fff001fefb2 = t348;
    *(uint8_t*)0x7fff001fefb1 = t349;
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

    // 0x140482779: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414d7a00: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414d7a0e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1414d7a23: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141a8befc: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a8bf0f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x141a8bf1b: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x141a8bf3c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc105a0944bca9818;

    // 0x141a8bf53: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t350;
    *(uint8_t*)0x7fff001fee26 = t351;
    *(uint8_t*)0x7fff001fee25 = t352;
    *(uint8_t*)0x7fff001fee24 = t353;
    *(uint8_t*)0x7fff001fee23 = t354;
    *(uint8_t*)0x7fff001fee22 = t355;
    *(uint8_t*)0x7fff001fee21 = t356;
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x141a8bf6e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t357;
    *(uint8_t*)0x7fff001fedfe = t358;
    *(uint8_t*)0x7fff001fedfd = t359;
    *(uint8_t*)0x7fff001fedfc = t360;
    *(uint8_t*)0x7fff001fedfb = t361;
    *(uint8_t*)0x7fff001fedfa = t362;
    *(uint8_t*)0x7fff001fedf9 = t363;
    *(uint64_t*)0x7fff001fedf8 = v2900;

    // 0x141a8bf7f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x941209b2cd8c8a5a;

    // 0x141a8bf9a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t364;
    *(uint8_t*)0x7fff001fedf6 = t365;
    *(uint8_t*)0x7fff001fedf5 = t366;
    *(uint8_t*)0x7fff001fedf4 = t367;
    *(uint8_t*)0x7fff001fedf3 = t368;
    *(uint8_t*)0x7fff001fedf2 = t369;
    *(uint8_t*)0x7fff001fedf1 = t370;
    *(uint64_t*)0x7fff001fedf0 = v2956;

    // 0x141a8bfb2: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2982;

    // 0x141a8bfde: mov esi, r13d
    *(bytes<0>*)<sym> = t371;

    // 0x141a8bfe1: and esi, edx
    *(bytes<0>*)<sym> = t372;

    // 0x141a8bfe3: lea eax, [r13 + 0x598]
    *(bytes<0>*)<sym> = t373;

    // 0x141a8bfea: and eax, edx
    *(bytes<0>*)<sym> = t374;

    // 0x141a8bff3: mov ebx, edi
    *(bytes<0>*)<sym> = t375;

    // 0x141a8bff5: and ebx, edx
    *(bytes<0>*)<sym> = t376;

    // 0x141a8bff7: cmp eax, esi
    *(bytes<0>*)<sym> = t377;

    // 0x141a8bff9: adc edi, 0
    *(bytes<0>*)<sym> = t378;

    // 0x141a8bffc: and edx, edi
    *(bytes<0>*)<sym> = t379;

    // 0x141a8c00c: cmp edx, ebx
    *(bytes<0>*)<sym> = t380;

    // 0x141a8c00e: adc esi, 0
    *(bytes<0>*)<sym> = t381;

    // 0x141a8c066: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t382;
    *(uint8_t*)0x7fff001fedde = t383;
    *(uint8_t*)0x7fff001feddd = t384;
    *(uint8_t*)0x7fff001feddc = t385;
    *(uint8_t*)0x7fff001feddb = t386;
    *(uint8_t*)0x7fff001fedda = t387;
    *(uint8_t*)0x7fff001fedd9 = t388;
    *(uint64_t*)0x7fff001fedd8 = v3265;

    // 0x141a8c08e: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3176;

    // 0x141a8c0d3: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3259;

    // 0x141a8c0e3: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x4d88f4c000b230b8;

    // 0x141a8c109: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v3432;

    // 0x141a8c110: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3499;

    // 0x141a8c141: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3372;

    // 0x141a8c190: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x5d;
    *(uint8_t*)0x7fff001fed46 = 0xe0;
    *(uint8_t*)0x7fff001fed45 = 0x17;
    *(uint8_t*)0x7fff001fed44 = 0x6a;
    *(uint8_t*)0x7fff001fed43 = 0x30;
    *(uint8_t*)0x7fff001fed42 = 0x98;
    *(uint8_t*)0x7fff001fed41 = 0x7b;
    *(uint64_t*)0x7fff001fed40 = v3664;

    // 0x141a8c1a1: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2833;

    // 0x141a8c252: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x141a8c259: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8c261: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8c29b: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8c2ac: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8c2b4: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8c2bf: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8c2f0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x49;
    *(uint8_t*)0x7fff001fed4e = 0x42;
    *(uint8_t*)0x7fff001fed4d = 0xc9;
    *(uint8_t*)0x7fff001fed4c = 0xeb;
    *(uint8_t*)0x7fff001fed4b = 0xb2;
    *(uint8_t*)0x7fff001fed4a = 0xaf;
    *(uint8_t*)0x7fff001fed49 = 0x30;
    *(uint64_t*)0x7fff001fed48 = v4163;

    // 0x141a8c326: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x49;
    *(uint8_t*)0x7fff001fed5e = 0x42;
    *(uint8_t*)0x7fff001fed5d = 0xc9;
    *(uint8_t*)0x7fff001fed5c = 0xeb;
    *(uint8_t*)0x7fff001fed5b = 0xb2;
    *(uint8_t*)0x7fff001fed5a = 0xaf;
    *(uint8_t*)0x7fff001fed59 = 0x30;
    *(uint64_t*)0x7fff001fed58 = v4231;

    // 0x141a8c40b: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t389;
    *(uint8_t*)0x7fff001fed56 = t390;
    *(uint8_t*)0x7fff001fed55 = t391;
    *(uint8_t*)0x7fff001fed54 = t392;
    *(uint8_t*)0x7fff001fed53 = t393;
    *(uint8_t*)0x7fff001fed52 = t394;
    *(uint8_t*)0x7fff001fed51 = t395;
    *(uint64_t*)0x7fff001fed50 = v4492;

    // 0x141a8c463: cmp r9, rcx
    *(bytes<0>*)<sym> = t396;

    // 0x141a8c4a2: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x98;
    *(uint8_t*)0x7fff001fedfe = 0xf9;
    *(uint8_t*)0x7fff001fedfd = 0x90;
    *(uint8_t*)0x7fff001fedfc = 0xea;
    *(uint8_t*)0x7fff001fedfb = 0x48;
    *(uint8_t*)0x7fff001fedfa = 0xf3;
    *(uint8_t*)0x7fff001fedf9 = 0xe9;
    *(uint64_t*)0x7fff001fedf8 = v4669;

    // 0x141a8c4aa: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t397;
    *(uint8_t*)0x7fff001fed96 = t398;
    *(uint8_t*)0x7fff001fed95 = t399;
    *(uint8_t*)0x7fff001fed94 = t400;
    *(uint8_t*)0x7fff001fed93 = t401;
    *(uint8_t*)0x7fff001fed92 = t402;
    *(uint8_t*)0x7fff001fed91 = t403;
    *(uint64_t*)0x7fff001fed90 = v4682;

    // 0x141a8c4b5: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
    *(uint64_t*)0x7fff001fee20 = v4695;

    // 0x141a8c4c0: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t411;
    *(uint8_t*)0x7fff001fed8e = t412;
    *(uint8_t*)0x7fff001fed8d = t413;
    *(uint8_t*)0x7fff001fed8c = t414;
    *(uint8_t*)0x7fff001fed8b = t415;
    *(uint8_t*)0x7fff001fed8a = t416;
    *(uint8_t*)0x7fff001fed89 = t417;
    *(uint64_t*)0x7fff001fed88 = v4708;

    // 0x141a8c4ce: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t418;
    *(uint8_t*)0x7fff001fed86 = t419;
    *(uint8_t*)0x7fff001fed85 = t420;
    *(uint8_t*)0x7fff001fed84 = t421;
    *(uint8_t*)0x7fff001fed83 = t422;
    *(uint8_t*)0x7fff001fed82 = t423;
    *(uint8_t*)0x7fff001fed81 = t424;
    *(uint64_t*)0x7fff001fed80 = v4721;

    // 0x141a8c4dc: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t425;
    *(uint8_t*)0x7fff001fed6e = t426;
    *(uint8_t*)0x7fff001fed6d = t427;
    *(uint8_t*)0x7fff001fed6c = t428;
    *(uint8_t*)0x7fff001fed6b = t429;
    *(uint8_t*)0x7fff001fed6a = t430;
    *(uint8_t*)0x7fff001fed69 = t431;
    *(uint64_t*)0x7fff001fed68 = v4734;

    // 0x141a8c4ea: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xa6;
    *(uint8_t*)0x7fff001fed7e = 0x53;
    *(uint8_t*)0x7fff001fed7d = 0x2b;
    *(uint8_t*)0x7fff001fed7c = 0x70;
    *(uint8_t*)0x7fff001fed7b = 0x5b;
    *(uint8_t*)0x7fff001fed7a = 0x47;
    *(uint8_t*)0x7fff001fed79 = 0x72;
    *(uint64_t*)0x7fff001fed78 = v4747;

    // 0x141a8c4f8: mov byte ptr [r9 + rcx], bl
    *(uint8_t*)0x7fff001fed38 = 0x0;

    // 0x141a8c4fc: and r10d, esi
    *(bytes<0>*)<sym> = t432;

    // 0x141a8c4ff: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t433;
    *(uint8_t*)0x7fff001fed66 = t434;
    *(uint8_t*)0x7fff001fed65 = t435;
    *(uint8_t*)0x7fff001fed64 = t436;
    *(uint8_t*)0x7fff001fed63 = t437;
    *(uint8_t*)0x7fff001fed62 = t438;
    *(uint8_t*)0x7fff001fed61 = t439;
    *(uint64_t*)0x7fff001fed60 = v4769;

    // 0x141a8c597: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4942;

    // 0x141a8c5ef: cmp r10, rcx
    *(bytes<0>*)<sym> = t440;

    // 0x141a8c5fc: movzx ecx, dil
    *(bytes<0>*)<sym> = t441;
    *(bytes<0>*)<sym> = t442;

    // 0x141a8c600: and r8d, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x141a8c606: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t444;
    *(uint8_t*)0x7fff001fee06 = t445;
    *(uint8_t*)0x7fff001fee05 = t446;
    *(uint8_t*)0x7fff001fee04 = t447;
    *(uint8_t*)0x7fff001fee03 = t448;
    *(uint8_t*)0x7fff001fee02 = t449;
    *(uint8_t*)0x7fff001fee01 = t450;
    *(uint64_t*)0x7fff001fee00 = v5067;

    // 0x141a8c701: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t451;
    *(uint8_t*)0x7fff001fed9e = t452;
    *(uint8_t*)0x7fff001fed9d = t453;
    *(uint8_t*)0x7fff001fed9c = t454;
    *(uint8_t*)0x7fff001fed9b = t455;
    *(uint8_t*)0x7fff001fed9a = t456;
    *(uint8_t*)0x7fff001fed99 = t457;
    *(uint64_t*)0x7fff001fed98 = v4258;

    // 0x141a8c754: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5472;

    // 0x141a8c767: and ecx, r9d
    *(bytes<0>*)<sym> = t458;

    // 0x141a8c76d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t459;
    *(uint8_t*)0x7fff001fee16 = t460;
    *(uint8_t*)0x7fff001fee15 = t461;
    *(uint8_t*)0x7fff001fee14 = t462;
    *(uint8_t*)0x7fff001fee13 = t463;
    *(uint8_t*)0x7fff001fee12 = t464;
    *(uint8_t*)0x7fff001fee11 = t465;
    *(uint64_t*)0x7fff001fee10 = v5501;

    // 0x141a8c7a0: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t466;
    *(uint8_t*)0x7fff001fed76 = t467;
    *(uint8_t*)0x7fff001fed75 = t468;
    *(uint8_t*)0x7fff001fed74 = t469;
    *(uint8_t*)0x7fff001fed73 = t470;
    *(uint8_t*)0x7fff001fed72 = t471;
    *(uint8_t*)0x7fff001fed71 = t472;
    *(uint64_t*)0x7fff001fed70 = v5572;

    // 0x141a8c88e: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5842;

    // 0x141a8c8dc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfe9c165396ec23ac;

    // 0x141a8c903: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5960;

    // 0x141a8c988: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x3d;
    *(uint8_t*)0x7fff001fedae = 0xf1;
    *(uint8_t*)0x7fff001fedad = 0xac;
    *(uint8_t*)0x7fff001fedac = 0x6a;
    *(uint8_t*)0x7fff001fedab = 0xd0;
    *(uint8_t*)0x7fff001fedaa = 0x9;
    *(uint8_t*)0x7fff001feda9 = 0x9b;
    *(uint64_t*)0x7fff001feda8 = v6117;

    // 0x141a8c98f: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6019;

    // 0x141a8c9b3: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t473;
    *(uint8_t*)0x7fff001fede6 = t474;
    *(uint8_t*)0x7fff001fede5 = t475;
    *(uint8_t*)0x7fff001fede4 = t476;
    *(uint8_t*)0x7fff001fede3 = t477;
    *(uint8_t*)0x7fff001fede2 = t478;
    *(uint8_t*)0x7fff001fede1 = t479;
    *(uint64_t*)0x7fff001fede0 = v6186;

    // 0x141a8ca46: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t480;
    *(uint8_t*)0x7fff001fedee = t481;
    *(uint8_t*)0x7fff001feded = t482;
    *(uint8_t*)0x7fff001fedec = t483;
    *(uint8_t*)0x7fff001fedeb = t484;
    *(uint8_t*)0x7fff001fedea = t485;
    *(uint8_t*)0x7fff001fede9 = t486;
    *(uint64_t*)0x7fff001fede8 = v6368;

    // 0x141a8ca50: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t487;
    *(uint8_t*)0x7fff001fee26 = t488;
    *(uint8_t*)0x7fff001fee25 = t489;
    *(uint8_t*)0x7fff001fee24 = t490;
    *(uint8_t*)0x7fff001fee23 = t491;
    *(uint8_t*)0x7fff001fee22 = t492;
    *(uint8_t*)0x7fff001fee21 = t493;
    *(uint64_t*)0x7fff001fee20 = v6420;

    // 0x141a8ca54: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5954;

    // 0x141a8ca8d: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t494;
    *(uint8_t*)0x7fff001fee1e = t495;
    *(uint8_t*)0x7fff001fee1d = t496;
    *(uint8_t*)0x7fff001fee1c = t497;
    *(uint8_t*)0x7fff001fee1b = t498;
    *(uint8_t*)0x7fff001fee1a = t499;
    *(uint8_t*)0x7fff001fee19 = t500;
    *(uint64_t*)0x7fff001fee18 = v6226;

    // 0x141a8cab3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t501;
    *(uint8_t*)0x7fff001fedce = t502;
    *(uint8_t*)0x7fff001fedcd = t503;
    *(uint8_t*)0x7fff001fedcc = t504;
    *(uint8_t*)0x7fff001fedcb = t505;
    *(uint8_t*)0x7fff001fedca = t506;
    *(uint8_t*)0x7fff001fedc9 = t507;
    *(uint64_t*)0x7fff001fedc8 = v6569;

    // 0x141a8caf2: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8cafb: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8cb29: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8cb31: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8cb43: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8cbab: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x49;
    *(uint8_t*)0x7fff001ff00e = 0x42;
    *(uint8_t*)0x7fff001ff00d = 0xc9;
    *(uint8_t*)0x7fff001ff00c = 0xeb;
    *(uint8_t*)0x7fff001ff00b = 0xb2;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0x30;
    *(uint64_t*)0x7fff001ff008 = v6936;

    // 0x141a8cc77: mov qword ptr [rbx], r13
    *(uint8_t*)0x7fff001fee47 = t508;
    *(uint8_t*)0x7fff001fee46 = t509;
    *(uint8_t*)0x7fff001fee45 = t510;
    *(uint8_t*)0x7fff001fee44 = t511;
    *(uint8_t*)0x7fff001fee43 = t512;
    *(uint8_t*)0x7fff001fee42 = t513;
    *(uint8_t*)0x7fff001fee41 = t514;
    *(uint64_t*)0x7fff001fee40 = v7182;

    // 0x141a8cc7a: mov qword ptr [rbx + 8], r11
    *(uint8_t*)0x7fff001fee4f = t515;
    *(uint8_t*)0x7fff001fee4e = t516;
    *(uint8_t*)0x7fff001fee4d = t517;
    *(uint8_t*)0x7fff001fee4c = t518;
    *(uint8_t*)0x7fff001fee4b = t519;
    *(uint8_t*)0x7fff001fee4a = t520;
    *(uint8_t*)0x7fff001fee49 = t521;
    *(uint64_t*)0x7fff001fee48 = v6321;

    // 0x141a8cc82: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t522;
    *(uint8_t*)0x7fff001fee76 = t523;
    *(uint8_t*)0x7fff001fee75 = t524;
    *(uint8_t*)0x7fff001fee74 = t525;
    *(uint8_t*)0x7fff001fee73 = t526;
    *(uint8_t*)0x7fff001fee72 = t527;
    *(uint8_t*)0x7fff001fee71 = t528;
    *(uint64_t*)0x7fff001fee70 = v7206;

    // 0x141a8cc86: mov qword ptr [rbx + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t529;
    *(uint8_t*)0x7fff001fef2e = t530;
    *(uint8_t*)0x7fff001fef2d = t531;
    *(uint8_t*)0x7fff001fef2c = t532;
    *(uint8_t*)0x7fff001fef2b = t533;
    *(uint8_t*)0x7fff001fef2a = t534;
    *(uint8_t*)0x7fff001fef29 = t535;
    *(uint64_t*)0x7fff001fef28 = v6541;

    // 0x141a8cd24: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t536;
    *(uint8_t*)0x7fff001fef36 = t537;
    *(uint8_t*)0x7fff001fef35 = t538;
    *(uint8_t*)0x7fff001fef34 = t539;
    *(uint8_t*)0x7fff001fef33 = t540;
    *(uint8_t*)0x7fff001fef32 = t541;
    *(uint8_t*)0x7fff001fef31 = t542;
    *(uint64_t*)0x7fff001fef30 = v7410;

    // 0x141a8cd56: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t543;
    *(uint8_t*)0x7fff001fefb6 = t544;
    *(uint8_t*)0x7fff001fefb5 = t545;
    *(uint8_t*)0x7fff001fefb4 = t546;
    *(uint8_t*)0x7fff001fefb3 = t547;
    *(uint8_t*)0x7fff001fefb2 = t548;
    *(uint8_t*)0x7fff001fefb1 = t549;
    *(uint64_t*)0x7fff001fefb0 = v7475;

    // 0x141a8cdc7: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t550;
    *(uint8_t*)0x7fff001fefde = t551;
    *(uint8_t*)0x7fff001fefdd = t552;
    *(uint8_t*)0x7fff001fefdc = t553;
    *(uint8_t*)0x7fff001fefdb = t554;
    *(uint8_t*)0x7fff001fefda = t555;
    *(uint8_t*)0x7fff001fefd9 = t556;
    *(uint64_t*)0x7fff001fefd8 = v7610;

    // 0x141a8cdfa: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t557;
    *(uint8_t*)0x7fff001fefe6 = t558;
    *(uint8_t*)0x7fff001fefe5 = t559;
    *(uint8_t*)0x7fff001fefe4 = t560;
    *(uint8_t*)0x7fff001fefe3 = t561;
    *(uint8_t*)0x7fff001fefe2 = t562;
    *(uint8_t*)0x7fff001fefe1 = t563;
    *(uint64_t*)0x7fff001fefe0 = v7663;

    // 0x1403ca809: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x1403ca80e;

    // 0x1403ca816: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x1403ca81a;

    // 0x4942c9ebb2af304b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t564;
    *(uint8_t*)0x4942c9ebb2af304b = t564;

    // 0x4942c9ebb2af304d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t565;
    *(uint8_t*)0x4942c9ebb2af304b = t565;

    // 0x4942c9ebb2af304f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t566;
    *(uint8_t*)0x4942c9ebb2af304b = t566;

    // 0x4942c9ebb2af3051: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t567;
    *(uint8_t*)0x4942c9ebb2af304b = t567;

    // 0x4942c9ebb2af3053: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t568;
    *(uint8_t*)0x4942c9ebb2af304b = t568;

    // 0x4942c9ebb2af3055: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t569;
    *(uint8_t*)0x4942c9ebb2af304b = t569;

    // 0x4942c9ebb2af3057: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t570;
    *(uint8_t*)0x4942c9ebb2af304b = t570;

    // 0x4942c9ebb2af3059: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t571;
    *(uint8_t*)0x4942c9ebb2af304b = t571;

    // 0x4942c9ebb2af305b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t572;
    *(uint8_t*)0x4942c9ebb2af304b = t572;

    // 0x4942c9ebb2af305d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t573;
    *(uint8_t*)0x4942c9ebb2af304b = t573;

    // 0x4942c9ebb2af305f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t574;
    *(uint8_t*)0x4942c9ebb2af304b = t574;

    // 0x4942c9ebb2af3061: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t575;
    *(uint8_t*)0x4942c9ebb2af304b = t575;

    // 0x4942c9ebb2af3063: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t576;
    *(uint8_t*)0x4942c9ebb2af304b = t576;

    // 0x4942c9ebb2af3065: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t577;
    *(uint8_t*)0x4942c9ebb2af304b = t577;

    // 0x4942c9ebb2af3067: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t578;
    *(uint8_t*)0x4942c9ebb2af304b = t578;

    // 0x4942c9ebb2af3069: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t579;
    *(uint8_t*)0x4942c9ebb2af304b = t579;

    // 0x4942c9ebb2af306b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t580;
    *(uint8_t*)0x4942c9ebb2af304b = t580;

    // 0x4942c9ebb2af306d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t581;
    *(uint8_t*)0x4942c9ebb2af304b = t581;

    // 0x4942c9ebb2af306f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t582;
    *(uint8_t*)0x4942c9ebb2af304b = t582;

    // 0x4942c9ebb2af3071: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t583;
    *(uint8_t*)0x4942c9ebb2af304b = t583;

    // 0x4942c9ebb2af3073: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t584;
    *(uint8_t*)0x4942c9ebb2af304b = t584;

    // 0x4942c9ebb2af3075: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t585;
    *(uint8_t*)0x4942c9ebb2af304b = t585;

    // 0x4942c9ebb2af3077: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t586;
    *(uint8_t*)0x4942c9ebb2af304b = t586;

    // 0x4942c9ebb2af3079: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t587;
    *(uint8_t*)0x4942c9ebb2af304b = t587;

    // 0x4942c9ebb2af307b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t588;
    *(uint8_t*)0x4942c9ebb2af304b = t588;

    // 0x4942c9ebb2af307d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t589;
    *(uint8_t*)0x4942c9ebb2af304b = t589;

    // 0x4942c9ebb2af307f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t590;
    *(uint8_t*)0x4942c9ebb2af304b = t590;

    // 0x4942c9ebb2af3081: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t591;
    *(uint8_t*)0x4942c9ebb2af304b = t591;

    // 0x4942c9ebb2af3083: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t592;
    *(uint8_t*)0x4942c9ebb2af304b = t592;

    // 0x4942c9ebb2af3085: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t593;
    *(uint8_t*)0x4942c9ebb2af304b = t593;

    // 0x4942c9ebb2af3087: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t594;
    *(uint8_t*)0x4942c9ebb2af304b = t594;

    // 0x4942c9ebb2af3089: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t595;
    *(uint8_t*)0x4942c9ebb2af304b = t595;

    // 0x4942c9ebb2af308b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t596;
    *(uint8_t*)0x4942c9ebb2af304b = t596;

    // 0x4942c9ebb2af308d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t597;
    *(uint8_t*)0x4942c9ebb2af304b = t597;

    // 0x4942c9ebb2af308f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t598;
    *(uint8_t*)0x4942c9ebb2af304b = t598;

    // 0x4942c9ebb2af3091: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t599;
    *(uint8_t*)0x4942c9ebb2af304b = t599;

    // 0x4942c9ebb2af3093: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t600;
    *(uint8_t*)0x4942c9ebb2af304b = t600;

    // 0x4942c9ebb2af3095: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t601;
    *(uint8_t*)0x4942c9ebb2af304b = t601;

    // 0x4942c9ebb2af3097: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t602;
    *(uint8_t*)0x4942c9ebb2af304b = t602;

    // 0x4942c9ebb2af3099: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t603;
    *(uint8_t*)0x4942c9ebb2af304b = t603;

    // 0x4942c9ebb2af309b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t604;
    *(uint8_t*)0x4942c9ebb2af304b = t604;

    // 0x4942c9ebb2af309d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t605;
    *(uint8_t*)0x4942c9ebb2af304b = t605;

    // 0x4942c9ebb2af309f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t606;
    *(uint8_t*)0x4942c9ebb2af304b = t606;
```
