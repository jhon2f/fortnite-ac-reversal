# Devirtualized pseudocode — chain driver_14046b35c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046b35c` |
| seed | `0x93ae01438bec9f0d` |
| insns_emulated | `2776` |
| expected_insns | `2715` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140425d87` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2448 |
| raw mem_writes | 2732 |
| stmts after lifting | 5180 |
| constant-only writes before fold | 3275 |
| constant-only writes after fold  | 3275 |
| byte-stores coalesced | 272 |
| stmts killed by DCE | 2118 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff220
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3425 + v2403)
    t2 = (v5865 ^ v5861)
    t3 = (v5867 * v5861)
    t4 = (v5878 >> 0x3c)
    t5 = (v5887 >> 0x20)
    t6 = (v5889 >> (zext<64>(extract<7:0>(v5880)) & 0x3f))
    t7 = (v5896 ^ v5874)
    t8 = (v5912 ^ v5910)
    t9 = (v5914 * v5910)
   t10 = (v5925 >> 0x3c)
   t11 = (v5934 >> 0x20)
   t12 = (v5936 >> (zext<64>(extract<7:0>(v5927)) & 0x3f))
   t13 = (v5903 * v5861)
   t14 = (v5943 ^ v5921)
   t15 = (v5954 * v5910)
   t16 = (v5961 ^ v5950)
   t17 = (v5974 ^ v5972)
   t18 = (v5976 * v5972)
   t19 = (v5987 >> 0x3c)
   t20 = (v5996 >> 0x20)
   t21 = (v5998 >> (zext<64>(extract<7:0>(v5989)) & 0x3f))
   t22 = (v6012 ^ v5965)
   t23 = (v6005 ^ v5983)
   t24 = (v6021 * v5972)
   t25 = (v6028 ^ v5950)
   t26 = (v6039 ^ v6032)
   t27 = (v6041 | v6014)
   t28 = (v6057 ^ v6055)
   t29 = (v6059 * v6055)
   t30 = (v6070 >> 0x3c)
   t31 = (v6079 >> 0x20)
   t32 = (v6081 >> (zext<64>(extract<7:0>(v6072)) & 0x3f))
   t33 = (v6088 ^ v6066)
   t34 = (v6095 * v6055)
   t35 = (v6102 ^ v5950)
   t36 = (v6113 ^ v6106)
   t37 = (v6115 | v6048)
   t38 = concat(0x0, ((v6155 == 1) ? 0x1 : 0x0))
   t39 = (v6183 ^ v6181)
   t40 = (v6185 * v6181)
   t41 = (v6196 >> 0x3c)
   t42 = (v6205 >> 0x20)
   t43 = (v6207 >> (zext<64>(extract<7:0>(v6198)) & 0x3f))
   t44 = (v6214 ^ v6192)
   t45 = (v6221 * v6181)
   t46 = (v6228 ^ v5950)
   t47 = (v6250 - v5206)
   t48 = (v6252 - v5315)
   t49 = (v6260 - v5471)
   t50 = (v6292 + v6284)
   t51 = (v6392 * v6394)
   t52 = (v6406 * v6404)
   t53 = (v6408 + v6396)
   t54 = (v6400 * v6390)
   t55 = (v6435 * v6394)
   t56 = (v6437 + v6431)
   t57 = (v6394 * v6790)
   t58 = (v6792 + v6431)
   t59 = (v6441 + v6783)
   t60 = (v6806 + v6441)
   t61 = (v6796 - v6822)
   t62 = (v6812 - v6822)
   t63 = (v7141 - v7148)
   t64 = (v7158 + v7150)
   t65 = (v7254 * v7250)
   t66 = (v7250 * v7260)
   t67 = (v7262 + v7148)
   t68 = (v7148 * v7260)
   t69 = (v7160 + v7256)
   t70 = (v7256 - v7288)
   t71 = (v7278 - v7288)
   t72 = (v7317 - v7313)
   t73 = (v7274 + v7303)
   t74 = (v7339 - v7313)
   t75 = (v7435 * v7431)
   t76 = (v7452 * v7429)
   t77 = (v7431 * v7458)
   t78 = (v7460 + v7454)
   t79 = (v7581 - v7517)
   t80 = (v7607 + v7599)
   t81 = (v7303 - v7355)
   t82 = (v6412 + v6822)
   t83 = (v7955 + v7951)
   t84 = (v7965 - v7951)
   t85 = (v7947 - v7951)
   t86 = (v7266 + v7288)
   t87 = (v8117 + v7355)
   t88 = (v8200 + v8164)
   t89 = (v8260 * v3552)
   t90 = (v8271 + v8267)
   t91 = (v9370 ^ v9368)
   t92 = (v9374 * v9368)
   t93 = (v9385 >> 0x3c)
   t94 = (v9394 >> 0x20)
   t95 = (v9396 >> (zext<64>(extract<7:0>(v9387)) & 0x3f))
   t96 = (v9403 ^ v9381)
   t97 = (v9410 * v9368)
   t98 = (v9423 ^ v9421)
   t99 = (v9425 * v9421)
  t100 = (v9436 >> 0x3c)
  t101 = (v9445 >> 0x20)
  t102 = (v9447 >> (zext<64>(extract<7:0>(v9438)) & 0x3f))
  t103 = (v9454 ^ v9432)
  t104 = (v9461 * v9421)
  t105 = (v9468 ^ v9417)
  t106 = (v9481 ^ v9479)
  t107 = (v9494 * v9479)
  t108 = (v9505 >> 0x3c)
  t109 = (v9514 >> 0x20)
  t110 = (v9516 >> (zext<64>(extract<7:0>(v9507)) & 0x3f))
  t111 = (v9530 ^ v9472)
  t112 = (v9523 ^ v9501)
  t113 = (v9539 * v9479)
  t114 = (v9546 ^ v9417)
  t115 = (v9557 ^ v9550)
  t116 = (v9559 | v9532)
  t117 = (v9575 ^ v9573)
  t118 = (v9577 * v9573)
  t119 = (v9588 >> 0x3c)
  t120 = (v9597 >> 0x20)
  t121 = (v9599 >> (zext<64>(extract<7:0>(v9590)) & 0x3f))
  t122 = (v9606 ^ v9584)
  t123 = (v9613 * v9573)
  t124 = (v9620 ^ v9417)
  t125 = (v9631 ^ v9624)
  t126 = (v9633 | v9566)
  t127 = concat(extract<63:8>(v9566), ((v9654 == 0) ? 0x1 : 0x0))
  t128 = (v9677 + v9681)
  t129 = (v9704 ^ v9702)
  t130 = (v9708 * v9702)
  t131 = (v9719 >> 0x3c)
  t132 = (v9728 >> 0x20)
  t133 = (v9730 >> (zext<64>(extract<7:0>(v9721)) & 0x3f))
  t134 = (v9737 ^ v9715)
  t135 = (v9753 ^ v9751)
  t136 = (v9755 * v9751)
  t137 = (v9766 >> 0x3c)
  t138 = (v9775 >> 0x20)
  t139 = (v9777 >> (zext<64>(extract<7:0>(v9768)) & 0x3f))
  t140 = (v9744 * v9702)
  t141 = (v9784 ^ v9762)
  t142 = (v9795 * v9751)
  t143 = (v9802 ^ v9791)
  t144 = concat(extract<63:8>(v9566), ((v9828 == 1) ? 0x1 : 0x0))
  t145 = (v9845 ^ v9832)
  t146 = (v9847 * v9832)
  t147 = (v9858 >> 0x3c)
  t148 = (v9867 >> 0x20)
  t149 = (v9869 >> (zext<64>(extract<7:0>(v9860)) & 0x3f))
  t150 = concat(extract<63:8>(v9566), 0x0)
  t151 = (v9876 ^ v9854)
  t152 = (v9890 * v9832)
  t153 = (v9897 ^ v9791)
  t154 = concat(0xb9f9c894d7794a, ((v9927 == 1) ? 0x1 : 0x0))
  t155 = (v9933 ^ v9931)
  t156 = (v9935 * v9931)
  t157 = (v9946 >> 0x3c)
  t158 = (v9955 >> 0x20)
  t159 = (v9957 >> (zext<64>(extract<7:0>(v9948)) & 0x3f))
  t160 = (v9964 ^ v9942)
  t161 = (v9971 * v9931)
  t162 = (v9978 ^ v9791)
  t163 = concat(0x0, ((v10004 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v10259)
  t165 = (v10768 - v10618)
  t166 = (v10783 + v10775)
  t167 = (v10793 + v10618)
  t168 = -(v11401)
  t169 = (v12366 ^ v12364)
  t170 = (v12368 * v12364)
  t171 = (v12379 >> 0x3c)
  t172 = (v12388 >> 0x20)
  t173 = (v12390 >> (zext<64>(extract<7:0>(v12381)) & 0x3f))
  t174 = (v12397 ^ v12375)
  t175 = (v12404 * v12364)
  t176 = (v12411 ^ v9791)
  t177 = (v12447 - v12194)
  t178 = (v12497 + v12489)
  t179 = (v12571 - v12564)
  t180 = (v12581 + v12573)
  t181 = (v12644 - v12618)
  t182 = (v12660 + v12652)
  t183 = (v12583 - v12618)
  t184 = (v12618 + v12564)
  t185 = (v12706 + v12698)
  t186 = concat(extract<63:8>(v12698), 0x26)
  t187 = (v12997 - v12999)
  t188 = (v13011 + v13021)
  t189 = (v13001 - v13021)
  t190 = (v13103 ^ v13099)
  t191 = (v13105 * v13099)
  t192 = (v13116 >> 0x3c)
  t193 = (v13125 >> 0x20)
  t194 = (v13127 >> (zext<64>(extract<7:0>(v13118)) & 0x3f))
  t195 = (v13101 ^ v13152)
  t196 = (v13154 * v13152)
  t197 = (v13165 >> 0x3c)
  t198 = (v13174 >> 0x20)
  t199 = (v13176 >> (zext<64>(extract<7:0>(v13167)) & 0x3f))
  t200 = (v13134 ^ v13112)
  t201 = (v13190 * v13099)
  t202 = (v13183 ^ v13161)
  t203 = (v13201 * v13152)
  t204 = (v13208 ^ v13197)
  t205 = (v13219 ^ v13212)
  t206 = (v13221 + v8529)
  t207 = (v13236 * v13228)
  t208 = (v13408 + v13400)
  t209 = (v13491 + v9681)
  t210 = (v13549 * v13545)
  t211 = (v13551 + v13543)
  t212 = -(v13543)
  t213 = (v13573 * v13545)
  t214 = (v13565 + v13575)
  t215 = (v13555 + v13587)
  t216 = (v13575 - v13587)
  t217 = (v13634 + v13523)
  t218 = (v13646 - v13523)
  t219 = (v13493 - v13523)
  t220 = (v13638 + v13664)
  t221 = (v13656 - v13664)
  t222 = (v13770 - v13742)
  t223 = (v13772 + v13780)
  t224 = (v14240 + v12415)
  t225 = zext<?>(v14533)
  t226 = zext<?>(v14594)
  t227 = zext<?>(v14685)
  t228 = zext<?>(v14746)
  t229 = zext<?>(v14807)
  t230 = zext<?>(v15078)
  t231 = zext<?>(v15139)
  t232 = zext<?>(v15230)
  t233 = (v15475 ^ v15473)
  t234 = (v15477 * v15473)
  t235 = (v15488 >> 0x3c)
  t236 = (v15497 >> 0x20)
  t237 = (v15499 >> (zext<64>(extract<7:0>(v15490)) & 0x3f))
  t238 = (v15506 ^ v15484)
  t239 = (v15522 ^ v15520)
  t240 = (v15524 * v15520)
  t241 = (v15535 >> 0x3c)
  t242 = (v15544 >> 0x20)
  t243 = (v15546 >> (zext<64>(extract<7:0>(v15537)) & 0x3f))
  t244 = (v15513 * v15473)
  t245 = (v15553 ^ v15531)
  t246 = (v15564 * v15520)
  t247 = (v15571 ^ v15560)
  t248 = (v15584 ^ v15582)
  t249 = (v15586 * v15582)
  t250 = (v15597 >> 0x3c)
  t251 = (v15606 >> 0x20)
  t252 = (v15608 >> (zext<64>(extract<7:0>(v15599)) & 0x3f))
  t253 = (v15622 + v15575)
  t254 = (v15615 ^ v15593)
  t255 = (v15632 * v15582)
  t256 = (v15639 ^ v15560)
  t257 = (v15650 ^ v15643)
  t258 = (v15661 ^ v15659)
  t259 = (v15663 * v15659)
  t260 = (v15674 >> 0x3c)
  t261 = (v15683 >> 0x20)
  t262 = (v15685 >> (zext<64>(extract<7:0>(v15676)) & 0x3f))
  t263 = (v15692 ^ v15670)
  t264 = (v15699 * v15659)
  t265 = (v15713 ^ v15560)
  t266 = (v15724 ^ v15717)
  t267 = (v15726 | v15652)
  t268 = concat(0x0, ((v15781 == 1) ? 0x1 : 0x0))
  t269 = (v15369 ^ v15785)
  t270 = (v15787 * v15785)
  t271 = (v15798 >> 0x3c)
  t272 = (v15807 >> 0x20)
  t273 = (v15809 >> (zext<64>(extract<7:0>(v15800)) & 0x3f))
  t274 = (v15816 ^ v15794)
  t275 = (v15823 * v15785)
  t276 = (v15830 ^ v15560)
  t277 = concat(0x0, ((v15856 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v15931)
  t279 = (v15932 * v15624)
  t280 = (v15943 - v15939)
  t281 = (v15945 + 0x2de9a)
  t282 = (v16206 - v16191)
  t283 = (v16216 + v16208)
  t284 = (v16191 + v16745)
  t285 = (v16755 + v16747)
  t286 = (v16894 - v16892)
  t287 = (v16904 + v16892)
  t288 = (v17073 + v16769)
  t289 = (v17089 + v17081)
  t290 = extract<63:56>(v2048)
  t291 = extract<55:48>(v2048)
  t292 = extract<47:40>(v2048)
  t293 = extract<39:32>(v2048)
  t294 = extract<31:24>(v2048)
  t295 = extract<23:16>(v2048)
  t296 = extract<15:8>(v2048)
  t297 = extract<63:56>(v2050)
  t298 = extract<55:48>(v2050)
  t299 = extract<47:40>(v2050)
  t300 = extract<39:32>(v2050)
  t301 = extract<31:24>(v2050)
  t302 = extract<23:16>(v2050)
  t303 = extract<15:8>(v2050)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2058)
  t312 = extract<55:48>(v2058)
  t313 = extract<47:40>(v2058)
  t314 = extract<39:32>(v2058)
  t315 = extract<31:24>(v2058)
  t316 = extract<23:16>(v2058)
  t317 = extract<15:8>(v2058)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2057)
  t347 = extract<55:48>(v2057)
  t348 = extract<47:40>(v2057)
  t349 = extract<39:32>(v2057)
  t350 = extract<31:24>(v2057)
  t351 = extract<23:16>(v2057)
  t352 = extract<15:8>(v2057)
  t353 = extract<63:56>(v2403)
  t354 = extract<55:48>(v2403)
  t355 = extract<47:40>(v2403)
  t356 = extract<39:32>(v2403)
  t357 = extract<31:24>(v2403)
  t358 = extract<23:16>(v2403)
  t359 = extract<15:8>(v2403)
  t360 = extract<63:56>(v2059)
  t361 = extract<55:48>(v2059)
  t362 = extract<47:40>(v2059)
  t363 = extract<39:32>(v2059)
  t364 = extract<31:24>(v2059)
  t365 = extract<23:16>(v2059)
  t366 = extract<15:8>(v2059)
  t367 = extract<63:56>(v2049)
  t368 = extract<55:48>(v2049)
  t369 = extract<47:40>(v2049)
  t370 = extract<39:32>(v2049)
  t371 = extract<31:24>(v2049)
  t372 = extract<23:16>(v2049)
  t373 = extract<15:8>(v2049)
  t374 = extract<63:56>(v3429)
  t375 = extract<55:48>(v3429)
  t376 = extract<47:40>(v3429)
  t377 = extract<39:32>(v3429)
  t378 = extract<31:24>(v3429)
  t379 = extract<23:16>(v3429)
  t380 = extract<15:8>(v3429)
  t381 = extract<63:56>(v3461)
  t382 = extract<55:48>(v3461)
  t383 = extract<47:40>(v3461)
  t384 = extract<39:32>(v3461)
  t385 = extract<31:24>(v3461)
  t386 = extract<23:16>(v3461)
  t387 = extract<15:8>(v3461)
  t388 = extract<63:56>(v3487)
  t389 = extract<55:48>(v3487)
  t390 = extract<47:40>(v3487)
  t391 = extract<39:32>(v3487)
  t392 = extract<31:24>(v3487)
  t393 = extract<23:16>(v3487)
  t394 = extract<15:8>(v3487)
  t395 = extract<63:56>(v3526)
  t396 = extract<55:48>(v3526)
  t397 = extract<47:40>(v3526)
  t398 = extract<39:32>(v3526)
  t399 = extract<31:24>(v3526)
  t400 = extract<23:16>(v3526)
  t401 = extract<15:8>(v3526)
  t402 = extract<63:56>(v3539)
  t403 = extract<55:48>(v3539)
  t404 = extract<47:40>(v3539)
  t405 = extract<39:32>(v3539)
  t406 = extract<31:24>(v3539)
  t407 = extract<23:16>(v3539)
  t408 = extract<15:8>(v3539)
  t409 = extract<63:56>(v3552)
  t410 = extract<55:48>(v3552)
  t411 = extract<47:40>(v3552)
  t412 = extract<39:32>(v3552)
  t413 = extract<31:24>(v3552)
  t414 = extract<23:16>(v3552)
  t415 = extract<15:8>(v3552)
  t416 = extract<63:56>(v6232)
  t417 = extract<55:48>(v6232)
  t418 = extract<47:40>(v6232)
  t419 = extract<39:32>(v6232)
  t420 = extract<31:24>(v6232)
  t421 = extract<23:16>(v6232)
  t422 = extract<15:8>(v6232)
  t423 = extract<63:56>(v6412)
  t424 = extract<55:48>(v6412)
  t425 = extract<47:40>(v6412)
  t426 = extract<39:32>(v6412)
  t427 = extract<31:24>(v6412)
  t428 = extract<23:16>(v6412)
  t429 = extract<15:8>(v6412)
  t430 = extract<63:56>((v6412 + v6822))
  t431 = extract<55:48>((v6412 + v6822))
  t432 = extract<47:40>((v6412 + v6822))
  t433 = extract<39:32>((v6412 + v6822))
  t434 = extract<31:24>((v6412 + v6822))
  t435 = extract<23:16>((v6412 + v6822))
  t436 = extract<15:8>((v6412 + v6822))
  t437 = extract<63:56>(v6843)
  t438 = extract<55:48>(v6843)
  t439 = extract<47:40>(v6843)
  t440 = extract<39:32>(v6843)
  t441 = extract<31:24>(v6843)
  t442 = extract<23:16>(v6843)
  t443 = extract<15:8>(v6843)
  t444 = extract<63:56>(v6862)
  t445 = extract<55:48>(v6862)
  t446 = extract<47:40>(v6862)
  t447 = extract<39:32>(v6862)
  t448 = extract<31:24>(v6862)
  t449 = extract<23:16>(v6862)
  t450 = extract<15:8>(v6862)
  t451 = extract<63:56>(v7288)
  t452 = extract<55:48>(v7288)
  t453 = extract<47:40>(v7288)
  t454 = extract<39:32>(v7288)
  t455 = extract<31:24>(v7288)
  t456 = extract<23:16>(v7288)
  t457 = extract<15:8>(v7288)
  t458 = extract<63:56>(v7355)
  t459 = extract<55:48>(v7355)
  t460 = extract<47:40>(v7355)
  t461 = extract<39:32>(v7355)
  t462 = extract<31:24>(v7355)
  t463 = extract<23:16>(v7355)
  t464 = extract<15:8>(v7355)
  t465 = extract<63:56>(v7374)
  t466 = extract<55:48>(v7374)
  t467 = extract<47:40>(v7374)
  t468 = extract<39:32>(v7374)
  t469 = extract<31:24>(v7374)
  t470 = extract<23:16>(v7374)
  t471 = extract<15:8>(v7374)
  t472 = extract<63:56>(v7437)
  t473 = extract<55:48>(v7437)
  t474 = extract<47:40>(v7437)
  t475 = extract<39:32>(v7437)
  t476 = extract<31:24>(v7437)
  t477 = extract<23:16>(v7437)
  t478 = extract<15:8>(v7437)
  t479 = extract<63:56>(v7464)
  t480 = extract<55:48>(v7464)
  t481 = extract<47:40>(v7464)
  t482 = extract<39:32>(v7464)
  t483 = extract<31:24>(v7464)
  t484 = extract<23:16>(v7464)
  t485 = extract<15:8>(v7464)
  t486 = extract<63:56>(v7609)
  t487 = extract<55:48>(v7609)
  t488 = extract<47:40>(v7609)
  t489 = extract<39:32>(v7609)
  t490 = extract<31:24>(v7609)
  t491 = extract<23:16>(v7609)
  t492 = extract<15:8>(v7609)
  t493 = extract<63:56>(v8017)
  t494 = extract<55:48>(v8017)
  t495 = extract<47:40>(v8017)
  t496 = extract<39:32>(v8017)
  t497 = extract<31:24>(v8017)
  t498 = extract<23:16>(v8017)
  t499 = extract<15:8>(v8017)
  t500 = extract<63:56>(v8141)
  t501 = extract<55:48>(v8141)
  t502 = extract<47:40>(v8141)
  t503 = extract<39:32>(v8141)
  t504 = extract<31:24>(v8141)
  t505 = extract<23:16>(v8141)
  t506 = extract<15:8>(v8141)
  t507 = extract<63:56>(v8204)
  t508 = extract<55:48>(v8204)
  t509 = extract<47:40>(v8204)
  t510 = extract<39:32>(v8204)
  t511 = extract<31:24>(v8204)
  t512 = extract<23:16>(v8204)
  t513 = extract<15:8>(v8204)
  t514 = extract<63:56>(v8239)
  t515 = extract<55:48>(v8239)
  t516 = extract<47:40>(v8239)
  t517 = extract<39:32>(v8239)
  t518 = extract<31:24>(v8239)
  t519 = extract<23:16>(v8239)
  t520 = extract<15:8>(v8239)
  t521 = extract<63:56>(v8283)
  t522 = extract<55:48>(v8283)
  t523 = extract<47:40>(v8283)
  t524 = extract<39:32>(v8283)
  t525 = extract<31:24>(v8283)
  t526 = extract<23:16>(v8283)
  t527 = extract<15:8>(v8283)
  t528 = extract<63:56>(v8500)
  t529 = extract<55:48>(v8500)
  t530 = extract<47:40>(v8500)
  t531 = extract<39:32>(v8500)
  t532 = extract<31:24>(v8500)
  t533 = extract<23:16>(v8500)
  t534 = extract<15:8>(v8500)
  t535 = extract<63:56>(v9372)
  t536 = extract<55:48>(v9372)
  t537 = extract<47:40>(v9372)
  t538 = extract<39:32>(v9372)
  t539 = extract<31:24>(v9372)
  t540 = extract<23:16>(v9372)
  t541 = extract<15:8>(v9372)
  t542 = extract<63:56>(v9681)
  t543 = extract<55:48>(v9681)
  t544 = extract<47:40>(v9681)
  t545 = extract<39:32>(v9681)
  t546 = extract<31:24>(v9681)
  t547 = extract<23:16>(v9681)
  t548 = extract<15:8>(v9681)
  t549 = (v9813 - v9820)
  t550 = extract<63:56>(v9706)
  t551 = extract<55:48>(v9706)
  t552 = extract<47:40>(v9706)
  t553 = extract<39:32>(v9706)
  t554 = extract<31:24>(v9706)
  t555 = extract<23:16>(v9706)
  t556 = extract<15:8>(v9706)
  t557 = extract<63:56>(v9791)
  t558 = extract<55:48>(v9791)
  t559 = extract<47:40>(v9791)
  t560 = extract<39:32>(v9791)
  t561 = extract<31:24>(v9791)
  t562 = extract<23:16>(v9791)
  t563 = extract<15:8>(v9791)
  t564 = (v9912 - v9919)
  t565 = (v9989 - v9996)
  t566 = extract<63:56>(v10165)
  t567 = extract<55:48>(v10165)
  t568 = extract<47:40>(v10165)
  t569 = extract<39:32>(v10165)
  t570 = extract<31:24>(v10165)
  t571 = extract<23:16>(v10165)
  t572 = extract<15:8>(v10165)
  t573 = extract<63:56>(v10178)
  t574 = extract<55:48>(v10178)
  t575 = extract<47:40>(v10178)
  t576 = extract<39:32>(v10178)
  t577 = extract<31:24>(v10178)
  t578 = extract<23:16>(v10178)
  t579 = extract<15:8>(v10178)
  t580 = extract<63:56>(v10191)
  t581 = extract<55:48>(v10191)
  t582 = extract<47:40>(v10191)
  t583 = extract<39:32>(v10191)
  t584 = extract<31:24>(v10191)
  t585 = extract<23:16>(v10191)
  t586 = extract<15:8>(v10191)
  t587 = extract<63:56>(v10217)
  t588 = extract<55:48>(v10217)
  t589 = extract<47:40>(v10217)
  t590 = extract<39:32>(v10217)
  t591 = extract<31:24>(v10217)
  t592 = extract<23:16>(v10217)
  t593 = extract<15:8>(v10217)
  t594 = extract<63:56>(v10230)
  t595 = extract<55:48>(v10230)
  t596 = extract<47:40>(v10230)
  t597 = extract<39:32>(v10230)
  t598 = extract<31:24>(v10230)
  t599 = extract<23:16>(v10230)
  t600 = extract<15:8>(v10230)
  t601 = extract<63:56>(v10243)
  t602 = extract<55:48>(v10243)
  t603 = extract<47:40>(v10243)
  t604 = extract<39:32>(v10243)
  t605 = extract<31:24>(v10243)
  t606 = extract<23:16>(v10243)
  t607 = extract<15:8>(v10243)
  t608 = extract<15:0>(v6862)
  t609 = zext<?>(v10258)
  t610 = extract<63:56>(v10797)
  t611 = extract<55:48>(v10797)
  t612 = extract<47:40>(v10797)
  t613 = extract<39:32>(v10797)
  t614 = extract<31:24>(v10797)
  t615 = extract<23:16>(v10797)
  t616 = extract<15:8>(v10797)
  t617 = extract<63:56>(v11378)
  t618 = extract<55:48>(v11378)
  t619 = extract<47:40>(v11378)
  t620 = extract<39:32>(v11378)
  t621 = extract<31:24>(v11378)
  t622 = extract<23:16>(v11378)
  t623 = extract<15:8>(v11378)
  t624 = extract<63:56>(v11401)
  t625 = extract<55:48>(v11401)
  t626 = extract<47:40>(v11401)
  t627 = extract<39:32>(v11401)
  t628 = extract<31:24>(v11401)
  t629 = extract<23:16>(v11401)
  t630 = extract<15:8>(v11401)
  t631 = extract<63:56>(v11428)
  t632 = extract<55:48>(v11428)
  t633 = extract<47:40>(v11428)
  t634 = extract<39:32>(v11428)
  t635 = extract<31:24>(v11428)
  t636 = extract<23:16>(v11428)
  t637 = extract<15:8>(v11428)
  t638 = extract<63:56>(v12415)
  t639 = extract<55:48>(v12415)
  t640 = extract<47:40>(v12415)
  t641 = extract<39:32>(v12415)
  t642 = extract<31:24>(v12415)
  t643 = extract<23:16>(v12415)
  t644 = extract<15:8>(v12415)
  t645 = extract<63:56>(v12722)
  t646 = extract<55:48>(v12722)
  t647 = extract<47:40>(v12722)
  t648 = extract<39:32>(v12722)
  t649 = extract<31:24>(v12722)
  t650 = extract<23:16>(v12722)
  t651 = extract<15:8>(v12722)
  t652 = extract<63:56>(v13045)
  t653 = extract<55:48>(v13045)
  t654 = extract<47:40>(v13045)
  t655 = extract<39:32>(v13045)
  t656 = extract<31:24>(v13045)
  t657 = extract<23:16>(v13045)
  t658 = extract<15:8>(v13045)
  t659 = extract<63:56>(v13613)
  t660 = extract<55:48>(v13613)
  t661 = extract<47:40>(v13613)
  t662 = extract<39:32>(v13613)
  t663 = extract<31:24>(v13613)
  t664 = extract<23:16>(v13613)
  t665 = extract<15:8>(v13613)
  t666 = extract<63:56>(v13688)
  t667 = extract<55:48>(v13688)
  t668 = extract<47:40>(v13688)
  t669 = extract<39:32>(v13688)
  t670 = extract<31:24>(v13688)
  t671 = extract<23:16>(v13688)
  t672 = extract<15:8>(v13688)
  t673 = extract<63:56>(v13822)
  t674 = extract<55:48>(v13822)
  t675 = extract<47:40>(v13822)
  t676 = extract<39:32>(v13822)
  t677 = extract<31:24>(v13822)
  t678 = extract<23:16>(v13822)
  t679 = extract<15:8>(v13822)
  t680 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v13831, v13832, v13833, v13834, v13835, v13836, v13837, v13838)
  t681 = concat(v13732, v13733, v13734, v13735, v13736, v13737, v13738, v13739, v13697, v13698, v13699, v13700, v13701, v13702, v13703, v13704)
  t682 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v13622, v13623, v13624, v13625, v13626, v13627, v13628, v13629)
  t683 = concat(v13481, v13482, v13483, v13484, v13485, v13486, v13487, v13488, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t684 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t685 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v13054, v13055, v13056, v13057, v13058, v13059, v13060, v13061)
  t686 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t687 = concat(v12814, v12815, v12816, v12817, v12818, v12819, v12820, v12821, v12803, v12804, v12805, v12806, v12807, v12808, v12809, v12810)
  t688 = extract<63:56>(v14443)
  t689 = extract<55:48>(v14443)
  t690 = extract<47:40>(v14443)
  t691 = extract<39:32>(v14443)
  t692 = extract<31:24>(v14443)
  t693 = extract<23:16>(v14443)
  t694 = extract<15:8>(v14443)
  t695 = (v15834 - v15841)
  t696 = extract<63:56>(v15873)
  t697 = extract<55:48>(v15873)
  t698 = extract<47:40>(v15873)
  t699 = extract<39:32>(v15873)
  t700 = extract<31:24>(v15873)
  t701 = extract<23:16>(v15873)
  t702 = extract<15:8>(v15873)
  t703 = extract<63:56>(v15899)
  t704 = extract<55:48>(v15899)
  t705 = extract<47:40>(v15899)
  t706 = extract<39:32>(v15899)
  t707 = extract<31:24>(v15899)
  t708 = extract<23:16>(v15899)
  t709 = extract<15:8>(v15899)
  t710 = (extract<31:0>(v15929) & extract<31:0>(v15783))
  t711 = extract<63:56>(v16769)
  t712 = extract<55:48>(v16769)
  t713 = extract<47:40>(v16769)
  t714 = extract<39:32>(v16769)
  t715 = extract<31:24>(v16769)
  t716 = extract<23:16>(v16769)
  t717 = extract<15:8>(v16769)
  t718 = extract<63:56>(v16908)
  t719 = extract<55:48>(v16908)
  t720 = extract<47:40>(v16908)
  t721 = extract<39:32>(v16908)
  t722 = extract<31:24>(v16908)
  t723 = extract<23:16>(v16908)
  t724 = extract<15:8>(v16908)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14238f3b2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141638a84: mov rbp, rsp
    rbp = v2770;

    // 0x141638a8e: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141638a96: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141638a9e: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141638abd: mov rsi, rax
    rsi = v2809;

    // 0x141638ad8: mov rdx, r8
    rdx = v2794;

    // 0x141638adb: xor rdx, rax
    rdx = v2832;

    // 0x141638ae2: mov rcx, rdx
    rcx = v2843;

    // 0x141638ae9: mov r9, rdx
    r9 = v2843;

    // 0x141638afd: mov r11, r9
    r11 = v2887;

    // 0x141638b0a: mov rdx, r8
    rdx = v2794;

    // 0x141638b0d: xor rdx, rax
    rdx = v2893;

    // 0x141638b14: mov rcx, rdx
    rcx = v2904;

    // 0x141638b1b: mov r9, rdx
    r9 = v2904;

    // 0x141638b2f: mov r15, r11
    r15 = v2891;

    // 0x141638b49: mov r9, r8
    r9 = v2794;

    // 0x141638b4c: xor r9, rax
    r9 = v2962;

    // 0x141638b53: mov rcx, r9
    rcx = v2973;

    // 0x141638b5a: mov r11, r9
    r11 = v2973;

    // 0x141638b61: shr r11, cl
    r11 = v2988;

    // 0x141638b81: or rcx, rdx
    rcx = v2955;

    // 0x141638b91: mov r9, r8
    r9 = v2794;

    // 0x141638b94: xor r9, rdx
    r9 = v3056;

    // 0x141638b9b: mov rcx, r9
    rcx = v3067;

    // 0x141638ba2: mov r11, r9
    r11 = v3067;

    // 0x141638ba9: shr r11, cl
    r11 = v3082;

    // 0x141638bd5: imul rcx, rdx
    rcx = v3124;

    // 0x141638be5: mov rsi, rbx
    rsi = v2796;

    // 0x141638c08: mov r11, rdx
    r11 = v3212;

    // 0x141638c25: imul rdi, rdx
    rdi = v3245;

    // 0x141638c36: mov rdi, r8
    rdi = v2794;

    // 0x141638c41: mov rcx, r8
    rcx = v2794;

    // 0x141638c5e: or r9, rax
    r9 = v3321;

    // 0x141638c81: or r9, rax
    r9 = v3398;

    // 0x141638c99: add rax, qword ptr [r12 + 0x150]
    rax = t1;

    // 0x141638ca8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141638cb3: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141638cc8: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141638cd4: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141638cf2: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141638cfe: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141638d0d: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141638d4b: mov rdx, rdi
    rdx = v3617;

    // 0x141638d52: or r12, rdx
    r12 = v3593;

    // 0x141638d6b: or r12, rdx
    r12 = v3672;

    // 0x141638d78: mov rdi, qword ptr [rbp - 8]
    rdi = v3130;

    // 0x141638d7c: imul rax, rdi
    rax = v3695;

    // 0x141638d98: imul rcx, r11
    rcx = v3721;

    // 0x141638dbb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2809;

    // 0x141638dc3: imul rcx, rdi
    rcx = v3770;

    // 0x141638dd3: imul rax, r11
    rax = v3784;

    // 0x141638de8: mov rdx, r10
    rdx = v3820;

    // 0x141638deb: xor rdx, rdi
    rdx = v3822;

    // 0x141638df2: mov rcx, rdx
    rcx = v3833;

    // 0x141638df9: mov rax, rdx
    rax = v3833;

    // 0x141638e0d: mov r15, r10
    r15 = v3820;

    // 0x141638e10: xor r15, r12
    r15 = v3862;

    // 0x141638e17: mov rcx, r15
    rcx = v3873;

    // 0x141638e1e: mov r9, r15
    r9 = v3873;

    // 0x141638e50: mov rdi, r10
    rdi = v3820;

    // 0x141638e57: xor rdi, rax
    rdi = v3940;

    // 0x141638e5e: mov rcx, rdi
    rcx = v3962;

    // 0x141638e65: mov r15, rdi
    r15 = v3962;

    // 0x141638e90: mov r8, qword ptr [rbp - 0x28]
    r8 = v2796;

    // 0x141638ea6: or rcx, rdx
    rcx = v3933;

    // 0x141638eb6: xor r10, rdx
    r10 = v4055;

    // 0x141638ebd: mov rcx, r10
    rcx = v4064;

    // 0x141638ec4: mov r15, r10
    r15 = v4064;

    // 0x141638f05: mov r14, rsi
    r14 = v3768;

    // 0x141638f08: imul rax, rcx
    rax = v4147;

    // 0x141638f0c: mov rsi, rcx
    rsi = v4140;

    // 0x141638f1c: mov rbx, r8
    rbx = v4020;

    // 0x141638f26: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3218;

    // 0x141638f30: mov r11, r13
    r11 = v2792;

    // 0x141638f39: mov rax, qword ptr [rbp - 0x78]
    rax = v3171;

    // 0x141638f3d: or rax, r10
    rax = v4176;

    // 0x141638f40: mov r13, r10
    r13 = v4176;

    // 0x141638f4b: add rdi, r12
    rdi = v4206;

    // 0x141638f88: mov r15, rbx
    r15 = v4166;

    // 0x141638fa0: imul rbx, rsi
    rbx = v4306;

    // 0x141638fa7: mov r12, rdx
    r12 = v4178;

    // 0x141638fb7: add rdi, r10
    rdi = v4353;

    // 0x141638fd5: mov rdx, r14
    rdx = v4149;

    // 0x141638fd8: mov rbx, r14
    rbx = v4149;

    // 0x141638feb: imul rdi, rsi
    rdi = v4405;

    // 0x141638ff2: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2794;

    // 0x141639000: sub rdx, r8
    rdx = v4427;

    // 0x141639003: mov r10, qword ptr [rbp - 8]
    r10 = v3130;

    // 0x141639007: imul rdx, r10
    rdx = v4429;

    // 0x14163900b: add rdx, r8
    rdx = v4439;

    // 0x14163900e: mov rax, r11
    rax = v4196;

    // 0x141639024: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3214;

    // 0x141639039: add rdx, rax
    rdx = v4443;

    // 0x14163903c: mov rsi, rdx
    rsi = v4495;

    // 0x14163903f: sub rcx, rax
    rcx = v4487;

    // 0x141639056: mov r14, qword ptr [rbp - 0x68]
    r14 = v4123;

    // 0x14163905a: sub rax, r14
    rax = v4522;

    // 0x14163906a: imul rdx, rdi
    rdx = v4542;

    // 0x14163906e: add rdx, r14
    rdx = v4550;

    // 0x141639086: mov r13, r15
    r13 = v4294;

    // 0x141639099: mov rdx, rbx
    rdx = v4393;

    // 0x1416390a2: imul rdx, r10
    rdx = v4608;

    // 0x1416390a6: mov r15, r10
    r15 = v4437;

    // 0x1416390af: imul rcx, rdi
    rcx = v4630;

    // 0x1416390b3: mov r12, rdi
    r12 = v4479;

    // 0x1416390d1: mov rdx, rcx
    rdx = v4662;

    // 0x1416390d4: mov rdi, rcx
    rdi = v4662;

    // 0x1416390d7: xor rdx, rax
    rdx = v4664;

    // 0x1416390de: mov rcx, rdx
    rcx = v4677;

    // 0x1416390e5: mov rsi, rdx
    rsi = v4677;

    // 0x1416390f6: mov rbx, rsi
    rbx = v4713;

    // 0x141639103: mov rsi, rdi
    rsi = v4668;

    // 0x141639106: mov r11, rdi
    r11 = v4668;

    // 0x141639109: xor rsi, rax
    rsi = v4719;

    // 0x141639110: mov rcx, rsi
    rcx = v4732;

    // 0x141639117: mov rdi, rsi
    rdi = v4732;

    // 0x14163912b: mov r10, r11
    r10 = v4723;

    // 0x14163912e: mov r14, r11
    r14 = v4723;

    // 0x141639131: xor r10, rdx
    r10 = v4761;

    // 0x141639138: mov rcx, r10
    rcx = v4774;

    // 0x14163913f: mov r11, r10
    r11 = v4774;

    // 0x14163918e: mov r10, r14
    r10 = v4765;

    // 0x141639195: xor r10, rax
    r10 = v4889;

    // 0x14163919c: mov rcx, r10
    rcx = v4911;

    // 0x1416391a3: mov r11, r10
    r11 = v4911;

    // 0x1416391db: mov r10, r14
    r10 = v4765;

    // 0x1416391de: xor r10, rdx
    r10 = v4992;

    // 0x1416391e5: mov rcx, r10
    rcx = v5003;

    // 0x1416391ec: mov r11, r10
    r11 = v5003;

    // 0x141639227: mov r14, r8
    r14 = v4425;

    // 0x14163922a: mov rdi, r8
    rdi = v4425;

    // 0x14163922d: xor rdi, rdx
    rdi = v5089;

    // 0x141639234: mov rcx, rdi
    rcx = v5102;

    // 0x14163923b: mov r11, rdi
    r11 = v5102;

    // 0x141639262: mov rcx, r11
    rcx = v5160;

    // 0x141639265: sub rcx, rsi
    rcx = v5182;

    // 0x141639275: imul rdx, r15
    rdx = v5194;

    // 0x141639279: add rdx, rsi
    rdx = v5202;

    // 0x141639286: mov r8, qword ptr [rbp - 0x18]
    r8 = v3820;

    // 0x14163928a: xor r8, rsi
    r8 = v5214;

    // 0x141639291: mov rcx, r8
    rcx = v5225;

    // 0x141639298: mov rdi, r8
    rdi = v5225;

    // 0x1416392b6: mov r15, r12
    r15 = v4650;

    // 0x1416392cd: imul rsi, rcx
    rsi = v5307;

    // 0x1416392d1: mov rcx, rdi
    rcx = v5265;

    // 0x1416392f1: mov r10, r14
    r10 = v5091;

    // 0x1416392f4: xor r10, rdi
    r10 = v5347;

    // 0x1416392fb: mov rcx, r10
    rcx = v5358;

    // 0x141639302: mov r8, r10
    r8 = v5358;

    // 0x141639316: mov rbx, r14
    rbx = v5091;

    // 0x141639319: mov r12, r14
    r12 = v5091;

    // 0x14163931c: xor rbx, r9
    rbx = v5387;

    // 0x141639323: mov rcx, rbx
    rcx = v5400;

    // 0x14163932a: mov r14, rbx
    r14 = v5400;

    // 0x141639331: shr r14, cl
    r14 = v5415;

    // 0x141639342: mov r13, qword ptr [rbp - 0x80]
    r13 = v4155;

    // 0x14163934d: imul r11, r13
    r11 = v5339;

    // 0x141639377: mov r10, r12
    r10 = v5391;

    // 0x14163937a: xor r10, r9
    r10 = v5511;

    // 0x141639381: mov rcx, r10
    rcx = v5522;

    // 0x141639388: mov rbx, r10
    rbx = v5522;

    // 0x1416393c4: mov r9, r12
    r9 = v5391;

    // 0x1416393c7: xor r9, rdi
    r9 = v5607;

    // 0x1416393ce: mov rcx, r9
    rcx = v5618;

    // 0x1416393d5: mov r10, r9
    r10 = v5618;

    // 0x1416393dc: shr r10, cl
    r10 = v5633;

    // 0x1416393e6: mov r9, r15
    r9 = v5285;

    // 0x141639418: mov rbx, rdi
    rbx = v5710;

    // 0x14163942c: mov r9, r12
    r9 = v5391;

    // 0x14163942f: xor r9, rdi
    r9 = v5730;

    // 0x141639436: mov rcx, r9
    rcx = v5741;

    // 0x14163943d: mov r10, r9
    r10 = v5741;

    // 0x141639458: mov rcx, r10
    rcx = v5781;

    // 0x14163947d: add rcx, r8
    rcx = v5841;

    // 0x141639497: mov r12, qword ptr [rbp - 0x30]
    r12 = v3487;

    // 0x14163949b: mov r9, r12
    r9 = v5863;

    // 0x14163949e: xor r9, r10
    r9 = t2;

    // 0x1416394a1: imul r9, r10
    r9 = t3;

    // 0x1416394a5: mov rcx, r9
    rcx = v5874;

    // 0x1416394a8: shr rcx, 0x3c
    rcx = t4;

    // 0x1416394ac: mov rbx, r9
    rbx = v5874;

    // 0x1416394af: shr rbx, 0x20
    rbx = t5;

    // 0x1416394b3: shr rbx, cl
    rbx = t6;

    // 0x1416394b6: xor rbx, r9
    rbx = t7;

    // 0x1416394c3: mov r15, r12
    r15 = v5863;

    // 0x1416394c6: xor r15, r9
    r15 = t8;

    // 0x1416394c9: imul r15, r9
    r15 = t9;

    // 0x1416394cd: mov rcx, r15
    rcx = v5921;

    // 0x1416394d0: shr rcx, 0x3c
    rcx = t10;

    // 0x1416394d4: mov r14, r15
    r14 = v5921;

    // 0x1416394d7: shr r14, 0x20
    r14 = t11;

    // 0x1416394db: shr r14, cl
    r14 = t12;

    // 0x1416394de: imul rbx, r10
    rbx = t13;

    // 0x1416394e2: xor r14, r15
    r14 = t14;

    // 0x1416394e5: imul r14, r9
    r14 = t15;

    // 0x1416394e9: xor r14, rbx
    r14 = t16;

    // 0x1416394f6: mov r10, r12
    r10 = v5863;

    // 0x1416394f9: xor r10, r9
    r10 = t17;

    // 0x1416394fc: imul r10, r9
    r10 = t18;

    // 0x141639500: mov rcx, r10
    rcx = v5983;

    // 0x141639503: shr rcx, 0x3c
    rcx = t19;

    // 0x141639507: mov r15, r10
    r15 = v5983;

    // 0x14163950a: shr r15, 0x20
    r15 = t20;

    // 0x14163950e: shr r15, cl
    r15 = t21;

    // 0x14163951b: xor rcx, r14
    rcx = t22;

    // 0x14163951e: xor r15, r10
    r15 = t23;

    // 0x141639521: imul r15, r9
    r15 = t24;

    // 0x141639525: xor r15, rbx
    r15 = t25;

    // 0x141639532: xor r10, r15
    r10 = t26;

    // 0x141639535: or r10, rcx
    r10 = t27;

    // 0x141639542: mov r14, r12
    r14 = v5863;

    // 0x141639545: xor r14, r9
    r14 = t28;

    // 0x141639548: imul r14, r9
    r14 = t29;

    // 0x14163954c: mov rcx, r14
    rcx = v6066;

    // 0x14163954f: shr rcx, 0x3c
    rcx = t30;

    // 0x141639553: mov r15, r14
    r15 = v6066;

    // 0x141639556: shr r15, 0x20
    r15 = t31;

    // 0x14163955a: shr r15, cl
    r15 = t32;

    // 0x14163955d: xor r15, r14
    r15 = t33;

    // 0x141639560: imul r15, r9
    r15 = t34;

    // 0x141639564: xor r15, rbx
    r15 = t35;

    // 0x141639571: xor rcx, r15
    rcx = t36;

    // 0x141639574: mov r14, qword ptr [rbp - 0x70]
    r14 = v4176;

    // 0x14163958e: or rcx, r10
    rcx = t37;

    // 0x141639596: sete cl
    rcx = t38;

    // 0x14163959c: mov r14, rcx
    r14 = v6161;

    // 0x1416395b0: mov r10, r12
    r10 = v5863;

    // 0x1416395b3: xor r10, r9
    r10 = t39;

    // 0x1416395b6: imul r10, r9
    r10 = t40;

    // 0x1416395ba: mov rcx, r10
    rcx = v6192;

    // 0x1416395bd: shr rcx, 0x3c
    rcx = t41;

    // 0x1416395c1: mov r15, r10
    r15 = v6192;

    // 0x1416395c4: shr r15, 0x20
    r15 = t42;

    // 0x1416395c8: shr r15, cl
    r15 = t43;

    // 0x1416395cb: xor r15, r10
    r15 = t44;

    // 0x1416395ce: imul r15, r9
    r15 = t45;

    // 0x1416395d2: xor r15, rbx
    r15 = t46;

    // 0x1416395dc: mov rcx, r15
    rcx = v6232;

    // 0x1416395df: sub rcx, rdx
    rcx = t47;

    // 0x1416395e2: sub rcx, rsi
    rcx = t48;

    // 0x1416395e5: sub rcx, r11
    rcx = t49;

    // 0x1416395e8: sub rcx, r8
    rcx = v6268;

    // 0x1416395eb: sub rcx, r13
    rcx = v6276;

    // 0x1416395f8: add rsi, rcx
    rsi = t50;

    // 0x141639605: add rdx, r8
    rdx = v6310;

    // 0x141639608: add rdx, r13
    rdx = v6318;

    // 0x14163961c: add rcx, rsi
    rcx = v6336;

    // 0x141639623: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4876;

    // 0x14163962b: or rax, qword ptr [rbp - 8]
    rax = v4974;

    // 0x141639640: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3461;

    // 0x141639647: imul rsi, rdx
    rsi = t51;

    // 0x14163964b: imul rax, rdx
    rax = v6394;

    // 0x141639659: mov rdi, rax
    rdi = v6400;

    // 0x14163965c: imul rdi, r8
    rdi = t52;

    // 0x141639660: add rdi, rsi
    rdi = t53;

    // 0x141639667: imul rax, rcx
    rax = t54;

    // 0x14163966f: imul rcx, rdx
    rcx = t55;

    // 0x141639673: add rcx, rax
    rcx = t56;

    // 0x14163967c: mov r12, qword ptr [rbp - 0x38]
    r12 = v3474;

    // 0x1416396a1: mov r14, r12
    r14 = v6451;

    // 0x1416396a8: mov r8, r12
    r8 = v6451;

    // 0x1416396eb: mov r10, r12
    r10 = v6451;

    // 0x14163975f: imul rdx, rsi
    rdx = t57;

    // 0x141639763: add rdx, rax
    rdx = t58;

    // 0x141639774: lea rax, [rcx + r8]
    rax = t59;

    // 0x141639778: add rsi, rcx
    rsi = t60;

    // 0x14163977b: mov r15, qword ptr [rbp - 0x18]
    r15 = v5287;

    // 0x14163977f: imul rax, r15
    rax = v6810;

    // 0x141639787: sub rdx, rax
    rdx = t61;

    // 0x141639791: sub rsi, rax
    rsi = t62;

    // 0x14163979b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2794;

    // 0x1416397a2: mov rax, rdx
    rax = v6881;

    // 0x1416397a5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4765;

    // 0x1416397a9: sub rax, rsi
    rax = v6883;

    // 0x1416397ac: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5131;

    // 0x1416397b0: mov rcx, rdi
    rcx = v6895;

    // 0x1416397c5: mov r9, rdx
    r9 = v6881;

    // 0x1416397c8: add rsi, rcx
    rsi = v6899;

    // 0x1416397cb: sub r8, rsi
    r8 = v6905;

    // 0x1416397ce: mov r10, r8
    r10 = v6919;

    // 0x1416397d1: mov r11, r8
    r11 = v6919;

    // 0x1416397d4: mov r8, qword ptr [rbp - 8]
    r8 = v3130;

    // 0x1416397dc: mov r14, qword ptr [rbp - 0x48]
    r14 = v4250;

    // 0x1416397e0: sub r14, rsi
    r14 = v6937;

    // 0x1416397e7: sub r14, r10
    r14 = v6939;

    // 0x1416397fb: add rcx, r10
    rcx = v6933;

    // 0x1416397fe: sub rax, rcx
    rax = v6887;

    // 0x141639801: mov rcx, r14
    rcx = v6968;

    // 0x141639808: mov r14, r15
    r14 = v6820;

    // 0x141639812: sub r11, r10
    r11 = v6929;

    // 0x141639815: sub r11, rcx
    r11 = v7022;

    // 0x141639818: sub rax, rcx
    rax = v6995;

    // 0x14163981b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5453;

    // 0x141639831: sub rdx, rsi
    rdx = v7054;

    // 0x141639834: sub rdx, r10
    rdx = v7058;

    // 0x141639837: sub rdx, rcx
    rdx = v7066;

    // 0x14163983a: add rcx, rax
    rcx = v7048;

    // 0x141639841: sub r11, rax
    r11 = v7030;

    // 0x141639848: sub rdx, rax
    rdx = v7074;

    // 0x14163985d: mov r9, qword ptr [rbp - 0x50]
    r9 = v3526;

    // 0x141639861: sub rax, r9
    rax = t63;

    // 0x14163986e: add rcx, rax
    rcx = t64;

    // 0x14163987f: mov rdx, rdi
    rdx = v6895;

    // 0x141639886: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5160;

    // 0x14163988d: sub rdi, r15
    rdi = v7184;

    // 0x14163989d: mov rsi, r14
    rsi = v7009;

    // 0x1416398a0: mov r11, r8
    r11 = v6931;

    // 0x1416398a6: imul rax, r8
    rax = v7196;

    // 0x1416398c2: add rdx, r13
    rdx = v7225;

    // 0x1416398c5: imul rdx, r8
    rdx = v7227;

    // 0x1416398cd: imul r11, r9
    r11 = v7148;

    // 0x1416398db: imul r8, r11
    r8 = t65;

    // 0x1416398e9: imul r11, rdx
    r11 = t66;

    // 0x1416398ed: add r11, r9
    r11 = t67;

    // 0x1416398f0: imul r9, rdx
    r9 = t68;

    // 0x1416398f4: add rcx, r8
    rcx = t69;

    // 0x1416398f7: mov rdi, rcx
    rdi = v7278;

    // 0x1416398fa: imul rdi, rsi
    rdi = v7286;

    // 0x141639905: sub r8, rdi
    r8 = t70;

    // 0x141639908: mov rdx, r8
    rdx = v7303;

    // 0x14163990b: imul rdx, rbx
    rdx = v7311;

    // 0x14163990f: sub rcx, rdi
    rcx = t71;

    // 0x141639912: sub rcx, rdx
    rcx = t72;

    // 0x141639915: mov r10, qword ptr [rbp - 0x118]
    r10 = v5710;

    // 0x141639920: add r9, r8
    r9 = t73;

    // 0x141639923: sub r9, rdx
    r9 = t74;

    // 0x141639926: add rdx, rcx
    rdx = v7313;

    // 0x14163992d: sub r9, rcx
    r9 = v7347;

    // 0x141639934: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3171;

    // 0x141639938: mov r12, qword ptr [rbp - 0x108]
    r12 = v6133;

    // 0x14163993f: or rcx, r12
    rcx = v7395;

    // 0x141639942: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5498;

    // 0x141639949: or rdx, rcx
    rdx = v7404;

    // 0x14163994c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5585;

    // 0x14163995a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3552;

    // 0x141639961: imul rdi, rcx
    rdi = v7429;

    // 0x14163996f: imul rdx, rdi
    rdx = t75;

    // 0x141639981: imul rdx, rcx
    rdx = t76;

    // 0x14163998f: imul rdi, rcx
    rdi = t77;

    // 0x141639993: add rdi, rdx
    rdi = t78;

    // 0x14163999a: add rax, r15
    rax = v7215;

    // 0x14163999d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5265;

    // 0x1416399b4: mov r9, rbx
    r9 = v7046;

    // 0x1416399b7: imul rdi, rbx
    rdi = v7503;

    // 0x1416399be: mov rax, rdi
    rax = v7517;

    // 0x1416399c4: mov rdx, rax
    rdx = v7527;

    // 0x1416399df: sub rax, rbx
    rax = v7527;

    // 0x1416399f3: mov rax, qword ptr [rbp - 0x100]
    rax = v6232;

    // 0x1416399fa: sub rax, rdi
    rax = t79;

    // 0x1416399fd: sub rax, rbx
    rax = v7583;

    // 0x141639a00: sub rax, r15
    rax = v7591;

    // 0x141639a0d: add rsi, rax
    rsi = t80;

    // 0x141639a25: imul rax, qword ptr [rbp - 0x18]
    rax = v7638;

    // 0x141639a3f: imul rsi, r9
    rsi = v7671;

    // 0x141639a65: sub r13, rsi
    r13 = v7688;

    // 0x141639a80: sub r13, rdx
    r13 = v7721;

    // 0x141639a86: mov rax, qword ptr [rbp - 0x48]
    rax = v6968;

    // 0x141639a8a: sub rax, qword ptr [rbp - 0x60]
    rax = v7770;

    // 0x141639a96: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7101;

    // 0x141639a9a: sub rcx, rax
    rcx = v7795;

    // 0x141639aa5: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7120;

    // 0x141639aa9: sub rsi, rax
    rsi = v7820;

    // 0x141639aac: sub rsi, rcx
    rsi = v7822;

    // 0x141639aaf: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6161;

    // 0x141639ad4: mov rax, qword ptr [rbp - 0x50]
    rax = v7374;

    // 0x141639ae0: sub r8, qword ptr [rbp - 0x58]
    r8 = t81;

    // 0x141639ae4: sub r8, rax
    r8 = v7882;

    // 0x141639aeb: mov rax, qword ptr [rbp - 0x10]
    rax = v7464;

    // 0x141639af7: mov rax, qword ptr [rbp - 8]
    rax = v7609;

    // 0x141639b07: or rdx, r12
    rdx = v7395;

    // 0x141639b0a: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6843;

    // 0x141639b11: mov rax, r12
    rax = v7947;

    // 0x141639b14: imul rax, r9
    rax = v7949;

    // 0x141639b18: mov r9, qword ptr [rbp - 0x20]
    r9 = t82;

    // 0x141639b1c: add r9, rax
    r9 = t83;

    // 0x141639b1f: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6862;

    // 0x141639b26: sub rcx, rax
    rcx = t84;

    // 0x141639b29: sub r12, rax
    r12 = t85;

    // 0x141639b2c: mov rax, r12
    rax = v7975;

    // 0x141639b33: add r9, rcx
    r9 = v7957;

    // 0x141639b36: sub rax, rcx
    rax = v7983;

    // 0x141639b3d: add rax, r9
    rax = v7989;

    // 0x141639b40: mov r9, rax
    r9 = v8009;

    // 0x141639b43: mov rax, qword ptr [rbp - 0x120]
    rax = v2673;

    // 0x141639b4a: mov r12, qword ptr [rbp - 0x70]
    r12 = v6348;

    // 0x141639b55: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6933;

    // 0x141639b5c: add rcx, qword ptr [rbp - 0x40]
    rcx = v6911;

    // 0x141639b60: add rcx, qword ptr [rbp - 0x60]
    rcx = v7082;

    // 0x141639b64: add rcx, qword ptr [rbp - 0x48]
    rcx = v7780;

    // 0x141639b68: add rcx, qword ptr [rbp - 0x38]
    rcx = v7805;

    // 0x141639b6c: add rcx, qword ptr [rbp - 0x30]
    rcx = v7840;

    // 0x141639b77: add rsi, qword ptr [rbp - 0xd0]
    rsi = v3513;

    // 0x141639b85: add r11, qword ptr [rbp - 0x90]
    r11 = t86;

    // 0x141639b8c: add r11, qword ptr [rbp - 0x58]
    r11 = t87;

    // 0x141639b90: add r11, qword ptr [rbp - 0x50]
    r11 = v8125;

    // 0x141639b94: add r8, r11
    r8 = v8133;

    // 0x141639b9e: mov r12, rax
    r12 = v8019;

    // 0x141639bb3: or r14, r10
    r14 = v7208;

    // 0x141639bb6: or r14, rdx
    r14 = v8168;

    // 0x141639bbd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5131;

    // 0x141639bc1: or r14, rdx
    r14 = v8182;

    // 0x141639bc4: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3429;

    // 0x141639bcb: imul rcx, r14
    rcx = v8198;

    // 0x141639bcf: add rcx, rax
    rcx = t88;

    // 0x141639bda: mov rax, qword ptr [rbp - 0x128]
    rax = v3539;

    // 0x141639be1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2794;

    // 0x141639be8: sub rax, rcx
    rax = v8223;

    // 0x141639beb: imul rax, r14
    rax = v8227;

    // 0x141639bef: add rax, rcx
    rax = v8235;

    // 0x141639c07: imul rax, qword ptr [rbp - 0xc8]
    rax = t89;

    // 0x141639c0f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7437;

    // 0x141639c13: add rcx, rax
    rcx = t90;

    // 0x141639c16: mov rax, qword ptr [rbp - 0x10]
    rax = v7904;

    // 0x141639c1a: add rax, rcx
    rax = v8273;

    // 0x141639c25: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3448;

    // 0x141639c2f: add rdi, rbx
    rdi = v8304;

    // 0x141639c32: add rdi, r15
    rdi = v8312;

    // 0x141639c42: add rax, qword ptr [rbp - 8]
    rax = v8330;

    // 0x141639c9c: add rax, qword ptr [rbp - 0xd8]
    rax = v3500;

    // 0x141639cb2: add rax, qword ptr [rbp - 0x98]
    rax = v8442;

    // 0x141639cb9: add rax, qword ptr [rbp - 0x88]
    rax = v8450;

    // 0x141639cc0: add rax, r13
    rax = v8458;

    // 0x141639cdb: pop rbp
    rbp = v2057;

    // 0x141a706a8: mov rbp, rsp
    rbp = v8505;

    // 0x141a706b2: mov r13, r12
    r13 = v8160;

    // 0x141a706b5: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141a706bd: mov r8, qword ptr [r12 + 0xf0]
    r8 = v8079;

    // 0x141a706c5: mov r10, qword ptr [r12 + 0x198]
    r10 = v8338;

    // 0x141a706e4: mov r15, rax
    r15 = v8546;

    // 0x141a706ff: mov rdi, r8
    rdi = v8531;

    // 0x141a70702: xor rdi, rsi
    rdi = v8569;

    // 0x141a70709: mov rcx, rdi
    rcx = v8580;

    // 0x141a70710: mov rdx, rdi
    rdx = v8580;

    // 0x141a7072e: mov rdi, r8
    rdi = v8531;

    // 0x141a70731: xor rdi, rsi
    rdi = v8628;

    // 0x141a70738: mov rcx, rdi
    rcx = v8639;

    // 0x141a7073f: mov r9, rdi
    r9 = v8639;

    // 0x141a70753: mov rbx, r9
    rbx = v8675;

    // 0x141a7076d: mov rdi, r8
    rdi = v8531;

    // 0x141a70770: xor rdi, rdx
    rdi = v8697;

    // 0x141a70777: mov rcx, rdi
    rcx = v8708;

    // 0x141a7077e: mov r9, rdi
    r9 = v8708;

    // 0x141a707a8: or rcx, rsi
    rcx = v8690;

    // 0x141a707b8: mov rdi, r8
    rdi = v8531;

    // 0x141a707bb: xor rdi, rsi
    rdi = v8791;

    // 0x141a707c2: mov rcx, rdi
    rcx = v8802;

    // 0x141a707c9: mov r9, rdi
    r9 = v8802;

    // 0x141a70800: imul rcx, rsi
    rcx = v8859;

    // 0x141a70846: mov r15, r11
    r15 = v8529;

    // 0x141a70853: imul rax, rsi
    rax = v8960;

    // 0x141a7087a: mov rdi, rax
    rdi = v9023;

    // 0x141a7087d: mov rsi, rax
    rsi = v9023;

    // 0x141a70887: mov rcx, rdi
    rcx = v9038;

    // 0x141a7088e: mov rax, rdi
    rax = v9038;

    // 0x141a708a5: mov r9, rsi
    r9 = v9029;

    // 0x141a708af: mov rcx, r9
    rcx = v9085;

    // 0x141a708b6: mov r11, r9
    r11 = v9085;

    // 0x141a708d8: mov rdi, rsi
    rdi = v9029;

    // 0x141a708e6: mov rcx, rdi
    rcx = v9158;

    // 0x141a708ed: mov r9, rdi
    r9 = v9158;

    // 0x141a70934: mov rdx, rsi
    rdx = v9029;

    // 0x141a7093e: mov rcx, rdx
    rcx = v9267;

    // 0x141a70945: mov rdi, rdx
    rdi = v9267;

    // 0x141a70984: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141a70996: mov r9, rcx
    r9 = v9366;

    // 0x141a70999: mov rsi, rcx
    rsi = v9366;

    // 0x141a7099c: xor r9, rdx
    r9 = t91;

    // 0x141a7099f: imul r9, rdx
    r9 = t92;

    // 0x141a709a3: mov rcx, r9
    rcx = v9381;

    // 0x141a709a6: shr rcx, 0x3c
    rcx = t93;

    // 0x141a709aa: mov rdi, r9
    rdi = v9381;

    // 0x141a709ad: shr rdi, 0x20
    rdi = t94;

    // 0x141a709b1: shr rdi, cl
    rdi = t95;

    // 0x141a709b4: xor rdi, r9
    rdi = t96;

    // 0x141a709b7: imul rdi, rdx
    rdi = t97;

    // 0x141a709c5: mov r11, rsi
    r11 = v9372;

    // 0x141a709c8: xor r11, r9
    r11 = t98;

    // 0x141a709cb: imul r11, r9
    r11 = t99;

    // 0x141a709cf: mov rcx, r11
    rcx = v9432;

    // 0x141a709d2: shr rcx, 0x3c
    rcx = t100;

    // 0x141a709d6: mov rdx, r11
    rdx = v9432;

    // 0x141a709d9: shr rdx, 0x20
    rdx = t101;

    // 0x141a709dd: shr rdx, cl
    rdx = t102;

    // 0x141a709e0: xor rdx, r11
    rdx = t103;

    // 0x141a709e3: imul rdx, r9
    rdx = t104;

    // 0x141a709e7: xor rdx, rdi
    rdx = t105;

    // 0x141a709f4: mov r11, rsi
    r11 = v9372;

    // 0x141a709fe: xor r11, r9
    r11 = t106;

    // 0x141a70a01: imul r11, r9
    r11 = t107;

    // 0x141a70a05: mov rcx, r11
    rcx = v9501;

    // 0x141a70a08: shr rcx, 0x3c
    rcx = t108;

    // 0x141a70a0c: mov rbx, r11
    rbx = v9501;

    // 0x141a70a0f: shr rbx, 0x20
    rbx = t109;

    // 0x141a70a13: shr rbx, cl
    rbx = t110;

    // 0x141a70a20: xor rcx, rdx
    rcx = t111;

    // 0x141a70a23: xor rbx, r11
    rbx = t112;

    // 0x141a70a26: imul rbx, r9
    rbx = t113;

    // 0x141a70a2a: xor rbx, rdi
    rbx = t114;

    // 0x141a70a37: xor rdx, rbx
    rdx = t115;

    // 0x141a70a3a: or rdx, rcx
    rdx = t116;

    // 0x141a70a47: mov r11, rsi
    r11 = v9372;

    // 0x141a70a4a: xor r11, r9
    r11 = t117;

    // 0x141a70a4d: imul r11, r9
    r11 = t118;

    // 0x141a70a51: mov rcx, r11
    rcx = v9584;

    // 0x141a70a54: shr rcx, 0x3c
    rcx = t119;

    // 0x141a70a58: mov rbx, r11
    rbx = v9584;

    // 0x141a70a5b: shr rbx, 0x20
    rbx = t120;

    // 0x141a70a5f: shr rbx, cl
    rbx = t121;

    // 0x141a70a62: xor rbx, r11
    rbx = t122;

    // 0x141a70a65: imul rbx, r9
    rbx = t123;

    // 0x141a70a69: xor rbx, rdi
    rbx = t124;

    // 0x141a70a76: xor rcx, rbx
    rcx = t125;

    // 0x141a70a7e: or rcx, rdx
    rcx = t126;

    // 0x141a70a81: setne dl
    rdx = t127;

    // 0x141a70aa2: mov rcx, qword ptr [r12 + 0x150]
    rcx = v8204;

    // 0x141a70ab1: add rsi, rcx
    rsi = t128;

    // 0x141a70abe: mov rbx, rsi
    rbx = v9694;

    // 0x141a70ac1: mov r11, rsi
    r11 = v9694;

    // 0x141a70ac4: xor rbx, r9
    rbx = t129;

    // 0x141a70ac7: imul rbx, r9
    rbx = t130;

    // 0x141a70acb: mov rcx, rbx
    rcx = v9715;

    // 0x141a70ace: shr rcx, 0x3c
    rcx = t131;

    // 0x141a70ad2: mov rsi, rbx
    rsi = v9715;

    // 0x141a70ad5: shr rsi, 0x20
    rsi = t132;

    // 0x141a70ad9: shr rsi, cl
    rsi = t133;

    // 0x141a70adc: xor rsi, rbx
    rsi = t134;

    // 0x141a70ae9: mov r15, r11
    r15 = v9706;

    // 0x141a70aec: xor r15, rbx
    r15 = t135;

    // 0x141a70aef: imul r15, rbx
    r15 = t136;

    // 0x141a70af3: mov rcx, r15
    rcx = v9762;

    // 0x141a70af6: shr rcx, 0x3c
    rcx = t137;

    // 0x141a70afa: mov r12, r15
    r12 = v9762;

    // 0x141a70afd: shr r12, 0x20
    r12 = t138;

    // 0x141a70b01: shr r12, cl
    r12 = t139;

    // 0x141a70b04: imul rsi, r9
    rsi = t140;

    // 0x141a70b08: xor r12, r15
    r12 = t141;

    // 0x141a70b0b: imul r12, rbx
    r12 = t142;

    // 0x141a70b11: xor r12, rsi
    r12 = t143;

    // 0x141a70b21: sete dl
    rdx = t144;

    // 0x141a70b35: mov rbx, r11
    rbx = v9706;

    // 0x141a70b38: xor rbx, r9
    rbx = t145;

    // 0x141a70b3b: imul rbx, r9
    rbx = t146;

    // 0x141a70b3f: mov rcx, rbx
    rcx = v9854;

    // 0x141a70b42: shr rcx, 0x3c
    rcx = t147;

    // 0x141a70b46: mov r15, rbx
    r15 = v9854;

    // 0x141a70b49: shr r15, 0x20
    r15 = t148;

    // 0x141a70b4d: shr r15, cl
    r15 = t149;

    // 0x141a70b50: and dl, al
    rdx = t150;

    // 0x141a70b52: xor r15, rbx
    r15 = t151;

    // 0x141a70b55: imul r15, r9
    r15 = t152;

    // 0x141a70b5d: xor r15, rsi
    r15 = t153;

    // 0x141a70b6d: sete al
    rax = t154;

    // 0x141a70b7a: mov rbx, r11
    rbx = v9706;

    // 0x141a70b7d: xor rbx, r9
    rbx = t155;

    // 0x141a70b80: imul rbx, r9
    rbx = t156;

    // 0x141a70b84: mov rcx, rbx
    rcx = v9942;

    // 0x141a70b87: shr rcx, 0x3c
    rcx = t157;

    // 0x141a70b8b: mov r15, rbx
    r15 = v9942;

    // 0x141a70b8e: shr r15, 0x20
    r15 = t158;

    // 0x141a70b92: shr r15, cl
    r15 = t159;

    // 0x141a70b95: xor r15, rbx
    r15 = t160;

    // 0x141a70b98: imul r15, r9
    r15 = t161;

    // 0x141a70b9e: xor r15, rsi
    r15 = t162;

    // 0x141a70bb3: sete cl
    rcx = t163;

    // 0x141a70bbb: mov rdx, rcx
    rdx = v10012;

    // 0x141a70bcf: mov rax, qword ptr [rbp - 0x48]
    rax = v9316;

    // 0x141a70bfe: imul rcx, rax
    rcx = v10110;

    // 0x141a70c25: mov rax, qword ptr [r13]
    rax = v8021;

    // 0x141a70c30: mov rax, qword ptr [r13 + 8]
    rax = v8017;

    // 0x141a70c38: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x141a70c40: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x141a70c4e: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x141a70c5c: mov rax, qword ptr [r13 + 0x120]
    rax = v8141;

    // 0x141a70c6a: mov rax, qword ptr [r13 + 0x158]
    rax = v8239;

    // 0x141a70c78: mov rax, qword ptr [r13 + 0x170]
    rax = v8283;

    // 0x141a70c90: movzx r12d, word ptr [rax + r14]
    r12 = t164;

    // 0x141a70c9a: mov r11, r8
    r11 = v8531;

    // 0x141a70cab: mov r9, r8
    r9 = v8531;

    // 0x141a70ccb: or rdx, rcx
    rdx = v10284;

    // 0x141a70cd0: mov r15, r8
    r15 = v8531;

    // 0x141a70cfe: or rdx, rdi
    rdx = v10411;

    // 0x141a70d04: mov rax, r8
    rax = v8531;

    // 0x141a70d21: btr rdx, 0x3f
    rdx = v10418;

    // 0x141a70d26: or rdx, r13
    rdx = v10479;

    // 0x141a70d33: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8865;

    // 0x141a70d3a: imul r13, rcx
    r13 = v10490;

    // 0x141a70d4e: mov r13, qword ptr [rbp - 0x28]
    r13 = v8918;

    // 0x141a70d52: imul rax, r13
    rax = v10522;

    // 0x141a70d75: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8546;

    // 0x141a70d7d: imul r12, rcx
    r12 = v10562;

    // 0x141a70d81: mov r14, qword ptr [rbp - 0x88]
    r14 = v8933;

    // 0x141a70d8e: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8529;

    // 0x141a70d9b: imul rdx, r13
    rdx = v10578;

    // 0x141a70dac: mov r8, qword ptr [rdx + rax]
    r8 = v6862;

    // 0x141a70dcd: mov r12, r11
    r12 = v10264;

    // 0x141a70de1: sub rsi, r11
    rsi = v10668;

    // 0x141a70de4: imul rsi, rcx
    rsi = v10670;

    // 0x141a70deb: add rsi, r11
    rsi = v10678;

    // 0x141a70df1: imul rax, r13
    rax = v10698;

    // 0x141a70e29: sub rax, r8
    rax = t165;

    // 0x141a70e36: add rdx, rax
    rdx = t166;

    // 0x141a70e39: imul rdx, r13
    rdx = v10785;

    // 0x141a70e3d: add rdx, r8
    rdx = t167;

    // 0x141a70e55: mov rax, r14
    rax = v10568;

    // 0x141a70e76: mov r13, qword ptr [rbp - 0xd8]
    r13 = v8529;

    // 0x141a70e80: add r12, rcx
    r12 = v10866;

    // 0x141a70e90: mov rcx, r14
    rcx = v10568;

    // 0x141a70eaa: add rax, rdx
    rax = v10915;

    // 0x141a70ec1: or rdi, r9
    rdi = v10933;

    // 0x141a70ee4: or rdi, r15
    rdi = v10997;

    // 0x141a70f20: mov rdx, r14
    rdx = v10568;

    // 0x141a70f3a: add rcx, rsi
    rcx = v11087;

    // 0x141a70f5f: mov rdx, r14
    rdx = v10568;

    // 0x141a70f62: mov r12, r14
    r12 = v10568;

    // 0x141a70f7c: add rcx, rsi
    rcx = v11153;

    // 0x141a70fa1: mov rdx, r14
    rdx = v10568;

    // 0x141a70fbb: add rcx, rsi
    rcx = v11217;

    // 0x141a70fe0: mov rdx, r14
    rdx = v10568;

    // 0x141a70ffa: add rcx, rsi
    rcx = v11281;

    // 0x141a7101c: mov rdx, r14
    rdx = v10568;

    // 0x141a71036: mov r15, r13
    r15 = v10864;

    // 0x141a71039: add rcx, rsi
    rcx = v11345;

    // 0x141a7103c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10178;

    // 0x141a71040: mov r8, r11
    r8 = v10264;

    // 0x141a7104a: sub rdx, r11
    rdx = v11363;

    // 0x141a71051: mov r13, qword ptr [rbp - 0xb8]
    r13 = v8865;

    // 0x141a71058: mov r11, r13
    r11 = v11397;

    // 0x141a7105b: imul r11, rdx
    r11 = v11378;

    // 0x141a71066: mov r9, qword ptr [rbp - 0xd0]
    r9 = v10649;

    // 0x141a7106d: sub r9, r11
    r9 = t168;

    // 0x141a7107a: add r9, qword ptr [rdx + rcx]
    r9 = v11418;

    // 0x141a710a6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8546;

    // 0x141a710ba: btr rdi, 0x3f
    rdi = v11018;

    // 0x141a710bf: or rdi, rax
    rdi = v11512;

    // 0x141a710c2: mov r12, rdi
    r12 = v11514;

    // 0x141a710cc: imul rdx, r13
    rdx = v11479;

    // 0x141a710e0: mov rsi, rdx
    rsi = v11534;

    // 0x141a710f6: mov r11, qword ptr [rbp - 0x28]
    r11 = v8918;

    // 0x141a710fa: imul rdx, r11
    rdx = v11567;

    // 0x141a7110c: add r14, rcx
    r14 = v11605;

    // 0x141a71119: mov rdx, r8
    rdx = v11365;

    // 0x141a7111c: xor rdx, rax
    rdx = v11625;

    // 0x141a71123: mov rcx, rdx
    rcx = v11636;

    // 0x141a7112a: mov rsi, rdx
    rsi = v11636;

    // 0x141a71137: mov r9, rsi
    r9 = v11665;

    // 0x141a71144: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11299;

    // 0x141a71148: mov rsi, rdi
    rsi = v11676;

    // 0x141a7114b: xor rsi, rdx
    rsi = v11674;

    // 0x141a71152: mov rcx, rsi
    rcx = v11687;

    // 0x141a71159: mov r8, rsi
    r8 = v11687;

    // 0x141a7116e: mov r10, r9
    r10 = v11720;

    // 0x141a71189: mov rsi, rdi
    rsi = v11676;

    // 0x141a7118c: mov r15, rdi
    r15 = v11676;

    // 0x141a7118f: xor rsi, rdx
    rsi = v11751;

    // 0x141a71196: mov rcx, rsi
    rcx = v11764;

    // 0x141a7119d: mov rax, rsi
    rax = v11764;

    // 0x141a711bb: xor rdi, rdx
    rdi = v11811;

    // 0x141a711c2: mov rcx, rdi
    rcx = v11820;

    // 0x141a711c9: mov r9, rdi
    r9 = v11820;

    // 0x141a711f7: mov rcx, rax
    rcx = v11878;

    // 0x141a71213: add rbx, rax
    rbx = v11900;

    // 0x141a71227: imul rbx, r13
    rbx = v11936;

    // 0x141a7122b: mov r13, qword ptr [rbp - 0xb0]
    r13 = v8533;

    // 0x141a7124c: imul r12, rax
    r12 = v11972;

    // 0x141a71250: mov rax, rsi
    rax = v11851;

    // 0x141a71263: mov rax, r15
    rax = v11755;

    // 0x141a71266: xor rax, rdi
    rax = v11995;

    // 0x141a7126d: mov rcx, rax
    rcx = v12006;

    // 0x141a71274: mov r10, rax
    r10 = v12006;

    // 0x141a712be: mov r10, r15
    r10 = v11755;

    // 0x141a712c1: xor r10, rdx
    r10 = v12104;

    // 0x141a712c8: mov rcx, r10
    rcx = v12115;

    // 0x141a712cf: mov r15, r10
    r15 = v12115;

    // 0x141a712e6: mov rcx, r15
    rcx = v12155;

    // 0x141a712fd: add rbx, r12
    rbx = v12162;

    // 0x141a71300: mov rdx, qword ptr [rbp - 8]
    rdx = v9238;

    // 0x141a7130b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10735;

    // 0x141a71345: mov r12, qword ptr [rbp - 0x50]
    r12 = v9029;

    // 0x141a71350: mov rcx, r12
    rcx = v12278;

    // 0x141a71357: mov rax, r12
    rax = v12278;

    // 0x141a71373: mov rcx, rax
    rcx = v12318;

    // 0x141a71379: sub rcx, r8
    rcx = v12338;

    // 0x141a71393: mov r12, qword ptr [rbp - 0xe0]
    r12 = v9706;

    // 0x141a7139a: xor r12, rdx
    r12 = t169;

    // 0x141a7139d: imul r12, rdx
    r12 = t170;

    // 0x141a713a1: mov rcx, r12
    rcx = v12375;

    // 0x141a713a4: shr rcx, 0x3c
    rcx = t171;

    // 0x141a713a8: mov rax, r12
    rax = v12375;

    // 0x141a713ab: shr rax, 0x20
    rax = t172;

    // 0x141a713af: shr rax, cl
    rax = t173;

    // 0x141a713b2: xor rax, r12
    rax = t174;

    // 0x141a713b5: imul rax, rdx
    rax = t175;

    // 0x141a713b9: xor rax, qword ptr [rbp - 0x78]
    rax = t176;

    // 0x141a713c9: add rcx, rbx
    rcx = v12194;

    // 0x141a713cc: mov rdx, rax
    rdx = v12415;

    // 0x141a713cf: sub rdx, rbx
    rdx = t177;

    // 0x141a713d2: sub rdx, r8
    rdx = v12449;

    // 0x141a713d5: sub rdx, r13
    rdx = v12457;

    // 0x141a713e5: mov rax, qword ptr [rbp - 0xc8]
    rax = v10074;

    // 0x141a713f0: sub rdx, r8
    rdx = v12465;

    // 0x141a713fd: add r11, rdx
    r11 = t178;

    // 0x141a71400: mov r13, qword ptr [rbp - 0xc0]
    r13 = v10152;

    // 0x141a7140a: add rcx, r8
    rcx = v12509;

    // 0x141a7141a: mov r10, qword ptr [rbp - 0x60]
    r10 = v10012;

    // 0x141a71422: add rdi, r11
    rdi = v12527;

    // 0x141a71433: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8533;

    // 0x141a7143d: mov r11, qword ptr [rbp - 0x70]
    r11 = v10165;

    // 0x141a71441: sub r11, r8
    r11 = t179;

    // 0x141a7144e: add rcx, r11
    rcx = t180;

    // 0x141a71458: or rbx, r9
    rbx = v12593;

    // 0x141a71462: imul rbx, rcx
    rbx = v12583;

    // 0x141a71477: mov rdx, r11
    rdx = v12624;

    // 0x141a7147d: sub rdx, rbx
    rdx = t181;

    // 0x141a7148a: add r12, rdx
    r12 = t182;

    // 0x141a7148d: sub rcx, rbx
    rcx = t183;

    // 0x141a71490: add rbx, r8
    rbx = t184;

    // 0x141a71497: sub rcx, r12
    rcx = v12670;

    // 0x141a7149a: add rbx, r12
    rbx = v12678;

    // 0x141a714a7: add rdx, rbx
    rdx = t185;

    // 0x141a714aa: mov r8, r10
    r8 = v12535;

    // 0x141a714b1: add rdx, rcx
    rdx = v12708;

    // 0x141a714b4: mov r11, qword ptr [rbp - 0x100]
    r11 = v12062;

    // 0x141a714be: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9029;

    // 0x141a714c2: mov r12, qword ptr [rbp - 0x110]
    r12 = v11235;

    // 0x141a714c9: sub rsi, r12
    rsi = v12739;

    // 0x141a714cc: or r9, qword ptr [rbp - 0x10]
    r9 = v12232;

    // 0x141a714d0: mov r10, r9
    r10 = v12751;

    // 0x141a714d7: or r10, rax
    r10 = v12483;

    // 0x141a714dd: mov bl, byte ptr [rbp - 0x40]
    rbx = t186;

    // 0x141a714e0: or bl, cl
    rbx = t186;

    // 0x141a714f7: mov r11, qword ptr [rbp - 0x140]
    r11 = v8527;

    // 0x141a7150c: or r10, r8
    r10 = v12716;

    // 0x141a71513: or r8, r10
    r8 = v12840;

    // 0x141a71516: mov rdi, r10
    rdi = v12840;

    // 0x141a7151d: mov rax, rsi
    rax = v12743;

    // 0x141a71524: add rax, r12
    rax = v12741;

    // 0x141a7152b: mov rax, qword ptr [rbp - 0xe8]
    rax = v10204;

    // 0x141a71543: mov rax, qword ptr [rbp - 0x128]
    rax = v11952;

    // 0x141a7154a: imul rdx, rax
    rdx = v12900;

    // 0x141a71570: mov r13, qword ptr [rbp - 0x118]
    r13 = v12086;

    // 0x141a7157f: or r13, rax
    r13 = v12908;

    // 0x141a71582: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11378;

    // 0x141a71586: mov rax, qword ptr [rbp - 0x138]
    rax = v11401;

    // 0x141a7158d: sub rcx, rax
    rcx = t187;

    // 0x141a71590: mov r10, qword ptr [rbp - 0x130]
    r10 = v10264;

    // 0x141a71597: add rax, r10
    rax = v12999;

    // 0x141a7159a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11428;

    // 0x141a715a1: imul rdx, r13
    rdx = v13019;

    // 0x141a715a5: add rax, rdx
    rax = t188;

    // 0x141a715a8: sub rcx, rdx
    rcx = t189;

    // 0x141a715af: add rcx, rax
    rcx = v13025;

    // 0x141a715b6: mov rax, qword ptr [rbp - 0x150]
    rax = v10191;

    // 0x141a715bd: mov rcx, qword ptr [rbp - 0x148]
    rcx = v11171;

    // 0x141a715c4: sub rax, rcx
    rax = v13064;

    // 0x141a715cf: add rax, rcx
    rax = v13066;

    // 0x141a715dc: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v9706;

    // 0x141a715e3: mov rdi, rsi
    rdi = v13101;

    // 0x141a715e6: xor rdi, rdx
    rdi = t190;

    // 0x141a715e9: imul rdi, rdx
    rdi = t191;

    // 0x141a715ed: mov rcx, rdi
    rcx = v13112;

    // 0x141a715f0: shr rcx, 0x3c
    rcx = t192;

    // 0x141a715f4: mov r15, rdi
    r15 = v13112;

    // 0x141a715f7: shr r15, 0x20
    r15 = t193;

    // 0x141a715fb: shr r15, cl
    r15 = t194;

    // 0x141a7160f: xor rsi, r12
    rsi = t195;

    // 0x141a71612: imul rsi, r12
    rsi = t196;

    // 0x141a71616: mov rcx, rsi
    rcx = v13161;

    // 0x141a71619: shr rcx, 0x3c
    rcx = t197;

    // 0x141a7161d: mov rax, rsi
    rax = v13161;

    // 0x141a71620: shr rax, 0x20
    rax = t198;

    // 0x141a71624: shr rax, cl
    rax = t199;

    // 0x141a71627: xor r15, rdi
    r15 = t200;

    // 0x141a7162a: imul r15, rdx
    r15 = t201;

    // 0x141a7162e: xor rax, rsi
    rax = t202;

    // 0x141a71631: imul rax, r12
    rax = t203;

    // 0x141a71635: xor rax, r15
    rax = t204;

    // 0x141a71642: xor rcx, rax
    rcx = t205;

    // 0x141a71645: add rcx, qword ptr [rbp - 0xd8]
    rcx = t206;

    // 0x141a71656: imul rax, rcx
    rax = t207;

    // 0x141a71664: mov rdi, r10
    rdi = v13009;

    // 0x141a7166b: sub rcx, r14
    rcx = v13246;

    // 0x141a7166e: mov r10, qword ptr [rbp - 0xb8]
    r10 = v8865;

    // 0x141a71679: add rcx, r14
    rcx = v12798;

    // 0x141a7168a: sub rdi, rcx
    rdi = v13244;

    // 0x141a71691: sub rdx, rcx
    rdx = v13274;

    // 0x141a71694: mov r15, qword ptr [rbp - 8]
    r15 = v12624;

    // 0x141a71698: sub r15, rcx
    r15 = v13298;

    // 0x141a7169b: sub rax, rcx
    rax = v13238;

    // 0x141a7169e: add rcx, rdi
    rcx = v13286;

    // 0x141a716a1: sub rdx, rdi
    rdx = v13290;

    // 0x141a716a4: sub r15, rdi
    r15 = v13300;

    // 0x141a716a7: sub rax, rdi
    rax = v13308;

    // 0x141a716ae: add rcx, rdx
    rcx = v13348;

    // 0x141a716b1: sub r15, rdx
    r15 = v13332;

    // 0x141a716b4: sub rax, rdx
    rax = v13340;

    // 0x141a716c4: mov r9, qword ptr [rbp - 0xc8]
    r9 = v10074;

    // 0x141a716cf: add rcx, r15
    rcx = v13388;

    // 0x141a716d2: sub rax, r15
    rax = v13368;

    // 0x141a716df: add rdx, rax
    rdx = t208;

    // 0x141a716e7: add rdx, rcx
    rdx = v13392;

    // 0x141a716ea: mov rbx, r11
    rbx = v12800;

    // 0x141a716f4: mov rax, qword ptr [rbp - 0x180]
    rax = v9372;

    // 0x141a716fb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11299;

    // 0x141a716ff: sub rax, rcx
    rax = v13443;

    // 0x141a71706: add rax, rcx
    rax = v13445;

    // 0x141a71710: mov rax, qword ptr [rbp - 0x158]
    rax = v10137;

    // 0x141a7171e: mov r8, qword ptr [rbp - 0x68]
    r8 = v11900;

    // 0x141a71722: add r8, qword ptr [rbp - 0x178]
    r8 = t209;

    // 0x141a71741: mov rdi, r8
    rdi = v13493;

    // 0x141a71744: mov rdx, r10
    rdx = v13258;

    // 0x141a71747: imul rdi, r10
    rdi = v13519;

    // 0x141a7174b: imul r11, r10
    r11 = v13511;

    // 0x141a71759: imul r10, rdx
    r10 = v13531;

    // 0x141a71767: imul r15, rdx
    r15 = v13537;

    // 0x141a7176b: mov rax, qword ptr [rbp - 0x160]
    rax = v10217;

    // 0x141a71772: imul rdx, rax
    rdx = v13543;

    // 0x141a71780: imul r12, rdx
    r12 = t210;

    // 0x141a71784: add r12, rax
    r12 = t211;

    // 0x141a71787: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11039;

    // 0x141a7178e: sub rcx, rax
    rcx = t212;

    // 0x141a7179b: imul rax, rdx
    rax = t213;

    // 0x141a7179f: add rcx, rax
    rcx = t214;

    // 0x141a717a2: imul rcx, r13
    rcx = v13579;

    // 0x141a717a6: add r12, rcx
    r12 = t215;

    // 0x141a717a9: sub rax, rcx
    rax = t216;

    // 0x141a717ac: mov rsi, qword ptr [rbp - 0x80]
    rsi = v12840;

    // 0x141a717b4: add rax, r12
    rax = v13591;

    // 0x141a717d0: add rax, rdi
    rax = t217;

    // 0x141a717d3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11915;

    // 0x141a717d7: sub rdx, rdi
    rdx = t218;

    // 0x141a717da: sub r8, rdi
    r8 = t219;

    // 0x141a717dd: imul rdx, r13
    rdx = v13648;

    // 0x141a717e1: add rax, rdx
    rax = t220;

    // 0x141a717e4: sub r8, rdx
    r8 = t221;

    // 0x141a717eb: add r8, rax
    r8 = v13668;

    // 0x141a717f5: mov rax, qword ptr [rbp - 0x168]
    rax = v10230;

    // 0x141a717fc: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11105;

    // 0x141a71803: sub rax, rdx
    rax = v13707;

    // 0x141a7180b: add rax, rdx
    rax = v13709;

    // 0x141a71815: mov rdi, qword ptr [rbp - 0x170]
    rdi = v10243;

    // 0x141a7181c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v12751;

    // 0x141a71840: add rax, rdi
    rax = v13742;

    // 0x141a71843: mov rcx, qword ptr [rbp - 8]
    rcx = v12624;

    // 0x141a71847: sub rcx, rdi
    rcx = t222;

    // 0x141a71854: add rcx, rsi
    rcx = t223;

    // 0x141a71857: add rcx, rdx
    rcx = v13782;

    // 0x141a7185e: add rax, rcx
    rax = v13762;

    // 0x141a71861: sub rdx, rcx
    rdx = v13758;

    // 0x141a71869: add rdx, rax
    rdx = v13802;

    // 0x141a71883: imul r9, r13
    r9 = v13851;

    // 0x141a7188a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12896;

    // 0x141a718ab: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v10152;

    // 0x141a718bc: mov r12, qword ptr [rbp - 0x10]
    r12 = v12232;

    // 0x141a718c4: sub rdx, rax
    rdx = v13911;

    // 0x141a718de: mov r14, qword ptr [rbp - 0xb0]
    r14 = v8533;

    // 0x141a718e8: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10204;

    // 0x141a718f8: mov rcx, qword ptr [rbp - 0x120]
    rcx = v12260;

    // 0x141a71903: sub rdx, rax
    rdx = v13972;

    // 0x141a71906: sub rdx, r8
    rdx = v13986;

    // 0x141a71916: add rax, r9
    rax = v13863;

    // 0x141a71919: add rax, r8
    rax = v14012;

    // 0x141a7191c: mov r8, qword ptr [rbp - 0xc8]
    r8 = v10074;

    // 0x141a71927: add rax, rsi
    rax = v14020;

    // 0x141a71944: mov r9, qword ptr [rbp - 0x60]
    r9 = v10012;

    // 0x141a7194c: add rsi, rdx
    rsi = v14064;

    // 0x141a71970: imul rdx, r13
    rdx = v14098;

    // 0x141a71974: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12896;

    // 0x141a7198c: add rax, rdx
    rax = v14106;

    // 0x141a719ad: add rsi, rdx
    rsi = v14154;

    // 0x141a719b7: mov rdx, qword ptr [rbp - 0x50]
    rdx = v12975;

    // 0x141a719bb: add rdx, qword ptr [rbp - 0x58]
    rdx = v12910;

    // 0x141a719cc: mov rsi, rdx
    rsi = v14187;

    // 0x141a719e0: add rdx, rax
    rdx = v14209;

    // 0x141a719f4: add rax, qword ptr [rbp - 0x48]
    rax = t224;

    // 0x141a719fc: add rdi, rax
    rdi = v13895;

    // 0x141a71a13: imul rax, r13
    rax = v14275;

    // 0x141a71a2b: sub r15, rdx
    r15 = v14287;

    // 0x141a71a3f: sub r15, rsi
    r15 = v14309;

    // 0x141a71a53: sub r15, rdi
    r15 = v14331;

    // 0x141a71a6a: add r10, rdx
    r10 = v14375;

    // 0x141a71a6d: add r10, rsi
    r10 = v14383;

    // 0x141a71a70: add r10, rdi
    r10 = v14391;

    // 0x141a71a73: add r10, r8
    r10 = v14399;

    // 0x141a71a87: mov r12, rbx
    r12 = v13430;

    // 0x141a71a91: pop rbp
    rbp = v8500;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v14166;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v14221;

    // 0x14038d65a: mov rsp, r12
    rsp = v14433;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t225;
    zmm0 = t226;
    zmm0 = t227;
    zmm0 = t228;
    zmm0 = t229;
    zmm0 = t230;
    zmm0 = t231;
    zmm0 = t232;

    // 0x14038d691: mov r12, rsp
    r12 = v15253;

    // 0x142af5355: mov rbp, rsp
    rbp = v15345;

    // 0x142af5364: mov rax, qword ptr [r12 + 0x150]
    rax = v13688;

    // 0x142af536c: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v15306;

    // 0x142af5398: mov r8, rsi
    r8 = v15404;

    // 0x142af53c7: mov rdx, r8
    rdx = v15406;

    // 0x142af53d8: mov r9, rax
    r9 = v15369;

    // 0x142af53db: xor r9, r8
    r9 = t233;

    // 0x142af53de: imul r9, r8
    r9 = t234;

    // 0x142af53e2: mov rcx, r9
    rcx = v15484;

    // 0x142af53e5: shr rcx, 0x3c
    rcx = t235;

    // 0x142af53e9: mov rdi, r9
    rdi = v15484;

    // 0x142af53ec: shr rdi, 0x20
    rdi = t236;

    // 0x142af53f0: shr rdi, cl
    rdi = t237;

    // 0x142af53f3: xor rdi, r9
    rdi = t238;

    // 0x142af5400: mov r11, rax
    r11 = v15369;

    // 0x142af5403: xor r11, r10
    r11 = t239;

    // 0x142af5406: imul r11, r10
    r11 = t240;

    // 0x142af540a: mov rcx, r11
    rcx = v15531;

    // 0x142af540d: shr rcx, 0x3c
    rcx = t241;

    // 0x142af5411: mov r9, r11
    r9 = v15531;

    // 0x142af5414: shr r9, 0x20
    r9 = t242;

    // 0x142af5418: shr r9, cl
    r9 = t243;

    // 0x142af541b: imul rdi, r8
    rdi = t244;

    // 0x142af541f: xor r9, r11
    r9 = t245;

    // 0x142af5422: imul r9, r10
    r9 = t246;

    // 0x142af5426: xor r9, rdi
    r9 = t247;

    // 0x142af5433: mov r10, rax
    r10 = v15369;

    // 0x142af5436: xor r10, r8
    r10 = t248;

    // 0x142af5439: imul r10, r8
    r10 = t249;

    // 0x142af543d: mov rcx, r10
    rcx = v15593;

    // 0x142af5440: shr rcx, 0x3c
    rcx = t250;

    // 0x142af5444: mov r14, r10
    r14 = v15593;

    // 0x142af5447: shr r14, 0x20
    r14 = t251;

    // 0x142af544b: shr r14, cl
    r14 = t252;

    // 0x142af5458: add rbx, r9
    rbx = t253;

    // 0x142af545b: xor r14, r10
    r14 = t254;

    // 0x142af545e: imul r14, r8
    r14 = t255;

    // 0x142af5462: xor r14, rdi
    r14 = t256;

    // 0x142af546f: xor r11, r14
    r11 = t257;

    // 0x142af547c: mov r9, rax
    r9 = v15369;

    // 0x142af547f: xor r9, r8
    r9 = t258;

    // 0x142af5482: imul r9, r8
    r9 = t259;

    // 0x142af5486: mov rcx, r9
    rcx = v15670;

    // 0x142af5489: shr rcx, 0x3c
    rcx = t260;

    // 0x142af548d: mov r10, r9
    r10 = v15670;

    // 0x142af5490: shr r10, 0x20
    r10 = t261;

    // 0x142af5494: shr r10, cl
    r10 = t262;

    // 0x142af5497: xor r10, r9
    r10 = t263;

    // 0x142af549d: imul r10, r8
    r10 = t264;

    // 0x142af54a1: xor r10, rdi
    r10 = t265;

    // 0x142af54ae: xor rcx, r10
    rcx = t266;

    // 0x142af54d2: or rcx, r11
    rcx = t267;

    // 0x142af54d5: sete r8b
    r8 = t268;

    // 0x142af54e3: xor rax, r9
    rax = t269;

    // 0x142af54e6: imul rax, r9
    rax = t270;

    // 0x142af54ea: mov rcx, rax
    rcx = v15794;

    // 0x142af54ed: shr rcx, 0x3c
    rcx = t271;

    // 0x142af54f1: mov r10, rax
    r10 = v15794;

    // 0x142af54f4: shr r10, 0x20
    r10 = t272;

    // 0x142af54f8: shr r10, cl
    r10 = t273;

    // 0x142af54fb: xor r10, rax
    r10 = t274;

    // 0x142af54fe: imul r10, r9
    r10 = t275;

    // 0x142af5502: xor r10, rdi
    r10 = t276;

    // 0x142af5514: mov rax, qword ptr [r12]
    rax = v15285;

    // 0x142af5524: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142af553c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v13822;

    // 0x142af5558: mov rdx, qword ptr [rsi + rcx]
    rdx = v14166;

    // 0x142af555c: sete dil
    rdi = t277;

    // 0x142af5560: and edi, r8d
    rdi = t278;

    // 0x142af5563: imul rdi, rbx
    rdi = t279;

    // 0x142af5571: sub r14, rdi
    r14 = t280;

    // 0x142af5574: add r14, 0x2de9a
    r14 = t281;

    // 0x142af5589: mov rbx, rdx
    rbx = v15927;

    // 0x142af5593: mov rsi, rax
    rsi = v15871;

    // 0x142af559c: mov r9, rbx
    r9 = v15967;

    // 0x142af559f: sub r9, rax
    r9 = v16004;

    // 0x142af55c0: or rbx, r9
    rbx = v16052;

    // 0x142af55cd: mov rdx, rbx
    rdx = v16082;

    // 0x142af55d7: mov rcx, rdx
    rcx = v16100;

    // 0x142af55de: mov r15, rdx
    r15 = v16100;

    // 0x142af55f9: mov rdx, rbx
    rdx = v16082;

    // 0x142af5603: mov rcx, rdx
    rcx = v16151;

    // 0x142af560a: mov r8, rdx
    r8 = v16151;

    // 0x142af561b: add r14, rdi
    r14 = v15939;

    // 0x142af5621: mov rax, r15
    rax = v16199;

    // 0x142af5624: sub rax, r14
    rax = t282;

    // 0x142af5631: add r13, rax
    r13 = t283;

    // 0x142af563e: mov r9, qword ptr [rbp - 0x10]
    r9 = v15886;

    // 0x142af5642: mov rax, r9
    rax = v16228;

    // 0x142af5645: xor rax, r11
    rax = v16226;

    // 0x142af564c: mov rcx, rax
    rcx = v16239;

    // 0x142af5653: mov rsi, rax
    rsi = v16239;

    // 0x142af566a: mov rdx, r9
    rdx = v16228;

    // 0x142af566d: xor rdx, r10
    rdx = v16275;

    // 0x142af5674: mov rcx, rdx
    rcx = v16286;

    // 0x142af567b: mov rax, rdx
    rax = v16286;

    // 0x142af569d: mov rdi, r9
    rdi = v16228;

    // 0x142af56a0: mov r10, r9
    r10 = v16228;

    // 0x142af56a3: xor rdi, rdx
    rdi = v16337;

    // 0x142af56aa: mov rcx, rdi
    rcx = v16350;

    // 0x142af56b1: mov r11, rdi
    r11 = v16350;

    // 0x142af56ec: mov rdi, r9
    rdi = v16228;

    // 0x142af56ef: xor rdi, rdx
    rdi = v16422;

    // 0x142af56f6: mov rcx, rdi
    rcx = v16433;

    // 0x142af56fd: mov r11, rdi
    r11 = v16433;

    // 0x142af572e: mov rsi, rbx
    rsi = v16082;

    // 0x142af5738: mov rcx, rsi
    rcx = v16509;

    // 0x142af573f: mov rdi, rsi
    rdi = v16509;

    // 0x142af5750: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15406;

    // 0x142af5775: mov rsi, rbx
    rsi = v16082;

    // 0x142af577f: mov rcx, rsi
    rcx = v16595;

    // 0x142af5786: mov rdi, rsi
    rdi = v16595;

    // 0x142af57bb: mov rcx, rbx
    rcx = v16663;

    // 0x142af57c2: mov rdi, rbx
    rdi = v16663;

    // 0x142af57c9: shr rdi, cl
    rdi = v16678;

    // 0x142af57ef: mov r8, qword ptr [rbp - 0x30]
    r8 = v15858;

    // 0x142af57f3: add r14, r8
    r14 = t284;

    // 0x142af5800: add rcx, r14
    rcx = t285;

    // 0x142af5807: add rcx, r13
    rcx = v16757;

    // 0x142af580a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v15873;

    // 0x142af580e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v15912;

    // 0x142af5812: sub rsi, rdi
    rsi = v16777;

    // 0x142af5815: mov rdx, rax
    rdx = v16738;

    // 0x142af5818: mov r9, qword ptr [rbp - 0x28]
    r9 = v15706;

    // 0x142af581c: or rdx, r9
    rdx = v16791;

    // 0x142af5823: add rdx, rdi
    rdx = v16779;

    // 0x142af5832: mov rdx, qword ptr [rbp - 0x50]
    rdx = v15371;

    // 0x142af5841: or rdx, rax
    rdx = v16847;

    // 0x142af584e: imul rsi, rdx
    rsi = v16861;

    // 0x142af586b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v15927;

    // 0x142af586f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v15899;

    // 0x142af5873: sub rdi, rsi
    rdi = t286;

    // 0x142af5876: imul rdi, rdx
    rdi = v16896;

    // 0x142af587a: add rdi, rsi
    rdi = t287;

    // 0x142af589d: add rsi, rdx
    rsi = v16933;

    // 0x142af58c0: add rsi, rdx
    rsi = v16960;

    // 0x142af58e3: add rsi, rdx
    rsi = v16987;

    // 0x142af590c: add rsi, rdx
    rsi = v17020;

    // 0x142af5921: mov rsi, r9
    rsi = v16791;

    // 0x142af5932: add rdx, rsi
    rdx = v17059;

    // 0x142af5939: add rdx, qword ptr [rbp - 0x58]
    rdx = v15750;

    // 0x142af593d: add rdx, rcx
    rdx = t288;

    // 0x142af594a: add rax, rdx
    rax = t289;

    // 0x142af5951: pop rbp
    rbp = v14443;

    // 0x140425d77: mov rsp, r12
    rsp = v15262;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12722;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13045;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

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
    rax = 0x0;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16804;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13613;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13688;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16877;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16908;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140425d87: ret
    rsp = 0x7fff001ff220;

    // 0x14046b364: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x14046b369;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t290;
    *(uint8_t*)0x7fff001fee4e = t291;
    *(uint8_t*)0x7fff001fee4d = t292;
    *(uint8_t*)0x7fff001fee4c = t293;
    *(uint8_t*)0x7fff001fee4b = t294;
    *(uint8_t*)0x7fff001fee4a = t295;
    *(uint8_t*)0x7fff001fee49 = t296;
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
    *(uint8_t*)0x7fff001fee77 = t297;
    *(uint8_t*)0x7fff001fee76 = t298;
    *(uint8_t*)0x7fff001fee75 = t299;
    *(uint8_t*)0x7fff001fee74 = t300;
    *(uint8_t*)0x7fff001fee73 = t301;
    *(uint8_t*)0x7fff001fee72 = t302;
    *(uint8_t*)0x7fff001fee71 = t303;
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
    *(uint8_t*)0x7fff001fee97 = t304;
    *(uint8_t*)0x7fff001fee96 = t305;
    *(uint8_t*)0x7fff001fee95 = t306;
    *(uint8_t*)0x7fff001fee94 = t307;
    *(uint8_t*)0x7fff001fee93 = t308;
    *(uint8_t*)0x7fff001fee92 = t309;
    *(uint8_t*)0x7fff001fee91 = t310;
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
    *(uint8_t*)0x7fff001feecf = t311;
    *(uint8_t*)0x7fff001feece = t312;
    *(uint8_t*)0x7fff001feecd = t313;
    *(uint8_t*)0x7fff001feecc = t314;
    *(uint8_t*)0x7fff001feecb = t315;
    *(uint8_t*)0x7fff001feeca = t316;
    *(uint8_t*)0x7fff001feec9 = t317;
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
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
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
    *(uint8_t*)0x7fff001fef2f = t325;
    *(uint8_t*)0x7fff001fef2e = t326;
    *(uint8_t*)0x7fff001fef2d = t327;
    *(uint8_t*)0x7fff001fef2c = t328;
    *(uint8_t*)0x7fff001fef2b = t329;
    *(uint8_t*)0x7fff001fef2a = t330;
    *(uint8_t*)0x7fff001fef29 = t331;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t332;
    *(uint8_t*)0x7fff001fef3e = t333;
    *(uint8_t*)0x7fff001fef3d = t334;
    *(uint8_t*)0x7fff001fef3c = t335;
    *(uint8_t*)0x7fff001fef3b = t336;
    *(uint8_t*)0x7fff001fef3a = t337;
    *(uint8_t*)0x7fff001fef39 = t338;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t339;
    *(uint8_t*)0x7fff001fef46 = t340;
    *(uint8_t*)0x7fff001fef45 = t341;
    *(uint8_t*)0x7fff001fef44 = t342;
    *(uint8_t*)0x7fff001fef43 = t343;
    *(uint8_t*)0x7fff001fef42 = t344;
    *(uint8_t*)0x7fff001fef41 = t345;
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
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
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
    *(uint8_t*)0x7fff001fef97 = t353;
    *(uint8_t*)0x7fff001fef96 = t354;
    *(uint8_t*)0x7fff001fef95 = t355;
    *(uint8_t*)0x7fff001fef94 = t356;
    *(uint8_t*)0x7fff001fef93 = t357;
    *(uint8_t*)0x7fff001fef92 = t358;
    *(uint8_t*)0x7fff001fef91 = t359;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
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
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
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

    // 0x14046b373: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14238f3c3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14238f3d4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141638a83: push rbp
    *(uint8_t*)0x7fff001fee37 = t346;
    *(uint8_t*)0x7fff001fee36 = t347;
    *(uint8_t*)0x7fff001fee35 = t348;
    *(uint8_t*)0x7fff001fee34 = t349;
    *(uint8_t*)0x7fff001fee33 = t350;
    *(uint8_t*)0x7fff001fee32 = t351;
    *(uint8_t*)0x7fff001fee31 = t352;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141638ac0: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2809;

    // 0x141638b6e: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2951;

    // 0x141638bc0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141638bd1: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3130;

    // 0x141638be8: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2ab5270a1d8eab97;

    // 0x141638bee: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3171;

    // 0x141638bfe: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2ab5270a1d8eab98;

    // 0x141638c01: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x141638c18: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3218;

    // 0x141638c4f: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xa;

    // 0x141638c64: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141638c84: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v3405;

    // 0x141638ca1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t374;
    *(uint8_t*)0x7fff001fecfe = t375;
    *(uint8_t*)0x7fff001fecfd = t376;
    *(uint8_t*)0x7fff001fecfc = t377;
    *(uint8_t*)0x7fff001fecfb = t378;
    *(uint8_t*)0x7fff001fecfa = t379;
    *(uint8_t*)0x7fff001fecf9 = t380;
    *(uint64_t*)0x7fff001fecf8 = v3429;

    // 0x141638cac: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3448;

    // 0x141638cb8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t381;
    *(uint8_t*)0x7fff001fed7e = t382;
    *(uint8_t*)0x7fff001fed7d = t383;
    *(uint8_t*)0x7fff001fed7c = t384;
    *(uint8_t*)0x7fff001fed7b = t385;
    *(uint8_t*)0x7fff001fed7a = t386;
    *(uint8_t*)0x7fff001fed79 = t387;
    *(uint64_t*)0x7fff001fed78 = v3461;

    // 0x141638cc4: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3474;

    // 0x141638cd0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t388;
    *(uint8_t*)0x7fff001fee06 = t389;
    *(uint8_t*)0x7fff001fee05 = t390;
    *(uint8_t*)0x7fff001fee04 = t391;
    *(uint8_t*)0x7fff001fee03 = t392;
    *(uint8_t*)0x7fff001fee02 = t393;
    *(uint8_t*)0x7fff001fee01 = t394;
    *(uint64_t*)0x7fff001fee00 = v3487;

    // 0x141638cdc: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3500;

    // 0x141638ceb: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3513;

    // 0x141638cfa: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t395;
    *(uint8_t*)0x7fff001fede6 = t396;
    *(uint8_t*)0x7fff001fede5 = t397;
    *(uint8_t*)0x7fff001fede4 = t398;
    *(uint8_t*)0x7fff001fede3 = t399;
    *(uint8_t*)0x7fff001fede2 = t400;
    *(uint8_t*)0x7fff001fede1 = t401;
    *(uint64_t*)0x7fff001fede0 = v3526;

    // 0x141638d06: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t402;
    *(uint8_t*)0x7fff001fed0e = t403;
    *(uint8_t*)0x7fff001fed0d = t404;
    *(uint8_t*)0x7fff001fed0c = t405;
    *(uint8_t*)0x7fff001fed0b = t406;
    *(uint8_t*)0x7fff001fed0a = t407;
    *(uint8_t*)0x7fff001fed09 = t408;
    *(uint64_t*)0x7fff001fed08 = v3539;

    // 0x141638d15: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t409;
    *(uint8_t*)0x7fff001fed6e = t410;
    *(uint8_t*)0x7fff001fed6d = t411;
    *(uint8_t*)0x7fff001fed6c = t412;
    *(uint8_t*)0x7fff001fed6b = t413;
    *(uint8_t*)0x7fff001fed6a = t414;
    *(uint8_t*)0x7fff001fed69 = t415;
    *(uint64_t*)0x7fff001fed68 = v3552;

    // 0x141638d2b: mov qword ptr [rbp - 0x120], r12
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x141638d36: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x141638d42: cmp r12d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141638d57: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141638d91: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3214;

    // 0x141638d9c: mov word ptr [rcx + rdx], r10w
    *(uint16_t*)0x7fff001fed48 = 0x0;

    // 0x141638e53: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3820;

    // 0x141638ee2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141638ef3: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4123;

    // 0x141638f1f: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xf846d42060260574;

    // 0x141638f43: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4176;

    // 0x141638f5b: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4250;

    // 0x141638f77: mov qword ptr [r10 + rdi], r8
    *(uint64_t*)0x7fff001fed50 = v4270;

    // 0x141638f9c: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4155;

    // 0x141638fc4: mov qword ptr [rax + rdi], r8
    *(uint64_t*)0x7fff001fed50 = v4270;

    // 0x141639075: mov qword ptr [rcx + rsi], rdx
    *(uint64_t*)0x7fff001fed50 = v4554;

    // 0x14163915a: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4825;

    // 0x141639180: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4876;

    // 0x141639191: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v4765;

    // 0x14163920f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe479a978f39b5021;

    // 0x141639215: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5074;

    // 0x141639248: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v5131;

    // 0x141639257: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v5160;

    // 0x1416392ac: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v5265;

    // 0x1416392bc: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5287;

    // 0x141639349: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v5453;

    // 0x141639366: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5498;

    // 0x1416393b0: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5585;

    // 0x1416393fb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2cb34ccea479a323;

    // 0x141639402: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v5691;

    // 0x14163941b: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v5710;

    // 0x141639451: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v5781;

    // 0x141639583: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v6133;

    // 0x14163959f: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v6161;

    // 0x1416395d5: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t416;
    *(uint8_t*)0x7fff001fed36 = t417;
    *(uint8_t*)0x7fff001fed35 = t418;
    *(uint8_t*)0x7fff001fed34 = t419;
    *(uint8_t*)0x7fff001fed33 = t420;
    *(uint8_t*)0x7fff001fed32 = t421;
    *(uint8_t*)0x7fff001fed31 = t422;
    *(uint64_t*)0x7fff001fed30 = v6232;

    // 0x14163961f: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6348;

    // 0x141639663: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t423;
    *(uint8_t*)0x7fff001fee16 = t424;
    *(uint8_t*)0x7fff001fee15 = t425;
    *(uint8_t*)0x7fff001fee14 = t426;
    *(uint8_t*)0x7fff001fee13 = t427;
    *(uint8_t*)0x7fff001fee12 = t428;
    *(uint8_t*)0x7fff001fee11 = t429;
    *(uint64_t*)0x7fff001fee10 = v6412;

    // 0x1416396b9: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x400;

    // 0x1416396c2: cmp esi, r10d
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x1416396fa: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x30000;

    // 0x141639708: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x30000;

    // 0x141639718: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1ffe0000;

    // 0x141639726: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xfffe0000;

    // 0x141639783: add qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t430;
    *(uint8_t*)0x7fff001fee16 = t431;
    *(uint8_t*)0x7fff001fee15 = t432;
    *(uint8_t*)0x7fff001fee14 = t433;
    *(uint8_t*)0x7fff001fee13 = t434;
    *(uint8_t*)0x7fff001fee12 = t435;
    *(uint8_t*)0x7fff001fee11 = t436;
    *(uint64_t*)0x7fff001fee10 = t82;

    // 0x14163978a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t437;
    *(uint8_t*)0x7fff001fed7e = t438;
    *(uint8_t*)0x7fff001fed7d = t439;
    *(uint8_t*)0x7fff001fed7c = t440;
    *(uint8_t*)0x7fff001fed7b = t441;
    *(uint8_t*)0x7fff001fed7a = t442;
    *(uint8_t*)0x7fff001fed79 = t443;
    *(uint64_t*)0x7fff001fed78 = v6843;

    // 0x141639794: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t444;
    *(uint8_t*)0x7fff001fed3e = t445;
    *(uint8_t*)0x7fff001fed3d = t446;
    *(uint8_t*)0x7fff001fed3c = t447;
    *(uint8_t*)0x7fff001fed3b = t448;
    *(uint8_t*)0x7fff001fed3a = t449;
    *(uint8_t*)0x7fff001fed39 = t450;
    *(uint64_t*)0x7fff001fed38 = v6862;

    // 0x1416397e3: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6911;

    // 0x1416397f7: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v6968;

    // 0x14163980b: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6933;

    // 0x14163983d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7082;

    // 0x141639844: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v7101;

    // 0x14163984b: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7120;

    // 0x1416398c9: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7235;

    // 0x1416398fe: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t451;
    *(uint8_t*)0x7fff001feda6 = t452;
    *(uint8_t*)0x7fff001feda5 = t453;
    *(uint8_t*)0x7fff001feda4 = t454;
    *(uint8_t*)0x7fff001feda3 = t455;
    *(uint8_t*)0x7fff001feda2 = t456;
    *(uint8_t*)0x7fff001feda1 = t457;
    *(uint64_t*)0x7fff001feda0 = v7288;

    // 0x141639929: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t458;
    *(uint8_t*)0x7fff001fedde = t459;
    *(uint8_t*)0x7fff001feddd = t460;
    *(uint8_t*)0x7fff001feddc = t461;
    *(uint8_t*)0x7fff001feddb = t462;
    *(uint8_t*)0x7fff001fedda = t463;
    *(uint8_t*)0x7fff001fedd9 = t464;
    *(uint64_t*)0x7fff001fedd8 = v7355;

    // 0x141639930: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t465;
    *(uint8_t*)0x7fff001fede6 = t466;
    *(uint8_t*)0x7fff001fede5 = t467;
    *(uint8_t*)0x7fff001fede4 = t468;
    *(uint8_t*)0x7fff001fede3 = t469;
    *(uint8_t*)0x7fff001fede2 = t470;
    *(uint8_t*)0x7fff001fede1 = t471;
    *(uint64_t*)0x7fff001fede0 = v7374;

    // 0x141639973: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t472;
    *(uint8_t*)0x7fff001fedbe = t473;
    *(uint8_t*)0x7fff001fedbd = t474;
    *(uint8_t*)0x7fff001fedbc = t475;
    *(uint8_t*)0x7fff001fedbb = t476;
    *(uint8_t*)0x7fff001fedba = t477;
    *(uint8_t*)0x7fff001fedb9 = t478;
    *(uint64_t*)0x7fff001fedb8 = v7437;

    // 0x141639996: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t479;
    *(uint8_t*)0x7fff001fee26 = t480;
    *(uint8_t*)0x7fff001fee25 = t481;
    *(uint8_t*)0x7fff001fee24 = t482;
    *(uint8_t*)0x7fff001fee23 = t483;
    *(uint8_t*)0x7fff001fee22 = t484;
    *(uint8_t*)0x7fff001fee21 = t485;
    *(uint64_t*)0x7fff001fee20 = v7464;

    // 0x141639a10: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t486;
    *(uint8_t*)0x7fff001fee2e = t487;
    *(uint8_t*)0x7fff001fee2d = t488;
    *(uint8_t*)0x7fff001fee2c = t489;
    *(uint8_t*)0x7fff001fee2b = t490;
    *(uint8_t*)0x7fff001fee2a = t491;
    *(uint8_t*)0x7fff001fee29 = t492;
    *(uint64_t*)0x7fff001fee28 = v7609;

    // 0x141639a2a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7646;

    // 0x141639a43: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v7673;

    // 0x141639a5e: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v7706;

    // 0x141639a79: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v7739;

    // 0x141639a92: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7780;

    // 0x141639aa1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7805;

    // 0x141639aba: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7840;

    // 0x141639adc: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7867;

    // 0x141639af3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7904;

    // 0x141639aff: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7921;

    // 0x141639b4e: mov qword ptr [rax], r12
    *(uint64_t*)0x7fff001fee40 = v8021;

    // 0x141639b51: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t493;
    *(uint8_t*)0x7fff001fee4e = t494;
    *(uint8_t*)0x7fff001fee4d = t495;
    *(uint8_t*)0x7fff001fee4c = t496;
    *(uint8_t*)0x7fff001fee4b = t497;
    *(uint8_t*)0x7fff001fee4a = t498;
    *(uint8_t*)0x7fff001fee49 = t499;
    *(uint64_t*)0x7fff001fee48 = v8017;

    // 0x141639b70: mov qword ptr [rax + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v8079;

    // 0x141639b7e: mov qword ptr [rax + 0x108], rsi
    *(uint64_t*)0x7fff001fef48 = v8098;

    // 0x141639b97: mov qword ptr [rax + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t500;
    *(uint8_t*)0x7fff001fef66 = t501;
    *(uint8_t*)0x7fff001fef65 = t502;
    *(uint8_t*)0x7fff001fef64 = t503;
    *(uint8_t*)0x7fff001fef63 = t504;
    *(uint8_t*)0x7fff001fef62 = t505;
    *(uint8_t*)0x7fff001fef61 = t506;
    *(uint64_t*)0x7fff001fef60 = v8141;

    // 0x141639bd2: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t507;
    *(uint8_t*)0x7fff001fef96 = t508;
    *(uint8_t*)0x7fff001fef95 = t509;
    *(uint8_t*)0x7fff001fef94 = t510;
    *(uint8_t*)0x7fff001fef93 = t511;
    *(uint8_t*)0x7fff001fef92 = t512;
    *(uint8_t*)0x7fff001fef91 = t513;
    *(uint64_t*)0x7fff001fef90 = v8204;

    // 0x141639bf2: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t514;
    *(uint8_t*)0x7fff001fef9e = t515;
    *(uint8_t*)0x7fff001fef9d = t516;
    *(uint8_t*)0x7fff001fef9c = t517;
    *(uint8_t*)0x7fff001fef9b = t518;
    *(uint8_t*)0x7fff001fef9a = t519;
    *(uint8_t*)0x7fff001fef99 = t520;
    *(uint64_t*)0x7fff001fef98 = v8239;

    // 0x141639c1d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t521;
    *(uint8_t*)0x7fff001fefb6 = t522;
    *(uint8_t*)0x7fff001fefb5 = t523;
    *(uint8_t*)0x7fff001fefb4 = t524;
    *(uint8_t*)0x7fff001fefb3 = t525;
    *(uint8_t*)0x7fff001fefb2 = t526;
    *(uint8_t*)0x7fff001fefb1 = t527;
    *(uint64_t*)0x7fff001fefb0 = v8283;

    // 0x141639c46: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8338;

    // 0x141639c58: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8357;

    // 0x141639c6a: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8370;

    // 0x141639c86: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8393;

    // 0x141a706a7: push rbp
    *(uint8_t*)0x7fff001fee37 = t528;
    *(uint8_t*)0x7fff001fee36 = t529;
    *(uint8_t*)0x7fff001fee35 = t530;
    *(uint8_t*)0x7fff001fee34 = t531;
    *(uint8_t*)0x7fff001fee33 = t532;
    *(uint8_t*)0x7fff001fee32 = t533;
    *(uint8_t*)0x7fff001fee31 = t534;
    *(uint64_t*)0x7fff001fee30 = v8500;

    // 0x141a706e7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8546;

    // 0x141a70792: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v8686;

    // 0x141a707e7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a707f9: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8865;

    // 0x141a7080e: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x5dd3fd016a37731d;

    // 0x141a70821: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x5dd3fd016a37731e;

    // 0x141a70828: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8918;

    // 0x141a70836: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v8933;

    // 0x141a70849: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v8529;

    // 0x141a70864: cmp r10, rax
    *(bytes<0>*)<sym> = 0xee05678103fad90f;

    // 0x141a708db: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v9029;

    // 0x141a70904: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9189;

    // 0x141a70912: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v9125;

    // 0x141a70926: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9238;

    // 0x141a70966: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9316;

    // 0x141a7097e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa6a72bd76dc1d7f0;

    // 0x141a709f7: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t535;
    *(uint8_t*)0x7fff001fecb6 = t536;
    *(uint8_t*)0x7fff001fecb5 = t537;
    *(uint8_t*)0x7fff001fecb4 = t538;
    *(uint8_t*)0x7fff001fecb3 = t539;
    *(uint8_t*)0x7fff001fecb2 = t540;
    *(uint8_t*)0x7fff001fecb1 = t541;
    *(uint64_t*)0x7fff001fecb0 = v9372;

    // 0x141a70aaa: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t542;
    *(uint8_t*)0x7fff001fecbe = t543;
    *(uint8_t*)0x7fff001fecbd = t544;
    *(uint8_t*)0x7fff001fecbc = t545;
    *(uint8_t*)0x7fff001fecbb = t546;
    *(uint8_t*)0x7fff001fecba = t547;
    *(uint8_t*)0x7fff001fecb9 = t548;
    *(uint64_t*)0x7fff001fecb8 = v9681;

    // 0x141a70b1e: cmp r12, rcx
    *(bytes<0>*)<sym> = t549;

    // 0x141a70b2e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t550;
    *(uint8_t*)0x7fff001fed56 = t551;
    *(uint8_t*)0x7fff001fed55 = t552;
    *(uint8_t*)0x7fff001fed54 = t553;
    *(uint8_t*)0x7fff001fed53 = t554;
    *(uint8_t*)0x7fff001fed52 = t555;
    *(uint8_t*)0x7fff001fed51 = t556;
    *(uint64_t*)0x7fff001fed50 = v9706;

    // 0x141a70b59: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t557;
    *(uint8_t*)0x7fff001fedbe = t558;
    *(uint8_t*)0x7fff001fedbd = t559;
    *(uint8_t*)0x7fff001fedbc = t560;
    *(uint8_t*)0x7fff001fedbb = t561;
    *(uint8_t*)0x7fff001fedba = t562;
    *(uint8_t*)0x7fff001fedb9 = t563;
    *(uint64_t*)0x7fff001fedb8 = v9791;

    // 0x141a70b6a: cmp r15, rax
    *(bytes<0>*)<sym> = t564;

    // 0x141a70bab: cmp r15, rcx
    *(bytes<0>*)<sym> = t565;

    // 0x141a70bbe: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10012;

    // 0x141a70be4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10074;

    // 0x141a70c0f: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v8527;

    // 0x141a70c1e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10137;

    // 0x141a70c29: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x3b;
    *(uint8_t*)0x7fff001fed76 = 0x3d;
    *(uint8_t*)0x7fff001fed75 = 0xd2;
    *(uint8_t*)0x7fff001fed74 = 0x6;
    *(uint8_t*)0x7fff001fed73 = 0x58;
    *(uint8_t*)0x7fff001fed72 = 0xd5;
    *(uint8_t*)0x7fff001fed71 = 0x23;
    *(uint64_t*)0x7fff001fed70 = v10152;

    // 0x141a70c34: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t566;
    *(uint8_t*)0x7fff001fedc6 = t567;
    *(uint8_t*)0x7fff001fedc5 = t568;
    *(uint8_t*)0x7fff001fedc4 = t569;
    *(uint8_t*)0x7fff001fedc3 = t570;
    *(uint8_t*)0x7fff001fedc2 = t571;
    *(uint8_t*)0x7fff001fedc1 = t572;
    *(uint64_t*)0x7fff001fedc0 = v10165;

    // 0x141a70c3c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t573;
    *(uint8_t*)0x7fff001fee1e = t574;
    *(uint8_t*)0x7fff001fee1d = t575;
    *(uint8_t*)0x7fff001fee1c = t576;
    *(uint8_t*)0x7fff001fee1b = t577;
    *(uint8_t*)0x7fff001fee1a = t578;
    *(uint8_t*)0x7fff001fee19 = t579;
    *(uint64_t*)0x7fff001fee18 = v10178;

    // 0x141a70c47: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t580;
    *(uint8_t*)0x7fff001fece6 = t581;
    *(uint8_t*)0x7fff001fece5 = t582;
    *(uint8_t*)0x7fff001fece4 = t583;
    *(uint8_t*)0x7fff001fece3 = t584;
    *(uint8_t*)0x7fff001fece2 = t585;
    *(uint8_t*)0x7fff001fece1 = t586;
    *(uint64_t*)0x7fff001fece0 = v10191;

    // 0x141a70c55: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v10204;

    // 0x141a70c63: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t587;
    *(uint8_t*)0x7fff001fecd6 = t588;
    *(uint8_t*)0x7fff001fecd5 = t589;
    *(uint8_t*)0x7fff001fecd4 = t590;
    *(uint8_t*)0x7fff001fecd3 = t591;
    *(uint8_t*)0x7fff001fecd2 = t592;
    *(uint8_t*)0x7fff001fecd1 = t593;
    *(uint64_t*)0x7fff001fecd0 = v10217;

    // 0x141a70c71: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t594;
    *(uint8_t*)0x7fff001fecce = t595;
    *(uint8_t*)0x7fff001feccd = t596;
    *(uint8_t*)0x7fff001feccc = t597;
    *(uint8_t*)0x7fff001feccb = t598;
    *(uint8_t*)0x7fff001fecca = t599;
    *(uint8_t*)0x7fff001fecc9 = t600;
    *(uint64_t*)0x7fff001fecc8 = v10230;

    // 0x141a70c7f: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t601;
    *(uint8_t*)0x7fff001fecc6 = t602;
    *(uint8_t*)0x7fff001fecc5 = t603;
    *(uint8_t*)0x7fff001fecc4 = t604;
    *(uint8_t*)0x7fff001fecc3 = t605;
    *(uint8_t*)0x7fff001fecc2 = t606;
    *(uint8_t*)0x7fff001fecc1 = t607;
    *(uint64_t*)0x7fff001fecc0 = v10243;

    // 0x141a70c90: movzx r12d, word ptr [rax + r14]
    *(bytes<0>*)<sym> = t608;
    *(bytes<0>*)<sym> = t609;

    // 0x141a70ca2: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x141a70cb7: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141a70cbd: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x141a70cdc: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141a70ce2: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a70d0b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10434;

    // 0x141a70d0f: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a70d56: mov word ptr [rax + rdx], r12w
    *(uint8_t*)0x7fff001fed39 = t450;
    *(uint16_t*)0x7fff001fed38 = v10258;

    // 0x141a70dd3: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v10649;

    // 0x141a70e04: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xee05678103fad910;

    // 0x141a70e0b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v10735;

    // 0x141a70e44: mov qword ptr [r12 + rsi], rdx
    *(uint8_t*)0x7fff001ff0cf = t610;
    *(uint8_t*)0x7fff001ff0ce = t611;
    *(uint8_t*)0x7fff001ff0cd = t612;
    *(uint8_t*)0x7fff001ff0cc = t613;
    *(uint8_t*)0x7fff001ff0cb = t614;
    *(uint8_t*)0x7fff001ff0ca = t615;
    *(uint8_t*)0x7fff001ff0c9 = t616;
    *(uint64_t*)0x7fff001ff0c8 = v10797;

    // 0x141a70eb3: cmp edi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0xa;

    // 0x141a70ec6: cmp ecx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a70ee7: cmp dword ptr [rbp - 0xa0], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a70f09: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11039;

    // 0x141a70f4b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11105;

    // 0x141a70f8d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11171;

    // 0x141a70fcc: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11235;

    // 0x141a7100b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11299;

    // 0x141a71043: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10264;

    // 0x141a7104d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t617;
    *(uint8_t*)0x7fff001fee1e = t618;
    *(uint8_t*)0x7fff001fee1d = t619;
    *(uint8_t*)0x7fff001fee1c = t620;
    *(uint8_t*)0x7fff001fee1b = t621;
    *(uint8_t*)0x7fff001fee1a = t622;
    *(uint8_t*)0x7fff001fee19 = t623;
    *(uint64_t*)0x7fff001fee18 = v11378;

    // 0x141a7105f: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t624;
    *(uint8_t*)0x7fff001fecfe = t625;
    *(uint8_t*)0x7fff001fecfd = t626;
    *(uint8_t*)0x7fff001fecfc = t627;
    *(uint8_t*)0x7fff001fecfb = t628;
    *(uint8_t*)0x7fff001fecfa = t629;
    *(uint8_t*)0x7fff001fecf9 = t630;
    *(uint64_t*)0x7fff001fecf8 = v11401;

    // 0x141a7107e: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t631;
    *(uint8_t*)0x7fff001fed66 = t632;
    *(uint8_t*)0x7fff001fed65 = t633;
    *(uint8_t*)0x7fff001fed64 = t634;
    *(uint8_t*)0x7fff001fed63 = t635;
    *(uint8_t*)0x7fff001fed62 = t636;
    *(uint8_t*)0x7fff001fed61 = t637;
    *(uint64_t*)0x7fff001fed60 = v11428;

    // 0x141a7108f: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x93;
    *(uint8_t*)0x7fff001fed86 = 0x36;
    *(uint8_t*)0x7fff001fed85 = 0x20;
    *(uint8_t*)0x7fff001fed84 = 0x6;
    *(uint8_t*)0x7fff001fed83 = 0xc4;
    *(uint8_t*)0x7fff001fed82 = 0x27;
    *(uint8_t*)0x7fff001fed81 = 0x5b;
    *(uint64_t*)0x7fff001fed80 = v8533;

    // 0x141a710c5: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11514;

    // 0x141a71171: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xc2;
    *(uint8_t*)0x7fff001feda6 = 0x5f;
    *(uint8_t*)0x7fff001feda5 = 0xc9;
    *(uint8_t*)0x7fff001feda4 = 0xb4;
    *(uint8_t*)0x7fff001feda3 = 0x89;
    *(uint8_t*)0x7fff001feda2 = 0xb0;
    *(uint8_t*)0x7fff001feda1 = 0xf9;
    *(uint64_t*)0x7fff001feda0 = v11720;

    // 0x141a711fa: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xbd;
    *(uint8_t*)0x7fff001fed2e = 0xe6;
    *(uint8_t*)0x7fff001fed2d = 0xdf;
    *(uint8_t*)0x7fff001fed2c = 0x3;
    *(uint8_t*)0x7fff001fed2b = 0x2f;
    *(uint8_t*)0x7fff001fed2a = 0xa6;
    *(uint8_t*)0x7fff001fed29 = 0x4e;
    *(uint64_t*)0x7fff001fed28 = v11878;

    // 0x141a7120f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xd4;
    *(uint8_t*)0x7fff001fedce = 0xe5;
    *(uint8_t*)0x7fff001fedcd = 0x13;
    *(uint8_t*)0x7fff001fedcc = 0x45;
    *(uint8_t*)0x7fff001fedcb = 0x5c;
    *(uint8_t*)0x7fff001fedca = 0x42;
    *(uint8_t*)0x7fff001fedc9 = 0xc9;
    *(uint64_t*)0x7fff001fedc8 = v11900;

    // 0x141a71216: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0xd4;
    *(uint8_t*)0x7fff001fedfe = 0xe5;
    *(uint8_t*)0x7fff001fedfd = 0x13;
    *(uint8_t*)0x7fff001fedfc = 0x45;
    *(uint8_t*)0x7fff001fedfb = 0x5c;
    *(uint8_t*)0x7fff001fedfa = 0x42;
    *(uint8_t*)0x7fff001fedf9 = 0xc9;
    *(uint64_t*)0x7fff001fedf8 = v11915;

    // 0x141a71238: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11952;

    // 0x141a71298: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x4f;
    *(uint8_t*)0x7fff001fed36 = 0x7b;
    *(uint8_t*)0x7fff001fed35 = 0x6b;
    *(uint8_t*)0x7fff001fed34 = 0x64;
    *(uint8_t*)0x7fff001fed33 = 0xcc;
    *(uint8_t*)0x7fff001fed32 = 0x23;
    *(uint8_t*)0x7fff001fed31 = 0xe3;
    *(uint64_t*)0x7fff001fed30 = v12062;

    // 0x141a712ad: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12086;

    // 0x141a71322: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12232;

    // 0x141a7136f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x7f;
    *(uint8_t*)0x7fff001fee0e = 0xb2;
    *(uint8_t*)0x7fff001fee0d = 0xd1;
    *(uint8_t*)0x7fff001fee0c = 0x75;
    *(uint8_t*)0x7fff001fee0b = 0x96;
    *(uint8_t*)0x7fff001fee0a = 0x5d;
    *(uint8_t*)0x7fff001fee09 = 0x1f;
    *(uint64_t*)0x7fff001fee08 = v12318;

    // 0x141a713bd: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t638;
    *(uint8_t*)0x7fff001fedee = t639;
    *(uint8_t*)0x7fff001feded = t640;
    *(uint8_t*)0x7fff001fedec = t641;
    *(uint8_t*)0x7fff001fedeb = t642;
    *(uint8_t*)0x7fff001fedea = t643;
    *(uint8_t*)0x7fff001fede9 = t644;
    *(uint64_t*)0x7fff001fede8 = v12415;

    // 0x141a71425: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x2a;
    *(uint8_t*)0x7fff001fee16 = 0x83;
    *(uint8_t*)0x7fff001fee15 = 0x69;
    *(uint8_t*)0x7fff001fee14 = 0xdb;
    *(uint8_t*)0x7fff001fee13 = 0x99;
    *(uint8_t*)0x7fff001fee12 = 0x71;
    *(uint8_t*)0x7fff001fee11 = 0xa;
    *(uint64_t*)0x7fff001fee10 = v12541;

    // 0x141a7145b: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12260;

    // 0x141a71473: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x46;
    *(uint8_t*)0x7fff001fee2e = 0xd6;
    *(uint8_t*)0x7fff001fee2d = 0xde;
    *(uint8_t*)0x7fff001fee2c = 0x2a;
    *(uint8_t*)0x7fff001fee2b = 0x85;
    *(uint8_t*)0x7fff001fee2a = 0xab;
    *(uint8_t*)0x7fff001fee29 = 0xf1;
    *(uint64_t*)0x7fff001fee28 = v12624;

    // 0x141a714d3: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12751;

    // 0x141a714fe: mov qword ptr [r11], rdi
    *(uint8_t*)0x7fff001fee47 = 0x2a;
    *(uint8_t*)0x7fff001fee46 = 0x83;
    *(uint8_t*)0x7fff001fee45 = 0x69;
    *(uint8_t*)0x7fff001fee44 = 0xdb;
    *(uint8_t*)0x7fff001fee43 = 0x99;
    *(uint8_t*)0x7fff001fee42 = 0x71;
    *(uint8_t*)0x7fff001fee41 = 0xa;
    *(uint64_t*)0x7fff001fee40 = v12541;

    // 0x141a71501: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t645;
    *(uint8_t*)0x7fff001fee4e = t646;
    *(uint8_t*)0x7fff001fee4d = t647;
    *(uint8_t*)0x7fff001fee4c = t648;
    *(uint8_t*)0x7fff001fee4b = t649;
    *(uint8_t*)0x7fff001fee4a = t650;
    *(uint8_t*)0x7fff001fee49 = t651;
    *(uint64_t*)0x7fff001fee48 = v12722;

    // 0x141a71519: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12840;

    // 0x141a71527: mov qword ptr [r11 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v12875;

    // 0x141a7154e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xfe;
    *(uint8_t*)0x7fff001fedde = 0x7a;
    *(uint8_t*)0x7fff001feddd = 0x62;
    *(uint8_t*)0x7fff001feddc = 0x41;
    *(uint8_t*)0x7fff001feddb = 0xa0;
    *(uint8_t*)0x7fff001fedda = 0xb8;
    *(uint8_t*)0x7fff001fedd9 = 0xa4;
    *(uint64_t*)0x7fff001fedd8 = v12910;

    // 0x141a71552: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x3b;
    *(uint8_t*)0x7fff001fed9e = 0x3d;
    *(uint8_t*)0x7fff001fed9d = 0xd2;
    *(uint8_t*)0x7fff001fed9c = 0x7;
    *(uint8_t*)0x7fff001fed9b = 0x98;
    *(uint8_t*)0x7fff001fed9a = 0xd5;
    *(uint8_t*)0x7fff001fed99 = 0x61;
    *(uint64_t*)0x7fff001fed98 = v12896;

    // 0x141a71559: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x3b;
    *(uint8_t*)0x7fff001fedf6 = 0x3d;
    *(uint8_t*)0x7fff001fedf5 = 0xd2;
    *(uint8_t*)0x7fff001fedf4 = 0x7;
    *(uint8_t*)0x7fff001fedf3 = 0x98;
    *(uint8_t*)0x7fff001fedf2 = 0xd5;
    *(uint8_t*)0x7fff001fedf1 = 0x61;
    *(uint64_t*)0x7fff001fedf0 = v12896;

    // 0x141a7157b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12975;

    // 0x141a715b2: mov qword ptr [r11 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t652;
    *(uint8_t*)0x7fff001fee96 = t653;
    *(uint8_t*)0x7fff001fee95 = t654;
    *(uint8_t*)0x7fff001fee94 = t655;
    *(uint8_t*)0x7fff001fee93 = t656;
    *(uint8_t*)0x7fff001fee92 = t657;
    *(uint8_t*)0x7fff001fee91 = t658;
    *(uint64_t*)0x7fff001fee90 = v13045;

    // 0x141a715c7: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12849;

    // 0x141a715fe: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v13091;

    // 0x141a716ed: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13422;

    // 0x141a71709: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v13459;

    // 0x141a71717: mov qword ptr [r11 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13478;

    // 0x141a717b7: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t659;
    *(uint8_t*)0x7fff001fef66 = t660;
    *(uint8_t*)0x7fff001fef65 = t661;
    *(uint8_t*)0x7fff001fef64 = t662;
    *(uint8_t*)0x7fff001fef63 = t663;
    *(uint8_t*)0x7fff001fef62 = t664;
    *(uint8_t*)0x7fff001fef61 = t665;
    *(uint64_t*)0x7fff001fef60 = v13613;

    // 0x141a717ee: mov qword ptr [rbx + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t666;
    *(uint8_t*)0x7fff001fef96 = t667;
    *(uint8_t*)0x7fff001fef95 = t668;
    *(uint8_t*)0x7fff001fef94 = t669;
    *(uint8_t*)0x7fff001fef93 = t670;
    *(uint8_t*)0x7fff001fef92 = t671;
    *(uint8_t*)0x7fff001fef91 = t672;
    *(uint64_t*)0x7fff001fef90 = v13688;

    // 0x141a7180e: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v13723;

    // 0x141a7186c: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t673;
    *(uint8_t*)0x7fff001fefb6 = t674;
    *(uint8_t*)0x7fff001fefb5 = t675;
    *(uint8_t*)0x7fff001fefb4 = t676;
    *(uint8_t*)0x7fff001fefb3 = t677;
    *(uint8_t*)0x7fff001fefb2 = t678;
    *(uint8_t*)0x7fff001fefb1 = t679;
    *(uint64_t*)0x7fff001fefb0 = v13822;

    // 0x141a7194f: mov qword ptr [rbx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v14068;

    // 0x141a719b0: mov qword ptr [rbx + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x2;
    *(uint64_t*)0x7fff001fefe0 = v14166;

    // 0x141a719e3: mov qword ptr [rbx + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v14221;

    // 0x141a719ff: mov qword ptr [rbx + 0x1b0], rdi
    *(uint64_t*)0x7fff001feff0 = v14254;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v14447;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t680;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1d7 = v2644;
    *(uint8_t*)0x7fff001ff1d6 = v2645;
    *(uint8_t*)0x7fff001ff1d5 = v2646;
    *(uint8_t*)0x7fff001ff1d4 = v2647;
    *(uint8_t*)0x7fff001ff1d3 = v2648;
    *(uint8_t*)0x7fff001ff1d2 = v2649;
    *(uint8_t*)0x7fff001ff1d1 = v2650;
    *(uint8_t*)0x7fff001ff1d0 = v2651;
    *(uint8_t*)0x7fff001ff1cf = v13831;
    *(uint8_t*)0x7fff001ff1ce = v13832;
    *(uint8_t*)0x7fff001ff1cd = v13833;
    *(uint8_t*)0x7fff001ff1cc = v13834;
    *(uint8_t*)0x7fff001ff1cb = v13835;
    *(uint8_t*)0x7fff001ff1ca = v13836;
    *(uint8_t*)0x7fff001ff1c9 = v13837;
    *(uint128_t*)0x7fff001ff1c8 = v14533;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t681;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1b7 = v13732;
    *(uint8_t*)0x7fff001ff1b6 = v13733;
    *(uint8_t*)0x7fff001ff1b5 = v13734;
    *(uint8_t*)0x7fff001ff1b4 = v13735;
    *(uint8_t*)0x7fff001ff1b3 = v13736;
    *(uint8_t*)0x7fff001ff1b2 = v13737;
    *(uint8_t*)0x7fff001ff1b1 = v13738;
    *(uint8_t*)0x7fff001ff1af = v13697;
    *(uint8_t*)0x7fff001ff1ae = v13698;
    *(uint8_t*)0x7fff001ff1ad = v13699;
    *(uint8_t*)0x7fff001ff1ac = v13700;
    *(uint8_t*)0x7fff001ff1ab = v13701;
    *(uint8_t*)0x7fff001ff1aa = v13702;
    *(uint8_t*)0x7fff001ff1a9 = v13703;
    *(uint128_t*)0x7fff001ff1a8 = v14594;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t682;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff187 = v2535;
    *(uint8_t*)0x7fff001ff186 = v2536;
    *(uint8_t*)0x7fff001ff185 = v2537;
    *(uint8_t*)0x7fff001ff184 = v2538;
    *(uint8_t*)0x7fff001ff183 = v2539;
    *(uint8_t*)0x7fff001ff182 = v2540;
    *(uint8_t*)0x7fff001ff181 = v2541;
    *(uint8_t*)0x7fff001ff180 = v2542;
    *(uint8_t*)0x7fff001ff17f = v13622;
    *(uint8_t*)0x7fff001ff17e = v13623;
    *(uint8_t*)0x7fff001ff17d = v13624;
    *(uint8_t*)0x7fff001ff17c = v13625;
    *(uint8_t*)0x7fff001ff17b = v13626;
    *(uint8_t*)0x7fff001ff17a = v13627;
    *(uint8_t*)0x7fff001ff179 = v13628;
    *(uint128_t*)0x7fff001ff178 = v14685;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t683;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff167 = v13481;
    *(uint8_t*)0x7fff001ff166 = v13482;
    *(uint8_t*)0x7fff001ff165 = v13483;
    *(uint8_t*)0x7fff001ff164 = v13484;
    *(uint8_t*)0x7fff001ff163 = v13485;
    *(uint8_t*)0x7fff001ff162 = v13486;
    *(uint8_t*)0x7fff001ff161 = v13487;
    *(uint8_t*)0x7fff001ff160 = v13488;
    *(uint8_t*)0x7fff001ff15f = v2483;
    *(uint8_t*)0x7fff001ff15e = v2484;
    *(uint8_t*)0x7fff001ff15d = v2485;
    *(uint8_t*)0x7fff001ff15c = v2486;
    *(uint8_t*)0x7fff001ff15b = v2487;
    *(uint8_t*)0x7fff001ff15a = v2488;
    *(uint8_t*)0x7fff001ff159 = v2489;
    *(uint128_t*)0x7fff001ff158 = v14746;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t684;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff147 = v2450;
    *(uint8_t*)0x7fff001ff146 = v2451;
    *(uint8_t*)0x7fff001ff145 = v2452;
    *(uint8_t*)0x7fff001ff144 = v2453;
    *(uint8_t*)0x7fff001ff143 = v2454;
    *(uint8_t*)0x7fff001ff142 = v2455;
    *(uint8_t*)0x7fff001ff141 = v2456;
    *(uint8_t*)0x7fff001ff140 = v2457;
    *(uint8_t*)0x7fff001ff13f = v2431;
    *(uint8_t*)0x7fff001ff13e = v2432;
    *(uint8_t*)0x7fff001ff13d = v2433;
    *(uint8_t*)0x7fff001ff13c = v2434;
    *(uint8_t*)0x7fff001ff13b = v2435;
    *(uint8_t*)0x7fff001ff13a = v2436;
    *(uint8_t*)0x7fff001ff139 = v2437;
    *(uint128_t*)0x7fff001ff138 = v14807;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x1;
    *(uint8_t*)0x7fff001ff11b = 0x40;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x3d;
    *(uint128_t*)0x7fff001ff118 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x7f;
    *(uint8_t*)0x7fff001ff104 = 0xff;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x1f;
    *(uint8_t*)0x7fff001ff101 = 0xf0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x2;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t685;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = v2184;
    *(uint8_t*)0x7fff001ff0b6 = v2185;
    *(uint8_t*)0x7fff001ff0b5 = v2186;
    *(uint8_t*)0x7fff001ff0b4 = v2187;
    *(uint8_t*)0x7fff001ff0b3 = v2188;
    *(uint8_t*)0x7fff001ff0b2 = v2189;
    *(uint8_t*)0x7fff001ff0b1 = v2190;
    *(uint8_t*)0x7fff001ff0b0 = v2191;
    *(uint8_t*)0x7fff001ff0af = v13054;
    *(uint8_t*)0x7fff001ff0ae = v13055;
    *(uint8_t*)0x7fff001ff0ad = v13056;
    *(uint8_t*)0x7fff001ff0ac = v13057;
    *(uint8_t*)0x7fff001ff0ab = v13058;
    *(uint8_t*)0x7fff001ff0aa = v13059;
    *(uint8_t*)0x7fff001ff0a9 = v13060;
    *(uint128_t*)0x7fff001ff0a8 = v15078;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t686;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v2143;
    *(uint8_t*)0x7fff001ff096 = v2144;
    *(uint8_t*)0x7fff001ff095 = v2145;
    *(uint8_t*)0x7fff001ff094 = v2146;
    *(uint8_t*)0x7fff001ff093 = v2147;
    *(uint8_t*)0x7fff001ff092 = v2148;
    *(uint8_t*)0x7fff001ff091 = v2149;
    *(uint8_t*)0x7fff001ff090 = v2150;
    *(uint8_t*)0x7fff001ff08f = v2124;
    *(uint8_t*)0x7fff001ff08e = v2125;
    *(uint8_t*)0x7fff001ff08d = v2126;
    *(uint8_t*)0x7fff001ff08c = v2127;
    *(uint8_t*)0x7fff001ff08b = v2128;
    *(uint8_t*)0x7fff001ff08a = v2129;
    *(uint8_t*)0x7fff001ff089 = v2130;
    *(uint128_t*)0x7fff001ff088 = v15139;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t687;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v12814;
    *(uint8_t*)0x7fff001ff066 = v12815;
    *(uint8_t*)0x7fff001ff065 = v12816;
    *(uint8_t*)0x7fff001ff064 = v12817;
    *(uint8_t*)0x7fff001ff063 = v12818;
    *(uint8_t*)0x7fff001ff062 = v12819;
    *(uint8_t*)0x7fff001ff061 = v12820;
    *(uint8_t*)0x7fff001ff060 = v12821;
    *(uint8_t*)0x7fff001ff05f = v12803;
    *(uint8_t*)0x7fff001ff05e = v12804;
    *(uint8_t*)0x7fff001ff05d = v12805;
    *(uint8_t*)0x7fff001ff05c = v12806;
    *(uint8_t*)0x7fff001ff05b = v12807;
    *(uint8_t*)0x7fff001ff05a = v12808;
    *(uint8_t*)0x7fff001ff059 = v12809;
    *(uint128_t*)0x7fff001ff058 = v15230;

    // 0x1420ab72f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff058 = v15285;

    // 0x1420ab740: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff1f8 = v15306;

    // 0x142af5354: push rbp
    *(uint8_t*)0x7fff001ff047 = t688;
    *(uint8_t*)0x7fff001ff046 = t689;
    *(uint8_t*)0x7fff001ff045 = t690;
    *(uint8_t*)0x7fff001ff044 = t691;
    *(uint8_t*)0x7fff001ff043 = t692;
    *(uint8_t*)0x7fff001ff042 = t693;
    *(uint8_t*)0x7fff001ff041 = t694;
    *(uint64_t*)0x7fff001ff040 = v14443;

    // 0x142af537e: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x75488838dcb3bff7;

    // 0x142af5381: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001ff03f = 0x1;

    // 0x142af5391: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x75488838dcb3bff8;

    // 0x142af53a8: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001feff7 = 0x31;
    *(uint8_t*)0x7fff001feff6 = 0xa9;
    *(uint8_t*)0x7fff001feff5 = 0x92;
    *(uint8_t*)0x7fff001feff4 = 0x52;
    *(uint8_t*)0x7fff001feff3 = 0x79;
    *(uint8_t*)0x7fff001feff2 = 0x99;
    *(uint8_t*)0x7fff001feff1 = 0x2;
    *(uint64_t*)0x7fff001feff0 = v15371;

    // 0x142af53ca: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v15406;

    // 0x142af54bf: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v15706;

    // 0x142af54cb: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x3d;
    *(uint64_t*)0x7fff001fefe8 = v15750;

    // 0x142af5511: cmp r10, rax
    *(bytes<0>*)<sym> = t695;

    // 0x142af5518: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001ff017 = 0x3e;
    *(uint8_t*)0x7fff001ff016 = 0xb4;
    *(uint8_t*)0x7fff001ff015 = 0xa8;
    *(uint8_t*)0x7fff001ff014 = 0xe7;
    *(uint8_t*)0x7fff001ff013 = 0xc0;
    *(uint8_t*)0x7fff001ff012 = 0x6d;
    *(uint8_t*)0x7fff001ff011 = 0x63;
    *(uint64_t*)0x7fff001ff010 = v15858;

    // 0x142af552c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fefff = t696;
    *(uint8_t*)0x7fff001feffe = t697;
    *(uint8_t*)0x7fff001feffd = t698;
    *(uint8_t*)0x7fff001feffc = t699;
    *(uint8_t*)0x7fff001feffb = t700;
    *(uint8_t*)0x7fff001feffa = t701;
    *(uint8_t*)0x7fff001feff9 = t702;
    *(uint64_t*)0x7fff001feff8 = v15873;

    // 0x142af5538: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v15886;

    // 0x142af5544: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001ff02f = t703;
    *(uint8_t*)0x7fff001ff02e = t704;
    *(uint8_t*)0x7fff001ff02d = t705;
    *(uint8_t*)0x7fff001ff02c = t706;
    *(uint8_t*)0x7fff001ff02b = t707;
    *(uint8_t*)0x7fff001ff02a = t708;
    *(uint8_t*)0x7fff001ff029 = t709;
    *(uint64_t*)0x7fff001ff028 = v15899;

    // 0x142af5550: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v15912;

    // 0x142af5560: and edi, r8d
    *(bytes<0>*)<sym> = t710;

    // 0x142af558c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x2;
    *(uint64_t*)0x7fff001ff008 = v15927;

    // 0x142af55aa: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x142af55b6: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142af5763: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa51727ed3dc672e7;

    // 0x142af57a4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4b333bb90ea11ba5;

    // 0x142af57e4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xbdd4b958eca56160;

    // 0x142af5826: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001ff05f = t711;
    *(uint8_t*)0x7fff001ff05e = t712;
    *(uint8_t*)0x7fff001ff05d = t713;
    *(uint8_t*)0x7fff001ff05c = t714;
    *(uint8_t*)0x7fff001ff05b = t715;
    *(uint8_t*)0x7fff001ff05a = t716;
    *(uint8_t*)0x7fff001ff059 = t717;
    *(uint64_t*)0x7fff001ff058 = v16769;

    // 0x142af582a: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint64_t*)0x7fff001ff158 = v16804;

    // 0x142af5863: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint64_t*)0x7fff001ff1b0 = v16877;

    // 0x142af587d: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001ff1cf = t718;
    *(uint8_t*)0x7fff001ff1ce = t719;
    *(uint8_t*)0x7fff001ff1cd = t720;
    *(uint8_t*)0x7fff001ff1cc = t721;
    *(uint8_t*)0x7fff001ff1cb = t722;
    *(uint8_t*)0x7fff001ff1ca = t723;
    *(uint8_t*)0x7fff001ff1c9 = t724;
    *(uint64_t*)0x7fff001ff1c8 = v16908;

    // 0x142af58a0: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff1f7 = 0x5b;
    *(uint8_t*)0x7fff001ff1f6 = 0xd0;
    *(uint8_t*)0x7fff001ff1f5 = 0x40;
    *(uint8_t*)0x7fff001ff1f4 = 0xa5;
    *(uint8_t*)0x7fff001ff1f3 = 0x90;
    *(uint8_t*)0x7fff001ff1f2 = 0xcb;
    *(uint8_t*)0x7fff001ff1f1 = 0x1e;
    *(uint64_t*)0x7fff001ff1f0 = v16935;

    // 0x142af58c3: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff1ff = 0x2c;
    *(uint8_t*)0x7fff001ff1fe = 0x89;
    *(uint8_t*)0x7fff001ff1fd = 0x22;
    *(uint8_t*)0x7fff001ff1fc = 0x20;
    *(uint8_t*)0x7fff001ff1fb = 0x2a;
    *(uint8_t*)0x7fff001ff1fa = 0xb4;
    *(uint8_t*)0x7fff001ff1f9 = 0xe5;
    *(uint64_t*)0x7fff001ff1f8 = v16962;

    // 0x142af58e6: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001ff207 = 0x3;
    *(uint8_t*)0x7fff001ff206 = 0x6c;
    *(uint8_t*)0x7fff001ff205 = 0x60;
    *(uint8_t*)0x7fff001ff204 = 0x88;
    *(uint8_t*)0x7fff001ff203 = 0x76;
    *(uint8_t*)0x7fff001ff202 = 0x9;
    *(uint8_t*)0x7fff001ff201 = 0x24;
    *(uint64_t*)0x7fff001ff200 = v16989;

    // 0x142af590f: mov qword ptr [r12 + 0x1b0], rsi
    *(uint8_t*)0x7fff001ff20f = 0x4f;
    *(uint8_t*)0x7fff001ff20e = 0xef;
    *(uint8_t*)0x7fff001ff20d = 0xb0;
    *(uint8_t*)0x7fff001ff20c = 0x84;
    *(uint8_t*)0x7fff001ff20b = 0x62;
    *(uint8_t*)0x7fff001ff20a = 0x59;
    *(uint8_t*)0x7fff001ff209 = 0x6f;
    *(uint64_t*)0x7fff001ff208 = v17032;

    // 0x140425d7a: call 0x14038d18e
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x1;
    *(uint8_t*)0x7fff001ff053 = 0x40;
    *(uint8_t*)0x7fff001ff052 = 0x42;
    *(uint8_t*)0x7fff001ff051 = 0x5d;
    *(uint64_t*)0x7fff001ff050 = 0x140425d7f;
```
