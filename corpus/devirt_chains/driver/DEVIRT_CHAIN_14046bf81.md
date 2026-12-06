# Devirtualized pseudocode — chain driver_14046bf81

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046bf81` |
| seed | `0xd13aee1bd91a7a58` |
| insns_emulated | `4000` |
| expected_insns | `1231` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa58138fe62a0b138` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1368 |
| raw mem_writes | 7320 |
| stmts after lifting | 4074 |
| constant-only writes before fold | 2340 |
| constant-only writes after fold  | 2340 |
| byte-stores coalesced | 286 |
| stmts killed by DCE | 1697 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x9ea5db0b580d91c2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xa58138fe62a0b13a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2058), 0x0)
    t2 = (v2942 - v2940)
    t3 = (v2954 + v2944)
    t4 = (v2969 + v2961)
    t5 = zext<?>(v2999)
    t6 = concat(extract<63:8>(v3000), 0x1)
    t7 = -(v3009)
    t8 = (v3024 - v2992)
    t9 = (v3053 + v3043)
   t10 = (v3077 + v3043)
   t11 = (v3107 * v3092)
   t12 = (v3084 + v3114)
   t13 = (v3118 - v3071)
   t14 = (v3134 + v3126)
   t15 = (v2992 + v3011)
   t16 = (v3144 + v3071)
   t17 = (v3174 + v2944)
   t18 = (v3189 + v3181)
   t19 = (v3201 + v2944)
   t20 = (v3208 - v3229)
   t21 = (v3241 + v3233)
   t22 = (v3114 - v2940)
   t23 = (v3278 + v3251)
   t24 = (v3285 - v3229)
   t25 = (v3229 + v2940)
   t26 = (v3301 + v3303)
   t27 = (v3293 - v3303)
   t28 = (v3334 + v3326)
   t29 = (v5230 ^ v5226)
   t30 = (v5232 * v5226)
   t31 = (v5243 >> 0x3c)
   t32 = (v5269 >> 0x20)
   t33 = zext<?>(v5280)
   t34 = (v5273 >> (zext<64>(extract<7:0>(v5245)) & 0x3f))
   t35 = (v5283 ^ v5239)
   t36 = (v5290 * v5226)
   t37 = (v5303 ^ v5301)
   t38 = (v5307 * v5301)
   t39 = (v5318 >> 0x3c)
   t40 = (v5327 >> 0x20)
   t41 = zext<?>(v5338)
   t42 = (v5331 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t43 = (v5341 ^ v5314)
   t44 = (v5348 * v5301)
   t45 = (v5355 ^ v5297)
   t46 = (v5366 ^ v5359)
   t47 = (v5377 ^ v5375)
   t48 = (v5379 * v5375)
   t49 = (v5390 >> 0x3c)
   t50 = (v5399 >> 0x20)
   t51 = zext<?>(v5410)
   t52 = (v5403 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t53 = (v5413 ^ v5386)
   t54 = (v5420 * v5375)
   t55 = (v5427 ^ v5297)
   t56 = (v5438 ^ v5431)
   t57 = (v5440 | v5368)
   t58 = concat(0x8faaf6c8e4f6a3, ((v5492 == 1) ? 0x1 : 0x0))
   t59 = (v5498 ^ v5496)
   t60 = (v5500 * v5496)
   t61 = (v5511 >> 0x3c)
   t62 = (v5520 >> 0x20)
   t63 = zext<?>(v5531)
   t64 = (v5524 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
   t65 = concat(0x8faaf6c8e4f6a3, (((v5492 == 1) ? 0x1 : 0x0) & 0x1))
   t66 = (v5534 ^ v5507)
   t67 = (v5548 * v5496)
   t68 = (v5555 ^ v5297)
   t69 = concat(0x0, ((v5581 == 1) ? 0x1 : 0x0))
   t70 = (v5589 ^ v5587)
   t71 = (v5591 * v5587)
   t72 = (v5602 >> 0x3c)
   t73 = (v5611 >> 0x20)
   t74 = zext<?>(v5622)
   t75 = (v5615 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
   t76 = zext<?>(v5633)
   t77 = zext<?>(v5636)
   t78 = (v5625 ^ v5598)
   t79 = (v5655 * v5587)
   t80 = (v5662 ^ v5297)
   t81 = (v5684 - v5218)
   t82 = (v5686 - v5485)
   t83 = (v5715 + v5694)
   t84 = (v5717 * v5637)
   t85 = (v5702 + v5943)
   t86 = (v5958 + v5218)
   t87 = (v5968 - v5960)
   t88 = (v6184 - v5943)
   t89 = (v6208 + v6200)
   t90 = (v5960 + v4108)
   t91 = (v6234 + v6226)
   t92 = (v6280 * v6282)
   t93 = (v6288 * v6282)
   t94 = concat(extract<63:8>(v5943), 0x40)
   t95 = (v6376 * v6424)
   t96 = (v6392 - v6426)
   t97 = (v6408 - v6426)
   t98 = (v6497 - v6490)
   t99 = (v6507 + v6499)
  t100 = concat(extract<63:8>(v6499), 0x0)
  t101 = concat(extract<63:8>(v6499), 0x40)
  t102 = (v6542 + v6509)
  t103 = (v6535 * v6544)
  t104 = (v6917 * v4134)
  t105 = (v6509 - v6552)
  t106 = (v6919 + v6923)
  t107 = (v6490 + v2919)
  t108 = (v6947 + v6552)
  t109 = (v6985 + v6977)
  t110 = (v7031 * v7033)
  t111 = (v7073 * v7075)
  t112 = -(v7104)
  t113 = (v7120 * v7104)
  t114 = (v7258 | v7337)
  t115 = (v7355 * v7183)
  t116 = (v7162 + v7362)
  t117 = (v7844 - v7362)
  t118 = (v7860 - v7362)
  t119 = (v7919 * v7921)
  t120 = concat(extract<63:8>(v7921), 0x33)
  t121 = concat(extract<63:8>(v7933), 0x40)
  t122 = concat(extract<63:8>(v7933), 0x41)
  t123 = (v8087 * v8089)
  t124 = (v8233 * v8235)
  t125 = (v8243 - v8281)
  t126 = (v8289 * v8299)
  t127 = (v8310 - v8277)
  t128 = (v8318 - v8306)
  t129 = (v8326 + v8306)
  t130 = (v8466 - v8464)
  t131 = (v8510 * v8518)
  t132 = (v8500 + v8520)
  t133 = (v8526 - v8520)
  t134 = (v8436 - v8550)
  t135 = (v8558 + v6156)
  t136 = (v8542 + v8574)
  t137 = (v8576 + 0x855c9)
  t138 = (v8606 + v8598)
  t139 = (v8643 * v8518)
  t140 = (v8655 + v8651)
  t141 = (v8695 + v8468)
  t142 = (v8697 * v8705)
  t143 = (v8713 + v8707)
  t144 = (v8812 * v8705)
  t145 = (v8804 - v8820)
  t146 = (v8832 + v8824)
  t147 = (v8854 + v8846)
  t148 = (v8892 + v8820)
  t149 = (v8924 + v8916)
  t150 = (v8926 + v6261)
  t151 = zext<?>(v9748)
  t152 = zext<?>(v9825)
  t153 = zext<?>(v9902)
  t154 = zext<?>(v10055)
  t155 = zext<?>(v10284)
  t156 = zext<?>(v10323)
  t157 = zext<?>(v10400)
  t158 = zext<?>(v10515)
  t159 = zext<?>(v10554)
  t160 = zext<?>(v10593)
  t161 = (0x20 + v10762)
  t162 = ((v10875 == 1) ? v10877 : v10868)
  t163 = concat(extract<63:8>(v10794), ((v10875 == 1) ? 0x1 : 0x0))
  t164 = concat(0x140400b, ((v10875 == 1) ? 0x1 : 0x0))
  t165 = (v10749 ^ v10915)
  t166 = ((v10929 == 0) ? v10881 : v10915)
  t167 = ((v10929 == 0) ? v10935 : v10933)
  t168 = ((v10929 == 0) ? v10952 : v10950)
  t169 = ((v10929 == 0) ? v10952 : v10956)
  t170 = ((v10929 == 1) ? v10762 : v10807)
  t171 = ((v10929 == 1) ? v10917 : v10809)
  t172 = ((v10929 == 0) ? v10811 : v10968)
  t173 = ((v10988 == 0) ? v10960 : v10917)
  t174 = ((v10988 == 0) ? v10764 : v10972)
  t175 = ((v10988 == 0) ? v10777 : v10811)
  t176 = ((v10988 == 0) ? v10794 : v10976)
  t177 = ((v11010 == 0) ? v10749 : v10998)
  t178 = ((v11019 == 0) ? v11023 : v11021)
  t179 = (v11332 * v11330)
  t180 = (v11338 >> 0x20)
  t181 = (v11347 >> 0x3c)
  t182 = (v11340 >> (zext<64>(extract<7:0>(v11349)) & 0x3f))
  t183 = (v11356 ^ v11334)
  t184 = (v11365 * v11330)
  t185 = (v11372 ^ v11326)
  t186 = (v11328 << 0x30)
  t187 = (v11383 | v11222)
  t188 = (v11397 * v11376)
  t189 = -(v11399)
  t190 = (v11415 * v11376)
  t191 = (v11421 ^ v11326)
  t192 = (v11423 ^ v11417)
  t193 = (v11437 * v11376)
  t194 = (v11443 - v11439)
  t195 = extract<63:56>(v2048)
  t196 = extract<55:48>(v2048)
  t197 = extract<47:40>(v2048)
  t198 = extract<39:32>(v2048)
  t199 = extract<31:24>(v2048)
  t200 = extract<23:16>(v2048)
  t201 = extract<15:8>(v2048)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2054)
  t210 = extract<55:48>(v2054)
  t211 = extract<47:40>(v2054)
  t212 = extract<39:32>(v2054)
  t213 = extract<31:24>(v2054)
  t214 = extract<23:16>(v2054)
  t215 = extract<15:8>(v2054)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2056)
  t224 = extract<55:48>(v2056)
  t225 = extract<47:40>(v2056)
  t226 = extract<39:32>(v2056)
  t227 = extract<31:24>(v2056)
  t228 = extract<23:16>(v2056)
  t229 = extract<15:8>(v2056)
  t230 = extract<63:56>(v2051)
  t231 = extract<55:48>(v2051)
  t232 = extract<47:40>(v2051)
  t233 = extract<39:32>(v2051)
  t234 = extract<31:24>(v2051)
  t235 = extract<23:16>(v2051)
  t236 = extract<15:8>(v2051)
  t237 = extract<63:56>(v2053)
  t238 = extract<55:48>(v2053)
  t239 = extract<47:40>(v2053)
  t240 = extract<39:32>(v2053)
  t241 = extract<31:24>(v2053)
  t242 = extract<23:16>(v2053)
  t243 = extract<15:8>(v2053)
  t244 = extract<63:56>(v2055)
  t245 = extract<55:48>(v2055)
  t246 = extract<47:40>(v2055)
  t247 = extract<39:32>(v2055)
  t248 = extract<31:24>(v2055)
  t249 = extract<23:16>(v2055)
  t250 = extract<15:8>(v2055)
  t251 = extract<63:56>(v2057)
  t252 = extract<55:48>(v2057)
  t253 = extract<47:40>(v2057)
  t254 = extract<39:32>(v2057)
  t255 = extract<31:24>(v2057)
  t256 = extract<23:16>(v2057)
  t257 = extract<15:8>(v2057)
  t258 = extract<63:56>(v2403)
  t259 = extract<55:48>(v2403)
  t260 = extract<47:40>(v2403)
  t261 = extract<39:32>(v2403)
  t262 = extract<31:24>(v2403)
  t263 = extract<23:16>(v2403)
  t264 = extract<15:8>(v2403)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = extract<63:56>(v2971)
  t280 = extract<55:48>(v2971)
  t281 = extract<47:40>(v2971)
  t282 = extract<39:32>(v2971)
  t283 = extract<31:24>(v2971)
  t284 = extract<23:16>(v2971)
  t285 = extract<15:8>(v2971)
  t286 = extract<31:0>(v2892)
  t287 = extract<63:56>(v2919)
  t288 = extract<55:48>(v2919)
  t289 = extract<47:40>(v2919)
  t290 = extract<39:32>(v2919)
  t291 = extract<31:24>(v2919)
  t292 = extract<23:16>(v2919)
  t293 = extract<15:8>(v2919)
  t294 = extract<63:56>(v3024)
  t295 = extract<55:48>(v3024)
  t296 = extract<47:40>(v3024)
  t297 = extract<39:32>(v3024)
  t298 = extract<31:24>(v3024)
  t299 = extract<23:16>(v3024)
  t300 = extract<15:8>(v3024)
  t301 = extract<63:56>(v3092)
  t302 = extract<55:48>(v3092)
  t303 = extract<47:40>(v3092)
  t304 = extract<39:32>(v3092)
  t305 = extract<31:24>(v3092)
  t306 = extract<23:16>(v3092)
  t307 = extract<15:8>(v3092)
  t308 = extract<63:56>(v3307)
  t309 = extract<55:48>(v3307)
  t310 = extract<47:40>(v3307)
  t311 = extract<39:32>(v3307)
  t312 = extract<31:24>(v3307)
  t313 = extract<23:16>(v3307)
  t314 = extract<15:8>(v3307)
  t315 = extract<63:56>(v3336)
  t316 = extract<55:48>(v3336)
  t317 = extract<47:40>(v3336)
  t318 = extract<39:32>(v3336)
  t319 = extract<31:24>(v3336)
  t320 = extract<23:16>(v3336)
  t321 = extract<15:8>(v3336)
  t322 = extract<63:56>(v4121)
  t323 = extract<55:48>(v4121)
  t324 = extract<47:40>(v4121)
  t325 = extract<39:32>(v4121)
  t326 = extract<31:24>(v4121)
  t327 = extract<23:16>(v4121)
  t328 = extract<15:8>(v4121)
  t329 = extract<63:56>(v4134)
  t330 = extract<55:48>(v4134)
  t331 = extract<47:40>(v4134)
  t332 = extract<39:32>(v4134)
  t333 = extract<31:24>(v4134)
  t334 = extract<23:16>(v4134)
  t335 = extract<15:8>(v4134)
  t336 = extract<63:56>(v4160)
  t337 = extract<55:48>(v4160)
  t338 = extract<47:40>(v4160)
  t339 = extract<39:32>(v4160)
  t340 = extract<31:24>(v4160)
  t341 = extract<23:16>(v4160)
  t342 = extract<15:8>(v4160)
  t343 = extract<63:56>(v4173)
  t344 = extract<55:48>(v4173)
  t345 = extract<47:40>(v4173)
  t346 = extract<39:32>(v4173)
  t347 = extract<31:24>(v4173)
  t348 = extract<23:16>(v4173)
  t349 = extract<15:8>(v4173)
  t350 = extract<63:56>(v4188)
  t351 = extract<55:48>(v4188)
  t352 = extract<47:40>(v4188)
  t353 = extract<39:32>(v4188)
  t354 = extract<31:24>(v4188)
  t355 = extract<23:16>(v4188)
  t356 = extract<15:8>(v4188)
  t357 = extract<63:56>(v4227)
  t358 = extract<55:48>(v4227)
  t359 = extract<47:40>(v4227)
  t360 = extract<39:32>(v4227)
  t361 = extract<31:24>(v4227)
  t362 = extract<23:16>(v4227)
  t363 = extract<15:8>(v4227)
  t364 = extract<63:56>(v4266)
  t365 = extract<55:48>(v4266)
  t366 = extract<47:40>(v4266)
  t367 = extract<39:32>(v4266)
  t368 = extract<31:24>(v4266)
  t369 = extract<23:16>(v4266)
  t370 = extract<15:8>(v4266)
  t371 = extract<31:0>(v5245)
  t372 = extract<31:0>(v5320)
  t373 = extract<31:0>(v5392)
  t374 = extract<31:0>(v5513)
  t375 = (v5559 - v5566)
  t376 = extract<31:0>(v5604)
  t377 = (((v5492 == 1) ? 0x1 : 0x0) & 0x1)
  t378 = zext<?>(v5632)
  t379 = (extract<31:0>(v5585) & v5633)
  t380 = extract<63:56>(v5637)
  t381 = extract<55:48>(v5637)
  t382 = extract<47:40>(v5637)
  t383 = extract<39:32>(v5637)
  t384 = extract<31:24>(v5636)
  t385 = extract<23:16>(v5636)
  t386 = extract<15:8>(v5636)
  t387 = extract<63:56>(v5666)
  t388 = extract<55:48>(v5666)
  t389 = extract<47:40>(v5666)
  t390 = extract<39:32>(v5666)
  t391 = extract<31:24>(v5666)
  t392 = extract<23:16>(v5666)
  t393 = extract<15:8>(v5666)
  t394 = extract<63:56>(v6261)
  t395 = extract<55:48>(v6261)
  t396 = extract<47:40>(v6261)
  t397 = extract<39:32>(v6261)
  t398 = extract<31:24>(v6261)
  t399 = extract<23:16>(v6261)
  t400 = extract<15:8>(v6261)
  t401 = extract<63:56>(v7001)
  t402 = extract<55:48>(v7001)
  t403 = extract<47:40>(v7001)
  t404 = extract<39:32>(v7001)
  t405 = extract<31:24>(v7001)
  t406 = extract<23:16>(v7001)
  t407 = extract<15:8>(v7001)
  t408 = extract<63:56>(v7054)
  t409 = extract<55:48>(v7054)
  t410 = extract<47:40>(v7054)
  t411 = extract<39:32>(v7054)
  t412 = extract<31:24>(v7054)
  t413 = extract<23:16>(v7054)
  t414 = extract<15:8>(v7054)
  t415 = extract<63:56>(v7085)
  t416 = extract<55:48>(v7085)
  t417 = extract<47:40>(v7085)
  t418 = extract<39:32>(v7085)
  t419 = extract<31:24>(v7085)
  t420 = extract<23:16>(v7085)
  t421 = extract<15:8>(v7085)
  t422 = extract<63:56>(v7337)
  t423 = extract<55:48>(v7337)
  t424 = extract<47:40>(v7337)
  t425 = extract<39:32>(v7337)
  t426 = extract<63:56>(v7366)
  t427 = extract<55:48>(v7366)
  t428 = extract<47:40>(v7366)
  t429 = extract<39:32>(v7366)
  t430 = extract<31:24>(v7366)
  t431 = extract<23:16>(v7366)
  t432 = extract<15:8>(v7366)
  t433 = extract<63:56>(v7743)
  t434 = extract<55:48>(v7743)
  t435 = extract<47:40>(v7743)
  t436 = extract<39:32>(v7743)
  t437 = extract<31:24>(v7743)
  t438 = extract<23:16>(v7743)
  t439 = extract<15:8>(v7743)
  t440 = extract<63:56>(v6478)
  t441 = extract<55:48>(v6478)
  t442 = extract<47:40>(v6478)
  t443 = extract<39:32>(v6478)
  t444 = extract<31:24>(v6478)
  t445 = extract<23:16>(v6478)
  t446 = extract<15:8>(v6478)
  t447 = extract<63:56>(v7767)
  t448 = extract<55:48>(v7767)
  t449 = extract<47:40>(v7767)
  t450 = extract<39:32>(v7767)
  t451 = extract<31:24>(v7767)
  t452 = extract<23:16>(v7767)
  t453 = extract<15:8>(v7767)
  t454 = extract<63:56>(v7780)
  t455 = extract<55:48>(v7780)
  t456 = extract<47:40>(v7780)
  t457 = extract<39:32>(v7780)
  t458 = extract<31:24>(v7780)
  t459 = extract<23:16>(v7780)
  t460 = extract<15:8>(v7780)
  t461 = extract<63:56>(v7793)
  t462 = extract<55:48>(v7793)
  t463 = extract<47:40>(v7793)
  t464 = extract<39:32>(v7793)
  t465 = extract<31:24>(v7793)
  t466 = extract<23:16>(v7793)
  t467 = extract<15:8>(v7793)
  t468 = extract<63:56>(v7146)
  t469 = extract<55:48>(v7146)
  t470 = extract<47:40>(v7146)
  t471 = extract<39:32>(v7146)
  t472 = extract<31:24>(v7146)
  t473 = extract<23:16>(v7146)
  t474 = extract<15:8>(v7146)
  t475 = extract<63:56>(v7900)
  t476 = extract<55:48>(v7900)
  t477 = extract<47:40>(v7900)
  t478 = extract<39:32>(v7900)
  t479 = extract<31:24>(v7900)
  t480 = extract<23:16>(v7900)
  t481 = extract<15:8>(v7900)
  t482 = extract<63:56>(v7933)
  t483 = extract<55:48>(v7933)
  t484 = extract<47:40>(v7933)
  t485 = extract<39:32>(v7933)
  t486 = extract<31:24>(v7933)
  t487 = extract<23:16>(v7933)
  t488 = extract<15:8>(v7933)
  t489 = extract<63:56>(v8099)
  t490 = extract<55:48>(v8099)
  t491 = extract<47:40>(v8099)
  t492 = extract<39:32>(v8099)
  t493 = extract<31:24>(v8099)
  t494 = extract<23:16>(v8099)
  t495 = extract<15:8>(v8099)
  t496 = extract<63:56>(v8354)
  t497 = extract<55:48>(v8354)
  t498 = extract<47:40>(v8354)
  t499 = extract<39:32>(v8354)
  t500 = extract<31:24>(v8354)
  t501 = extract<23:16>(v8354)
  t502 = extract<15:8>(v8354)
  t503 = extract<63:56>(v8622)
  t504 = extract<55:48>(v8622)
  t505 = extract<47:40>(v8622)
  t506 = extract<39:32>(v8622)
  t507 = extract<31:24>(v8622)
  t508 = extract<23:16>(v8622)
  t509 = extract<15:8>(v8622)
  t510 = extract<63:56>(v8663)
  t511 = extract<55:48>(v8663)
  t512 = extract<47:40>(v8663)
  t513 = extract<39:32>(v8663)
  t514 = extract<31:24>(v8663)
  t515 = extract<23:16>(v8663)
  t516 = extract<15:8>(v8663)
  t517 = extract<63:56>(v8721)
  t518 = extract<55:48>(v8721)
  t519 = extract<47:40>(v8721)
  t520 = extract<39:32>(v8721)
  t521 = extract<31:24>(v8721)
  t522 = extract<23:16>(v8721)
  t523 = extract<15:8>(v8721)
  t524 = extract<63:56>(v8968)
  t525 = extract<55:48>(v8968)
  t526 = extract<47:40>(v8968)
  t527 = extract<39:32>(v8968)
  t528 = extract<31:24>(v8968)
  t529 = extract<23:16>(v8968)
  t530 = extract<15:8>(v8968)
  t531 = extract<63:56>(v8974)
  t532 = extract<55:48>(v8974)
  t533 = extract<47:40>(v8974)
  t534 = extract<39:32>(v8974)
  t535 = extract<31:24>(v8974)
  t536 = extract<23:16>(v8974)
  t537 = extract<15:8>(v8974)
  t538 = extract<63:56>(v8980)
  t539 = extract<55:48>(v8980)
  t540 = extract<47:40>(v8980)
  t541 = extract<39:32>(v8980)
  t542 = extract<31:24>(v8980)
  t543 = extract<23:16>(v8980)
  t544 = extract<15:8>(v8980)
  t545 = extract<63:56>(v8988)
  t546 = extract<55:48>(v8988)
  t547 = extract<47:40>(v8988)
  t548 = extract<39:32>(v8988)
  t549 = extract<31:24>(v8988)
  t550 = extract<23:16>(v8988)
  t551 = extract<15:8>(v8988)
  t552 = extract<63:56>(v9000)
  t553 = extract<55:48>(v9000)
  t554 = extract<47:40>(v9000)
  t555 = extract<39:32>(v9000)
  t556 = extract<31:24>(v9000)
  t557 = extract<23:16>(v9000)
  t558 = extract<15:8>(v9000)
  t559 = extract<63:56>(v9268)
  t560 = extract<55:48>(v9268)
  t561 = extract<47:40>(v9268)
  t562 = extract<39:32>(v9268)
  t563 = extract<31:24>(v9268)
  t564 = extract<23:16>(v9268)
  t565 = extract<15:8>(v9268)
  t566 = extract<63:56>(v9315)
  t567 = extract<55:48>(v9315)
  t568 = extract<47:40>(v9315)
  t569 = extract<39:32>(v9315)
  t570 = extract<31:24>(v9315)
  t571 = extract<23:16>(v9315)
  t572 = extract<15:8>(v9315)
  t573 = extract<63:56>(v9018)
  t574 = extract<55:48>(v9018)
  t575 = extract<47:40>(v9018)
  t576 = extract<39:32>(v9018)
  t577 = extract<31:24>(v9018)
  t578 = extract<23:16>(v9018)
  t579 = extract<15:8>(v9018)
  t580 = extract<63:56>(v8998)
  t581 = extract<55:48>(v8998)
  t582 = extract<47:40>(v8998)
  t583 = extract<39:32>(v8998)
  t584 = extract<31:24>(v8998)
  t585 = extract<23:16>(v8998)
  t586 = extract<15:8>(v8998)
  t587 = extract<63:56>(v9393)
  t588 = extract<55:48>(v9393)
  t589 = extract<47:40>(v9393)
  t590 = extract<39:32>(v9393)
  t591 = extract<31:24>(v9393)
  t592 = extract<23:16>(v9393)
  t593 = extract<15:8>(v9393)
  t594 = extract<63:56>(v9002)
  t595 = extract<55:48>(v9002)
  t596 = extract<47:40>(v9002)
  t597 = extract<39:32>(v9002)
  t598 = extract<31:24>(v9002)
  t599 = extract<23:16>(v9002)
  t600 = extract<15:8>(v9002)
  t601 = extract<63:56>(v9004)
  t602 = extract<55:48>(v9004)
  t603 = extract<47:40>(v9004)
  t604 = extract<39:32>(v9004)
  t605 = extract<31:24>(v9004)
  t606 = extract<23:16>(v9004)
  t607 = extract<15:8>(v9004)
  t608 = extract<63:56>(v9010)
  t609 = extract<55:48>(v9010)
  t610 = extract<47:40>(v9010)
  t611 = extract<39:32>(v9010)
  t612 = extract<31:24>(v9010)
  t613 = extract<23:16>(v9010)
  t614 = extract<15:8>(v9010)
  t615 = extract<63:56>(v9390)
  t616 = extract<55:48>(v9390)
  t617 = extract<47:40>(v9390)
  t618 = extract<39:32>(v9390)
  t619 = extract<31:24>(v9390)
  t620 = extract<23:16>(v9390)
  t621 = extract<15:8>(v9390)
  t622 = extract<63:56>(v9020)
  t623 = extract<55:48>(v9020)
  t624 = extract<47:40>(v9020)
  t625 = extract<39:32>(v9020)
  t626 = extract<31:24>(v9020)
  t627 = extract<23:16>(v9020)
  t628 = extract<15:8>(v9020)
  t629 = extract<63:56>(v9024)
  t630 = extract<55:48>(v9024)
  t631 = extract<47:40>(v9024)
  t632 = extract<39:32>(v9024)
  t633 = extract<31:24>(v9024)
  t634 = extract<23:16>(v9024)
  t635 = extract<15:8>(v9024)
  t636 = concat(v9081, v9082, v9083, v9084, v9085, v9086, v9087, v9088, v9062, v9063, v9064, v9065, v9066, v9067, v9068, v9069)
  t637 = concat(v9111, v9112, v9113, v9114, v9115, v9116, v9117, v9118, v9092, v9093, v9094, v9095, v9096, v9097, v9098, v9099)
  t638 = concat(v9152, v9153, v9154, v9155, v9156, v9157, v9158, v9159, v9141, v9142, v9143, v9144, v9145, v9146, v9147, v9148)
  t639 = concat(v9258, v9259, v9260, v9261, v9262, v9263, v9264, v9265, v9220, v9221, v9222, v9223, v9224, v9225, v9226, v9227)
  t640 = concat(v9448, v9449, v9450, v9451, v9452, v9453, v9454, v9455, v9437, v9438, v9439, v9440, v9441, v9442, v9443, v9444)
  t641 = concat(v9470, v9471, v9472, v9473, v9474, v9475, v9476, v9477, v9459, v9460, v9461, v9462, v9463, v9464, v9465, v9466)
  t642 = concat(v9511, v9512, v9513, v9514, v9515, v9516, v9517, v9518, v9492, v9493, v9494, v9495, v9496, v9497, v9498, v9499)
  t643 = concat(v9571, v9572, v9573, v9574, v9575, v9576, v9577, v9578, v9552, v9553, v9554, v9555, v9556, v9557, v9558, v9559)
  t644 = concat(v9601, v9602, v9603, v9604, v9605, v9606, v9607, v9608, v9582, v9583, v9584, v9585, v9586, v9587, v9588, v9589)
  t645 = concat(v9612, v9613, v9614, v9615, v9616, v9617, v9618, v9619, v9593, v9594, v9595, v9596, v9597, v9598, v9599, v9600)
  t646 = extract<63:56>(v10749)
  t647 = extract<55:48>(v10749)
  t648 = extract<47:40>(v10749)
  t649 = extract<39:32>(v10749)
  t650 = extract<31:24>(v10749)
  t651 = extract<23:16>(v10749)
  t652 = extract<15:8>(v10749)
  t653 = extract<63:56>(v10764)
  t654 = extract<55:48>(v10764)
  t655 = extract<47:40>(v10764)
  t656 = extract<39:32>(v10764)
  t657 = extract<31:24>(v10764)
  t658 = extract<23:16>(v10764)
  t659 = extract<15:8>(v10764)
  t660 = extract<63:56>(v10777)
  t661 = extract<55:48>(v10777)
  t662 = extract<47:40>(v10777)
  t663 = extract<39:32>(v10777)
  t664 = extract<31:24>(v10777)
  t665 = extract<23:16>(v10777)
  t666 = extract<15:8>(v10777)
  t667 = extract<63:56>(v10794)
  t668 = extract<55:48>(v10794)
  t669 = extract<47:40>(v10794)
  t670 = extract<39:32>(v10794)
  t671 = extract<31:24>(v10794)
  t672 = extract<23:16>(v10794)
  t673 = extract<15:8>(v10794)
  t674 = extract<63:56>(v10809)
  t675 = extract<55:48>(v10809)
  t676 = extract<47:40>(v10809)
  t677 = extract<39:32>(v10809)
  t678 = extract<31:24>(v10809)
  t679 = extract<23:16>(v10809)
  t680 = extract<15:8>(v10809)
  t681 = extract<63:56>(v10807)
  t682 = extract<55:48>(v10807)
  t683 = extract<47:40>(v10807)
  t684 = extract<39:32>(v10807)
  t685 = extract<31:24>(v10807)
  t686 = extract<23:16>(v10807)
  t687 = extract<15:8>(v10807)
  t688 = ((v10875 == 1) ? 0x1 : 0x0)
  t689 = extract<63:56>(v10937)
  t690 = extract<55:48>(v10937)
  t691 = extract<47:40>(v10937)
  t692 = extract<39:32>(v10937)
  t693 = extract<31:24>(v10937)
  t694 = extract<23:16>(v10937)
  t695 = extract<15:8>(v10937)
  t696 = extract<63:56>(v11012)
  t697 = extract<55:48>(v11012)
  t698 = extract<47:40>(v11012)
  t699 = extract<39:32>(v11012)
  t700 = extract<31:24>(v11012)
  t701 = extract<23:16>(v11012)
  t702 = extract<15:8>(v11012)
  t703 = extract<63:56>(v10990)
  t704 = extract<55:48>(v10990)
  t705 = extract<47:40>(v10990)
  t706 = extract<39:32>(v10990)
  t707 = extract<31:24>(v10990)
  t708 = extract<23:16>(v10990)
  t709 = extract<15:8>(v10990)
  t710 = extract<63:56>(v10992)
  t711 = extract<55:48>(v10992)
  t712 = extract<47:40>(v10992)
  t713 = extract<39:32>(v10992)
  t714 = extract<31:24>(v10992)
  t715 = extract<23:16>(v10992)
  t716 = extract<15:8>(v10992)
  t717 = extract<63:56>(v10994)
  t718 = extract<55:48>(v10994)
  t719 = extract<47:40>(v10994)
  t720 = extract<39:32>(v10994)
  t721 = extract<31:24>(v10994)
  t722 = extract<23:16>(v10994)
  t723 = extract<15:8>(v10994)
  t724 = extract<63:56>(v10996)
  t725 = extract<55:48>(v10996)
  t726 = extract<47:40>(v10996)
  t727 = extract<39:32>(v10996)
  t728 = extract<31:24>(v10996)
  t729 = extract<23:16>(v10996)
  t730 = extract<15:8>(v10996)
  t731 = extract<63:56>(v10931)
  t732 = extract<55:48>(v10931)
  t733 = extract<47:40>(v10931)
  t734 = extract<39:32>(v10931)
  t735 = extract<31:24>(v10931)
  t736 = extract<23:16>(v10931)
  t737 = extract<15:8>(v10931)
  t738 = extract<63:56>(v10962)
  t739 = extract<55:48>(v10962)
  t740 = extract<47:40>(v10962)
  t741 = extract<39:32>(v10962)
  t742 = extract<31:24>(v10962)
  t743 = extract<23:16>(v10962)
  t744 = extract<15:8>(v10962)
  t745 = extract<63:56>(v10966)
  t746 = extract<55:48>(v10966)
  t747 = extract<47:40>(v10966)
  t748 = extract<39:32>(v10966)
  t749 = extract<31:24>(v10966)
  t750 = extract<23:16>(v10966)
  t751 = extract<15:8>(v10966)
  t752 = extract<63:56>(v10970)
  t753 = extract<55:48>(v10970)
  t754 = extract<47:40>(v10970)
  t755 = extract<39:32>(v10970)
  t756 = extract<31:24>(v10970)
  t757 = extract<23:16>(v10970)
  t758 = extract<15:8>(v10970)
  t759 = extract<63:56>(v11204)
  t760 = extract<55:48>(v11204)
  t761 = extract<47:40>(v11204)
  t762 = extract<39:32>(v11204)
  t763 = extract<31:24>(v11204)
  t764 = extract<23:16>(v11204)
  t765 = extract<15:8>(v11204)
  t766 = extract<63:56>(v11212)
  t767 = extract<55:48>(v11212)
  t768 = extract<47:40>(v11212)
  t769 = extract<39:32>(v11212)
  t770 = extract<31:24>(v11212)
  t771 = extract<23:16>(v11212)
  t772 = extract<15:8>(v11212)
  t773 = extract<63:56>(v11244)
  t774 = extract<55:48>(v11244)
  t775 = extract<47:40>(v11244)
  t776 = extract<39:32>(v11244)
  t777 = extract<31:24>(v11244)
  t778 = extract<23:16>(v11244)
  t779 = extract<15:8>(v11244)
  t780 = extract<63:56>(v11242)
  t781 = extract<55:48>(v11242)
  t782 = extract<47:40>(v11242)
  t783 = extract<39:32>(v11242)
  t784 = extract<31:24>(v11242)
  t785 = extract<23:16>(v11242)
  t786 = extract<15:8>(v11242)
  t787 = extract<7:0>(v11390)
  t788 = (0x2 * extract<7:0>(v11390))
  t789 = (0x3 * extract<7:0>(v11390))
  t790 = (0x4 * extract<7:0>(v11390))
  t791 = (0x5 * extract<7:0>(v11390))
  t792 = (0x6 * extract<7:0>(v11390))
  t793 = (0x7 * extract<7:0>(v11390))
  t794 = (0x8 * extract<7:0>(v11390))
  t795 = (0x9 * extract<7:0>(v11390))
  t796 = (0xa * extract<7:0>(v11390))
  t797 = (0xb * extract<7:0>(v11390))
  t798 = (0xc * extract<7:0>(v11390))
  t799 = (0xd * extract<7:0>(v11390))
  t800 = (0xe * extract<7:0>(v11390))
  t801 = (0xf * extract<7:0>(v11390))
  t802 = (0x10 * extract<7:0>(v11390))
  t803 = (0x11 * extract<7:0>(v11390))
  t804 = (0x12 * extract<7:0>(v11390))
  t805 = (0x13 * extract<7:0>(v11390))
  t806 = (0x14 * extract<7:0>(v11390))
  t807 = (0x15 * extract<7:0>(v11390))
  t808 = (0x16 * extract<7:0>(v11390))
  t809 = (0x17 * extract<7:0>(v11390))
  t810 = (0x18 * extract<7:0>(v11390))
  t811 = (0x19 * extract<7:0>(v11390))
  t812 = (0x1a * extract<7:0>(v11390))
  t813 = (0x1b * extract<7:0>(v11390))
  t814 = (0x1c * extract<7:0>(v11390))
  t815 = (0x1d * extract<7:0>(v11390))
  t816 = (0x1e * extract<7:0>(v11390))
  t817 = (0x1f * extract<7:0>(v11390))
  t818 = (0x20 * extract<7:0>(v11390))
  t819 = (0x21 * extract<7:0>(v11390))
  t820 = (0x22 * extract<7:0>(v11390))
  t821 = (0x23 * extract<7:0>(v11390))
  t822 = (0x24 * extract<7:0>(v11390))
  t823 = (0x25 * extract<7:0>(v11390))
  t824 = (0x26 * extract<7:0>(v11390))
  t825 = (0x27 * extract<7:0>(v11390))
  t826 = (0x28 * extract<7:0>(v11390))
  t827 = (0x29 * extract<7:0>(v11390))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427d900c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14116b1c5: mov rbp, rsp
    rbp = v2809;

    // 0x14116b1cf: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x14116b20b: mov r11, rdx
    r11 = v2878;

    // 0x14116b21b: setb sil
    rsi = t1;

    // 0x14116b235: mov r9, rdx
    r9 = v2915;

    // 0x14116b238: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14116b25b: mov rax, rdx
    rax = v2919;

    // 0x14116b25e: sub rax, r15
    rax = t2;

    // 0x14116b26e: add rcx, rax
    rcx = t3;

    // 0x14116b27b: add rdi, rcx
    rdi = t4;

    // 0x14116b28f: mov ecx, esi
    rcx = t5;

    // 0x14116b291: or cl, r9b
    rcx = t6;

    // 0x14116b294: mov rsi, rdx
    rsi = v2919;

    // 0x14116b297: mov r8, rdx
    r8 = v2919;

    // 0x14116b2a1: neg rsi
    rsi = t7;

    // 0x14116b2ab: sub rsi, rbx
    rsi = t8;

    // 0x14116b2bb: add rdx, rsi
    rdx = t9;

    // 0x14116b2c1: imul rdx, rcx
    rdx = v3061;

    // 0x14116b2d2: add rdi, rsi
    rdi = t10;

    // 0x14116b2d5: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14116b2eb: imul rcx, rsi
    rcx = t11;

    // 0x14116b2ef: add rdi, rcx
    rdi = t12;

    // 0x14116b2f2: sub rdi, rdx
    rdi = t13;

    // 0x14116b2ff: add rsi, rdi
    rsi = t14;

    // 0x14116b302: add rbx, r8
    rbx = t15;

    // 0x14116b305: add rbx, rdx
    rbx = t16;

    // 0x14116b30c: add rbx, rsi
    rbx = v3152;

    // 0x14116b31c: add rsi, rax
    rsi = t17;

    // 0x14116b329: add rdx, rsi
    rdx = t18;

    // 0x14116b339: add rsi, rax
    rsi = t19;

    // 0x14116b33c: mov rdi, r11
    rdi = v2880;

    // 0x14116b343: imul rdx, r11
    rdx = v3191;

    // 0x14116b347: sub rsi, rdx
    rsi = t20;

    // 0x14116b354: add rax, rsi
    rax = t21;

    // 0x14116b357: sub rcx, r15
    rcx = t22;

    // 0x14116b35a: mov rsi, r10
    rsi = v2938;

    // 0x14116b372: add r11, rcx
    r11 = t23;

    // 0x14116b375: sub r11, rdx
    r11 = t24;

    // 0x14116b378: lea rcx, [rdx + r15]
    rcx = t25;

    // 0x14116b37c: imul rax, r9
    rax = v3243;

    // 0x14116b380: add rcx, rax
    rcx = t26;

    // 0x14116b387: sub r11, rax
    r11 = t27;

    // 0x14116b394: add rax, r11
    rax = t28;

    // 0x14116b39b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14116b3d3: imul rdx, rdi
    rdx = v3384;

    // 0x14116b3eb: imul r8, r9
    r8 = v3423;

    // 0x14116b40c: mov rsi, r14
    rsi = v2831;

    // 0x14116b426: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14116b445: imul rdx, r9
    rdx = v3495;

    // 0x14116b453: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2755;

    // 0x14116b46c: mov r11, r14
    r11 = v3557;

    // 0x14116b476: mov rdx, r11
    rdx = v3581;

    // 0x14116b483: mov r15, r11
    r15 = v3581;

    // 0x14116b490: xor r15, r11
    r15 = v3581;

    // 0x14116b49d: mov r13, r14
    r13 = v3557;

    // 0x14116b4a7: mov rdx, r13
    rdx = v3649;

    // 0x14116b4ae: mov rdi, r13
    rdi = v3649;

    // 0x14116b4c9: mov r11, r14
    r11 = v3557;

    // 0x14116b4d3: mov rsi, r11
    rsi = v3697;

    // 0x14116b4da: mov rdx, r11
    rdx = v3697;

    // 0x14116b4e7: xor rdi, r13
    rdi = v3649;

    // 0x14116b4f9: mov r11, qword ptr [rbp - 0x40]
    r11 = v2971;

    // 0x14116b501: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3336;

    // 0x14116b56b: mov r12, r14
    r12 = v3557;

    // 0x14116b575: mov rdx, r12
    rdx = v3916;

    // 0x14116b57c: mov rdi, r12
    rdi = v3916;

    // 0x14116b589: xor rdi, r12
    rdi = v3916;

    // 0x14116b5c0: mov rdx, r14
    rdx = v4012;

    // 0x14116b5c7: mov rdi, r14
    rdi = v4012;

    // 0x14116b5d1: shr rdi, cl
    rdi = v4029;

    // 0x14116b5fc: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x14116b603: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x14116b60d: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x14116b618: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x14116b62b: mov rsi, qword ptr [rcx + 0x88]
    rsi = v2058;

    // 0x14116b636: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x14116b644: mov r9, qword ptr [rcx + 0xf0]
    r9 = v2406;

    // 0x14116b64b: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v2053;

    // 0x14116b675: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x14116b69f: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x14116b6ad: mov rsi, qword ptr [rcx + 0x198]
    rsi = v2729;

    // 0x14116b6bb: mov rcx, qword ptr [rcx + 0x1a0]
    rcx = v2742;

    // 0x14116b6d0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3261;

    // 0x14116b6ea: mov r12, rdx
    r12 = v4335;

    // 0x14116b6f7: mov r15, r9
    r15 = v4186;

    // 0x14116b6fa: xor r15, r10
    r15 = v4339;

    // 0x14116b701: mov rdx, r15
    rdx = v4350;

    // 0x14116b708: mov r14, r15
    r14 = v4350;

    // 0x14116b734: mov rdi, r9
    rdi = v4186;

    // 0x14116b737: xor rdi, rsi
    rdi = v4398;

    // 0x14116b73e: mov rdx, rdi
    rdx = v4409;

    // 0x14116b745: mov r8, rdi
    r8 = v4409;

    // 0x14116b759: xor r8, rdi
    r8 = v4409;

    // 0x14116b78a: mov rdi, r9
    rdi = v4186;

    // 0x14116b78d: xor rdi, rsi
    rdi = v4500;

    // 0x14116b794: mov rdx, rdi
    rdx = v4522;

    // 0x14116b79b: mov rbx, rdi
    rbx = v4522;

    // 0x14116b7a8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3307;

    // 0x14116b7ac: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3771;

    // 0x14116b7c8: mov rdi, r9
    rdi = v4186;

    // 0x14116b7cb: xor rdi, rsi
    rdi = v4579;

    // 0x14116b7d2: mov rdx, rdi
    rdx = v4590;

    // 0x14116b7d9: mov r9, rdi
    r9 = v4590;

    // 0x14116b7f3: xor r9, rdi
    r9 = v4590;

    // 0x14116b827: mov r10, r14
    r10 = v4559;

    // 0x14116b82a: xor r10, r8
    r10 = v4693;

    // 0x14116b831: mov rdx, r10
    rdx = v4704;

    // 0x14116b838: mov r15, qword ptr [rbp - 0x98]
    r15 = v2831;

    // 0x14116b846: mov rdi, r10
    rdi = v4704;

    // 0x14116b867: mov rbx, r14
    rbx = v4559;

    // 0x14116b86a: xor rbx, r9
    rbx = v4774;

    // 0x14116b871: mov rdx, rbx
    rdx = v4785;

    // 0x14116b878: mov rsi, rbx
    rsi = v4785;

    // 0x14116b8a0: mov r9, r14
    r9 = v4559;

    // 0x14116b8a3: xor r9, r8
    r9 = v4847;

    // 0x14116b8aa: mov rdx, r9
    rdx = v4858;

    // 0x14116b8b1: mov r10, r9
    r10 = v4858;

    // 0x14116b8cb: xor r10, r9
    r10 = v4858;

    // 0x14116b8e2: mov r11, qword ptr [rbp - 0x30]
    r11 = v3850;

    // 0x14116b8ea: mov rdi, r15
    rdi = v4717;

    // 0x14116b8f8: mov r12, r15
    r12 = v4717;

    // 0x14116b8fb: mov r15, qword ptr [rbp - 0x18]
    r15 = v2880;

    // 0x14116b910: sub rdi, r11
    rdi = v4972;

    // 0x14116b913: imul rdi, r8
    rdi = v4974;

    // 0x14116b92b: mov r9, r14
    r9 = v4559;

    // 0x14116b92e: xor r9, r8
    r9 = v4995;

    // 0x14116b935: mov rdx, r9
    rdx = v5017;

    // 0x14116b93c: mov r10, r9
    r10 = v5017;

    // 0x14116b950: mov r8, r15
    r8 = v4952;

    // 0x14116b974: mov r10, rdx
    r10 = v5093;

    // 0x14116b985: mov r9, r14
    r9 = v4559;

    // 0x14116b988: xor r9, r8
    r9 = v5113;

    // 0x14116b98f: mov rdx, r9
    rdx = v5124;

    // 0x14116b996: mov rbx, r9
    rbx = v5124;

    // 0x14116b9b4: add rdi, r11
    rdi = v4982;

    // 0x14116b9b7: mov rax, rbx
    rax = v5168;

    // 0x14116b9ce: add r13, rdi
    r13 = v5186;

    // 0x14116b9db: mov r10, qword ptr [rbp - 0x48]
    r10 = v3092;

    // 0x14116b9df: mov r8, r10
    r8 = v5228;

    // 0x14116b9e2: xor r8, rsi
    r8 = t29;

    // 0x14116b9e5: imul r8, rsi
    r8 = t30;

    // 0x14116b9e9: mov rdx, r8
    rdx = v5239;

    // 0x14116b9ec: shr rdx, 0x3c
    rdx = t31;

    // 0x14116b9f7: mov rdi, r8
    rdi = v5239;

    // 0x14116b9fc: shr rdi, cl
    rdi = t32;

    // 0x14116b9ff: mov ecx, edx
    rcx = t33;

    // 0x14116ba01: shr rdi, cl
    rdi = t34;

    // 0x14116ba04: xor rdi, r8
    rdi = t35;

    // 0x14116ba07: imul rdi, rsi
    rdi = t36;

    // 0x14116ba15: mov r8, r10
    r8 = v5228;

    // 0x14116ba18: mov r9, r10
    r9 = v5228;

    // 0x14116ba1b: xor r8, rsi
    r8 = t37;

    // 0x14116ba1e: imul r8, rsi
    r8 = t38;

    // 0x14116ba22: mov rdx, r8
    rdx = v5314;

    // 0x14116ba25: shr rdx, 0x3c
    rdx = t39;

    // 0x14116ba29: mov r10, r8
    r10 = v5314;

    // 0x14116ba2e: shr r10, cl
    r10 = t40;

    // 0x14116ba31: mov ecx, edx
    rcx = t41;

    // 0x14116ba33: shr r10, cl
    r10 = t42;

    // 0x14116ba36: xor r10, r8
    r10 = t43;

    // 0x14116ba39: imul r10, rsi
    r10 = t44;

    // 0x14116ba3d: xor r10, rdi
    r10 = t45;

    // 0x14116ba4a: xor r8, r10
    r8 = t46;

    // 0x14116ba57: mov r10, r9
    r10 = v5305;

    // 0x14116ba5a: xor r10, rsi
    r10 = t47;

    // 0x14116ba5d: imul r10, rsi
    r10 = t48;

    // 0x14116ba61: mov rdx, r10
    rdx = v5386;

    // 0x14116ba64: shr rdx, 0x3c
    rdx = t49;

    // 0x14116ba68: mov r11, r10
    r11 = v5386;

    // 0x14116ba6d: shr r11, cl
    r11 = t50;

    // 0x14116ba70: mov ecx, edx
    rcx = t51;

    // 0x14116ba72: shr r11, cl
    r11 = t52;

    // 0x14116ba75: xor r11, r10
    r11 = t53;

    // 0x14116ba78: imul r11, rsi
    r11 = t54;

    // 0x14116ba7c: xor r11, rdi
    r11 = t55;

    // 0x14116ba89: xor rcx, r11
    rcx = t56;

    // 0x14116ba8f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2917;

    // 0x14116baaa: imul r10, rdx
    r10 = v5460;

    // 0x14116baae: mov r14, r10
    r14 = v5481;

    // 0x14116bab1: or rcx, r8
    rcx = t57;

    // 0x14116bab4: sete bl
    rbx = t58;

    // 0x14116bac1: mov r10, r9
    r10 = v5305;

    // 0x14116bac4: xor r10, r8
    r10 = t59;

    // 0x14116bac7: imul r10, r8
    r10 = t60;

    // 0x14116bacb: mov rdx, r10
    rdx = v5507;

    // 0x14116bace: shr rdx, 0x3c
    rdx = t61;

    // 0x14116bad2: mov r11, r10
    r11 = v5507;

    // 0x14116bad7: shr r11, cl
    r11 = t62;

    // 0x14116bada: mov ecx, edx
    rcx = t63;

    // 0x14116badc: shr r11, cl
    r11 = t64;

    // 0x14116badf: and bl, sil
    rbx = t65;

    // 0x14116bae2: xor r11, r10
    r11 = t66;

    // 0x14116bae5: imul r11, r8
    r11 = t67;

    // 0x14116bae9: xor r11, rdi
    r11 = t68;

    // 0x14116bafb: sete dl
    rdx = t69;

    // 0x14116bafe: mov rsi, rdx
    rsi = v5583;

    // 0x14116bb0b: mov r10, r9
    r10 = v5305;

    // 0x14116bb0e: xor r10, r8
    r10 = t70;

    // 0x14116bb11: imul r10, r8
    r10 = t71;

    // 0x14116bb15: mov rdx, r10
    rdx = v5598;

    // 0x14116bb18: shr rdx, 0x3c
    rdx = t72;

    // 0x14116bb1c: mov r11, r10
    r11 = v5598;

    // 0x14116bb21: shr r11, cl
    r11 = t73;

    // 0x14116bb24: mov ecx, edx
    rcx = t74;

    // 0x14116bb26: shr r11, cl
    r11 = t75;

    // 0x14116bb29: movzx eax, bl
    rax = t76;

    // 0x14116bb2c: and esi, eax
    rsi = t77;

    // 0x14116bb32: xor r11, r10
    r11 = t78;

    // 0x14116bb35: imul r11, r8
    r11 = t79;

    // 0x14116bb39: xor r11, rdi
    r11 = t80;

    // 0x14116bb43: mov rax, r11
    rax = v5666;

    // 0x14116bb46: sub rax, r13
    rax = t81;

    // 0x14116bb49: sub rax, r14
    rax = t82;

    // 0x14116bb4c: mov rdi, r14
    rdi = v5485;

    // 0x14116bb5d: add r9, rax
    r9 = t83;

    // 0x14116bb6a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4201;

    // 0x14116bb71: mov r11, r15
    r11 = v5727;

    // 0x14116bb74: xor r11, r10
    r11 = v5725;

    // 0x14116bb7b: mov rdx, r11
    rdx = v5738;

    // 0x14116bb82: mov rsi, r12
    rsi = v4950;

    // 0x14116bb8b: mov r8, r11
    r8 = v5738;

    // 0x14116bba5: mov r14, r15
    r14 = v5727;

    // 0x14116bba8: xor r14, rbx
    r14 = v5797;

    // 0x14116bbaf: mov rdx, r14
    rdx = v5808;

    // 0x14116bbb6: mov r11, r14
    r11 = v5808;

    // 0x14116bbdb: mov rbx, r15
    rbx = v5727;

    // 0x14116bbde: xor rbx, r10
    rbx = v5863;

    // 0x14116bbe5: mov rdx, rbx
    rdx = v5874;

    // 0x14116bbec: mov r14, rbx
    r14 = v5874;

    // 0x14116bc1d: imul r9, qword ptr [rbp - 0x10]
    r9 = t84;

    // 0x14116bc24: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2938;

    // 0x14116bc2b: lea r10, [rdi + r9]
    r10 = t85;

    // 0x14116bc2f: add r10, r13
    r10 = t86;

    // 0x14116bc3c: sub r11, r10
    r11 = t87;

    // 0x14116bc5a: mov rdi, r15
    rdi = v5727;

    // 0x14116bc5d: xor r15, r14
    r15 = v6004;

    // 0x14116bc64: mov rdx, r15
    rdx = v6015;

    // 0x14116bc6b: mov r12, r15
    r12 = v6015;

    // 0x14116bc97: mov rsi, rdx
    rsi = v6090;

    // 0x14116bca4: xor rdi, r14
    rdi = v6094;

    // 0x14116bcab: mov rdx, rdi
    rdx = v6103;

    // 0x14116bcb2: mov r12, rdi
    r12 = v6103;

    // 0x14116bcd5: mov rax, r12
    rax = v6156;

    // 0x14116bcdf: sub rax, r9
    rax = t88;

    // 0x14116bce2: sub rax, r11
    rax = v6192;

    // 0x14116bcef: add rcx, rax
    rcx = t89;

    // 0x14116bcf2: add r10, qword ptr [rbp - 0xb8]
    r10 = t90;

    // 0x14116bcf9: add r10, r11
    r10 = v6218;

    // 0x14116bd06: add rax, r10
    rax = t91;

    // 0x14116bd0d: mov r8, rsi
    r8 = v6138;

    // 0x14116bd14: add rax, rcx
    rax = v6236;

    // 0x14116bd25: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4121;

    // 0x14116bd2c: imul rax, rdx
    rax = t92;

    // 0x14116bd3a: imul rcx, rdx
    rcx = t93;

    // 0x14116bd3e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4385;

    // 0x14116bd45: sub rdx, rdi
    rdx = v6282;

    // 0x14116bd4b: mov r9b, byte ptr [rbp - 2]
    r9 = t94;

    // 0x14116bd58: or rsi, qword ptr [rbp - 0x30]
    rsi = v5093;

    // 0x14116bd64: add rdi, rsi
    rdi = v6342;

    // 0x14116bd67: mov r13, qword ptr [rbp - 0x38]
    r13 = v4559;

    // 0x14116bd6b: sub r13, rdi
    r13 = v6354;

    // 0x14116bd73: add rsi, r13
    rsi = v6364;

    // 0x14116bd76: sub rdx, rsi
    rdx = v6296;

    // 0x14116bd79: sub rax, rdi
    rax = v6284;

    // 0x14116bd7c: sub rax, r13
    rax = v6384;

    // 0x14116bd7f: sub rcx, rdi
    rcx = v6290;

    // 0x14116bd82: sub rcx, r13
    rcx = v6400;

    // 0x14116bd85: add r13, rdi
    r13 = v6346;

    // 0x14116bd88: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5637;

    // 0x14116bd8c: imul rdx, rdi
    rdx = t95;

    // 0x14116bd90: sub rax, rdx
    rax = t96;

    // 0x14116bd93: sub rcx, rdx
    rcx = t97;

    // 0x14116bd96: add r13, rdx
    r13 = v6426;

    // 0x14116bd9e: sub rcx, rax
    rcx = v6438;

    // 0x14116bda1: add r13, rax
    r13 = v6446;

    // 0x14116bda8: add r13, rcx
    r13 = v6466;

    // 0x14116bdb5: mov r8, qword ptr [rbp - 0x98]
    r8 = v2831;

    // 0x14116bdbf: mov rax, qword ptr [rbp - 0x88]
    rax = v3024;

    // 0x14116bdc6: sub rax, rsi
    rax = t98;

    // 0x14116bdd3: add r11, rax
    r11 = t99;

    // 0x14116bdd6: mov al, byte ptr [rbp - 1]
    rax = t100;

    // 0x14116bdd9: or al, r9b
    rax = t101;

    // 0x14116bde4: or r9, rdi
    r9 = v6424;

    // 0x14116bde7: mov rax, qword ptr [rbp - 0x60]
    rax = v4134;

    // 0x14116bdeb: add rax, r11
    rax = t102;

    // 0x14116bdee: imul r9, rax
    r9 = t103;

    // 0x14116bdf2: mov r14, qword ptr [rbp - 0x50]
    r14 = v4309;

    // 0x14116bdf6: mov rax, r14
    rax = v6556;

    // 0x14116be09: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4322;

    // 0x14116be10: mov rdx, r12
    rdx = v6577;

    // 0x14116be13: sub rdx, r14
    rdx = v6579;

    // 0x14116be29: mov rcx, r14
    rcx = v6556;

    // 0x14116be46: or r12, rdx
    r12 = v6589;

    // 0x14116be53: mov rdi, r12
    rdi = v6680;

    // 0x14116be63: mov rax, rdi
    rax = v6691;

    // 0x14116be69: mov r14, rdx
    r14 = v6703;

    // 0x14116be73: mov rbx, rdi
    rbx = v6709;

    // 0x14116be7a: mov rdx, rdi
    rdx = v6709;

    // 0x14116be81: add rdx, rax
    rdx = v6702;

    // 0x14116be8c: mov r8, rbx
    r8 = v6739;

    // 0x14116bea1: mov r10, r12
    r10 = v6769;

    // 0x14116bea8: mov rcx, r12
    rcx = v6769;

    // 0x14116beaf: add rcx, rdx
    rcx = v6731;

    // 0x14116beb9: add rdi, r15
    rdi = v6765;

    // 0x14116bec0: add r12, rdi
    r12 = v6814;

    // 0x14116bece: mov rax, r8
    rax = v6751;

    // 0x14116bed1: sbb rax, r14
    rax = v6854;

    // 0x14116beda: mov rcx, r10
    rcx = v6839;

    // 0x14116bedd: sbb rcx, r8
    rcx = v6874;

    // 0x14116beea: or rax, r10
    rax = v6839;

    // 0x14116befd: imul rcx, qword ptr [rbp - 0x60]
    rcx = t104;

    // 0x14116bf02: sub r11, r9
    r11 = t105;

    // 0x14116bf05: add rax, r11
    rax = v6923;

    // 0x14116bf08: add rcx, r11
    rcx = t106;

    // 0x14116bf0b: add rsi, qword ptr [rbp - 0x90]
    rsi = t107;

    // 0x14116bf12: add rsi, r9
    rsi = t108;

    // 0x14116bf15: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5978;

    // 0x14116bf1d: sub rcx, rax
    rcx = v6939;

    // 0x14116bf20: add rsi, rax
    rsi = v6955;

    // 0x14116bf2d: add rdi, rsi
    rdi = t109;

    // 0x14116bf30: mov rax, qword ptr [rbp - 0x20]
    rax = v6138;

    // 0x14116bf38: add rdi, rcx
    rdi = v6987;

    // 0x14116bf42: mov rsi, rax
    rsi = v6995;

    // 0x14116bf45: mov rdi, rax
    rdi = v6995;

    // 0x14116bf48: or rsi, rdx
    rsi = v6963;

    // 0x14116bf55: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3092;

    // 0x14116bf59: imul rax, rcx
    rax = t110;

    // 0x14116bf68: add rax, rcx
    rax = v7033;

    // 0x14116bf79: mov rax, qword ptr [rbp - 0x70]
    rax = v4160;

    // 0x14116bf7d: imul rcx, rax
    rcx = t111;

    // 0x14116bf85: add rcx, rax
    rcx = v7075;

    // 0x14116bf8c: mov rax, qword ptr [rbp - 0xf8]
    rax = v4173;

    // 0x14116bf93: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4309;

    // 0x14116bf97: sub rcx, rax
    rcx = t112;

    // 0x14116bfa8: imul r15, rax
    r15 = t113;

    // 0x14116bfac: add rax, rcx
    rax = v7104;

    // 0x14116bfaf: sub r15, rcx
    r15 = v7122;

    // 0x14116bfb6: add r15, rax
    r15 = v7126;

    // 0x14116bfc3: mov rax, qword ptr [rbp - 0x100]
    rax = v4292;

    // 0x14116bfce: mov r11, rcx
    r11 = v7158;

    // 0x14116bfe3: mov r9, qword ptr [rbp - 0x40]
    r9 = v4186;

    // 0x14116bfe7: add r9, rcx
    r9 = v7166;

    // 0x14116bffb: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4487;

    // 0x14116c004: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4954;

    // 0x14116c00c: or rdi, qword ptr [rbp - 0x108]
    rdi = v7230;

    // 0x14116c017: or rdi, qword ptr [rbp - 0x110]
    rdi = v7244;

    // 0x14116c01e: or rdi, rcx
    rdi = v7251;

    // 0x14116c021: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4559;

    // 0x14116c025: mov rsi, rcx
    rsi = v7265;

    // 0x14116c041: mov rdx, rsi
    rdx = v7282;

    // 0x14116c048: add rdx, rax
    rdx = v7276;

    // 0x14116c04b: mov rax, rcx
    rax = v7265;

    // 0x14116c062: mov rcx, r8
    rcx = v7314;

    // 0x14116c069: add rcx, rdx
    rcx = v7295;

    // 0x14116c06c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5093;

    // 0x14116c070: or rdx, qword ptr [rbp - 0x10]
    rdx = v5637;

    // 0x14116c078: or rdi, rdx
    rdi = t114;

    // 0x14116c07b: imul rdi, r9
    rdi = t115;

    // 0x14116c07f: add r11, rdi
    r11 = t116;

    // 0x14116c089: mov r10, rsi
    r10 = v7282;

    // 0x14116c094: add rsi, rax
    rsi = v7385;

    // 0x14116c09a: mov r11, r10
    r11 = v7414;

    // 0x14116c0a9: mov rax, r11
    rax = v7426;

    // 0x14116c0ac: sbb rax, rdx
    rax = v7441;

    // 0x14116c0b2: mov rbx, r8
    rbx = v7314;

    // 0x14116c0bd: add r8, rsi
    r8 = v7406;

    // 0x14116c0c9: mov rdx, rbx
    rdx = v7485;

    // 0x14116c0cc: sbb rdx, r11
    rdx = v7500;

    // 0x14116c0d6: mov rax, qword ptr [rbp - 0xa8]
    rax = v4385;

    // 0x14116c0dd: mov rcx, rax
    rcx = v7520;

    // 0x14116c0ee: mov r8, rsi
    r8 = v7538;

    // 0x14116c0fc: add r8, rdx
    r8 = v7551;

    // 0x14116c103: mov r9, rcx
    r9 = v7563;

    // 0x14116c10a: add r9, r8
    r9 = v7555;

    // 0x14116c10d: mov r14, r10
    r14 = v7512;

    // 0x14116c117: mov r8, rax
    r8 = v7593;

    // 0x14116c11a: mov r11, rdx
    r11 = v7594;

    // 0x14116c11d: mov rax, rcx
    rax = v7563;

    // 0x14116c128: add rcx, r8
    rcx = v7598;

    // 0x14116c12e: mov rdx, rax
    rdx = v7626;

    // 0x14116c13d: mov r8, rdx
    r8 = v7638;

    // 0x14116c140: sbb r8, r11
    r8 = v7653;

    // 0x14116c147: mov r8, rsi
    r8 = v7538;

    // 0x14116c152: add rsi, rcx
    rsi = v7618;

    // 0x14116c163: mov rax, r8
    rax = v7699;

    // 0x14116c166: sbb rax, rdx
    rax = v7714;

    // 0x14116c169: mov rax, qword ptr [rbp - 0x170]
    rax = v3538;

    // 0x14116c170: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3788;

    // 0x14116c177: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3815;

    // 0x14116c182: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x14116c189: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6261;

    // 0x14116c196: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7001;

    // 0x14116c1a2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7054;

    // 0x14116c1ab: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7085;

    // 0x14116c1c6: mov rax, rdx
    rax = v7819;

    // 0x14116c1d0: add rax, qword ptr [rbp - 0x50]
    rax = v7166;

    // 0x14116c1d4: sub rax, rdi
    rax = t117;

    // 0x14116c1d7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7183;

    // 0x14116c1db: sub rcx, rdi
    rcx = t118;

    // 0x14116c1de: mov r11, qword ptr [rbp - 0x28]
    r11 = v5978;

    // 0x14116c1e6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7366;

    // 0x14116c1ea: add rsi, rax
    rsi = v7876;

    // 0x14116c1ed: sub rcx, rax
    rcx = v7862;

    // 0x14116c1f0: mov r13, qword ptr [rbp - 0x20]
    r13 = v6138;

    // 0x14116c1f8: add rcx, rsi
    rcx = v7878;

    // 0x14116c20d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4188;

    // 0x14116c214: imul rax, rcx
    rax = t119;

    // 0x14116c218: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7024;

    // 0x14116c223: add rax, rcx
    rax = v7921;

    // 0x14116c22a: or r10, rbx
    r10 = v7485;

    // 0x14116c22d: mov cl, byte ptr [rbp - 1]
    rcx = t120;

    // 0x14116c23b: mov al, byte ptr [rbp - 2]
    rax = t121;

    // 0x14116c23e: or al, byte ptr [rbp - 3]
    rax = t122;

    // 0x14116c247: or rdi, r13
    rdi = v7986;

    // 0x14116c24a: mov rax, qword ptr [rbp - 0xa0]
    rax = v4201;

    // 0x14116c251: sub rax, r10
    rax = v8000;

    // 0x14116c258: add rax, r10
    rax = v7957;

    // 0x14116c267: or rdx, r8
    rdx = v7699;

    // 0x14116c26d: mov rax, qword ptr [rbp - 0x130]
    rax = v4214;

    // 0x14116c274: sub rax, rdx
    rax = v8054;

    // 0x14116c27b: add rax, rdx
    rax = v8047;

    // 0x14116c290: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4227;

    // 0x14116c297: imul rax, rcx
    rax = t123;

    // 0x14116c29f: add rax, rcx
    rax = v8089;

    // 0x14116c2bb: mov r8, qword ptr [rbp - 0x150]
    r8 = v4253;

    // 0x14116c2cf: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4240;

    // 0x14116c2ed: imul rdx, rdi
    rdx = v8151;

    // 0x14116c2f4: adc rsi, rcx
    rsi = v8137;

    // 0x14116c32b: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4266;

    // 0x14116c332: imul rax, rcx
    rax = t124;

    // 0x14116c336: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4559;

    // 0x14116c33a: sub rcx, rdx
    rcx = v8235;

    // 0x14116c33d: mov r8, qword ptr [rbp - 0x78]
    r8 = v6324;

    // 0x14116c345: add rdx, r8
    rdx = v8253;

    // 0x14116c348: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4147;

    // 0x14116c34f: sub rsi, rdx
    rsi = v8265;

    // 0x14116c352: mov rdi, rdx
    rdi = v8257;

    // 0x14116c355: imul rsi, qword ptr [rbp - 0x18]
    rsi = v8267;

    // 0x14116c35a: add r8, rsi
    r8 = v8277;

    // 0x14116c35d: sub rcx, r8
    rcx = t125;

    // 0x14116c360: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5637;

    // 0x14116c364: or rdx, r11
    rdx = v8297;

    // 0x14116c367: imul rcx, rdx
    rcx = t126;

    // 0x14116c36b: sub rax, rdi
    rax = v8237;

    // 0x14116c36e: sub rax, rsi
    rax = t127;

    // 0x14116c371: add rsi, rdi
    rsi = v8277;

    // 0x14116c374: sub rax, rcx
    rax = t128;

    // 0x14116c377: add rsi, rcx
    rsi = t129;

    // 0x14116c37e: add rsi, rax
    rsi = v8342;

    // 0x14116c393: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4279;

    // 0x14116c39a: mov rcx, rsi
    rcx = v8375;

    // 0x14116c3b8: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4108;

    // 0x14116c3bf: mov rax, rdx
    rax = v8432;

    // 0x14116c3c5: mov r8, rsi
    r8 = v8425;

    // 0x14116c3dc: mov r15, qword ptr [rbp - 0x118]
    r15 = v5168;

    // 0x14116c3e3: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5666;

    // 0x14116c3ea: sub r14, r15
    r14 = t130;

    // 0x14116c3f0: mov r13, qword ptr [rbp - 0x188]
    r13 = v3503;

    // 0x14116c3fa: mov r10, qword ptr [rbp - 0x128]
    r10 = v4756;

    // 0x14116c405: add r8, rcx
    r8 = v8444;

    // 0x14116c415: mov r9, qword ptr [rbp - 0x60]
    r9 = v7337;

    // 0x14116c419: imul rsi, r9
    rsi = t131;

    // 0x14116c41d: mov rdi, rdx
    rdi = v8486;

    // 0x14116c423: add r8, rsi
    r8 = t132;

    // 0x14116c426: sub rdi, rsi
    rdi = t133;

    // 0x14116c429: add rsi, rcx
    rsi = v8520;

    // 0x14116c42c: sub rax, rsi
    rax = t134;

    // 0x14116c42f: add rax, qword ptr [rbp - 0xd0]
    rax = t135;

    // 0x14116c440: lea rsi, [rdi + rcx]
    rsi = t136;

    // 0x14116c444: add rsi, 0x855c9
    rsi = t137;

    // 0x14116c44f: add r8, rsi
    r8 = v8534;

    // 0x14116c452: sub rax, rsi
    rax = v8566;

    // 0x14116c45f: add rsi, rax
    rsi = t138;

    // 0x14116c462: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6138;

    // 0x14116c46a: add rsi, r8
    rsi = v8590;

    // 0x14116c482: imul rax, r9
    rax = t139;

    // 0x14116c489: add rdx, rax
    rdx = t140;

    // 0x14116c4b0: add rax, r14
    rax = t141;

    // 0x14116c4b3: mov r14, qword ptr [rbp - 0x10]
    r14 = v5637;

    // 0x14116c4b7: imul rax, r14
    rax = t142;

    // 0x14116c4c8: add rcx, rax
    rcx = t143;

    // 0x14116c4f9: add rcx, rsi
    rcx = v8752;

    // 0x14116c4fc: imul rcx, qword ptr [rbp - 0x68]
    rcx = v8754;

    // 0x14116c517: sub rsi, rdi
    rsi = v8766;

    // 0x14116c527: imul r8, qword ptr [rbp - 0x18]
    r8 = v8792;

    // 0x14116c532: imul rdx, r14
    rdx = t144;

    // 0x14116c536: sub rsi, rdx
    rsi = t145;

    // 0x14116c543: add r9, rsi
    r9 = t146;

    // 0x14116c54a: sub rsi, r9
    rsi = v8824;

    // 0x14116c557: add r10, rsi
    r10 = t147;

    // 0x14116c55e: add rax, r13
    rax = v8484;

    // 0x14116c564: add rax, rdi
    rax = v8876;

    // 0x14116c56a: add rax, rdx
    rax = t148;

    // 0x14116c56d: add rax, r9
    rax = v8900;

    // 0x14116c570: add rax, r10
    rax = v8908;

    // 0x14116c57d: add rcx, rax
    rcx = t149;

    // 0x14116c580: add rcx, qword ptr [rbp - 0x58]
    rcx = t150;

    // 0x14116c58b: pop rbp
    rbp = v2057;

    // 0x14043b1ad: mov rsp, r12
    rsp = v7741;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6478;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7767;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7780;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7793;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7146;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7900;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7933;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8014;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8068;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8099;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8354;

    // 0x14038d2f8: pop rax
    rax = v9000;

    // 0x14038d313: pop rax
    rax = v9268;

    // 0x14038d3d5: pop rbx
    rbx = v9018;

    // 0x14038d3d6: pop rax
    rax = v9315;

    // 0x14017b895: mov rax, qword ptr [r12 + 0xb8]
    rax = v9377;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9693;

    // 0x14038efcd: mov rsp, r12
    rsp = v9660;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t151;
    zmm0 = t152;
    zmm0 = t153;
    zmm0 = t154;
    zmm0 = t155;
    zmm0 = t156;
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;

    // 0x14038f004: mov r12, rsp
    r12 = v9733;

    // 0x141407120: mov rbp, rsp
    rbp = v10727;

    // 0x141407127: mov r8, qword ptr [r12]
    r8 = v8968;

    // 0x14140712f: mov r10, qword ptr [r12 + 0x28]
    r10 = v8974;

    // 0x141407134: mov rcx, qword ptr [r12 + 0x48]
    rcx = v8980;

    // 0x14140713d: mov rax, qword ptr [r12 + 0x80]
    rax = v8988;

    // 0x141407159: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v8998;

    // 0x141407165: mov r14, qword ptr [r12 + 0x148]
    r14 = v9390;

    // 0x14140716d: mov r13, qword ptr [r12 + 0x150]
    r13 = v9020;

    // 0x141407175: mov r11, qword ptr [r12 + 0x168]
    r11 = v9024;

    // 0x141407195: lea rax, [r10 + 0x20]
    rax = t161;

    // 0x1414071a0: cmove rax, rcx
    rax = t162;

    // 0x1414071b2: sete dl
    rdx = t163;

    // 0x1414071bc: or bl, dl
    rbx = t164;

    // 0x1414071c8: xor r8, r15
    r8 = t165;

    // 0x1414071cd: cmovne r15, rcx
    r15 = t166;

    // 0x1414071df: cmovne rcx, rax
    rcx = t167;

    // 0x1414071f2: cmovne rax, rdx
    rax = t168;

    // 0x1414071fd: cmovne rcx, rdx
    rcx = t169;

    // 0x141407201: mov rdi, r10
    rdi = v10762;

    // 0x141407204: cmove r14, r10
    r14 = t170;

    // 0x14140720b: cmove r13, r8
    r13 = t171;

    // 0x141407212: cmovne r10, r11
    r10 = t172;

    // 0x141407220: mov rcx, rax
    rcx = v10964;

    // 0x141407228: cmovne r8, rdi
    r8 = t173;

    // 0x14140722c: cmovne rdx, qword ptr [rbp - 0x20]
    rdx = t174;

    // 0x141407231: cmovne r11, qword ptr [rbp - 0x28]
    r11 = t175;

    // 0x141407236: cmovne rcx, qword ptr [rbp - 0x30]
    rcx = t176;

    // 0x141407241: cmovne rax, qword ptr [rbp - 0x18]
    rax = t177;

    // 0x141407250: cmovne rbx, rdi
    rbx = t178;

    // 0x1414072a8: mov rax, qword ptr [rbp - 0x10]
    rax = v10937;

    // 0x1414072b0: pop rbp
    rbp = v9010;

    // 0x14040cf83: mov rsp, r12
    rsp = v10708;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v11012;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10990;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10992;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10994;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10996;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10931;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9002;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v9004;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9010;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10962;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v10966;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10970;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11198;

    // 0x14014ff7b: mov rax, rcx
    rax = v11192;

    // 0x14014ff88: mov r10, rsi
    r10 = v11326;

    // 0x14014ff8b: imul r10, r8
    r10 = t179;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11334;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t180;

    // 0x14014ff96: mov rcx, r10
    rcx = v11334;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t181;

    // 0x14014ff9d: shr rbx, cl
    rbx = t182;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11248;

    // 0x14014ffa3: xor rbx, r10
    rbx = t183;

    // 0x14014ffa6: imul rbx, r8
    rbx = t184;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t185;

    // 0x14014ffad: shl rax, 0x30
    rax = t186;

    // 0x14014ffb1: or rax, r9
    rax = t187;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t188;

    // 0x14014ffc9: neg rcx
    rcx = t189;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t190;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t191;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t192;

    // 0x14014fff8: imul rdx, rbx
    rdx = t193;

    // 0x140150003: sub r9, rdx
    r9 = t194;

    // 0x140150006: mov rdx, rax
    rdx = v11390;

    // 0x140150009: call r9
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t202;
    *(uint8_t*)0x7fff001fee76 = t203;
    *(uint8_t*)0x7fff001fee75 = t204;
    *(uint8_t*)0x7fff001fee74 = t205;
    *(uint8_t*)0x7fff001fee73 = t206;
    *(uint8_t*)0x7fff001fee72 = t207;
    *(uint8_t*)0x7fff001fee71 = t208;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t209;
    *(uint8_t*)0x7fff001fee96 = t210;
    *(uint8_t*)0x7fff001fee95 = t211;
    *(uint8_t*)0x7fff001fee94 = t212;
    *(uint8_t*)0x7fff001fee93 = t213;
    *(uint8_t*)0x7fff001fee92 = t214;
    *(uint8_t*)0x7fff001fee91 = t215;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t216;
    *(uint8_t*)0x7fff001feece = t217;
    *(uint8_t*)0x7fff001feecd = t218;
    *(uint8_t*)0x7fff001feecc = t219;
    *(uint8_t*)0x7fff001feecb = t220;
    *(uint8_t*)0x7fff001feeca = t221;
    *(uint8_t*)0x7fff001feec9 = t222;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t223;
    *(uint8_t*)0x7fff001fee26 = t224;
    *(uint8_t*)0x7fff001fee25 = t225;
    *(uint8_t*)0x7fff001fee24 = t226;
    *(uint8_t*)0x7fff001fee23 = t227;
    *(uint8_t*)0x7fff001fee22 = t228;
    *(uint8_t*)0x7fff001fee21 = t229;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t230;
    *(uint8_t*)0x7fff001fef2e = t231;
    *(uint8_t*)0x7fff001fef2d = t232;
    *(uint8_t*)0x7fff001fef2c = t233;
    *(uint8_t*)0x7fff001fef2b = t234;
    *(uint8_t*)0x7fff001fef2a = t235;
    *(uint8_t*)0x7fff001fef29 = t236;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t237;
    *(uint8_t*)0x7fff001fef3e = t238;
    *(uint8_t*)0x7fff001fef3d = t239;
    *(uint8_t*)0x7fff001fef3c = t240;
    *(uint8_t*)0x7fff001fef3b = t241;
    *(uint8_t*)0x7fff001fef3a = t242;
    *(uint8_t*)0x7fff001fef39 = t243;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t244;
    *(uint8_t*)0x7fff001fef46 = t245;
    *(uint8_t*)0x7fff001fef45 = t246;
    *(uint8_t*)0x7fff001fef44 = t247;
    *(uint8_t*)0x7fff001fef43 = t248;
    *(uint8_t*)0x7fff001fef42 = t249;
    *(uint8_t*)0x7fff001fef41 = t250;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t265;
    *(uint8_t*)0x7fff001fef9e = t266;
    *(uint8_t*)0x7fff001fef9d = t267;
    *(uint8_t*)0x7fff001fef9c = t268;
    *(uint8_t*)0x7fff001fef9b = t269;
    *(uint8_t*)0x7fff001fef9a = t270;
    *(uint8_t*)0x7fff001fef99 = t271;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t272;
    *(uint8_t*)0x7fff001fefb6 = t273;
    *(uint8_t*)0x7fff001fefb5 = t274;
    *(uint8_t*)0x7fff001fefb4 = t275;
    *(uint8_t*)0x7fff001fefb3 = t276;
    *(uint8_t*)0x7fff001fefb2 = t277;
    *(uint8_t*)0x7fff001fefb1 = t278;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046bf98: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427d901d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427d902b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1427d903d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1427d904f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1427d9064: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14116b1c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14116b1e1: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf151d3119e08ff47;

    // 0x14116b1f2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x23733d49704892d9;

    // 0x14116b205: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3e98b1eb043895de;

    // 0x14116b218: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3e98b1eb043895dd;

    // 0x14116b22f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x23733d49704892da;

    // 0x14116b24d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf151d3119e08ff48;

    // 0x14116b27e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t279;
    *(uint8_t*)0x7fff001fedf6 = t280;
    *(uint8_t*)0x7fff001fedf5 = t281;
    *(uint8_t*)0x7fff001fedf4 = t282;
    *(uint8_t*)0x7fff001fedf3 = t283;
    *(uint8_t*)0x7fff001fedf2 = t284;
    *(uint8_t*)0x7fff001fedf1 = t285;
    *(uint64_t*)0x7fff001fedf0 = v2971;

    // 0x14116b28f: mov ecx, esi
    *(bytes<0>*)<sym> = t286;

    // 0x14116b29a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t287;
    *(uint8_t*)0x7fff001feda6 = t288;
    *(uint8_t*)0x7fff001feda5 = t289;
    *(uint8_t*)0x7fff001feda4 = t290;
    *(uint8_t*)0x7fff001feda3 = t291;
    *(uint8_t*)0x7fff001feda2 = t292;
    *(uint8_t*)0x7fff001feda1 = t293;
    *(uint64_t*)0x7fff001feda0 = v2919;

    // 0x14116b2a4: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t294;
    *(uint8_t*)0x7fff001fedae = t295;
    *(uint8_t*)0x7fff001fedad = t296;
    *(uint8_t*)0x7fff001fedac = t297;
    *(uint8_t*)0x7fff001fedab = t298;
    *(uint8_t*)0x7fff001fedaa = t299;
    *(uint8_t*)0x7fff001feda9 = t300;
    *(uint64_t*)0x7fff001feda8 = v3024;

    // 0x14116b2da: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t301;
    *(uint8_t*)0x7fff001fedee = t302;
    *(uint8_t*)0x7fff001feded = t303;
    *(uint8_t*)0x7fff001fedec = t304;
    *(uint8_t*)0x7fff001fedeb = t305;
    *(uint8_t*)0x7fff001fedea = t306;
    *(uint8_t*)0x7fff001fede9 = t307;
    *(uint64_t*)0x7fff001fede8 = v3092;

    // 0x14116b33f: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x14116b361: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3261;

    // 0x14116b383: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t308;
    *(uint8_t*)0x7fff001fedfe = t309;
    *(uint8_t*)0x7fff001fedfd = t310;
    *(uint8_t*)0x7fff001fedfc = t311;
    *(uint8_t*)0x7fff001fedfb = t312;
    *(uint8_t*)0x7fff001fedfa = t313;
    *(uint8_t*)0x7fff001fedf9 = t314;
    *(uint64_t*)0x7fff001fedf8 = v3307;

    // 0x14116b397: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
    *(uint64_t*)0x7fff001fee20 = v3336;

    // 0x14116b3e7: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2917;

    // 0x14116b40f: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x14116b42e: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v3503;

    // 0x14116b44c: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x1b;
    *(uint8_t*)0x7fff001fecc1 = 0x8d;
    *(uint64_t*)0x7fff001fecc0 = v3538;

    // 0x14116b45b: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14116b4f5: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2938;

    // 0x14116b509: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3771;

    // 0x14116b518: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v3788;

    // 0x14116b526: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3815;

    // 0x14116b530: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x47;
    *(uint8_t*)0x7fff001fecb6 = 0x9e;
    *(uint8_t*)0x7fff001fecb5 = 0xdb;
    *(uint8_t*)0x7fff001fecb4 = 0x75;
    *(uint8_t*)0x7fff001fecb3 = 0xd1;
    *(uint8_t*)0x7fff001fecb2 = 0x6e;
    *(uint8_t*)0x7fff001fecb1 = 0xe1;
    *(uint64_t*)0x7fff001fecb0 = v3830;

    // 0x14116b544: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3850;

    // 0x14116b55d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3892;

    // 0x14116b5a5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3983;

    // 0x14116b5f0: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4079;

    // 0x14116b606: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x18;
    *(uint8_t*)0x7fff001fed7e = 0x6e;
    *(uint8_t*)0x7fff001fed7d = 0xd3;
    *(uint8_t*)0x7fff001fed7c = 0x8a;
    *(uint8_t*)0x7fff001fed7b = 0x22;
    *(uint8_t*)0x7fff001fed7a = 0x94;
    *(uint8_t*)0x7fff001fed79 = 0xea;
    *(uint64_t*)0x7fff001fed78 = v4108;

    // 0x14116b611: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t322;
    *(uint8_t*)0x7fff001fed6e = t323;
    *(uint8_t*)0x7fff001fed6d = t324;
    *(uint8_t*)0x7fff001fed6c = t325;
    *(uint8_t*)0x7fff001fed6b = t326;
    *(uint8_t*)0x7fff001fed6a = t327;
    *(uint8_t*)0x7fff001fed69 = t328;
    *(uint64_t*)0x7fff001fed68 = v4121;

    // 0x14116b61c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t329;
    *(uint8_t*)0x7fff001fedd6 = t330;
    *(uint8_t*)0x7fff001fedd5 = t331;
    *(uint8_t*)0x7fff001fedd4 = t332;
    *(uint8_t*)0x7fff001fedd3 = t333;
    *(uint8_t*)0x7fff001fedd2 = t334;
    *(uint8_t*)0x7fff001fedd1 = t335;
    *(uint64_t*)0x7fff001fedd0 = v4134;

    // 0x14116b624: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v4147;

    // 0x14116b632: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t336;
    *(uint8_t*)0x7fff001fedc6 = t337;
    *(uint8_t*)0x7fff001fedc5 = t338;
    *(uint8_t*)0x7fff001fedc4 = t339;
    *(uint8_t*)0x7fff001fedc3 = t340;
    *(uint8_t*)0x7fff001fedc2 = t341;
    *(uint8_t*)0x7fff001fedc1 = t342;
    *(uint64_t*)0x7fff001fedc0 = v4160;

    // 0x14116b63d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t343;
    *(uint8_t*)0x7fff001fed3e = t344;
    *(uint8_t*)0x7fff001fed3d = t345;
    *(uint8_t*)0x7fff001fed3c = t346;
    *(uint8_t*)0x7fff001fed3b = t347;
    *(uint8_t*)0x7fff001fed3a = t348;
    *(uint8_t*)0x7fff001fed39 = t349;
    *(uint64_t*)0x7fff001fed38 = v4173;

    // 0x14116b652: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t350;
    *(uint8_t*)0x7fff001fed16 = t351;
    *(uint8_t*)0x7fff001fed15 = t352;
    *(uint8_t*)0x7fff001fed14 = t353;
    *(uint8_t*)0x7fff001fed13 = t354;
    *(uint8_t*)0x7fff001fed12 = t355;
    *(uint8_t*)0x7fff001fed11 = t356;
    *(uint64_t*)0x7fff001fed10 = v4188;

    // 0x14116b660: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4201;

    // 0x14116b66e: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4214;

    // 0x14116b67c: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t357;
    *(uint8_t*)0x7fff001fecee = t358;
    *(uint8_t*)0x7fff001feced = t359;
    *(uint8_t*)0x7fff001fecec = t360;
    *(uint8_t*)0x7fff001feceb = t361;
    *(uint8_t*)0x7fff001fecea = t362;
    *(uint8_t*)0x7fff001fece9 = t363;
    *(uint64_t*)0x7fff001fece8 = v4227;

    // 0x14116b68a: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4240;

    // 0x14116b698: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4253;

    // 0x14116b6a6: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t364;
    *(uint8_t*)0x7fff001fecd6 = t365;
    *(uint8_t*)0x7fff001fecd5 = t366;
    *(uint8_t*)0x7fff001fecd4 = t367;
    *(uint8_t*)0x7fff001fecd3 = t368;
    *(uint8_t*)0x7fff001fecd2 = t369;
    *(uint8_t*)0x7fff001fecd1 = t370;
    *(uint64_t*)0x7fff001fecd0 = v4266;

    // 0x14116b6b4: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0xb1;
    *(uint8_t*)0x7fff001fecbe = 0x2f;
    *(uint8_t*)0x7fff001fecbd = 0x96;
    *(uint8_t*)0x7fff001fecbc = 0xa;
    *(uint8_t*)0x7fff001fecbb = 0x58;
    *(uint8_t*)0x7fff001fecba = 0x9c;
    *(uint8_t*)0x7fff001fecb9 = 0x19;
    *(uint64_t*)0x7fff001fecb8 = v4279;

    // 0x14116b6c2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x37;
    *(uint8_t*)0x7fff001fed36 = 0xcb;
    *(uint8_t*)0x7fff001fed35 = 0x87;
    *(uint8_t*)0x7fff001fed34 = 0x9f;
    *(uint8_t*)0x7fff001fed33 = 0xdd;
    *(uint8_t*)0x7fff001fed32 = 0x8b;
    *(uint8_t*)0x7fff001fed31 = 0x1c;
    *(uint64_t*)0x7fff001fed30 = v4292;

    // 0x14116b6d8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4309;

    // 0x14116b6e0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4322;

    // 0x14116b723: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4385;

    // 0x14116b775: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4487;

    // 0x14116b786: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4186;

    // 0x14116b80d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xec;
    *(uint8_t*)0x7fff001fed56 = 0x3a;
    *(uint8_t*)0x7fff001fed55 = 0xfd;
    *(uint8_t*)0x7fff001fed54 = 0x59;
    *(uint8_t*)0x7fff001fed53 = 0x7d;
    *(uint8_t*)0x7fff001fed52 = 0xfb;
    *(uint8_t*)0x7fff001fed51 = 0x3f;
    *(uint64_t*)0x7fff001fed50 = v4659;

    // 0x14116b856: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4756;

    // 0x14116b902: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4954;

    // 0x14116b927: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v4559;

    // 0x14116b963: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe5b76c71af3439fc;

    // 0x14116b977: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5093;

    // 0x14116b9ad: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x8f;
    *(uint8_t*)0x7fff001fed1e = 0xaa;
    *(uint8_t*)0x7fff001fed1d = 0xf6;
    *(uint8_t*)0x7fff001fed1c = 0xc8;
    *(uint8_t*)0x7fff001fed1b = 0xe4;
    *(uint8_t*)0x7fff001fed1a = 0xf6;
    *(uint8_t*)0x7fff001fed19 = 0xa3;
    *(uint64_t*)0x7fff001fed18 = v5168;

    // 0x14116b9ff: mov ecx, edx
    *(bytes<0>*)<sym> = t371;

    // 0x14116ba31: mov ecx, edx
    *(bytes<0>*)<sym> = t372;

    // 0x14116ba70: mov ecx, edx
    *(bytes<0>*)<sym> = t373;

    // 0x14116baa6: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5468;

    // 0x14116bada: mov ecx, edx
    *(bytes<0>*)<sym> = t374;

    // 0x14116baf8: cmp r11, rcx
    *(bytes<0>*)<sym> = t375;

    // 0x14116bb24: mov ecx, edx
    *(bytes<0>*)<sym> = t376;

    // 0x14116bb29: movzx eax, bl
    *(bytes<0>*)<sym> = t377;
    *(bytes<0>*)<sym> = t378;

    // 0x14116bb2c: and esi, eax
    *(bytes<0>*)<sym> = t379;

    // 0x14116bb2e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t380;
    *(uint8_t*)0x7fff001fee26 = t381;
    *(uint8_t*)0x7fff001fee25 = t382;
    *(uint8_t*)0x7fff001fee24 = t383;
    *(uint8_t*)0x7fff001fee23 = t384;
    *(uint8_t*)0x7fff001fee22 = t385;
    *(uint8_t*)0x7fff001fee21 = t386;
    *(uint64_t*)0x7fff001fee20 = v5637;

    // 0x14116bb3c: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t387;
    *(uint8_t*)0x7fff001fed46 = t388;
    *(uint8_t*)0x7fff001fed45 = t389;
    *(uint8_t*)0x7fff001fed44 = t390;
    *(uint8_t*)0x7fff001fed43 = t391;
    *(uint8_t*)0x7fff001fed42 = t392;
    *(uint8_t*)0x7fff001fed41 = t393;
    *(uint64_t*)0x7fff001fed40 = v5666;

    // 0x14116bb4f: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v5485;

    // 0x14116bc42: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5978;

    // 0x14116bc91: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x71aea935d2dd7293;

    // 0x14116bcce: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x6c;
    *(uint8_t*)0x7fff001fed66 = 0xf;
    *(uint8_t*)0x7fff001fed65 = 0x3;
    *(uint8_t*)0x7fff001fed64 = 0x2b;
    *(uint8_t*)0x7fff001fed63 = 0x64;
    *(uint8_t*)0x7fff001fed62 = 0x58;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v6156;

    // 0x14116bd10: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6138;

    // 0x14116bd17: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t394;
    *(uint8_t*)0x7fff001fedde = t395;
    *(uint8_t*)0x7fff001feddd = t396;
    *(uint8_t*)0x7fff001feddc = t397;
    *(uint8_t*)0x7fff001feddb = t398;
    *(uint8_t*)0x7fff001fedda = t399;
    *(uint8_t*)0x7fff001fedd9 = t400;
    *(uint64_t*)0x7fff001fedd8 = v6261;

    // 0x14116bd5c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6324;

    // 0x14116be30: cmp rdx, rax
    *(bytes<0>*)<sym> = v6589;

    // 0x14116be37: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14116becb: cmp rdx, rax
    *(bytes<0>*)<sym> = v6731;

    // 0x14116bed7: cmp rcx, rdx
    *(bytes<0>*)<sym> = v6791;

    // 0x14116bf3b: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t401;
    *(uint8_t*)0x7fff001fedae = t402;
    *(uint8_t*)0x7fff001fedad = t403;
    *(uint8_t*)0x7fff001fedac = t404;
    *(uint8_t*)0x7fff001fedab = t405;
    *(uint8_t*)0x7fff001fedaa = t406;
    *(uint8_t*)0x7fff001feda9 = t407;
    *(uint64_t*)0x7fff001feda8 = v7001;

    // 0x14116bf61: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v7024;

    // 0x14116bf6b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t408;
    *(uint8_t*)0x7fff001fedee = t409;
    *(uint8_t*)0x7fff001feded = t410;
    *(uint8_t*)0x7fff001fedec = t411;
    *(uint8_t*)0x7fff001fedeb = t412;
    *(uint8_t*)0x7fff001fedea = t413;
    *(uint8_t*)0x7fff001fede9 = t414;
    *(uint64_t*)0x7fff001fede8 = v7054;

    // 0x14116bf88: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t415;
    *(uint8_t*)0x7fff001fedc6 = t416;
    *(uint8_t*)0x7fff001fedc5 = t417;
    *(uint8_t*)0x7fff001fedc4 = t418;
    *(uint8_t*)0x7fff001fedc3 = t419;
    *(uint8_t*)0x7fff001fedc2 = t420;
    *(uint8_t*)0x7fff001fedc1 = t421;
    *(uint64_t*)0x7fff001fedc0 = v7085;

    // 0x14116bfdf: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7166;

    // 0x14116bfea: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v7183;

    // 0x14116bff0: cmp qword ptr [rbp - 0xe0], 0
    *(bytes<0>*)<sym> = v4659;

    // 0x14116c074: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t422;
    *(uint8_t*)0x7fff001fedd6 = t423;
    *(uint8_t*)0x7fff001fedd5 = t424;
    *(uint8_t*)0x7fff001fedd4 = t425;
    *(uint8_t*)0x7fff001fedd3 = t384;
    *(uint8_t*)0x7fff001fedd2 = t385;
    *(uint8_t*)0x7fff001fedd1 = t386;
    *(uint64_t*)0x7fff001fedd0 = v7337;

    // 0x14116c082: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t426;
    *(uint8_t*)0x7fff001fedb6 = t427;
    *(uint8_t*)0x7fff001fedb5 = t428;
    *(uint8_t*)0x7fff001fedb4 = t429;
    *(uint8_t*)0x7fff001fedb3 = t430;
    *(uint8_t*)0x7fff001fedb2 = t431;
    *(uint8_t*)0x7fff001fedb1 = t432;
    *(uint64_t*)0x7fff001fedb0 = v7366;

    // 0x14116c0a6: cmp rsi, rax
    *(bytes<0>*)<sym> = v7406;

    // 0x14116c0c6: cmp r8, rsi
    *(bytes<0>*)<sym> = v7469;

    // 0x14116c13a: cmp rcx, r8
    *(bytes<0>*)<sym> = v7618;

    // 0x14116c160: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7681;

    // 0x14116c17e: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8d;
    *(uint64_t*)0x7fff001ff008 = v7724;

    // 0x14116c18d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t433;
    *(uint8_t*)0x7fff001fee46 = t434;
    *(uint8_t*)0x7fff001fee45 = t435;
    *(uint8_t*)0x7fff001fee44 = t436;
    *(uint8_t*)0x7fff001fee43 = t437;
    *(uint8_t*)0x7fff001fee42 = t438;
    *(uint8_t*)0x7fff001fee41 = t439;
    *(uint64_t*)0x7fff001fee40 = v7743;

    // 0x14116c191: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t440;
    *(uint8_t*)0x7fff001fee4e = t441;
    *(uint8_t*)0x7fff001fee4d = t442;
    *(uint8_t*)0x7fff001fee4c = t443;
    *(uint8_t*)0x7fff001fee4b = t444;
    *(uint8_t*)0x7fff001fee4a = t445;
    *(uint8_t*)0x7fff001fee49 = t446;
    *(uint64_t*)0x7fff001fee48 = v6478;

    // 0x14116c19d: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t447;
    *(uint8_t*)0x7fff001fee76 = t448;
    *(uint8_t*)0x7fff001fee75 = t449;
    *(uint8_t*)0x7fff001fee74 = t450;
    *(uint8_t*)0x7fff001fee73 = t451;
    *(uint8_t*)0x7fff001fee72 = t452;
    *(uint8_t*)0x7fff001fee71 = t453;
    *(uint64_t*)0x7fff001fee70 = v7767;

    // 0x14116c1a6: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t454;
    *(uint8_t*)0x7fff001fee96 = t455;
    *(uint8_t*)0x7fff001fee95 = t456;
    *(uint8_t*)0x7fff001fee94 = t457;
    *(uint8_t*)0x7fff001fee93 = t458;
    *(uint8_t*)0x7fff001fee92 = t459;
    *(uint8_t*)0x7fff001fee91 = t460;
    *(uint64_t*)0x7fff001fee90 = v7780;

    // 0x14116c1af: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t461;
    *(uint8_t*)0x7fff001feece = t462;
    *(uint8_t*)0x7fff001feecd = t463;
    *(uint8_t*)0x7fff001feecc = t464;
    *(uint8_t*)0x7fff001feecb = t465;
    *(uint8_t*)0x7fff001feeca = t466;
    *(uint8_t*)0x7fff001feec9 = t467;
    *(uint64_t*)0x7fff001feec8 = v7793;

    // 0x14116c1b7: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t468;
    *(uint8_t*)0x7fff001fef2e = t469;
    *(uint8_t*)0x7fff001fef2d = t470;
    *(uint8_t*)0x7fff001fef2c = t471;
    *(uint8_t*)0x7fff001fef2b = t472;
    *(uint8_t*)0x7fff001fef2a = t473;
    *(uint8_t*)0x7fff001fef29 = t474;
    *(uint64_t*)0x7fff001fef28 = v7146;

    // 0x14116c1fb: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t475;
    *(uint8_t*)0x7fff001fef36 = t476;
    *(uint8_t*)0x7fff001fef35 = t477;
    *(uint8_t*)0x7fff001fef34 = t478;
    *(uint8_t*)0x7fff001fef33 = t479;
    *(uint8_t*)0x7fff001fef32 = t480;
    *(uint8_t*)0x7fff001fef31 = t481;
    *(uint64_t*)0x7fff001fef30 = v7900;

    // 0x14116c233: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t482;
    *(uint8_t*)0x7fff001fef3e = t483;
    *(uint8_t*)0x7fff001fef3d = t484;
    *(uint8_t*)0x7fff001fef3c = t485;
    *(uint8_t*)0x7fff001fef3b = t486;
    *(uint8_t*)0x7fff001fef3a = t487;
    *(uint8_t*)0x7fff001fef39 = t488;
    *(uint64_t*)0x7fff001fef38 = v7933;

    // 0x14116c25b: mov qword ptr [r12 + 0x108], rax
    *(uint64_t*)0x7fff001fef48 = v8014;

    // 0x14116c27e: mov qword ptr [r12 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v8068;

    // 0x14116c2a2: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t489;
    *(uint8_t*)0x7fff001fef96 = t490;
    *(uint8_t*)0x7fff001fef95 = t491;
    *(uint8_t*)0x7fff001fef94 = t492;
    *(uint8_t*)0x7fff001fef93 = t493;
    *(uint8_t*)0x7fff001fef92 = t494;
    *(uint8_t*)0x7fff001fef91 = t495;
    *(uint64_t*)0x7fff001fef90 = v8099;

    // 0x14116c311: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v8193;

    // 0x14116c319: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v8203;

    // 0x14116c381: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t496;
    *(uint8_t*)0x7fff001fefb6 = t497;
    *(uint8_t*)0x7fff001fefb5 = t498;
    *(uint8_t*)0x7fff001fefb4 = t499;
    *(uint8_t*)0x7fff001fefb3 = t500;
    *(uint8_t*)0x7fff001fefb2 = t501;
    *(uint8_t*)0x7fff001fefb1 = t502;
    *(uint64_t*)0x7fff001fefb0 = v8354;

    // 0x14116c3ab: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8;

    // 0x14116c46d: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t503;
    *(uint8_t*)0x7fff001fefde = t504;
    *(uint8_t*)0x7fff001fefdd = t505;
    *(uint8_t*)0x7fff001fefdc = t506;
    *(uint8_t*)0x7fff001fefdb = t507;
    *(uint8_t*)0x7fff001fefda = t508;
    *(uint8_t*)0x7fff001fefd9 = t509;
    *(uint64_t*)0x7fff001fefd8 = v8622;

    // 0x14116c48c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t510;
    *(uint8_t*)0x7fff001fefe6 = t511;
    *(uint8_t*)0x7fff001fefe5 = t512;
    *(uint8_t*)0x7fff001fefe4 = t513;
    *(uint8_t*)0x7fff001fefe3 = t514;
    *(uint8_t*)0x7fff001fefe2 = t515;
    *(uint8_t*)0x7fff001fefe1 = t516;
    *(uint64_t*)0x7fff001fefe0 = v8663;

    // 0x14116c49e: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8682;

    // 0x14116c4cb: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t517;
    *(uint8_t*)0x7fff001feff6 = t518;
    *(uint8_t*)0x7fff001feff5 = t519;
    *(uint8_t*)0x7fff001feff4 = t520;
    *(uint8_t*)0x7fff001feff3 = t521;
    *(uint8_t*)0x7fff001feff2 = t522;
    *(uint8_t*)0x7fff001feff1 = t523;
    *(uint64_t*)0x7fff001feff0 = v8721;

    // 0x14043b1bd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x14043b1c1;

    // 0x1403cfba7: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1403cfbac;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t524;
    *(uint8_t*)0x7fff001fee3e = t525;
    *(uint8_t*)0x7fff001fee3d = t526;
    *(uint8_t*)0x7fff001fee3c = t527;
    *(uint8_t*)0x7fff001fee3b = t528;
    *(uint8_t*)0x7fff001fee3a = t529;
    *(uint8_t*)0x7fff001fee39 = t530;
    *(uint64_t*)0x7fff001fee38 = v8968;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t531;
    *(uint8_t*)0x7fff001fee66 = t532;
    *(uint8_t*)0x7fff001fee65 = t533;
    *(uint8_t*)0x7fff001fee64 = t534;
    *(uint8_t*)0x7fff001fee63 = t535;
    *(uint8_t*)0x7fff001fee62 = t536;
    *(uint8_t*)0x7fff001fee61 = t537;
    *(uint64_t*)0x7fff001fee60 = v8974;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v8978;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t538;
    *(uint8_t*)0x7fff001fee86 = t539;
    *(uint8_t*)0x7fff001fee85 = t540;
    *(uint8_t*)0x7fff001fee84 = t541;
    *(uint8_t*)0x7fff001fee83 = t542;
    *(uint8_t*)0x7fff001fee82 = t543;
    *(uint8_t*)0x7fff001fee81 = t544;
    *(uint64_t*)0x7fff001fee80 = v8980;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t545;
    *(uint8_t*)0x7fff001feebe = t546;
    *(uint8_t*)0x7fff001feebd = t547;
    *(uint8_t*)0x7fff001feebc = t548;
    *(uint8_t*)0x7fff001feebb = t549;
    *(uint8_t*)0x7fff001feeba = t550;
    *(uint8_t*)0x7fff001feeb9 = t551;
    *(uint64_t*)0x7fff001feeb8 = v8988;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t552;
    *(uint8_t*)0x7fff001fee2e = t553;
    *(uint8_t*)0x7fff001fee2d = t554;
    *(uint8_t*)0x7fff001fee2c = t555;
    *(uint8_t*)0x7fff001fee2b = t556;
    *(uint8_t*)0x7fff001fee2a = t557;
    *(uint8_t*)0x7fff001fee29 = t558;
    *(uint64_t*)0x7fff001fee28 = v9000;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9254;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t559;
    *(uint8_t*)0x7fff001fee2e = t560;
    *(uint8_t*)0x7fff001fee2d = t561;
    *(uint8_t*)0x7fff001fee2c = t562;
    *(uint8_t*)0x7fff001fee2b = t563;
    *(uint8_t*)0x7fff001fee2a = t564;
    *(uint8_t*)0x7fff001fee29 = t565;
    *(uint64_t*)0x7fff001fee28 = v9268;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9302;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t566;
    *(uint8_t*)0x7fff001fee26 = t567;
    *(uint8_t*)0x7fff001fee25 = t568;
    *(uint8_t*)0x7fff001fee24 = t569;
    *(uint8_t*)0x7fff001fee23 = t570;
    *(uint8_t*)0x7fff001fee22 = t571;
    *(uint8_t*)0x7fff001fee21 = t572;
    *(uint64_t*)0x7fff001fee20 = v9315;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t573;
    *(uint8_t*)0x7fff001fee1e = t574;
    *(uint8_t*)0x7fff001fee1d = t575;
    *(uint8_t*)0x7fff001fee1c = t576;
    *(uint8_t*)0x7fff001fee1b = t577;
    *(uint8_t*)0x7fff001fee1a = t578;
    *(uint8_t*)0x7fff001fee19 = t579;
    *(uint64_t*)0x7fff001fee18 = v9018;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9377;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t580;
    *(uint8_t*)0x7fff001fef1e = t581;
    *(uint8_t*)0x7fff001fef1d = t582;
    *(uint8_t*)0x7fff001fef1c = t583;
    *(uint8_t*)0x7fff001fef1b = t584;
    *(uint8_t*)0x7fff001fef1a = t585;
    *(uint8_t*)0x7fff001fef19 = t586;
    *(uint64_t*)0x7fff001fef18 = v8998;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t587;
    *(uint8_t*)0x7fff001fef26 = t588;
    *(uint8_t*)0x7fff001fef25 = t589;
    *(uint8_t*)0x7fff001fef24 = t590;
    *(uint8_t*)0x7fff001fef23 = t591;
    *(uint8_t*)0x7fff001fef22 = t592;
    *(uint8_t*)0x7fff001fef21 = t593;
    *(uint64_t*)0x7fff001fef20 = v9393;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t594;
    *(uint8_t*)0x7fff001fef2e = t595;
    *(uint8_t*)0x7fff001fef2d = t596;
    *(uint8_t*)0x7fff001fef2c = t597;
    *(uint8_t*)0x7fff001fef2b = t598;
    *(uint8_t*)0x7fff001fef2a = t599;
    *(uint8_t*)0x7fff001fef29 = t600;
    *(uint64_t*)0x7fff001fef28 = v9002;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t601;
    *(uint8_t*)0x7fff001fef36 = t602;
    *(uint8_t*)0x7fff001fef35 = t603;
    *(uint8_t*)0x7fff001fef34 = t604;
    *(uint8_t*)0x7fff001fef33 = t605;
    *(uint8_t*)0x7fff001fef32 = t606;
    *(uint8_t*)0x7fff001fef31 = t607;
    *(uint64_t*)0x7fff001fef30 = v9004;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v9006;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t608;
    *(uint8_t*)0x7fff001fef56 = t609;
    *(uint8_t*)0x7fff001fef55 = t610;
    *(uint8_t*)0x7fff001fef54 = t611;
    *(uint8_t*)0x7fff001fef53 = t612;
    *(uint8_t*)0x7fff001fef52 = t613;
    *(uint8_t*)0x7fff001fef51 = t614;
    *(uint64_t*)0x7fff001fef50 = v9010;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v9012;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t615;
    *(uint8_t*)0x7fff001fef86 = t616;
    *(uint8_t*)0x7fff001fef85 = t617;
    *(uint8_t*)0x7fff001fef84 = t618;
    *(uint8_t*)0x7fff001fef83 = t619;
    *(uint8_t*)0x7fff001fef82 = t620;
    *(uint8_t*)0x7fff001fef81 = t621;
    *(uint64_t*)0x7fff001fef80 = v9390;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t622;
    *(uint8_t*)0x7fff001fef8e = t623;
    *(uint8_t*)0x7fff001fef8d = t624;
    *(uint8_t*)0x7fff001fef8c = t625;
    *(uint8_t*)0x7fff001fef8b = t626;
    *(uint8_t*)0x7fff001fef8a = t627;
    *(uint8_t*)0x7fff001fef89 = t628;
    *(uint64_t*)0x7fff001fef88 = v9020;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t629;
    *(uint8_t*)0x7fff001fefa6 = t630;
    *(uint8_t*)0x7fff001fefa5 = t631;
    *(uint8_t*)0x7fff001fefa4 = t632;
    *(uint8_t*)0x7fff001fefa3 = t633;
    *(uint8_t*)0x7fff001fefa2 = t634;
    *(uint8_t*)0x7fff001fefa1 = t635;
    *(uint64_t*)0x7fff001fefa0 = v9024;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14017b89d: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x14017b8b0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9693;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9715;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t636;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9081;
    *(uint8_t*)0x7fff001fedde = v9082;
    *(uint8_t*)0x7fff001feddd = v9083;
    *(uint8_t*)0x7fff001feddc = v9084;
    *(uint8_t*)0x7fff001feddb = v9085;
    *(uint8_t*)0x7fff001fedda = v9086;
    *(uint8_t*)0x7fff001fedd9 = v9087;
    *(uint8_t*)0x7fff001fedd7 = v9062;
    *(uint8_t*)0x7fff001fedd6 = v9063;
    *(uint8_t*)0x7fff001fedd5 = v9064;
    *(uint8_t*)0x7fff001fedd4 = v9065;
    *(uint8_t*)0x7fff001fedd3 = v9066;
    *(uint8_t*)0x7fff001fedd2 = v9067;
    *(uint8_t*)0x7fff001fedd1 = v9068;
    *(uint128_t*)0x7fff001fedd0 = v9748;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t637;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v9111;
    *(uint8_t*)0x7fff001fedfe = v9112;
    *(uint8_t*)0x7fff001fedfd = v9113;
    *(uint8_t*)0x7fff001fedfc = v9114;
    *(uint8_t*)0x7fff001fedfb = v9115;
    *(uint8_t*)0x7fff001fedfa = v9116;
    *(uint8_t*)0x7fff001fedf9 = v9117;
    *(uint8_t*)0x7fff001fedf7 = v9092;
    *(uint8_t*)0x7fff001fedf6 = v9093;
    *(uint8_t*)0x7fff001fedf5 = v9094;
    *(uint8_t*)0x7fff001fedf4 = v9095;
    *(uint8_t*)0x7fff001fedf3 = v9096;
    *(uint8_t*)0x7fff001fedf2 = v9097;
    *(uint8_t*)0x7fff001fedf1 = v9098;
    *(uint128_t*)0x7fff001fedf0 = v9825;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t638;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v9152;
    *(uint8_t*)0x7fff001fee1e = v9153;
    *(uint8_t*)0x7fff001fee1d = v9154;
    *(uint8_t*)0x7fff001fee1c = v9155;
    *(uint8_t*)0x7fff001fee1b = v9156;
    *(uint8_t*)0x7fff001fee1a = v9157;
    *(uint8_t*)0x7fff001fee19 = v9158;
    *(uint8_t*)0x7fff001fee17 = v9141;
    *(uint8_t*)0x7fff001fee16 = v9142;
    *(uint8_t*)0x7fff001fee15 = v9143;
    *(uint8_t*)0x7fff001fee14 = v9144;
    *(uint8_t*)0x7fff001fee13 = v9145;
    *(uint8_t*)0x7fff001fee12 = v9146;
    *(uint8_t*)0x7fff001fee11 = v9147;
    *(uint128_t*)0x7fff001fee10 = v9902;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t639;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v9258;
    *(uint8_t*)0x7fff001fee5e = v9259;
    *(uint8_t*)0x7fff001fee5d = v9260;
    *(uint8_t*)0x7fff001fee5c = v9261;
    *(uint8_t*)0x7fff001fee5b = v9262;
    *(uint8_t*)0x7fff001fee5a = v9263;
    *(uint8_t*)0x7fff001fee59 = v9264;
    *(uint8_t*)0x7fff001fee58 = v9265;
    *(uint8_t*)0x7fff001fee57 = v9220;
    *(uint8_t*)0x7fff001fee56 = v9221;
    *(uint8_t*)0x7fff001fee55 = v9222;
    *(uint8_t*)0x7fff001fee54 = v9223;
    *(uint8_t*)0x7fff001fee53 = v9224;
    *(uint8_t*)0x7fff001fee52 = v9225;
    *(uint8_t*)0x7fff001fee51 = v9226;
    *(uint128_t*)0x7fff001fee50 = v10055;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x3d;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t640;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9448;
    *(uint8_t*)0x7fff001feebe = v9449;
    *(uint8_t*)0x7fff001feebd = v9450;
    *(uint8_t*)0x7fff001feebc = v9451;
    *(uint8_t*)0x7fff001feebb = v9452;
    *(uint8_t*)0x7fff001feeba = v9453;
    *(uint8_t*)0x7fff001feeb9 = v9454;
    *(uint8_t*)0x7fff001feeb7 = v9437;
    *(uint8_t*)0x7fff001feeb6 = v9438;
    *(uint8_t*)0x7fff001feeb5 = v9439;
    *(uint8_t*)0x7fff001feeb4 = v9440;
    *(uint8_t*)0x7fff001feeb3 = v9441;
    *(uint8_t*)0x7fff001feeb2 = v9442;
    *(uint8_t*)0x7fff001feeb1 = v9443;
    *(uint128_t*)0x7fff001feeb0 = v10284;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t641;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v9470;
    *(uint8_t*)0x7fff001feece = v9471;
    *(uint8_t*)0x7fff001feecd = v9472;
    *(uint8_t*)0x7fff001feecc = v9473;
    *(uint8_t*)0x7fff001feecb = v9474;
    *(uint8_t*)0x7fff001feeca = v9475;
    *(uint8_t*)0x7fff001feec9 = v9476;
    *(uint8_t*)0x7fff001feec7 = v9459;
    *(uint8_t*)0x7fff001feec6 = v9460;
    *(uint8_t*)0x7fff001feec5 = v9461;
    *(uint8_t*)0x7fff001feec4 = v9462;
    *(uint8_t*)0x7fff001feec3 = v9463;
    *(uint8_t*)0x7fff001feec2 = v9464;
    *(uint8_t*)0x7fff001feec1 = v9465;
    *(uint128_t*)0x7fff001feec0 = v10323;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t642;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v9511;
    *(uint8_t*)0x7fff001feeee = v9512;
    *(uint8_t*)0x7fff001feeed = v9513;
    *(uint8_t*)0x7fff001feeec = v9514;
    *(uint8_t*)0x7fff001feeeb = v9515;
    *(uint8_t*)0x7fff001feeea = v9516;
    *(uint8_t*)0x7fff001feee9 = v9517;
    *(uint8_t*)0x7fff001feee7 = v9492;
    *(uint8_t*)0x7fff001feee6 = v9493;
    *(uint8_t*)0x7fff001feee5 = v9494;
    *(uint8_t*)0x7fff001feee4 = v9495;
    *(uint8_t*)0x7fff001feee3 = v9496;
    *(uint8_t*)0x7fff001feee2 = v9497;
    *(uint8_t*)0x7fff001feee1 = v9498;
    *(uint128_t*)0x7fff001feee0 = v10400;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t643;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v9571;
    *(uint8_t*)0x7fff001fef1e = v9572;
    *(uint8_t*)0x7fff001fef1d = v9573;
    *(uint8_t*)0x7fff001fef1c = v9574;
    *(uint8_t*)0x7fff001fef1b = v9575;
    *(uint8_t*)0x7fff001fef1a = v9576;
    *(uint8_t*)0x7fff001fef19 = v9577;
    *(uint8_t*)0x7fff001fef17 = v9552;
    *(uint8_t*)0x7fff001fef16 = v9553;
    *(uint8_t*)0x7fff001fef15 = v9554;
    *(uint8_t*)0x7fff001fef14 = v9555;
    *(uint8_t*)0x7fff001fef13 = v9556;
    *(uint8_t*)0x7fff001fef12 = v9557;
    *(uint8_t*)0x7fff001fef11 = v9558;
    *(uint128_t*)0x7fff001fef10 = v10515;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t644;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v9601;
    *(uint8_t*)0x7fff001fef2e = v9602;
    *(uint8_t*)0x7fff001fef2d = v9603;
    *(uint8_t*)0x7fff001fef2c = v9604;
    *(uint8_t*)0x7fff001fef2b = v9605;
    *(uint8_t*)0x7fff001fef2a = v9606;
    *(uint8_t*)0x7fff001fef29 = v9607;
    *(uint8_t*)0x7fff001fef27 = v9582;
    *(uint8_t*)0x7fff001fef26 = v9583;
    *(uint8_t*)0x7fff001fef25 = v9584;
    *(uint8_t*)0x7fff001fef24 = v9585;
    *(uint8_t*)0x7fff001fef23 = v9586;
    *(uint8_t*)0x7fff001fef22 = v9587;
    *(uint8_t*)0x7fff001fef21 = v9588;
    *(uint128_t*)0x7fff001fef20 = v10554;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t645;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v9612;
    *(uint8_t*)0x7fff001fef3e = v9613;
    *(uint8_t*)0x7fff001fef3d = v9614;
    *(uint8_t*)0x7fff001fef3c = v9615;
    *(uint8_t*)0x7fff001fef3b = v9616;
    *(uint8_t*)0x7fff001fef3a = v9617;
    *(uint8_t*)0x7fff001fef39 = v9618;
    *(uint8_t*)0x7fff001fef37 = v9593;
    *(uint8_t*)0x7fff001fef36 = v9594;
    *(uint8_t*)0x7fff001fef35 = v9595;
    *(uint8_t*)0x7fff001fef34 = v9596;
    *(uint8_t*)0x7fff001fef33 = v9597;
    *(uint8_t*)0x7fff001fef32 = v9598;
    *(uint8_t*)0x7fff001fef31 = v9599;
    *(uint128_t*)0x7fff001fef30 = v10593;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140711f: push rbp
    *(uint8_t*)0x7fff001fedc7 = t608;
    *(uint8_t*)0x7fff001fedc6 = t609;
    *(uint8_t*)0x7fff001fedc5 = t610;
    *(uint8_t*)0x7fff001fedc4 = t611;
    *(uint8_t*)0x7fff001fedc3 = t612;
    *(uint8_t*)0x7fff001fedc2 = t613;
    *(uint8_t*)0x7fff001fedc1 = t614;
    *(uint64_t*)0x7fff001fedc0 = v9010;

    // 0x14140712b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fedaf = t646;
    *(uint8_t*)0x7fff001fedae = t647;
    *(uint8_t*)0x7fff001fedad = t648;
    *(uint8_t*)0x7fff001fedac = t649;
    *(uint8_t*)0x7fff001fedab = t650;
    *(uint8_t*)0x7fff001fedaa = t651;
    *(uint8_t*)0x7fff001feda9 = t652;
    *(uint64_t*)0x7fff001feda8 = v10749;

    // 0x141407139: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feda7 = t653;
    *(uint8_t*)0x7fff001feda6 = t654;
    *(uint8_t*)0x7fff001feda5 = t655;
    *(uint8_t*)0x7fff001feda4 = t656;
    *(uint8_t*)0x7fff001feda3 = t657;
    *(uint8_t*)0x7fff001feda2 = t658;
    *(uint8_t*)0x7fff001feda1 = t659;
    *(uint64_t*)0x7fff001feda0 = v10764;

    // 0x141407145: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed9f = t660;
    *(uint8_t*)0x7fff001fed9e = t661;
    *(uint8_t*)0x7fff001fed9d = t662;
    *(uint8_t*)0x7fff001fed9c = t663;
    *(uint8_t*)0x7fff001fed9b = t664;
    *(uint8_t*)0x7fff001fed9a = t665;
    *(uint8_t*)0x7fff001fed99 = t666;
    *(uint64_t*)0x7fff001fed98 = v10777;

    // 0x141407161: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fed97 = t667;
    *(uint8_t*)0x7fff001fed96 = t668;
    *(uint8_t*)0x7fff001fed95 = t669;
    *(uint8_t*)0x7fff001fed94 = t670;
    *(uint8_t*)0x7fff001fed93 = t671;
    *(uint8_t*)0x7fff001fed92 = t672;
    *(uint8_t*)0x7fff001fed91 = t673;
    *(uint64_t*)0x7fff001fed90 = v10794;

    // 0x14140717d: mov qword ptr [rsi - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t653;
    *(uint8_t*)0x7fff001feff6 = t654;
    *(uint8_t*)0x7fff001feff5 = t655;
    *(uint8_t*)0x7fff001feff4 = t656;
    *(uint8_t*)0x7fff001feff3 = t657;
    *(uint8_t*)0x7fff001feff2 = t658;
    *(uint8_t*)0x7fff001feff1 = t659;
    *(uint64_t*)0x7fff001feff0 = v10764;

    // 0x141407181: mov qword ptr [rsi - 0x10], rax
    *(uint8_t*)0x7fff001fefef = t660;
    *(uint8_t*)0x7fff001fefee = t661;
    *(uint8_t*)0x7fff001fefed = t662;
    *(uint8_t*)0x7fff001fefec = t663;
    *(uint8_t*)0x7fff001fefeb = t664;
    *(uint8_t*)0x7fff001fefea = t665;
    *(uint8_t*)0x7fff001fefe9 = t666;
    *(uint64_t*)0x7fff001fefe8 = v10777;

    // 0x141407185: mov qword ptr [rsi - 0x18], r13
    *(uint8_t*)0x7fff001fefe7 = t674;
    *(uint8_t*)0x7fff001fefe6 = t675;
    *(uint8_t*)0x7fff001fefe5 = t676;
    *(uint8_t*)0x7fff001fefe4 = t677;
    *(uint8_t*)0x7fff001fefe3 = t678;
    *(uint8_t*)0x7fff001fefe2 = t679;
    *(uint8_t*)0x7fff001fefe1 = t680;
    *(uint64_t*)0x7fff001fefe0 = v10809;

    // 0x141407189: mov qword ptr [rsi - 0x20], r14
    *(uint8_t*)0x7fff001fefdf = t681;
    *(uint8_t*)0x7fff001fefde = t682;
    *(uint8_t*)0x7fff001fefdd = t683;
    *(uint8_t*)0x7fff001fefdc = t684;
    *(uint8_t*)0x7fff001fefdb = t685;
    *(uint8_t*)0x7fff001fefda = t686;
    *(uint8_t*)0x7fff001fefd9 = t687;
    *(uint64_t*)0x7fff001fefd8 = v10807;

    // 0x14140718d: mov qword ptr [rsi - 0x28], 0xeacf907
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0xe;
    *(uint8_t*)0x7fff001fefd2 = 0xac;
    *(uint8_t*)0x7fff001fefd1 = 0xf9;
    *(uint64_t*)0x7fff001fefd0 = 0xeacf907;

    // 0x141407199: test r11, r11
    *(bytes<0>*)<sym> = v10811;

    // 0x1414071a8: mov qword ptr [r9 + 0x373f55], rcx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v10881;

    // 0x1414071b5: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414071cb: test bl, bl
    *(bytes<0>*)<sym> = t688;

    // 0x1414071e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fedb7 = t689;
    *(uint8_t*)0x7fff001fedb6 = t690;
    *(uint8_t*)0x7fff001fedb5 = t691;
    *(uint8_t*)0x7fff001fedb4 = t692;
    *(uint8_t*)0x7fff001fedb3 = t693;
    *(uint8_t*)0x7fff001fedb2 = t694;
    *(uint8_t*)0x7fff001fedb1 = t695;
    *(uint64_t*)0x7fff001fedb0 = v10937;

    // 0x141407226: test bl, bl
    *(bytes<0>*)<sym> = t688;

    // 0x14140723f: test bl, bl
    *(bytes<0>*)<sym> = t688;

    // 0x141407246: test bl, bl
    *(bytes<0>*)<sym> = t688;

    // 0x14140725b: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v11027;

    // 0x14140725e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fedd7 = t696;
    *(uint8_t*)0x7fff001fedd6 = t697;
    *(uint8_t*)0x7fff001fedd5 = t698;
    *(uint8_t*)0x7fff001fedd4 = t699;
    *(uint8_t*)0x7fff001fedd3 = t700;
    *(uint8_t*)0x7fff001fedd2 = t701;
    *(uint8_t*)0x7fff001fedd1 = t702;
    *(uint64_t*)0x7fff001fedd0 = v11012;

    // 0x141407262: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fedff = t703;
    *(uint8_t*)0x7fff001fedfe = t704;
    *(uint8_t*)0x7fff001fedfd = t705;
    *(uint8_t*)0x7fff001fedfc = t706;
    *(uint8_t*)0x7fff001fedfb = t707;
    *(uint8_t*)0x7fff001fedfa = t708;
    *(uint8_t*)0x7fff001fedf9 = t709;
    *(uint64_t*)0x7fff001fedf8 = v10990;

    // 0x141407267: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee1f = t710;
    *(uint8_t*)0x7fff001fee1e = t711;
    *(uint8_t*)0x7fff001fee1d = t712;
    *(uint8_t*)0x7fff001fee1c = t713;
    *(uint8_t*)0x7fff001fee1b = t714;
    *(uint8_t*)0x7fff001fee1a = t715;
    *(uint8_t*)0x7fff001fee19 = t716;
    *(uint64_t*)0x7fff001fee18 = v10992;

    // 0x14140726c: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fee57 = t717;
    *(uint8_t*)0x7fff001fee56 = t718;
    *(uint8_t*)0x7fff001fee55 = t719;
    *(uint8_t*)0x7fff001fee54 = t720;
    *(uint8_t*)0x7fff001fee53 = t721;
    *(uint8_t*)0x7fff001fee52 = t722;
    *(uint8_t*)0x7fff001fee51 = t723;
    *(uint64_t*)0x7fff001fee50 = v10994;

    // 0x141407278: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v11090;

    // 0x141407280: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeb7 = t724;
    *(uint8_t*)0x7fff001feeb6 = t725;
    *(uint8_t*)0x7fff001feeb5 = t726;
    *(uint8_t*)0x7fff001feeb4 = t727;
    *(uint8_t*)0x7fff001feeb3 = t728;
    *(uint8_t*)0x7fff001feeb2 = t729;
    *(uint8_t*)0x7fff001feeb1 = t730;
    *(uint64_t*)0x7fff001feeb0 = v10996;

    // 0x141407288: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001feebf = t731;
    *(uint8_t*)0x7fff001feebe = t732;
    *(uint8_t*)0x7fff001feebd = t733;
    *(uint8_t*)0x7fff001feebc = t734;
    *(uint8_t*)0x7fff001feebb = t735;
    *(uint8_t*)0x7fff001feeba = t736;
    *(uint8_t*)0x7fff001feeb9 = t737;
    *(uint64_t*)0x7fff001feeb8 = v10931;

    // 0x141407290: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fef1f = t738;
    *(uint8_t*)0x7fff001fef1e = t739;
    *(uint8_t*)0x7fff001fef1d = t740;
    *(uint8_t*)0x7fff001fef1c = t741;
    *(uint8_t*)0x7fff001fef1b = t742;
    *(uint8_t*)0x7fff001fef1a = t743;
    *(uint8_t*)0x7fff001fef19 = t744;
    *(uint64_t*)0x7fff001fef18 = v10962;

    // 0x141407298: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef27 = t745;
    *(uint8_t*)0x7fff001fef26 = t746;
    *(uint8_t*)0x7fff001fef25 = t747;
    *(uint8_t*)0x7fff001fef24 = t748;
    *(uint8_t*)0x7fff001fef23 = t749;
    *(uint8_t*)0x7fff001fef22 = t750;
    *(uint8_t*)0x7fff001fef21 = t751;
    *(uint64_t*)0x7fff001fef20 = v10966;

    // 0x1414072a0: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fef3f = t752;
    *(uint8_t*)0x7fff001fef3e = t753;
    *(uint8_t*)0x7fff001fef3d = t754;
    *(uint8_t*)0x7fff001fef3c = t755;
    *(uint8_t*)0x7fff001fef3b = t756;
    *(uint8_t*)0x7fff001fef3a = t757;
    *(uint8_t*)0x7fff001fef39 = t758;
    *(uint64_t*)0x7fff001fef38 = v10970;

    // 0x14040cf86: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x40;
    *(uint8_t*)0x7fff001fedc9 = 0xcf;
    *(uint64_t*)0x7fff001fedc8 = 0x14040cf8b;

    // 0x14040cf93: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x40;
    *(uint8_t*)0x7fff001fef89 = 0xcf;
    *(uint64_t*)0x7fff001fef88 = 0x14040cf97;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef87 = t759;
    *(uint8_t*)0x7fff001fef86 = t760;
    *(uint8_t*)0x7fff001fef85 = t761;
    *(uint8_t*)0x7fff001fef84 = t762;
    *(uint8_t*)0x7fff001fef83 = t763;
    *(uint8_t*)0x7fff001fef82 = t764;
    *(uint8_t*)0x7fff001fef81 = t765;
    *(uint64_t*)0x7fff001fef80 = v11204;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = t766;
    *(uint8_t*)0x7fff001fef7e = t767;
    *(uint8_t*)0x7fff001fef7d = t768;
    *(uint8_t*)0x7fff001fef7c = t769;
    *(uint8_t*)0x7fff001fef7b = t770;
    *(uint8_t*)0x7fff001fef7a = t771;
    *(uint8_t*)0x7fff001fef79 = t772;
    *(uint64_t*)0x7fff001fef78 = v11212;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = t773;
    *(uint8_t*)0x7fff001fef76 = t774;
    *(uint8_t*)0x7fff001fef75 = t775;
    *(uint8_t*)0x7fff001fef74 = t776;
    *(uint8_t*)0x7fff001fef73 = t777;
    *(uint8_t*)0x7fff001fef72 = t778;
    *(uint8_t*)0x7fff001fef71 = t779;
    *(uint64_t*)0x7fff001fef70 = v11244;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = t780;
    *(uint8_t*)0x7fff001fef6e = t781;
    *(uint8_t*)0x7fff001fef6d = t782;
    *(uint8_t*)0x7fff001fef6c = t783;
    *(uint8_t*)0x7fff001fef6b = t784;
    *(uint8_t*)0x7fff001fef6a = t785;
    *(uint8_t*)0x7fff001fef69 = t786;
    *(uint64_t*)0x7fff001fef68 = v11242;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x15;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x14015000c;

    // 0xa58138fe62a09ee2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xa58138fe62a09ee4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xa58138fe62a09ee6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0xa58138fe62a09ee8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0xa58138fe62a09eea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0xa58138fe62a09eec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0xa58138fe62a09eee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0xa58138fe62a09ef0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0xa58138fe62a09ef2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0xa58138fe62a09ef4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0xa58138fe62a09ef6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0xa58138fe62a09ef8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0xa58138fe62a09efa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0xa58138fe62a09efc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0xa58138fe62a09efe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xa58138fe62a09f00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xa58138fe62a09f02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0xa58138fe62a09f04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xa58138fe62a09f06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xa58138fe62a09f08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0xa58138fe62a09f0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xa58138fe62a09f0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xa58138fe62a09f0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0xa58138fe62a09f10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0xa58138fe62a09f12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0xa58138fe62a09f14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0xa58138fe62a09f16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0xa58138fe62a09f18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0xa58138fe62a09f1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0xa58138fe62a09f1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0xa58138fe62a09f1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0xa58138fe62a09f20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0xa58138fe62a09f22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0xa58138fe62a09f24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0xa58138fe62a09f26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0xa58138fe62a09f28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0xa58138fe62a09f2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0xa58138fe62a09f2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0xa58138fe62a09f2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0xa58138fe62a09f30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0xa58138fe62a09f32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;
```
