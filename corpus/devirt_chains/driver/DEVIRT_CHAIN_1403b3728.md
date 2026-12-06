# Devirtualized pseudocode — chain driver_1403b3728

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b3728` |
| seed | `0x502ca0039b6cf742` |
| insns_emulated | `3542` |
| expected_insns | `1074` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf7b5cc74763f547` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 988 |
| raw mem_writes | 6196 |
| stmts after lifting | 2456 |
| constant-only writes before fold | 1261 |
| constant-only writes after fold  | 1261 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 700 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0xf7b5cc74763e27b
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xf7b5cc74763f549
```

## CSE common sub-expressions

```
    t1 = (v3112 & v3097)
    t2 = (v3099 >> 0x18)
    t3 = (v3157 & v3097)
    t4 = zext<?>(v3276)
    t5 = zext<?>(v3306)
    t6 = zext<?>(v3309)
    t7 = zext<?>(v3317)
    t8 = zext<?>(v3325)
    t9 = (v3333 >> 0x1f)
   t10 = zext<?>(v3342)
   t11 = zext<?>(v3347)
   t12 = zext<?>(v3379)
   t13 = (v3409 >> 0x30)
   t14 = (v3564 >> 0x1e)
   t15 = (v3598 << 0x1f)
   t16 = (v3326 | v3608)
   t17 = (v3622 >> 0x3d)
   t18 = zext<?>(v3649)
   t19 = (v3657 >> 0x3e)
   t20 = zext<?>(v3681)
   t21 = concat(extract<63:8>(v3562), 0x0)
   t22 = concat(0x0, extract<7:0>(v3659))
   t23 = zext<?>(v3796)
   t24 = (v3797 << 0x3e)
   t25 = (v3615 & v3806)
   t26 = (v3808 | v3799)
   t27 = (v4369 - v4376)
   t28 = (v4407 - v4376)
   t29 = (v4414 - v4399)
   t30 = (v4430 + v4422)
   t31 = (v4399 + v4376)
   t32 = (v4730 * v4728)
   t33 = (v4546 * v4759)
   t34 = (v4911 * v4909)
   t35 = (v5440 ^ v5438)
   t36 = (v5442 * v5438)
   t37 = (v5453 >> 0x3c)
   t38 = (v5462 >> 0x20)
   t39 = (v5464 >> (zext<64>(extract<7:0>(v5455)) & 0x3f))
   t40 = (v5480 ^ v5478)
   t41 = (v5482 * v5478)
   t42 = (v5493 >> 0x3c)
   t43 = (v5502 >> 0x20)
   t44 = (v5504 >> (zext<64>(extract<7:0>(v5495)) & 0x3f))
   t45 = (v5471 ^ v5449)
   t46 = (v5518 * v5438)
   t47 = (v5511 ^ v5489)
   t48 = (v5529 * v5478)
   t49 = (v5525 ^ v5536)
   t50 = (v5547 ^ v5540)
   t51 = (v5558 ^ v5556)
   t52 = (v5560 * v5556)
   t53 = (v5571 >> 0x3c)
   t54 = (v5580 >> 0x20)
   t55 = (v5582 >> (zext<64>(extract<7:0>(v5573)) & 0x3f))
   t56 = (v5589 ^ v5567)
   t57 = (v5596 * v5556)
   t58 = (v5603 ^ v5536)
   t59 = (v5614 ^ v5607)
   t60 = (v5616 | v5549)
   t61 = concat(0x0, ((v5668 == 1) ? 0x1 : 0x0))
   t62 = (v5674 ^ v5672)
   t63 = (v5687 * v5672)
   t64 = (v5698 >> 0x3c)
   t65 = (v5707 >> 0x20)
   t66 = (v5709 >> (zext<64>(extract<7:0>(v5700)) & 0x3f))
   t67 = (v5716 ^ v5694)
   t68 = (v5723 * v5672)
   t69 = concat(0x0, (0x1 & ((v5668 == 1) ? 0x1 : 0x0)))
   t70 = (v5730 ^ v5536)
   t71 = concat(0x0, ((v5758 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v5765)
   t73 = zext<?>(v5768)
   t74 = (v5791 ^ v5789)
   t75 = (v5793 * v5789)
   t76 = (v5804 >> 0x3c)
   t77 = (v5813 >> 0x20)
   t78 = (v5815 >> (zext<64>(extract<7:0>(v5806)) & 0x3f))
   t79 = (v5822 ^ v5800)
   t80 = (v5829 * v5789)
   t81 = (v5836 ^ v5536)
   t82 = (v5840 - v5847)
   t83 = (v5863 + v5855)
   t84 = (v5865 * v5776)
   t85 = (v5881 ^ v5877)
   t86 = (v5883 * v5877)
   t87 = (v5894 >> 0x3c)
   t88 = (v5903 >> 0x20)
   t89 = (v5905 >> (zext<64>(extract<7:0>(v5896)) & 0x3f))
   t90 = (v5873 + v5847)
   t91 = (v5912 ^ v5890)
   t92 = (v5927 * v5877)
   t93 = (v5940 ^ v5938)
   t94 = (v5944 * v5938)
   t95 = (v5955 >> 0x3c)
   t96 = (v5964 >> 0x20)
   t97 = (v5966 >> (zext<64>(extract<7:0>(v5957)) & 0x3f))
   t98 = (v5973 ^ v5951)
   t99 = (v5980 * v5938)
  t100 = (v5934 ^ v5987)
  t101 = (v5998 ^ v5991)
  t102 = (v5879 ^ v6007)
  t103 = (v6009 * v6007)
  t104 = (v6020 >> 0x3c)
  t105 = (v6029 >> 0x20)
  t106 = (v6031 >> (zext<64>(extract<7:0>(v6022)) & 0x3f))
  t107 = (v6038 ^ v6016)
  t108 = (v6045 * v6007)
  t109 = (v6052 ^ v5987)
  t110 = (v6065 ^ v6063)
  t111 = (v6069 * v6063)
  t112 = (v6080 >> 0x3c)
  t113 = (v6089 >> 0x20)
  t114 = (v6091 >> (zext<64>(extract<7:0>(v6082)) & 0x3f))
  t115 = (v6105 ^ v6056)
  t116 = (v6107 | v6000)
  t117 = (v6098 ^ v6076)
  t118 = (v6121 * v6063)
  t119 = (v6128 ^ v5987)
  t120 = (v6139 ^ v6132)
  t121 = (v6159 - v5919)
  t122 = (v6141 | v6114)
  t123 = concat(0x0, ((v6200 == 1) ? 0x1 : 0x0))
  t124 = (v6208 ^ v6206)
  t125 = (v6210 * v6206)
  t126 = (v6221 >> 0x3c)
  t127 = (v6230 >> 0x20)
  t128 = (v6232 >> (zext<64>(extract<7:0>(v6223)) & 0x3f))
  t129 = zext<?>(v6246)
  t130 = (v6239 ^ v6217)
  t131 = (v6256 * v6206)
  t132 = (v6263 ^ v5987)
  t133 = (v6285 - v5919)
  t134 = (v6287 - v6186)
  t135 = (v6358 + v6295)
  t136 = (v6515 * v6254)
  t137 = (v6303 + v6517)
  t138 = (v6541 + v5919)
  t139 = (v6551 - v6543)
  t140 = (v6714 * v6254)
  t141 = (v6704 - v6722)
  t142 = (v6813 - v5919)
  t143 = (v6841 - v6186)
  t144 = (v6849 - v6517)
  t145 = (v6873 + v6865)
  t146 = (v6543 + v6690)
  t147 = (v6924 | v5631)
  t148 = (v6953 | v6254)
  t149 = (v6962 | v6926)
  t150 = (v6989 * v6991)
  t151 = (v6991 * v6969)
  t152 = (v7014 * v7008)
  t153 = (v7008 * v6987)
  t154 = (v7036 + v4917)
  t155 = (v7061 * v7063)
  t156 = (v7063 * v6969)
  t157 = (v7086 * v7080)
  t158 = (v7080 * v7059)
  t159 = (v7108 + v4736)
  t160 = (v6969 * v4546)
  t161 = (v7148 * v7142)
  t162 = (v7142 * v7170)
  t163 = (v7172 + v4765)
  t164 = (v7195 + v6747)
  t165 = (v6694 - v6267)
  t166 = (v7220 + v7228)
  t167 = (v7255 + v6916)
  t168 = (v7257 + 0xe50)
  t169 = (v7286 * v6926)
  t170 = -(v7294)
  t171 = (v7317 + v7309)
  t172 = (v7309 - v7327)
  t173 = (v7255 + v7342)
  t174 = (v7350 * v6254)
  t175 = (v7342 - v7358)
  t176 = (v7392 + v7384)
  t177 = (v7413 - v7411)
  t178 = -(v7448)
  t179 = -(v7464)
  t180 = -(v4533)
  t181 = (v7620 - v7614)
  t182 = (v7636 * v7644)
  t183 = zext<?>(v7659)
  t184 = zext<?>(v7667)
  t185 = (v7668 | v7603)
  t186 = (v7675 * v7415)
  t187 = (v7682 + v7442)
  t188 = (v7797 * v7790)
  t189 = (v7803 + v7799)
  t190 = (v7805 * v2807)
  t191 = -(v7830)
  t192 = (v7650 * v7832)
  t193 = (v7830 + v7840)
  t194 = (v7852 - v7840)
  t195 = (v7832 - v7840)
  t196 = (v7844 + v7872)
  t197 = (v7862 - v7872)
  t198 = (v7884 * v7603)
  t199 = (v7892 + v7876)
  t200 = (v7915 + v6993)
  t201 = (v7962 | v6254)
  t202 = (v7952 + v7646)
  t203 = -(v7646)
  t204 = (v7984 * v7992)
  t205 = (v7999 + v7976)
  t206 = (v8022 + v7065)
  t207 = (v8076 * v4546)
  t208 = (v8087 + v8083)
  t209 = (v8122 + v6722)
  t210 = (v8140 + v8138)
  t211 = (v8169 + v8118)
  t212 = (v8179 + v8171)
  t213 = (v8259 + v7294)
  t214 = (v8267 + v7327)
  t215 = (v8275 + v7358)
  t216 = (v8299 + v8291)
  t217 = (v8301 + v7259)
  t218 = extract<63:56>(v2048)
  t219 = extract<55:48>(v2048)
  t220 = extract<47:40>(v2048)
  t221 = extract<39:32>(v2048)
  t222 = extract<31:24>(v2048)
  t223 = extract<23:16>(v2048)
  t224 = extract<15:8>(v2048)
  t225 = extract<63:56>(v2050)
  t226 = extract<55:48>(v2050)
  t227 = extract<47:40>(v2050)
  t228 = extract<39:32>(v2050)
  t229 = extract<31:24>(v2050)
  t230 = extract<23:16>(v2050)
  t231 = extract<15:8>(v2050)
  t232 = extract<63:56>(v2054)
  t233 = extract<55:48>(v2054)
  t234 = extract<47:40>(v2054)
  t235 = extract<39:32>(v2054)
  t236 = extract<31:24>(v2054)
  t237 = extract<23:16>(v2054)
  t238 = extract<15:8>(v2054)
  t239 = extract<63:56>(v2058)
  t240 = extract<55:48>(v2058)
  t241 = extract<47:40>(v2058)
  t242 = extract<39:32>(v2058)
  t243 = extract<31:24>(v2058)
  t244 = extract<23:16>(v2058)
  t245 = extract<15:8>(v2058)
  t246 = extract<63:56>(v2056)
  t247 = extract<55:48>(v2056)
  t248 = extract<47:40>(v2056)
  t249 = extract<39:32>(v2056)
  t250 = extract<31:24>(v2056)
  t251 = extract<23:16>(v2056)
  t252 = extract<15:8>(v2056)
  t253 = extract<63:56>(v2051)
  t254 = extract<55:48>(v2051)
  t255 = extract<47:40>(v2051)
  t256 = extract<39:32>(v2051)
  t257 = extract<31:24>(v2051)
  t258 = extract<23:16>(v2051)
  t259 = extract<15:8>(v2051)
  t260 = extract<63:56>(v2053)
  t261 = extract<55:48>(v2053)
  t262 = extract<47:40>(v2053)
  t263 = extract<39:32>(v2053)
  t264 = extract<31:24>(v2053)
  t265 = extract<23:16>(v2053)
  t266 = extract<15:8>(v2053)
  t267 = extract<63:56>(v2055)
  t268 = extract<55:48>(v2055)
  t269 = extract<47:40>(v2055)
  t270 = extract<39:32>(v2055)
  t271 = extract<31:24>(v2055)
  t272 = extract<23:16>(v2055)
  t273 = extract<15:8>(v2055)
  t274 = extract<63:56>(v2057)
  t275 = extract<55:48>(v2057)
  t276 = extract<47:40>(v2057)
  t277 = extract<39:32>(v2057)
  t278 = extract<31:24>(v2057)
  t279 = extract<23:16>(v2057)
  t280 = extract<15:8>(v2057)
  t281 = extract<63:56>(v2403)
  t282 = extract<55:48>(v2403)
  t283 = extract<47:40>(v2403)
  t284 = extract<39:32>(v2403)
  t285 = extract<31:24>(v2403)
  t286 = extract<23:16>(v2403)
  t287 = extract<15:8>(v2403)
  t288 = extract<63:56>(v2059)
  t289 = extract<55:48>(v2059)
  t290 = extract<47:40>(v2059)
  t291 = extract<39:32>(v2059)
  t292 = extract<31:24>(v2059)
  t293 = extract<23:16>(v2059)
  t294 = extract<15:8>(v2059)
  t295 = extract<63:56>(v2049)
  t296 = extract<55:48>(v2049)
  t297 = extract<47:40>(v2049)
  t298 = extract<39:32>(v2049)
  t299 = extract<31:24>(v2049)
  t300 = extract<23:16>(v2049)
  t301 = extract<15:8>(v2049)
  t302 = extract<63:56>(v2805)
  t303 = extract<55:48>(v2805)
  t304 = extract<47:40>(v2805)
  t305 = extract<39:32>(v2805)
  t306 = extract<31:24>(v2805)
  t307 = extract<23:16>(v2805)
  t308 = extract<15:8>(v2805)
  t309 = extract<63:56>(v3263)
  t310 = extract<55:48>(v3263)
  t311 = extract<47:40>(v3263)
  t312 = extract<39:32>(v3263)
  t313 = extract<31:24>(v3263)
  t314 = extract<23:16>(v3263)
  t315 = extract<15:8>(v3263)
  t316 = extract<31:0>(v3263)
  t317 = (v3306 & 0x7fffffff)
  t318 = (v3276 & 0x7fffffff)
  t319 = extract<31:0>(v3335)
  t320 = (v3342 & 0x7fffffff)
  t321 = extract<31:24>(v3347)
  t322 = extract<23:16>(v3347)
  t323 = extract<15:8>(v3347)
  t324 = (v3379 & 0x7fffffff)
  t325 = extract<7:0>(v3659)
  t326 = zext<?>(v3795)
  t327 = extract<63:56>(v3815)
  t328 = extract<55:48>(v3815)
  t329 = extract<47:40>(v3815)
  t330 = extract<39:32>(v3815)
  t331 = extract<31:24>(v3815)
  t332 = extract<23:16>(v3815)
  t333 = extract<15:8>(v3815)
  t334 = extract<63:56>(v4378)
  t335 = extract<55:48>(v4378)
  t336 = extract<47:40>(v4378)
  t337 = extract<39:32>(v4378)
  t338 = extract<31:24>(v4378)
  t339 = extract<23:16>(v4378)
  t340 = extract<15:8>(v4378)
  t341 = extract<63:56>(v4477)
  t342 = extract<55:48>(v4477)
  t343 = extract<47:40>(v4477)
  t344 = extract<39:32>(v4477)
  t345 = extract<31:24>(v4477)
  t346 = extract<23:16>(v4477)
  t347 = extract<15:8>(v4477)
  t348 = extract<63:56>(v4507)
  t349 = extract<55:48>(v4507)
  t350 = extract<47:40>(v4507)
  t351 = extract<39:32>(v4507)
  t352 = extract<31:24>(v4507)
  t353 = extract<23:16>(v4507)
  t354 = extract<15:8>(v4507)
  t355 = extract<63:56>(v4520)
  t356 = extract<55:48>(v4520)
  t357 = extract<47:40>(v4520)
  t358 = extract<39:32>(v4520)
  t359 = extract<31:24>(v4520)
  t360 = extract<23:16>(v4520)
  t361 = extract<15:8>(v4520)
  t362 = extract<63:56>(v4533)
  t363 = extract<55:48>(v4533)
  t364 = extract<47:40>(v4533)
  t365 = extract<39:32>(v4533)
  t366 = extract<31:24>(v4533)
  t367 = extract<23:16>(v4533)
  t368 = extract<15:8>(v4533)
  t369 = extract<63:56>(v4546)
  t370 = extract<55:48>(v4546)
  t371 = extract<47:40>(v4546)
  t372 = extract<39:32>(v4546)
  t373 = extract<31:24>(v4546)
  t374 = extract<23:16>(v4546)
  t375 = extract<15:8>(v4546)
  t376 = extract<63:56>(v4454)
  t377 = extract<55:48>(v4454)
  t378 = extract<47:40>(v4454)
  t379 = extract<39:32>(v4454)
  t380 = extract<31:24>(v4454)
  t381 = extract<23:16>(v4454)
  t382 = extract<15:8>(v4454)
  t383 = extract<63:56>(v4736)
  t384 = extract<55:48>(v4736)
  t385 = extract<47:40>(v4736)
  t386 = extract<39:32>(v4736)
  t387 = extract<31:24>(v4736)
  t388 = extract<23:16>(v4736)
  t389 = extract<15:8>(v4736)
  t390 = extract<63:56>(v4765)
  t391 = extract<55:48>(v4765)
  t392 = extract<47:40>(v4765)
  t393 = extract<39:32>(v4765)
  t394 = extract<31:24>(v4765)
  t395 = extract<23:16>(v4765)
  t396 = extract<15:8>(v4765)
  t397 = extract<63:56>(v4917)
  t398 = extract<55:48>(v4917)
  t399 = extract<47:40>(v4917)
  t400 = extract<39:32>(v4917)
  t401 = extract<31:24>(v4917)
  t402 = extract<23:16>(v4917)
  t403 = extract<15:8>(v4917)
  t404 = extract<63:56>(v4505)
  t405 = extract<55:48>(v4505)
  t406 = extract<47:40>(v4505)
  t407 = extract<39:32>(v4505)
  t408 = extract<31:24>(v4505)
  t409 = extract<23:16>(v4505)
  t410 = extract<15:8>(v4505)
  t411 = (v5743 - v5750)
  t412 = (0x1 & ((v5668 == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v5764)
  t414 = (extract<31:0>(v5762) & v5765)
  t415 = extract<63:56>(v5769)
  t416 = extract<55:48>(v5769)
  t417 = extract<47:40>(v5769)
  t418 = extract<39:32>(v5769)
  t419 = extract<31:24>(v5768)
  t420 = extract<23:16>(v5768)
  t421 = extract<15:8>(v5768)
  t422 = (extract<31:0>(v6204) & 0x1)
  t423 = extract<63:56>(v6267)
  t424 = extract<55:48>(v6267)
  t425 = extract<47:40>(v6267)
  t426 = extract<39:32>(v6267)
  t427 = extract<31:24>(v6267)
  t428 = extract<23:16>(v6267)
  t429 = extract<15:8>(v6267)
  t430 = extract<63:56>(v6186)
  t431 = extract<55:48>(v6186)
  t432 = extract<47:40>(v6186)
  t433 = extract<39:32>(v6186)
  t434 = extract<31:24>(v6186)
  t435 = extract<23:16>(v6186)
  t436 = extract<15:8>(v6186)
  t437 = extract<63:56>(v6517)
  t438 = extract<55:48>(v6517)
  t439 = extract<47:40>(v6517)
  t440 = extract<39:32>(v6517)
  t441 = extract<31:24>(v6517)
  t442 = extract<23:16>(v6517)
  t443 = extract<15:8>(v6517)
  t444 = extract<63:56>(v6722)
  t445 = extract<55:48>(v6722)
  t446 = extract<47:40>(v6722)
  t447 = extract<39:32>(v6722)
  t448 = extract<31:24>(v6722)
  t449 = extract<23:16>(v6722)
  t450 = extract<15:8>(v6722)
  t451 = extract<63:56>(v6926)
  t452 = extract<55:48>(v6926)
  t453 = extract<47:40>(v6926)
  t454 = extract<39:32>(v6926)
  t455 = extract<31:24>(v6926)
  t456 = extract<23:16>(v6926)
  t457 = extract<15:8>(v6926)
  t458 = extract<63:56>(v6993)
  t459 = extract<55:48>(v6993)
  t460 = extract<47:40>(v6993)
  t461 = extract<39:32>(v6993)
  t462 = extract<31:24>(v6993)
  t463 = extract<23:16>(v6993)
  t464 = extract<15:8>(v6993)
  t465 = extract<63:56>(v7021)
  t466 = extract<55:48>(v7021)
  t467 = extract<47:40>(v7021)
  t468 = extract<39:32>(v7021)
  t469 = extract<31:24>(v7021)
  t470 = extract<23:16>(v7021)
  t471 = extract<15:8>(v7021)
  t472 = extract<63:56>(v7040)
  t473 = extract<55:48>(v7040)
  t474 = extract<47:40>(v7040)
  t475 = extract<39:32>(v7040)
  t476 = extract<31:24>(v7040)
  t477 = extract<23:16>(v7040)
  t478 = extract<15:8>(v7040)
  t479 = extract<63:56>(v7065)
  t480 = extract<55:48>(v7065)
  t481 = extract<47:40>(v7065)
  t482 = extract<39:32>(v7065)
  t483 = extract<31:24>(v7065)
  t484 = extract<23:16>(v7065)
  t485 = extract<15:8>(v7065)
  t486 = extract<63:56>(v7093)
  t487 = extract<55:48>(v7093)
  t488 = extract<47:40>(v7093)
  t489 = extract<39:32>(v7093)
  t490 = extract<31:24>(v7093)
  t491 = extract<23:16>(v7093)
  t492 = extract<15:8>(v7093)
  t493 = extract<63:56>(v7112)
  t494 = extract<55:48>(v7112)
  t495 = extract<47:40>(v7112)
  t496 = extract<39:32>(v7112)
  t497 = extract<31:24>(v7112)
  t498 = extract<23:16>(v7112)
  t499 = extract<15:8>(v7112)
  t500 = extract<63:56>(v6969)
  t501 = extract<55:48>(v6969)
  t502 = extract<47:40>(v6969)
  t503 = extract<39:32>(v6969)
  t504 = extract<31:24>(v6969)
  t505 = extract<23:16>(v6969)
  t506 = extract<15:8>(v6969)
  t507 = extract<63:56>(v7155)
  t508 = extract<55:48>(v7155)
  t509 = extract<47:40>(v7155)
  t510 = extract<39:32>(v7155)
  t511 = extract<31:24>(v7155)
  t512 = extract<23:16>(v7155)
  t513 = extract<15:8>(v7155)
  t514 = extract<63:56>(v7176)
  t515 = extract<55:48>(v7176)
  t516 = extract<47:40>(v7176)
  t517 = extract<39:32>(v7176)
  t518 = extract<31:24>(v7176)
  t519 = extract<23:16>(v7176)
  t520 = extract<15:8>(v7176)
  t521 = extract<63:56>(v7236)
  t522 = extract<55:48>(v7236)
  t523 = extract<47:40>(v7236)
  t524 = extract<39:32>(v7236)
  t525 = extract<31:24>(v7236)
  t526 = extract<23:16>(v7236)
  t527 = extract<15:8>(v7236)
  t528 = extract<63:56>(v7259)
  t529 = extract<55:48>(v7259)
  t530 = extract<47:40>(v7259)
  t531 = extract<39:32>(v7259)
  t532 = extract<31:24>(v7259)
  t533 = extract<23:16>(v7259)
  t534 = extract<15:8>(v7259)
  t535 = extract<63:56>(v7294)
  t536 = extract<55:48>(v7294)
  t537 = extract<47:40>(v7294)
  t538 = extract<39:32>(v7294)
  t539 = extract<31:24>(v7294)
  t540 = extract<23:16>(v7294)
  t541 = extract<15:8>(v7294)
  t542 = extract<63:56>(v7327)
  t543 = extract<55:48>(v7327)
  t544 = extract<47:40>(v7327)
  t545 = extract<39:32>(v7327)
  t546 = extract<31:24>(v7327)
  t547 = extract<23:16>(v7327)
  t548 = extract<15:8>(v7327)
  t549 = extract<63:56>(v7358)
  t550 = extract<55:48>(v7358)
  t551 = extract<47:40>(v7358)
  t552 = extract<39:32>(v7358)
  t553 = extract<31:24>(v7358)
  t554 = extract<23:16>(v7358)
  t555 = extract<15:8>(v7358)
  t556 = extract<63:56>(v6254)
  t557 = extract<55:48>(v6254)
  t558 = extract<47:40>(v6254)
  t559 = extract<39:32>(v6254)
  t560 = extract<31:24>(v6246)
  t561 = extract<23:16>(v6246)
  t562 = extract<15:8>(v6246)
  t563 = (0x8 & extract<31:0>(v7650))
  t564 = (v7659 & 0x1)
  t565 = extract<63:56>(v7688)
  t566 = extract<55:48>(v7688)
  t567 = extract<47:40>(v7688)
  t568 = extract<39:32>(v7688)
  t569 = extract<31:24>(v7688)
  t570 = extract<23:16>(v7688)
  t571 = extract<15:8>(v7688)
  t572 = extract<63:56>(v7701)
  t573 = extract<55:48>(v7701)
  t574 = extract<47:40>(v7701)
  t575 = extract<39:32>(v7701)
  t576 = extract<31:24>(v7701)
  t577 = extract<23:16>(v7701)
  t578 = extract<15:8>(v7701)
  t579 = extract<63:56>(v7739)
  t580 = extract<55:48>(v7739)
  t581 = extract<47:40>(v7739)
  t582 = extract<39:32>(v7739)
  t583 = extract<31:24>(v7739)
  t584 = extract<23:16>(v7739)
  t585 = extract<15:8>(v7739)
  t586 = extract<63:56>(v7758)
  t587 = extract<55:48>(v7758)
  t588 = extract<47:40>(v7758)
  t589 = extract<39:32>(v7758)
  t590 = extract<31:24>(v7758)
  t591 = extract<23:16>(v7758)
  t592 = extract<15:8>(v7758)
  t593 = extract<63:56>(v7813)
  t594 = extract<55:48>(v7813)
  t595 = extract<47:40>(v7813)
  t596 = extract<39:32>(v7813)
  t597 = extract<31:24>(v7813)
  t598 = extract<23:16>(v7813)
  t599 = extract<15:8>(v7813)
  t600 = extract<63:56>(v7896)
  t601 = extract<55:48>(v7896)
  t602 = extract<47:40>(v7896)
  t603 = extract<39:32>(v7896)
  t604 = extract<31:24>(v7896)
  t605 = extract<23:16>(v7896)
  t606 = extract<15:8>(v7896)
  t607 = extract<63:56>(v7927)
  t608 = extract<55:48>(v7927)
  t609 = extract<47:40>(v7927)
  t610 = extract<39:32>(v7927)
  t611 = extract<31:24>(v7927)
  t612 = extract<23:16>(v7927)
  t613 = extract<15:8>(v7927)
  t614 = extract<63:56>(v8003)
  t615 = extract<55:48>(v8003)
  t616 = extract<47:40>(v8003)
  t617 = extract<39:32>(v8003)
  t618 = extract<31:24>(v8003)
  t619 = extract<23:16>(v8003)
  t620 = extract<15:8>(v8003)
  t621 = extract<63:56>(v8034)
  t622 = extract<55:48>(v8034)
  t623 = extract<47:40>(v8034)
  t624 = extract<39:32>(v8034)
  t625 = extract<31:24>(v8034)
  t626 = extract<23:16>(v8034)
  t627 = extract<15:8>(v8034)
  t628 = extract<63:56>(v8055)
  t629 = extract<55:48>(v8055)
  t630 = extract<47:40>(v8055)
  t631 = extract<39:32>(v8055)
  t632 = extract<31:24>(v8055)
  t633 = extract<23:16>(v8055)
  t634 = extract<15:8>(v8055)
  t635 = extract<63:56>(v8099)
  t636 = extract<55:48>(v8099)
  t637 = extract<47:40>(v8099)
  t638 = extract<39:32>(v8099)
  t639 = extract<31:24>(v8099)
  t640 = extract<23:16>(v8099)
  t641 = extract<15:8>(v8099)
  t642 = extract<63:56>(v8150)
  t643 = extract<55:48>(v8150)
  t644 = extract<47:40>(v8150)
  t645 = extract<39:32>(v8150)
  t646 = extract<31:24>(v8150)
  t647 = extract<23:16>(v8150)
  t648 = extract<15:8>(v8150)
  t649 = extract<63:56>(v8189)
  t650 = extract<55:48>(v8189)
  t651 = extract<47:40>(v8189)
  t652 = extract<39:32>(v8189)
  t653 = extract<31:24>(v8189)
  t654 = extract<23:16>(v8189)
  t655 = extract<15:8>(v8189)
  t656 = extract<7:0>(v8375)
  t657 = (0x2 * extract<7:0>(v8375))
  t658 = (0x3 * extract<7:0>(v8375))
  t659 = (0x4 * extract<7:0>(v8375))
  t660 = (0x5 * extract<7:0>(v8375))
  t661 = (0x6 * extract<7:0>(v8375))
  t662 = (0x7 * extract<7:0>(v8375))
  t663 = (0x8 * extract<7:0>(v8375))
  t664 = (0x9 * extract<7:0>(v8375))
  t665 = (0xa * extract<7:0>(v8375))
  t666 = (0xb * extract<7:0>(v8375))
  t667 = (0xc * extract<7:0>(v8375))
  t668 = (0xd * extract<7:0>(v8375))
  t669 = (0xe * extract<7:0>(v8375))
  t670 = (0xf * extract<7:0>(v8375))
  t671 = (0x10 * extract<7:0>(v8375))
  t672 = (0x11 * extract<7:0>(v8375))
  t673 = (0x12 * extract<7:0>(v8375))
  t674 = (0x13 * extract<7:0>(v8375))
  t675 = (0x14 * extract<7:0>(v8375))
  t676 = (0x15 * extract<7:0>(v8375))
  t677 = (0x16 * extract<7:0>(v8375))
  t678 = (0x17 * extract<7:0>(v8375))
  t679 = (0x18 * extract<7:0>(v8375))
  t680 = (0x19 * extract<7:0>(v8375))
  t681 = (0x1a * extract<7:0>(v8375))
  t682 = (0x1b * extract<7:0>(v8375))
  t683 = (0x1c * extract<7:0>(v8375))
  t684 = (0x1d * extract<7:0>(v8375))
  t685 = (0x1e * extract<7:0>(v8375))
  t686 = (0x1f * extract<7:0>(v8375))
  t687 = (0x20 * extract<7:0>(v8375))
  t688 = (0x21 * extract<7:0>(v8375))
  t689 = (0x22 * extract<7:0>(v8375))
  t690 = (0x23 * extract<7:0>(v8375))
  t691 = (0x24 * extract<7:0>(v8375))
  t692 = (0x25 * extract<7:0>(v8375))
  t693 = (0x26 * extract<7:0>(v8375))
  t694 = (0x27 * extract<7:0>(v8375))
  t695 = (0x28 * extract<7:0>(v8375))
  t696 = (0x29 * extract<7:0>(v8375))
  t697 = (0x2a * extract<7:0>(v8375))
  t698 = (0x2b * extract<7:0>(v8375))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423b8ea0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ffe7ec: mov rbp, rsp
    rbp = v2783;

    // 0x141ffe7f6: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141ffe7fe: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141ffe806: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x141ffe83d: mov rdi, rdx
    rdi = v2807;

    // 0x141ffe857: imul r10, r8
    r10 = v2883;

    // 0x141ffe8a9: imul rax, rdx
    rax = v2977;

    // 0x141ffe8bf: mov r8, rdx
    r8 = v3006;

    // 0x141ffe8e6: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141ffe8f8: add r10, rdx
    r10 = v3070;

    // 0x141ffe904: mov rdi, rsi
    rdi = v2805;

    // 0x141ffe90e: mov r11, rsi
    r11 = v2805;

    // 0x141ffe911: and r11, rcx
    r11 = t1;

    // 0x141ffe914: mov r10, r9
    r10 = v3056;

    // 0x141ffe91e: mov r15, r9
    r15 = v3056;

    // 0x141ffe92b: shr rdi, 0x18
    rdi = t2;

    // 0x141ffe92f: and rdi, rcx
    rdi = t3;

    // 0x141ffe932: mov rax, r15
    rax = v3136;

    // 0x141ffe93d: mov r14, r10
    r14 = v3150;

    // 0x141ffe944: mov rcx, r14
    rcx = v3190;

    // 0x141ffe94b: add rcx, rax
    rcx = v3173;

    // 0x141ffe94e: mov rax, r12
    rax = v2673;

    // 0x141ffe958: mov r12, r15
    r12 = v3136;

    // 0x141ffe95f: mov rsi, r12
    rsi = v3226;

    // 0x141ffe966: add rsi, rcx
    rsi = v3203;

    // 0x141ffe979: mov rbx, qword ptr [rax + 0x50]
    rbx = v2054;

    // 0x141ffe984: lea r9d, [rsi + rbx]
    r9 = t4;

    // 0x141ffe98c: mov eax, r9d
    rax = t4;

    // 0x141ffe98f: sub r9d, esi
    r9 = t4;

    // 0x141ffe998: mov esi, ebx
    rsi = t5;

    // 0x141ffe99a: and esi, r8d
    rsi = t6;

    // 0x141ffe99d: and eax, r8d
    rax = t7;

    // 0x141ffe9a0: and r9d, r8d
    r9 = t8;

    // 0x141ffe9a3: mov r8, rbx
    r8 = v3263;

    // 0x141ffe9a6: shr r8, 0x1f
    r8 = t9;

    // 0x141ffe9aa: mov ebx, r8d
    rbx = t10;

    // 0x141ffe9b3: and ebx, r13d
    rbx = t11;

    // 0x141ffe9c0: add r8d, ebx
    r8 = t12;

    // 0x141ffe9d0: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2805;

    // 0x141ffe9d7: shr rdi, 0x30
    rdi = t13;

    // 0x141ffe9df: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3056;

    // 0x141ffe9ee: mov r11, rdx
    r11 = v3256;

    // 0x141ffea2b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3263;

    // 0x141ffea32: mov rcx, rdi
    rcx = v3562;

    // 0x141ffea35: shr rcx, 0x1e
    rcx = t14;

    // 0x141ffea3d: mov ecx, r8d
    rcx = t12;

    // 0x141ffea40: sub ecx, edx
    rcx = t12;

    // 0x141ffea42: add ecx, r11d
    rcx = t12;

    // 0x141ffea45: mov r10d, ecx
    r10 = t12;

    // 0x141ffea48: shl rcx, 0x1f
    rcx = t15;

    // 0x141ffea4c: or r9, rcx
    r9 = t16;

    // 0x141ffea4f: mov r14, rdi
    r14 = v3562;

    // 0x141ffea52: shr r14, 0x3d
    r14 = t17;

    // 0x141ffea64: and r10d, r15d
    r10 = t18;

    // 0x141ffea67: mov rax, rdi
    rax = v3562;

    // 0x141ffea6a: shr rax, 0x3e
    rax = t19;

    // 0x141ffea71: add r8d, r11d
    r8 = t12;

    // 0x141ffea74: and r8d, r15d
    r8 = t20;

    // 0x141ffea7b: seta dil
    rdi = t21;

    // 0x141ffea96: seta dil
    rdi = t21;

    // 0x141ffeaac: add cl, al
    rcx = t22;

    // 0x141ffeaae: add cl, bl
    rcx = t22;

    // 0x141ffeab0: sub cl, sil
    rcx = t22;

    // 0x141ffeab3: movzx eax, cl
    rax = t23;

    // 0x141ffeab6: shl rax, 0x3e
    rax = t24;

    // 0x141ffeac4: and r9, rcx
    r9 = t25;

    // 0x141ffeac7: or r9, rax
    r9 = t26;

    // 0x141ffead6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3056;

    // 0x141ffeadd: mov rcx, rsi
    rcx = v3835;

    // 0x141ffeae3: mov r14, rsi
    r14 = v3835;

    // 0x141ffeae6: mov r13, rsi
    r13 = v3835;

    // 0x141ffeaf7: mov r11, r10
    r11 = v3864;

    // 0x141ffeb05: add r11, rax
    r11 = v3877;

    // 0x141ffeb0f: mov rdi, r8
    rdi = v3889;

    // 0x141ffeb16: add rdi, r11
    rdi = v3881;

    // 0x141ffeb6f: mov r15, r13
    r15 = v3848;

    // 0x141ffeb98: mov r10, rsi
    r10 = v3919;

    // 0x141ffec38: or rdx, rax
    rdx = v4353;

    // 0x141ffec3b: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3815;

    // 0x141ffec42: sub rdx, r9
    rdx = t27;

    // 0x141ffec4c: mov rax, rdx
    rax = v4378;

    // 0x141ffec4f: imul rax, qword ptr [rbp - 8]
    rax = v4397;

    // 0x141ffec5e: mov r12, qword ptr [rbp - 0x38]
    r12 = v2809;

    // 0x141ffec65: sub rcx, r9
    rcx = t28;

    // 0x141ffec68: sub rcx, rax
    rcx = t29;

    // 0x141ffec75: add rdx, rcx
    rdx = t30;

    // 0x141ffec78: add rax, r9
    rax = t31;

    // 0x141ffec7b: mov r15, qword ptr [rbp - 0x50]
    r15 = v3006;

    // 0x141ffec83: add rdx, rax
    rdx = v4440;

    // 0x141ffec86: mov rax, qword ptr [rbp - 0xe8]
    rax = v2673;

    // 0x141ffec8d: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141ffec97: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141ffeca6: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x141ffecb4: mov r14, qword ptr [rax + 0xf8]
    r14 = v2053;

    // 0x141ffecbb: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x141ffecc9: mov r10, qword ptr [rax + 0x120]
    r10 = v2057;

    // 0x141ffecd4: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141ffece2: mov r9, qword ptr [rax + 0x158]
    r9 = v2059;

    // 0x141ffecf0: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x141ffed08: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3078;

    // 0x141ffed1d: mov rax, qword ptr [rbp - 0x108]
    rax = v2807;

    // 0x141ffedaf: mov rdx, r10
    rdx = v4520;

    // 0x141ffedb2: imul rdx, r8
    rdx = t32;

    // 0x141ffedb6: add rdx, qword ptr [rsi + r11]
    rdx = v4732;

    // 0x141ffedcf: imul r9, rdx
    r9 = t33;

    // 0x141ffedd3: add r9, qword ptr [rdi + r11]
    r9 = v4761;

    // 0x141ffee32: mov r13, r9
    r13 = v4857;

    // 0x141ffee53: mov rsi, r11
    rsi = v4598;

    // 0x141ffee5a: mov r11, r15
    r11 = v4448;

    // 0x141ffee67: mov rcx, r14
    rcx = v4505;

    // 0x141ffee6a: imul rcx, rdx
    rcx = t34;

    // 0x141ffee6e: add rcx, qword ptr [rdi + rsi]
    rcx = v4913;

    // 0x141ffee93: mov r15, rax
    r15 = v4955;

    // 0x141ffeea0: mov rsi, rbx
    rsi = v4490;

    // 0x141ffeeaa: mov rcx, rsi
    rcx = v4976;

    // 0x141ffeeb1: mov rdx, rsi
    rdx = v4976;

    // 0x141ffeec5: mov r8, rbx
    r8 = v4490;

    // 0x141ffeecf: mov rcx, r8
    rcx = v5016;

    // 0x141ffeed6: mov r9, r8
    r9 = v5016;

    // 0x141ffeef8: mov rsi, rbx
    rsi = v4490;

    // 0x141ffef02: mov rcx, rsi
    rcx = v5078;

    // 0x141ffef09: mov r8, rsi
    r8 = v5078;

    // 0x141ffef64: mov r8, rbx
    r8 = v4490;

    // 0x141ffef75: mov rcx, r8
    rcx = v5234;

    // 0x141ffef7c: mov r9, r8
    r9 = v5234;

    // 0x141ffefba: mov r8, rbx
    r8 = v4490;

    // 0x141ffefc4: mov rcx, r8
    rcx = v5337;

    // 0x141ffefcb: mov r9, r8
    r9 = v5337;

    // 0x141ffefff: mov rbx, rcx
    rbx = v5418;

    // 0x141fff013: mov r8, r14
    r8 = v4505;

    // 0x141fff016: xor r8, rdi
    r8 = t35;

    // 0x141fff019: imul r8, rdi
    r8 = t36;

    // 0x141fff01d: mov rcx, r8
    rcx = v5449;

    // 0x141fff020: shr rcx, 0x3c
    rcx = t37;

    // 0x141fff024: mov rsi, r8
    rsi = v5449;

    // 0x141fff027: shr rsi, 0x20
    rsi = t38;

    // 0x141fff02b: shr rsi, cl
    rsi = t39;

    // 0x141fff038: mov r10, r14
    r10 = v4505;

    // 0x141fff03b: xor r10, r9
    r10 = t40;

    // 0x141fff03e: imul r10, r9
    r10 = t41;

    // 0x141fff042: mov rcx, r10
    rcx = v5489;

    // 0x141fff045: shr rcx, 0x3c
    rcx = t42;

    // 0x141fff049: mov rdx, r10
    rdx = v5489;

    // 0x141fff04c: shr rdx, 0x20
    rdx = t43;

    // 0x141fff050: shr rdx, cl
    rdx = t44;

    // 0x141fff053: xor rsi, r8
    rsi = t45;

    // 0x141fff056: imul rsi, rdi
    rsi = t46;

    // 0x141fff05a: xor rdx, r10
    rdx = t47;

    // 0x141fff05d: imul rdx, r9
    rdx = t48;

    // 0x141fff061: xor rsi, rdx
    rsi = t49;

    // 0x141fff06e: xor rdi, rsi
    rdi = t50;

    // 0x141fff07b: mov r8, r14
    r8 = v4505;

    // 0x141fff07e: xor r8, rsi
    r8 = t51;

    // 0x141fff081: imul r8, rsi
    r8 = t52;

    // 0x141fff085: mov rcx, r8
    rcx = v5567;

    // 0x141fff088: shr rcx, 0x3c
    rcx = t53;

    // 0x141fff08c: mov r9, r8
    r9 = v5567;

    // 0x141fff08f: shr r9, 0x20
    r9 = t54;

    // 0x141fff093: shr r9, cl
    r9 = t55;

    // 0x141fff096: xor r9, r8
    r9 = t56;

    // 0x141fff099: imul r9, rsi
    r9 = t57;

    // 0x141fff09d: xor r9, rdx
    r9 = t58;

    // 0x141fff0aa: xor rcx, r9
    rcx = t59;

    // 0x141fff0b4: mov r10, qword ptr [rbp - 0x28]
    r10 = v2837;

    // 0x141fff0c9: sub rsi, rax
    rsi = v5649;

    // 0x141fff0cc: imul rsi, r8
    rsi = v5651;

    // 0x141fff0d0: or rcx, rdi
    rcx = t60;

    // 0x141fff0d3: sete bl
    rbx = t61;

    // 0x141fff0e0: mov r8, r14
    r8 = v4505;

    // 0x141fff0e7: xor r8, rdi
    r8 = t62;

    // 0x141fff0ea: imul r8, rdi
    r8 = t63;

    // 0x141fff0ee: mov rcx, r8
    rcx = v5694;

    // 0x141fff0f1: shr rcx, 0x3c
    rcx = t64;

    // 0x141fff0f5: mov r9, r8
    r9 = v5694;

    // 0x141fff0f8: shr r9, 0x20
    r9 = t65;

    // 0x141fff0fc: shr r9, cl
    r9 = t66;

    // 0x141fff0ff: xor r9, r8
    r9 = t67;

    // 0x141fff102: imul r9, rdi
    r9 = t68;

    // 0x141fff106: mov rdi, r10
    rdi = v5629;

    // 0x141fff109: and dil, bl
    rdi = t69;

    // 0x141fff10c: xor r9, rdx
    r9 = t70;

    // 0x141fff122: sete r8b
    r8 = t71;

    // 0x141fff126: movzx ecx, dil
    rcx = t72;

    // 0x141fff12a: and r8d, ecx
    r8 = t73;

    // 0x141fff12d: mov r10, r8
    r10 = v5769;

    // 0x141fff13e: mov r8, r14
    r8 = v4505;

    // 0x141fff141: xor r8, rdi
    r8 = t74;

    // 0x141fff144: imul r8, rdi
    r8 = t75;

    // 0x141fff148: mov rcx, r8
    rcx = v5800;

    // 0x141fff14b: shr rcx, 0x3c
    rcx = t76;

    // 0x141fff14f: mov r9, r8
    r9 = v5800;

    // 0x141fff152: shr r9, 0x20
    r9 = t77;

    // 0x141fff156: shr r9, cl
    r9 = t78;

    // 0x141fff159: xor r9, r8
    r9 = t79;

    // 0x141fff15c: imul r9, rdi
    r9 = t80;

    // 0x141fff160: xor r9, rdx
    r9 = t81;

    // 0x141fff163: add rsi, rax
    rsi = v5659;

    // 0x141fff166: sub r9, rsi
    r9 = t82;

    // 0x141fff173: add r13, r9
    r13 = t83;

    // 0x141fff176: imul r13, r10
    r13 = t84;

    // 0x141fff184: mov r8, qword ptr [rbp - 0x98]
    r8 = v3263;

    // 0x141fff18b: mov rdx, r8
    rdx = v5879;

    // 0x141fff18e: xor rdx, rax
    rdx = t85;

    // 0x141fff191: imul rdx, rax
    rdx = t86;

    // 0x141fff195: mov rcx, rdx
    rcx = v5890;

    // 0x141fff198: shr rcx, 0x3c
    rcx = t87;

    // 0x141fff19c: mov rdi, rdx
    rdi = v5890;

    // 0x141fff19f: shr rdi, 0x20
    rdi = t88;

    // 0x141fff1a3: shr rdi, cl
    rdi = t89;

    // 0x141fff1a6: add r13, rsi
    r13 = t90;

    // 0x141fff1a9: xor rdi, rdx
    rdi = t91;

    // 0x141fff1ac: imul rdi, rax
    rdi = t92;

    // 0x141fff1ba: mov rsi, r8
    rsi = v5879;

    // 0x141fff1bd: mov r9, r8
    r9 = v5879;

    // 0x141fff1c0: xor rsi, rdx
    rsi = t93;

    // 0x141fff1c3: imul rsi, rdx
    rsi = t94;

    // 0x141fff1c7: mov rcx, rsi
    rcx = v5951;

    // 0x141fff1ca: shr rcx, 0x3c
    rcx = t95;

    // 0x141fff1ce: mov rax, rsi
    rax = v5951;

    // 0x141fff1d1: shr rax, 0x20
    rax = t96;

    // 0x141fff1d5: shr rax, cl
    rax = t97;

    // 0x141fff1d8: xor rax, rsi
    rax = t98;

    // 0x141fff1db: imul rax, rdx
    rax = t99;

    // 0x141fff1df: xor rdi, rax
    rdi = t100;

    // 0x141fff1ec: xor rdx, rdi
    rdx = t101;

    // 0x141fff1f9: xor r8, rdi
    r8 = t102;

    // 0x141fff1fc: imul r8, rdi
    r8 = t103;

    // 0x141fff200: mov rcx, r8
    rcx = v6016;

    // 0x141fff203: shr rcx, 0x3c
    rcx = t104;

    // 0x141fff207: mov rsi, r8
    rsi = v6016;

    // 0x141fff20a: shr rsi, 0x20
    rsi = t105;

    // 0x141fff20e: shr rsi, cl
    rsi = t106;

    // 0x141fff211: xor rsi, r8
    rsi = t107;

    // 0x141fff214: imul rsi, rdi
    rsi = t108;

    // 0x141fff218: xor rsi, rax
    rsi = t109;

    // 0x141fff225: mov r8, r9
    r8 = v5942;

    // 0x141fff228: mov r10, r9
    r10 = v5942;

    // 0x141fff22b: xor r8, rdi
    r8 = t110;

    // 0x141fff22e: imul r8, rdi
    r8 = t111;

    // 0x141fff232: mov rcx, r8
    rcx = v6076;

    // 0x141fff235: shr rcx, 0x3c
    rcx = t112;

    // 0x141fff239: mov r9, r8
    r9 = v6076;

    // 0x141fff23c: shr r9, 0x20
    r9 = t113;

    // 0x141fff240: shr r9, cl
    r9 = t114;

    // 0x141fff24d: xor rcx, rsi
    rcx = t115;

    // 0x141fff250: or rcx, rdx
    rcx = t116;

    // 0x141fff253: xor r9, r8
    r9 = t117;

    // 0x141fff256: imul r9, rdi
    r9 = t118;

    // 0x141fff25a: xor r9, rax
    r9 = t119;

    // 0x141fff267: xor rdx, r9
    rdx = t120;

    // 0x141fff26a: mov rdi, qword ptr [rbp - 8]
    rdi = v2926;

    // 0x141fff27d: sub r8, r13
    r8 = t121;

    // 0x141fff28a: imul r8, rsi
    r8 = v6161;

    // 0x141fff28e: mov rbx, r8
    rbx = v6182;

    // 0x141fff293: or rdx, rcx
    rdx = t122;

    // 0x141fff296: sete sil
    rsi = t123;

    // 0x141fff29a: mov r9, rsi
    r9 = v6202;

    // 0x141fff2a7: mov rsi, r10
    rsi = v6067;

    // 0x141fff2aa: xor rsi, rdx
    rsi = t124;

    // 0x141fff2ad: imul rsi, rdx
    rsi = t125;

    // 0x141fff2b1: mov rcx, rsi
    rcx = v6217;

    // 0x141fff2b4: shr rcx, 0x3c
    rcx = t126;

    // 0x141fff2b8: mov r8, rsi
    r8 = v6217;

    // 0x141fff2bb: shr r8, 0x20
    r8 = t127;

    // 0x141fff2bf: shr r8, cl
    r8 = t128;

    // 0x141fff2c2: and r9d, edi
    r9 = t129;

    // 0x141fff2c5: mov r10, r9
    r10 = v6247;

    // 0x141fff2c8: xor r8, rsi
    r8 = t130;

    // 0x141fff2cb: imul r8, rdx
    r8 = t131;

    // 0x141fff2cf: xor r8, rax
    r8 = t132;

    // 0x141fff2d9: mov rdx, r8
    rdx = v6267;

    // 0x141fff2dc: sub rdx, r13
    rdx = t133;

    // 0x141fff2df: sub rdx, rbx
    rdx = t134;

    // 0x141fff2e2: mov r14, rbx
    r14 = v6186;

    // 0x141fff2f3: mov r8, qword ptr [rbp - 0x40]
    r8 = v4711;

    // 0x141fff2f7: mov rdi, r8
    rdi = v6318;

    // 0x141fff2fa: xor rdi, rsi
    rdi = v6316;

    // 0x141fff301: mov rcx, rdi
    rcx = v6329;

    // 0x141fff308: mov rax, rdi
    rax = v6329;

    // 0x141fff31c: add rbx, rdx
    rbx = t135;

    // 0x141fff330: mov rsi, r8
    rsi = v6318;

    // 0x141fff333: xor rsi, rdx
    rsi = v6379;

    // 0x141fff33a: mov rcx, rsi
    rcx = v6390;

    // 0x141fff341: mov rdi, rsi
    rdi = v6390;

    // 0x141fff36c: mov rdi, r8
    rdi = v6318;

    // 0x141fff36f: mov r9, r8
    r9 = v6318;

    // 0x141fff372: xor rdi, rsi
    rdi = v6446;

    // 0x141fff379: mov rcx, rdi
    rcx = v6459;

    // 0x141fff380: mov r8, rdi
    r8 = v6459;

    // 0x141fff3a1: mov rsi, rbx
    rsi = v6360;

    // 0x141fff3a4: imul rsi, r10
    rsi = t136;

    // 0x141fff3b2: lea r12, [r14 + rsi]
    r12 = t137;

    // 0x141fff3b6: add r12, r13
    r12 = t138;

    // 0x141fff3c3: sub r14, r12
    r14 = t139;

    // 0x141fff3e5: mov rdi, r9
    rdi = v6450;

    // 0x141fff3e8: mov rbx, r9
    rbx = v6450;

    // 0x141fff3eb: xor rdi, rdx
    rdi = v6587;

    // 0x141fff3f2: mov rcx, rdi
    rcx = v6600;

    // 0x141fff3f9: mov r9, rdi
    r9 = v6600;

    // 0x141fff426: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5118;

    // 0x141fff436: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4464;

    // 0x141fff43d: mov r9, r15
    r9 = v6690;

    // 0x141fff443: mov rdi, r9
    rdi = v6694;

    // 0x141fff45a: imul rdx, r10
    rdx = t140;

    // 0x141fff462: sub rdi, rdx
    rdi = t141;

    // 0x141fff465: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5133;

    // 0x141fff469: add rdi, qword ptr [rdx + rcx]
    rdi = v6737;

    // 0x141fff477: xor rbx, r11
    rbx = v6755;

    // 0x141fff47e: mov rcx, rbx
    rcx = v6764;

    // 0x141fff485: mov rdx, rbx
    rdx = v6764;

    // 0x141fff4b0: sub rdx, r13
    rdx = t142;

    // 0x141fff4b3: sub rdx, qword ptr [rbp - 0x48]
    rdx = t143;

    // 0x141fff4b7: sub rdx, qword ptr [rbp - 8]
    rdx = t144;

    // 0x141fff4bb: sub rdx, r14
    rdx = v6857;

    // 0x141fff4c8: add rax, rdx
    rax = t145;

    // 0x141fff4cb: add r12, r15
    r12 = t146;

    // 0x141fff4ce: add r12, r14
    r12 = v6883;

    // 0x141fff4d1: mov r11, rsi
    r11 = v6795;

    // 0x141fff4df: add r12, rax
    r12 = v6891;

    // 0x141fff4e2: mov r15, qword ptr [rbp - 0x28]
    r15 = v5769;

    // 0x141fff4e6: or r15, qword ptr [rbp - 0x68]
    r15 = t147;

    // 0x141fff4ea: mov rax, qword ptr [rbp - 0x70]
    rax = v5297;

    // 0x141fff4f2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5401;

    // 0x141fff4f9: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6169;

    // 0x141fff503: mov rsi, r10
    rsi = v6254;

    // 0x141fff506: or rdx, r10
    rdx = t148;

    // 0x141fff509: or rdx, r15
    rdx = t149;

    // 0x141fff51e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4505;

    // 0x141fff522: imul rcx, rbx
    rcx = t150;

    // 0x141fff52a: imul rbx, rdx
    rbx = t151;

    // 0x141fff53b: imul rcx, rbx
    rcx = t152;

    // 0x141fff543: imul rbx, rax
    rbx = t153;

    // 0x141fff547: add rbx, qword ptr [rbp - 0x80]
    rbx = t154;

    // 0x141fff55d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4520;

    // 0x141fff561: imul rcx, rbx
    rcx = t155;

    // 0x141fff569: imul rbx, rdx
    rbx = t156;

    // 0x141fff57a: imul rcx, rbx
    rcx = t157;

    // 0x141fff582: imul rbx, rax
    rbx = t158;

    // 0x141fff586: add rbx, qword ptr [rbp - 0x88]
    rbx = t159;

    // 0x141fff598: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t160;

    // 0x141fff5ad: imul rax, rdx
    rax = t161;

    // 0x141fff5c2: imul rdx, rax
    rdx = t162;

    // 0x141fff5c6: add rdx, qword ptr [rbp - 0x30]
    rdx = t163;

    // 0x141fff5d8: add rax, rdi
    rax = t164;

    // 0x141fff5db: mov r14, rax
    r14 = v7197;

    // 0x141fff5e8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2809;

    // 0x141fff5fc: sub r9, qword ptr [rbp - 0xc0]
    r9 = t165;

    // 0x141fff603: add rdx, r9
    rdx = t166;

    // 0x141fff614: lea rax, [rdx + r12]
    rax = t167;

    // 0x141fff618: add rax, 0xe50
    rax = t168;

    // 0x141fff63e: add rdi, rax
    rdi = v7284;

    // 0x141fff641: imul rdi, r15
    rdi = t169;

    // 0x141fff649: sub rax, rdi
    rax = t170;

    // 0x141fff656: add rdi, rax
    rdi = t171;

    // 0x141fff659: imul rdi, r8
    rdi = v7319;

    // 0x141fff664: sub rax, rdi
    rax = t172;

    // 0x141fff667: add rdx, rax
    rdx = t173;

    // 0x141fff66a: imul rdx, r10
    rdx = t174;

    // 0x141fff67c: sub rax, rdx
    rax = t175;

    // 0x141fff689: add rcx, rax
    rcx = t176;

    // 0x141fff694: mov r12, qword ptr [rbp - 0x140]
    r12 = v4490;

    // 0x141fff69b: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4477;

    // 0x141fff6a2: sub rdi, r12
    rdi = t177;

    // 0x141fff6a5: mov rdx, r11
    rdx = v6899;

    // 0x141fff6a8: or rdx, qword ptr [rbp - 0xb0]
    rdx = v6561;

    // 0x141fff6af: mov r9, qword ptr [rbp - 0x148]
    r9 = v4888;

    // 0x141fff6b9: mov r11, r12
    r11 = v7411;

    // 0x141fff6c0: mov r15, qword ptr [rbp - 0x98]
    r15 = v3263;

    // 0x141fff6c7: mov r10, qword ptr [rbp - 0x50]
    r10 = v6675;

    // 0x141fff6cb: sub r10, r15
    r10 = t178;

    // 0x141fff6d2: mov r13, qword ptr [rbp - 0x100]
    r13 = v2805;

    // 0x141fff6d9: mov r8, qword ptr [rbp - 0x150]
    r8 = v4871;

    // 0x141fff6e0: sub r8, r13
    r8 = t179;

    // 0x141fff6e7: mov rax, qword ptr [rbp - 0x10]
    rax = v7040;

    // 0x141fff6f3: mov rax, qword ptr [rbp - 0x20]
    rax = v7112;

    // 0x141fff6ff: mov rax, qword ptr [rbp - 0x40]
    rax = v4711;

    // 0x141fff703: sub rax, qword ptr [rbp - 0xf8]
    rax = t180;

    // 0x141fff712: mov rax, qword ptr [rbp - 0x18]
    rax = v7176;

    // 0x141fff729: mov rax, qword ptr [rbp - 8]
    rax = v7236;

    // 0x141fff73d: or rdx, rsi
    rdx = v6960;

    // 0x141fff740: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5418;

    // 0x141fff747: mov rsi, r12
    rsi = v7610;

    // 0x141fff74a: mov rax, qword ptr [rbp - 0xd8]
    rax = v4507;

    // 0x141fff755: mov r14, qword ptr [rbp - 0x160]
    r14 = v4559;

    // 0x141fff75c: sub r14, rax
    r14 = t181;

    // 0x141fff76d: add r14, rcx
    r14 = v7622;

    // 0x141fff770: mov rax, qword ptr [rbp - 0x28]
    rax = v6926;

    // 0x141fff774: imul r14, rax
    r14 = t182;

    // 0x141fff778: or rax, r12
    rax = v7644;

    // 0x141fff77e: and ebx, eax
    rbx = t183;

    // 0x141fff780: and ebx, 1
    rbx = t184;

    // 0x141fff783: or rbx, rdx
    rbx = t185;

    // 0x141fff786: imul rbx, rdi
    rbx = t186;

    // 0x141fff78a: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x141fff791: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7259;

    // 0x141fff799: add rbx, r11
    rbx = t187;

    // 0x141fff7a1: add r9, r11
    r9 = v7442;

    // 0x141fff7a9: add r10, r15
    r10 = v7448;

    // 0x141fff7b1: add r8, r13
    r8 = v7464;

    // 0x141fff7bc: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6561;

    // 0x141fff7c3: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6969;

    // 0x141fff7ca: or rdi, r9
    rdi = v7779;

    // 0x141fff7cd: mov r10, qword ptr [rbp - 0x118]
    r10 = v6795;

    // 0x141fff7d4: or rdi, r10
    rdi = v7781;

    // 0x141fff7e1: imul rbx, rdi
    rbx = t188;

    // 0x141fff7ef: add r15, rbx
    r15 = t189;

    // 0x141fff7f2: imul r15, qword ptr [rbp - 0x108]
    r15 = t190;

    // 0x141fff802: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3056;

    // 0x141fff809: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3815;

    // 0x141fff810: sub rbx, rdi
    rbx = t191;

    // 0x141fff813: imul rax, rbx
    rax = t192;

    // 0x141fff817: add rdi, rax
    rdi = t193;

    // 0x141fff81a: mov r15, qword ptr [rbp - 0x168]
    r15 = v4378;

    // 0x141fff821: sub r15, rax
    r15 = t194;

    // 0x141fff824: sub rbx, rax
    rbx = t195;

    // 0x141fff827: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6169;

    // 0x141fff82e: imul r15, r8
    r15 = v7854;

    // 0x141fff832: add rdi, r15
    rdi = t196;

    // 0x141fff835: sub rbx, r15
    rbx = t197;

    // 0x141fff838: imul rbx, rdx
    rbx = t198;

    // 0x141fff83c: add rbx, rdi
    rbx = t199;

    // 0x141fff847: mov rax, qword ptr [rbp - 0x68]
    rax = v7021;

    // 0x141fff84b: add rax, qword ptr [rbp - 0x70]
    rax = t200;

    // 0x141fff84f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7482;

    // 0x141fff853: add rdx, rax
    rdx = v7917;

    // 0x141fff86c: add rax, qword ptr [rbp - 0xd8]
    rax = v4507;

    // 0x141fff873: mov rdx, r9
    rdx = v7777;

    // 0x141fff876: or rdx, r8
    rdx = v7870;

    // 0x141fff879: or rdx, qword ptr [rbp - 0x120]
    rdx = t201;

    // 0x141fff880: add rax, r14
    rax = t202;

    // 0x141fff883: sub rcx, r14
    rcx = t203;

    // 0x141fff886: or rdx, r10
    rdx = v7969;

    // 0x141fff889: imul rcx, rdx
    rcx = t204;

    // 0x141fff88d: add rcx, rax
    rcx = t205;

    // 0x141fff898: mov rax, qword ptr [rbp - 0x78]
    rax = v7093;

    // 0x141fff89c: add rax, qword ptr [rbp - 0x80]
    rax = t206;

    // 0x141fff8a0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7499;

    // 0x141fff8a4: add rcx, rax
    rcx = v8024;

    // 0x141fff8af: mov rax, qword ptr [rbp - 0x40]
    rax = v7524;

    // 0x141fff8b3: add rax, qword ptr [rbp - 0xf8]
    rax = v4533;

    // 0x141fff8cf: imul rax, qword ptr [rbp - 0xe0]
    rax = t207;

    // 0x141fff8d7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7155;

    // 0x141fff8de: add rcx, rax
    rcx = t208;

    // 0x141fff8e1: mov rax, qword ptr [rbp - 0x18]
    rax = v7541;

    // 0x141fff8e5: add rax, rcx
    rax = v8089;

    // 0x141fff8f0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4464;

    // 0x141fff8f7: mov rax, qword ptr [rbp - 0xd0]
    rax = v5148;

    // 0x141fff901: add rax, qword ptr [rbp - 0x58]
    rax = t209;

    // 0x141fff905: mov rcx, rax
    rcx = v8130;

    // 0x141fff912: add rax, rcx
    rax = t210;

    // 0x141fff915: add rax, qword ptr [rbp - 0x90]
    rax = v8142;

    // 0x141fff924: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6267;

    // 0x141fff92b: add rcx, rdx
    rcx = t211;

    // 0x141fff938: add rax, rcx
    rax = t212;

    // 0x141fff93b: add rax, qword ptr [rbp - 8]
    rax = v8181;

    // 0x141fff947: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6822;

    // 0x141fff94f: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4492;

    // 0x141fff966: add rax, rsi
    rax = v8226;

    // 0x141fff983: add rax, rcx
    rax = v8214;

    // 0x141fff986: add rax, qword ptr [rbp - 0x48]
    rax = t213;

    // 0x141fff98a: add rax, qword ptr [rbp - 0x138]
    rax = t214;

    // 0x141fff991: add rax, qword ptr [rbp - 0x130]
    rax = t215;

    // 0x141fff998: add rax, qword ptr [rbp - 0x38]
    rax = v8283;

    // 0x141fff9a6: add rcx, rax
    rcx = t216;

    // 0x141fff9a9: add rcx, qword ptr [rbp - 0x30]
    rcx = t217;

    // 0x141fff9b4: pop rbp
    rbp = v2057;

    // 0x140434f8b: mov rsp, r12
    rsp = v7686;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7701;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7720;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7739;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7758;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7896;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7927;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8003;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8034;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8055;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8099;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140434f9b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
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
    *(uint8_t*)0x7fff001fee77 = t225;
    *(uint8_t*)0x7fff001fee76 = t226;
    *(uint8_t*)0x7fff001fee75 = t227;
    *(uint8_t*)0x7fff001fee74 = t228;
    *(uint8_t*)0x7fff001fee73 = t229;
    *(uint8_t*)0x7fff001fee72 = t230;
    *(uint8_t*)0x7fff001fee71 = t231;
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
    *(uint8_t*)0x7fff001fee97 = t232;
    *(uint8_t*)0x7fff001fee96 = t233;
    *(uint8_t*)0x7fff001fee95 = t234;
    *(uint8_t*)0x7fff001fee94 = t235;
    *(uint8_t*)0x7fff001fee93 = t236;
    *(uint8_t*)0x7fff001fee92 = t237;
    *(uint8_t*)0x7fff001fee91 = t238;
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
    *(uint8_t*)0x7fff001feecf = t239;
    *(uint8_t*)0x7fff001feece = t240;
    *(uint8_t*)0x7fff001feecd = t241;
    *(uint8_t*)0x7fff001feecc = t242;
    *(uint8_t*)0x7fff001feecb = t243;
    *(uint8_t*)0x7fff001feeca = t244;
    *(uint8_t*)0x7fff001feec9 = t245;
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
    *(uint8_t*)0x7fff001fee27 = t246;
    *(uint8_t*)0x7fff001fee26 = t247;
    *(uint8_t*)0x7fff001fee25 = t248;
    *(uint8_t*)0x7fff001fee24 = t249;
    *(uint8_t*)0x7fff001fee23 = t250;
    *(uint8_t*)0x7fff001fee22 = t251;
    *(uint8_t*)0x7fff001fee21 = t252;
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
    *(uint8_t*)0x7fff001fef2f = t253;
    *(uint8_t*)0x7fff001fef2e = t254;
    *(uint8_t*)0x7fff001fef2d = t255;
    *(uint8_t*)0x7fff001fef2c = t256;
    *(uint8_t*)0x7fff001fef2b = t257;
    *(uint8_t*)0x7fff001fef2a = t258;
    *(uint8_t*)0x7fff001fef29 = t259;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t260;
    *(uint8_t*)0x7fff001fef3e = t261;
    *(uint8_t*)0x7fff001fef3d = t262;
    *(uint8_t*)0x7fff001fef3c = t263;
    *(uint8_t*)0x7fff001fef3b = t264;
    *(uint8_t*)0x7fff001fef3a = t265;
    *(uint8_t*)0x7fff001fef39 = t266;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t267;
    *(uint8_t*)0x7fff001fef46 = t268;
    *(uint8_t*)0x7fff001fef45 = t269;
    *(uint8_t*)0x7fff001fef44 = t270;
    *(uint8_t*)0x7fff001fef43 = t271;
    *(uint8_t*)0x7fff001fef42 = t272;
    *(uint8_t*)0x7fff001fef41 = t273;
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
    *(uint8_t*)0x7fff001fef67 = t274;
    *(uint8_t*)0x7fff001fef66 = t275;
    *(uint8_t*)0x7fff001fef65 = t276;
    *(uint8_t*)0x7fff001fef64 = t277;
    *(uint8_t*)0x7fff001fef63 = t278;
    *(uint8_t*)0x7fff001fef62 = t279;
    *(uint8_t*)0x7fff001fef61 = t280;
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
    *(uint8_t*)0x7fff001fef97 = t281;
    *(uint8_t*)0x7fff001fef96 = t282;
    *(uint8_t*)0x7fff001fef95 = t283;
    *(uint8_t*)0x7fff001fef94 = t284;
    *(uint8_t*)0x7fff001fef93 = t285;
    *(uint8_t*)0x7fff001fef92 = t286;
    *(uint8_t*)0x7fff001fef91 = t287;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t288;
    *(uint8_t*)0x7fff001fef9e = t289;
    *(uint8_t*)0x7fff001fef9d = t290;
    *(uint8_t*)0x7fff001fef9c = t291;
    *(uint8_t*)0x7fff001fef9b = t292;
    *(uint8_t*)0x7fff001fef9a = t293;
    *(uint8_t*)0x7fff001fef99 = t294;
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
    *(uint8_t*)0x7fff001fefb7 = t295;
    *(uint8_t*)0x7fff001fefb6 = t296;
    *(uint8_t*)0x7fff001fefb5 = t297;
    *(uint8_t*)0x7fff001fefb4 = t298;
    *(uint8_t*)0x7fff001fefb3 = t299;
    *(uint8_t*)0x7fff001fefb2 = t300;
    *(uint8_t*)0x7fff001fefb1 = t301;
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

    // 0x1403b373f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423b8eb1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423b8ebf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1423b8ed4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141ffe7eb: push rbp
    *(uint8_t*)0x7fff001fee37 = t274;
    *(uint8_t*)0x7fff001fee36 = t275;
    *(uint8_t*)0x7fff001fee35 = t276;
    *(uint8_t*)0x7fff001fee34 = t277;
    *(uint8_t*)0x7fff001fee33 = t278;
    *(uint8_t*)0x7fff001fee32 = t279;
    *(uint8_t*)0x7fff001fee31 = t280;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ffe828: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5cb8d35c67f260d4;

    // 0x141ffe82f: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2837;

    // 0x141ffe840: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v2807;

    // 0x141ffe865: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2415ebaa0ac4298d;

    // 0x141ffe87b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2415ebaa0ac4298e;

    // 0x141ffe881: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2926;

    // 0x141ffe892: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2809;

    // 0x141ffe8b9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xebee80aed9f55612;

    // 0x141ffe8c2: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3006;

    // 0x141ffe8fb: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3078;

    // 0x141ffe907: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t302;
    *(uint8_t*)0x7fff001fed36 = t303;
    *(uint8_t*)0x7fff001fed35 = t304;
    *(uint8_t*)0x7fff001fed34 = t305;
    *(uint8_t*)0x7fff001fed33 = t306;
    *(uint8_t*)0x7fff001fed32 = t307;
    *(uint8_t*)0x7fff001fed31 = t308;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x141ffe917: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3056;

    // 0x141ffe939: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3173;

    // 0x141ffe951: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141ffe97d: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t309;
    *(uint8_t*)0x7fff001fed9e = t310;
    *(uint8_t*)0x7fff001fed9d = t311;
    *(uint8_t*)0x7fff001fed9c = t312;
    *(uint8_t*)0x7fff001fed9b = t313;
    *(uint8_t*)0x7fff001fed9a = t314;
    *(uint8_t*)0x7fff001fed99 = t315;
    *(uint64_t*)0x7fff001fed98 = v3263;

    // 0x141ffe984: lea r9d, [rsi + rbx]
    *(bytes<0>*)<sym> = t316;

    // 0x141ffe998: mov esi, ebx
    *(bytes<0>*)<sym> = t316;

    // 0x141ffe99a: and esi, r8d
    *(bytes<0>*)<sym> = t317;

    // 0x141ffe99d: and eax, r8d
    *(bytes<0>*)<sym> = t318;

    // 0x141ffe9a0: and r9d, r8d
    *(bytes<0>*)<sym> = t318;

    // 0x141ffe9aa: mov ebx, r8d
    *(bytes<0>*)<sym> = t319;

    // 0x141ffe9b3: and ebx, r13d
    *(bytes<0>*)<sym> = t320;

    // 0x141ffe9b6: mov dword ptr [rbp - 0x20], ebx
    *(uint8_t*)0x7fff001fee13 = t321;
    *(uint8_t*)0x7fff001fee12 = t322;
    *(uint8_t*)0x7fff001fee11 = t323;
    *(uint32_t*)0x7fff001fee10 = v3347;

    // 0x141ffe9bb: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffe9c0: add r8d, ebx
    *(bytes<0>*)<sym> = t319;

    // 0x141ffe9c5: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffe9ff: cmp qword ptr [rbp - 0x10], rcx
    *(bytes<0>*)<sym> = v3173;

    // 0x141ffea12: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3256;

    // 0x141ffea64: and r10d, r15d
    *(bytes<0>*)<sym> = t324;

    // 0x141ffea74: and r8d, r15d
    *(bytes<0>*)<sym> = t324;

    // 0x141ffea77: cmp dword ptr [rbp - 0x20], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffea82: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffea93: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffea9a: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffeab3: movzx eax, cl
    *(bytes<0>*)<sym> = t325;
    *(bytes<0>*)<sym> = t326;

    // 0x141ffeaca: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t327;
    *(uint8_t*)0x7fff001fed46 = t328;
    *(uint8_t*)0x7fff001fed45 = t329;
    *(uint8_t*)0x7fff001fed44 = t330;
    *(uint8_t*)0x7fff001fed43 = t331;
    *(uint8_t*)0x7fff001fed42 = t332;
    *(uint8_t*)0x7fff001fed41 = t333;
    *(uint64_t*)0x7fff001fed40 = v3815;

    // 0x141ffeb5a: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffeb62: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffeba1: cmp rax, r11
    *(bytes<0>*)<sym> = v3877;

    // 0x141ffeba7: cmp rsi, r11
    *(bytes<0>*)<sym> = v3919;

    // 0x141ffebee: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffec02: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffec0c: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffec12: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffec45: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t334;
    *(uint8_t*)0x7fff001fecce = t335;
    *(uint8_t*)0x7fff001feccd = t336;
    *(uint8_t*)0x7fff001feccc = t337;
    *(uint8_t*)0x7fff001feccb = t338;
    *(uint8_t*)0x7fff001fecca = t339;
    *(uint8_t*)0x7fff001fecc9 = t340;
    *(uint64_t*)0x7fff001fecc8 = v4378;

    // 0x141ffec90: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x5f;
    *(uint8_t*)0x7fff001fed6e = 0xb4;
    *(uint8_t*)0x7fff001fed6d = 0x92;
    *(uint8_t*)0x7fff001fed6c = 0xf0;
    *(uint8_t*)0x7fff001fed6b = 0xbd;
    *(uint8_t*)0x7fff001fed6a = 0x6c;
    *(uint8_t*)0x7fff001fed69 = 0x1e;
    *(uint64_t*)0x7fff001fed68 = v4464;

    // 0x141ffec9b: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t341;
    *(uint8_t*)0x7fff001fecde = t342;
    *(uint8_t*)0x7fff001fecdd = t343;
    *(uint8_t*)0x7fff001fecdc = t344;
    *(uint8_t*)0x7fff001fecdb = t345;
    *(uint8_t*)0x7fff001fecda = t346;
    *(uint8_t*)0x7fff001fecd9 = t347;
    *(uint64_t*)0x7fff001fecd8 = v4477;

    // 0x141ffecad: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v4492;

    // 0x141ffecc2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t348;
    *(uint8_t*)0x7fff001fed5e = t349;
    *(uint8_t*)0x7fff001fed5d = t350;
    *(uint8_t*)0x7fff001fed5c = t351;
    *(uint8_t*)0x7fff001fed5b = t352;
    *(uint8_t*)0x7fff001fed5a = t353;
    *(uint8_t*)0x7fff001fed59 = t354;
    *(uint64_t*)0x7fff001fed58 = v4507;

    // 0x141ffecd0: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t355;
    *(uint8_t*)0x7fff001fee16 = t356;
    *(uint8_t*)0x7fff001fee15 = t357;
    *(uint8_t*)0x7fff001fee14 = t358;
    *(uint8_t*)0x7fff001fee13 = t359;
    *(uint8_t*)0x7fff001fee12 = t360;
    *(uint8_t*)0x7fff001fee11 = t361;
    *(uint64_t*)0x7fff001fee10 = v4520;

    // 0x141ffecdb: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t362;
    *(uint8_t*)0x7fff001fed3e = t363;
    *(uint8_t*)0x7fff001fed3d = t364;
    *(uint8_t*)0x7fff001fed3c = t365;
    *(uint8_t*)0x7fff001fed3b = t366;
    *(uint8_t*)0x7fff001fed3a = t367;
    *(uint8_t*)0x7fff001fed39 = t368;
    *(uint64_t*)0x7fff001fed38 = v4533;

    // 0x141ffece9: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t369;
    *(uint8_t*)0x7fff001fed56 = t370;
    *(uint8_t*)0x7fff001fed55 = t371;
    *(uint8_t*)0x7fff001fed54 = t372;
    *(uint8_t*)0x7fff001fed53 = t373;
    *(uint8_t*)0x7fff001fed52 = t374;
    *(uint8_t*)0x7fff001fed51 = t375;
    *(uint64_t*)0x7fff001fed50 = v4546;

    // 0x141ffecf7: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x2b;
    *(uint8_t*)0x7fff001fecd6 = 0x97;
    *(uint8_t*)0x7fff001fecd5 = 0xec;
    *(uint8_t*)0x7fff001fecd4 = 0x3a;
    *(uint8_t*)0x7fff001fecd3 = 0xb9;
    *(uint8_t*)0x7fff001fecd2 = 0x9a;
    *(uint8_t*)0x7fff001fecd1 = 0x6f;
    *(uint64_t*)0x7fff001fecd0 = v4559;

    // 0x141ffed0c: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = t376;
    *(uint8_t*)0x7fff001ff00e = t377;
    *(uint8_t*)0x7fff001ff00d = t378;
    *(uint8_t*)0x7fff001ff00c = t379;
    *(uint8_t*)0x7fff001ff00b = t380;
    *(uint8_t*)0x7fff001ff00a = t381;
    *(uint8_t*)0x7fff001ff009 = t382;
    *(uint64_t*)0x7fff001ff008 = v4454;

    // 0x141ffed9d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4711;

    // 0x141ffedba: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t383;
    *(uint8_t*)0x7fff001fedae = t384;
    *(uint8_t*)0x7fff001fedad = t385;
    *(uint8_t*)0x7fff001fedac = t386;
    *(uint8_t*)0x7fff001fedab = t387;
    *(uint8_t*)0x7fff001fedaa = t388;
    *(uint8_t*)0x7fff001feda9 = t389;
    *(uint64_t*)0x7fff001feda8 = v4736;

    // 0x141ffedd7: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t390;
    *(uint8_t*)0x7fff001fee06 = t391;
    *(uint8_t*)0x7fff001fee05 = t392;
    *(uint8_t*)0x7fff001fee04 = t393;
    *(uint8_t*)0x7fff001fee03 = t394;
    *(uint8_t*)0x7fff001fee02 = t395;
    *(uint8_t*)0x7fff001fee01 = t396;
    *(uint64_t*)0x7fff001fee00 = v4765;

    // 0x141ffee3d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4871;

    // 0x141ffee4c: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4888;

    // 0x141ffee72: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t397;
    *(uint8_t*)0x7fff001fedb6 = t398;
    *(uint8_t*)0x7fff001fedb5 = t399;
    *(uint8_t*)0x7fff001fedb4 = t400;
    *(uint8_t*)0x7fff001fedb3 = t401;
    *(uint8_t*)0x7fff001fedb2 = t402;
    *(uint8_t*)0x7fff001fedb1 = t403;
    *(uint64_t*)0x7fff001fedb0 = v4917;

    // 0x141ffef1e: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v5118;

    // 0x141ffef26: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v5133;

    // 0x141ffef2d: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x47;
    *(uint8_t*)0x7fff001fed66 = 0x84;
    *(uint8_t*)0x7fff001fed65 = 0x88;
    *(uint8_t*)0x7fff001fed64 = 0xf2;
    *(uint8_t*)0x7fff001fed63 = 0x5;
    *(uint8_t*)0x7fff001fed62 = 0xd0;
    *(uint8_t*)0x7fff001fed61 = 0x5;
    *(uint64_t*)0x7fff001fed60 = v5148;

    // 0x141ffef56: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5199;

    // 0x141ffef67: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v4490;

    // 0x141ffefa3: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5297;

    // 0x141ffefeb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe4119b3622312080;

    // 0x141ffeff1: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5401;

    // 0x141fff002: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5418;

    // 0x141fff0bb: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5631;

    // 0x141fff0e3: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
    *(uint64_t*)0x7fff001fee20 = v4505;

    // 0x141fff119: cmp r9, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x141fff126: movzx ecx, dil
    *(bytes<0>*)<sym> = t412;
    *(bytes<0>*)<sym> = t413;

    // 0x141fff12a: and r8d, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x141fff130: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t415;
    *(uint8_t*)0x7fff001fee0e = t416;
    *(uint8_t*)0x7fff001fee0d = t417;
    *(uint8_t*)0x7fff001fee0c = t418;
    *(uint8_t*)0x7fff001fee0b = t419;
    *(uint8_t*)0x7fff001fee0a = t420;
    *(uint8_t*)0x7fff001fee09 = t421;
    *(uint64_t*)0x7fff001fee08 = v5769;

    // 0x141fff283: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6169;

    // 0x141fff2c2: and r9d, edi
    *(bytes<0>*)<sym> = t422;

    // 0x141fff2d2: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t423;
    *(uint8_t*)0x7fff001fed76 = t424;
    *(uint8_t*)0x7fff001fed75 = t425;
    *(uint8_t*)0x7fff001fed74 = t426;
    *(uint8_t*)0x7fff001fed73 = t427;
    *(uint8_t*)0x7fff001fed72 = t428;
    *(uint8_t*)0x7fff001fed71 = t429;
    *(uint64_t*)0x7fff001fed70 = v6267;

    // 0x141fff2e5: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t430;
    *(uint8_t*)0x7fff001fedee = t431;
    *(uint8_t*)0x7fff001feded = t432;
    *(uint8_t*)0x7fff001fedec = t433;
    *(uint8_t*)0x7fff001fedeb = t434;
    *(uint8_t*)0x7fff001fedea = t435;
    *(uint8_t*)0x7fff001fede9 = t436;
    *(uint64_t*)0x7fff001fede8 = v6186;

    // 0x141fff3a8: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t437;
    *(uint8_t*)0x7fff001fee2e = t438;
    *(uint8_t*)0x7fff001fee2d = t439;
    *(uint8_t*)0x7fff001fee2c = t440;
    *(uint8_t*)0x7fff001fee2b = t441;
    *(uint8_t*)0x7fff001fee2a = t442;
    *(uint8_t*)0x7fff001fee29 = t443;
    *(uint64_t*)0x7fff001fee28 = v6517;

    // 0x141fff3c9: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6561;

    // 0x141fff41c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc28e94b11b84283a;

    // 0x141fff42e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6675;

    // 0x141fff45e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t444;
    *(uint8_t*)0x7fff001fedde = t445;
    *(uint8_t*)0x7fff001feddd = t446;
    *(uint8_t*)0x7fff001feddc = t447;
    *(uint8_t*)0x7fff001feddb = t448;
    *(uint8_t*)0x7fff001fedda = t449;
    *(uint8_t*)0x7fff001fedd9 = t450;
    *(uint64_t*)0x7fff001fedd8 = v6722;

    // 0x141fff4ac: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xe;
    *(uint8_t*)0x7fff001fedd6 = 0x6b;
    *(uint8_t*)0x7fff001fedd5 = 0x6b;
    *(uint8_t*)0x7fff001fedd4 = 0x46;
    *(uint8_t*)0x7fff001fedd3 = 0x4b;
    *(uint8_t*)0x7fff001fedd2 = 0xa2;
    *(uint8_t*)0x7fff001fedd1 = 0xd9;
    *(uint64_t*)0x7fff001fedd0 = v6822;

    // 0x141fff4d4: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6795;

    // 0x141fff50c: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t451;
    *(uint8_t*)0x7fff001fee0e = t452;
    *(uint8_t*)0x7fff001fee0d = t453;
    *(uint8_t*)0x7fff001fee0c = t454;
    *(uint8_t*)0x7fff001fee0b = t455;
    *(uint8_t*)0x7fff001fee0a = t456;
    *(uint8_t*)0x7fff001fee09 = t457;
    *(uint64_t*)0x7fff001fee08 = v6926;

    // 0x141fff526: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t458;
    *(uint8_t*)0x7fff001fedc6 = t459;
    *(uint8_t*)0x7fff001fedc5 = t460;
    *(uint8_t*)0x7fff001fedc4 = t461;
    *(uint8_t*)0x7fff001fedc3 = t462;
    *(uint8_t*)0x7fff001fedc2 = t463;
    *(uint8_t*)0x7fff001fedc1 = t464;
    *(uint64_t*)0x7fff001fedc0 = v6993;

    // 0x141fff53f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t465;
    *(uint8_t*)0x7fff001fedce = t466;
    *(uint8_t*)0x7fff001fedcd = t467;
    *(uint8_t*)0x7fff001fedcc = t468;
    *(uint8_t*)0x7fff001fedcb = t469;
    *(uint8_t*)0x7fff001fedca = t470;
    *(uint8_t*)0x7fff001fedc9 = t471;
    *(uint64_t*)0x7fff001fedc8 = v7021;

    // 0x141fff54b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t472;
    *(uint8_t*)0x7fff001fee26 = t473;
    *(uint8_t*)0x7fff001fee25 = t474;
    *(uint8_t*)0x7fff001fee24 = t475;
    *(uint8_t*)0x7fff001fee23 = t476;
    *(uint8_t*)0x7fff001fee22 = t477;
    *(uint8_t*)0x7fff001fee21 = t478;
    *(uint64_t*)0x7fff001fee20 = v7040;

    // 0x141fff565: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t479;
    *(uint8_t*)0x7fff001fedb6 = t480;
    *(uint8_t*)0x7fff001fedb5 = t481;
    *(uint8_t*)0x7fff001fedb4 = t482;
    *(uint8_t*)0x7fff001fedb3 = t483;
    *(uint8_t*)0x7fff001fedb2 = t484;
    *(uint8_t*)0x7fff001fedb1 = t485;
    *(uint64_t*)0x7fff001fedb0 = v7065;

    // 0x141fff57e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t486;
    *(uint8_t*)0x7fff001fedbe = t487;
    *(uint8_t*)0x7fff001fedbd = t488;
    *(uint8_t*)0x7fff001fedbc = t489;
    *(uint8_t*)0x7fff001fedbb = t490;
    *(uint8_t*)0x7fff001fedba = t491;
    *(uint8_t*)0x7fff001fedb9 = t492;
    *(uint64_t*)0x7fff001fedb8 = v7093;

    // 0x141fff58d: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t493;
    *(uint8_t*)0x7fff001fee16 = t494;
    *(uint8_t*)0x7fff001fee15 = t495;
    *(uint8_t*)0x7fff001fee14 = t496;
    *(uint8_t*)0x7fff001fee13 = t497;
    *(uint8_t*)0x7fff001fee12 = t498;
    *(uint8_t*)0x7fff001fee11 = t499;
    *(uint64_t*)0x7fff001fee10 = v7112;

    // 0x141fff591: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t500;
    *(uint8_t*)0x7fff001fed0e = t501;
    *(uint8_t*)0x7fff001fed0d = t502;
    *(uint8_t*)0x7fff001fed0c = t503;
    *(uint8_t*)0x7fff001fed0b = t504;
    *(uint8_t*)0x7fff001fed0a = t505;
    *(uint8_t*)0x7fff001fed09 = t506;
    *(uint64_t*)0x7fff001fed08 = v6969;

    // 0x141fff5b1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t507;
    *(uint8_t*)0x7fff001fedae = t508;
    *(uint8_t*)0x7fff001fedad = t509;
    *(uint8_t*)0x7fff001fedac = t510;
    *(uint8_t*)0x7fff001fedab = t511;
    *(uint8_t*)0x7fff001fedaa = t512;
    *(uint8_t*)0x7fff001feda9 = t513;
    *(uint64_t*)0x7fff001feda8 = v7155;

    // 0x141fff5ca: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t514;
    *(uint8_t*)0x7fff001fee1e = t515;
    *(uint8_t*)0x7fff001fee1d = t516;
    *(uint8_t*)0x7fff001fee1c = t517;
    *(uint8_t*)0x7fff001fee1b = t518;
    *(uint8_t*)0x7fff001fee1a = t519;
    *(uint8_t*)0x7fff001fee19 = t520;
    *(uint64_t*)0x7fff001fee18 = v7176;

    // 0x141fff606: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t521;
    *(uint8_t*)0x7fff001fee2e = t522;
    *(uint8_t*)0x7fff001fee2d = t523;
    *(uint8_t*)0x7fff001fee2c = t524;
    *(uint8_t*)0x7fff001fee2b = t525;
    *(uint8_t*)0x7fff001fee2a = t526;
    *(uint8_t*)0x7fff001fee29 = t527;
    *(uint64_t*)0x7fff001fee28 = v7236;

    // 0x141fff61e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t528;
    *(uint8_t*)0x7fff001fee06 = t529;
    *(uint8_t*)0x7fff001fee05 = t530;
    *(uint8_t*)0x7fff001fee04 = t531;
    *(uint8_t*)0x7fff001fee03 = t532;
    *(uint8_t*)0x7fff001fee02 = t533;
    *(uint8_t*)0x7fff001fee01 = t534;
    *(uint64_t*)0x7fff001fee00 = v7259;

    // 0x141fff645: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t535;
    *(uint8_t*)0x7fff001fedee = t536;
    *(uint8_t*)0x7fff001feded = t537;
    *(uint8_t*)0x7fff001fedec = t538;
    *(uint8_t*)0x7fff001fedeb = t539;
    *(uint8_t*)0x7fff001fedea = t540;
    *(uint8_t*)0x7fff001fede9 = t541;
    *(uint64_t*)0x7fff001fede8 = v7294;

    // 0x141fff65d: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t542;
    *(uint8_t*)0x7fff001fecfe = t543;
    *(uint8_t*)0x7fff001fecfd = t544;
    *(uint8_t*)0x7fff001fecfc = t545;
    *(uint8_t*)0x7fff001fecfb = t546;
    *(uint8_t*)0x7fff001fecfa = t547;
    *(uint8_t*)0x7fff001fecf9 = t548;
    *(uint64_t*)0x7fff001fecf8 = v7327;

    // 0x141fff66e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t549;
    *(uint8_t*)0x7fff001fed06 = t550;
    *(uint8_t*)0x7fff001fed05 = t551;
    *(uint8_t*)0x7fff001fed04 = t552;
    *(uint8_t*)0x7fff001fed03 = t553;
    *(uint8_t*)0x7fff001fed02 = t554;
    *(uint8_t*)0x7fff001fed01 = t555;
    *(uint64_t*)0x7fff001fed00 = v7358;

    // 0x141fff675: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t556;
    *(uint8_t*)0x7fff001fed16 = t557;
    *(uint8_t*)0x7fff001fed15 = t558;
    *(uint8_t*)0x7fff001fed14 = t559;
    *(uint8_t*)0x7fff001fed13 = t560;
    *(uint8_t*)0x7fff001fed12 = t561;
    *(uint8_t*)0x7fff001fed11 = t562;
    *(uint64_t*)0x7fff001fed10 = v6254;

    // 0x141fff6ef: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7482;

    // 0x141fff6fb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7499;

    // 0x141fff70e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7524;

    // 0x141fff71a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7541;

    // 0x141fff722: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7556;

    // 0x141fff731: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7573;

    // 0x141fff739: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7588;

    // 0x141fff77e: and ebx, eax
    *(bytes<0>*)<sym> = t563;

    // 0x141fff780: and ebx, 1
    *(bytes<0>*)<sym> = t564;

    // 0x141fff795: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t565;
    *(uint8_t*)0x7fff001fee46 = t566;
    *(uint8_t*)0x7fff001fee45 = t567;
    *(uint8_t*)0x7fff001fee44 = t568;
    *(uint8_t*)0x7fff001fee43 = t569;
    *(uint8_t*)0x7fff001fee42 = t570;
    *(uint8_t*)0x7fff001fee41 = t571;
    *(uint64_t*)0x7fff001fee40 = v7688;

    // 0x141fff79c: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t572;
    *(uint8_t*)0x7fff001fee4e = t573;
    *(uint8_t*)0x7fff001fee4d = t574;
    *(uint8_t*)0x7fff001fee4c = t575;
    *(uint8_t*)0x7fff001fee4b = t576;
    *(uint8_t*)0x7fff001fee4a = t577;
    *(uint8_t*)0x7fff001fee49 = t578;
    *(uint64_t*)0x7fff001fee48 = v7701;

    // 0x141fff7a4: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7720;

    // 0x141fff7ac: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t579;
    *(uint8_t*)0x7fff001fee96 = t580;
    *(uint8_t*)0x7fff001fee95 = t581;
    *(uint8_t*)0x7fff001fee94 = t582;
    *(uint8_t*)0x7fff001fee93 = t583;
    *(uint8_t*)0x7fff001fee92 = t584;
    *(uint8_t*)0x7fff001fee91 = t585;
    *(uint64_t*)0x7fff001fee90 = v7739;

    // 0x141fff7b4: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t586;
    *(uint8_t*)0x7fff001feece = t587;
    *(uint8_t*)0x7fff001feecd = t588;
    *(uint8_t*)0x7fff001feecc = t589;
    *(uint8_t*)0x7fff001feecb = t590;
    *(uint8_t*)0x7fff001feeca = t591;
    *(uint8_t*)0x7fff001feec9 = t592;
    *(uint64_t*)0x7fff001feec8 = v7758;

    // 0x141fff7fa: mov qword ptr [r12 + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = t593;
    *(uint8_t*)0x7fff001feeee = t594;
    *(uint8_t*)0x7fff001feeed = t595;
    *(uint8_t*)0x7fff001feeec = t596;
    *(uint8_t*)0x7fff001feeeb = t597;
    *(uint8_t*)0x7fff001feeea = t598;
    *(uint8_t*)0x7fff001feee9 = t599;
    *(uint64_t*)0x7fff001feee8 = v7813;

    // 0x141fff83f: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t600;
    *(uint8_t*)0x7fff001fef36 = t601;
    *(uint8_t*)0x7fff001fef35 = t602;
    *(uint8_t*)0x7fff001fef34 = t603;
    *(uint8_t*)0x7fff001fef33 = t604;
    *(uint8_t*)0x7fff001fef32 = t605;
    *(uint8_t*)0x7fff001fef31 = t606;
    *(uint64_t*)0x7fff001fef30 = v7896;

    // 0x141fff856: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t607;
    *(uint8_t*)0x7fff001fef3e = t608;
    *(uint8_t*)0x7fff001fef3d = t609;
    *(uint8_t*)0x7fff001fef3c = t610;
    *(uint8_t*)0x7fff001fef3b = t611;
    *(uint8_t*)0x7fff001fef3a = t612;
    *(uint8_t*)0x7fff001fef39 = t613;
    *(uint64_t*)0x7fff001fef38 = v7927;

    // 0x141fff890: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t614;
    *(uint8_t*)0x7fff001fef46 = t615;
    *(uint8_t*)0x7fff001fef45 = t616;
    *(uint8_t*)0x7fff001fef44 = t617;
    *(uint8_t*)0x7fff001fef43 = t618;
    *(uint8_t*)0x7fff001fef42 = t619;
    *(uint8_t*)0x7fff001fef41 = t620;
    *(uint64_t*)0x7fff001fef40 = v8003;

    // 0x141fff8a7: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t621;
    *(uint8_t*)0x7fff001fef66 = t622;
    *(uint8_t*)0x7fff001fef65 = t623;
    *(uint8_t*)0x7fff001fef64 = t624;
    *(uint8_t*)0x7fff001fef63 = t625;
    *(uint8_t*)0x7fff001fef62 = t626;
    *(uint8_t*)0x7fff001fef61 = t627;
    *(uint64_t*)0x7fff001fef60 = v8034;

    // 0x141fff8ba: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t628;
    *(uint8_t*)0x7fff001fef96 = t629;
    *(uint8_t*)0x7fff001fef95 = t630;
    *(uint8_t*)0x7fff001fef94 = t631;
    *(uint8_t*)0x7fff001fef93 = t632;
    *(uint8_t*)0x7fff001fef92 = t633;
    *(uint8_t*)0x7fff001fef91 = t634;
    *(uint64_t*)0x7fff001fef90 = v8055;

    // 0x141fff8e8: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t635;
    *(uint8_t*)0x7fff001fef9e = t636;
    *(uint8_t*)0x7fff001fef9d = t637;
    *(uint8_t*)0x7fff001fef9c = t638;
    *(uint8_t*)0x7fff001fef9b = t639;
    *(uint8_t*)0x7fff001fef9a = t640;
    *(uint8_t*)0x7fff001fef99 = t641;
    *(uint64_t*)0x7fff001fef98 = v8099;

    // 0x141fff91c: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t642;
    *(uint8_t*)0x7fff001fefde = t643;
    *(uint8_t*)0x7fff001fefdd = t644;
    *(uint8_t*)0x7fff001fefdc = t645;
    *(uint8_t*)0x7fff001fefdb = t646;
    *(uint8_t*)0x7fff001fefda = t647;
    *(uint8_t*)0x7fff001fefd9 = t648;
    *(uint64_t*)0x7fff001fefd8 = v8150;

    // 0x141fff93f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t649;
    *(uint8_t*)0x7fff001fefe6 = t650;
    *(uint8_t*)0x7fff001fefe5 = t651;
    *(uint8_t*)0x7fff001fefe4 = t652;
    *(uint8_t*)0x7fff001fefe3 = t653;
    *(uint8_t*)0x7fff001fefe2 = t654;
    *(uint8_t*)0x7fff001fefe1 = t655;
    *(uint64_t*)0x7fff001fefe0 = v8189;

    // 0x141fff969: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x47;
    *(uint8_t*)0x7fff001fefe9 = 0x9c;
    *(uint64_t*)0x7fff001fefe8 = v8234;

    // 0x140434f8e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x4f;
    *(uint64_t*)0x7fff001fee38 = 0x140434f93;

    // 0x140434f9b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x4f;
    *(uint64_t*)0x7fff001feff8 = 0x140434f9f;

    // 0xf7b5cc74763e27b: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t656;
    *(uint8_t*)0xf7b5cc74763e27b = t656;

    // 0xf7b5cc74763e27d: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t657;
    *(uint8_t*)0xf7b5cc74763e27b = t657;

    // 0xf7b5cc74763e27f: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t658;
    *(uint8_t*)0xf7b5cc74763e27b = t658;

    // 0xf7b5cc74763e281: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t659;
    *(uint8_t*)0xf7b5cc74763e27b = t659;

    // 0xf7b5cc74763e283: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t660;
    *(uint8_t*)0xf7b5cc74763e27b = t660;

    // 0xf7b5cc74763e285: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t661;
    *(uint8_t*)0xf7b5cc74763e27b = t661;

    // 0xf7b5cc74763e287: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t662;
    *(uint8_t*)0xf7b5cc74763e27b = t662;

    // 0xf7b5cc74763e289: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t663;
    *(uint8_t*)0xf7b5cc74763e27b = t663;

    // 0xf7b5cc74763e28b: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t664;
    *(uint8_t*)0xf7b5cc74763e27b = t664;

    // 0xf7b5cc74763e28d: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t665;
    *(uint8_t*)0xf7b5cc74763e27b = t665;

    // 0xf7b5cc74763e28f: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t666;
    *(uint8_t*)0xf7b5cc74763e27b = t666;

    // 0xf7b5cc74763e291: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t667;
    *(uint8_t*)0xf7b5cc74763e27b = t667;

    // 0xf7b5cc74763e293: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t668;
    *(uint8_t*)0xf7b5cc74763e27b = t668;

    // 0xf7b5cc74763e295: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t669;
    *(uint8_t*)0xf7b5cc74763e27b = t669;

    // 0xf7b5cc74763e297: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t670;
    *(uint8_t*)0xf7b5cc74763e27b = t670;

    // 0xf7b5cc74763e299: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t671;
    *(uint8_t*)0xf7b5cc74763e27b = t671;

    // 0xf7b5cc74763e29b: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t672;
    *(uint8_t*)0xf7b5cc74763e27b = t672;

    // 0xf7b5cc74763e29d: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t673;
    *(uint8_t*)0xf7b5cc74763e27b = t673;

    // 0xf7b5cc74763e29f: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t674;
    *(uint8_t*)0xf7b5cc74763e27b = t674;

    // 0xf7b5cc74763e2a1: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t675;
    *(uint8_t*)0xf7b5cc74763e27b = t675;

    // 0xf7b5cc74763e2a3: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t676;
    *(uint8_t*)0xf7b5cc74763e27b = t676;

    // 0xf7b5cc74763e2a5: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t677;
    *(uint8_t*)0xf7b5cc74763e27b = t677;

    // 0xf7b5cc74763e2a7: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t678;
    *(uint8_t*)0xf7b5cc74763e27b = t678;

    // 0xf7b5cc74763e2a9: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t679;
    *(uint8_t*)0xf7b5cc74763e27b = t679;

    // 0xf7b5cc74763e2ab: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t680;
    *(uint8_t*)0xf7b5cc74763e27b = t680;

    // 0xf7b5cc74763e2ad: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t681;
    *(uint8_t*)0xf7b5cc74763e27b = t681;

    // 0xf7b5cc74763e2af: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t682;
    *(uint8_t*)0xf7b5cc74763e27b = t682;

    // 0xf7b5cc74763e2b1: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t683;
    *(uint8_t*)0xf7b5cc74763e27b = t683;

    // 0xf7b5cc74763e2b3: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t684;
    *(uint8_t*)0xf7b5cc74763e27b = t684;

    // 0xf7b5cc74763e2b5: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t685;
    *(uint8_t*)0xf7b5cc74763e27b = t685;

    // 0xf7b5cc74763e2b7: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t686;
    *(uint8_t*)0xf7b5cc74763e27b = t686;

    // 0xf7b5cc74763e2b9: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t687;
    *(uint8_t*)0xf7b5cc74763e27b = t687;

    // 0xf7b5cc74763e2bb: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t688;
    *(uint8_t*)0xf7b5cc74763e27b = t688;

    // 0xf7b5cc74763e2bd: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t689;
    *(uint8_t*)0xf7b5cc74763e27b = t689;

    // 0xf7b5cc74763e2bf: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t690;
    *(uint8_t*)0xf7b5cc74763e27b = t690;

    // 0xf7b5cc74763e2c1: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t691;
    *(uint8_t*)0xf7b5cc74763e27b = t691;

    // 0xf7b5cc74763e2c3: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t692;
    *(uint8_t*)0xf7b5cc74763e27b = t692;

    // 0xf7b5cc74763e2c5: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t693;
    *(uint8_t*)0xf7b5cc74763e27b = t693;

    // 0xf7b5cc74763e2c7: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t694;
    *(uint8_t*)0xf7b5cc74763e27b = t694;

    // 0xf7b5cc74763e2c9: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t695;
    *(uint8_t*)0xf7b5cc74763e27b = t695;

    // 0xf7b5cc74763e2cb: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t696;
    *(uint8_t*)0xf7b5cc74763e27b = t696;

    // 0xf7b5cc74763e2cd: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t697;
    *(uint8_t*)0xf7b5cc74763e27b = t697;

    // 0xf7b5cc74763e2cf: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t698;
    *(uint8_t*)0xf7b5cc74763e27b = t698;
```
