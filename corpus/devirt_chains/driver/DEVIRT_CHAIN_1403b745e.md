# Devirtualized pseudocode — chain driver_1403b745e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b745e` |
| seed | `0x93ea76d7cbdcb4c0` |
| insns_emulated | `4000` |
| expected_insns | `1207` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x94bcfbc1001c87d7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1137 |
| raw mem_writes | 6735 |
| stmts after lifting | 7872 |
| constant-only writes before fold | 6795 |
| constant-only writes after fold  | 6795 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 6243 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x94bcfbc1001c7281
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x94bcfbc1001c87d9
```

## CSE common sub-expressions

```
    t1 = (v5128 ^ v5124)
    t2 = (v5130 * v5124)
    t3 = (v5141 >> 0x3c)
    t4 = (v5169 >> 0x38)
    t5 = zext<?>(v5180)
    t6 = (v5173 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
    t7 = (v5183 ^ v5137)
    t8 = (v5199 ^ v5197)
    t9 = (v5201 * v5197)
   t10 = (v5212 >> 0x3c)
   t11 = (v5221 >> 0x38)
   t12 = zext<?>(v5232)
   t13 = (v5225 >> (zext<64>(extract<7:0>(v5214)) & 0x3f))
   t14 = (v5190 * v5124)
   t15 = (v5248 ^ v5246)
   t16 = (v5250 * v5246)
   t17 = (v5261 >> 0x3c)
   t18 = (v5270 >> 0x38)
   t19 = zext<?>(v5281)
   t20 = (v5274 >> (zext<64>(extract<7:0>(v5263)) & 0x3f))
   t21 = (v5235 ^ v5208)
   t22 = (v5291 * v5197)
   t23 = (v5284 ^ v5257)
   t24 = (v5302 * v5246)
   t25 = (v5298 ^ v5242)
   t26 = (v5368 + v5348)
   t27 = (v5309 ^ v5242)
   t28 = (v5393 ^ v5386)
   t29 = concat(0x0, ((v5407 == 0) ? 0x1 : 0x0))
   t30 = (v5424 ^ v5422)
   t31 = (v5426 * v5422)
   t32 = (v5437 >> 0x3c)
   t33 = (v5446 >> 0x38)
   t34 = zext<?>(v5457)
   t35 = (v5450 >> (zext<64>(extract<7:0>(v5439)) & 0x3f))
   t36 = (v5460 ^ v5433)
   t37 = (v5467 * v5422)
   t38 = (v5474 ^ v5242)
   t39 = (v5485 ^ v5478)
   t40 = concat(0x0, ((v5499 == 0) ? 0x1 : 0x0))
   t41 = (v5494 | v5402)
   t42 = concat(0x0, ((v5526 == 1) ? 0x1 : 0x0))
   t43 = (v5532 ^ v5530)
   t44 = (v5534 * v5530)
   t45 = (v5545 >> 0x3c)
   t46 = (v5554 >> 0x38)
   t47 = zext<?>(v5565)
   t48 = (v5558 >> (zext<64>(extract<7:0>(v5547)) & 0x3f))
   t49 = (v5568 ^ v5541)
   t50 = (v5575 * v5530)
   t51 = (v5582 ^ v5242)
   t52 = concat(0x0, ((v5615 == 0) ? 0x1 : 0x0))
   t53 = concat(0x0, ((v5615 == 1) ? 0x1 : 0x0))
   t54 = (v5638 ^ v5634)
   t55 = (v5640 * v5634)
   t56 = (v5651 >> 0x3c)
   t57 = concat(extract<63:8>(v5126), 0xe4)
   t58 = zext<?>(v5664)
   t59 = (v5660 >> 0x24)
   t60 = zext<?>(v5674)
   t61 = (v5667 >> (zext<64>(extract<7:0>(v5653)) & 0x3f))
   t62 = zext<?>(v5684)
   t63 = (v5707 ^ v5705)
   t64 = (v5711 * v5705)
   t65 = (v5722 >> 0x3c)
   t66 = zext<?>(v5733)
   t67 = (v5731 >> 0x24)
   t68 = zext<?>(v5743)
   t69 = (v5736 >> (zext<64>(extract<7:0>(v5724)) & 0x3f))
   t70 = (v5677 ^ v5647)
   t71 = (v5753 * v5634)
   t72 = (v5746 ^ v5718)
   t73 = (v5764 * v5705)
   t74 = (v5760 ^ v5771)
   t75 = (v5786 ^ v5782)
   t76 = (v5788 * v5782)
   t77 = (v5799 >> 0x3c)
   t78 = zext<?>(v5810)
   t79 = (v5808 >> 0x24)
   t80 = zext<?>(v5820)
   t81 = (v5813 >> (zext<64>(extract<7:0>(v5801)) & 0x3f))
   t82 = (v5830 ^ v5775)
   t83 = (v5823 ^ v5795)
   t84 = (v5839 * v5782)
   t85 = (v5846 ^ v5771)
   t86 = (v5857 ^ v5850)
   t87 = (v5384 * v5692)
   t88 = -(v5866)
   t89 = (v5911 + v5903)
   t90 = (v5859 | v5832)
   t91 = concat(extract<63:8>(v5709), ((v5930 == 1) ? 0x1 : 0x0))
   t92 = (v5936 ^ v5934)
   t93 = (v5938 * v5934)
   t94 = (v5949 >> 0x3c)
   t95 = zext<?>(v5960)
   t96 = (v5958 >> 0x24)
   t97 = zext<?>(v5970)
   t98 = (v5963 >> (zext<64>(extract<7:0>(v5951)) & 0x3f))
   t99 = (v5973 ^ v5945)
  t100 = (v5980 * v5934)
  t101 = concat(0x0, (0x1 & ((v5930 == 1) ? 0x1 : 0x0)))
  t102 = (v5987 ^ v5771)
  t103 = concat(0x0, ((v6022 == 1) ? 0x1 : 0x0))
  t104 = (v6030 ^ v6028)
  t105 = (v6032 * v6028)
  t106 = (v6043 >> 0x3c)
  t107 = zext<?>(v6054)
  t108 = (v6052 >> 0x24)
  t109 = zext<?>(v6064)
  t110 = (v6057 >> (zext<64>(extract<7:0>(v6045)) & 0x3f))
  t111 = zext<?>(v6075)
  t112 = zext<?>(v6078)
  t113 = (v6067 ^ v6039)
  t114 = (v6097 * v6028)
  t115 = (v6104 ^ v5771)
  t116 = (v5903 + v6108)
  t117 = (v6137 - v5921)
  t118 = (v6158 + v6150)
  t119 = (v6160 * v6079)
  t120 = (v5921 + v6188)
  t121 = (v6205 - v6192)
  t122 = (v6215 + v6207)
  t123 = (v6302 + v6229)
  t124 = (v6659 + v5903)
  t125 = (v6666 - v5921)
  t126 = (v6674 - v6188)
  t127 = (v6690 - v6491)
  t128 = (v6706 + v6698)
  t129 = (v6718 + v5866)
  t130 = (v6726 + v6192)
  t131 = (v6742 + v6491)
  t132 = (v6760 + v6758)
  t133 = (v6841 * v6827)
  t134 = -(v6852)
  t135 = (v6848 + v6885)
  t136 = (v6827 - v6889)
  t137 = (v6905 - v6852)
  t138 = (v6907 - v6885)
  t139 = (v6885 + v6852)
  t140 = (v6940 * v6897)
  t141 = (v6915 - v6942)
  t142 = (v6897 - v6942)
  t143 = (v6923 + v6942)
  t144 = (v6976 - v6972)
  t145 = (v6962 + v6972)
  t146 = (v7010 - v7008)
  t147 = (v7022 | v6835)
  t148 = (v7029 | v6933)
  t149 = (v7036 * v7012)
  t150 = -(v7008)
  t151 = (v7071 - v7065)
  t152 = (v7012 - v7065)
  t153 = (v7065 + v7008)
  t154 = (v7095 + v7103)
  t155 = (v7087 - v7103)
  t156 = (v7157 | v6970)
  t157 = (v7159 | v5501)
  t158 = (v7166 | v5617)
  t159 = (v7180 | v6883)
  t160 = (v7200 | v7182)
  t161 = (v7225 * v7207)
  t162 = (v7231 + v7227)
  t163 = (v7233 * v3005)
  t164 = concat(extract<63:8>(v7562), 0x0)
  t165 = (v7726 * v7036)
  t166 = -(v7728)
  t167 = (v7718 - v7728)
  t168 = (v7740 + v7766)
  t169 = (v7756 - v7766)
  t170 = (v7825 * v7827)
  t171 = (v7857 + v5348)
  t172 = (v7881 * v7883)
  t173 = (v7939 * v7827)
  t174 = (v7945 * v7953)
  t175 = (v7980 * v7953)
  t176 = (v7867 * v7953)
  t177 = (v8009 * v7953)
  t178 = (v8228 * v7207)
  t179 = (v8234 + v8230)
  t180 = (v8236 * v3033)
  t181 = (v8261 - v7955)
  t182 = -(v7955)
  t183 = (v8297 * v8281)
  t184 = (v8279 + v8299)
  t185 = (v8289 - v8299)
  t186 = (v8281 - v8299)
  t187 = (v8303 + v8327)
  t188 = (v8319 - v8327)
  t189 = -(v7988)
  t190 = (v7891 - v8411)
  t191 = -(v8017)
  t192 = (v8443 + v8435)
  t193 = (v8419 - v8429)
  t194 = (v8465 * v8457)
  t195 = (v8403 - v8429)
  t196 = (v8471 - v8467)
  t197 = (v8435 - v8453)
  t198 = (v8501 + v8493)
  t199 = (v8503 * v6079)
  t200 = (v8493 - v8511)
  t201 = (v8523 + v8515)
  t202 = (v8547 + v8539)
  t203 = (v8563 | v7036)
  t204 = (v8570 * v8581)
  t205 = (v8614 + v8429)
  t206 = (v8616 + v8467)
  t207 = (v8457 - v8467)
  t208 = (v8624 + v8487)
  t209 = (v8632 - v8487)
  t210 = (v8679 - v8681)
  t211 = (v8691 + v8683)
  t212 = (v8693 * v6079)
  t213 = (v8701 + v8681)
  t214 = (v8713 - v8705)
  t215 = (v8705 + v2941)
  t216 = (v8735 + v8727)
  t217 = (v8539 - v8559)
  t218 = (v8772 + v8764)
  t219 = (v8788 + v8017)
  t220 = (v8796 + v8453)
  t221 = (v8804 + v8511)
  t222 = (v8820 + v8559)
  t223 = (v8836 + v6806)
  t224 = (v8852 + v8844)
  t225 = extract<63:56>(v2048)
  t226 = extract<55:48>(v2048)
  t227 = extract<47:40>(v2048)
  t228 = extract<39:32>(v2048)
  t229 = extract<31:24>(v2048)
  t230 = extract<23:16>(v2048)
  t231 = extract<15:8>(v2048)
  t232 = extract<63:56>(v2050)
  t233 = extract<55:48>(v2050)
  t234 = extract<47:40>(v2050)
  t235 = extract<39:32>(v2050)
  t236 = extract<31:24>(v2050)
  t237 = extract<23:16>(v2050)
  t238 = extract<15:8>(v2050)
  t239 = extract<63:56>(v2054)
  t240 = extract<55:48>(v2054)
  t241 = extract<47:40>(v2054)
  t242 = extract<39:32>(v2054)
  t243 = extract<31:24>(v2054)
  t244 = extract<23:16>(v2054)
  t245 = extract<15:8>(v2054)
  t246 = extract<63:56>(v2058)
  t247 = extract<55:48>(v2058)
  t248 = extract<47:40>(v2058)
  t249 = extract<39:32>(v2058)
  t250 = extract<31:24>(v2058)
  t251 = extract<23:16>(v2058)
  t252 = extract<15:8>(v2058)
  t253 = extract<63:56>(v2056)
  t254 = extract<55:48>(v2056)
  t255 = extract<47:40>(v2056)
  t256 = extract<39:32>(v2056)
  t257 = extract<31:24>(v2056)
  t258 = extract<23:16>(v2056)
  t259 = extract<15:8>(v2056)
  t260 = extract<63:56>(v2051)
  t261 = extract<55:48>(v2051)
  t262 = extract<47:40>(v2051)
  t263 = extract<39:32>(v2051)
  t264 = extract<31:24>(v2051)
  t265 = extract<23:16>(v2051)
  t266 = extract<15:8>(v2051)
  t267 = extract<63:56>(v2053)
  t268 = extract<55:48>(v2053)
  t269 = extract<47:40>(v2053)
  t270 = extract<39:32>(v2053)
  t271 = extract<31:24>(v2053)
  t272 = extract<23:16>(v2053)
  t273 = extract<15:8>(v2053)
  t274 = extract<63:56>(v2055)
  t275 = extract<55:48>(v2055)
  t276 = extract<47:40>(v2055)
  t277 = extract<39:32>(v2055)
  t278 = extract<31:24>(v2055)
  t279 = extract<23:16>(v2055)
  t280 = extract<15:8>(v2055)
  t281 = extract<63:56>(v2057)
  t282 = extract<55:48>(v2057)
  t283 = extract<47:40>(v2057)
  t284 = extract<39:32>(v2057)
  t285 = extract<31:24>(v2057)
  t286 = extract<23:16>(v2057)
  t287 = extract<15:8>(v2057)
  t288 = extract<63:56>(v2403)
  t289 = extract<55:48>(v2403)
  t290 = extract<47:40>(v2403)
  t291 = extract<39:32>(v2403)
  t292 = extract<31:24>(v2403)
  t293 = extract<23:16>(v2403)
  t294 = extract<15:8>(v2403)
  t295 = extract<63:56>(v2059)
  t296 = extract<55:48>(v2059)
  t297 = extract<47:40>(v2059)
  t298 = extract<39:32>(v2059)
  t299 = extract<31:24>(v2059)
  t300 = extract<23:16>(v2059)
  t301 = extract<15:8>(v2059)
  t302 = extract<63:56>(v2049)
  t303 = extract<55:48>(v2049)
  t304 = extract<47:40>(v2049)
  t305 = extract<39:32>(v2049)
  t306 = extract<31:24>(v2049)
  t307 = extract<23:16>(v2049)
  t308 = extract<15:8>(v2049)
  t309 = extract<63:56>(v2966)
  t310 = extract<55:48>(v2966)
  t311 = extract<47:40>(v2966)
  t312 = extract<39:32>(v2966)
  t313 = extract<31:24>(v2966)
  t314 = extract<23:16>(v2966)
  t315 = extract<15:8>(v2966)
  t316 = extract<63:56>(v2979)
  t317 = extract<55:48>(v2979)
  t318 = extract<47:40>(v2979)
  t319 = extract<39:32>(v2979)
  t320 = extract<31:24>(v2979)
  t321 = extract<23:16>(v2979)
  t322 = extract<15:8>(v2979)
  t323 = extract<63:56>(v3005)
  t324 = extract<55:48>(v3005)
  t325 = extract<47:40>(v3005)
  t326 = extract<39:32>(v3005)
  t327 = extract<31:24>(v3005)
  t328 = extract<23:16>(v3005)
  t329 = extract<15:8>(v3005)
  t330 = extract<63:56>(v3020)
  t331 = extract<55:48>(v3020)
  t332 = extract<47:40>(v3020)
  t333 = extract<39:32>(v3020)
  t334 = extract<31:24>(v3020)
  t335 = extract<23:16>(v3020)
  t336 = extract<15:8>(v3020)
  t337 = extract<63:56>(v3033)
  t338 = extract<55:48>(v3033)
  t339 = extract<47:40>(v3033)
  t340 = extract<39:32>(v3033)
  t341 = extract<31:24>(v3033)
  t342 = extract<23:16>(v3033)
  t343 = extract<15:8>(v3033)
  t344 = extract<63:56>(v3046)
  t345 = extract<55:48>(v3046)
  t346 = extract<47:40>(v3046)
  t347 = extract<39:32>(v3046)
  t348 = extract<31:24>(v3046)
  t349 = extract<23:16>(v3046)
  t350 = extract<15:8>(v3046)
  t351 = extract<63:56>(v3059)
  t352 = extract<55:48>(v3059)
  t353 = extract<47:40>(v3059)
  t354 = extract<39:32>(v3059)
  t355 = extract<31:24>(v3059)
  t356 = extract<23:16>(v3059)
  t357 = extract<15:8>(v3059)
  t358 = extract<63:56>(v3072)
  t359 = extract<55:48>(v3072)
  t360 = extract<47:40>(v3072)
  t361 = extract<39:32>(v3072)
  t362 = extract<31:24>(v3072)
  t363 = extract<23:16>(v3072)
  t364 = extract<15:8>(v3072)
  t365 = extract<31:0>(v5143)
  t366 = extract<31:0>(v5214)
  t367 = extract<31:0>(v5263)
  t368 = extract<63:56>(v5348)
  t369 = extract<55:48>(v5348)
  t370 = extract<47:40>(v5348)
  t371 = extract<39:32>(v5348)
  t372 = extract<31:24>(v5348)
  t373 = extract<23:16>(v5348)
  t374 = extract<15:8>(v5348)
  t375 = extract<31:0>(v5439)
  t376 = extract<31:0>(v5547)
  t377 = (v5586 - v5593)
  t378 = extract<31:0>(v5662)
  t379 = extract<31:0>(v5653)
  t380 = (extract<31:0>(v5632) & extract<31:0>(v5528))
  t381 = extract<63:56>(v5685)
  t382 = extract<55:48>(v5685)
  t383 = extract<47:40>(v5685)
  t384 = extract<39:32>(v5685)
  t385 = extract<31:24>(v5684)
  t386 = extract<23:16>(v5684)
  t387 = extract<15:8>(v5684)
  t388 = extract<31:0>(v5724)
  t389 = extract<31:0>(v5801)
  t390 = extract<63:56>(v5866)
  t391 = extract<55:48>(v5866)
  t392 = extract<47:40>(v5866)
  t393 = extract<39:32>(v5866)
  t394 = extract<31:24>(v5866)
  t395 = extract<23:16>(v5866)
  t396 = extract<15:8>(v5866)
  t397 = extract<31:0>(v5951)
  t398 = (v6000 - v6007)
  t399 = extract<31:0>(v6045)
  t400 = (0x1 & ((v5930 == 1) ? 0x1 : 0x0))
  t401 = zext<?>(v6074)
  t402 = (extract<31:0>(v6026) & v6075)
  t403 = extract<63:56>(v6079)
  t404 = extract<55:48>(v6079)
  t405 = extract<47:40>(v6079)
  t406 = extract<39:32>(v6079)
  t407 = extract<31:24>(v6078)
  t408 = extract<23:16>(v6078)
  t409 = extract<15:8>(v6078)
  t410 = extract<63:56>(v6108)
  t411 = extract<55:48>(v6108)
  t412 = extract<47:40>(v6108)
  t413 = extract<39:32>(v6108)
  t414 = extract<31:24>(v6108)
  t415 = extract<23:16>(v6108)
  t416 = extract<15:8>(v6108)
  t417 = extract<63:56>(v5903)
  t418 = extract<55:48>(v5903)
  t419 = extract<47:40>(v5903)
  t420 = extract<39:32>(v5903)
  t421 = extract<31:24>(v5903)
  t422 = extract<23:16>(v5903)
  t423 = extract<15:8>(v5903)
  t424 = extract<63:56>(v5921)
  t425 = extract<55:48>(v5921)
  t426 = extract<47:40>(v5921)
  t427 = extract<39:32>(v5921)
  t428 = extract<31:24>(v5921)
  t429 = extract<23:16>(v5921)
  t430 = extract<15:8>(v5921)
  t431 = extract<63:56>(v6192)
  t432 = extract<55:48>(v6192)
  t433 = extract<47:40>(v6192)
  t434 = extract<39:32>(v6192)
  t435 = extract<31:24>(v6192)
  t436 = extract<23:16>(v6192)
  t437 = extract<15:8>(v6192)
  t438 = extract<63:56>(v6806)
  t439 = extract<55:48>(v6806)
  t440 = extract<47:40>(v6806)
  t441 = extract<39:32>(v6806)
  t442 = extract<31:24>(v6806)
  t443 = extract<23:16>(v6806)
  t444 = extract<15:8>(v6806)
  t445 = extract<63:56>(v6933)
  t446 = extract<55:48>(v6933)
  t447 = extract<47:40>(v6933)
  t448 = extract<39:32>(v6933)
  t449 = extract<63:56>(v7036)
  t450 = extract<55:48>(v7036)
  t451 = extract<47:40>(v7036)
  t452 = extract<39:32>(v7036)
  t453 = extract<31:24>(v7036)
  t454 = extract<23:16>(v7036)
  t455 = extract<15:8>(v7036)
  t456 = extract<63:56>(v7138)
  t457 = extract<55:48>(v7138)
  t458 = extract<47:40>(v7138)
  t459 = extract<39:32>(v7138)
  t460 = extract<31:24>(v7138)
  t461 = extract<23:16>(v7138)
  t462 = extract<15:8>(v7138)
  t463 = extract<63:56>(v7182)
  t464 = extract<55:48>(v7182)
  t465 = extract<47:40>(v7182)
  t466 = extract<39:32>(v7182)
  t467 = extract<31:24>(v7182)
  t468 = extract<23:16>(v7182)
  t469 = extract<15:8>(v7182)
  t470 = extract<63:56>(v7207)
  t471 = extract<55:48>(v7207)
  t472 = extract<47:40>(v7207)
  t473 = extract<39:32>(v7207)
  t474 = extract<31:24>(v7207)
  t475 = extract<23:16>(v7207)
  t476 = extract<15:8>(v7207)
  t477 = extract<63:56>(v7241)
  t478 = extract<55:48>(v7241)
  t479 = extract<47:40>(v7241)
  t480 = extract<39:32>(v7241)
  t481 = extract<31:24>(v7241)
  t482 = extract<23:16>(v7241)
  t483 = extract<15:8>(v7241)
  t484 = extract<63:56>(v7538)
  t485 = extract<55:48>(v7538)
  t486 = extract<47:40>(v7538)
  t487 = extract<39:32>(v7538)
  t488 = extract<31:24>(v7538)
  t489 = extract<23:16>(v7538)
  t490 = extract<15:8>(v7538)
  t491 = extract<63:56>(v7000)
  t492 = extract<55:48>(v7000)
  t493 = extract<47:40>(v7000)
  t494 = extract<39:32>(v7000)
  t495 = extract<31:24>(v7000)
  t496 = extract<23:16>(v7000)
  t497 = extract<15:8>(v7000)
  t498 = extract<63:56>(v7562)
  t499 = extract<55:48>(v7562)
  t500 = extract<47:40>(v7562)
  t501 = extract<39:32>(v7562)
  t502 = extract<31:24>(v7562)
  t503 = extract<23:16>(v7562)
  t504 = extract<15:8>(v7562)
  t505 = extract<63:56>(v7577)
  t506 = extract<55:48>(v7577)
  t507 = extract<47:40>(v7577)
  t508 = extract<39:32>(v7577)
  t509 = extract<31:24>(v7577)
  t510 = extract<23:16>(v7577)
  t511 = extract<15:8>(v7577)
  t512 = extract<63:56>(v7790)
  t513 = extract<55:48>(v7790)
  t514 = extract<47:40>(v7790)
  t515 = extract<39:32>(v7790)
  t516 = extract<31:24>(v7790)
  t517 = extract<23:16>(v7790)
  t518 = extract<15:8>(v7790)
  t519 = extract<63:56>(v7992)
  t520 = extract<55:48>(v7992)
  t521 = extract<47:40>(v7992)
  t522 = extract<39:32>(v7992)
  t523 = extract<31:24>(v7992)
  t524 = extract<23:16>(v7992)
  t525 = extract<15:8>(v7992)
  t526 = extract<63:56>(v8017)
  t527 = extract<55:48>(v8017)
  t528 = extract<47:40>(v8017)
  t529 = extract<39:32>(v8017)
  t530 = extract<31:24>(v8017)
  t531 = extract<23:16>(v8017)
  t532 = extract<15:8>(v8017)
  t533 = extract<63:56>(v8244)
  t534 = extract<55:48>(v8244)
  t535 = extract<47:40>(v8244)
  t536 = extract<39:32>(v8244)
  t537 = extract<31:24>(v8244)
  t538 = extract<23:16>(v8244)
  t539 = extract<15:8>(v8244)
  t540 = extract<63:56>(v8353)
  t541 = extract<55:48>(v8353)
  t542 = extract<47:40>(v8353)
  t543 = extract<39:32>(v8353)
  t544 = extract<31:24>(v8353)
  t545 = extract<23:16>(v8353)
  t546 = extract<15:8>(v8353)
  t547 = extract<63:56>(v8384)
  t548 = extract<55:48>(v8384)
  t549 = extract<47:40>(v8384)
  t550 = extract<39:32>(v8384)
  t551 = extract<31:24>(v8384)
  t552 = extract<23:16>(v8384)
  t553 = extract<15:8>(v8384)
  t554 = extract<63:56>(v8593)
  t555 = extract<55:48>(v8593)
  t556 = extract<47:40>(v8593)
  t557 = extract<39:32>(v8593)
  t558 = extract<31:24>(v8593)
  t559 = extract<23:16>(v8593)
  t560 = extract<15:8>(v8593)
  t561 = extract<63:56>(v8660)
  t562 = extract<55:48>(v8660)
  t563 = extract<47:40>(v8660)
  t564 = extract<39:32>(v8660)
  t565 = extract<31:24>(v8660)
  t566 = extract<23:16>(v8660)
  t567 = extract<15:8>(v8660)
  t568 = extract<63:56>(v8745)
  t569 = extract<55:48>(v8745)
  t570 = extract<47:40>(v8745)
  t571 = extract<39:32>(v8745)
  t572 = extract<31:24>(v8745)
  t573 = extract<23:16>(v8745)
  t574 = extract<15:8>(v8745)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142459382: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408ef882: mov rbp, rsp
    rbp = v2770;

    // 0x1408ef88c: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1408ef894: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1408ef8a3: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1408ef8c2: mov rdx, r13
    rdx = v2825;

    // 0x1408ef8d9: mov r14, rdx
    r14 = v2829;

    // 0x1408ef8e4: mov r11, rax
    r11 = v2818;

    // 0x1408ef916: sub r9, r10
    r9 = v2909;

    // 0x1408ef91c: add r8, r10
    r8 = v2925;

    // 0x1408ef91f: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1408ef92a: imul r9, rax
    r9 = v2917;

    // 0x1408ef931: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1408ef93a: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1408ef94c: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1408ef958: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1408ef960: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1408ef96f: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1408ef97e: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1408ef98d: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1408ef99c: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1408ef9e9: sub r9, r10
    r9 = v3136;

    // 0x1408ef9ef: mov r14, rbx
    r14 = v2792;

    // 0x1408ef9f2: add r8, r10
    r8 = v3152;

    // 0x1408ef9f5: imul r9, rax
    r9 = v3144;

    // 0x1408efa25: mov r8, r13
    r8 = v3217;

    // 0x1408efa49: mov rdi, r14
    rdi = v3160;

    // 0x1408efa4c: mov r8, r14
    r8 = v3160;

    // 0x1408efa60: mov r14, rdi
    r14 = v3273;

    // 0x1408efa6a: sub rbx, r10
    rbx = v3313;

    // 0x1408efa7a: imul r11, rax
    r11 = v3331;

    // 0x1408efaa4: sub rbx, r10
    rbx = v3379;

    // 0x1408efaba: add r9, r10
    r9 = v3413;

    // 0x1408efac4: imul r14, rdi
    r14 = v3405;

    // 0x1408efafc: imul r9, rcx
    r9 = v3483;

    // 0x1408efb38: mov rax, qword ptr [rbp - 0x18]
    rax = v2829;

    // 0x1408efb50: mov r13, rsi
    r13 = v3462;

    // 0x1408efb53: xor r13, r12
    r13 = v3599;

    // 0x1408efb5a: mov rdx, r13
    rdx = v3610;

    // 0x1408efb6a: mov r14, r13
    r14 = v3610;

    // 0x1408efb95: mov r12, rsi
    r12 = v3462;

    // 0x1408efb98: xor r12, rax
    r12 = v3681;

    // 0x1408efb9f: mov rdx, r12
    rdx = v3692;

    // 0x1408efba6: mov r13, r12
    r13 = v3692;

    // 0x1408efbd4: mov rdx, rsi
    rdx = v3462;

    // 0x1408efbde: xor rdx, rax
    rdx = v3752;

    // 0x1408efbe5: mov r15, rdx
    r15 = v3774;

    // 0x1408efbec: mov r13, rdx
    r13 = v3774;

    // 0x1408efc28: mov r12, rsi
    r12 = v3462;

    // 0x1408efc2b: xor r12, r15
    r12 = v3854;

    // 0x1408efc32: mov rdx, r12
    rdx = v3865;

    // 0x1408efc39: mov r13, r12
    r13 = v3865;

    // 0x1408efc7f: mov r15, r10
    r15 = v3935;

    // 0x1408efc82: xor r15, rsi
    r15 = v3946;

    // 0x1408efc89: mov rdx, r15
    rdx = v3957;

    // 0x1408efc90: mov r13, r15
    r13 = v3957;

    // 0x1408efcaa: mov rdx, r10
    rdx = v3935;

    // 0x1408efcad: xor rdx, r15
    rdx = v3997;

    // 0x1408efcb4: mov rax, rdx
    rax = v4008;

    // 0x1408efcbb: mov r12, rdx
    r12 = v4008;

    // 0x1408efce0: mov rsi, r10
    rsi = v3935;

    // 0x1408efce3: xor rsi, rax
    rsi = v4063;

    // 0x1408efcea: mov rdx, rsi
    rdx = v4074;

    // 0x1408efcf1: mov r15, rsi
    r15 = v4074;

    // 0x1408efcfe: shr r15, cl
    r15 = v4095;

    // 0x1408efd40: xor r10, rax
    r10 = v4172;

    // 0x1408efd47: mov rdx, r10
    rdx = v4181;

    // 0x1408efd4e: mov rsi, r10
    rsi = v4181;

    // 0x1408efd85: mov rcx, rax
    rcx = v4262;

    // 0x1408efd88: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3273;

    // 0x1408efd8f: mov rsi, qword ptr [rbp - 8]
    rsi = v3522;

    // 0x1408efd96: sub r11, rdi
    r11 = v4283;

    // 0x1408efdaa: mov r10, rcx
    r10 = v4269;

    // 0x1408efdb1: add rax, r8
    rax = v4301;

    // 0x1408efdbe: mov r11, qword ptr [rbp - 0x40]
    r11 = v2807;

    // 0x1408efdc8: mov r9, qword ptr [rbp - 0x10]
    r9 = v2897;

    // 0x1408efdcc: imul rax, r9
    rax = v4326;

    // 0x1408efdd3: mov r8, rsi
    r8 = v4281;

    // 0x1408efdd6: sub rcx, rdi
    rcx = v4359;

    // 0x1408efdf0: add r8, rdi
    r8 = v4395;

    // 0x1408efdf6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3360;

    // 0x1408efdfa: imul rdx, rsi
    rdx = v4387;

    // 0x1408efe12: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2829;

    // 0x1408efe16: mov rcx, rdx
    rcx = v4453;

    // 0x1408efe39: mov r8, rdx
    r8 = v4484;

    // 0x1408efe4e: add rdi, rax
    rdi = v4446;

    // 0x1408efe65: add rax, rdx
    rax = v4526;

    // 0x1408efe68: imul rax, r9
    rax = v4538;

    // 0x1408efe93: imul rdx, rsi
    rdx = v4577;

    // 0x1408efed0: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2794;

    // 0x1408efed7: mov r12, rbx
    r12 = v4662;

    // 0x1408efedd: mov r13, rbx
    r13 = v4662;

    // 0x1408efeee: mov rax, r11
    rax = v4689;

    // 0x1408efefc: mov r14, r8
    r14 = v4702;

    // 0x1408eff0e: add r14, rdx
    r14 = v4715;

    // 0x1408eff11: mov rdx, r14
    rdx = v4730;

    // 0x1408eff14: add r14, rax
    r14 = v4695;

    // 0x1408eff31: mov rsi, r14
    rsi = v4740;

    // 0x1408eff37: mov r10, r14
    r10 = v4740;

    // 0x1408eff3a: add r14, rax
    r14 = v4764;

    // 0x1408eff3d: add rsi, rsi
    rsi = v4768;

    // 0x1408eff40: mov r15, r14
    r15 = v4777;

    // 0x1408eff43: sub r14, rsi
    r14 = v4777;

    // 0x1408eff59: imul r9, qword ptr [rbp - 0x10]
    r9 = v4652;

    // 0x1408eff92: mov r11, rdi
    r11 = v4757;

    // 0x1408effc2: mov rax, r11
    rax = v4914;

    // 0x1408f0003: imul rdx, qword ptr [rbp - 0x30]
    rdx = v5083;

    // 0x1408f001c: mov r15, qword ptr [rbp - 0x98]
    r15 = v3059;

    // 0x1408f0023: mov rax, r15
    rax = v5126;

    // 0x1408f0026: xor rax, r8
    rax = t1;

    // 0x1408f0029: imul rax, r8
    rax = t2;

    // 0x1408f002d: mov rsi, rax
    rsi = v5137;

    // 0x1408f0030: shr rsi, 0x3c
    rsi = t3;

    // 0x1408f0034: mov r14, qword ptr [rbp - 0x40]
    r14 = v2807;

    // 0x1408f0041: mov r10, rax
    r10 = v5137;

    // 0x1408f0046: shr r10, cl
    r10 = t4;

    // 0x1408f0049: mov ecx, esi
    rcx = t5;

    // 0x1408f004b: shr r10, cl
    r10 = t6;

    // 0x1408f004e: xor r10, rax
    r10 = t7;

    // 0x1408f005b: mov rdi, r15
    rdi = v5126;

    // 0x1408f005e: xor rdi, rax
    rdi = t8;

    // 0x1408f0061: imul rdi, rax
    rdi = t9;

    // 0x1408f0065: mov rsi, rdi
    rsi = v5208;

    // 0x1408f0068: shr rsi, 0x3c
    rsi = t10;

    // 0x1408f006c: mov rbx, rdi
    rbx = v5208;

    // 0x1408f0071: shr rbx, cl
    rbx = t11;

    // 0x1408f0074: mov ecx, esi
    rcx = t12;

    // 0x1408f0076: shr rbx, cl
    rbx = t13;

    // 0x1408f0079: imul r10, r8
    r10 = t14;

    // 0x1408f0087: mov r11, r15
    r11 = v5126;

    // 0x1408f008a: xor r11, r9
    r11 = t15;

    // 0x1408f008d: imul r11, r9
    r11 = t16;

    // 0x1408f0091: mov rsi, r11
    rsi = v5257;

    // 0x1408f0094: shr rsi, 0x3c
    rsi = t17;

    // 0x1408f0098: mov r8, r11
    r8 = v5257;

    // 0x1408f009d: shr r8, cl
    r8 = t18;

    // 0x1408f00a0: mov ecx, esi
    rcx = t19;

    // 0x1408f00a2: shr r8, cl
    r8 = t20;

    // 0x1408f00a5: xor rbx, rdi
    rbx = t21;

    // 0x1408f00a8: imul rbx, rax
    rbx = t22;

    // 0x1408f00ac: xor r8, r11
    r8 = t23;

    // 0x1408f00af: imul r8, r9
    r8 = t24;

    // 0x1408f00c5: mov r12, qword ptr [rbp - 0x20]
    r12 = v2866;

    // 0x1408f00e2: xor rbx, r10
    rbx = t25;

    // 0x1408f00f6: add rax, r12
    rax = v5366;

    // 0x1408f00f9: add rax, rbx
    rax = t26;

    // 0x1408f00fc: mov rdi, rax
    rdi = v5376;

    // 0x1408f00ff: xor r8, r10
    r8 = t27;

    // 0x1408f010e: xor rax, r8
    rax = t28;

    // 0x1408f0111: setne cl
    rcx = t29;

    // 0x1408f0122: mov r9, r15
    r9 = v5126;

    // 0x1408f0125: xor r9, r8
    r9 = t30;

    // 0x1408f0128: imul r9, r8
    r9 = t31;

    // 0x1408f012c: mov rsi, r9
    rsi = v5433;

    // 0x1408f012f: shr rsi, 0x3c
    rsi = t32;

    // 0x1408f0133: mov r11, r9
    r11 = v5433;

    // 0x1408f0138: shr r11, cl
    r11 = t33;

    // 0x1408f013b: mov ecx, esi
    rcx = t34;

    // 0x1408f013d: shr r11, cl
    r11 = t35;

    // 0x1408f0140: xor r11, r9
    r11 = t36;

    // 0x1408f0143: imul r11, r8
    r11 = t37;

    // 0x1408f0147: xor r11, r10
    r11 = t38;

    // 0x1408f0156: xor rcx, r11
    rcx = t39;

    // 0x1408f0159: setne sil
    rsi = t40;

    // 0x1408f0164: or rcx, rax
    rcx = t41;

    // 0x1408f0167: sete r11b
    r11 = t42;

    // 0x1408f0175: mov r8, r15
    r8 = v5126;

    // 0x1408f0178: xor r8, rax
    r8 = t43;

    // 0x1408f017b: imul r8, rax
    r8 = t44;

    // 0x1408f017f: mov rsi, r8
    rsi = v5541;

    // 0x1408f0182: shr rsi, 0x3c
    rsi = t45;

    // 0x1408f0186: mov r9, r8
    r9 = v5541;

    // 0x1408f018b: shr r9, cl
    r9 = t46;

    // 0x1408f018e: mov ecx, esi
    rcx = t47;

    // 0x1408f0190: shr r9, cl
    r9 = t48;

    // 0x1408f0193: xor r9, r8
    r9 = t49;

    // 0x1408f0196: imul r9, rax
    r9 = t50;

    // 0x1408f019a: xor r9, r10
    r9 = t51;

    // 0x1408f01ae: setne dl
    rdx = t52;

    // 0x1408f01b8: sete cl
    rcx = t53;

    // 0x1408f01bb: mov r9, rcx
    r9 = v5630;

    // 0x1408f01c8: mov r10, r15
    r10 = v5126;

    // 0x1408f01cb: mov r8, r15
    r8 = v5126;

    // 0x1408f01ce: xor r8, rax
    r8 = t54;

    // 0x1408f01d1: imul r8, rax
    r8 = t55;

    // 0x1408f01d5: mov rdx, r8
    rdx = v5647;

    // 0x1408f01d8: shr rdx, 0x3c
    rdx = t56;

    // 0x1408f01dc: mov rsi, r8
    rsi = v5647;

    // 0x1408f01df: mov r15b, byte ptr [rbp - 0x60]
    r15 = t57;

    // 0x1408f01e3: mov ecx, r15d
    rcx = t58;

    // 0x1408f01e6: shr rsi, cl
    rsi = t59;

    // 0x1408f01e9: mov ecx, edx
    rcx = t60;

    // 0x1408f01eb: shr rsi, cl
    rsi = t61;

    // 0x1408f01ee: and r9d, r11d
    r9 = t62;

    // 0x1408f01f1: mov r13, r9
    r13 = v5685;

    // 0x1408f0202: mov r11, r10
    r11 = v5636;

    // 0x1408f0205: mov rbx, r10
    rbx = v5636;

    // 0x1408f0208: xor r11, r9
    r11 = t63;

    // 0x1408f020b: imul r11, r9
    r11 = t64;

    // 0x1408f020f: mov rdx, r11
    rdx = v5718;

    // 0x1408f0212: shr rdx, 0x3c
    rdx = t65;

    // 0x1408f0216: mov r10, r11
    r10 = v5718;

    // 0x1408f0219: mov ecx, r15d
    rcx = t66;

    // 0x1408f021c: shr r10, cl
    r10 = t67;

    // 0x1408f021f: mov ecx, edx
    rcx = t68;

    // 0x1408f0221: shr r10, cl
    r10 = t69;

    // 0x1408f0224: xor rsi, r8
    rsi = t70;

    // 0x1408f0227: imul rsi, rax
    rsi = t71;

    // 0x1408f022b: xor r10, r11
    r10 = t72;

    // 0x1408f022e: imul r10, r9
    r10 = t73;

    // 0x1408f0232: xor rsi, r10
    rsi = t74;

    // 0x1408f023f: mov r11, rbx
    r11 = v5709;

    // 0x1408f0242: mov r8, rbx
    r8 = v5709;

    // 0x1408f0245: xor r8, rax
    r8 = t75;

    // 0x1408f0248: imul r8, rax
    r8 = t76;

    // 0x1408f024c: mov rdx, r8
    rdx = v5795;

    // 0x1408f024f: shr rdx, 0x3c
    rdx = t77;

    // 0x1408f0253: mov r9, r8
    r9 = v5795;

    // 0x1408f0256: mov ecx, r15d
    rcx = t78;

    // 0x1408f0259: shr r9, cl
    r9 = t79;

    // 0x1408f025c: mov ecx, edx
    rcx = t80;

    // 0x1408f025e: shr r9, cl
    r9 = t81;

    // 0x1408f026b: xor rcx, rsi
    rcx = t82;

    // 0x1408f026e: xor r9, r8
    r9 = t83;

    // 0x1408f0271: imul r9, rax
    r9 = t84;

    // 0x1408f0275: xor r9, r10
    r9 = t85;

    // 0x1408f0282: xor rax, r9
    rax = t86;

    // 0x1408f0285: imul rdi, r13
    rdi = t87;

    // 0x1408f0293: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2897;

    // 0x1408f02a0: sub r12, rdi
    r12 = t88;

    // 0x1408f02ad: add rdi, r12
    rdi = t89;

    // 0x1408f02b0: imul rdi, rdx
    rdi = v5913;

    // 0x1408f02b4: or rax, rcx
    rax = t90;

    // 0x1408f02b7: sete bl
    rbx = t91;

    // 0x1408f02c4: mov r8, r11
    r8 = v5784;

    // 0x1408f02c7: xor r8, rax
    r8 = t92;

    // 0x1408f02ca: imul r8, rax
    r8 = t93;

    // 0x1408f02ce: mov rdx, r8
    rdx = v5945;

    // 0x1408f02d1: shr rdx, 0x3c
    rdx = t94;

    // 0x1408f02d5: mov r9, r8
    r9 = v5945;

    // 0x1408f02d8: mov ecx, r15d
    rcx = t95;

    // 0x1408f02db: shr r9, cl
    r9 = t96;

    // 0x1408f02de: mov ecx, edx
    rcx = t97;

    // 0x1408f02e0: shr r9, cl
    r9 = t98;

    // 0x1408f02e3: xor r9, r8
    r9 = t99;

    // 0x1408f02e6: imul r9, rax
    r9 = t100;

    // 0x1408f02ec: and al, bl
    rax = t101;

    // 0x1408f02ee: xor r9, r10
    r9 = t102;

    // 0x1408f0300: sete dl
    rdx = t103;

    // 0x1408f0303: mov rbx, rdx
    rbx = v6024;

    // 0x1408f0310: mov r9, r11
    r9 = v5784;

    // 0x1408f0313: xor r9, r8
    r9 = t104;

    // 0x1408f0316: imul r9, r8
    r9 = t105;

    // 0x1408f031a: mov rdx, r9
    rdx = v6039;

    // 0x1408f031d: shr rdx, 0x3c
    rdx = t106;

    // 0x1408f0321: mov r11, r9
    r11 = v6039;

    // 0x1408f0324: mov ecx, r15d
    rcx = t107;

    // 0x1408f0327: shr r11, cl
    r11 = t108;

    // 0x1408f032a: mov ecx, edx
    rcx = t109;

    // 0x1408f032c: shr r11, cl
    r11 = t110;

    // 0x1408f032f: movzx eax, al
    rax = t111;

    // 0x1408f0332: and ebx, eax
    rbx = t112;

    // 0x1408f0338: xor r11, r9
    r11 = t113;

    // 0x1408f033b: imul r11, r8
    r11 = t114;

    // 0x1408f033f: xor r11, r10
    r11 = t115;

    // 0x1408f0350: lea rax, [r12 + r11]
    rax = t116;

    // 0x1408f035b: sub rax, rdi
    rax = t117;

    // 0x1408f0368: add r10, rax
    r10 = t118;

    // 0x1408f036b: mov rax, qword ptr [rbp - 0x70]
    rax = v4269;

    // 0x1408f0375: imul r10, rbx
    r10 = t119;

    // 0x1408f0379: lea rcx, [rdi + r10]
    rcx = t120;

    // 0x1408f0381: mov rbx, r12
    rbx = v5903;

    // 0x1408f0384: sub rbx, rcx
    rbx = t121;

    // 0x1408f0391: add r13, rbx
    r13 = t122;

    // 0x1408f0398: sub rbx, r13
    rbx = v6207;

    // 0x1408f03a5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2794;

    // 0x1408f03ac: mov r15, rsi
    r15 = v6239;

    // 0x1408f03af: xor r15, r12
    r15 = v6237;

    // 0x1408f03b6: mov rdx, r15
    rdx = v6250;

    // 0x1408f03c0: mov rdi, r14
    rdi = v5150;

    // 0x1408f03c7: mov r14, r15
    r14 = v6250;

    // 0x1408f03de: add r11, rbx
    r11 = t123;

    // 0x1408f03eb: mov rdx, rsi
    rdx = v6239;

    // 0x1408f03ee: xor rdx, rbx
    rdx = v6312;

    // 0x1408f03f5: mov r9, rdx
    r9 = v6323;

    // 0x1408f03fc: mov r8, rdx
    r8 = v6323;

    // 0x1408f0425: mov r9, rsi
    r9 = v6239;

    // 0x1408f0428: mov r12, rsi
    r12 = v6239;

    // 0x1408f042b: xor r9, r15
    r9 = v6385;

    // 0x1408f0432: mov rdx, r9
    rdx = v6398;

    // 0x1408f0439: mov rbx, r9
    rbx = v6398;

    // 0x1408f046c: mov r15, qword ptr [rbp - 0x30]
    r15 = v3360;

    // 0x1408f047d: imul r11, rsi
    r11 = v6304;

    // 0x1408f0491: mov r8, r12
    r8 = v6389;

    // 0x1408f0494: xor r8, rsi
    r8 = v6504;

    // 0x1408f049b: mov rdx, r8
    rdx = v6515;

    // 0x1408f04a2: mov r9, r8
    r9 = v6515;

    // 0x1408f04d3: mov rdx, qword ptr [rbp - 8]
    rdx = v4425;

    // 0x1408f04e8: mov r9, rdx
    r9 = v6595;

    // 0x1408f04f5: mov r8, r12
    r8 = v6389;

    // 0x1408f04f8: xor r8, rsi
    r8 = v6604;

    // 0x1408f04ff: mov rdx, r8
    rdx = v6615;

    // 0x1408f0506: mov rbx, r8
    rbx = v6615;

    // 0x1408f051d: add rbx, qword ptr [rbp - 0xe8]
    rbx = t124;

    // 0x1408f0524: sub rbx, qword ptr [rbp - 0xf0]
    rbx = t125;

    // 0x1408f052b: sub rbx, r10
    rbx = t126;

    // 0x1408f052e: sub rbx, r13
    rbx = v6682;

    // 0x1408f0531: sub rbx, r11
    rbx = t127;

    // 0x1408f053e: add rdx, rbx
    rdx = t128;

    // 0x1408f0541: mov rax, qword ptr [rbp - 0x100]
    rax = v5327;

    // 0x1408f0548: add rax, qword ptr [rbp - 0xe0]
    rax = v2941;

    // 0x1408f054f: add rax, qword ptr [rbp - 0xf8]
    rax = t129;

    // 0x1408f0556: add rax, qword ptr [rbp - 0x10]
    rax = t130;

    // 0x1408f055a: add rax, r13
    rax = v6734;

    // 0x1408f055d: add rax, r11
    rax = t131;

    // 0x1408f0560: mov rcx, rax
    rcx = v6750;

    // 0x1408f056d: add rax, rcx
    rax = t132;

    // 0x1408f0570: mov rsi, rax
    rsi = v6762;

    // 0x1408f057b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3462;

    // 0x1408f0582: mov rax, r8
    rax = v6789;

    // 0x1408f0588: mov rdi, r9
    rdi = v6602;

    // 0x1408f058f: add rsi, rdx
    rsi = v6770;

    // 0x1408f0596: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2966;

    // 0x1408f059a: sub rdx, rax
    rdx = v6825;

    // 0x1408f059d: mov r10, qword ptr [rbp - 0x68]
    r10 = v5685;

    // 0x1408f05a1: mov rcx, r10
    rcx = v6835;

    // 0x1408f05a4: mov r9, qword ptr [rbp - 0x20]
    r9 = v2866;

    // 0x1408f05a8: or rcx, r9
    rcx = v6837;

    // 0x1408f05ab: imul rcx, rdx
    rcx = t133;

    // 0x1408f05af: add rax, rcx
    rax = v6848;

    // 0x1408f05b2: mov r14, r15
    r14 = v6587;

    // 0x1408f05b9: mov rsi, r15
    rsi = v6587;

    // 0x1408f05bc: sub rsi, rax
    rsi = t134;

    // 0x1408f05bf: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5885;

    // 0x1408f05c6: imul rsi, r11
    rsi = v6875;

    // 0x1408f05ca: add rcx, rsi
    rcx = t135;

    // 0x1408f05cd: sub rdx, rcx
    rdx = t136;

    // 0x1408f05d0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3059;

    // 0x1408f05d7: sub rcx, rax
    rcx = t137;

    // 0x1408f05da: sub rcx, rsi
    rcx = t138;

    // 0x1408f05dd: add rsi, rax
    rsi = t139;

    // 0x1408f05e0: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6170;

    // 0x1408f05e4: or rbx, qword ptr [rbp - 0x18]
    rbx = v6079;

    // 0x1408f05e8: mov rax, rbx
    rax = v6933;

    // 0x1408f05eb: imul rax, rdx
    rax = t140;

    // 0x1408f05ef: sub rcx, rax
    rcx = t141;

    // 0x1408f05f2: sub rdx, rax
    rdx = t142;

    // 0x1408f05f5: add rsi, rax
    rsi = t143;

    // 0x1408f05f8: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6478;

    // 0x1408f05ff: imul rcx, r12
    rcx = v6946;

    // 0x1408f0603: mov rax, rdx
    rax = v6954;

    // 0x1408f0606: sub rax, rcx
    rax = t144;

    // 0x1408f0609: add rsi, rcx
    rsi = t145;

    // 0x1408f0610: mov r15, rdi
    r15 = v6800;

    // 0x1408f0613: add rsi, rax
    rsi = v6986;

    // 0x1408f0616: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3033;

    // 0x1408f061d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2979;

    // 0x1408f0621: sub rdi, rdx
    rdi = t146;

    // 0x1408f0624: mov rax, r11
    rax = v6883;

    // 0x1408f0627: or rax, r9
    rax = v7020;

    // 0x1408f062a: or rax, r10
    rax = t147;

    // 0x1408f062d: or rax, rbx
    rax = t148;

    // 0x1408f0638: imul rax, rdi
    rax = t149;

    // 0x1408f063c: mov rcx, r14
    rcx = v6860;

    // 0x1408f063f: sub rcx, rdx
    rcx = t150;

    // 0x1408f0642: sub rcx, rax
    rcx = t151;

    // 0x1408f0645: sub rdi, rax
    rdi = t152;

    // 0x1408f0648: add rax, rdx
    rax = t153;

    // 0x1408f064b: imul rcx, r12
    rcx = v7079;

    // 0x1408f064f: add rax, rcx
    rax = t154;

    // 0x1408f0652: sub rdi, rcx
    rdi = t155;

    // 0x1408f065d: add rdi, rax
    rdi = v7107;

    // 0x1408f0664: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5409;

    // 0x1408f0668: or rcx, r12
    rcx = t156;

    // 0x1408f066b: or rcx, qword ptr [rbp - 0x78]
    rcx = t157;

    // 0x1408f066f: or rcx, qword ptr [rbp - 0x108]
    rcx = t158;

    // 0x1408f0676: mov rax, rbx
    rax = v6933;

    // 0x1408f0679: or rax, r11
    rax = t159;

    // 0x1408f0680: or rcx, r15
    rcx = v7173;

    // 0x1408f0683: or rcx, rax
    rcx = t160;

    // 0x1408f0694: imul rax, rcx
    rax = t161;

    // 0x1408f06a2: add rcx, rax
    rcx = t162;

    // 0x1408f06a5: imul rcx, qword ptr [rbp - 0x80]
    rcx = t163;

    // 0x1408f06ae: mov rcx, r8
    rcx = v6789;

    // 0x1408f06b3: mov r9, qword ptr [rbp - 0x38]
    r9 = v2992;

    // 0x1408f06cb: mov r10, r9
    r10 = v7260;

    // 0x1408f06d7: mov rax, r8
    rax = v6789;

    // 0x1408f06da: mov r9, r8
    r9 = v6789;

    // 0x1408f06e1: mov r14, r10
    r14 = v7285;

    // 0x1408f071b: or rdi, r13
    rdi = v7420;

    // 0x1408f071e: mov r13, r9
    r13 = v7310;

    // 0x1408f0744: mov r10, qword ptr [rbp - 0x120]
    r10 = v4605;

    // 0x1408f074b: mov r9, qword ptr [rbp - 0x110]
    r9 = v5105;

    // 0x1408f0768: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2673;

    // 0x1408f076f: mov rax, qword ptr [rbp - 0x30]
    rax = v6806;

    // 0x1408f077a: mov rax, qword ptr [rbp - 0x50]
    rax = v7138;

    // 0x1408f0782: seta al
    rax = t164;

    // 0x1408f0785: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7241;

    // 0x1408f07c8: or rax, rcx
    rax = v7672;

    // 0x1408f07ea: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3020;

    // 0x1408f07f1: sub rsi, rax
    rsi = v7716;

    // 0x1408f07f4: mov rcx, rsi
    rcx = v7718;

    // 0x1408f07f7: imul rcx, qword ptr [rbp - 0x10]
    rcx = t165;

    // 0x1408f07fc: sub rdx, rax
    rdx = v7697;

    // 0x1408f07ff: add rax, rcx
    rax = v7728;

    // 0x1408f0802: sub rdx, rcx
    rdx = t166;

    // 0x1408f0805: sub rsi, rcx
    rsi = t167;

    // 0x1408f0808: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6478;

    // 0x1408f080f: imul rdx, r9
    rdx = v7748;

    // 0x1408f0813: add rax, rdx
    rax = t168;

    // 0x1408f0816: sub rsi, rdx
    rsi = t169;

    // 0x1408f081e: add rsi, rax
    rsi = v7770;

    // 0x1408f083e: mov rax, qword ptr [rbp - 0xd8]
    rax = v3046;

    // 0x1408f0845: imul r11, rax
    r11 = t170;

    // 0x1408f0849: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3195;

    // 0x1408f0850: sub r11, rcx
    r11 = v7829;

    // 0x1408f0853: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2866;

    // 0x1408f085b: add r11, rcx
    r11 = v7833;

    // 0x1408f0868: add rcx, qword ptr [rbp - 0x128]
    rcx = t171;

    // 0x1408f086f: mov r8, rcx
    r8 = v7859;

    // 0x1408f088e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3072;

    // 0x1408f0895: imul r14, rbx
    r14 = t172;

    // 0x1408f0899: mov r10, qword ptr [rbp - 8]
    r10 = v6587;

    // 0x1408f089d: sub rbx, r10
    rbx = v7883;

    // 0x1408f08a0: mov r12, rbx
    r12 = v7891;

    // 0x1408f08a3: mov rdx, rsi
    rdx = v7843;

    // 0x1408f08ce: imul r13, rax
    r13 = t173;

    // 0x1408f08d2: sub r13, r11
    r13 = v7941;

    // 0x1408f08d5: mov rax, qword ptr [rbp - 0x68]
    rax = v5685;

    // 0x1408f08d9: imul r13, rax
    r13 = t174;

    // 0x1408f08dd: mov rcx, r10
    rcx = v7889;

    // 0x1408f08e0: add rcx, r12
    rcx = v7903;

    // 0x1408f08e7: sub r14, rcx
    r14 = v7885;

    // 0x1408f08ea: imul r14, rax
    r14 = t175;

    // 0x1408f08ee: imul r8, rax
    r8 = t176;

    // 0x1408f0903: add rcx, rdx
    rcx = v8007;

    // 0x1408f0906: imul rcx, rax
    rcx = t177;

    // 0x1408f090e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2794;

    // 0x1408f094e: mov r15, rdx
    r15 = v8046;

    // 0x1408f0951: sub r15, rsi
    r15 = v8065;

    // 0x1408f0954: add r15, r8
    r15 = v8058;

    // 0x1408f095c: add r15, r8
    r15 = v8083;

    // 0x1408f095f: add rcx, rsi
    rcx = v8032;

    // 0x1408f0962: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5885;

    // 0x1408f0971: sub rdx, r15
    rdx = v8046;

    // 0x1408f0974: mov r8, rdx
    r8 = v8111;

    // 0x1408f0977: sub r8, rsi
    r8 = v8119;

    // 0x1408f097a: add r8, qword ptr [rbp - 0x130]
    r8 = v5039;

    // 0x1408f0981: add r15, rcx
    r15 = v8093;

    // 0x1408f0984: add rax, rdx
    rax = v8111;

    // 0x1408f098c: sub r8, rax
    r8 = v8129;

    // 0x1408f098f: sub rdx, rax
    rdx = v8111;

    // 0x1408f0992: add r15, rax
    r15 = v8153;

    // 0x1408f0995: imul r8, r9
    r8 = v8157;

    // 0x1408f099c: add r15, r8
    r15 = v8181;

    // 0x1408f099f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6998;

    // 0x1408f09a7: add r15, rdx
    r15 = v8193;

    // 0x1408f09aa: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2673;

    // 0x1408f09c2: imul rax, qword ptr [rbp - 0x48]
    rax = t178;

    // 0x1408f09d1: add rcx, rax
    rcx = t179;

    // 0x1408f09d4: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t180;

    // 0x1408f09e3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3046;

    // 0x1408f09ea: sub rcx, r11
    rcx = v8259;

    // 0x1408f09ed: mov r15, qword ptr [rbp - 0x50]
    r15 = v7697;

    // 0x1408f09f1: sub r15, r11
    r15 = v8269;

    // 0x1408f09f4: lea rax, [r11 + r13]
    rax = v7955;

    // 0x1408f09f8: sub rcx, r13
    rcx = t181;

    // 0x1408f09fb: sub r15, r13
    r15 = t182;

    // 0x1408f09fe: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7182;

    // 0x1408f0a02: imul rdx, rcx
    rdx = t183;

    // 0x1408f0a06: add rax, rdx
    rax = t184;

    // 0x1408f0a09: sub r15, rdx
    r15 = t185;

    // 0x1408f0a0c: sub rcx, rdx
    rcx = t186;

    // 0x1408f0a0f: imul r15, r9
    r15 = v8311;

    // 0x1408f0a13: add rax, r15
    rax = t187;

    // 0x1408f0a16: sub rcx, r15
    rcx = t188;

    // 0x1408f0a1d: mov r11, rsi
    r11 = v8201;

    // 0x1408f0a20: add rcx, rax
    rcx = v8331;

    // 0x1408f0a2a: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3462;

    // 0x1408f0a31: mov rax, qword ptr [rbp - 8]
    rax = v7961;

    // 0x1408f0a35: sub r13, rax
    r13 = v8372;

    // 0x1408f0a38: add rax, r14
    rax = v7988;

    // 0x1408f0a3f: sub r13, r14
    r13 = t189;

    // 0x1408f0a42: add r14, r12
    r14 = v7988;

    // 0x1408f0a45: sub rbx, r14
    rbx = t190;

    // 0x1408f0a48: mov r14, r13
    r14 = v8403;

    // 0x1408f0a4b: imul r14, r10
    r14 = v8427;

    // 0x1408f0a4f: mov r15, qword ptr [rbp - 0x20]
    r15 = v7924;

    // 0x1408f0a53: sub r15, qword ptr [rbp - 0x38]
    r15 = t191;

    // 0x1408f0a61: add rax, r15
    rax = t192;

    // 0x1408f0a64: imul rax, r10
    rax = v8445;

    // 0x1408f0a68: sub rbx, r14
    rbx = t193;

    // 0x1408f0a6b: mov r10, qword ptr [rbp - 0x58]
    r10 = v6933;

    // 0x1408f0a6f: imul r10, rbx
    r10 = t194;

    // 0x1408f0a73: sub r13, r14
    r13 = t195;

    // 0x1408f0a76: sub r13, r10
    r13 = t196;

    // 0x1408f0a79: imul r13, r9
    r13 = v8479;

    // 0x1408f0a7d: mov r8, r9
    r8 = v7764;

    // 0x1408f0a80: sub r15, rax
    r15 = t197;

    // 0x1408f0a8d: add rsi, r15
    rsi = t198;

    // 0x1408f0a90: imul rsi, qword ptr [rbp - 0x18]
    rsi = t199;

    // 0x1408f0a95: sub r15, rsi
    r15 = t200;

    // 0x1408f0aa2: add rdi, r15
    rdi = t201;

    // 0x1408f0aa5: mov r9, qword ptr [rbp - 0x70]
    r9 = v6170;

    // 0x1408f0aad: sub r15, rdi
    r15 = v8515;

    // 0x1408f0aba: add rdx, r15
    rdx = t202;

    // 0x1408f0abd: mov rcx, r8
    rcx = v8491;

    // 0x1408f0ac0: imul rdx, r8
    rdx = v8549;

    // 0x1408f0ac4: or rcx, r11
    rcx = v8557;

    // 0x1408f0ac7: or rcx, qword ptr [rbp - 0x10]
    rcx = t203;

    // 0x1408f0acb: mov r8, qword ptr [rbp - 0x98]
    r8 = v3059;

    // 0x1408f0ad2: mov r12, qword ptr [rbp - 0x148]
    r12 = v3087;

    // 0x1408f0ad9: sub r8, r12
    r8 = v8577;

    // 0x1408f0adc: imul rcx, r8
    rcx = t204;

    // 0x1408f0ae0: add rcx, r12
    rcx = v8589;

    // 0x1408f0ae3: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x1408f0af2: mov rcx, qword ptr [rbp - 8]
    rcx = v8384;

    // 0x1408f0af6: add rcx, r14
    rcx = t205;

    // 0x1408f0af9: add rcx, r10
    rcx = t206;

    // 0x1408f0afc: sub rbx, r10
    rbx = t207;

    // 0x1408f0aff: add rcx, r13
    rcx = t208;

    // 0x1408f0b02: sub rbx, r13
    rbx = t209;

    // 0x1408f0b09: add rbx, rcx
    rbx = v8640;

    // 0x1408f0b14: mov r8, qword ptr [rbp - 0x118]
    r8 = v6108;

    // 0x1408f0b1b: mov r10, qword ptr [rbp - 0x88]
    r10 = v7992;

    // 0x1408f0b22: sub r8, r10
    r8 = t210;

    // 0x1408f0b2f: add rcx, r8
    rcx = t211;

    // 0x1408f0b32: imul rcx, qword ptr [rbp - 0x18]
    rcx = t212;

    // 0x1408f0b37: add rcx, r10
    rcx = t213;

    // 0x1408f0b44: sub r8, rcx
    r8 = t214;

    // 0x1408f0b4b: add rcx, qword ptr [rbp - 0xe0]
    rcx = t215;

    // 0x1408f0b5c: add r9, rcx
    r9 = t216;

    // 0x1408f0b5f: add r9, r8
    r9 = v8737;

    // 0x1408f0b6a: sub r15, rdx
    r15 = t217;

    // 0x1408f0b77: add rcx, r15
    rcx = t218;

    // 0x1408f0b7e: mov r8, qword ptr [rbp - 0x40]
    r8 = v7907;

    // 0x1408f0b82: add r8, qword ptr [rbp - 0xa8]
    r8 = v3018;

    // 0x1408f0b89: add r8, qword ptr [rbp - 0x38]
    r8 = t219;

    // 0x1408f0b8d: add r8, rax
    r8 = t220;

    // 0x1408f0b90: add r8, rsi
    r8 = t221;

    // 0x1408f0b93: add r8, rdi
    r8 = v8812;

    // 0x1408f0b96: add r8, rdx
    r8 = t222;

    // 0x1408f0b99: add r8, rcx
    r8 = v8828;

    // 0x1408f0b9c: add r8, qword ptr [rbp - 0x30]
    r8 = t223;

    // 0x1408f0baa: add rax, r8
    rax = t224;

    // 0x1408f0bb4: pop rbp
    rbp = v2057;

    // 0x1404262a1: mov rsp, r12
    rsp = v8601;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7000;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7562;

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
    rsi = v7577;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7790;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8207;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8244;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8353;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8593;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8660;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404262b1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t225;
    *(uint8_t*)0x7fff001fee4e = t226;
    *(uint8_t*)0x7fff001fee4d = t227;
    *(uint8_t*)0x7fff001fee4c = t228;
    *(uint8_t*)0x7fff001fee4b = t229;
    *(uint8_t*)0x7fff001fee4a = t230;
    *(uint8_t*)0x7fff001fee49 = t231;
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
    *(uint8_t*)0x7fff001fee77 = t232;
    *(uint8_t*)0x7fff001fee76 = t233;
    *(uint8_t*)0x7fff001fee75 = t234;
    *(uint8_t*)0x7fff001fee74 = t235;
    *(uint8_t*)0x7fff001fee73 = t236;
    *(uint8_t*)0x7fff001fee72 = t237;
    *(uint8_t*)0x7fff001fee71 = t238;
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
    *(uint8_t*)0x7fff001fee97 = t239;
    *(uint8_t*)0x7fff001fee96 = t240;
    *(uint8_t*)0x7fff001fee95 = t241;
    *(uint8_t*)0x7fff001fee94 = t242;
    *(uint8_t*)0x7fff001fee93 = t243;
    *(uint8_t*)0x7fff001fee92 = t244;
    *(uint8_t*)0x7fff001fee91 = t245;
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
    *(uint8_t*)0x7fff001feecf = t246;
    *(uint8_t*)0x7fff001feece = t247;
    *(uint8_t*)0x7fff001feecd = t248;
    *(uint8_t*)0x7fff001feecc = t249;
    *(uint8_t*)0x7fff001feecb = t250;
    *(uint8_t*)0x7fff001feeca = t251;
    *(uint8_t*)0x7fff001feec9 = t252;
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
    *(uint8_t*)0x7fff001fee27 = t253;
    *(uint8_t*)0x7fff001fee26 = t254;
    *(uint8_t*)0x7fff001fee25 = t255;
    *(uint8_t*)0x7fff001fee24 = t256;
    *(uint8_t*)0x7fff001fee23 = t257;
    *(uint8_t*)0x7fff001fee22 = t258;
    *(uint8_t*)0x7fff001fee21 = t259;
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
    *(uint8_t*)0x7fff001fef2f = t260;
    *(uint8_t*)0x7fff001fef2e = t261;
    *(uint8_t*)0x7fff001fef2d = t262;
    *(uint8_t*)0x7fff001fef2c = t263;
    *(uint8_t*)0x7fff001fef2b = t264;
    *(uint8_t*)0x7fff001fef2a = t265;
    *(uint8_t*)0x7fff001fef29 = t266;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t267;
    *(uint8_t*)0x7fff001fef3e = t268;
    *(uint8_t*)0x7fff001fef3d = t269;
    *(uint8_t*)0x7fff001fef3c = t270;
    *(uint8_t*)0x7fff001fef3b = t271;
    *(uint8_t*)0x7fff001fef3a = t272;
    *(uint8_t*)0x7fff001fef39 = t273;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t274;
    *(uint8_t*)0x7fff001fef46 = t275;
    *(uint8_t*)0x7fff001fef45 = t276;
    *(uint8_t*)0x7fff001fef44 = t277;
    *(uint8_t*)0x7fff001fef43 = t278;
    *(uint8_t*)0x7fff001fef42 = t279;
    *(uint8_t*)0x7fff001fef41 = t280;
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
    *(uint8_t*)0x7fff001fef67 = t281;
    *(uint8_t*)0x7fff001fef66 = t282;
    *(uint8_t*)0x7fff001fef65 = t283;
    *(uint8_t*)0x7fff001fef64 = t284;
    *(uint8_t*)0x7fff001fef63 = t285;
    *(uint8_t*)0x7fff001fef62 = t286;
    *(uint8_t*)0x7fff001fef61 = t287;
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
    *(uint8_t*)0x7fff001fef97 = t288;
    *(uint8_t*)0x7fff001fef96 = t289;
    *(uint8_t*)0x7fff001fef95 = t290;
    *(uint8_t*)0x7fff001fef94 = t291;
    *(uint8_t*)0x7fff001fef93 = t292;
    *(uint8_t*)0x7fff001fef92 = t293;
    *(uint8_t*)0x7fff001fef91 = t294;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t295;
    *(uint8_t*)0x7fff001fef9e = t296;
    *(uint8_t*)0x7fff001fef9d = t297;
    *(uint8_t*)0x7fff001fef9c = t298;
    *(uint8_t*)0x7fff001fef9b = t299;
    *(uint8_t*)0x7fff001fef9a = t300;
    *(uint8_t*)0x7fff001fef99 = t301;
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
    *(uint8_t*)0x7fff001fefb7 = t302;
    *(uint8_t*)0x7fff001fefb6 = t303;
    *(uint8_t*)0x7fff001fefb5 = t304;
    *(uint8_t*)0x7fff001fefb4 = t305;
    *(uint8_t*)0x7fff001fefb3 = t306;
    *(uint8_t*)0x7fff001fefb2 = t307;
    *(uint8_t*)0x7fff001fefb1 = t308;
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

    // 0x1403b7475: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142459393: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424593a4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408ef881: push rbp
    *(uint8_t*)0x7fff001fee37 = t281;
    *(uint8_t*)0x7fff001fee36 = t282;
    *(uint8_t*)0x7fff001fee35 = t283;
    *(uint8_t*)0x7fff001fee34 = t284;
    *(uint8_t*)0x7fff001fee33 = t285;
    *(uint8_t*)0x7fff001fee32 = t286;
    *(uint8_t*)0x7fff001fee31 = t287;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408ef89c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x1408ef8dc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2829;

    // 0x1408ef8f1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbdf36fa80565afb1;

    // 0x1408ef903: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xbdf36fa80565afb2;

    // 0x1408ef923: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x2c;
    *(uint8_t*)0x7fff001fed56 = 0xaf;
    *(uint8_t*)0x7fff001fed55 = 0x37;
    *(uint8_t*)0x7fff001fed54 = 0xd9;
    *(uint8_t*)0x7fff001fed53 = 0xaa;
    *(uint8_t*)0x7fff001fed52 = 0x40;
    *(uint8_t*)0x7fff001fed51 = 0x7e;
    *(uint64_t*)0x7fff001fed50 = v2941;

    // 0x1408ef936: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t309;
    *(uint8_t*)0x7fff001fedde = t310;
    *(uint8_t*)0x7fff001feddd = t311;
    *(uint8_t*)0x7fff001feddc = t312;
    *(uint8_t*)0x7fff001feddb = t313;
    *(uint8_t*)0x7fff001fedda = t314;
    *(uint8_t*)0x7fff001fedd9 = t315;
    *(uint64_t*)0x7fff001fedd8 = v2966;

    // 0x1408ef93f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t316;
    *(uint8_t*)0x7fff001fede6 = t317;
    *(uint8_t*)0x7fff001fede5 = t318;
    *(uint8_t*)0x7fff001fede4 = t319;
    *(uint8_t*)0x7fff001fede3 = t320;
    *(uint8_t*)0x7fff001fede2 = t321;
    *(uint8_t*)0x7fff001fede1 = t322;
    *(uint64_t*)0x7fff001fede0 = v2979;

    // 0x1408ef948: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2992;

    // 0x1408ef954: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t323;
    *(uint8_t*)0x7fff001fedb6 = t324;
    *(uint8_t*)0x7fff001fedb5 = t325;
    *(uint8_t*)0x7fff001fedb4 = t326;
    *(uint8_t*)0x7fff001fedb3 = t327;
    *(uint8_t*)0x7fff001fedb2 = t328;
    *(uint8_t*)0x7fff001fedb1 = t329;
    *(uint64_t*)0x7fff001fedb0 = v3005;

    // 0x1408ef968: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t330;
    *(uint8_t*)0x7fff001fecfe = t331;
    *(uint8_t*)0x7fff001fecfd = t332;
    *(uint8_t*)0x7fff001fecfc = t333;
    *(uint8_t*)0x7fff001fecfb = t334;
    *(uint8_t*)0x7fff001fecfa = t335;
    *(uint8_t*)0x7fff001fecf9 = t336;
    *(uint64_t*)0x7fff001fecf8 = v3020;

    // 0x1408ef977: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t337;
    *(uint8_t*)0x7fff001fed66 = t338;
    *(uint8_t*)0x7fff001fed65 = t339;
    *(uint8_t*)0x7fff001fed64 = t340;
    *(uint8_t*)0x7fff001fed63 = t341;
    *(uint8_t*)0x7fff001fed62 = t342;
    *(uint8_t*)0x7fff001fed61 = t343;
    *(uint64_t*)0x7fff001fed60 = v3033;

    // 0x1408ef986: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t344;
    *(uint8_t*)0x7fff001fed5e = t345;
    *(uint8_t*)0x7fff001fed5d = t346;
    *(uint8_t*)0x7fff001fed5c = t347;
    *(uint8_t*)0x7fff001fed5b = t348;
    *(uint8_t*)0x7fff001fed5a = t349;
    *(uint8_t*)0x7fff001fed59 = t350;
    *(uint64_t*)0x7fff001fed58 = v3046;

    // 0x1408ef995: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t351;
    *(uint8_t*)0x7fff001fed9e = t352;
    *(uint8_t*)0x7fff001fed9d = t353;
    *(uint8_t*)0x7fff001fed9c = t354;
    *(uint8_t*)0x7fff001fed9b = t355;
    *(uint8_t*)0x7fff001fed9a = t356;
    *(uint8_t*)0x7fff001fed99 = t357;
    *(uint64_t*)0x7fff001fed98 = v3059;

    // 0x1408ef9a4: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t358;
    *(uint8_t*)0x7fff001fedae = t359;
    *(uint8_t*)0x7fff001fedad = t360;
    *(uint8_t*)0x7fff001fedac = t361;
    *(uint8_t*)0x7fff001fedab = t362;
    *(uint8_t*)0x7fff001fedaa = t363;
    *(uint8_t*)0x7fff001feda9 = t364;
    *(uint64_t*)0x7fff001feda8 = v3072;

    // 0x1408ef9b9: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3087;

    // 0x1408ef9de: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2866;

    // 0x1408ef9f9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2897;

    // 0x1408efa0e: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3195;

    // 0x1408efa4f: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3160;

    // 0x1408efa56: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3018;

    // 0x1408efa63: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3273;

    // 0x1408efa8a: cmp r15, rbx
    *(bytes<0>*)<sym> = 0xb013e1f75cf40e4;

    // 0x1408efac0: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3360;

    // 0x1408efb13: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3522;

    // 0x1408efb34: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x1408efb3f: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1408efbd7: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3462;

    // 0x1408efc5d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x66902015d6ff1c09;

    // 0x1408efd30: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1408efd6f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x60a0124ab0f184b7;

    // 0x1408efdad: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4269;

    // 0x1408efe01: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4425;

    // 0x1408efe9a: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xba;
    *(uint8_t*)0x7fff001fed16 = 0xf;
    *(uint8_t*)0x7fff001fed15 = 0x47;
    *(uint8_t*)0x7fff001fed14 = 0x3d;
    *(uint8_t*)0x7fff001fed13 = 0x4;
    *(uint8_t*)0x7fff001fed12 = 0xa7;
    *(uint8_t*)0x7fff001fed11 = 0x60;
    *(uint64_t*)0x7fff001fed10 = v4605;

    // 0x1408eff0a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4715;

    // 0x1408eff60: cmp r14, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408eff9b: cmp qword ptr [rbp - 0x18], rdx
    *(bytes<0>*)<sym> = v4715;

    // 0x1408effa3: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4757;

    // 0x1408effbf: cmp r15, r10
    *(bytes<0>*)<sym> = v4812;

    // 0x1408effd5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x94;
    *(uint8_t*)0x7fff001fed06 = 0xbc;
    *(uint8_t*)0x7fff001fed05 = 0xfb;
    *(uint8_t*)0x7fff001fed04 = 0xc1;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1c;
    *(uint8_t*)0x7fff001fed01 = 0x72;
    *(uint64_t*)0x7fff001fed00 = v5039;

    // 0x1408f000b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x94;
    *(uint8_t*)0x7fff001fed26 = 0xbc;
    *(uint8_t*)0x7fff001fed25 = 0xfb;
    *(uint8_t*)0x7fff001fed24 = 0xc1;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1c;
    *(uint8_t*)0x7fff001fed21 = 0x72;
    *(uint64_t*)0x7fff001fed20 = v5105;

    // 0x1408f0049: mov ecx, esi
    *(bytes<0>*)<sym> = t365;

    // 0x1408f0074: mov ecx, esi
    *(bytes<0>*)<sym> = t366;

    // 0x1408f00a0: mov ecx, esi
    *(bytes<0>*)<sym> = t367;

    // 0x1408f00cd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5327;

    // 0x1408f00e5: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t368;
    *(uint8_t*)0x7fff001fed0e = t369;
    *(uint8_t*)0x7fff001fed0d = t370;
    *(uint8_t*)0x7fff001fed0c = t371;
    *(uint8_t*)0x7fff001fed0b = t372;
    *(uint8_t*)0x7fff001fed0a = t373;
    *(uint8_t*)0x7fff001fed09 = t374;
    *(uint64_t*)0x7fff001fed08 = v5348;

    // 0x1408f0114: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5409;

    // 0x1408f013b: mov ecx, esi
    *(bytes<0>*)<sym> = t375;

    // 0x1408f015d: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5501;

    // 0x1408f018e: mov ecx, esi
    *(bytes<0>*)<sym> = t376;

    // 0x1408f01ab: cmp r9, rax
    *(bytes<0>*)<sym> = t377;

    // 0x1408f01b1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5617;

    // 0x1408f01e3: mov ecx, r15d
    *(bytes<0>*)<sym> = t378;

    // 0x1408f01e9: mov ecx, edx
    *(bytes<0>*)<sym> = t379;

    // 0x1408f01ee: and r9d, r11d
    *(bytes<0>*)<sym> = t380;

    // 0x1408f01f4: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t381;
    *(uint8_t*)0x7fff001fedce = t382;
    *(uint8_t*)0x7fff001fedcd = t383;
    *(uint8_t*)0x7fff001fedcc = t384;
    *(uint8_t*)0x7fff001fedcb = t385;
    *(uint8_t*)0x7fff001fedca = t386;
    *(uint8_t*)0x7fff001fedc9 = t387;
    *(uint64_t*)0x7fff001fedc8 = v5685;

    // 0x1408f0219: mov ecx, r15d
    *(bytes<0>*)<sym> = t378;

    // 0x1408f021f: mov ecx, edx
    *(bytes<0>*)<sym> = t388;

    // 0x1408f0256: mov ecx, r15d
    *(bytes<0>*)<sym> = t378;

    // 0x1408f025c: mov ecx, edx
    *(bytes<0>*)<sym> = t389;

    // 0x1408f0289: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t390;
    *(uint8_t*)0x7fff001fed3e = t391;
    *(uint8_t*)0x7fff001fed3d = t392;
    *(uint8_t*)0x7fff001fed3c = t393;
    *(uint8_t*)0x7fff001fed3b = t394;
    *(uint8_t*)0x7fff001fed3a = t395;
    *(uint8_t*)0x7fff001fed39 = t396;
    *(uint64_t*)0x7fff001fed38 = v5866;

    // 0x1408f0299: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5885;

    // 0x1408f02d8: mov ecx, r15d
    *(bytes<0>*)<sym> = t378;

    // 0x1408f02de: mov ecx, edx
    *(bytes<0>*)<sym> = t397;

    // 0x1408f02fd: cmp r9, rcx
    *(bytes<0>*)<sym> = t398;

    // 0x1408f0324: mov ecx, r15d
    *(bytes<0>*)<sym> = t378;

    // 0x1408f032a: mov ecx, edx
    *(bytes<0>*)<sym> = t399;

    // 0x1408f032f: movzx eax, al
    *(bytes<0>*)<sym> = t400;
    *(bytes<0>*)<sym> = t401;

    // 0x1408f0332: and ebx, eax
    *(bytes<0>*)<sym> = t402;

    // 0x1408f0334: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t403;
    *(uint8_t*)0x7fff001fee1e = t404;
    *(uint8_t*)0x7fff001fee1d = t405;
    *(uint8_t*)0x7fff001fee1c = t406;
    *(uint8_t*)0x7fff001fee1b = t407;
    *(uint8_t*)0x7fff001fee1a = t408;
    *(uint8_t*)0x7fff001fee19 = t409;
    *(uint64_t*)0x7fff001fee18 = v6079;

    // 0x1408f0342: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t410;
    *(uint8_t*)0x7fff001fed1e = t411;
    *(uint8_t*)0x7fff001fed1d = t412;
    *(uint8_t*)0x7fff001fed1c = t413;
    *(uint8_t*)0x7fff001fed1b = t414;
    *(uint8_t*)0x7fff001fed1a = t415;
    *(uint8_t*)0x7fff001fed19 = t416;
    *(uint64_t*)0x7fff001fed18 = v6108;

    // 0x1408f0349: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t417;
    *(uint8_t*)0x7fff001fed4e = t418;
    *(uint8_t*)0x7fff001fed4d = t419;
    *(uint8_t*)0x7fff001fed4c = t420;
    *(uint8_t*)0x7fff001fed4b = t421;
    *(uint8_t*)0x7fff001fed4a = t422;
    *(uint8_t*)0x7fff001fed49 = t423;
    *(uint64_t*)0x7fff001fed48 = v5903;

    // 0x1408f0354: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t424;
    *(uint8_t*)0x7fff001fed46 = t425;
    *(uint8_t*)0x7fff001fed45 = t426;
    *(uint8_t*)0x7fff001fed44 = t427;
    *(uint8_t*)0x7fff001fed43 = t428;
    *(uint8_t*)0x7fff001fed42 = t429;
    *(uint8_t*)0x7fff001fed41 = t430;
    *(uint64_t*)0x7fff001fed40 = v5921;

    // 0x1408f0371: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6170;

    // 0x1408f037d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t431;
    *(uint8_t*)0x7fff001fee26 = t432;
    *(uint8_t*)0x7fff001fee25 = t433;
    *(uint8_t*)0x7fff001fee24 = t434;
    *(uint8_t*)0x7fff001fee23 = t435;
    *(uint8_t*)0x7fff001fee22 = t436;
    *(uint8_t*)0x7fff001fee21 = t437;
    *(uint64_t*)0x7fff001fee20 = v6192;

    // 0x1408f0476: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6478;

    // 0x1408f04c6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x442a52525343fa15;

    // 0x1408f0592: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t438;
    *(uint8_t*)0x7fff001fee06 = t439;
    *(uint8_t*)0x7fff001fee05 = t440;
    *(uint8_t*)0x7fff001fee04 = t441;
    *(uint8_t*)0x7fff001fee03 = t442;
    *(uint8_t*)0x7fff001fee02 = t443;
    *(uint8_t*)0x7fff001fee01 = t444;
    *(uint64_t*)0x7fff001fee00 = v6806;

    // 0x1408f05b5: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v6587;

    // 0x1408f0630: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t445;
    *(uint8_t*)0x7fff001fedde = t446;
    *(uint8_t*)0x7fff001feddd = t447;
    *(uint8_t*)0x7fff001feddc = t448;
    *(uint8_t*)0x7fff001feddb = t407;
    *(uint8_t*)0x7fff001fedda = t408;
    *(uint8_t*)0x7fff001fedd9 = t409;
    *(uint64_t*)0x7fff001fedd8 = v6933;

    // 0x1408f0634: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t449;
    *(uint8_t*)0x7fff001fee26 = t450;
    *(uint8_t*)0x7fff001fee25 = t451;
    *(uint8_t*)0x7fff001fee24 = t452;
    *(uint8_t*)0x7fff001fee23 = t453;
    *(uint8_t*)0x7fff001fee22 = t454;
    *(uint8_t*)0x7fff001fee21 = t455;
    *(uint64_t*)0x7fff001fee20 = v7036;

    // 0x1408f0655: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6998;

    // 0x1408f0660: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t456;
    *(uint8_t*)0x7fff001fede6 = t457;
    *(uint8_t*)0x7fff001fede5 = t458;
    *(uint8_t*)0x7fff001fede4 = t459;
    *(uint8_t*)0x7fff001fede3 = t460;
    *(uint8_t*)0x7fff001fede2 = t461;
    *(uint8_t*)0x7fff001fede1 = t462;
    *(uint64_t*)0x7fff001fede0 = v7138;

    // 0x1408f067c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t463;
    *(uint8_t*)0x7fff001fedbe = t464;
    *(uint8_t*)0x7fff001fedbd = t465;
    *(uint8_t*)0x7fff001fedbc = t466;
    *(uint8_t*)0x7fff001fedbb = t467;
    *(uint8_t*)0x7fff001fedba = t468;
    *(uint8_t*)0x7fff001fedb9 = t469;
    *(uint64_t*)0x7fff001fedb8 = v7182;

    // 0x1408f0686: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t470;
    *(uint8_t*)0x7fff001fedee = t471;
    *(uint8_t*)0x7fff001feded = t472;
    *(uint8_t*)0x7fff001fedec = t473;
    *(uint8_t*)0x7fff001fedeb = t474;
    *(uint8_t*)0x7fff001fedea = t475;
    *(uint8_t*)0x7fff001fede9 = t476;
    *(uint64_t*)0x7fff001fede8 = v7207;

    // 0x1408f06aa: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t477;
    *(uint8_t*)0x7fff001fedb6 = t478;
    *(uint8_t*)0x7fff001fedb5 = t479;
    *(uint8_t*)0x7fff001fedb4 = t480;
    *(uint8_t*)0x7fff001fedb3 = t481;
    *(uint8_t*)0x7fff001fedb2 = t482;
    *(uint8_t*)0x7fff001fedb1 = t483;
    *(uint64_t*)0x7fff001fedb0 = v7241;

    // 0x1408f06f7: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f06ff: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1408f0729: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v7443;

    // 0x1408f0733: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f0752: mov qword ptr [r15 + r10], r9
    *(uint8_t*)0x7fff001ff00f = 0x94;
    *(uint8_t*)0x7fff001ff00e = 0xbc;
    *(uint8_t*)0x7fff001ff00d = 0xfb;
    *(uint8_t*)0x7fff001ff00c = 0xc1;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x72;
    *(uint64_t*)0x7fff001ff008 = v7484;

    // 0x1408f0758: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f0765: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xfffe8000;

    // 0x1408f0773: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t484;
    *(uint8_t*)0x7fff001fee46 = t485;
    *(uint8_t*)0x7fff001fee45 = t486;
    *(uint8_t*)0x7fff001fee44 = t487;
    *(uint8_t*)0x7fff001fee43 = t488;
    *(uint8_t*)0x7fff001fee42 = t489;
    *(uint8_t*)0x7fff001fee41 = t490;
    *(uint64_t*)0x7fff001fee40 = v7538;

    // 0x1408f0776: mov qword ptr [r8 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t491;
    *(uint8_t*)0x7fff001fee4e = t492;
    *(uint8_t*)0x7fff001fee4d = t493;
    *(uint8_t*)0x7fff001fee4c = t494;
    *(uint8_t*)0x7fff001fee4b = t495;
    *(uint8_t*)0x7fff001fee4a = t496;
    *(uint8_t*)0x7fff001fee49 = t497;
    *(uint64_t*)0x7fff001fee48 = v7000;

    // 0x1408f077e: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t498;
    *(uint8_t*)0x7fff001fee76 = t499;
    *(uint8_t*)0x7fff001fee75 = t500;
    *(uint8_t*)0x7fff001fee74 = t501;
    *(uint8_t*)0x7fff001fee73 = t502;
    *(uint8_t*)0x7fff001fee72 = t503;
    *(uint8_t*)0x7fff001fee71 = t504;
    *(uint64_t*)0x7fff001fee70 = v7562;

    // 0x1408f0789: mov qword ptr [r8 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t505;
    *(uint8_t*)0x7fff001feece = t506;
    *(uint8_t*)0x7fff001feecd = t507;
    *(uint8_t*)0x7fff001feecc = t508;
    *(uint8_t*)0x7fff001feecb = t509;
    *(uint8_t*)0x7fff001feeca = t510;
    *(uint8_t*)0x7fff001feec9 = t511;
    *(uint64_t*)0x7fff001feec8 = v7577;

    // 0x1408f0796: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffe8000;

    // 0x1408f07e6: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7697;

    // 0x1408f0821: mov qword ptr [r8 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t512;
    *(uint8_t*)0x7fff001fef2e = t513;
    *(uint8_t*)0x7fff001fef2d = t514;
    *(uint8_t*)0x7fff001fef2c = t515;
    *(uint8_t*)0x7fff001fef2b = t516;
    *(uint8_t*)0x7fff001fef2a = t517;
    *(uint8_t*)0x7fff001fef29 = t518;
    *(uint64_t*)0x7fff001fef28 = v7790;

    // 0x1408f0831: mov dword ptr [rbp - 0x24], eax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x1408f08ae: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7907;

    // 0x1408f08c0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7924;

    // 0x1408f08e3: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7961;

    // 0x1408f08f2: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t519;
    *(uint8_t*)0x7fff001fedae = t520;
    *(uint8_t*)0x7fff001fedad = t521;
    *(uint8_t*)0x7fff001fedac = t522;
    *(uint8_t*)0x7fff001fedab = t523;
    *(uint8_t*)0x7fff001fedaa = t524;
    *(uint8_t*)0x7fff001feda9 = t525;
    *(uint64_t*)0x7fff001feda8 = v7992;

    // 0x1408f090a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t526;
    *(uint8_t*)0x7fff001fedfe = t527;
    *(uint8_t*)0x7fff001fedfd = t528;
    *(uint8_t*)0x7fff001fedfc = t529;
    *(uint8_t*)0x7fff001fedfb = t530;
    *(uint8_t*)0x7fff001fedfa = t531;
    *(uint8_t*)0x7fff001fedf9 = t532;
    *(uint64_t*)0x7fff001fedf8 = v8017;

    // 0x1408f09b1: mov qword ptr [rdi + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x94;
    *(uint8_t*)0x7fff001fef36 = 0xbc;
    *(uint8_t*)0x7fff001fef35 = 0xfb;
    *(uint8_t*)0x7fff001fef34 = 0xc1;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1c;
    *(uint8_t*)0x7fff001fef31 = 0x72;
    *(uint64_t*)0x7fff001fef30 = v8207;

    // 0x1408f09dc: mov qword ptr [rdi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t533;
    *(uint8_t*)0x7fff001fef66 = t534;
    *(uint8_t*)0x7fff001fef65 = t535;
    *(uint8_t*)0x7fff001fef64 = t536;
    *(uint8_t*)0x7fff001fef63 = t537;
    *(uint8_t*)0x7fff001fef62 = t538;
    *(uint8_t*)0x7fff001fef61 = t539;
    *(uint64_t*)0x7fff001fef60 = v8244;

    // 0x1408f0a23: mov qword ptr [rdi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t540;
    *(uint8_t*)0x7fff001fef96 = t541;
    *(uint8_t*)0x7fff001fef95 = t542;
    *(uint8_t*)0x7fff001fef94 = t543;
    *(uint8_t*)0x7fff001fef93 = t544;
    *(uint8_t*)0x7fff001fef92 = t545;
    *(uint8_t*)0x7fff001fef91 = t546;
    *(uint64_t*)0x7fff001fef90 = v8353;

    // 0x1408f0a3b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t547;
    *(uint8_t*)0x7fff001fee2e = t548;
    *(uint8_t*)0x7fff001fee2d = t549;
    *(uint8_t*)0x7fff001fee2c = t550;
    *(uint8_t*)0x7fff001fee2b = t551;
    *(uint8_t*)0x7fff001fee2a = t552;
    *(uint8_t*)0x7fff001fee29 = t553;
    *(uint64_t*)0x7fff001fee28 = v8384;

    // 0x1408f0aea: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t554;
    *(uint8_t*)0x7fff001fef9e = t555;
    *(uint8_t*)0x7fff001fef9d = t556;
    *(uint8_t*)0x7fff001fef9c = t557;
    *(uint8_t*)0x7fff001fef9b = t558;
    *(uint8_t*)0x7fff001fef9a = t559;
    *(uint8_t*)0x7fff001fef99 = t560;
    *(uint64_t*)0x7fff001fef98 = v8593;

    // 0x1408f0b0c: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t561;
    *(uint8_t*)0x7fff001fefb6 = t562;
    *(uint8_t*)0x7fff001fefb5 = t563;
    *(uint8_t*)0x7fff001fefb4 = t564;
    *(uint8_t*)0x7fff001fefb3 = t565;
    *(uint8_t*)0x7fff001fefb2 = t566;
    *(uint8_t*)0x7fff001fefb1 = t567;
    *(uint64_t*)0x7fff001fefb0 = v8660;

    // 0x1408f0b62: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t568;
    *(uint8_t*)0x7fff001fefde = t569;
    *(uint8_t*)0x7fff001fefdd = t570;
    *(uint8_t*)0x7fff001fefdc = t571;
    *(uint8_t*)0x7fff001fefdb = t572;
    *(uint8_t*)0x7fff001fefda = t573;
    *(uint8_t*)0x7fff001fefd9 = t574;
    *(uint64_t*)0x7fff001fefd8 = v8745;

    // 0x1404262a4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x62;
    *(uint64_t*)0x7fff001fee38 = 0x1404262a9;

    // 0x1404262b1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x62;
    *(uint64_t*)0x7fff001feff8 = 0x1404262b5;

    // 0x94bcfbc1001c87d7: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = 0xac;
```
